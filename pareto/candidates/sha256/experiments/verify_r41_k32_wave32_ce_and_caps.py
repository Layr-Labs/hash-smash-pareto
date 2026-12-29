"""Paired-lanes-v1 live r41_p2_ce_z3_v3 Batcher CE + PEEL=3 + R41R3-1 + LFSR15 + CAS(11,31)
+ R41R7-1/2 OPB=4 rollover + analytic H11 Poisson/Chernoff tail verifier (stdlib, det)."""
import json, math, struct, sys
M = 0xFFFFFFFF
MC, B, K_SORT, K_STORE = 96, 64, 11, 31
KEY_SH = 32 - K_SORT
STORE_SH = 32 - K_STORE
STORE_MSK = (M << STORE_SH) & M
LO_MASK = ((1 << KEY_SH) - 1) & STORE_MSK
def _rng(sb, ti):
 buf = (sb + struct.pack(">Q", ti) + b"\xBA\x7C\x33\x41") * 4
 q = struct.unpack(">4Q", buf[:32])
 s = (q[0] ^ q[1] ^ q[2] ^ q[3] ^ (ti * 0x9E3779B97F4A7C15) ^ 0x4269BA7C00003341) & 0xFFFFFFFFFFFFFFFF
 return [s if s else 0x9E3779B97F4A7C15]
def sm64(st):
 st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
 z = st[0]
 z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
 z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
 return (z ^ (z >> 31)) & 0xFFFFFFFFFFFFFFFF
def lfsr15_period():
 s = 1
 p = 0
 while True:
  fb = (s ^ (s >> 1)) & 1
  s = (s >> 1) | (fb << 14)
  p += 1
  if s == 1 or p > 40000:
   return p
def cas_xor_k(a, b, sh):
 d = a ^ b
 sw = 1 if ((a >> sh) > (b >> sh)) else 0
 m = d & ((0 - sw) & M)
 return a ^ m, b ^ m
def cas_dag_k(a, b, k_cmp, k_store):
 lo_s = 32 - k_store
 lo_c = 32 - k_cmp
 sm = (M << lo_s) & M
 a, b = a & sm, b & sm
 d = a ^ b
 gt = ((a >> lo_c) & 1) & ((d >> lo_c) & 1)
 for i in range(lo_c + 1, 32):
  ai, di = (a >> i) & 1, (d >> i) & 1
  gt = gt ^ (di & (ai ^ gt))
 m = d & (((0 - gt) & M) & 0x7FFFFFFF)
 lo31 = (a & b) & 0x80000000
 hi31 = lo31 ^ (d & 0x80000000)
 km = 0x7FFFFFFF & sm
 return ((a ^ m) & km) | lo31, ((b ^ m) & km) | hi31
def oe_back_merge(buf, mc, b):
 P = 1 << math.ceil(math.log2(max(mc, b, 2)))
 voff, vtot = P - mc, P + b
 k = P
 while k > 0:
  lim, step = (P << 1) - k, k << 1
  s = 0 if k == P else k
  while s < lim:
   v_lo = voff if s < voff else s
   v_hi = min(s + k, max(0, vtot - k))
   for v in range(v_lo, v_hi):
    i, j = v - voff, v + k - voff
    buf[i], buf[j] = cas_xor_k(buf[i], buf[j], KEY_SH)
   s += step
  k >>= 1
def scan_peel3(buf, sh, lo_mask):
 n = len(buf)
 hits = []
 q = 0
 while q + 1 < n:
  k0 = buf[q]
  if k0 != M:
   top0, lo0 = k0 >> sh, k0 & lo_mask
   j = q + 1
   hit = 0
   while j < n and (buf[j] >> sh) == top0:
    kj = buf[j]
    if kj != M and (kj & lo_mask) == lo0:
     hit = 1
     break
    j += 1
   if hit:
    hits.append(k0)
  q += 1
 return hits
def scan_bounded(buf, sh, lo_mask, adj_m):
 n = len(buf)
 hits = []
 for q in range(n - 1):
  k0 = buf[q]
  if k0 == M:
   continue
  top0, lo0 = k0 >> sh, k0 & lo_mask
  sb = 1
  hit = 0
  for j in range(1, adj_m + 1):
   if q + j >= n:
    break
   kj = buf[q + j]
   if kj == M:
    continue
   sb &= int(top0 == (kj >> sh))
   hit |= sb & int(lo0 == (kj & lo_mask))
  if hit:
   hits.append(k0)
 return hits
def _pois_ge(lam, k0, terms=400):
 ls = [-lam + k * math.log(lam) - math.lgamma(k + 1) for k in range(k0, k0 + terms)]
 mx = max(ls)
 return math.exp(mx) * sum(math.exp(x - mx) for x in ls)
def _pois_chernoff(lam, k0):
 if k0 <= lam:
  return 1.0
 return math.exp(k0 - lam + k0 * math.log(lam / k0))
