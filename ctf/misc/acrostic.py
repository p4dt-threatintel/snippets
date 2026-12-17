"""Read hidden acrostics: first (or last, or n-th) character of each line.

Rules pages and poems love this. Prints several variants at once, skipping
list markers like '-', '*', '1.' and emoji bullets.
"""
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
lines = [re.sub(r"^\s*(?:[-*•>]|\d+[.)]|[^\w\s{}_]{1,2})\s*", "", l) for l in text.splitlines() if l.strip()]
words = [l.split() for l in lines]

print("first chars :", "".join(l[0] for l in lines if l))
print("last chars  :", "".join(l.rstrip()[-1] for l in lines if l.strip()))
print("first words :", " ".join(w[0] for w in words if w))
print("word i, line i:", "".join(w[i][0] if i < len(w) else "?" for i, w in enumerate(words)))
