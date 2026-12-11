"""Utilities for sorting numbers and calculating sums of squares."""


def bubble_sort(numbers):
    """Return a sorted copy of an iterable of numbers.

    The input iterable is not modified.

    Args:
        numbers: An iterable of comparable numbers.

    Returns:
        A sorted list containing the numbers.
    """
    return sorted(numbers)


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers in an iterable.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)