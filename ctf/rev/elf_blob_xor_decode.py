"""Pull a data blob out of an ELF by virtual address and replay its decoding.

When `strings` shows nothing, the checker usually copies an obfuscated blob
out of .rodata at runtime and XOR-decodes it. Give the blob's address and
length (from the disassembly), then replay the same decode in Python and
dump the result so the lengths and tables inside become readable.

    python3 elf_blob_xor_decode.py ./chal 0x20d0 0xbd --key 0x36 --rolling
"""
import argparse

from elftools.elf.elffile import ELFFile


def read_vaddr(path, vaddr, size):
    with open(path, "rb") as f:
        elf = ELFFile(f)
        for sec in elf.iter_sections():
            start = sec["sh_addr"]
            if start and start <= vaddr < start + sec["sh_size"]:
                off = vaddr - start
                return sec.data()[off:off + size]
    raise ValueError("address not in any section")


def xor_decode(blob, key, rolling=False, step=1):
    out, k = bytearray(), key
    for b in blob:
        out.append(b ^ (k & 0xFF))
        if rolling:
            k = (k + step) & 0xFF
    return bytes(out)


def hexdump(b, base=0):
    for i in range(0, len(b), 16):
        chunk = b[i:i + 16]
        print(f"{base + i:08x}  {chunk.hex(' '):<48}  {''.join(chr(c) if 32 <= c < 127 else '.' for c in chunk)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("binary"); ap.add_argument("vaddr", type=lambda x: int(x, 0))
    ap.add_argument("size", type=lambda x: int(x, 0))
    ap.add_argument("--key", type=lambda x: int(x, 0), default=0)
    ap.add_argument("--rolling", action="store_true")
    a = ap.parse_args()
    blob = read_vaddr(a.binary, a.vaddr, a.size)
    hexdump(xor_decode(blob, a.key, a.rolling), a.vaddr)
