#!/usr/bin/env python3
"""SHA-256 R40 (sha256-r40-prefix-v1) Walk-B Collision Attack (PH=42445, CK=1)."""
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
NR0 = 29
NR1 = 32
NIN = 256 + NR0 + NR1
P0_SLOT = 256
P1_SLOT = 256 + NR0
JS_A32 = 2
B0_PREPROC_COMPRESSIONS = 1 << 32
_S0S1_RAW = (
 "1115200a131521220b16241412162526220c0b0d25290e192b1715192c2d161a2f0f181a30310e10"
 "2c333111191b3612131e381c1a1e393a1b1f3c141d1f3d3e39223e16021e42170002434403184601"
 "031f47484419473102044c1b03074e1c05074f50081d520604085354501e533e0709080a090b0a0c"
 "0c0e0d0f0f1110124e1254130509621406112164240752170c1d6768090d6a182b0a3024101b6e0c"
 "0d11701c6812725c380f3d6e20002601433846142d042f05171b7c064f4652193a093c0a0b1c8200"
 "6801420d480e040f0510"
)
_b = bytes.fromhex(_S0S1_RAW)
S0S1_STEPS = tuple((_b[i], _b[i + 1]) for i in range(0, len(_b), 2))
def _s0(x): return ((x >> 7 | x << 25) ^ (x >> 18 | x << 14) ^ (x >> 3)) & M32
def _s1(x): return ((x >> 17 | x << 15) ^ (x >> 19 | x << 13) ^ (x >> 10)) & M32
def _S0(x): return ((x >> 2 | x << 30) ^ (x >> 13 | x << 19) ^ (x >> 22 | x << 10)) & M32
def _S1(x): return ((x >> 6 | x << 26) ^ (x >> 11 | x << 21) ^ (x >> 25 | x << 7)) & M32
def _ch(x, y, z): return z ^ (x & (y ^ z))
def _maj(x, y, z): return (x & y) | (z & (x | y))
def compress40(cv, w16):
 w = list(w16); m = M32; kk = K40
 for t in range(16, 40):
  x = w[t - 2]; y = w[t - 15]
  s1v = ((x >> 17) | (x << 15)) ^ ((x >> 19) | (x << 13)) ^ (x >> 10)
  s0v = ((y >> 7) | (y << 25)) ^ ((y >> 18) | (y << 14)) ^ (y >> 3)
  w.append((s1v + w[t - 7] + s0v + w[t - 16]) & m)
 a, b, c, d, e, f, g, h = cv
 for t in range(40):
  S1v = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
  S0v = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
  t1 = (h + S1v + (g ^ (e & (f ^ g))) + kk[t] + w[t]) & m
  t2 = (S0v + ((a & b) | (c & (a | b)))) & m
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
CAPS = (
 ("xor", 256, 256), ("and", 256, 256), ("or", 256, 256), ("not", 256, 0),
 ("add", 256, 1274), ("subtract", 256, 1274), ("equal", 256, 511), ("not_equal", 256, 511),
 ("ctz", 256, 1526), ("select", 256, 768),
 ("xor", 64, 64), ("and", 64, 64), ("or", 64, 64), ("add", 64, 314), ("subtract", 64, 314),
 ("equal", 64, 127), ("not_equal", 64, 127), ("unsigned_compare", 64, 253), ("select", 64, 192),
 ("xor", 32, 32), ("and", 32, 32), ("or", 32, 32), ("not", 32, 0), ("add", 32, 154),
 ("subtract", 32, 154), ("equal", 32, 63), ("not_equal", 32, 63), ("unsigned_compare", 32, 125),
 ("select", 32, 96), ("variable_logical_shift", 256, 6137), ("ctz", 32, 137),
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
 def ctz32(self, a): self._k(a, M32); self.c[30] += 1; return 32 if a == 0 else (a & -a).bit_length() - 1
 def ror32(self, a, n): self._k(a, M32); self.z_wire += 1; return ((a >> n) | (a << (32 - n))) & M32
 def shr32(self, a, n): self._k(a, M32); self.z_wire += 1; return a >> n
 def br(self, c): self._k(c, 1); self.c[23] += 1; self.c[28] += 1; return c
 def addr(self, idx, bound):
  if self.check: assert 0 <= idx < bound <= M32
  self.c[23] += 1; self.c[27] += 1; self.c[18] += 1; return idx
def tz32(v):
 v &= M32
 return 32 if v == 0 else ((v & -v).bit_length() - 1)
def a2cc(v):
 v &= M32
 if v == 0: return 0
 tz = tz32(v)
 return 0 if tz == 31 else (2 * (30 - tz) + 1)
def brc(val, max_r):
 return min((a2cc((val - r) & M32), r, (val - r) & M32) for r in range(max_r + 1))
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
_VP = variant384_params(VAR384); _FL = (_VP["fe5"] ^ _VP["fa5"]) << 31; _R9 = _VP["r9"]
def cpplan(b0_idx=B0_IDX, var384=VAR384):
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
  tot_c += brc(ks, max_rs)[0] + min(
   a2cc((cw_msg[t] - rw) & M32) + min(brc(K40[t], 4)[0], brc((K40[t] + cw_msg[t] - rw) & M32, 4)[0])
   for rw in (0, 1)
  )
 best1623 = min(
  (a2cc((cw_msg[16] - r16) & M32) + min(brc(K40[16], 4)[0], brc((K40[16] + cw_msg[16] - r16) & M32, 4)[0])
  + a2cc(((cw_msg[23] if m23 == 0 else (cw_msg[23] + cw_msg[16] - r16)) - r23) & M32)
  + min(brc(K40[23], 4)[0], brc((K40[23] + ((cw_msg[23] if m23 == 0 else (cw_msg[23] + cw_msg[16] - r16)) - r23)) & M32, 4)[0]),
  r16, (cw_msg[16] - r16) & M32, m23, r23, (((cw_msg[23] if m23 == 0 else (cw_msg[23] + cw_msg[16] - r16)) - r23) & M32))
  for r16 in (0, 1) for m23 in (0, 1) for r23 in (0, 1, 2)
 )
 c1623, r16_o, rem16_o, m23_o, r23_o, rem23_o = best1623; tot_c += c1623
 _, cin35, delta35, rem35 = min(
  (a2cc((K40[35] - ct - dl) & M32), ct, dl, (K40[35] - ct - dl) & M32)
  for ct in range(4) for dl in range(2)
 )
 return {
  "b0_idx": b0_idx, "var384": var384, "b0_w": b0_w, "b0_bytes": b0_bytes,
  "cv1": cv1, "vp": vp, "w_pre": w_pre, "cw_msg": cw_msg, "k_eff": k_eff,
  "off_shift": off_shift, "r16": r16_o, "rem16": rem16_o, "m23": m23_o,
  "r23": r23_o, "rem23": rem23_o, "cin35": cin35, "delta35": delta35, "rem35": rem35,
  "st8_a": tuple(A[11:7:-1]), "st8_e": tuple(E[11:7:-1]), "coupled_cost": tot_c,
 }
def _score_o1_variant(cv1, vi, m):
 S0 = lambda x: m.xor32(m.xor32(m.ror32(x, 2), m.ror32(x, 13)), m.ror32(x, 22))
 S1 = lambda x: m.xor32(m.xor32(m.ror32(x, 6), m.ror32(x, 11)), m.ror32(x, 25))
 s0 = lambda x: m.xor32(m.xor32(m.ror32(x, 7), m.ror32(x, 18)), m.shr32(x, 3))
 ch = lambda x, y, z: m.xor32(m.and32(x, y), m.and32(m.not32(x), z))
 mj = lambda x, y, z: m.xor32(m.xor32(m.and32(x, y), m.and32(x, z)), m.and32(y, z))
 mn = lambda x, y: m.sel32(m.ult32(x, y), x, y)
 ac = lambda v: m.sel32(m.or32(m.eq32(v, 0), m.eq32(v, 0x80000000)), 0, m.sub32(61, m.ctz32(v) << 1))
 def br(v, mr):
  b = ac(v)
  for r in range(1, mr + 1): b = mn(ac(m.sub32(v, r)), b)
  return b
 fa6 = m.and32(vi, 1); v = m.shr32(vi, 1); fa5 = m.and32(v, 1); v = m.shr32(v, 1)
 fe5 = m.and32(v, 1); v = m.shr32(v, 1); fr9 = m.and32(v, 1); v = m.shr32(v, 1)
 r9 = m.and32(v, 1); v = m.shr32(v, 1); fC = m.and32(v, 1); q = m.shr32(v, 1)
 md = m.ult32(2, q); rc = m.sel32(md, m.sub32(q, 3), q)
 C = m.xor32(m.add32(m.sel32(md, (-K40[11]) & M32, (-K40[10]) & M32), rc), fC << 31)
 e6 = m.sub32(0, m.sub32(m.sub32(m.add32(C, K40[9]), r9), fr9 << 31))
 e5 = m.sub32(0, m.sub32(m.add32(m.add32(S1(C), ch(C, C, e6)), K40[8]), fe5 << 31))
 a5 = fa5 << 31; a6 = fa6 << 31; a4 = m.add32(C, mj(0, a6, a5))
 a3 = m.add32(m.add32(C, S0(a6)), mj(a6, a5, a4))
 a2 = m.add32(m.add32(m.sub32(e6, a6), S0(a5)), mj(a5, a4, a3))
 a1 = m.add32(m.add32(m.sub32(e5, a5), S0(a4)), mj(a4, a3, a2))
 at = (a1, a2, a3, a4, a5, a6, 0, 0); a, b, c, d, e, f, g, h = cv1; wp = [0] * 8
 for r in range(8):
  t1 = m.sub32(at[r], m.add32(S0(a), mj(a, b, c)))
  wp[r] = m.sub32(m.sub32(m.sub32(m.sub32(t1, h), S1(e)), ch(e, f, g)), K40[r])
  h, g, f, e, d, c, b, a = g, f, e, m.add32(d, t1), c, b, a, at[r]
 cw = [m.add32(s0(wp[i + 1]), wp[i]) for i in range(7)] + [wp[7]]; tot = 0
 for k in range(10, 16):
  t = k + 7; mr = 2 if k < 12 else 4
  ks = m.sel32(md, m.add32(C, K40[10]), 0) if k == 10 else (m.sel32(md, 0, m.add32(C, K40[11])) if k == 11 else K40[k])
  tot = m.add32(tot, br(ks, mr)); ct = cw[t - 16]; bt = 99999
  for rw in (0, 1): bt = mn(m.add32(ac(m.sub32(ct, rw)), mn(br(K40[t], 4), br(m.sub32(m.add32(K40[t], ct), rw), 4))), bt)
  tot = m.add32(tot, bt)
 b16 = 99999
 for r16 in (0, 1):
  rm16 = m.sub32(cw[0], r16); c16 = m.add32(ac(rm16), mn(br(K40[16], 4), br(m.add32(K40[16], rm16), 4)))
  for m23 in (0, 1):
   b23 = cw[7] if m23 == 0 else m.add32(cw[7], rm16)
   for r23 in (0, 1, 2):
    rm23 = m.sub32(b23, r23)
    b16 = mn(m.add32(c16, m.add32(ac(rm23), mn(br(K40[23], 4), br(m.add32(K40[23], rm23), 4)))), b16)
 return m.add32(tot, b16)
def mine_b0_prefix(idx_start, idx_count, m=None):
 if m is None: m = Mach()
 bc = 99999; bi = 0; bv = 0; idx = idx_start; end = idx_start + idx_count
 while m.br(m.ult32(idx, end)):
  cv1 = compress40(IV, (0,) * 14 + (0, idx)); vi = 0
  while m.br(m.ult32(vi, 384)):
   c = _score_o1_variant(cv1, vi, m); lt = m.ult32(c, bc)
   bc = m.sel32(lt, c, bc); bi = m.sel32(lt, idx, bi); bv = m.sel32(lt, vi, bv)
   vi = m.add32(vi, 1)
  idx = m.add32(idx, 1)
 return (bc, bi, bv)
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
  self.ops = []; self.cap_s0 = None
 def cbit(self, b): return (-1, 1 if b else 0)
 def inv(self, w): return (w[0], w[1] ^ 1)
 def _emit(self, op, n1, n2):
  if op in (OP_XOR, OP_AND, OP_OR) and n1 > n2: n1, n2 = n2, n1
  nid = NIN + len(self.ops); self.ops.append((op, n1, n2)); return nid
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
 def a3c(self, x, y, z, u, U, need_u=True):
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
  for i in range(1, 30): out[i], u, U = self.a3c(A[i], B[i], C[i], u, U, True)
  out[30], _, U31 = self.a3c(A[30], B[30], C[30], u, U, False)
  out[31] = self.X(self.X(A[31], B[31]), self.X(C[31], U31)); return out
 def cnt5_pair(self, w0, w1, w2, w3, w4):
  w5 = self.X(w0, w1); w6 = self.X(w0, w2); w7 = self.X(w2, w5); w8 = self.O(w5, w6)
  w9 = self.X(w3, w7); w10 = self.X(w4, w7); w11 = self.A(w9, w10)
  return self.X(w3, w10), self.X(w7, w11), self.X(w8, w11)
 def cnt5_w5_pair(self, w0, w1, w2, w3, w4):
  w5 = self.X(w2, w3); w6 = self.X(w2, w4); w7 = self.X(w4, w5); w8 = self.O(w5, w6)
  w9 = self.X(w1, w7); w10 = self.X(w0, w7); w12 = self.A(self.inv(w1), w10)
  return w9, self.X(w7, w8), self.X(w8, w12)
 def add4_interleaved(self, s1_src, B, s0_src, D, s1_pre=None, s0_pre=None, dx=None):
  out = [None] * 32
  a0 = s1_pre[0] if s1_pre is not None else self.s1_bit(s1_src, 0)
  c0 = s0_pre[0] if s0_pre is not None else self.s0_bit(s0_src, 0)
  p = self.X(a0, B[0]); q = self.X(c0, D[0]); out[0] = self.X(p, q)
  k1 = self.A(a0, B[0]); k2 = self.A(c0, D[0]); k3 = self.A(p, q)
  u, U = k1, self.O(self.X(k1, k2), k3); c2 = self.cbit(0)
  for i in range(1, 30):
   ai = s1_pre[i] if s1_pre is not None else self.s1_bit(s1_src, i)
   ci = s0_pre[i] if (s0_pre is not None and i < len(s0_pre)) else self.s0_bit(s0_src, i)
   s3, u, U = self.a3c(ai, B[i], ci, u, U, True)
   if dx is None: out[i], c2 = self.fa(s3, D[i], c2)
   elif i == 1: out[1] = self.X(s3, D[1]); c2 = self.X(self.A(s3, D[1]), D[2])
   else: out[i], c2 = self.pcol(s3, D[i], dx[i], c2)
  a30 = s1_pre[30] if s1_pre is not None else self.s1_bit(s1_src, 30)
  c30 = s0_pre[30] if (s0_pre is not None and 30 < len(s0_pre)) else self.s0_bit(s0_src, 30)
  s30, _, U31 = self.a3c(a30, B[30], c30, u, U, False)
  out[30], c31 = self.fa(s30, D[30], c2) if dx is None else self.pcol(s30, D[30], dx[30], c2)
  a31 = s1_pre[31] if s1_pre is not None else self.s1_bit(s1_src, 31)
  c31s = s0_pre[31] if (s0_pre is not None and 31 < len(s0_pre)) else self.s0_bit(s0_src, 31)
  out[31] = self.X(self.X(self.X(a31, B[31]), self.X(c31s, U31)), c31 if dx is not None else self.X(D[31], c31)); return out
 def t1hg_add3_fused(self, h, u, S1w, Ww, cin_tot=0):
  cin0 = cin_tot & 1; cin1 = cin_tot >> 1; out = [None] * 32
  s0_u = u[0] if cin0 == 0 else self.inv(u[0])
  c1 = self.A(h[0], self.inv(u[0])) if cin0 == 0 else self.O(h[0], u[0])
  out[0], d1 = self.fa(s0_u, S1w[0], Ww[0]); u_p = c1; U_p = self.X(c1, d1)
  t1_u = u[1] if cin1 == 0 else self.inv(u[1])
  c_u = self.A(h[1], self.inv(u[1])) if cin1 == 0 else self.O(h[1], u[1])
  out[1], u_p, U_p = self.a3c(t1_u, S1w[1], Ww[1], u_p, U_p, True)
  for i in range(2, 30):
   t_cur = self.X(u[i], c_u); c_u = self.X(h[i], self.A(u[i], self.X(h[i], c_u)))
   out[i], u_p, U_p = self.a3c(t_cur, S1w[i], Ww[i], u_p, U_p, True)
  t30 = self.X(u[30], c_u); c31 = self.X(h[30], self.A(u[30], self.X(h[30], c_u)))
  out[30], _, U31 = self.a3c(t30, S1w[30], Ww[30], u_p, U_p, False)
  out[31] = self.X(self.X(self.X(u[31], c31), S1w[31]), self.X(Ww[31], U31)); return out
 def add5_fused(self, A, B, C, D, E):
  out = [None] * 32
  out[0], u1, U1 = self.cnt5_pair(A[0], B[0], C[0], D[0], E[0])
  t1, u1, U1 = self.a3c(A[1], B[1], C[1], u1, U1, True)
  out[1], c2 = self.fa(t1, D[1], E[1]); u2, U2 = self.cbit(0), c2
  for i in range(2, 30):
   ti, u1, U1 = self.a3c(A[i], B[i], C[i], u1, U1, True)
   out[i], u2, U2 = self.a3c(ti, D[i], E[i], u2, U2, True)
  t30, _, U1_31 = self.a3c(A[30], B[30], C[30], u1, U1, False)
  out[30], _, U2_31 = self.a3c(t30, D[30], E[30], u2, U2, False)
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
    out[i], u2, U2 = self.a3c(ti, D[i], E[i], u2, U2, True)
   t30, _, U1_31 = self.add3_col_w5(Xw[30], W5[30], Zw[30], u1, U1, False)
   out[30], _, U2_31 = self.a3c(t30, D[30], E[30], u2, U2, False)
   out[31] = self.X(self.X(self.X(W5[31], self.X(Zw[31], U1_31)), D[31]), self.X(E[31], U2_31)); return out
  ca = min(2, cin); return self.add3(self.first3_w5(Xw, W5, Zw, ca), D, E, cin=cin - ca)
 def first3_w5(self, Xw, W5, Zw, ca):
  out = [None] * 32
  if ca != 1:
   out[0] = self.X(W5[0], Zw[0]); c1 = self.X(Xw[0], self.A(W5[0], self.X(Xw[0], Zw[0])))
   u, U = (self.cbit(0), c1) if ca == 0 else (self.cbit(1), self.inv(c1))
  else: out[0] = self.inv(self.X(W5[0], Zw[0])); u = Xw[0]; U = self.O(W5[0], self.X(Xw[0], Zw[0]))
  for i in range(1, 30): out[i], u, U = self.add3_col_w5(Xw[i], W5[i], Zw[i], u, U, True)
  out[30], _, U31 = self.add3_col_w5(Xw[30], W5[30], Zw[30], u, U, False)
  out[31] = self.X(W5[31], self.X(Zw[31], U31)); return out
 def add6_interleaved_x38(self, s1_src, W31, s0_pre, W22, e34, ch38):
  out = [None] * 32
  s5_0, u1, U1 = self.cnt5_pair(self.s1_bit(s1_src, 0), W31[0], s0_pre[0], W22[0], e34[0])
  out[0], c6 = self.fa(s5_0, ch38[0], self.cbit(0))
  t1, u1, U1 = self.a3c(self.s1_bit(s1_src, 1), W31[1], s0_pre[1], u1, U1, True)
  s5_1, c2 = self.fa(t1, W22[1], e34[1]); u2, U2 = self.cbit(0), c2; out[1], c6 = self.fa(s5_1, ch38[1], c6)
  for i in range(2, 30):
   ti, u1, U1 = self.a3c(self.s1_bit(s1_src, i), W31[i], s0_pre[i], u1, U1, True)
   s5_i, u2, U2 = self.a3c(ti, W22[i], e34[i], u2, U2, True); out[i], c6 = self.fa(s5_i, ch38[i], c6)
  t30, _, U1_31 = self.a3c(self.s1_bit(s1_src, 30), W31[30], s0_pre[30], u1, U1, False)
  s5_30, _, U2_31 = self.a3c(t30, W22[30], e34[30], u2, U2, False); out[30], c6 = self.fa(s5_30, ch38[30], c6)
  s5_31 = self.X(self.X(self.X(self.X(self.s1_bit(s1_src, 31), W31[31]), self.X(s0_pre[31], U1_31)), W22[31]), self.X(e34[31], U2_31))
  out[31] = self.X(self.X(s5_31, ch38[31]), c6); return out
 def dpv(self, x): return [None, None] + [self.X(x[i], x[i + 1]) for i in range(2, 31)]
 def pcol(self, s, x, d, q): return self.X(s, q), self.X(d, self.A(self.X(s, x), q))
 def add2_piv(self, a, x, dx, cin=0):
  out = [None] * 32; c = self.cbit(cin)
  for i in range(2): out[i], c = self.fa(a[i], x[i], c)
  q = self.X(c, x[2])
  for i in range(2, 31): out[i], q = self.pcol(a[i], x[i], dx[i], q)
  out[31] = self.X(a[31], q); return out
 def round_interleaved(self, a, b, c_st, d, e, f, g_st, h, p_prev, D_prev, w_use, cin_tot, delta, rem, is_r34=False, pc31_in=None, emit_pn31=False):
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
    t1r, d1 = self.fa(s0_u, s1_i, w_i); u_p = c1; U_p = self.X(c1, d1)
   elif i == 1:
    t_cur = u_i if cin1 == 0 else self.inv(u_i)
    c_u = self.A(h[1], self.inv(u_i)) if cin1 == 0 else self.O(h[1], u_i)
    t1r, u_p, U_p = self.a3c(t_cur, s1_i, w_i, u_p, U_p, True)
   elif i < 30:
    t_cur = self.X(u_i, c_u); c_u = self.X(h[i], self.A(u_i, self.X(h[i], c_u)))
    t1r, u_p, U_p = self.a3c(t_cur, s1_i, w_i, u_p, U_p, True)
   elif i == 30:
    t_cur = self.X(u_i, c_u); c_u = self.X(h[30], self.A(u_i, self.X(h[30], c_u)))
    t1r, _, U_p = self.a3c(t_cur, s1_i, w_i, u_p, U_p, False)
   else: t1r = self.X(self.X(self.X(u_i, c_u), s1_i), self.X(w_i, U_p))
   if i < tz: t1_i = t1r
   elif i == tz: t1_i = self.inv(t1r); c_k = t1r
   elif i < 31:
    if (rem >> i) & 1: t1_i = self.inv(self.X(t1r, c_k)); c_k = self.O(t1r, c_k)
    else: t1_i = self.X(t1r, c_k); c_k = self.A(t1r, c_k)
   else:
    t1_i = self.X(t1r, c_k)
    if (rem >> 31) & 1: t1_i = self.inv(t1_i)
   if i < 31: e_new[i], c_e = self.fa(d[i], t1_i, c_e)
   else: e_new[31] = self.X(self.X(d[31], t1_i), c_e)
   pc_i = pc31_in if (i == 31 and pc31_in is not None) else self.X(a[i], b[i]); p_cur[i] = pc_i
   if not is_r34:
    if not (i == 31 and emit_pn31): mj_i = self.X(b[i], self.A(pc_i, p_prev[i]))
    s0_i = self.S0_bit(a, i)
    if self.cap_s0 is not None: self.cap_s0[i] = s0_i
    if i == 0:
     if delta == 0: a_new[0], c1a = self.fa(t1_i, s0_i, mj_i); u_a, U_a = self.cbit(0), c1a
     else: u0a = self.X(t1_i, mj_i); a_new[0] = self.inv(self.X(u0a, s0_i)); u_a = mj_i; U_a = self.O(u0a, self.X(s0_i, mj_i))
    elif i < 30: a_new[i], u_a, U_a = self.a3c(t1_i, s0_i, mj_i, u_a, U_a, True)
    elif i == 30: a_new[30], _, U_a = self.a3c(t1_i, s0_i, mj_i, u_a, U_a, False)
    elif emit_pn31:
     pn31 = self.X(self.X(self.X(t1_i, s0_i), U_a), self.A(pc_i, self.inv(p_prev[31])))
     a_new[31] = self.X(pn31, a[31]); self.pn31 = pn31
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
 R0in = [(P0_SLOT + b, 0) for b in range(NR0)]; R1in = [(P1_SLOT + b, 0) for b in range(NR1)]
 W = [None] * 40; W_split = {}; s0s1_wires = {}; DPV = {}
 PV = {24: 17, 25: 18, 26: 19, 27: 20, 28: 21, 29: 13, 30: 14, 31: 15, 33: 17, 34: 18, 35: 19, 36: 20, 37: 21}
 def dp(j, xw):
  if j not in DPV: DPV[j] = g.dpv(xw)
  return DPV[j]
 w8 = Y[0]; W[8] = w8
 p11_w8 = [g.X(w8[j], w8[(j + 11) & 31]) for j in range(32)]
 S0_w8 = [g.X(p11_w8[(i + 2) & 31], w8[(i + 22) & 31]) for i in range(32)]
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
    (a2cc((cw - r) & M32) + min(brc(K40[k], 4)[0], brc((K40[k] + cw - r) & M32, 4)[0]), ws0, r, (cw - r) & M32)
    for ws0, cw in opts for r in (0, 1)
   )
   s1_w = get_s1_split(k - 2)
   a1 = s1_w if s1_w is not None else g.s1w(get_W(k - 2))
   raw = g.add2_piv(a1, ws, dp(src_k, ws), rw) if k > 19 else g.add2(a1, ws, cin=rw)
   W_split[k] = (raw, rem); W[k] = g.add2c(raw, rem)
  elif k == 23:
   w16u = get_W(16) if plan["m23"] == 0 else W_split[16][0]
   raw = g.add3(get_s1_split(21), w16u, get_s0_w8(), cin=plan["r23"])
   W_split[23] = (raw, plan["rem23"]); W[23] = g.add2c(raw, plan["rem23"])
  else:
   s0r = list(R0in) if k - 15 == 8 + JS_A32 else get_s0_split(k - 15)
   j = PV.get(k); bw, dw = get_W(k - 7), get_W(k - 16)
   if j == k - 7: bw, dw = dw, bw
   W[k] = g.add4_interleaved(get_W(k - 2), bw, get_W(k - 15), dw, s1_pre=get_s1_split(k - 2), s0_pre=s0r, dx=dp(j, dw) if j else None)
  return W[k]
 a8 = list(w8); e8 = list(w8); S0_a8 = list(S0_w8)
 if fe5:
  a8[31] = g.inv(a8[31])
  for bi in (29, 18, 9): S0_a8[bi] = g.inv(S0_a8[bi])
 if fe5 ^ fa5:
  e8[31] = g.inv(e8[31])
 assert r9 in (0, 1); t1_9 = list(R1in)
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
  _, wu, r10, rem10 = min((a2cc((kv - r) & M32), w0, r, (kv - r) & M32) for w0, kv in c10 for r in range(3))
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
  _, wu, r11, rem11 = min((a2cc((kv - r) & M32), w0, r, (kv - r) & M32) for w0, kv in c11 for r in range(3))
  t1_11 = g.add2c(g.add3(g.S1w(e10), ch11, wu, cin=r11), rem11)
 e11 = t1_11; a11 = g.add3(t1_11, g.S0w(a10), maj11)
 a, b, c_st, d, e, f, g_st, h = a11, a10, a9, a8, e11, e10, e9, e8
 pc31 = None; cap = None
 for t in range(12, 35):
  g.cap_s0 = [None] * 32 if t == 33 else None
  wt = get_W(t); cands = [(wt, K40[t])]
  if t < 16 and off_shift[t]: cands.append((Y[t - 8], (K40[t] - off_shift[t]) & M32))
  if t in W_split: cands.append((W_split[t][0], (W_split[t][1] + K40[t]) & M32))
  _, w_use, ct, dl, rem = min(((a2cc((kv - ct0 - dl0) & M32), wc, ct0, dl0, (kv - ct0 - dl0) & M32) for wc, kv in cands for ct0 in range(4) for dl0 in range(2)), key=lambda x: x[0])
  e_new, a_new, p_cur, D_cur = g.round_interleaved(a, b, c_st, d, e, f, g_st, h, p_prev, D_prev, w_use, ct, dl, rem, is_r34=(t == 34), pc31_in=pc31, emit_pn31=(t < 34))
  pc31 = g.pn31 if t < 34 else None
  if t == 33: cap = [g.cap_s0[(5 * i + 13) & 31] for i in range(NR0)]; g.cap_s0 = None
  p_prev, D_prev = p_cur, D_cur; h, g_st, f, e, d, c_st, b, a = g_st, f, e, e_new, c_st, b, a, a_new
 Q34, a33, a32, a31, e34, e33, e32, e31 = a, b, c_st, d, e, f, g_st, h
 w35 = get_W(35)
 D_cur = [g.X(e33[i], e32[i]) for i in range(32)]; u35 = [g.X(D_prev[i], g.A(e34[i], D_cur[i])) for i in range(32)]; D_prev = D_cur
 t1_35 = g.add2c(g.t1hg_add3_fused(e31, u35, g.S1w(e34), w35, cin_tot=plan["cin35"]), plan["rem35"])
 e35 = g.add2(a31, t1_35, cin=plan["delta35"])
 w36 = get_W(36)
 _, r36, rem36 = min(((517 if r in (0, 2, 4) else 520) + a2cc((K40[36] - r) & M32), r, (K40[36] - r) & M32) for r in range(5))
 D_cur = [g.X(e34[i], e33[i]) for i in range(32)]; u36 = [g.X(D_prev[i], g.A(e35[i], D_cur[i])) for i in range(32)]; D_prev = D_cur
 e36 = g.add2c(g.add5_w5_fused(e32, u36, g.S1w(e35), a32, w36, cin=r36), rem36)
 w37 = get_W(37)
 _, r37, rem37 = min(((517 if r in (0, 2, 4) else 520) + a2cc((K40[37] - r) & M32), r, (K40[37] - r) & M32) for r in range(5))
 D_cur = [g.X(e35[i], e34[i]) for i in range(32)]; u37 = [g.X(D_prev[i], g.A(e36[i], D_cur[i])) for i in range(32)]
 S1e36 = g.S1w(e36); assert r37 == 3
 V9 = g.add2c(g.add2(g.first3_w5(e33, u37, a33, 2), w37, cin=1 - r9), rem37)
 e37 = g.add2(V9, S1e36, cin=r9)
 ch38 = [g.A(g.inv(e37[i]), e35[i]) for i in range(32)]
 X38 = g.add6_interleaved_x38(get_W(36), get_W(31), get_s0_split(23), get_W(22), e34, ch38)
 z39 = g.add5_fused(g.s1w(get_W(37)), get_W(32), get_s0_split(24), get_W(23), e35)
 e36o = list(e36)
 if fe5 ^ fa5: e36o[31] = g.inv(e36o[31])
 outs = (e36o, V9, [a32[(5 * i) & 31] for i in range(32)], X38, t1_35, Q34, a33, z39, cap, e37)
 out_nodes = [w[0] for wl in outs for w in wl]
 out_pols = tuple(w[1] for wl in outs for w in wl)
 ops = g.ops; op_counts = [0, 0, 0, 0]
 for op, _, _ in ops: op_counts[op] += 1
 N = NIN + len(ops); uses = [0] * N; out_slot = [-1] * N; last_use = [-1] * N
 for idx, (op, n1, n2) in enumerate(ops):
  uses[n1] += 1; uses[n2] += 1; last_use[n1] = idx; last_use[n2] = idx
 for slot, nid in enumerate(out_nodes): out_slot[nid] = slot; uses[nid] += 1
 assert len(ops) == 42445 and all(u > 0 for u in uses[NIN:])
 born_out = [out_nodes[r] - NIN for r in range(NIN)]
 cur_live = peak_live = NIN; rem0 = list(uses)
 for idx, (op, n1, n2) in enumerate(ops):
  rem0[n1] -= 1
  if rem0[n1] == 0: cur_live -= 1
  rem0[n2] -= 1
  if rem0[n2] == 0: cur_live -= 1
  cur_live += 1
  if cur_live > peak_live: peak_live = cur_live
 reg_of = [-1] * N
 for r in range(NIN): reg_of[r] = r
 rem_u = list(uses); free_hi = []; free_lo = set(); next_reg = NIN; stream = []
 for idx, (op, n1, n2) in enumerate(ops):
  nid = NIN + idx; r1 = reg_of[n1]; r2 = reg_of[n2]
  rem_u[n1] -= 1
  if rem_u[n1] == 0: (free_lo.add(r1) if r1 < NIN else free_hi.append(r1))
  rem_u[n2] -= 1
  if rem_u[n2] == 0: (free_lo.add(r2) if r2 < NIN else free_hi.append(r2))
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
 assert next_reg <= 2048
 packed = b"".join(struct.pack("<I", (op << 30) | ((d & 1023) << 20) | ((x & 1023) << 10) | (y & 1023)) for op, d, x, y in stream)
 packed += bytes(-len(packed) % 32)
 for j in (1, 2, 3): packed += int("".join(str(s[j] >> 10) for s in reversed(stream)), 2).to_bytes(32 * -(-len(stream) // 256), "little")
 return {
  "stream": tuple(stream), "out_pols": out_pols, "n_regs": next_reg, "peak_live": peak_live,
  "ph": len(stream), "n_xor": op_counts[0], "n_and": op_counts[1], "n_or": op_counts[2],
  "n_andn": op_counts[3], "n_out_not": sum(out_pols), "bc_bytes": len(packed),
  "bc_sha256": hashlib.sha256(packed).hexdigest(),
 }
def rk256(kernel, regs, m=None):
 stream = kernel["stream"]; out_pols = kernel["out_pols"]
 if m is None:
  for op, dst, r1, r2 in stream:
   if op == OP_XOR: regs[dst] = regs[r1] ^ regs[r2]
   elif op == OP_AND: regs[dst] = regs[r1] & regs[r2]
   elif op == OP_OR: regs[dst] = regs[r1] | regs[r2]
   else: regs[dst] = regs[r1] & (regs[r2] ^ M256)
  for s in range(NIN):
   if out_pols[s]: regs[s] ^= M256
 else:
  for op, dst, r1, r2 in stream:
   if op == OP_XOR: regs[dst] = m.xor256(regs[r1], regs[r2])
   elif op == OP_AND: regs[dst] = m.and256(regs[r1], regs[r2])
   elif op == OP_OR: regs[dst] = m.or256(regs[r1], regs[r2])
   else: regs[dst] = m.andn256(regs[r1], regs[r2])
  for s in range(NIN):
   if out_pols[s]: regs[s] = m.not256(regs[s])
def _perm5_py(x): return sum(((x >> (5 * i & 31)) & 1) << i for i in range(32))
def _unperm5_py(w): return sum(((w >> i) & 1) << (5 * i & 31) for i in range(32))
def _ret_words(y8): return _S0(_unperm5_py(y8[JS_A32])), (_S1(y8[0] ^ _FL) + y8[1] + _R9) & M32
def rec_eval_1lane(plan, Y8, m=None): return rec1ret(plan, Y8, m)[0]
def rec1ret(plan, Y8, m=None):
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
  return (e36 ^ _FL, (e37 - _S1(e36) - _R9) & M32, _perm5_py(a32), X38, (t1_35_full - delta35) & M32, Q34, a33, z39), _S0(a32), e37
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
 for t in range(16, 23):
  w[t] = m.add32(m.add32(ms1(w[t - 2]), w[t - 7]), cw_msg[t])
 w[23] = m.add32(m.add32(ms1(w[21]), w[16]), m.add32(ms0(w[8]), cw_msg[23]))
 for t in range(24, 40):
  w[t] = m.add32(m.add32(ms1(w[t - 2]), w[t - 7]), m.add32(ms0(w[t - 15]), w[t - 16]))
 a, b, c, d = plan["st8_a"]; e, f, g, h = plan["st8_e"]
 c8_const = (h + _S1(e) + _ch(e, f, g) + K40[8]) & M32
 t1_8 = w[8] if c8_const == 0 else m.add32(c8_const, w[8])
 t2_8 = (_S0(a) + _maj(a, b, c)) & M32
 e8 = t1_8 if d == 0 else m.add32(d, t1_8); a8 = t1_8 if t2_8 == 0 else m.add32(t1_8, t2_8)
 h, g, f, e, d, c, b, a = g, f, e, e8, c, b, a, a8
 for t in range(9, 34):
  t1 = m.add32(m.add32(h, mS1(e)), m.add32(mch(e, f, g), m.add32(K40[t], w[t])))
  sa = mS0(a)
  if t == 33: s0a = sa
  t2 = m.add32(sa, mmaj(a, b, c))
  h, g, f, e, d, c, b, a = g, f, e, m.add32(d, t1), c, b, a, m.add32(t1, t2)
 t1_34 = m.add32(m.add32(h, mS1(e)), m.add32(mch(e, f, g), m.add32(K40[34], w[34])))
 e34 = m.add32(d, t1_34); Q34 = m.add32(t1_34, m.and32(m.xor32(a, b), c))
 a33, a32, a31, e33, e32, e31 = a, b, c, e, f, g
 t1_35_full = m.add32(m.add32(e31, mS1(e34)), m.add32(mch(e34, e33, e32), m.add32(K40[35], w[35])))
 t1_35_raw = t1_35_full if delta35 == 0 else m.sub32(t1_35_full, delta35)
 e35 = m.add32(a31, t1_35_full)
 e36 = m.add32(m.add32(a32, e32), m.add32(m.add32(mS1(e35), mch(e35, e34, e33)), m.add32(K40[36], w[36])))
 s1e = mS1(e36)
 e37 = m.add32(m.add32(a33, e33), m.add32(m.add32(s1e, mch(e36, e35, e34)), m.add32(K40[37], w[37])))
 X38 = m.add32(m.add32(e34, m.and32(m.not32(e37), e35)), w[38])
 z39 = m.add32(e35, w[39])
 def mperm5(x):
  r = m.and32(x, 1)
  for i in range(1, 32): r = m.or32(r, m.and32(m.ror32(x, 4 * i & 31), 1 << i))
  return r
 R = m.sub32(e37, s1e)
 if _R9: R = m.sub32(R, _R9)
 return (m.xor32(e36, _FL) if _FL else e36, R, mperm5(a32), X38, t1_35_raw, Q34, a33, z39), s0a, e37
def enc_invert_digest(plan, walk_out):
 e36v, Rv, a32pv, X38v, t1_35_raw, Q34v, a33v, z39v = walk_out; a32v = _unperm5_py(a32pv); e36v ^= _FL; e37v = (Rv + _S1(e36v) + _R9) & M32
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
def b128(plan, Y8):
 w_pre = plan["w_pre"]; off_shift = plan["off_shift"]
 b1_w = list(w_pre) + [((Y8[j] - off_shift[8 + j]) & M32) for j in range(8)]
 return plan["b0_bytes"] + struct.pack(">16I", *b1_w)
def rec2p(step_fn, is_dp_fn, seed_a, seed_b, cr, kchk):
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
 xa_lo = eval_at(chk_a, diff)
 if xa_lo == chk_b[0]: return None, None, calls
 lo, hi = 0, (len_b - 1) // D
 while lo < hi:
  mid = (lo + hi + 1) // 2
  xa = eval_at(chk_a, diff + mid * D)
  if xa == chk_b[mid]: hi = mid - 1
  else: lo = mid; xa_lo = xa
 xa, xb = xa_lo, chk_b[lo]
 for _ in range(D + 2):
  na, nb = step_fn(xa), step_fn(xb); calls += 2
  if na == nb: return (xa, xb, calls) if xa != xb else (None, None, calls)
  xa, xb = na, nb
 return None, None, calls
_Z80_PLANES = (30, 31) + tuple(range(32, 96)) + tuple(range(108, 122))
_WIN12_PLANES = tuple(range(96, 108))
_TAG47_PLANES = tuple(range(128, 144)) + tuple(range(160, 191))
def _trail_seed_y8(plan, seed8, tid, m=None):
 if m is None: return rec1ret(plan, (seed8[0] ^ tid,) + seed8[1:])
 return rec1ret(plan, (m.xor32(seed8[0], tid),) + seed8[1:], m=m)
def _get_bits_256(regs, lmask, planes, m, is64=False):
 v = 0
 for idx, p in enumerate(planes):
  b = m.ne256(m.and256(regs[p], lmask), 0)
  v = m.or64(v, b << idx) if is64 else m.or32(v, b << idx)
 return v
def _set_lane_256(regs, lmask, seed, m):
 y8, s0a, s1e = seed
 nmask = m.not256(lmask)
 for j in range(8):
  wj = y8[j]
  for i in range(32):
   p = j * 32 + i; b = m.ne32(m.and32(m.shr32(wj, i), 1), 0)
   regs[p] = m.sel256(b, m.or256(regs[p], lmask), m.and256(regs[p], nmask))
 for p, w, sh in [(P0_SLOT + i, s0a, (5 * i + 13) & 31) for i in range(NR0)] + [(P1_SLOT + i, s1e, i) for i in range(NR1)]:
  b = m.ne32(m.and32(m.shr32(w, sh), 1), 0)
  regs[p] = m.sel256(b, m.or256(regs[p], lmask), m.and256(regs[p], nmask))
def run_attack_loop_counted(plan, kernel, regs, seed8, B_lim, H1_CAP, H2_CAP, H3_CAP, tmax, CMAX, Tp, c_age, s1, s2, m, init_lanes=False):
 n_slots = tmax + 256 + CMAX; nw = (n_slots + 4) // 5; table = [0] * nw; M48 = (1 << 48) - 1
 wi = 0
 while m.br(m.ult32(wi, nw)): table[m.addr(wi, nw)] = 0; wi = m.add32(wi, 1)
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
   rk256(kernel, regs, m=m)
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
 mem_code_kernel = kernel["bc_bytes"]
 mem_code_ctrl_rec = 4 * (kernel["n_out_not"] + 712) + 5124
 mem_regfile = (n_regs + 4) * 32 + 64
 mem_trail_state = 256 * (4 + 16)
 mem_scalars = 2048
 fixed_mem = mem_code_kernel + mem_code_ctrl_rec + mem_regfile + mem_trail_state + mem_scalars
 table_bytes = 805056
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
  mu_c = E * E / TWO256
  assert Decimal(60) * (Decimal(60) / mu_c).ln() - (Decimal(60) - mu_c) > Decimal(150)
  t_eff = Decimal(tmax - 60)
  r_t = t_eff / mu
  P_table = (-(t_eff * r_t.ln() - (t_eff - mu))).exp() + Decimal("1e-60")
  P_seed = Decimal(n_slots) * (E + Decimal(n_slots)) / TWO256
  m1_tr = int((Decimal("1.5") * Decimal(c_age) / Decimal(1 << s1)).to_integral_value(rounding="ROUND_CEILING"))
  m2_tr = int((Decimal("2") * Decimal(c_age) / Decimal(1 << (s1 + s2))).to_integral_value(rounding="ROUND_CEILING"))
  m3_tr = 256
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
  G_tbl = (tmax * n_slots) * (471 + 127 + 250 + 154 + 125 + 250) + n_slots * (rec_1lane_gates + 500_000)
  G_rec = rec_calls * rec_1lane_gates + (2 * cr + kchk) * (154 + 125 + 250 + 471 + 127)
  G_pre = B0_PREPROC_COMPRESSIONS * N_COMP40 + B0_PREPROC_COMPRESSIONS * 384 * 6000 + 250_000_000
  G_tot = G_kernel + G_s1 + G_loop + G_t2 + G_s2 + G_tbl + G_rec + G_pre
  sc = (Decimal(G_tot) / Decimal(D_REF)).ln() / Decimal(2).ln()
  return (sc, Tp, B_int, PF, info, rec_calls, D_chk, B_mid, G_tot, G_kernel, G_s1 + G_loop + G_t2 + G_s2 + G_tbl, G_rec, G_pre)
 best = score_pair(fast_pair[0], fast_pair[1])
 sc, Tp, B_int, PF, info, rec_calls, D_chk, B_mid, G_tot, G_kernel, G_ctrl, G_rec, G_pre = best
 sens = {eps: eval_lemma2(Tp, B_int, Decimal(eps))[0] for eps in ("0.0002", "0.0003", "0.05", "0.10", "0.25")}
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
def _s2y(seed_hex, tid):
 return struct.unpack(">8I", hashlib.sha256(bytes.fromhex(seed_hex) + struct.pack(">I", tid)).digest())
def _y2b(y8_list, n_regs):
 regs = [0] * n_regs
 for j in range(8):
  for i in range(32):
   v = 0
   for k, y8 in enumerate(y8_list):
    if (y8[j] >> i) & 1: v |= (1 << k)
   regs[j * 32 + i] = v
 for k, y8 in enumerate(y8_list):
  s0a, s1e = _ret_words(y8)
  for i in range(NR0):
   if (s0a >> ((5 * i + 13) & 31)) & 1: regs[P0_SLOT + i] |= (1 << k)
  for i in range(NR1):
   if (s1e >> i) & 1: regs[P1_SLOT + i] |= (1 << k)
 return regs
def _ret_ok(regs, k, kernel):
 e = _y2b([_b2y(regs, k)], kernel["n_regs"])
 return all((regs[p] >> k & 1) == e[p] for p in range(256, NIN))
def _b2y(regs, k):
 return tuple(sum((((regs[j * 32 + i] >> k) & 1) << i) for i in range(32)) for j in range(8))
def _digest_tail_step(plan, y8, mask_bits, salt=b""):
 dig = enc_invert_digest(plan, rec_eval_1lane(plan, y8))
 low = int.from_bytes(dig[-2:], "big") & ((1 << mask_bits) - 1)
 return struct.unpack(">8I", hashlib.sha256(salt + struct.pack(">H", low)).digest()), low
def find_truncated_collision_vw(plan, kernel, seed_hex, mask_bits=10, bsfirst=False):
 dp_mask = 0x1 if mask_bits <= 8 else 0x3
 is_dp = lambda y8: (y8[0] & dp_mask) == dp_mask
 salt = bytes.fromhex(seed_hex[:8])
 memo = {}; step_fn = lambda y8: memo.get(y8) or memo.setdefault(y8, _digest_tail_step(plan, y8, mask_bits, salt)[0])
 bs_checked = 0
 if bsfirst:
  y_init = [_s2y(seed_hex, tid) for tid in range(256)]
  regs = _y2b(y_init, kernel["n_regs"])
  rk256(kernel, regs)
  for k in range(8):
   bs_out = _b2y(regs, k)
   assert bs_out == rec_eval_1lane(plan, y_init[k])
   assert enc_invert_digest(plan, bs_out) == sha256_r40_digest(b128(plan, y_init[k]))
  bs_checked = 8
 table = []; cr = 24 if mask_bits <= 8 else 48; kchk = 16
 for tid in range(2048):
  x = _s2y(seed_hex, tid); dp_tag = 0
  for _ in range(cr):
   x = step_fn(x)
   if is_dp(x): dp_tag = (((x[0] << 16) ^ x[1]) & ((1 << 47) - 1)) << 1 | 1; break
  if dp_tag:
   for ptid, ptag in enumerate(table):
    if ptag == dp_tag:
     sa, sb = _s2y(seed_hex, ptid), _s2y(seed_hex, tid)
     pa, pb, rc = rec2p(step_fn, is_dp, sa, sb, cr, kchk)
     if pa is not None and pb is not None and pa != pb:
      ma, mb = b128(plan, pa), b128(plan, pb)
      da, db = sha256_r40_digest(ma), sha256_r40_digest(mb)
      if ma != mb and ((int.from_bytes(da, "big") ^ int.from_bytes(db, "big")) & ((1 << mask_bits) - 1)) == 0:
       return ma, mb, {"trails": tid + 1, "rec_calls": rc, "bs_checked": bs_checked}
  table.append(dp_tag)
 raise RuntimeError("No truncated collision found")
PINNED_TP = 1929
PINNED_B = 1324809433458539077896529163610941952
def run_selftest(verbose=True, fast_cert=False, plan=None, kernel=None):
 if plan is None: plan = cpplan()
 mo1 = Mach(check=True)
 assert mine_b0_prefix(B0_IDX, 1, mo1) == (plan["coupled_cost"], B0_IDX, VAR384) and sum(mo1.c) <= 384 * 4096
 if kernel is None: kernel = build_kernel(plan)
 y_tests = [_s2y("00" * 32, i) for i in range(256)]
 regs = _y2b(y_tests, kernel["n_regs"])
 m256 = Mach(check=True)
 rk256(kernel, regs, m=m256)
 assert m256.c[0] == kernel["n_xor"]
 assert m256.c[1] == kernel["n_and"] + kernel["n_andn"]
 assert m256.c[2] == kernel["n_or"]
 assert m256.c[3] == kernel["n_andn"] + kernel["n_out_not"]
 assert m256.total_gates() == kernel["ph"] * 256
 for k in range(256):
  got = _b2y(regs, k)
  assert enc_invert_digest(plan, got) == sha256_r40_digest(b128(plan, y_tests[k]))
  assert _ret_ok(regs, k, kernel)
 m32 = Mach(check=True)
 for k in range(4):
  m32.reset()
  assert rec_eval_1lane(plan, y_tests[k], m=m32) == _b2y(regs, k)
 rec_g = m32.total_gates(); rec_counts = tuple(m32.c)
 assert kernel["n_regs"] == kernel["peak_live"] == 1303 and rec_g == 55448 and kernel["bc_bytes"] == 185728 and kernel["bc_sha256"] == "7de949c5a7a092ec788968ed640ae514f16cea0fb0abc3bfe7c33c42af20fbc6"
 assert sum(rec_counts) <= 800 and rec_counts[18] == 0 and rec_counts[27] == 0 and rec_counts[28] == 0
 for _ in range(2): rk256(kernel, regs)
 for k in range(8):
  x = y_tests[k]
  for _ in range(3): x = rec_eval_1lane(plan, x)
  assert _b2y(regs, k) == x and _ret_ok(regs, k, kernel)
 regs_demo = [0] * kernel["n_regs"]
 md = Mach(check=True)
 st_demo, _ = run_attack_loop_counted(plan, kernel, regs_demo, y_tests[0], 1, 10, 10, 10, 100, 7, PINNED_TP, 10**9, 12, 18, md, init_lanes=True)
 assert st_demo == "DONE" and md.c[0] == kernel["n_xor"]
 ml = Mach(check=True); l5 = ml.shl256(1, 5); y_chk = (0x3FFFFFFF, 0, 0, 0x00000123, 0x1234ABCD, 0x55AA55AA, 7, 9)
 _set_lane_256(regs_demo, l5, (y_chk, 0, 0), ml)
 assert _get_bits_256(regs_demo, l5, _WIN12_PLANES, ml, False) == 0x123
 assert _get_bits_256(regs_demo, l5, _TAG47_PLANES, ml, True) == ((0x55AA55AA & 0x7FFFFFFF) << 16) | 0xABCD
 is_dp = lambda y8: (y8[0] & 0x1) == 0x1
 step_fn = lambda y8: _digest_tail_step(plan, y8, 8)[0]
 ok20 = 0
 for s_idx in range(20):
  sh = hashlib.sha256(b"chk-parity-" + struct.pack(">I", s_idx)).hexdigest()
  tbl = []; found = False
  for tid in range(512):
   x = _s2y(sh, tid); tag = 0
   for _ in range(48):
    x = step_fn(x)
    if is_dp(x): tag = (((x[0] << 16) ^ x[1]) & ((1 << 47) - 1)) << 1 | 1; break
   if tag:
    for ptid, ptag in enumerate(tbl):
     if ptag == tag:
      sa, sb = _s2y(sh, ptid), _s2y(sh, tid)
      pa1, pb1, _ = rec2p(step_fn, is_dp, sa, sb, 48, 16)
      pa2, pb2, _ = rec2p(step_fn, is_dp, sa, sb, 48, 3)
      if pa1 is not None:
       assert (pa1, pb1) in ((pa2, pb2), (pb2, pa2))
       assert step_fn(pa1) == step_fn(pb1) and pa1 != pb1
       ok20 += 1; found = True; break
   if found: break
   tbl.append(tag)
  assert found
 assert ok20 == 20
 cert = certify_plan(kernel, rec_g, rec_counts, fast_pair=(PINNED_TP, PINNED_B))

 cert["rec_counts"] = rec_counts
 assert cert["P_F"] >= Decimal("0.39006") and cert["sens"]["0.0002"] >= Decimal("0.390000001") and cert["total_mem"] <= (1 << 20)
 if verbose:
  print("SELFTEST OK", kernel["ph"], cert["total_mem"], cert["P_F"], cert["time_log2_exact"])
 return plan, kernel, rec_g, rec_counts, cert
def audit_fullwidth_walkb(kernel, n_batches=128):
 r = [0] * kernel["n_regs"]
 for p in range(256): r[p] = int.from_bytes(hashlib.sha256(b"fw:" + p.to_bytes(2, "big")).digest(), "big")
 r = _y2b([_b2y(r, k) for k in range(256)], kernel["n_regs"])
 ones = ham = h8 = h12 = 0
 for _ in range(n_batches):
  pr = r[:256]; rk256(kernel, r); cu = r[:256]
  for p in range(256): ones += cu[p].bit_count(); ham += (cu[p] ^ pr[p]).bit_count()
  m = cu[0]
  for p in range(1, 8): m &= cu[p]
  h8 += m.bit_count()
  for p in range(8, 12): m &= cu[p]
  h12 += m.bit_count()
 n = n_batches * 256
 assert abs(ones / (n * 256) - 0.5) < 0.005 and abs(ham / n - 128.0) < 2.0 and 80 <= h8 <= 180
 return {"fw_evals": n, "fw_bit1_ppm": round(ones * 10**6 / (n * 256)), "fw_aval_milli": round(ham * 1000 / n), "fw_h8": h8, "fw_h12": h12}
CERT = {}
def _obs0(plan, kernel):
 _, _, rec_g, _, cert = run_selftest(verbose=False, fast_cert=True, plan=plan, kernel=kernel); CERT.update(cert)
 return {"ph_gates": kernel["ph"], "n_regs": kernel["n_regs"], "rec_1lane_gates": rec_g, "time_log2_est": float(cert["time_log2_exact"]), "selftest_ok": 1}
def run_organizer_mode():
 req = json.loads(sys.stdin.read())
 exp_id = req["experiment_id"]; trials_req = req["trials"]
 plan = cpplan(); kernel = build_kernel(plan)
 out_trials = []
 if exp_id == "r40-walkb-n10":
  for row in trials_req:
   idx, seed = row["trial"], row["seed"]; obs = {}
   if idx == 0:
    obs = _obs0(plan, kernel)
    obs.update({"code_bytes": kernel["bc_bytes"], "total_mem_bytes": CERT["total_mem"], "tmax": CERT["tmax"], "p_f_cert": float(CERT["P_F"])})
    _h = bytes.fromhex(kernel["bc_sha256"])
    obs.update({"bc_sha_%d" % j: int.from_bytes(_h[4 * j:4 * j + 4], "big") for j in range(4)})
   ma, mb, st = find_truncated_collision_vw(plan, kernel, seed, mask_bits=10, bsfirst=(idx == 0))
   obs.update({"trails": st["trails"], "rec_calls": st["rec_calls"], "bs_checked": st["bs_checked"]})
   out_trials.append({"trial": idx, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": obs})
 elif exp_id == "r40-walkb-kernel-audit":
  for row in trials_req:
   idx, seed = row["trial"], row["seed"]; obs = {}
   if idx == 0:
    obs = _obs0(plan, kernel)
    obs.update({k: kernel[k] for k in ("n_xor", "n_or", "n_and", "n_andn", "n_out_not")})
    obs.update(audit_fullwidth_walkb(kernel, 128))
   else:
    y = _s2y(seed, idx)
    assert enc_invert_digest(plan, rec_eval_1lane(plan, y)) == sha256_r40_digest(b128(plan, y))
    obs = {"rec_ref_ok": 1}
   ma, mb, st = find_truncated_collision_vw(plan, kernel, seed, mask_bits=8, bsfirst=(idx == 0))
   obs["rec_calls"] = st["rec_calls"]
   out_trials.append({"trial": idx, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": obs})
 else:
  raise ValueError(f"Unknown experiment_id: {exp_id}")
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, sort_keys=True, separators=(",", ":")))
if __name__ == "__main__":
 if len(sys.argv) > 1:
  if sys.argv[1] == "--selftest": run_selftest(verbose=True)
  else: raise SystemExit(f"Unknown arg: {sys.argv[1]}")
 else:
  run_organizer_mode()
