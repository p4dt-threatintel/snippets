"""Undo a CBC-style chained XOR applied to image pixels.

Encryption was c[0] = p[0] ^ key, c[i] = p[i] ^ c[i-1] (per channel, in
raster order). Decryption only needs the ciphertext: p[i] = c[i] ^ c[i-1].
Tries per-channel and whole-buffer chaining and saves both results.
A key hidden in the file name (0x67.png) is common.
"""
import sys

import numpy as np
from PIL import Image


def unchain(flat, key):
    out = np.empty_like(flat)
    out[0] = flat[0] ^ key
    out[1:] = flat[1:] ^ flat[:-1]
    return out


path = sys.argv[1]
key = int(sys.argv[2], 0) if len(sys.argv) > 2 else 0
arr = np.array(Image.open(path).convert("RGB"), dtype=np.uint8)
h, w, c = arr.shape

per_channel = np.stack([unchain(arr[:, :, i].ravel(), key).reshape(h, w) for i in range(c)], axis=2)
Image.fromarray(per_channel).save("unchained_per_channel.png")

whole = unchain(arr.ravel(), key).reshape(h, w, c)
Image.fromarray(whole).save("unchained_whole.png")
print("wrote unchained_per_channel.png and unchained_whole.png")
