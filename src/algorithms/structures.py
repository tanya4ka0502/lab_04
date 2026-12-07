from typing import Generic, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """Реализация структуры данных Stack (стек).
    Поддерживаемые операции:
        push(item) — добавление элемента;
        pop() — извлечение верхнего элемента;
        peek() — просмотр верхнего элемента;
        len(stack) — количество элементов;
        bool(stack) — проверка на пустоту."""

    def __init__(self) -> None:
        """Создаёт пустой стек."""
        self._items: list[T] = []

    def push(self, item: T) -> None:
        """Добавляет элемент на вершину стека."""
        self._items.append(item)

    def pop(self) -> T:
        """Извлекает и возвращает верхний элемент."""
        if not self._items:
            raise IndexError("Невозможно извлечь элемент: стек пуст")
        return self._items.pop()

    def peek(self) -> T:
        """Возвращает верхний элемент без извлечения."""
        if not self._items:
            raise IndexError("Невозможно посмотреть элемент: стек пуст")
        return self._items[-1]

    def __len__(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self._items)

    def __bool__(self) -> bool:
        """Возвращает True, если стек не пуст."""
        return bool(self._items)
