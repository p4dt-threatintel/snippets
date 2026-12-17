"""Undo repeated random.shuffle() calls once the seed is known.

Python's Mersenne Twister is deterministic, so shuffling a list of indices
with the same seed shows where every element went. Build that permutation
for each round and apply the inverses in reverse order. Typical pairing:
the seed is "protected" by RSA with tiny e and no padding, so it falls to an
integer e-th root (see small_e_root below).
"""
import random


def small_e_root(c, e):
    """Exact integer e-th root (works when m**e < n, so no wraparound)."""
    lo, hi = 0, 1 << (c.bit_length() // e + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** e < c:
            lo = mid + 1
        else:
            hi = mid
    if lo ** e != c:
        raise ValueError("not a perfect power")
    return lo


def unshuffle(data, seeds):
    """data was shuffled with random.seed(s); random.shuffle(x) for s in seeds."""
    out = list(data)
    for s in reversed(seeds):
        idx = list(range(len(out)))
        random.seed(s)
        random.shuffle(idx)          # shuffled[j] = original[idx[j]]
        orig = [None] * len(out)
        for j, i in enumerate(idx):
            orig[i] = out[j]
        out = orig
    return out


def bits_to_bytes(bits):
    return bytes(int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8))
