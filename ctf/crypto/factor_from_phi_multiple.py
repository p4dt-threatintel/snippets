"""Factor n when you know any multiple of phi(n).

A leak like f = k * phi(n) (for example e*d - 1) is enough to factor n with
the classic randomized method: write f = 2^t * u, pick random g, and look at
g^u, g^(2u), ... for a nontrivial square root of 1 modulo n.
"""
import math
import random


def factor_with_phi_multiple(n, f, tries=200):
    t, u = 0, f
    while u % 2 == 0:
        u //= 2; t += 1
    for _ in range(tries):
        g = random.randrange(2, n - 1)
        d = math.gcd(g, n)
        if d > 1:
            return d, n // d
        x = pow(g, u, n)
        for _ in range(t):
            y = pow(x, 2, n)
            if y == 1 and x not in (1, n - 1):
                p = math.gcd(x - 1, n)
                return p, n // p
            x = y
    raise RuntimeError("no factor found")


if __name__ == "__main__":
    p, q, e = 1000000007, 998244353, 65537
    n = p * q
    d = pow(e, -1, (p - 1) * (q - 1))
    print(sorted(factor_with_phi_multiple(n, e * d - 1)) == sorted((p, q)))
