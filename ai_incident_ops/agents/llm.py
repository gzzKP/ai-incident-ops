import ollama
from typing import Dict, Any

from ai_incident_ops.config import LLM_MODEL


def chat(prompt: str, model: str | None = None) -> str:
    """Send a prompt to the chosen LLM and return the text portion of the reply.

    The default model is loaded from :data:`config.LLM_MODEL`, which can be
    overridden for testing or experimentation.

    Args:
        prompt: The text to send as the user's message.
        model: The name of the ollama model to query. Uses the config default if
            ``None``.

    Returns:
        The assistant's text response.
    """

    if model is None:
        model = LLM_MODEL

    response: Dict[str, Any] = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )

    # the exact structure may vary depending on the ollama SDK version
    return response.get("message", {}).get("content", "")
