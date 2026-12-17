"""Find and unwrap the next payload hidden inside a source file.

Multi-language "matryoshka" puzzles hide each next stage as a long string or
byte array inside the current program. This pulls out the biggest literal
(hex, base64, or a list of numbers) so you can port the few lines of decrypt
logic to Python instead of installing every toolchain. It also tries the
common free wins (zlib, gzip, base64) and reports what each one produced.
"""
import base64
import gzip
import re
import sys
import zlib


def literals(src):
    for m in re.finditer(r"(?:0x)?[0-9a-fA-F]{64,}", src):
        yield "hex", bytes.fromhex(m.group(0).removeprefix("0x"))
    for m in re.finditer(r"[A-Za-z0-9+/]{80,}={0,2}", src):
        try:
            yield "b64", base64.b64decode(m.group(0))
        except Exception:
            pass
    for m in re.finditer(r"[\[{(]\s*((?:-?(?:0x)?[0-9a-fA-F]+\s*,\s*){32,}-?(?:0x)?[0-9a-fA-F]+)\s*[\]})]", src):
        nums = [int(x, 0) & 0xFF for x in re.split(r"\s*,\s*", m.group(1))]
        yield "array", bytes(nums)


def free_wins(blob):
    for name, fn in (("zlib", zlib.decompress), ("gzip", gzip.decompress),
                     ("b64", base64.b64decode)):
        try:
            yield name, fn(blob)
        except Exception:
            pass


if __name__ == "__main__":
    src = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    found = sorted(literals(src), key=lambda t: -len(t[1]))
    for kind, blob in found[:5]:
        print(f"[{kind}] {len(blob)} bytes, head={blob[:24]!r}")
        for name, out in free_wins(blob):
            print(f"    {name} -> {out[:80]!r}")
    if found:
        open("stage.bin", "wb").write(found[0][1])
        print("largest literal saved to stage.bin; port the decrypt routine next")
