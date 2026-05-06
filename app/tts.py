from pathlib import Path
import shutil
import subprocess
import tempfile
import os

from loguru import logger

try:
    import winsound
except ImportError:
    winsound = None


class TTSOutput:
    def __init__(self, voice_model_path: str | None = None, output_dir: str | None = None):
        base_dir = Path(__file__).resolve().parent.parent

        self.voice_model = Path(voice_model_path) if voice_model_path else (base_dir / "tts" / "es_AR-daniela-high.onnx")
        self.voice_config = Path(str(self.voice_model) + ".json")
        self.output_dir = Path(output_dir) if output_dir else (base_dir / "tts_outputs")

        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.piper_exe = shutil.which("piper")

        if not self.piper_exe:
            raise FileNotFoundError(
                "No se encontró 'piper' en PATH. Activa tu entorno virtual y verifica con: where piper"
            )

        if not self.voice_model.exists():
            raise FileNotFoundError(f"No se encontró el modelo de voz: {self.voice_model}")

        if not self.voice_config.exists():
            raise FileNotFoundError(f"No se encontró el archivo de configuración: {self.voice_config}")

        logger.info(f"Piper encontrado en: {self.piper_exe}")
        logger.info(f"Modelo de voz cargado: {self.voice_model}")

    def speak(self, text: str):
        if not text or not text.strip():
            logger.warning("TTS recibió texto vacío. No se generará audio.")
            return

        clean_text = text.strip()

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False,
            dir=self.output_dir
        ) as tmp_file:
            output_wav = Path(tmp_file.name)

        cmd = [
            self.piper_exe,
            "--model",
            str(self.voice_model),
            "--output_file",
            str(output_wav),
        ]

        logger.info(f"[TTS] Generando audio para: {clean_text}")

        result = subprocess.run(
            cmd,
            input=clean_text,
            text=True,
            capture_output=True
        )

        if result.returncode != 0:
            logger.error("Piper devolvió error.")
            if result.stdout:
                logger.error(f"STDOUT: {result.stdout}")
            if result.stderr:
                logger.error(f"STDERR: {result.stderr}")
            raise RuntimeError("No se pudo sintetizar el audio con Piper.")

        logger.info(f"Audio generado en: {output_wav}")

        self._play_audio(output_wav)

    def _play_audio(self, wav_path: Path):
        logger.info(f"Reproduciendo audio: {wav_path}")

        if os.name == "nt" and winsound is not None:
            winsound.PlaySound(str(wav_path), winsound.SND_FILENAME)
            return

        ffplay = shutil.which("ffplay")
        if ffplay:
            subprocess.run(
                [ffplay, "-nodisp", "-autoexit", "-loglevel", "quiet", str(wav_path)],
                check=False
            )
            return

        aplay = shutil.which("aplay")
        if aplay:
            subprocess.run([aplay, str(wav_path)], check=False)
            return

        paplay = shutil.which("paplay")
        if paplay:
            subprocess.run([paplay, str(wav_path)], check=False)
            return

        logger.warning(
            f"No encontré un reproductor de audio disponible. El WAV sí fue generado en: {wav_path}"
        )