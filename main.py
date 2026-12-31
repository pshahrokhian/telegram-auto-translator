import os
import requests
from bs4 import BeautifulSoup
from html import escape

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@BitcoinInsightsDailyFa"
SOURCE = "https://t.me/s/BitcoinInsightsDaily"

def translate(text):
    url = "https://translate.googleapis.com/translate_a/single"
    r = requests.get(url, params={
        "client": "gtx",
        "sl": "en",
        "tl": "fa",
        "dt": "t",
        "q": text
    }, timeout=30)
    r.raise_for_status()
    return "".join(x[0] for x in r.json()[0] if x[0])

def send(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    r = requests.post(url, data={
        "chat_id": CHANNEL,
        "text": text,
        "disable_web_page_preview": True
    }, timeout=30)
    r.raise_for_status()

r = requests.get(SOURCE, timeout=30)
r.raise_for_status()
soup = BeautifulSoup(r.text, "html.parser")

posts = soup.select(".tgme_widget_message")
last_id = int(open("last_id.txt").read()) if os.path.exists("last_id.txt") else 0

new_posts = []

for post in posts:
    post_id = post.get("data-post", "").split("/")[-1]
    text = post.select_one(".tgme_widget_message_text")

    if post_id.isdigit() and int(post_id) > last_id and text:
        new_posts.append((int(post_id), text.get_text("\n", strip=True)))

for post_id, text in sorted(new_posts):
    fa = translate(text)
    send(fa)
    last_id = post_id

with open("last_id.txt", "w") as f:
    f.write(str(last_id))
