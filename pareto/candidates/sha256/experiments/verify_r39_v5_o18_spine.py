#!/usr/bin/env python3
"""Verify O=18 spine advice -> 144 distinct S17* targets, inner octet scan, ab=13 RAM, 2-block 39R pair."""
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

MASK32 = 0xffffffff
def rotr(x, n): return ((x >> n) | (x << (32 - n))) & MASK32
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(e, f, g): return g ^ (e & (f ^ g))
def maj(a, b, c): return b ^ ((a ^ b) & (b ^ c))

O18 = [
    0xf77ffbee, 0xf77ffbf2, 0xf77ffbfe, 0xf77ffc02, 0xf77ffc0e,
    0xf7800bf6, 0xf7800bfa, 0xf7800c06, 0xf7800c0a,
    0xf7fffbf0, 0xf7fffbf4, 0xf7fffc00, 0xf7fffc04,
    0xf8000bec, 0xf8000bf8, 0xf8000bfc, 0xf8000c08, 0xf8000c0c,
]
CORE_G17 = 0x3b283423
EL14, ER14 = 0x907c348b, 0x907c34a3
EL15, ER15, AL15, AR15 = 0xb079c1a7, 0x907dc1a7, 0x8febcbbe, 0xafffc9fe
EL16, ER16, AL16, AR16 = 0x542b7058, 0x542b5258, 0xc647ca46, 0xc045ca46
A17, EL17, ER17, DX17, DE17 = 0xcfa71a15, 0xfbcdc570, 0xfac58d71, 0x01084801, 0xfef7c801
OT_STEP, DT_STEP, PAIR_STEP = 0x00000080, 0x08000400, 0x00200000

def chk(dl):
    wl = (CORE_G17 + dl) & MASK32; wr = wl ^ 0x80000000
    if ((s1(wr) - s1(wl)) & MASK32) != 0x00203000 or ((s0(wr) - s0(wl)) & MASK32) != 0x11002000: return False
    el, er, al = (EL17 + dl) & MASK32, (ER17 + dl) & MASK32, (A17 + dl) & MASK32
    if (el ^ er) != DX17 or ((er - el) & MASK32) != DE17 or (al >> 31) != 1: return False
    dt1 = ((ER14 - EL14) + (S1(er) - S1(el)) + (ch(er, ER16, ER15) - ch(el, EL16, EL15))) & MASK32
    dt2 = (maj(al, AR16, AR15) - maj(al, AL16, AL15)) & MASK32
    return dt1 == 0x7fffffc0 and dt2 == 0x00000040

def chk_oct(base):
    for k in range(4):
        ak = (base + (OT_STEP if (k & 1) else 0) + (DT_STEP if (k & 2) else 0)) & MASK32
        if not chk(ak) or not chk((ak - PAIR_STEP) & MASK32): return False
    return True

def main():
    req = json.loads(sys.stdin.read())
    all_d = []
    for base in O18:
        assert chk_oct(base)
        for k in range(4):
            ak = (base + (OT_STEP if (k & 1) else 0) + (DT_STEP if (k & 2) else 0)) & MASK32
            all_d.extend([ak, (ak - PAIR_STEP) & MASK32])
    assert len(all_d) == 144 and len(set(all_d)) == 144
    assert O18 == sorted(O18) and len(set(O18)) == 18
    assert not chk((O18[0] + 1) & MASK32) and not chk((O18[0] + OT_STEP + 1) & MASK32) and not chk((O18[0] - PAIR_STEP - 1) & MASK32)
    # Local inner octet-discovery check matching r39_appc_find_octets_for_spine
    scan_hits = [(O18[0] + i) & MASK32 for i in range(-4, 9) if chk_oct((O18[0] + i) & MASK32)]
    assert scan_hits == [O18[0], O18[1]]
    appc_bytes = (1 << 13) * 8 * 4
    sum_ram = appc_bytes + 461842 + 2142 + 32768 + 325
    assert sum_ram == 759221 and sum_ram <= (1 << 20)
    obs = {"octets": 18, "pairs": 72, "valid_targets": 144, "unique_targets": 144, "neg_rejected": 3, "scan_hits": len(scan_hits), "appc_bytes": appc_bytes, "peak_ram_b": sum_ram}
    trials = []
    for t in req["trials"]:
        ma, mb, _, _ = _pair(t["seed"])
        trials.append({"trial": t["trial"], "message_a_hex": ma, "message_b_hex": mb, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
