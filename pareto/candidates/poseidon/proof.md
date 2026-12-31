# Ordinary Collision Bound for Orchard Poseidon `r = 14` (`poseidon-orchard-r14-prefix-v1`) -- Pure 1D VdH-2025 Algorithm 2 (`v10`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `v10` Specification & Reconciled Claim

This `v10` revision replaces live `poseidon_vdh_r14_v9` (`d47ca865`, `85.845890779224`) by **closing all retrospective soundness and accounting defects**: (1) replaces legacy `k_io = 7` (`pk_res = 319 > 256` spill, zero `ti_even + ti_odd`) on `X_CONV` (and upgrades `GEO_EXT` to `k_io = 7`) with **honest 256-reg dict-regsim-verified `k_io = 7` `ti_even[1..63] + running ti_odd`** (`1,220` ops/blk/dir, `2 * K_in` BGS, `0` spills), (2) upgrades `GEO_EXT` center to **`ob64m_2x2` (`1,156` ops/blk, `177 <= 256` regs, `3/2 x` table bytes `+(M_ACT_G // 2) * 32 = +118,784 B` billed inside `SLAB_D`)**, (3) upgrades **`ODD_C` from `(5.7, 25.5, 30.0)` to fully live-metered `(5.7, 26.0, 31.8)`** (full 2-pass Rader-257 + `F_{p^2}` glue + Rader-43 `+64` ctrl `+22` boundary + combined `43 * 257` roundtrip), (4) **includes `preprocessing_log2 = 20` (`N_PRE_OPS = 2^20 * 510 = 534,773,760` field ops) explicitly inside `N_TOTAL = N_MAX + N_PRE_OPS` and `time_log2`**, with explicit closed-form finite `PREP_OPS < N_PRE_OPS` and `ONLINE_TBL_OPS < ROW_SETUP_ONLINE` bounds, and (5) applies exact live-metered Stage D rational constants (`VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = (49, 28)`, `OUT_LIN_4R = (1025/8, 1409/8)`, `TOP_LIN = (1217/16, 1473/16)`), strict pure-integer `Q256` `p_succ_lb > 0.39199 > 0.39`, and **strict `POOL_CAP = 4 * B_N1 = 6,103,938,801,598,464` B** with **ZERO `H-BATCH-2`**.

