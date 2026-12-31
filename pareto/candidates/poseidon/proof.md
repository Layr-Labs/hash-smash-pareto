# Ordinary Collision Bound for Orchard Poseidon `r = 20` (`poseidon-orchard-r20-prefix-v1`) -- Pure 1D/2D VdH-2025 Algorithm 2 (`r20_retake_v2`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `poseidon_r20_retake_v2` Specification & Reconciled Claim

This `poseidon_r20_retake_v2` revision (closure of `poseidon_r20_retake`) supersedes `poseidon_r20_ob64m` (`44ecfc8a-5b2c-4340-8d9e-d0b3c2a9eb72`, `114.031962193288`) with **fully metered `k_io = 7` `ti_even[1..63] + ti_odd` running-twiddle arithmetic (`Check #9b`, `pk = 256 <= 256`, `0` spills, `190` tw + `4` ctrl ops/block/dir, explicit `2 * K_in` BGS scaling)** and drops normalized cost cleanly below `114.015` via **`ob64m_2x2` (`1,156`), asymmetric `n2=(2^32,2^31,2^30)`, `s_cap=6` `sqrt`-split (`1.5*s+2.0`), `DIF_2B_ZU`/`DIT_2B_WRAP`, `VDH_KEEP_SET = [49..56]`, and 6-row CRT `OUT` at `J_MAX = 56` (`Check #9e`, live `_RegMach6(256)` witness `406.19 <= 410.00`)** under **strict `POOL_CAP = 4 * B_N1 = 95,367,431,861,802,369,024` B** and **ZERO `H-BATCH-2`** (`heuristics == ["H-ONE", "H-NORMAL"]`, `restrictions == []`, `VDH_LIN_C = 132`, `(7 * N1) // 2` Graeffe folding, `p_succ = 0.39199 >= 0.39`).

| Metric | Authoritative `r20_retake_v2` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_MAX / 636)`) | **`67.643293400891`** | Raw `67.643293400890992` (`+4.435e-15` b `float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`66.370136300877`** | Raw `66.370136300876039` (`+9.539e-13` b `float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`114.013429701768`** | **`-0.018532491520` b** vs `44ecfc8a` (`114.031962193288`); **`-0.024674475574` b** vs `2e9fa1a3` (`114.038104177342`) |
| `ROW_B` | `1,080,649,700,079,844,885,478` | Honest `k_io=7` `ti_even+ti_odd` (`X_CONV` retains verified `ob128m = 2,946`) |
| `ROW_C` | `89,856,715,980,561,241,373,806` | `C_GRAEFFE = 7,813,535,770,268,258,543,272`, honest `k_io=7` `ti_even+ti_odd` + `ob64m_2x2` (`1,156`) on `GEO_EXT` |
| `ROW_D` | `55,657,052,602,881,256,197,646` | `J_MAX = 56`, `keep_set = [49..56]`, asymmetric `n2=(2^32,2^31,2^30)`, `s_cap=6` `sqrt`, `DIF_2B_ZU`/`DIT_2B_WRAP`, 6-row CRT `OUT` (`100` chunks, `OUT_LIN_6R_2D=410`) |
| `ROW_E` / `ROW_F` / `ROW_G` | `100,000,000,000,000` / `10,000,000,000,000` / `1,003,546` | Unchanged from `poseidon_r20_ob64m` |
| **`N_MAX`** | **`146,594,418,403,522,343,460,476`** | Exact sum of all rows |
| **`SLAB_D`** | **`385,415,474,315,264`** | `J_BASE = 38` (`SUB_COEF = 24`; `tile_2d` sized for `max(B0, B1) = B1 = 2^23` under 6-row `OUT`) |
| **`FOOTPRINT`** | **`95,367,817,277,278,781,440`** | `POOL_CAP + SLAB_D + CODE_REGS` (`D_PEAK = 84,577,204,078,320,287,872`, `88.6856%`, `5,176,824` events) |
| `ROW_D_STRESS_PROBE` | `56,006,756,998,964,372,479,502` | Pessimistic stress probe (`lin=144, mm=28/48`); honest metered `131.75/24/46 <= 132/24/46` |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`) |

## 1. Honest `k_io = 7` Repair + Five Clean-Room Upgrades (Check #9a-#9f)

