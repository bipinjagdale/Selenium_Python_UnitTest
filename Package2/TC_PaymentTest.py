import unittest
from selenium import webdriver

class PaymentTest(unittest.TestCase):
    def test_PaymentReturnedByBank(self):
        print("test for return by bank")
        self.assertTrue(True)

if __name__ == "__main__":
    unittest.main()

