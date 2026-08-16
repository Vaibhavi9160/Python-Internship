import time

from advanced_python_lib.core.decorators import memoize
from advanced_python_lib.core.generators import batch_generator, pipeline


def benchmark_function(func, *args, iterations=1000):
    """Measure average execution time of a function."""
    start = time.perf_counter()

    for _ in range(iterations):
        func(*args)

    elapsed = time.perf_counter() - start
    average = elapsed / iterations

    return elapsed, average


def normal_processing(data):
    """Process data using a normal list comprehension."""
    return [x * 2 for x in data]


def generator_processing(data):
    """Process data using the generator pipeline."""
    process = pipeline(lambda x: x * 2)
    return list(process(data))


def fibonacci(n):
    """Calculate Fibonacci recursively."""
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


@memoize
def fibonacci_memoized(n):
    """Calculate Fibonacci using memoization."""
    if n <= 1:
        return n

    return fibonacci_memoized(n - 1) + fibonacci_memoized(n - 2)


def run():
    """Run all benchmarks."""

    data = list(range(10_000))

    print("=" * 60)
    print("ADVANCED PYTHON LIBRARY BENCHMARKS")
    print("=" * 60)

    # Normal list processing
    normal_time, normal_average = benchmark_function(
        normal_processing,
        data,
        iterations=100,
    )

    print("\n1. Normal list processing")
    print(f"Total time:   {normal_time:.6f} seconds")
    print(f"Average time: {normal_average:.8f} seconds")

    # Generator processing
    generator_time, generator_average = benchmark_function(
        generator_processing,
        data,
        iterations=100,
    )

    print("\n2. Generator pipeline")
    print(f"Total time:   {generator_time:.6f} seconds")
    print(f"Average time: {generator_average:.8f} seconds")

    # Batch processing
    batch_time, batch_average = benchmark_function(
        lambda values: list(batch_generator(values, batch_size=1000)),
        data,
        iterations=100,
    )

    print("\n3. Batch generator")
    print(f"Total time:   {batch_time:.6f} seconds")
    print(f"Average time: {batch_average:.8f} seconds")

    # Fibonacci comparison
    print("\n4. Fibonacci comparison")

    start = time.perf_counter()
    fibonacci(30)
    normal_fib_time = time.perf_counter() - start

    start = time.perf_counter()
    fibonacci_memoized(30)
    memoized_fib_time = time.perf_counter() - start

    print(f"Normal Fibonacci:    {normal_fib_time:.6f} seconds")
    print(f"Memoized Fibonacci:  {memoized_fib_time:.6f} seconds")

    if memoized_fib_time > 0:
        speedup = normal_fib_time / memoized_fib_time
        print(f"Memoization speedup:  {speedup:.2f}x")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    run()