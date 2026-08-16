import json
from typing import Any


def to_json(obj: Any, *, indent: int = 2) -> str:
    """Serialize a Python object to JSON."""
    return json.dumps(
        obj,
        default=lambda o: getattr(o, "__dict__", str(o)),
        indent=indent,
    )


def from_json(text: str) -> Any:
    """Deserialize JSON text into a Python object."""
    return json.loads(text)