#!/usr/bin/env python3
"""
    Report whitespace and Hangul fillers with one-based source positions.

    USAGE:

    python3 scan_whitespace.py file1.js file2.txt
    python3 scan_whitespace.py --unusual-only app.js
    
"""

import argparse
import sys
import unicodedata
from pathlib import Path


ORDINARY_WHITESPACE = " \t\r\n"
HANGUL_FILLERS = "\u115f\u1160\u3164\uffa0"
CONTROL_NAMES = {
    "\t": "TAB",
    "\n": "LINE FEED",
    "\v": "VERTICAL TAB",
    "\f": "FORM FEED",
    "\r": "CARRIAGE RETURN",
    "\x1c": "FILE SEPARATOR",
    "\x1d": "GROUP SEPARATOR",
    "\x1e": "RECORD SEPARATOR",
    "\x1f": "UNIT SEPARATOR",
    "\x85": "NEXT LINE",
}


def scan_file(path: Path, encoding: str, unusual_only: bool) -> None:
    with path.open(encoding=encoding, newline="") as source:
        for line_number, line in enumerate(source, start=1):
            for column_number, character in enumerate(line, start=1):
                if unusual_only and character in ORDINARY_WHITESPACE:
                    continue
                if character.isspace() or character in HANGUL_FILLERS:
                    name = CONTROL_NAMES.get(character) or unicodedata.name(
                        character, "UNNAMED"
                    )
                    print(
                        f"{path}:{line_number}:{column_number}: "
                        f"U+{ord(character):04X} {name}"
                    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="text files to scan")
    parser.add_argument("--encoding", default="utf-8", help="input encoding (default: UTF-8)")
    parser.add_argument(
        "--unusual-only",
        action="store_true",
        help="skip ASCII spaces, tabs, carriage returns, and line feeds",
    )
    args = parser.parse_args()

    failed = False
    for path in args.files:
        try:
            scan_file(path, args.encoding, args.unusual_only)
        except (OSError, UnicodeError, LookupError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
