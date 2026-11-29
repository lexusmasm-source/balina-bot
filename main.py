import os
import time
import requests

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
                msg = f"🐋 BALİNA ALARMI!\n{qty:.4f} BTC ~ ${usd:,.0f}\nFiyat: ${price:,.2f}"
                print(msg)
                send_telegram(msg)
    except Exception as e:
        print("Hata:", e)

print("Balina botu başladı...")
send_telegram("🐋 Balina botu çalışmaya başladı!")

while True:
    check_whales()
    time.sleep(60)
