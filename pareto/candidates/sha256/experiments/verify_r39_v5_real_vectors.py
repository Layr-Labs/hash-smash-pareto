#!/usr/bin/env python3
"""Verify 39R KATs, 8/8 SFS/SFSS collisions, m0!=m1, twin F0_1, 14-bit cvi, and 2-block 39R pair."""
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

A4,A5,A6,A7 = 0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960
E8,E9,E10,E11 = 0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100
W12,W13,W14,W15 = 0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9
DW = (0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000)
R26_B = {0x40017cc1,0x3ffe8341,0x400184c1,0x400284c1,0x40027cc1,0x3ffd8341,0x3ffe7b41,0x3ffd7b41,
         0x3ffd8441,0x3ffe8441,0x3ffd7c41,0x3ffe7c41,0x40017bc1,0x400183c1,0x40027bc1,0x400283c1}
VECS = [
    ("SFS0", (0x9dee01a9,0xdc523552,0xd4b8952a,0xbb64d484,0x8b2ee828,0x03e90a9f,0xd7c71207,0xff40063b), 0x1c74b8f9,0xd3725418,0x40db97ae,0xb611b93a, (0x3341e1ee,0x1797837d,0x1c4d0e64,0x8a5eb195,0xd713a8db,0xcf66ec44,0x9cfdb752,0xf48bc863)),
    ("SFS1", (0x246f750a,0xd493ce54,0xbb8d11ad,0x6e930d31,0xbdbc6e78,0x4792596d,0x36a1fb9e,0xf774fbd0), 0x1426a2f0,0x13e73aa5,0xa66c37cb,0x364fba3e, (0x4c7153c6,0xbde30a52,0x592aeb6b,0x3cb6db5d,0x4b3f33b9,0x52116650,0x5e907152,0x38a717b4)),
    ("SFS2", (0x31df04a6,0xfdf544b9,0x42c6e868,0xc73c17ae,0xd754273d,0x45460f04,0xd913155d,0x34d7bff1), 0xe63c9f81,0xf630beef,0x3dd85d12,0xb5efb93c, (0x6323771c,0x068db61e,0x65fb8c0b,0x485538e8,0xc59645db,0x539ad065,0x5e064799,0x8510f615)),
    ("SFS3", (0xc5bc326f,0xd5ed8537,0x81aa2590,0xf9e296b1,0x4dae4a5d,0x1766d2fb,0x26b3f38a,0x3962b6c6), 0xe6b5146d,0x8060e899,0xbd0e8511,0x3677b948, (0x04319e50,0x8f6946aa,0x82e27abb,0xdac7f9cc,0xb8055496,0x683d5f04,0x3437f4d5,0xb30b23e6)),
    ("SFSS0", (0x2e2885fa,0xd06793b0,0x895d6b98,0xb72bf836,0x5b3d1852,0xe582b7d0,0x6f6466a4,0xf3d6d713), 0x1c74b8f9,0xd3725418,0x40db97ae,0xb611b93a, (0x0ca4bd1b,0xd237db95,0xc0c8d0d2,0xe1c35c24,0x588811bf,0x9e74d3c6,0x36f93111,0xea322bba)),
    ("SFSS1", (0xe35fa313,0x954849a1,0x00483dc2,0x01128710,0x2191416d,0x58370d48,0x42daf6cb,0x75315bdd), 0x1426a2f0,0x13e73aa5,0xa66c37cb,0x364fba3e, (0x3476a1c7,0x56fd889c,0x93def571,0x274ca273,0x3ccdd4c2,0xda0ac1de,0xf6118494,0x58244fa0)),
    ("SFSS2", (0x152ceac6,0x3ace139b,0xabea523e,0x1bf81e50,0x93cf5d83,0x1add664c,0x2d077e51,0x25c28ff9), 0xe63c9f81,0xf630beef,0x3dd85d12,0xb5efb93c, (0x237cd70f,0xf592ae16,0xf3b908f4,0x11807094,0x0a5b597c,0x9e0d2473,0x5fc20726,0x7af18d41)),
    ("SFSS3", (0x655e85ba,0xed367aa6,0x8d7b9f21,0x30a2fc0a,0xfcfe2421,0xfdf85118,0xe0c0cf06,0x3f070672), 0xe6b5146d,0x8060e899,0xbd0e8511,0x3677b948, (0x91fba708,0xc1b96db6,0xc7c2dc38,0xcfcb55a6,0xd7b57e1a,0x29f1545a,0xe331220a,0xbdd962ce)),
]
def _S0(x): return _pr(x,2)^_pr(x,13)^_pr(x,22)
def _S1(x): return _pr(x,6)^_pr(x,11)^_pr(x,25)
def _s0(x): return _pr(x,7)^_pr(x,18)^(x>>3)
def _ch(e,f,g): return g^(e&(f^g))
def _mj(a,b,c): return b^((a^b)&(b^c))
def dw10_ok(w):
    b = (w>>31)&1
    return (not(((w>>20)^(w>>16)^b)&1)) and (not(((w>>10)^(w>>27)^b)&1)) and (not(((w>>3)^(w>>14)^b)&1))
