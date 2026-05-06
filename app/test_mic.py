import queue
import sys
import sounddevice as sd
import soundfile as sf

SAMPLE_RATE = 16000
CHANNELS = 1
DURATION_SEC = 5
OUTPUT_FILE = "mic_test.wav"


def main():
    print("Dispositivos:")
    print(sd.query_devices())

    print("\nLa grabación comienza en 2 segundos.")
    sd.sleep(2000)

    print(f"Grabando {DURATION_SEC} segundos...")
    audio = sd.rec(
        int(DURATION_SEC * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32"
    )
    sd.wait()

    sf.write(OUTPUT_FILE, audio, SAMPLE_RATE)
    print(f"\nListo. Audio guardado en: {OUTPUT_FILE}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        raise