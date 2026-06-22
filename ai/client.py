import os
import requests

API_KEY = os.getenv("OPENROUTER_API_KEY")

URL = "https://openrouter.ai/api/v1/chat/completions"

def call_ai(prompt: str) -> str:
    if not API_KEY:
        return "ERROR: API key not found in environment variables"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "openrouter/owl-alpha",
        "messages": [
            {
                "role": "system",
                "content": "You are a senior SRE engineer analyzing system logs."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(URL, headers=headers, json=data)

    if response.status_code != 200:
        return f"AI ERROR: {response.text}"

    return response.json()["choices"][0]["message"]["content"]