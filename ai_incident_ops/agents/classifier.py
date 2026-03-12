from typing import Any

from .llm import chat


def classify_incident(description: str) -> str:
    """Ask the language model to classify an incident description.

    The function crafts a prompt instructing the model to choose one of the
    predetermined categories and to return a JSON object. The raw string
    returned by the LLM is not validated here; callers may run
    ``supervision.json_validator.validate_json`` if necessary.

    Args:
        description: Free‑form text describing the incident.

    Returns:
        The text payload produced by the LLM (should be JSON formatted).
    """

    prompt = f"""
You are an industrial reliability engineer.

Classify the incident into one category:

Mechanical Failure
Electrical Failure
Process Deviation
Human Error
Sensor Fault

Incident:
{description}

Return JSON:

{{"classification":""}}
"""

    return chat(prompt)
