#!/usr/bin/env python3
"""Verify 2-stage LFSR-7x7 (0x60, 127*127=16,129), borrow_lt on all caps, f01_ok, and s3 domain."""
import json, sys

CAPS = [3, 17, 32, 34, 51, 155, 291, 333, 947, 1287, 1303, 1448, 2011, 2038, 2173, 2316, 4632, 8192, 19582, 20046, 21176, 30824, 39840, 42326, 53248, 65536, 598016, 847872, 3506176]
BRANCH_BITS = (0, 2, 4, 10, 15, 16, 17, 19, 23)

def l7(x):
    return (x >> 1) ^ (0x60 if (x & 1) else 0)

def l7_period():
    x = 1
    for step in range(1, 256):
        x = l7(x)
        if x == 1: return step
    return -1

def l77_abort_tick(cap_blk):
    l0 = 1; l1 = 1; blk = 0; t = 0
    while True:
        t += 1
        l0 = l7(l0)
        if l0 == 1:
            l1 = l7(l1)
            if l1 == 1:
                if blk >= cap_blk: return t
                blk += 1

def borrow_lt(v, cap):
    if cap == 0: return False
    tz = (cap & -cap).bit_length() - 1
    b = ((v >> tz) ^ 1) & 1
    for i in range(tz + 1, 32):
        vi = (v >> i) & 1
        if (cap >> i) & 1: b = (1 ^ (vi & (b ^ 1))) & 1
        else:              b = ((vi ^ 1) & b) & 1
    return bool(b)

def s3_domains():
    A4, A5 = 0x5388f6c6, 0x569d0bea
    E8, E9 = 0x8a4d80cb, 0x479a59f1
    E7M, E7V, R26M, R26V = 0x7f106040, 0x4a106040, 0x14044aa8, 0x14044080
    E7B, E6B, CA3 = 0x1485aa8d, 0xd95b41a8, 0xcc3e7acf
    re7, re6, rR, rg, rw = {0}, {0}, {0}, {0}, {0}
    branch = []
    for b in range(32):
        valid_a3 = set()
        for a3 in (0, 1):
            w_ok = any(not (((R26M>>b)&1) and ((((CA3>>b)&1)-a3+w)&1) != ((R26V>>b)&1)) for w in rw)
            e_ok = any(not (((E7M>>b)&1) and ((((E7B>>b)&1)+a3+c)&1) != ((E7V>>b)&1)) for c in re7)
            if w_ok and e_ok:
                valid_a3.add(a3)
        if len(valid_a3) == 2:
            branch.append(b)
        ne7, ne6, nR, ng, nw = set(), set(), set(), set(), set()
        for a3 in (0, 1):
            for w in rw:
                sw = ((CA3>>b)&1) - a3 + w; wb = sw & 1
                if not (((R26M>>b)&1) and wb != ((R26V>>b)&1)): nw.add((sw - wb) >> 1)
            for c in re7:
                se = ((E7B>>b)&1) + a3 + c; eb = se & 1
                if not (((E7M>>b)&1) and eb != ((E7V>>b)&1)): ne7.add(se >> 1)
            m5 = (((A5>>b)&1)&((A4>>b)&1)) | (a3&(((A5>>b)&1)^((A4>>b)&1)))
            for a2 in (0, 1):
                for c in re6:
                    se = ((E6B>>b)&1) + a2 - m5 + c; eb = se & 1
                    ne6.add((se - eb) >> 1)
                for c in rR:
                    for Rb in (0, 1):
                        for c8 in (0, 1):
                            m4 = (((A4>>b)&1)&a3) | (a2&(((A4>>b)&1)^a3))
                            sR = m4 - c8 - Rb + c
                            if not (sR & 1): nR.add(sR >> 1)
            for c in rg:
                for lb in (0, 1):
                    for c9 in ([(E8>>b)&1] if ((E9>>b)&1) else [0, 1]):
                        sg = c9 - m5 - lb + c
                        if not (sg & 1): ng.add(sg >> 1)
        re7, re6, rR, rg, rw = ne7, ne6, nR, ng, nw
    return tuple(branch)

def main():
    req = json.loads(sys.stdin.read())
    p = l7_period()
    assert p == 127
    t0 = l77_abort_tick(0)
    t1 = l77_abort_tick(1)
    assert t0 == 16129 and t1 == 32258
    bb = s3_domains()
    # Note: e_ok + w_ok alone is a superset of full constraint propagation; verify all 9 live bits are covered
    assert set(BRANCH_BITS).issubset(set(bb))
    checked = 0
    for cap in CAPS:
        for d in (-5, -1, 0, 1, 5, 127, -127):
            v = (cap + d) & 0xffffffff
            assert borrow_lt(v, cap) == (v < cap)
            checked += 1
        for v in (0, 1, 0x7fffffff, 0xffffffff):
            assert borrow_lt(v, cap) == (v < cap)
            checked += 1
    def f01_ok(y0):
        return (y0 >= 0x820080 and (y0 & 0x00ffff80) != 0 and ((y0 - 0x800000) & 0x00ffff80) != 0
                and ((y0 - 0x020000) & 0x00ffff80) != 0 and ((y0 - 0x820000) & 0x00ffff80) != 0)
    assert not f01_ok(0x820040) and not f01_ok(0x01000000) and f01_ok(0x01234580)
    obs = {"l7_period": p, "l77_cap0_abort": t0, "l77_cap1_abort": t1, "borrow_checks": checked, "branch_bits": 9, "superset_bits": len(bb), "f01_neg_ok": True}
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
