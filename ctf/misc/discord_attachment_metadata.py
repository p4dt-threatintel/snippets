"""Dump the metadata of every message in a Discord channel you can read.

Flags hide in attachment filenames, alt text (description), embeds and
edited timestamps more often than in message text. Uses a BOT token (the
API forbids automating a normal user account). Then tries hex/base64 on
each filename stem.

    DISCORD_BOT_TOKEN=... python3 discord_attachment_metadata.py <channel_id>
"""
import base64
import binascii
import os
import sys

import requests

API = "https://discord.com/api/v10"
H = {"Authorization": f"Bot {os.environ['DISCORD_BOT_TOKEN']}"}


def history(channel):
    before = None
    while True:
        params = {"limit": 100, **({"before": before} if before else {})}
        msgs = requests.get(f"{API}/channels/{channel}/messages", headers=H, params=params, timeout=15).json()
        if not msgs:
            return
        yield from msgs
        before = msgs[-1]["id"]


def try_decode(s):
    for fn in (binascii.unhexlify, base64.b64decode):
        try:
            s = fn(s).decode()
        except Exception:
            continue
    return s


for m in history(sys.argv[1]):
    for a in m.get("attachments", []):
        stem = a["filename"].rsplit(".", 1)[0]
        print(m["timestamp"], m["author"]["username"], a["filename"], a.get("description"), "->", try_decode(stem))
    for e in m.get("embeds", []):
        print(m["timestamp"], "embed:", {k: e.get(k) for k in ("title", "description", "url", "footer")})
