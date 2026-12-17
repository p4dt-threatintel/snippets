"""Factor RSA moduli that share a prime with anything you can see.

Any other value that contains one of the primes (another modulus, a leaked
"fingerprint", a debug number) gives the factor through gcd. With many
moduli, a pairwise gcd finds every shared prime.
"""
from itertools import combinations
from math import gcd


def decrypt_with_factor(n, e, c, p):
    q = n // p
    d = pow(e, -1, (p - 1) * (q - 1))
    m = pow(c, d, n)
    return m.to_bytes((m.bit_length() + 7) // 8, "big")


def shared_primes(values):
    """values: list of ints. Returns {index: prime} for every hit."""
    hits = {}
    for (i, a), (j, b) in combinations(enumerate(values), 2):
        g = gcd(a, b)
        if 1 < g < max(a, b):
            hits.setdefault(i, g)
            hits.setdefault(j, g)
    return hits
