#!/usr/bin/env python3
"""Tests for the late-to-work excuse entry.

Checks the excuse line (single line, non-empty, at most 160 characters)
and that running main.py produces a valid /output/entry.txt per the gate:
UTF-8 text, 1-500 characters, not only whitespace.
"""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import EXCUSE, MAX_CHARS, validate  # noqa: E402


class TestExcuseLine(unittest.TestCase):
    def test_non_empty(self):
        self.assertTrue(EXCUSE.strip())

    def test_single_line(self):
        self.assertNotIn("\n", EXCUSE)
        self.assertNotIn("\r", EXCUSE)

    def test_within_task_cap(self):
        self.assertLessEqual(len(EXCUSE), 160)
        self.assertLessEqual(len(EXCUSE), MAX_CHARS)

    def test_within_gate(self):
        self.assertGreaterEqual(len(EXCUSE), 1)
        self.assertLessEqual(len(EXCUSE), 500)

    def test_utf8_round_trip(self):
        self.assertEqual(EXCUSE.encode("utf-8").decode("utf-8"), EXCUSE)

    def test_validate_accepts(self):
        validate(EXCUSE)  # must not raise

    def test_validate_rejects_long_line(self):
        with self.assertRaises(ValueError):
            validate("x" * 161)

    def test_validate_rejects_blank(self):
        with self.assertRaises(ValueError):
            validate("   ")

    def test_validate_rejects_multiline(self):
        with self.assertRaises(ValueError):
            validate("one\ntwo")


class TestProgramEndToEnd(unittest.TestCase):
    def test_writes_valid_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            env = dict(os.environ, MAKEFUN_OUTPUT=out)
            result = subprocess.run(
                [sys.executable, "main.py"],
                cwd=os.path.dirname(os.path.abspath(__file__)),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(out, "rb") as handle:
                raw = handle.read()
            text = raw.decode("utf-8")
            self.assertEqual(text, EXCUSE)
            self.assertTrue(1 <= len(text) <= 500)
            self.assertTrue(text.strip())


if __name__ == "__main__":
    unittest.main()
