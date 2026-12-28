#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Calculate or verify a local file's SHA-256 digest."""
import argparse
import hashlib
import hmac
import re
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    """Return a lowercase digest, reading at most 1 MiB at a time."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="Local file to check")
    parser.add_argument("--expect", help="Trusted SHA-256 digest (64 hex characters)")
    args = parser.parse_args(argv)

    if args.expect is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect):
        parser.error("--expect must contain exactly 64 hexadecimal characters")

    try:
        if not args.file.is_file():
            raise OSError("not a regular file")
        actual = sha256_file(args.file)
    except OSError as exc:
        print(f"artifact-check: {exc}", file=sys.stderr)
        return 2

    if args.expect is None:
        print(actual)
        return 0
    if hmac.compare_digest(actual, args.expect.lower()):
        print(f"MATCH {actual}")
        return 0

    print(f"MISMATCH\nexpected: {args.expect.lower()}\nactual:   {actual}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