_LFSR15_OK = int(lfsr15_period() == 32767)
def rt(sb, ti):
 st = _rng(sb, ti)
 lfsr_ok = _LFSR15_OK
 dag_bad = 0
 for _ in range(32):
  a = sm64(st) & STORE_MSK
  b = sm64(st) & STORE_MSK
  if cas_xor_k(a, b, KEY_SH) != cas_dag_k(a, b, K_SORT, K_STORE):
   dag_bad += 1
 km = 0xFFFB14EE & STORE_MSK
 arr = [0x10000000 + i * 17 for i in range(64)] + [km] + [M] * 10 + [km]
 real_parity_ok = int(K_STORE == 32 or ((km & 1) == 0 and (M & 1) == 1))
 arr20 = [0x10000000 + i * 17 for i in range(64)] + [km] + [M] * 20 + [km]
 arr20_neg = [0x10000000 + i * 17 for i in range(64)] + [km] + [M] * 20
 w32_ok = int(
  real_parity_ok
  and (km in scan_peel3(arr, KEY_SH, LO_MASK))
  and (km not in scan_bounded(arr, KEY_SH, LO_MASK, 6))
  and (km in scan_peel3(arr20, KEY_SH, LO_MASK))
  and (km not in scan_peel3(arr20_neg, KEY_SH, LO_MASK))
 )
 cores_only = sorted((sm64(st) & 0x7FFFFFFF) & STORE_MSK for _ in range(16))
 dup_c = cores_only[ti & 15]
 cores_dup = sorted(cores_only + [dup_c])
 nc_core_draw_ok = int(dup_c in scan_peel3(sorted(cores_dup + [dup_c]), KEY_SH, LO_MASK))
 cores = sorted((sm64(st) & 0x7FFFFFFF) & STORE_MSK for _ in range(MC))
 draws = [(sm64(st) & 0x7FFFFFFF) & STORE_MSK for _ in range(B)]
 target = cores[ti % MC]
 draws[(ti * 19 + 7) % B] = target
 draws.sort(key=lambda x: x >> KEY_SH)
 mrg = cores + draws
 oe_back_merge(mrg, MC, B)
 sorted_ok = int(all((mrg[i - 1] >> KEY_SH) <= (mrg[i] >> KEY_SH) for i in range(1, len(mrg))))
 hit_ok = int(target in scan_peel3(mrg, KEY_SH, LO_MASK))
 opb = 4
 lim = M // opb
 c3_init = sm64(st) & 0x7FFFFFFF
 c0, c1, c2, c3 = lim, M, M, c3_init
 c0 = 0 if c0 >= lim else (c0 + 1)
 if c0 == 0:
  c1 = (c1 + 1) & M
  if c1 == 0:
   c2 = (c2 + 1) & M
   if c2 == 0:
    c3 = (c3 + 1) & M
 r7_ok = int((c0, c1, c2, c3) == (0, 0, 0, (c3_init + 1) & M))
 m_cap, m_eff, b_c, ks_c, kst_c = 1792, 1567, 2048, 11, 31
 act_c = m_cap + b_c
 lam_cd = (b_c * m_cap) / float(1 << kst_c)
 lam_dd = (b_c * (b_c - 1) / 2.0) / float(1 << kst_c)
 p_kh = _pois_ge(lam_cd + lam_dd, 5, 64)
 p_a40 = _pois_ge(lam_cd, 4, 64)
 p_mcap = _pois_ge(float(m_eff), m_cap + 1, 400)
 p_bkt16 = _pois_ge(act_c / float(1 << ks_c), 16, 80)
 ch_mcap = _pois_chernoff(float(m_eff), m_cap + 1)
 ch_kh = _pois_chernoff(lam_cd + lam_dd, 5)
 ch_a40 = _pois_chernoff(lam_cd, 4)
 ch_bkt = _pois_chernoff(act_c / float(1 << ks_c), 16)
 chernoff_ok = int(p_mcap <= ch_mcap and p_kh <= ch_kh and p_a40 <= ch_a40 and p_bkt16 <= ch_bkt)
 pert_m = m_eff + ((sm64(st) & 7) - 3)
 pert_p = _pois_ge(float(pert_m), m_cap + 1, 400)
 p_pert_ok = int(pert_p <= ch_mcap * 2.0)
 l_sum = 1.0e-6 + p_kh + p_a40 + p_mcap + p_bkt16
 conc_ok = all(
  (1.0 - math.exp(-x * (1.0 - Lv))) >= (1.0 - math.exp(-x)) - Lv - 1e-15
  for x in (0.4, 0.512, 1.0) for Lv in (1e-6, 5e-5, 0.05)
 )
 h11_ok = int(p_mcap < 1e-7 and p_kh < 1e-10 and p_a40 < 1e-10 and l_sum < 5e-5 and chernoff_ok and p_pert_ok and conc_ok)
 return {
  "target_lo16": target & 0xFFFF,
  "pert_p_mcap": round(pert_p, 12),
  "lfsr15_ok": lfsr_ok,
  "cas_dag_ok": int(dag_bad == 0),
  "r41r3_10pad_ok": w32_ok,
  "nc_core_draw_ok": nc_core_draw_ok,
  "oe_back_sorted_ok": sorted_ok,
  "oe_back_hit_ok": hit_ok,
  "r41r7_rollover_ok": r7_ok,
  "h11_p_mcap": round(p_mcap, 12),
  "h11_ch_mcap": round(ch_mcap, 10),
  "h11_l_sum": round(l_sum, 9),
  "h11_chernoff_ok": chernoff_ok,
  "h11_conc_ok": int(conc_ok),
  "h11_ok": h11_ok,
  "complete": int(lfsr_ok and int(dag_bad == 0) and w32_ok and nc_core_draw_ok and sorted_ok and hit_ok and r7_ok and h11_ok),
 }
def main():
 req = json.loads(sys.stdin.read())
 out = []
 for tr in req.get("trials", []):
  ti = int(tr.get("trial", tr.get("trial_index", 0)))
  sb = bytes.fromhex(str(tr["seed"]))
  out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": rt(sb, ti)})
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
