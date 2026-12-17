#!/usr/bin/env python3
"""Emit the last-cookie excuse this entry stakes its ranking on.

The excuse has to work at a real family table: one Christmas cookie
left on the plate is never just dessert, it is a bargaining chip.
Eating it first is framed as peacekeeping, not greed, and the turn
lands on the dishes negotiation everyone at the table recognises.
"""

from os import environ, makedirs
from os.path import join

LINE = (
    "I ate the last Christmas cookie before it became leverage "
    "in tonight's who-does-the-dishes negotiation."
)
LIMIT = 120


def validate(text):
    text.encode("utf-8")  # the gate reads UTF-8, so prove it encodes
    if text != text.strip():
        raise ValueError("excuse carries spare white space at an edge")
    if not text.strip():
        raise ValueError("blank excuse")
    if len(text) > LIMIT:
        raise ValueError("excuse over the character limit")
    if "\n" in text:
        raise ValueError("excuse must stay on one line")
    return text


def emit():
    folder = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(folder, exist_ok=True)
    target = join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(validate(LINE))


if __name__ == "__main__":
    emit()
