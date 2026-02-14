import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
from scipy.io.wavfile import write
import tempfile

# Load Whisper model once
model = WhisperModel("base", device="cpu", compute_type="int8")


def record_audio(duration=5, sample_rate=16000):
    print("Recording...")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1)
    sd.wait()
    return audio, sample_rate


def transcribe_audio(audio, sample_rate):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        write(f.name, sample_rate, audio)
        segments, _ = model.transcribe(f.name)

        transcript = ""
        for segment in segments:
            transcript += segment.text

    return transcript
