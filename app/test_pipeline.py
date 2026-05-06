import os
import sys
import requests
import sounddevice as sd
import soundfile as sf
from dotenv import load_dotenv
from faster_whisper import WhisperModel

load_dotenv()

SAMPLE_RATE = 16000
CHANNELS = 1
DURATION_SEC = 6
AUDIO_FILE = "pipeline_test.wav"

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = os.getenv("DEEPSEEK_API_URL")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash")


def record_audio():
    print("Speak in Spanish. Recording starts in 2 seconds...")
    sd.sleep(2000)
    

    audio = sd.rec(
        int(DURATION_SEC * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32"
    )
    sd.wait()
    sf.write(AUDIO_FILE, audio, SAMPLE_RATE)
    print(f"Audio saved as {AUDIO_FILE}")


def transcribe_audio():
    print("Loading Whisper...")
    model = WhisperModel(
        "small",
        device="cuda",
        compute_type="float16"
    )

    print("Transcribing audio...")
    segments, info = model.transcribe(
        AUDIO_FILE,
        language="es",
        vad_filter=True
    )

    parts = [seg.text.strip() for seg in segments if seg.text.strip()]
    transcript = " ".join(parts).strip()

    print("\nDetected language:", info.language)
    print("Transcript:")
    print(transcript if transcript else "(empty transcript)")

    return transcript


def call_deepseek(user_text: str):
    if not DEEPSEEK_API_KEY:
        raise ValueError("Missing DEEPSEEK_API_KEY in .env")
    if not DEEPSEEK_API_URL:
        raise ValueError("Missing DEEPSEEK_API_URL in .env")

    payload = {
        "model": DEEPSEEK_MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Eres un copiloto de vodcast. "
                    "Responde siempre en español, de forma breve, natural y conversacional."
                )
            },
            {
                "role": "user",
                "content": user_text
            }
        ],
        "stream": False
    }

    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        DEEPSEEK_API_URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    print("\nAPI status code:", response.status_code)
    response.raise_for_status()

    data = response.json()
    return data["choices"][0]["message"]["content"]


def main():
    record_audio()

    transcript = transcribe_audio()
    if not transcript:
        print("\nNo speech was transcribed. Try speaking louder or closer to the mic.")
        return

    reply = call_deepseek(transcript)

    print("\nModel reply:")
    print(reply)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Pipeline test failed: {e}", file=sys.stderr)
        raise