import unittest
from selenium import webdriver

class PaymentReturnTest(unittest.TestCase):
    def test_paymentdoller(self):
        print("test for doller")
        self.assertTrue(True)

    def test_paymentrupees(self):
        print("Test for rupees")
        self.assertTrue(True)

if __name__ == "__main__":
    unittest.main()