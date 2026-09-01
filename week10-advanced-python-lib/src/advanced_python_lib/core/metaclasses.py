from typing import Any, TypeVar


T = TypeVar("T")


class SingletonMeta(type):
    _instances: dict[type[Any], Any] = {}

    def __call__(
        cls,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)

        return cls._instances[cls]