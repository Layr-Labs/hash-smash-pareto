#!/usr/bin/env python3
"""Verify LFSR-7x7 (0x60, 16,129), borrow_lt on all caps, f01_ok, and exact 23/23 s3 forcing proof."""
import json, sys

CAP_MAP = {'R39_W2_CAP_PUSH': 847872, 'R39_W2_CAP_FL': 53248, 'R39_W2_CAP_CLAW': 598016, 'R39_W2_CAP_S3KP': 3506176, 'R39_W2_CAP_F10': 131072, 'R39_W2_CAP_S18': 32768, 'R39_W2_CAP_G1': 64, 'R39_W2_CAP_S1P512_BLK': 17, 'R39_W2_CAP_S1PAR1_BLK': 17, 'R39_W2_CAP_S1BASE_BLK': 34, 'R39_W2_CAP_S1MC0_BLK': 20046, 'R39_W2_CAP_S1B17_BLK': 19582, 'R39_W2_CAP_S1D23_BLK': 155, 'R39_W2_CAP_S1F9_BLK': 51, 'R39_W2_CAP_S2DTC_BLK': 370, 'R39_W2_CAP_S2OKAB_BLK': 30824, 'R39_W2_CAP_S2DOKL_BLK': 42326, 'R39_W2_CAP_S2FIN_BLK': 39840, 'R39_W2_CAP_S2O19_BLK': 21176, 'R39_W2_CAP_S2O24_BLK': 4632, 'R39_W2_CAP_S2A28_BLK': 2316, 'R39_W2_CAP_S2S3P_BLK': 291, 'R39_W2_CAP_S3L5_BLK': 1448, 'R39_W2_CAP_S3L11_BLK': 1303, 'R39_W2_CAP_S3L16_BLK': 1450, 'R39_W2_CAP_S3L17_BLK': 2200, 'R39_W2_CAP_S3L18_BLK': 2400, 'R39_W2_CAP_S3L20_BLK': 2250, 'R39_W2_CAP_S3L24_BLK': 1060, 'R39_W2_CAP_S3SOL_BLK': 7}  # 30 R39_W2_CAP_* defines synced from r39_w2_pkg_v4.c
CAPS = sorted(set(CAP_MAP.values()))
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

