"""Check the classic accidental-leak paths on a web target.

robots.txt, sitemap, .env, .git, backups and editor swap files gave away
flags or tokens in plenty of 2026 web challenges. Prints anything that
returns 200 with a body that isn't the generic 404 page.
"""
import sys

import requests

PATHS = ["robots.txt", "sitemap.xml", ".env", ".env.local", ".env.bak", ".git/HEAD",
         ".git/config", ".svn/entries", ".DS_Store", "backup.zip", "backup.tar.gz",
         "index.php.bak", "index.php~", ".index.php.swp", "config.php.bak", "app.py",
         "server.js", "package.json", "Dockerfile", "docker-compose.yml",
         ".well-known/security.txt", "admin", "debug", "console", "api", "swagger.json",
         "openapi.json", "graphql", "flag", "flag.txt"]

base = sys.argv[1].rstrip("/")
s = requests.Session()
s.verify = len(sys.argv) < 3
baseline = s.get(f"{base}/this-should-not-exist-{id(s)}", timeout=10).text
for p in PATHS:
    try:
        r = s.get(f"{base}/{p}", timeout=10, allow_redirects=False)
    except requests.RequestException as e:
        print(f"ERR  {p}: {e}")
        continue
    if r.status_code != 404 and r.text != baseline:
        print(f"{r.status_code}  /{p}  ({len(r.content)} bytes)")
        if p in ("robots.txt", ".env", ".git/HEAD") and r.status_code == 200:
            print("    " + r.text[:400].replace("\n", "\n    "))
