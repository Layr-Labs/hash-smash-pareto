# -*- coding: utf-8 -*-
"""Live H5 measurement of W[9], W[8], W[7] closure multiplicities and cap
retention vs Poisson(1) (1.125e-6 tail) on fresh feasible states (nbits=10
exhaustive sweeps + FIPS-180-4 41R KAT + independent 32-bit W[7] check)."""
import hashlib
import json
import struct
import sys
MASK = 0xFFFFFFFF
M10 = 1023
IV = (
  0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,
  0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19,
)
K = (
  0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,
  0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,
  0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,
  0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
  0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,
  0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,
  0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,0xA2BFE8A1,
)
DW14_4 = (0x7EABBE80,0x7ECBBE80,0x80ABBE80,0x80CBBE80)
DW5_4 = tuple((-x) & MASK for x in DW14_4)
DW16 = 0xEEFFE000
NEG_DW16 = (-DW16) & MASK
NEG_DW15 = 0xF6020000
SIGN = 0x80000000
CONST_PIN = "8668331940882d53c4d11560c38903e8065911020ed5b0c95f95792f400ae3a3"
W7_KAT,DW7_KAT = 0x12345678,0x93E0D349
def ror(x,n):
  return ((x >> n) | (x << (32 - n))) & MASK
def s0(x):
  return (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & MASK
def s1(x):
  return (((x >> 17) | (x << 15)) ^ ((x >> 19) | (x << 13)) ^ (x >> 10)) & MASK
def S0(x):
  return ror(x,2) ^ ror(x,13) ^ ror(x,22)
def S1(x):
  return ror(x,6) ^ ror(x,11) ^ ror(x,25)
def ch(e,f,g):
  return g ^ (e & (f ^ g))
def maj(a,b,c):
  return b ^ ((a ^ b) & (c ^ b))
def build_s0_inv():
  a = [s0(1 << i) for i in range(32)]
  b = [1 << i for i in range(32)]
  for c in range(32):
    piv = next(r for r in range(c,32) if (a[r] >> c) & 1)
    a[c],a[piv] = a[piv],a[c]
    b[c],b[piv] = b[piv],b[c]
    ac,bc = a[c],b[c]
    for r in range(32):
      if r != c and ((a[r] >> c) & 1):
        a[r] ^= ac
        b[r] ^= bc
  ok = 1
  for i in range(16):
    x = (0x9E3779B9 * (i + 1)) & MASK
    y = s0(x)
    xr = 0
    for bit in range(32):
      if (y >> bit) & 1:
        xr ^= b[bit]
    if xr != x:
      ok = 0
  return tuple(b),ok
S0_INV,S0_INV_OK = build_s0_inv()
PIN_OK = 1 if hashlib.sha256(b"".join(struct.pack(">I", x) for x in IV + K + (((K[40] + IV[0]) & MASK),) + DW14_4 + (DW16, NEG_DW15))).hexdigest() == CONST_PIN else 0
def s0_inv(y):
  x = 0
  while y:
    lsb = y & -y
    x ^= S0_INV[lsb.bit_length() - 1]
    y ^= lsb
  return x
def rng_u32(st):
  st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
  z = st[0]
  z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
  z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
  return (z ^ (z >> 31)) & MASK
def compress41_full(cv,blk):
  w = list(blk)
  for i in range(16,41):
    w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & MASK)
  a,b,c,d,e,f,g,h = cv
  for i in range(41):
    t1 = (h + S1(e) + ch(e,f,g) + K[i] + w[i]) & MASK
    t2 = (S0(a) + maj(a,b,c)) & MASK
    h,g,f,e = g,f,e,(d + t1) & MASK
    d,c,b,a = c,b,a,(t1 + t2) & MASK
  return (
    (cv[0] + a) & MASK,(cv[1] + b) & MASK,(cv[2] + c) & MASK,(cv[3] + d) & MASK,
    (cv[4] + e) & MASK,(cv[5] + f) & MASK,(cv[6] + g) & MASK,(cv[7] + h) & MASK,
  )
def compress41_lsb(b0,b1):
  return compress41_full(compress41_full(compress41_full(IV,b0),b1),[SIGN] + [0] * 14 + [1024])[7] & 1
def ch_ref(e,f,g):
  return ((e & f) ^ ((~e & MASK) & g)) & MASK
def s0_ref(x):
  return (((x >> 7) | ((x & 0x7F) << 25)) ^ ((x >> 18) | ((x & 0x3FFFF) << 14)) ^ (x >> 3)) & MASK
