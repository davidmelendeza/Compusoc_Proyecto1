from collections import deque
from datetime import datetime


class ConversationMemory:
    def __init__(self, max_turns: int = 12):
        self.turns = deque(maxlen=max_turns)

    def add_turn(self, speaker: str, text: str):
        self.turns.append({
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "speaker": speaker,
            "text": text.strip()
        })

    def get_recent_transcript(self) -> str:
        lines = []
        for turn in self.turns:
            lines.append(f"[{turn['timestamp']}] {turn['speaker']}: {turn['text']}")
        return "\n".join(lines)