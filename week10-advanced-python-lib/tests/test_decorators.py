import pytest

from advanced_python_lib.core.decorators import (
    memoize,
    retry,
    timer,
    validate,
)
from advanced_python_lib.exceptions import RetryError, ValidationError


def test_memoize_simple():
    calls = {"n": 0}

    @memoize
    def f(x: int) -> int:
        calls["n"] += 1
        return x * 2

    assert f(2) == 4
    assert f(2) == 4
    assert calls["n"] == 1


def test_memoize_different_arguments():
    calls = {"n": 0}

    @memoize
    def add(a: int, b: int) -> int:
        calls["n"] += 1
        return a + b

    assert add(2, 3) == 5
    assert add(2, 3) == 5
    assert add(5, 5) == 10
    assert calls["n"] == 2


def test_retry_success_after_failures():
    calls = {"n": 0}

    @retry(max_attempts=3, delay=0)
    def unstable_function() -> str:
        calls["n"] += 1

        if calls["n"] < 3:
            raise RuntimeError("Temporary failure")

        return "success"

    assert unstable_function() == "success"
    assert calls["n"] == 3


def test_retry_raises_retry_error():
    calls = {"n": 0}

    @retry(max_attempts=3, delay=0)
    def failing_function() -> None:
        calls["n"] += 1
        raise RuntimeError("Failure")

    with pytest.raises(RetryError):
        failing_function()

    assert calls["n"] == 3


def test_retry_invalid_configuration():
    with pytest.raises(ValueError):
        retry(max_attempts=0)

    with pytest.raises(ValueError):
        retry(delay=-1)

    with pytest.raises(ValueError):
        retry(backoff=0)


def test_timer_returns_original_result(capsys):
    @timer
    def calculate() -> int:
        return 42

    result = calculate()

    assert result == 42

    captured = capsys.readouterr()

    assert "calculate executed in" in captured.out


def test_validate_success():
    @validate(lambda x: x > 0)
    def square(x: int) -> int:
        return x * x

    assert square(5) == 25


def test_validate_failure():
    @validate(lambda x: x > 0)
    def square(x: int) -> int:
        return x * x

    with pytest.raises(ValidationError):
        square(-5)
