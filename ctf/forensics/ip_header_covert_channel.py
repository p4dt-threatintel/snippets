"""Read data hidden in IP header fields instead of the payload.

Covert channels often sit in fields tools don't show by default: IP ID,
fragment offset, TTL, TCP sequence numbers, window size. A repeated decoy
payload is a strong hint to look at the headers. This collects one field per
matching packet, optionally sorts by a key taken from the payload, and
prints the low bytes as text.

    python3 ip_header_covert_channel.py cap.pcap --contains "POST /api" \
        --field id --order-bytes 4:8
"""
import argparse

from scapy.all import IP, Raw, rdpcap

ap = argparse.ArgumentParser()
ap.add_argument("pcap")
ap.add_argument("--contains", default="", help="only packets whose raw bytes contain this")
ap.add_argument("--field", default="id", help="IP field: id, frag, ttl, tos, flags")
ap.add_argument("--order-bytes", help="sort by int(payload[a:b]) e.g. 4:8")
a = ap.parse_args()

rows = []
for pkt in rdpcap(a.pcap):
    if IP not in pkt:
        continue
    raw = bytes(pkt[Raw].load) if Raw in pkt else b""
    if a.contains and a.contains.encode() not in bytes(pkt):
        continue
    val = int(getattr(pkt[IP], a.field))
    key = len(rows)
    if a.order_bytes:
        lo, hi = map(int, a.order_bytes.split(":"))
        key = int.from_bytes(raw[lo:hi], "big")
    rows.append((key, val))

rows.sort()
print(f"{len(rows)} packets")
print("low byte :", bytes(v & 0xFF for _, v in rows))
print("high byte:", bytes((v >> 8) & 0xFF for _, v in rows))
