"""Invert a byte-by-byte checker that permutes positions and chains state.

Many checkers loop like this:
    state = init
    for k in range(n):
        pos = perm(k)                     # which input index is checked
        expect = f(table[k], state, k)    # what that byte must be
        if inp[pos] != expect: fail
        state = g(state, inp[pos])        # next step depends on this byte
Because the expected byte only depends on known values, you can run the loop
forwards and WRITE inp[pos] instead of checking it. Fill in perm/f/g from
the disassembly; the skeleton below uses toy versions.
"""


def rol8(x, r=1):
    r &= 7
    return ((x << r) | (x >> (8 - r))) & 0xFF


def solve(table, n, init, perm, f, g):
    inp = bytearray(n)
    state = init
    for k in range(n):
        pos = perm(k, n)
        inp[pos] = f(table[k], state, k) & 0xFF
        state = g(state, inp[pos]) & 0xFF
    return bytes(inp)


if __name__ == "__main__":
    # toy model so the file runs: permutation by a stride coprime to n
    flag = b"flag{replay_the_loop_forwards}"
    n = len(flag)
    perm = lambda k, n: (k * 7) % n
    f = lambda t, s, k: t ^ rol8(s, k)
    g = lambda s, b: s + b
    table, s = [], 0x5A                       # build the table the binary would hold
    for k in range(n):
        b = flag[perm(k, n)]
        table.append(b ^ rol8(s, k))
        s = g(s, b) & 0xFF
    print(solve(table, n, 0x5A, perm, f, g))
