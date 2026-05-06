from app.config import settings
from app.transcriber import SpanishTranscriber


def main():
    print("Verificando carga de Whisper en CPU...")
    transcriber = SpanishTranscriber(
        model_name=settings.whisper_model,
        device=settings.whisper_device,
        compute_type=settings.whisper_compute_type
    )
    print("Whisper cargó correctamente.")
    print(f"Modelo: {settings.whisper_model}")
    print(f"Device: {settings.whisper_device}")
    print(f"Compute type: {settings.whisper_compute_type}")


if __name__ == "__main__":
    main()