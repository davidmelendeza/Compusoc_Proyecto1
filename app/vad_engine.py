class SimpleVADController:
    def __init__(self, silence_seconds: float = 2.0):
        self.silence_seconds = silence_seconds

    def should_process_segment(self, transcript_text: str) -> bool:
        return bool(transcript_text and transcript_text.strip())