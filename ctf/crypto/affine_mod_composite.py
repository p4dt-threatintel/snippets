"""Break c = A*x + b (mod N) when you can encrypt chosen blocks.

Encrypting the all-zero block gives b. Setting one position to 1 gives
b + column_i(A). With A known, solve A*x = c - b. When N is composite and
squarefree (for example 65 = 5 * 13), invert A modulo each prime and
recombine the solutions with CRT.
"""
from functools import reduce


def recover_matrix(encrypt_vec, n):
    """encrypt_vec(list[int]) -> list[int] under the unknown A, b."""
    b = encrypt_vec([0] * n)
    cols = []
    for i in range(n):
        v = [0] * n; v[i] = 1
        ci = encrypt_vec(v)
        cols.append([ci[r] - b[r] for r in range(n)])
    A = [[cols[c][r] for c in range(n)] for r in range(n)]
    return A, b


def solve_mod_p(A, y, p):
    n = len(A)
    M = [[A[r][c] % p for c in range(n)] + [y[r] % p] for r in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col])
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, p)
        M[col] = [v * inv % p for v in M[col]]
        for r in range(n):
            if r != col and M[r][col]:
                f = M[r][col]
                M[r] = [(a - f * b) % p for a, b in zip(M[r], M[col])]
    return [M[r][n] for r in range(n)]


def crt(residues, moduli):
    N = reduce(lambda a, b: a * b, moduli)
    return sum(r * (N // m) * pow(N // m, -1, m) for r, m in zip(residues, moduli)) % N


def decrypt_block(A, b, c, primes):
    y = [ci - bi for ci, bi in zip(c, b)]
    per_p = [solve_mod_p(A, y, p) for p in primes]
    return [crt([sol[i] for sol in per_p], primes) for i in range(len(c))]
