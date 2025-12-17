from openai import OpenAI
from app.core.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_MODEL,
    USE_LLM
)
import logging

_client = None

def get_client():
    global _client
    if not USE_LLM:
        return None

    if _client is None:
        _client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1"
        )
    return _client


def chat(prompt: str, system: str = "You are a pharma research assistant.") -> str:
    client = get_client()
    if not client:
        return ""

    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            extra_headers={
                "HTTP-Referer": "http://localhost",
                "X-Title": "InnovPharma AI"
            }
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        logging.warning(f"OpenRouter LLM failed, falling back: {e}")
        return ""
