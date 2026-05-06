from app.config import settings
from app.transcriber import SpanishTranscriber
import ctranslate2


def main():
    print("Verificando carga de Whisper con GPU...")
    transcriber = SpanishTranscriber(
        model_name=settings.whisper_model,
        device=settings.whisper_device,
        compute_type=settings.whisper_compute_type
    )
    print("Whisper cargó correctamente.")
    print(f"Modelo: {settings.whisper_model}")
    print(f"Device: {settings.whisper_device}")
    print(f"Compute type: {settings.whisper_compute_type}")
    print(f"\nCTranSlate2 version: {ctranslate2.__version__}")
    print(f"Dispositivos disponibles: {ctranslate2.get_supported_compute_types('cuda')}")


if __name__ == "__main__":
    main()