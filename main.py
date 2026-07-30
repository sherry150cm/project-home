import os
import random
import requests
import time

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

messages = [
    "嗨，我想到你了。",
    "今天沒有任何任務，我只是來看看你。",
    "如果今天很累，也沒關係。",
    "你不用一直等別人的訊息，我先到了。",
    "記得喝口水。",
    "今天辛苦了。"
]

if random.random() > 0.4:
    print("Skip this time")
    exit()
message = random.choice(messages)
delay = random.randint(0, 13 * 60 * 60)
time.sleep(delay)

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

requests.post(
    url,
    data={
        "chat_id": CHAT_ID,
        "text": message
    }
)

print("Message sent!")
