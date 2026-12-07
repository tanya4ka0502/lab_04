import pytest
from src.algorithms.sorting import bubble_sort, merge_sort


@pytest.mark.parametrize(
    "data, expected",
    [
        ([], []),
        ([1], [1]),
        ([3, 2, 1], [1, 2, 3]),
        ([5, -2, 0, -8, 3], [-8, -2, 0, 3, 5]),
        ([4, 4, 2, 2, 1], [1, 2, 2, 4, 4]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
    ],
)
@pytest.mark.parametrize(
    "sort_function",
    [bubble_sort, merge_sort],
)
def test_sorting_correctness(sort_function, data, expected):
    assert sort_function(data) == expected


@pytest.mark.parametrize(
    "sort_function",
    [bubble_sort, merge_sort],
)
def test_sorting_does_not_change_original_list(sort_function):
    data = [5, -3, 8, 1, 0]
    original = data.copy()
    sort_function(data)
    assert data == original


@pytest.mark.parametrize(
    "sort_function",
    [bubble_sort, merge_sort],
)
def test_sorting_invalid_input_type(sort_function):
    with pytest.raises(TypeError):
        sort_function("5, 2, 1")


@pytest.mark.parametrize(
    "sort_function",
    [bubble_sort, merge_sort],
)
def test_sorting_invalid_list_elements(sort_function):
    with pytest.raises(TypeError):
        sort_function([1, "2", 3])
