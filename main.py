#!/usr/bin/env python3
"""Count CSV fields per line, scanner-exact, in Python 3.13.

Reads the only file in /input and writes /output/<id>.out, one field
count per line. A double-quote toggles the in-quotes flag wherever it
stands, except that a doubled double-quote inside quotes is one literal
quote and leaves the flag on. A comma outside quotes starts a new field,
so a line's field count is its outside-quote commas plus one; an empty
line has one field. Only LF ends a line, and the flag resets each line.
Working on raw bytes keeps every other character (BOM, NUL, wide commas
and quotes of other scripts) exactly as inert as the brief says.
"""

import os


def field_count(line: bytes) -> int:
    fields = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        byte = line[i]
        if byte == 0x22:  # double-quote
            if in_quotes and i + 1 < n and line[i + 1] == 0x22:
                i += 2
                continue
            in_quotes = not in_quotes
        elif byte == 0x2C and not in_quotes:  # comma outside quotes
            fields += 1
        i += 1
    return fields


def main() -> None:
    name = sorted(os.listdir("/input"))[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    if data:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()
        answer = "".join(f"{field_count(line)}\n" for line in lines)
    else:
        answer = ""
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w", encoding="utf-8") as fh:
        fh.write(answer)


if __name__ == "__main__":
    main()