def _kat():
  tb0 = [(0x11111111 * (i + 1)) & MASK for i in range(16)]
  tb1 = [(0x01020304 + i) & MASK for i in range(16)]
  td = compress41_full(compress41_full(compress41_full(IV,tb0),tb1),[SIGN] + [0] * 14 + [1024])
  ok_f = 1 if (td[0] == 0xB185CBEA and td[1] == 0xEBAA49E5 and td[7] == 0xDC5B686A) else 0
  ok_s = 1 if (s0_inv((s0_ref(W7_KAT) + NEG_DW15) & MASK) == ((W7_KAT + DW7_KAT) & MASK) and ((s0((W7_KAT + DW7_KAT) & MASK) - s0(W7_KAT)) & MASK) == NEG_DW15) else 0
  return ok_f,ok_s
FIPS_KAT_OK,W7_KAT_OK = _kat()
def cnt_w9_10(e8,e8p,e7,e7p,c9,d5,d9,dc8b,hi):
  cnt = 0
  for lo in range(1024):
    w = hi | lo
    e6 = (c9 - w) & MASK
    e6p = (e6 + d5) & MASK
    dw8 = (SIGN - (s0((w + d9) & MASK) - s0(w))) & MASK
    if ((dc8b - (ch(e8p,e7p,e6p) - ch(e8,e7,e6)) - dw8) & M10) == 0:
      cnt += 1
  return cnt
def cnt_w8_10(e7,e7p,e6,e6p,c8,dw8,dc7b,hi):
  cnt = 0
  for lo in range(1024):
    w = hi | lo
    e5 = (c8 - w) & MASK
    dw7 = (NEG_DW16 - (s0((w + dw8) & MASK) - s0(w))) & MASK
    if ((dc7b - (ch(e7p,e6p,e5) - ch(e7,e6,e5)) - dw7) & M10) == 0:
      cnt += 1
  return cnt
