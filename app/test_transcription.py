import sys
from faster_whisper import WhisperModel

AUDIO_FILE = "mic_test.wav"


def main():
    print("Loading Whisper model...")
    model = WhisperModel(
        "small",
        device="cuda",
        compute_type="float16"
    )

    print(f"Transcribing: {AUDIO_FILE}")
    segments, info = model.transcribe(
        AUDIO_FILE,
        language="es",
        vad_filter=True
    )

    print("\nDetected language:", info.language)
    print("Language probability:", info.language_probability)
    print("\nTranscript:\n")

    full_text = []
    for seg in segments:
        line = f"[{seg.start:.2f}s -> {seg.end:.2f}s] {seg.text}"
        print(line)
        full_text.append(seg.text)

    joined = " ".join(full_text).strip()
    print("\nFinal joined transcript:")
    print(joined if joined else "(empty transcript)")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Transcription test failed: {e}", file=sys.stderr)
        raise