"""List every name in a DNSSEC zone by walking its NSEC chain.

Each NSEC record names the next existing name, so starting at the apex and
following 'next' until it loops gives the full zone (NSEC3 hashes the names
and stops this). Then query TXT for each name. Needs dnspython.

    python3 dns_nsec_walk.py <server> <port> <zone>
"""
import sys

import dns.message
import dns.name
import dns.query
import dns.rdatatype


def query(server, port, name, rtype):
    q = dns.message.make_query(name, rtype, want_dnssec=True)
    return dns.query.udp(q, server, port=port, timeout=3)


def walk(server, port, zone, limit=5000):
    zone_n = dns.name.from_text(zone)
    name, seen = zone_n, []
    for _ in range(limit):
        seen.append(name)
        r = query(server, port, name, "NSEC")
        nxt = None
        for rrset in r.answer + r.authority:
            if rrset.rdtype == dns.rdatatype.NSEC and rrset.name == name:
                nxt = rrset[0].next
        if nxt is None or nxt == zone_n or nxt in seen:
            break
        name = nxt
    return seen


if __name__ == "__main__":
    server, port, zone = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    for n in walk(server, port, zone):
        txt = [rr.to_text() for rrset in query(server, port, n, "TXT").answer for rr in rrset]
        print(n.to_text(), txt if txt else "")
