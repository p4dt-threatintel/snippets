"""Invert a checker whose PRNG only matters modulo 256.

JavaScript/C checkers often do  state = state * MUL + ADD  with big numbers
but only compare (state & 0xFF). Since the low byte of a sum/product only
depends on the low bytes of its inputs, reduce every constant mod 256 and
the whole check becomes a byte-level equation you can solve per position.
Toy model below: out[i] = ((inp[i] ^ prev ^ C) + K) & 0xFF, prev = out[i].
"""


def forward(inp, prev0, C, K):
    out, prev = [], prev0
    for b in inp:
        o = ((b ^ prev ^ C) + K) & 0xFF
        out.append(o)
        prev = o
    return out


def invert(target, prev0, C, K):
    inp, prev = [], prev0 & 0xFF
    C, K = C & 0xFF, K & 0xFF
    for g in target:
        inp.append(prev ^ C ^ ((g - K) & 0xFF))
        prev = g
    return bytes(inp)


if __name__ == "__main__":
    # big constants as they appear in source; only their low bytes matter
    PREV0, C, K = 0x5DEECE66D48, 0x1234567848, 0xB16B00B583
    target = forward(b"flag{mod_256_is_enough}", PREV0 & 0xFF, C & 0xFF, K & 0xFF)
    print(invert(target, PREV0, C, K))
