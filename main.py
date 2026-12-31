import os
import time
import requests

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@BitcoinInsightsDailyFa"

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHANNEL,
        "text": text
    })

send_message("ربات ترجمه با موفقیت به کانال متصل شد.")
