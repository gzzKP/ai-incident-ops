from typing import Any


def detect_hallucination(input_text: str, output_text: str) -> bool:
    """Naïve check that flags outputs containing many words not present in the input.

    Args:
        input_text: original incident description or prompt text.
        output_text: text produced by the model.

    Returns:
        ``True`` if the output seems to include a large number of unrelated
        words (currently a threshold of 15 unique extra words).
    """

    input_words = set(input_text.lower().split())
    output_words = set(output_text.lower().split())

    extra = output_words - input_words

    return len(extra) > 15