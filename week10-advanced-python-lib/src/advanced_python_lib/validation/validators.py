import re


def is_email(value: str) -> bool:
    """Very small email validator."""
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", value))
