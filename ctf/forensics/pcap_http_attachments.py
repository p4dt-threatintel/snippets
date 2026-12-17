"""List every HTTP file transfer in a pcap and try to decode the bodies.

Answers "what was downloaded, by whom, in which frame": prints frame number,
host, URI, status, Content-Disposition filename and cookie, then exports the
objects with tshark and tries base64 on small text bodies.
Needs tshark installed.
"""
import base64
import os
import re
import subprocess
import sys

pcap = sys.argv[1]
fields = ["frame.number", "ip.src", "ip.dst", "http.host", "http.request.uri",
          "http.response.code", "http.content_disposition", "http.cookie", "http.content_type"]
cmd = ["tshark", "-r", pcap, "-Y", "http", "-T", "fields", "-E", "separator=\t"]
for f in fields:
    cmd += ["-e", f]
for line in subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines():
    cols = dict(zip(fields, line.split("\t")))
    if cols.get("http.content_disposition") or cols.get("http.request.uri"):
        print("\t".join(cols.get(f, "") for f in fields))

out = "http_objects"
os.makedirs(out, exist_ok=True)
subprocess.run(["tshark", "-r", pcap, "--export-objects", f"http,{out}"], capture_output=True)
for name in sorted(os.listdir(out)):
    body = open(os.path.join(out, name), "rb").read()
    print(f"\n== {name} ({len(body)} bytes)")
    if len(body) < 4096 and re.fullmatch(rb"[A-Za-z0-9+/=\s]+", body):
        try:
            print("base64 ->", base64.b64decode(body))
        except Exception:
            pass
