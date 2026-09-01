import csv
import json
from collections.abc import Callable, Generator, Iterable, Iterator
from pathlib import Path
from typing import Any, TypeVar

T = TypeVar("T")


def pipeline(
    *funcs: Callable[[Any], Any],
) -> Callable[[Iterable[T]], Generator[Any, None, None]]:
    """Create a lazy generator pipeline."""

    def _runner(iterable: Iterable[T]) -> Generator[Any, None, None]:
        for item in iterable:
            value: Any = item

            for function in funcs:
                value = function(value)

            yield value

    return _runner


class DataPipeline:
    """Generator-based pipeline for processing large files."""

    def __init__(self) -> None:
        self.processors: list[Callable[[dict[str, Any]], dict[str, Any]]] = []

    def add_processor(
        self,
        processor: Callable[[dict[str, Any]], dict[str, Any]],
    ) -> "DataPipeline":
        """Add a processor to the pipeline."""
        self.processors.append(processor)
        return self

    def process_file(
        self,
        filepath: str,
    ) -> Iterator[dict[str, Any]]:
        """Process a CSV, JSONL, or TXT file lazily."""

        path = Path(filepath)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")

        if path.suffix.lower() == ".csv":
            yield from self._read_csv(path)
        elif path.suffix.lower() == ".jsonl":
            yield from self._read_jsonl(path)
        elif path.suffix.lower() == ".txt":
            yield from self._read_text(path)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")

    def _apply_processors(
        self,
        data: dict[str, Any],
    ) -> dict[str, Any]:
        """Apply all registered processors to a record."""

        result = data

        for processor in self.processors:
            result = processor(result)

        return result

    def _read_csv(
        self,
        path: Path,
    ) -> Iterator[dict[str, Any]]:
        """Read a CSV file one row at a time."""

        with path.open(
            "r",
            encoding="utf-8",
            newline="",
        ) as file:
            reader = csv.DictReader(file)

            for row in reader:
                data = dict(row)
                yield self._apply_processors(data)

    def _read_jsonl(
        self,
        path: Path,
    ) -> Iterator[dict[str, Any]]:
        """Read a JSON Lines file one line at a time."""

        with path.open(
            "r",
            encoding="utf-8",
        ) as file:
            for line in file:
                if not line.strip():
                    continue

                try:
                    data = json.loads(line)

                    if not isinstance(data, dict):
                        continue

                    yield self._apply_processors(data)

                except json.JSONDecodeError:
                    continue

    def _read_text(
        self,
        path: Path,
    ) -> Iterator[dict[str, Any]]:
        """Read a text file one line at a time."""

        with path.open(
            "r",
            encoding="utf-8",
        ) as file:
            for line_number, line in enumerate(
                file,
                start=1,
            ):
                data = {
                    "line_number": line_number,
                    "content": line.strip(),
                }

                yield self._apply_processors(data)


def batch_generator(
    iterable: Iterable[T],
    batch_size: int = 1000,
) -> Generator[list[T], None, None]:
    """Yield items from an iterable in batches."""

    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero")

    batch: list[T] = []

    for item in iterable:
        batch.append(item)

        if len(batch) >= batch_size:
            yield batch
            batch = []

    if batch:
        yield batch


def fibonacci_generator() -> Generator[int, None, None]:
    """Generate Fibonacci numbers indefinitely."""

    first = 0
    second = 1

    while True:
        yield first
        first, second = second, first + second
