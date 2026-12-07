import csv
import pytest
from src.algorithms.benchmark import run_benchmark, save_results


def test_benchmark_returns_results():
    results = run_benchmark(
        sizes=[10, 20],
        repeats=2,
        seed=42,
    )
    assert len(results) == 20


def test_benchmark_result_fields():
    results = run_benchmark(
        sizes=[10],
        repeats=2,
        seed=42,
    )
    expected_fields = {
        "algorithm",
        "generator",
        "size",
        "repeats",
        "mean_seconds",
        "min_seconds",
        "max_seconds",
    }
    assert expected_fields == set(results[0].keys())


def test_benchmark_contains_all_algorithms():
    results = run_benchmark(
        sizes=[10],
        repeats=1,
    )
    algorithms = {item["algorithm"] for item in results}
    assert algorithms == {"bubble", "merge"}


def test_benchmark_contains_all_generators():
    results = run_benchmark(
        sizes=[10],
        repeats=1,
    )
    generators = {item["generator"] for item in results}
    assert generators == {
        "random",
        "sorted",
        "reversed",
        "nearly",
        "duplicates",
    }


def test_benchmark_rejects_zero_repeats():
    with pytest.raises(ValueError):
        run_benchmark(sizes=[10], repeats=0)


def test_benchmark_rejects_negative_size():
    with pytest.raises(ValueError):
        run_benchmark(sizes=[-10], repeats=1)


def test_save_results_creates_csv(tmp_path):
    results = run_benchmark(
        sizes=[10],
        repeats=1,
        seed=42,
    )
    output_file = tmp_path / "benchmark.csv"
    saved_path = save_results(
        results,
        filename=str(output_file),
    )
    assert saved_path.exists()
    with saved_path.open(
        "r",
        newline="",
        encoding="utf-8",
    ) as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 10
    assert "algorithm" in rows[0]
    assert "mean_seconds" in rows[0]
