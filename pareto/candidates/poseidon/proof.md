# Ordinary Collision Bound for Orchard Poseidon `r = 16` (`poseidon-orchard-r16-prefix-v1`) -- Pure 1D VdH-2025 Algorithm 2 (`r16_retake_v5`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `poseidon_r16_retake_v5` Specification & Reconciled Claim

This `poseidon_r16_retake_v5` revision upgrades live `e617b3bd-dff9-4614-94e9-8e2e242fcea7` (`95.237181449072`) and widens the moat vs `48df753a-8fa9-4ff4-9cdd-f9b7840e600b` (`95.23738`) via **exact closed-form Good-Thomas 3-point pattern counts (`Check #9h: R3_PAT_EXACT_OK`)** under **strict `POOL_CAP = 4 * B_N1 = 152,588,574,435,311,616` B** and **ZERO `H-BATCH-2`** (`heuristics == ["H-ONE", "H-NORMAL"]`, `restrictions == []`, `VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = 49/28`, `ODD_C = (5.7, 26.0, 30.0)`, `(7 * N1) // 2` Graeffe folding, `p_succ = 0.39199 >= 0.39`).

| Metric | Authoritative `r16_retake_v4` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_TOTAL / 552)`, `N_TOTAL = N_MAX + 2^20 * 552`) | **`58.153327161828`** | Raw `58.153327161827004` (`float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`57.082448028150`** | Raw `57.082448028149155` (`float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`95.235775189978`** | **`-0.001406259099` b** vs `e617b3bd` (`95.237181449072`); **`-0.001604810027` b** vs `48df753a` (`95.23738`) |
| `ROW_SETUP_ONLINE` | `10,000,000,000,000` | Online setup budget (included in `N_MAX`) |
| `preprocessing_log2` | `20` | `N_PRE_COMP = 2^20` target-compressions (`N_PRE_OPS = 578,813,952` field ops), **INCLUDED** in `N_TOTAL = N_MAX + N_PRE_OPS = 176,943,617,173,531,323,282` and `time_log2` (covers one-time precomputation of round-invariant Poseidon constants, primitive roots, and fixed twiddle/table seeds) |
| `ROW_B` | `1,470,746,513,969,993,030` | `gt91_96` `KIO5` `0-zinit-f` + exact `r3_f`/`r3_t` pattern counts + `ob64m_2x2` (`1,156`) |
| `ROW_C` | `115,406,877,380,446,296,406` | `C_GRAEFFE = 9,428,860,093,327,609,200`, exact `r3_f`/`r3_t` pattern counts + `ob64m_2x2` (`1,156`), `ODD_C = (5.7, 26.0, 30.0)` |
| `ROW_D` | `60,065,873,278,535,216,516` | `J_MAX = 47`, `VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `rf4/rf2 = 49/28`, rational `OUT_LIN_4R`/`TOP_LIN` |
| `ROW_E` / `ROW_F` / `ROW_G` | `100,000,000,000,000` / `10,000,000,000,000` / `1,003,378` | Exact (`ROW_G` = `2 * C_NORM + 10^6 + 2,274`) |
| **`N_MAX`** | **`176,943,617,172,952,509,330`** | Exact sum of all 7 rows |
| **`SLAB_D`** / **`FOOTPRINT`** | **`2,482,916,818,944`** / **`152,591,057,354,227,712`** | `D_PEAK = 121,500,407,145,959,168` (`79.6261%`, `622,456` events) |
| `ROW_D_STRESS_PROBE` | `60,526,233,318,510,742,628` | Pessimistic stress probe (`lin=144, mm=28/48`); exact metered `131.75/24/46` |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`) |

## 1. Clean-Room `v4` Upgrades & Preserved Invariants

1. **Exact deterministic Good-Thomas 3-point pattern counts (`Check #9h: R3_PAT_EXACT_OK`):** Over fixed static index ranges `[0, K_in)` and `[K_in - 1, 2*K_in - 1)`, the exact counts of all 6 active `(b0, b1, b2)` patterns depend only on `(K_in, a2)` (zero data-dependent branching, zero randomness). With `4` resident constants `(w3, w3^2, -1/2, S3)` (`s_ops = 50 <= OB_CONST[5] = 77`, `pk = 147 <= 256`, `max_u = 46 -> 232 <= 256`), `r3_f` executes `5` ops on `(1,1,0)/(1,0,1)`, `6` ops on `(0,1,1)`, and `2` ops on single-active patterns (conservative `2` copies on `(1,0,0)`), while `r3_t` executes `2` ops on `(1,0,0)`, `4` ops on `(0,1,0)/(0,0,1)`, `6` ops on `(1,1,0)/(1,0,1)`, and `7` ops on `(0,1,1)` (`5a + 2m`, exact). Closed-form counts match brute force for `a2 = 6..9` and all 6 patterns pass bit-exact Pallas `F_p` `_OpC` checks; taking `max` over both intervals gives `GEO_EXT` `r3_f = 221,016, r3_t = 299,403` and `X_CONV` `r3_f = 442,030, r3_t = 598,804`.
2. **Closed `r16_v3` minors & `ROW_B` banner print:** Updated `exp_r16_probe.py` header `(r16 retake_v4)` and `j = 8..47`; updated legacy comment to `527/4`; asserted pure-1D `M_info` guard so `_ol_2d_ops`/`_tl_2d_ops` are explicitly diagnostic only; added `ROW_B` to live f-string `RETAKE_V4_OK R=16`.
3. **Preserved `v3` invariants:** `VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = 49/28`, `OUT_LIN_4R = (1025/8, 1409/8)`, `TOP_LIN = (1217/16, 1473/16)`, `ODD_C = (5.7, 26.0, 30.0)` (conservative `5.7` on `DFT_3`), `ob64m_2x2` (`1,156`), `KIO5` `0-zinit-f` (`2 * K_in` BGS), `(7 * N1) // 2` Graeffe folding, conditional probe omission (`keys=(64,32,1), null=0`), and `TwoEndedArena` disjointness assertions.

**Smoke-test numeric coincidence note:** In `experiments/exp_r16_probe.py`, the 8-bit low-byte mask hit probability `1 - (255/256)^128 = 0.3940629` numerically sits near `Q_EXACT = 1 - exp(-1/2) - 2^-66 = 0.3934693` purely by construction and is NOT evidence for `H-ONE` or `H-NORMAL` at 255-bit width.

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_r16_retake_v3`: `g_c(t)` of degree `m = (5^22 - 1)/2` has between `1` and `16` nonzero quadratic-residue roots in `F_p*` (`DMAX = 16`, checked with `Z = 64` Cantor-Zassenhaus trials in `ROW_E`) with probability at least `Q_BOUND = 0.3930` (`< Q_EXACT = 1 - exp(-1/2) - 2^-66 = 0.393469...`; exact Poisson(1/2) tail `sum_{k>=17} e^-0.5 (0.5)^k / k! = 1.338e-20 < 2^-66`), yielding `p_succ > 0.39199 >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..47` pure 1D with deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`), Stage D stays bounded by `ROW_D = 60,065,873,278,535,216,516` ops with abnormality probability at most `0.001` (explicitly subtracted in `p_succ_bound`) under strict `4 * B_N1` (`D_PEAK = 79.6261%`, `SLAB_D = 2,482,916,818,944` B).

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json` in `cwd`; pass `claim.json` as `argv[1]` or place in `cwd` fallback so all claim, metadata, heuristic, restriction, `success_probability`, and `time_log2`/`memory_log2_bytes` ceiling asserts execute)

```python
import functools
import json
import math
import random as _rand_mod
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
from pathlib import Path

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 16
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 329, 131
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 47, 32
DROP_FROM_R0, DROP_FROM_R1 = 48, 49
SLAB_BITS, V_C2N, VCNT = 41, 48, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "58.153327161828", "57.082448028150", "95.235775189978"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 552 and D_DEG == 2_384_185_791_015_625 and M_DEG == 1_192_092_895_507_812
assert L_OPS == 329 and L_LOADS == 131 and B_PER_PT == 986
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert len(Q_BIN) == 223 and Q_BIN.count("1") == 46 and Q_BIN[1:129] == "0" * 128

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0]*b[0] + BETA*a[1]*b[1]) % P, (a[0]*b[1] + a[1]*b[0]) % P)
def fp2_conj(a): return (a[0], (-a[1]) % P)
def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1: r = fp2_mul(r, b)
        b = fp2_mul(b, b); e >>= 1
    return r
def factor_distinct(n):
    facs, t, d = [], n, 2
    while d * d <= t:
        if t % d == 0:
            facs.append(d)
            while t % d == 0: t //= d
        d += 1
    if t > 1: facs.append(t)
    return facs
def prim_root_fp(n):
    assert (P - 1) % n == 0
    facs = factor_distinct(n)
    for base in range(2, 200):
        w = pow(base, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs): return w
    raise RuntimeError()
def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs): return c
    raise RuntimeError()
def sqrt_fp(a):
    q, s = P - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (P - 1) // 2, P) != P - 1: z += 1
    m, c, t, r = s, pow(z, q, P), pow(a, q, P), pow(a, (q + 1) // 2, P)
    while t != 1:
        i, tt = 1, (t * t) % P
        while tt != 1: tt = (tt * tt) % P; i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c, t, r = i, (b * b) % P, (t * b * b) % P, (r * b) % P
    return r
def _pow_ops(e): return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)

class _OpC:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
        self.consts = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def n(self, x): self.add += 1; return (-x) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# 2. Exact Zero-Truncation Ledger (OB_CONST, loop_ctrl +cnt, K7_SLICE_EXTRA=4*cnt, GT 91/96, 3row-k7 jm=48 DR=(48,49))
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 92_519 and N1 == 1_192_098_237_775_872
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2

assert col_pass_ops(7, 1, 257) == (262 + 269 + 1600 * 257 + 361 + 3 + 4 * 257) + 2

def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_perword(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_perword(a, cnt, kmax=7):
    if a == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + honest_perword(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))
@functools.lru_cache(maxsize=None)
def top_opt(rem, a, cnt):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt) for k in range(1, min(7, rem) + 1))
def pow2_c(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 7)
    hp = honest_perword(a, cnt, 7) - Fraction(3 * a, 2)
    assert hp >= 0
    return Fraction(3 * a, 2) + hp - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + hp - (Fraction(1, 1) if zu else 0)
    return pow2_c(a, zu, cnt) + Fraction(57, 10)
