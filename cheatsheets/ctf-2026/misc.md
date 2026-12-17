# Misc playbook (2026)

Misc in 2026 meant: protocol features most people don't use, invisible
characters, the CTF's own platform (Discord), and long layered puzzles. Read
the title and hint literally. They usually name the trick.

## 1. Protocol tricks (DNS was the star)

- **DNSSEC with NSEC (not NSEC3) lets you list the whole zone.** Walk the chain
  from the apex (`dig +dnssec NSEC`, or `ldns-walk`), then query TXT on every
  name.
- **Split-horizon by client subnet:** DNS servers using EDNS Client Subnet
  answer differently per subnet. Add an ECS option (`dig +subnet=10.0.0.0/8`)
  and try private ranges until the answer changes.
- Also try: `AXFR`, `TXT`/`CAA`/`HINFO` records, odd record types, and
  reverse lookups.

## 2. Invisible and lookalike Unicode

- Text that looks like one emoji but is long: check for **Variation Selectors**
  (`U+FE00–FE0F`, `U+E0100–E01EF`). Each one encodes a nibble or byte.
- Files of only spaces and tabs: binary (space=0, tab=1) or the Whitespace
  language.
- Fullwidth or styled letters: normalize with `unicodedata.normalize("NFKC", s)`.
- Zero-width characters (`U+200B`–`U+200D`, `U+FEFF`): strip and decode.

```python
for ch in s: print(hex(ord(ch)), unicodedata.name(ch, "?"))
```

## 3. The CTF platform is part of the game

When a challenge says the flag is "somewhere on the Discord":
- Check per-server profiles (separate avatar and banner per server; open them
  full size), role names and colors, emoji, stickers, events and onboarding.
- Pull channel history with the API and read **message metadata**: attachment
  filenames, alt text, embeds. A hex filename that decodes to Base64 was one flag.
- Read the rules as a puzzle: acrostics (first character of each line).

## 4. Layered and "journey" puzzles

- Expect five or more layers of encoding, compression, or programs written in
  different languages. Automate each layer in Python and keep the intermediate
  outputs.
- Grep for the flag prefix at every layer. When it fails, look for the next
  container: hex, Base64, zlib magic `78 9C`, or a language keyword.

## 5. Jails and sandboxes

- Python jails: `__builtins__` tricks, `().__class__.__mro__[1].__subclasses__()`,
  `breakpoint()`, Unicode identifiers (NFKC folding), `help()`.
- Bash jails: globbing (`/???/??t`), `$0`, `${IFS}`, here-strings.

## 6. OSINT

- Reverse image search, EXIF GPS, Street View; usernames across platforms
  (`sherlock`); archived pages (Wayback). Record each pivot so you can retrace it.

## Sources (2026 writeups this was built from)

- [DiNoS](https://ctftime.org/writeup/40659), [DragoNflieS](https://ctftime.org/writeup/40655), [emoji](https://ctftime.org/writeup/40658), [Seen](https://ctftime.org/writeup/40657), [Flowt Theory 2](https://ctftime.org/writeup/40656) (RootRunners)
- [QWERTZ](https://ctftime.org/writeup/41150), [Sanity Check 2](https://ctftime.org/writeup/41151), [Discordian Citizen](https://ctftime.org/writeup/41149), [Journey](https://ctftime.org/writeup/41152) (VG Team)
- [Eggs Over Easy](https://ctftime.org/writeup/40699) (LeetSh4d0ws)
- [Clowns APT](https://ctftime.org/writeup/40537) (0xL4ugh), an OSINT chain
