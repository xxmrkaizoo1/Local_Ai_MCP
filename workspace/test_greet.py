# test_greet.py
import unittest
import subprocess
import sys
import os

class TestGreetFunction(unittest.TestCase):
    def test_greet_output(self):
        # Run node to require the module and print the greet result
        result = subprocess.run(
            ['node', '-e', "console.log(require('./index.js').greet())"],
            capture_output=True,
            text=True,
            cwd=os.getcwd()
        )
        # Ensure the process succeeded
        self.assertEqual(result.returncode, 0, msg=f'Node process failed: {result.stderr}')
        # The output should be exactly 'Hello, World!' followed by a newline
        output = result.stdout.strip()
        self.assertEqual(output, 'Hello, World!')

if __name__ == '__main__':
    unittest.main()
