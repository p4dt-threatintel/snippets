"""Decode and edit AArch64 page-table entries (stage-1, 4K pages).

Bare-metal or kernel pwn sometimes gives a write into the page tables.
Clearing the execute-never bits (UXN/PXN) or the read-only bit (AP[2])
on a page you control turns data into code. After the write, the TLB
still caches the old entry, so the exploit must make the program flush it
(tlbi) or touch a new mapping.
"""
BITS = {
    "valid": 0, "table/page": 1, "AttrIdx": (2, 4), "NS": 5, "AP[1] EL0": 6,
    "AP[2] RO": 7, "SH": (8, 9), "AF": 10, "nG": 11, "DBM": 51, "Contig": 52,
    "PXN": 53, "UXN/XN": 54,
}


def field(pte, spec):
    if isinstance(spec, tuple):
        lo, hi = spec
        return (pte >> lo) & ((1 << (hi - lo + 1)) - 1)
    return (pte >> spec) & 1


def describe(pte):
    out = {name: field(pte, spec) for name, spec in BITS.items()}
    out["output address"] = hex(pte & 0x0000FFFFFFFFF000)
    return out


def make_rwx(pte, el0=True):
    pte &= ~(1 << 7)                      # AP[2]=0 -> writable
    pte &= ~((1 << 53) | (1 << 54))       # PXN=0, UXN=0 -> executable
    if el0:
        pte |= 1 << 6                     # AP[1]=1 -> EL0 accessible
    return pte | (1 << 10) | 0b11         # AF set, valid page


if __name__ == "__main__":
    pte = 0x0060000040001743
    print(describe(pte))
    new = make_rwx(pte)
    print(hex(new), describe(new))
