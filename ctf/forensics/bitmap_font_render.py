"""Render text that was hidden as rows of bits (a tiny pixel font).

Scripts sometimes draw a message on a canvas from a list of numbers, one
number per row of each character (5x5, 8x8 ...). Turn each number into a
binary row and print the characters side by side to read them.
Example: 17 -> 10001 -> '#...#'.
"""
import json
import sys


def render(glyphs, width=5, on="#", off="."):
    """glyphs: list of characters, each a list of row integers."""
    rows = len(glyphs[0])
    lines = []
    for r in range(rows):
        line = []
        for g in glyphs:
            bits = format(g[r], f"0{width}b")
            line.append(bits.replace("1", on).replace("0", off))
        lines.append("  ".join(line))
    return "\n".join(lines)


if __name__ == "__main__":
    # usage: python3 bitmap_font_render.py '[[17,17,31,17,17],[31,4,4,4,31]]' [width]
    data = json.loads(sys.argv[1])
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    for i in range(0, len(data), 12):          # 12 characters per printed line
        print(render(data[i:i + 12], width), end="\n\n")