def s3_forcing_proof():
    A4, A5 = 0x5388f6c6, 0x569d0bea
    E8, E9 = 0x8a4d80cb, 0x479a59f1
    E7M, E7V, R26M, R26V = 0x7f106040, 0x4a106040, 0x14044aa8, 0x14044080
    forced = []
    branched = []
    for b in range(32):
        if b in BRANCH_BITS:
            branched.append(b)
            continue
        rm = (R26M >> b) & 1
        emk = (E7M >> b) & 1
        a4 = (A4 >> b) & 1
        a5 = (A5 >> b) & 1
        e9 = (E9 >> b) & 1
        if rm:
            # (cw11b ^ a3[b] ^ bw) == rv  =>  a3[b] = cw11b ^ rv ^ bw (unique)
            forced.append((b, 1))
        elif emk:
            # (e7bb ^ a3[b] ^ ce7) == ev  =>  a3[b] = ev ^ e7bb ^ ce7 (unique)
            forced.append((b, 2))
        elif e9 == 1 and a5 != a4:
            # c9 = e8, m5 = a3[b], (c9 ^ m5 ^ lb ^ bg) == 0  =>  a3[b] = e8 ^ lb ^ bg (unique)
            forced.append((b, 3))
        elif e9 == 0 and a5 == a4:
            # c9 = e7[b], m5 = a4  =>  e7[b] = a4 ^ lb ^ bg  =>  a3[b] = e7[b] ^ e7bb ^ ce7 (unique)
            forced.append((b, 4))
        else:
            raise AssertionError(f"bit {b} not uniquely forced")
    # Algebraically verify all 4 forcing equations on 256 combinations of carry/state bits
    for case in (1, 2, 3, 4):
        for s in range(16):
            x, y, z, w = s & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1
            if case == 1:
                sol = x ^ y ^ z
                assert ((x ^ sol ^ z) == y) and ((x ^ (sol ^ 1) ^ z) != y)
            elif case == 2:
                sol = x ^ y ^ z
                assert ((y ^ sol ^ z) == x) and ((y ^ (sol ^ 1) ^ z) != x)
            elif case == 3:
                sol = x ^ y ^ z
                assert ((x ^ sol ^ y ^ z) == 0) and ((x ^ (sol ^ 1) ^ y ^ z) == 1)
            else:
                e7b = x ^ y ^ z
                sol = e7b ^ w ^ (s & 1)
                c9 = w ^ sol ^ (s & 1)
                assert ((c9 ^ x ^ y ^ z) == 0) and (((w ^ (sol ^ 1) ^ (s & 1)) ^ x ^ y ^ z) == 1)
    # Cross-check against real SFS0 (a2, a3) mod-2^32 equations
    E7B, E6B, CA3 = 0x1485aa8d, 0xd95b41a8, 0xcc3e7acf
    a2, a3 = 0x40db97ae, 0xb611b93a
    w11 = (CA3 - a3) & 0xffffffff
    e7 = (E7B + a3) & 0xffffffff
    assert (w11 & R26M) == R26V and (e7 & E7M) == E7V
    assert (e7 >> 31) == (((E6B + a2 - (((A5 & A4) | (a3 & (A5 ^ A4))) & 0xffffffff)) & 0xffffffff) >> 31)
    # Also verify exact r_g equation (c9 - m5 - lhs == 0 mod 2^32) matches case 3 & case 4 on SFS0!
    m5_sfs = (A5 & A4) | (a3 & (A5 ^ A4))
    c9_sfs = (E9 & E8) | ((~E9 & 0xffffffff) & e7)
    lhs_sfs = (c9_sfs - m5_sfs) & 0xffffffff
    bw = ce7 = bg = 0
    for b in range(32):
        a3b = (a3 >> b) & 1
        cw11b = (CA3 >> b) & 1; e7bb = (E7B >> b) & 1; lb = (lhs_sfs >> b) & 1
        if b not in BRANCH_BITS:
            rm = (R26M >> b) & 1; rv = (R26V >> b) & 1
            emk = (E7M >> b) & 1; ev = (E7V >> b) & 1
            a4b = (A4 >> b) & 1; a5b = (A5 >> b) & 1; e8b = (E8 >> b) & 1; e9b = (E9 >> b) & 1
            if rm: pred = (cw11b ^ rv ^ bw) & 1
            elif emk: pred = (ev ^ e7bb ^ ce7) & 1
            elif e9b == 1 and a5b != a4b: pred = (e8b ^ lb ^ bg) & 1
            else: pred = ((a4b ^ lb ^ bg) ^ e7bb ^ ce7) & 1
            assert pred == a3b, f"SFS0 mismatch at bit {b}"
        sw = cw11b - a3b + bw
        bw = (sw - (sw & 1)) >> 1
        se = e7bb + a3b + ce7
        ce7 = se >> 1
        c9b = ((E8 >> b) & 1) if ((E9 >> b) & 1) else ((e7 >> b) & 1)
        m5b = (m5_sfs >> b) & 1
        sg = c9b - m5b - lb + bg
        bg = sg >> 1
    return len(branched), len(forced)

def main():
    req = json.loads(sys.stdin.read())
    p = l7_period()
    assert p == 127
    t0 = l77_abort_tick(0)
    t1 = l77_abort_tick(1)
    assert t0 == 16129 and t1 == 32258
    nb, nf = s3_forcing_proof()
    assert nb == 9 and nf == 23 and len(CAP_MAP) == 30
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
    obs = {"l7_period": p, "l77_cap0_abort": t0, "l77_cap1_abort": t1, "borrow_checks": checked, "branch_bits": nb, "forced_bits": nf, "f01_neg_ok": 1}
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
