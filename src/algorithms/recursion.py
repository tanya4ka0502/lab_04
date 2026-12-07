def fibonacci_iterative(n: int) -> int:
    """Вычисляет n-е число Фибоначчи итеративным способом.
    Args:
        n: Порядковый номер числа Фибоначчи.
    Returns:
        n-е число Фибоначчи."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n не может быть отрицательным")
    if n == 0:
        return 0
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_recursive(n: int) -> int:
    """Вычисляет n-е число Фибоначчи рекурсивным способом.
    Args:
        n: Порядковый номер числа Фибоначчи.
    Returns:
        n-е число Фибоначчи."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n не может быть отрицательным")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
