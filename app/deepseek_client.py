import requests
from loguru import logger


class DeepSeekClient:
    def __init__(self, api_key: str, api_url: str, model: str):
        self.api_key = api_key
        self.api_url = api_url
        self.model = model

    def generate(self, prompt: str) -> str:
        if not self.api_key or not self.api_url or not self.model:
            raise ValueError("Faltan variables DEEPSEEK_API_KEY, DEEPSEEK_API_URL o DEEPSEEK_MODEL")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7
        }

        logger.info("Enviando solicitud al modelo remoto")
        response = requests.post(self.api_url, headers=headers, json=payload, timeout=120)
        response.raise_for_status()

        data = response.json()

        try:
            return data["choices"][0]["message"]["content"].strip()
        except Exception:
            return str(data).strip()