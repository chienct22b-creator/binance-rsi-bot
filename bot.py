import time
from datetime import datetime
import pandas as pd
import requests
from binance.client import Client
from ta.momentum import RSIIndicator

import config

client = Client(config.API_KEY, config.API_SECRET)


# gửi telegram
def send_telegram(msg):
    url = f"https://api.telegram.org/bot{config.TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": config.CHAT_ID, "text": msg})


# lấy coin USDT
def get_symbols():
    info = client.get_exchange_info()
    return [
        s["symbol"]
        for s in info["symbols"]
        if s["quoteAsset"] == "USDT"
        and s["status"] == "TRADING"
    ]


# lấy RSI
def get_rsi(symbol):
    klines = client.get_klines(symbol=symbol, interval="15m", limit=100)

    closes = [float(k[4]) for k in klines]

    df = pd.DataFrame(closes, columns=["close"])

    rsi = RSIIndicator(df["close"], window=14).rsi()

    return rsi.iloc[-1]


# chạy bot
symbols = get_symbols()

print("Bot started...")

while True:

    symbols = get_symbols()

    messages = []

    for symbol in symbols:

        try:

            rsi = get_rsi(symbol)

            if rsi >= 80:
                messages.append(
                    f"🔴 {symbol} | RSI: {rsi:.2f}"
                )

            elif rsi <= 20:
                messages.append(
                    f"🟢 {symbol} | RSI: {rsi:.2f}"
                )

        except Exception as e:
            print(symbol, e)

    if messages:

        text = (
            "📊 RSI Scanner (15m)\n"
            "====================\n\n"
            + "\n".join(messages)
        )

        send_telegram(text)

    else:
        print("Không có tín hiệu")

    print("Đợi 5 phút...")

    time.sleep(300)