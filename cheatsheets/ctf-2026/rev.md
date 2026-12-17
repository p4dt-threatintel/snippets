# Reversing playbook (2026)

Almost every 2026 rev solve followed one pattern: **find the check, rebuild it
in Python, and run it backwards.** Running the binary or brute-forcing is
rarely needed.

## 1. Triage

```bash
file bin; checksec --file=bin; strings -n 6 bin | less; ltrace/strace ./bin
```

- Note the format: ELF/PE, stripped or not, PIE. Also scripts and bytecode
  (Python `.pyc`, Java `.class`/`.jar`, .NET, PHP, JS, WASM, or an unusual
  language).
- Run it once with a dummy input to see the prompts and the failure message.
  Then find that string's references in the disassembly.

## 2. Find the constants

- **Stack strings / obfuscated blobs:** if `strings` finds nothing, look for a
  `.rodata` blob that gets copied (often into an `mmap` buffer) and XOR-decoded
  at runtime. Extract it with `pyelftools` or radare2 (`px`, `pcp`), apply the
  same XOR in Python, and read the expected length and tables from the result.
- Lookup tables, S-boxes and target arrays sit next to each other. Dump the
  whole region.

## 3. Rebuild and invert the check

- Write the checker in Python from the disassembly or decompiler output.
  Test it on a wrong input: it must reject it the same way the binary does.
- **Per-byte checks** (each output byte depends on one or two inputs): solve
  position by position, even if positions are permuted or depend on the
  previous character.
- **Pipelines** (`f3 → f4 → f8 → base64`): invert each stage in reverse order.
  Brute-force small unknowns like a global shift (256 options).
- **Many-to-one mappings:** keep a small candidate set per byte and filter by a
  known prefix/suffix or a provided hash (for example a SHA-1 of the processed
  output).
- **Complex but deterministic constraints:** hand them to `z3` instead of
  inverting by hand. Use `angr` when you just need "reach this address".

## 4. Side information counts

- Coverage files, logs or debug output can leak which branches ran. One task
  leaked the unordered set of key bytes this way.
- Given an output plus the program, you rarely need the original input.
  Invert from the output side.

## 5. Unusual languages and layers

- **Multi-layer "matryoshka" sources** (each layer is a program in another
  language that decrypts the next): don't install eight toolchains. Read each
  layer, find the few lines of real decryption logic among the noise, and port
  them to Python.
- **Web checkers:** a JS validator in `index.html` is rev. Look for invisible
  Unicode (Variation Selectors) used as an encoding, and PRNGs where only the
  low byte matters (mod 256 shortcuts).

## Tools

radare2/rizin (`aaa`, `afl`, `pdf @ main`, `axt`), Ghidra for decompiling,
gdb/pwndbg for checking values at runtime, `pyelftools`, `z3`, `angr`, and
`uncompyle6`/`pycdc`, `jadx` or `dnSpy` for bytecode.

## Sources (2026 writeups this was built from)

- [stack strings 1](https://ctftime.org/writeup/40647), [stack strings 2](https://ctftime.org/writeup/40646), [Opalist](https://ctftime.org/writeup/40649), [Coverup](https://ctftime.org/writeup/40644) (RootRunners)
- [Seen](https://ctftime.org/writeup/40657) (RootRunners), [Journey](https://ctftime.org/writeup/41152) (VG Team)
- [Snaking Revenge](https://ctftime.org/writeup/40862) (RubiyaLab), a rev/pwn crossover at a Python/Java bridge
