import asyncio
import websockets
import json

API_KEY = "PASTE_YOUR_API_KEY_HERE"
WS_URL = "wss://api.soniox.com/v1/streaming?source_lang=en&target_lang=al"


async def translate_stream(audio_queue):
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    async with websockets.connect(WS_URL, extra_headers=headers) as ws:
        print("🎧 Connected to translation service")

        async def sender():
            while True:
                audio = await audio_queue.get()
                await ws.send(audio)

        async def receiver():
            async for msg in ws:
                data = json.loads(msg)
                if "translation" in data:
                    print("\n📝 SUBTITLE:", data["translation"])

        await asyncio.gather(sender(), receiver())
