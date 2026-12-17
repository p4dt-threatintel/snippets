"""Forge a homemade MAC when each output block is XOR-linear in a secret.

Homemade signatures often look like:
    sig_block[i] = F(h_block[i], h_block[...]) XOR secret[i % k]
where h = SHA256(message) is public and F is any public function. Then one
valid (message, signature) pair gives secret[i % k] = sig_block[i] XOR F(...),
and you can sign anything. Write F to match the target's code; the rest is
generic. Collect a few pairs and check they agree before forging.
"""
import hashlib


def blocks(b, size=8):
    return [b[i:i + size] for i in range(0, len(b), size)]


def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def F(hb, i):
    """Public part of block i. Replace with the target's formula."""
    return xor(hb[i], hb[(i + 1) % len(hb)])


def recover_secret(pairs, k=3):
    secret = {}
    for msg, sig in pairs:
        hb, sb = blocks(hashlib.sha256(msg).digest()), blocks(sig)
        for i in range(len(sb)):
            s = xor(sb[i], F(hb, i))
            if secret.setdefault(i % k, s) != s:
                raise ValueError("model of F is wrong: secrets disagree")
    return secret


def forge(msg, secret, k=3):
    hb = blocks(hashlib.sha256(msg).digest())
    return b"".join(xor(F(hb, i), secret[i % k]) for i in range(len(hb)))
