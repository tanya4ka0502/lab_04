def _validate_input(data: list[int]) -> None:
    """Проверяет корректность входного списка."""
    if not isinstance(data, list):
        raise TypeError("Входные данные должны быть списком")
    if any(isinstance(value, bool) or not isinstance(value, int) for value in data):
        raise TypeError("Список должен содержать только целые числа")


def bubble_sort(data: list[int]) -> list[int]:
    """Сортирует список методом пузырька."""
    _validate_input(data)
    result = data.copy()
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = (
                    result[j + 1],
                    result[j],
                )
                swapped = True
        if not swapped:
            break
    return result


def merge_sort(data: list[int]) -> list[int]:
    """Сортирует список методом слияния."""
    _validate_input(data)
    if len(data) <= 1:
        return data.copy()
    middle = len(data) // 2
    left = merge_sort(data[:middle])
    right = merge_sort(data[middle:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    """Объединяет два отсортированных списка."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
