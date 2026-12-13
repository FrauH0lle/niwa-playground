import subprocess
import sys
import unittest


class HelloTest(unittest.TestCase):
    def test_greeting(self):
        for args, expected in [([], "Hello, world!"), (["Ada"], "Hello, Ada!")]:
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, "hello.py", *args],
                                        check=True, capture_output=True, text=True)
                self.assertEqual(result.stdout, expected + "\n")

    def test_version(self):
        for flag in ("-V", "--version"):
            with self.subTest(flag=flag):
                result = subprocess.run([sys.executable, "hello.py", flag],
                                        check=True, capture_output=True, text=True)
                self.assertEqual(result.stdout, "hello 1.0.0\n")
