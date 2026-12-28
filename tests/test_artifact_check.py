# SPDX-License-Identifier: Apache-2.0
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.artifact_check import sha256_file


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "artifact_check.py"
ABC_HASH = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


class ArtifactCheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "sample file.bin"
        self.path.write_bytes(b"abc")

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, args)],
            capture_output=True, text=True, check=False, timeout=10,
        )

    def test_known_digest(self):
        self.assertEqual(sha256_file(self.path), ABC_HASH)

    def test_empty_file(self):
        self.path.write_bytes(b"")
        self.assertEqual(sha256_file(self.path), hashlib.sha256(b"").hexdigest())

    def test_multiple_chunks(self):
        data = bytes(range(256)) * 8193
        self.path.write_bytes(data)
        self.assertEqual(sha256_file(self.path), hashlib.sha256(data).hexdigest())

    def test_print_digest(self):
        result = self.run_cli(self.path)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), ABC_HASH)

    def test_match_case_insensitive(self):
        result = self.run_cli(self.path, "--expect", ABC_HASH.upper())
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), f"MATCH {ABC_HASH}")

    def test_mismatch(self):
        result = self.run_cli(self.path, "--expect", "0" * 64)
        self.assertEqual(result.returncode, 1)
        self.assertIn("MISMATCH", result.stderr)

    def test_invalid_expected_hash(self):
        result = self.run_cli(self.path, "--expect", "not a digest")
        self.assertEqual(result.returncode, 2)
        self.assertIn("64 hexadecimal", result.stderr)

    def test_missing_file(self):
        result = self.run_cli(self.path.with_name("missing"))
        self.assertEqual(result.returncode, 2)

    def test_directory_rejected(self):
        result = self.run_cli(self.path.parent)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
