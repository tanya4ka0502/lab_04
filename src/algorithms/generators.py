from __future__ import annotations
import random


def _validate_size(size: int) -> None:
    """Проверяет корректность размера набора."""
    if isinstance(size, bool) or not isinstance(size, int):
        raise TypeError("Размер набора должен быть целым числом")
    if size < 0:
        raise ValueError("Размер набора не может быть отрицательным")


def _generate_values(
    size: int,
    min_value: int,
    max_value: int,
    seed: int | None,
) -> list[int]:
    """Создаёт случайный список целых чисел."""
    _validate_size(size)
    if min_value > max_value:
        raise ValueError("min_value не может быть больше max_value")
    rng = random.Random(seed)
    return [rng.randint(min_value, max_value) for _ in range(size)]


def generate_random(
    size: int,
    min_value: int = -1000,
    max_value: int = 1000,
    seed: int | None = None,
) -> list[int]:
    """Создаёт случайный набор чисел."""
    return _generate_values(size, min_value, max_value, seed)


def generate_sorted(
    size: int,
    min_value: int = -1000,
    max_value: int = 1000,
    seed: int | None = None,
) -> list[int]:
    """Создаёт случайный отсортированный набор."""
    values = _generate_values(size, min_value, max_value, seed)
    return sorted(values)


def generate_reversed(
    size: int,
    min_value: int = -1000,
    max_value: int = 1000,
    seed: int | None = None,
) -> list[int]:
    """Создаёт набор в обратном порядке."""
    values = _generate_values(size, min_value, max_value, seed)
    return sorted(values, reverse=True)


def generate_nearly_sorted(
    size: int,
    min_value: int = -1000,
    max_value: int = 1000,
    seed: int | None = None,
) -> list[int]:
    """Создаёт почти отсортированный набор."""
    values = sorted(_generate_values(size, min_value, max_value, seed))
    rng = random.Random(seed)
    if size > 1:
        swaps = max(1, size // 10)
        for _ in range(swaps):
            i, j = rng.sample(range(size), 2)
            values[i], values[j] = values[j], values[i]
    return values


def generate_duplicates(
    size: int,
    min_value: int = -1000,
    max_value: int = 1000,
    seed: int | None = None,
) -> list[int]:
    """Создаёт набор с большим количеством дубликатов."""
    _validate_size(size)
    if min_value > max_value:
        raise ValueError("min_value не может быть больше max_value")
    if size == 0:
        return []
    rng = random.Random(seed)
    unique_count = min(
        max_value - min_value + 1,
        max(1, size // 10),
    )
    possible_values = list(range(min_value, min_value + unique_count))
    return [rng.choice(possible_values) for _ in range(size)]
