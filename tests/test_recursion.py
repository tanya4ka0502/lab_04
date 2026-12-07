import pytest
from src.algorithms.recursion import (
    fibonacci_iterative,
    fibonacci_recursive,
)


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (5, 5),
        (10, 55),
        (15, 610),
    ],
)
def test_fibonacci_iterative(n, expected):
    assert fibonacci_iterative(n) == expected


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (5, 5),
        (10, 55),
        (15, 610),
    ],
)
def test_fibonacci_recursive(n, expected):
    assert fibonacci_recursive(n) == expected


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive],
)
def test_fibonacci_negative_number(function):
    with pytest.raises(ValueError):
        function(-1)


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive],
)
@pytest.mark.parametrize(
    "value",
    [1.5, "5", None, True],
)
def test_fibonacci_invalid_type(function, value):
    with pytest.raises(TypeError):
        function(value)
