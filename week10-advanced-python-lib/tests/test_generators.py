from pathlib import Path

import pytest

from advanced_python_lib.core.generators import (
    DataPipeline,
    batch_generator,
    fibonacci_generator,
    pipeline,
)


def test_pipeline():
    double = lambda x: x * 2
    add_one = lambda x: x + 1

    process = pipeline(double, add_one)

    assert list(process([1, 2, 3])) == [3, 5, 7]


def test_pipeline_is_lazy():
    calls = {"count": 0}

    def process_item(x: int) -> int:
        calls["count"] += 1
        return x * 2

    process = pipeline(process_item)

    result = process(range(5))

    assert calls["count"] == 0
    assert next(result) == 0
    assert calls["count"] == 1


def test_batch_generator():
    result = list(batch_generator(range(7), batch_size=3))

    assert result == [
        [0, 1, 2],
        [3, 4, 5],
        [6],
    ]


def test_batch_generator_exact_batches():
    result = list(batch_generator(range(6), batch_size=3))

    assert result == [
        [0, 1, 2],
        [3, 4, 5],
    ]


def test_batch_generator_invalid_size():
    with pytest.raises(ValueError):
        list(batch_generator(range(5), batch_size=0))


def test_fibonacci_generator():
    fibonacci = fibonacci_generator()

    result = [next(fibonacci) for _ in range(8)]

    assert result == [0, 1, 1, 2, 3, 5, 8, 13]


def test_data_pipeline_csv(tmp_path: Path):
    file = tmp_path / "data.csv"

    file.write_text(
        "name,age\n"
        "Alice,20\n"
        "Bob,25\n",
        encoding="utf-8",
    )

    data_pipeline = DataPipeline()

    result = list(data_pipeline.process_file(str(file)))

    assert result == [
        {"name": "Alice", "age": "20"},
        {"name": "Bob", "age": "25"},
    ]


def test_data_pipeline_processor(tmp_path: Path):
    file = tmp_path / "data.csv"

    file.write_text(
        "name,age\n"
        "Alice,20\n",
        encoding="utf-8",
    )

    data_pipeline = DataPipeline()

    data_pipeline.add_processor(
        lambda data: {
            **data,
            "age": int(data["age"]) + 1,
        }
    )

    result = list(data_pipeline.process_file(str(file)))

    assert result == [
        {"name": "Alice", "age": 21},
    ]


def test_data_pipeline_jsonl(tmp_path: Path):
    file = tmp_path / "data.jsonl"

    file.write_text(
        '{"name": "Alice", "age": 20}\n'
        '{"name": "Bob", "age": 25}\n',
        encoding="utf-8",
    )

    data_pipeline = DataPipeline()

    result = list(data_pipeline.process_file(str(file)))

    assert result == [
        {"name": "Alice", "age": 20},
        {"name": "Bob", "age": 25},
    ]


def test_data_pipeline_jsonl_skips_invalid_lines(tmp_path: Path):
    file = tmp_path / "data.jsonl"

    file.write_text(
        '{"name": "Alice"}\n'
        "this is not valid json\n"
        '{"name": "Bob"}\n',
        encoding="utf-8",
    )

    data_pipeline = DataPipeline()

    result = list(data_pipeline.process_file(str(file)))

    assert result == [
        {"name": "Alice"},
        {"name": "Bob"},
    ]


def test_data_pipeline_text(tmp_path: Path):
    file = tmp_path / "data.txt"

    file.write_text(
        "First line\n"
        "Second line\n"
        "Third line\n",
        encoding="utf-8",
    )

    data_pipeline = DataPipeline()

    result = list(data_pipeline.process_file(str(file)))

    assert result == [
        {"line_number": 1, "content": "First line"},
        {"line_number": 2, "content": "Second line"},
        {"line_number": 3, "content": "Third line"},
    ]


def test_data_pipeline_missing_file():
    data_pipeline = DataPipeline()

    with pytest.raises(FileNotFoundError):
        list(data_pipeline.process_file("does_not_exist.csv"))


def test_data_pipeline_unsupported_file(tmp_path: Path):
    file = tmp_path / "data.xml"
    file.write_text("<data></data>", encoding="utf-8")

    data_pipeline = DataPipeline()

    with pytest.raises(ValueError):
        list(data_pipeline.process_file(str(file)))


def test_data_pipeline_empty_jsonl(tmp_path: Path):
    file = tmp_path / "data.jsonl"

    file.write_text(
        '\n'
        '{"name": "Alice"}\n'
        '\n',
        encoding="utf-8",
    )

    data_pipeline = DataPipeline()

    result = list(data_pipeline.process_file(str(file)))

    assert result == [
        {"name": "Alice"},
    ]