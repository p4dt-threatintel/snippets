# Web playbook (2026)

In 2026's highly rated writeups, web bugs clustered in four places: anything
that turns your input into a **file path**, anything that **signs or trusts a
session**, anything that **fetches a URL for you**, and anything that builds a
**query or template from your input**. Recon leaks unlocked a lot of the rest.

## 1. Recon before exploitation

- Fetch `robots.txt`, `sitemap.xml`, `/.env`, `/.git/HEAD`, `/backup`,
  `.DS_Store`. A disallowed path in `robots.txt` is a pointer, not a barrier.
- **Read the frontend JavaScript and API responses.** Several solves came from
  an endpoint returning more than the UI shows (for example a login response
  that included the token meant to be emailed).
- If source is given, map every route, then grep for the dangerous sinks:
  file opens, `render`/`include`, `fetch`/`urlopen`, raw query building,
  `pickle`/`yaml.load`, `os.system`/`popen`, and `debug=True`.
- Note the framework and versions. Known n-days in the framework or a library
  (CRLF in a server, URL-scheme parsing in a client library) were part of the
  hardest 2026 chains.

## 2. File paths (most common)

| Pattern | What to try |
|---|---|
| Parameter names a template/page/file | `../` traversal to a file you control or to `/flag*` ([LFI playbook](../lfi-playbook.md)) |
| Template name + upload feature | Upload a template containing an include of `/flag.txt` (Jinja, Pongo2, Twig...), then traverse the template parameter to your upload |
| Archive upload that gets extracted into the webroot | Put a `.php` (or other executed type) inside the zip. If command execution is blocked, just read the flag file from code |
| `basename()` or "strip slashes" fixes | They stop traversal but not access to other files in the *same* directory: look for hidden files (`.lock`, `.secret`, temp files) that name the real target |
| Arbitrary file write | Writing a shared object (`.so`) that something later loads is a path to RCE |

## 3. Sessions and signatures

- **Flask/itsdangerous cookies:** try cracking the secret with `flask-unsign`
  and a wordlist. A word-based secret is common. Then forge `is_admin`.
- **JWT:** `alg: none`, weak HMAC secret, `kid` path tricks, RS256→HS256 confusion.
- **Custom signatures:** if it's built from XORs or other linear steps, collect a
  few valid pairs and solve for the key (see [crypto](crypto.md#4-linearity-is-the-most-common-hidden-weakness)).
- **Passwords derived from public data:** if registration uses something like a
  national ID or name as a password, the format plus public info may be enough
  to log in.

## 4. SSRF into internal services

- Find any "fetch this URL" or "render this page/PDF" feature. HTML-to-PDF
  renderers (wkhtmltopdf/pdfkit) count: they fetch whatever your HTML references.
- Try `file://`, `gopher://`, `http://127.0.0.1:<port>`, `data:` URIs.
- **Werkzeug debug console on localhost:** read `/etc/machine-id`, the MAC
  address and the username via SSRF/LFI to compute the console PIN, then run code.
- If the scheme is filtered, check the client library's URL parsing for
  bypasses (whitespace or case tricks before the scheme).

## 5. Injection into queries and templates

- **NoSQL with server-side JS** (`$where`, regex built from input): break out of
  the regex and inject a boolean. Use the result count as a blind oracle and
  binary-search each character.
- **SQLi:** still common in beginner events. `sqlmap` is fine for confirmation;
  write a small script for blind extraction.
- **SSTI:** `{{7*7}}`, `${7*7}`, `{% include %}` depending on the engine.
- **CRLF injection** in headers → response splitting → XSS, cache poisoning, or
  CSP bypass.

## 6. Client-side and logic

- XSS → steal an admin's data via a headless bot; combine with cache
  poisoning or CSP gaps.
- Race conditions on one-time actions (coupons, uploads that are scanned then served).
- ReDoS can be a deliberate step to slow a check down long enough to race it.

## Tools

`curl` and Python `requests` for scripted steps; `ffuf` for paths and
parameters; `flask-unsign`, `jwt_tool`; `sqlmap`; Burp for manual poking.

## Sources (2026 writeups this was built from)

- [0xClinic](https://ctftime.org/writeup/40533) (0xL4ugh), [pdf.exe](https://ctftime.org/writeup/40538) (Mont5ab El2hwa)
- [WordPress Static Site Generator](https://ctftime.org/writeup/40638), [Meowy](https://ctftime.org/writeup/40637), [virus analyzer](https://ctftime.org/writeup/40639), [Pasty](https://ctftime.org/writeup/40640), [CVE DB](https://ctftime.org/writeup/40634), [Flowt Theory 2](https://ctftime.org/writeup/40656) (RootRunners)
- [Magic Link 1](https://ctftime.org/writeup/40694), [2](https://ctftime.org/writeup/40695), [3](https://ctftime.org/writeup/40696) (LeetSh4d0ws)
- [qaStaH nuq](https://ctftime.org/writeup/41139) (NYUSEC)
