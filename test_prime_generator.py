
import unittest

# Import functions from prime_generator.py
from prime_generator import basic_method, sieve_method

class TestPrimeGenerator(unittest.TestCase):
    # Test basic method
    def test_basic_method(self):
        result = basic_method(1, 10)
        expected = [2, 3, 5, 7]
        self.assertEqual(result, expected)

    # Test sieve method
    def test_sieve_method(self):
        result = sieve_method(1, 10)
        expected = [2, 3, 5, 7]
        self.assertEqual(result, expected)

    # Test when no prime numbers are present
    def test_no_prime_numbers(self):
        result = basic_method(14, 16)
        expected = []
        self.assertEqual(result, expected)

    # Test single prime number
    def test_single_prime(self):
        result = basic_method(13, 13)
        expected = [13]
        self.assertEqual(result, expected)

    # Test negative range
    def test_negative_numbers(self):
        result = basic_method(-10, 10)
        expected = [2, 3, 5, 7]
        self.assertEqual(result, expected)

# Run all tests
if __name__ == "__main__":
    unittest.main()