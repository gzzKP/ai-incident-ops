from typing import Any

from .llm import chat


def root_cause(description: str) -> str:
    """Prompt the LLM to suggest a probable root cause for an incident.

    The response is expected to be a JSON‑formatted string with keys
    ``root_cause``, ``confidence`` and ``recommended_action``. No automatic
    validation is performed.

    Args:
        description: Narrative text describing the incident.

    Returns:
        Raw text reply from the language model.
    """

    prompt = f"""
Identify the most probable root cause.

Incident:
{description}

Return JSON:

{{
"root_cause":"",
"confidence":0,
"recommended_action":""
}}
"""

    return chat(prompt)