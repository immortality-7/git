import unittest

from workspace_git.main import greet


class TestGreet(unittest.TestCase):
    def test_default(self) -> None:
        self.assertEqual(greet(), "Hello, World!")

    def test_custom_name(self) -> None:
        self.assertEqual(greet("WorkBuddy"), "Hello, WorkBuddy!")


if __name__ == "__main__":
    unittest.main()
