"""Clean and summarize collections of numeric values.

This module removes duplicate values, sorts the remaining numbers, and
computes their sum, average, minimum, and maximum.  It accepts any iterable
of integers or floating-point numbers and also handles an empty collection
without raising an exception.

The optimized algorithm creates a set first, which eliminates duplicates in
average O(n) time and O(n) auxiliary space.  Sorting the unique values takes
O(u log u) time, where u is the number of unique values.  The sum and length
are then evaluated without repeating traversal or duplicate filtering.  The
minimum and maximum are available directly from the sorted result's first
and last positions, avoiding separate scans.

Example:
    >>> result = process_numbers([5, 2, 8, 2, 10, 5])
    >>> result["numbers"]
    [2, 5, 8, 10]
    >>> result["sum"]
    25
    >>> result["average"]
    6.25
    >>> result["minimum"]
    2
    >>> result["maximum"]
    10
"""

from typing import Iterable, TypedDict


Number = int | float


class ProcessingResult(TypedDict):
    """Represent summary statistics produced from a collection of numbers.

    Attributes:
        numbers: The unique input values in ascending numerical order.
        sum: The sum of the unique values.  It is ``0`` for empty input.
        average: The arithmetic mean of the unique values, or ``None`` for
            empty input.
        minimum: The smallest unique value, or ``None`` for empty input.
        maximum: The largest unique value, or ``None`` for empty input.
    """

    numbers: list[Number]
    sum: Number
    average: float | None
    minimum: Number | None
    maximum: Number | None


def process_numbers(numbers: Iterable[Number]) -> ProcessingResult:
    """Remove duplicates, sort values, and calculate summary statistics.

    The input is consumed once when it is converted to a set.  The resulting
    unique values are sorted once, after which all summary values are derived
    from that sorted list.

    Args:
        numbers: An iterable containing integers or floating-point numbers.
            Duplicates are removed, and the values are ordered ascending.

    Returns:
        A dictionary containing ``numbers``, ``sum``, ``average``, ``minimum``,
        and ``maximum``.  For empty input, ``numbers`` and ``sum`` are ``[]``
        and ``0``, respectively, while the remaining statistics are ``None``.

    Example:
        >>> process_numbers([])
        {'numbers': [], 'sum': 0, 'average': None, 'minimum': None, 'maximum': None}
        >>> process_numbers([3, 1, 3, 2])
        {'numbers': [1, 2, 3], 'sum': 6, 'average': 2.0, 'minimum': 1, 'maximum': 3}
    """
    unique_numbers = sorted(set(numbers))

    if not unique_numbers:
        return ProcessingResult(
            numbers=[],
            sum=0,
            average=None,
            minimum=None,
            maximum=None,
        )

    total = sum(unique_numbers)

    return ProcessingResult(
        numbers=unique_numbers,
        sum=total,
        average=total / len(unique_numbers),
        minimum=unique_numbers[0],
        maximum=unique_numbers[-1],
    )


if __name__ == "__main__":
    sample_numbers: list[Number] = [5, 2, 8, 2, 10, 5]
    result = process_numbers(sample_numbers)

    print(f"Unique sorted numbers: {result['numbers']}")
    print(f"Sum: {result['sum']}")
    print(f"Average: {result['average']}")
    print(f"Minimum: {result['minimum']}")
    print(f"Maximum: {result['maximum']}")
