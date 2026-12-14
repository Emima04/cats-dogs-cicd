import unittest
import os

class TestCatsDogsApp(unittest.TestCase):
    def test_app_file_exists(self):
        self.assertTrue(os.path.exists("app.py"))

    def test_dockerfile_exists(self):
        self.assertTrue(os.path.exists("Dockerfile"))

if __name__ == "__main__":
    unittest.main()