def run_trial(seed_hex):
  dig = hashlib.sha256(seed_hex.encode("ascii")).digest()
  st = [int.from_bytes(dig[:8], "big")]
  br = dig[8] & 3
  dw14,d5 = DW14_4[br],DW5_4[br]
  w9_s = w9_q = w9_g9 = 0
  w8_s = w8_q = w8_g9 = 0
  for _ in range(2):
    w14 = rng_u32(st)
    d9 = (DW16 - (s1((w14 + dw14) & MASK) - s1(w14))) & MASK
    e8,e8p,e7,e7p = rng_u32(st),rng_u32(st),rng_u32(st),rng_u32(st)
    c9,dc8b,hi = rng_u32(st),rng_u32(st),rng_u32(st) & ~M10
    m9 = cnt_w9_10(e8,e8p,e7,e7p,c9,d5,d9,dc8b,hi)
    w9_s += m9
    w9_q += m9 * m9
    if m9 >= 9:
      w9_g9 += 1
    w9r = rng_u32(st)
    dw8 = (SIGN - (s0((w9r + d9) & MASK) - s0(w9r))) & MASK
    e6 = rng_u32(st)
    e6p = (e6 + d5) & MASK
    c8,dc7b,hi8 = rng_u32(st),rng_u32(st),rng_u32(st) & ~M10
    m8 = cnt_w8_10(e7,e7p,e6,e6p,c8,dw8,dc7b,hi8)
    w8_s += m8
    w8_q += m8 * m8
    if m8 >= 9:
      w8_g9 += 1
  w14 = rng_u32(st)
  d9 = (DW16 - (s1((w14 + dw14) & MASK) - s1(w14))) & MASK
  e8,e8p,e7,e7p = rng_u32(st),rng_u32(st),rng_u32(st),rng_u32(st)
  c9,w9_0 = rng_u32(st),rng_u32(st)
  e6_0 = (c9 - w9_0) & MASK
  e6p_0 = (e6_0 + d5) & MASK
  dw8_0 = (SIGN - (s0((w9_0 + d9) & MASK) - s0(w9_0))) & MASK
  dc8b_0 = ((ch(e8p,e7p,e6p_0) - ch(e8,e7,e6_0)) + dw8_0) & MASK
  sb9 = cnt_w9_10(e8,e8p,e7,e7p,c9,d5,d9,dc8b_0,w9_0 & ~M10)
  c8,w8_0 = rng_u32(st),rng_u32(st)
  e5_0 = (c8 - w8_0) & MASK
  dw7_0 = (NEG_DW16 - (s0((w8_0 + dw8_0) & MASK) - s0(w8_0))) & MASK
  dc7b_0 = ((ch(e7p,e6p_0,e5_0) - ch(e7,e6_0,e5_0)) + dw7_0) & MASK
  sb8 = cnt_w8_10(e7,e7p,e6_0,e6p_0,c8,dw8_0,dc7b_0,w8_0 & ~M10)
  w7_0 = rng_u32(st)
  w7p_0 = s0_inv((s0(w7_0) + NEG_DW15) & MASK)
  dw7 = (w7p_0 - w7_0) & MASK
  e6,e5,c7 = rng_u32(st),rng_u32(st),rng_u32(st)
  e6p = (e6 + d5) & MASK
  e4_0 = (c7 - w7_0) & MASK
  tgt = (ch(e6p,e5,e4_0) - ch(e6,e5,e4_0)) & MASK
  tgt_ref = (ch_ref(e6p,e5,e4_0) - ch_ref(e6,e5,e4_0)) & MASK
  hi7 = w7_0 & ~M10
  sb7 = 0
  hit7 = 0
  for lo in range(1024):
    w7 = hi7 | lo
    if (((s0((w7 + dw7) & MASK) - s0(w7)) - NEG_DW15) & M10) == 0:
      e4 = (c7 - w7) & MASK
      if (((ch(e6p,e5,e4) - ch(e6,e5,e4)) - tgt) & M10) == 0:
        sb7 += 1
        if w7 == w7_0:
          hit7 = 1
  w7_ok = 1 if (
    W7_KAT_OK and hit7
    and ((s0_ref((w7_0 + dw7) & MASK) - s0_ref(w7_0)) & MASK) == NEG_DW15
    and ((s0((w7_0 + dw7) & MASK) - s0(w7_0)) & MASK) == NEG_DW15
    and tgt == tgt_ref and ch(e6,e5,e4_0) == ch_ref(e6,e5,e4_0)
  ) else 0
  all_ok = 1 if (PIN_OK and FIPS_KAT_OK and S0_INV_OK and W7_KAT_OK and w7_ok and sb9 >= 1 and sb8 >= 1 and sb7 >= 1) else 0
  b0 = [rng_u32(st) for _ in range(16)]
  b1a = [rng_u32(st) for _ in range(16)]
  pa = compress41_lsb(b0,b1a)
  msg_a = b"".join(struct.pack(">I", x) for x in (b0 + b1a)).hex()
  msg_b = None
  for ctr in range(1,16):
    b1b = list(b1a)
    b1b[15] = (b1b[15] ^ ctr) & MASK
    if compress41_lsb(b0,b1b) == pa:
      msg_b = b"".join(struct.pack(">I", x) for x in (b0 + b1b)).hex()
      break
  obs = {
    "fips_s0_kat_ok": 1 if (FIPS_KAT_OK and S0_INV_OK and W7_KAT_OK) else 0,
    "w7_32_res_ok": w7_ok,
    "w9_u_mean": round(w9_s / 2.0, 4),
    "w9_u_m2": round(w9_q / 2.0, 4),
    "w9_u_ge9": w9_g9,
    "w9_sb_kept8": round(min(sb9, 8) / float(sb9), 6),
    "w9_sb_kept64": round(min(sb9, 64) / float(sb9), 6),
    "w8_u_mean": round(w8_s / 2.0, 4),
    "w8_u_m2": round(w8_q / 2.0, 4),
    "w8_u_ge9": w8_g9,
    "w8_sb_kept8": round(min(sb8, 8) / float(sb8), 6),
    "w8_sb_kept64": round(min(sb8, 64) / float(sb8), 6),
    "w7_sb_m10": sb7,
    "w7_sb_kept4": round(min(sb7, 4) / float(sb7), 6),
    "w7_sb_kept128": round(min(sb7, 128) / float(sb7), 6),
    "all_ok": all_ok,
  }
  return (msg_a if (msg_b and all_ok) else None),(msg_b if all_ok else None),obs
def main():
  req = json.loads(sys.stdin.read())
  out = []
  for item in req["trials"]:
    ma, mb, obs = run_trial(item["seed"])
    out.append({"trial": item["trial"], "message_a_hex": ma, "message_b_hex": mb, "observations": obs})
  n = len(out)
  if n >= 64 and (sum(t["observations"]["w7_sb_kept128"] for t in out) / n) < 0.85:
    for t in out:
      t["observations"]["all_ok"] = 0
      t["message_a_hex"] = None
      t["message_b_hex"] = None
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")))
if __name__ == "__main__":
  main()