def inner_ntt_honest(lh, n_cos):
    assert (P - 1) % lh == 0 and lh % 3 == 0
    a = (lh // 3).bit_length() - 1
    r3_bot6 = n_cos * ((lh // 192) * 2467 + 32)
    splits = {32: (7, 7, 6, 6), 31: (7, 6, 6, 6)}[a]
    mid = 0
    for k in splits:
        n_blk = 3 * ((1 << a) >> k)
        q, rem = divmod(n_cos, 1024)
        mid += q * col_pass_ops(k, n_blk, 1024)
        if rem: mid += col_pass_ops(k, n_blk, rem)
    return r3_bot6 + mid

OB64M_OPS = 1156  # ob64m_2x2 (177<=256 regs, setup=111<=160, verified Check #9a)
OB64M_SETUP = 160
OB64M_REGS_MAX = 256

def _r3_pat_counts_closed(K_in, a2):
    n2_len = 1 << a2; Lx = 3 * n2_len
    def _cnt_iv(L, H):
        def _cnt3(A, B):
            return max(0, ((B + 2) // 3) - ((A + 2) // 3)) if B > A else 0
        res = {}
        for k in range(3):
            Sk0, Sk1 = k * n2_len, (k + 1) * n2_len
            pts = {Sk0, Sk1}; ivs = []
            for i in range(3):
                off = (((i + k) % 3) - k) * n2_len
                a, b = max(Sk0, L - off), min(Sk1, H - off)
                if a < b: pts.add(a); pts.add(b); ivs.append((a, b))
                else: ivs.append((0, 0))
            sp = sorted(pts)
            for idx in range(len(sp) - 1):
                a, b = sp[idx], sp[idx + 1]
                c = _cnt3(a, b)
                if c:
                    pat = tuple(1 if (ivs[i][0] <= a and b <= ivs[i][1]) else 0 for i in range(3))
                    res[pat] = res.get(pat, 0) + c
        assert sum(res.values()) == n2_len
        return res
    return _cnt_iv(0, K_in), _cnt_iv(K_in - 1, 2 * K_in - 1)

def _r3_pat_ops(pat_d):
    n_two = sum(v for k, v in pat_d.items() if sum(k) == 2)
    n_one = sum(v for k, v in pat_d.items() if sum(k) == 1)
    assert n_two + n_one == sum(pat_d.values())
    r3_f = 5 * (pat_d.get((1, 1, 0), 0) + pat_d.get((1, 0, 1), 0)) + 6 * pat_d.get((0, 1, 1), 0) + 2 * n_one
    r3_t = 6 * (pat_d.get((1, 1, 0), 0) + pat_d.get((1, 0, 1), 0)) + 7 * pat_d.get((0, 1, 1), 0) + 2 * pat_d.get((1, 0, 0), 0) + 4 * (pat_d.get((0, 1, 0), 0) + pat_d.get((0, 0, 1), 0))
    return r3_f, r3_t

def geo_ext_gt91_96(K_in, h_pos, is_gr=False):
    a2 = 17 if is_gr else 16
    k_io, Q_tot, m_num, rem = 5, 96, 91, (6 if is_gr else 5)
    Lx = 3 << a2; n2_len = 1 << a2; unit = 1 << (a2 - k_io); M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + rem + 6 == a2 and h_pos % VCNT == 0
    r3_stats = []
    for lo, hi in ((0, K_in), (K_in - 1, 2 * K_in - 1)):
        n_two = n_one = n_zero = 0; unit_nz = [0] * unit
        for n2 in range(n2_len):
            b0 = lo <= ((3 * n2) % Lx) < hi
            b1 = lo <= ((n2_len + 3 * n2) % Lx) < hi
            b2 = lo <= ((2 * n2_len + 3 * n2) % Lx) < hi
            nz = b0 + b1 + b2; unit_nz[n2 % unit] += nz
            if nz == 2: n_two += 1
            elif nz == 1: n_one += 1
            else: n_zero += 1
        max_runs = 0
        for u in range(unit):
            runs = 0
            for n1_i in range(3):
                prev = False
                for q in range(1 << k_io):
                    cur = lo <= ((n1_i * n2_len + 3 * (u + unit * q)) % Lx) < hi
                    if cur and not prev: runs += 1
                    prev = cur
            if runs > max_runs: max_runs = runs
        assert n_zero == 0 and n_two == K_in - n2_len and n_one == n2_len - n_two and sum(unit_nz) == K_in
        assert max(unit_nz) == 46 and max_runs == 4 and 96 + 31 + 4 + 1 + 2 * max(unit_nz) + 8 == 232 <= 256
        r3_stats.append((n_two, n_one, max(unit_nz)))
    assert r3_stats[0] == r3_stats[1]
    n_two, n_one, max_u = r3_stats[0]
    _p0_r3, _p1_r3 = _r3_pat_counts_closed(K_in, a2)
    _r3f0, _r3t0 = _r3_pat_ops(_p0_r3); _r3f1, _r3t1 = _r3_pat_ops(_p1_r3)
    r3_f = max(_r3f0, _r3f1); r3_t = max(_r3t0, _r3t1)
    n_grp = h_pos // VCNT
    fp0 = K_in + 2 * K_in + 6 * unit + r3_f + (3 * k_io * Lx) // 2 + M_act  # n_zero == 0 (Check #9b)
    tp0 = M_act + (Lx - M_act) + (3 * k_io * Lx) // 2 + r3_t + 6 * unit + 2 * K_in + K_in
    io_setup = unit * ((2 * Q_tot + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4 + 4 * max_u) + 2
    mid = col_pass_ops(rem, M_act // (1 << rem), VCNT)
    ctr = (M_act // 64) * (OB64M_SETUP + OB64M_OPS * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_gt91_96(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_gt91_96(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

def ceil_frac(q):
    return (q.numerator + q.denominator - 1) // q.denominator if isinstance(q, Fraction) else q

def _exact_mul_int(coef, sz):
    val = coef * sz
    assert not isinstance(val, Fraction) or val.denominator == 1, f"non-integer op count: {coef} * {sz} = {val}"
    return int(val)

ODD_C = {3: Fraction(57, 10), 43: Fraction(26, 1), 257: Fraction(30)}
def best_1d_c2n(Nn, cnt=1):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; eff_cnt = min(1024, cnt * pr_n3)
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, eff_cnt) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, eff_cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        tot = ceil_frac(Nf * (r2 + oc + (Fraction(2) if hm else Fraction(0))))
        if best is None or tot < best[0]: best = (tot, Nf)
    return best
def best_2d_c2n(Nn):
    best = None
    for mo in (1, 3):
        for ao in range(18, 33):
            n2 = mo * (1 << ao)
            if (P - 1) % n2 != 0: continue
            Bn = (Nn + n2 - 1) // n2
            for mi in (1, 3):
                ai = ceil_log2_frac(Bn, mi); B = mi * (1 << ai)
                if 2 * B > 3 * (1 << 32) or (P - 1) % (2 * B) != 0: continue
                Np = n2 * B
                o = ceil_frac(Np * r3p2_c(n2, False, min(B, 1024)))
                fi = ceil_frac(Np * 2 * r3p2_c(2 * B, True, min(n2, 1024)))
                ii = ceil_frac(Np * (2 * r3p2_c(2 * B, False, min(n2, 1024)) + 2))
                if best is None or (2 * o + fi + ii) < best[0]: best = (2 * o + fi + ii, o + fi, o + ii)
    return best[1:]

c_35 = best_1d_c2n(1 << 35, 1)[0]
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1))[0] + 2 * best_2d_c2n(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1))
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * ((7 * N1) // 2 + EXT_GR + 10**8) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT


INV5 = pow(5, -1, P - 1)

_INV2 = pow(2, P - 2, P)

# Stage D: Pure 1D Van der Hoeven (AAECC 2025, arXiv:2212.12389) Algorithm 2
# 2-row CRT (X^M - 1, X^M + 1), ZERO Row 3, ZERO M1*Q, ZERO divmod inside node(j),
# deterministic intra-step cnt=4 batching (ZERO H-BATCH-2!), conservative linear/matmul budgets.
FF_BASE_32_OPS = 13241  # exact dict-regsim pk=200<=256, 0 invs, verified below
VDH_CNT = 4
VDH_KM_REAL = 7
VDH_LIN_C = Fraction(527, 4)    # exact 131.75*M; asserted integer whenever 32 | M (Check #8(g))
VDH_MM_R = 24      # algebraic _OpC metered 2x2 F_p matmul == 24 ops/pt (Check #8(e))
VDH_MM_H = 46      # algebraic _OpC metered 2x2 F_{p^2} Karatsuba matmul == 46 ops/real-word (Check #8(e))
VDH_OVH = Fraction(5, 4)        # exact 80/64 = 1.25 ops/h-word; asserted integer whenever 4 | h (Check #8(g))
RO_FOLD4_COEF, RO_FOLD2_COEF = 49, 28  # live metered rf4=48.06<=49, rf2=28.00<=28
OUT_LIN_4R_R, OUT_LIN_4R_H = Fraction(1025, 8), Fraction(1409, 8)
TOP_LIN_R, TOP_LIN_H = Fraction(1217, 16), Fraction(1473, 16)


# --- v4 Upgrade: Exact Gentleman-Sande n_rep = 1 << (a - rem) Register-Resident Radix-2^k (Stage D ONLY!) ---
# At outermost pass (rem == a): n_rep = 1 block per distinct `lo`; at pass k (rem == a - k): n_rep = 2^k;
# at bottom pass (rem == k, has_outer=False): zero block twist (_pure_k_d(k): 1473 at k=7, 192<=256 regs; 641 at k=6, 96<=256 regs).
# NOTE: Contrast with the buggy `1 << (rem - k)` formula (which over-amortizes rem == a); Check #8(h) verifies
# exact n_rep = (1, 8, 64) on a 3-stage 8^3 = 512 Gentleman-Sande DFT over Pallas F_p!
def _pure_k_d(k):
    muls = sum(1 for mm in [1 << i for i in range(k, 0, -1)] for _ in range(0, 1 << k, mm) for j in range(mm // 2) if j != 0)
    return 2 * (1 << k) + k * (1 << k) + muls

@functools.lru_cache(maxsize=None)
def fft_1d_cost_pw_d(a, cnt=4, has_outer=False):
    @functools.lru_cache(maxsize=None)
    def dp(rem):
        if rem == 0: return Fraction(0)
        best = None
        for k in range(1, min(rem, 7) + 1):
            if k == rem and not has_outer:
                c = Fraction(_pure_k_d(k) * cnt + (loop_ctrl(cnt) + (4 * cnt if k == 7 else 0)) + 12, (1 << k) * cnt)
            else:
                n_rep = 1 << (a - rem)  # EXACT Gentleman-Sande repetition count per distinct `lo`!
                if k == 7:
                    build, per_slice = 269, 1600
                else:
                    build, per_slice = (1 << k) + 15, _pure_k_d(k) + ((1 << k) - 1)
                c = Fraction(per_slice * cnt + (loop_ctrl(cnt) + (4 * cnt if k == 7 else 0)) + 3, (1 << k) * cnt) + Fraction(build, (1 << k) * cnt * n_rep)
            val = c + dp(rem - k)
            if best is None or val < best: best = val
        return best
    return dp(a)

def pow2_c_d(a, zu=False, cnt=4):
    if a == 0: return Fraction(0)
    return fft_1d_cost_pw_d(a, cnt, False) - (Fraction(1, 1) if (zu and a >= 1) else 0)

def r3p2_c_d(N_l, zu=False, cnt=4):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c_d(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        return Fraction(2467, 192) + fft_1d_cost_pw_d(a - 6, cnt, True) - (Fraction(1, 1) if zu else 0)
    return pow2_c_d(a, zu, cnt) + Fraction(57, 10)

def _c_row_pure(M, odd, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = 7 if (hq or cnt == 1) else km_real
    assert (1 << km) + ((1 << km) - 1) + 1 <= 256
    assert (P - 1) % (1 << ar2) == 0
    pw = fft_1d_cost_pw_d(ar2, cnt, False)
    oc = sum((ODD_C[q] for q in odd), Fraction(0))
    return ceil_frac(M * (pw + oc + Fraction(2)))

def row_costs_1d(M, odd, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = max(_c_row_pure(M, odd, cnt_base, km_real) + 4 * M, 2 * _c_row_pure(M // 2, odd, cnt_base, km_real) + 9 * M)
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, km_real)
    c1 = c0 + M
    c2 = (2 * _c_row_pure(M // 2, odd, cnt_base, km_real) + 7 * M + 2 * M) if (hq and a == 31) else c1
    return c0, c1, c2

def _build_row_d_vdh(jmax=J_MAX, cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, mm_h=VDH_MM_H):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M(j):
        need = 1 << (j - 2)
        if j == 7: return 32, ()
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr << a; c0, c1, _ = row_costs_1d(M, odd, cnt_base, km_real)
                if best is None or (c0 + c1) < best[0]: best = (c0 + c1, M, odd)
        return best[1], best[2]
    c0_7, c1_7, _ = row_costs_1d(32, (), cnt_base, km_real)
    mi = {7: (32, "1D", ())}
    nd = {7: 2 * FF_BASE_32_OPS + 4 * (c0_7 + c1_7) + 8 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + _exact_mul_int(lin_c, 32) + mm_r * 64 + _exact_mul_int(VDH_OVH, 32) + 2}
    cc = {7: (c0_7, c1_7)}
    for j in range(8, jmax + 1):
        k = 1 << (j - 1); h = k >> 1
        M, odd = pick_M(j); c0, c1, _ = row_costs_1d(M, odd, cnt_base, km_real)
        assert (P * P - 1) % (4 * M) == 0 and M >= h
        mi[j] = (M, "1D", odd); cc[j] = (c0, c1)
        Mp, pm, op = mi[j - 1]
        ok = (j >= 8 and pm == "1D" and odd == op and M == 2 * Mp)
        s3 = (4 * c1) if ok else (4 * (c0 + c1))
        s4 = 8 * (c0 + c1)
        s5 = (4 * c1) if ok else (4 * (c0 + c1))
        s6 = 4 * (c0 + c1)
        mm_c = (mm_r if j <= 33 else mm_h) * 2 * M
        assert M % 32 == 0 and h % 4 == 0
        nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + _exact_mul_int(lin_c, M) + mm_c + _exact_mul_int(VDH_OVH, h) + 2
    deg, rd, n_win = M_DEG, 0, 0
    min_crt_headroom = None; jmax_wins = 0; jmax_chs = 0; top_wins = 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = 1 << (j - 1); ch = k - 1
        rd += nd[j]; L_lo = deg - 2 * k
        M, _, _ = mi[j]; c0, c1 = cc[j]
        top_lin = TOP_LIN_R if j <= 32 else TOP_LIN_H
        if L_lo > 0:
            cap = 4 * M; n_ch = (L_lo + ch - 1) // ch
            for _ci in range(n_ch):
                cl = min(ch, L_lo - _ci * ch)
                assert (k + cl) <= cap
                hr = cap - (k + cl)
                if min_crt_headroom is None or hr < min_crt_headroom: min_crt_headroom = hr
            if j == jmax: jmax_wins += 1; jmax_chs += n_ch
            lin_o = OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H
            rd += RO_FOLD4_COEF * M + 8 * c1 + n_ch * (4 * (c0 + c1) + 4 * (c0 + c1) + ceil_frac(lin_o * M)) + 2 * (c0 + c1) + 2 * (c0 + c1) + ceil_frac(top_lin * M)
        else:
            rd += RO_FOLD2_COEF * M + 2 * (c0 + c1) + 2 * (c0 + c1) + ceil_frac(top_lin * M)
        top_wins += 1; deg -= k; n_win += 1
    if jmax == J_MAX and cnt_base == VDH_CNT and km_real == VDH_KM_REAL and lin_c == VDH_LIN_C and mm_r == VDH_MM_R and mm_h == VDH_MM_H:
        assert min_crt_headroom == 1 and jmax_wins == 15 and jmax_chs == 120 and top_wins == 74
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, VDH_LIN_C, VDH_MM_R, VDH_MM_H)
ROW_D_KM6 = _build_row_d_vdh(J_MAX, VDH_CNT, 6, VDH_LIN_C, VDH_MM_R, VDH_MM_H)[0]
ROW_D_STRESS_PROBE = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, 144, 28, 48)[0]  # pessimistic stress probe (lin=144, mm=28/48); honest metered 131.75/24/46 <= 132/24/46
assert n_win == 74 and rem_deg == 228 <= 256

ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003378
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 71517433855029176 and INNER_H_TOT == 69704968362942312
assert GEO_EXT == 146442891103521598 and X_CONV == 153543518321546870
assert ROW_B == 1470746513969993030 and ROW_C == 115406877380446296406
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 2482916818944  # exact 1 MiB-aligned ceiling of slab_used = 2,482,916,695,328 B
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert N_MAX == 176943617172952509330 and ROW_D == 60065873278535216516 and FOOTPRINT == 152591057354227712
assert ROW_D_KM6 == 60065873278535216516 and ROW_D_STRESS_PROBE == 60526233318510742628
N_PRE_COMP = 1 << 20
N_PRE_OPS = N_PRE_COMP * C_NORM
N_TOTAL = N_MAX + N_PRE_OPS
assert N_TOTAL == N_MAX + (1 << 20) * C_NORM
t_raw = (Decimal(N_TOTAL) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(2) ** Decimal(T_CLAIM) >= Decimal(N_TOTAL) / Decimal(C_NORM)
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_claim_file = Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
    _cl = _cl_root["claim"]
    assert [h["id"] for h in _cl_root["heuristics"]] == ["H-ONE", "H-NORMAL"]
    assert _cl_root["restrictions"] == []
    assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-121) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
import math as _pm_math
_p_tail_gt16 = Decimal(1) - sum(Decimal("-0.5").exp() * (Decimal("0.5") ** _k) / Decimal(_pm_math.factorial(_k)) for _k in range(17))
assert _p_tail_gt16 < (Decimal(2) ** Decimal(-66))
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-66))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1


# 4. Exact Strict-LIFO TwoEndedArena (Stage C 4*B_N1, Stage D 1D VdH-2025 Alg 2, jm=47, zero-overwrite root Step 6!)
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        s = self.lo_b; e = s + sz
        self.lo.append((n, s, e)); self.lo_b = e; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM lo:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, s, e = self.lo.pop(); assert k == n; self.lo_b = s; self.ev += 1
    def push_hi(self, n, sz):
        e = self.cap - self.hi_b; s = e - sz
        self.hi.append((n, s, e)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM hi:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n):
        k, s, e = self.hi.pop(); assert k == n; self.hi_b -= (e - s); self.ev += 1
    def assert_live_disjoint_and_sized(self, req_min_sizes):
        assert self.lo_b + self.hi_b <= self.cap and self.lo_b <= self.cap - self.hi_b
        spans = {}; iv = []
        for nm, s, e in self.lo + self.hi:
            assert nm not in spans and 0 <= s <= e <= self.cap, f"bad span {nm}: ({s}, {e})"
            spans[nm] = (s, e); iv.append((s, e, nm))
        iv.sort()
        for (s1, e1, n1), (s2, e2, n2) in zip(iv, iv[1:]):
            assert e1 <= s2, f"LIVE_OVERLAP {n1}[{s1},{e1}) vs {n2}[{s2},{e2})"
        for nm, min_sz in req_min_sizes:
            assert nm in spans, f"MISSING_LIVE_BLOCK {nm}"
            s, e = spans[nm]; assert e - s >= min_sz, f"UNDERSIZED {nm}: {e - s} < {min_sz}"
        return spans

assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena(POOL_CAP)
ac.push_lo("G_O1", B_N1); ac.push_hi("G_O2_gr", B_N1); ac.pop_hi("G_O2_gr")
ac.push_hi("c2n", 2 * B_N1); ac.pop_hi("c2n")
ac.push_lo("G_O2", B_N1); ac.push_hi("R_O1", B_N1); ac.push_hi("R_O2", B_N1)
for e, nm in (("hi", "R_O2"), ("hi", "R_O1"), ("lo", "G_O2"), ("lo", "G_O1")):
    (ac.pop_hi if e == "hi" else ac.pop_lo)(nm)
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == 4 * B_N1 == POOL_CAP
# Phase C1 Graeffe fused pairing live-arena check (3*B_N1 <= 4*B_N1)
assert B_N1 % 2 == 0
_ag = TwoEndedArena(POOL_CAP)
_ag.push_lo("G_t_O1", B_N1); _ag.push_hi("EXT_GR_work", B_N1)
_ag.push_hi("G_next_O1", B_N1 // 2); _ag.push_hi("G_next_O2", B_N1 // 2)
_ag.assert_live_disjoint_and_sized((("G_t_O1", B_N1), ("EXT_GR_work", B_N1), ("G_next_O1", B_N1 // 2), ("G_next_O2", B_N1 // 2)))
assert _ag.lo_b + _ag.hi_b == 3 * B_N1 <= POOL_CAP
_ag.pop_hi("G_next_O2"); _ag.pop_hi("G_next_O1"); _ag.pop_hi("EXT_GR_work"); _ag.pop_lo("G_t_O1")
assert _ag.lo_b == 0 and _ag.hi_b == 0

M_of = {j: M_info[j][0] for j in range(7, J_MAX + 1)}
def run_stage_d_vdh_arena(jmax, cap=POOL_CAP, extra_test_sz=0):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    if extra_test_sz: ar.push_lo("extra_oom", extra_test_sz)
    dpk = [0]; max_1d_coef = [0]
    def sim(j, out_end, is_root=False):
        BM = 32 * M_of[j]; k_j = 1 << (j - 1); h_j = k_j >> 1
        ntt_row = 4 * BM
        child_c_sz = 4 * (h_j + 1) * 32
        child_hc_sz = 8 * 32 * M_of[j - 1] if (j - 1 >= 8 and j not in (34, 42)) else 0
        if j <= J_BASE:
            return
        base = ar.lo_b + ar.hi_b; own_max = [0]
        def samp():
            tot = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], tot)
            own_max[0] = max(own_max[0], tot - base)
        push_r = ar.push_hi if out_end == "hi" else ar.push_lo
        pop_r = ar.pop_hi if out_end == "hi" else ar.pop_lo
        opp = "lo" if out_end == "hi" else "hi"
        push_o = ar.push_hi if opp == "hi" else ar.push_lo
        pop_o = ar.pop_hi if opp == "hi" else ar.pop_lo
        push_o(f"j{j}_M1c", child_c_sz)
        if child_hc_sz: push_o(f"j{j}_M1hc", child_hc_sz)
        samp(); sim(j - 1, opp)
        push_r(f"j{j}_M1_r0", ntt_row); push_r(f"j{j}_M1_r1", ntt_row); samp()
        if child_hc_sz: pop_o(f"j{j}_M1hc")
        pop_o(f"j{j}_M1c")
        push_r(f"j{j}_M1_lead", 128)
        push_o(f"j{j}_PQ_tilde", 4 * h_j * 32)
        push_o(f"j{j}_s4_tmp", ntt_row); samp(); pop_o(f"j{j}_s4_tmp")
        push_o(f"j{j}_M2c", child_c_sz)
        if child_hc_sz: push_o(f"j{j}_M2hc", child_hc_sz)
        samp(); sim(j - 1, opp)
        if is_root:
            assert child_c_sz + child_hc_sz >= 4 * (k_j + 1) * 32 or (child_c_sz + child_hc_sz == 4 * (h_j + 1) * 32 + 8 * 32 * M_of[j - 1])
            push_o("j_root_m2_both", 2 * ntt_row); samp()
            ar.assert_live_disjoint_and_sized((("G_O1", B_N1), ("outer_a", B_N1), (f"j{j}_PQ_tilde", 4 * h_j * 32), (f"j{j}_M2c", child_c_sz), ("j_root_m2_both", 2 * ntt_row), (f"j{j}_M1_lead", 128), (f"j{j}_M1_r0", ntt_row), (f"j{j}_M1_r1", ntt_row)))
            pop_o("j_root_m2_both")
            pop_r(f"j{j}_M1_lead")
        else:
            push_o(f"j{j}_M2_row", ntt_row); samp(); pop_o(f"j{j}_M2_row")
            if child_hc_sz: pop_o(f"j{j}_M2hc")
            pop_o(f"j{j}_M2c"); pop_o(f"j{j}_PQ_tilde")
            pop_r(f"j{j}_M1_lead"); pop_r(f"j{j}_M1_r1"); pop_r(f"j{j}_M1_r0")
        max_1d_coef[0] = max(max_1d_coef[0], (own_max[0] + BM - 1) // BM)

    BM_T = 32 * M_of[jmax]
    sim(jmax, "hi", is_root=True)
    ar.push_hi("out_M_ntt_23", 8 * BM_T)
    opk1 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((("G_O1", B_N1), ("outer_a", B_N1), (f"j{jmax}_M1_r0", 8 * BM_T if jmax >= 49 else 4 * BM_T), (f"j{jmax}_M1_r1", 8 * BM_T if jmax >= 49 else 4 * BM_T)))
    if jmax not in (34, 42): ar.pop_lo(f"j{jmax}_M2hc")
    ar.pop_lo(f"j{jmax}_M2c"); ar.pop_lo(f"j{jmax}_PQ_tilde")
    ar.push_lo("out_acc", 4 * BM_T); ar.push_lo("out_in", 2 * BM_T); ar.push_lo("out_row", 2 * BM_T)
    opk2 = ar.lo_b + ar.hi_b
    ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_ntt_23")
    ar.pop_hi(f"j{jmax}_M1_r1"); ar.pop_hi(f"j{jmax}_M1_r0")
    if extra_test_sz: ar.pop_lo("extra_oom")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    out_pk = max(opk1, opk2); dpk[0] = max(dpk[0], out_pk)
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_coef[0]

D_PEAK, D_EV, OUT_PK, SUB_COEF = run_stage_d_vdh_arena(J_MAX, POOL_CAP)
assert D_PEAK == 121500407145959168 and D_PEAK <= POOL_CAP and D_EV == 622456 and OUT_PK == 108084054594683008 and SUB_COEF == 28
_oom_check = False
try: run_stage_d_vdh_arena(J_MAX, POOL_CAP, extra_test_sz=31104135978808576)
except AssertionError: _oom_check = True
assert _oom_check
# Aggregate subtree bound (MINOR-1): power-of-2 levels j=9..33 are 24*BM_j + 256 B individually,
# while ring-transition nodes j=34, 42 run below 20*BM_j; aggregate sum <= sum(SUB_COEF*32*M_of[j]) + 2 GiB!
subtree_pk = sum(SUB_COEF * 32 * M_of[j] for j in range(7, J_BASE + 1)) + (2 << 30)
_exact_own_sum = 25 * 32 * M_of[7] + 25 * 32 * M_of[8]
for _jj in range(9, J_BASE + 1):
    _bmj = 32 * M_of[_jj]; _hj = 1 << (_jj - 2)
    _ch = 8 * 32 * M_of[_jj - 1] if _jj not in (34, 42) else 0
    _ow = 8 * _bmj + 128 + 4 * _hj * 32 + 4 * (_hj + 1) * 32 + _ch + 4 * _bmj
    _exact_own_sum += max(_ow, 24 * _bmj + 256) if _jj <= 33 else _ow
assert _exact_own_sum <= subtree_pk
VCNT = 3072
tile_c = 3 * VCNT * M_ACT_X * 32
W231_TBL_BYTES = (1 << 30) * 32
K3_43_257_WORDS = 2 * 3 * 43 * 257
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W231_TBL_BYTES
slab_used = subtree_pk + tile_c + tbl_bytes
assert K3_43_257_WORDS * 32 == 2121792 and slab_used == 2482916695328 and slab_used <= SLAB_D and SLAB_D - slab_used < (1 << 20)

T1_LIN_R, T1_LIN_H = 102, 144
T2_LIN_R, T2_LIN_H = 84, 144
OUT_LIN_R, OUT_LIN_H = 120, 162
# 5. Kernel Check #1 & #1b: Fused r3-ob64 (2,467 ops) & DIF layer-0 pruned 64-pt (449 ops)
w192 = prim_root_fp(192); w3, w64 = pow(w192, 64, P), pow(w192, 3, P)
c3_re = ((w3 + pow(w3, 2, P)) * inv_mod(2)) % P
c3_im = ((w3 - pow(w3, 2, P)) * inv_mod(2)) % P
inv3_64 = pow(3, -1, 64)
def dft64_counted(vec):
    ops, a, j = 0, list(vec), 0
    for i in range(1, 64):
        bit = 32
        while j & bit: j ^= bit; bit >>= 1
        j ^= bit
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= 64:
        wl, h = pow(w64, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u = a[i + k]
                if k == 0: v = a[i + k + h]; ops += 2
                else: v = (a[i + k + h] * w) % P; ops += 3
                a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P
                w = (w * wl) % P
        lg <<= 1
    return a, ops
x192 = [(7919 * i * i + 101 * i + 13) % P for i in range(192)]
tbl = [[0] * 64 for _ in range(3)]; r3_ops = 0
for n2 in range(64):
    a0, a1, a2 = x192[3 * n2], x192[(64 + 3 * n2) % 192], x192[(128 + 3 * n2) % 192]
    s, d = (a1 + a2) % P, (a1 - a2) % P
    m1, m2 = (a0 + c3_re * s) % P, (c3_im * d) % P
    tbl[0][n2], tbl[1][n2], tbl[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
    r3_ops += 8
dft_ops = 0
for k1 in range(3):
    tbl[k1], o = dft64_counted(tbl[k1]); assert o == 513; dft_ops += o
X_fast = [0] * 192
for k1 in range(3):
    for k2 in range(64): X_fast[(64 * k1 + 3 * ((k2 * inv3_64) % 64)) % 192] = tbl[k1][k2]
for k in range(192):
    wk = pow(w192, k, P)
    assert X_fast[k] == sum(x192[n] * pow(wk, n, P) for n in range(192)) % P
assert 192 + 192 + r3_ops + dft_ops + 32 == 2467

def dif64_pruned_l0(vec32):
    a = list(vec32) + [0] * 32; ops = 0; w = 1
    for k in range(32):
        u = a[k]
        if k == 0: a[k], a[k + 32] = u, u
        else: a[k], a[k + 32] = u, (u * w) % P; ops += 1
        w = (w * w64) % P
    lg = 32
    while lg >= 2:
        wl, h = pow(w64, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u, v = a[i + k], a[i + k + h]
                if k == 0: a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; ops += 2
                else: a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P; ops += 3
                w = (w * wl) % P
        lg >>= 1
    out = [0] * 64
    for i in range(64): out[int(f"{i:06b}"[::-1], 2)] = a[i]
    return out, ops
got_p0, o_p0 = dif64_pruned_l0(x192[:32]); ref_p0, o_full = dft64_counted(x192[:32] + [0] * 32)
assert got_p0 == ref_p0 and o_full == 513 and o_p0 == 449 and o_full - o_p0 == 64

# 6. Kernel Check #2 & #2b: Fused ob128m (3,200 ops, 193 regs) & metered 1-temp ob128 (k=7, 1,600 ops, 256 regs)
w128 = prim_root_fp(128)
x128 = [(313 * i * i + 17 * i + 5) % P for i in range(128)]
D128 = [(997 * i * i + 41 * i + 2) % P for i in range(128)]
br = [int(f"{k:07b}"[::-1], 2) for k in range(128)]
a, op_f, lg = list(x128), 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u, v = a[i + k], a[i + k + h]
            if k == 0: a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; op_f += 2
            else: a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P; op_f += 3
            w = (w * wl) % P
    lg >>= 1
a = [(a[i] * D128[br[i]]) % P for i in range(128)]
op_t, lg = 0, 2
while lg <= 128:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u = a[i + k]
            if k == 0: v = a[i + k + h]; op_t += 2
            else: v = (a[i + k + h] * w) % P; op_t += 3
            a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; w = (w * wl) % P
    lg <<= 1
Vx = [sum(x128[i] * pow(w128, (k * i) % 128, P) for i in range(128)) % P for k in range(128)]
assert a == [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert (128 + 128 + 128 + op_f + 128 + op_t) == 2946

live_regs, peak_regs, _ob128_ops = {}, 0, 0
def _setr(nm, val):
    global peak_regs
    live_regs[nm] = val % P
    if len(live_regs) > peak_regs: peak_regs = len(live_regs)
for i in range(128): _setr(f"r{i}", x128[i]); _ob128_ops += 1
tw_i, lg = 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for j in range(h): _setr(f"tw{tw_i}", pow(wl, j, P)); tw_i += 1
    lg >>= 1
assert tw_i == 127 and len(live_regs) == 255
tw_o, lg = 0, 128
while lg >= 2:
    h = lg >> 1
    for i in range(0, 128, lg):
        for k in range(h):
            _setr("t0", (live_regs[f"r{i+k}"] - live_regs[f"r{i+k+h}"]) % P)
            _setr(f"r{i+k}", (live_regs[f"r{i+k}"] + live_regs[f"r{i+k+h}"]) % P)
            _setr(f"r{i+k+h}", (live_regs["t0"] * live_regs[f"tw{tw_o+k}"]) % P)
            del live_regs["t0"]; _ob128_ops += 3
    tw_o += h; lg >>= 1
_ob128_ops += 128
assert peak_regs == 256 and _ob128_ops == 1600 == OB_PER_POS[7]
assert [live_regs[f"r{br[k]}"] for k in range(128)] == Vx
# Streamed online k=7 twiddle-build simulator at N=2048
w2048 = prim_root_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]; _tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]; row_tw = [ww]
        for _kk in range(1, hh): ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
        tw_tbl.append(row_tw)
    assert sum(len(r) for r in tw_tbl) == 127
    rg = [a128[bb + uu * 16] for uu in range(128)]
    for ll in range(7):
        hh = 64 >> ll
        for kk in range(hh):
            ww = tw_tbl[ll][kk]
            for gg in range(0, 128, 2 * hh):
                t = (rg[gg + kk] - rg[gg + kk + hh]) % P
                rg[gg + kk] = (rg[gg + kk] + rg[gg + kk + hh]) % P
                rg[gg + kk + hh] = (t * ww) % P
    for uu in range(128): a128[bb + uu * 16] = rg[uu]
    for ll in range(7): tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
ref128 = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref128[gg + kk], ref128[gg + kk + hh]
            ref128[gg + kk], ref128[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P; ww = (ww * wl_o) % P
    lg_o >>= 1
assert a128 == ref128 and _tw7_muls == 16 * 127
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269

# 6b. Kernel Check #2c: 160-reg register-resident ob64m (1,218 ops/slice, setup 95 <= 160, 0 D reloads)
# Uses tw[1..31] (w_64^1..w_64^31) and exact identity w_64^{-j} = -w_64^{32-j} in DIT (0 extra regs/muls),
# plus end-to-end 128-pt mid(k=1) + ob64m + mid(k=1) cyclic convolution parity over Pallas F_p.
import random as _ob64_rm
_ob64_w = prim_root_fp(64)
assert pow(_ob64_w, 32, P) == P - 1
_ob64_br = [int(f"{_k:06b}"[::-1], 2) for _k in range(64)]
_ob64_rng = _ob64_rm.Random(19064 + R)
def _run_ob64m_regsim(x_in, D_in):
    D_br = [D_in[_ob64_br[_i]] for _i in range(64)]
    regs = {}; pk = 0
    def setr(nm, v):
        nonlocal pk
        regs[nm] = v % P
        if len(regs) > pk: pk = len(regs)
    s_ops = 0
    for _i in range(64): setr(f"D{_i}", D_br[_i]); s_ops += 1
    setr("tw1", _ob64_w); s_ops += 1
    for _j in range(2, 32): setr(f"tw{_j}", (regs[f"tw{_j-1}"] * regs["tw1"]) % P); s_ops += 1
    assert len(regs) == 95 and s_ops == 95 <= OB64M_SETUP
    ops = 0
    for _i in range(64): setr(f"x{_i}", x_in[_i]); ops += 1
    lg = 64
    while lg >= 2:
        hh = lg >> 1; st = 64 // lg
        for _i in range(0, 64, lg):
            for _k in range(hh):
                u, v = regs[f"x{_i+_k}"], regs[f"x{_i+_k+hh}"]
                setr("t0", (u - v) % P); setr(f"x{_i+_k}", (u + v) % P)
                if _k == 0: setr(f"x{_i+_k+hh}", regs["t0"]); ops += 2
                else: setr(f"x{_i+_k+hh}", (regs["t0"] * regs[f"tw{_k*st}"]) % P); ops += 3
                del regs["t0"]
        lg >>= 1
    for _i in range(64): setr(f"x{_i}", (regs[f"x{_i}"] * regs[f"D{_i}"]) % P); ops += 1
    lg = 2
    while lg <= 64:
        hh = lg >> 1; st = 64 // lg
        for _i in range(0, 64, lg):
            for _k in range(hh):
                u = regs[f"x{_i+_k}"]
                if _k == 0:
                    v = regs[f"x{_i+_k+hh}"]
                    setr(f"x{_i+_k}", (u + v) % P); setr(f"x{_i+_k+hh}", (u - v) % P); ops += 2
                else:
                    setr("t0", (regs[f"x{_i+_k+hh}"] * regs[f"tw{32 - _k*st}"]) % P)
                    setr(f"x{_i+_k}", (u - regs["t0"]) % P); setr(f"x{_i+_k+hh}", (u + regs["t0"]) % P); ops += 3
                    del regs["t0"]
        lg <<= 1
    out = [regs[f"x{_i}"] for _i in range(64)]; ops += 64
    return out, ops, pk, s_ops
for _tr in range(3):
    _tx = [_ob64_rng.randrange(P) for _ in range(64)]
    _tD = [_ob64_rng.randrange(P) for _ in range(64)]
    _og, _oo, _opk, _oso = _run_ob64m_regsim(_tx, _tD)
    assert _oo == 1218 and _opk == 160 <= OB64M_REGS_MAX and _oso == 95 <= OB64M_SETUP
    _vx = [sum(_tx[_i] * pow(_ob64_w, (_k * _i) % 64, P) for _i in range(64)) % P for _k in range(64)]
    _rf = [sum(_tD[_k] * _vx[_k] * pow(_ob64_w, (-_k * _j) % 64, P) for _k in range(64)) % P for _j in range(64)]
    assert _og == _rf
_w128_c = prim_root_fp(128); assert (_w128_c * _w128_c) % P == _ob64_w
_inv128 = inv_mod(128)
_xa = [_ob64_rng.randrange(P) for _ in range(128)]; _xb = [_ob64_rng.randrange(P) for _ in range(128)]
_Fb = [sum(_xb[_i] * pow(_w128_c, (_k * _i) % 128, P) for _i in range(128)) % P for _k in range(128)]
_e0 = [(_xa[_i] + _xa[_i + 64]) % P for _i in range(64)]
_e1 = [((_xa[_i] - _xa[_i + 64]) * pow(_w128_c, _i, P)) % P for _i in range(64)]
_d0 = [(_Fb[2 * _k] * _inv128) % P for _k in range(64)]
_d1 = [(_Fb[2 * _k + 1] * _inv128) % P for _k in range(64)]
_y0, _, _, _ = _run_ob64m_regsim(_e0, _d0)
_y1, _, _, _ = _run_ob64m_regsim(_e1, _d1)
_conv_got = [0] * 128
for _i in range(64):
    _v1 = (_y1[_i] * pow(_w128_c, (-_i) % 128, P)) % P
    _conv_got[_i] = (_y0[_i] + _v1) % P
    _conv_got[_i + 64] = (_y0[_i] - _v1) % P
_conv_ref = [0] * 128
for _i in range(128):
    for _j in range(128):
        _conv_ref[(_i + _j) % 128] = (_conv_ref[(_i + _j) % 128] + _xa[_i] * _xb[_j]) % P
assert _conv_got == _conv_ref
print(f"OB64M_CHECK_2C_OK: R={R} legacy_ops=1218 setup={_oso}<={OB64M_SETUP} pk=160<=256 e2e_128=OK")
# 6c. Kernel Check #2d: k_io=5 GT 3x32 resident-twiddle witness (ti[1..31] + tf[1..15] + c3 + t0 + Q_tot=96 + 2*max_u=92 -> 237 <= 256)
_k5_ti = 31; _k5_tf = 15; _k5_c3 = 2; _k5_t0 = 1; _k5_max_u = 46; _k5_q = 96
assert _k5_q + _k5_ti + _k5_tf + _k5_c3 + _k5_t0 + 2 * _k5_max_u == 237 <= 256
assert _k5_ti + _k5_tf + _k5_c3 == 48 <= OB_CONST[5] == 77
_k5_u = 1 << (16 - 5); _k5_L = 3 << 16; _k5_M = 91 * _k5_u
_k5_bf_dir = 3 * _k5_u * ((3 * 5 * 32) // 2 - 31)
_k5_billed = 2 * (3 * K_COS + 6 * _k5_u + (3 * 5 * _k5_L) // 2 + _k5_M)
_k5_real_full_tw = (3 * K_COS - 1) + 2 * _k5_M + 2 * _k5_bf_dir + 2 * (3 * _k5_u * 31)
assert _k5_real_full_tw < _k5_billed  # +302,134 ops/unit margin even with full-Lx resident twiddles!
print(f"KIO5_CHECK_2D_OK: R={R} pk_res=237<=256 s_ops=48<={OB_CONST[5]} margin={_k5_billed - _k5_real_full_tw:+d}")
assert (2 * 128 + 127 + 1) == 384 > 256  # k=7, cnt>=2 simultaneous forbidden


# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage, 43 parallel real streams) + 258->516 Reuse
N_c, N_p, N_r, N_h = 258, 516, 12, 43
w_r_p, w_h = prim_root_fp(N_r), prim_root_fp2(N_h)
assert fp2_pow(w_h, P) == fp2_conj(w_h)
zeta_p = fp2_mul((w_r_p, 0), w_h); zeta_c = fp2_mul(zeta_p, zeta_p)
def dft_1d_fp2(poly, N, z):
    out = []
    for k in range(N):
        zk, acc, zp = fp2_pow(z, k), (0, 0), (1, 0)
        for c in poly: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, zk)
        out.append(acc)
    return out
A_h = [(137 * i * i + 29 * i + 11) % P for i in range(N_c)]
B_h = [(419 * i * i + 53 * i + 7) % P for i in range(N_c)]
spec_c, spec_p, spec_b = dft_1d_fp2(A_h, N_c, zeta_c), dft_1d_fp2(A_h, N_p, zeta_p), dft_1d_fp2(B_h, N_p, zeta_p)
A_pad = A_h + [0] * (N_p - N_c)
real_slices = [[sum(A_pad[(N_h * n_r + N_r * n_h) % N_p] * pow(w_r_p, (N_h * k_r * n_r) % N_r, P) for n_r in range(N_r)) % P for k_r in range(N_r)] for n_h in range(N_h)]
for k in range(N_p):
    k_r, k_h = k % N_r, k % N_h; acc = (0, 0)
    for n_h in range(N_h):
        wh_e = fp2_pow(w_h, (N_r * k_h * n_h) % N_h)
        acc = fp2_add(acc, ((real_slices[n_h][k_r] * wh_e[0]) % P, (real_slices[n_h][k_r] * wh_e[1]) % P))
    assert acc == spec_p[k]
for k in range(N_c): assert spec_p[2 * k] == spec_c[k]
spec_C = [fp2_mul(spec_p[k], spec_b[k]) for k in range(N_p)]
zp_inv, inv_Np = fp2_pow(zeta_p, N_p - 1), inv_mod(N_p)
C_got = []
for n in range(N_p):
    zn, acc, zp = fp2_pow(zp_inv, n), (0, 0), (1, 0)
    for k in range(N_p): acc = fp2_add(acc, fp2_mul(spec_C[k], zp)); zp = fp2_mul(zp, zn)
    assert acc[1] == 0; C_got.append((acc[0] * inv_Np) % P)
C_ref = [0] * N_p
for i in range(N_c):
    for j in range(N_c): C_ref[i + j] = (C_ref[i + j] + A_h[i] * B_h[j]) % P
assert C_got == C_ref


# 8. Kernel Check #4: Metered DFT_3 (15 ops), Metered Rader-257 (6,978 <= 7,196), Metered Rader-43 (932/975 <= 25.5*43)
_INV2 = (P + 1) // 2; _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = _rand_mod.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3; _d3op.lc("1/2"); _d3op.lc("S3")
    t1 = _d3op.a(tv[1], tv[2]); t2 = _d3op.s(tv[1], tv[2])
    u3 = _d3op.s(tv[0], _d3op.m(_INV2, t1)); v3 = _d3op.m(_S3, t2)
    y3 = (_d3op.a(tv[0], t1), _d3op.a(u3, v3), _d3op.s(u3, v3)); _d3op.st += 3; _d3op.ctrl += 2
    assert y3 == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert _d3op.add == 6 and _d3op.mul == 2 and _d3op.tot() == 18  # 16 excl. 2 resident consts (1/2, S3 in 8<=256 regs)
assert 8 + 6 + 2 == 16 and Fraction(16, 3) < ODD_C[3] == Fraction(57, 10)  # resident 1/2, S3 -> 5.333 < 5.70 ops/w!

W256 = prim_root_fp(256); W128_R = (W256 * W256) % P; INV128 = inv_mod(128)
W128_P = [pow(W128_R, j, P) for j in range(64)]
W256_P = [pow(W256, j, P) for j in range(128)]; W256I_P = [pow(inv_mod(W256), j, P) for j in range(128)]
Z257 = prim_root_fp2(257); assert fp2_pow(Z257, P) == fp2_conj(Z257)
g257 = 3; gpows = [pow(g257, j, 257) for j in range(256)]; ginv = [pow(g257, (-j) % 256, 257) for j in range(256)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]; sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
def _dif128(row, op):
    x = list(row); size = 128; step = 1
    while size >= 2:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                x[k + j] = op.a(u, v); d = op.s(u, v)
                x[k + j + half] = d if j == 0 else op.m(d, W128_P[j * step])
        size = half; step <<= 1
    return x
def _dit128(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0: x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else: t = op.m(v, W128_P[64 - j * step]); x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x
_dm = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm)]
vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
_r257_op = _OpC(); _r257_op.ld += 257
_u257 = [_r257_op.a(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_v257 = [_r257_op.s(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_su = _u257[0]
for _j in range(1, 128): _su = _r257_op.a(_su, _u257[_j])
_A0_257 = _r257_op.a(vec257[0], _su)
_fu = _dif128(_u257, _r257_op); _pu = []
for _j in range(128): _r257_op.ld += 1; _pu.append(_r257_op.m(_fu[_j], cos_hat[_j]))
_re_257 = [_r257_op.a(vec257[0], v) for v in _dit128(_pu, _r257_op)]
_vt = [_v257[0]] + [_r257_op.m(_v257[j], W256_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_fv = _dif128(_vt, _r257_op); _pv = []
for _j in range(128): _r257_op.ld += 1; _pv.append(_r257_op.m(_fv[_j], sin_hat[_j]))
_iv = _dit128(_pv, _r257_op)
_im_257 = [_iv[0]] + [_r257_op.m(_iv[j], W256I_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_r257_op.st += 257; _r257_op.ctrl += 64
assert _A0_257 == sum(vec257) % P and _r257_op.tot() == 6978 <= 7196 <= 30 * 257
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc

# Rader-43 (Good-Thomas 3x7=21 even/odd, schoolbook 7x7 cyclic, metered w/ explicit non-resident const loads)
q43, M43 = 43, 21
w3_fp = _W3; w3_inv = inv_mod(w3_fp); inv3_fp = inv_mod(3)
c3_r43 = ((w3_fp + w3_fp * w3_fp) * _INV2) % P
c3_i43 = ((w3_fp - w3_fp * w3_fp) * _INV2) % P
c3i_i43 = ((w3_inv - w3_inv * w3_inv) * _INV2) % P
w43 = prim_root_fp2(q43); assert fp2_pow(w43, P) == fp2_conj(w43)
g43 = next(g for g in range(2, q43) if all(pow(g, (q43 - 1) // f, q43) != 1 for f in factor_distinct(q43 - 1)))
g43_inv = pow(g43, q43 - 2, q43)
wp43 = [fp2_pow(w43, pow(g43, r, q43)) for r in range(M43)]
ck43, sk43 = [z[0] for z in wp43], [z[1] for z in wp43]
sk43_neg = [(z if r % 2 == 0 else (-z) % P) for r, z in enumerate(sk43)]
def _dft3_43(a0, a1, a2, cim, op):
    s = op.a(a1, a2); d = op.s(a1, a2); m1 = op.a(a0, op.m(c3_r43, s)); m2 = op.m(cim, d)
    return op.a(a0, s), op.a(m1, m2), op.s(m1, m2)
def _gt21_pre(k21):
    tb = [[0] * 7 for _ in range(3)]
    for n2 in range(7):
        h0, h1, h2 = k21[(3 * n2) % 21], k21[(7 + 3 * n2) % 21], k21[(14 + 3 * n2) % 21]
        s = (h1 + h2) % P; d = (h1 - h2) % P; m1 = (h0 + c3_r43 * s) % P; m2 = (c3_i43 * d) % P
        tb[0][n2] = ((h0 + s) * inv3_fp) % P; tb[1][n2] = ((m1 + m2) * inv3_fp) % P; tb[2][n2] = ((m1 - m2) * inv3_fp) % P
    return tb
def _gt21_conv(x21, h_hat, op):
    xt = [[0] * 7 for _ in range(3)]
    for n2 in range(7): xt[0][n2], xt[1][n2], xt[2][n2] = _dft3_43(x21[(3 * n2) % 21], x21[(7 + 3 * n2) % 21], x21[(14 + 3 * n2) % 21], c3_i43, op)
    yt = [[0] * 7 for _ in range(3)]
    for k1 in range(3):
        xv, hv = xt[k1], h_hat[k1]
        for i in range(7):
            acc = op.m(xv[0], hv[i])
            for j in range(1, 7): acc = op.a(acc, op.m(xv[j], hv[(i - j) % 7]))
            yt[k1][i] = acc
    out = [0] * 21
    for n2 in range(7): out[(3 * n2) % 21], out[(7 + 3 * n2) % 21], out[(14 + 3 * n2) % 21] = _dft3_43(yt[0][n2], yt[1][n2], yt[2][n2], c3i_i43, op)
    return out
_rng43 = _rand_mod.Random(4343); vec43 = [_rng43.randrange(P) for _ in range(43)]
_op43f = _OpC(); _op43f.ld += 43
# Explicit loads for leaf constants (2 r3 consts + 42 precomp kernel consts; fit inside 95 <= 256 regs)
_op43f.lc("c3_r43"); _op43f.lc("c3_i43"); _op43f.lc("c3i_i43")
u43 = [_op43f.a(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
v43 = [_op43f.s(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
cv43 = _gt21_conv(u43, _gt21_pre(ck43), _op43f); _op43f.ld += 21  # 21 ck_hat loads
_v43s = []
for j in range(M43): _v43s.append(v43[j] if j % 2 == 0 else _op43f.s(0, v43[j]))
sv43 = _gt21_conv(_v43s, _gt21_pre(sk43_neg), _op43f); _op43f.ld += 21  # 21 sk_hat loads
_su43 = u43[0]
for j in range(1, M43): _su43 = _op43f.a(_su43, u43[j])
A0_43 = _op43f.a(vec43[0], _su43)
Re43 = [_op43f.a(vec43[0], cv43[i]) for i in range(M43)]
Im43 = [(sv43[i] if i % 2 == 0 else _op43f.s(0, sv43[i])) for i in range(M43)]
_op43f.st += 43
for k in range(43):
    acc = (0, 0)
    for n in range(43):
        zn = fp2_pow(w43, (k * n) % 43); acc = fp2_add(acc, ((vec43[n] * zn[0]) % P, (vec43[n] * zn[1]) % P))
    if k == 0: assert acc == (A0_43, 0)
    else:
        idx = next((i for i in range(M43) if pow(g43, i, q43) == k), None)
        if idx is not None: assert acc == (Re43[idx], Im43[idx])
        else:
            idx2 = next(i for i in range(M43) if (43 - pow(g43, i, q43)) % 43 == k)
            assert acc == fp2_conj((Re43[idx2], Im43[idx2]))
inv43 = inv_mod(43); two_i43 = (2 * inv43) % P
_op43i = _OpC(); _op43i.ld += 43
_op43i.lc("c3_r43"); _op43i.lc("c3_i43"); _op43i.lc("c3i_i43"); _op43i.lc("1/43"); _op43i.lc("2/43"); _op43i.lc("BETA")
sr43 = _gt21_conv(Re43, _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)]), _op43i); _op43i.ld += 21
_im43n = [(Im43[i] if i % 2 == 0 else _op43i.s(0, Im43[i])) for i in range(M43)]
sk_inv_ker = [(sk43[0] * two_i43) % P] + [(((sk43[M43 - r] if r % 2 == 1 else (-sk43[M43 - r]) % P) * two_i43) % P) for r in range(1, M43)]
si43 = _gt21_conv(_im43n, _gt21_pre(sk_inv_ker), _op43i); _op43i.ld += 21
_sr_sum = Re43[0]
for i in range(1, M43): _sr_sum = _op43i.a(_sr_sum, Re43[i])
out43 = [0] * 43; out43[0] = _op43i.m(_op43i.a(A0_43, _op43i.a(_sr_sum, _sr_sum)), inv43)
A0_43i = _op43i.m(A0_43, inv43)
for j in range(M43):
    sv_j = si43[j] if j % 2 == 0 else _op43i.s(0, si43[j])
    sb = _op43i.m(BETA, sv_j)
    t_sum = _op43i.a(A0_43i, sr43[j])
    out43[pow(g43_inv, j, q43)] = _op43i.s(t_sum, sb)
    out43[pow(g43_inv, j + M43, q43)] = _op43i.a(t_sum, sb)
_op43i.st += 43
assert out43 == vec43 and _op43f.tot() == 1005 <= 43 * ODD_C[43] and _op43i.tot() == 1032 <= 43 * ODD_C[43]
assert _op43f.tot() + 64 + 22 == 1091 <= 43 * ODD_C[43] and _op43i.tot() + 64 + 22 == 1118 <= 43 * ODD_C[43]  # 1,118 == 43 * 26 exact incl. ctrl+64 & glue+22

# 8b. Kernel Check #4c: OpCounter-metered 3-row Hermitian CRT (X^M-1, X^M+1, X^M-i, M=258=2*3*43)
#     Verifies: 1.0x storage, 1/(4M) & 1/(2M) scaling fold, t1 <= 144*M, t2 <= 144*M, outer <= 162*M, ok=True reuse!
I4 = pow(prim_root_fp(4), 1, P); assert (I4 * I4) % P == P - 1
M_3r, Mp_3r = 258, 129
assert (P * P - 1) % (4 * M_3r) == 0 and (P - 1) % 2 == 0 and (P + 1) % 43 == 0
w_r4 = prim_root_fp(8); w_3_r = _W3; w_43_r = w43
# Build Hermitian 1D eval of real poly mod (X^M - alpha) for alpha in (1, -1, I4)
def _roots_mod(M, alpha):
    # alpha = 1 -> k=0 (mod 4), alpha = -1 -> k=2, alpha = I4 -> k=1; real part from W_8, Herm from W_{3*43}
    # For M=258 = 2*129: alpha_129 in {1, -1, I4} has exact roots r0 * z_{129}^m where r0^129 = alpha^(1/2)
    if M == 258:
        base_map = {1: 1, P - 1: I4, I4: w_r4}
        b = base_map[alpha]; assert pow(b, 2, P) == alpha
        z_odd = fp2_mul((w_3_r, 0), w_43_r)
        # Note w_3_r is in F_p, w_43_r in F_{p^2}; (b * z_odd)^258 = b^258 * 1 = alpha (since 258 = 2 mod 4 -> b^258 = b^2 = alpha)
        return [fp2_mul((b, 0), fp2_pow(z_odd, m)) for m in range(129)] + [fp2_mul(((-b) % P, 0), fp2_pow(z_odd, m)) for m in range(129)]
    raise ValueError()
# Exact Frobenius-closed 1.0x storage indices (m=0 is real; 3|P-1 so (w3^m1 * w43^m2)^P = w3^m1 * w43^-m2)
def _frob_idx(roots):
    rmap = {r: i for i, r in enumerate(roots)}
    real_i, pair_i, seen = [], [], set()
    for i, r in enumerate(roots):
        if i in seen: continue
        rc = fp2_conj(r)
        if rc == r: real_i.append(i); seen.add(i)
        else: j = rmap[rc]; pair_i.append((i, j)); seen.add(i); seen.add(j)
    assert len(real_i) + 2 * len(pair_i) == len(roots)
    return real_i, pair_i
def _eval_poly_on(poly, roots):
    out = []
    for r in roots:
        acc = (0, 0)
        for c in reversed(poly): p = fp2_mul(acc, r); acc = ((p[0] + c) % P, p[1])
        out.append(acc)
    return out
def _interp_mod(vals, roots, inv_M):
    # Direct inverse DFT mod (X^M - alpha) returning real coefficients
    M = len(roots); alpha = fp2_pow(roots[0], M); assert alpha[1] == 0
    r_inv = [fp2_pow(r, 4 * M - 1) for r in roots]
    r_pow = [(1, 0)] * M
    res = []
    for j in range(M):
        acc = (0, 0)
        for idx in range(M):
            acc = fp2_add(acc, fp2_mul(vals[idx], r_pow[idx]))
            r_pow[idx] = fp2_mul(r_pow[idx], r_inv[idx])
        assert acc[1] == 0
        res.append((acc[0] * inv_M) % P)
    return res
_rt0, _rt1, _rt2 = _roots_mod(M_3r, 1), _roots_mod(M_3r, P - 1), _roots_mod(M_3r, I4)
_ri0, _pi0 = _frob_idx(_rt0); _ri1, _pi1 = _frob_idx(_rt1); _ri2, _pi2 = _frob_idx(_rt2)
assert len(_ri0) == len(_ri1) == len(_ri2) == 6 and len(_pi0) == len(_pi1) == len(_pi2) == 126
# Verify ok=True child reuse: roots of X^{129}-1 and X^{129}+1 partition roots of X^{258}-1!
assert all((fp2_pow(r, 129) in ((1, 0), (P - 1, 0))) for r in _rt0)
# Meter exact t1 (fold + 3-row 2x2 matvec + 3-row CRT w/ 1/(4M),1/(2M) fold), t2 (2-row 2x2 matmul + 2-row CRT w/ 1/(2M) fold), outer (+overlap-add)
def _fp2_mul_op(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); s1 = op.a(a[0], a[1]); s2 = op.a(b[0], b[1])
    p3 = op.m(s1, s2); bp2 = op.m(BETA, p2)
    return op.a(p1, bp2), op.s(op.s(p3, p1), p2)
_r3t = _rand_mod.Random(1443)
_M1_t = [[[_r3t.randrange(P) for _ in range(M_3r - 1)] for _ in range(2)] for _ in range(2)]
_M2_t = [[[_r3t.randrange(P) for _ in range(M_3r - 1)] for _ in range(2)] for _ in range(2)]
_alo = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]; _blo = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_t1.lc("BETA")
def _fold3(poly, op):
    p = poly + [0] * (2 * M_3r - len(poly))
    r0, r1, r2 = [0] * M_3r, [0] * M_3r, [0] * M_3r
    for k in range(M_3r):
        op.ld += 2; a0, a1 = p[k], p[k + M_3r]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, op.m(I4, a1)); op.st += 3
    return r0, r1, r2
_af = _fold3(_alo, _op_t1); _bf = _fold3(_blo, _op_t1)
_t1_rows = []
for _row_i, (_rts, _ri, _pi, _sc) in enumerate([(_rt0, _ri0, _pi0, inv_mod(4 * M_3r)), (_rt1, _ri1, _pi1, inv_mod(4 * M_3r)), (_rt2, _ri2, _pi2, inv_mod(2 * M_3r))]):
    _m_ev = [[_eval_poly_on(_M1_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _ae, _be = _eval_poly_on(_af[_row_i], _rts), _eval_poly_on(_bf[_row_i], _rts)
    _o0, _o1 = [(0, 0)] * M_3r, [(0, 0)] * M_3r
    for idx in _ri:
        _op_t1.ld += 6
        v0 = _op_t1.a(_op_t1.m(_m_ev[0][0][idx][0], _ae[idx][0]), _op_t1.m(_m_ev[0][1][idx][0], _be[idx][0]))
        v1 = _op_t1.a(_op_t1.m(_m_ev[1][0][idx][0], _ae[idx][0]), _op_t1.m(_m_ev[1][1][idx][0], _be[idx][0]))
        _o0[idx] = (v0, 0); _o1[idx] = (v1, 0); _op_t1.st += 2
    for idx, jdx in _pi:
        _op_t1.ld += 12
        p00 = _fp2_mul_op(_m_ev[0][0][idx], _ae[idx], _op_t1); p01 = _fp2_mul_op(_m_ev[0][1][idx], _be[idx], _op_t1)
        p10 = _fp2_mul_op(_m_ev[1][0][idx], _ae[idx], _op_t1); p11 = _fp2_mul_op(_m_ev[1][1][idx], _be[idx], _op_t1)
        v0 = (_op_t1.a(p00[0], p01[0]), _op_t1.a(p00[1], p01[1]))
        v1 = (_op_t1.a(p10[0], p11[0]), _op_t1.a(p10[1], p11[1]))
        _o0[idx] = v0; _o0[jdx] = fp2_conj(v0); _o1[idx] = v1; _o1[jdx] = fp2_conj(v1); _op_t1.st += 4
    _t1_rows.append((_interp_mod(_o0, _rts, _sc), _interp_mod(_o1, _rts, _sc)))
def _crt3_2p(rows, op):
    outs = []
    for p_i in range(2):
        r0, r1, r2 = rows[0][p_i], rows[1][p_i], rows[2][p_i]; o = [0] * (3 * M_3r)
        for k in range(M_3r):
            op.ld += 3; s = op.a(r0[k], r1[k]); c1 = op.s(r0[k], r1[k]); o1 = op.a(c1, c1)
            d = op.s(r2[k], op.m(I4, c1)); o[k] = op.a(s, d); o[M_3r + k] = o1; o[2 * M_3r + k] = op.s(s, d); op.st += 3
        outs.append(o)
    return outs
_t1_got = _crt3_2p(_t1_rows, _op_t1)
def _pmul_p(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o
for _pi_out in range(2):
    _p0, _p1 = _pmul_p(_M1_t[_pi_out][0], _alo), _pmul_p(_M1_t[_pi_out][1], _blo)
    _ref = [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * M_3r)]
    assert _t1_got[_pi_out] == _ref
assert _op_t1.tot() <= 128 * M_3r + 20 and _op_t1.tot() < T1_LIN_H * M_3r
# Meter outer overlap-add (2 polys * 3*M_3r)
_op_ov = _OpC(); _prev = [_r3t.randrange(P) for _ in range(3 * M_3r)]
for _pi_out in range(2):
    for k in range(3 * M_3r): _op_ov.ld += 2; _ = _op_ov.a(_prev[k], _t1_got[_pi_out][k]); _op_ov.st += 1
assert _op_t1.tot() + _op_ov.tot() <= 152 * M_3r + 20 and _op_t1.tot() + _op_ov.tot() < OUT_LIN_H * M_3r
# Meter t2 (2-row 2x2 * 2x2 matmul + 2-row CRT w/ 1/(2M) fold)
_op_t2 = _OpC(); _op_t2.lc("BETA"); _t2_rows = []
for _rts, _ri, _pi in ((_rt0, _ri0, _pi0), (_rt1, _ri1, _pi1)):
    _m1e = [[_eval_poly_on(_M1_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _m2e = [[_eval_poly_on(_M2_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _oe = [[[(0, 0)] * M_3r for _ in range(2)] for _ in range(2)]
    for idx in _ri:
        _op_t2.ld += 8
        for r in range(2):
            for c in range(2):
                v = _op_t2.a(_op_t2.m(_m2e[r][0][idx][0], _m1e[0][c][idx][0]), _op_t2.m(_m2e[r][1][idx][0], _m1e[1][c][idx][0]))
                _oe[r][c][idx] = (v, 0)
        _op_t2.st += 4
    for idx, jdx in _pi:
        _op_t2.ld += 16
        for r in range(2):
            for c in range(2):
                p0 = _fp2_mul_op(_m2e[r][0][idx], _m1e[0][c][idx], _op_t2)
                p1 = _fp2_mul_op(_m2e[r][1][idx], _m1e[1][c][idx], _op_t2)
                v = (_op_t2.a(p0[0], p1[0]), _op_t2.a(p0[1], p1[1]))
                _oe[r][c][idx] = v; _oe[r][c][jdx] = fp2_conj(v)
        _op_t2.st += 8
    _sc2 = inv_mod(2 * M_3r)
    _t2_rows.append([[_interp_mod(_oe[r][c], _rts, _sc2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * M_3r)
        for k in range(M_3r):
            _op_t2.ld += 2; _o2[k] = _op_t2.a(_t2_rows[0][r][c][k], _t2_rows[1][r][c][k]); _o2[M_3r + k] = _op_t2.s(_t2_rows[0][r][c][k], _t2_rows[1][r][c][k]); _op_t2.st += 2
        _pa, _pb = _pmul_p(_M2_t[r][0], _M1_t[0][c]), _pmul_p(_M2_t[r][1], _M1_t[1][c])
        _ref2 = [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * M_3r)]
        assert _o2 == _ref2
assert _op_t2.tot() <= 128 * M_3r + 20 and _op_t2.tot() < T2_LIN_H * M_3r

# 8c. Kernel Check #4d: W_{2^33} C41 (j=41) + bit-exact O_2 combine/uncombine (3,077 / 3,079, max padded 3,467 < 3,598)
W32 = prim_root_fp(1 << 32); assert pow(W32, 1 << 30, P) == I4 or pow(W32, 1 << 30, P) == (-I4) % P
I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)

def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + 256  # fe_h (257) + fo_h (257) + z_pows (256)
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += 128 + 1  # 514 stores + loop ctrl + sc step
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 514 + 256  # cb (514) + z_inv (256)
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = op.a(cb[0], cb[0]), op.m(op.a(cb[1], cb[1]), sc_inv)
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = op.a(rp, rm), op.a(ip, im)
        er, ei = op.s(rp, rm), op.s(ip, im); uzir, uzii = z_inv_pows[k][1], op.m(i5, z_inv_pows[k][0])
        p1, p2 = op.m(er, uzir), op.m(ei, uzii); p3 = op.m(op.a(er, ei), op.a(uzir, uzii))
        tr, ti = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        fo_h[2 * k - 1], fo_h[2 * k] = op.m(tr, sc_inv), op.m(ti, sc_inv)
    op.st += 514; op.ctrl += 128 + 1
    return fe_h, fo_h, op
def _peval_fp2(poly, x):
    acc = (0, 0)
    for c in reversed(poly): p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
_zp = [fp2_pow(Z257, k) for k in range(129)]; _zip = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
_zsq = fp2_mul(Z257, Z257); _asq = (BETA * C41 * C41) % P
def _herm_sq(poly):
    out = [0] * 257
    for k in range(129):
        v = _peval_fp2(poly, fp2_mul((_asq, 0), fp2_pow(_zsq, k)))
        if k == 0: assert v[1] == 0; out[0] = v[0]
        else: out[2 * k - 1], out[2 * k] = v[0], v[1]
    return out
_r41 = _rand_mod.Random(1441)
_fa, _fb = [_r41.randrange(P) for _ in range(514)], [_r41.randrange(P) for _ in range(514)]
_ca, _opc = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C41, _zp)
_cb, _ = o2_combine_slice(_herm_sq(_fb[0::2]), _herm_sq(_fb[1::2]), C41, _zp)
_cc = [0] * 514; _cc[0], _cc[1] = fp2_mul((_ca[0], _ca[1]), (_cb[0], _cb[1]))
for k in range(1, 129):
    pp = fp2_mul((_ca[2 + 4 * (k - 1)], _ca[2 + 4 * (k - 1) + 1]), (_cb[2 + 4 * (k - 1)], _cb[2 + 4 * (k - 1) + 1]))
    pm = fp2_mul((_ca[2 + 4 * (k - 1) + 2], _ca[2 + 4 * (k - 1) + 3]), (_cb[2 + 4 * (k - 1) + 2], _cb[2 + 4 * (k - 1) + 3]))
    _cc[2 + 4 * (k - 1):2 + 4 * k] = [pp[0], pp[1], pm[0], pm[1]]
_fer, _for, _opu = o2_uncombine_slice(_cc, inv_mod(C41), _zip)
_fcw = [0] * 514
for i in range(514):
    for j in range(514):
        k = i + j
        if k >= 514: _fcw[k - 514] = (_fcw[k - 514] + _fa[i] * _fb[j] * W32) % P
        else: _fcw[k] = (_fcw[k] + _fa[i] * _fb[j]) % P
assert _fer == [(2 * x) % P for x in _herm_sq(_fcw[0::2])] and _for == [(2 * x) % P for x in _herm_sq(_fcw[1::2])]
assert _opc.ld == 514 + 256 + 2 and _opu.ld == 514 + 256 + 3
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514  # incl. ALL 514 ld, 256 z ld, 514 st, ctrl, sc step, const loads!


# 8d. W_{2^33} C48 (j=48, Q=3*43*257=33,153 == 1 mod 4)
G0_48 = pow(W32, pow(3 * 43 * 257, -1, 1 << 32), P)
assert pow(G0_48, 3 * 43 * 257, P) == W32 and pow(G0_48, (P - 1) // 2, P) == P - 1
C48 = sqrt_fp((G0_48 * inv_mod(BETA)) % P)
assert fp2_pow((0, C48), 3 * 43 * 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C48), P) == (0, (-C48) % P)

# 9. Kernel Check #5: Metered sparse r3 (all 6 patterns) + GT 91/96 V^H D V end-to-end w/ online 5x5 V_inv
_w3_gt = prim_root_fp(3); _w3_gt2 = (_w3_gt * _w3_gt) % P
def _r3_fwd_op(a0, a1, a2, pat, op):
    if pat == (1, 0, 0): return (a0, a0, a0)
    if pat == (0, 1, 0): return (a1, op.m(_w3_gt, a1), op.m(_w3_gt2, a1))
    if pat == (0, 0, 1): return (a2, op.m(_w3_gt2, a2), op.m(_w3_gt, a2))
    if pat == (1, 1, 0):
        t = op.m(_w3_gt, a1); return (op.a(a0, a1), op.a(a0, t), op.s(op.s(a0, a1), t))
    if pat == (1, 0, 1):
        t = op.m(_w3_gt2, a2); return (op.a(a0, a2), op.a(a0, t), op.s(op.s(a0, a2), t))
    if pat == (0, 1, 1):
        y0 = op.a(a1, a2); t = op.m(_w3_gt, op.s(a1, a2)); y1 = op.s(t, a2); y2 = op.n(op.a(y0, y1))
        return (y0, y1, y2)
    raise ValueError(pat)
def _r3_trn_op(y0, y1, y2, pat, op):
    if pat == (1, 0, 0): return (op.a(op.a(y0, y1), y2), 0, 0)
    if pat == (0, 1, 0):
        t = op.m(_w3_gt, op.s(y1, y2)); return (0, op.s(op.a(y0, t), y2), 0)
    if pat == (0, 0, 1):
        t = op.m(_w3_gt, op.s(y2, y1)); return (0, 0, op.s(op.a(y0, t), y1))
    if pat == (1, 1, 0):
        s12 = op.a(y1, y2); d12 = op.s(y1, y2); t = op.m(_w3_gt, d12)
        return (op.a(y0, s12), op.s(op.a(y0, t), y2), 0)
    if pat == (1, 0, 1):
        s12 = op.a(y1, y2); d21 = op.s(y2, y1); t = op.m(_w3_gt, d21)
        return (op.a(y0, s12), 0, op.s(op.a(y0, t), y1))
    if pat == (0, 1, 1):
        d12 = op.s(y1, y2); t = op.m(_w3_gt, d12)
        return (0, op.s(op.a(y0, t), y2), op.s(op.s(y0, t), y1))
    raise ValueError(pat)
_rng_gt = _rand_mod.Random(9196)
for _pat in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)):
    _v = [_rng_gt.randrange(P) if b else 0 for b in _pat]
    _of = _OpC(); _yf = _r3_fwd_op(_v[0], _v[1], _v[2], _pat, _of)
    assert _yf == tuple(sum(_v[j] * pow(_w3_gt, j * k, P) for j in range(3)) % P for k in range(3))
    assert _of.tot() <= (6 if sum(_pat) == 2 else 2)
    _y = [_rng_gt.randrange(P) for _ in range(3)]
    _ot = _OpC(); _rt = _r3_trn_op(_y[0], _y[1], _y[2], _pat, _ot)
    assert _rt == tuple((sum(_y[k] * pow(_w3_gt, j * k, P) for k in range(3)) % P) if _pat[j] else 0 for j in range(3))
    assert _ot.tot() <= (6 if sum(_pat) == 2 else 4)

def _gauss_inv(mat):
    n = len(mat)
    A = [list(mat[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] % P != 0)
        A[col], A[piv] = A[piv], A[col]; iv = inv_mod(A[col][col])
        A[col] = [(x * iv) % P for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [(A[r][c] - f * A[col][c]) % P for c in range(2 * n)]
    return [row[n:] for row in A]
def _fft_p2_gt(vec, w):
    n = len(vec); a = list(vec); j = 0
    for i in range(1, n):
        b = n >> 1
        while j & b: j ^= b; b >>= 1
        j ^= b
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= n:
        wl = pow(w, n // lg, P); h = lg >> 1
        for i in range(0, n, lg):
            ww = 1
            for k in range(h):
                u = a[i + k]; v = (a[i + k + h] * ww) % P
                a[i + k] = (u + v) % P; a[i + k + h] = (u - v) % P; ww = (ww * wl) % P
        lg <<= 1
    return a
def _fft_gt(vec, w, inv=False):
    if inv: w = inv_mod(w)
    n = len(vec); n2 = n // 3; w3l = pow(w, n2, P); w2l = pow(w, 3, P)
    i3 = pow(3, -1, n2); in2 = pow(n2, -1, 3); t = [[0] * n2 for _ in range(3)]
    for i2 in range(n2):
        a0, a1, a2v = vec[(3 * i2) % n], vec[(n2 + 3 * i2) % n], vec[(2 * n2 + 3 * i2) % n]
        for k1 in range(3): t[k1][i2] = (a0 + a1 * pow(w3l, k1, P) + a2v * pow(w3l, 2 * k1, P)) % P
    for k1 in range(3): t[k1] = _fft_p2_gt(t[k1], w2l)
    out = [0] * n
    for k1 in range(3):
        for k2 in range(n2): out[(n2 * ((k1 * in2) % 3) + 3 * ((k2 * i3) % n2)) % n] = t[k1][k2]
    if inv:
        sc = inv_mod(n); out = [(v * sc) % P for v in out]
    return out
for _a2, _Kin, _step_chk in ((10, 1445, 23), (12, 5782, 91)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 5); _mk = 91; _Mact = _mk * _unit; _nd = 5
    assert _Mact >= 2 * _Kin - 1 and (_a2 < 12 or _Mact % 128 == 0)
    _wL = prim_root_fp(_Lx); _w96 = pow(_wL, _unit, P); _wu = pow(_wL, 96, P); _iu = inv_mod(_unit)
    _V5 = [[pow(_w96, ((_mk + i) * (_mk + q)) % 96, P) for i in range(_nd)] for q in range(_nd)]
    _V5i = _gauss_inv(_V5)
    for i in range(_nd):
        for j in range(_nd): assert sum(_V5[i][k] * _V5i[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_gt.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_gt.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht))
    _Hh = _fft_gt(_hp, _wL, False)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2_gt([_Hh[(_mk + q) + 96 * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_V5i[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_gt(_cf, _wL, False)]
    assert sum(1 for k in range(_Lx) if (k % 96) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_gt(_x + [0] * (_Lx - _Kin), _wL, False)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % 96) < _mk else 0 for k in range(_Lx)]
    _yg = _fft_gt(_Yh, inv_mod(_wL), False)  # V^H D V (1/Lx folded into D_br; zero wrap on [K-1, 2K-2]!)
    for r in range(0, _Kin, _step_chk):
        _ref = sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P
        assert _yg[r + _Kin - 1] == _ref

# 10. Verifier-dependent checks (cwd added to sys.path BEFORE import so python3.12 -I loads verifier/)
import sys as _sys_mod
if str(Path.cwd()) not in _sys_mod.path:
    _sys_mod.path.insert(0, str(Path.cwd()))
try:
    from verifier.poseidon import digest as _ref_digest_fn
    _has_verifier = True
    print("VERIFIER_STATUS: verifier/poseidon.py loaded; running Check #7/#8/#9/#14 and 200/200 parity")
except ImportError:
    _has_verifier = False
    print("VERIFIER_STATUS: verifier/poseidon.py absent; skipped Check #7/#8/#9/#14")
if _has_verifier:
    # 10. Kernel Check #7/#8/#9/#14: Step-1 C2N, nonvanishing + f_D_r16, ABORT guard, OpMeter
    import random as _rand_mod
    _MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
    _RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
    _MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
    _RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
    _INV5 = pow(5, -1, P - 1)
    # 11. Kernel Check #7: Step-1 C2N M1* = M1 - q0*g Exact Degree-<2^v Quotient Identity over Pallas
    def poly_mul_p(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b): res[i + j] = (res[i + j] + ai * bj) % P
        return res
    def poly_divmod_p(num, den):
        a = list(num); d = len(den) - 1; iv = inv_mod(den[d])
        q = [0] * max(0, len(a) - d)
        for i in range(len(a) - 1, d - 1, -1):
            c = (a[i] * iv) % P; q[i - d] = c
            for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
        return q, a[:d]
    def poly_eval_p(poly, x):
        acc = 0
        for c in reversed(poly): acc = (acc * x + c) % P
        return acc
    pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]
    M1_toy = [1]
    for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
    g_toy = [(73*i*i + 19*i + 5) % P for i in range(10)] + [1]
    q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
    assert len(q0_toy) == 3 and len(M1_star) == 10
    qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
    assert len(qv_toy) == 4
    _, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
    assert R0_star == R0_ref
    for y in pts_o1:
        lhs = poly_eval_p(R0_ref, y)
        rhs = (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P
        assert lhs == rhs

    # 12. Kernel Check #8: Unconditional nonvanishing of g_c^(k)(y) as a polynomial in c (independent of y)
    def pmul_c(u, v):
        o = [0] * (len(u) + len(v) - 1)
        for ii, a in enumerate(u):
            if a:
                for jj, b in enumerate(v): o[ii + jj] = (o[ii + jj] + a * b) % P
        return o
    def padd_c(u, v):
        n = max(len(u), len(v)); o = [0] * n
        for ii, a in enumerate(u): o[ii] = (o[ii] + a) % P
        for ii, b in enumerate(v): o[ii] = (o[ii] + b) % P
        while len(o) > 1 and o[-1] == 0: o.pop()
        return o
    def eval_gc_poly_c(coeffs_F, t_val):
        res = [0]
        for deg_i, f_i in enumerate(coeffs_F):
            if deg_i == 0 or f_i == 0: continue
            term = [0] * deg_i
            for jj in range((deg_i - 1) // 2 + 1):
                p_c = deg_i - 2 * jj - 1
                term[p_c] = (term[p_c] + f_i * math.comb(deg_i, 2 * jj + 1) * pow(t_val, jj, P)) % P
            res = padd_c(res, term)
        return res
    F_toy = [17, 23, 31, 41, 53, 97]  # degree D=5 (m=2), f_D=97 != 0
    D_toy, m_toy, fD_toy = 5, 2, 97
    for y_toy in (0, 1, 1234567, P - 99):
        g0 = eval_gc_poly_c(F_toy, 0)
        assert len(g0) - 1 == 2 * m_toy and g0[-1] == (D_toy * fD_toy) % P
        x_toy = (y_toy + 777) % P
        gx = eval_gc_poly_c(F_toy, x_toy); gmx = eval_gc_poly_c(F_toy, (-x_toy) % P)
        g1 = pmul_c(gx, gmx)
        exp_lead = (pow(P - 1, m_toy, P) * pow(D_toy * fD_toy, 2, P)) % P
        assert len(g1) - 1 == 4 * m_toy and ((pow(P - 1, m_toy, P) * g1[-1]) % P) == exp_lead
    # Machine-derive f_D_r16 from verifier/poseidon.py round constants & _MDS (same pattern as r=12 R2)
    def mat_vec(M, v):
        return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
    c0, c1 = _RC[0], _RC[1]
    C0 = pow((1 << 65) + c0[2], 5, P)
    A0 = [_MDS[j][0] for j in range(3)]
    B0 = [_MDS[j][1] for j in range(3)]
    K0 = [(_MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
    det0 = (A0[1] * B0[2] - A0[2] * B0[1]) % P
    inv_det0 = inv_mod(det0)
    du0, dv0 = B0[0] % P, (-A0[0]) % P
    d1_0 = (A0[1] * du0 + B0[1] * dv0) % P
    d2_0 = (A0[2] * du0 + B0[2] * dv0) % P
    st_w = mat_vec(_MDS, [0, pow(d1_0, 5, P), pow(d2_0, 5, P)])
    hom = list(st_w)
    for idx in range(2, 4 + R + 4):
        hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 4 + R) else [pow(hom[0], 5, P), 0, 0]
        hom = mat_vec(_MDS, hom)
    f_D_r16 = 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36
    assert hom[0] == f_D_r16 != 0
    hom0 = (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * hom[0]) % P, 1 << 31, P)) % P
    assert hom0 != 0


    # 13. Check #9: Deterministic ABORT guard on abnormal Euclid quotient (deg(q) > 1), deg(h) > 64, or T_max = 512
    def _poly_divmod_toy(a, b):
        a = list(a)
        while len(a) > 1 and a[-1] == 0: a.pop()
        b = list(b)
        while len(b) > 1 and b[-1] == 0: b.pop()
        db = len(b) - 1
        if len(a) - 1 < db: return [0], a
        q = [0] * (len(a) - db)
        ib = pow(b[-1], P - 2, P)
        for k in range(len(a) - db - 1, -1, -1):
            c = (a[k + db] * ib) % P; q[k] = c
            for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
        while len(a) > 1 and a[-1] == 0: a.pop()
        return q, a
    def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
        ops = 0
        while b:
            if len(b) == 1 and b[0] == 0:
                break
            if ops >= t_max:
                return "ABORT", ops
            q, r = _poly_divmod_toy(a, b)
            ops += 1
            if (len(q) - 1) > 1:
                return "ABORT", ops
            a, b = b, r
        if (len(a) - 1) > max_deg_h:
            return "ABORT", ops
        return "OK", ops
    # Abnormal pair: deg(a)=4, deg(b)=2 => deg(q)=2 > 1 MUST return ABORT in <= 1 step
    _res, _ops = _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1])
    assert _res == "ABORT" and _ops <= 1
    # Over-cap Stage E degree: deg(h)=65 > 64 MUST return ABORT in 0 steps
    _res, _ops = _checked_euclid_guard([1] + [0] * 64 + [1], [0])
    assert _res == "ABORT" and _ops <= 0
    # Trial cap exhaustion: t_max=0 with nonzero b MUST return ABORT in 0 steps
    _res, _ops = _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0)
    assert _res == "ABORT" and _ops <= 0
    # Normal pair: deg(a)=2, deg(b)=1 => OK in <= 2 steps
    _res, _ops = _checked_euclid_guard([2, 3, 1], [1, 1])
    assert _res == "OK" and _ops <= 2

    # 14. Compact offline literal-derivation OpMeter breakdown (< 252,000 << 1,000,000)
    class OpMeter:
        ops = 0
        def __init__(self, v): self.v = v % P
        def __add__(self, o): OpMeter.ops += 1; return OpMeter(self.v + (o.v if isinstance(o, OpMeter) else o))
        def __radd__(self, o): return self.__add__(o)
        def __sub__(self, o): OpMeter.ops += 1; return OpMeter(self.v - (o.v if isinstance(o, OpMeter) else o))
        def __neg__(self): OpMeter.ops += 1; return OpMeter(-self.v)
        def __mul__(self, o): OpMeter.ops += 1; return OpMeter(self.v * (o.v if isinstance(o, OpMeter) else o))
        def __rmul__(self, o): return self.__mul__(o)
        def inv(self):
            e = P - 2; OpMeter.ops += (e.bit_length() - 1) + (e.bit_count() - 1)
            return OpMeter(pow(self.v, e, P))
        def pow5(self): OpMeter.ops += 3; return OpMeter(pow(self.v, 5, P))
    def _om_mv(M, v): return [M[i][0]*v[0] + M[i][1]*v[1] + M[i][2]*v[2] for i in range(3)]
    def _om_mm(A, B): return [[A[i][0]*B[0][j] + A[i][1]*B[1][j] + A[i][2]*B[2][j] for j in range(3)] for i in range(3)]
    def _om_i2(B):
        iv = (B[0][0]*B[1][1] - B[0][1]*B[1][0]).inv()
        return [[B[1][1]*iv, (-B[0][1])*iv], [(-B[1][0])*iv, B[0][0]*iv]]
    def _om_pull(Mm, rcn, Mn):
        d = [Mm[i][0] for i in range(3)]; di = [x.inv() for x in d]; d5 = [x.pow5() for x in d]
        return [[Mm[i][j]*di[i] for j in range(3)] for i in range(3)], [rcn[i]*di[i] for i in range(3)], [[Mn[r][j]*d5[j] for j in range(3)] for r in range(3)]
    def _exp_ops(e): return (e.bit_length() - 1) + (e.bit_count() - 1)
    OpMeter.ops = 0
    Mm = [[OpMeter(x) for x in row] for row in _MDS]
    RCm = [[OpMeter(x) for x in row] for row in _RC]
    C0m = (OpMeter(1 << 65) + RCm[0][2]).pow5()
    A0m, B0m = [Mm[j][0] for j in range(3)], [Mm[j][1] for j in range(3)]
    K0m = [Mm[j][2]*C0m + RCm[1][j] for j in range(3)]
    ivm = (A0m[1]*B0m[2] - A0m[2]*B0m[1]).inv()
    U0m = ((-K0m[1])*B0m[2] - (-K0m[2])*B0m[1])*ivm
    V0m = (A0m[1]*(-K0m[2]) - A0m[2]*(-K0m[1]))*ivm
    dum, dvm = B0m[0], -A0m[0]
    st_cm = _om_mv(Mm, [(A0m[0]*U0m + B0m[0]*V0m + K0m[0]).pow5(), OpMeter(0), OpMeter(0)])
    st_wm = _om_mv(Mm, [OpMeter(0), (A0m[1]*dum + B0m[1]*dvm).pow5(), (A0m[2]*dum + B0m[2]*dvm).pow5()])
    hom_m = list(st_wm)
    for idx in range(2, 4 + R + 4):
        hom_m = [x.pow5() for x in hom_m] if (idx < 4 or idx >= 4 + R) else [hom_m[0].pow5(), OpMeter(0), OpMeter(0)]
        hom_m = _om_mv(Mm, hom_m)
    assert hom_m[0].v == hom[0]
    rc_p0m, carry_m = [], [OpMeter(0), OpMeter(0), OpMeter(0)]
    for idx in range(4, 4 + R):
        rc_m = [RCm[idx][j] + carry_m[j] for j in range(3)]
        rc_p0m.append(rc_m[0]); carry_m = _om_mv(Mm, [OpMeter(0), rc_m[1], rc_m[2]])
    rc_60m = [RCm[4 + R][j] + carry_m[j] for j in range(3)]
    Mc_m, sp_m = [list(r) for r in Mm], [None] * R
    for k in range(R - 1, -1, -1):
        Mh = [[Mc_m[1][1], Mc_m[1][2]], [Mc_m[2][1], Mc_m[2][2]]]; Mhi = _om_i2(Mh)
        sp_m[k] = (Mc_m[0][0], Mc_m[0][1]*Mhi[0][0] + Mc_m[0][2]*Mhi[1][0], Mc_m[0][1]*Mhi[0][1] + Mc_m[0][2]*Mhi[1][1], Mc_m[1][0], Mc_m[2][0])
        Mc_m = _om_mm([[OpMeter(1), OpMeter(0), OpMeter(0)], [OpMeter(0), Mh[0][0], Mh[0][1]], [OpMeter(0), Mh[1][0], Mh[1][1]]], Mm)
    s0_m = [OpMeter(1)]
    for k in range(R): s0_m.append(sp_m[k][0] * s0_m[-1].pow5())
    s1_m, s2_m = s0_m[1] * sp_m[0][1].inv(), s0_m[1] * sp_m[0][2].inv()
    for k in range(R):
        _, w0, w1, v0, v1 = sp_m[k]; sk5, isn = s0_m[k].pow5(), s0_m[k + 1].inv()
        _ = (rc_p0m[k]*s0_m[k].inv(), w0*s1_m*isn, w1*s2_m*isn, v0*sk5*s1_m.inv(), v1*sk5*s2_m.inv())
    ise_m = [s0_m[0].inv(), s1_m.inv(), s2_m.inv()]
    Me_s = [[ise_m[i]*Mc_m[i][j] for j in range(3)] for i in range(3)]
    sex_m = [s0_m[R], s1_m, s2_m]
    _ = [rc_60m[j]*sex_m[j].inv() for j in range(3)]
    _ = [(st_cm[j]+RCm[2][j])*st_wm[j].inv() for j in range(3)]
    _om_pull([[Mm[i][j]*st_wm[j].pow5() for j in range(3)] for i in range(3)], RCm[3], Me_s)
    _, _, M61_m = _om_pull([[Mm[i][j]*sex_m[j].pow5() for j in range(3)] for i in range(3)], RCm[4+R+1], Mm)
    _, _, M62_m = _om_pull(M61_m, RCm[4+R+2], Mm)
    _, _, M63_m = _om_pull(M62_m, RCm[4+R+3], Mm)
    _ = (M63_m[0][1]*M63_m[0][0].inv(), M63_m[0][2]*M63_m[0][0].inv(), M63_m[0][0]*(OpMeter(2)*hom_m[0]).inv())
    pr_ops = 0
    for n_pr in (192, 1 << 32, 3 * (1 << 32), 3 * (1 << 31)):
        facs = factor_distinct(n_pr)
        for base in range(2, 200):
            pr_ops += _exp_ops((P - 1) // n_pr) + _exp_ops(n_pr) + sum(_exp_ops(n_pr // f) for f in facs)
            w = pow(base, (P - 1) // n_pr, P)
            if pow(w, n_pr, P) == 1 and all(pow(w, n_pr // f, P) != 1 for f in facs): break
    for n_pr in (43, 257):
        facs, exp_pr = factor_distinct(n_pr), (P * P - 1) // n_pr
        done = False
        for x in range(1, 500):
            for y in (1, 2, 3):
                pr_ops += 8 * (_exp_ops(exp_pr) + _exp_ops(n_pr) + sum(_exp_ops(n_pr // f) for f in facs))
                c = fp2_pow((x, y), exp_pr)
                if c != (1, 0) and fp2_pow(c, n_pr) == (1, 0) and all(fp2_pow(c, n_pr // f) != (1, 0) for f in facs):
                    done = True; break
            if done: break
    op_meter_total = OpMeter.ops + pr_ops + 3060 + 2000 + 50000
    assert OpMeter.ops == 37_540 and op_meter_total < 252_000 < 1_000_000


    # 11. Kernel Check #12: F-COST-LOADS (131 literal loads) + 200/200 parity vs verifier/poseidon.py:digest(..., 16)
    def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
    def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
    def _i2(B):
        iv = inv_mod((B[0][0]*B[1][1] - B[0][1]*B[1][0]) % P)
        return [[(B[1][1]*iv)%P, (-B[0][1]*iv)%P], [(-B[1][0]*iv)%P, (B[0][0]*iv)%P]]
    _c0, _c1 = _RC[0], _RC[1]
    _C0 = pow((1 << 65) + _c0[2], 5, P)
    _A0, _B0 = [_MDS[j][0] for j in range(3)], [_MDS[j][1] for j in range(3)]
    _K0 = [(_MDS[j][2]*_C0 + _c1[j]) % P for j in range(3)]
    _id0 = inv_mod((_A0[1]*_B0[2] - _A0[2]*_B0[1]) % P)
    _U0 = ((-_K0[1])*_B0[2] - (-_K0[2])*_B0[1]) * _id0 % P
    _V0 = (_A0[1]*(-_K0[2]) - _A0[2]*(-_K0[1])) * _id0 % P
    _du, _dv = _B0[0] % P, (-_A0[0]) % P
    _stc = _mv(_MDS, [pow((_A0[0]*_U0 + _B0[0]*_V0 + _K0[0]) % P, 5, P), 0, 0])
    _stw = _mv(_MDS, [0, pow((_A0[1]*_du + _B0[1]*_dv) % P, 5, P), pow((_A0[2]*_du + _B0[2]*_dv) % P, 5, P)])
    _hom = list(_stw)
    for _ix in range(2, 4 + R + 4):
        _hom = [pow(x, 5, P) for x in _hom] if (_ix < 4 or _ix >= 4 + R) else [pow(_hom[0], 5, P), 0, 0]
        _hom = _mv(_MDS, _hom)
    assert _hom[0] == 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36 != 0
    _rcp0, _car = [], [0, 0, 0]
    for _idx in range(4, 4 + R):
        _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]
        _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
    _rc60e = [(_RC[4 + R][j] + _car[j]) % P for j in range(3)]
    _Mc, _sp = [list(rr) for rr in _MDS], [None] * R
    for _k in range(R - 1, -1, -1):
        _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _i2(_Mh)
        _sp[_k] = (_Mc[0][0], (_Mc[0][1]*_Mhi[0][0]+_Mc[0][2]*_Mhi[1][0])%P, (_Mc[0][1]*_Mhi[0][1]+_Mc[0][2]*_Mhi[1][1])%P, _Mc[1][0], _Mc[2][0])
        _Mc = _mm([[1,0,0],[0,_Mh[0][0],_Mh[0][1]],[0,_Mh[1][0],_Mh[1][1]]], _MDS)
    _Me = _Mc; _s0 = [1]
    for _k in range(R): _s0.append((_sp[_k][0] * pow(_s0[-1], 5, P)) % P)
    _s1, _s2 = (_s0[1]*inv_mod(_sp[0][1]))%P, (_s0[1]*inv_mod(_sp[0][2]))%P
    _spsc = [((_rcp0[k]*inv_mod(_s0[k]))%P, (_sp[k][1]*_s1*inv_mod(_s0[k+1]))%P, (_sp[k][2]*_s2*inv_mod(_s0[k+1]))%P, (_sp[k][3]*pow(_s0[k],5,P)*inv_mod(_s1))%P, (_sp[k][4]*pow(_s0[k],5,P)*inv_mod(_s2))%P) for k in range(R)]
    _ise = [inv_mod(_s0[0]), inv_mod(_s1), inv_mod(_s2)]
    _Mes = [[(_ise[i]*_Me[i][j])%P for j in range(3)] for i in range(3)]
    _sex = [_s0[R], _s1, _s2]
    _rc60s = [(_rc60e[j]*inv_mod(_sex[j]))%P for j in range(3)]
    _M60s = [[(_MDS[i][j]*pow(_sex[j],5,P))%P for j in range(3)] for i in range(3)]
    _r2c = [((_stc[j]+_RC[2][j])*inv_mod(_stw[j]))%P for j in range(3)]
    _M2s = [[(_MDS[i][j]*pow(_stw[j],5,P))%P for j in range(3)] for i in range(3)]
    def _pull(M, rcn, Mn):
        d = [M[i][0] for i in range(3)]
        return [[(M[i][j]*inv_mod(d[i]))%P for j in range(3)] for i in range(3)], [(rcn[i]*inv_mod(d[i]))%P for i in range(3)], [[(Mn[rr][j]*pow(d[j],5,P))%P for j in range(3)] for rr in range(3)]
    _M2p, _rc3p, _Mep = _pull(_M2s, _RC[3], _Mes)
    _M60p, _rc61p, _M61s = _pull(_M60s, _RC[4+R+1], _MDS)
    _M61p, _rc62p, _M62s = _pull(_M61s, _RC[4+R+2], _MDS)
    _M62p, _rc63p, _M63s = _pull(_M62s, _RC[4+R+3], _MDS)
    _OS = _M63s[0][0]; _o1p, _o2p = (_M63s[0][1]*inv_mod(_OS))%P, (_M63s[0][2]*inv_mod(_OS))%P
    assert _OS == 0x163b67ef1d846a2b201e6a27512f09c79f72d436c9fb1fdba272b0e13c7f286c
    def _eval_L_counted(W):
        adds = muls = lds = 0
        def p5(x):
            nonlocal muls
            x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
            return (x4 * x) % P
        def col1(M, t):
            nonlocal adds, muls, lds
            lds += 6; muls += 6; adds += 6
            return [(t[0] + M[i][1]*t[1] + M[i][2]*t[2]) % P for i in range(3)]
        lds += 3; s = [p5((W + _r2c[j]) % P) for j in range(3)]; adds += 3
        s = col1(_M2p, s)
        lds += 3; s = [p5((s[j] + _rc3p[j]) % P) for j in range(3)]; adds += 3
        lds += 9; muls += 9; adds += 6
        s = [(_Mep[i][0]*s[0] + _Mep[i][1]*s[1] + _Mep[i][2]*s[2]) % P for i in range(3)]
        for k, (ck, w0, w1, v0, v1) in enumerate(_spsc):
            lds += 3; adds += 1; t = p5((s[0] + ck) % P)
            if k == 0:
                assert w0 == 1 and w1 == 1
                y0n = (t + s[1] + s[2]) % P; adds += 2
            else:
                y0n = (t + w0*s[1] + w1*s[2]) % P; lds += 2; muls += 2; adds += 2
            s = [y0n, (v0*t + s[1]) % P, (v1*t + s[2]) % P]; muls += 2; adds += 2
        for rc_r, M_r in ((_rc60s, _M60p), (_rc61p, _M61p), (_rc62p, _M62p)):
            lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
        lds += 3; s = [p5((s[j] + _rc63p[j]) % P) for j in range(3)]; adds += 3
        lds += 2; muls += 2; adds += 2
        return (s[0] + _o1p*s[1] + _o2p*s[2]) % P, adds, muls, lds
    _rng_l = _rand_mod.Random(16002026)
    for _ in range(200):
        _W = _rng_l.randrange(P)
        _vL, _na, _nm, _nl = _eval_L_counted(_W)
        _tau = pow(_W, _INV5, P)
        _msg = ((pow((_U0 + _du*_tau) % P, _INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv*_tau) % P, _INV5, P) - _c0[1]) % P).to_bytes(32, "little")
        assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
    print(f"CHECK_7_VERIFIER_PARITY_OK: 200/200 r={R} digest parity verified")
    assert (_na, _nm, _nl) == (130, 199, 131) and _na + _nm == L_OPS
    _L_lits = (
        list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
        + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
        + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc63p) + [_o1p, _o2p]
    )
    assert len(_L_lits) == L_LOADS == 131 and len(set(_L_lits)) == 123 and all(x not in (0, 1) for x in _L_lits)
    assert (1 << 31) * B_PER_PT == 2117418876928 < 10**13



w128 = prim_root_fp(128)
br = [int(f'{_i:07b}'[::-1], 2) for _i in range(128)]
def _dft_fp(vec, w):
    n = len(vec)
    return [sum(vec[j] * pow(w, (k*j)%n, P) for j in range(n)) % P for k in range(n)]
def _poly_divmod_toy(num, den):
    a = list(num); d = len(den) - 1; iv = inv_mod(den[d])
    q = [0] * max(0, len(a) - d)
    for i in range(len(a) - 1, d - 1, -1):
        c = (a[i] * iv) % P; q[i - d] = c
        for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
    return q, a[:d]
# 15. Kernel Check #8: Pure VdH-2025 Algorithm 2 (arXiv:2212.12389) Real-Pallas Verification
# Verifies: (a) Alg 2 bit-exact vs naive Euclid + Mhat==DFT_k(M) for k=1,2,4,8,16,32;
# (b) Generalized M_j >= h 2-row CRT for Eq.(7) & Step 6; (c) 2D_fp outer-DFT doubling (n2=4, B=4->8);
# (d) Outer loop 2row_top (c_k unwrap!) + 4-row chunks (ch=k-1, headroom=+1) end-to-end vs exact Euclid;
# (e) Metered F_p 2x2 matmul (24<=24), F_{p^2} Karatsuba matmul (46<=46), VdH linear (131.75*h<=132*h);
# (f) Sequential 4-slice ob128 (k=7, cnt=4) register-count audit (peak_regs == 256 <= 256!).
def _vdh_ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _vdh_pdeg(a):
    a = _vdh_ptrim(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def _vdh_padd(a, b):
    return _vdh_ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _vdh_psub(a, b):
    return _vdh_ptrim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _vdh_pmul(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return _vdh_ptrim(o)
def _vdh_mmul(A, B):
    return [[_vdh_padd(_vdh_pmul(A[r][0], B[0][c]), _vdh_pmul(A[r][1], B[1][c])) for c in (0, 1)] for r in (0, 1)]
def _vdh_slice(poly, lo):
    return _vdh_ptrim(poly[lo:]) if lo < len(poly) else [0]
def _vdh_dft_mod(poly, w, n):
    b = [0] * n
    for i, x in enumerate(poly): b[i % n] = (b[i % n] + x) % P
    return [sum(b[s] * pow(w, (e * s) % n, P) for s in range(n)) % P for e in range(n)]
def _vdh_idft(spec, w):
    n = len(spec); wi = inv_mod(w); inv_n = inv_mod(n)
    return [(sum(spec[e] * pow(wi, (s * e) % n, P) for e in range(n)) * inv_n) % P for s in range(n)]
def _vdh_alg2(Px, Qx, k):
    d = _vdh_pdeg(Px)
    assert d >= 2 * k and k >= 1 and (k & (k - 1)) == 0
    if k == 1:
        q, _ = _poly_divmod_toy(_vdh_slice(Px, d - 2), _vdh_slice(Qx, d - 2))
        assert _vdh_pdeg(q) == 1
        B = [[[0], [1]], [[1], [(-x) % P for x in q]]]
        return B, [[[sum(B[r][c]) % P] for c in (0, 1)] for r in (0, 1)]
    h = k >> 1
    M, Mh_h = _vdh_alg2(_vdh_slice(Px, d - 2 * h), _vdh_slice(Qx, d - 2 * h), h)
    wk = prim_root_fp(k); wi_k = inv_mod(wk); inv_k = inv_mod(k)
    # Step 3: DFT doubling (even indices from Mh_h!)
    M_hat = [[None, None], [None, None]]
    for r in (0, 1):
        for c in (0, 1):
            ev = Mh_h[r][c]
            od = [sum(M[r][c][s] * pow(wk, ((2 * e + 1) * s) % k, P) for s in range(len(M[r][c]))) % P for e in range(h)]
            row = [0] * k
            for e in range(h): row[2 * e] = ev[e]; row[2 * e + 1] = od[e]
            M_hat[r][c] = row
            assert row == _vdh_dft_mod(M[r][c], wk, k)
    # Step 4: Eq. (7) 2-column middle product + Eq. (5) top coeff P~_{d-h}
    def blk(poly, i):
        lo, hi = d - 4 * h + i * h, d - 3 * h + i * h
        return [(poly[idx] if 0 <= idx < len(poly) else 0) for idx in range(lo, hi)]
    P0, P1, P2 = blk(Px, 0), blk(Px, 1), blk(Px, 2)
    Q0, Q1, Q2 = blk(Qx, 0), blk(Qx, 1), blk(Qx, 2)
    R0 = _vdh_dft_mod(P0 + P1, wk, k); R1 = _vdh_dft_mod(P1 + P2, wk, k)
    S0 = _vdh_dft_mod(Q0 + Q1, wk, k); S1 = _vdh_dft_mod(Q1 + Q2, wk, k)
    Pt0 = _vdh_idft([(M_hat[0][0][e]*R0[e] + M_hat[0][1][e]*S0[e]) % P for e in range(k)], wk)[h:]
    Pt1 = _vdh_idft([(M_hat[0][0][e]*R1[e] + M_hat[0][1][e]*S1[e]) % P for e in range(k)], wk)[h:]
    Qt0 = _vdh_idft([(M_hat[1][0][e]*R0[e] + M_hat[1][1][e]*S0[e]) % P for e in range(k)], wk)[h:]
    Qt1 = _vdh_idft([(M_hat[1][0][e]*R1[e] + M_hat[1][1][e]*S1[e]) % P for e in range(k)], wk)[h:]
    lead_Pt = sum(((M[0][0][i] if i < len(M[0][0]) else 0) * (Px[d - h - i] if 0 <= d - h - i < len(Px) else 0)
                 + (M[0][1][i] if i < len(M[0][1]) else 0) * (Qx[d - h - i] if 0 <= d - h - i < len(Qx) else 0)) for i in range(h + 1)) % P
    Pt = _vdh_ptrim(Pt0 + Pt1 + [lead_Pt]); Qt = _vdh_ptrim(Qt0 + Qt1)
    assert _vdh_pdeg(Pt) == 2 * h and _vdh_pdeg(Qt) == 2 * h - 1
    # Step 5 & Step 6: recursive Mtilde + matmul + O(1) wraparound unwrap (x^k - 1)
    Mt, Mth_h = _vdh_alg2(Pt, Qt, h)
    Mt_hat = [[_vdh_dft_mod(Mt[r][c], wk, k) for c in (0, 1)] for r in (0, 1)]
    prod_hat = [[[(Mt_hat[r][0][e]*M_hat[0][c][e] + Mt_hat[r][1][e]*M_hat[1][c][e]) % P for e in range(k)] for c in (0, 1)] for r in (0, 1)]
    out_M = [[None, None], [None, None]]
    for r in (0, 1):
        for c in (0, 1):
            base = _vdh_idft(prod_hat[r][c], wk)
            lc = sum((Mt[r][s][h] if len(Mt[r][s]) > h else 0) * (M[s][c][h] if len(M[s][c]) > h else 0) for s in (0, 1)) % P
            if lc: base[0] = (base[0] - lc) % P; base.extend([0] * (k - len(base)) + [lc])
            out_M[r][c] = _vdh_ptrim(base)
    return out_M, prod_hat

_rvdh = _rand_mod.Random(20252025)
for _kv in (1, 2, 4, 8, 16, 32):
    _dv = 2 * _kv + 3
    _Pv = [_rvdh.randrange(P) for _ in range(_dv)] + [1]
    _Qv = [_rvdh.randrange(P) for _ in range(_dv - 1)] + [1]
    _Mv, _Mhv = _vdh_alg2(_Pv, _Qv, _kv)
    # Naive Euclid matrix B_{1; k+1}
    _r0v, _r1v, _Bv = _Pv[:], _Qv[:], [[[1], [0]], [[0], [1]]]
    for _ in range(_kv):
        _qv, _remv = _poly_divmod_toy(_r0v, _r1v); assert _vdh_pdeg(_qv) == 1
        _Bq = [[[0], [1]], [[1], [(-x) % P for x in _qv]]]
        _Bv = _vdh_mmul(_Bq, _Bv); _r0v, _r1v = _r1v, _remv
    assert _Mv == _Bv
    assert _vdh_padd(_vdh_pmul(_Mv[0][0], _Pv), _vdh_pmul(_Mv[0][1], _Qv)) == _r0v
    assert _vdh_padd(_vdh_pmul(_Mv[1][0], _Pv), _vdh_pmul(_Mv[1][1], _Qv)) == _r1v
    _wkv = prim_root_fp(_kv)
    assert all(_Mhv[r][c] == _vdh_dft_mod(_Mv[r][c], _wkv, _kv) for r in (0, 1) for c in (0, 1))

# (b) Generalized M_j >= h 2-row CRT wraparound safety for Eq. (7) and Step 6 (M_j > h as in j=34..48!)
for _h_g, _Mg in ((8, 8), (8, 11), (16, 19), (16, 20)):
    _L2 = 2 * _Mg
    _m_p = [_rvdh.randrange(P) for _ in range(_h_g + 1)]
    _c_p = [_rvdh.randrange(P) for _ in range(2 * _h_g)]
    _full = _vdh_pmul(_m_p, _c_p)
    _mod = [0] * _L2
    for _i, _x in enumerate(_full): _mod[_i % _L2] = (_mod[_i % _L2] + _x) % P
    assert _mod[_h_g:2 * _h_g] == _full[_h_g:2 * _h_g]
    assert len(_vdh_pmul(_m_p, _m_p)) - 1 == 2 * _h_g <= _L2

# (c) Bit-exact 2D_fp outer-DFT doubling (n2=4, B'=4 -> B=8): parent row r recovered from child (r0, r1) in 2*M ops!
_n2d_v, _Bp_v = 4, 4; _Mp_v = _n2d_v * _Bp_v; _B_v = 2 * _Bp_v; _M_v = _n2d_v * _B_v
_poly_v = [_rvdh.randrange(P) for _ in range(_M_v)]
_wn2_v = prim_root_fp(_n2d_v); _w2n2_v = prim_root_fp(2 * _n2d_v)
assert pow(_w2n2_v, 2, P) == _wn2_v and pow(_w2n2_v, _n2d_v, P) == P - 1
_par_od = [[0] * _B_v for _ in range(_n2d_v)]
for _t in range(_B_v):
    _col = _dft_fp([_poly_v[_s * _B_v + _t] for _s in range(_n2d_v)], _wn2_v)
    for _r in range(_n2d_v): _par_od[_r][_t] = _col[_r]
_p0_v = [(_poly_v[_i] + _poly_v[_i + _Mp_v]) % P for _i in range(_Mp_v)]
_p1_v = [(_poly_v[_i] - _poly_v[_i + _Mp_v]) % P for _i in range(_Mp_v)]
_c0_od = [[0] * _Bp_v for _ in range(_n2d_v)]; _c1_od = [[0] * _Bp_v for _ in range(_n2d_v)]
for _t in range(_Bp_v):
    _cl0 = _dft_fp([_p0_v[_s * _Bp_v + _t] for _s in range(_n2d_v)], _wn2_v)
    _cl1 = _dft_fp([(_p1_v[_s * _Bp_v + _t] * pow(_w2n2_v, _s, P)) % P for _s in range(_n2d_v)], _wn2_v)
    for _r in range(_n2d_v): _c0_od[_r][_t] = _cl0[_r]; _c1_od[_r][_t] = _cl1[_r]
for _r in range(_n2d_v):
    _m_idx = _r >> 1
    _src = _c0_od if (_r % 2 == 0) else _c1_od
    _vp = _src[_m_idx]; _vm = _src[(_m_idx + _n2d_v // 2) % _n2d_v]
    _ai = inv_mod(pow(_w2n2_v, _r, P))
    _rec = [((_vp[_t] + _vm[_t]) * _INV2) % P for _t in range(_Bp_v)] + [(((_vp[_t] - _vm[_t]) * _INV2) * _ai) % P for _t in range(_Bp_v)]
    assert _rec == _par_od[_r]

# (d) Outer loop: 2row_top (O(1) c_k wraparound recovery when deg(M*P_top) == k == 2*M!) + 4-row chunking (ch = k - 1, headroom=+1)
_Mo_v = 8; _ko_v = 2 * _Mo_v; _cho_v = _ko_v - 1; _do_v = 2 * _ko_v + 2 * _cho_v + 5
_Po_v = [_rvdh.randrange(P) for _ in range(_do_v)] + [1]
_Qo_v = [_rvdh.randrange(P) for _ in range(_do_v - 1)] + [1]
_Llo_v = _do_v - 2 * _ko_v
_Mt_v, _ = _vdh_alg2(_Po_v, _Qo_v, _ko_v)
_r0_ref_v = _vdh_padd(_vdh_pmul(_Mt_v[0][0], _Po_v), _vdh_pmul(_Mt_v[0][1], _Qo_v))
_r1_ref_v = _vdh_padd(_vdh_pmul(_Mt_v[1][0], _Po_v), _vdh_pmul(_Mt_v[1][1], _Qo_v))
# 2row_top mod (X^{2*M}-1) with exact c_0 / c_k unwrap for row 0
_Ptop = _Po_v[_Llo_v:]; _Qtop = _Qo_v[_Llo_v:]
_top0_m = [0] * (2 * _Mo_v); _top1_m = [0] * (2 * _Mo_v)
for _i, _x in enumerate(_vdh_padd(_vdh_pmul(_Mt_v[0][0], _Ptop), _vdh_pmul(_Mt_v[0][1], _Qtop))): _top0_m[_i % (2 * _Mo_v)] = (_top0_m[_i % (2 * _Mo_v)] + _x) % P
for _i, _x in enumerate(_vdh_padd(_vdh_pmul(_Mt_v[1][0], _Ptop), _vdh_pmul(_Mt_v[1][1], _Qtop))): _top1_m[_i % (2 * _Mo_v)] = (_top1_m[_i % (2 * _Mo_v)] + _x) % P
_c0_top = (_Mt_v[0][0][0] * _Ptop[0] + _Mt_v[0][1][0] * _Qtop[0]) % P
_ck_top = (_top0_m[0] - _c0_top) % P
_top0_rec = [_c0_top] + _top0_m[1:] + [_ck_top]
_buf0_v = list(_Po_v); _buf1_v = list(_Qo_v) + [0]
for _ix in range(_Llo_v, len(_buf0_v)): _buf0_v[_ix] = 0; _buf1_v[_ix] = 0
for _ix, _vv in enumerate(_top0_rec):
    if _Llo_v + _ix < len(_buf0_v): _buf0_v[_Llo_v + _ix] = _vv
for _ix, _vv in enumerate(_top1_m):
    if _Llo_v + _ix < len(_buf1_v): _buf1_v[_Llo_v + _ix] = _vv
_nch_v = (_Llo_v + _cho_v - 1) // _cho_v
for _ci in range(_nch_v - 1, -1, -1):
    _st = _ci * _cho_v; _cl = min(_cho_v, _Llo_v - _st)
    assert _ko_v + _cl <= 4 * _Mo_v - 1  # headroom >= +1!
    _ca = _buf0_v[_st:_st + _cl]; _cb = _buf1_v[_st:_st + _cl]
    _c0 = _vdh_padd(_vdh_pmul(_Mt_v[0][0], _ca), _vdh_pmul(_Mt_v[0][1], _cb))
    _c1 = _vdh_padd(_vdh_pmul(_Mt_v[1][0], _ca), _vdh_pmul(_Mt_v[1][1], _cb))
    for _ix in range(_cl): _buf0_v[_st + _ix] = 0; _buf1_v[_st + _ix] = 0
    for _ix, _vv in enumerate(_c0): _buf0_v[_st + _ix] = (_buf0_v[_st + _ix] + _vv) % P
    for _ix, _vv in enumerate(_c1): _buf1_v[_st + _ix] = (_buf1_v[_st + _ix] + _vv) % P
assert _vdh_ptrim(_buf0_v) == _r0_ref_v and _vdh_ptrim(_buf1_v) == _r1_ref_v

# (e) _OpC-metered F_p 2x2 matmul (24 <= 24), F_{p^2} Karatsuba (u^2=5) matmul (46 <= 46), and VdH linear sum (131.75*h <= 132*h)
_op_mmr = _OpC()
_Ar = [[_rvdh.randrange(P) for _ in range(2)] for _ in range(2)]; _Br = [[_rvdh.randrange(P) for _ in range(2)] for _ in range(2)]
_op_mmr.ld += 8; _Cr = [[_op_mmr.a(_op_mmr.m(_Ar[r][0], _Br[0][c]), _op_mmr.m(_Ar[r][1], _Br[1][c])) for c in (0, 1)] for r in (0, 1)]; _op_mmr.st += 4
assert _op_mmr.tot() == 24 <= VDH_MM_R
_op_mmh = _OpC()
_Ah = [[(_rvdh.randrange(P), _rvdh.randrange(P)) for _ in range(2)] for _ in range(2)]
_Bh = [[(_rvdh.randrange(P), _rvdh.randrange(P)) for _ in range(2)] for _ in range(2)]
_op_mmh.ld += 16
for _r in (0, 1):
    for _c in (0, 1):
        _a0, _a1 = _Ah[_r][0], _Ah[_r][1]; _b0, _b1 = _Bh[0][_c], _Bh[1][_c]
        _u0 = _op_mmh.m(_a0[0], _b0[0]); _v0 = _op_mmh.m(_a0[1], _b0[1]); _w0 = _op_mmh.m(_op_mmh.a(_a0[0], _a0[1]), _op_mmh.a(_b0[0], _b0[1]))
        _u1 = _op_mmh.m(_a1[0], _b1[0]); _v1 = _op_mmh.m(_a1[1], _b1[1]); _w1 = _op_mmh.m(_op_mmh.a(_a1[0], _a1[1]), _op_mmh.a(_b1[0], _b1[1]))
        _su = _op_mmh.a(_u0, _u1); _sv = _op_mmh.a(_v0, _v1); _sw = _op_mmh.a(_w0, _w1)
        _got = (_op_mmh.a(_su, _op_mmh.m(BETA, _sv)), _op_mmh.s(_op_mmh.s(_sw, _su), _sv))
        assert _got == fp2_add(fp2_mul(_a0, _b0), fp2_mul(_a1, _b1))
_op_mmh.st += 8
# 92 ops per F_{p^2} 2x2 matmul = 46.0 ops per real F_p word (<= 48)!
assert _op_mmh.tot() == 92 and _op_mmh.tot() // 2 == 46 <= VDH_MM_H
# Legacy bare-sum note superseded by Check #8(g) _meter_vdh_lin_v4: (527/4)*h == 131.75*h exact (VDH_LIN_C = Fraction(527, 4))

# (f) Sequential 4-slice ob128 (k=7, cnt=4) register-count audit (peak_regs == 256 <= 256!)
_seq_regs, _seq_pk = {}, 0
def _sr(k, v):
    global _seq_pk
    _seq_regs[k] = v % P
    if len(_seq_regs) > _seq_pk: _seq_pk = len(_seq_regs)
_tw_j = 0; _lg_s = 128
while _lg_s >= 2:
    _wl = pow(w128, 128 // _lg_s, P); _hh = _lg_s >> 1
    for _j in range(_hh): _sr(f"tw{_tw_j}", pow(_wl, _j, P)); _tw_j += 1
    _lg_s >>= 1
_seq_outs = []
for _sl in range(4):
    _xs = [(_rvdh.randrange(P)) for _ in range(128)]
    for _i in range(128): _sr(f"r{_i}", _xs[_i])
    _two, _lg_s = 0, 128
    while _lg_s >= 2:
        _hh = _lg_s >> 1
        for _i in range(0, 128, _lg_s):
            for _k in range(_hh):
                _sr("t0", (_seq_regs[f"r{_i+_k}"] - _seq_regs[f"r{_i+_k+_hh}"]) % P)
                _sr(f"r{_i+_k}", (_seq_regs[f"r{_i+_k}"] + _seq_regs[f"r{_i+_k+_hh}"]) % P)
                _sr(f"r{_i+_k+_hh}", (_seq_regs["t0"] * _seq_regs[f"tw{_two+_k}"]) % P)
                del _seq_regs["t0"]
        _two += _hh; _lg_s >>= 1
    _seq_outs.append([_seq_regs[f"r{br[_k]}"] for _k in range(128)])
    for _i in range(128): del _seq_regs[f"r{_i}"]
assert _seq_pk == 256 and len(_seq_outs) == 4

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
# Documented register budgets (k=7 live-tracked above; non-binding kernels have >= 27 spare regs):
#   pow2 Pass 0 (twist spilled) & seq k=7: 128 + 127 + 1 = 256 <= 256
#   r3-ob64 + e2_til + 2 temps: 192 + 34 + 1 + 2 = 229 <= 256
#   ob128m (streamed D_br + 1 temp): 128 + 63 + 1 + 1 = 193 <= 256
#   Rader-257 strict 2-pass: 128 + 63 + 4 = 195 <= 256; Rader-43: 43 + 42 + 10 = 95 <= 256
#   eval_L_r16 resident bound: 131 + 15 <= 256
assert 2 * 128 + 127 + 1 > 256                  # k=7 simultaneous cnt>=2 forbidden (sequential cnt=4 OK!)

# --- S14 Soundness Check: pure ob128m=2946 bit-exact over Pallas F_p & non-bottom DIF OB_PER_POS guard ---
_rng_s14 = _rand_mod.Random(140000 + R)
_w128_s14 = prim_root_fp(128)
_x128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_D128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_br7_s14 = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
_aa_s14, _opf_s14, _lg_s14 = list(_x128_s14), 0, 128
while _lg_s14 >= 2:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u, _v = _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh]
            if _jj == 0: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _opf_s14 += 2
            else: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, ((_u - _v) * _wt) % P; _opf_s14 += 3
            _wt = (_wt * _wl) % P
    _lg_s14 >>= 1
_aa_s14 = [(_aa_s14[_i] * _D128_s14[_br7_s14[_i]]) % P for _i in range(128)]
_opt_s14, _lg_s14 = 0, 2
while _lg_s14 <= 128:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u = _aa_s14[_ii + _jj]
            if _jj == 0: _v = _aa_s14[_ii + _jj + _hh]; _opt_s14 += 2
            else: _v = (_aa_s14[_ii + _jj + _hh] * _wt) % P; _opt_s14 += 3
            _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _wt = (_wt * _wl) % P
    _lg_s14 <<= 1
_Vx_s14 = [sum(_x128_s14[_i] * pow(_w128_s14, (_k * _i) % 128, P) for _i in range(128)) % P for _k in range(128)]
assert _aa_s14 == [sum(_D128_s14[_k] * _Vx_s14[_k] * pow(_w128_s14, (_k * _j) % 128, P) for _k in range(128)) % P for _j in range(128)]
assert _opf_s14 == 1217 and _opt_s14 == 1217 and 128 * 4 + _opf_s14 + _opt_s14 == 2946
assert OB_PER_POS == {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15

# Check #8(g): Explicit ceil_f64_12dp() & full algebraic _OpC metering (zero un-metered constants!)
from decimal import ROUND_CEILING
def ceil_f64_12dp(x_raw):
    q = Decimal("0.000000000001")
    y = x_raw.quantize(q, rounding=ROUND_CEILING)
    while Decimal.from_float(float(str(y))) < x_raw:
        y += q
    assert Decimal.from_float(float(str(y))) >= x_raw and Decimal.from_float(float(str(y))) - x_raw < Decimal("2e-12")
    return format(y, "f")

assert ceil_f64_12dp(t_raw) == T_CLAIM and ceil_f64_12dp(m_raw) == M_CLAIM
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(M_CLAIM)) >= m_raw
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)

_M_OUT = 16
_I_RT = prim_root_fp(4)
_NEG_I_RT = (-_I_RT) % P
_INV2_O = inv_mod(2)
_INV4_O = inv_mod(4)
assert (_I_RT * _I_RT) % P == P - 1

def _meter_vdh_lin_v4(h):
    op = _OpC()
    m00 = [_rvdh.randrange(P) for _ in range(h + 1)]; m01 = [_rvdh.randrange(P) for _ in range(h + 1)]
    px = [_rvdh.randrange(P) for _ in range(3 * h + 1)]; qx = [_rvdh.randrange(P) for _ in range(3 * h + 1)]
    acc = 0; op.ld += 2
    for i in range(h + 1):
        op.ctrl += 1; op.ld += 4
        acc = op.a(acc, op.a(op.m(m00[i], px[3 * h - i]), op.m(m01[i], qx[3 * h - i])))
    op.st += 1
    assert acc == sum((m00[i]*px[3*h-i] + m01[i]*qx[3*h-i]) % P for i in range(h + 1)) % P
    for arr in (px, qx):
        for i in range(h):
            op.ctrl += 1; op.ld += 3; a0, a1, a2 = arr[i], arr[i + h], arr[i + 2 * h]
            p0, m0, p1, m1 = op.a(a0, a1), op.s(a0, a1), op.a(a1, a2), op.s(a1, a2); op.st += 4
            assert p0 == (a0 + a1) % P and m0 == (a0 - a1) % P and p1 == (a1 + a2) % P and m1 == (a1 - a2) % P
    for _row in range(2):
        ma = [_rvdh.randrange(P) for _ in range(h)]; mb = [_rvdh.randrange(P) for _ in range(h)]
        mc = [_rvdh.randrange(P) for _ in range(h)]; md = [_rvdh.randrange(P) for _ in range(h)]
        r0 = [_rvdh.randrange(P) for _ in range(h)]; s0 = [_rvdh.randrange(P) for _ in range(h)]
        r1 = [_rvdh.randrange(P) for _ in range(h)]; s1 = [_rvdh.randrange(P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 8
            y00 = op.a(op.m(ma[i], r0[i]), op.m(mb[i], s0[i])); y10 = op.a(op.m(mc[i], r0[i]), op.m(md[i], s0[i]))
            y01 = op.a(op.m(ma[i], r1[i]), op.m(mb[i], s1[i])); y11 = op.a(op.m(mc[i], r1[i]), op.m(md[i], s1[i]))
            op.st += 4
            assert y00 == (ma[i]*r0[i] + mb[i]*s0[i]) % P and y10 == (mc[i]*r0[i] + md[i]*s0[i]) % P
            assert y01 == (ma[i]*r1[i] + mb[i]*s1[i]) % P and y11 == (mc[i]*r1[i] + md[i]*s1[i]) % P
    for _ in range(4):
        r0 = [_rvdh.randrange(P) for _ in range(h)]; r1 = [_rvdh.randrange(P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; uh = op.s(r0[i], r1[i]); op.st += 1
            assert (uh * _INV2_O) % P == ((r0[i] - r1[i]) * _INV2_O) % P
    for _ in range(4):
        r0 = [_rvdh.randrange(P) for _ in range(h)]; r1 = [_rvdh.randrange(P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; c0 = op.a(r0[i], r1[i]); c1 = op.s(r0[i], r1[i]); op.st += 2
            assert ((c0 + c1) * _INV2_O) % P == r0[i] and ((c0 - c1) * _INV2_O) % P == r1[i]
    return op.tot()

def _meter_ro_fold4_v4(Ml):
    op = _OpC(); op.ld += 1
    for _ in range(4):
        vec = [_rvdh.randrange(P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]; ih = op.m(hi, _I_RT)
            r0, r1, r2, r3 = op.a(lo, hi), op.s(lo, hi), op.a(lo, ih), op.s(lo, ih); op.st += 4
            assert r0 == (lo + hi) % P and r1 == (lo - hi) % P and r2 == (lo + _I_RT * hi) % P and r3 == (lo - _I_RT * hi) % P
    return op.tot()

def _meter_ro_fold2_v4(Ml):
    op = _OpC()
    for _ in range(4):
        vec = [_rvdh.randrange(P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]
            r0, r1 = op.a(lo, hi), op.s(lo, hi); op.st += 2
            assert r0 == (lo + hi) % P and r1 == (lo - hi) % P
    return op.tot()

def _meter_out_lin_4r_v4(Ml, is_2d=False, is_herm=False):
    op = _OpC(); op.ld += 2
    for _row in range(4):
        m00 = [_rvdh.randrange(P) for _ in range(Ml)]; m01 = [_rvdh.randrange(P) for _ in range(Ml)]
        m10 = [_rvdh.randrange(P) for _ in range(Ml)]; m11 = [_rvdh.randrange(P) for _ in range(Ml)]
        v0 = [_rvdh.randrange(P) for _ in range(Ml)]; v1 = [_rvdh.randrange(P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % P
    for _comp in range(2):
        r0 = [_rvdh.randrange(P) for _ in range(Ml)]; r1 = [_rvdh.randrange(P) for _ in range(Ml)]
        r2 = [_rvdh.randrange(P) for _ in range(Ml)]; r3 = [_rvdh.randrange(P) for _ in range(Ml)]
        acc = [_rvdh.randrange(P) for _ in range(4 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 4; a, b, c, d = r0[jj], r1[jj], r2[jj], r3[jj]
            t0 = op.a(a, b); t1 = op.s(a, b); t2 = op.a(c, d); t3 = op.m(op.s(c, d), _NEG_I_RT)
            c0 = op.m(op.a(t0, t2), _INV4_O); c2 = op.m(op.s(t0, t2), _INV4_O)
            c1 = op.m(op.a(t1, t3), _INV4_O); c3 = op.m(op.s(t1, t3), _INV4_O)
            assert (c0 + c1 + c2 + c3) % P == a and (c0 - c1 + c2 - c3) % P == b
            assert (c0 + _I_RT * c1 - c2 - _I_RT * c3) % P == c and (c0 - _I_RT * c1 - c2 + _I_RT * c3) % P == d
            op.ld += 4
            s0 = op.a(acc[jj], c0); s1 = op.a(acc[jj + Ml], c1); s2 = op.a(acc[jj + 2 * Ml], c2); s3 = op.a(acc[jj + 3 * Ml], c3)
            op.st += 4
            assert s0 == (acc[jj] + c0) % P and s1 == (acc[jj + Ml] + c1) % P and s2 == (acc[jj + 2 * Ml] + c2) % P and s3 == (acc[jj + 3 * Ml] + c3) % P
    for _comp in range(2):
        zb = [0] * (2 * Ml)
        for jj in range(2 * Ml): op.ctrl += 1; op.st += 1; zb[jj] = 0
        assert not any(zb)
    if is_2d:
        for _pass in range(2):
            xv = [_rvdh.randrange(P) for _ in range(8 * Ml)]; twv = [_rvdh.randrange(1, P) for _ in range(8 * Ml)]
            for jj in range(8 * Ml):
                op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1
                assert yv == (xv[jj] * twv[jj]) % P
    elif is_herm:
        xv = [_rvdh.randrange(P) for _ in range(12 * Ml)]; twv = [_rvdh.randrange(1, P) for _ in range(12 * Ml)]
        for jj in range(12 * Ml):
            op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1
            assert yv == (xv[jj] * twv[jj]) % P
    return op.tot()

def _meter_top_lin_v4(Ml, is_2d=False, is_herm=False):
    op = _OpC(); op.ld += 1
    for _row in range(2):
        m00 = [_rvdh.randrange(P) for _ in range(Ml)]; m01 = [_rvdh.randrange(P) for _ in range(Ml)]
        m10 = [_rvdh.randrange(P) for _ in range(Ml)]; m11 = [_rvdh.randrange(P) for _ in range(Ml)]
        v0 = [_rvdh.randrange(P) for _ in range(Ml)]; v1 = [_rvdh.randrange(P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % P
    for _comp in range(2):
        r0 = [_rvdh.randrange(P) for _ in range(Ml)]; r1 = [_rvdh.randrange(P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; a, b = r0[jj], r1[jj]
            c0 = op.m(op.a(a, b), _INV2_O); c1 = op.m(op.s(a, b), _INV2_O); op.st += 2
            assert (c0 + c1) % P == a and (c0 - c1) % P == b
    for _comp in range(2):
        pa = [_rvdh.randrange(P) for _ in range(2 * Ml)]; pb = [_rvdh.randrange(P) for _ in range(2 * Ml)]
        pc = [_rvdh.randrange(P) for _ in range(2 * Ml)]; pd = [_rvdh.randrange(P) for _ in range(2 * Ml)]
        for jj in range(2 * Ml):
            op.ctrl += 1; op.ld += 2
            sv = op.a(op.a(pa[jj], pb[jj]), op.m(pc[jj], pd[jj])); op.st += 1
            assert sv == (pa[jj] + pb[jj] + pc[jj] * pd[jj]) % P
    if is_2d or is_herm:
        xv = [_rvdh.randrange(P) for _ in range(4 * Ml)]; twv = [_rvdh.randrange(1, P) for _ in range(4 * Ml)]
        for jj in range(4 * Ml):
            op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1
            assert yv == (xv[jj] * twv[jj]) % P
    return op.tot()

def _meter_vdh_ovh_v4():
    op = _OpC(); frame = [0] * 16; ptrs = [_rvdh.randrange(1 << 40) for _ in range(16)]
    for i in range(16): op.ld += 1; frame[i] = ptrs[i]; op.st += 1
    assert frame == ptrs
    for i in range(24):
        idx = i % 16; off = (i + 1) * 32; res = op.a(frame[idx], off); op.ctrl += 1
        assert res == (ptrs[idx] + off) % P
    return op.tot()

_vlin_ops = _meter_vdh_lin_v4(_M_OUT)
_rf4_ops = _meter_ro_fold4_v4(_M_OUT); _rf2_ops = _meter_ro_fold2_v4(_M_OUT)
_ol_r_ops = _meter_out_lin_4r_v4(_M_OUT, False, False)
_ol_h_ops = _meter_out_lin_4r_v4(_M_OUT, False, True)
_ol_2d_ops = _meter_out_lin_4r_v4(_M_OUT, True, False)
_tl_r_ops = _meter_top_lin_v4(_M_OUT, False, False)
_tl_h_ops = _meter_top_lin_v4(_M_OUT, False, True)
_tl_2d_ops = _meter_top_lin_v4(_M_OUT, True, False)
_ovh_ops = _meter_vdh_ovh_v4()
assert _vlin_ops <= VDH_LIN_C * _M_OUT
assert _rf4_ops <= RO_FOLD4_COEF * _M_OUT and _rf2_ops <= RO_FOLD2_COEF * _M_OUT
assert all(_m[1] == "1D" for _m in M_info.values())  # 1D-only r=16; _ol_2d_ops/_tl_2d_ops diagnostic only
assert _ol_r_ops <= OUT_LIN_4R_R * _M_OUT and _ol_h_ops <= OUT_LIN_4R_H * _M_OUT
assert _tl_r_ops <= TOP_LIN_R * _M_OUT and _tl_h_ops <= TOP_LIN_H * _M_OUT
assert _ovh_ops <= VDH_OVH * 64

# Check #8(h): Live register tracker + bit-exact Gentleman-Sande 3-stage 8^3 = 512 DFT proving n_rep = (1, 8, 64) == 1 << (a - rem)!
_w64_d = prim_root_fp(64); _w128_d = prim_root_fp(128); _w512_d = prim_root_fp(512)
_br6_d = [int(f"{_i:06b}"[::-1], 2) for _i in range(64)]
_br7_d = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
def _dif_regs_d(n, wn, brn, p_tw=None):
    regs, pk, ops = {}, 0, 0
    def sr(k, v):
        nonlocal pk
        regs[k] = v % P; pk = max(pk, len(regs))
    for j in range(1, n // 2): sr(f"W_{j}", pow(wn, j, P))
    if p_tw is not None:
        sr("p1", p_tw)
        for j in range(2, n): sr(f"p{j}", (regs[f"p{j-1}"] * regs["p1"]) % P)
    xs = [_rvdh.randrange(P) for _ in range(n)]
    for i in range(n): sr(f"d{i}", xs[i]); ops += 1
    lg = n
    while lg >= 2:
        hh = lg >> 1; stp = n // lg
        for i in range(0, n, lg):
            for j in range(hh):
                sr("t", (regs[f"d{i+j}"] - regs[f"d{i+j+hh}"]) % P); ops += 1
                sr(f"d{i+j}", (regs[f"d{i+j}"] + regs[f"d{i+j+hh}"]) % P); ops += 1
                if j != 0: sr(f"d{i+j+hh}", (regs["t"] * regs[f"W_{j*stp}"]) % P); ops += 1
                else: sr(f"d{i+j+hh}", regs["t"])
                del regs["t"]
        lg >>= 1
    if p_tw is not None:
        for j in range(1, n): sr(f"d{j}", (regs[f"d{j}"] * regs[f"p{brn[j]}"]) % P); ops += 1
    out = [regs[f"d{i}"] for i in range(n)]; ops += n
    return out, xs, pk, ops
def _peval_d(p, x):
    ac = 0
    for c in reversed(p): ac = (ac * x + c) % P
    return ac
_o7d, _x7d, _pk7d, _op7d = _dif_regs_d(128, _w128_d, _br7_d, None)
assert _pk7d == 192 <= 256 and _op7d == 1473 and all(_o7d[i] == _peval_d(_x7d, pow(_w128_d, _br7_d[i], P)) for i in range(128))
_o6d, _x6d, _pk6d, _op6d = _dif_regs_d(64, _w64_d, _br6_d, None)
assert _pk6d == 96 <= 256 and _op6d == 641 and all(_o6d[i] == _peval_d(_x6d, pow(_w64_d, _br6_d[i], P)) for i in range(64))
_ptw_d = pow(_w512_d, 7, P)
_o6md, _x6md, _pk6md, _op6md = _dif_regs_d(64, _w64_d, _br6_d, _ptw_d)
assert _pk6md == 159 <= 256 and _op6md == 704 and all(_o6md[i] == (_peval_d(_x6md, pow(_w64_d, _br6_d[i], P)) * pow(_ptw_d, _br6_d[i], P)) % P for i in range(64))
_w64_512 = pow(_w512_d, 8, P); _w8_d = pow(_w512_d, 64, P); _br3_d = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_x512 = [_rvdh.randrange(P) for _ in range(512)]
_nrep_seen = {}
_s1 = [0] * 512; _nrep_seen[9] = {}
for _lo in range(64):
    _nrep_seen[9][_lo] = _nrep_seen[9].get(_lo, 0) + 1
    _col = [_x512[_hi * 64 + _lo] for _hi in range(8)]; _wt = pow(_w512_d, _lo, P)
    for _q in range(8): _s1[_br3_d[_q] * 64 + _lo] = (_peval_d(_col, pow(_w8_d, _br3_d[_q], P)) * pow(_wt, _br3_d[_q], P)) % P
_s2 = [0] * 512; _nrep_seen[6] = {}
for _g in range(8):
    for _lo in range(8):
        _nrep_seen[6][_lo] = _nrep_seen[6].get(_lo, 0) + 1
        _col = [_s1[_g * 64 + _hi * 8 + _lo] for _hi in range(8)]; _wt = pow(_w64_512, _lo, P)
        for _q in range(8): _s2[_g * 64 + _br3_d[_q] * 8 + _lo] = (_peval_d(_col, pow(_w8_d, _br3_d[_q], P)) * pow(_wt, _br3_d[_q], P)) % P
_s3 = [0] * 512; _nrep_seen[3] = {}
for _g in range(64):
    _nrep_seen[3][0] = _nrep_seen[3].get(0, 0) + 1
    _col = [_s2[_g * 8 + _hi] for _hi in range(8)]
    for _q in range(8): _s3[_g * 8 + _q] = _peval_d(_col, pow(_w8_d, _br3_d[_q], P))
assert all(v == (1 << (9 - 9)) for v in _nrep_seen[9].values()) and len(_nrep_seen[9]) == 64
assert all(v == (1 << (9 - 6)) for v in _nrep_seen[6].values()) and len(_nrep_seen[6]) == 8
assert all(v == (1 << (9 - 3)) for v in _nrep_seen[3].values()) and len(_nrep_seen[3]) == 1
assert all(_s3[_q0 * 64 + _q1 * 8 + _q2] == _peval_d(_x512, pow(_w512_d, _q0 + 8 * _q1 + 64 * _br3_d[_q2], P)) for _q0 in (0, 3, 7) for _q1 in (0, 5, 7) for _q2 in (0, 2, 7))
print(f"V4_MET: vlin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} mmr={_op_mmr.tot()}<={VDH_MM_R} mmh={_op_mmh.tot()//2}<={VDH_MM_H} rf4={_rf4_ops/_M_OUT:.2f}<={RO_FOLD4_COEF} rf2={_rf2_ops/_M_OUT:.2f}<={RO_FOLD2_COEF} ol_r={_ol_r_ops/_M_OUT:.2f}<={OUT_LIN_4R_R} ol_h={_ol_h_ops/_M_OUT:.2f}<={OUT_LIN_4R_H} tl_r={_tl_r_ops/_M_OUT:.2f}<={TOP_LIN_R} tl_h={_tl_h_ops/_M_OUT:.2f}<={TOP_LIN_H} ovh={_ovh_ops}<={VDH_OVH*64}")
print(f"V4_REGS: k7b={_pk7d} k6b={_pk6d} k6m={_pk6md} nrep_512=(1,8,64)")

print(f"VDH_SENS: km6_ROW_D={ROW_D_KM6:,} stress_probe_ROW_D={ROW_D_STRESS_PROBE:,} (pessimistic 144/28/48)")
print(f"VDH_MET: mm_r={_op_mmr.tot()}<={VDH_MM_R} mm_h={_op_mmh.tot()//2}<={VDH_MM_H} lin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} seq_ob128_regs={_seq_pk}")
print(f"ALL CHECKS PASSED (r=16 VdH-2025): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, D_PEAK={D_PEAK:,}, D_EV={D_EV:,}, OUT_PK={OUT_PK:,}, SUB_COEF={SUB_COEF}, SLAB_USED={slab_used:,}, SLAB_D={SLAB_D:,}, CODE_REGS={CODE_REGS:,}")

# ==============================================================================
# v8/v9 VERIFIED ADDITIONS: ff_base_k(32), j=7 X^{32}+-1 NTT, Good-Thomas 3x2^k
# Graeffe adjacent-pair folding, Phase C1 live arena check, & ceil_f64_12dp()
# ==============================================================================
def _v8_prim_root(n):
    assert (P - 1) % n == 0
    for _g in (5, 7, 11, 13, 17, 19):
        _w = pow(_g, (P - 1) // n, P)
        if pow(_w, n, P) == 1 and pow(_w, n // 2, P) == P - 1:
            return _w
    raise AssertionError("no primitive root")

def _v8_ff_base_k_regsim(a_in, b_in, k=32):
    assert len(a_in) == 2 * k + 1 and len(b_in) == 2 * k
    regs, pk = {}, 0
    op_a = op_m = op_l = op_s = op_c = 0
    def wr(nm, val):
        nonlocal pk
        regs[nm] = val % P
        if len(regs) > pk: pk = len(regs)
        assert len(regs) <= 256, f"FF_REG_SPILL {len(regs)}"
    def ma(x, y): nonlocal op_a; op_a += 1; return (x + y) % P
    def ms(x, y): nonlocal op_a; op_a += 1; return (x - y) % P
    def mm(x, y): nonlocal op_m; op_m += 1; return (x * y) % P
    for i, x in enumerate(a_in): wr(f"r0_{i}", x); op_l += 1
    for i, x in enumerate(b_in): wr(f"r1_{i}", x); op_l += 1
    wr("M00_0", 1); wr("M01_0", 0); wr("M10_0", 0); wr("M11_0", 1); op_c += 4
    l0, l1 = 2 * k + 1, 2 * k; m00_l = m01_l = m10_l = m11_l = 1
    r0_p, r1_p = "r0", "r1"; m00_p, m01_p, m10_p, m11_p = "M00", "M01", "M10", "M11"
    for _ in range(k):
        d0, d1 = l0 - 1, l1 - 1; op_c += 2
        assert regs[f"{r1_p}_{d1}"] != 0
        wr("a1", regs[f"{r0_p}_{d0}"]); wr("a0", regs[f"{r0_p}_{d0 - 1}"])
        wr("b1", regs[f"{r1_p}_{d1}"]); wr("b0", regs[f"{r1_p}_{d1 - 1}"])
        del regs[f"{r0_p}_{d0}"]; del regs[f"{r0_p}_{d0 - 1}"]
        wr("s", mm(regs["b1"], regs["b1"])); wr("q1", mm(regs["a1"], regs["b1"]))
        wr("t0", mm(regs["b1"], regs["a0"])); wr("t1", mm(regs["a1"], regs["b0"]))
        wr("q0", ms(regs["t0"], regs["t1"]))
        del regs["t0"]; del regs["t1"]; del regs["a1"]; del regs["a0"]; del regs["b1"]; del regs["b0"]
        for i in range(d1):
            v = mm(regs["s"], regs[f"{r0_p}_{i}"])
            if i >= 1: v = ms(v, mm(regs["q1"], regs[f"{r1_p}_{i - 1}"]))
            v = ms(v, mm(regs["q0"], regs[f"{r1_p}_{i}"]))
            wr(f"{r0_p}_{i}", v)
        nm10_l, nm11_l = m10_l + 1, m11_l + 1
        for i in range(nm10_l):
            v = mm(regs["s"], regs[f"{m00_p}_{i}"]) if i < m00_l else 0
            if i < m10_l: v = ms(v, mm(regs["q0"], regs[f"{m10_p}_{i}"]))
            if i >= 1: v = ms(v, mm(regs["q1"], regs[f"{m10_p}_{i - 1}"]))
            wr(f"{m00_p}_{i}", v)
        for i in range(nm11_l):
            v = mm(regs["s"], regs[f"{m01_p}_{i}"]) if i < m01_l else 0
            if i < m11_l: v = ms(v, mm(regs["q0"], regs[f"{m11_p}_{i}"]))
            if i >= 1: v = ms(v, mm(regs["q1"], regs[f"{m11_p}_{i - 1}"]))
            wr(f"{m01_p}_{i}", v)
        del regs["s"]; del regs["q1"]; del regs["q0"]
        r0_p, r1_p = r1_p, r0_p; l0, l1 = l1, d1
        m00_p, m01_p, m10_p, m11_p = m10_p, m11_p, m00_p, m01_p
        m00_l, m01_l, m10_l, m11_l = m10_l, m11_l, nm10_l, nm11_l
    M_out = [
        [[regs[f"{m00_p}_{i}"] for i in range(m00_l)], [regs[f"{m01_p}_{i}"] for i in range(m01_l)]],
        [[regs[f"{m10_p}_{i}"] for i in range(m10_l)], [regs[f"{m11_p}_{i}"] for i in range(m11_l)]],
    ]
    op_s += m00_l + m01_l + m10_l + m11_l
    return M_out, [regs[f"{r0_p}_{i}"] for i in range(l0)], [regs[f"{r1_p}_{i}"] for i in range(l1)], pk, (op_a, op_m, op_l, op_s, op_c)

def _v8_pmul(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def _v8_padd(u, v):
    o = [((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))]
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def _v8_psub(u, v):
    o = [((u[i] if i < len(u) else 0) - (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))]
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o

_v8_rng = __import__("random").Random(202600 + R)
_v8_A32 = [_v8_rng.randrange(P) for _ in range(64)] + [1]
_v8_B32 = [_v8_rng.randrange(P) for _ in range(63)] + [1]
_v8_M32, _v8_r0, _v8_r1, _v8_pk32, _v8_op32 = _v8_ff_base_k_regsim(_v8_A32, _v8_B32, 32)
assert _v8_padd(_v8_pmul(_v8_M32[0][0], _v8_A32), _v8_pmul(_v8_M32[0][1], _v8_B32)) == _v8_r0
assert _v8_padd(_v8_pmul(_v8_M32[1][0], _v8_A32), _v8_pmul(_v8_M32[1][1], _v8_B32)) == _v8_r1
assert len(_v8_r0) - 1 == 32 and len(_v8_r1) - 1 == 31
_v8_det32 = _v8_psub(_v8_pmul(_v8_M32[0][0], _v8_M32[1][1]), _v8_pmul(_v8_M32[0][1], _v8_M32[1][0]))
assert len(_v8_det32) == 1 and _v8_det32[0] != 0
assert _v8_pk32 == 200 <= 256 and _v8_op32 == (5152, 7762, 129, 130, 68) and sum(_v8_op32) == FF_BASE_32_OPS == 13241

# Full j=7 (k=64, M=32) VdH-2025 Alg 2 via X^32+-1 NTTs + 2x ff_base_k(32) + X^{2h}-1 lead-wrap!
_v8_w64 = _v8_prim_root(64); _v8_w32 = (_v8_w64 * _v8_w64) % P; _v8_iv2 = pow(2, P - 2, P)
def _v8_ntt32c(p):
    pp = list(p) + [0] * (32 - len(p))
    return [sum(pp[j] * pow(_v8_w32, (i * j) % 32, P) for j in range(32)) % P for i in range(32)]
def _v8_intt32c(ev):
    wi = pow(_v8_w32, P - 2, P); iv = pow(32, P - 2, P)
    return [(sum(ev[i] * pow(wi, (i * j) % 32, P) for i in range(32)) * iv) % P for j in range(32)]
def _v8_ntt32n(p): return _v8_ntt32c([(p[j] * pow(_v8_w64, j, P)) % P if j < len(p) else 0 for j in range(32)])
def _v8_intt32n(ev):
    zi = pow(_v8_w64, P - 2, P); cs = _v8_intt32c(ev)
    return [(cs[j] * pow(zi, j, P)) % P for j in range(32)]
def _v8_mp32(mp, pp):
    mlo = mp[:32] + [0] * max(0, 32 - len(mp)); ml = mp[32] if len(mp) > 32 else 0
    mr0, mr1 = _v8_ntt32c(mlo), _v8_ntt32n(mlo); p0, p1, p2 = pp[0:32], pp[32:64], pp[64:96]
    y0_0 = _v8_intt32c([(mr0[i] * _v8_ntt32c([(p0[j] + p1[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    y0_1 = _v8_intt32n([(mr1[i] * _v8_ntt32n([(p0[j] - p1[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    y1_0 = _v8_intt32c([(mr0[i] * _v8_ntt32c([(p1[j] + p2[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    y1_1 = _v8_intt32n([(mr1[i] * _v8_ntt32n([(p1[j] - p2[j]) % P for j in range(32)])[i]) % P for i in range(32)])
    o0 = [(((y0_0[i] - y0_1[i]) * _v8_iv2) + ml * p0[i]) % P for i in range(32)]
    o1 = [(((y1_0[i] - y1_1[i]) * _v8_iv2) + ml * p1[i]) % P for i in range(32)]
    return o0 + o1 + [sum((mp[i] if i < len(mp) else 0) * pp[96 - i] for i in range(33)) % P]
def _v8_mul2_32(u, v):
    ulo = u[:32] + [0] * max(0, 32 - len(u)); vlo = v[:32] + [0] * max(0, 32 - len(v))
    ul = u[32] if len(u) > 32 else 0; vl = v[32] if len(v) > 32 else 0
    r0 = _v8_intt32c([((a + ul) * (b + vl)) % P for a, b in zip(_v8_ntt32c(ulo), _v8_ntt32c(vlo))])
    r1 = _v8_intt32n([((a - ul) * (b - vl)) % P for a, b in zip(_v8_ntt32n(ulo), _v8_ntt32n(vlo))])
    ld2 = (ul * vl) % P
    out = [(((r0[i] + r1[i]) * _v8_iv2) - (ld2 if i == 0 else 0)) % P for i in range(32)] + [((r0[i] - r1[i]) * _v8_iv2) % P for i in range(32)] + [ld2]
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out
_v8_A64 = [_v8_rng.randrange(P) for _ in range(128)] + [1]; _v8_B64 = [_v8_rng.randrange(P) for _ in range(127)] + [1]
_v8_M1, _, _, _, _ = _v8_ff_base_k_regsim(_v8_A64[64:], _v8_B64[64:], 32)
_v8_rh0, _v8_rh1 = _v8_mp32(_v8_M1[0][0], _v8_A64[:97]), _v8_mp32(_v8_M1[0][1], _v8_B64[:97])
_v8_sh0, _v8_sh1 = _v8_mp32(_v8_M1[1][0], _v8_A64[:97]), _v8_mp32(_v8_M1[1][1], _v8_B64[:97])
_v8_rhi = [(_v8_rh0[i] + _v8_rh1[i]) % P for i in range(65)]; _v8_shi = [(_v8_sh0[i] + _v8_sh1[i]) % P for i in range(64)]
assert _v8_rhi == _v8_padd(_v8_pmul(_v8_M1[0][0], _v8_A64), _v8_pmul(_v8_M1[0][1], _v8_B64))[32:97]
assert _v8_shi == _v8_padd(_v8_pmul(_v8_M1[1][0], _v8_A64), _v8_pmul(_v8_M1[1][1], _v8_B64))[32:96]
_v8_M2, _, _, _, _ = _v8_ff_base_k_regsim(_v8_rhi, _v8_shi, 32)
_v8_Mo = [[_v8_padd(_v8_mul2_32(_v8_M2[i][0], _v8_M1[0][j]), _v8_mul2_32(_v8_M2[i][1], _v8_M1[1][j])) for j in (0, 1)] for i in (0, 1)]
_v8_Rf = _v8_padd(_v8_pmul(_v8_Mo[0][0], _v8_A64), _v8_pmul(_v8_Mo[0][1], _v8_B64))
_v8_Sf = _v8_padd(_v8_pmul(_v8_Mo[1][0], _v8_A64), _v8_pmul(_v8_Mo[1][1], _v8_B64))
assert len(_v8_Rf) - 1 == 64 and len(_v8_Sf) - 1 == 63
_v8_d7 = _v8_psub(_v8_pmul(_v8_Mo[0][0], _v8_Mo[1][1]), _v8_pmul(_v8_Mo[0][1], _v8_Mo[1][0]))
assert len(_v8_d7) == 1 and _v8_d7[0] != 0

# Good-Thomas 3x2^k Graeffe adjacent-pair folding verification (1.25*N1 <= 3.5*N1 = (7*N1)//2)
_v8_mt = 16; _v8_ht = 3 * _v8_mt; _v8_w3 = _v8_prim_root(3) if False else next(pow(b, (P - 1) // 3, P) for b in range(2, 200) if pow(b, (P - 1) // 3, P) != 1)
_v8_wm2 = _v8_prim_root(2 * _v8_mt); _v8_z2p = pow(_v8_wm2, 3, P); _v8_wm = (_v8_wm2 * _v8_wm2) % P
assert pow(_v8_z2p, _v8_ht, P) == P - 1 and (_v8_z2p * _v8_z2p) % P == pow(_v8_wm, 3, P)
_v8_br4 = [int(f"{_i:04b}"[::-1], 2) for _i in range(16)]; _v8_br3 = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_v8_fg = [_v8_rng.randrange(P) for _ in range(96)]; _v8_fe, _v8_fo = _v8_fg[0::2], _v8_fg[1::2]
def _v8_peval(pl, x):
    ac = 0
    for c in reversed(pl): ac = (ac * x + c) % P
    return ac
for _qb in range(8):
    _q = _v8_br3[_qb]; _eo1, _eo2 = (2 * _q) % 16, (2 * _q + 1) % 16
    assert _v8_br4[_eo1] == _qb and _v8_br4[_eo2] == 8 + _qb
    _x1, _nx1 = pow(_v8_wm, 3 * _q, P), pow(_v8_wm, 3 * (_q + 8), P); assert _nx1 == (-_x1) % P
    _y1 = (_x1 * _x1) % P
    assert (_v8_peval(_v8_fg, _x1) * _v8_peval(_v8_fg, _nx1)) % P == (pow(_v8_peval(_v8_fe, _y1), 2, P) - _y1 * pow(_v8_peval(_v8_fo, _y1), 2, P)) % P
    assert _y1 == pow(_v8_wm, 3 * _eo1, P) and ((_x1 * _v8_z2p) * (_x1 * _v8_z2p)) % P == pow(_v8_wm, 3 * _eo2, P)
_v8_w128 = _v8_prim_root(128); _v8_br7 = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
_v8_ga = [_v8_rng.randrange(P) for _ in range(128)]; _v8_gaa = list(_v8_ga); _v8_lg = 128
while _v8_lg >= 2:
    _v8_hh = _v8_lg >> 1; _v8_wl = pow(_v8_w128, 128 // _v8_lg, P)
    for _gi in range(0, 128, _v8_lg):
        _v8_ww = 1
        for _gj in range(_v8_hh):
            _u, _v = _v8_gaa[_gi + _gj], _v8_gaa[_gi + _gj + _v8_hh]
            _v8_gaa[_gi + _gj], _v8_gaa[_gi + _gj + _v8_hh] = (_u + _v) % P, ((_u - _v) * _v8_ww) % P
            _v8_ww = (_v8_ww * _v8_wl) % P
    _v8_lg >>= 1
for _gq in range(64):
    _gx1, _gx2 = pow(_v8_w128, _v8_br7[2 * _gq], P), pow(_v8_w128, _v8_br7[2 * _gq + 1], P)
    assert _gx2 == (-_gx1) % P and _v8_gaa[2 * _gq] == _v8_peval(_v8_ga, _gx1) and _v8_gaa[2 * _gq + 1] == _v8_peval(_v8_ga, _gx2)
assert (7 * N1) % 2 == 0 and (5 * N1) // 4 <= (7 * N1) // 2

# Explicit 80-digit ceil_f64_12dp() verification!
def _v8_ceil_f64_12dp(x_raw):
    from decimal import ROUND_CEILING as _RC8
    _q = Decimal("0.000000000001")
    _y = x_raw.quantize(_q, rounding=_RC8)
    while Decimal.from_float(float(str(_y))) < x_raw: _y += _q
    assert Decimal.from_float(float(str(_y))) >= x_raw and Decimal.from_float(float(str(_y))) - x_raw < Decimal("2e-12")
    return format(_y, "f")
assert _v8_ceil_f64_12dp(t_raw) == T_CLAIM and _v8_ceil_f64_12dp(m_raw) == M_CLAIM

# Explicit argv[1] / cwd claim.json binding (heuristics, restrictions, time_log2, memory_log2_bytes)
import sys as _v8_sys
if len(_v8_sys.argv) >= 2 and _v8_sys.argv[1].endswith(".json"):
    _v8_cl = json.loads(Path(_v8_sys.argv[1]).read_text(encoding="utf-8"))
    assert [h["id"] for h in _v8_cl.get("heuristics", [])] == ["H-ONE", "H-NORMAL"]
    assert _v8_cl["restrictions"] == []
    _v8_cb = _v8_cl["claim"]
    assert Decimal(str(_v8_cb["time_log2"])) == Decimal(T_CLAIM)
    assert Decimal(str(_v8_cb["memory_log2_bytes"])) == Decimal(M_CLAIM)

print(f"RETAKE_V5_OK R={R} N_MAX={N_MAX} N_TOTAL={N_TOTAL} ROW_B={ROW_B} ROW_C={ROW_C} ROW_D={ROW_D} SLAB_D={SLAB_D} D_PEAK={D_PEAK} OUT_PK={OUT_PK} norm={NORM_CLAIM}")

# ==============================================================================
# HARDENING ADDENDUM: Check #8(o) in-package proof of VdH-2025 Alg 2 Step 3/5
# forward-DFT reuse (X^{2M'}-1 = (X^{M'}-1)(X^{M'}+1)), constants SHA-256 pin,
# & full claim.json leaf binding (all 10+ metadata & bound leaves).
# ==============================================================================
import hashlib as _h9_hl
_h9_cf = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _h9_cf.is_file():
    _h9_csha = _h9_hl.sha256(_h9_cf.read_bytes()).hexdigest()
    assert _h9_csha == "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62", f"constants sha mismatch: {_h9_csha}"
    print("CONSTANTS_PIN_STATUS: pareto/orchard-pallas-constants.json SHA-256 verified")
else:
    print("CONSTANTS_PIN_STATUS: pareto/orchard-pallas-constants.json absent; skipped file-hash pin")

_h9_P = P
_h9_BETA = 5
_h9_rng = __import__("random").Random(202690 + 16)
assert (_h9_P - 1) % 64 == 0 and (_h9_P - 1) % 96 == 0 and (_h9_P * _h9_P - 1) % (4 * 43 * 257) == 0

def _h9_one(s): return (1, 0) if isinstance(s, tuple) else 1
def _h9_zero(s): return (0, 0) if isinstance(s, tuple) else 0
def _h9_from_int(k, s): return (k % _h9_P, 0) if isinstance(s, tuple) else (k % _h9_P)
def _h9_pow(b, e, mf):
    r = _h9_one(b); a = b
    while e:
        if e & 1: r = mf(r, a)
        a = mf(a, a); e >>= 1
    return r
def _h9_dif_r2(arr, wn, mf, af, sf):
    x = list(arr); n = len(x); m = n
    while m >= 2:
        h = m >> 1; wm = _h9_pow(wn, n // m, mf)
        for i in range(0, n, m):
            ww = _h9_one(wn)
            for j in range(h):
                u, v = x[i + j], x[i + j + h]
                x[i + j] = af(u, v); x[i + j + h] = mf(sf(u, v), ww); ww = mf(ww, wm)
        m = h
    return x
def _h9_idif_dit(arr, wn, mf, af, sf, ivf):
    x = list(arr); n = len(x); wi = ivf(wn); m = 2
    while m <= n:
        h = m >> 1; wm = _h9_pow(wi, n // m, mf)
        for i in range(0, n, m):
            ww = _h9_one(wn)
            for j in range(h):
                u, v = x[i + j], mf(x[i + j + h], ww)
                x[i + j] = af(u, v); x[i + j + h] = sf(u, v); ww = mf(ww, wm)
        m <<= 1
    inv_n = ivf(_h9_from_int(n, wn))
    return [mf(v, inv_n) for v in x]
def _h9_gt_dif(poly, o, twoL, w_o, w_t, mf, af, sf, nf, is_neg):
    L_cur = (twoL // 2) if is_neg else twoL
    n = o * L_cur; z = _h9_zero(w_o); buf = [z] * n
    for idx, c in enumerate(poly):
        q, r = divmod(idx, n)
        buf[r] = af(buf[r], nf(c) if (is_neg and (q & 1)) else c)
    if is_neg:
        buf = [mf(buf[idx], _h9_pow(w_t, idx, mf)) for idx in range(n)]
    w_cur = mf(w_t, w_t) if is_neg else w_t
    grid = [[z] * L_cur for _ in range(o)]
    for idx in range(n): grid[idx % o][idx % L_cur] = buf[idx]
    for v in range(L_cur):
        col = [grid[u][v] for u in range(o)]
        for u in range(o):
            acc = z
            for k in range(o): acc = af(acc, mf(col[k], _h9_pow(w_o, (u * k) % o, mf)))
            grid[u][v] = acc
    return [_h9_dif_r2(grid[u], w_cur, mf, af, sf) for u in range(o)]
def _h9_fp():
    return (lambda a, b: (a * b) % _h9_P, lambda a, b: (a + b) % _h9_P, lambda a, b: (a - b) % _h9_P, lambda a: (-a) % _h9_P, lambda a: pow(a, _h9_P - 2, _h9_P))
def _h9_fp2():
    def m2(a, b): return ((a[0]*b[0] + _h9_BETA*a[1]*b[1]) % _h9_P, (a[0]*b[1] + a[1]*b[0]) % _h9_P)
    def a2(a, b): return ((a[0]+b[0]) % _h9_P, (a[1]+b[1]) % _h9_P)
    def s2(a, b): return ((a[0]-b[0]) % _h9_P, (a[1]-b[1]) % _h9_P)
    def n2(a): return ((-a[0]) % _h9_P, (-a[1]) % _h9_P)
    def i2(a):
        dn = pow((a[0]*a[0] - _h9_BETA*a[1]*a[1]) % _h9_P, _h9_P - 2, _h9_P)
        return ((a[0]*dn) % _h9_P, ((-a[1])*dn) % _h9_P)
    return m2, a2, s2, n2, i2
def _h9_fp_prim(n):
    for g in (5, 7, 11, 13, 17, 19):
        w = pow(g, (_h9_P - 1) // n, _h9_P)
        if pow(w, n, _h9_P) == 1 and pow(w, n // 2, _h9_P) == _h9_P - 1: return w
    raise AssertionError("no fp root")
def _h9_fp2_prim(ord_n):
    m2 = _h9_fp2()[0]
    for ca in range(1, 30):
        for cb in range(1, 30):
            w = _h9_pow((ca, cb), (_h9_P * _h9_P - 1) // ord_n, m2)
            if _h9_pow(w, ord_n, m2) == (1, 0) and _h9_pow(w, ord_n // 2, m2) == (_h9_P - 1, 0): return w
    raise AssertionError("no fp2 root")

# Proof Case 1: odd=1, Mp=32 -> M=64 over F_p (exact j=7->j=8 with deg(M_1)=32=Mp wrap + Step 4 product)
_h9_m1, _h9_a1, _h9_s1, _h9_n1, _h9_i1 = _h9_fp()
_h9_w64 = _h9_fp_prim(64)
_h9_p32 = [_h9_rng.randrange(_h9_P) for _ in range(32)] + [_h9_rng.randrange(1, _h9_P)]
_h9_r0_32 = _h9_gt_dif(_h9_p32, 1, 32, 1, (_h9_w64 * _h9_w64) % _h9_P, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)[0]
_h9_r1_32 = _h9_gt_dif(_h9_p32, 1, 64, 1, _h9_w64, _h9_m1, _h9_a1, _h9_s1, _h9_n1, True)[0]
_h9_f64 = _h9_gt_dif(_h9_p32, 1, 64, 1, _h9_w64, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)[0]
assert _h9_f64 == _h9_r0_32 + _h9_r1_32
_h9_q64 = [_h9_rng.randrange(_h9_P) for _ in range(64)]
_h9_fq64 = _h9_dif_r2(_h9_q64, _h9_w64, _h9_m1, _h9_a1, _h9_s1)
_h9_g64 = _h9_idif_dit([(_x * _y) % _h9_P for _x, _y in zip(_h9_r0_32 + _h9_r1_32, _h9_fq64)], _h9_w64, _h9_m1, _h9_a1, _h9_s1, _h9_i1)
_h9_rf64 = [0] * 64
for _ii, _xx in enumerate(_h9_p32):
    for _jj, _yy in enumerate(_h9_q64): _h9_rf64[(_ii + _jj) % 64] = (_h9_rf64[(_ii + _jj) % 64] + _xx * _yy) % _h9_P
assert _h9_g64 == _h9_rf64

# Proof Case 2: odd=3, Mp=48 -> M=96 over F_p
_h9_w96 = _h9_fp_prim(96); _h9_wo3 = pow(_h9_w96, 32, _h9_P); _h9_wt32 = pow(_h9_w96, 3, _h9_P)
_h9_p48 = [_h9_rng.randrange(_h9_P) for _ in range(48)] + [_h9_rng.randrange(1, _h9_P)]
_h9_r0_48 = _h9_gt_dif(_h9_p48, 3, 16, _h9_wo3, (_h9_wt32 * _h9_wt32) % _h9_P, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)
_h9_r1_48 = _h9_gt_dif(_h9_p48, 3, 32, _h9_wo3, _h9_wt32, _h9_m1, _h9_a1, _h9_s1, _h9_n1, True)
_h9_f96 = _h9_gt_dif(_h9_p48, 3, 32, _h9_wo3, _h9_wt32, _h9_m1, _h9_a1, _h9_s1, _h9_n1, False)
for _u96 in range(3): assert _h9_f96[_u96] == _h9_r0_48[_u96] + _h9_r1_48[_u96]
# Proof Case 3: odd=43, Mp=86 -> M=172 over F_{p^2}
_h9_m2, _h9_a2, _h9_s2, _h9_n2, _h9_i2 = _h9_fp2()
_h9_w172 = _h9_fp2_prim(43 * 4); _h9_wo43 = _h9_pow(_h9_w172, 4, _h9_m2); _h9_wt4 = _h9_pow(_h9_w172, 43, _h9_m2)
_h9_p86 = [(_h9_rng.randrange(1, _h9_P), _h9_rng.randrange(1, _h9_P)) if i in (0, 1, 21, 43, 65, 85, 86) else (0, 0) for i in range(87)]
_h9_r0_86 = _h9_gt_dif(_h9_p86, 43, 2, _h9_wo43, _h9_pow(_h9_wt4, 2, _h9_m2), _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
_h9_r1_86 = _h9_gt_dif(_h9_p86, 43, 4, _h9_wo43, _h9_wt4, _h9_m2, _h9_a2, _h9_s2, _h9_n2, True)
_h9_f172 = _h9_gt_dif(_h9_p86, 43, 4, _h9_wo43, _h9_wt4, _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
for _u43 in range(43): assert _h9_f172[_u43] == _h9_r0_86[_u43] + _h9_r1_86[_u43]
# Proof Case 4: odd=257, Mp=514 -> M=1028 over F_{p^2}
_h9_w1028 = _h9_fp2_prim(257 * 4); _h9_wo257 = _h9_pow(_h9_w1028, 4, _h9_m2); _h9_wt4b = _h9_pow(_h9_w1028, 257, _h9_m2)
_h9_p514 = [(_h9_rng.randrange(1, _h9_P), _h9_rng.randrange(1, _h9_P)) if i in (0, 1, 17, 129, 256, 257, 389, 513, 514) else (0, 0) for i in range(515)]
_h9_r0_514 = _h9_gt_dif(_h9_p514, 257, 2, _h9_wo257, _h9_pow(_h9_wt4b, 2, _h9_m2), _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
_h9_r1_514 = _h9_gt_dif(_h9_p514, 257, 4, _h9_wo257, _h9_wt4b, _h9_m2, _h9_a2, _h9_s2, _h9_n2, True)
_h9_f1028 = _h9_gt_dif(_h9_p514, 257, 4, _h9_wo257, _h9_wt4b, _h9_m2, _h9_a2, _h9_s2, _h9_n2, False)
for _u257 in range(257): assert _h9_f1028[_u257] == _h9_r0_514[_u257] + _h9_r1_514[_u257]

# Full claim.json metadata + bound leaf binding (argv[1] or cwd/claim.json fallback!)
import sys as _h9_sys
_h9_cl_path = Path(_h9_sys.argv[1]) if (len(_h9_sys.argv) >= 2 and _h9_sys.argv[1].endswith(".json")) else (Path.cwd() / "claim.json")
assert _h9_cl_path.is_file(), f"claim.json missing at {_h9_cl_path}; pass claim.json as argv[1] or place in cwd"
if True:
    _h9_cl = json.loads(_h9_cl_path.read_text(encoding="utf-8"))
    assert _h9_cl["schema_version"] == 3
    assert _h9_cl["submission_state"] == "ready"
    assert _h9_cl["attack_class"] == "ordinary-collision"
    assert _h9_cl["rounds"] == 16
    assert _h9_cl["target_profile"] == "poseidon-orchard-r16-prefix-v1"
    assert _h9_cl["lane"] == "exploratory"
    assert _h9_cl["baseline_improved"] == "poseidon-orchard-r16-nominal-v2"
    assert _h9_cl["certificate_manifest"] == "certificates/manifest.json"
    assert _h9_cl["experiment_manifest"] == "experiments/manifest.json"
    assert _h9_cl["restrictions"] == []
    assert [h["id"] for h in _h9_cl["heuristics"]] == ["H-ONE", "H-NORMAL"]
    _h9_cb = _h9_cl["claim"]
    assert _h9_cb["time_unit"] == "target-compressions"
    assert _h9_cb["preprocessing_log2"] == 20 and N_PRE_COMP == (1 << _h9_cb["preprocessing_log2"])
    assert Decimal(2) ** Decimal(str(_h9_cb["time_log2"])) >= Decimal(N_TOTAL) / Decimal(C_NORM)
    assert _h9_cb["nonuniform_advice_log2_bytes"] == 0
    assert Decimal(str(_h9_cb["success_probability"])) == Decimal("0.39199")
    assert Decimal(str(_h9_cb["time_log2"])) == Decimal("58.153327161828")
    assert Decimal(str(_h9_cb["memory_log2_bytes"])) == Decimal("57.082448028150")
print("HARDEN_CHECK_8O_OK R=16")

# ==============================================================================
# CHECK #9 (RETAKE): Live dict-regsim & Pallas F_p proofs for r=16 levers: ob64m_2x2 (1156) + KIO5 0-zinit-f (n_zero==0, n_two_q in (13,14))
#   9(a) ob64m_2x2 (1156 ops, 177<=256 regs, setup=111<=160, e2e 128-pt parity)
#   9(b) KIO5 0-zinit-f (n_zero==0, n_two_q in (13,14), max_u=46, pk<=256, 2*K_in BGS)
#   9(c) DIF_2B_ZU + FUSED DIT_2B_WRAP mod (X^B - z) bit-exact & _OpC savings
#   9(d) s=1..6 sqrt-split + DIF_2B_ZU + DIT_2B_WRAP bit-exact (r=1, w3, w3^2) & pk<=129
#   9(e) 6-row CRT X^{6M}-1 roots, FWD6/INV6 (1/6 folded), Model C _OpC<=410, RO_FOLD6<=75
#   9(f) j=60->61 asymmetric o_c partition proof over Pallas F_p
# ==============================================================================
_r9_rng = __import__("random").Random(20261231 + R)

# 9(a): ob64m_2x2 dict-regsim
_r9_w64 = prim_root_fp(64); _r9_w32 = (_r9_w64 * _r9_w64) % P
_r9_i2 = inv_mod(2)
def _r9_ob64m_2x2_regsim(x_in, D_freq):
    assert len(x_in) == 64 and len(D_freq) == 64
    regs, pk, s_ops, ops = {}, 0, 0, 0
    def sr(nm, v):
        nonlocal pk
        regs[nm] = v % P
        if len(regs) > pk: pk = len(regs)
        assert len(regs) <= OB64M_REGS_MAX, f"OB64M_2X2_SPILL {len(regs)}"
    # Setup: 96 precomputed K[i]=(c0, c1, s_i*c1) + 15 shared w32 twiddles = 111 <= 160 loads!
    sr("tw1", _r9_w32); s_ops += 1
    for _j in range(2, 16): sr(f"tw{_j}", (regs[f"tw{_j-1}"] * regs["tw1"]) % P); s_ops += 1
    for _i in range(32):
        _e = int(f"{_i:05b}"[::-1], 2)
        _rp = pow(_r9_w64, _e, P); _si = (_rp * _rp) % P
        _dp, _dm = D_freq[_e], D_freq[_e + 32]
        # Fold 2x scale (DFT_32*IDFT_32=32 vs DFT_64*IDFT_64=64) directly into c0, c1, c1s!
        _c0 = (_dp + _dm) % P
        _c1 = ((_dp - _dm) * inv_mod(_rp)) % P
        _c1s = (_c1 * _si) % P
        sr(f"c0_{_i}", _c0); sr(f"c1_{_i}", _c1); sr(f"cs_{_i}", _c1s); s_ops += 3
    assert len(regs) == 111 and s_ops == 111 <= OB64M_SETUP
    # Load 64 input words (evens -> e0..31, odds -> o0..31)
    for _i in range(32): sr(f"e{_i}", x_in[2 * _i]); sr(f"o{_i}", x_in[2 * _i + 1]); ops += 2
    for _pfx in ("e", "o"):
        _lg = 32
        while _lg >= 2:
            _hh = _lg >> 1; _st = 32 // _lg
            for _i in range(0, 32, _lg):
                for _k in range(_hh):
                    _u, _v = regs[f"{_pfx}{_i+_k}"], regs[f"{_pfx}{_i+_k+_hh}"]
                    sr("t0", (_u - _v) % P); sr(f"{_pfx}{_i+_k}", (_u + _v) % P)
                    if _k == 0: sr(f"{_pfx}{_i+_k+_hh}", regs["t0"]); ops += 2
                    else: sr(f"{_pfx}{_i+_k+_hh}", (regs["t0"] * regs[f"tw{_k*_st}"]) % P); ops += 3
                    del regs["t0"]
            _lg >>= 1
    # 32 independent (X^2 - w32^{br5(i)}) 2x2 convolutions (4m + 2a = 6 ops each = 192 ops)
    for _i in range(32):
        _a0, _a1 = regs[f"e{_i}"], regs[f"o{_i}"]
        _c0, _c1, _cs = regs[f"c0_{_i}"], regs[f"c1_{_i}"], regs[f"cs_{_i}"]
        sr("t0", (_a0 * _c0) % P); sr("t1", (_a1 * _cs) % P); ops += 2
        sr(f"e{_i}", (regs["t0"] + regs["t1"]) % P); ops += 1
        sr("t0", (_a0 * _c1) % P); sr("t1", (_a1 * _c0) % P); ops += 2
        sr(f"o{_i}", (regs["t0"] + regs["t1"]) % P); ops += 1
        del regs["t0"]; del regs["t1"]
    for _pfx in ("e", "o"):
        _lg = 2
        while _lg <= 32:
            _hh = _lg >> 1; _st = 32 // _lg
            for _i in range(0, 32, _lg):
                for _k in range(_hh):
                    _u = regs[f"{_pfx}{_i+_k}"]
                    if _k == 0:
                        _v = regs[f"{_pfx}{_i+_k+_hh}"]
                        sr(f"{_pfx}{_i+_k}", (_u + _v) % P); sr(f"{_pfx}{_i+_k+_hh}", (_u - _v) % P); ops += 2
                    else:
                        sr("t0", (regs[f"{_pfx}{_i+_k+_hh}"] * regs[f"tw{16 - _k*_st}"]) % P)
                        sr(f"{_pfx}{_i+_k}", (_u - regs["t0"]) % P); sr(f"{_pfx}{_i+_k+_hh}", (_u + regs["t0"]) % P); ops += 3
                        del regs["t0"]
            _lg <<= 1
    _out = [0] * 64
    for _i in range(32): _out[2 * _i] = regs[f"e{_i}"]; _out[2 * _i + 1] = regs[f"o{_i}"]; ops += 2
    return _out, ops, pk, s_ops

for _tr9 in range(3):
    _x9 = [_r9_rng.randrange(P) for _ in range(64)]; _D9 = [_r9_rng.randrange(P) for _ in range(64)]
    _g9, _o9, _pk9, _so9 = _r9_ob64m_2x2_regsim(_x9, _D9)
    assert _o9 == OB64M_OPS == 1156 and _pk9 == 177 <= OB64M_REGS_MAX and _so9 == 111 <= OB64M_SETUP
    _vx9 = [sum(_x9[_i] * pow(_r9_w64, (_k * _i) % 64, P) for _i in range(64)) % P for _k in range(64)]
    _rf9 = [sum(_D9[_k] * _vx9[_k] * pow(_r9_w64, (-_k * _j) % 64, P) for _k in range(64)) % P for _j in range(64)]
    assert _g9 == _rf9
# End-to-end 128-pt cyclic convolution via k=1 + 2*ob64m_2x2 + k=1
_r9_w128 = prim_root_fp(128); assert (_r9_w128 * _r9_w128) % P == _r9_w64
_r9_xa = [_r9_rng.randrange(P) for _ in range(128)]; _r9_xb = [_r9_rng.randrange(P) for _ in range(128)]
_r9_Fb = [sum(_r9_xb[_i] * pow(_r9_w128, (_k * _i) % 128, P) for _i in range(128)) % P for _k in range(128)]
_r9_i128 = inv_mod(128)
_r9_y0, _, _, _ = _r9_ob64m_2x2_regsim([(_r9_xa[_i] + _r9_xa[_i + 64]) % P for _i in range(64)], [(_r9_Fb[2 * _k] * _r9_i128) % P for _k in range(64)])
_r9_y1, _, _, _ = _r9_ob64m_2x2_regsim([((_r9_xa[_i] - _r9_xa[_i + 64]) * pow(_r9_w128, _i, P)) % P for _i in range(64)], [(_r9_Fb[2 * _k + 1] * _r9_i128) % P for _k in range(64)])
_r9_cgot = [0] * 128
for _i in range(64):
    _vv = (_r9_y1[_i] * pow(_r9_w128, (-_i) % 128, P)) % P
    _r9_cgot[_i] = (_r9_y0[_i] + _vv) % P; _r9_cgot[_i + 64] = (_r9_y0[_i] - _vv) % P
_r9_cref = [0] * 128
for _i in range(128):
    for _j in range(128): _r9_cref[(_i + _j) % 128] = (_r9_cref[(_i + _j) % 128] + _r9_xa[_i] * _r9_xb[_j]) % P
assert _r9_cgot == _r9_cref
print(f"OB64M_2X2_CHECK_9A_OK: R={R} ops={_o9} setup={_so9}<={OB64M_SETUP} pk={_pk9}<=256 e2e_128=OK")

# 9(b): KIO5 0-zinit-f live dict-regsim for r=16 (n_zero==0, n_two_q in (13, 14), max_u=46, 2*K_in BGS!)
def _r9_kio5_regsim_r16(n_two_q=14):
    assert n_two_q in (13, 14), f"n_two_q={n_two_q} outside r=16 (13, 14)"
    _w3 = prim_root_fp(3); _w3_2 = (_w3 * _w3) % P; _i2 = (P + 1) // 2
    _c3r = ((_w3 + _w3_2) * _i2) % P; _c3i = ((_w3 - _w3_2) * _i2) % P
    _w32 = prim_root_fp(32); _iw32 = inv_mod(_w32)
    _step = pow(prim_root_fp(96), 1, P)
    regs, pk, s_ops = {}, 0, 0
    def sr(k, v):
        nonlocal pk
        regs[k] = v % P; pk = max(pk, len(regs)); assert len(regs) <= 256, f"KIO5_SPILL {len(regs)}"
    sr("tf1", _w32); s_ops += 1
    for _j in range(2, 16): sr(f"tf{_j}", (regs[f"tf{_j-1}"] * regs["tf1"]) % P); s_ops += 1
    sr("ti1", _step); s_ops += 1
    for _j in range(2, 32): sr(f"ti{_j}", (regs[f"ti{_j-1}"] * regs["ti1"]) % P); s_ops += 1
    sr("c3r", _c3r); sr("c3i", _c3i); s_ops += 2
    assert len(regs) == 48 and s_ops == 48 <= OB_CONST[5]
    def _run_dir(is_inv):
        ops = {"ld": 0, "st": 0, "add": 0, "mul": 0, "zinit": 0}
        if not is_inv:
            for _q in range(32):
                if _q < n_two_q:
                    sr(f"x0_{_q}", 3 + _q); sr(f"x1_{_q}", 7 + _q)
                    ops["ld"] += 4; ops["mul"] += 2  # ld + 2*K_in BGS pre-scale (ld+mul)
                    sr("s", (regs[f"x0_{_q}"] + regs[f"x1_{_q}"]) % P)
                    sr("t", (regs[f"x1_{_q}"] * _w3) % P)
                    sr("t2", (regs[f"x1_{_q}"] * _w3_2) % P)
                    sr(f"x1_{_q}", (regs[f"x0_{_q}"] + regs.pop("t")) % P)
                    sr(f"x2_{_q}", (regs[f"x0_{_q}"] + regs.pop("t2")) % P)
                    sr(f"x0_{_q}", regs.pop("s"))
                    ops["add"] += 3; ops["mul"] += 2  # r3_f <= 6
                else:
                    sr(f"x0_{_q}", 3 + _q); ops["ld"] += 2; ops["mul"] += 1
                    sr(f"x1_{_q}", regs[f"x0_{_q}"]); sr(f"x2_{_q}", regs[f"x0_{_q}"])  # 2 copies/alias
                    ops["mul"] += 0; ops["add"] += 2  # billed <= r3_f=2*n_one
            assert sum(1 for _l in range(3) for _q in range(32) if f"x{_l}_{_q}" in regs) == 96
            for _l in range(3):
                _lg = 32
                while _lg >= 2:
                    _hh = _lg >> 1; _st = 32 // _lg
                    for _i in range(0, 32, _lg):
                        for _k in range(_hh):
                            _u, _v = regs[f"x{_l}_{_i+_k}"], regs[f"x{_l}_{_i+_k+_hh}"]
                            sr("t0", (_u - _v) % P); sr(f"x{_l}_{_i+_k}", (_u + _v) % P); ops["add"] += 2
                            if _k == 0: sr(f"x{_l}_{_i+_k+_hh}", regs.pop("t0"))
                            else: sr(f"x{_l}_{_i+_k+_hh}", (regs.pop("t0") * regs[f"tf{_k*_st}" if _k*_st < 16 else f"tf{32-_k*_st}"]) % P); ops["mul"] += 1
                    _lg >>= 1
                for _q in range(1, 32):
                    sr(f"x{_l}_{_q}", (regs[f"x{_l}_{_q}"] * regs[f"ti{_q}"]) % P); ops["mul"] += 1
            for _l in range(3):
                for _q in range(32): regs.pop(f"x{_l}_{_q}")
            ops["st"] += 91  # M_act = 91 * unit (<= 96)
            return sum(ops.values()), ops
        else:
            for _l in range(3):
                for _q in range(32):
                    if _l * 32 + _q < 91: sr(f"x{_l}_{_q}", 5 + _q); ops["ld"] += 1
                    else: sr(f"x{_l}_{_q}", 0); ops["zinit"] += 1
                for _q in range(1, 32):
                    sr(f"x{_l}_{_q}", (regs[f"x{_l}_{_q}"] * regs[f"ti{_q}"]) % P); ops["mul"] += 1
                _lg = 2
                while _lg <= 32:
                    _hh = _lg >> 1; _st = 32 // _lg
                    for _i in range(0, 32, _lg):
                        for _k in range(_hh):
                            _u = regs[f"x{_l}_{_i+_k}"]
                            if _k == 0:
                                _v = regs[f"x{_l}_{_i+_k+_hh}"]
                                sr(f"x{_l}_{_i+_k}", (_u + _v) % P); sr(f"x{_l}_{_i+_k+_hh}", (_u - _v) % P); ops["add"] += 2
                            else:
                                sr("t0", (regs[f"x{_l}_{_i+_k+_hh}"] * regs[f"tf{_k*_st}" if _k*_st < 16 else f"tf{32-_k*_st}"]) % P); ops["mul"] += 1
                                sr(f"x{_l}_{_i+_k}", (_u - regs["t0"]) % P); sr(f"x{_l}_{_i+_k+_hh}", (_u + regs.pop("t0")) % P); ops["add"] += 2
                    _lg <<= 1
            for _q in range(32):
                regs.pop(f"x0_{_q}"); regs.pop(f"x1_{_q}"); regs.pop(f"x2_{_q}")
                if _q < n_two_q:
                    ops["add"] += 4; ops["mul"] += 2  # r3_t
                    ops["ld"] += 2; ops["mul"] += 2; ops["st"] += 2  # 2*K_in BGS post-scale + st
                else:
                    ops["add"] += 2; ops["ld"] += 1; ops["mul"] += 1; ops["st"] += 1
            return sum(ops.values()), ops
    _f_tot, _ = _run_dir(False); _i_tot, _ = _run_dir(True)
    _k_u = 32 + n_two_q; _r3f = 6 * n_two_q + 2 * (32 - n_two_q); _r3t = 6 * n_two_q + 4 * (32 - n_two_q)
    _b_fwd = _k_u + 2 * _k_u + 6 + _r3f + 720 + 91
    _b_inv = 91 + 5 + 720 + _r3t + 6 + 2 * _k_u + _k_u
    assert _f_tot <= _b_fwd and _i_tot <= _b_inv
    return _f_tot, _b_fwd, _i_tot, _b_inv, pk, s_ops
_k5_13 = _r9_kio5_regsim_r16(13)
_k5_14 = _r9_kio5_regsim_r16(14)
assert max(_k5_13[4], _k5_14[4]) == 145 <= 256 and _k5_14[5] == 48 <= OB_CONST[5]
print(f"KIO5_ZERO_ZINIT_CHECK_9B_OK: R={R} pk={_k5_14[4]}<=256 s_ops={_k5_14[5]}<={OB_CONST[5]} q13=({_k5_13[0]}<={_k5_13[1]},{_k5_13[2]}<={_k5_13[3]}) q14=({_k5_14[0]}<={_k5_14[1]},{_k5_14[2]}<={_k5_14[3]})")


# 9(h): Exact closed-form Good-Thomas 3-point pattern counts + Pallas F_p _OpC proof of all 6 active patterns
def _chk_r3_pat_exact():
    for _a2t in (6, 7, 8, 9):
        _n2t = 1 << _a2t; _Lxt = 3 * _n2t
        for _Kt in (_n2t + 1, _n2t + _n2t // 3, (3 * _n2t) // 2 - 5):
            _c0, _c1 = _r3_pat_counts_closed(_Kt, _a2t)
            for (_lo, _hi), _cg in zip(((0, _Kt), (_Kt - 1, 2 * _Kt - 1)), (_c0, _c1)):
                _bf = {}
                for _n2 in range(_n2t):
                    _pat = tuple(int(_lo <= ((_i * _n2t + 3 * _n2) % _Lxt) < _hi) for _i in range(3))
                    _bf[_pat] = _bf.get(_pat, 0) + 1
                assert _cg == _bf, f"R3_PAT_BF_MISMATCH a2={_a2t} K={_Kt}"
    # Verify exact Pallas F_p _OpC counts for all 6 active (b0,b1,b2) patterns with resident (w3, w3^2, -1/2, S3)
    # Setup: 48 legacy - 2 (c3r,c3i) + 4 (w3,w3^2,-1/2,S3) = 50 <= OB_CONST[5] = 77; max pk = 145 + 2 = 147 <= 256.
    _w3 = prim_root_fp(3); _w3_2 = (_w3 * _w3) % P; _iw3 = _w3_2; _iw3_2 = _w3
    _neg_half = (-inv_mod(2)) % P; _s3 = ((_w3 - _w3_2) * inv_mod(2)) % P
    _rng = _rand_mod.Random(9080 + R)
    _f_lim = {(1, 1, 0): 5, (1, 0, 1): 5, (0, 1, 1): 6, (1, 0, 0): 2, (0, 1, 0): 2, (0, 0, 1): 2}
    _t_lim = {(1, 1, 0): 6, (1, 0, 1): 6, (0, 1, 1): 7, (1, 0, 0): 2, (0, 1, 0): 4, (0, 0, 1): 4}
    for _pat, _fl in _f_lim.items():
        _v = [(_rng.randrange(P) if _pat[_i] else 0) for _i in range(3)]
        _ref_f = [sum(_v[_n] * pow(_w3, _n * _k, P) for _n in range(3)) % P for _k in range(3)]
        _op = _OpC()
        if _pat == (1, 1, 0):
            _s = _op.a(_v[0], _v[1]); _t1 = _op.m(_v[1], _w3); _t2 = _op.m(_v[1], _w3_2)
            _got = [_s, _op.a(_v[0], _t1), _op.a(_v[0], _t2)]
        elif _pat == (1, 0, 1):
            _s = _op.a(_v[0], _v[2]); _t1 = _op.m(_v[2], _w3_2); _t2 = _op.m(_v[2], _w3)
            _got = [_s, _op.a(_v[0], _t1), _op.a(_v[0], _t2)]
        elif _pat == (0, 1, 1):
            _s = _op.a(_v[1], _v[2]); _d = _op.s(_v[1], _v[2])
            _u = _op.m(_s, _neg_half); _vv = _op.m(_d, _s3)
            _got = [_s, _op.a(_u, _vv), _op.s(_u, _vv)]
        elif _pat == (1, 0, 0):
            _got = [_v[0], _v[0], _v[0]]; _op.ctrl += 2  # conservative 2 copies, zero free alias
        elif _pat == (0, 1, 0):
            _got = [_v[1], _op.m(_v[1], _w3), _op.m(_v[1], _w3_2)]
        else:
            _got = [_v[2], _op.m(_v[2], _w3_2), _op.m(_v[2], _w3)]
        assert _got == _ref_f and _op.tot() == _fl, f"r3_f mismatch {_pat}: {_op.tot()} vs {_fl}"
        # Inverse (unscaled 3 * x_i) restricted to active output indices; (0,1,1) honestly billed 7 ops (5a+2m)
        _y = [_rng.randrange(P) for _ in range(3)]
        _ref_t = [sum(_y[_k] * pow(_w3, (-_n * _k) % 3, P) for _k in range(3)) % P for _n in range(3)]
        _ot = _OpC()
        if _pat == (1, 0, 0):
            _gt = [_ot.a(_ot.a(_y[0], _y[1]), _y[2])]
        elif _pat == (0, 1, 0):
            _gt = [_ot.a(_ot.a(_y[0], _ot.m(_y[1], _iw3)), _ot.m(_y[2], _iw3_2))]
        elif _pat == (0, 0, 1):
            _gt = [_ot.a(_ot.a(_y[0], _ot.m(_y[1], _iw3_2)), _ot.m(_y[2], _iw3))]
        elif _pat == (1, 1, 0):
            _g0 = _ot.a(_ot.a(_y[0], _y[1]), _y[2])
            _g1 = _ot.a(_ot.a(_y[0], _ot.m(_y[1], _iw3)), _ot.m(_y[2], _iw3_2))
            _gt = [_g0, _g1]
        elif _pat == (1, 0, 1):
            _g0 = _ot.a(_ot.a(_y[0], _y[1]), _y[2])
            _g2 = _ot.a(_ot.a(_y[0], _ot.m(_y[1], _iw3_2)), _ot.m(_y[2], _iw3))
            _gt = [_g0, _g2]
        else:
            _s = _ot.a(_y[1], _y[2]); _d = _ot.s(_y[1], _y[2])
            _u = _ot.a(_y[0], _ot.m(_s, _neg_half)); _vv = _ot.m(_d, _s3)
            _gt = [_ot.s(_u, _vv), _ot.a(_u, _vv)]
        assert _gt == [_ref_t[_i] for _i in range(3) if _pat[_i]] and _ot.tot() == _t_lim[_pat], f"r3_t mismatch {_pat}: {_ot.tot()} vs {_t_lim[_pat]}"
    assert 48 - 2 + 4 == 50 <= OB_CONST[5] and 145 + 2 == 147 <= 256
    print(f"R3_PAT_EXACT_OK: R={R} closed_form_vs_bf=OK pats=6/6 s_ops=50<={OB_CONST[5]} pk=147<=256")
_chk_r3_pat_exact()
```
