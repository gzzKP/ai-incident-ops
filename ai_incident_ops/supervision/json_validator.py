import json


def validate_json(text: str) -> bool:
    """Return ``True`` if ``text`` can be parsed as JSON.

    This helper is intentionally small and permissive; it simply attempts to
    decode with the standard library and swallows any exceptions.

    Args:
        text: string to validate.

    Returns:
        ``True`` when parsing succeeds, otherwise ``False``.
    """

    try:
        json.loads(text)
        return True
    except Exception:  # noqa: BLE001
        return False