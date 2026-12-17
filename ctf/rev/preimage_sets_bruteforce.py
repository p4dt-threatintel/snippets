"""Decrypt when each byte has several preimages and the key order is unknown.

Setup seen in rev: c = M(M(p) ^ k[i % L]) with a many-to-one byte map M, and
a side channel (coverage, logs) leaked the SET of key bytes but not their
order. Plan: build preimage sets for M, try every ordering of the key bytes
(L! is fine for L <= 9), keep orderings where every byte has a printable
preimage, then confirm with the provided hash.
"""
import hashlib
from itertools import permutations, product


def preimages(M):
    pre = {}
    for x in range(256):
        pre.setdefault(M(x), []).append(x)
    return pre


def candidates(ct, key_bytes, M, prefix=b"", printable=range(0x20, 0x7f)):
    pre = preimages(M)
    L = len(key_bytes)
    for order in permutations(key_bytes):
        per_pos = []
        for i, c in enumerate(ct):
            inner = [y ^ order[i % L] for y in pre.get(c, [])]
            opts = [p for v in inner for p in pre.get(v, []) if p in printable]
            if i < len(prefix):
                opts = [p for p in opts if p == prefix[i]]
            if not opts:
                break
            per_pos.append(opts)
        else:
            yield order, per_pos


def solve(ct, key_bytes, M, sha1_hex=None, prefix=b"", limit=100000):
    for order, per_pos in candidates(ct, key_bytes, M, prefix):
        for n, combo in enumerate(product(*per_pos)):
            if n > limit:
                break
            pt = bytes(combo)
            if sha1_hex is None or hashlib.sha1(pt).hexdigest() == sha1_hex:
                return order, pt
    return None
