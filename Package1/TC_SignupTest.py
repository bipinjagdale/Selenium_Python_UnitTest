import unittest
from selenium import webdriver

class SignupTest(unittest.TestCase):
    def test_signupbyemail(self):
        print("test for Email signup")
        self.assertTrue(True)

    def test_signupbyFacebook(self):
        print("Test for Facebook signup")
        self.assertTrue(True)

    def test_signupbyX(self):
        print("test for X signup")
        self.assertTrue(True)

if __name__ == "__main__":
    unittest.main()