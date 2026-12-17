"""Recover an AES-like key when the S-box is not a permutation.

If two S-box inputs map to the same output (S[a] == S[b]), then flipping one
plaintext byte by (a ^ b) leaves the ciphertext unchanged exactly when that
byte enters SubBytes as a or b. With an encryption oracle, scan each position
for such a plaintext byte p: the key byte is then p ^ a or p ^ b (2 candidates
per position). Filter the 2^16 combinations with any known plaintext pair.

Assumes the first round is AddRoundKey then SubBytes. Adjust `pre_xor` for
extra whitening constants mixed in before the S-box.
"""
from itertools import product


def find_collision(sbox):
    seen = {}
    for x, y in enumerate(sbox):
        if y in seen:
            return seen[y], x
        seen[y] = x
    raise ValueError("S-box is a permutation")


def key_candidates(encrypt, sbox, block=16, pre_xor=None):
    """encrypt(bytes) -> bytes is the oracle under the unknown key."""
    a, b = find_collision(sbox)
    delta = a ^ b
    pre_xor = pre_xor or [0] * block
    cands = []
    for pos in range(block):
        for p in range(256):
            pt1 = bytearray(block); pt1[pos] = p
            pt2 = bytearray(block); pt2[pos] = p ^ delta
            if encrypt(bytes(pt1)) == encrypt(bytes(pt2)):
                k = p ^ pre_xor[pos]
                cands.append((k ^ a, k ^ b))
                break
        else:
            raise RuntimeError(f"no collision found at byte {pos}")
    return cands


def recover_key(cands, check):
    """check(key_bytes) -> bool, e.g. local encrypt(pt) == known ct."""
    for combo in product(*cands):
        key = bytes(combo)
        if check(key):
            return key
    return None
