#!/usr/bin/env python3
"""hashsmash-experiments-v1 KAT for R=42 dW7==0 0x05fe0000 + 0x1f38115e pos4 2CELL constants & B=64 sg_pre carry-out fix."""
import hashlib, json, sys
M32 = 0xffffffff
def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ds0(w, d): return (s0((w + d) & M32) - s0(w)) & M32
def ds1(w, d): return (s1((w + d) & M32) - s1(w)) & M32
DW16, DW17, DW14, DW12, DK = 0x05fe0000, 0x11002000, 0x1f38115e, 0x0bfbb998, 0x80000000
W17 = 0x0486c3c4
K6 = [0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004]
D13 = [0x00205000, 0x00203000, 0x001fd000, 0x001fb000]
W18 = [0x5c5a4ba6, 0xaca0ccb9, 0x758315af, 0xcd538e80]
D15_B = (0x7eabc180, 0x7eac3e80)
FV_B = (0x00084090, 0x40080000)
FM6 = 0x415c4090
WF_WIT_BASE = (0x2a8b5ed2, 0xdeabaa6c)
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
    if ds0(w, DW17) != ((-DW16) & M32) or ds1(w, DW17) != ((-DW12) & M32):
      k6_bad0 += 1
  d13_bad0 = sum(1 for di in range(4) if ds0(W18[di], DK) != ((-DW17) & M32) or ds1(W18[di], DK) != ((-D13[di]) & M32))
  trials_out = []
  for tr in req["trials"]:
    t = int(tr["trial"])
    sb = bytes.fromhex(tr["seed"])
    h = hashlib.sha256(sb + b"r42_05fe_kat").digest()
    s0_int = int.from_bytes(h[:8], "little")
    w_rand = int.from_bytes(h[8:12], "little")
    a_lo = s0_int & 63
    bk = (s0_int >> 6) & 63
    sg_bad = sum(1 for bki in range(64) if not _sg_ok(a_lo, bki)) if t == 0 else (0 if _sg_ok(a_lo, bk) else 1)
    fam = (s0_int >> 16) & 1
    d15_0 = D15_B[fam]
    d6_0 = (-d15_0) & M32
    w6_wit = WF_WIT_BASE[fam]
    fv_ok = 1 if (ds0(w6_wit, d6_0) == ((-DW14) & M32) and (w6_wit & FM6) == FV_B[fam] and ds0(w6_wit ^ 0x10, d6_0) != ((-DW14) & M32)) else 0
    km = (s0_int >> 17) & 63
    wk = W17
    for b in range(6):
      if (km >> b) & 1: wk ^= K6[b]
    k6_neg_rej = 1 if (ds0(wk, DW17) == ((-DW16) & M32) and ds1(wk, DW17) == ((-DW12) & M32) and ds0(wk ^ 1, DW17) != ((-DW16) & M32)) else 0
    # Non-tautological check: dW7=0 implies zero differential on random w_rand vs nonzero dW17 produces nonzero ds0
    d15_ds0_ok = 1 if ((D15_B[1] - D15_B[0]) == 0x7d00 and ds0(w6_wit, d6_0) == ((-DW14) & M32) and ds0(w_rand, DW17) != 0) else 0
    w_neg_ds0_lo16 = ds0(w_rand, DW17) & 0xffff
    comp = 1 if (k6_bad0 == 0 and d13_bad0 == 0 and sg_bad == 0 and k6_neg_rej and fv_ok and d15_ds0_ok) else 0
    trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": {
      "k6_bad": k6_bad0, "d13_bad": d13_bad0, "sg_bad": sg_bad,
      "k6_neg_rej": k6_neg_rej, "fv_wit_ok": fv_ok, "ds0_nz_ok": d15_ds0_ok,
      "w_neg_ds0_lo16": w_neg_ds0_lo16, "complete": comp,
    }})
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
  main()
