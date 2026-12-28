import json, math

def rr(x, n): return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def ds0(w, d): return (s0((w + d) & 0xFFFFFFFF) - s0(w)) & 0xFFFFFFFF
def s0_T(b): return (((b << 7) | (b >> 25)) ^ ((b << 18) | (b >> 14)) ^ (b << 3)) & 0xFFFFFFFF
def cc(d, x): c = d ^ x; return ((c & 1) == 0) and ((((c >> 1) ^ d) & ((~x) & 0x7FFFFFFF)) == 0)
def par(x): return x.bit_count() & 1

def gf_build(d, x, tgt):
    y = s0(x)
    if not cc(d, x) or not cc(tgt, y): return None
    r = [0]*32; pv = 0; rhs = 0
    def add(m, v):
        nonlocal pv, rhs
        vm = (-v) & 0xFFFFFFFF
        for i in range(31, -1, -1):
            bm = 1 << i
            if m & bm:
                if pv & bm:
                    m ^= r[i]; vm ^= (0xFFFFFFFF if (rhs & bm) else 0)
                else:
                    r[i] = m; pv |= bm; rhs |= (vm & bm); return True
        return vm == 0
    cx = d ^ x; cy = tgt ^ y
    for b in range(31):
        bit = 1 << b
        if (x & bit) and not add(bit, 1 if ((cx >> 1) & bit) else 0): return None
        if (y & bit) and not add(s0_T(bit), 1 if ((cy >> 1) & bit) else 0): return None
    return r, pv, rhs

def gf_solve(r, pv, rhs, fb):
    x = fb & (~pv & 0xFFFFFFFF)
    for i in range(32):
        bm = 1 << i
        if (pv & bm) and ((((rhs & bm) != 0) ^ par(r[i] & x)) != 0): x |= bm
    return x

def s7_rc(t):
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t >> i) & 1 for i in range(9)]
    p78 = t7 | t8
    return ((1<<2)|(t0<<3)|((t0^1)<<4)|(t0<<5)|((t1^1)<<6)|(t1<<7)|(3<<8)
            |((t2^1)*0x1C00)|(t2<<13)|(t3<<14)|((t4^1)<<16)|(t4<<17)|(t5<<18)|(1<<19)
            |((t6^1)*0xF00000)|(t6<<24)|((t7^1)<<26)|((t7^t8^1)<<27)|((p78^1)*0x70000000)|(p78<<31))

def s7_vv(t):
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t >> i) & 1 for i in range(9)]
    return (((t0^1)<<2)|(t0<<4)|((t1^1)<<5)|(t1<<6)|((t2^1)<<9)|(t2<<10)|(t3<<13)
            |((t4^1)<<15)|(t4<<16)|(t5<<17)|(t6<<19)|(t7<<25)|((t8^1)<<26)|(t8<<27))

DW4, DW13, DW11, IMG6 = 0x8303c180, 0x7cfc3e80, 0xffe03000, 0xffe03000
X12, X13, DW12_BASE = 0x0e0ba674, 0x85045e80, 0x01f59e2c
TGT12 = (-DW11 - IMG6) & 0xFFFFFFFF

seen = set(); ok12 = ok13 = ok4 = ok_aff = base_hit = 0
pv13_0 = pv12_0 = None; r13_bad = r12_bad = 0; r13_0 = r12_0 = None
for t in range(512):
    rc = s7_rc(t); vv = s7_vv(t); d12 = (rc - DW4) & 0xFFFFFFFF
    seen.add(d12)
    if d12 == DW12_BASE: base_hit += 1
    g12 = gf_build(d12, X12, TGT12)
    if g12:
        r, pv, rhs = g12
        w0 = gf_solve(r, pv, rhs, 0); fm = (~pv) & 0xFFFFFFFF; vary = 0
        for b in range(32):
            if fm & (1 << b): vary |= gf_solve(r, pv, rhs, 1 << b) ^ w0
        vm = (~vary) & 0xFFFFFFFF; gv = (~w0) & vm
        if vm == X12 and gv == vv and ds0(w0, d12) == TGT12: ok12 += 1
        if pv == 0xAE2BA674 and r[21] == 0x00220001 and r[29] == 0x22000100 and r[31] == 0x80110000:
            if ((rhs >> 21) & 1) == 1 and ((rhs >> 29) & 1) == 0 and ((rhs >> 31) & 1) == 1:
                ok_aff += 1
        if pv12_0 is None: pv12_0, r12_0 = pv, r
        elif pv != pv12_0 or any(r[b] != r12_0[b] for b in range(32) if (pv12_0 >> b) & 1): r12_bad += 1
    g13 = gf_build(DW13, X13, (-d12) & 0xFFFFFFFF)
    if g13:
        r, pv, rhs = g13
        if ds0(gf_solve(r, pv, rhs, 0), DW13) == ((-d12) & 0xFFFFFFFF): ok13 += 1
        if pv13_0 is None: pv13_0, r13_0 = pv, r
        elif pv != pv13_0 or any(r[b] != r13_0[b] for b in range(32) if (pv13_0 >> b) & 1): r13_bad += 1
    g4 = gf_build(DW4, X13, (-d12) & 0xFFFFFFFF)
    if g4 and ds0(gf_solve(*g4, 0), DW4) == ((-d12) & 0xFFFFFFFF): ok4 += 1

# Verify algebraic t5,t6 forcing relations match g13 sheet on all 512 twins
f13_sum = 512 * (1 << (32 - pv13_0.bit_count()))
obs = {
    "distinct_d12": len(seen),
    "base_hit": base_hit,
    "g12_ok": ok12,
    "g12_aff_ok": ok_aff,
    "g13_ok": ok13,
    "g4_ok": ok4,
    "r13_bad": r13_bad,
    "r12_bad": r12_bad,
    "f13_sum": f13_sum,
    "f13_is_2p22": int(f13_sum == (1 << 22)),
    "f12_dim": 32 - pv12_0.bit_count(),
    "f12_vm_hex": f"{X12:08x}",
}
import sys as _sys
_req = json.loads(_sys.stdin.read() or "{}")
_trs = _req.get("trials") or [{"trial": 0}]
_out = [{"trial": int(_t.get("trial", _i)), "message_a_hex": None, "message_b_hex": None, "observations": obs} for _i, _t in enumerate(_trs)]
_sys.stdout.write(json.dumps({"schema_version": 1, "trials": _out}, separators=(",", ":")) + "\n")
