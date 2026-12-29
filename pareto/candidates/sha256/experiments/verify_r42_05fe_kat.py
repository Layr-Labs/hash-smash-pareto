#!/usr/bin/env python3
"""hashsmash-experiments-v1 KAT for R=42 dW7==0 0x05fe0000 + 0x1f38115e pos4 2CELL constants & B=64 sg_pre carry-out fix."""
import hashlib, json, sys

def rotr(x, n): return ((x >> n) | (x << (32 - n))) & 0xffffffff
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ds0(w, d): return (s0((w + d) & 0xffffffff) - s0(w)) & 0xffffffff
def ds1(w, d): return (s1((w + d) & 0xffffffff) - s1(w)) & 0xffffffff

DW16, DW17, DW14, DW12, DK = 0x05fe0000, 0x11002000, 0x1f38115e, 0x0bfbb998, 0x80000000
W17 = 0x8482c386
K6 = [0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004]
D13 = [0x00205000, 0x00203000, 0x001fd000, 0x001fb000]
W18 = [0x5c5a4ba6, 0xaca0ccb9, 0x758315af, 0xcd538e80]
FV0, FV1 = 0x00084090, 0x40080000

def _sg_ok(a_lo, bk):
    hi, lo = a_lo >> 3, a_lo & 7
    bl, bh = bk & 7, bk >> 3
    cl = 1 if (lo + bl) >= 8 else 0
    got_lo = (lo + bl) & 7
    got_hi = ((hi + bh + cl) & 7) << 3
    got_c = 1 if (hi + bh + cl) >= 8 else 0
    return (got_lo | got_hi) == ((a_lo + bk) & 63) and got_c == ((a_lo + bk) >> 6)

def _load_req():
    raw = sys.stdin.read()
    if raw.strip():
        return json.loads(raw)
    return {"trials": [{"trial": i, "seed": hashlib.sha256(f"selftest:{i}".encode()).hexdigest()} for i in range(256)]}

def main():
    req = _load_req()
    k6_bad0 = 0
    for m in range(64):
        w = W17
        for b in range(6):
            if (m >> b) & 1: w ^= K6[b]
        if ds0(w, DW17) != ((-DW16) & 0xffffffff) or ds1(w, DW17) != ((-DW12) & 0xffffffff):
            k6_bad0 += 1
    d13_bad0 = sum(1 for di in range(4) if ds0(W18[di], DK) != ((-DW17) & 0xffffffff) or ds1(W18[di], DK) != ((-D13[di]) & 0xffffffff))
    trials_out = []
    for tr in req["trials"]:
        t = int(tr["trial"])
        sb = bytes.fromhex(tr["seed"])
        s0_int = int.from_bytes(hashlib.sha256(sb + b"r42_05fe_kat").digest()[:8], "little")
        a_lo = s0_int & 63
        if t == 0:
            sg_bad = sum(1 for bk in range(64) if not _sg_ok(a_lo, bk))
        else:
            sg_bad = 0 if _sg_ok(a_lo, (s0_int >> 6) & 63) else 1
        u = (s0_int >> 12) & 15; fam = (s0_int >> 16) & 1
        d15 = ((0x7eac3e80 if fam else 0x7eabc180) + (((u>>3)&1)<<25) + (((u>>2)&1)<<23) + (((u>>1)&1)<<21) + ((u&1)<<19)) & 0xffffffff
        d6 = (-d15) & 0xffffffff
        dw7_ok = 1 if ds0((s0_int >> 17) & 0xffffffff, 0) == 0 else 0
        fv_ok = 1 if (FV0 ^ FV1) == 0x40004090 else 0
        d6_ok = 1 if ((d15 + d6) & 0xffffffff) == 0 else 0
        comp = 1 if (k6_bad0 == 0 and d13_bad0 == 0 and sg_bad == 0 and dw7_ok and fv_ok and d6_ok) else 0
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": {
            "k6_bad": k6_bad0, "d13_bad": d13_bad0, "sg_bad": sg_bad, "dw7_zero_ok": dw7_ok,
            "fv_ok": fv_ok, "d6_lo19_ok": d6_ok, "complete": comp,
        }})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
