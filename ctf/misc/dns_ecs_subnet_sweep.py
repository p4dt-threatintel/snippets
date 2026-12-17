"""Ask a DNS server the same question from many 'client subnets'.

With EDNS Client Subnet (ECS) a resolver can answer differently depending
on the subnet you claim to be in. Split-horizon setups then leak internal
answers to anyone who sends an internal subnet. This sweeps common private
and loopback ranges and prints every answer that differs from the baseline.
Needs dnspython.

    python3 dns_ecs_subnet_sweep.py 1.2.3.4 53 flag.example.com TXT
"""
import sys

import dns.edns
import dns.message
import dns.query

server, port, name = sys.argv[1], int(sys.argv[2]), sys.argv[3]
rtype = sys.argv[4] if len(sys.argv) > 4 else "TXT"

SUBNETS = ["127.0.0.1/32", "10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16",
           "100.64.0.0/10", "169.254.0.0/16", "0.0.0.0/0"]
SUBNETS += [f"10.{a}.{b}.1/32" for a, b in [(0, 0), (1, 1), (10, 10), (13, 37), (42, 42), (133, 7)]]
SUBNETS += [f"192.168.{c}.1/32" for c in (0, 1, 13, 37, 100)]


def ask(subnet=None):
    opts = []
    if subnet:
        addr, plen = subnet.split("/")
        opts = [dns.edns.ECSOption(addr, int(plen))]
    q = dns.message.make_query(name, rtype, use_edns=0, options=opts)
    r = dns.query.udp(q, server, port=port, timeout=3)
    return sorted(rr.to_text() for rrset in r.answer for rr in rrset)


base = ask()
print("no ECS:", base)
for s in SUBNETS:
    try:
        ans = ask(s)
    except Exception as e:
        ans = [f"error: {e}"]
    if ans != base:
        print(f"{s:18} -> {ans}")
