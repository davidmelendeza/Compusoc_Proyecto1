from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()


class Settings(BaseModel):
    deepseek_api_key: str = os.getenv("DEEPSEEK_API_KEY", "")
    deepseek_api_url: str = os.getenv("DEEPSEEK_API_URL", "")
    deepseek_model: str = os.getenv("DEEPSEEK_MODEL", "")

    whisper_model: str = os.getenv("WHISPER_MODEL", "small")
    whisper_device: str = os.getenv("WHISPER_DEVICE", "cpu")
    whisper_compute_type: str = os.getenv("WHISPER_COMPUTE_TYPE", "int8")

    max_transcript_turns: int = int(os.getenv("MAX_TRANSCRIPT_TURNS", "12"))
    max_response_sentences: int = int(os.getenv("MAX_RESPONSE_SENTENCES", "2"))
    agent_name: str = os.getenv("AGENT_NAME", "Nova")
    language: str = os.getenv("LANGUAGE", "es")

    sample_rate: int = int(os.getenv("SAMPLE_RATE", "16000"))
    channels: int = int(os.getenv("CHANNELS", "1"))
    chunk_seconds: float = float(os.getenv("CHUNK_SECONDS", "5"))
    silence_rms_threshold: float = float(os.getenv("SILENCE_RMS_THRESHOLD", "0.01"))
    input_device_index: str = os.getenv("INPUT_DEVICE_INDEX", "")


settings = Settings()