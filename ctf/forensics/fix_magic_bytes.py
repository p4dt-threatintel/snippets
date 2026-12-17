"""Repair broken file signatures and trailers.

Damaged headers are a forensics classic: a PNG starting 89 00 00 00, a JPEG
with zeroed FF D8 FF, an MP4 whose 'ftyp' box name is scrambled. This guesses
the type from what survived (IHDR, JFIF, box names) and writes a fixed copy.
"""
import sys

FIXES = {
    "png":  [(0, b"\x89PNG\r\n\x1a\n")],
    "jpg":  [(0, b"\xff\xd8\xff")],
    "gif":  [(0, b"GIF89a")],
    "pdf":  [(0, b"%PDF-")],
    "zip":  [(0, b"PK\x03\x04")],
    "mp4":  [(4, b"ftyp")],
    "wav":  [(0, b"RIFF"), (8, b"WAVE")],
}
TRAILERS = {"jpg": b"\xff\xd9", "png": b"\x00\x00\x00\x00IEND\xaeB`\x82"}


def guess(data):
    head = data[:64]
    if b"IHDR" in head: return "png"
    if b"JFIF" in head or b"Exif" in head: return "jpg"
    if head[4:8].lower() in (b"ftyp", b"pfyt", b"tyfp") or b"isom" in head or b"mp4" in head[:32]: return "mp4"
    if b"WAVE" in head or b"fmt " in head: return "wav"
    if b"obj" in data[:1024] and b"endobj" in data: return "pdf"
    if b"GIF" in head or b"NETSCAPE" in data[:1024]: return "gif"
    return None


def repair(data, kind):
    data = bytearray(data)
    for off, sig in FIXES[kind]:
        data[off:off + len(sig)] = sig
    t = TRAILERS.get(kind)
    if kind == "jpg" and not data.endswith(t):
        data[-2:] = t
    if kind == "png" and b"IEND" not in data[-16:]:
        data += t
    return bytes(data)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        raw = open(path, "rb").read()
        kind = guess(raw)
        if not kind:
            print(f"{path}: unknown type, head={raw[:16].hex()}")
            continue
        out = f"{path}.fixed.{kind}"
        open(out, "wb").write(repair(raw, kind))
        print(f"{path}: looks like {kind} -> {out}")
