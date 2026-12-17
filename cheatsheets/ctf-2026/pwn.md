# Pwn basics playbook (2026)

Scoped to the basics for now: stack bugs, shellcode and simple leaks. Heap and
kernel material is listed at the end for later.

## 1. Triage

```bash
file chal; checksec --file=chal; ./chal
```

Note the architecture, PIE, NX, the canary and RELRO. Then answer three questions:
1. **Is there a `win()`** or `system("/bin/sh")`? Then you only need control of RIP.
2. **Does the program print an address** (a "debug" line, a leak)? Authors often
   give you a pointer on purpose.
3. **Is there RWX memory** (`mmap` with `PROT_EXEC`)? Then it's a shellcode task.

## 2. Pick the technique

| Situation | Technique |
|---|---|
| Overflow, no PIE, `win()` exists | ret2win: cyclic pattern → offset → address of `win` |
| PIE, but a leak or a fixed low offset | **Partial overwrite:** change only the low 1–2 bytes of a saved return address to point at `win` |
| `printf(user_input)` | Leak with `%N$p` (canary, return address, libc); write with `%n` (pwntools `fmtstr_payload`) |
| Out-of-bounds index into an array on the stack | Compute which index/offset reaches the saved RIP. **Sanitizers (ASAN) don't stop logic bugs** that stay inside mapped memory |
| Signed comparison on an index | Negative values pass `idx < max`: point backwards at whatever sits before the array |
| NX on, libc available | Leak a GOT entry with `puts@plt`, return to `main`, identify libc (libc.rip / libc-database), then `system("/bin/sh")` |
| Small overflow, can't fit a chain | **Stack pivot:** overwrite saved `rbp`/`ebp` (or a register the epilogue uses for `esp`), then `leave; ret` into your buffer |
| RWX buffer, exact length | Shellcode padded with NOPs to the exact size; `asm(shellcraft.sh())` |
| Code built from hashes or filtered bytes | Brute-force inputs whose hash (or allowed bytes) form the opcodes you need: `jmp`, `push addr; ret` |

## 3. Workflow

1. Reproduce locally with the same libc (`pwninit` patches the binary).
2. Find the offset (`cyclic`, `cyclic_find`) and check in gdb/pwndbg.
3. Write the exploit in pwntools with `process()`/`remote()` switchable.
4. Expect the remote to differ: stack alignment (add a `ret` gadget), libc
   version, buffering. Retry probabilistic exploits in a loop.

## 4. Later (not in the basics yet)

- Heap (tcache poisoning, House of Apple/FSOP), kernel page-table or `modprobe_path`
  tricks, and language-boundary bugs (Python↔Java bridges leading to native
  code execution). All showed up in 2026, but we're leaving them for the end.

## Sources (2026 writeups this was built from)

- [atomizer](https://ctftime.org/writeup/40648), [hashchain](https://ctftime.org/writeup/40645), [hashchain v2](https://ctftime.org/writeup/40641), [asan-bazar](https://ctftime.org/writeup/40642) (RootRunners)
- [Shellcode: 1.11](https://ctftime.org/writeup/40777), [Shellcode: 2.22](https://ctftime.org/writeup/40776), [poni barn](https://ctftime.org/writeup/40778) (GrimSec Ops)
- [Snaking Revenge](https://ctftime.org/writeup/40862) (RubiyaLab)
- For a step-by-step basics path, see the 2025 pwn series on [ian.nl/blog](https://ian.nl/blog).
