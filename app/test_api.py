import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = os.getenv("DEEPSEEK_API_URL")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash")


def main():
    if not DEEPSEEK_API_KEY:
        raise ValueError("Missing DEEPSEEK_API_KEY in .env")
    if not DEEPSEEK_API_URL:
        raise ValueError("Missing DEEPSEEK_API_URL in .env")

    payload = {
        "model": DEEPSEEK_MODEL,
        "messages": [
            {
                "role": "system",
                "content": "You are a concise assistant that always answers in Spanish."
            },
            {
                "role": "user",
                "content": "Responde solo con: API funcionando correctamente."
            }
        ],
        "stream": False
    }

    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        DEEPSEEK_API_URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    print("Status code:", response.status_code)
    print("Raw response:")
    print(response.text)

    response.raise_for_status()
    data = response.json()

    content = data["choices"][0]["message"]["content"]
    print("\nParsed model response:")
    print(content)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"API test failed: {e}", file=sys.stderr)
        raise