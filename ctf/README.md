# CTF snippets

Small standalone Python tools, one per technique, from our 2026 writeup study.
Each file's docstring explains the idea and how to run it. Pair them with the
[2026 playbooks](../cheatsheets/ctf-2026/README.md).

Dependencies, by snippet: `requests`, `dnspython`, `scapy`, `pyelftools`, `numpy`, `Pillow`,
`pwntools`; some need `tshark` or `one_gadget` on PATH.

## Crypto

- [`affine_mod_composite.py`](crypto/affine_mod_composite.py): Break c = A*x + b (mod N) when you can encrypt chosen blocks
- [`auto_decode_layers.py`](crypto/auto_decode_layers.py): Peel common encoding layers until a flag shows up
- [`book_cipher_distance.py`](crypto/book_cipher_distance.py): Decode a 'distance to next occurrence' book cipher
- [`factor_from_phi_multiple.py`](crypto/factor_from_phi_multiple.py): Factor n when you know any multiple of phi(n)
- [`gf2_poly_crt.py`](crypto/gf2_poly_crt.py): Rebuild a secret from many 'secret mod random polynomial' leaks (CRC-style)
- [`repeating_xor_overlap.py`](crypto/repeating_xor_overlap.py): Use a repeating XOR key against itself
- [`rsa_shared_prime_gcd.py`](crypto/rsa_shared_prime_gcd.py): Factor RSA moduli that share a prime with anything you can see
- [`rsa_threshold_oracle.py`](crypto/rsa_threshold_oracle.py): Recover a small RSA plaintext from a 'too big / fine' oracle
- [`sbox_collision_key_recovery.py`](crypto/sbox_collision_key_recovery.py): Recover an AES-like key when the S-box is not a permutation
- [`seeded_shuffle_inverse.py`](crypto/seeded_shuffle_inverse.py): Undo repeated random.shuffle() calls once the seed is known

## Web

- [`blind_boolean_extractor.py`](web/blind_boolean_extractor.py): Pull a hidden string out of any yes/no oracle with binary search
- [`env_token_pivot.py`](web/env_token_pivot.py): Turn a leaked .env into requests: find secrets and fill URL templates
- [`linear_mac_forgery.py`](web/linear_mac_forgery.py): Forge a homemade MAC when each output block is XOR-linear in a secret
- [`magic_link_replay.py`](web/magic_link_replay.py): Test a magic-link login for token disclosure and replay
- [`recon_leak_sweep.py`](web/recon_leak_sweep.py): Check the classic accidental-leak paths on a web target
- [`ssrf_redirect_server.py`](web/ssrf_redirect_server.py): Tiny redirect server for SSRF filters that only check the first URL
- [`upload_then_template_traversal.py`](web/upload_then_template_traversal.py): Upload a template, then make the renderer load it through ../ traversal
- [`urlparse_scheme_blocklist_bypass.py`](web/urlparse_scheme_blocklist_bypass.py): Check whether a scheme blocklist can be dodged with leading junk
- [`werkzeug_pin.py`](web/werkzeug_pin.py): Compute the Werkzeug debugger PIN and its trust cookie
- [`zip_webshell_reader.py`](web/zip_webshell_reader.py): Build archives that drop server-side code when the server extracts them

## Forensics

- [`bitmap_font_render.py`](forensics/bitmap_font_render.py): Render text that was hidden as rows of bits (a tiny pixel font)
- [`fix_magic_bytes.py`](forensics/fix_magic_bytes.py): Repair broken file signatures and trailers
- [`image_chained_xor.py`](forensics/image_chained_xor.py): Undo a CBC-style chained XOR applied to image pixels
- [`ip_header_covert_channel.py`](forensics/ip_header_covert_channel.py): Read data hidden in IP header fields instead of the payload
- [`pcap_http_attachments.py`](forensics/pcap_http_attachments.py): List every HTTP file transfer in a pcap and try to decode the bodies

## Reversing

- [`elf_blob_xor_decode.py`](rev/elf_blob_xor_decode.py): Pull a data blob out of an ELF by virtual address and replay its decoding
- [`invert_pipeline.py`](rev/invert_pipeline.py): Undo a chain of reversible transforms, brute-forcing small unknowns
- [`invert_stateful_check.py`](rev/invert_stateful_check.py): Invert a byte-by-byte checker that permutes positions and chains state
- [`preimage_sets_bruteforce.py`](rev/preimage_sets_bruteforce.py): Decrypt when each byte has several preimages and the key order is unknown

## Misc

- [`acrostic.py`](misc/acrostic.py): Read hidden acrostics: first (or last, or n-th) character of each line
- [`basename_sibling_files.py`](misc/basename_sibling_files.py): When a file viewer uses basename(), read the hidden files next to yours
- [`discord_attachment_metadata.py`](misc/discord_attachment_metadata.py): Dump the metadata of every message in a Discord channel you can read
- [`discord_profile_assets.py`](misc/discord_profile_assets.py): Build full-size URLs for a user's global AND per-server avatar/banner
- [`dns_ecs_subnet_sweep.py`](misc/dns_ecs_subnet_sweep.py): Ask a DNS server the same question from many 'client subnets'
- [`dns_nsec_walk.py`](misc/dns_nsec_walk.py): List every name in a DNSSEC zone by walking its NSEC chain
- [`layered_blob_peeler.py`](misc/layered_blob_peeler.py): Find and unwrap the next payload hidden inside a source file
- [`lcg_low_byte_inverse.py`](misc/lcg_low_byte_inverse.py): Invert a checker whose PRNG only matters modulo 256
- [`variation_selector_stego.py`](misc/variation_selector_stego.py): Hide and reveal bytes in Unicode variation selectors
- [`whitespace_fullwidth_decode.py`](misc/whitespace_fullwidth_decode.py): Decode space/tab binary, then normalise lookalike Unicode

## Pwn

- [`arm64_pte_bits.py`](pwn/arm64_pte_bits.py): Decode and edit AArch64 page-table entries (stage-1, 4K pages)
- [`exact_size_shellcode.py`](pwn/exact_size_shellcode.py): Build shellcode that must be exactly N bytes and avoid bad bytes
- [`fmt_leak_partial_overwrite.py`](pwn/fmt_leak_partial_overwrite.py): Format-string leak + partial overwrite of a saved return address
- [`hash_chain_trampoline.py`](pwn/hash_chain_trampoline.py): Plan a jump-to-win chain out of hash-generated instruction slots
- [`i386_execve_rop.py`](pwn/i386_execve_rop.py): 32-bit execve("/bin/sh") through int 0x80 with a small ROP chain
- [`leave_ret_pivot_ret2libc.py`](pwn/leave_ret_pivot_ret2libc.py): Short overflow -> stack pivot with leave;ret -> leak libc -> system
- [`libc_leak_to_offsets.py`](pwn/libc_leak_to_offsets.py): From one leaked libc pointer to every address you need
- [`md5_opcode_prefix_search.py`](pwn/md5_opcode_prefix_search.py): Find inputs whose MD5 starts with chosen machine-code bytes
