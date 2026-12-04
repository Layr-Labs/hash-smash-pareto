#!/usr/bin/env python3
"""SHA-256 R40 (sha256-r40-prefix-v1) Walk-B Collision Attack (PH=43009, CK=1)."""
from decimal import Decimal, getcontext
import hashlib, json, math, struct, sys

getcontext().prec = 60

M32, M64, M256 = 0xFFFFFFFF, 0xFFFFFFFFFFFFFFFF, (1 << 256) - 1
IV = (
  0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
  0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
K40 = (
  0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
  0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
  0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
  0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
  0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
)

B0_IDX = 3817273230
VAR384 = 102
B0_PREPROC_COMPRESSIONS = 1 << 32

# 111-XOR (cross=14) cancellation-BP joint circuit for (s0(x), s1(x)) on W[14..24] (-44 XOR gates)
_S0S1_RAW = (
  "0e10080a0c0e0f1110120b0d0a0c0d0f090b07090510040f0611121d0e2d13150c2f061b173109140533191d0835151e"
  "1c3700171e390413083b061d043d020d1e3f1b2d3541121441430b431418034607120348060a154a1f4a214c314c1a27"
  "254f001c0b51181a1153011612550e15175710191759011d0c5b021b045d0a0e195f08170c6111130a631f555b651618"
  "65670f670d46676a336a0011156d071c186f111c0d710f1e1373161a0575101b0c771a1c13791519047b0213177d0375"
  "557f05071e81091a1e83036f8185001902871f432489031f0e8b07160b8d"
)
_b = bytes.fromhex(_S0S1_RAW)
S0S1_STEPS = tuple((_b[i], _b[i + 1]) for i in range(0, len(_b), 2))

def _ror(x, n): return ((x >> n) | (x << (32 - n))) & M32
def _s0(x): return _ror(x, 7) ^ _ror(x, 18) ^ (x >> 3)
def _s1(x): return _ror(x, 17) ^ _ror(x, 19) ^ (x >> 10)
def _S0(x): return _ror(x, 2) ^ _ror(x, 13) ^ _ror(x, 22)
def _S1(x): return _ror(x, 6) ^ _ror(x, 11) ^ _ror(x, 25)
def _ch(x, y, z): return (x & y) ^ ((~x & M32) & z)
def _maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)

def compress40(cv, w16):
  w = list(w16); m = M32; kk = K40
  for t in range(16, 40):
    x = w[t - 2]; y = w[t - 15]
    s1v = ((x >> 17) | (x << 15)) ^ ((x >> 19) | (x << 13)) ^ (x >> 10)
    s0v = ((y >> 7) | (y << 25)) ^ ((y >> 18) | (y << 14)) ^ (y >> 3)
    w.append((s1v + w[t - 7] + s0v + w[t - 16]) & m)
  a, b, c, d, e, f, g, h = cv
  for t in range(40):
    S1v = (((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))) & m
    S0v = (((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))) & m
    t1 = (h + S1v + ((e & f) ^ ((e ^ m) & g)) + kk[t] + w[t]) & m
    t2 = (S0v + ((a & b) ^ (a & c) ^ (b & c))) & m
    h, g, f, e, d, c, b, a = g, f, e, (d + t1) & m, c, b, a, (t1 + t2) & m
  return tuple((st + ci) & m for st, ci in zip((a, b, c, d, e, f, g, h), cv))

_PAD128_W = struct.unpack(">16I", b"\x80" + b"\x00" * 55 + struct.pack(">Q", 128 * 8))

def sha256_r40_digest(msg_bytes):
  ml = len(msg_bytes) * 8
  pad = msg_bytes + b"\x80" + b"\x00" * ((55 - len(msg_bytes)) % 64) + struct.pack(">Q", ml)
  cv = IV
  for off in range(0, len(pad), 64):
    cv = compress40(cv, struct.unpack(">16I", pad[off:off + 64]))
  return struct.pack(">8I", *cv)

# Exact integer_caps_by_width v7 table (widths 256, 64, 32)
CAPS = (
  ("xor", 256, 256), ("and", 256, 256), ("or", 256, 256), ("not", 256, 0),
  ("add", 256, 1274), ("subtract", 256, 1274), ("equal", 256, 511), ("not_equal", 256, 511),
  ("ctz", 256, 1526), ("select", 256, 768),
  ("xor", 64, 64), ("and", 64, 64), ("or", 64, 64), ("add", 64, 314), ("subtract", 64, 314),
  ("equal", 64, 127), ("not_equal", 64, 127), ("unsigned_compare", 64, 253), ("select", 64, 192),
  ("xor", 32, 32), ("and", 32, 32), ("or", 32, 32), ("not", 32, 0), ("add", 32, 154),
  ("subtract", 32, 154), ("equal", 32, 63), ("not_equal", 32, 63), ("unsigned_compare", 32, 125),
  ("select", 32, 96), ("variable_logical_shift", 256, 6137),
)

class Mach:
  __slots__ = ("c", "check", "z_wire")
  def __init__(self, check=False): self.c = [0] * len(CAPS); self.check = check; self.z_wire = 0
  def reset(self): self.c = [0] * len(CAPS); self.z_wire = 0
  def total_gates(self): return sum(cnt * cap[2] for cnt, cap in zip(self.c, CAPS))
  def _k(self, x, m):
    if self.check: assert 0 <= x <= m
  def _k2(self, a, b, m):
    if self.check: assert 0 <= a <= m and 0 <= b <= m
  def xor256(self, a, b): self._k2(a, b, M256); self.c[0] += 1; return a ^ b
  def and256(self, a, b): self._k2(a, b, M256); self.c[1] += 1; return a & b
  def or256(self, a, b): self._k2(a, b, M256); self.c[2] += 1; return a | b
  def not256(self, a): self._k(a, M256); self.c[3] += 1; return a ^ M256
  def andn256(self, a, b): self._k2(a, b, M256); self.c[3] += 1; self.c[1] += 1; return a & (b ^ M256)
  def sub256(self, a, b): self._k2(a, b, M256); self.c[5] += 1; return (a - b) & M256
  def ne256(self, a, b): self._k2(a, b, M256); self.c[7] += 1; return 1 if a != b else 0
  def ctz256(self, a):
    if self.check: assert 0 < a <= M256
    self.c[8] += 1; return (a & -a).bit_length() - 1
  def sel256(self, c, a, b): self._k(c, 1); self._k2(a, b, M256); self.c[9] += 1; return a if c else b
  def shl256(self, a, sh): self._k(a, M256); self._k(sh, 255); self.c[29] += 1; return (a << sh) & M256
  def and64(self, a, b): self._k2(a, b, M64); self.c[11] += 1; return a & b
  def or64(self, a, b): self._k2(a, b, M64); self.c[12] += 1; return a | b
  def add64(self, a, b): self._k2(a, b, M64); self.c[13] += 1; return (a + b) & M64
  def eq64(self, a, b): self._k2(a, b, M64); self.c[15] += 1; return 1 if a == b else 0
  def ne64(self, a, b): self._k2(a, b, M64); self.c[16] += 1; return 1 if a != b else 0
  def ult64(self, a, b): self._k2(a, b, M64); self.c[17] += 1; return 1 if a < b else 0
  def sel64(self, c, a, b): self._k(c, 1); self._k2(a, b, M64); self.c[18] += 1; return a if c else b
  def xor32(self, a, b): self._k2(a, b, M32); self.c[19] += 1; return a ^ b
  def and32(self, a, b): self._k2(a, b, M32); self.c[20] += 1; return a & b
  def or32(self, a, b): self._k2(a, b, M32); self.c[21] += 1; return a | b
  def not32(self, a): self._k(a, M32); self.c[22] += 1; return a ^ M32
  def add32(self, a, b): self._k2(a, b, M32); self.c[23] += 1; return (a + b) & M32
  def sub32(self, a, b): self._k2(a, b, M32); self.c[24] += 1; return (a - b) & M32
  def eq32(self, a, b): self._k2(a, b, M32); self.c[25] += 1; return 1 if a == b else 0
  def ne32(self, a, b): self._k2(a, b, M32); self.c[26] += 1; return 1 if a != b else 0
  def ult32(self, a, b): self._k2(a, b, M32); self.c[27] += 1; return 1 if a < b else 0
  def sel32(self, c, a, b): self._k(c, 1); self._k2(a, b, M32); self.c[28] += 1; return a if c else b
  def ror32(self, a, n): self._k(a, M32); self.z_wire += 1; return ((a >> n) | (a << (32 - n))) & M32
  def shr32(self, a, n): self._k(a, M32); self.z_wire += 1; return a >> n
  def br(self, c): self._k(c, 1); self.c[23] += 1; self.c[28] += 1; return c
  def addr(self, idx, bound):
    if self.check: assert 0 <= idx < bound <= M32
    self.c[23] += 1; self.c[27] += 1; self.c[18] += 1; return idx

def tz32(v):
  v &= M32
  return 32 if v == 0 else ((v & -v).bit_length() - 1)

def add2c_cost(v):
  v &= M32
  if v == 0: return 0
  tz = tz32(v)
  return 0 if tz == 31 else (2 * (30 - tz) + 1)

def best_r_cfg(val, max_r):
  return min((add2c_cost((val - r) & M32), r, (val - r) & M32) for r in range(max_r + 1))

def variant384_params(vi):
  fa6 = vi & 1; vi >>= 1; fa5 = vi & 1; vi >>= 1; fe5 = vi & 1; vi >>= 1
  fr9 = vi & 1; vi >>= 1; r9 = vi & 1; vi >>= 1; fC = vi & 1; vi >>= 1
  rc = vi % 3; mode = vi // 3
  C = (((-K40[10] + rc) if mode == 0 else (-K40[11] + rc)) ^ (fC << 31)) & M32
  e6 = (-(C + K40[9] - r9 - (fr9 << 31))) & M32
  e5 = (-(_S1(C) + _ch(C, C, e6) + K40[8] - (fe5 << 31))) & M32
  a5 = fa5 << 31; a6 = fa6 << 31
  a4 = (C + _maj(0, a6, a5)) & M32
  a3 = (C + _S0(a6) + _maj(a6, a5, a4)) & M32
  a2 = (e6 - a6 + _S0(a5) + _maj(a5, a4, a3)) & M32
  a1 = (e5 - a5 + _S0(a4) + _maj(a4, a3, a2)) & M32
  return {
    "mode": mode, "rc": rc, "fC": fC, "r9": r9, "fr9": fr9, "fe5": fe5,
    "fa5": fa5, "fa6": fa6, "C": C, "a_tgt": (a1, a2, a3, a4, a5, a6, 0, 0),
  }

