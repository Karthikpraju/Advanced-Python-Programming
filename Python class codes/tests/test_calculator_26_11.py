import unittest
from calculator_27_08 import addition, normal_division

class TestAddition(unittest.TestCase):
    def test_addition_true(self):
        self.assertEqual(addition(5, 7), 12)
    def test_addition_false(self):
        self.assertNotEqual(addition(7, 8), 13)
    def test_addition_type_error(self):
        with self.assertRaises(TypeError):
            addition(5, "7")
            
class TestDivision(unittest.TestCase):
    def test_division(self):
        self.assertEqual(normal_division(12, 3), 4)
    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            normal_division(12, 0)
            
def create_test_suite():
    suite = unittest.TestSuite()
    suite.addTest(TestAddition("test_addition_true"))
    suite.addTest(TestAddition("test_addition_false"))
    suite.addTest(TestAddition("test_addition_type_error"))
    suite.addTest(TestDivision("test_division"))
    suite.addTest(TestDivision("test_division_by_zero"))
    return suite

if __name__ == "__main__":
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(create_test_suite())