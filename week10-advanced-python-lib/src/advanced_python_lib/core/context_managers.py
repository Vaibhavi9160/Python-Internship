import os
from collections.abc import Generator
from contextlib import contextmanager


@contextmanager
def temp_chdir(path: str) -> Generator[None, None, None]:
    """Temporarily change the working directory."""
    previous_directory = os.getcwd()
    os.chdir(path)

    try:
        yield
    finally:
        os.chdir(previous_directory)