import unittest
from calculate import calculate


class TestCalculate(unittest.TestCase):
    """Test cases for the calculate function (Fibonacci calculator)."""
    
    def test_zero(self):
        """Test that calculate(0) returns 0."""
        self.assertEqual(calculate(0), 0)
    
    def test_one(self):
        """Test that calculate(1) returns 1."""
        self.assertEqual(calculate(1), 1)
    
    def test_negative(self):
        """Test that negative numbers return 0."""
        self.assertEqual(calculate(-1), 0)
        self.assertEqual(calculate(-10), 0)
    
    def test_small_values(self):
        """Test small Fibonacci numbers."""
        self.assertEqual(calculate(2), 1)  # F(2) = 1
        self.assertEqual(calculate(3), 2)  # F(3) = 2
        self.assertEqual(calculate(4), 3)  # F(4) = 3
        self.assertEqual(calculate(5), 5)  # F(5) = 5
        self.assertEqual(calculate(6), 8)  # F(6) = 8
        self.assertEqual(calculate(7), 13)  # F(7) = 13
    
    def test_medium_values(self):
        """Test medium Fibonacci numbers."""
        self.assertEqual(calculate(10), 55)  # F(10) = 55
        self.assertEqual(calculate(15), 610)  # F(15) = 610
        self.assertEqual(calculate(20), 6765)  # F(20) = 6765
    
    def test_fibonacci_sequence_property(self):
        """Test that F(n) = F(n-1) + F(n-2) for n > 1."""
        for n in range(3, 15):
            with self.subTest(n=n):
                self.assertEqual(
                    calculate(n),
                    calculate(n - 1) + calculate(n - 2),
                    f"Fibonacci property failed for n={n}"
                )


if __name__ == '__main__':
    unittest.main()