def compute_prefix_plan(b0_idx=B0_IDX, var384=VAR384):
  b0_w = tuple([0] * 14 + [(b0_idx >> 32) & M32, b0_idx & M32])
  b0_bytes = struct.pack(">16I", *b0_w)
  cv1 = compress40(IV, b0_w)
  vp = variant384_params(var384); a_tgt = vp["a_tgt"]
  A = [cv1[3], cv1[2], cv1[1], cv1[0]]; E = [cv1[7], cv1[6], cv1[5], cv1[4]]
  w_pre = []
  for r in range(8):
    a, b, c, d = A[r + 3], A[r + 2], A[r + 1], A[r]
    e, f, g, h = E[r + 3], E[r + 2], E[r + 1], E[r]
    t1 = (a_tgt[r] - (_S0(a) + _maj(a, b, c))) & M32
    w_pre.append((t1 - h - _S1(e) - _ch(e, f, g) - K40[r]) & M32)
    A.append(a_tgt[r]); E.append((d + t1) & M32)
  w_pre = tuple(w_pre)
  cw_msg = {t: (_s0(w_pre[t - 15]) + w_pre[t - 16]) & M32 for t in range(16, 23)}
  cw_msg[23] = w_pre[7]
  k_eff = {
    10: 0 if vp["mode"] == 0 else (vp["C"] + K40[10]) & M32,
    11: 0 if vp["mode"] == 1 else (vp["C"] + K40[11]) & M32,
  }
  for k in range(12, 16): k_eff[k] = K40[k]
  off_shift = {k: 0 for k in range(8, 16)}; tot_c = 0
  for k in range(10, 16):
    t = k + 7; max_rs = 2 if k in (10, 11) else 4; ks = k_eff[k]
    cands = [0]
    if ks != 0:
      cands += [(ks - rs) & M32 for rs in range(max_rs + 1)]
      cands += [(cw_msg[t] - rw) & M32 for rw in (0, 1)]
      cands += [(cw_msg[t] + K40[t] - rt) & M32 for rt in range(5)]
    best_s = (99999, 0)
    for S in sorted(set(cands)):
      c_mk = add2c_cost((-S) & M32)
      c_rk = min(best_r_cfg(ks, max_rs)[0], best_r_cfg((ks - S) & M32, max_rs)[0])
      bt = min(
        add2c_cost((cw - rw) & M32) + min(best_r_cfg(K40[t], 4)[0], best_r_cfg((K40[t] + cw - rw) & M32, 4)[0])
        for cw in (cw_msg[t], (cw_msg[t] - S) & M32) for rw in (0, 1)
      )
      if c_mk + c_rk + bt < best_s[0]: best_s = (c_mk + c_rk + bt, S)
    off_shift[k] = best_s[1]; tot_c += best_s[0]
  best1623 = min(
    (add2c_cost((cw_msg[16] - r16) & M32) + min(best_r_cfg(K40[16], 4)[0], best_r_cfg((K40[16] + cw_msg[16] - r16) & M32, 4)[0])
    + add2c_cost(((cw_msg[23] if m23 == 0 else (cw_msg[23] + cw_msg[16] - r16)) - r23) & M32)
    + min(best_r_cfg(K40[23], 4)[0], best_r_cfg((K40[23] + ((cw_msg[23] if m23 == 0 else (cw_msg[23] + cw_msg[16] - r16)) - r23)) & M32, 4)[0]),
    r16, (cw_msg[16] - r16) & M32, m23, r23, (((cw_msg[23] if m23 == 0 else (cw_msg[23] + cw_msg[16] - r16)) - r23) & M32))
    for r16 in (0, 1) for m23 in (0, 1) for r23 in (0, 1, 2)
  )
  c1623, r16_o, rem16_o, m23_o, r23_o, rem23_o = best1623; tot_c += c1623
  _, cin35, delta35, rem35 = min(
    (add2c_cost((K40[35] - ct - dl) & M32), ct, dl, (K40[35] - ct - dl) & M32)
    for ct in range(4) for dl in range(2)
  )
  return {
    "b0_idx": b0_idx, "var384": var384, "b0_w": b0_w, "b0_bytes": b0_bytes,
    "cv1": cv1, "vp": vp, "w_pre": w_pre, "cw_msg": cw_msg, "k_eff": k_eff,
    "off_shift": off_shift, "r16": r16_o, "rem16": rem16_o, "m23": m23_o,
    "r23": r23_o, "rem23": rem23_o, "cin35": cin35, "delta35": delta35, "rem35": rem35,
    "st8_a": tuple(A[11:7:-1]), "st8_e": tuple(E[11:7:-1]), "coupled_cost": tot_c,
  }

def mine_b0_prefix(idx_start, idx_count):
  best = (99999, -1, -1)
  for idx in range(idx_start, idx_start + idx_count):
    for vi in range(384):
      c = compute_prefix_plan(idx, vi)["coupled_cost"]
      if c < best[0]: best = (c, idx, vi)
  return best

OP_XOR, OP_AND, OP_OR, OP_ANDN = 0, 1, 2, 3

def _verify_s0s1_plan():
  m_s0 = [(1 << ((i + 7) & 31)) ^ (1 << ((i + 18) & 31)) ^ ((1 << (i + 3)) if i + 3 < 32 else 0) for i in range(32)]
  m_s1 = [(1 << ((i + 17) & 31)) ^ (1 << ((i + 19) & 31)) ^ ((1 << (i + 10)) if i + 10 < 32 else 0) for i in range(32)]
  vals = [1 << i for i in range(32)]
  v2i = {vals[i]: i for i in range(32)}
  for idx, (a, b) in enumerate(S0S1_STEPS):
    v = vals[a] ^ vals[b]; vals.append(v); v2i[v] = 32 + idx
  s0_i = [v2i[m] for m in m_s0]; s1_i = [v2i[m] for m in m_s1]
  need = set(s1_i)
  for i in range(len(S0S1_STEPS) - 1, -1, -1):
    if (32 + i) in need: a, b = S0S1_STEPS[i]; need.add(a); need.add(b)
  return s0_i, s1_i, [i for i in range(len(S0S1_STEPS)) if (32 + i) in need], [i for i in range(len(S0S1_STEPS)) if (32 + i) not in need]

