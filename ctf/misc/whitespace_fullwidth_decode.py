"""Decode space/tab binary, then normalise lookalike Unicode.

A file of only spaces and tabs is usually binary (space=0, tab=1, or the
reverse). The decoded text may itself be hex code points (ff35 ff24 ...)
for fullwidth letters; NFKC normalisation folds those back to ASCII.
"""
import re
import sys
import unicodedata


def ws_to_bytes(text, one="\t"):
    bits = "".join("1" if c == one else "0" for c in text if c in " \t")
    return bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits) - 7, 8))


def maybe_codepoints(s):
    toks = s.split()
    if toks and all(re.fullmatch(r"[0-9a-fA-F]{2,6}", t) for t in toks):
        return "".join(chr(int(t, 16)) for t in toks)
    return s


if __name__ == "__main__":
    raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    for one in ("\t", " "):
        try:
            s = ws_to_bytes(raw, one).decode("utf-8", "replace")
        except Exception:
            continue
        s = maybe_codepoints(s)
        print(f"tab={'1' if one == chr(9) else '0'}:", unicodedata.normalize("NFKC", s))
