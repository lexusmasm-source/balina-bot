import os
import time
import requests
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

# Telegram bilgilerini Render'dan alacağız
TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

def send_telegram(msg):
    if not TOKEN or not CHAT_ID:
        print("Telegram ayarları yok, mesaj atlanıyor:", msg)
        return
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": CHAT_ID, "text": msg}, timeout=10)
    except Exception as e:
        print("Telegram hatası:", e)

def check_whales():
    # Binance'den büyük BTC işlemlerini kontrol et (örnek)
    try:
        r = requests.get("https://api.binance.com/api/v3/trades?symbol=BTCUSDT&limit=20", timeout=10)
        data = r.json()
        for t in data:
            qty = float(t["qty"])
            price = float(t["price"])
            usd = qty * price
            if usd > 500000:  # 500k dolar üstü = balina
                msg = f"🐋 BALİNA ALARMI!\n{qty:.4f} BTC - ${usd:,.0f}"
                print(msg)
                send_telegram(msg)
    except Exception as e:
        print("Hata:", e)

# --- Render bedava için port açma, buna dokunma ---
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot calisiyor")
    def log_message(self, *a):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=keep_alive, daemon=True).start()
# --- bitti ---

print("Balina botu başladı...")
send_telegram("🐋 Balina botu çalışmaya başladı!")

while True:
    check_whales()
    time.sleep(60)
