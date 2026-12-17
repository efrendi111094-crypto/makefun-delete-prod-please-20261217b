#!/usr/bin/env python3
"""A polite note left after deleting production by mistake.

Politeness here is itemised: own the hour and the row count,
offer concrete restitution, then add tea — forever.
"""
import os
import sys

DELETED_AT = "03:17"
ROWS = "1.2 million"
OFFERINGS = ("my chair", "my weekend",
             "my help restoring the backup")
LIMIT = 200


def build_line() -> str:
    """Compose apology, confession, restitution, and tea."""
    apology = "I am so very sorry: "
    confession = f"at {DELETED_AT} I deleted production, all {ROWS} rows, "
    restitution = (
        f"so please take {OFFERINGS[0]}, {OFFERINGS[1]}, "
        f"and {OFFERINGS[2]}"
    )
    courtesy = " — tea is on me forever."
    return apology + confession + restitution + courtesy


def check(line: str) -> None:
    """Enforce the 1-to-200 character single-line gate."""
    if "sorry" not in line or "please" not in line:
        raise ValueError("a polite note needs sorry and please")
    if len(OFFERINGS) != 3 or len(set(OFFERINGS)) != 3:
        raise ValueError("restitution needs exactly 3 distinct offerings")
    if any(offering not in line for offering in OFFERINGS):
        raise ValueError("every offering must actually appear in the note")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit is {LIMIT}")


def output_path() -> str:
    """MAKEFUN_OUTPUT_DIR wins; /output is the grader fallback."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main() -> int:
    line = build_line()
    check(line)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise IOError("read-back does not match written bytes")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
