import json


def check_confidence(output: str, threshold: int = 90) -> bool:
    """Inspect a JSON string for a ``confidence`` field over the given threshold.

    Args:
        output: JSON-formatted text produced by the model.
        threshold: minimum acceptable confidence.

    Returns:
        ``True`` when ``confidence`` is present and greater than ``threshold``.
        If parsing fails the function returns ``False``.
    """

    try:
        data = json.loads(output)
        confidence = int(data.get("confidence", 0))
        return confidence > threshold
    except Exception:  # noqa: BLE001
        return False