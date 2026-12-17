# Forensics playbook (2026)

2026 forensics was mostly about **looking where the viewer doesn't show you**:
metadata, header fields, bytes after the end marker, and layers of encoding.

## 1. Triage any file

```bash
file x; exiftool x; binwalk x; strings -n 6 x | head -50; xxd x | head
```

- **Check comments and metadata first.** A GIF comment held Base64 JavaScript
  that drew the flag in a pixel font. Decode it and run or re-implement it.
- **Check the magic bytes.** If `file` says "data", compare the first and last
  bytes with the expected signature (PNG `89 50 4E 47`, JPEG `FF D8 FF ... FF D9`,
  MP4 `ftyp` box at offset 4, ZIP `50 4B 03 04`). Patch them with `dd conv=notrunc`.
  One repaired file often hints at how to fix the next.
- **Look past the end.** Data appended after IEND/EOF is a classic; carve with
  `binwalk -e` or `foremost`.

## 2. Images

- PNG/BMP: `zsteg -a`, `pngcheck`. JPEG: `steghide`, `stegseek` with rockyou.
- If the hint mentions XOR, chaining or feedback, decrypt pixels yourself
  with Pillow (per channel), then look at the result.
- Pixel fonts / bitmaps encoded as integers: each number is a row; convert to
  binary and print it as `#`/space.

## 3. Packet captures

- Start with the overview: `tshark -qz conv,tcp`, `-qz io,phs`, then filter by
  protocol.
- **HTTP:** filter by host or URI, then export objects
  (`tshark --export-objects http,out/`). Flags were in attachment bodies, often
  Base64.
- **Correlate across a session:** follow IDs (job IDs, cookies) from request to
  response to download. Hash response bodies to prove two transfers are the
  same file.
- **Covert channels in headers:** if the hint mentions a field, extract that field
  across packets (IP ID, fragment offset, TTL, TCP sequence numbers) with
  `tshark -T fields -e ip.frag_offset ...` and decode the sequence. Visible
  payloads are often decoys.

## 4. Disk and VM images

- `.vmdk`/`.qcow2`: attach with `qemu-nbd` (`modprobe nbd`, `qemu-nbd -c /dev/nbd0 img`)
  and mount read-only, or convert with `qemu-img convert -O raw`.
- Raw/dd images: `mmls`, `fls -r`, `icat` (sleuthkit); check deleted files.
- Look for hidden dotfiles at the root and in home directories, shell history,
  browser profiles.
- If the intended path is "log in", you can usually just edit `/etc/shadow` on
  the mounted copy, but reading the files directly is faster.

## 5. Memory

- `volatility3`: `windows.pslist`, `cmdline`, `filescan`, `dumpfiles`,
  `linux.bash`. Clipboard, notepad and browser processes are common hiding spots.

## 6. Logs and "signals"

- Long strings in logs: try Base64, then a Caesar shift, using the flag prefix
  as known plaintext.
- Audio: spectrogram (`sox x.wav -n spectrogram`), SSTV, DTMF, Morse.

## Sources (2026 writeups this was built from)

- [Beyond the Surface](https://ctftime.org/writeup/41162), [DraftBox AI](https://ctftime.org/writeup/41160), [Fix Your Ship](https://ctftime.org/writeup/41137), [qaStaH nuq](https://ctftime.org/writeup/41139), [Recovered Signal File](https://ctftime.org/writeup/41138) (NYUSEC)
- [VMware](https://ctftime.org/writeup/40681) (Lappung)
- [Mahashamshan](https://ctftime.org/writeup/40691), [XORDECRYPT](https://ctftime.org/writeup/40697) (LeetSh4d0ws)
