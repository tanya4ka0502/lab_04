import pytest
from src.algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
)

GENERATORS = [
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
]


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_returns_correct_size(generator):
    result = generator(size=20, seed=42)
    assert len(result) == 20


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_returns_integers(generator):
    result = generator(size=20, seed=42)
    assert all(type(value) is int for value in result)


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_respects_value_range(generator):
    result = generator(
        size=100,
        min_value=-10,
        max_value=10,
        seed=42,
    )
    assert all(-10 <= value <= 10 for value in result)


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_reproducibility(generator):
    first = generator(size=30, seed=123)
    second = generator(size=30, seed=123)
    assert first == second


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_empty_list(generator):
    assert generator(size=0, seed=42) == []


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_negative_size(generator):
    with pytest.raises(ValueError):
        generator(size=-1)


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_invalid_range(generator):
    with pytest.raises(ValueError):
        generator(size=10, min_value=100, max_value=0)


def test_sorted_generator_order():
    result = generate_sorted(size=50, seed=42)
    assert result == sorted(result)


def test_reversed_generator_order():
    result = generate_reversed(size=50, seed=42)
    assert result == sorted(result, reverse=True)


def test_nearly_sorted_generator_returns_all_values():
    result = generate_nearly_sorted(size=50, seed=42)
    assert sorted(result) == sorted(generate_random(size=50, seed=42))


def test_duplicates_generator_uses_repeated_values():
    result = generate_duplicates(size=100, seed=42)
    assert len(set(result)) < len(result)
