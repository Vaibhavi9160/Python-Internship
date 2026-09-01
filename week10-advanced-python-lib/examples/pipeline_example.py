from advanced_python_lib.core.generators import (
    batch_generator,
    fibonacci_generator,
    pipeline,
)


def add_one(value: int) -> int:
    return value + 1


def double(value: int) -> int:
    return value * 2


if __name__ == "__main__":
    # Lazy processing pipeline
    process = pipeline(add_one, double)

    print("Pipeline result:")
    print(list(process([1, 2, 3])))

    # Batch processing
    print("\nBatches:")
    print(list(batch_generator(range(10), batch_size=3)))

    # Lazy Fibonacci generator
    print("\nFirst 10 Fibonacci numbers:")

    fibonacci = fibonacci_generator()

    for _ in range(10):
        print(next(fibonacci), end=" ")

    print()