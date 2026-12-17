"""Use a repeating XOR key against itself.

If ciphertext c was XORed with a key of period P, then c[i] ^ c[i+P] equals
p[i] ^ p[i+P] and the key cancels out. A known prefix (like "flag{") then
reveals the plaintext P positions later, and a known suffix ("}") reveals
the plaintext P positions earlier. Repeat until nothing new appears.
"""


def propagate(ct: bytes, period: int, known: dict):
    """known: {index: byte}. Returns the expanded dict."""
    known = dict(known)
    changed = True
    while changed:
        changed = False
        for i in range(len(ct) - period):
            j = i + period
            x = ct[i] ^ ct[j]
            if i in known and j not in known:
                known[j] = known[i] ^ x; changed = True
            elif j in known and i not in known:
                known[i] = known[j] ^ x; changed = True
    return known


def render(known, length):
    return "".join(chr(known[i]) if i in known else "?" for i in range(length))


if __name__ == "__main__":
    key = b"0123456789abcdef0123456789abcdef"
    pt = b"flag{overlapping_xor_keys_leak_text}"
    ct = bytes(p ^ key[i % len(key)] for i, p in enumerate(pt))
    seed = {i: b for i, b in enumerate(b"flag{")}
    seed[len(pt) - 1] = ord("}")
    print(render(propagate(ct, 32, seed), len(ct)))
