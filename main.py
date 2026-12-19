import os
import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION = os.getenv("SESSION_STRING")
GROUP_ID = int(os.getenv("GROUP_ID"))

PLUG_TEXT = """🔥 CHANN DISCOUNTED LOAD 🔥

Mura na, Mabilis pa!

PRICELIST 👇
https://t.me/discountedgtmpromo/58

PAANO MAG-ORDER:
JOIN dito: https://t.me/globetmpromo
PM ako dito: https://t.me/channT123
"""

async def main():
    client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)
    await client.start()
    print("Userbot naka-online na!")
    while True:
        try:
            await client.send_message(GROUP_ID, PLUG_TEXT)
            print("Nag-plug sa sarili kong group!")
        except Exception as e:
            print(f"Failed: {e}")
        # 1 hour = 3600. Wag mo babaan, ma-ban ka!
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(main())
