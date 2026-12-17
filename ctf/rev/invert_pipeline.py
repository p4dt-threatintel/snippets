"""Undo a chain of reversible transforms, brute-forcing small unknowns.

Write each forward stage as a pair (forward, inverse), list them in the
order the program applies them, and run the inverses backwards. Unknown
small parameters (a shift 0-255, a single-byte key) are tried exhaustively,
keeping only outputs that look like a flag. Toy stages: substitution table,
index-dependent shift, base64.
"""
import base64
import re
from itertools import product


def make_sub(table):
    inv = [0] * 256
    for i, v in enumerate(table):
        inv[v] = i
    return (lambda b: bytes(table[x] for x in b), lambda b: bytes(inv[x] for x in b))


def make_shift(k):
    return (lambda b: bytes((x + k + i) & 0xFF for i, x in enumerate(b)),
            lambda b: bytes((x - k - i) & 0xFF for i, x in enumerate(b)))


B64 = (base64.b64encode, base64.b64decode)


def invert(output, stage_builders, param_ranges, flag_re=rb"^[\x20-\x7e]*\{[\x20-\x7e]+\}$"):
    """stage_builders: list of callables(params) -> (fwd, inv)."""
    hits = []
    for params in product(*param_ranges):
        data = output
        try:
            for build in reversed(stage_builders):
                data = build(params)[1](data)
        except Exception:
            continue
        if re.match(flag_re, data):
            hits.append((params, data))
    return hits


if __name__ == "__main__":
    import random
    table = list(range(256)); random.Random(1).shuffle(table)
    stages = [lambda p: make_sub(table), lambda p: make_shift(p[0]), lambda p: B64]
    data = b"flag{undo_each_stage_backwards}"
    for st in stages:
        data = st((42,))[0](data)
    print(invert(data, stages, [range(256)]))
