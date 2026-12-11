import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 1, 2], [1, 2, 3]),
        ([3, 3, 1, 2, 1], [1, 1, 2, 3, 3]),
        ([1, 2, 3], [1, 2, 3]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_accepts_any_iterable():
    assert bubble_sort((number for number in (3, 1, 2))) == [1, 2, 3]


def test_bubble_sort_does_not_modify_input():
    numbers = [3, 1, 2]

    result = bubble_sort(numbers)

    assert result == [1, 2, 3]
    assert numbers == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([0, -2, 3], 13),
        ((number for number in (1, 2, 3)), 14),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
