import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is not set")

API = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text):
    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": text
    }).encode()

    urllib.request.urlopen(API + "sendMessage", data=data)

offset = 0

while True:
    try:
        url = API + "getUpdates?offset=" + str(offset)
        response = urllib.request.urlopen(url)
        updates = json.loads(response.read())

        for update in updates["result"]:
            offset = update["update_id"] + 1

            message = update.get("message", {})
            chat = message.get("chat", {})
            chat_id = chat.get("id")
            text = message.get("text", "")

            if not chat_id:
                continue

            if text == "/start":
                send_message(
                    chat_id,
                    "سلام! به ربات هوش مصنوعی سیام خوش آمدی ❤️"
                )
            else:
                send_message(
                    chat_id,
                    "پیامت دریافت شد! 🤖 به زودی امکانات بیشتری اضافه می‌کنیم."
                )

        time.sleep(1)

    except Exception as error:
        print(error)
        time.sleep(5)
