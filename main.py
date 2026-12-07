#!/usr/bin/env python3.13
"""Indonesia in One Line — entry for make.fun bounty
u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes one line (at most 280 characters) that promotes Indonesia to
the world through its beaches, mountains, food, culture or people, and
that makes someone who has never been there want to book a flight.

The program holds one fixed line, checks it against the bounty gates
itself (1-280 characters, one line, not only whitespace, no trailing
space, no control characters, UTF-8), writes it exactly (no trailing
newline) to /output/entry.txt (or argv[1]), then reads the file back
and verifies it byte for byte. Offline, no randomness, no clock.
"""

import sys
from pathlib import Path

LINE = (
    "Bromo's crater smokes at dawn, Komodo dragons patrol pink beaches "
    "by noon, and by dinner a grandmother in Yogyakarta is teaching you "
    "her rendang \u2014 come once and you'll spend the flight home "
    "planning your return."
)


def check(line: str) -> None:
    assert isinstance(line, str)
    assert 1 <= len(line) <= 280, f"length {len(line)} outside 1-280"
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert line.strip() == line, "no leading/trailing whitespace"
    assert line.strip(), "must not be only whitespace"
    assert all(ord(c) >= 32 or c in "\t" for c in line), "no control chars"
    line.encode("utf-8")
    # On-task guard: the line must name Indonesia or a recognisably
    # Indonesian place, food or sound, so it really promotes Indonesia.
    markers = (
        "Indonesia", "Bromo", "Komodo", "Yogyakarta", "Bali", "Flores",
        "Raja Ampat", "rendang", "nasi goreng", "satay", "gamelan",
        "klepon", "babi guling",
    )
    assert any(m in line for m in markers), "line must name Indonesia"


def main(argv: list[str]) -> int:
    check(LINE)
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    data = LINE.encode("utf-8")
    out.write_bytes(data)
    back = out.read_bytes()
    assert back == data, "read-back mismatch"
    assert back.decode("utf-8") == LINE
    print(f"wrote {len(data)} bytes, {len(LINE)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
