"""From one leaked libc pointer to every address you need.

Given any leaked libc address and the libc file (or a libc.rip lookup on
the leaked low 12 bits), compute the base and print system, /bin/sh,
__free_hook/__malloc_hook (old glibc), environ and the one_gadget list if
the tool is installed. Works whatever the leak came from: GOT read, format
string, or a program that just prints its own libc base.
"""
import shutil
import subprocess
import sys

from pwn import ELF

libc_path, sym, leak = sys.argv[1], sys.argv[2], int(sys.argv[3], 0)
libc = ELF(libc_path, checksec=False)
libc.address = leak - (libc.symbols[sym] if sym != "base" else 0)
assert libc.address & 0xFFF == 0, "base not page aligned: wrong symbol or wrong libc"

print(f"base     {hex(libc.address)}")
for name in ("system", "execve", "puts", "environ", "__free_hook", "__malloc_hook", "_IO_list_all"):
    if name in libc.symbols:
        print(f"{name:12} {hex(libc.symbols[name])}")
binsh = next(libc.search(b"/bin/sh\x00"))
print(f"/bin/sh  {hex(binsh)}")
if shutil.which("one_gadget"):
    for off in subprocess.run(["one_gadget", "-r", libc_path], capture_output=True, text=True).stdout.split():
        print(f"one_gadget {hex(libc.address + int(off))}")
