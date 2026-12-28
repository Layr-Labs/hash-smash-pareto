import hashlib, json, struct, sys

M32 = 0xFFFFFFFF
DW4, DW13, DW11, IMG6 = 0x8303c180, 0x7cfc3e80, 0xffe03000, 0xffe03000
DW15, DW14, DW10, DW9 = 0xeeffe000, 0x0a020000, 0x0c03b998, 0x4001843f
W16_REF, W15_L, W14_L = 0xd758a53a, 0x95393ca9, 0xcb105a25
X12, X13, DW12_BASE = 0x0e0ba674, 0x85045e80, 0x01f59e2c
TGT12 = (-DW11 - IMG6) & M32
B31 = 0x80000000

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
def ds0(w, d): return (s0((w + d) & M32) - s0(w)) & M32
def s0_T(b): return (((b << 7) | (b >> 25)) ^ ((b << 18) | (b >> 14)) ^ (b << 3)) & M32
def cc(d, x): c = d ^ x; return ((c & 1) == 0) and ((((c >> 1) ^ d) & ((~x) & 0x7FFFFFFF)) == 0)
def par(x): return x.bit_count() & 1

def gf_build(d, x, tgt):
    y = s0(x)
    if not cc(d, x) or not cc(tgt, y): return None
    r = [0]*32; pv = 0; rhs = 0
    def add(m, v):
        nonlocal pv, rhs
        vm = (-v) & M32
        for i in range(31, -1, -1):
            bm = 1 << i
            if m & bm:
                if pv & bm:
                    m ^= r[i]; vm ^= (M32 if (rhs & bm) else 0)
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
    x = fb & (~pv & M32)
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

def check_all_512():
    seen = set(); ok12 = ok13 = ok4 = ok_aff = base_hit = 0
    pv13_0 = pv12_0 = None; r13_bad = r12_bad = 0; r13_0 = r12_0 = None
    for t in range(512):
        rc = s7_rc(t); vv = s7_vv(t); d12 = (rc - DW4) & M32
        seen.add(d12)
        if d12 == DW12_BASE: base_hit += 1
        g12 = gf_build(d12, X12, TGT12)
        if g12:
            r, pv, rhs = g12
            w0 = gf_solve(r, pv, rhs, 0); fm = (~pv) & M32; vary = 0
            for b in range(32):
                if fm & (1 << b): vary |= gf_solve(r, pv, rhs, 1 << b) ^ w0
            vm = (~vary) & M32; gv = (~w0) & vm
            if vm == X12 and gv == vv and ds0(w0, d12) == TGT12: ok12 += 1
            if pv == 0xAE2BA674 and r[21] == 0x00220001 and r[29] == 0x22000100 and r[31] == 0x80110000:
                if ((rhs >> 21) & 1) == 1 and ((rhs >> 29) & 1) == 0 and ((rhs >> 31) & 1) == 1:
                    ok_aff += 1
            if pv12_0 is None: pv12_0, r12_0 = pv, r
            elif pv != pv12_0 or any(r[b] != r12_0[b] for b in range(32) if (pv12_0 >> b) & 1): r12_bad += 1
        g13 = gf_build(DW13, X13, (-d12) & M32)
        if g13:
            r, pv, rhs = g13
            if ds0(gf_solve(r, pv, rhs, 0), DW13) == ((-d12) & M32): ok13 += 1
            if pv13_0 is None: pv13_0, r13_0 = pv, r
            elif pv != pv13_0 or any(r[b] != r13_0[b] for b in range(32) if (pv13_0 >> b) & 1): r13_bad += 1
        g4 = gf_build(DW4, X13, (-d12) & M32)
        if g4 and ds0(gf_solve(*g4, 0), DW4) == ((-d12) & M32): ok4 += 1
    f13_sum = 512 * (1 << (32 - pv13_0.bit_count()))
    return {"distinct_d12": len(seen), "base_hit": base_hit, "g12_ok": ok12, "g12_aff_ok": ok_aff,
            "g13_ok": ok13, "g4_ok": ok4, "r13_bad": r13_bad, "r12_bad": r12_bad,
            "f13_sum": f13_sum, "f13_is_2p22": int(f13_sum == (1 << 22)),
            "f12_dim": 32 - pv12_0.bit_count(), "f12_vm_int": X12}

def parity_trial(sb, ti):
    h = hashlib.sha256(sb + b"S7-F12F13" + struct.pack(">Q", ti)).digest()
    t = struct.unpack_from("<I", h, 0)[0] & 511
    d12 = (s7_rc(t) - DW4) & M32
    g12 = gf_build(d12, X12, TGT12); g13 = gf_build(DW13, X13, (-d12) & M32); g4 = gf_build(DW4, X13, (-d12) & M32)
    ok = 0; bad = 0
    for j in range(4):
        fb = struct.unpack_from("<I", h, 4 + 4*j)[0]
        w12 = gf_solve(*g12, fb); w13 = gf_solve(*g13, fb ^ 0x42690001); w4 = gf_solve(*g4, fb ^ 0x69420002)
        ml = [0]*40
        ml[1]=0x11111111; ml[2]=0x22222222; ml[3]=0x33333333; ml[4]=w4; ml[5]=0x55555555
        ml[12]=w12; ml[13]=w13; ml[14]=W14_L; ml[15]=W15_L
        ml[0] = (W16_REF - s1(ml[14]) - ml[9] - s0(ml[1])) & M32
        mr = list(ml)
        mr[4]=(mr[4]+DW4)&M32; mr[9]=(mr[9]+DW9)&M32; mr[10]=(mr[10]+DW10)&M32; mr[11]=(mr[11]+DW11)&M32
        mr[12]=(mr[12]+d12)&M32; mr[13]=(mr[13]+DW13)&M32; mr[14]=(mr[14]+DW14)&M32; mr[15]=(mr[15]+DW15)&M32
        for r in range(16, 21):
            ml[r] = (s1(ml[r-2]) + ml[r-7] + s0(ml[r-15]) + ml[r-16]) & M32
            mr[r] = (s1(mr[r-2]) + mr[r-7] + s0(mr[r-15]) + mr[r-16]) & M32
        if ((mr[16]-ml[16])&M32)==B31 and mr[17]==ml[17] and mr[18]==ml[18] and mr[19]==ml[19] and mr[20]==ml[20] and ((ds0(w12,d12)+DW11+IMG6)&M32)==0:
            ok += 1
        else:
            bad += 1
    return {"twin_id": t, "exp40_ok": ok, "exp40_bad": bad,
            "f12_dim": 32 - g12[1].bit_count(), "f13_dim": 32 - g13[1].bit_count(), "complete": 1}

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        if ti == 0:
            obs = check_all_512(); p0 = parity_trial(sb, 0)
            obs["exp40_ok"] = p0["exp40_ok"]; obs["exp40_bad"] = p0["exp40_bad"]; obs["complete"] = 1
        else:
            obs = parity_trial(sb, ti)
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