class BitDAG:
  def __init__(self):
    self.ops = []; self.cse = {}
  def cbit(self, b): return (-1, 1 if b else 0)
  def inv(self, w): return (w[0], w[1] ^ 1)
  def _emit(self, op, n1, n2):
    if op in (OP_XOR, OP_AND, OP_OR) and n1 > n2: n1, n2 = n2, n1
    key = (op, n1, n2)
    if key in self.cse: return self.cse[key]
    nid = 256 + len(self.ops); self.ops.append(key); self.cse[key] = nid; return nid
  def X(self, a, b):
    if a[0] == -1: return b if a[1] == 0 else self.inv(b)
    if b[0] == -1: return a if b[1] == 0 else self.inv(a)
    if a[0] == b[0]: return (-1, a[1] ^ b[1])
    return (self._emit(OP_XOR, a[0], b[0]), a[1] ^ b[1])
  def A(self, a, b):
    if a[0] == -1: return (-1, 0) if a[1] == 0 else b
    if b[0] == -1: return (-1, 0) if b[1] == 0 else a
    if a[0] == b[0]: return a if a[1] == b[1] else (-1, 0)
    if a[1] == 0 and b[1] == 0: return (self._emit(OP_AND, a[0], b[0]), 0)
    if a[1] == 1 and b[1] == 1: return (self._emit(OP_OR, a[0], b[0]), 1)
    return (self._emit(OP_ANDN, a[0], b[0]), 0) if a[1] == 0 else (self._emit(OP_ANDN, b[0], a[0]), 0)
  def O(self, a, b):
    if a[0] == -1: return b if a[1] == 0 else (-1, 1)
    if b[0] == -1: return a if b[1] == 0 else (-1, 1)
    if a[0] == b[0]: return a if a[1] == b[1] else (-1, 1)
    if a[1] == 0 and b[1] == 0: return (self._emit(OP_OR, a[0], b[0]), 0)
    if a[1] == 1 and b[1] == 1: return (self._emit(OP_AND, a[0], b[0]), 1)
    return (self._emit(OP_ANDN, b[0], a[0]), 1) if a[1] == 0 else (self._emit(OP_ANDN, a[0], b[0]), 1)
  def s1_bit(self, w, i):
    b = self.X(w[(i + 17) & 31], w[(i + 19) & 31])
    return self.X(b, w[i + 10]) if i + 10 < 32 else b
  def s0_bit(self, w, i):
    b = self.X(w[(i + 7) & 31], w[(i + 18) & 31])
    return self.X(b, w[i + 3]) if i + 3 < 32 else b
  def S1_bit(self, w, i): return self.X(self.X(w[(i + 6) & 31], w[(i + 11) & 31]), w[(i + 25) & 31])
  def S0_bit(self, w, i): return self.X(self.X(w[(i + 2) & 31], w[(i + 13) & 31]), w[(i + 22) & 31])
  def s0w(self, w): return [self.s0_bit(w, i) for i in range(32)]
  def s1w(self, w): return [self.s1_bit(w, i) for i in range(32)]
  def S0w(self, w): return [self.S0_bit(w, i) for i in range(32)]
  def S1w(self, w): return [self.S1_bit(w, i) for i in range(32)]
  def fa(self, a, b, c):
    if c[0] == -1: return (self.X(a, b), self.A(a, b)) if c[1] == 0 else (self.inv(self.X(a, b)), self.O(a, b))
    if b[0] == -1: return self.fa(a, c, b)
    if a[0] == -1: return self.fa(b, c, a)
    t1 = self.X(a, c); t2 = self.X(b, c); return self.X(a, t2), self.X(c, self.A(t1, t2))
  def add2(self, a, b, cin=0):
    out = [None] * 32; c = self.cbit(cin)
    for i in range(31): out[i], c = self.fa(a[i], b[i], c)
    out[31] = self.X(self.X(a[31], b[31]), c); return out
  def add2c(self, a, cval):
    cval &= M32
    if cval == 0: return a
    out = list(a); tz = tz32(cval); out[tz] = self.inv(a[tz])
    if tz == 31: return out
    c = a[tz]
    for i in range(tz + 1, 31):
      if (cval >> i) & 1: out[i] = self.inv(self.X(a[i], c)); c = self.O(a[i], c)
      else: out[i] = self.X(a[i], c); c = self.A(a[i], c)
    out[31] = self.X(a[31], c)
    if (cval >> 31) & 1: out[31] = self.inv(out[31])
    return out
  def add3_col(self, x, y, z, u, U, need_u=True):
    w5 = self.X(x, y); w6 = self.X(z, w5); s = self.X(U, w6); w9 = self.X(u, w6)
    w10 = self.O(U, self.inv(w9)); w11 = self.O(w5, self.X(x, z))
    return s, (self.X(w6, self.inv(w10)) if need_u else self.cbit(0)), self.X(w10, self.inv(w11))
  def add3_col_w5(self, x, w5, z, u, U, need_u=True):
    w6 = self.X(z, w5); s = self.X(U, w6); w9 = self.X(u, w6)
    w10 = self.O(U, self.inv(w9)); w11 = self.O(w5, self.X(x, z))
    return s, (self.X(w6, self.inv(w10)) if need_u else self.cbit(0)), self.X(w10, self.inv(w11))
  def add3(self, A, B, C, cin=0):
    out = [None] * 32
    if cin == 0: out[0], c1 = self.fa(A[0], B[0], C[0]); u, U = self.cbit(0), c1
    elif cin == 2: out[0], c1 = self.fa(A[0], B[0], C[0]); u, U = self.cbit(1), self.inv(c1)
    else: u0 = self.X(A[0], C[0]); out[0] = self.inv(self.X(u0, B[0])); u = C[0]; U = self.O(u0, self.X(B[0], C[0]))
    for i in range(1, 30): out[i], u, U = self.add3_col(A[i], B[i], C[i], u, U, True)
    out[30], _, U31 = self.add3_col(A[30], B[30], C[30], u, U, False)
    out[31] = self.X(self.X(A[31], B[31]), self.X(C[31], U31)); return out
  def cnt5_pair(self, w0, w1, w2, w3, w4):
    w5 = self.X(w0, w1); w6 = self.X(w0, w2); w7 = self.X(w2, w5); w8 = self.O(w5, w6)
    w9 = self.X(w3, w7); w10 = self.X(w4, w7); w11 = self.A(w9, w10)
    return self.X(w3, w10), self.X(w7, w11), self.X(w8, w11)
  def cnt5_w5_pair(self, w0, w1, w2, w3, w4):
    w5 = self.X(w2, w3); w6 = self.X(w2, w4); w7 = self.X(w4, w5); w8 = self.O(w5, w6)
    w9 = self.X(w1, w7); w10 = self.X(w0, w7); w12 = self.A(self.inv(w1), w10)
    return w9, self.X(w7, w8), self.X(w8, w12)
  def add4_interleaved(self, s1_src, B, s0_src, D, s1_pre=None, s0_pre=None):
    out = [None] * 32
    a0 = s1_pre[0] if s1_pre is not None else self.s1_bit(s1_src, 0)
    c0 = s0_pre[0] if s0_pre is not None else self.s0_bit(s0_src, 0)
    p = self.X(a0, B[0]); q = self.X(c0, D[0]); out[0] = self.X(p, q)
    k1 = self.A(a0, B[0]); k2 = self.A(c0, D[0]); k3 = self.A(p, q)
    u, U = k1, self.O(self.X(k1, k2), k3); c2 = self.cbit(0)
    for i in range(1, 30):
      ai = s1_pre[i] if s1_pre is not None else self.s1_bit(s1_src, i)
      ci = s0_pre[i] if s0_pre is not None else self.s0_bit(s0_src, i)
      s3, u, U = self.add3_col(ai, B[i], ci, u, U, True); out[i], c2 = self.fa(s3, D[i], c2)
    a30 = s1_pre[30] if s1_pre is not None else self.s1_bit(s1_src, 30)
    c30 = s0_pre[30] if s0_pre is not None else self.s0_bit(s0_src, 30)
    s30, _, U31 = self.add3_col(a30, B[30], c30, u, U, False); out[30], c31 = self.fa(s30, D[30], c2)
    a31 = s1_pre[31] if s1_pre is not None else self.s1_bit(s1_src, 31)
    c31s = s0_pre[31] if s0_pre is not None else self.s0_bit(s0_src, 31)
    out[31] = self.X(self.X(self.X(a31, B[31]), self.X(c31s, U31)), self.X(D[31], c31)); return out
  def t1hg_add3_fused(self, h, u, S1w, Ww, cin_tot=0):
    cin0 = cin_tot & 1; cin1 = cin_tot >> 1; out = [None] * 32
    s0_u = u[0] if cin0 == 0 else self.inv(u[0])
    c1 = self.A(h[0], self.inv(u[0])) if cin0 == 0 else self.O(h[0], u[0])
    out[0], d1 = self.fa(s0_u, S1w[0], Ww[0]); u_p = c1; U_p = self.X(c1, d1)
    t1_u = u[1] if cin1 == 0 else self.inv(u[1])
    c_u = self.A(h[1], self.inv(u[1])) if cin1 == 0 else self.O(h[1], u[1])
    out[1], u_p, U_p = self.add3_col(t1_u, S1w[1], Ww[1], u_p, U_p, True)
    for i in range(2, 30):
      t_cur = self.X(u[i], c_u); c_u = self.X(h[i], self.A(u[i], self.X(h[i], c_u)))
      out[i], u_p, U_p = self.add3_col(t_cur, S1w[i], Ww[i], u_p, U_p, True)
    t30 = self.X(u[30], c_u); c31 = self.X(h[30], self.A(u[30], self.X(h[30], c_u)))
    out[30], _, U31 = self.add3_col(t30, S1w[30], Ww[30], u_p, U_p, False)
    out[31] = self.X(self.X(self.X(u[31], c31), S1w[31]), self.X(Ww[31], U31)); return out
  def add5_fused(self, A, B, C, D, E):
    out = [None] * 32
    out[0], u1, U1 = self.cnt5_pair(A[0], B[0], C[0], D[0], E[0])
    t1, u1, U1 = self.add3_col(A[1], B[1], C[1], u1, U1, True)
    out[1], c2 = self.fa(t1, D[1], E[1]); u2, U2 = self.cbit(0), c2
    for i in range(2, 30):
      ti, u1, U1 = self.add3_col(A[i], B[i], C[i], u1, U1, True)
      out[i], u2, U2 = self.add3_col(ti, D[i], E[i], u2, U2, True)
    t30, _, U1_31 = self.add3_col(A[30], B[30], C[30], u1, U1, False)
    out[30], _, U2_31 = self.add3_col(t30, D[30], E[30], u2, U2, False)
    out[31] = self.X(self.X(self.X(self.X(A[31], B[31]), self.X(C[31], U1_31)), D[31]), self.X(E[31], U2_31)); return out
  def add5_w5_fused(self, Xw, W5, Zw, D, E, cin=0):
    if cin in (0, 2, 4):
      cb1 = cin >> 1; out = [None] * 32
      out[0], u1, U1 = self.cnt5_w5_pair(Xw[0], W5[0], Zw[0], D[0], E[0])
      t1, u1, U1 = self.add3_col_w5(Xw[1], W5[1], Zw[1], u1, U1, True)
      if cb1 == 0: out[1], c2 = self.fa(t1, D[1], E[1]); u2, U2 = self.cbit(0), c2
      elif cb1 == 2: out[1], c2 = self.fa(t1, D[1], E[1]); u2, U2 = self.cbit(1), self.inv(c2)
      else: u0 = self.X(t1, E[1]); out[1] = self.inv(self.X(u0, D[1])); u2 = E[1]; U2 = self.O(u0, self.X(D[1], E[1]))
      for i in range(2, 30):
        ti, u1, U1 = self.add3_col_w5(Xw[i], W5[i], Zw[i], u1, U1, True)
        out[i], u2, U2 = self.add3_col(ti, D[i], E[i], u2, U2, True)
      t30, _, U1_31 = self.add3_col_w5(Xw[30], W5[30], Zw[30], u1, U1, False)
      out[30], _, U2_31 = self.add3_col(t30, D[30], E[30], u2, U2, False)
      out[31] = self.X(self.X(self.X(W5[31], self.X(Zw[31], U1_31)), D[31]), self.X(E[31], U2_31)); return out
    ca = min(2, cin); cb = cin - ca; out = [None] * 32
    if ca == 0: out[0] = self.X(W5[0], Zw[0]); c1 = self.X(Xw[0], self.A(W5[0], self.X(Xw[0], Zw[0]))); u, U = self.cbit(0), c1
    elif ca == 2: out[0] = self.X(W5[0], Zw[0]); c1 = self.X(Xw[0], self.A(W5[0], self.X(Xw[0], Zw[0]))); u, U = self.cbit(1), self.inv(c1)
    else: out[0] = self.inv(self.X(W5[0], Zw[0])); u = Xw[0]; U = self.O(W5[0], self.X(Xw[0], Zw[0]))
    for i in range(1, 30): out[i], u, U = self.add3_col_w5(Xw[i], W5[i], Zw[i], u, U, True)
    out[30], _, U31 = self.add3_col_w5(Xw[30], W5[30], Zw[30], u, U, False)
    out[31] = self.X(W5[31], self.X(Zw[31], U31)); return self.add3(out, D, E, cin=cb)
  def add6_interleaved_x38(self, s1_src, W31, s0_pre, W22, e34, ch38):
    out = [None] * 32
    s5_0, u1, U1 = self.cnt5_pair(self.s1_bit(s1_src, 0), W31[0], s0_pre[0], W22[0], e34[0])
    out[0], c6 = self.fa(s5_0, ch38[0], self.cbit(0))
    t1, u1, U1 = self.add3_col(self.s1_bit(s1_src, 1), W31[1], s0_pre[1], u1, U1, True)
    s5_1, c2 = self.fa(t1, W22[1], e34[1]); u2, U2 = self.cbit(0), c2; out[1], c6 = self.fa(s5_1, ch38[1], c6)
    for i in range(2, 30):
      ti, u1, U1 = self.add3_col(self.s1_bit(s1_src, i), W31[i], s0_pre[i], u1, U1, True)
      s5_i, u2, U2 = self.add3_col(ti, W22[i], e34[i], u2, U2, True); out[i], c6 = self.fa(s5_i, ch38[i], c6)
    t30, _, U1_31 = self.add3_col(self.s1_bit(s1_src, 30), W31[30], s0_pre[30], u1, U1, False)
    s5_30, _, U2_31 = self.add3_col(t30, W22[30], e34[30], u2, U2, False); out[30], c6 = self.fa(s5_30, ch38[30], c6)
    s5_31 = self.X(self.X(self.X(self.X(self.s1_bit(s1_src, 31), W31[31]), self.X(s0_pre[31], U1_31)), W22[31]), self.X(e34[31], U2_31))
    out[31] = self.X(self.X(s5_31, ch38[31]), c6); return out
  def round_interleaved(self, a, b, c_st, d, e, f, g_st, h, p_prev, D_prev, w_use, cin_tot, delta, rem, is_r34=False):
    cin0 = cin_tot & 1; cin1 = cin_tot >> 1
    e_new = [None] * 32; a_new = [None] * 32; p_cur = [None] * 32; D_cur = [None] * 32
    tz = tz32(rem) if rem != 0 else 32; c_k = None; c_e = self.cbit(delta)
    u_a = U_a = c_a = None
    if is_r34: c_a = self.cbit(delta)
    c_u = u_p = U_p = None
    for i in range(32):
      dc_i = self.X(f[i], g_st[i]); D_cur[i] = dc_i; u_i = self.X(D_prev[i], self.A(e[i], dc_i))
      s1_i = self.S1_bit(e, i); w_i = w_use[i]
      if i == 0:
        s0_u = u_i if cin0 == 0 else self.inv(u_i)
        c1 = self.A(h[0], self.inv(u_i)) if cin0 == 0 else self.O(h[0], u_i)
        t1_raw_i, d1 = self.fa(s0_u, s1_i, w_i); u_p = c1; U_p = self.X(c1, d1)
      elif i == 1:
        t_cur = u_i if cin1 == 0 else self.inv(u_i)
        c_u = self.A(h[1], self.inv(u_i)) if cin1 == 0 else self.O(h[1], u_i)
        t1_raw_i, u_p, U_p = self.add3_col(t_cur, s1_i, w_i, u_p, U_p, True)
      elif i < 30:
        t_cur = self.X(u_i, c_u); c_u = self.X(h[i], self.A(u_i, self.X(h[i], c_u)))
        t1_raw_i, u_p, U_p = self.add3_col(t_cur, s1_i, w_i, u_p, U_p, True)
      elif i == 30:
        t_cur = self.X(u_i, c_u); c_u = self.X(h[30], self.A(u_i, self.X(h[30], c_u)))
        t1_raw_i, _, U_p = self.add3_col(t_cur, s1_i, w_i, u_p, U_p, False)
      else: t1_raw_i = self.X(self.X(self.X(u_i, c_u), s1_i), self.X(w_i, U_p))
      if i < tz: t1_i = t1_raw_i
      elif i == tz: t1_i = self.inv(t1_raw_i); c_k = t1_raw_i
      elif i < 31:
        if (rem >> i) & 1: t1_i = self.inv(self.X(t1_raw_i, c_k)); c_k = self.O(t1_raw_i, c_k)
        else: t1_i = self.X(t1_raw_i, c_k); c_k = self.A(t1_raw_i, c_k)
      else:
        t1_i = self.X(t1_raw_i, c_k)
        if (rem >> 31) & 1: t1_i = self.inv(t1_i)
      if i < 31: e_new[i], c_e = self.fa(d[i], t1_i, c_e)
      else: e_new[31] = self.X(self.X(d[31], t1_i), c_e)
      pc_i = self.X(a[i], b[i]); p_cur[i] = pc_i
      if not is_r34:
        mj_i = self.X(b[i], self.A(pc_i, p_prev[i])); s0_i = self.S0_bit(a, i)
        if i == 0:
          if delta == 0: a_new[0], c1a = self.fa(t1_i, s0_i, mj_i); u_a, U_a = self.cbit(0), c1a
          else: u0a = self.X(t1_i, mj_i); a_new[0] = self.inv(self.X(u0a, s0_i)); u_a = mj_i; U_a = self.O(u0a, self.X(s0_i, mj_i))
        elif i < 30: a_new[i], u_a, U_a = self.add3_col(t1_i, s0_i, mj_i, u_a, U_a, True)
        elif i == 30: a_new[30], _, U_a = self.add3_col(t1_i, s0_i, mj_i, u_a, U_a, False)
        else: a_new[31] = self.X(self.X(t1_i, s0_i), self.X(mj_i, U_a))
      else:
        mj_sh = self.A(pc_i, c_st[i])
        if i < 31: a_new[i], c_a = self.fa(t1_i, mj_sh, c_a)
        else: a_new[31] = self.X(self.X(t1_i, mj_sh), c_a)
    return e_new, a_new, p_cur, D_cur

