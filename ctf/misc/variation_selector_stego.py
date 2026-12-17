"""Hide and reveal bytes in Unicode variation selectors.

Variation selectors are invisible, so a string that looks like one emoji
can carry a whole message. The common mapping is one selector per byte:
  U+FE00..FE0F   -> 0..15
  U+E0100..E01EF -> 16..255
Some challenges use two selectors per byte instead (high and low nibble,
both from U+FE00..FE0F); decode_nibbles handles that layout.
"""
import sys


def encode(carrier: str, data: bytes) -> str:
    out = carrier
    for b in data:
        out += chr(0xFE00 + b) if b < 16 else chr(0xE0100 + b - 16)
    return out


def decode(s: str) -> bytes:
    out = bytearray()
    for ch in s:
        cp = ord(ch)
        if 0xFE00 <= cp <= 0xFE0F:
            out.append(cp - 0xFE00)
        elif 0xE0100 <= cp <= 0xE01EF:
            out.append(cp - 0xE0100 + 16)
    return bytes(out)


def decode_nibbles(s: str) -> bytes:
    sel = [ord(c) - 0xFE00 for c in s if 0xFE00 <= ord(c) <= 0xFE0F]
    return bytes((sel[i] << 4) | sel[i + 1] for i in range(0, len(sel) - 1, 2))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        text = open(sys.argv[1], encoding="utf-8").read()
        print("byte mode  :", decode(text))
        print("nibble mode:", decode_nibbles(text))
    else:
        hidden = encode("\U0001F600", b"flag{invisible_ink}")
        print(len(hidden), "code points look like:", hidden)
        print(decode(hidden))