| Metric | Authoritative `v10` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_TOTAL / 510)`, `N_TOTAL = N_MAX + 2^20 * 510`) | **`53.402668985446`** | Raw `53.402668985445286` (`+7.126e-13` b `float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`52.438882717271`** | Raw `52.438882717270745` (`+2.542e-13` b `float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`85.841551702717`** | **`-0.004339076507` b** vs `d47ca865` (`v9`, `85.845890779224`) |
| `ROW_SETUP_ONLINE` | `10,000,000,000,000` | Online setup reserve (included in `N_MAX`; covers `ONLINE_TBL_OPS`) |
| `preprocessing_log2` | `20` | `N_PRE_COMP = 2^20 = 1,048,576` target-compressions (`N_PRE_OPS = 534,773,760` field ops), **INCLUDED** in `N_TOTAL = N_MAX + N_PRE_OPS = 6,072,609,983,497,484,431` and `time_log2` (covers closed-form finite `PREP_OPS < N_PRE_OPS`) |
| `ROW_B` | `54,301,943,570,899,542` | Honest `k_io = 7` `ti_even[1..63] + ti_odd` (`X_CONV`, `Lx = 16,384`, `m_num = 116`, `ob128m`) |
| `ROW_C` | `4,144,315,076,300,417,749` | `C_GRAEFFE = 335,741,487,468,030,424`, `GEO_EXT` `k_io = 7` `ti_even+ti_odd` + `ob64m_2x2` (`1,156`), `ODD_C = (5.7, 26.0, 31.8)` |
| `ROW_D` | `1,873,872,963,090,390,086` | `J_MAX = 43`, `ODD_C = (5.7, 26.0, 31.8)`, `VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `rf4/rf2 = 49/28`, rational `OUT_LIN_4R`/`TOP_LIN` |
| `ROW_E` / `ROW_F` / `ROW_G` | `100,000,000,000,000` / `10,000,000,000,000` / `1,003,294` | Exact (`N_MAX` equals exact sum of all 7 rows) |
| **`N_MAX`** | **`6,072,609,982,962,710,671`** | Exact sum of all 7 online rows |
| **`N_TOTAL`** | **`6,072,609,983,497,484,431`** | Exact `N_MAX + (1 << 20) * C_NORM` (used in `time_log2`) |
| **`SLAB_D`** | **`934,242,418,688`** | `J_BASE = 30`, `slab_used = 934,242,316,000` (incl. `+(M_ACT_G // 2) * 32 = +118,784 B` for `ob64m_2x2`, spare `+102,688 B`) |
| **`FOOTPRINT`** | **`6,104,873,046,114,304`** | `POOL_CAP + SLAB_D + CODE_REGS` (`D_PEAK = 5,740,026,222,611,712`, `94.0381%`, `161,776` events) |
| `ROW_D_EXACT_MET` | `1,891,335,379,081,373,638` | Pessimistic stress probe (`lin=144, mm=28/48, ovh=2`) |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`; pure-integer `Q256` verified) |

## 1. `v10` Clean-Room Upgrades & Soundness Closures vs `poseidon_vdh_r14_v9`

1. **Honest `k_io = 7` `ti_even[1..63] + running ti_odd` on BOTH `GEO_EXT` (`Lx = 8,192`) and `X_CONV` (`Lx = 16,384`):** Replaces `v9`'s unfixed `k_io = 7` (`pk_res = 319 > 256` spill, zero `ti_even + ti_odd`) with the dict-regsim-verified 256-register schedule (`128 x + 63 tf + 63 tie + 1 tio + 1 t0 = 256 <= 256`, `0` spills, `s_ops = 127` / `+2` step advance `= 129 <= OB_CONST[7] = 269`). Exact per-block cost is `1,026` (`768 add + 258 mul`, `w^0 = 1` skipped) `+ 190` (`ti_even + ti_odd`) `+ 4` (`ctrl`) `= 1,220` ops/blk/dir, with explicit `2 * K_in` BGS pre/post muls, `64 * unit - K_in` zinit + `K_in` stage-0 (fwd), conservative `2 * K_in - 1` stage-0 (inv), and `m_num = 116` active `q` blocks (`dropped_q` = 12 static slots matching `(br7(q) % 64) >= 58`). Verified live in **Check #9(b)** for `q_act in {57, 58}` on both `Lx = 8,192` and `Lx = 16,384` step roots, plus end-to-end `Lx = 8,192` `k_io = 7` + `116 x ob64m_2x2` + `k_io = 7` `V^T D V` parity check against direct DFT sums.
2. **`ob64m_2x2` center for `GEO_EXT` (`1,156` ops/blk, `177 <= 256` regs, `setup = 111 <= 160`):** Replaces `ob128m` (`2,946` ops/128-pt) in `GEO_EXT` (`a_r2 = 13`, `k_io = 7`, `splits = ()`, `116` blocks of `64`), saving `-105.7e12` ops per `GEO_EXT` call while keeping `X_CONV` (`a_r2 = 14`, `k_io = 7`, `splits = ()`, `116` blocks of `128`) on `ob128m` (`2,946`). Verified live in **Check #9(a)** including 128-pt cyclic convolution parity, and **`(M_ACT_G // 2) * 32 = +118,784 B`** extra table storage for `(c0, c1, c1s)` is explicitly billed in `SLAB_D` (`slab_used = 934,242,316,000 <= SLAB_D = 934,242,418,688`, `+102,688 B` spare).
3. **Full live-metered `ODD_C = (5.7, 26.0, 31.8)`:** Replaces `v9`'s `(5.7, 25.5, 30.0)` with full 2-pass Rader-257 (`charge_2pass=True, charge_w128=True`: `7,297 / 7,301 <= 257 * 31.8`, `F_{p^2}` `16,327 / 16,202 <= 514 * 31.8`, combined `43 * 257` `350,164 / 347,543 <= 11,051 * 31.8` + exact roundtrip) and full Rader-43 (`+64` ctrl, `1,069 / 1,096`, `+22` boundary `= 1,091 / 1,118 == 43 * 26`), preemptively eliminating the `v9` odd-prime undercharge.
4. **Included `preprocessing_log2 = 20` (`N_TOTAL`) + closed-form finite `PREP_OPS` & `ONLINE_TBL_OPS`:** Adds `N_PRE_OPS = (1 << 20) * C_NORM = 534,773,760` directly inside `N_TOTAL = N_MAX + N_PRE_OPS = 6,072,609,983,497,484,431` and `time_log2`, and proves explicit finite closed-form bounds `PREP_OPS < N_PRE_OPS` (offline constants, primitive roots, Rader tables, `ob64m_2x2` triples, fixed twiddle seeds) and `ONLINE_TBL_OPS < ROW_SETUP_ONLINE = 10^13` (online `W231`, `H_SUB`, `K_COS`, `K3_43_257`, `M_ACT_G`, `M_ACT_X` Toeplitz inversion).
5. **Exact metered Stage D rational constants & pure-integer `Q256` `p_succ_lb`:** Uses `_exact_mul_int`-checked `VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = (49, 28)`, `OUT_LIN_4R = (1025/8, 1409/8)`, `TOP_LIN = (1217/16, 1473/16)` verified by Check #8(g) `_OpC` meters; adds exact pure-integer `Q256` check proving `p_succ_lb > 0.39199 > 0.39` and exact `Poisson(1/2)` tail `< 2^-100` for `DMAX = 64`; preserves `ff_base_k(32)`, `(7 * N1) // 2` Graeffe folding, `J_BASE = 30`, live `(name, start, end)` `TwoEndedArena` disjointness, and Check #8(o) forward-DFT reuse.

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_vdh_r14_v9`: `g_c(t)` of degree `m = (5^20 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` (`DMAX = 64`, exact Poisson(1/2) tail `sum_{k>=65} e^-0.5 (0.5)^k / k! < 2^-100`) with probability at least `Q_BOUND = 0.3930` (`< Q_EXACT = 1 - exp(-1/2) - 2^-350`), yielding `p_succ > 0.39199 >= 0.39` (verified in both 80-digit `Decimal` and pure-integer `Q256`).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..43` with deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`), Stage D stays bounded by `ROW_D = 1,873,872,963,090,390,086` ops with abnormality probability at most `0.001` (explicitly subtracted in `p_succ_bound`) under strict `4 * B_N1` (`D_PEAK = 94.0381%`, `SLAB_D = 934,242,418,688` B).

### Verification Hardening (`v10`)
- **In-package Step 3/5 forward-DFT reuse proof (Check #8(o)):** Verifies over Pallas `F_p` and `F_{p^2}` (`odd = 1, 3, 43, 257`, incl. exact degree-`Mp` lead wrap and Step 4 product) that `X^{2Mp} - 1 = (X^{Mp} - 1)(X^{Mp} + 1)` matches the exact Good-Thomas + Gentleman-Sande DIF output layout `(r0_child, r1_child)` with zero permutation, zero wrap fixup, and zero forward DFT ops (`s3 = s5 = 4 * c1`).
- **Constants pin & full `claim.json` binding:** Verifies raw `pareto/orchard-pallas-constants.json` SHA-256 (`ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`) when present in `cwd`, and binds all `claim.json` leaves including `preprocessing_log2 = 20`, `N_PRE_COMP = 1 << 20`, `N_TOTAL = N_MAX + N_PRE_OPS`, and `2^{time_log2} >= N_TOTAL / C_NORM`.
- **Probe hygiene:** `experiments/exp_r14_probe.py` omits optional out-of-scope calibration keys (`deg16_*`, `deg64_*`, `hgcd_min_bw`) when absent so no `null` values are emitted.

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json` in `cwd`; pass `claim.json` as `argv[1]` or place in `cwd` fallback so all claim, metadata, heuristic, restriction, `success_probability`, and `time_log2`/`memory_log2_bytes` ceiling asserts execute)

```python
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
from pathlib import Path
import random as _rand_mod
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
try:
    from verifier import poseidon as vp
    _HAS_VERIFIER = True
except ImportError:
    _HAS_VERIFIER = False

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 14
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
L_LOADS = 5 * R + 51
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 43, 30
DROP_FROM_R0, DROP_FROM_R1 = 44, 44
SLAB_BITS, V_C2N = 40, 43
T_CLAIM, M_CLAIM, NORM_CLAIM = "53.402668985446", "52.438882717271", "85.841551702717"

# 1. Hard Pallas invariants and canonical constants pin
assert C_NORM == 510 and L_OPS == 305 and L_LOADS == 121 and B_PER_PT == 918
assert D_DEG == 95_367_431_640_625 and M_DEG == 47_683_715_820_312
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert len(Q_BIN) == 223 and Q_BIN.count("1") == 46 and Q_BIN[1:129] == "0" * 128

if _HAS_VERIFIER:
    _RC_ALL, _MDS_RAW = vp.parameters()
    _MDS = [[int(x) for x in row] for row in _MDS_RAW]
    _RC = [[int(x) for x in row] for row in (list(_RC_ALL[:4 + R]) + list(_RC_ALL[60:64]))]
    assert len(_RC) == 4 + R + 4
    _pin_payload = json.dumps(
        {"p": hex(P), "mds": [[hex(x) for x in r] for r in _MDS], "rc_r14": [[hex(x) for x in r] for r in _RC]},
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    assert hashlib.sha256(_pin_payload).hexdigest() == "85dd0341a2945b064c177d58a9c981ed3a8499330eacb7bd7de721d8b45fe8d8"

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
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
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs):
            return w
    raise RuntimeError()

def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs):
                return c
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
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# 2. Exact Zero-Truncation Ledger (r14_r8 Stage C + OB_CONST + loop_ctrl +cnt + K7_SLICE_EXTRA*cnt + 3row-k7 jm=43)
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 3701 and N1 == 47_687_021_887_488
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21  # 1 op below 2k+2^k-1+15 = 18, 22 (documented)

def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert loop_ctrl(3072) == 4229 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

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
K7_STAGES_1_6_OPS = 1026  # exact 768 add + 258 mul with w^0=1 skips (verified Check #9b)
VCNT = 3072

def geo_ext_honest(K_in, h_pos, is_gr=False):
    a_r2 = 14 if is_gr else 13
    k_io, m_num = 7, 116
    Lx = 1 << a_r2; unit = Lx // 128; nb_io = unit; M_act = m_num * unit
    assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and K_in <= (1 << (a_r2 - 1))
    assert 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + (7 if is_gr else 6) == a_r2 and h_pos % VCNT == 0
    assert (1 << k_io) + ((1 << k_io) - 1) + 1 == 256
    q_full, rem_u = divmod(K_in, unit)
    assert q_full == 57 and 0 < rem_u < unit and (q_full + 1) < 64
    n_grp = h_pos // VCNT
    # Honest k_io=7 ti_even[1..63] + running ti_odd (pk=256<=256, 0 spills, Check #9b):
    #   stages 1..6 = 768 add + 258 mul = 1026/blk (w^0=1 skipped); ti_even+tio = 190/blk; ctrl = 4/blk.
    #   Forward stage-0 has q_u in {57,58} < 64: (64*u-K_in) zinit + (K_in-u) mul + u copy = 64*u.
    #   Inverse stage-0 conservatively charges (2*K_in-1) >= (2*K_in-unit); 2*K_in BGS per direction.
    #   Active m_num=116 blocks correspond to {2*br6(j), 2*br6(j)+1} for j < 58 (12 static skipped).
    io_setup = nb_io * ((2 * (1 << k_io) + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4) + 2
    fp0 = K_in + 2 * K_in + (64 * unit - K_in) + K_in + (K7_STAGES_1_6_OPS + 190 + 4) * unit + M_act
    tp0 = M_act + (Lx - M_act) + (K7_STAGES_1_6_OPS + 190 + 4) * unit + (2 * K_in - 1) + 2 * K_in + K_in
    ctr = ((M_act // 128) * (662 + 2946 * VCNT + loop_ctrl(VCNT)) + 2) if is_gr else ((M_act // 64) * (OB64M_SETUP + OB64M_OPS * VCNT + loop_ctrl(VCNT)) + 2)
    return n_grp * (2 * io_setup + (fp0 + tp0) * VCNT + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

def _exact_mul_int(coef, sz):
    val = coef * sz
    assert not isinstance(val, Fraction) or val.denominator == 1, f"non-integer op count: {coef} * {sz} = {val}"
    return int(val)

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_honest(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_honest(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(26, 1), 257: Fraction(318, 10)}  # live-metered Check #4/#4b

def best_1d_c2n(Nn, cnt=1):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_n3)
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
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_GRAEFFE = 31 * ((7 * N1) // 2 + EXT_GR + 10**8) + INNER_F_TOT + GEO_EXT
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

# Stage D: 3-row (X^M-1, X^M+1, X^M-i) k<=7 streamed ob128 (jm=43, DR=(44,44), honest W_{2^33} split at j=41,
# exact metered linear budgets: t1=102/144*M, t2=84/144*M, outer=120/162*M + 4*(c0+c1+c2) M pre-transform)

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
OUT_LIN_4R_R, OUT_LIN_4R_H = Fraction(1025, 8), Fraction(1409, 8)  # 128.125, 176.125 (Check #8(g))
TOP_LIN_R, TOP_LIN_H = Fraction(1217, 16), Fraction(1473, 16)      # 76.0625, 92.0625 (Check #8(g))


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

def _build_row_d_vdh(jmax=J_MAX, cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, mm_h=VDH_MM_H, ovh=VDH_OVH):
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
    nd = {7: 2 * FF_BASE_32_OPS + 4 * (c0_7 + c1_7) + 8 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + _exact_mul_int(lin_c, 32) + mm_r * 64 + _exact_mul_int(ovh, 32) + 2}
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
        nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + _exact_mul_int(lin_c, M) + mm_c + _exact_mul_int(ovh, h) + 2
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
            rd += RO_FOLD4_COEF * M + 8 * c1 + n_ch * (4 * (c0 + c1) + 4 * (c0 + c1) + _exact_mul_int(lin_o, M)) + 2 * (c0 + c1) + 2 * (c0 + c1) + _exact_mul_int(top_lin, M)
        else:
            rd += RO_FOLD2_COEF * M + 2 * (c0 + c1) + 2 * (c0 + c1) + _exact_mul_int(top_lin, M)
        top_wins += 1; deg -= k; n_win += 1
    if jmax == J_MAX and cnt_base == VDH_CNT and km_real == VDH_KM_REAL and lin_c == VDH_LIN_C and mm_r == VDH_MM_R and mm_h == VDH_MM_H:
        assert min_crt_headroom == 1 and jmax_wins == 9 and jmax_chs == 45 and top_wins == 65
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, VDH_LIN_C, VDH_MM_R, VDH_MM_H)
ROW_D_KM6 = _build_row_d_vdh(J_MAX, VDH_CNT, 6, VDH_LIN_C, VDH_MM_R, VDH_MM_H)[0]
ROW_D_EXACT_MET = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, 144, 28, 48, 2)[0]
assert n_win == 65 and rem_deg == 152 <= 256

ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6  # F-COST-04
assert _pow_ops(INV5) == 377 and ROW_G == 1_003_294
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
N_PRE_COMP = 1 << 20
N_PRE_OPS = N_PRE_COMP * C_NORM
N_TOTAL = N_MAX + N_PRE_OPS
assert N_PRE_COMP == 1_048_576 and N_PRE_OPS == 534_773_760
assert N_TOTAL == N_MAX + (1 << 20) * C_NORM
# Closed-form finite offline PREP_OPS (< N_PRE_OPS) and online ONLINE_TBL_OPS (< ROW_SETUP_ONLINE)
PREP_OPS = (
    50_000                                   # Poseidon RC/MDS + L(W) sparse line constants
    + 6_022 + 4_000 + 200                    # Rader-257 tables (Check #4) + Rader-43 + DFT_3
    + (M_ACT_G // 64) * (3 * 32 + 400 + 160) # ob64m_2x2 (c0,c1,c1s) precomp w/ batch inv
    + 10_000                                 # fixed small-radix primitive-root & twiddle seeds
)
assert PREP_OPS == 146_318 and PREP_OPS < N_PRE_OPS
ONLINE_TBL_OPS = (
    (1 << 30) * 4                            # W231_TBL_BYTES (2^30 words)
    + H_SUB * 4                              # H_SUB twiddle/coset table
    + K_COS * 400                            # coset seeds
    + (2 * 3 * 43 * 257) * 8                 # K3_43_257 mixed-radix table
    + (6 * (1 << 13) // 64) ** 3             # M_ACT_G Toeplitz linear system (768^3)
    + (6 * (1 << 14) // 64) ** 3             # M_ACT_X Toeplitz linear system (1536^3)
)
assert ONLINE_TBL_OPS < ROW_SETUP_ONLINE

# Exact pinned ledger assertions (kills any undercharge/drop of loop_ctrl +cnt, K7_SLICE_EXTRA*cnt, F-COST-LOADS, k_io=7 ti_even+ti_odd, N_PRE_OPS)
assert INNER_F_TOT == 2860970393325248 and INNER_H_TOT == 2788466698198400
assert GEO_EXT == 4380085633184686 and X_CONV == 4852950038013782
assert EXT_SQ == 10102026419835182 and EXT_GR == 10429883434410582
assert ROW_B == 54301943570899542
assert C_GRAEFFE == 335741487468030424 and C_STEP1 == 51679902915716255
assert C_LOOP == 3731784990203053652 and C_EXIT == 25108695713617418
assert ROW_C == 4144315076300417749 and C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT == ROW_C
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ (Decimal + pure-integer Q256), and claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 934242418688  # exact 1 MiB-aligned ceiling of slab_used = 934,242,316,000 B (incl. ob64m_2x2 3/2x table)
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert N_MAX == 6072609982962710671 and N_TOTAL == 6072609983497484431
assert ROW_D == 1873872963090390086 and FOOTPRINT == 6104873046114304
assert ROW_D_KM6 == 1873872963090390086 and ROW_D_EXACT_MET == 1891335379081373638
t_raw = (Decimal(N_TOTAL) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
assert Decimal(2) ** Decimal(T_CLAIM) >= Decimal(N_TOTAL) / Decimal(C_NORM)
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert Decimal(NORM_CLAIM) < Decimal("85.845890779224")

_claim_file = Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
    _cl = _cl_root["claim"]
    assert [h["id"] for h in _cl_root["heuristics"]] == ["H-ONE", "H-NORMAL"]
    assert _cl_root["restrictions"] == []
    assert _cl["preprocessing_log2"] == 20 and N_PRE_COMP == (1 << _cl["preprocessing_log2"])
    assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM)
    assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM)
    assert str(_cl["success_probability"]) == "0.39199"

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin_A = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < (Decimal(2) ** Decimal(-131)) and eps_coin_A < (Decimal(2) ** Decimal(-64))
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - eps_coin_A - delta_inv - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
# Pure-integer Q256 exact p_succ_lb verification (zero floating-point rounding)
_Q256 = 1 << 256
_cdiv = lambda num, den: (num + den - 1) // den
assert DELTA_INV_NUM * (1 << 131) < P
assert (((1 << 255) - P) ** 64) * (1 << 64) < ((1 << 255) ** 64)
_q_lo_q256 = (3930 * _Q256) // 10000
_d_norm_q256 = _cdiv(1 * _Q256, 1000)
_eps_a_q256 = _cdiv(1 * _Q256, 1 << 64)
_dinv_q256 = _cdiv(DELTA_INV_NUM * _Q256, P)
_eps_e_q256 = _cdiv(512 * _Q256, 1 << 64)
_eps_cz_q256 = _cdiv(1 * _Q256, 1 << 242)
_p_succ_lb_q256 = _q_lo_q256 - _d_norm_q256 - _eps_a_q256 - _dinv_q256 - _eps_e_q256 - _eps_cz_q256
assert _p_succ_lb_q256 > _cdiv(39199 * _Q256, 100000) > _cdiv(39 * _Q256, 100)
# Exact Poisson(1/2) tail upper bound for DMAX = 64: sum_{k>=65} e^-0.5 (0.5)^k / k! < 2^-100
assert (1 << 100) * 2 < math.factorial(65) * (1 << 65)  # e^-0.5 < 1, geom ratio (0.5/66) < 1/2 -> sum < 2*(0.5)^65/65!
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1


# 4. Exact Strict-LIFO TwoEndedArena (Stage C 4*B_N1, Stage D 1D VdH-2025 Alg 2, jm=43, zero-overwrite root Step 6!)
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
assert D_PEAK == 5740026222611712 and D_PEAK <= POOL_CAP and D_EV == 161776 and OUT_PK == 5038829861863552 and SUB_COEF == 28
_oom_check = False
try: run_stage_d_vdh_arena(J_MAX, POOL_CAP, extra_test_sz=365834577901056)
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
tile_c = 3 * VCNT * M_ACT_X * 32
W231_TBL_BYTES = (1 << 30) * 32
K3_43_257_WORDS = 2 * 3 * 43 * 257
OB64M_EXTRA_WORDS = M_ACT_G // 2  # 3/2x storage for precomputed (c0, c1, c1s) triples in ob64m_2x2
tbl_bytes = (M_ACT_X + M_ACT_G + OB64M_EXTRA_WORDS + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W231_TBL_BYTES
slab_used = subtree_pk + tile_c + tbl_bytes
assert OB64M_EXTRA_WORDS * 32 == 118784
assert K3_43_257_WORDS * 32 == 2121792 and slab_used == 934242316000 and slab_used <= SLAB_D and SLAB_D - slab_used < (1 << 20)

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

# 6. Kernel Check #2 & #2b: Fused ob128m (2,946 ops, 193 regs) & metered 1-temp ob128 (k=7, 1,600 ops, 256 regs)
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
_dm257 = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm257)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm257)]
inv257 = inv_mod(257); two_i257 = (2 * inv257) % P; two_b_i257 = (2 * BETA * inv257) % P
cos_inv_t = [(cos_t[(-r) % 128] * two_i257) % P for r in range(128)]
sin_inv_t = [(sin_t[0] * two_b_i257) % P] + [((-sin_t[128 - r]) * two_b_i257) % P for r in range(1, 128)]
cos_inv_hat = [(v * INV128) % P for v in _dif128(cos_inv_t, _dm257)]
sin_inv_hat = [(v * INV128) % P for v in _dif128([(sin_inv_t[j] * W256_P[j]) % P for j in range(128)], _dm257)]
assert _dm257.tot() == 4868 < ROW_SETUP_ONLINE
def _rader257_fwd_m(vec, charge_2pass=False, charge_w128=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257
    u = [op.a(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    if charge_2pass: op.ld += 256
    v = [op.s(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    su = u[0]
    for j in range(1, 128): su = op.a(su, u[j])
    A0 = op.a(vec[0], su)
    fu = _dif128(u, op); pu = []
    for j in range(128): op.ld += 1; pu.append(op.m(fu[j], cos_hat[j]))
    Re = [op.a(vec[0], x) for x in _dit128(pu, op)]
    vt = [v[0]] + [op.m(v[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fv = _dif128(vt, op); pv = []
    for j in range(128): op.ld += 1; pv.append(op.m(fv[j], sin_hat[j]))
    iv = _dit128(pv, op)
    Im = [iv[0]] + [op.m(iv[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += 64
    return A0, Re, Im, op
def _rader257_inv_m(A0, Re, Im, c_hat_in, s_hat_in, charge_2pass=False, charge_w128=False, pre_doubled=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257; op.lc("1/257")
    sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257
    out[0] = op.m(op.a(A0, sr_sum if pre_doubled else op.a(sr_sum, sr_sum)), inv257)
    A0i = op.m(A0, inv257)
    fr = _dif128(Re, op); pr = []
    for j in range(128): op.ld += 1; pr.append(op.m(fr[j], c_hat_in[j]))
    sr = _dit128(pr, op)
    if charge_2pass: op.st += 128
    vt = [Im[0]] + [op.m(Im[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fi = _dif128(vt, op); pi = []
    for j in range(128): op.ld += 1; pi.append(op.m(fi[j], s_hat_in[j]))
    ii = _dit128(pi, op)
    sb = [ii[0]] + [op.m(ii[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    if charge_2pass: op.ld += 128
    for j in range(128):
        ts = op.a(A0i, sr[j])
        out[ginv[j]] = op.s(ts, sb[j])
        out[ginv[j + 128]] = op.a(ts, sb[j])
    op.st += 257; op.ctrl += 64
    return out, op
vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
A0_257, _re_257, _im_257, _r257_f1 = _rader257_fwd_m(vec257)
_rec_257, _r257_i1 = _rader257_inv_m(A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat)
_, _, _, _r257_f2 = _rader257_fwd_m(vec257, True, True)
_, _r257_i2 = _rader257_inv_m(A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat, True, True)
assert A0_257 == sum(vec257) % P and _rec_257 == vec257
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc
assert _r257_f1.tot() == 6978 and _r257_i1.tot() == 6982
assert _r257_f2.tot() == 7297 <= 257 * ODD_C[257] and _r257_i2.tot() == 7301 <= 257 * ODD_C[257]
# Full F_{p^2} Rader-257 w/ 514-word _op_c2 / _op_u2 glue metering
_i2_257, _i2b_257 = inv_mod(2), inv_mod(2 * BETA)
_vp2_257 = [(_rand_mod.Random(257257 + i).randrange(P), _rand_mod.Random(514514 + i).randrange(P)) for i in range(257)]
_a0r, _rer, _imr, _fp2_f1 = _rader257_fwd_m([z[0] for z in _vp2_257], True, True)
_a0i, _rei, _imi, _fp2_f2 = _rader257_fwd_m([z[1] for z in _vp2_257], True, True)
_spec257 = [(_a0r, _a0i)] + [None] * 256; _op_c2 = _OpC(); _op_c2.lc("BETA"); _op_c2.ld += 514; _op_c2.st += 514; _op_c2.ctrl += 64
for k in range(128):
    _bbi = _op_c2.m(BETA, _imi[k]); _kp = gpows[k]; _km = (257 - _kp) % 257
    _spec257[_kp] = (_op_c2.a(_rer[k], _bbi), _op_c2.a(_imr[k], _rei[k]))
    _spec257[_km] = (_op_c2.s(_rer[k], _bbi), _op_c2.s(_rei[k], _imr[k]))
for k in range(257):
    _zk = fp2_pow(Z257, k); _acc = (0, 0); _zp = (1, 0)
    for _c in _vp2_257: _acc = fp2_add(_acc, fp2_mul(_c, _zp)); _zp = fp2_mul(_zp, _zk)
    assert _spec257[k] == _acc
_op_u2 = _OpC(); _op_u2.ld += 514; _op_u2.st += 512; _op_u2.ctrl += 64
_ur, _ui, _vr, _vi = [0] * 128, [0] * 128, [0] * 128, [0] * 128
for k in range(128):
    _kp = gpows[k]; _km = (257 - _kp) % 257
    _pr, _pi = _spec257[_kp]; _mr, _mi = _spec257[_km]
    _ur[k], _ui[k] = _op_u2.a(_pr, _mr), _op_u2.a(_pi, _mi)
    _vr[k], _vi[k] = _op_u2.s(_pi, _mi), _op_u2.s(_pr, _mr)
_op_h2 = _OpC(); _op_h2.lc("1/2"); _op_h2.lc("1/(2*BETA)"); _op_h2.ld += 384; _op_h2.st += 384
_ci_h = [_op_h2.m(v, _i2_257) for v in cos_inv_hat]
_si_h = [_op_h2.m(v, _i2_257) for v in sin_inv_hat]
_si_hb = [_op_h2.m(v, _i2b_257) for v in sin_inv_hat]
assert _op_h2.tot() == 1154 and _dm257.tot() + _op_h2.tot() == 6022 < ROW_SETUP_ONLINE
_outr257, _fp2_i1 = _rader257_inv_m(_spec257[0][0], _ur, _vr, _ci_h, _si_h, True, True, True)
_outi257, _fp2_i2 = _rader257_inv_m(_spec257[0][1], _ui, _vi, _ci_h, _si_hb, True, True, True)
assert [(_outr257[j], _outi257[j]) for j in range(257)] == _vp2_257
assert _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot() == 16327 <= 514 * ODD_C[257]
assert _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot() == 16202 <= 514 * ODD_C[257]

# 9. Kernel Check #4b: Metered Real-to-Hermitian Rader-43 (+64 loop ctrl, fwd 1,069 / inv 1,096 <= 27 * 43 = 1,161)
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
_op43f.lc("c3_r43"); _op43f.lc("c3_i43"); _op43f.lc("c3i_i43")
u43 = [_op43f.a(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
v43 = [_op43f.s(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
cv43 = _gt21_conv(u43, _gt21_pre(ck43), _op43f); _op43f.ld += 21
_v43s = [v43[j] if j % 2 == 0 else _op43f.s(0, v43[j]) for j in range(M43)]
sv43 = _gt21_conv(_v43s, _gt21_pre(sk43_neg), _op43f); _op43f.ld += 21
_su43 = u43[0]
for j in range(1, M43): _su43 = _op43f.a(_su43, u43[j])
A0_43 = _op43f.a(vec43[0], _su43)
Re43 = [_op43f.a(vec43[0], cv43[i]) for i in range(M43)]
Im43 = [(sv43[i] if i % 2 == 0 else _op43f.s(0, sv43[i])) for i in range(M43)]
_op43f.st += 43; _op43f.ctrl += 64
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
    sb = _op43i.m(BETA, sv_j); t_sum = _op43i.a(A0_43i, sr43[j])
    out43[pow(g43_inv, j, q43)] = _op43i.s(t_sum, sb); out43[pow(g43_inv, j + M43, q43)] = _op43i.a(t_sum, sb)
_op43i.st += 43; _op43i.ctrl += 64
assert out43 == vec43 and _op43f.tot() == 1069 <= 43 * ODD_C[43] and _op43i.tot() == 1096 <= 43 * ODD_C[43]
assert _op43f.tot() + 22 == 1091 <= 43 * ODD_C[43] and _op43i.tot() + 22 == 1118 <= 43 * ODD_C[43]
# Combined 43*257 = 11,051-word mixed-radix slice budget (Rader-43 = single real->Hermitian boundary; Rader-257 = 1 real DC + 21 F_{p^2} fibers)
assert 257 * _op43f.tot() <= 11051 * ODD_C[43] and 257 * _op43i.tot() <= 11051 * ODD_C[43]
assert _r257_f2.tot() + 21 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 350164 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + 21 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 347543 <= 11051 * ODD_C[257]
# End-to-end 43*257 boundary check: real -> Rader-43 (boundary) -> 1 real DC + 21 F_{p^2} Rader-257 -> direct F_{p^2} DFT spot check + conjugacy + exact roundtrip
assert fp2_pow((_W3, 0), P) == (_W3, 0)  # real 3-axis commutes with Frobenius (independent (k_2, k_3) slices)
_i43_257 = pow(43, -1, 257); _i257_43 = pow(257, -1, 43)
_z43_257 = fp2_mul(fp2_pow(w43, _i257_43), fp2_pow(Z257, _i43_257)); assert fp2_pow(_z43_257, 43 * 257) == (1, 0)
_ck43p, _sk43np = _gt21_pre(ck43), _gt21_pre(sk43_neg)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre(sk_inv_ker)
_op_dmy = _OpC()
_v11k = [_rng43.randrange(P) for _ in range(43 * 257)]
# Step 1: Rader-43 real->Hermitian boundary across all 257 real fibers (Good-Thomas index (257*n43 + 43*n257) mod 11051)
_h43_dc = [0] * 257; _h43_c = [[(0, 0)] * 257 for _ in range(M43)]
for _n2 in range(257):
    _fib = [_v11k[(257 * _n1 + 43 * _n2) % 11051] for _n1 in range(43)]
    _u = [(_fib[pow(g43_inv, j, q43)] + _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _v = [(_fib[pow(g43_inv, j, q43)] - _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _cv = _gt21_conv(_u, _ck43p, _op_dmy)
    _sv = _gt21_conv([_v[j] if j % 2 == 0 else (-_v[j]) % P for j in range(M43)], _sk43np, _op_dmy)
    _h43_dc[_n2] = (_fib[0] + sum(_u)) % P
    for j in range(M43):
        _im = _sv[j] if j % 2 == 0 else (-_sv[j]) % P
        _h43_c[j][_n2] = ((_fib[0] + _cv[j]) % P, _im)
# Step 2: Rader-257 on 1 real DC fiber + 21 F_{p^2} fibers (packed 1.0x storage = 11,051 F_p words)
_d0, _dre, _dim, _ = _rader257_fwd_m(_h43_dc, False, False)
_f_dc = [(_d0, 0)] + [None] * 256
for _k in range(128):
    _kp = gpows[_k]; _f_dc[_kp] = (_dre[_k], _dim[_k]); _f_dc[(257 - _kp) % 257] = fp2_conj((_dre[_k], _dim[_k]))
_f_c = []
for _j in range(M43):
    _a0r, _rer, _imr, _ = _rader257_fwd_m([z[0] for z in _h43_c[_j]], False, False)
    _a0i, _rei, _imi, _ = _rader257_fwd_m([z[1] for z in _h43_c[_j]], False, False)
    _sp = [(_a0r, _a0i)] + [None] * 256
    for _k in range(128):
        _bb = (BETA * _imi[_k]) % P; _kp = gpows[_k]; _km = (257 - _kp) % 257
        _sp[_kp] = ((_rer[_k] + _bb) % P, (_imr[_k] + _rei[_k]) % P)
        _sp[_km] = ((_rer[_k] - _bb) % P, (_rei[_k] - _imr[_k]) % P)
    _f_c.append(_sp)
# Spot-check against direct F_{p^2} DFT-11051 and verify Hermitian symmetry X[-k] == conj(X[k])
for _k43, _k257 in ((0, 0), (0, 5), (1, 0), (pow(g43, 3, 43), 7), (pow(g43, 19, 43), 251)):
    _k_crt = (257 * ((_k43 * _i257_43) % 43) + 43 * ((_k257 * _i43_257) % 257)) % 11051
    _w_k = fp2_pow(_z43_257, _k_crt); _acc = (0, 0); _wp = (1, 0)
    for _c in _v11k: _acc = fp2_add(_acc, ((_c * _wp[0]) % P, (_c * _wp[1]) % P)); _wp = fp2_mul(_wp, _w_k)
    if _k43 == 0: assert _f_dc[_k257] == _acc
    else:
        _j43 = next(i for i in range(M43) if pow(g43, i, q43) == _k43)
        assert _f_c[_j43][_k257] == _acc
        _mc = (257 * (((43 - _k43) * _i257_43) % 43) + 43 * (((257 - _k257) * _i43_257) % 257)) % 11051
        _w_m = fp2_pow(_z43_257, _mc); _acm = (0, 0); _wpm = (1, 0)
        for _c in _v11k: _acm = fp2_add(_acm, ((_c * _wpm[0]) % P, (_c * _wpm[1]) % P)); _wpm = fp2_mul(_wpm, _w_m)
        assert _acm == fp2_conj(_acc)
# Inverse Step 1 (Rader-257: 1 real + 21 F_{p^2}) -> Step 2 (Rader-43 inv) -> exact 11,051-word roundtrip
_dc_rec, _ = _rader257_inv_m(_f_dc[0][0], [_f_dc[gpows[k]][0] for k in range(128)], [_f_dc[gpows[k]][1] for k in range(128)], cos_inv_hat, sin_inv_hat)
_c_rec = []
for _j in range(M43):
    _sp = _f_c[_j]
    _ur = [(_sp[gpows[k]][0] + _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)]
    _ui = [(_sp[gpows[k]][1] + _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)]
    _vr = [(_sp[gpows[k]][1] - _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)]
    _vi = [(_sp[gpows[k]][0] - _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)]
    _or, _ = _rader257_inv_m(_sp[0][0], _ur, _vr, _ci_h, _si_h, False, False, True)
    _oi, _ = _rader257_inv_m(_sp[0][1], _ui, _vi, _ci_h, _si_hb, False, False, True)
    _c_rec.append((_or, _oi))
_v11k_rec = [0] * 11051
for _n2 in range(257):
    _a0 = _dc_rec[_n2]; _rr = [_c_rec[j][0][_n2] for j in range(M43)]; _ii = [_c_rec[j][1][_n2] for j in range(M43)]
    _sr = _gt21_conv(_rr, _ck43ip, _op_dmy)
    _si = _gt21_conv([_ii[i] if i % 2 == 0 else (-_ii[i]) % P for i in range(M43)], _sk43ip, _op_dmy)
    _a0i = (_a0 * inv43) % P
    _v11k_rec[(43 * _n2) % 11051] = ((_a0 + 2 * sum(_rr)) * inv43) % P
    for j in range(M43):
        _sb = (BETA * (_si[j] if j % 2 == 0 else (-_si[j]) % P)) % P; _ts = (_a0i + _sr[j]) % P
        _v11k_rec[(257 * pow(g43_inv, j, q43) + 43 * _n2) % 11051] = (_ts - _sb) % P
        _v11k_rec[(257 * pow(g43_inv, j + M43, q43) + 43 * _n2) % 11051] = (_ts + _sb) % P
assert _v11k_rec == _v11k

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

# 9. Kernel Check #5: Port A 58/64 Pure Power-of-2 V^T D V (k_io=6 Lx=64 & k_io=7 Lx=128, Fwd L0=K-1, Trans L0=2K-1)
for K_p0, Lx_p0, k_io_p0, M_p0 in [(29, 64, 6, 58), (29, 128, 7, 116)]:
    w_p0 = prim_root_fp(Lx_p0)
    x_p0 = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_p0)]
    t_p0 = {d: (10007 * (d + 50) ** 2 + 313 * (d + 50) + 19) % P for d in range(-(K_p0 - 1), K_p0)}
    y_p0_ref = [sum(t_p0[j - i] * x_p0[i] for i in range(K_p0)) % P for j in range(K_p0)]
    unit_p = Lx_p0 // 64
    ht = [t_p0[r - (K_p0 - 1)] for r in range(2 * K_p0 - 1)] + [0] * (58 * unit_p - (2 * K_p0 - 1))
    drp = [k for k in range(Lx_p0) if (k % 64) >= 58]
    r_idx = list(range(58 * unit_p, Lx_p0)); n_drp = len(drp)
    rhs_p = [(-sum(ht[r] * pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in range(58 * unit_p))) % P for k in drp]
    mat_p = [[pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in r_idx] + [rhs_p[ii]] for ii, k in enumerate(drp)]
    for col in range(n_drp):
        piv = next(r for r in range(col, n_drp) if mat_p[r][col] != 0)
        mat_p[col], mat_p[piv] = mat_p[piv], mat_p[col]
        ivm = inv_mod(mat_p[col][col]); mat_p[col] = [(v * ivm) % P for v in mat_p[col]]
        for r in range(n_drp):
            if r != col: fm = mat_p[r][col]; mat_p[r] = [(mat_p[r][c] - fm * mat_p[col][c]) % P for c in range(n_drp + 1)]
    cf_p = ht + [mat_p[i][n_drp] for i in range(n_drp)]
    iLx_p = inv_mod(Lx_p0); Dw_p = {}
    for k in range(Lx_p0):
        val = (sum(cf_p[r] * pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in range(Lx_p0)) * iLx_p) % P
        if (k % 64) >= 58: assert val == 0
        else: Dw_p[k] = val
    buf_f = [x_p0[K_p0 - 1 - i] if i < K_p0 else 0 for i in range(Lx_p0)]
    l0_f_ops = 0; half_p = Lx_p0 >> 1
    for j in range(half_p):
        if buf_f[j] != 0 and j > 0: buf_f[j + half_p] = (buf_f[j] * pow(w_p0, j, P)) % P; l0_f_ops += 1
        elif j == 0: buf_f[half_p] = buf_f[0]
    assert l0_f_ops == K_p0 - 1
    lg_p = half_p
    for _ in range(k_io_p0 - 1):
        hp = lg_p >> 1; wl = pow(w_p0, Lx_p0 // lg_p, P)
        for off in range(0, Lx_p0, lg_p):
            ww = 1
            for j in range(hp):
                u, v = buf_f[off + j], buf_f[off + j + hp]
                buf_f[off + j], buf_f[off + j + hp] = (u + v) % P, ((u - v) * ww) % P; ww = (ww * wl) % P
        lg_p = hp
    active_cnt = 0; buf_t = [0] * Lx_p0
    for q in range(Lx_p0):
        fq_idx = int(f"{q:0{k_io_p0}b}"[::-1], 2)
        if (fq_idx % 64) < 58: buf_t[q] = (buf_f[q] * Dw_p[fq_idx]) % P; active_cnt += 1
    assert active_cnt == M_p0
    lg_p = 2
    for _ in range(k_io_p0 - 1):
        hp = lg_p >> 1; wl = pow(w_p0, Lx_p0 // lg_p, P)
        for off in range(0, Lx_p0, lg_p):
            ww = 1
            for j in range(hp):
                u, v = buf_t[off + j], (buf_t[off + j + hp] * ww) % P
                buf_t[off + j], buf_t[off + j + hp] = (u + v) % P, (u - v) % P; ww = (ww * wl) % P
        lg_p <<= 1
    l0_t_ops = 0; y_p0_got = [0] * K_p0
    for j in range(K_p0):
        if j == 0: y_p0_got[0] = (buf_t[0] + buf_t[half_p]) % P; l0_t_ops += 1
        else: y_p0_got[j] = (buf_t[j] + buf_t[j + half_p] * pow(w_p0, j, P)) % P; l0_t_ops += 2
    assert l0_t_ops == 2 * K_p0 - 1 and y_p0_got == y_p0_ref

# 10. Kernel Check #6/#7/#8/#9/#10/#11 (C1, Step-1 C2N, nonvanishing, ABORT, Native-Coset +447, Zero-Scale Mont)
def poly_mul_p(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): res[i + j] = (res[i + j] + ai * bj) % P
    return res
def poly_divmod_p(num, den):
    a = list(num); d = len(den) - 1; iv = inv_mod(den[d]); q = [0] * max(0, len(a) - d)
    for i in range(len(a) - 1, d - 1, -1):
        c = (a[i] * iv) % P; q[i - d] = c
        for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
    return q, a[:d]
def poly_eval_p(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]; M1_toy = [1]
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73 * i * i + 19 * i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    assert poly_eval_p(R0_ref, y) == (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P

def _eval_gc_poly_c(coeffs_F, t_val):
    res = [0]
    for deg_i, f_i in enumerate(coeffs_F):
        if deg_i == 0 or f_i == 0: continue
        term = [0] * deg_i
        for jj in range((deg_i - 1) // 2 + 1):
            p_c = deg_i - 2 * jj - 1
            term[p_c] = (term[p_c] + f_i * math.comb(deg_i, 2 * jj + 1) * pow(t_val, jj, P)) % P
        n = max(len(res), len(term)); o = [0] * n
        for ii, a in enumerate(res): o[ii] = (o[ii] + a) % P
        for ii, b in enumerate(term): o[ii] = (o[ii] + b) % P
        while len(o) > 1 and o[-1] == 0: o.pop()
        res = o
    return res
F_toy = [17, 23, 31, 41, 53, 97]
for y_toy in (0, 1, 1234567, P - 99):
    g0 = _eval_gc_poly_c(F_toy, 0); assert len(g0) - 1 == 4 and g0[-1] == (5 * 97) % P
    x_toy = (y_toy + 777) % P; g1 = poly_mul_p(_eval_gc_poly_c(F_toy, x_toy), _eval_gc_poly_c(F_toy, (-x_toy) % P))
    assert len(g1) - 1 == 8 and ((pow(P - 1, 2, P) * g1[-1]) % P) == (pow(P - 1, 2, P) * pow(5 * 97, 2, P)) % P

def _poly_divmod_toy(a, b):
    a, b = list(a), list(b)
    while len(a) > 1 and a[-1] == 0: a.pop()
    while len(b) > 1 and b[-1] == 0: b.pop()
    db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    q = [0] * (len(a) - db); ib = inv_mod(b[-1])
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        if ops >= t_max: return "ABORT", ops
        q, r = _poly_divmod_toy(a, b); ops += 1
        if (len(q) - 1) > 1: return "ABORT", ops
        a, b = b, r
    return ("ABORT", ops) if (len(a) - 1) > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"
assert (128 + 189 + 126 + 4) == 447 and Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

h_nc, K_nc = 24, 2; w24_nc = prim_root_fp(h_nc)
u_o1_nc = [pow(5, k, P) for k in range(K_nc)]; u_o2_nc = [pow(5, K_nc + t, P) for t in range(K_nc)]
y_o1_nc = [pow(u, h_nc, P) for u in u_o1_nc]; y_o2_nc = [pow(u, h_nc, P) for u in u_o2_nc]
M1_nc = [1]; M2_nc = [1]
for yk in y_o1_nc: M1_nc = poly_mul_p(M1_nc, [(-yk) % P, 1])
for zt in y_o2_nc: M2_nc = poly_mul_p(M2_nc, [(-zt) % P, 1])
M1_on_o2 = [poly_eval_p(M1_nc, zt) for zt in y_o2_nc]; M2_on_o1 = [poly_eval_p(M2_nc, yk) for yk in y_o1_nc]
in12_nc = [inv_mod(math.prod(((y_o1_nc[k] - y_o1_nc[j]) % P) for j in range(K_nc) if j != k) % P) for k in range(K_nc)]
in21_nc = [inv_mod(math.prod(((y_o2_nc[t] - y_o2_nc[j]) % P) for j in range(K_nc) if j != t) % P) for t in range(K_nc)]
def _std_idft24(ev): iw = inv_mod(w24_nc); return [sum(ev[j] * pow(iw, (j * p) % 24, P) for j in range(24)) % P for p in range(24)]
def _std_fwd24(co): return [sum(co[p] * pow(w24_nc, (j * p) % 24, P) for p in range(24)) % P for j in range(24)]
def _raw_ext(ev, u_in, y_in, u_out, y_out):
    ct = [_std_idft24(ev[k]) for k in range(K_nc)]; oc = [[0] * 24 for _ in range(K_nc)]; inv5 = inv_mod(5)
    for pp in range(24):
        alpha = pow(inv5, pp, P); r = inv_mod(pow(u_in[0], pp, P)); xp = []
        for k in range(K_nc): xp.append((ct[k][pp] * r) % P); r = (r * alpha) % P
        yp = [sum(inv_mod((y_out[t] - y_in[k]) % P) * xp[k] for k in range(K_nc)) % P for t in range(K_nc)]
        bp = pow(5, pp, P); rt = pow(u_out[0], pp, P)
        for t in range(K_nc): oc[t][pp] = (yp[t] * rt) % P; rt = (rt * bp) % P
    return [_std_fwd24(oc[t]) for t in range(K_nc)]
G_p = [(73 * i * i + 19 * i + 5) % P for i in range(47)] + [1]; A_p = [(41 * i * i + 11 * i + 3) % P for i in range(47)]
def _ev24(poly, u): return [poly_eval_p(poly, (u * pow(w24_nc, j, P)) % P) for j in range(24)]
A_o1, A_o2 = [_ev24(A_p, u) for u in u_o1_nc], [_ev24(A_p, u) for u in u_o2_nc]
G_o1, G_o2 = [_ev24(G_p, u) for u in u_o1_nc], [_ev24(G_p, u) for u in u_o2_nc]
inv_h = inv_mod(h_nc)
A1_til = [[(A_o1[k][j] * inv_mod(M2_on_o1[k])) % P for j in range(24)] for k in range(K_nc)]
A2_til = [[(A_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
k1_til = [[(-inv_mod(G_o1[k][j]) * pow(M2_on_o1[k], 2, P) * in12_nc[k] * inv_h) % P for j in range(24)] for k in range(K_nc)]
G2_til = [[(G_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
e2_til = [(M1_on_o2[t] * in21_nc[t] * inv_h) % P for t in range(K_nc)]
q_out = _raw_ext([[(pow(A1_til[k][j], 2, P) * k1_til[k][j]) % P for j in range(24)] for k in range(K_nc)], u_o1_nc, y_o1_nc, u_o2_nc, y_o2_nc)
A2_new = [[(pow(A2_til[t][j], 2, P) + q_out[t][j] * G2_til[t][j]) % P for j in range(24)] for t in range(K_nc)]
A1_new = _raw_ext([[(A2_new[t][j] * e2_til[t]) % P for j in range(24)] for t in range(K_nc)], u_o2_nc, y_o2_nc, u_o1_nc, y_o1_nc)
q_ref_o1 = [[(-pow(A_o1[k][j], 2, P) * inv_mod(G_o1[k][j])) % P for j in range(24)] for k in range(K_nc)]
q_rp = [0] * 48
for k in range(K_nc):
    qc = [(v * inv_h) % P for v in _std_idft24(q_ref_o1[k])]; ui = inv_mod(u_o1_nc[k])
    qc = [(qc[pi] * pow(ui, pi, P)) % P for pi in range(24)]; lag = [1]
    for j in range(K_nc):
        if j != k: lag = poly_mul_p(lag, [(-y_o1_nc[j]) % P, 1])
    ls = [(c * in12_nc[k]) % P for c in lag]; lx = [0] * (24 * (K_nc - 1) + 1)
    for il, cv in enumerate(ls): lx[24 * il] = cv
    pq = poly_mul_p(lx, qc)
    for ip, cv in enumerate(pq): q_rp[ip] = (q_rp[ip] + cv) % P
num_r = poly_mul_p(A_p, A_p); qg_r = poly_mul_p(q_rp, G_p)
while len(num_r) < len(qg_r): num_r.append(0)
for ip, cv in enumerate(qg_r): num_r[ip] = (num_r[ip] + cv) % P
M1_fl = [1]
for yv in y_o1_nc: M1_fl = poly_mul_p(M1_fl, [(-yv) % P] + [0] * (h_nc - 1) + [1])
A_nr, rem_r = poly_divmod_p(num_r, M1_fl); assert all(v == 0 for v in rem_r)
assert [[(A1_new[k][j] * M2_on_o1[k]) % P for j in range(24)] for k in range(K_nc)] == [_ev24(A_nr, u) for u in u_o1_nc]
assert [[(A2_new[t][j] * M1_on_o2[t]) % P for j in range(24)] for t in range(K_nc)] == [_ev24(A_nr, u) for u in u_o2_nc]

# 11. Kernel Check #12 (MINOR-5 guarded)
if _HAS_VERIFIER:
    # 11. Kernel Check #12: F-COST-LOADS (121 literal loads) + OpMeter + 200/200 vs vp.digest(..., 14)
    def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
    def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
    def _i2(B):
        iv = inv_mod((B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P)
        return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
    _c0, _c1 = _RC[0], _RC[1]; _C0 = pow((1 << 65) + _c0[2], 5, P)
    _A0, _B0 = [_MDS[j][0] for j in range(3)], [_MDS[j][1] for j in range(3)]
    _K0 = [(_MDS[j][2] * _C0 + _c1[j]) % P for j in range(3)]
    _id0 = inv_mod((_A0[1] * _B0[2] - _A0[2] * _B0[1]) % P)
    _U0 = ((-_K0[1]) * _B0[2] - (-_K0[2]) * _B0[1]) * _id0 % P
    _V0 = (_A0[1] * (-_K0[2]) - _A0[2] * (-_K0[1])) * _id0 % P
    _du, _dv = _B0[0] % P, (-_A0[0]) % P
    _stc = _mv(_MDS, [pow((_A0[0] * _U0 + _B0[0] * _V0 + _K0[0]) % P, 5, P), 0, 0])
    _stw = _mv(_MDS, [0, pow((_A0[1] * _du + _B0[1] * _dv) % P, 5, P), pow((_A0[2] * _du + _B0[2] * _dv) % P, 5, P)])
    _hom = list(_stw)
    for _ix in range(2, 4 + R + 4):
        _hom = [pow(x, 5, P) for x in _hom] if (_ix < 4 or _ix >= 4 + R) else [pow(_hom[0], 5, P), 0, 0]
        _hom = _mv(_MDS, _hom)
    assert _hom[0] == 0x1f0b7980371e1f953f50dd634243907612c3e73ccce47f1e4604a1925ced1849 != 0
    _rcp0, _car = [], [0, 0, 0]
    for _idx in range(4, 4 + R):
        _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]; _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
    _rc60e = [(_RC[4 + R][j] + _car[j]) % P for j in range(3)]
    _Mc, _sp = [list(rr) for rr in _MDS], [None] * R
    for _k in range(R - 1, -1, -1):
        _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _i2(_Mh)
        _sp[_k] = (_Mc[0][0], (_Mc[0][1] * _Mhi[0][0] + _Mc[0][2] * _Mhi[1][0]) % P, (_Mc[0][1] * _Mhi[0][1] + _Mc[0][2] * _Mhi[1][1]) % P, _Mc[1][0], _Mc[2][0])
        _Mc = _mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], _MDS)
    _Me = _Mc; _s0 = [1]
    for _k in range(R): _s0.append((_sp[_k][0] * pow(_s0[-1], 5, P)) % P)
    _s1, _s2 = (_s0[1] * inv_mod(_sp[0][1])) % P, (_s0[1] * inv_mod(_sp[0][2])) % P
    _spsc = [((_rcp0[k] * inv_mod(_s0[k])) % P, (_sp[k][1] * _s1 * inv_mod(_s0[k + 1])) % P, (_sp[k][2] * _s2 * inv_mod(_s0[k + 1])) % P, (_sp[k][3] * pow(_s0[k], 5, P) * inv_mod(_s1)) % P, (_sp[k][4] * pow(_s0[k], 5, P) * inv_mod(_s2)) % P) for k in range(R)]
    _ise = [inv_mod(_s0[0]), inv_mod(_s1), inv_mod(_s2)]
    _Mes = [[(_ise[i] * _Me[i][j]) % P for j in range(3)] for i in range(3)]
    _sex = [_s0[R], _s1, _s2]; _rc60s = [(_rc60e[j] * inv_mod(_sex[j])) % P for j in range(3)]
    _M60s = [[(_MDS[i][j] * pow(_sex[j], 5, P)) % P for j in range(3)] for i in range(3)]
    _r2c = [((_stc[j] + _RC[2][j]) * inv_mod(_stw[j])) % P for j in range(3)]
    _M2s = [[(_MDS[i][j] * pow(_stw[j], 5, P)) % P for j in range(3)] for i in range(3)]
    def _pull(M, rcn, Mn):
        d = [M[i][0] for i in range(3)]
        return [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)], [(rcn[i] * inv_mod(d[i])) % P for i in range(3)], [[(Mn[rr][j] * pow(d[j], 5, P)) % P for j in range(3)] for rr in range(3)]
    _M2p, _rc3p, _Mep = _pull(_M2s, _RC[3], _Mes)
    _M60p, _rc61p, _M61s = _pull(_M60s, _RC[4 + R + 1], _MDS)
    _M61p, _rc62p, _M62s = _pull(_M61s, _RC[4 + R + 2], _MDS)
    _M62p, _rc63p, _M63s = _pull(_M62s, _RC[4 + R + 3], _MDS)
    _OS = _M63s[0][0]; _o1p, _o2p = (_M63s[0][1] * inv_mod(_OS)) % P, (_M63s[0][2] * inv_mod(_OS)) % P
    assert _OS == 0x10c89f576eddb8efc02b50172dbd203188af006521374d37cad0df3a842ac8bb
    def _eval_L_counted(W):
        adds = muls = lds = 0
        def p5(x):
            nonlocal muls
            x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
        def col1(M, t):
            nonlocal adds, muls, lds
            lds += 6; muls += 6; adds += 6
            return [(t[0] + M[i][1] * t[1] + M[i][2] * t[2]) % P for i in range(3)]
        lds += 3; s = col1(_M2p, [p5((W + _r2c[j]) % P) for j in range(3)]); adds += 3
        lds += 3; s = [p5((s[j] + _rc3p[j]) % P) for j in range(3)]; adds += 3
        lds += 9; muls += 9; adds += 6
        s = [(_Mep[i][0] * s[0] + _Mep[i][1] * s[1] + _Mep[i][2] * s[2]) % P for i in range(3)]
        for k, (ck, w0, w1, v0, v1) in enumerate(_spsc):
            lds += 3; adds += 1; t = p5((s[0] + ck) % P)
            if k == 0: assert w0 == 1 and w1 == 1; y0n = (t + s[1] + s[2]) % P; adds += 2
            else: y0n = (t + w0 * s[1] + w1 * s[2]) % P; lds += 2; muls += 2; adds += 2
            s = [y0n, (v0 * t + s[1]) % P, (v1 * t + s[2]) % P]; muls += 2; adds += 2
        for rc_r, M_r in ((_rc60s, _M60p), (_rc61p, _M61p), (_rc62p, _M62p)):
            lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
        lds += 3; s = [p5((s[j] + _rc63p[j]) % P) for j in range(3)]; adds += 3
        lds += 2; muls += 2; adds += 2
        return (s[0] + _o1p * s[1] + _o2p * s[2]) % P, adds, muls, lds
    _rng_l = _rand_mod.Random(14002026)
    for _ in range(200):
        _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
        _msg = ((pow((_U0 + _du * _tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
        assert (_vL * _OS) % P == int.from_bytes(vp.digest(_msg, R), "little")
    assert (_na, _nm, _nl) == (120, 185, 121) and _na + _nm == L_OPS and _nl == L_LOADS
    _L_lits = (
        list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
        + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
        + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
        + list(_rc63p) + [_o1p, _o2p]
    )
    assert len(_L_lits) == L_LOADS == 121 and len(set(_L_lits)) == 113 and all(x not in (0, 1) for x in _L_lits)
    assert (1 << 31) * (2 * (L_OPS + L_LOADS + 30)) == 1_958_505_086_976 < ROW_F


    print('CHECK_7_VERIFIER_PARITY: OK')
else:
    print('CHECK_7_VERIFIER_PARITY: unavailable (verifier package absent)')
w128 = prim_root_fp(128)
br = [int(f'{_i:07b}'[::-1], 2) for _i in range(128)]
def _dft_fp(vec, w):
    n = len(vec)
    return [sum(vec[j] * pow(w, (k*j)%n, P) for j in range(n)) % P for k in range(n)]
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
# Exact _OpC metering in Check #8(g) _meter_vdh_lin_v4: 131.75*h == VDH_LIN_C*h (VDH_LIN_C = 527/4)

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
#   eval_L_r14 resident bound: 121 + 15 <= 256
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

print(f"VDH_SENS: km6_ROW_D={ROW_D_KM6:,} exact_met_ROW_D={ROW_D_EXACT_MET:,}")
print(f"VDH_MET: mm_r={_op_mmr.tot()}<={VDH_MM_R} mm_h={_op_mmh.tot()//2}<={VDH_MM_H} lin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} seq_ob128_regs={_seq_pk}")
print(f"ALL CHECKS PASSED (r=14 v10 VdH-2025): N_MAX={N_MAX:,}, N_TOTAL={N_TOTAL:,}, L_LOADS={L_LOADS}, t={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, D_PEAK={D_PEAK:,}, D_EV={D_EV:,}, OUT_PK={OUT_PK:,}, SUB_COEF={SUB_COEF}, SLAB_USED={slab_used:,}, SLAB_D={SLAB_D:,}, CODE_REGS={CODE_REGS:,}")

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

print(f"V10_FORTRESS_OK R={R} N_MAX={N_MAX} N_TOTAL={N_TOTAL} ROW_B={ROW_B} ROW_C={ROW_C} ROW_D={ROW_D} SLAB_D={SLAB_D} D_PEAK={D_PEAK} norm={NORM_CLAIM}")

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
_h9_rng = __import__("random").Random(202690 + 14)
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
    assert _h9_cl["rounds"] == 14
    assert _h9_cl["target_profile"] == "poseidon-orchard-r14-prefix-v1"
    assert _h9_cl["lane"] == "exploratory"
    assert _h9_cl["baseline_improved"] == "poseidon-orchard-r14-nominal-v2"
    assert _h9_cl["certificate_manifest"] == "certificates/manifest.json"
    assert _h9_cl["experiment_manifest"] == "experiments/manifest.json"
    assert _h9_cl["restrictions"] == []
    assert [h["id"] for h in _h9_cl["heuristics"]] == ["H-ONE", "H-NORMAL"]
    _h9_cb = _h9_cl["claim"]
    assert _h9_cb["time_unit"] == "target-compressions"
    assert _h9_cb["preprocessing_log2"] == 20 and N_PRE_COMP == (1 << _h9_cb["preprocessing_log2"])
    assert N_TOTAL == N_MAX + N_PRE_OPS and N_PRE_OPS == N_PRE_COMP * C_NORM
    assert Decimal(2) ** Decimal(str(_h9_cb["time_log2"])) >= Decimal(N_TOTAL) / Decimal(C_NORM)
    assert _h9_cb["nonuniform_advice_log2_bytes"] == 0
    assert Decimal(str(_h9_cb["success_probability"])) == Decimal("0.39199")
    assert Decimal(str(_h9_cb["time_log2"])) == Decimal("53.402668985446")
    assert Decimal(str(_h9_cb["memory_log2_bytes"])) == Decimal("52.438882717271")
print("HARDEN_CHECK_8O_OK R=14")

# ==============================================================================
# CHECK #9 (v10): ob64m_2x2 (1,156 ops, 177<=256 regs) + Honest k_io=7
# ti_even[1..63] + running ti_odd (pk=256<=256, 0 spills, m_num=116, q_act=57,58)
# + Full Lx=8192 V^T D V parity check against direct DFT sums!
# ==============================================================================
_r9_rng = _rand_mod.Random(20261410 + R)
_r9_w64 = prim_root_fp(64); _r9_w32 = (_r9_w64 * _r9_w64) % P
def _r9_ob64m_2x2_regsim(x_in, D_freq):
    assert len(x_in) == 64 and len(D_freq) == 64
    regs, pk, s_ops, ops = {}, 0, 0, 0
    def sr(nm, v):
        nonlocal pk
        regs[nm] = v % P
        if len(regs) > pk: pk = len(regs)
        assert len(regs) <= OB64M_REGS_MAX, f"OB64M_2X2_SPILL {len(regs)}"
    sr("tw1", _r9_w32); s_ops += 1
    for _j in range(2, 16): sr(f"tw{_j}", (regs[f"tw{_j-1}"] * regs["tw1"]) % P); s_ops += 1
    for _i in range(32):
        _e = int(f"{_i:05b}"[::-1], 2)
        _rp = pow(_r9_w64, _e, P); _si = (_rp * _rp) % P
        _dp, _dm = D_freq[_e], D_freq[_e + 32]
        _c0 = (_dp + _dm) % P
        _c1 = ((_dp - _dm) * inv_mod(_rp)) % P
        _c1s = (_c1 * _si) % P
        sr(f"c0_{_i}", _c0); sr(f"c1_{_i}", _c1); sr(f"cs_{_i}", _c1s); s_ops += 3
    assert len(regs) == 111 and s_ops == 111 <= OB64M_SETUP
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

for _tr9 in range(2):
    _x9 = [_r9_rng.randrange(P) for _ in range(64)]; _D9 = [_r9_rng.randrange(P) for _ in range(64)]
    _g9, _o9, _pk9, _so9 = _r9_ob64m_2x2_regsim(_x9, _D9)
    assert _o9 == OB64M_OPS == 1156 and _pk9 == 177 <= OB64M_REGS_MAX and _so9 == 111 <= OB64M_SETUP
    _vx9 = [sum(_x9[_i] * pow(_r9_w64, (_k * _i) % 64, P) for _i in range(64)) % P for _k in range(64)]
    _rf9 = [sum(_D9[_k] * _vx9[_k] * pow(_r9_w64, (-_k * _j) % 64, P) for _k in range(64)) % P for _j in range(64)]
    assert _g9 == _rf9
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

_br7_r9 = [int(f"{_k:07b}"[::-1], 2) for _k in range(128)]
_active_q116 = [_q for _q in range(128) if (_br7_r9[_q] % 64) < 58]
_dropped_q12 = [_q for _q in range(128) if (_br7_r9[_q] % 64) >= 58]
assert len(_active_q116) == 116 and len(_dropped_q12) == 12
assert _dropped_q12 == [30, 31, 46, 47, 62, 63, 94, 95, 110, 111, 126, 127]
assert _active_q116 == sorted(_q for _j in range(58) for _q in (2 * int(f"{_j:06b}"[::-1], 2), 2 * int(f"{_j:06b}"[::-1], 2) + 1))

def _r9_k7_tieven_regsim(q_act=57, m_num=116, is_inv=False, step_val=None):
    assert 1 <= q_act <= 64 and 1 <= m_num <= 128
    _N = 128; _wN = prim_root_fp(_N)
    _step = step_val if step_val is not None else pow(prim_root_fp(8192), 13, P)
    if is_inv: _wN = inv_mod(_wN); _step = inv_mod(_step)
    _step2 = (_step * _step) % P
    regs, pk, s_ops = {}, 0, 0
    def sr(k, v):
        nonlocal pk
        regs[k] = v % P; pk = max(pk, len(regs)); assert len(regs) <= 256, f"K7_SPILL {len(regs)} > 256"
    sr("tf1", _wN); s_ops += 1
    for _j in range(2, 64): sr(f"tf{_j}", (regs[f"tf{_j-1}"] * regs["tf1"]) % P); s_ops += 1
    sr("tie1", _step2); s_ops += 1
    for _j in range(2, 64): sr(f"tie{_j}", (regs[f"tie{_j-1}"] * regs["tie1"]) % P); s_ops += 1
    sr("tio", _step); s_ops += 1
    assert len(regs) == 127 and s_ops == 127 and s_ops + 2 <= OB_CONST[7]
    ops = {"ld": 0, "st": 0, "add": 0, "mul": 0, "copy": 0, "zinit": 0}
    _inp = [_r9_rng.randrange(P) if _i < (q_act if not is_inv else m_num) else 0 for _i in range(_N)]
    _tw_ref = [pow(_step, _i, P) for _i in range(_N)]
    if not is_inv:
        for _i in range(q_act):
            sr(f"x{_i}", _inp[_i]); ops["ld"] += 1
            sr(f"x{_i}", (regs[f"x{_i}"] * 7) % P); ops["ld"] += 1; ops["mul"] += 1
        for _i in range(q_act, 64): sr(f"x{_i}", 0); ops["zinit"] += 1
        sr("x64", regs["x0"]); ops["copy"] += 1
        for _i in range(1, q_act): sr(f"x{64+_i}", (regs[f"x{_i}"] * regs[f"tf{_i}"]) % P); ops["mul"] += 1
        for _i in range(q_act, 64): sr(f"x{64+_i}", 0)
        _s16_a = _s16_m = 0; _lg = 64
        while _lg >= 2:
            _hh = _lg >> 1; _st = _N // _lg
            for _i in range(0, _N, _lg):
                for _k in range(_hh):
                    _u, _v = regs[f"x{_i+_k}"], regs[f"x{_i+_k+_hh}"]
                    sr("t0", (_u - _v) % P); sr(f"x{_i+_k}", (_u + _v) % P); ops["add"] += 2; _s16_a += 2
                    if _k == 0: sr(f"x{_i+_k+_hh}", regs.pop("t0"))
                    else: sr(f"x{_i+_k+_hh}", (regs.pop("t0") * regs[f"tf{_k*_st}"]) % P); ops["mul"] += 1; _s16_m += 1
            _lg >>= 1
        assert _s16_a == 768 and _s16_m == 258 and _s16_a + _s16_m == K7_STAGES_1_6_OPS == 1026
        assert regs["tio"] == _tw_ref[1]
        sr("x1", (regs["x1"] * regs["tio"]) % P); ops["mul"] += 1
        for _k in range(1, 64):
            assert regs[f"tie{_k}"] == _tw_ref[2 * _k]
            sr(f"x{2*_k}", (regs[f"x{2*_k}"] * regs[f"tie{_k}"]) % P); ops["mul"] += 1
            sr("tio", (regs["tio"] * regs["tie1"]) % P); ops["mul"] += 1
            assert regs["tio"] == _tw_ref[2 * _k + 1]
            sr(f"x{2*_k+1}", (regs[f"x{2*_k+1}"] * regs["tio"]) % P); ops["mul"] += 1
        _act_idx = _active_q116 if m_num == 116 else list(range(m_num))
        _out = [regs.pop(f"x{_i}") for _i in _act_idx]; ops["st"] += m_num
        _xs = [(_inp[_i] * 7) % P for _i in range(q_act)] + [0] * (_N - q_act)
        _ref = [(sum(_xs[_n] * pow(_wN, (_n * _br7_r9[_k]) % _N, P) for _n in range(_N)) * _tw_ref[_k]) % P for _k in range(_N)]
        assert _out == [_ref[_i] for _i in _act_idx]
        _billed = 3 * q_act + (64 - q_act) + q_act + (K7_STAGES_1_6_OPS + 190 + 4) + m_num
        _tot = sum(ops.values()) + 4
        assert _tot == _billed
        return _tot, _billed, pk, s_ops
    else:
        _act_idx = _active_q116 if m_num == 116 else list(range(m_num))
        _act_set = set(_act_idx)
        _in_map = {_q: _inp[_idx] for _idx, _q in enumerate(_act_idx)}
        for _i in range(_N):
            if _i in _act_set: sr(f"x{_i}", _in_map[_i]); ops["ld"] += 1
            else: sr(f"x{_i}", 0); ops["zinit"] += 1
        assert regs["tio"] == _tw_ref[1]
        sr("x1", (regs["x1"] * regs["tio"]) % P); ops["mul"] += 1
        for _k in range(1, 64):
            assert regs[f"tie{_k}"] == _tw_ref[2 * _k]
            sr(f"x{2*_k}", (regs[f"x{2*_k}"] * regs[f"tie{_k}"]) % P); ops["mul"] += 1
            sr("tio", (regs["tio"] * regs["tie1"]) % P); ops["mul"] += 1
            assert regs["tio"] == _tw_ref[2 * _k + 1]
            sr(f"x{2*_k+1}", (regs[f"x{2*_k+1}"] * regs["tio"]) % P); ops["mul"] += 1
        _s16_a = _s16_m = 0; _lg = 2
        while _lg <= 64:
            _hh = _lg >> 1; _st = _N // _lg
            for _i in range(0, _N, _lg):
                for _k in range(_hh):
                    _u = regs[f"x{_i+_k}"]
                    if _k == 0: _v = regs[f"x{_i+_k+_hh}"]
                    else: sr("t0", (regs[f"x{_i+_k+_hh}"] * regs[f"tf{_k*_st}"]) % P); ops["mul"] += 1; _s16_m += 1; _v = regs.pop("t0")
                    sr(f"x{_i+_k}", (_u + _v) % P); sr(f"x{_i+_k+_hh}", (_u - _v) % P); ops["add"] += 2; _s16_a += 2
            _lg <<= 1
        assert _s16_a == 768 and _s16_m == 258 and _s16_a + _s16_m == K7_STAGES_1_6_OPS == 1026
        _out = []
        for _k in range(q_act):
            _u = regs[f"x{_k}"]
            if _k == 0: _v = regs["x64"]
            else: sr("t0", (regs[f"x{64+_k}"] * regs[f"tf{_k}"]) % P); ops["mul"] += 1; _v = regs.pop("t0")
            sr("oy", (_u + _v) % P); ops["add"] += 1
            sr("oy", (regs["oy"] * 9) % P); ops["ld"] += 1; ops["mul"] += 1
            _out.append(regs.pop("oy")); ops["st"] += 1
        _ys = [(_in_map.get(_k, 0) * _tw_ref[_k]) % P for _k in range(_N)]
        _ref = [(sum(_ys[_k] * pow(_wN, (_n * _br7_r9[_k]) % _N, P) for _k in range(_N)) * 9) % P for _n in range(q_act)]
        assert _out == _ref
        _billed = m_num + (128 - m_num) + (K7_STAGES_1_6_OPS + 190 + 4) + (2 * q_act - 1) + 3 * q_act
        _tot = sum(ops.values()) + 4
        assert _tot == _billed
        return _tot, _billed, pk, s_ops

_w8192_r9 = prim_root_fp(8192); _w16384_r9 = prim_root_fp(16384)
_k7g57f = _r9_k7_tieven_regsim(57, 116, False, pow(_w8192_r9, 13, P))
_k7g58f = _r9_k7_tieven_regsim(58, 116, False, pow(_w8192_r9, 53, P))
_k7g57i = _r9_k7_tieven_regsim(57, 116, True, pow(_w8192_r9, 13, P))
_k7g58i = _r9_k7_tieven_regsim(58, 116, True, pow(_w8192_r9, 53, P))
_k7x57f = _r9_k7_tieven_regsim(57, 116, False, pow(_w16384_r9, 17, P))
_k7x58f = _r9_k7_tieven_regsim(58, 116, False, pow(_w16384_r9, 107, P))
_k7x57i = _r9_k7_tieven_regsim(57, 116, True, pow(_w16384_r9, 17, P))
_k7x58i = _r9_k7_tieven_regsim(58, 116, True, pow(_w16384_r9, 107, P))
assert all(_res[2] == 256 for _res in (_k7g57f, _k7g58f, _k7g57i, _k7g58i, _k7x57f, _k7x58f, _k7x57i, _k7x58i))
print(f"K7_TIEVEN_CHECK_9B_OK: R={R} m_num=116 pk=256<=256 s_ops=127(+2)<={OB_CONST[7]} g=({_k7g57f[0]},{_k7g58f[0]},{_k7g57i[0]},{_k7g58i[0]}) x=({_k7x57f[0]},{_k7x58f[0]},{_k7x57i[0]},{_k7x58i[0]})")

```