def build_kernel(plan):
  vp = plan["vp"]; w_pre = plan["w_pre"]; cw_msg = plan["cw_msg"]
  k_eff = plan["k_eff"]; off_shift = plan["off_shift"]
  mode, rc, fC, r9, fr9, fe5, fa5, fa6 = (vp[k] for k in ("mode", "rc", "fC", "r9", "fr9", "fe5", "fa5", "fa6"))
  C_val = vp["C"]
  s0_idx, s1_idx, s1_phase, s0_phase = _verify_s0s1_plan()
  s0s1_words = set(range(14, 25))
  g = BitDAG()
  Y = [[(j * 32 + i, 0) for i in range(32)] for j in range(8)]
  W = [None] * 40; W_split = {}; s0s1_wires = {}
  w8 = Y[0]; W[8] = w8
  p11_w8 = [g.X(w8[j], w8[(j + 11) & 31]) for j in range(32)]
  S0_w8 = [g.X(p11_w8[(i + 2) & 31], w8[(i + 22) & 31]) for i in range(32)]
  S1_w8 = g.S1w(w8)
  def get_s0_w8(): return [g.X(p11_w8[(i + 7) & 31], w8[i + 3]) if i < 29 else p11_w8[(i + 7) & 31] for i in range(32)]
  def get_s1_split(k):
    wk = get_W(k)
    if k not in s0s1_words: return None
    wd = {i: wk[i] for i in range(32)}
    for si in s1_phase: ai, bi = S0S1_STEPS[si]; wd[32 + si] = g.X(wd[ai], wd[bi])
    s0s1_wires[k] = wd; return [wd[idx] for idx in s1_idx]
  def get_s0_split(k):
    if k not in s0s1_words: return None
    wd = s0s1_wires[k]
    for si in s0_phase: ai, bi = S0S1_STEPS[si]; wd[32 + si] = g.X(wd[ai], wd[bi])
    return [wd[idx] for idx in s0_idx]
  def get_W(k):
    if W[k] is not None: return W[k]
    if k < 8: W[k] = [g.cbit((w_pre[k] >> i) & 1) for i in range(32)]
    elif k < 16:
      S = off_shift[k]; W[k] = Y[k - 8] if S == 0 else g.add2c(Y[k - 8], (-S) & M32)
    elif k == 16:
      raw = g.add2(get_s1_split(14), get_W(9), cin=plan["r16"])
      W_split[16] = (raw, plan["rem16"]); W[16] = g.add2c(raw, plan["rem16"])
    elif k < 23:
      src_k = k - 7; S = off_shift[src_k]
      opts = [(get_W(src_k), cw_msg[k])] + ([(Y[src_k - 8], (cw_msg[k] - S) & M32)] if S != 0 else [])
      _, ws, rw, rem = min(
        (add2c_cost((cw - r) & M32) + min(best_r_cfg(K40[k], 4)[0], best_r_cfg((K40[k] + cw - r) & M32, 4)[0]), ws0, r, (cw - r) & M32)
        for ws0, cw in opts for r in (0, 1)
      )
      s1_w = get_s1_split(k - 2)
      raw = g.add2(s1_w if s1_w is not None else g.s1w(get_W(k - 2)), ws, cin=rw)
      W_split[k] = (raw, rem); W[k] = g.add2c(raw, rem)
    elif k == 23:
      w16u = get_W(16) if plan["m23"] == 0 else W_split[16][0]
      raw = g.add3(get_s1_split(21), w16u, get_s0_w8(), cin=plan["r23"])
      W_split[23] = (raw, plan["rem23"]); W[23] = g.add2c(raw, plan["rem23"])
    else:
      W[k] = g.add4_interleaved(get_W(k - 2), get_W(k - 7), get_W(k - 15), get_W(k - 16), s1_pre=get_s1_split(k - 2), s0_pre=get_s0_split(k - 15))
    return W[k]

  a8 = list(w8); e8 = list(w8); S0_a8 = list(S0_w8); S1_e8 = list(S1_w8)
  if fe5:
    a8[31] = g.inv(a8[31])
    for bi in (29, 18, 9): S0_a8[bi] = g.inv(S0_a8[bi])
  if fe5 ^ fa5:
    e8[31] = g.inv(e8[31])
    for bi in (25, 20, 6): S1_e8[bi] = g.inv(S1_e8[bi])

  t1_9 = g.add2(S1_e8, get_W(9), cin=r9)
  if fr9: t1_9[31] = g.inv(t1_9[31])
  e9 = list(t1_9)
  if fa6: e9[31] = g.inv(e9[31])
  a9 = g.add2(t1_9, S0_a8)

  ch10 = [g.O(g.inv(e9[i]), e8[i]) if ((C_val >> i) & 1) else g.A(e9[i], e8[i]) for i in range(32)]
  a9_a8 = [g.A(a9[i], a8[i]) for i in range(32)]; p_a9_a8 = [g.X(a9[i], a8[i]) for i in range(32)]
  if mode == 0:
    t1_10 = g.add3(g.S1w(e9), ch10, get_W(10), cin=rc)
    if fC: t1_10[31] = g.inv(t1_10[31])
  else:
    c10 = [(get_W(10), k_eff[10])] + ([(Y[2], (k_eff[10] - off_shift[10]) & M32)] if off_shift[10] else [])
    _, wu, r10, rem10 = min((add2c_cost((kv - r) & M32), w0, r, (kv - r) & M32) for w0, kv in c10 for r in range(3))
    t1_10 = g.add2c(g.add3(g.S1w(e9), ch10, wu, cin=r10), rem10)
  e10 = t1_10; a10 = g.add3(t1_10, g.S0w(a9), a9_a8)

  p_prev = [g.X(a10[i], a9[i]) for i in range(32)]
  maj11 = [g.X(a9[i], g.A(p_prev[i], p_a9_a8[i])) for i in range(32)]
  D_prev = [g.X(e9[i], e8[i]) for i in range(32)]
  ch11 = [g.X(e8[i], g.A(e10[i], D_prev[i])) for i in range(32)]
  if mode == 1:
    t1_11 = g.add3(g.S1w(e10), ch11, get_W(11), cin=rc)
    if fC: t1_11[31] = g.inv(t1_11[31])
  else:
    c11 = [(get_W(11), k_eff[11])] + ([(Y[3], (k_eff[11] - off_shift[11]) & M32)] if off_shift[11] else [])
    _, wu, r11, rem11 = min((add2c_cost((kv - r) & M32), w0, r, (kv - r) & M32) for w0, kv in c11 for r in range(3))
    t1_11 = g.add2c(g.add3(g.S1w(e10), ch11, wu, cin=r11), rem11)
  e11 = t1_11; a11 = g.add3(t1_11, g.S0w(a10), maj11)

  a, b, c_st, d, e, f, g_st, h = a11, a10, a9, a8, e11, e10, e9, e8
  for t in range(12, 35):
    wt = get_W(t); cands = [(wt, K40[t])]
    if t < 16 and off_shift[t]: cands.append((Y[t - 8], (K40[t] - off_shift[t]) & M32))
    if t in W_split: cands.append((W_split[t][0], (W_split[t][1] + K40[t]) & M32))
    _, w_use, ct, dl, rem = min((add2c_cost((kv - ct0 - dl0) & M32), wc, ct0, dl0, (kv - ct0 - dl0) & M32) for wc, kv in cands for ct0 in range(4) for dl0 in range(2))
    e_new, a_new, p_cur, D_cur = g.round_interleaved(a, b, c_st, d, e, f, g_st, h, p_prev, D_prev, w_use, ct, dl, rem, is_r34=(t == 34))
    p_prev, D_prev = p_cur, D_cur; h, g_st, f, e, d, c_st, b, a = g_st, f, e, e_new, c_st, b, a, a_new

  Q34, a33, a32, a31, e34, e33, e32, e31 = a, b, c_st, d, e, f, g_st, h
  w35 = get_W(35)
  D_cur = [g.X(e33[i], e32[i]) for i in range(32)]; u35 = [g.X(D_prev[i], g.A(e34[i], D_cur[i])) for i in range(32)]; D_prev = D_cur
  t1_35 = g.add2c(g.t1hg_add3_fused(e31, u35, g.S1w(e34), w35, cin_tot=plan["cin35"]), plan["rem35"])
  e35 = g.add2(a31, t1_35, cin=plan["delta35"])
  w36 = get_W(36)
  _, r36, rem36 = min(((517 if r in (0, 2, 4) else 520) + add2c_cost((K40[36] - r) & M32), r, (K40[36] - r) & M32) for r in range(5))
  D_cur = [g.X(e34[i], e33[i]) for i in range(32)]; u36 = [g.X(D_prev[i], g.A(e35[i], D_cur[i])) for i in range(32)]; D_prev = D_cur
  e36 = g.add2c(g.add5_w5_fused(e32, u36, g.S1w(e35), a32, w36, cin=r36), rem36)
  w37 = get_W(37)
  _, r37, rem37 = min(((517 if r in (0, 2, 4) else 520) + add2c_cost((K40[37] - r) & M32), r, (K40[37] - r) & M32) for r in range(5))
  D_cur = [g.X(e35[i], e34[i]) for i in range(32)]; u37 = [g.X(D_prev[i], g.A(e36[i], D_cur[i])) for i in range(32)]
  e37 = g.add2c(g.add5_w5_fused(e33, u37, g.S1w(e36), a33, w37, cin=r37), rem37)
  ch38 = [g.A(g.inv(e37[i]), e35[i]) for i in range(32)]
  X38 = g.add6_interleaved_x38(get_W(36), get_W(31), get_s0_split(23), get_W(22), e34, ch38)
  z39 = g.add5_fused(g.s1w(get_W(37)), get_W(32), get_s0_split(24), get_W(23), e35)

  outs = (z39, X38, a33, a32, t1_35, Q34, e37, e36)
  out_nodes = [outs[j][i][0] for j in range(8) for i in range(32)]
  out_pols = tuple(outs[j][i][1] for j in range(8) for i in range(32))

  # Dead-gate pruning
  live = [False] * (256 + len(g.ops))
  for nid in out_nodes: live[nid] = True
  for idx in range(len(g.ops) - 1, -1, -1):
    if live[256 + idx]: _, n1, n2 = g.ops[idx]; live[n1] = True; live[n2] = True
  old2new = {i: i for i in range(256)}; ops = []; op_counts = [0, 0, 0, 0]
  for idx, (op, n1, n2) in enumerate(g.ops):
    if live[256 + idx]:
      old2new[256 + idx] = 256 + len(ops); ops.append((op, old2new[n1], old2new[n2])); op_counts[op] += 1
  out_nodes = [old2new[n] for n in out_nodes]

  # Exact zero-move best-fit register allocator
  N = 256 + len(ops); uses = [0] * N; out_slot = [-1] * N; last_use = [-1] * N
  for idx, (op, n1, n2) in enumerate(ops):
    uses[n1] += 1; uses[n2] += 1; last_use[n1] = idx; last_use[n2] = idx
  for slot, nid in enumerate(out_nodes): out_slot[nid] = slot; uses[nid] += 1
  born_out = [out_nodes[r] - 256 for r in range(256)]
  cur_live = peak_live = 256; rem0 = list(uses)
  for op, n1, n2 in ops:
    rem0[n1] -= 1
    if rem0[n1] == 0: cur_live -= 1
    rem0[n2] -= 1
    if rem0[n2] == 0: cur_live -= 1
    cur_live += 1
    if cur_live > peak_live: peak_live = cur_live
  reg_of = [-1] * N
  for r in range(256): reg_of[r] = r
  rem_u = list(uses); free_hi = []; free_lo = set(); next_reg = 256; stream = []
  for idx, (op, n1, n2) in enumerate(ops):
    nid = 256 + idx; r1 = reg_of[n1]; r2 = reg_of[n2]
    rem_u[n1] -= 1
    if rem_u[n1] == 0: (free_lo.add(r1) if r1 < 256 else free_hi.append(r1))
    rem_u[n2] -= 1
    if rem_u[n2] == 0: (free_lo.add(r2) if r2 < 256 else free_hi.append(r2))
    slot = out_slot[nid]
    if slot >= 0:
      assert slot in free_lo; free_lo.remove(slot); dst = slot
    else:
      lu = last_use[nid]; best_r = -1; best_bo = 10**9
      for r in sorted(free_lo):
        bo = born_out[r]
        if bo > lu and bo < best_bo: best_bo = bo; best_r = r
      if best_r >= 0: free_lo.remove(best_r); dst = best_r
      elif free_hi: dst = free_hi.pop()
      else: dst = next_reg; next_reg += 1
    reg_of[nid] = dst; stream.append((op, dst, r1, r2))
  assert next_reg <= 1024
  packed = b"".join(struct.pack("<I", (op << 30) | (dst << 20) | (r1 << 10) | r2) for op, dst, r1, r2 in stream)
  return {
    "stream": tuple(stream), "out_pols": out_pols, "n_regs": next_reg, "peak_live": peak_live,
    "ph": len(stream), "n_xor": op_counts[0], "n_and": op_counts[1], "n_or": op_counts[2],
    "n_andn": op_counts[3], "n_out_not": sum(out_pols), "bc_bytes": len(packed),
    "bc_sha256": hashlib.sha256(packed).hexdigest(),
  }

