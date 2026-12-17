# CTF playbooks from 2026 writeups

Six category playbooks, built by reading highly rated 2026 CTF writeups and
writing down what actually worked, in our own words. The goal: for a new
challenge, know what to check first.

| Playbook | Built from |
|---|---|
| [Crypto](crypto.md) | 15 writeups |
| [Web](web.md) | 13 writeups |
| [Forensics](forensics.md) | 9 writeups |
| [Reversing](rev.md) | 7 writeups |
| [Misc](misc.md) | 10 writeups |
| [Pwn basics](pwn.md) | 9 writeups |

See also: [File inclusion (LFI/RFI) playbook](../lfi-playbook.md).

## How the writeups were chosen

1. Indexed every 2026 writeup on [CTFtime](https://ctftime.org/writeups) (590
   writeups, 61 events) in December 2026, following CTFtime's robots.txt (10 s
   delay, reference use only).
2. CTFtime doesn't publish per-writeup ratings, so writeups were ranked by the
   author team's CTFtime rating (2026 points plus half of 2025 points).
3. Took the top ~14 per category, max 4 per team so one team can't dominate.
   Writeups with no tags were only used if the team was in the 2026 top 100.
4. Dropped writeups that were link-only to sites we couldn't read, or that
   didn't actually verify their flag.

About 55 writeups were usable. That's a small sample: treat the "most common"
lists as strong hints, not statistics.

## Attack surface at a glance (2026 sample)

| Category | What showed up most |
|---|---|
| Crypto | Oracles you can query (encrypt/decrypt/verify), hidden linearity, RSA key-generation slips (shared primes, leaked multiples of phi), missing point validation on curves |
| Web | File paths (traversal, upload-then-execute, template include), forgeable sessions/signatures, SSRF into internal services, recon leaks (`robots.txt`, `.env`) |
| Forensics | Metadata and comments, pcaps (HTTP objects, abused header fields), broken file signatures, disk images to mount, stacked encodings |
| Rev | Re-implement the checker and invert it; constants hidden in an XOR-decoded blob; transformation pipelines to reverse |
| Misc | Protocol features (DNS), invisible Unicode, platform OSINT (Discord), multi-layer "matryoshka" puzzles |
| Pwn | `win()` reachable by a partial overwrite, format-string leaks, constrained shellcode, stack pivots, signed-index bugs |

All writeups belong to their authors; each playbook links the ones it drew on.
