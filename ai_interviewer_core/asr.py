import sounddevice as sd
from faster_whisper import WhisperModel
import numpy as np

model = WhisperModel("small", device="cpu", compute_type="int8")

SAMPLE_RATE = 16000


def record_and_transcribe(duration=6):
    print("Listening...")
    audio = sd.rec(int(duration * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1)
    sd.wait()

    audio = audio.flatten()

    segments, _ = model.transcribe(audio, language="en", beam_size=5)

    text = ""
    for segment in segments:
        text += segment.text

    return text.strip()
