"""Peel common encoding layers until a flag shows up.

Tries base64/base32/hex/rot13 and every Caesar shift in a breadth-first
search, stopping at the first result that matches the flag regex.
"""
import base64
import binascii
import codecs
import re
import string
import sys


def caesar(s, k):
    up, lo = string.ascii_uppercase, string.ascii_lowercase
    tbl = str.maketrans(up + lo, up[k:] + up[:k] + lo[k:] + lo[:k])
    return s.translate(tbl)


def steps(s):
    for name, fn in (("b64", base64.b64decode), ("b32", base64.b32decode),
                     ("hex", binascii.unhexlify), ("b85", base64.b85decode)):
        try:
            out = fn(s.strip()).decode()
            if out.isprintable():
                yield name, out
        except Exception:
            pass
    yield "rot13", codecs.decode(s, "rot13")
    for k in range(1, 26):
        if k != 13:
            yield f"caesar{k}", caesar(s, k)


def peel(s, flag_re=r"[A-Za-z0-9_]+\{[^}]+\}", prefix=r"(flag|ctf)\{", depth=6):
    frontier, seen = [(s, [])], {s}
    for _ in range(depth):
        nxt = []
        for cur, path in frontier:
            for name, out in steps(cur):
                if re.search(flag_re, out) and re.search(prefix, out, re.I):
                    return path + [name], out
                if out not in seen:
                    seen.add(out); nxt.append((out, path + [name]))
        frontier = nxt
    return None


if __name__ == "__main__":
    print(peel(sys.argv[1]))
