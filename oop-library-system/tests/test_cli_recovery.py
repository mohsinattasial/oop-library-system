from pathlib import Path
import subprocess
import sys
import unittest


class LibraryCliTests(unittest.TestCase):
    def test_rejected_operations_preserve_the_current_loan(self):
        commands = [
            "1", "B1", "Python", "Ali",  # Add a book.
            "2", "M1", "Sara",           # Register a member.
            "3", "M1", "B1",             # Borrow the book.
            "1", "B1", "Duplicate", "Ali",
            "4", "unknown", "B1",
            "4", "M1", "B1",             # The original loan can still be returned.
            "5",
        ]
        cli = Path(__file__).resolve().parents[1] / "cli.py"
        session = subprocess.run(
            [sys.executable, str(cli)],
            input="\n".join(commands) + "\n",
            capture_output=True,
            text=True,
            timeout=10,
        )

        self.assertEqual(session.returncode, 0, session.stderr)
        self.assertIn("Book ID already exists", session.stdout)
        self.assertIn("Invalid member ID", session.stdout)
        self.assertIn("Book returned", session.stdout)
        self.assertIn("Fine: 0", session.stdout)
