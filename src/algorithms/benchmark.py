from __future__ import annotations
import csv
import time
from pathlib import Path
from statistics import mean
from src.algorithms.sorting import bubble_sort, merge_sort
from src.algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
)

GENERATORS = {
    "random": generate_random,
    "sorted": generate_sorted,
    "reversed": generate_reversed,
    "nearly": generate_nearly_sorted,
    "duplicates": generate_duplicates,
}
SORTING_ALGORITHMS = {
    "bubble": bubble_sort,
    "merge": merge_sort,
}
DEFAULT_SIZES = [100, 1000, 10000]
DEFAULT_REPEATS = 5


def run_benchmark(
    sizes: list[int] | None = None,
    repeats: int = DEFAULT_REPEATS,
    seed: int = 42,
) -> list[dict]:
    """Запускает сравнительное тестирование алгоритмов сортировки."""
    if sizes is None:
        sizes = DEFAULT_SIZES.copy()
    if repeats <= 0:
        raise ValueError("Количество повторений должно быть положительным")
    if any(size < 0 for size in sizes):
        raise ValueError("Размер набора не может быть отрицательным")
    results = []
    for size in sizes:
        for generator_name, generator in GENERATORS.items():
            data = generator(size=size, seed=seed)
            for algorithm_name, algorithm in SORTING_ALGORITHMS.items():
                expected = sorted(data)
                times = []
                for _ in range(repeats):
                    start = time.perf_counter()
                    result = algorithm(data)
                    elapsed = time.perf_counter() - start
                    if result != expected:
                        raise AssertionError(f"Ошибка сортировки: {algorithm_name}")
                    times.append(elapsed)
                results.append(
                    {
                        "algorithm": algorithm_name,
                        "generator": generator_name,
                        "size": size,
                        "repeats": repeats,
                        "mean_seconds": mean(times),
                        "min_seconds": min(times),
                        "max_seconds": max(times),
                    }
                )
    return results


def save_results(
    results: list[dict],
    filename: str = "results/benchmark.csv",
) -> Path:
    """Сохраняет результаты Benchmark в CSV."""
    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "algorithm",
        "generator",
        "size",
        "repeats",
        "mean_seconds",
        "min_seconds",
        "max_seconds",
    ]
    with output_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    return output_path
