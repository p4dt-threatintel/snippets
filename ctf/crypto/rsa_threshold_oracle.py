"""Recover a small RSA plaintext from a 'too big / fine' oracle.

RSA is multiplicative: decrypting c * s^e gives m * s (mod n). If the server
reveals whether the decrypted value is below a bound B (for example "key must
be 128 bits"), then for small s the answer flips exactly once, at s = B // m.
Binary search the largest s that is still below B, then m ~= (B - 1) // s.
Refine by checking neighbours, since the floor can be off by one.
"""


def recover(c, e, n, below_bound, B):
    """below_bound(c2) -> True if dec(c2) < B. Assumes m < B."""
    def ok(s):
        return below_bound(c * pow(s, e, n) % n)

    lo, hi = 1, 2
    while ok(hi):                # grow until it fails
        lo, hi = hi, hi * 2
    while hi - lo > 1:           # largest s with m*s < B
        mid = (lo + hi) // 2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    s = lo
    # m*s < B <= m*(s+1)  ->  m in (B/(s+1) - 1, B/s)
    low_m, high_m = B // (s + 1), (B - 1) // s
    return [m for m in range(low_m, high_m + 1) if pow(m, e, n) == c] or (low_m, high_m)
