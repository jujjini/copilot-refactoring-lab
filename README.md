# Data Processor

`data_processor.py` removes duplicate integer or floating-point values, sorts them, and calculates summary statistics.

## Requirements

- Python 3.10 or later

## Running the Program

From the project directory, run:

```powershell
python data_processor.py
```

The program processes the sample list `[5, 2, 8, 2, 10, 5]` and prints the unique sorted values, sum, average, minimum, and maximum.

Example output:

```text
Unique sorted numbers: [2, 5, 8, 10]
Sum: 25
Average: 6.25
Minimum: 2
Maximum: 10
```

## Using the Function

Import and call `process_numbers` from another Python program:

```python
from data_processor import process_numbers

result = process_numbers([5, 2, 8, 2, 10, 5])
print(result)
```

For an empty iterable, `numbers` is `[]`, `sum` is `0`, and `average`, `minimum`, and `maximum` are `None`.

## Algorithm

The function converts the input iterable to a set to remove duplicates in average O(n) time, then sorts the unique values in O(u log u) time, where `u` is the number of unique values. It calculates the sum once and derives the average, minimum, and maximum from the sorted list, so no additional minimum or maximum scan is required.
