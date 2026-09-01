import functools
import time
from collections.abc import Callable
from typing import Any, ParamSpec, TypeVar

from advanced_python_lib.exceptions import RetryError, ValidationError

P = ParamSpec("P")
T = TypeVar("T")


def retry(
    max_attempts: int = 3,
    delay: float = 0.1,
    backoff: float = 2.0,
) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Retry a function when it raises an exception."""

    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    if delay < 0:
        raise ValueError("delay cannot be negative")

    if backoff < 1:
        raise ValueError("backoff must be at least 1")

    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            current_delay = delay
            last_exception: Exception | None = None

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc

                    if attempt == max_attempts:
                        raise RetryError(
                            f"{func.__name__} failed after " f"{max_attempts} attempts"
                        ) from exc

                    time.sleep(current_delay)
                    current_delay *= backoff

            raise RetryError(f"{func.__name__} failed") from last_exception

        return wrapper

    return decorator


def memoize(
    fn: Callable[P, T],
) -> Callable[P, T]:
    """Cache function results based on arguments."""

    cache: dict[Any, T] = {}

    @functools.wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        try:
            key = (args, tuple(sorted(kwargs.items())))

            if key in cache:
                return cache[key]

            result = fn(*args, **kwargs)
            cache[key] = result
            return result

        except TypeError as exc:
            raise TypeError(
                "Function arguments must be hashable for memoization"
            ) from exc

    return wrapper


def timer(
    func: Callable[P, T],
) -> Callable[P, T]:
    """Measure and print the execution time of a function."""

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        start = time.perf_counter()

        result = func(*args, **kwargs)

        elapsed = time.perf_counter() - start

        print(f"{func.__name__} executed in " f"{elapsed:.6f} seconds")

        return result

    return wrapper


def validate(
    validator: Callable[..., bool],
) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Validate function arguments before executing the function."""

    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            if not validator(*args, **kwargs):
                raise ValidationError(f"Validation failed for {func.__name__}")

            return func(*args, **kwargs)

        return wrapper

    return decorator
