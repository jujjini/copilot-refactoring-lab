"""Unit tests for the data_processor module."""

import unittest

from data_processor import process_numbers


class ProcessNumbersTests(unittest.TestCase):
    """Tests for duplicate removal and numeric summary calculations."""

    def test_normal_input(self) -> None:
        """Test processing a standard list of numbers."""
        result = process_numbers([5, 2, 8, 2, 10, 5])

        self.assertEqual(result["numbers"], [2, 5, 8, 10])
        self.assertEqual(result["sum"], 25)
        self.assertEqual(result["average"], 6.25)
        self.assertEqual(result["minimum"], 2)
        self.assertEqual(result["maximum"], 10)

    def test_duplicate_numbers_are_removed(self) -> None:
        """Test that duplicate values occur only once in the output."""
        result = process_numbers([3, 3, 3, 1, 1])

        self.assertEqual(result["numbers"], [1, 3])

    def test_empty_list(self) -> None:
        """Test safe handling of an empty list."""
        result = process_numbers([])

        self.assertEqual(result["numbers"], [])
        self.assertEqual(result["sum"], 0)
        self.assertIsNone(result["average"])
        self.assertIsNone(result["minimum"])
        self.assertIsNone(result["maximum"])

    def test_negative_numbers(self) -> None:
        """Test sorting and statistics with negative values."""
        result = process_numbers([-5, -1, -3, -5])

        self.assertEqual(result["numbers"], [-5, -3, -1])
        self.assertEqual(result["sum"], -9)
        self.assertEqual(result["average"], -3.0)
        self.assertEqual(result["minimum"], -5)
        self.assertEqual(result["maximum"], -1)

    def test_single_element_list(self) -> None:
        """Test processing a list containing one value."""
        result = process_numbers([7])

        self.assertEqual(result["numbers"], [7])
        self.assertEqual(result["sum"], 7)
        self.assertEqual(result["average"], 7.0)
        self.assertEqual(result["minimum"], 7)
        self.assertEqual(result["maximum"], 7)

    def test_sorting(self) -> None:
        """Test that unique numbers are returned in ascending order."""
        result = process_numbers([9, 1, 6, 3, 1])

        self.assertEqual(result["numbers"], [1, 3, 6, 9])

    def test_sum_calculation(self) -> None:
        """Test sum calculation after duplicate removal."""
        result = process_numbers([4, 4, 1, 2])

        self.assertEqual(result["sum"], 7)

    def test_average_calculation(self) -> None:
        """Test arithmetic mean calculation for unique values."""
        result = process_numbers([2, 4, 6, 2])

        self.assertEqual(result["average"], 4.0)

    def test_minimum_and_maximum_values(self) -> None:
        """Test minimum and maximum calculations."""
        result = process_numbers([12, 3, 27, 3, 0, 12])

        self.assertEqual(result["minimum"], 0)
        self.assertEqual(result["maximum"], 27)

    def test_float_input(self) -> None:
        """Test processing floating-point numbers."""
        result = process_numbers([1.5, 2.5, 1.5])

        self.assertEqual(result["numbers"], [1.5, 2.5])
        self.assertEqual(result["sum"], 4.0)
        self.assertAlmostEqual(result["average"], 2.0)


if __name__ == "__main__":
    unittest.main()
