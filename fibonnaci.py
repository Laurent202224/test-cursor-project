def fibonnaci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonnaci(n-1) + fibonnaci(n-2)

def get_prime_numbers(n):
    """Return the n-th prime number (1-based index)."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    count = 0
    num = 2
    while True:
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                break
        else:
            count += 1
            if count == n:
                return num
        num += 1


# Test functions
import unittest

class TestFibonacci(unittest.TestCase):
    def test_fibonacci_base_cases(self):
        """Test the base cases of fibonacci function."""
        self.assertEqual(fibonnaci(0), 0)
        self.assertEqual(fibonnaci(1), 1)
    
    def test_fibonacci_small_values(self):
        """Test fibonacci for small positive values."""
        self.assertEqual(fibonnaci(2), 1)
        self.assertEqual(fibonnaci(3), 2)
        self.assertEqual(fibonnaci(4), 3)
        self.assertEqual(fibonnaci(5), 5)
        self.assertEqual(fibonnaci(6), 8)
        self.assertEqual(fibonnaci(7), 13)
        self.assertEqual(fibonnaci(8), 21)
        self.assertEqual(fibonnaci(9), 34)
        self.assertEqual(fibonnaci(10), 55)
    
    def test_fibonacci_negative_input(self):
        """Test fibonacci with negative input (should handle gracefully)."""
        # Note: Current implementation doesn't handle negative numbers
        # This test documents the current behavior
        with self.assertRaises(RecursionError):
            fibonnaci(-1)


class TestPrimeNumbers(unittest.TestCase):
    def test_prime_numbers_basic(self):
        """Test basic prime number generation."""
        self.assertEqual(get_prime_numbers(1), 2)  # 1st prime
        self.assertEqual(get_prime_numbers(2), 3)  # 2nd prime
        self.assertEqual(get_prime_numbers(3), 5)  # 3rd prime
        self.assertEqual(get_prime_numbers(4), 7)  # 4th prime
        self.assertEqual(get_prime_numbers(5), 11) # 5th prime
    
    def test_prime_numbers_larger_values(self):
        """Test prime number generation for larger indices."""
        self.assertEqual(get_prime_numbers(10), 29)  # 10th prime
        self.assertEqual(get_prime_numbers(20), 71)  # 20th prime
        self.assertEqual(get_prime_numbers(25), 97)  # 25th prime
    
    def test_prime_numbers_invalid_input(self):
        """Test prime number function with invalid input."""
        with self.assertRaises(ValueError):
            get_prime_numbers(0)
        
        with self.assertRaises(ValueError):
            get_prime_numbers(-1)
        
        with self.assertRaises(ValueError):
            get_prime_numbers(-10)


if __name__ == '__main__':
    # Run the tests
    print("Running Fibonacci and Prime Number Tests...")
    print("=" * 50)
    
    # Run individual test classes
    unittest.main(verbosity=2, exit=False)
    
    print("\n" + "=" * 50)
    print("Test Summary:")
    print("- Fibonacci function tests: Base cases, small values, and error handling")
    print("- Prime number function tests: Basic generation, larger values, and input validation")
    print("- All tests should pass if the functions are working correctly")