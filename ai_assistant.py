"""
Notarius-SI: AI Legal Assistant Module
Supports OpenAI API and OpenAI-compatible local LLM endpoints (e.g., Ollama).
"""

import os
from openai import AsyncOpenAI

SYSTEM_PROMPT = (
    "You are Notarius-SI, an expert legal and notarial assistant specializing in "
    "the legislation of the Republic of Uzbekistan (Law on Notariat, Civil Code, "
    "Tax Code, and Law on State Duties). Provide concise, accurate, and structured "
    "guidance in Uzbek or Russian based on the user's language. Always remind users "
    "to verify final legal actions with a licensed notary."
)


async def ask_legal_ai(question: str, model: str | None = None) -> str:
    """
    Send a legal/notarial question to the configured LLM and return the response.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL")  # Optional: e.g., http://localhost:11434/v1 for Ollama
    selected_model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    if not api_key and not base_url:
        return (
            "AI moduli sozlanmagan. Ishlatish uchun OPENAI_API_KEY yoki "
            "lokal OPENAI_BASE_URL muhit o'zgaruvchisini kiriting."
        )

    client = AsyncOpenAI(api_key=api_key or "local-key", base_url=base_url)

    response = await client.chat.completions.create(
        model=selected_model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or "Javob olinmadi."