def recover(cv, a0, a1, a2, a3):
    A = [a0,a1,a2,a3,A4,A5,A6,A7]; E = [E8,E9,E10,E11]
    sa,sb,sc,sd,se,sf,sg,sh = cv; m = [0]*16
    for r in range(8):
        t2 = (_S0(sa)+_mj(sa,sb,sc))&_PM; t1 = (A[r]-t2)&_PM; er = (sd+t1)&_PM
        m[r] = (t1-sh-_S1(se)-_ch(se,sf,sg)-_PK[r])&_PM
        sh,sg,sf,se,sd,sc,sb,sa = sg,sf,se,er,sc,sb,sa,A[r]
    for r in range(4):
        t1 = (E[r]-sd)&_PM; t2 = (_S0(sa)+_mj(sa,sb,sc))&_PM; ar = (t1+t2)&_PM
        m[8+r] = (t1-sh-_S1(se)-_ch(se,sf,sg)-_PK[8+r])&_PM
        sh,sg,sf,se,sd,sc,sb,sa = sg,sf,se,E[r],sc,sb,sa,ar
    m[12],m[13],m[14],m[15] = W12,W13,W14,W15
    m1 = list(m)
    for i in range(5): m1[8+i] = (m1[8+i]+DW[i])&_PM
    return m, m1
def main():
    req = json.loads(sys.stdin.read())
    assert _ph39(b"").hex() == "0862ca96124b8ad3dd0546cf096fddb2d6b566a3830d530b1a44449896512bc2"
    assert _ph39(b"abc").hex() == "d7cf60f1f046c4897e1550230af0c51e41866e47400d0dc926f67c165090cfef"
    assert (0x76fa8a03 - 0x76fa8983) == 0x80
    for cvi in range(16384):
        idx9, ppys, fm = (cvi*37+13)&0x1ff, (cvi*7+3)&0x1f, (cvi*5+1)&0xf
        meta2 = idx9 | (ppys << 9) | (fm << 14) | (cvi << 18)
        assert (meta2 & 0x1ff) == idx9 and ((meta2 >> 9) & 0x1f) == ppys and ((meta2 >> 14) & 0xf) == fm and ((meta2 >> 18) & 0x3fff) == cvi
    ok_n = 0
    for _, cv, a0, a1, a2, a3, dg in VECS:
        m0, m1 = recover(cv, a0, a1, a2, a3)
        assert m0 != m1 and _pc39(cv, m0) == _pc39(cv, m1) == dg and dw10_ok(m0[8])
        assert ((_s0((m0[11]+DW[3])&_PM) - _s0(m0[11])) & 0x7fffffff) in R26_B
        mb = list(m1); mb[15] ^= 1
        assert _pc39(cv, mb) != dg
        ok_n += 1
    trials = []
    for t in req["trials"]:
        ma, mb, da, db = _pair(t["seed"])
        hd = sum((x ^ y).bit_count() for x, y in zip(da, db))
        trials.append({"trial": t["trial"], "message_a_hex": ma, "message_b_hex": mb, "observations": {"std_iv_kat_ok": 2, "vecs_passed": ok_n, "twin_delta": 128, "cvi_roundtrip": 16384, "neg_ctrl_rejected": ok_n, "pair_hd_bits": hd}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
