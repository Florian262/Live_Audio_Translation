import sounddevice as sd
import numpy as np

SAMPLE_RATE = 16000
CHANNELS = 1
BLOCKSIZE = 1024


def get_loopback_device():
    devices = sd.query_devices()
    for i, dev in enumerate(devices):
        if "loopback" in dev["name"].lower():
            return i
    raise RuntimeError("Loopback device not found")


def audio_stream(callback):
    device = get_loopback_device()

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        device=device,
        channels=CHANNELS,
        dtype="int16",
        blocksize=BLOCKSIZE,
        callback=callback,
    ):
        while True:
            sd.sleep(1000)
