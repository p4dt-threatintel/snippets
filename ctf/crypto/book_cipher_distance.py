"""Decode a 'distance to next occurrence' book cipher.

Each number is how far the cursor moves through a known text to land on the
next password character (wrapping at the end), and the move is always to the
NEXT occurrence of that character. Try every start position: the right one is
the only one where every jump lands on the first occurrence of its character.
Line endings change positions, so try LF and CRLF versions of the book.
"""


def decode(book: str, distances, start=None):
    L = len(book)
    starts = [start] if start is not None else range(L)
    results = []
    for s in starts:
        pos, out, ok = s, [], True
        for d in distances:
            ch = book[(pos + d) % L]
            # the jump must hit the first occurrence of ch after pos
            if any(book[(pos + k) % L] == ch for k in range(1, d)):
                ok = False
                break
            out.append(ch)
            pos = (pos + d) % L
        if ok:
            results.append((s, "".join(out)))
    return results


if __name__ == "__main__":
    import sys
    text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    nums = [int(x) for x in sys.argv[2].split(",")]
    for variant in (text.replace("\r\n", "\n"), text.replace("\r\n", "\n").replace("\n", "\r\n")):
        for s, pw in decode(variant, nums):
            print(s, repr(pw))
