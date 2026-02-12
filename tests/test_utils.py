import unittest
from utils.helpers import add

class TestUtils(unittest.TestCase):
    def test_add(self):
        """
        Test the 'add' function to ensure it correctly adds two numbers.
        """
        # Arrange
        num1 = 5
        num2 = 3
        
        # Act
        result = add(num1, num2)
        
        # Assert
        self.assertEqual(result, 8)

    def test_add_with_negative_numbers(self):
        """
        Test the 'add' function to ensure it correctly adds two negative numbers.
        """
        # Arrange
        num1 = -5
        num2 = -3
        
        # Act
        result = add(num1, num2)
        
        # Assert
        self.assertEqual(result, -8)

    def test_add_with_zero(self):
        """
        Test the 'add' function to ensure it correctly adds zero with another number.
        """
        # Arrange
        num1 = 0
        num2 = 3
        
        # Act
        result = add(num1, num2)
        
        # Assert
        self.assertEqual(result, 3)

# Run tests
if __name__ == '__main__':
    unittest.main()