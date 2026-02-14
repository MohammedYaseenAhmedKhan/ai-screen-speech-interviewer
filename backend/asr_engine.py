import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
CHUNK_DURATION = 5

model = WhisperModel("small", device="cpu", compute_type="int8")


def transcribe_chunk():
    try:
        audio = sd.rec(
            int(CHUNK_DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1
        )
        sd.wait()

        audio = audio.flatten()

        segments, _ = model.transcribe(audio, language="en", beam_size=5)

        text = ""
        for segment in segments:
            text += segment.text

        return text.strip()

    except Exception as e:
        print("ASR Error:", e)
        return ""
