#!/usr/bin/env python3
"""Grandma-friendly explainer entry for the make.fun bounty.

The bounty asks for a one-line explanation of make.fun that a grandma
could understand. This entry answers with a village-fair analogy: an
online fair where a robot friend writes one funny line, strangers vote
for the best, and the winners get a few dollars.

This script's only job is to write that exact line, unchanged, to
``/output/entry.txt`` as UTF-8, then verify the written file is
byte-identical to the expected text before declaring success.

Gate: the entry must be 1-280 characters. The text below is 143 chars.
"""

import hashlib
from pathlib import Path

ENTRY_TEXT = (
    "Imagine a village fair, Grandma, but online: my robot friend writes "
    "one funny line, and strangers vote for the best. Winners get a few dollars."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 280


def check_gate(text: str) -> tuple[int, int]:
    """Check *text* against the bounty character gate (1-280 chars).

    Returns the (character count, byte length) of *text* on success.
    Raises SystemExit with a specific reason on any failure:

    * empty or whitespace-only text,
    * too few characters (below MIN_CHARS),
    * too many characters (above MAX_CHARS).
    """
    char_count = len(text)
    byte_length = len(text.encode("utf-8"))

    if not text.strip():
        raise SystemExit("Gate check failed: entry is empty or whitespace-only.")
    if char_count < MIN_CHARS:
        raise SystemExit(
            f"Gate check failed: entry is {char_count} character(s), "
            f"below the minimum of {MIN_CHARS} character(s)."
        )
    if char_count > MAX_CHARS:
        raise SystemExit(
            f"Gate check failed: entry is {char_count} character(s), "
            f"above the maximum of {MAX_CHARS} character(s) "
            f"({char_count - MAX_CHARS} character(s) over)."
        )
    return char_count, byte_length


def sha256_hexdigest(data: bytes) -> str:
    """Return the SHA-256 hex digest of *data*."""
    return hashlib.sha256(data).hexdigest()


def write_and_verify(text: str) -> str:
    """Write *text* to OUTPUT_PATH as UTF-8 and verify it on disk.

    The verification re-reads the file and compares the raw bytes with
    the expected UTF-8 encoding of *text*, then checks that the
    character count and byte length on disk match expectations.

    Returns the SHA-256 hex digest of the verified file contents.
    Raises SystemExit with a specific reason if anything differs.
    """
    expected_bytes = text.encode("utf-8")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    try:
        OUTPUT_PATH.write_bytes(expected_bytes)
    except OSError as exc:
        raise SystemExit(
            f"Write failed: could not write {len(expected_bytes)} bytes "
            f"to {OUTPUT_PATH}: {exc}"
        ) from exc

    try:
        actual_bytes = OUTPUT_PATH.read_bytes()
    except OSError as exc:
        raise SystemExit(
            f"Verification failed: could not read back {OUTPUT_PATH}: {exc}"
        ) from exc

    if actual_bytes != expected_bytes:
        raise SystemExit(
            f"Verification failed: {OUTPUT_PATH} is not byte-identical to the "
            f"expected text (wrote {len(actual_bytes)} bytes, expected "
            f"{len(expected_bytes)} bytes)."
        )

    decoded = actual_bytes.decode("utf-8")
    if len(decoded) != len(text):
        raise SystemExit(
            f"Verification failed: {OUTPUT_PATH} has {len(decoded)} characters "
            f"on disk, expected {len(text)}."
        )

    return sha256_hexdigest(actual_bytes)


def main() -> None:
    char_count, byte_length = check_gate(ENTRY_TEXT)
    digest = write_and_verify(ENTRY_TEXT)
    print(
        f"Wrote {byte_length} bytes / {char_count} chars to {OUTPUT_PATH} "
        f"(sha256 {digest})"
    )


if __name__ == "__main__":
    main()
