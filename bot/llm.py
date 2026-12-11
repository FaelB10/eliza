"""
Interface avec le LLM — compatible Ollama ET LM Studio.
LM Studio expose une API compatible OpenAI sur localhost:1234.
Gère le fallback en cas d'erreur du modèle.
"""

from openai import AsyncOpenAI
from bot.config import LLM_BASE_URL, LLM_MODEL, SYSTEM_PROMPT


# Client OpenAI-compatible (fonctionne avec LM Studio et Ollama)
client = AsyncOpenAI(
    base_url=LLM_BASE_URL,
    api_key="lm-studio"  # LM Studio n'a pas besoin de clé, mais le SDK l'exige
)


async def ask_llm(history: list[dict], user_message: str) -> str:
    """
    Envoie le contexte conversationnel + nouveau message au LLM.
    Retourne la réponse textuelle ou un message d'erreur fallback.
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_message})

    try:
        response = await client.chat.completions.create(
            model=LLM_MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )
        return response.choices[0].message.content

    except Exception as e:
        error_msg = str(e)
        if "connection" in error_msg.lower() or "connect" in error_msg.lower():
            return (
                "**Service IA indisponible** — Impossible de contacter le serveur LLM.\n"
                "Verifie que LM Studio est lance avec le serveur actif sur `localhost:1234`."
            )
        return (
            f"**Erreur du modele IA** — Je n'ai pas pu generer de reponse.\n"
            f"Detail : `{error_msg[:200]}`"
        )
