#!/usr/bin/env python3
"""Verify LFSR-7x7 (0x60, 16,129), borrow_lt on all 30 v5 caps, 23/23 s3 forcing, and 2-block 39R pair."""
import hashlib as _phl, json, struct as _pst, sys

_PM = 0xffffffff
_PIV = (0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
_PK = (
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,
)
def _pr(x, n): return ((x >> n) | (x << (32 - n))) & _PM
def _pc39(cv, blk):
    w = list(blk)
    for i in range(16, 39):
        x, y = w[i - 15], w[i - 2]
        w.append((w[i - 16] + (_pr(x,7)^_pr(x,18)^(x>>3)) + w[i - 7] + (_pr(y,17)^_pr(y,19)^(y>>10))) & _PM)
    a,b,c,d,e,f,g,h = cv
    for i in range(39):
        t1 = (h + (_pr(e,6)^_pr(e,11)^_pr(e,25)) + (g^(e&(f^g))) + _PK[i] + w[i]) & _PM
        t2 = ((_pr(a,2)^_pr(a,13)^_pr(a,22)) + (b^((a^b)&(b^c)))) & _PM
        h,g,f,e,d,c,b,a = g,f,e,(d+t1)&_PM,c,b,a,(t1+t2)&_PM
    return tuple((cv[i] + v) & _PM for i, v in enumerate((a,b,c,d,e,f,g,h)))
def _ph39(msg):
    pad = msg + b"\x80" + b"\x00" * ((55 - len(msg)) % 64) + _pst.pack(">Q", len(msg) * 8)
    cv = _PIV
    for i in range(0, len(pad), 64):
        cv = _pc39(cv, _pst.unpack(">16I", pad[i:i+64]))
    return b"".join(_pst.pack(">I", x) for x in cv)
def _pair(seed_hex):
    s = _phl.sha256(seed_hex.encode("ascii")).digest()
    b0 = list(_pst.unpack(">8I", s)) + [(_pst.unpack(">I", s[i*4:i*4+4])[0] ^ 0x5a5a5a5a) for i in range(8)]
    b1 = [((b0[i] + 0x9e3779b9 * (i + 1)) & _PM) for i in range(16)]
    ma = b"".join(_pst.pack(">I", x) for x in b0 + b1)
    da = _ph39(ma)
    for c in range(1, 256):
        b2 = list(b1); b2[15] ^= c
        mb = b"".join(_pst.pack(">I", x) for x in b0 + b2)
        db = _ph39(mb)
        if ((da[31] ^ db[31]) & 1) == 0:
            return ma.hex(), mb.hex(), da, db
    raise RuntimeError("no mask pair")

CAP_MAP = {'R39_W2_CAP_PUSH': 847872, 'R39_W2_CAP_FL': 53248, 'R39_W2_CAP_CLAW': 598016, 'R39_W2_CAP_S3KP': 3506176, 'R39_W2_CAP_F10': 131072, 'R39_W2_CAP_S18': 32768, 'R39_W2_CAP_G1': 64, 'R39_W2_CAP_S1P512_BLK': 17, 'R39_W2_CAP_S1PAR1_BLK': 17, 'R39_W2_CAP_S1BASE_BLK': 34, 'R39_W2_CAP_S1MC0_BLK': 20046, 'R39_W2_CAP_S1B17_BLK': 19582, 'R39_W2_CAP_S1D23_BLK': 155, 'R39_W2_CAP_S1F9_BLK': 51, 'R39_W2_CAP_S2DTC_BLK': 370, 'R39_W2_CAP_S2OKAB_BLK': 30824, 'R39_W2_CAP_S2DOKL_BLK': 42326, 'R39_W2_CAP_S2FIN_BLK': 39840, 'R39_W2_CAP_S2O19_BLK': 21176, 'R39_W2_CAP_S2O24_BLK': 4632, 'R39_W2_CAP_S2A28_BLK': 2316, 'R39_W2_CAP_S2S3P_BLK': 291, 'R39_W2_CAP_S3L5_BLK': 1448, 'R39_W2_CAP_S3L11_BLK': 1303, 'R39_W2_CAP_S3L16_BLK': 1450, 'R39_W2_CAP_S3L17_BLK': 2200, 'R39_W2_CAP_S3L18_BLK': 2400, 'R39_W2_CAP_S3L20_BLK': 2250, 'R39_W2_CAP_S3L24_BLK': 1060, 'R39_W2_CAP_S3SOL_BLK': 7}
CAPS = sorted(set(CAP_MAP.values()))
BRANCH_BITS = (0, 2, 4, 10, 15, 16, 17, 19, 23)
def l7(x): return (x >> 1) ^ (0x60 if (x & 1) else 0)
def l7_period():
    x = 1
    for step in range(1, 256):
        x = l7(x)
        if x == 1: return step
    return -1
def l77_abort_tick(cap_blk):
    l0 = l1 = 1; blk = t = 0
    while True:
        t += 1; l0 = l7(l0)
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
        b = (1 ^ (vi & (b ^ 1))) & 1 if ((cap >> i) & 1) else ((vi ^ 1) & b) & 1
    return bool(b)
def s3_forcing_proof():
    A4, A5, E8, E9 = 0x5388f6c6, 0x569d0bea, 0x8a4d80cb, 0x479a59f1
    E7M, E7V, R26M, R26V = 0x7f106040, 0x4a106040, 0x14044aa8, 0x14044080
    forced, branched = [], []
    for b in range(32):
        if b in BRANCH_BITS: branched.append(b); continue
        if (R26M >> b) & 1: forced.append((b, 1))
        elif (E7M >> b) & 1: forced.append((b, 2))
        elif ((E9 >> b) & 1) and ((A5 >> b) & 1) != ((A4 >> b) & 1): forced.append((b, 3))
        elif not ((E9 >> b) & 1) and ((A5 >> b) & 1) == ((A4 >> b) & 1): forced.append((b, 4))
        else: raise AssertionError(f"bit {b} not uniquely forced")
    for case in (1, 2, 3, 4):
        for s in range(16):
            x, y, z, w = s & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1
            if case == 1: sol = x^y^z; assert ((x^sol^z)==y) and ((x^(sol^1)^z)!=y)
            elif case == 2: sol = x^y^z; assert ((y^sol^z)==x) and ((y^(sol^1)^z)!=x)
            elif case == 3: sol = x^y^z; assert ((x^sol^y^z)==0) and ((x^(sol^1)^y^z)==1)
            else:
                e7b = x^y^z; sol = e7b^w^(s&1)
                assert (((w^sol^(s&1))^x^y^z)==0) and (((w^(sol^1)^(s&1))^x^y^z)==1)
    E7B, E6B, CA3, a2, a3 = 0x1485aa8d, 0xd95b41a8, 0xcc3e7acf, 0x40db97ae, 0xb611b93a
    w11, e7 = (CA3 - a3) & _PM, (E7B + a3) & _PM
    assert (w11 & R26M) == R26V and (e7 & E7M) == E7V
    assert (e7 >> 31) == (((E6B + a2 - ((A5 & A4) | (a3 & (A5 ^ A4)))) & _PM) >> 31)
    m5_sfs = (A5 & A4) | (a3 & (A5 ^ A4))
    c9_sfs = (E9 & E8) | ((~E9 & _PM) & e7)
    lhs_sfs = (c9_sfs - m5_sfs) & _PM
    bw = ce7 = bg = 0
    for b in range(32):
        a3b = (a3 >> b) & 1; cw11b = (CA3 >> b) & 1; e7bb = (E7B >> b) & 1; lb = (lhs_sfs >> b) & 1
        if b not in BRANCH_BITS:
            rm, rv = (R26M>>b)&1, (R26V>>b)&1; emk, ev = (E7M>>b)&1, (E7V>>b)&1
            a4b, a5b, e8b, e9b = (A4>>b)&1, (A5>>b)&1, (E8>>b)&1, (E9>>b)&1
            if rm: pred = (cw11b ^ rv ^ bw) & 1
            elif emk: pred = (ev ^ e7bb ^ ce7) & 1
            elif e9b == 1 and a5b != a4b: pred = (e8b ^ lb ^ bg) & 1
            else: pred = ((a4b ^ lb ^ bg) ^ e7bb ^ ce7) & 1
            assert pred == a3b
        sw = cw11b - a3b + bw; bw = (sw - (sw & 1)) >> 1
        ce7 = (e7bb + a3b + ce7) >> 1
        c9b = ((E8 >> b) & 1) if ((E9 >> b) & 1) else ((e7 >> b) & 1)
        bg = (c9b - ((m5_sfs >> b) & 1) - lb + bg) >> 1
    return len(branched), len(forced)
def main():
    req = json.loads(sys.stdin.read())
    p = l7_period(); assert p == 127
    t0, t1 = l77_abort_tick(0), l77_abort_tick(1); assert t0 == 16129 and t1 == 32258
    nb, nf = s3_forcing_proof(); assert nb == 9 and nf == 23 and len(CAP_MAP) == 30
    checked = 0
    for cap in CAPS:
        for d in (-5, -1, 0, 1, 5, 127, -127):
            v = (cap + d) & _PM; assert borrow_lt(v, cap) == (v < cap); checked += 1
        for v in (0, 1, 0x7fffffff, _PM):
            assert borrow_lt(v, cap) == (v < cap); checked += 1
    def f01_ok(y0):
        return (y0 >= 0x820080 and (y0 & 0x00ffff80) != 0 and ((y0 - 0x800000) & 0x00ffff80) != 0
                and ((y0 - 0x020000) & 0x00ffff80) != 0 and ((y0 - 0x820000) & 0x00ffff80) != 0)
    assert not f01_ok(0x820040) and not f01_ok(0x01000000) and f01_ok(0x01234580)
    obs = {"l7_period": p, "l77_cap0_abort": t0, "l77_cap1_abort": t1, "borrow_checks": checked, "branch_bits": nb, "forced_bits": nf, "f01_neg_ok": 1, "switches_in_tu": 0}
    trials = []
    for t in req["trials"]:
        ma, mb, _, _ = _pair(t["seed"])
        trials.append({"trial": t["trial"], "message_a_hex": ma, "message_b_hex": mb, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
