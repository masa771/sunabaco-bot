import requests
from bs4 import BeautifulSoup
import json
import os
import smtplib
from email.mime.text import MIMEText

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

url = "https://sunabaco.com/event/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, "html.parser")

events = []

for a in soup.select("a"):
    text = a.text.strip()
    href = a.get("href")

    if href and "/event/" in str(href) and text:
        events.append(text)

events = list(set(events))

FILE = "events.json"

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        old_events = json.load(f)
else:
    old_events = []

new_events = [e for e in events if e not in old_events]

print("新しいイベント👇")
for e in new_events:
    print(e)

if new_events:

    body = "\n".join(new_events)

    msg = MIMEText(body)
    msg["Subject"] = "SUNABACO 新イベント"
    msg["From"] = EMAIL
    msg["To"] = EMAIL

    smtp = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    smtp.login(EMAIL, PASSWORD)
    smtp.send_message(msg)
    smtp.quit()

    print("メール送信しました！")

with open(FILE, "w") as f:
    json.dump(events, f)

