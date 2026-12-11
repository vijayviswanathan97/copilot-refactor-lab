def bubble_sort(numbers):
    """Return a sorted copy of numbers without modifying the input."""
    result = list(numbers)
    unsorted_end = len(result)

    while unsorted_end > 1:
        last_swap = 0

        for index in range(unsorted_end - 1):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = (
                    result[index + 1],
                    result[index],
                )
                last_swap = index + 1

        if last_swap == 0:
            break

        unsorted_end = last_swap

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers in an iterable."""
    return sum(number * number for number in numbers)