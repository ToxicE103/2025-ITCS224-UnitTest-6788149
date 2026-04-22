import unittest
from age import categorize_by_age 

class TestIschild(unittest.TestCase):

    def test_child_age(self):
        """Checks all ages in the child range (0-9) and prints the result"""
        # We use range(0, 10) to include 0 through 9
        for age in range(0, 10):
            with self.subTest(age=age):
                result = categorize_by_age(age)
                self.assertEqual(result, "Child")
                # This line generates the specific output in your screenshot
                print(f"{age} is considered as a child.")

    def test_another_category(self):
        """Example for another category to meet the 'Ran 2 tests' requirement"""
        for age in range(66, 71): # Testing a small slice of Golden Age
            with self.subTest(age=age):
                result = categorize_by_age(age)
                self.assertEqual(result, "Golden age")
                print(f"{age} is considered as a golden age.")

if __name__ == "__main__":
    unittest.main(verbosity=2)