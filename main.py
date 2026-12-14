"""Demonstrate sorting values with bubble sort and calculating square sums."""


def bubble_sort(numbers: list[int | float]) -> list[int | float]:
    """Sort a list of numbers in ascending order using bubble sort.

    Args:
        numbers: The numbers to sort.

    Returns:
        A new list containing the numbers in ascending order.
    """
    sorted_numbers = numbers.copy()

    for end_index in range(len(sorted_numbers) - 1, 0, -1):
        swapped = False

        for index in range(end_index):
            if sorted_numbers[index] > sorted_numbers[index + 1]:
                sorted_numbers[index], sorted_numbers[index + 1] = (
                    sorted_numbers[index + 1],
                    sorted_numbers[index],
                )
                swapped = True

        if not swapped:
            break

    return sorted_numbers


def sum_of_squares(numbers: list[int | float]) -> int | float:
    """Calculate the sum of the squares of a list of numbers.

    Args:
        numbers: The numbers to square and sum.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)


if __name__ == "__main__":
    values = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(values))
    print(sum_of_squares([1, 2, 3]))