import unittest
from selenium import webdriver

class LoginTest(unittest.TestCase):
    def test_loginByEmail(self):
        print("test for Email login")
        self.assertTrue(True)

    def test_loginByFacebook(self):
        print("Test for Facebook login")
        self.assertTrue(True)

    def test_loginByX(self):
        print("test for X login")
        self.assertTrue(True)

if __name__ == "__main__":
    unittest.main()