def run_kernel_256(kernel, regs, m=None):
  stream = kernel["stream"]; out_pols = kernel["out_pols"]
  if m is None:
    for op, dst, r1, r2 in stream:
      if op == OP_XOR: regs[dst] = regs[r1] ^ regs[r2]
      elif op == OP_AND: regs[dst] = regs[r1] & regs[r2]
      elif op == OP_OR: regs[dst] = regs[r1] | regs[r2]
      else: regs[dst] = regs[r1] & (regs[r2] ^ M256)
    for s in range(256):
      if out_pols[s]: regs[s] ^= M256
  else:
    for op, dst, r1, r2 in stream:
      if op == OP_XOR: regs[dst] = m.xor256(regs[r1], regs[r2])
      elif op == OP_AND: regs[dst] = m.and256(regs[r1], regs[r2])
      elif op == OP_OR: regs[dst] = m.or256(regs[r1], regs[r2])
      else: regs[dst] = m.andn256(regs[r1], regs[r2])
    for s in range(256):
      if out_pols[s]: regs[s] = m.not256(regs[s])

# Static straight-line 32-bit Walk-B Recovery Program (RecProg: 0 dynamic RAM addresses, 0 branches!)
# Code size <= 760 instructions x 4 B = 3,040 B (well inside mem_code_ctrl_rec = 8,192 B!).
def rec_eval_1lane(plan, Y8, m=None):
  w_pre = plan["w_pre"]; off_shift = plan["off_shift"]; delta35 = plan["delta35"]; cw_msg = plan["cw_msg"]
  if m is None:
    w = [0] * 40
    for t in range(8): w[t] = w_pre[t]
    for j in range(8): w[8 + j] = (Y8[j] - off_shift[8 + j]) & M32
    for t in range(16, 40): w[t] = (_s1(w[t - 2]) + w[t - 7] + _s0(w[t - 15]) + w[t - 16]) & M32
    a, b, c, d = plan["st8_a"]; e, f, g, h = plan["st8_e"]
    for t in range(8, 34):
      t1 = (h + _S1(e) + _ch(e, f, g) + K40[t] + w[t]) & M32
      t2 = (_S0(a) + _maj(a, b, c)) & M32
      h, g, f, e, d, c, b, a = g, f, e, (d + t1) & M32, c, b, a, (t1 + t2) & M32
    t1_34 = (h + _S1(e) + _ch(e, f, g) + K40[34] + w[34]) & M32
    e34 = (d + t1_34) & M32; Q34 = (t1_34 + ((a ^ b) & c)) & M32
    a33, a32, a31, e33, e32, e31 = a, b, c, e, f, g
    t1_35_full = (e31 + _S1(e34) + _ch(e34, e33, e32) + K40[35] + w[35]) & M32
    e35 = (a31 + t1_35_full) & M32
    e36 = (a32 + e32 + _S1(e35) + _ch(e35, e34, e33) + K40[36] + w[36]) & M32
    e37 = (a33 + e33 + _S1(e36) + _ch(e36, e35, e34) + K40[37] + w[37]) & M32
    X38 = (e34 + ((~e37 & M32) & e35) + w[38]) & M32
    z39 = (e35 + w[39]) & M32
    return (z39, X38, a33, a32, (t1_35_full - delta35) & M32, Q34, e37, e36)

  def ms0(x): return m.xor32(m.xor32(m.ror32(x, 7), m.ror32(x, 18)), m.shr32(x, 3))
  def ms1(x): return m.xor32(m.xor32(m.ror32(x, 17), m.ror32(x, 19)), m.shr32(x, 10))
  def mS0(x): return m.xor32(m.xor32(m.ror32(x, 2), m.ror32(x, 13)), m.ror32(x, 22))
  def mS1(x): return m.xor32(m.xor32(m.ror32(x, 6), m.ror32(x, 11)), m.ror32(x, 25))
  def mch(x, y, z): return m.xor32(z, m.and32(x, m.xor32(y, z)))
  def mmaj(x, y, z): return m.or32(m.and32(x, y), m.and32(z, m.xor32(x, y)))

  w = [0] * 40
  for t in range(8): w[t] = w_pre[t]
  for j in range(8):
    S = off_shift[8 + j]; w[8 + j] = Y8[j] if S == 0 else m.sub32(Y8[j], S)
  # Static unrolled schedule W[16..39] (pre-folding constant CW_MSG[16..23]!)
  for t in range(16, 23):
    w[t] = m.add32(m.add32(ms1(w[t - 2]), w[t - 7]), cw_msg[t])
  w[23] = m.add32(m.add32(ms1(w[21]), w[16]), m.add32(ms0(w[8]), cw_msg[23]))
  for t in range(24, 40):
    w[t] = m.add32(m.add32(ms1(w[t - 2]), w[t - 7]), m.add32(ms0(w[t - 15]), w[t - 16]))
  # Static unrolled Rounds 8..39 (st8_a, st8_e, K40[t] are static immediates!)
  a, b, c, d = plan["st8_a"]; e, f, g, h = plan["st8_e"]
  # Round 8: a8 = e8 = w[8] up to free bit-31 flip! (Compute straight-line from st8 constants)
  c8_const = (h + _S1(e) + _ch(e, f, g) + K40[8]) & M32
  t1_8 = w[8] if c8_const == 0 else m.add32(c8_const, w[8])
  t2_8 = (_S0(a) + _maj(a, b, c)) & M32
  e8 = t1_8 if d == 0 else m.add32(d, t1_8); a8 = t1_8 if t2_8 == 0 else m.add32(t1_8, t2_8)
  h, g, f, e, d, c, b, a = g, f, e, e8, c, b, a, a8
  for t in range(9, 34):
    t1 = m.add32(m.add32(h, mS1(e)), m.add32(mch(e, f, g), m.add32(K40[t], w[t])))
    t2 = m.add32(mS0(a), mmaj(a, b, c))
    h, g, f, e, d, c, b, a = g, f, e, m.add32(d, t1), c, b, a, m.add32(t1, t2)
  t1_34 = m.add32(m.add32(h, mS1(e)), m.add32(mch(e, f, g), m.add32(K40[34], w[34])))
  e34 = m.add32(d, t1_34); Q34 = m.add32(t1_34, m.and32(m.xor32(a, b), c))
  a33, a32, a31, e33, e32, e31 = a, b, c, e, f, g
  t1_35_full = m.add32(m.add32(e31, mS1(e34)), m.add32(mch(e34, e33, e32), m.add32(K40[35], w[35])))
  t1_35_raw = t1_35_full if delta35 == 0 else m.sub32(t1_35_full, delta35)
  e35 = m.add32(a31, t1_35_full)
  e36 = m.add32(m.add32(a32, e32), m.add32(m.add32(mS1(e35), mch(e35, e34, e33)), m.add32(K40[36], w[36])))
  e37 = m.add32(m.add32(a33, e33), m.add32(m.add32(mS1(e36), mch(e36, e35, e34)), m.add32(K40[37], w[37])))
  X38 = m.add32(m.add32(e34, m.and32(m.not32(e37), e35)), w[38])
  z39 = m.add32(e35, w[39])
  return (z39, X38, a33, a32, t1_35_raw, Q34, e37, e36)

def enc_invert_digest(plan, walk_out):
  z39v, X38v, a33v, a32v, t1_35_raw, Q34v, e37v, e36v = walk_out
  t1_35v = (t1_35_raw + plan["delta35"]) & M32; t1_37v = (e37v - a33v) & M32; t1_36v = (e36v - a32v) & M32
  a34v = (Q34v + (a33v & a32v) + _S0(a33v)) & M32
  t1_38v = (X38v + (e37v & e36v) + _S1(e37v) + K40[38]) & M32; e38v = (a34v + t1_38v) & M32
  a35v = (t1_35v + _S0(a34v) + _maj(a34v, a33v, a32v)) & M32
  a36v = (t1_36v + _S0(a35v) + _maj(a35v, a34v, a33v)) & M32
  a37v = (t1_37v + _S0(a36v) + _maj(a36v, a35v, a34v)) & M32
  a38v = (t1_38v + _S0(a37v) + _maj(a37v, a36v, a35v)) & M32
  t1_39v = (z39v + _S1(e38v) + _ch(e38v, e37v, e36v) + K40[39]) & M32
  a39v = (t1_39v + _S0(a38v) + _maj(a38v, a37v, a36v)) & M32; e39v = (a35v + t1_39v) & M32
  cv2 = tuple((st + ci) & M32 for st, ci in zip((a39v, a38v, a37v, a36v, e39v, e38v, e37v, e36v), plan["cv1"]))
  return struct.pack(">8I", *compress40(cv2, _PAD128_W))

