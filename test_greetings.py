import unittest

from greetings import greet, shout


class TestGreetings(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("world"), "Hello, world!")

    def test_shout(self):
        self.assertEqual(shout("hello"), "HELLO!")


if __name__ == "__main__":
    unittest.main()
