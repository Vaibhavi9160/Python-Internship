from advanced_python_lib.core.decorators import memoize, retry, validate
from advanced_python_lib.exceptions import RetryError, ValidationError


@memoize
def fibonacci(n: int) -> int:
    """Calculate Fibonacci using memoization."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


@validate(lambda x: x > 0)
def square(number: int) -> int:
    """Return the square of a positive number."""
    return number * number


attempts = {"count": 0}


@retry(max_attempts=3, delay=0)
def unreliable_operation() -> str:
    """Example operation that fails before succeeding."""
    attempts["count"] += 1

    if attempts["count"] < 3:
        raise RuntimeError("Temporary failure")

    return "Operation succeeded"


if __name__ == "__main__":
    print("Fibonacci:", fibonacci(10))
    print("Square:", square(5))

    try:
        print(unreliable_operation())
    except RetryError as error:
        print("Retry failed:", error)

    try:
        square(-5)
    except ValidationError as error:
        print("Validation failed:", error)