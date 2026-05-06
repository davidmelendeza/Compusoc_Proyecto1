from faster_whisper import WhisperModel
from loguru import logger


class SpanishTranscriber:
    def __init__(self, model_name: str, device: str = "cpu", compute_type: str = "int8"):
        logger.info(f"Cargando Whisper model={model_name}, device={device}, compute_type={compute_type}")
        self.model = WhisperModel(model_name, device=device, compute_type=compute_type)

    def transcribe_file(self, audio_path: str) -> str:
        segments, info = self.model.transcribe(
            audio_path,
            language="es",
            vad_filter=False
        )

        text_parts = [segment.text.strip() for segment in segments if segment.text.strip()]
        full_text = " ".join(text_parts).strip()

        logger.info(
            f"Transcripción lista. "
            f"Idioma detectado={getattr(info, 'language', 'desconocido')} | "
            f"Prob={getattr(info, 'language_probability', 'desconocido')}"
        )

        return full_text