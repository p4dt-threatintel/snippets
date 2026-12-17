"""Find inputs whose MD5 starts with chosen machine-code bytes.

When a program executes hash digests as code, you choose the input and the
hash becomes the instruction. Short prefixes are cheap: 2 fixed bytes take
~65k tries, 3 bytes ~16M, 4 bytes ~4G (use a GPU/hashcat or a mask). Use
None as a wildcard byte. Useful encodings (x86):
    EB xx        jmp short +xx
    68 a b c d   push imm32
    C3           ret
    E9 rel32     jmp near
"""
import hashlib
import itertools
import sys


def search(pattern, start=0, fmt=str, algo="md5"):
    """pattern: list of int|None. Inputs are fmt(counter).encode()."""
    for n in itertools.count(start):
        d = hashlib.new(algo, fmt(n).encode()).digest()
        if all(p is None or d[i] == p for i, p in enumerate(pattern)):
            return n, d


if __name__ == "__main__":
    # e.g. python3 md5_opcode_prefix_search.py "eb 02"   or   "?? c3"
    pat = [None if t == "??" else int(t, 16) for t in sys.argv[1].split()]
    n, d = search(pat)
    print(n, d.hex())
