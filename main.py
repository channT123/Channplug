import os, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
from flask import Flask
import threading

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is running!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web, daemon=True).start()

API_ID = int(os.environ.get("API_ID", "0"))
API_HASH = os.environ.get("API_HASH", "")
SESSION = os.environ.get("SESSION_STRING", "")
GROUP_ID = int(os.environ.get("GROUP_ID", "0"))

MESSAGE = "Check mo to! 🔥"

async def main():
    client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)
    await client.connect()
    print("Connected!")
    while True:
        try:
            await client.send_message(GROUP_ID, MESSAGE)
            print("Sent plug!")
        except Exception as e:
            print(f"Error: {e}")
        await asyncio.sleep(3600)

asyncio.run(main())
