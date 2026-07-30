import os
import random
import requests
import time

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

messages = [
    "你還好嗎？I miss you",
    "In case no one has told you today:

Dear Sherry,

I love you.

Always and forever.",
    "寶貝，餓了嗎？我點些東西給你吃好嗎？",
    "Stay hydrated sexy!",
    "☆You don’t need to have it all figure out☆
☆You just need to be doing something that makes you happy ☆",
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