def build_128b_msg(plan, Y8):
  w_pre = plan["w_pre"]; off_shift = plan["off_shift"]
  b1_w = list(w_pre) + [((Y8[j] - off_shift[8 + j]) & M32) for j in range(8)]
  return plan["b0_bytes"] + struct.pack(">16I", *b1_w)

def recover_collision_2pass(step_fn, is_dp_fn, seed_a, seed_b, cr, kchk):
  D = max(1, (cr + kchk - 1) // kchk)
  chk_a = [None] * (kchk + 1); chk_b = [None] * (kchk + 1); calls = 0
  def walk_p1(start, chks):
    nonlocal calls
    x = start; ci = 0
    for s in range(cr):
      if s % D == 0: chks[ci] = x; ci += 1
      x = step_fn(x); calls += 1
      if is_dp_fn(x): return s + 1, x
    return -1, None
  len_a, dp_a = walk_p1(seed_a, chk_a)
  if len_a < 0: return None, None, calls
  len_b, dp_b = walk_p1(seed_b, chk_b)
  if len_b < 0 or dp_a != dp_b: return None, None, calls
  if len_a < len_b: len_a, len_b = len_b, len_a; chk_a, chk_b = chk_b, chk_a
  diff = len_a - len_b
  def eval_at(chks, step_idx):
    nonlocal calls
    q, r = divmod(step_idx, D); x = chks[q]
    for _ in range(r): x = step_fn(x); calls += 1
    return x
  if eval_at(chk_a, diff) == chk_b[0]: return None, None, calls
  lo, hi = 0, (len_b - 1) // D
  while lo < hi:
    mid = (lo + hi + 1) // 2
    if eval_at(chk_a, diff + mid * D) == chk_b[mid]: hi = mid - 1
    else: lo = mid
  xa, xb = eval_at(chk_a, diff + lo * D), chk_b[lo]
  for _ in range(D + 2):
    na, nb = step_fn(xa), step_fn(xb); calls += 2
    if na == nb: return (xa, xb, calls) if xa != xb else (None, None, calls)
    xa, xb = na, nb
  return None, None, calls

_Z80_PLANES = (30, 31) + tuple(range(32, 96)) + tuple(range(108, 122))
_WIN12_PLANES = tuple(range(96, 108))
_TAG47_PLANES = tuple(range(128, 144)) + tuple(range(160, 191))

def _trail_seed_y8(plan, seed8, tid, m=None):
  if m is None: return rec_eval_1lane(plan, (seed8[0] ^ tid,) + seed8[1:])
  return rec_eval_1lane(plan, (m.xor32(seed8[0], tid),) + seed8[1:], m=m)

def _get_bits_256(regs, lmask, planes, m, is64=False):
  v = 0
  for idx, p in enumerate(planes):
    b = m.ne256(m.and256(regs[p], lmask), 0)
    v = m.or64(v, b << idx) if is64 else m.or32(v, b << idx)
  return v

def _set_lane_256(regs, lmask, y8, m):
  nmask = m.not256(lmask)
  for j in range(8):
    wj = y8[j]
    for i in range(32):
      p = j * 32 + i; b = m.ne32(m.and32(m.shr32(wj, i), 1), 0)
      regs[p] = m.sel256(b, m.or256(regs[p], lmask), m.and256(regs[p], nmask))

# Exhibited program-enforced search loop (100% metered through Mach; proves every gate-ledger.json cap!)
def run_attack_loop_counted(plan, kernel, regs, seed8, B_lim, H1_CAP, H2_CAP, H3_CAP, tmax, CMAX, Tp, c_age, s1, s2, m, init_lanes=False):
  n_slots = tmax + 256 + CMAX; nw = (n_slots + 4) // 5; table = [0] * nw; M48 = (1 << 48) - 1
  lane_tid = list(range(256)); age_lo = [0] * 256; age_hi = [0] * 256; next_tid = 256
  if init_lanes:
    for k in range(256):
      _set_lane_256(regs, m.shl256(1, k), _trail_seed_y8(plan, seed8, k, m), m)
  h1_lo = h1_hi = h2_lo = h2_hi = h3 = fin = cuts = 0
  B_mid_lim = (B_lim + (1 << 32) - 1) >> 32; bm_lo = bm_hi = 0
  last_lo = (B_mid_lim - 1) & M64; last_hi = (B_mid_lim - 1) >> 64; rem = B_lim & M32
  rem_chunk = rem if rem else (1 << 32)
  def lt128(alo, ahi, blo, bhi):
    return m.ult64(alo, blo) if m.eq64(ahi, bhi) else m.ult64(ahi, bhi)
  while m.br(lt128(bm_lo, bm_hi, B_mid_lim & M64, B_mid_lim >> 64)):
    is_last = m.and64(m.eq64(bm_lo, last_lo), m.eq64(bm_hi, last_hi))
    end_lo = m.sel32(is_last, rem, 0); chunk_lo = m.sel64(is_last, rem_chunk, 1 << 32)
    b_lo = 0
    while True:
      run_kernel_256(kernel, regs, m=m)
      acc = regs[0]
      for p in range(1, s1): acc = m.and256(acc, regs[p])
      if m.br(m.ne256(acc, 0)):
        h1_lo = m.add64(h1_lo, 1); h1_hi = m.add64(h1_hi, m.eq64(h1_lo, 0))
        if m.br(lt128(H1_CAP & M64, H1_CAP >> 64, h1_lo, h1_hi)): return ("H1_CAP", None)
        for p in range(s1, s1 + s2): acc = m.and256(acc, regs[p])
        if m.br(m.ne256(acc, 0)):
          h2_lo = m.add64(h2_lo, 1); h2_hi = m.add64(h2_hi, m.eq64(h2_lo, 0))
          if m.br(lt128(H2_CAP & M64, H2_CAP >> 64, h2_lo, h2_hi)): return ("H2_CAP", None)
          z80 = regs[_Z80_PLANES[0]]
          for p in _Z80_PLANES[1:]: z80 = m.or256(z80, regs[p])
          acc = m.and256(acc, m.not256(z80))
          if m.br(m.ne256(acc, 0)):
            h3 = m.add32(h3, 1)
            if m.br(m.ult32(H3_CAP, h3)): return ("H3_CAP", None)
            while m.br(m.ne256(acc, 0)):
              lane = m.ctz256(acc); acc = m.and256(acc, m.sub256(acc, 1))
              lmask = m.shl256(1, lane)
              low12 = _get_bits_256(regs, lmask, _WIN12_PLANES, m, False)
              if m.br(m.ult32(low12, Tp)):
                fin = m.add32(fin, 1)
                if m.br(m.ult32(tmax, fin)): return ("TMAX", None)
                tag = m.or64(_get_bits_256(regs, lmask, _TAG47_PLANES, m, True) << 1, 1)
                tid = lane_tid[m.addr(lane, 256)]
                wi = 0
                while m.br(m.ult32(wi, nw)):
                  w = table[m.addr(wi, nw)]; hit = 0; h_sl = 0
                  for sl in range(5):
                    eq = m.eq64(m.and64((w >> (48 * sl)) & M64, M48), tag)
                    hit = m.or64(hit, eq); h_sl = m.sel32(eq, sl, h_sl)
                  if m.br(hit): return ("COLL_CAND", (wi * 5 + h_sl, tid))
                  wi = m.add32(wi, 1)
                twi, tsl = divmod(tid, 5); w0 = table[m.addr(twi, nw)]; wn = w0
                for sl in range(5):
                  cm = (M48 << (48 * sl)) ^ M256; cand = m.or256(m.and256(w0, cm), tag << (48 * sl))
                  wn = m.sel256(m.eq32(tsl, sl), cand, wn)
                table[m.addr(twi, nw)] = wn; lane_tid[m.addr(lane, 256)] = next_tid
                age_lo[m.addr(lane, 256)] = 0; age_hi[m.addr(lane, 256)] = 0
                _set_lane_256(regs, lmask, _trail_seed_y8(plan, seed8, next_tid, m), m)
                next_tid = m.add32(next_tid, 1)
      b_lo = m.add32(b_lo, 1)
      if not m.br(m.ne32(b_lo, end_lo)): break
    for k in range(256):
      prev = age_lo[k]; age_lo[k] = m.add64(prev, chunk_lo)
      age_hi[k] = m.add64(age_hi[k], m.ult64(age_lo[k], prev))
      if m.br(lt128(c_age & M64, c_age >> 64, age_lo[k], age_hi[k])):
        cuts = m.add32(cuts, 1)
        if m.br(m.ult32(CMAX, cuts)): return ("CMAX", None)
        lane_tid[m.addr(k, 256)] = next_tid; age_lo[m.addr(k, 256)] = 0; age_hi[m.addr(k, 256)] = 0
        _set_lane_256(regs, m.shl256(1, k), _trail_seed_y8(plan, seed8, next_tid, m), m)
        next_tid = m.add32(next_tid, 1)
    bm_lo = m.add64(bm_lo, 1); bm_hi = m.add64(bm_hi, m.eq64(bm_lo, 0))
  return ("DONE", None)

D_REF, N_COMP40 = 60998, 69058
TWO122, TWO256, TWO257 = Decimal(1 << 122), Decimal(1 << 256), Decimal(1 << 257)

def certify_plan(kernel, rec_1lane_gates, rec_counts, s1=12, s2=18, KR=Decimal("14.5"), KAPPA=24, CMAX=7, fast_pair=None):
  PH, n_regs = kernel["ph"], kernel["n_regs"]
  mem_code_kernel = PH * 4
  mem_code_ctrl_rec = 8192
  mem_regfile = (n_regs + 4) * 32 + 32
  mem_trail_state = 256 * (4 + 16)
  mem_scalars = 2048
  fixed_mem = mem_code_kernel + mem_code_ctrl_rec + mem_regfile + mem_trail_state + mem_scalars
  table_bytes = ((1 << 20) - fixed_mem) & ~63
  total_mem = fixed_mem + table_bytes
  assert total_mem <= (1 << 20)
  nw_tbl = table_bytes // 32
  n_slots = nw_tbl * 5
  tmax = n_slots - 256 - CMAX
  kchk = (nw_tbl // 2) - 1

  def eval_lemma2(Tp, B_int, eps_hazard=Decimal(0)):
    theta = Decimal(Tp) / TWO122; L = TWO122 / Decimal(Tp); E = Decimal(256 * B_int)
    ln1mt = (Decimal(1) - theta).ln(); hscale = Decimal(1) - eps_hazard
    P_no_coll = (-(hscale * E * (E - 1) / TWO257)).exp()
    t_split = max(0, B_int - int(Decimal(14) * L))
    pts = [0] + [(t_split * j) // 50 for j in range(1, 50)]
    if t_split > 0: pts.append(t_split)
    pts += [t_split + ((B_int - t_split) * j) // 350 for j in range(1, 351)]
    pts = sorted(set(pts))
    w = [(Decimal(B_int - t) * ln1mt).exp() for t in pts]
    p_coll_and_dp = Decimal(0)
    for k in range(1, len(pts) - 1):
      Ek = Decimal(256 * pts[k])
      Uk = (-(hscale * Ek * (Ek - 1) / TWO257)).exp()
      p_coll_and_dp += (Decimal(1) - Uk) * (w[k + 1] - w[k])
    P_delay = (Decimal(1) - P_no_coll) - p_coll_and_dp
    P_same = Decimal(n_slots) * L * L / TWO256
    P_2nd_cycle = (E * L + L * L) / TWO256
    P_active_delay = Decimal(4 * 256 * 255) * L * L / TWO256
    cr = int((KR * L).to_integral_value(rounding="ROUND_CEILING"))
    P_rec = Decimal(2) * (Decimal(cr - 1) * ln1mt).exp() * (Decimal(1) + Decimal(cr - 1) * theta / (Decimal(1) - theta))
    c_age = int((Decimal(KAPPA) * L).to_integral_value(rounding="ROUND_CEILING"))
    P_any_cut = Decimal(n_slots) * (Decimal(c_age) * ln1mt).exp()
    P_key = Decimal(tmax * (tmax - 1)) / Decimal(1 << 48)
    mu = E * theta
    if mu >= tmax - 60: return Decimal(-1), {}
    # Fresh+collision coupling: C_tot <= Bin(E, E/2^256) => P(C_tot > 60) < 10^-65; <= 60 re-traversals add <= 60 DPs
    mu_c = E * E / TWO256
    assert Decimal(60) * (Decimal(60) / mu_c).ln() - (Decimal(60) - mu_c) > Decimal(150)
    t_eff = Decimal(tmax - 60)
    r_t = t_eff / mu
    P_table = (-(t_eff * r_t.ln() - (t_eff - mu))).exp() + Decimal("1e-60")
    P_seed = Decimal(n_slots) * (E + Decimal(n_slots)) / TWO256
    # Per-trail fresh filter bounds over <= c_age steps (Chernoff + union bound over n_slots < 10^-80)
    m1_tr = int((Decimal("1.5") * Decimal(c_age) / Decimal(1 << s1)).to_integral_value(rounding="ROUND_CEILING"))
    m2_tr = int((Decimal("2") * Decimal(c_age) / Decimal(1 << (s1 + s2))).to_integral_value(rounding="ROUND_CEILING"))
    m3_tr = 250
    mu3_tr = Decimal(c_age) / Decimal(1 << 110)
    assert Decimal(m3_tr) * (Decimal(m3_tr) / mu3_tr).ln() - (Decimal(m3_tr) - mu3_tr) > Decimal(200)
    p1 = Decimal(1) - (Decimal(1) - Decimal(1) / Decimal(1 << s1)) ** 256
    H1_CAP = int((Decimal(B_int) * Decimal("0.06300")).to_integral_value(rounding="ROUND_CEILING"))
    h1_eff = Decimal(H1_CAP - 60 * m1_tr)
    assert h1_eff > Decimal(B_int) * p1 and h1_eff * (h1_eff / (Decimal(B_int) * p1)).ln() - (h1_eff - Decimal(B_int) * p1) > Decimal(1000)
    p2 = Decimal(1) - (Decimal(1) - Decimal(1) / Decimal(1 << (s1 + s2))) ** 256
    H2_CAP = int((Decimal(B_int) / Decimal(1 << (s1 + s2 - 9))).to_integral_value(rounding="ROUND_CEILING"))
    h2_eff = Decimal(H2_CAP - 60 * m2_tr)
    assert h2_eff > Decimal(B_int) * p2 and h2_eff * (h2_eff / (Decimal(B_int) * p2)).ln() - (h2_eff - Decimal(B_int) * p2) > Decimal(1000)
    p3 = Decimal(1) - (Decimal(1) - Decimal(1) / Decimal(1 << 110)) ** 256
    H3_CAP = int((Decimal(B_int) * p3 * Decimal("1.25")).to_integral_value(rounding="ROUND_CEILING"))
    h3_eff = Decimal(H3_CAP - 60 * m3_tr)
    assert h3_eff > Decimal(B_int) * p3 and h3_eff * (h3_eff / (Decimal(B_int) * p3)).ln() - (h3_eff - Decimal(B_int) * p3) > Decimal(1000)
    P_F = p_coll_and_dp - P_same - P_2nd_cycle - P_active_delay - P_rec - P_any_cut - P_key - P_table - P_seed - Decimal("4e-60")
    return P_F, {
      "P_F": P_F, "P_no_coll": P_no_coll, "P_delay": P_delay, "P_same": P_same,
      "P_2nd_cycle": P_2nd_cycle, "P_active_delay": P_active_delay, "P_rec": P_rec,
      "P_cut": P_any_cut, "P_key": P_key, "P_table": P_table, "P_seed": P_seed,
      "cr": cr, "c_age": c_age, "H1_CAP": H1_CAP, "H2_CAP": H2_CAP, "H3_CAP": H3_CAP, "L": L, "mu": mu,
    }

  def score_pair(Tp, B_int):
    PF, info = eval_lemma2(Tp, B_int)
    cr = info["cr"]; D_chk = (cr + kchk - 1) // kchk
    rec_calls = 2 * cr + (int(math.ceil(math.log2(kchk))) + 3) * D_chk
    B_mid = B_int // (1 << 32) + 1
    G_kernel = B_int * PH * 256
    G_s1 = B_int * ((s1 - 1) * 256 + 511 + 250)
    G_loop = B_int * (154 + 63 + 250) + B_mid * (314 + 253 + 250 + 606 + 256 * (314 + 253 + 250))
    G_t2 = info["H1_CAP"] * (s2 * 256 + 511 + 250 + 2 * 314 + 2 * 127 + 253 + 250)
    G_s2 = info["H2_CAP"] * (79 * 256 + 256 + 511 + 250 + 2 * 314 + 2 * 127 + 253 + 250) + info["H3_CAP"] * 5_500_000
    G_tbl = (tmax * n_slots) * (471 + 127 + 250 + 154 + 125 + 250) + n_slots * (rec_1lane_gates + 400_000)
    G_rec = rec_calls * rec_1lane_gates + (2 * cr + kchk) * (154 + 125 + 250 + 471 + 127)
    G_pre = B0_PREPROC_COMPRESSIONS * N_COMP40 + B0_PREPROC_COMPRESSIONS * 384 * 6000 + 250_000_000
    G_tot = G_kernel + G_s1 + G_loop + G_t2 + G_s2 + G_tbl + G_rec + G_pre
    sc = (Decimal(G_tot) / Decimal(D_REF)).ln() / Decimal(2).ln()
    return (sc, Tp, B_int, PF, info, rec_calls, D_chk, B_mid, G_tot, G_kernel, G_s1 + G_loop + G_t2 + G_s2 + G_tbl, G_rec, G_pre)

  if fast_pair is not None:
    best = score_pair(fast_pair[0], fast_pair[1])
  else:
    E0 = math.sqrt(-math.log(0.61) * (2**257) / 0.99)
    Tp_est = int((tmax - 8 * math.sqrt(tmax)) * (2**122) / E0)
    best = None
    for Tp in range(Tp_est - 14, Tp_est + 15, 2):
      lo, hi = int(E0 / 256), int(E0 * 1.02 / 256)
      if eval_lemma2(Tp, hi, Decimal("0.01"))[0] < Decimal("0.390000001"): continue
      for _ in range(56):
        mid = (lo + hi) // 2
        if eval_lemma2(Tp, mid, Decimal("0.01"))[0] >= Decimal("0.390000001"): hi = mid
        else: lo = mid
      cand = score_pair(Tp, hi)
      if best is None or cand[0] < best[0]: best = cand

  sc, Tp, B_int, PF, info, rec_calls, D_chk, B_mid, G_tot, G_kernel, G_ctrl, G_rec, G_pre = best
  sens = {eps: eval_lemma2(Tp, B_int, Decimal(eps))[0] for eps in ("0.01", "0.05", "0.10", "0.25")}
  return {
    "PH": PH, "n_regs": n_regs, "peak_live": kernel["peak_live"],
    "mem_code_kernel": mem_code_kernel, "mem_code_ctrl_rec": mem_code_ctrl_rec,
    "mem_regfile": mem_regfile, "mem_trail_state": mem_trail_state,
    "mem_scalars": mem_scalars, "table_bytes": table_bytes, "total_mem": total_mem,
    "nw_tbl": nw_tbl, "n_slots": n_slots, "tmax": tmax, "kchk": kchk, "s1": s1, "s2": s2,
    "KR": str(KR), "KAPPA": KAPPA, "CMAX": CMAX, "Tp": Tp, "B": B_int, "B_mid": B_mid,
    "cr": info["cr"], "D_chk": D_chk, "rec_calls": rec_calls, "c_age": info["c_age"],
    "H1_CAP": info["H1_CAP"], "H2_CAP": info["H2_CAP"], "H3_CAP": info["H3_CAP"], "P_F": PF, "info": info, "sens": sens,
    "G_tot": G_tot, "G_kernel": G_kernel, "G_ctrl": G_ctrl, "G_rec": G_rec, "G_pre": G_pre,
    "time_log2_exact": sc, "rec_1lane_gates": rec_1lane_gates, "rec_counts": rec_counts,
  }

def _seed_to_y8(seed_hex, tid):
  return struct.unpack(">8I", hashlib.sha256(bytes.fromhex(seed_hex) + struct.pack(">I", tid)).digest())

def _y8_to_bitplanes(y8_list, n_regs):
  regs = [0] * n_regs
  for j in range(8):
    for i in range(32):
      v = 0
      for k, y8 in enumerate(y8_list):
        if (y8[j] >> i) & 1: v |= (1 << k)
      regs[j * 32 + i] = v
  return regs

def _bitplanes_to_y8(regs, k):
  return tuple(sum((((regs[j * 32 + i] >> k) & 1) << i) for i in range(32)) for j in range(8))

def _digest_tail_step(plan, y8, mask_bits, salt=b""):
  dig = enc_invert_digest(plan, rec_eval_1lane(plan, y8))
  low = int.from_bytes(dig[-2:], "big") & ((1 << mask_bits) - 1)
  return struct.unpack(">8I", hashlib.sha256(salt + struct.pack(">H", low)).digest()), low

def find_truncated_collision_vw(plan, kernel, seed_hex, mask_bits=10, use_bitslice_first=False):
  dp_mask = 0x1 if mask_bits <= 8 else 0x3
  is_dp = lambda y8: (y8[0] & dp_mask) == dp_mask
  salt = bytes.fromhex(seed_hex[:8])
  step_fn = lambda y8: _digest_tail_step(plan, y8, mask_bits, salt)[0]
  bs_checked = 0
  if use_bitslice_first:
    y_init = [_seed_to_y8(seed_hex, tid) for tid in range(256)]
    regs = _y8_to_bitplanes(y_init, kernel["n_regs"])
    run_kernel_256(kernel, regs)
    for k in range(8):
      bs_out = _bitplanes_to_y8(regs, k)
      assert bs_out == rec_eval_1lane(plan, y_init[k])
      assert enc_invert_digest(plan, bs_out) == sha256_r40_digest(build_128b_msg(plan, y_init[k]))
    bs_checked = 8
  table = []; cr = 24 if mask_bits <= 8 else 48; kchk = 16
  for tid in range(2048):
    x = _seed_to_y8(seed_hex, tid); dp_tag = 0
    for _ in range(cr):
      x = step_fn(x)
      if is_dp(x): dp_tag = (((x[0] << 16) ^ x[1]) & ((1 << 47) - 1)) << 1 | 1; break
    if dp_tag:
      for ptid, ptag in enumerate(table):
        if ptag == dp_tag:
          sa, sb = _seed_to_y8(seed_hex, ptid), _seed_to_y8(seed_hex, tid)
          pa, pb, rc = recover_collision_2pass(step_fn, is_dp, sa, sb, cr, kchk)
          if pa is not None and pb is not None and pa != pb:
            ma, mb = build_128b_msg(plan, pa), build_128b_msg(plan, pb)
            da, db = sha256_r40_digest(ma), sha256_r40_digest(mb)
            if ma != mb and ((int.from_bytes(da, "big") ^ int.from_bytes(db, "big")) & ((1 << mask_bits) - 1)) == 0:
              return ma, mb, {"trails": tid + 1, "rec_calls": rc, "bs_checked": bs_checked}
    table.append(dp_tag)
  raise RuntimeError("No truncated collision found")

PINNED_TP = 1962
PINNED_B = 1331295236795379148542164930798362624

def run_selftest(verbose=True, fast_cert=False, plan=None, kernel=None):
  if plan is None: plan = compute_prefix_plan()
  assert mine_b0_prefix(B0_IDX, 1) == (plan["coupled_cost"], B0_IDX, VAR384)
  if kernel is None: kernel = build_kernel(plan)
  y_tests = [_seed_to_y8("00" * 32, i) for i in range(256)]
  regs = _y8_to_bitplanes(y_tests, kernel["n_regs"])
  m256 = Mach(check=True)
  run_kernel_256(kernel, regs, m=m256)
  assert m256.c[0] == kernel["n_xor"]
  assert m256.c[1] == kernel["n_and"] + kernel["n_andn"]
  assert m256.c[2] == kernel["n_or"]
  assert m256.c[3] == kernel["n_andn"] + kernel["n_out_not"]
  assert m256.total_gates() == kernel["ph"] * 256
  for k in range(256):
    got = _bitplanes_to_y8(regs, k)
    assert enc_invert_digest(plan, got) == sha256_r40_digest(build_128b_msg(plan, y_tests[k]))

  m32 = Mach(check=True)
  for k in range(4):
    m32.reset()
    assert rec_eval_1lane(plan, y_tests[k], m=m32) == _bitplanes_to_y8(regs, k)
  rec_g = m32.total_gates(); rec_counts = tuple(m32.c)
  assert sum(rec_counts) <= 800 and rec_counts[18] == 0 and rec_counts[27] == 0 and rec_counts[28] == 0

  for _ in range(2): run_kernel_256(kernel, regs)
  for k in range(8):
    x = y_tests[k]
    for _ in range(3): x = rec_eval_1lane(plan, x)
    assert _bitplanes_to_y8(regs, k) == x

  regs_demo = [0] * kernel["n_regs"]
  md = Mach(check=True)
  st_demo, _ = run_attack_loop_counted(plan, kernel, regs_demo, y_tests[0], 1, 10, 10, 10, 100, 7, PINNED_TP, 10**9, 12, 18, md, init_lanes=True)
  assert st_demo == "DONE" and md.c[0] == kernel["n_xor"]
  # Verify metered _set_lane_256 and _get_bits_256 roundtrip exactness on lane 5
  ml = Mach(check=True); l5 = ml.shl256(1, 5); y_chk = (0x3FFFFFFF, 0, 0, 0x00000123, 0x1234ABCD, 0x55AA55AA, 7, 9)
  _set_lane_256(regs_demo, l5, y_chk, ml)
  assert _get_bits_256(regs_demo, l5, _WIN12_PLANES, ml, False) == 0x123
  assert _get_bits_256(regs_demo, l5, _TAG47_PLANES, ml, True) == ((0x55AA55AA & 0x7FFFFFFF) << 16) | 0xABCD

  is_dp = lambda y8: (y8[0] & 0x1) == 0x1
  step_fn = lambda y8: _digest_tail_step(plan, y8, 8)[0]
  ok20 = 0
  for s_idx in range(20):
    sh = hashlib.sha256(b"chk-parity-" + struct.pack(">I", s_idx)).hexdigest()
    tbl = []; found = False
    for tid in range(512):
      x = _seed_to_y8(sh, tid); tag = 0
      for _ in range(48):
        x = step_fn(x)
        if is_dp(x): tag = (((x[0] << 16) ^ x[1]) & ((1 << 47) - 1)) << 1 | 1; break
      if tag:
        for ptid, ptag in enumerate(tbl):
          if ptag == tag:
            sa, sb = _seed_to_y8(sh, ptid), _seed_to_y8(sh, tid)
            pa1, pb1, _ = recover_collision_2pass(step_fn, is_dp, sa, sb, 48, 16)
            pa2, pb2, _ = recover_collision_2pass(step_fn, is_dp, sa, sb, 48, 3)
            if pa1 is not None:
              assert (pa1, pb1) in ((pa2, pb2), (pb2, pa2))
              assert step_fn(pa1) == step_fn(pb1) and pa1 != pb1
              ok20 += 1; found = True; break
      if found: break
      tbl.append(tag)
    assert found
  assert ok20 == 20

  cert = certify_plan(kernel, rec_g, rec_counts, fast_pair=((PINNED_TP, PINNED_B) if fast_cert else None))
  assert cert["P_F"] >= Decimal("0.393") and cert["sens"]["0.01"] >= Decimal("0.390000001") and cert["total_mem"] <= (1 << 20)
  if verbose:
    print(f"SELFTEST OK: PH={kernel['ph']} regs={kernel['n_regs']} rec={rec_g} mem={cert['total_mem']}B tmax={cert['tmax']} kchk={cert['kchk']}")
    print(f"  P_F={cert['P_F']:.12f} P_F(1%)={cert['sens']['0.01']:.12f} time_log2={cert['time_log2_exact']:.12f}")
  return plan, kernel, rec_g, rec_counts, cert

def audit_fullwidth_walkb(kernel, n_batches=128):
  r = [0] * kernel["n_regs"]
  for p in range(256): r[p] = int.from_bytes(hashlib.sha256(b"fw:" + p.to_bytes(2, "big")).digest(), "big")
  ones = ham = h8 = h12 = 0
  for _ in range(n_batches):
    pr = r[:256]; run_kernel_256(kernel, r); cu = r[:256]
    for p in range(256): ones += cu[p].bit_count(); ham += (cu[p] ^ pr[p]).bit_count()
    m = cu[0]
    for p in range(1, 8): m &= cu[p]
    h8 += m.bit_count()
    for p in range(8, 12): m &= cu[p]
    h12 += m.bit_count()
  n = n_batches * 256
  assert abs(ones / (n * 256) - 0.5) < 0.005 and abs(ham / n - 128.0) < 2.0 and 80 <= h8 <= 180
  return {"fw_evals": n, "fw_bit1_ppm": round(ones * 10**6 / (n * 256)), "fw_aval_milli": round(ham * 1000 / n), "fw_h8": h8, "fw_h12": h12}

def print_ledger_summary():
  plan, k, rec_g, rc, c = run_selftest(verbose=False); info = c["info"]
  print(f"B0_IDX={plan['b0_idx']} VAR384={plan['var384']} coupled={plan['coupled_cost']} OFF_SHIFT={ {x: hex(v) for x, v in plan['off_shift'].items() if v} }")
  print(f"PH={k['ph']} xor={k['n_xor']} and={k['n_and']} or={k['n_or']} andn={k['n_andn']} tot_and={k['n_and']+k['n_andn']} tot_not={k['n_andn']+k['n_out_not']} regs={k['n_regs']} bc={k['bc_bytes']} sha={k['bc_sha256']}")
  print(f"RecProg={rec_g} ({sum(rc)} ops): " + " ".join(f"{CAPS[i][0]}{CAPS[i][1]}={x}" for i, x in enumerate(rc) if x))
  print(f"Mem={c['total_mem']} B (tbl={c['table_bytes']} n_slots={c['n_slots']} tmax={c['tmax']} kchk={c['kchk']})")
  print(f"Walk: s1={c['s1']} s2={c['s2']} Tp={c['Tp']} B={c['B']} B_mid={c['B_mid']} H1={c['H1_CAP']} H2={c['H2_CAP']} H3={c['H3_CAP']}")
  print(f"Rec: cr={c['cr']} D_chk={c['D_chk']} rec_calls={c['rec_calls']} c_age={c['c_age']}")
  print(f"P_F={c['P_F']:.15f} P_no={info['P_no_coll']:.15f} P_del={info['P_delay']:.15f} P_rec={info['P_rec']:.15f} P_cut={info['P_cut']:.4e} P_key={info['P_key']:.4e} P_tbl={info['P_table']:.4e}")
  print(f"G_tot={c['G_tot']} time_log2={c['time_log2_exact']:.15f}")

def run_organizer_mode():
  req = json.loads(sys.stdin.read())
  exp_id = req["experiment_id"]; trials_req = req["trials"]
  plan = compute_prefix_plan(); kernel = build_kernel(plan)
  out_trials = []
  if exp_id == "r40-walkb-n10":
    for row in trials_req:
      idx, seed = row["trial"], row["seed"]; obs = {}
      if idx == 0:
        _, _, rec_g, _, cert = run_selftest(verbose=False, fast_cert=True, plan=plan, kernel=kernel)
        obs = {
          "ph_gates": kernel["ph"], "n_regs": kernel["n_regs"],
          "rec_1lane_gates": rec_g, "total_mem_bytes": cert["total_mem"],
          "tmax": cert["tmax"], "p_f_cert": float(cert["P_F"]),
          "time_log2_est": float(cert["time_log2_exact"]), "selftest_ok": 1,
        }
      ma, mb, st = find_truncated_collision_vw(plan, kernel, seed, mask_bits=10, use_bitslice_first=(idx == 0))
      obs.update({"trails": st["trails"], "rec_calls": st["rec_calls"], "bs_checked": st["bs_checked"]})
      out_trials.append({"trial": idx, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": obs})
  elif exp_id == "r40-walkb-kernel-audit":
    for row in trials_req:
      idx, seed = row["trial"], row["seed"]; obs = {}
      if idx == 0:
        _, _, rec_g, _, cert = run_selftest(verbose=False, fast_cert=True, plan=plan, kernel=kernel)
        obs = {
          "ph_gates": kernel["ph"], "n_xor": kernel["n_xor"],
          "n_and_tot": kernel["n_and"] + kernel["n_andn"], "n_or": kernel["n_or"],
          "n_regs": kernel["n_regs"], "rec_1lane_gates": rec_g, "selftest_ok": 1,
        }
        obs.update(audit_fullwidth_walkb(kernel, 128))
      else:
        y = _seed_to_y8(seed, idx)
        assert enc_invert_digest(plan, rec_eval_1lane(plan, y)) == sha256_r40_digest(build_128b_msg(plan, y))
        obs = {"rec_ref_ok": 1}
      ma, mb, st = find_truncated_collision_vw(plan, kernel, seed, mask_bits=8, use_bitslice_first=(idx == 0))
      obs["rec_calls"] = st["rec_calls"]
      out_trials.append({"trial": idx, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": obs})
  else:
    raise ValueError(f"Unknown experiment_id: {exp_id}")
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, sort_keys=True, separators=(",", ":")))

if __name__ == "__main__":
  if len(sys.argv) > 1:
    if sys.argv[1] == "--selftest": run_selftest(verbose=True)
    elif sys.argv[1] in ("--ledger", "--cert"): print_ledger_summary()
    else: raise SystemExit(f"Unknown arg: {sys.argv[1]}")
  else:
    run_organizer_mode()