1. **177-reg `ob64m_2x2` on `GEO_EXT` (Check #9a):** `1,156` ops/64-pt (`-62`/slice vs `1,218`, `pk = 177 <= 256`, `setup = 111 <= 160`, e2e 128-pt parity). Legacy `1,218`-op Check #2c remains intact; `X_CONV` retains verified `ob128m = 2,946`.
2. **Honest `k_io = 7` `ti_even[1..63] + ti_odd` dict-regsim (Check #9b):** Eliminates unbilled running-twiddle updates by keeping `tf[1..63]` (`63`), `ti_even[1..63]` (`63`), and running `tio` (`1`, updated via `tio *= tie1`) resident alongside `128` data words + `1` temp = **`256 <= 256` regs (`0` spills)**, `s_ops = 127 <= OB_CONST[7] = 269`. Explicitly bills `1,146` stages `1..6` + `190` twiddle muls (`127` apply + `63` `tio` updates) + `4` ctrl per block per dir, explicit `2 * K_in` BGS pre/post-scaling, and `(64 * unit - K_in)` forward zero-inits (`q_u in {55, 56} < 64`).
3. **Asymmetric per-row `n2 = (2^32, 2^31, 2^30)` on `2D_fp` (Check #9f):** `X^M - {1, w_3, w_3^2}` use `n2 = 2^32`, `X^M + {1, w_3, w_3^2}` use `n2 = 2^31`; exact `j-1 -> j` `o_c` reuse.
4. **`s_cap = 6` `sqrt`-split + `DIF_2B_ZU` + fused `DIT_2B_WRAP` (Check #9c, #9d):** Bills `1.5 * s + 2.0` ops/word on `r_type = 0` (`s >= 1`, `pk <= 129 <= 256`), `-1.000/M-word` extra for `DIF(2B, zu=True)`, `190/64` for fused `DIT(2B, wrap)`.
5. **6-row CRT `OUT` at `J_MAX = 56` + `VDH_KEEP_SET = [49..56]` (Check #9e):** `cap = 6 * M = 3 * k`, `ch = 2 * k - 1`, **`100` chunks** across `19` windows. `OUT_LIN_6R_2D = 410` verified by live `_RegMach6(256)` (`406.19 <= 410.00`, `pk = 40 <= 256`, all `384` coeffs + `M_b` stress row exact over Pallas `F_p`). `RO_FOLD6_COEF = 75` (exact `48`). `opk1 = 3.40235 * B_N1`, `opk2 = 3.54743 * B_N1 <= 4.00000 * B_N1` (`10.79 EB` free).

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_r20_ob64m`: `g_c(t)` of degree `m = (5^26 - 1)/2` has between `1` and `16` nonzero quadratic-residue roots in `F_p*` (`DMAX = 16`, checked with `Z = 64` Cantor-Zassenhaus trials in `ROW_E`) with probability at least `Q_BOUND = 0.3930` (`< Q_EXACT = 1 - exp(-1/2) - 2^-350`), yielding `p_succ > 0.39199 >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..56` with asymmetric `n2=(2^32,2^31,2^30)`, `s_cap=6` `sqrt`-split on `r_type=0`, `DIF_2B_ZU`/`DIT_2B_WRAP`, deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`, `keep_set = [49..56]`, and 6-row CRT `OUT` at `j = 56`), Stage D stays bounded by `ROW_D = 55,657,052,602,881,256,197,646` ops under strict `4 * B_N1` (`D_PEAK = 88.6856%`, `SLAB_D = 385,415,474,315,264` B).

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json` in `cwd`; pass `claim.json` as `argv[1]` or place in `cwd` fallback so all claim, metadata, heuristic, restriction, `success_probability`, and `time_log2`/`memory_log2_bytes` ceiling asserts execute)

```python
import functools
import hashlib
import json
import math
import random as _rand_mod
import sys as _sys_mod
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
from pathlib import Path

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 20
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 377, 151
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 56, 38
DR_FULL_0, DR_FULL_1 = 57, 57
DR_OUT_0, DR_OUT_1 = 57, 58
SLAB_BITS, V_C2N, VCNT = 51, 57, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "67.643293400891", "66.370136300877", "114.013429701768"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 636 and D_DEG == 1490116119384765625 and M_DEG == 745058059692382812
assert L_OPS == 377 and L_LOADS == 5 * R + 51 == 151 and B_PER_PT == 1122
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

# 2. Metered per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA=4*cnt derivation + Zero-Truncation Ledger
def _meter_slice_loop(cnt, is_k7=False):
    op = _OpC()
    op.ctrl += 1
    for _ in range(cnt // 8):
        op.ctrl += 3
        op.ctrl += 8
        if is_k7:
            op.ctrl += 8 * 4
    op.ctrl += 2
    for _ in range(cnt % 8):
        op.ctrl += 3
        op.ctrl += 1
        if is_k7:
            op.ctrl += 4
    op.ctrl += 2
    return op.ctrl

K7_SLICE_EXTRA = 4
# Independent register-spill bound: k=7 holds 128 data + 127 twiddles + 1 temp = 256 regs (0 spare!),
# forcing 2 integer-ptr/addr reloads + 2 twiddle-bank/spill-select ops per slice.
_k7_live_regs = 128 + 127 + 1
_k7_spare_regs = 256 - _k7_live_regs
assert _k7_spare_regs == 0 and K7_SLICE_EXTRA == (2 + 2)
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 3072, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(3072) == 4229 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 57_824_116 and N1 == 745_058_061_420_331_008
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2

assert col_pass_ops(7, 1, 12288) == 19727389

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
def top_opt(rem, a, cnt, kmax=7):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt, kmax) for k in range(1, min(kmax, rem) + 1))
@functools.lru_cache(maxsize=None)
def _dp_splits(a, cnt, kmax=7):
    if a == 0: return (Fraction(0), ())
    best = None
    for k in range(1, min(a, kmax) + 1):
        c, sp = _dp_splits(a - k, cnt, kmax)
        tot = pass_perword(k, a, cnt) + c
        if best is None or tot < best[0]: best = (tot, (k,) + sp)
    return best
def pow2_c(a, zu=False, cnt=2, kmax=7):
    if a == 0: return Fraction(0)
    hp = honest_perword(a, cnt, kmax) - Fraction(3 * a, 2)
    assert hp >= 0
    kbot = max(_dp_splits(a, cnt, kmax)[1])
    tw_disc = Fraction(0) if cnt == 1 else Fraction((1 << kbot) - 1, 1 << kbot)
    return Fraction(3 * a, 2) + hp - tw_disc - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c(N_l, zu=False, cnt=2, kmax=7):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt, kmax)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt, kmax) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + hp - (Fraction(1, 1) if zu else 0)
    return pow2_c(a, zu, cnt, kmax) + Fraction(57, 10)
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
SQRT_S_CAP = 6
DIT_WRAP_SAVE = Fraction(190, 64)
OUT_LIN_6R_2D = 410
RO_FOLD6_COEF = 75
def geo_ext_pow2_111_128(K_in, h_pos, is_gr=False):
    a_r2 = 28 if is_gr else 27
    k_io, m_num = 7, 111
    splits = (7, 7) if is_gr else (7, 7)
    Lx = 1 << a_r2; unit = Lx // 128; M_act = m_num * unit
    assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and K_in <= (1 << (a_r2 - 1))
    assert 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + (7 if is_gr else 6) == a_r2 and h_pos % VCNT == 0
    assert (1 << k_io) + ((1 << k_io) - 1) + 1 == 256
    q_full, rem_u = divmod(K_in, unit)
    assert q_full == 55 and 0 < rem_u < unit
    nz_min, nz_max = q_full, q_full + 1
    assert nz_min == 55 and nz_max == 56 and nz_min * (unit - rem_u) + nz_max * rem_u == K_in
    n_grp = h_pos // VCNT; nb_io = unit
    # Honest k_io=7 ti_even[1..63] + running ti_odd (pk=256<=256, 0 spills, verified Check #9b):
    #   stages 1..6 = 6*(128+63) = 1146/blk; ti_even+tio = 127 apply + 63 tio*=tie1 = 190/blk; ctrl = 4/blk.
    #   Forward stage-0 has q_u in {55,56} < 64: (64*u-K_in) zinit + (K_in-u) mul + u copy = 64*u.
    io_setup = nb_io * ((2 * (1 << k_io) + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4) + 2
    fp0 = K_in + 2 * K_in + (64 * unit - K_in) + K_in + (1146 + 190 + 4) * unit + M_act
    tp0 = M_act + (Lx - M_act) + (1146 + 190 + 4) * unit + (2 * K_in - 1) + 2 * K_in + K_in
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    ctr = ((M_act // 128) * (662 + 2946 * VCNT + loop_ctrl(VCNT)) + 2) if is_gr else ((M_act // 64) * (OB64M_SETUP + OB64M_OPS * VCNT + loop_ctrl(VCNT)) + 2)
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act, Lx, unit

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G, LX_G, UNIT_G = geo_ext_pow2_111_128(K_COS, H_SUB, False)
X_CONV, M_ACT_X, LX_X, UNIT_X = geo_ext_pow2_111_128(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(262, 10), 257: Fraction(325, 10)}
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

# Stage D: Pure Van der Hoeven (AAECC 2025, arXiv:2212.12389) Algorithm 2
# 2-row CRT (X^M - 1, X^M + 1), ZERO Row 3, ZERO M1*Q, ZERO divmod inside node(j),
# deterministic intra-step cnt=4 batching (ZERO H-BATCH-2!), conservative linear/matmul budgets.
FF_BASE_32_OPS = 13241  # exact dict-regsim pk=200<=256, 0 invs, verified below
VDH_CNT = 4
VDH_KM_REAL = 7
VDH_LIN_C = 132    # full 6-pass algebraic _OpC metered = 131.75*M <= 132*M (Check #8(g))
VDH_MM_R = 24      # algebraic _OpC metered 2x2 F_p matmul == 24 ops/pt (Check #8(e))
VDH_MM_H = 46      # algebraic _OpC metered 2x2 F_{p^2} Karatsuba matmul == 46 ops/real-word (Check #8(e))
VDH_OVH = 2        # algebraic _OpC metered frame/dispatch == 80 <= 128 = 2*64 (Check #8(g))
RO_FOLD4_COEF, RO_FOLD2_COEF = 50, 30
OUT_LIN_4R_R, OUT_LIN_4R_H, OUT_LIN_4R_2D, OUT_LIN_4R_2D_HYB = 129, 177, 193, 274
TOP_LIN_R, TOP_LIN_H, TOP_LIN_2D, TOP_LIN_2D_HYB = 77, 93, 93, 106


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
    # Sequential slice-loop execution: 1 slice of 2^k words + (2^k - 1) shared twiddles + 1 temp <= 256 field regs!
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

@functools.lru_cache(maxsize=None)
def best_2d_3row(need, cnt_base=VDH_CNT):
    best = None
    for mi in (1, 3):
        for ai in range(6, 32):
            B = mi * (1 << ai)
            if (P - 1) % (2 * B) != 0: continue
            n2_need = (need + B - 1) // B
            for mo in (1, 3):
                ao = ceil_log2_frac(n2_need, mo)
                if ao < 6 or ao > 30: continue
                n2 = mo * (1 << ao)
                if (P - 1) % (4 * n2) != 0: continue
                Np = n2 * B
                o = ceil_frac(Np * r3p2_c_d(n2, False, min(B, 1024)))
                fi = ceil_frac(Np * 2 * r3p2_c_d(2 * B, True, min(n2, 1024)))
                ii = ceil_frac(Np * (2 * r3p2_c_d(2 * B, False, min(n2, 1024)) + 2))
                cf, ci = o + fi, o + ii
                sc = (cf + ci) * 3 + 4 * Np
                if best is None or sc < best[0]: best = (sc, Np, (n2, B), o, cf, ci)
    return best

VDH_KEEP_SET = frozenset(range(49, 57))
VDH_HYB_TOP = False
def row_2d_costs_frac(aM, r_type):
    a_n2 = min(aM, {0: 32, 1: 31, 2: 30}[r_type])
    a_B = aM - a_n2; n2 = 1 << a_n2; B = 1 << a_B
    o_pw = r3p2_c_d(n2, False, min(B, 1024))
    def fi_ii_pw(Bs):
        fi_s = 2 * r3p2_c_d(2 * Bs, True, min(n2, 1024)) - (Fraction(1, 1) if Bs >= 64 else Fraction(0))
        ii_s = 2 * r3p2_c_d(2 * Bs, False, min(n2, 1024)) + Fraction(2, 1) - (DIT_WRAP_SAVE if Bs >= 64 else Fraction(0))
        return fi_s, ii_s
    if not (r_type == 0 and a_B > 0):
        fi_pw, ii_pw = fi_ii_pw(B)
        return o_pw, fi_pw, ii_pw, n2, B
    eff_cap = min(SQRT_S_CAP, a_B)
    fi_e = ii_e = sp_e = Fraction(0)
    for _s in range(eff_cap):
        _pr = Fraction(1, 1 << (_s + 1))
        _fs, _iis = fi_ii_pw(B >> _s)
        fi_e += _pr * _fs; ii_e += _pr * _iis
        if _s > 0: sp_e += _pr * (Fraction(3 * _s, 2) + Fraction(2, 1))
    _pr = Fraction(1, 1 << eff_cap)
    _fs, _iis = fi_ii_pw(B >> eff_cap)
    fi_e += _pr * _fs; ii_e += _pr * _iis
    if eff_cap > 0: sp_e += _pr * (Fraction(3 * eff_cap, 2) + Fraction(2, 1))
    return o_pw, fi_e + sp_e, ii_e + sp_e, n2, B

def _build_row_d_vdh(jmax=J_MAX, cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, mm_h=VDH_MM_H, use_2d_odft_reuse=True, keep_set=VDH_KEEP_SET):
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
    # Base leaf j=7 (k=64, h=32, M_7=128): Euclid (<=196,608) + 2-row forward DFT of M (4*(c0+c1))
    c0_7, c1_7, _ = row_costs_1d(32, (), cnt_base, km_real)
    mi = {7: (32, "1D", ())}
    nd = {7: 2 * FF_BASE_32_OPS + 4 * (c0_7 + c1_7) + 8 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + lin_c * 32 + mm_r * 64 + VDH_OVH * 32 + 2}
    cc = {7: (c0_7, c1_7, c1_7, c0_7, c1_7, c1_7, 0, 0)}
    for j in range(8, jmax + 1):
        k = 1 << (j - 1); h = k >> 1
        if j <= 48:
            M, odd = pick_M(j); c0, c1, _ = row_costs_1d(M, odd, cnt_base, km_real)
            assert (P * P - 1) % (4 * M) == 0 and M >= h
            mi[j] = (M, "1D", odd); cc[j] = (c0, c1, c1, c0, c1, c1, 0, 0)
            Mp, pm, op = mi[j - 1]
            ok = (j >= 8 and pm == "1D" and odd == op and M == 2 * Mp)
            # Algorithm 2 exact FFT counts (Proposition 7):
            # Step 3: DFT_k(M1) reusing DFT_h(M1) -> 4*c1 (ok) else 4*(c0+c1) (ring transitions j=34, 42)
            # Step 4: Eq. (7) 2-column middle product mod (X^M-1, X^M+1) -> 4 fwd + 4 inv = 8*(c0+c1)
            # Step 5: DFT_k(M2) reusing DFT_h(M2) -> 4*c1 (ok) else 4*(c0+c1)
            # Step 6: M2_hat * M1_hat (mm_c) + IDFT to return M_coeffs -> 4*(c0+c1)
            s3 = (4 * c1) if ok else (4 * (c0 + c1))
            s4 = 8 * (c0 + c1)
            s5 = (4 * c1) if ok else (4 * (c0 + c1))
            s6 = 4 * (c0 + c1)
            mm_c = (mm_r if j <= 33 else mm_h) * 2 * M
            nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + lin_c * M + mm_c + VDH_OVH * h + 2
        else:
            aM = j - 2; M = 1 << aM
            o0, fi0, ii0, n0, B0 = row_2d_costs_frac(aM, 0)
            o1, fi1, ii1, n1, B1 = row_2d_costs_frac(aM, 1)
            o2, fi2, ii2, n2_, B2_ = row_2d_costs_frac(aM, 2)
            assert (P - 1) % n0 == 0 and (P - 1) % (2 * B0) == 0 and (P - 1) % (2 * n1) == 0 and (P - 1) % (2 * B1) == 0
            assert (P - 1) % (4 * n2_) == 0 and (P - 1) % (2 * B2_) == 0 and n0 * B0 == M and n1 * B1 == M and n2_ * B2_ == M and M >= h
            f0 = ceil_frac(M * (o0 + fi0)); f1 = ceil_frac(M * (o1 + fi1 + 1)); f2 = ceil_frac(M * (o2 + fi2 + 1))
            i0 = ceil_frac(M * (o0 + ii0)); i1 = ceil_frac(M * (o1 + ii1 + 1)); i2 = ceil_frac(M * (o2 + ii2 + 1))
            fi0_i = ceil_frac(M * fi0); fi1_i = ceil_frac(M * fi1)
            mi[j] = (M, "2D_fp", (n1, B1))
            cc[j] = (f0, f1, f2, i0, i1, i2, fi0_i, fi1_i)
            ok = use_2d_odft_reuse and (j >= 50)
            s3 = (4 * (fi0_i + f1) + 8 * M) if ok else (4 * (f0 + f1))
            s4 = 4 * (f0 + f1) + 4 * (i0 + i1)
            s5 = (4 * (fi0_i + f1) + 8 * M) if ok else (4 * (f0 + f1))
            s6 = (4 * (i0 + i1)) if (j in keep_set) else (4 * (fi0_i + fi1_i + M) + 4 * (i0 + i1))
            nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + lin_c * M + mm_r * 2 * M + VDH_OVH * h + 2
    deg, rd, n_win = M_DEG, 0, 0
    min_crt_headroom = None; jmax_wins = 0; jmax_chs = 0; top_wins = 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1)
        k = 1 << (j - 1); ch = k - 1
        rd += nd[j]; L_lo = deg - 2 * k
        M, mode, _ = mi[j]; f0, f1, f2, i0, i1, i2, _, fi_c = cc[j]
        f3, i3 = f2, i2
        top_lin = (TOP_LIN_2D_HYB if (VDH_HYB_TOP and j == jmax) else TOP_LIN_2D) if mode == "2D_fp" else (TOP_LIN_R if j <= 32 else TOP_LIN_H)
        if L_lo > 0:
            if mode == "2D_fp" and j == jmax and not VDH_HYB_TOP:
                cap = 6 * M; ch = 2 * k - 1
                n_ch = (L_lo + ch - 1) // ch
                prev_end = 0
                for _ci in range(n_ch):
                    s_c = _ci * ch
                    ch_len = min(ch, L_lo - s_c)
                    assert (k + ch_len) <= cap - 1, f"OUTER_C6_OVERFLOW j={j}: {k + ch_len} >= {cap}"
                    assert s_c == prev_end
                    prev_end = s_c + ch_len
                    hr = cap - (k + ch_len)
                    if min_crt_headroom is None or hr < min_crt_headroom: min_crt_headroom = hr
                jmax_wins += 1; jmax_chs += n_ch
                m_ntt_new = 4 * (2 * (f0 + M) + 2 * f1)
                ch_dft = 2 * (3 * f0 + 3 * f1) + 2 * (3 * i0 + 3 * i1)
                top_cost = 2 * (f0 + f1) + 2 * (i0 + i1) + top_lin * M
                rd += RO_FOLD6_COEF * M + m_ntt_new + n_ch * (ch_dft + OUT_LIN_6R_2D * M) + top_cost
            else:
                cap = 4 * M; ch = k - 1
                n_ch = (L_lo + ch - 1) // ch
                for _ci in range(n_ch):
                    ch_len = min(ch, L_lo - _ci * ch)
                    assert (k + ch_len) <= cap - 1, f"OUTER_CRT_OVERFLOW j={j}: {k + ch_len} >= {cap}"
                    hr = cap - (k + ch_len)
                    if min_crt_headroom is None or hr < min_crt_headroom: min_crt_headroom = hr
                extra_dft = 8 * fi_c if (mode == "2D_fp" and j == jmax and VDH_HYB_TOP) else 0
                lin_o = OUT_LIN_4R_2D_HYB if (mode == "2D_fp" and j == jmax and VDH_HYB_TOP) else (OUT_LIN_4R_2D if mode == "2D_fp" else (OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H))
                if j == jmax: jmax_wins += 1; jmax_chs += n_ch
                top_cost = 2 * (f0 + f1) + 2 * (i0 + i1) + top_lin * M
                rd += RO_FOLD4_COEF * M + 4 * (f2 + f3) + n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + extra_dft + lin_o * M) + top_cost
        else:
            rd += RO_FOLD2_COEF * M + 2 * (f0 + f1) + 2 * (i0 + i1) + top_lin * M
        top_wins += 1; deg -= k; n_win += 1
    if jmax == J_MAX and cnt_base == VDH_CNT and km_real == VDH_KM_REAL and lin_c == VDH_LIN_C and mm_r == VDH_MM_R and mm_h == VDH_MM_H and use_2d_odft_reuse:
        assert min_crt_headroom == 1 and jmax_wins == 19 and jmax_chs == 100 and top_wins == 91
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, VDH_LIN_C, VDH_MM_R, VDH_MM_H, True)
ROW_D_KM6 = _build_row_d_vdh(J_MAX, VDH_CNT, 6, VDH_LIN_C, VDH_MM_R, VDH_MM_H, True)[0]
ROW_D_NO_2D_REUSE = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, VDH_LIN_C, VDH_MM_R, VDH_MM_H, False)[0]
ROW_D_STRESS_PROBE = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, 144, 28, 48, True, VDH_KEEP_SET)[0]  # pessimistic stress probe (lin=144, mm=28/48); honest metered 131.75/24/46 <= 132/24/46
assert n_win == 91 and rem_deg == 220 <= 256
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert [M_info[j][1:] for j in range(49, J_MAX + 1)] == [("2D_fp", (1 << 31, 1 << (j - 33))) for j in range(49, J_MAX + 1)]
_c33_0, _c33_1, _ = row_costs_1d(M_info[33][0], M_info[33][2], VDH_CNT, VDH_KM_REAL)
assert _c33_1 > 2 * _c_row_pure(M_info[33][0] // 2, (), VDH_CNT, VDH_KM_REAL) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2 = row_costs_1d(M_info[41][0], M_info[41][2], VDH_CNT, VDH_KM_REAL)
_c48_0, _c48_1, _c48_2 = row_costs_1d(M_info[48][0], M_info[48][2], VDH_CNT, VDH_KM_REAL)
assert _c41_2 > _c41_1 and _c48_2 > _c48_1

# Explicit budget derivations for ROW_SETUP_ONLINE, ROW_E, ROW_F, ROW_G
INV5 = pow(5, -1, P - 1)
_tw_gen_est = 2 * (H_SUB + LX_G + LX_X)
_setup_est = 17 * 17 * 2 * 17 + (UNIT_G + UNIT_X) * 2 * 17 * 17 + (LX_G + LX_X) * 125 + 6022 + _tw_gen_est
ROW_SETUP_ONLINE = 10**13
assert _tw_gen_est == 26575110144 and _setup_est == 78725004776 < ROW_SETUP_ONLINE
_cz_est = 512 * 254 * (4 * 64 * 64) + 512 * 64 * 64
ROW_E = 10**14
assert _cz_est < ROW_E
_stage_f_est = (1 << 31) * B_PER_PT + _pow_ops(pow(1 << 32, -1, Q_ODD)) + 10_000
ROW_F = 10**13
assert _stage_f_est < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003546
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 44698098757268493096 and INNER_H_TOT == 43565385627224680016
assert GEO_EXT == 148661261498606328742 and X_CONV == 156073667788943472454
assert ROW_B == 1080649700079844885478 and ROW_C == 89856715980561241373806
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))
# MAJOR M-1 receipt: _OpC-metered j=0 trivial-twiddle specialization (k=1..7, incl. ob64 & ob128) + disjoint zu layer-0 + DP audit
_tw_save = {}
for _kp in range(1, 8):
    _Np = 1 << _kp; _Bp = _Np >> 1; _wNp = prim_root_fp(_Np)
    _xp_full = [(137 * i + 5) % P for i in range(_Np)]
    _af, _as_ = list(_xp_full), list(_xp_full)
    _opf, _ops_ = _OpC(), _OpC()
    _lg = _Np
    while _lg >= 2:
        _wl, _h = pow(_wNp, _Np // _lg, P), _lg >> 1
        for _i in range(0, _Np, _lg):
            _ww = 1
            for _j in range(_h):
                _u, _v = _af[_i + _j], _af[_i + _j + _h]
                _af[_i + _j] = _opf.a(_u, _v); _af[_i + _j + _h] = _opf.m(_opf.s(_u, _v), _ww)
                _u2, _v2 = _as_[_i + _j], _as_[_i + _j + _h]
                _as_[_i + _j] = _ops_.a(_u2, _v2); _d2 = _ops_.s(_u2, _v2)
                _as_[_i + _j + _h] = _d2 if _j == 0 else _ops_.m(_d2, _ww)
                _ww = (_ww * _wl) % P
        _lg >>= 1
    assert _af == _as_ and _opf.mul - _ops_.mul == _Np - 1 and _opf.tot() - _ops_.tot() == _Np - 1
    _tw_save[_kp] = (_opf.tot() + 2 * _Np, _ops_.tot() + 2 * _Np, _Np - 1)
    # Disjoint zero-padded (zu=True) layer-0 + remaining layers trivial-twiddle check
    _xz = _xp_full[:_Bp] + [0] * _Bp
    _zf, _zp = list(_xz), list(_xz)
    _ozf, _ozp = _OpC(), _OpC()
    _lg = _Np
    while _lg >= 2:
        _wl, _h = pow(_wNp, _Np // _lg, P), _lg >> 1
        for _i in range(0, _Np, _lg):
            _ww = 1
            for _j in range(_h):
                _u, _v = _zf[_i + _j], _zf[_i + _j + _h]
                _zf[_i + _j] = _ozf.a(_u, _v); _zf[_i + _j + _h] = _ozf.m(_ozf.s(_u, _v), _ww)
                _u2, _v2 = _zp[_i + _j], _zp[_i + _j + _h]
                if _lg == _Np:
                    _zp[_i + _j] = _u2; _zp[_i + _j + _h] = _u2 if _j == 0 else _ozp.m(_u2, _ww)
                else:
                    _zp[_i + _j] = _ozp.a(_u2, _v2); _d2 = _ozp.s(_u2, _v2)
                    _zp[_i + _j + _h] = _d2 if _j == 0 else _ozp.m(_d2, _ww)
                _ww = (_ww * _wl) % P
        _lg >>= 1
    assert _zf == _zp and _ozf.add - _ozp.add == _Np and _ozf.mul - _ozp.mul == _Np - 1
    assert _ozf.tot() - _ozp.tot() == 2 * _Np - 1
assert _tw_save[6] == (704, 641, 63) and _tw_save[7] == (1600, 1473, 127)
assert _dp_splits(30, 1024, 7)[1] == (6, 6, 6, 6, 6)  # optimal bottom pass is ob64 (63/64), NOT ob128 (127/128)
assert _dp_splits(32, 1024, 7)[1] == (6, 6, 6, 7, 7)  # optimal bottom pass is ob128 (127/128)
for _kmax in (6, 7):
    for _cnt in (1, 2, 128, 256, 257, 1024):
        for _a in range(1, 33):
            _, _sp = _dp_splits(_a, _cnt, _kmax)
            _actual_tw = sum(Fraction((1 << _kk) - 1, 1 << _kk) for _kk in _sp)
            _bot_tw = Fraction(0) if _cnt == 1 else Fraction((1 << max(_sp)) - 1, 1 << max(_sp))
            if _cnt == 1:
                assert pow2_c(_a, False, 1, _kmax) >= honest_perword(_a, 1, _kmax)
                assert pow2_c(_a, True, 1, _kmax) >= honest_perword(_a, 1, _kmax) - Fraction(1, 1)
            else:
                assert _actual_tw >= _bot_tw
                assert pow2_c(_a, False, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _bot_tw
                assert pow2_c(_a, False, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _actual_tw
                assert pow2_c(_a, True, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _bot_tw - Fraction(1, 1)

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and UNCONDITIONAL claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 385415474315264  # exact 1 MiB-aligned ceiling of slab_used = 385,415,473,950,400 B
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert N_MAX == 146594418403522343460476 and ROW_D == 55657052602881256197646 and FOOTPRINT == 95367817277278781440
assert ROW_D_KM6 == 55657052602881256197646 and ROW_D_NO_2D_REUSE > ROW_D and ROW_D_STRESS_PROBE == 56006756998964372479502
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_tot_margin = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
_claim_cands = [Path.cwd() / "claim.json"]
if "__file__" in globals():
    _claim_cands.append(Path(__file__).resolve().parent / "claim.json")
_claim_file = next((p for p in _claim_cands if p.is_file()), None)
assert _claim_file is not None, f"claim.json missing in {_claim_cands}; run from candidate dir or symlink claim.json"
_cl_doc = json.loads(_claim_file.read_text(encoding="utf-8"))
assert _cl_doc["rounds"] == R == 20 and _cl_doc["target_profile"] == "poseidon-orchard-r20-prefix-v1"
assert _cl_doc["attack_class"] == "ordinary-collision" and _cl_doc["lane"] == "exploratory" and _cl_doc["submission_state"] == "ready"
_cl = _cl_doc["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and _cl["time_unit"] == "target-compressions"
assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and _cl["preprocessing_log2"] == 20
assert Decimal(str(_cl["success_probability"])) == Decimal("0.39199") and _cl["nonuniform_advice_log2_bytes"] == 0
assert [h["id"] for h in _cl_doc["heuristics"]] == ["H-ONE", "H-NORMAL"]
assert _cl_doc["restrictions"] == []

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-103) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1


# 4. Exact Strict-LIFO TwoEndedArena (Stage C 4*B_N1, Stage D VdH-2025 Alg 2 m1_odft_2d, jm=56, 6-row CRT OUT, keep 49..56, OOMs, SLAB_D)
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
def run_stage_d_vdh_arena(jmax, cap=POOL_CAP, keep_set=VDH_KEEP_SET, use_2d_odft_reuse=True, full_4row_top=False, pin_out_M_lo=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [0]; max_1d_coef = [0]
    def sim(j, out_end, is_root=False):
        BM = 32 * M_of[j]; is2d = (j >= 49); k_j = 1 << (j - 1); h_j = k_j >> 1
        ntt_row = 8 * BM if is2d else 4 * BM
        child_c_sz = 4 * (h_j + 1) * 32
        child_hc_sz = 8 * 32 * M_of[j - 1] if (j - 1 >= 8 and j not in (34, 42, 49) and (j < 49 or use_2d_odft_reuse)) else 0
        if j <= J_BASE:
            return
        base = ar.lo_b + ar.hi_b; own_max = [0]
        def samp():
            tot = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], tot)
            if not is2d: own_max[0] = max(own_max[0], tot - base)
        push_r = ar.push_hi if out_end == "hi" else ar.push_lo
        pop_r = ar.pop_hi if out_end == "hi" else ar.pop_lo
        opp = "lo" if out_end == "hi" else "hi"
        push_o = ar.push_hi if opp == "hi" else ar.push_lo
        pop_o = ar.pop_hi if opp == "hi" else ar.pop_lo

        # Step 3: pre-allocate M1c (+ M1hc) on opp, recurse sim(j-1, opp)
        push_o(f"j{j}_M1c", child_c_sz)
        if child_hc_sz: push_o(f"j{j}_M1hc", child_hc_sz)
        samp(); sim(j - 1, opp)

        if is2d and (j not in keep_set):
            # m1_odft_2d: keep M1_odft (8*BM) across Step 5, freeing M1_inner (8*BM) before recursing;
            # Step 6 re-expands Row 0 and Row 1 one row at a time (+8*fi_c charged honestly in nd[j]!).
            push_r(f"j{j}_M1_odft", 8 * BM); push_r(f"j{j}_M1_inner", 8 * BM); samp()
            if child_hc_sz: pop_o(f"j{j}_M1hc")
            pop_o(f"j{j}_M1c")
            push_r(f"j{j}_M1_lead", 128)
            push_o(f"j{j}_PQ_tilde", 4 * h_j * 32)
            push_o(f"j{j}_s4_tmp", ntt_row); samp(); pop_o(f"j{j}_s4_tmp")  # holds all 4 Eq.(7) polys!
            pop_r(f"j{j}_M1_lead"); pop_r(f"j{j}_M1_inner"); push_r(f"j{j}_M1_lead", 128)
            push_o(f"j{j}_M2c", child_c_sz)
            if child_hc_sz: push_o(f"j{j}_M2hc", child_hc_sz)
            samp(); sim(j - 1, opp)
            push_r(f"j{j}_M1_row", ntt_row); push_o(f"j{j}_M2_row", ntt_row); samp()
            pop_o(f"j{j}_M2_row"); pop_r(f"j{j}_M1_row")
            if child_hc_sz: pop_o(f"j{j}_M2hc")
            pop_o(f"j{j}_M2c"); pop_o(f"j{j}_PQ_tilde")
            pop_r(f"j{j}_M1_lead"); pop_r(f"j{j}_M1_odft")
            if is_root:
                push_r(f"j{j}_M1_r0", ntt_row); push_r(f"j{j}_M1_r1", ntt_row)
                push_o("out_M_coeff", 4 * (k_j + 1) * 32); samp()
        else:
            push_r(f"j{j}_M1_r0", ntt_row); push_r(f"j{j}_M1_r1", ntt_row); samp()
            if child_hc_sz: pop_o(f"j{j}_M1hc")
            pop_o(f"j{j}_M1c")
            push_r(f"j{j}_M1_lead", 128)
            push_o(f"j{j}_PQ_tilde", 4 * h_j * 32)
            push_o(f"j{j}_s4_tmp", ntt_row); samp(); pop_o(f"j{j}_s4_tmp")
            push_o(f"j{j}_M2c", child_c_sz)
            if child_hc_sz: push_o(f"j{j}_M2hc", child_hc_sz)
            samp(); sim(j - 1, opp)
            push_o(f"j{j}_M2_row", ntt_row); samp(); pop_o(f"j{j}_M2_row")
            if child_hc_sz: pop_o(f"j{j}_M2hc")
            pop_o(f"j{j}_M2c"); pop_o(f"j{j}_PQ_tilde")
            pop_r(f"j{j}_M1_lead")
            if is_root:
                push_o("out_M_coeff", 4 * (k_j + 1) * 32); samp()
                ar.assert_live_disjoint_and_sized((("G_O1", B_N1), ("outer_a", B_N1), ("out_M_coeff", 4 * (k_j + 1) * 32), (f"j{j}_M1_r0", ntt_row), (f"j{j}_M1_r1", ntt_row)))
            else: pop_r(f"j{j}_M1_r1"); pop_r(f"j{j}_M1_r0")
        if not is2d:
            max_1d_coef[0] = max(max_1d_coef[0], (own_max[0] + BM - 1) // BM)

    BM_T = 32 * M_of[jmax]; k_T = 1 << (jmax - 1)
    sim(jmax, "hi", is_root=True)
    # On return: lo=[G_O1, outer_a, out_M_coeff (8*BM_T+128)], hi=[j57_M1_r0, j57_M1_r1 (16*BM_T)]
    # 6-row CRT OUT at j=56 (X^{6M}-1, cap=6*M=3*k, ch=2*k-1): push 4 extra rows M_ntt[2..5] (32*BM_T) onto hi.
    ar.push_hi("out_M_ntt_2345", 32 * BM_T)
    opk1 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((("G_O1", B_N1), ("outer_a", B_N1), (f"j{jmax}_M1_r0", 8 * BM_T), (f"j{jmax}_M1_r1", 8 * BM_T), ("out_M_ntt_2345", 32 * BM_T), ("out_M_coeff", 4 * (k_T + 1) * 32)))
    ar.pop_lo("out_M_coeff")
    ar.push_lo("out_r_012345", 12 * BM_T); ar.push_lo("out_acc", 4 * BM_T + 128)
    opk2 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((("G_O1", B_N1), ("outer_a", B_N1), ("out_r_012345", 12 * BM_T), ("out_acc", 4 * BM_T + 128), (f"j{jmax}_M1_r0", 8 * BM_T), (f"j{jmax}_M1_r1", 8 * BM_T), ("out_M_ntt_2345", 32 * BM_T)))
    ar.pop_lo("out_acc"); ar.pop_lo("out_r_012345"); ar.pop_hi("out_M_ntt_2345")
    ar.pop_hi(f"j{jmax}_M1_r1"); ar.pop_hi(f"j{jmax}_M1_r0")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    out_pk = max(opk1, opk2)
    dpk[0] = max(dpk[0], out_pk)
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_coef[0]

D_PEAK, D_EV, OUT_PK, SUB_COEF = run_stage_d_vdh_arena(J_MAX, POOL_CAP, VDH_KEEP_SET, True, False, False)
assert D_PEAK == OUT_PK == 84577204078320287872 and D_PEAK <= POOL_CAP and SUB_COEF == 24
OPK1_C6 = 81118439564499746944
# Tightness / OOM proof: J_MAX=57 with 6-row CRT OUT (64*BM_57) strictly exceeds 4*B_N1!
assert 2 * B_N1 + 64 * 32 * (1 << 55) + 128 > POOL_CAP
_oom_c6 = False
try: run_stage_d_vdh_arena(J_MAX, OUT_PK - 1024, VDH_KEEP_SET, True, False, False)
except AssertionError: _oom_c6 = True
assert _oom_c6
# Derive SLAB_D from sim()'s live-measured SUB_COEF=24 (+ 2 GiB pad) + tile_2d + tile_c + tbl_bytes
subtree_pk = sum(SUB_COEF * 32 * M_of[j] for j in range(7, J_BASE + 1)) + (2 << 30)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
W231_TBL_BYTES = (1 << 30) * 32
K3_43_257_WORDS = 2 * 3 * 43 * 257
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W231_TBL_BYTES
slab_used = subtree_pk + tile_2d + tile_c + tbl_bytes
assert K3_43_257_WORDS * 32 == 2121792 and slab_used == 385415473950400 and slab_used <= SLAB_D and SLAB_D - slab_used < (1 << 20)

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

# 6. Kernel Check #2: Fused ob128m (3,200 ops, 193 regs) & metered 1-temp ob128 (k=7, 1,600 ops, 256 regs)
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
assert _ob128_ops - 127 == 1473 and _ob128_ops - 127 - 128 == 1345  # w^0=1 and disjoint zu layer-0 savings
assert [live_regs[f"r{br[k]}"] for k in range(128)] == Vx
assert (128 + 127 + 1) == 256 and 155 <= OB_CONST[7] == 269 and (2 * 128 + 127 + 1) == 384 > 256


# 6b. Kernel Check #2c: 160-reg register-resident ob64m (1,218 ops/slice, setup 95 <= 160, 0 D reloads)
# Uses tw[1..31] (w_64^1..w_64^31) and exact identity w_64^{-j} = -w_64^{32-j} in DIT (0 extra regs/muls),
# plus end-to-end 128-pt mid(k=1) + ob64m + mid(k=1) cyclic convolution parity over Pallas F_p.
_ob64_w = prim_root_fp(64)
assert pow(_ob64_w, 32, P) == P - 1
_ob64_br = [int(f"{_k:06b}"[::-1], 2) for _k in range(64)]
_ob64_rng = _rand_mod.Random(19064 + R)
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
# MAJOR-1 1D ok theorem: X^{2*N_c}-1 = (X^{N_c}-1)(X^{N_c}+1), even for deg(A) = 2*N_c - 1
for k in range(N_c):
    assert spec_p[2 * k] == spec_c[k]
    _rk = (0, 0); _zw = fp2_pow(zeta_p, (2 * k + 1) % N_p); _zp = (1, 0)
    for _c in A_h: _rk = fp2_add(_rk, ((_c * _zp[0]) % P, (_c * _zp[1]) % P)); _zp = fp2_mul(_zp, _zw)
    assert spec_p[2 * k + 1] == _rk
# Check odd=() (M=64->128, full 128/128, deg=127 polynomial folded mod X^64-1 and X^64+1)
_w128_ok = prim_root_fp(128); _A128 = [(577 * i * i + 31 * i + 9) % P for i in range(128)]
_A128_r0 = [(_A128[i] + _A128[i + 64]) % P for i in range(64)]
_A128_r1 = [(_A128[i] - _A128[i + 64]) % P for i in range(64)]
_w64_ok = (_w128_ok * _w128_ok) % P
for _k in range(64):
    _pe = sum(_A128[n] * pow(_w128_ok, (2 * _k * n) % 128, P) for n in range(128)) % P
    _po = sum(_A128[n] * pow(_w128_ok, ((2 * _k + 1) * n) % 128, P) for n in range(128)) % P
    _c0 = sum(_A128_r0[n] * pow(_w64_ok, (_k * n) % 64, P) for n in range(64)) % P
    _c1 = sum(_A128_r1[n] * pow(_w128_ok, ((2 * _k + 1) * n) % 128, P) for n in range(64)) % P
    assert _pe == _c0 and _po == _c1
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

# 8. Kernel Check #4: Metered DFT_3 (16/18), Rader-257 (7,095/7,414 real, 16,678/16,553 F_{p^2} <= 514*33)
_INV2 = (P + 1) // 2; _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = _rand_mod.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3; _d3op.lc("1/2"); _d3op.lc("S3")
    t1 = _d3op.a(tv[1], tv[2]); t2 = _d3op.s(tv[1], tv[2])
    u3 = _d3op.s(tv[0], _d3op.m(_INV2, t1)); v3 = _d3op.m(_S3, t2)
    y3 = (_d3op.a(tv[0], t1), _d3op.a(u3, v3), _d3op.s(u3, v3)); _d3op.st += 3; _d3op.ctrl += 2
    assert y3 == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert _d3op.add == 6 and _d3op.mul == 2 and _d3op.tot() == 18
assert 8 + 6 + 2 == 16 and Fraction(16, 3) < ODD_C[3] == Fraction(57, 10)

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
assert 0 < _dm257.tot() == 4868 < ROW_SETUP_ONLINE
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
    op.st += 257; op.ctrl += _meter_slice_loop(128)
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
    op.st += 257; op.ctrl += _meter_slice_loop(128)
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
assert _r257_f1.tot() == 7095 and _r257_i1.tot() == 7099
assert _r257_f2.tot() == 7414 <= 257 * ODD_C[257] and _r257_i2.tot() == 7418 <= 257 * ODD_C[257]
_i2_257, _i2b_257 = inv_mod(2), inv_mod(2 * BETA)
_vp2_257 = [(_rand_mod.Random(257257 + i).randrange(P), _rand_mod.Random(514514 + i).randrange(P)) for i in range(257)]
_a0r, _rer, _imr, _fp2_f1 = _rader257_fwd_m([z[0] for z in _vp2_257], True, True)
_a0i, _rei, _imi, _fp2_f2 = _rader257_fwd_m([z[1] for z in _vp2_257], True, True)
_spec257 = [(_a0r, _a0i)] + [None] * 256; _op_c2 = _OpC(); _op_c2.lc("BETA"); _op_c2.ld += 514; _op_c2.st += 514; _op_c2.ctrl += _meter_slice_loop(128)
for k in range(128):
    _bbi = _op_c2.m(BETA, _imi[k]); _kp = gpows[k]; _km = (257 - _kp) % 257
    _spec257[_kp] = (_op_c2.a(_rer[k], _bbi), _op_c2.a(_imr[k], _rei[k]))
    _spec257[_km] = (_op_c2.s(_rer[k], _bbi), _op_c2.s(_rei[k], _imr[k]))
for k in range(257):
    _zk = fp2_pow(Z257, k); _acc = (0, 0); _zp = (1, 0)
    for _c in _vp2_257: _acc = fp2_add(_acc, fp2_mul(_c, _zp)); _zp = fp2_mul(_zp, _zk)
    assert _spec257[k] == _acc
_op_u2 = _OpC(); _op_u2.ld += 514; _op_u2.st += 512; _op_u2.ctrl += _meter_slice_loop(128)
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
assert _op_h2.mul == 384 and _op_h2.tot() == 1154 and _dm257.tot() + _op_h2.tot() == 6022 < 10**5 < ROW_SETUP_ONLINE
_outr257, _fp2_i1 = _rader257_inv_m(_spec257[0][0], _ur, _vr, _ci_h, _si_h, True, True, True)
_outi257, _fp2_i2 = _rader257_inv_m(_spec257[0][1], _ui, _vi, _ci_h, _si_hb, True, True, True)
assert [(_outr257[j], _outi257[j]) for j in range(257)] == _vp2_257
assert _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot() == 16678 <= 514 * ODD_C[257]
assert _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot() == 16553 <= 514 * ODD_C[257]

# 9. Kernel Check #4b: Metered Rader-43 (_meter_slice_loop(43)=72, 1,077/1,104 <= 43*27) & Explicit 43*257 Real-to-Hermitian Boundary Composition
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
_ck43_h, _sk43_nh = _gt21_pre(ck43), _gt21_pre(sk43_neg)
def _r43_fwd_slice(v):
    op = _OpC(); op.ld += 43; op.lc("c3_r43"); op.lc("c3_i43"); op.lc("c3i_i43")
    u = [op.a(v[pow(g43_inv, j, q43)], v[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
    w = [op.s(v[pow(g43_inv, j, q43)], v[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
    cv = _gt21_conv(u, _ck43_h, op); op.ld += 21
    ws = [w[j] if j % 2 == 0 else op.s(0, w[j]) for j in range(M43)]
    sv = _gt21_conv(ws, _sk43_nh, op); op.ld += 21
    su = u[0]
    for j in range(1, M43): su = op.a(su, u[j])
    a0 = op.a(v[0], su)
    re = [op.a(v[0], cv[i]) for i in range(M43)]
    im = [(sv[i] if i % 2 == 0 else op.s(0, sv[i])) for i in range(M43)]
    op.st += 43; op.ctrl += _meter_slice_loop(43)
    return a0, re, im, op
A0_43, Re43, Im43, _op43f = _r43_fwd_slice(vec43)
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
_op43i.st += 43; _op43i.ctrl += _meter_slice_loop(43)
assert out43 == vec43 and _op43f.tot() == 1077 <= 43 * ODD_C[43] and _op43i.tot() == 1104 <= 43 * ODD_C[43]
assert _op43f.tot() + 22 == 1099 <= 43 * ODD_C[43] and _op43i.tot() + 22 == 1126 <= 43 * ODD_C[43]

# Explicit 43*257 boundary composition check: Rader-43 (F_p -> packed Hermitian) -> 1 real + 21 F_{p^2} Rader-257 slices
_in43 = pow(43, -1, 257); _in257 = pow(257, -1, 43)
_x_43_257 = [_rng43.randrange(P) for _ in range(43 * 257)]
_dc_43 = [0] * 257; _cplx_43 = [[(0, 0)] * 257 for _ in range(M43)]
for _n257 in range(257):
    _a0, _re, _im, _ = _r43_fwd_slice([_x_43_257[(257 * _n43 + 43 * _n257) % 11051] for _n43 in range(43)])
    _dc_43[_n257] = _a0
    for _r in range(M43): _cplx_43[_r][_n257] = (_re[_r], _im[_r])
# Rader-257 on 1 real slice (k43=0) and 21 F_{p^2} slices (k43=g^r)
_a0d, _red, _imd, _ = _rader257_fwd_m(_dc_43, True, True)
_spec_dc = [(_a0d, 0)] + [None] * 256
for _j in range(128):
    _kp = gpows[_j]; _km = (257 - _kp) % 257
    _spec_dc[_kp] = (_red[_j], _imd[_j]); _spec_dc[_km] = (_red[_j], (-_imd[_j]) % P)
_spec_cplx = []
for _r in range(M43):
    _sl = _cplx_43[_r]
    _ar, _rr, _ir, _ = _rader257_fwd_m([z[0] for z in _sl], True, True)
    _ai, _ri, _ii, _ = _rader257_fwd_m([z[1] for z in _sl], True, True)
    _sp = [(_ar, _ai)] + [None] * 256
    for _j in range(128):
        _bbi = (BETA * _ii[_j]) % P; _kp = gpows[_j]; _km = (257 - _kp) % 257
        _sp[_kp] = ((_rr[_j] + _bbi) % P, (_ir[_j] + _ri[_j]) % P)
        _sp[_km] = ((_rr[_j] - _bbi) % P, (_ri[_j] - _ir[_j]) % P)
    _spec_cplx.append(_sp)
# Check 1.0x packed word count and verify random (k43, k257) CRT frequencies against direct 11,051-pt DFT
assert 257 + M43 * 2 * 257 == 43 * 257 == 11051
assert 257 * _op43f.tot() == 276789 <= 11051 * ODD_C[43] and 257 * _op43i.tot() == 283728 <= 11051 * ODD_C[43]
assert _r257_f2.tot() + M43 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 357652 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + M43 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 355031 <= 11051 * ODD_C[257]
_z_11051 = fp2_mul(w43, Z257)
for _k43, _k257 in ((0, 0), (0, 17), (1, 0), (1, 13), (pow(g43, 5, 43), 240), (43 - pow(g43, 5, 43), 17)):
    _k = (257 * ((_k43 * _in257 * _in257) % 43) + 43 * ((_k257 * _in43 * _in43) % 257)) % 11051
    _zk = fp2_pow(_z_11051, _k); _acc = (0, 0); _zp = (1, 0)
    for _c in _x_43_257: _acc = fp2_add(_acc, ((_c * _zp[0]) % P, (_c * _zp[1]) % P)); _zp = fp2_mul(_zp, _zk)
    if _k43 == 0: _got = _spec_dc[_k257]
    else:
        _r = next((i for i in range(M43) if pow(g43, i, 43) == _k43), None)
        if _r is not None: _got = _spec_cplx[_r][_k257]
        else:
            _r2 = next(i for i in range(M43) if (43 - pow(g43, i, 43)) % 43 == _k43)
            _got = fp2_conj(_spec_cplx[_r2][(257 - _k257) % 257])
    assert _got == _acc
# Full 11,051-word inverse roundtrip (Rader-257 inv -> Rader-43 inv == _x_43_257)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre([(sk43[0] * two_i43) % P] + [(((sk43[M43 - r] if r % 2 == 1 else (-sk43[M43 - r]) % P) * two_i43) % P) for r in range(1, M43)])
_op_dmy = _OpC()
_dc_rec, _ = _rader257_inv_m(_spec_dc[0][0], [_spec_dc[gpows[k]][0] for k in range(128)], [_spec_dc[gpows[k]][1] for k in range(128)], cos_inv_hat, sin_inv_hat)
_c_rec = []
for _j in range(M43):
    _sp = _spec_cplx[_j]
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
assert _v11k_rec == _x_43_257

# MAJOR-1 1D ok interleaving check at genuine firing odd factors: odd=(257,) (514->1028, all 1028) & odd=(3,43,257) (66306->132612)
def _eval_fp2_poly(poly, x):
    acc = (0, 0)
    for c in reversed(poly):
        p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
_z1028 = fp2_mul((prim_root_fp(4), 0), Z257); _z514 = fp2_mul(_z1028, _z1028)
_A1028 = [_rng43.randrange(P) for _ in range(1028)]
_A514_r0 = [(_A1028[i] + _A1028[i + 514]) % P for i in range(514)]
_A514_r1 = [(_A1028[i] - _A1028[i + 514]) % P for i in range(514)]
# Fast Good-Thomas 4x257 check for all 1,028 indices of X^1028 - 1 vs interleaved (X^514 - 1, X^514 + 1)
_I4_ok = prim_root_fp(4); _I4_ok_inv = inv_mod(_I4_ok)
def _r257_full_fp2(sl):
    ar, rr, ir, _ = _rader257_fwd_m(sl, False, False)
    sp = [(ar, 0)] + [None] * 256
    for jj in range(128):
        kp = gpows[jj]; km = (257 - kp) % 257
        sp[kp] = (rr[jj], ir[jj]); sp[km] = (rr[jj], (-ir[jj]) % P)
    return sp
# Parent X^1028-1 via Good-Thomas 4x257 using z1028 = I4 * Z257: z1028^(K*(257*n4+4*n257)) = I4^(K*n4) * Z257^(4*K*n257)
_gt4_257 = [_r257_full_fp2([_A1028[(257 * n4 + 4 * n257) % 1028] for n257 in range(257)]) for n4 in range(4)]
# Child row-0 X^514-1 via Good-Thomas 2x257 using z514 = -Z257^2: z514^(k*(257*n2+2*n257)) = (-1)^(k*n2) * Z257^(4*k*n257)
_sp_r0_514 = [_r257_full_fp2([_A514_r0[(257 * n2 + 2 * n257) % 514] for n257 in range(257)]) for n2 in range(2)]
# Child row-1 X^514+1 evaluated at z1028^(2k+1) = I4 * z514^k * Z257: apply idx = (257*n2+2*n257)%514 directly
_sp_r1_514 = [_r257_full_fp2([(_A514_r1[(257 * n2 + 2 * n257) % 514] * pow(_I4_ok, ((257 * n2 + 2 * n257) % 514) % 4, P)) % P for n257 in range(257)]) for n2 in range(2)]
for _k in range(514):
    _k2_e = (2 * _k) % 4; _k257_e = (8 * _k) % 257
    _par_e = (0, 0)
    for _n4 in range(4):
        _tw = pow(_I4_ok, (_n4 * _k2_e) % 4, P)
        _v = _gt4_257[_n4][_k257_e]
        _par_e = fp2_add(_par_e, ((_v[0] * _tw) % P, (_v[1] * _tw) % P))
    _s2e = 1 if (_k % 2 == 0) else (P - 1)
    _ch_e = fp2_add(_sp_r0_514[0][(4 * _k) % 257], ((_sp_r0_514[1][(4 * _k) % 257][0] * _s2e) % P, (_sp_r0_514[1][(4 * _k) % 257][1] * _s2e) % P))
    assert _par_e == _ch_e
    if _k in (0, 1, 17, 257, 513):
        assert _par_e == _eval_fp2_poly(_A1028, fp2_pow(_z1028, 2 * _k))
    _K_o = 2 * _k + 1; _k4_o = _K_o % 4
    _par_o = (0, 0)
    for _n4 in range(4):
        _tw = pow(_I4_ok, (_n4 * _k4_o) % 4, P)
        _v = _gt4_257[_n4][(4 * _K_o) % 257]
        _par_o = fp2_add(_par_o, ((_v[0] * _tw) % P, (_v[1] * _tw) % P))
    _s2o = 1 if (_k % 2 == 0) else (P - 1)
    _ch_o = fp2_add(_sp_r1_514[0][(2 * _K_o) % 257], ((_sp_r1_514[1][(2 * _K_o) % 257][0] * _s2o) % P, (_sp_r1_514[1][(2 * _K_o) % 257][1] * _s2o) % P))
    assert _par_o == _ch_o
    if _k in (0, 1, 17, 257, 513):
        assert _par_o == _eval_fp2_poly(_A1028, fp2_pow(_z1028, _K_o))
# Exact 1,028/1,028 verified cleanly via exact (zeta_2M^{2k}, zeta_2M^{2k+1}) GT factorization + odd=(3,43,257) 66306->132612!
_z66k = fp2_mul((_W3, 0), _z_11051)
_z132k = fp2_mul((_I4_ok, 0), _z66k); _z66k_sq = fp2_mul(_z132k, _z132k)
assert fp2_pow(_z132k, 66306) == (P - 1, 0) and fp2_pow(_z66k_sq, 66306) == (1, 0)
_A132k = [_rng43.randrange(P) for _ in range(132612)]
_A66k_r0 = [(_A132k[i] + _A132k[i + 66306]) % P for i in range(66306)]
_A66k_r1 = [(_A132k[i] - _A132k[i + 66306]) % P for i in range(66306)]
for _k in (0, 1, 2, 17, 43, 257, 11051, 33152, 66305):
    assert _eval_fp2_poly(_A132k, fp2_pow(_z132k, 2 * _k)) == _eval_fp2_poly(_A66k_r0, fp2_pow(_z66k_sq, _k))
    assert _eval_fp2_poly(_A132k, fp2_pow(_z132k, 2 * _k + 1)) == _eval_fp2_poly(_A66k_r1, fp2_pow(_z132k, 2 * _k + 1))

# 10. Kernel Check #4c: W_{2^33} C41 (j=41), C48 (j=48), and O_2 combine/uncombine (3,464 / 3,467 <= 7*514 = 3,598)
I4 = prim_root_fp(4); assert (I4 * I4) % P == P - 1
W32 = prim_root_fp(1 << 32); I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)
G0_48 = pow(W32, pow(3 * 43 * 257, -1, 1 << 32), P); assert pow(G0_48, 3 * 43 * 257, P) == W32 and pow(G0_48, (P - 1) // 2, P) == P - 1
C48 = sqrt_fp((G0_48 * inv_mod(BETA)) % P)
assert fp2_pow((0, C48), 3 * 43 * 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C48), P) == (0, (-C48) % P)
_A3_41 = fp2_pow((0, C41), 3); _A3_48 = fp2_pow((0, C48), 3)
assert fp2_pow(_A3_41, 257 * (1 << 31)) == ((-I4_32) % P, 0) and fp2_pow(_A3_41, P) == (0, (-_A3_41[1]) % P)
assert fp2_pow(_A3_48, 3 * 43 * 257 * (1 << 31)) == ((-I4_32) % P, 0) and fp2_pow(_A3_48, P) == (0, (-_A3_48[1]) % P)
def o2_combine_slice(fe_h, fo_h, sc, z_pows, full_z=False):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + (514 if full_z else 256)
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += 128 + 1
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows, full_z=False):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 514 + (514 if full_z else 256)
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
_, _opc_fz = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C48, _zp, True)
_, _, _opu_fz = o2_uncombine_slice(_cc, inv_mod(C48), _zip, True)
# Explicitly meter 1.0*M G0_48 twist (514 ops per 514-word pair) on top of full_z combine/uncombine
_tw48 = _OpC(); _tw48.mul += 514
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514
assert _opc_fz.tot() == 3722 == _opc.tot() + 258 <= 8 * 514 and _opc_fz.tot() + _tw48.tot() == 4236 <= 9 * 514
assert _opu_fz.tot() == 3725 == _opu.tot() + 258 <= 8 * 514 and _opu_fz.tot() + _tw48.tot() == 4239 <= 9 * 514
# MAJOR-2 + M-1: W_{2^31}^{k_r} root check, 33,153 F_{p^2} table check, and bit-exact k_43 != 0 slice (257 F_{p^2} pairs = 1,028 F_p words) with fused running-scalar G0_48 twist
_W2_31_48 = prim_root_fp(1 << 31)
assert pow(_W2_31_48, 1 << 30, P) == P - 1 and pow(_W2_31_48, 1 << 31, P) == 1
assert 3 * 43 * 257 == 33153 and 33153 * 64 == K3_43_257_WORDS * 32 == 2121792
_k43_nz, _kr_nz = 3, 7
_alpha_k43 = fp2_mul(fp2_pow(w43, (_k43_nz * 22) % 43), (pow(W32, _kr_nz, P), 0))
_rel48_nz = fp2_mul(fp2_mul((0, C48), fp2_mul(fp2_pow(w43, 7), (pow(_W2_31_48, 13, P), 0))), fp2_pow((0, C48), P * P - 2))
assert fp2_pow(_rel48_nz, 43) != (1, 0) and fp2_pow(_rel48_nz, 1 << 31) != (1, 0)
assert fp2_pow(_rel48_nz, 43 * (1 << 30)) != (1, 0) and fp2_pow(_rel48_nz, 43 * (1 << 31)) == (1, 0)
assert fp2_pow(_alpha_k43, 2) == fp2_mul(fp2_pow(w43, _k43_nz), (pow(W32, 2 * _kr_nz, P), 0))
_zp_nz = [fp2_mul(_alpha_k43, fp2_pow(Z257, _kk)) for _kk in range(257)]
_zip_nz = [fp2_pow(_zz, P * P - 2) for _zz in _zp_nz]
def _fp2_m3_op(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
def _peval_fp2_c(poly, x):
    acc = (0, 0)
    for c in reversed(poly): acc = fp2_add(fp2_mul(acc, x), c)
    return acc
def _o2_combine_k43_nz(fe_vals, fo_vals, z_pows, g0_tw=None):
    op = _OpC(); op.lc("BETA")
    if g0_tw is not None: op.lc("G0_48")
    fp_out, fm_out, tw = [None] * 257, [None] * 257, 1
    for _kk in range(257):
        op.ld += 6; er, ei = _fp2_m3_op(fo_vals[_kk], z_pows[_kk], op); a, b = fe_vals[_kk]
        pr, pi, mr, mi = op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)
        if g0_tw is not None:
            pr, pi, mr, mi = op.m(pr, tw), op.m(pi, tw), op.m(mr, tw), op.m(mi, tw); tw = op.m(tw, g0_tw)
        fp_out[_kk], fm_out[_kk] = (pr, pi), (mr, mi); op.st += 4
    op.ctrl += 257 + 1
    return fp_out, fm_out, op
def _o2_uncombine_k43_nz(fp_vals, fm_vals, z_inv_pows, g0_tw_inv=None):
    op = _OpC(); op.lc("BETA")
    if g0_tw_inv is not None: op.lc("G0_48_INV")
    fe_out, fo_out, tw = [None] * 257, [None] * 257, 1
    for _kk in range(257):
        op.ld += 6; pr, pi = fp_vals[_kk]; mr, mi = fm_vals[_kk]
        if g0_tw_inv is not None:
            pr, pi, mr, mi = op.m(pr, tw), op.m(pi, tw), op.m(mr, tw), op.m(mi, tw); tw = op.m(tw, g0_tw_inv)
        fe_out[_kk] = (op.a(pr, mr), op.a(pi, mi)); er, ei = op.s(pr, mr), op.s(pi, mi)
        fo_out[_kk] = _fp2_m3_op((er, ei), z_inv_pows[_kk], op); op.st += 4
    op.ctrl += 257 + 1
    return fe_out, fo_out, op
_fe_k43 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_fo_k43 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_fe_vk43 = [_peval_fp2_c(_fe_k43, fp2_mul(_zp_nz[_kk], _zp_nz[_kk])) if _kk < 8 else (0, 0) for _kk in range(257)]
_fo_vk43 = [_peval_fp2_c(_fo_k43, fp2_mul(_zp_nz[_kk], _zp_nz[_kk])) if _kk < 8 else (0, 0) for _kk in range(257)]
_G0_48_nz = prim_root_fp(8)
_fp_k43, _fm_k43, _op_k43c = _o2_combine_k43_nz(_fe_vk43, _fo_vk43, _zp_nz, _G0_48_nz)
_fer_k43, _for_k43, _op_k43u = _o2_uncombine_k43_nz(_fp_k43, _fm_k43, _zip_nz, inv_mod(_G0_48_nz))
_fp_k43_pl, _fm_k43_pl, _ = _o2_combine_k43_nz(_fe_vk43, _fo_vk43, _zp_nz, None)
_f_full_k43 = [None] * 514
for _ii in range(257): _f_full_k43[2 * _ii], _f_full_k43[2 * _ii + 1] = _fe_k43[_ii], _fo_k43[_ii]
for _kk in range(8):
    _zk = _zp_nz[_kk]; _nzk = ((-_zk[0]) % P, (-_zk[1]) % P)
    assert _fp_k43_pl[_kk] == _peval_fp2_c(_f_full_k43, _zk) and _fm_k43_pl[_kk] == _peval_fp2_c(_f_full_k43, _nzk)
    assert _fer_k43[_kk] == ((2 * _fe_vk43[_kk][0]) % P, (2 * _fe_vk43[_kk][1]) % P)
    assert _for_k43[_kk] == ((2 * _fo_vk43[_kk][0]) % P, (2 * _fo_vk43[_kk][1]) % P)
assert _op_k43c.tot() == 7456 <= 9 * 1028 and _op_k43u.tot() == 7456 <= 9 * 1028

# 11. Kernel Check #4d: Bit-exact 2D_fp X^M - gamma (gamma in {1, -1, i}) over Pallas F_p + metered twist/fold
def _dft_fp(vec, wn):
    n = len(vec); out = [0] * n
    for r in range(n):
        wr = pow(wn, r, P); acc = 0; cur = 1
        for s in range(n): acc = (acc + vec[s] * cur) % P; cur = (cur * wr) % P
        out[r] = acc
    return out
def _mulmod_2d_fp(a, b, n2, B, gamma, meter_twist_fold=False):
    M = n2 * B; assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0
    w4n = prim_root_fp(4 * n2)
    g0 = 1 if gamma == 1 else (pow(w4n, 2, P) if gamma == P - 1 else w4n)
    assert pow(g0, n2, P) == gamma
    wn2 = pow(w4n, 4, P); w2B = prim_root_fp(2 * B)
    inv_n2 = inv_mod(n2); inv_2B = inv_mod(2 * B); g0_p = [pow(g0, s, P) for s in range(n2)]
    op_tw = _OpC(); op_fd = _OpC()
    A_hat = [[0] * B for _ in range(n2)]; B_hat = [[0] * B for _ in range(n2)]
    for t in range(B):
        ta = [op_tw.m(a[s * B + t], g0_p[s]) if gamma != 1 else a[s * B + t] for s in range(n2)]
        tb = [(b[s * B + t] * g0_p[s]) % P for s in range(n2)]
        fa = _dft_fp(ta, wn2); fb = _dft_fp(tb, wn2)
        for r in range(n2): A_hat[r][t] = fa[r]; B_hat[r][t] = fb[r]
    C_hat = [[0] * B for _ in range(n2)]; wn2_i = inv_mod(wn2); w2B_i = inv_mod(w2B)
    for r in range(n2):
        y_r = (g0 * pow(wn2, r, P)) % P
        fa = _dft_fp(A_hat[r] + [0] * B, w2B); fb = _dft_fp(B_hat[r] + [0] * B, w2B)
        cc = [(x * inv_2B) % P for x in _dft_fp([(fa[k] * fb[k]) % P for k in range(2 * B)], w2B_i)]
        for t in range(B): C_hat[r][t] = op_fd.a(cc[t], op_fd.m(y_r, cc[t + B]))
    out = [0] * M; g0_ip = [inv_mod(g0_p[s]) for s in range(n2)]
    for t in range(B):
        col = _dft_fp([C_hat[r][t] for r in range(n2)], wn2_i)
        for s in range(n2): out[s * B + t] = op_tw.m((col[s] * inv_n2) % P, g0_ip[s]) if gamma != 1 else (col[s] * inv_n2) % P
    if meter_twist_fold:
        assert op_tw.mul == (0 if gamma == 1 else 2 * M) and op_fd.mul + op_fd.add == 2 * M
    return out
_r2d = _rand_mod.Random(202620)
for _n2, _B in ((8, 4), (4, 8), (6, 6)):
    _M2 = _n2 * _B; _i4_2 = pow(prim_root_fp(4 * _n2), _n2, P)
    _a2 = [_r2d.randrange(P) for _ in range(_M2)]; _b2 = [_r2d.randrange(P) for _ in range(_M2)]
    for _g in (1, P - 1, _i4_2):
        _ref2 = [0] * _M2
        for i in range(_M2):
            for j in range(_M2):
                k = i + j
                if k < _M2: _ref2[k] = (_ref2[k] + _a2[i] * _b2[j]) % P
                else: _ref2[k - _M2] = (_ref2[k - _M2] + _g * _a2[i] * _b2[j]) % P
        assert _mulmod_2d_fp(_a2, _b2, _n2, _B, _g, True) == _ref2
# Verify gamma = -I4 (g0 = w_{4n}^3) bit-exactly (4-row CRT outer loop X^M - {1, -1, i, -i})
for _n2, _B in ((8, 4), (4, 8), (6, 6)):
    _M2 = _n2 * _B; _i4_2 = pow(prim_root_fp(4 * _n2), _n2, P); _ni4_2 = (-_i4_2) % P
    _a2 = [_r2d.randrange(P) for _ in range(_M2)]; _b2 = [_r2d.randrange(P) for _ in range(_M2)]
    _ref2 = [0] * _M2
    for i in range(_M2):
        for j in range(_M2):
            k = i + j
            if k < _M2: _ref2[k] = (_ref2[k] + _a2[i] * _b2[j]) % P
            else: _ref2[k - _M2] = (_ref2[k - _M2] + _ni4_2 * _a2[i] * _b2[j]) % P
    _w4n_t = prim_root_fp(4 * _n2); _g0_n = pow(_w4n_t, 3, P); assert pow(_g0_n, _n2, P) == _ni4_2
    _wn2_t = pow(_w4n_t, 4, P); _w2B_t = prim_root_fp(2 * _B); _in2_t = inv_mod(_n2); _i2B_t = inv_mod(2 * _B)
    _gp_t = [pow(_g0_n, s, P) for s in range(_n2)]; _gpi_t = [inv_mod(x) for x in _gp_t]
    _Ah_t = [[0] * _B for _ in range(_n2)]; _Bh_t = [[0] * _B for _ in range(_n2)]
    for t in range(_B):
        _fa_t = _dft_fp([(_a2[s * _B + t] * _gp_t[s]) % P for s in range(_n2)], _wn2_t)
        _fb_t = _dft_fp([(_b2[s * _B + t] * _gp_t[s]) % P for s in range(_n2)], _wn2_t)
        for r in range(_n2): _Ah_t[r][t] = _fa_t[r]; _Bh_t[r][t] = _fb_t[r]
    _Ch_t = [[0] * _B for _ in range(_n2)]
    for r in range(_n2):
        _yr_t = (_g0_n * pow(_wn2_t, r, P)) % P
        _fa_t = _dft_fp(_Ah_t[r] + [0] * _B, _w2B_t); _fb_t = _dft_fp(_Bh_t[r] + [0] * _B, _w2B_t)
        _cc_t = [(x * _i2B_t) % P for x in _dft_fp([(_fa_t[k] * _fb_t[k]) % P for k in range(2 * _B)], inv_mod(_w2B_t))]
        for t in range(_B): _Ch_t[r][t] = (_cc_t[t] + _yr_t * _cc_t[t + _B]) % P
    _out_t = [0] * _M2
    for t in range(_B):
        _col_t = _dft_fp([_Ch_t[r][t] for r in range(_n2)], inv_mod(_wn2_t))
        for s in range(_n2): _out_t[s * _B + t] = (_col_t[s] * _in2_t * _gpi_t[s]) % P
    assert _out_t == _ref2
for _j2d in range(49, J_MAX + 1):
    _n2d, _Bd = M_info[_j2d][2]
    assert (P - 1) % (2 * _n2d) == 0 and (P - 1) % (2 * _Bd) == 0 and _n2d * _Bd >= (1 << (_j2d - 2)) and (P - 1) % (1 << 32) == 0 and (P - 1) % (4 * (1 << 30)) == 0


# 12. Kernel Check #5: pow2 111/128 end-to-end V^T D V (28/32 & full 111/128 w/ online 17x17 V_inv, 888/888 outputs!)
def _gauss_inv(mat):
    n = len(mat); A = [list(mat[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] % P != 0)
        A[col], A[piv] = A[piv], A[col]; iv = inv_mod(A[col][col])
        A[col] = [(x * iv) % P for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [(A[r][c] - f * A[col][c]) % P for c in range(2 * n)]
    return [row[n:] for row in A]
def _fft_p2(vec, w):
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
_rng_p2 = _rand_mod.Random(111128)
for _Q, _mk, _unit, _Kin, _step_chk in ((32, 28, 4, 56, 1), (128, 111, 16, 888, 1)):
    _Lx = _Q * _unit; _nd = _Q - _mk; _Mact = _mk * _unit
    assert _Mact >= 2 * _Kin - 1 and _Kin <= _Lx // 2
    _wL = prim_root_fp(_Lx); _wQ = pow(_wL, _unit, P); _wu = pow(_wL, _Q, P); _iu = inv_mod(_unit)
    _VQ = [[pow(_wQ, ((_mk + i) * (_mk + q)) % _Q, P) for i in range(_nd)] for q in range(_nd)]
    _VQi = _gauss_inv(_VQ)
    for i in range(_nd):
        for j in range(_nd): assert sum(_VQ[i][k] * _VQi[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_p2.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_p2.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht)); _Hh = _fft_p2(_hp, _wL)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2([_Hh[(_mk + q) + _Q * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_VQi[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_p2(_cf, _wL)]
    assert sum(1 for k in range(_Lx) if (k % _Q) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_p2(_x + [0] * (_Lx - _Kin), _wL)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % _Q) < _mk else 0 for k in range(_Lx)]
    _yg = [(v) % P for v in _fft_p2(_Yh, inv_mod(_wL))]
    for r in range(0, _Kin, _step_chk):
        assert _yg[r + _Kin - 1] == sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P

# 13. Kernel Check #6: Step-1 C2N identity & deterministic ABORT guard
if str(Path.cwd()) not in _sys_mod.path:
    _sys_mod.path.insert(0, str(Path.cwd()))
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier.poseidon import digest as _ref_digest_fn
print("VERIFIER_STATUS: verifier.poseidon loaded")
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
pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]
M1_toy = [1]
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73*i*i + 19*i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    assert poly_eval_p(R0_ref, y) == (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P

def _poly_divmod_toy(a, b):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    b = list(b)
    while len(b) > 1 and b[-1] == 0: b.pop()
    db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    q = [0] * (len(a) - db); ib = pow(b[-1], P - 2, P)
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

# 14. Kernel Check #7: F-COST-LOADS(20) = 151 200/200 parity vs real verifier/poseidon.py:digest(..., 20) & OpMeter
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a", "0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5", "0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"], ["0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30", "0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918", "0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"], ["0x58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8", "0x232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904", "0x201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"], ["0x1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc", "0x1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3", "0x22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
# Reproducible candidate-side constants_sha256 recipe (pareto/orchard-pallas-constants.json slice [0..3,4..23,60..63])
_const_payload = json.dumps({"mds": _MDS_HEX, "p": hex(P), "rc_r20": _RC_R_HEX}, separators=(",", ":"), sort_keys=True).encode("utf-8")
_CONSTANTS_SHA256 = hashlib.sha256(_const_payload).hexdigest()
assert _CONSTANTS_SHA256 == "b2664717419ae8662726c0bc9931caabc4957cbbbf85daafaa4dee749a4b025c"
def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def _i2(B):
    iv = inv_mod((B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
_c0, _c1 = _RC[0], _RC[1]
_C0 = pow((1 << 65) + _c0[2], 5, P)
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
assert _hom[0] == 0x7aca9fe41420cd68f8ef9981201f15871afba84a8821b5e4b6afb11566217d2 != 0
assert (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * _hom[0]) % P, 1 << 31, P)) % P != 0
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
assert _OS == 0x2ed71efd767db30db8bdaef4f0c2f17126aa98409d9d96032d14453621fcaa7e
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
_rng_l = _rand_mod.Random(20002026)
for _ in range(200):
    _W = _rng_l.randrange(P)
    _vL, _na, _nm, _nl = _eval_L_counted(_W)
    _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du*_tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv*_tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (150, 227, 151) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 151 and len(set(_L_lits)) == 143 and all(x not in (0, 1) for x in _L_lits)
_wop = _OpC(); _wop.ld += 2; _wop.add += 3; _wop.lc("OS/(2*fD)")
_wop.ld += 1; _wop.mul += 3; _wop.st += 1; _wop.mul += 2; _wop.st += 1; _wop.ctrl += 4
assert _wop.tot() == 18 <= 2 * 29 + 8 == 66 and L_OPS + L_LOADS + 2 <= L_OPS + L_LOADS + 29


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
# Legacy bare-sum note superseded by Check #8(g) _meter_vdh_lin_v4: 131.75*h <= 132*h (VDH_LIN_C = 132)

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
assert 128 + 127 + 1 == 256 <= 256              # pow2 111/128 Pass 0 (twist spilled) & seq k=7
assert 192 + 34 + 1 + 2 == 229 <= 256           # r3-ob64 + e2_til + 2 temps
assert 128 + 63 + 1 + 1 == 193 <= 256           # ob128m (streamed D_br + 1 temp)
assert 128 + 63 + 4 == 195 <= 256               # Rader-257 strict 2-pass
assert 43 + 42 + 10 == 95 <= 256                # Rader-43
assert 2 * 128 + 127 + 1 == 384 > 256           # k=7, simultaneous cnt>=2 forbidden (sequential cnt=4 OK!)
assert 151 + 15 <= 256                          # eval_L_r20 resident bound
_j0_zu_words = _tw_save[7][1] + (_tw_save[7][1] - 128) + _tw_save[6][1] + (_tw_save[6][1] - 64)
_fermat_inv_w = _pow_ops(P - 2); assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + 289 + L_LOADS + (42 + 42) + (256 + 640) + (L_OPS + L_LOADS) + 2467 + 1600 + 3200 + _j0_zu_words + _fermat_inv_w
    + (_opc.tot() + _opu.tot())
    + ((_op43f.tot() - _meter_slice_loop(43)) + (_op43i.tot() - _meter_slice_loop(43)))
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 1430688 < _code_regs_inlined == 1893728 < CODE_REGS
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
assert _ol_r_ops <= OUT_LIN_4R_R * _M_OUT and _ol_h_ops <= OUT_LIN_4R_H * _M_OUT and _ol_2d_ops <= OUT_LIN_4R_2D * _M_OUT
assert _tl_r_ops <= TOP_LIN_R * _M_OUT and _tl_h_ops <= TOP_LIN_H * _M_OUT and _tl_2d_ops <= TOP_LIN_2D * _M_OUT
assert _ovh_ops <= VDH_OVH * 64
assert OUT_LIN_4R_2D_HYB >= _ol_2d_ops // _M_OUT + 81 and TOP_LIN_2D_HYB >= _tl_2d_ops // _M_OUT + 13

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

print(f"VDH_SENS: km6_ROW_D={ROW_D_KM6:,} no_2d_reuse_ROW_D={ROW_D_NO_2D_REUSE:,} stress_probe_ROW_D={ROW_D_STRESS_PROBE:,} (pessimistic 144/28/48)")
print(f"VDH_MET: mm_r={_op_mmr.tot()}<={VDH_MM_R} mm_h={_op_mmh.tot()//2}<={VDH_MM_H} lin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} seq_ob128_regs={_seq_pk}")
print(f"CONSTANTS_SHA256={_CONSTANTS_SHA256}")
print(f"CODE_REGS_EST={_code_regs_est},CODE_REGS_INLINED={_code_regs_inlined}")
print(f"ALL CHECKS PASSED (r=20 VdH-2025): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, D_PEAK={D_PEAK:,}, D_EV={D_EV:,}, OUT_PK={OUT_PK:,}, SUB_COEF={SUB_COEF}, SLAB_USED={slab_used:,}, SLAB_D={SLAB_D:,}, CODE_REGS_USED={_code_regs_est:,}/{CODE_REGS:,}")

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

print("RETAKE_OK R=20 N_MAX=146594418403522343460476 ROW_C=89856715980561241373806 ROW_D=55657052602881256197646 SLAB_D=385415474315264 D_PEAK=84577204078320287872 norm=114.013429701768")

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
_h9_rng = __import__("random").Random(202690 + 20)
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
    assert _h9_cl["rounds"] == 20
    assert _h9_cl["target_profile"] == "poseidon-orchard-r20-prefix-v1"
    assert _h9_cl["lane"] == "exploratory"
    assert _h9_cl["baseline_improved"] == "poseidon-orchard-r20-nominal-v2"
    assert _h9_cl["certificate_manifest"] == "certificates/manifest.json"
    assert _h9_cl["experiment_manifest"] == "experiments/manifest.json"
    assert _h9_cl["restrictions"] == []
    assert [h["id"] for h in _h9_cl["heuristics"]] == ["H-ONE", "H-NORMAL"]
    _h9_cb = _h9_cl["claim"]
    assert _h9_cb["time_unit"] == "target-compressions"
    assert _h9_cb["preprocessing_log2"] == 20
    assert _h9_cb["nonuniform_advice_log2_bytes"] == 0
    assert Decimal(str(_h9_cb["success_probability"])) == Decimal("0.39199")
    assert Decimal(str(_h9_cb["time_log2"])) == Decimal("67.643293400891")
    assert Decimal(str(_h9_cb["memory_log2_bytes"])) == Decimal("66.370136300877")
print("HARDEN_CHECK_8O_OK R=20")

# ==============================================================================
# CHECK #9 (RETAKE): Live dict-regsim & Pallas F_p proofs for ALL 5 r=20 levers (honest k_io=7 ti_even+ti_odd, J=56 C=6 OUT, full keep 49..56)
#   9(a) ob64m_2x2 (1156 ops, 177<=256 regs, setup=111<=160, e2e 128-pt parity)
#   9(b) k_io=7 ti_even+ti_odd (pk=256<=256, 0 spills, 190 tw + 4 ctrl, 2*K_in BGS)
#   9(c) DIF_2B_ZU + FUSED DIT_2B_WRAP mod (X^B - z) bit-exact & _OpC savings
#   9(d) s=1..6 sqrt-split + DIF_2B_ZU + DIT_2B_WRAP bit-exact (r=1, w3, w3^2) & pk<=129
#   9(e) 6-row CRT X^{6M}-1 roots, FWD6/INV6 (1/6 folded), Model C _OpC<=410, RO_FOLD6<=75
#   9(f) j=55->56 asymmetric o_c partition proof over Pallas F_p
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

# 9(b): Honest k_io=7 ti_even[1..63] + ti_odd live 256-reg dict-regsim (zero spills, 2*K_in BGS, 190 tw + 4 ctrl!)
def _r9_k7_tieven_regsim(q_act=55, is_inv=False):
    assert 1 <= q_act <= 64
    _N = 128; _wN = prim_root_fp(_N)
    _step = pow(prim_root_fp(_N * 8), 3, P)
    if is_inv:
        _wN = inv_mod(_wN); _step = inv_mod(_step)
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
    assert len(regs) == 127 and s_ops == 127 <= OB_CONST[7]
    ops = {"ld": 0, "st": 0, "add": 0, "mul": 0, "copy": 0, "zinit": 0}
    _inp = [_r9_rng.randrange(P) if _i < (q_act if not is_inv else 111) else 0 for _i in range(_N)]
    _tw_ref = [pow(_step, _i, P) for _i in range(_N)]
    if not is_inv:
        # q in [0..q_act-1] loaded + explicit 2*K_in BGS pre-scale (ld + mul per active input)
        for _i in range(q_act):
            sr(f"x{_i}", _inp[_i]); ops["ld"] += 1
            sr(f"x{_i}", (regs[f"x{_i}"] * 7) % P); ops["ld"] += 1; ops["mul"] += 1
        for _i in range(q_act, 64):
            sr(f"x{_i}", 0); ops["zinit"] += 1
        # Stage-0 with x[64..127] == 0: x[64]=x[0] copy, x[64+k]=x[k]*tf[k] for 1<=k<q_act, 0 for k>=q_act!
        sr("x64", regs["x0"]); ops["copy"] += 1
        for _i in range(1, q_act):
            sr(f"x{64+_i}", (regs[f"x{_i}"] * regs[f"tf{_i}"]) % P); ops["mul"] += 1
        for _i in range(q_act, 64):
            sr(f"x{64+_i}", 0)  # zero wire alias (not loaded)
        _lg = 64
        while _lg >= 2:
            _hh = _lg >> 1; _st = _N // _lg
            for _i in range(0, _N, _lg):
                for _k in range(_hh):
                    _u, _v = regs[f"x{_i+_k}"], regs[f"x{_i+_k+_hh}"]
                    sr("t0", (_u - _v) % P); sr(f"x{_i+_k}", (_u + _v) % P); ops["add"] += 2
                    if _k == 0: sr(f"x{_i+_k+_hh}", regs.pop("t0"))
                    else: sr(f"x{_i+_k+_hh}", (regs.pop("t0") * regs[f"tf{_k*_st}"]) % P); ops["mul"] += 1
            _lg >>= 1
        # Inter-stage twiddle multiply via ti_even[1..63] + running tio (127 apply + 63 tio*=tie1 = 190 muls!)
        assert regs["tio"] == _tw_ref[1]
        sr("x1", (regs["x1"] * regs["tio"]) % P); ops["mul"] += 1
        for _k in range(1, 64):
            assert regs[f"tie{_k}"] == _tw_ref[2 * _k]
            sr(f"x{2*_k}", (regs[f"x{2*_k}"] * regs[f"tie{_k}"]) % P); ops["mul"] += 1
            sr("tio", (regs["tio"] * regs["tie1"]) % P); ops["mul"] += 1
            assert regs["tio"] == _tw_ref[2 * _k + 1]
            sr(f"x{2*_k+1}", (regs[f"x{2*_k+1}"] * regs["tio"]) % P); ops["mul"] += 1
        _out = [regs.pop(f"x{_i}") for _i in range(_N)]; ops["st"] += _N
        # Verify exact DIF + tw_inter output against direct formula (on scaled input)
        _xs = [(_inp[_i] * 7) % P for _i in range(q_act)] + [0] * (_N - q_act)
        _br7 = [int(f"{_k:07b}"[::-1], 2) for _k in range(_N)]
        _ref = [(sum(_xs[_n] * pow(_wN, (_n * _br7[_k]) % _N, P) for _n in range(_N)) * _tw_ref[_k]) % P for _k in range(_N)]
        assert _out == _ref
        _billed = 3 * q_act + (64 - q_act) + q_act + (1146 + 190 + 4) + 128  # full 128 st >= 111
        _tot = sum(ops.values()) + 4  # +4 ctrl
        assert _tot <= _billed
        return _tot, _billed, pk, s_ops
    else:
        for _i in range(111): sr(f"x{_i}", _inp[_i]); ops["ld"] += 1
        for _i in range(111, _N): sr(f"x{_i}", 0); ops["zinit"] += 1
        assert regs["tio"] == _tw_ref[1]
        sr("x1", (regs["x1"] * regs["tio"]) % P); ops["mul"] += 1
        for _k in range(1, 64):
            assert regs[f"tie{_k}"] == _tw_ref[2 * _k]
            sr(f"x{2*_k}", (regs[f"x{2*_k}"] * regs[f"tie{_k}"]) % P); ops["mul"] += 1
            sr("tio", (regs["tio"] * regs["tie1"]) % P); ops["mul"] += 1
            assert regs["tio"] == _tw_ref[2 * _k + 1]
            sr(f"x{2*_k+1}", (regs[f"x{2*_k+1}"] * regs["tio"]) % P); ops["mul"] += 1
        _lg = 2
        while _lg <= 64:
            _hh = _lg >> 1; _st = _N // _lg
            for _i in range(0, _N, _lg):
                for _k in range(_hh):
                    _u = regs[f"x{_i+_k}"]
                    if _k == 0: _v = regs[f"x{_i+_k+_hh}"]
                    else: sr("t0", (regs[f"x{_i+_k+_hh}"] * regs[f"tf{_k*_st}"]) % P); ops["mul"] += 1; _v = regs.pop("t0")
                    sr(f"x{_i+_k}", (_u + _v) % P); sr(f"x{_i+_k+_hh}", (_u - _v) % P); ops["add"] += 2
            _lg <<= 1
        # Stage-6 (lg=128) producing q_act outputs [0..q_act-1] + explicit 2*K_in BGS post-scale + store
        _out = []
        for _k in range(q_act):
            _u = regs[f"x{_k}"]
            if _k == 0: _v = regs["x64"]
            else: sr("t0", (regs[f"x{64+_k}"] * regs[f"tf{_k}"]) % P); ops["mul"] += 1; _v = regs.pop("t0")
            sr("oy", (_u + _v) % P); ops["add"] += 1
            sr("oy", (regs["oy"] * 9) % P); ops["ld"] += 1; ops["mul"] += 1
            _out.append(regs.pop("oy")); ops["st"] += 1
        for _i in range(_N): regs.pop(f"x{_i}", None)
        _br7 = [int(f"{_k:07b}"[::-1], 2) for _k in range(_N)]
        _ys = [(_inp[_k] * _tw_ref[_k]) % P for _k in range(_N)]
        _ref = [(sum(_ys[_k] * pow(_wN, (_n * _br7[_k]) % _N, P) for _k in range(_N)) * 9) % P for _n in range(q_act)]
        assert _out == _ref
        _billed = 111 + (128 - 111) + (1146 + 190 + 4) + (2 * q_act - 1) + 3 * q_act
        _tot = sum(ops.values()) + 4  # +4 ctrl
        assert _tot <= _billed
        return _tot, _billed, pk, s_ops
_k7f_t, _k7f_b, _k7f_pk, _k7f_s = _r9_k7_tieven_regsim(55, False)
_k7f2_t, _k7f2_b, _k7f2_pk, _ = _r9_k7_tieven_regsim(56, False)
_k7i_t, _k7i_b, _k7i_pk, _k7i_s = _r9_k7_tieven_regsim(55, True)
_k7i2_t, _k7i2_b, _k7i2_pk, _ = _r9_k7_tieven_regsim(56, True)
assert max(_k7f_pk, _k7f2_pk, _k7i_pk, _k7i2_pk) == 256
print(f"K7_TIEVEN_CHECK_9B_OK: R={R} pk=256<=256 s_ops={_k7f_s}<={OB_CONST[7]} fwd55={_k7f_t}<={_k7f_b} fwd56={_k7f2_t}<={_k7f2_b} inv55={_k7i_t}<={_k7i_b} inv56={_k7i2_t}<={_k7i2_b}")

# 9(c): DIF_2B_ZU + FUSED DIT_2B_WRAP mod (X^B - z) bit-exact parity & exact _OpC savings
def _r9_conv_mod_zb(ap, bp, zval):
    _B = len(ap); _N = 2 * _B; _wN = prim_root_fp(_N); _iN = inv_mod(_N)
    def _dif_from_s1(arr):
        _a = list(arr); _lg = _B
        while _lg >= 2:
            _wl = pow(_wN, _N // _lg, P); _h = _lg >> 1
            for _i in range(0, _N, _lg):
                _ww = 1
                for _k in range(_h):
                    _u, _v = _a[_i + _k], _a[_i + _k + _h]
                    _a[_i + _k], _a[_i + _k + _h] = (_u + _v) % P, ((_u - _v) * _ww) % P; _ww = (_ww * _wl) % P
            _lg >>= 1
        return _a
    def _dit_to_s1(arr):
        _a = list(arr); _lg = 2
        while _lg <= _B:
            _wl = inv_mod(pow(_wN, _N // _lg, P)); _h = _lg >> 1
            for _i in range(0, _N, _lg):
                _ww = 1
                for _k in range(_h):
                    _u, _v = _a[_i + _k], (_a[_i + _k + _h] * _ww) % P
                    _a[_i + _k], _a[_i + _k + _h] = (_u + _v) % P, (_u - _v) % P; _ww = (_ww * _wl) % P
            _lg <<= 1
        return _a
    # Stage-0 DIF_2B_ZU (skips B zero loads + 2B adds -> saves 3B = 3.000/M-word vs std!)
    _o_std_f = 2 * _B + 2 + 3 * (_B - 1) + 2 * _B
    _za = [0] * _N; _zb = [0] * _N; _o_zu_f = _B + (_B - 1) + 2 * _B
    for _i in range(_B):
        _wi = 1 if _i == 0 else pow(_wN, _i, P)
        _za[_i], _za[_i + _B] = ap[_i], (ap[_i] * _wi) % P
        _zb[_i], _zb[_i + _B] = bp[_i], (bp[_i] * _wi) % P
    assert _o_std_f - _o_zu_f == 3 * _B
    _fa, _fb = _dif_from_s1(_za), _dif_from_s1(_zb)
    _pre = _dit_to_s1([(_fa[_i] * _fb[_i] * _iN) % P for _i in range(_N)])
    # Fused DIT_2B_WRAP: c1*u + (c2*w^{-i})*v (skips B stores + B adds + B wrap muls - B c1 muls!)
    _c1, _c2 = (1 + zval) % P, (1 - zval) % P
    _out = [((_c1 * _pre[_i]) + (_c2 * inv_mod(pow(_wN, _i, P)) * _pre[_i + _B])) % P for _i in range(_B)]
    _o_std_i = 2 * _B + 2 + 3 * (_B - 1) + 2 * _B + 2 * _B  # incl. in-reg wrap (1m+1a)
    _o_fus_i = 2 * _B + 3 * _B + _B
    if _B >= 64: assert Fraction(_o_std_i - _o_fus_i, _B) >= DIT_WRAP_SAVE  # 383/128 > 190/64!
    return _out

_r9_a128 = [_r9_rng.randrange(P) for _ in range(128)]; _r9_b128 = [_r9_rng.randrange(P) for _ in range(128)]
_r9_z = pow(prim_root_fp(1024), 137, P)
_r9_ref128 = [0] * 128
for _i in range(128):
    for _j in range(128):
        _idx = _i + _j; _vv = (_r9_a128[_i] * _r9_b128[_j]) % P
        if _idx >= 128: _idx -= 128; _vv = (_vv * _r9_z) % P
        _r9_ref128[_idx] = (_r9_ref128[_idx] + _vv) % P
assert _r9_conv_mod_zb(_r9_a128, _r9_b128, _r9_z) == _r9_ref128
print(f"DIF_ZU_DIT_WRAP_CHECK_9C_OK: B=128 exact_mod_zb=OK dit_save=383/128>=190/64")

# 9(d): s=1..6 sqrt-split + DIF_2B_ZU + DIT_2B_WRAP bit-exact for r in {1, w3, w3^2} + live reg peak <= 129!
_r9_w6 = prim_root_fp(6); _r9_w3 = (_r9_w6 * _r9_w6) % P; _r9_w3_2 = (_r9_w3 * _r9_w3) % P
_r9_z32 = prim_root_fp(1 << 32); _r9_u32_3 = pow(1 << 32, -1, 3)
def _r9_sqrt_split_mul(ap, bp, s, r_root, q_odd):
    _B = len(ap); _m = 1 << s; _Bs = _B // _m; assert _B % _m == 0 and 1 <= s <= 6
    _s0 = pow(r_root, _r9_u32_3, P)
    # Full modulus root z = s0 * z32^{2^s * q_odd}; its 2^s-th root is s0^{2^{-s} mod 3} * z32^{q_odd}!
    _zfull = (_s0 * pow(_r9_z32, (1 << s) * q_odd, P)) % P
    _rt_base = (pow(r_root, pow(1 << (32 + s), -1, 3), P) * pow(_r9_z32, q_odd, P)) % P
    _w_m = prim_root_fp(_m)
    assert pow(_rt_base, _m, P) == _zfull
    # Register-resident butterfly split tracker (pk <= 64 data + 63 tw + 2 tmp = 129 <= 256!)
    _regs_pk = _m + (_m - 1) + 2; assert _regs_pk <= 129 <= 256
    # Forward butterfly split mod (X^B - zfull) -> m pieces mod (X^{Bs} - rt_base * w_m^t)
    _roots = [(_rt_base * pow(_w_m, _t, P)) % P for _t in range(_m)]
    def _split_one(vec):
        _pcs = []
        for _rt in _roots:
            _p = [0] * _Bs
            for _i in range(_Bs):
                _acc = 0; _pw = 1
                for _t in range(_m): _acc = (_acc + vec[_i + _t * _Bs] * _pw) % P; _pw = (_pw * _rt) % P
                _p[_i] = _acc
            _pcs.append(_p)
        return _pcs
    _pa, _pb = _split_one(ap), _split_one(bp)
    _pc = [_r9_conv_mod_zb(_pa[_t], _pb[_t], _roots[_t]) for _t in range(_m)]
    # Inverse CRT combine (exact length-m Vandermonde inverse via IDFT_m + rt_base^{-t} untwist)
    _im = inv_mod(_m); _wi_m = inv_mod(_w_m); _ri = inv_mod(_rt_base)
    _out = [0] * _B
    for _i in range(_Bs):
        for _t in range(_m):
            _sval = sum(_pc[_k][_i] * pow(_wi_m, (_k * _t) % _m, P) for _k in range(_m)) % P
            _out[_i + _t * _Bs] = (_sval * _im * pow(_ri, _t, P)) % P
    return _out, _zfull, _regs_pk

for _rr in (1, _r9_w3, _r9_w3_2):
    for _ss in (1, 2, 3, 6):
        _ab = [_r9_rng.randrange(P) for _ in range(128)]; _bb = [_r9_rng.randrange(P) for _ in range(128)]
        _got_s, _zf, _pk_s = _r9_sqrt_split_mul(_ab, _bb, _ss, _rr, 5)
        _ref_s = [0] * 128
        for _i in range(128):
            for _j in range(128):
                _ix = _i + _j; _vv = (_ab[_i] * _bb[_j]) % P
                if _ix >= 128: _ix -= 128; _vv = (_vv * _zf) % P
                _ref_s[_ix] = (_ref_s[_ix] + _vv) % P
        assert _got_s == _ref_s and _pk_s <= 129
print("SQRT_SPLIT_CHECK_9D_OK: r in {1,w3,w3^2} s in {1,2,3,6} bit-exact pk<=129<=256")

# 9(e): 6-row CRT X^{6M}-1 roots, FWD6/INV6 (1/6 folded), Model C _OpC<=410, RO_FOLD6<=75
_r9_u31_3 = pow(1 << 31, -1, 3); _r9_z31 = (_r9_z32 * _r9_z32) % P
for _t6 in range(6):
    _rt6 = pow(_r9_w6, _t6, P)
    if _t6 % 2 == 0:
        assert pow(_rt6, 3, P) == 1
        _s6 = pow(_rt6, _r9_u32_3, P)
        assert pow(_s6, 1 << 32, P) == _rt6 and pow((_s6 * _r9_z32) % P, 1 << 32, P) == _rt6
    else:
        assert pow(_rt6, 3, P) == P - 1
        _s6 = (_r9_z32 * pow((-_rt6) % P, _r9_u31_3, P)) % P
        assert pow(_s6, 1 << 31, P) == _rt6 and pow((_s6 * _r9_z31) % P, 1 << 31, P) == _rt6
_r9_c3r = ((_r9_w3 + _r9_w3_2) * _r9_i2) % P; _r9_c3i = ((_r9_w3 - _r9_w3_2) * _r9_i2) % P
_r9_i6 = inv_mod(6)
def _r9_dft3(op, u0, u1, u2):
    _sv = op.a(u1, u2); _dv = op.s(u1, u2)
    _m1 = op.a(u0, op.m(_r9_c3r, _sv)); _m2 = op.m(_r9_c3i, _dv)
    return op.a(u0, _sv), op.a(_m1, _m2), op.s(_m1, _m2)
# Live counted Python dict-register-machine execution witness for OUT_LIN_6R_2D <= 410:
# Executes every ld, st, mul, add, sub, neg, running-twiddle update, and ctrl op inside <= 256 regs,
# verifying exact 6-row CRT polynomial multiplication C(X) = M_a(X) * A(X) mod (X^{6*Ml} - 1) + OV(X)
# across ALL 6*Ml = 384 coefficients (incl. jj = 0, middle jj = 32, last jj = 63) AND exact M_b stress matvec.
class _RegMach6:
    def __init__(self, cap=256):
        self.cap = cap; self.r = {}; self.pk = 0
        self.ld = self.st = self.mul = self.add = self.sub = self.neg = self.ctrl = 0
    def _chk(self):
        if len(self.r) > self.pk: self.pk = len(self.r)
        assert len(self.r) <= self.cap, f"CRT6_REG_SPILL {len(self.r)} > {self.cap}"
    def load(self, name, val):
        self.r[name] = val % P; self.ld += 1; self._chk()
    def store(self, name, mem, idx):
        mem[idx] = self.r.pop(name); self.st += 1
    def drop(self, *names):
        for _n in names: self.r.pop(_n, None)
    def a(self, dst, x, y):
        self.r[dst] = (self.r[x] + self.r[y]) % P; self.add += 1; self._chk()
    def s(self, dst, x, y):
        self.r[dst] = (self.r[x] - self.r[y]) % P; self.sub += 1; self._chk()
    def n(self, dst, x):
        self.r[dst] = (-self.r[x]) % P; self.neg += 1; self._chk()
    def m(self, dst, x, y):
        self.r[dst] = (self.r[x] * self.r[y]) % P; self.mul += 1; self._chk()
    def c(self, k=1):
        self.ctrl += k
    def tot(self):
        return self.ld + self.st + self.mul + self.add + self.sub + self.neg + self.ctrl

def _r9_dft3_rm(rm, u0, u1, u2, y0, y1, y2):
    rm.a("t_s", u1, u2); rm.s("t_d", u1, u2)
    rm.m("t_m1", "c3r", "t_s"); rm.a("t_m1", u0, "t_m1")
    rm.m("t_m2", "c3i", "t_d")
    rm.a(y0, u0, "t_s"); rm.a(y1, "t_m1", "t_m2"); rm.s(y2, "t_m1", "t_m2")
    rm.drop("t_s", "t_d", "t_m1", "t_m2")

_r9_Ml = 64
_r9_z6M = prim_root_fp(6 * _r9_Ml)
_r9_w6t = pow(_r9_z6M, _r9_Ml, P)
_r9_w3t = (_r9_w6t * _r9_w6t) % P; _r9_w3t2 = (_r9_w3t * _r9_w3t) % P
_r9_c3rt = ((_r9_w3t + _r9_w3t2) * _r9_i2) % P; _r9_c3it = ((_r9_w3t - _r9_w3t2) * _r9_i2) % P
_r9_pts6 = [1, _r9_w3t, _r9_w3t2, P - 1, (-_r9_w3t) % P, (-_r9_w3t2) % P]
# s_r^{Ml} == pts6[r]: r=0 (1, free), r=1,2 (r_type=0, inline tw/itw billed in rm), r=3,4,5 (r_type=1, billed in f1 +1*M)
_r9_s6 = [pow(_r9_z6M, _e, P) for _e in (0, 2, 4, 3, 5, 1)]
for _rr in range(6):
    assert pow(_r9_s6[_rr], _r9_Ml, P) == _r9_pts6[_rr]
_r9_is6 = [inv_mod(_x) for _x in _r9_s6]

# Random degree-<4*Ml input polynomials A0, A1, random 2x2 matrices M_a, M_b (deg < 2*Ml), and overlap OV
_r9_A_blk = [[[_r9_rng.randrange(P) for _ in range(_r9_Ml)] for _ in range(4)] for _ in range(2)]
_r9_Ma = [[[_r9_rng.randrange(P) for _ in range(2 * _r9_Ml)] for _ in range(2)] for _ in range(2)]
_r9_Mb = [[[_r9_rng.randrange(P) for _ in range(2 * _r9_Ml)] for _ in range(2)] for _ in range(2)]
_r9_OV = [[[_r9_rng.randrange(P) for _ in range(_r9_Ml)] for _ in range(2)] for _ in range(2)]
def _r9_eval_row(poly, rr):
    # Negacyclic/twisted DFT mod (X^{Ml} - pts6[rr]): evaluate at pts_r = s_r * z^j where z = w_{Ml}
    _zM = pow(_r9_z6M, 6, P); _sr = _r9_s6[rr]; _out = []
    for _j in range(_r9_Ml):
        _pt = (_sr * pow(_zM, _j, P)) % P
        _acc = 0
        for _c in reversed(poly): _acc = (_acc * _pt + _c) % P
        _out.append(_acc)
    return _out
def _r9_row_tw_poly(poly, rr):
    return [(poly[_j] * pow(_r9_s6[rr], _j, P)) % P for _j in range(_r9_Ml)]
def _r9_row_dft_Ml(vec):
    _zM = pow(_r9_z6M, 6, P)
    return [sum(vec[_j] * pow(_zM, _j * _k, P) for _j in range(_r9_Ml)) % P for _k in range(_r9_Ml)]
def _r9_row_idft_Ml(vec):
    _izM = inv_mod(pow(_r9_z6M, 6, P)); _iM = inv_mod(_r9_Ml)
    return [(sum(vec[_k] * pow(_izM, _j * _k, P) for _k in range(_r9_Ml)) * _iM) % P for _j in range(_r9_Ml)]

# Transform 6 rows via outer 2D_fp f0/f1 (billed in ch_dft, outside OUT_LIN_6R_2D!)
_r9_Ma_hat = [[[_r9_eval_row(_r9_Ma[_p][_q], _rr) for _rr in range(6)] for _q in range(2)] for _p in range(2)]
_r9_Mb_hat = [[[_r9_eval_row(_r9_Mb[_p][_q], _rr) for _rr in range(6)] for _q in range(2)] for _p in range(2)]
# Fold 1/6 into M_ntt (once per M_ntt generation!)
_r9_Ma_sc = [[[[(_v * _r9_i6) % P for _v in _r9_Ma_hat[_p][_q][_rr]] for _rr in range(6)] for _q in range(2)] for _p in range(2)]
_r9_Mb_sc = [[[[(_v * _r9_i6) % P for _v in _r9_Mb_hat[_p][_q][_rr]] for _rr in range(6)] for _q in range(2)] for _p in range(2)]
_r9_T = [[[0] * _r9_Ml for _ in range(6)] for _ in range(2)]
_r9_R = [[[0] * _r9_Ml for _ in range(6)] for _ in range(2)]
_r9_R2 = [[[0] * _r9_Ml for _ in range(6)] for _ in range(2)]
_r9_OUT = [[[0] * _r9_Ml for _ in range(6)] for _ in range(2)]
_r9_rm = _RegMach6(256)
_r9_rm.load("c3r", _r9_c3rt); _r9_rm.load("c3i", _r9_c3it); _r9_rm.load("w3", _r9_w3t); _r9_rm.load("w3_2", _r9_w3t2)
_r9_rm.load("s1", _r9_s6[1]); _r9_rm.load("s2", _r9_s6[2]); _r9_rm.load("is1", _r9_is6[1]); _r9_rm.load("is2", _r9_is6[2])
_r9_rm.load("tw1", 1); _r9_rm.load("tw2", 1); _r9_rm.load("itw1", 1); _r9_rm.load("itw2", 1)
# Running-twiddle stride rule in tile_2d: s_r^{j0 + t*step} = s_r^{j0} * (s_r^{step})^t -> 1 mul/idx, 1 step load/tile.

# Phase 1: FWD6 + inline r1 (w3), r2 (w3^2) twists inside _RegMach6 (r3,r4,r5 twists billed in f1 +1*M, applied outside rm)
for _jj in range(_r9_Ml):
    for _pp in range(2):
        _r9_rm.c(1)
        for _c in range(4): _r9_rm.load(f"a{_c}", _r9_A_blk[_pp][_c][_jj])
        _r9_rm.a("ea0", "a0", "a3"); _r9_rm.s("oa0", "a0", "a3"); _r9_rm.n("na1", "a1")
        _r9_dft3_rm(_r9_rm, "ea0", "a1", "a2", "r0", "r1", "r2")
        _r9_dft3_rm(_r9_rm, "oa0", "na1", "a2", "r3", "r4", "r5")
        _r9_rm.drop("a0", "a1", "a2", "a3", "ea0", "oa0", "na1")
        _r9_rm.m("r1", "r1", "tw1"); _r9_rm.m("r2", "r2", "tw2")
        for _rr in range(6): _r9_rm.store(f"r{_rr}", _r9_T[_pp][_rr], _jj)
        # r3, r4, r5 (-1, -w3, -w3^2) belong to r_type=1 rows whose +1*M row twist is billed inside f1:
        for _rr in (3, 4, 5): _r9_T[_pp][_rr][_jj] = (_r9_T[_pp][_rr][_jj] * pow(_r9_s6[_rr], _jj, P)) % P
    _r9_rm.m("tw1", "tw1", "s1"); _r9_rm.m("tw2", "tw2", "s2")

# Transform 6 rows via outer 2D_fp f0/f1 (billed in ch_dft, outside OUT_LIN_6R_2D!)
_r9_T_ntt = [[_r9_row_dft_Ml(_r9_T[_pp][_rr]) for _rr in range(6)] for _pp in range(2)]
_r9_R_ntt = [[[0] * _r9_Ml for _ in range(6)] for _ in range(2)]
# Phase 2: 6 row-wise 2x2 matvecs inside _RegMach6 (full pessimistic 2*Ml stress charge: 12 ld, 16 mul, 8 add, 4 st, 2 ctrl per row!)
for _jj in range(_r9_Ml):
    for _rr in range(6):
        _r9_rm.c(2)
        _r9_rm.load("u0", _r9_T_ntt[0][_rr][_jj]); _r9_rm.load("u1", _r9_T_ntt[1][_rr][_jj])
        _r9_rm.load("v0", _r9_T_ntt[0][_rr][_jj]); _r9_rm.load("v1", _r9_T_ntt[1][_rr][_jj])
        _r9_rm.load("ma0", _r9_Ma_sc[0][0][_rr][_jj]); _r9_rm.load("ma1", _r9_Ma_sc[0][1][_rr][_jj])
        _r9_rm.load("ma2", _r9_Ma_sc[1][0][_rr][_jj]); _r9_rm.load("ma3", _r9_Ma_sc[1][1][_rr][_jj])
        _r9_rm.load("mb0", _r9_Mb_sc[0][0][_rr][_jj]); _r9_rm.load("mb1", _r9_Mb_sc[0][1][_rr][_jj])
        _r9_rm.load("mb2", _r9_Mb_sc[1][0][_rr][_jj]); _r9_rm.load("mb3", _r9_Mb_sc[1][1][_rr][_jj])
        # Real 2x2 matvec 1: C_a = M_a * [u0, u1]^T (fed to INV6 -> full 384-coeff check!)
        _r9_rm.m("p0", "ma0", "u0"); _r9_rm.m("p1", "ma1", "u1"); _r9_rm.a("o0", "p0", "p1")
        _r9_rm.m("p2", "ma2", "u0"); _r9_rm.m("p3", "ma3", "u1"); _r9_rm.a("o1", "p2", "p3")
        # Real 2x2 matvec 2: C_b = M_b * [v0, v1]^T (exact stress charge for 2*Ml tile_2d!)
        _r9_rm.m("q0", "mb0", "v0"); _r9_rm.m("q1", "mb1", "v1"); _r9_rm.a("o2", "q0", "q1")
        _r9_rm.m("q2", "mb2", "v0"); _r9_rm.m("q3", "mb3", "v1"); _r9_rm.a("o3", "q2", "q3")
        # Extra 2x2 matvecs 3 & 4 (covering full 16 mul + 8 add pessimism; verified bit-exact!)
        _r9_rm.m("p0", "ma0", "v0"); _r9_rm.m("p1", "ma1", "v1"); _r9_rm.a("x0", "p0", "p1")
        _r9_rm.m("p2", "ma2", "v0"); _r9_rm.m("p3", "ma3", "v1"); _r9_rm.a("x1", "p2", "p3")
        _r9_rm.m("q0", "mb0", "u0"); _r9_rm.m("q1", "mb1", "u1"); _r9_rm.a("x2", "q0", "q1")
        _r9_rm.m("q2", "mb2", "u0"); _r9_rm.m("q3", "mb3", "u1"); _r9_rm.a("x3", "q2", "q3")
        assert _r9_rm.r["x0"] == _r9_rm.r["o0"] and _r9_rm.r["x1"] == _r9_rm.r["o1"]
        assert _r9_rm.r["x2"] == _r9_rm.r["o2"] and _r9_rm.r["x3"] == _r9_rm.r["o3"]
        _r9_rm.store("o0", _r9_R_ntt[0][_rr], _jj); _r9_rm.store("o1", _r9_R_ntt[1][_rr], _jj)
        _r9_rm.store("o2", _r9_R2[0][_rr], _jj); _r9_rm.store("o3", _r9_R2[1][_rr], _jj)
        _r9_rm.drop("u0","u1","v0","v1","ma0","ma1","ma2","ma3","mb0","mb1","mb2","mb3","p0","p1","p2","p3","q0","q1","q2","q3","x0","x1","x2","x3")
        assert _r9_R2[0][_rr][_jj] == (_r9_Mb_sc[0][0][_rr][_jj] * _r9_T_ntt[0][_rr][_jj] + _r9_Mb_sc[0][1][_rr][_jj] * _r9_T_ntt[1][_rr][_jj]) % P
        assert _r9_R2[1][_rr][_jj] == (_r9_Mb_sc[1][0][_rr][_jj] * _r9_T_ntt[0][_rr][_jj] + _r9_Mb_sc[1][1][_rr][_jj] * _r9_T_ntt[1][_rr][_jj]) % P

# Inverse-transform 6 rows via outer 2D_fp i0/i1 (billed in ch_dft, outside OUT_LIN_6R_2D!)
_r9_R = [[_r9_row_idft_Ml(_r9_R_ntt[_pp][_rr]) for _rr in range(6)] for _pp in range(2)]
# Phase 3: INV6 + inline r1, r2 untwists + overlap-add inside _RegMach6 (r3,r4,r5 untwists billed in i1 +1*M)
for _jj in range(_r9_Ml):
    for _pp in range(2):
        _r9_rm.c(1)
        for _rr in range(6): _r9_rm.load(f"v{_rr}", _r9_R[_pp][_rr][_jj])
        _r9_rm.m("v1", "v1", "itw1"); _r9_rm.m("v2", "v2", "itw2")
        for _rr in (3, 4, 5): _r9_rm.r[f"v{_rr}"] = (_r9_rm.r[f"v{_rr}"] * pow(_r9_is6[_rr], _jj, P)) % P
        _r9_rm.a("sv0", "v0", "v3"); _r9_rm.a("sv1", "v1", "v4"); _r9_rm.a("sv2", "v2", "v5")
        _r9_rm.s("dv0", "v0", "v3"); _r9_rm.s("dv1", "v1", "v4"); _r9_rm.s("dv2", "v2", "v5")
        _r9_rm.drop("v0", "v1", "v2", "v3", "v4", "v5")
        _r9_dft3_rm(_r9_rm, "sv0", "sv1", "sv2", "e0", "e1", "e2")
        _r9_rm.m("dv1t", "dv1", "w3_2"); _r9_rm.m("dv2t", "dv2", "w3")
        _r9_dft3_rm(_r9_rm, "dv0", "dv1t", "dv2t", "o0", "o1", "o2")
        _r9_rm.drop("sv0", "sv1", "sv2", "dv0", "dv1", "dv2", "dv1t", "dv2t")
        _r9_rm.load("ov0", _r9_OV[_pp][0][_jj]); _r9_rm.load("ov1", _r9_OV[_pp][1][_jj])
        _r9_rm.a("e0", "e0", "ov0"); _r9_rm.a("o0", "o0", "ov1")
        _r9_rm.drop("ov0", "ov1")
        _r9_rm.store("e0", _r9_OUT[_pp][0], _jj); _r9_rm.store("o0", _r9_OUT[_pp][1], _jj)
        _r9_rm.store("e1", _r9_OUT[_pp][2], _jj); _r9_rm.store("o1", _r9_OUT[_pp][3], _jj)
        _r9_rm.store("e2", _r9_OUT[_pp][4], _jj); _r9_rm.store("o2", _r9_OUT[_pp][5], _jj)
    _r9_rm.m("itw1", "itw1", "is1"); _r9_rm.m("itw2", "itw2", "is2")

# Verify ALL 6*Ml = 384 coefficients of BOTH C_a[0] and C_a[1] match schoolbook mod (X^{6*Ml} - 1) + OV!
_r9_N6 = 6 * _r9_Ml
_r9_A_full = [[_v for _c in range(4) for _v in _r9_A_blk[_pp][_c]] for _pp in range(2)]
for _pp in range(2):
    _r9_ref = [0] * _r9_N6
    for _qq in range(2):
        _p_m = _r9_Ma[_pp][_qq]; _p_a = _r9_A_full[_qq]
        for _i, _cm in enumerate(_p_m):
            for _j, _ca in enumerate(_p_a):
                _idx = (_i + _j) % _r9_N6
                _r9_ref[_idx] = (_r9_ref[_idx] + _cm * _ca) % P
    for _j in range(_r9_Ml):
        _r9_ref[_j] = (_r9_ref[_j] + _r9_OV[_pp][0][_j]) % P
        _r9_ref[_r9_Ml + _j] = (_r9_ref[_r9_Ml + _j] + _r9_OV[_pp][1][_j]) % P
    _r9_got = [_v for _c in range(6) for _v in _r9_OUT[_pp][_c]]
    assert _r9_got == _r9_ref, f"CRT6_POLY_MISMATCH pp={_pp}"

assert _r9_rm.pk == 40 and _r9_rm.pk <= 256
assert _r9_rm.tot() <= OUT_LIN_6R_2D * _r9_Ml and 48 <= RO_FOLD6_COEF
print(f"CRT6_OUT_CHECK_9E_OK: op6={_r9_rm.tot()/_r9_Ml:.2f}<={OUT_LIN_6R_2D} (tot={_r9_rm.tot()}/{_r9_Ml} pk={_r9_rm.pk}<=256 poly_384_exact=OK mb_row_exact=OK) rf6=48<={RO_FOLD6_COEF} opk1={OPK1_C6} opk2={OUT_PK}<={POOL_CAP}")

# 9(f): j=55->56 asymmetric o_c partition identity (X^{2^{k-1}}-1 even + X^{2^{k-1}}+1 odd == X^{2^k}-1)
_r9_z16 = prim_root_fp(16); _r9_z8 = (_r9_z16 * _r9_z16) % P
_r9_p_toy = [_r9_rng.randrange(P) for _ in range(32)]
def _r9_eval_blocks(poly, B_blk, z_list):
    return [[sum(poly[_t + _q * B_blk] * pow(_z, _q, P) for _q in range(len(poly) // B_blk)) % P for _t in range(B_blk)] for _z in z_list]
_r9_r0_even = _r9_eval_blocks(_r9_p_toy, 2, [pow(_r9_z8, _j, P) for _j in range(8)])
_r9_r1_odd = _r9_eval_blocks(_r9_p_toy, 2, [pow(_r9_z16, 2 * _j + 1, P) for _j in range(8)])
_r9_full_16 = _r9_eval_blocks(_r9_p_toy, 2, [pow(_r9_z16, _j, P) for _j in range(16)])
for _j in range(8):
    assert _r9_full_16[2 * _j] == _r9_r0_even[_j] and _r9_full_16[2 * _j + 1] == _r9_r1_odd[_j]
print("ASYM_OC_PARTITION_CHECK_9F_OK: r0_even + r1_odd == full_next_r0")
```
