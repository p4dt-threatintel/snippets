"""Rebuild a secret from many 'secret mod random polynomial' leaks (CRC-style).

A CRC is the remainder of the message polynomial modulo a polynomial over
GF(2). Each sample (r, f) says secret == r (mod f). Collect samples until the
combined modulus degree is larger than the secret's bit length, then merge
them with the Chinese Remainder Theorem over GF(2)[x]. Polynomials are ints:
bit i is the coefficient of x^i.
"""


def deg(p):
    return p.bit_length() - 1


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1; b >>= 1
    return r


def pdivmod(a, m):
    q, dm = 0, deg(m)
    while a and deg(a) >= dm:
        s = deg(a) - dm
        q ^= 1 << s; a ^= m << s
    return q, a


def pinv(a, m):
    """Inverse of a modulo m (extended Euclid)."""
    r0, r1, s0, s1 = m, a, 0, 1
    while r1:
        q, r = pdivmod(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, s0 ^ pmul(q, s1)
    if r0 != 1:
        raise ValueError("not coprime")
    return pdivmod(s0, m)[1]


def crt(pairs):
    """pairs: iterable of (r, f). Skips moduli that share a factor."""
    x, M = 0, 1
    for r, f in pairs:
        try:
            k = pmul(pdivmod(r ^ pdivmod(x, f)[1], f)[1], pinv(pdivmod(M, f)[1], f))
        except ValueError:
            continue
        x = x ^ pmul(M, pdivmod(k, f)[1])
        M = pmul(M, f)
        x = pdivmod(x, M)[1]
    return x, M


def to_bytes(p):
    return p.to_bytes((p.bit_length() + 7) // 8, "big")
