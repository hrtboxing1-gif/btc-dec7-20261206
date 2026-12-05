#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December, for make.fun.

The call: Bitcoin closes 7 December at $44,000. Buyers hold the
$42,000-$43,000 zone after the $40,832 washout, and the AI-encryption
scare has stopped making new lows. This script makes sure the line
fits the sealed gate, writes it to the output file the judge reads,
and checks the written copy against the copy kept in this repository.

Standard library only. No network, no arguments.
"""
import os
import sys
from pathlib import Path

CALL = (
    "Bitcoin closes 7 December at $44,000: buyers defend the "
    "$42,000\u2013$43,000 zone after the $40,832 washout, and the "
    "AI-encryption scare stops making new lows."
)
LIMIT = 240


def abort(problem):
    print(f"entry blocked: {problem}", file=sys.stderr)
    sys.exit(1)


def within_gate(text):
    if text.strip() == "":
        abort("the call is empty")
    if text != text.strip():
        abort("the call must not begin or end with blank space")
    if "\n" in text or "\r" in text:
        abort("the call must be one line")
    if len(text) > LIMIT:
        abort(f"the call is {len(text)} characters, over the {LIMIT} limit")


def ship(text):
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.txt"
    dest.write_text(text, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != text:
        abort("the output file did not read back as written")
    stored = Path(__file__).resolve().parent / "entry.txt"
    if stored.read_text(encoding="utf-8") != text:
        abort("entry.txt in this repository does not match the call")
    print(f"call of {len(text)} characters written to {dest}")


def main():
    within_gate(CALL)
    ship(CALL)


if __name__ == "__main__":
    main()
