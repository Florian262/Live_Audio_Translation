import asyncio
import queue
import numpy as np
from audio_capture import audio_stream
from translator_client import translate_stream

audio_queue = asyncio.Queue()


def audio_callback(indata, frames, time, status):
    if status:
        print(status)
    audio_bytes = indata.tobytes()
    asyncio.run_coroutine_threadsafe(audio_queue.put(audio_bytes), loop)


async def main():
    global loop
    loop = asyncio.get_running_loop()

    import threading
    t = threading.Thread(target=audio_stream, args=(audio_callback,), daemon=True)
    t.start()

    await translate_stream(audio_queue)


if __name__ == "__main__":
    asyncio.run(main())
