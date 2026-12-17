# Crypto playbook (2026)

Most 2026 crypto challenges were not "break AES". They were a service or a
script with one structural mistake. Your job is to find the mistake, then the
math is usually short.

## 1. Triage (first 10 minutes)

- **Read the source and list every value you're given.** For each one, ask
  "why would the author give me this?" A leaked number is almost always the key.
- **Is there an oracle?** A service you can query (encrypt, decrypt, sign,
  verify, "check") is the most common attack surface. Note exactly what it
  returns, including error messages and timing.
- **Name the primitive:** RSA, ECC/ECDSA, block cipher (standard or custom),
  stream/XOR, hash/MAC, PRNG, classical, or "custom math".
- **Strip encodings first.** Several "crypto" tasks were just stacked encodings:
  base64 then a Caesar shift, hex then fullwidth Unicode. Try CyberChef-style
  decoding before any math.

## 2. RSA checks, in order

| Check | Signal | Attack |
|---|---|---|
| Shared factor | Notes about prime reuse, several moduli, or a "fingerprint"/diagnostic integer | `gcd(n, other)` gives `p` |
| Leaked multiple of phi | Any value tied to `e*d - 1` or `phi` | Factor `n` from a multiple of phi (the standard randomized method) |
| Related moduli | `n2 = n1 * r` or similar | Divide out what you know; rebuild phi for the bigger modulus |
| Small e | `e = 3, 5, 7` and short or unpadded messages | Integer e-th root, or Håstad broadcast if several moduli |
| Oracle on the plaintext | Server leaks a property of `c^d` (range, padding, parity) | RSA is multiplicative: send `c * s^e`, binary-search `s` (range/threshold oracle, Bleichenbacher-style) |
| Unusual algebra (matrices, quaternions) | RSA "over" another structure | Look for a linear relation between ciphertext parts; take its gcd with `n`. Reduce mod each prime and use eigenvalues/CRT |
| Classic | Close primes, small d, factordb hit | Fermat, Wiener/Boneh-Durfee, `RsaCtfTool` |

## 3. Elliptic curves

- **Does the server check that your point is on the curve?** If not, send
  points on a weaker curve. A singular curve (`y^2 = x^3`, the cusp) maps the
  discrete log to plain modular arithmetic. One query can reveal the secret scalar.
- **Partial ECDSA nonces** (top or bottom bits leaked across several
  signatures) mean a hidden number problem: build the lattice and run LLL/BKZ
  (Sage).
- Also check: repeated `r` values (nonce reuse), tiny subgroup orders, anomalous curves.

## 4. Linearity is the most common hidden weakness

If any part of the scheme is linear (XOR, affine maps, matrix multiplication,
CRC, polynomial reduction), you can solve for the secret with linear algebra.

- **Affine cipher over Z_n with chosen plaintext:** encrypt the all-zero block
  to get the offset `b`, then flip one position at a time to read each column
  of the matrix. If `n` is composite, invert mod each prime factor and use CRT.
- **"Signatures" built from XORs of hash blocks and secret blocks:** a few
  valid signatures let you solve for the secret blocks, then forge any ID.
- **CRC / "reduce modulo a random polynomial":** each sample is a congruence
  in GF(2)[x]. Collect enough with coprime moduli and combine with CRT.
- **Chained XOR (CBC-like feedback),** even over image pixels: undo the chain
  byte by byte, per channel if the hint mentions colors.

## 5. Custom block ciphers

- Check the S-box is a permutation. **If two inputs map to the same output,
  you can detect collisions with chosen plaintexts and recover the key byte by
  byte.** Narrow to a few candidates per byte, then confirm against any known
  plaintext/ciphertext pair the server gives you (for example `E(key, key)`).
- Also look for missing rounds, linear S-boxes, or a key schedule that leaks.

## 6. PRNG and seeds

- `random.seed(x)` with an `x` you can recover means every "random" step can be
  replayed. Recover the seed (often it's itself weakly encrypted, for example
  RSA with small e), then re-run the shuffles in reverse.
- Mersenne Twister with 624 outputs: clone the state (`randcrack`).

## 7. Classical and puzzle ciphers

- Book ciphers: the text is usually public (the hint names it). Watch line
  endings (LF vs CRLF): they shift every offset.
- Caesar/Vigenère/substitution: known-plaintext from the flag prefix gets you
  the key fast.

## Tools

Python with `pycryptodome`, `gmpy2` and `sympy`; SageMath for lattices,
finite fields and curves; `z3` for bit-level constraints; `RsaCtfTool` for
quick RSA checks; pwntools for talking to oracles.

## Sources (2026 writeups this was built from)

- [Relay Artifact TX-7](https://ctftime.org/writeup/41140), [Recovered Signal File](https://ctftime.org/writeup/41138) (NYUSEC)
- [Reduced Dimension](https://ctftime.org/writeup/40536), [Bitcoin](https://ctftime.org/writeup/40535) (tjcsc)
- [forgetful](https://ctftime.org/writeup/40813), [Cryptografie](https://ctftime.org/writeup/40814) (TCP1P)
- [Matrixfun II](https://ctftime.org/writeup/40653), [Going in circles](https://ctftime.org/writeup/40654), [TLS](https://ctftime.org/writeup/40652), [Tetraes](https://ctftime.org/writeup/40650), [Booking Key](https://ctftime.org/writeup/40651), [Pasty](https://ctftime.org/writeup/40640) (RootRunners)
- [The Accursed Lego Bin](https://ctftime.org/writeup/40692), [XORDECRYPT](https://ctftime.org/writeup/40697), [Eggs Over Easy](https://ctftime.org/writeup/40699) (LeetSh4d0ws)
