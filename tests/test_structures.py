import pytest
from src.algorithms.structures import Stack


def test_stack_is_empty_after_creation():
    stack = Stack()
    assert len(stack) == 0
    assert not stack


def test_stack_push():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    assert len(stack) == 2
    assert stack


def test_stack_peek():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    assert stack.peek() == 20
    assert len(stack) == 2


def test_stack_pop():
    stack = Stack()
    stack.push(10)
    stack.push(20)
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert len(stack) == 0
    assert not stack


def test_stack_is_lifo():
    stack = Stack()
    for value in [1, 2, 3, 4]:
        stack.push(value)
    result = [stack.pop() for _ in range(4)]
    assert result == [4, 3, 2, 1]


def test_stack_peek_empty():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.peek()


def test_stack_pop_empty():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()


def test_stack_with_negative_numbers():
    stack = Stack()
    stack.push(-10)
    stack.push(-20)
    stack.push(-30)
    assert stack.pop() == -30
    assert stack.peek() == -20
    assert len(stack) == 2
