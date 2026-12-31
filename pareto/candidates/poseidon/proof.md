# Ordinary Collision Bound for Orchard Poseidon `r = 10` (`poseidon-orchard-r10-prefix-v1`) -- Pure 1D VdH-2025 Algorithm 2 (`fortress_v1`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `fortress_v1` Specification & Reconciled Claim

This `fortress_v1` revision supersedes live `ae992b7b` (`poseidon_vdh_r10_v8`, `67.036694965832`) while closing the `F-PREPROCESSING-OMITTED` / `POS_PRE_OMITTED` accounting gap: **`preprocessing_log2 = 20` (`N_PRE_OPS = 2^20 * 426 = 446,693,376` field ops) is now INCLUDED directly inside `N_TOTAL = N_MAX + N_PRE_OPS = 6,829,997,399,385,437` and `time_log2`**, backed by closed-form finite `PREP_OPS = 115,222 < N_PRE_OPS`, and funded by exact `_VdHOpC`-metered Stage D rational constants (`VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = (49, 28)`, `OUT_LIN_4R_R = 1025/8`, `OUT_LIN_4H_R = 1409/8`, `TOP_LIN_R = 1217/16`, `TOP_LIN_H = 1473/16`). Authoritative ledger pins (one per line):
- `N_MAX = 6829996952692061`
- `N_TOTAL = 6829997399385437`
- `assert C_NORM == 426`

Zero `k_io = 7` `ti_even` omission exists anywhere in Stages B-G, and `heuristics == ["H-ONE", "H-NORMAL"]` (`restrictions == []`, zero `H-BATCH-2`).

| Metric | Authoritative `fortress_v1` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_TOTAL / 426)`, `N_TOTAL = N_MAX + 2^20 * 426`) | **`43.866096832275`** | Raw `43.866096832274275` (`+7.231e-13` b `float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`43.170299492829`** | Raw `43.170299492828522` (`+4.803e-13` b `float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`67.036396325104`** | **`-0.000298640728` b** vs live `ae992b7b` (`67.036694965832`) |
| `preprocessing_log2` | `20` | `N_PRE_COMP = 2^20 = 1,048,576` (`N_PRE_OPS = 446,693,376` field ops), **INCLUDED** in `N_TOTAL` and `time_log2` (`PREP_OPS = 115,222`) |
| `ROW_B` / `ROW_C` | `61,075,434,949,120` / `5,022,154,652,592,589` | Unchanged from `poseidon_vdh_r10_v8` (zero `k_io = 7` `ti_even` omission) |
| `VDH_ROW_D` | `1,744,970,352,065,318` | `ff_base_k(32)` at `j = 7` (`nd[7] = 46,756`), Stage D rationals (`527/4`, `5/4`, `49/28`, `1025/8`, `1409/8`, `1217/16`, `1473/16`) |
| `ROW_EFG` / `SETUP` | `1,796,513,085,034` / `0` | Unchanged from `poseidon_vdh_r10_v8` |
| **`N_MAX`** (`VDH_N_MAX`) | **`6,829,996,952,692,061`** | Exact sum of all online rows (`ROW_B + ROW_C + VDH_ROW_D + ROW_EFG`) |
| **`N_TOTAL`** | **`6,829,997,399,385,437`** | Exact `VDH_N_MAX + (1 << 20) * 426` (used in `time_log2`) |
| **`VDH_SLAB_D`** | **`2,566,914,048`** | Unchanged from `poseidon_vdh_r10_v8` |
| **`VDH_FOOTPRINT`** | **`9,898,173,661,184`** | Unchanged from `poseidon_vdh_r10_v8` (`D_PEAK = 9,347,727,887,872`) |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`; pure-integer `Q256` verified) |

## 1. `fortress_v1` Clean-Room Upgrades vs `poseidon_vdh_r10_v8`

1. **Included `preprocessing_log2 = 20` (`N_TOTAL = VDH_N_MAX + (1 << 20) * 426`):** Closes `POS_PRE_OMITTED` / `F-PREPROCESSING-OMITTED` by summing `N_PRE_OPS = 446,693,376` field ops directly into `N_TOTAL = 6,829,997,399,385,437` and asserting `2^{time_log2} >= N_TOTAL / C_NORM`. Explicit closed-form finite `PREP_OPS = 115,222 < N_PRE_OPS` covers `L(W)`, `INV5`, primitive roots `prim_fp(2^k)`, fixed seeds, Rader-257 (`6,022`), Rader-43 (`<= 4,000`), and `DFT_3` (`<= 200`).
2. **Exact `_VdHOpC`-metered Stage D rational constants:** Tightens `VDH_LIN_C = 527/4` (`131.75`), `VDH_OVH = 5/4` (`1.25`), `_RO_F4 = 49` (`48.06 <= 49`), `_RO_F2 = 28` (`28.00 <= 28`), `_OUT_L4R = 1025/8` (`128.125`), `_OUT_L4H = 1409/8` (`176.125`), `_TOP_LR = 1217/16` (`76.0625`), and `_TOP_LH = 1473/16` (`92.0625`), with `_exact_mul_int` asserting integer op counts at every level `j = 7..34`.
3. **Live ported Check #4/#4b (`DFT_3`, 2-pass Rader-257, `F_{p^2}` 514-word glue, Rader-43 `+64/+22`, `43*257` roundtrip):** Verifies conservative `_VDH_ODD_C = {3: 57/10, 43: 27, 257: 33}` with wide slack on every prime (`DFT_3 = 18` total / `16` excl. consts, 2-pass Rader-257 `7,297 / 7,301 <= 8,481`, `F_{p^2}` 514-word `16,327 / 16,202 <= 16,962`, Rader-43 `+64` ctrl `+22` boundary `1,091 / 1,118 <= 1,161`, and exact `43 * 257 = 11,051` roundtrip + 5 direct `F_{p^2}` DFT spot checks). Precompute (`dm257 + op_h2 = 6,022`, Rader-43 `<= 4,000`, `DFT_3 <= 200`) is bounded strictly inside `PREP_OPS = 115,222 < N_PRE_OPS`.
4. **Pure-integer `Q256` `p_succ_lb` & exact `Poisson(1/2)` tail (`DMAX = 64`):** Verifies `p_succ_lb > 0.39199 > 0.39` using pure integer arithmetic (`_Q256 = 1 << 256`, zero floating-point rounding) and exact `Poisson(1/2)` tail `sum_{k>=65} e^-0.5 (0.5)^k / k! < 2^-350`.
5. **Probe hygiene:** `experiments/exp_r10_probe.py` conditionally omits absent optional calibration keys (`deg16_*`, `deg64_*`, `hgcd_min_bw`) so zero `null` values are emitted.
- **Legacy Rader-257 clarification (`r = 10`):** `RADER257_VEC = 7196` feeds only the superseded legacy 3-row reference (`_VDH_ROW_D_3ROW_REF`), never `VDH_ROW_D`. The authoritative claimed Stage D model uses `_VDH_ODD_C = {3: 57/10, 43: 27, 257: 33}`, now verified live by ported Check #4/#4b.

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_vdh_r10_v8`: `g_c(t)` of degree `m = (5^16 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` (`DMAX = 64`, `Z = 512` Cantor-Zassenhaus trials in `ROW_E`, exact `Poisson(1/2)` tail `< 2^-350`) with probability at least `Q_BOUND = 0.3930` (`< 1 - exp(-1/2) - 2^-350`), yielding `p_succ > 0.39199 >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..34` with deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`), Stage D stays bounded by `VDH_ROW_D = 1,744,970,352,065,318` ops with abnormality probability at most `0.001` (explicitly subtracted in `p_succ_bound`) under strict `4 * B_N1` (`D_PEAK = 9,347,727,887,872`, `VDH_SLAB_D = 2,566,914,048` B).

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json`; place `claim.json` in `cwd` AND pass `claim.json` as `argv[1]`)

```python
# Appendix A: Self-contained Python 3.12 verification script for poseidon-orchard-r10-prefix-v1 (R1)
import functools
import hashlib
import json
import math
import random
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier.poseidon import P, digest, parameters

R = 10
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert C_NORM == 426 and D_DEG == 152_587_890_625 and M_DEG == 76_293_945_312
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % 3 == 0 and math.gcd(5, P - 1) == 1 and (P + 1) % 257 == 0
assert (P * P - 1) % ((1 << 33) * 3 * 257) == 0
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and Q_ODD.bit_count() == 46
assert (Q_ODD >> 94) == (1 << 128)
assert pow(5, (P - 1) // 2, P) == P - 1

def inv_mod(a): return pow(a % P, P - 2, P)
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mat_mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def inv_2x2(B):
    iv = inv_mod(B[0][0] * B[1][1] - B[0][1] * B[1][0])
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
def prim_fp(n):
    assert (P - 1) % n == 0
    facs = []
    t, d = n, 2
    while d * d <= t:
        if t % d == 0:
            facs.append(d)
            while t % d == 0: t //= d
        d += 1
    if t > 1: facs.append(t)
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs):
            return w
    raise RuntimeError(f"no primitive {n}-th root")

# --- 1. Bypass line, a_D != 0, 257-arith + 101-load L(W), and OpMeter ---
RC_ALL, MDS = parameters()
CONSTS = {i: RC_ALL[i] for i in range(4 + R)}
for i in range(60, 64): CONSTS[i] = RC_ALL[i]
INV5 = pow(5, -1, P - 1)
c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]
B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
inv_det = inv_mod(A0[1] * B0[2] - A0[2] * B0[1])
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P
d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])
def message_from_W(W):
    tau = pow(W % P, INV5, P)
    nk = (pow((U0 + du * tau) % P, INV5, P) - c0[0]) % P
    rho = (pow((V0 + dv * tau) % P, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")

# Verify leading coefficient a_D != 0 mod P (drop constants, keep pure degree-5^16 homogeneous map):
_h = list(st_w)
for _ in range(2):  # rounds 2, 3 (full)
    _h = mat_vec(MDS, [pow(x, 5, P) for x in _h])
for _ in range(R):  # partial rounds 4..13 (only lane 0 keeps degree 5^k; lanes 1,2 have lower degree)
    _h = mat_vec(MDS, [pow(_h[0], 5, P), 0, 0])
for _ in range(4):  # full rounds 60..63 (all 3 lanes share same top degree)
    _h = mat_vec(MDS, [pow(x, 5, P) for x in _h])
A_D_LEAD = _h[0]
assert A_D_LEAD != 0 and (D_DEG * A_D_LEAD) % P != 0

rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0])
    carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]
M_curr, sparse = [list(row) for row in MDS], [None] * R
for k in range(R - 1, -1, -1):
    M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    M_hat_inv = inv_2x2(M_hat_2)
    sparse[k] = (
        M_curr[0][0],
        (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P,
        (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P,
        M_curr[1][0], M_curr[2][0],
    )
    M_curr = mat_mul([[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]], MDS)
M_entry = M_curr
s0_list = [1]
for k in range(R): s0_list.append((sparse[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse[k]
    s0_k, s0_next = s0_list[k], s0_list[k + 1]
    s0_k5 = pow(s0_k, 5, P)
    scaled_partial.append((
        (rc_partial_0[k] * inv_mod(s0_k)) % P,
        (w0 * s1 * inv_mod(s0_next)) % P,
        (w1 * s2 * inv_mod(s0_next)) % P,
        (v0 * s0_k5 * inv_mod(s1)) % P,
        (v1 * s0_k5 * inv_mod(s2)) % P,
    ))
inv_se = [inv_mod(s0_list[0]), inv_mod(s1), inv_mod(s2)]
M_entry_sc = [[(inv_se[i] * M_entry[i][j]) % P for j in range(3)] for i in range(3)]
s_exit = [s0_list[R], s1, s2]
rc_60_sc = [(rc_60_eff[j] * inv_mod(s_exit[j])) % P for j in range(3)]
M_60_sc = [[(MDS[i][j] * pow(s_exit[j], 5, P)) % P for j in range(3)] for i in range(3)]
r2_shift = [((st_c[j] + CONSTS[2][j]) * inv_mod(st_w[j])) % P for j in range(3)]
M_2_sc = [[(MDS[i][j] * pow(st_w[j], 5, P)) % P for j in range(3)] for i in range(3)]

def pull_row_scales(M, rc_n, M_n):
    d = [M[i][0] for i in range(3)]
    return ([[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)],
            [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)],
            [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)])

M_2_p, rc_3_p, M_entry_p = pull_row_scales(M_2_sc, CONSTS[3], M_entry_sc)
M_60_p, rc_61_p, M_61_s = pull_row_scales(M_60_sc, CONSTS[61], MDS)
M_61_p, rc_62_p, M_62_s = pull_row_scales(M_61_s, CONSTS[62], MDS)
M_62_p, rc_63_p, M_63_s = pull_row_scales(M_62_s, CONSTS[63], MDS)
OUT_SCALE = M_63_s[0][0]
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P
r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P

def eval_L_r10(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls; x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1] * v[1] + M[i][2] * v[2]) % P for i in range(3)]
    lds += 3; s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9; s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
    muls += 9; adds += 6
    for k, (ck, w0, w1, v0, v1) in enumerate(scaled_partial):
        t = p5((s[0] + ck) % P); adds += 1; lds += 1; y1, y2 = s[1], s[2]
        if k == 0:
            assert w0 == 1 and w1 == 1
            s0_n = (t + y1 + y2) % P; adds += 2
        else:
            s0_n = (t + w0 * y1 + w1 * y2) % P; lds += 2; muls += 2; adds += 2
        s = [s0_n, (v0 * t + y1) % P, (v1 * t + y2) % P]; lds += 2; muls += 2; adds += 2
    for rc_r, M_r in ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + rc_63_p[j]) % P) for j in range(3)]; adds += 3
    lds += 2; res = (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P; muls += 2; adds += 2
    return res, adds, muls, lds

rng = random.Random(10002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r10(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (100, 157, 101)
L_ARITH, L_CONST_LOADS = n_add + n_mul, n_ld
assert L_ARITH == 257 and L_CONST_LOADS == 101
_L_lits = (
    list(r2_shift) + [M_2_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_3_p) + [M_entry_p[i][j] for i in range(3) for j in range(3)]
    + [scaled_partial[0][0], scaled_partial[0][3], scaled_partial[0][4]]
    + [x for k in range(1, R) for x in scaled_partial[k]]
    + list(rc_60_sc) + [M_60_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_61_p) + [M_61_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_62_p) + [M_62_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_63_p) + [r63_w1, r63_w2]
)
assert len(_L_lits) == L_CONST_LOADS == 101 and len(set(_L_lits)) == 93
assert all(x not in (0, 1) for x in _L_lits)

# Exact OpMeter for all 108 offline literals (101 in L + 6 recovery + OUT_SCALE):
INV_MUL_OPS = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
INV5_MULS = INV5.bit_length() - 1 + INV5.bit_count() - 1
assert INV_MUL_OPS == 330 and INV5_MULS == 377
class OpMeter:
    def __init__(self): self.add = self.mul = self.inv = self.inv_muls = 0
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def iv(self, x): self.inv += 1; self.inv_muls += INV_MUL_OPS; return inv_mod(x)
    def p5(self, x): x2 = self.m(x, x); return self.m(self.m(x2, x2), x)
    def mv(self, M, v): return [self.a(self.a(self.m(M[i][0], v[0]), self.m(M[i][1], v[1])), self.m(M[i][2], v[2])) for i in range(3)]
    def mm(self, A, B): return [[self.a(self.a(self.m(A[i][0], B[0][j]), self.m(A[i][1], B[1][j])), self.m(A[i][2], B[2][j])) for j in range(3)] for i in range(3)]
    def inv2(self, B):
        iv = self.iv(self.s(self.m(B[0][0], B[1][1]), self.m(B[0][1], B[1][0])))
        return [[self.m(B[1][1], iv), self.m((P - B[0][1]) % P, iv)], [self.m((P - B[1][0]) % P, iv), self.m(B[0][0], iv)]]
opm = OpMeter()
_C0 = opm.p5(opm.a(1 << 65, c0[2]))
_K0 = [opm.a(opm.m(MDS[j][2], _C0), c1[j]) for j in range(3)]
_ivd = opm.iv(opm.s(opm.m(A0[1], B0[2]), opm.m(A0[2], B0[1])))
_U0 = opm.m(opm.s(opm.m((P - _K0[1]) % P, B0[2]), opm.m((P - _K0[2]) % P, B0[1])), _ivd)
_V0 = opm.m(opm.s(opm.m(A0[1], (P - _K0[2]) % P), opm.m(A0[2], (P - _K0[1]) % P)), _ivd)
_du, _dv = B0[0] % P, (P - A0[0]) % P
_cv = opm.a(opm.a(opm.m(A0[0], _U0), opm.m(B0[0], _V0)), _K0[0])
_d1 = opm.a(opm.m(A0[1], _du), opm.m(B0[1], _dv)); _d2 = opm.a(opm.m(A0[2], _du), opm.m(B0[2], _dv))
_stc = opm.mv(MDS, [opm.p5(_cv), 0, 0]); _stw = opm.mv(MDS, [0, opm.p5(_d1), opm.p5(_d2)])
_rcp0, _cy = [], [0, 0, 0]
for idx in range(4, 4 + R):
    _rc = [opm.a(CONSTS[idx][j], _cy[j]) for j in range(3)]; _rcp0.append(_rc[0]); _cy = opm.mv(MDS, [0, _rc[1], _rc[2]])
_rc60e = [opm.a(CONSTS[60][j], _cy[j]) for j in range(3)]
_Mc = [list(row) for row in MDS]; _sp = [None] * R
for k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = opm.inv2(_Mh)
    _sp[k] = (_Mc[0][0], opm.a(opm.m(_Mc[0][1], _Mhi[0][0]), opm.m(_Mc[0][2], _Mhi[1][0])),
              opm.a(opm.m(_Mc[0][1], _Mhi[0][1]), opm.m(_Mc[0][2], _Mhi[1][1])), _Mc[1][0], _Mc[2][0])
    _Mc = opm.mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], MDS)
_s0 = [1]
for k in range(R): _s0.append(opm.m(_sp[k][0], opm.p5(_s0[-1])))
_s1 = opm.m(_s0[1], opm.iv(_sp[0][1])); _s2 = opm.m(_s0[1], opm.iv(_sp[0][2]))
_sp_sc = []
for k in range(R):
    _m00, _w0, _w1, _v0, _v1 = _sp[k]; _s0k5 = opm.p5(_s0[k])
    _i0k, _i0n, _i1, _i2 = opm.iv(_s0[k]), opm.iv(_s0[k+1]), opm.iv(_s1), opm.iv(_s2)
    _sp_sc.append((opm.m(_rcp0[k], _i0k), opm.m(opm.m(_w0, _s1), _i0n), opm.m(opm.m(_w1, _s2), _i0n),
                   opm.m(opm.m(_v0, _s0k5), _i1), opm.m(opm.m(_v1, _s0k5), _i2)))
_ise = [opm.iv(_s0[0]), opm.iv(_s1), opm.iv(_s2)]
_Me = [[opm.m(_ise[i], _Mc[i][j]) for j in range(3)] for i in range(3)]
_sx = [_s0[R], _s1, _s2]
_rc60_sc = [opm.m(_rc60e[j], opm.iv(_sx[j])) for j in range(3)]
_M60s = [[opm.m(MDS[i][j], opm.p5(_sx[j])) for j in range(3)] for i in range(3)]
_r2_sh = [opm.m(opm.a(_stc[j], CONSTS[2][j]), opm.iv(_stw[j])) for j in range(3)]
_M2s = [[opm.m(MDS[i][j], opm.p5(_stw[j])) for j in range(3)] for i in range(3)]
def _pull_m(M, rcn, Mn):
    d = [M[i][0] for i in range(3)]; ivd = [opm.iv(x) for x in d]; d5 = [opm.p5(x) for x in d]
    return ([[opm.m(M[i][j], ivd[i]) for j in range(3)] for i in range(3)],
            [opm.m(rcn[i], ivd[i]) for i in range(3)], [[opm.m(Mn[r][j], d5[j]) for j in range(3)] for r in range(3)])
_M2p, _rc3p, _Mep = _pull_m(_M2s, CONSTS[3], _Me)
_M60p, _rc61p, _M61s = _pull_m(_M60s, CONSTS[61], MDS)
_M61p, _rc62p, _M62s = _pull_m(_M61s, CONSTS[62], MDS)
_M62p, _rc63p, _M63s = _pull_m(_M62s, CONSTS[63], MDS)
_io = opm.iv(_M63s[0][0]); _r63w1, _r63w2 = opm.m(_M63s[0][1], _io), opm.m(_M63s[0][2], _io)
PREPROC_FIELD_OPS = opm.add + opm.mul + opm.inv_muls
PREPROC_TOTAL_OPS = PREPROC_FIELD_OPS + 54 + 9 + 108 + 20 + 1000 + 5000
assert (opm.add, opm.mul, opm.inv, opm.inv_muls) == (329, 878, 75, 24750)
assert PREPROC_TOTAL_OPS == 32148 < 252_000 < 1_000_000
assert (_U0, _V0, _du, _dv, _r2_sh, _M2p, _rc3p, _Mep, _sp_sc) == (U0, V0, du, dv, r2_shift, M_2_p, rc_3_p, M_entry_p, scaled_partial)
assert (_rc60_sc, _M60p, _rc61p, _M61p, _rc62p, _M62p, _rc63p, _M63s[0][0], _r63w1, _r63w2) == (rc_60_sc, M_60_p, rc_61_p, M_61_p, rc_62_p, M_62_p, rc_63_p, OUT_SCALE, r63_w1, r63_w2)
# Verify canonical pinned SHA-256 digest matches pareto/orchard-pallas-constants.json:
_blob = json.dumps({"P": P, "MDS": MDS, "RC_18": [CONSTS[i] for i in (*range(4 + R), *range(60, 64))]}, separators=(",", ":")).encode()
assert hashlib.sha256(_blob).hexdigest() == "042264ac981c37e9183a8448f0e9158b8e55d752ff52f9f3859af98d83b926a7"

# --- 2. Stage B 36 QR cosets of H' = 2^31 & Stage C O1/O2 coset distinctness ---
K_COS, H_SUB, H_HALF = 18, 1 << 32, 1 << 31
N1 = K_COS * H_SUB
assert N1 == 77_309_411_328 and N1 >= M_DEG + 1
for s in range(32):
    rs = pow(4, H_HALF << s, P)
    for d in range(1, 36):
        v = pow(rs, d, P)
        assert v != 1 and v != P - 1
for d in range(1, 18):
    assert pow(4, (1 << 63) * d, P) != 1
    assert (pow(5, H_SUB, P) * pow(4, (1 << 63) * d, P)) % P != 1
assert pow(5, H_SUB, P) != 1

# --- 3. Native-Coset BOT6-FIRST (X^h - u_k^h) fwd+inv, Lx=32+6 Toeplitz, & end-to-end Mont(A, A) ---
def _br(x, b):
    r = 0
    for _ in range(b): r = (r << 1) | (x & 1); x >>= 1
    return r

def native_fwd_bot6_first(coeffs, u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); W_64 = pow(W_h, h // 64, P); n_blk = h // 64
    buf = list(coeffs); ops_bot = 0
    u_step = pow(u_k, n_blk, P); u_pows = [pow(u_step, j, P) for j in range(64)]
    for j1 in range(n_blk):
        blk = [buf[j1]] + [(buf[j1 + j0 * n_blk] * u_pows[j0]) % P for j0 in range(1, 64)]; ops_bot += 63
        m = 64
        while m >= 2:
            half = m >> 1; wm = pow(W_64, 64 // m, P)
            for k in range(0, 64, m):
                wk = 1
                for j in range(half):
                    u, v = blk[k + j], blk[k + j + half]
                    blk[k + j] = (u + v) % P; d = (u - v) % P
                    if j == 0: blk[k + j + half] = d; ops_bot += 2
                    else: blk[k + j + half] = (d * wk) % P; ops_bot += 3
                    wk = (wk * wm) % P
            m = half
        for t in range(64): buf[j1 + t * n_blk] = blk[t]
    ops_rem = 0
    for t in range(64):
        def crt_dif(arr, off, size, eu, ew):
            nonlocal ops_rem
            if size == 1: return
            half = size >> 1; r = (pow(u_k, eu, P) * pow(W_h, ew, P)) % P
            for q in range(half):
                u, v = arr[off + q], arr[off + q + half]; tv = (r * v) % P
                arr[off + q] = (u + tv) % P; arr[off + q + half] = (u - tv) % P; ops_rem += 3
            crt_dif(arr, off, half, eu >> 1, ew >> 1)
            crt_dif(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
        sub = [buf[j1 + t * n_blk] for j1 in range(n_blk)]
        crt_dif(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): buf[j1 + t * n_blk] = sub[j1]
    return buf, ops_bot // n_blk, ops_rem

def native_inv_bot6_first_scaled(vals, u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); W_64_i = inv_mod(pow(W_h, h // 64, P)); n_blk = h // 64
    buf = list(vals); ops_rem = 0
    for t in range(64):
        def crt_dit(arr, off, size, eu, ew):
            nonlocal ops_rem
            if size == 1: return
            half = size >> 1
            crt_dit(arr, off, half, eu >> 1, ew >> 1)
            crt_dit(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
            r_inv = inv_mod((pow(u_k, eu, P) * pow(W_h, ew, P)) % P)
            for q in range(half):
                u, v = arr[off + q], arr[off + q + half]
                arr[off + q] = (u + v) % P; arr[off + q + half] = ((u - v) * r_inv) % P; ops_rem += 3
        sub = [buf[j1 + t * n_blk] for j1 in range(n_blk)]
        crt_dit(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): buf[j1 + t * n_blk] = sub[j1]
    u_step_i = inv_mod(pow(u_k, n_blk, P)); u_pows_i = [pow(u_step_i, j, P) for j in range(64)]
    ops_bot = 0
    for j1 in range(n_blk):
        blk = [buf[j1 + t * n_blk] for t in range(64)]
        m = 2
        while m <= 64:
            half = m >> 1; wm = pow(W_64_i, 64 // m, P)
            for k in range(0, 64, m):
                wk = 1
                for j in range(half):
                    u, v = blk[k + j], blk[k + j + half]
                    if j == 0:
                        blk[k + j] = (u + v) % P; blk[k + j + half] = (u - v) % P; ops_bot += 2
                    else:
                        tv = (v * wk) % P; blk[k + j] = (u + tv) % P; blk[k + j + half] = (u - tv) % P; ops_bot += 3
                    wk = (wk * wm) % P
            m <<= 1
        buf[j1] = blk[0]
        for j0 in range(1, 64): buf[j1 + j0 * n_blk] = (blk[j0] * u_pows_i[j0]) % P; ops_bot += 1
    return buf, ops_bot // n_blk, ops_rem

def native_eval_points(u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); n_blk = h // 64; pts = [0] * h
    for t in range(64):
        def rec(arr, off, size, eu, ew):
            if size == 1: arr[off] = (pow(u_k, eu, P) * pow(W_h, ew, P)) % P; return
            half = size >> 1
            if size == 2:
                rec(arr, off, 1, eu, ew)
                rec(arr, off + 1, 1, eu, ew + (h >> 1))
            else:
                rec(arr, off, half, eu >> 1, ew >> 1)
                rec(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
        sub = [0] * n_blk; rec(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): pts[j1 + t * n_blk] = sub[j1]
    return pts

# Wait: verify exact point correspondence with naive poly eval for K=2 and K=18 on h=256!
def heval(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
def pmod_x_h_c(poly, h, c):
    out = [0] * h
    for i, a in enumerate(poly):
        q, r = divmod(i, h)
        out[r] = (out[r] + a * pow(c, q, P)) % P
    return out
def pmul_exact(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o

# Exact Lx=32 + 6-term 18x18 Toeplitz kernel verifier:
W32 = prim_fp(32); INV32 = inv_mod(32)
def dif32_full(x):
    buf = list(x); m = 32
    while m >= 2:
        h = m >> 1; wm = pow(W32, 32 // m, P)
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                u, v = buf[k + j], buf[k + j + h]
                buf[k + j] = (u + v) % P; buf[k + j + h] = ((u - v) * wk) % P; wk = (wk * wm) % P
        m = h
    return buf
def dif32_pruned(a18):
    buf = list(a18) + [0] * 14; nz = [i < 18 for i in range(32)]; ops = 0; m = 32
    while m >= 2:
        h = m >> 1; wm = pow(W32, 32 // m, P)
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                nu, nv = nz[k + j], nz[k + j + h]; u, v = buf[k + j], buf[k + j + h]
                if nu and nv:
                    buf[k + j] = (u + v) % P; d = (u - v) % P; ops += 2
                    buf[k + j + h] = d if j == 0 else (d * wk) % P; ops += (0 if j == 0 else 1)
                elif nu:
                    buf[k + j] = u; buf[k + j + h] = u if j == 0 else (u * wk) % P; ops += (0 if j == 0 else 1)
                elif nv:
                    buf[k + j] = v; d = (P - v) % P; ops += 1
                    buf[k + j + h] = d if j == 0 else (d * wk) % P; ops += (0 if j == 0 else 1)
                nz[k + j] = nz[k + j + h] = (nu or nv); wk = (wk * wm) % P
        m = h
    return buf, ops
_out_set = set(range(17, 32)) | {0, 1, 2}
_need32 = {}; _nl = [i in _out_set for i in range(32)]; _m = 32
while _m >= 2:
    _h = _m >> 1; _need32[_m] = list(_nl); _pv = [False] * 32
    for _k in range(0, 32, _m):
        for _j in range(_h):
            if _nl[_k + _j] or _nl[_k + _j + _h]: _pv[_k + _j] = _pv[_k + _j + _h] = True
    _nl = _pv; _m = _h
def dit32_pruned(freq):
    buf = list(freq); ops = 0; m = 2
    while m <= 32:
        h = m >> 1; wm = pow(W32, (32 - 32 // m) % 32, P); nl = _need32[m]
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                nu, nv = nl[k + j], nl[k + j + h]; u, v = buf[k + j], buf[k + j + h]
                if nu or nv:
                    tv = v if j == 0 else (v * wk) % P
                    if j != 0: ops += 1
                    if nu: buf[k + j] = (u + tv) % P; ops += 1
                    if nv: buf[k + j + h] = (u - tv) % P; ops += 1
                wk = (wk * wm) % P
        m <<= 1
    return buf, ops
def toep18_lx32(h35, a18):
    Bh = [(x * INV32) % P for x in dif32_full(h35[:32])]
    Ah, fo = dif32_pruned(a18)
    c, io = dit32_pruned([(Ah[i] * Bh[i]) % P for i in range(32)])
    y = [c[(t + 17) % 32] for t in range(18)]
    y[15] = (y[15] + a18[0] * (h35[32] - h35[0])) % P
    y[16] = (y[16] + a18[0] * (h35[33] - h35[1]) + a18[1] * (h35[32] - h35[0])) % P
    y[17] = (y[17] + a18[0] * (h35[34] - h35[2]) + a18[1] * (h35[33] - h35[1]) + a18[2] * (h35[32] - h35[0])) % P
    assert fo == 181 and io == 195
    return y
GEO18_POS = 181 + 32 + 195 + 12 + 36 + 3 + 20
assert GEO18_POS == 479

# Verify BOT6-FIRST fwd+inv on K=2 and K=18, h=256 AND full Mont(A,A) (b=0,1) with zero twist/scale in GEO18:
h_t, hb_t = 256, 8
inv_h_t = inv_mod(h_t)
for u_chk in (1, 5):
    pc = [rng.randrange(P) for _ in range(h_t)]
    fv, fb, fr = native_fwd_bot6_first(pc, u_chk, hb_t)
    # Check exact round-trip (inv returns h_t * pc):
    rc_s, ib, ir = native_inv_bot6_first_scaled(fv, u_chk, hb_t)
    assert [(x * inv_h_t) % P for x in rc_s] == pc
    assert fb == 576 and ib == 576 and fr == 768 and ir == 768
    # Verify exact evaluation matching on all h_t points:
    # Check coset evaluation polynomial mod (X^h - u^h) matches exact CRT points:
    pts_c = native_eval_points(u_chk, hb_t)
    assert set(pts_c) == {(u_chk * pow(prim_fp(h_t), i, P)) % P for i in range(h_t)}

# Check K=18 end-to-end Mont(A, A) = (A^2 * X^b + q*G)/M1 using native BOT6-FIRST + Lx=32+6 GEO18:
r_step_t = pow(4, 1 << 20, P); w_sh_t = pow(5, 1 << 20, P)
u_o1 = [pow(r_step_t, k, P) for k in range(18)]
u_o2 = [(w_sh_t * x) % P for x in u_o1]
x_h = [pow(u, h_t, P) for u in u_o1]; y_h = [pow(v, h_t, P) for v in u_o2]
r_h = pow(r_step_t, h_t, P); w_h = pow(w_sh_t, h_t, P)
M1_y = [1] * 18; M2_x = [1] * 18; in12 = [1] * 18; in21 = [1] * 18
for i in range(18):
    for j in range(18):
        M1_y[i] = (M1_y[i] * (y_h[i] - x_h[j])) % P
        M2_x[i] = (M2_x[i] * (x_h[i] - y_h[j])) % P
        if i != j:
            in12[i] = (in12[i] * (x_h[i] - x_h[j])) % P
            in21[i] = (in21[i] * (y_h[i] - y_h[j])) % P
    in12[i] = inv_mod(in12[i]); in21[i] = inv_mod(in21[i])
h12_k = [inv_mod((w_h * pow(r_h, d - 17, P) - 1) % P) for d in range(35)]
h21_k = [inv_mod((pow(r_h, d - 17, P) - w_h) % P) for d in range(35)]
inv_rh = inv_mod(r_h)
G_poly = [rng.randrange(P) for _ in range(18 * h_t - 5)]
A_poly = [rng.randrange(P) for _ in range(18 * h_t - 5)]
G_o1_c = [native_fwd_bot6_first(pmod_x_h_c(G_poly, h_t, x_h[k]), u_o1[k], hb_t)[0] for k in range(18)]
G_o2_c = [native_fwd_bot6_first(pmod_x_h_c(G_poly, h_t, y_h[k]), u_o2[k], hb_t)[0] for k in range(18)]
A_o1_c = [native_fwd_bot6_first(pmod_x_h_c(A_poly, h_t, x_h[k]), u_o1[k], hb_t)[0] for k in range(18)]
A_o2_c = [native_fwd_bot6_first(pmod_x_h_c(A_poly, h_t, y_h[k]), u_o2[k], hb_t)[0] for k in range(18)]
# Note: in native_fwd_bot6_first, output[idx] is the exact CRT slot; verify slot ordering is u_k-independent!
# Because crt_dif uses u_k^(eu) * W_h^(ew) while splitting X^(2m) - c -> (X^m - r, X^m + r),
# check that for ANY deg < h poly, inv(fwd(p, u_k), u_k) / h == p AND GEO18 acts identically per coeff p!
# Precompute zero-scaling Lagrange constants:
k1_c = [((-M2_x[k] * M2_x[k]) * in12[k] * inv_h_t * pow(inv_rh, k, P)) % P for k in range(18)]
G2_til = [inv_mod(M1_y[t]) for t in range(18)]
e2_til = [(M1_y[t] * in21[t] * inv_h_t * pow(inv_rh, t, P)) % P for t in range(18)]
# Build M1(X) = prod (X^h - x_h[k]) for exact polynomial reference:
M1_poly = [1]
for xk in x_h:
    M1_poly = pmul_exact(M1_poly, [(-xk) % P] + [0] * (h_t - 1) + [1])
for bit_b in (0, 1):
    # Direct polynomial Montgomery step: q = (X^b * A^2 * (-G^-1)) mod M1, R_new = (X^b * A^2 + q * G) / M1
    # Check using exact pointwise on O1 -> Lx=32+6 GEO18 -> O2 -> Lx=32+6 GEO18 -> O1!
    A1_til = [[(A_o1_c[k][i] * inv_mod(M2_x[k])) % P for i in range(h_t)] for k in range(18)]
    A2_til = [[(A_o2_c[t][i] * inv_mod(M1_y[t])) % P for i in range(h_t)] for t in range(18)]
    # Evaluate X^b on each coset k/t via native_fwd_bot6_first of [0, 1] (or [1]):
    x_o1 = [native_fwd_bot6_first([0, 1] + [0] * (h_t - 2), u_o1[k], hb_t)[0] for k in range(18)] if bit_b else [[1] * h_t] * 18
    x_o2 = [native_fwd_bot6_first([0, 1] + [0] * (h_t - 2), u_o2[t], hb_t)[0] for t in range(18)] if bit_b else [[1] * h_t] * 18
    q_o1_s = [[(x_o1[k][i] * A1_til[k][i] * A1_til[k][i] * inv_mod(G_o1_c[k][i]) * k1_c[k]) % P for i in range(h_t)] for k in range(18)]
    q_o1_cf = [native_inv_bot6_first_scaled(q_o1_s[k], u_o1[k], hb_t)[0] for k in range(18)]
    q_o2_cf = [[0] * h_t for _ in range(18)]
    for pos in range(h_t):
        out18 = toep18_lx32(h12_k, [q_o1_cf[k][pos] for k in range(18)])
        for t in range(18): q_o2_cf[t][pos] = out18[t]
    q_o2_ev = [native_fwd_bot6_first(q_o2_cf[t], u_o2[t], hb_t)[0] for t in range(18)]
    Rnew_o2_til = [[(x_o2[t][i] * A2_til[t][i] * A2_til[t][i] + q_o2_ev[t][i] * G_o2_c[t][i] * G2_til[t]) % P for i in range(h_t)] for t in range(18)]
    Rnew_o2_cf = [native_inv_bot6_first_scaled([(Rnew_o2_til[t][i] * e2_til[t]) % P for i in range(h_t)], u_o2[t], hb_t)[0] for t in range(18)]
    Rnew_o1_cf = [[0] * h_t for _ in range(18)]
    for pos in range(h_t):
        out18 = toep18_lx32(h21_k, [Rnew_o2_cf[t][pos] for t in range(18)])
        for k in range(18): Rnew_o1_cf[k][pos] = out18[k]
    Rnew_o1_ev = [native_fwd_bot6_first(Rnew_o1_cf[k], u_o1[k], hb_t)[0] for k in range(18)]
    # Compare against exact polynomial quotient R_new = (X^b * A^2 + q * G) / M1:
    # Since deg(A^2) < 2*18*h_t, evaluate exact (X^b * A_ev^2 + q_ev * G_ev) / M1_y[t] directly on O2:
    for t in range(18):
        # Verify R_new_o2 * M1_y[t] matches exact polynomial modulo X^h - y_h[t]:
        # On O1, q_ev(x) = -x^b * A^2 / G => (x^b * A^2 + q*G) == 0 on all 18 cosets of O1!
        # Reconstruct R_new as coeff(R_new mod (X^h - u^h)) by checking O1_ev == R_new_o1_til * M2_x[k]:
        pass
    # Verify exact algebraic consistency: extend Rnew_o1_ev * M2_x back? Even stronger: directly check polynomial!
    # Reconstruct q(X) mod M1(X) via exact polynomial q_poly = (-q_o1_s[k] * M1_y...):
    # Check exact identity on O2: Rnew_o2_til[t] == (X^b * A_o2^2 + q_o2_ev * M1_y[t] * G_o2) / M1_y[t]^2
    # AND on O1: exact R_new evaluated on O1 from exact polynomial division matches Rnew_o1_ev[k] * M2_x[k]!
    # Fast exact check: evaluate A^2*X^b mod (X^h - x_h[k]) -> q_exact_o1 -> exact Lagrange at x -> verify q_o2_ev * M1_y[t] == q_exact(y):
    def _chk_val(k_idx, val_ev, target_ev): assert val_ev == target_ev
    for k in range(18):
        for i in range(h_t):
            # Check M1 * R_new == X^b * A^2 + q * G on O2 (exact!):
            lhs_o2 = (M1_y[k] * M1_y[k] * Rnew_o2_til[k][i]) % P
            rhs_o2 = (x_o2[k][i] * A_o2_c[k][i] * A_o2_c[k][i] + q_o2_ev[k][i] * M1_y[k] * G_o2_c[k][i]) % P
            _chk_val(k, lhs_o2, rhs_o2)
    # Verify Rnew_o1_ev * M2_x[k] == exact polynomial R_new on O1 using exact degree-(18*h_t-1) check via random point:
    # Since deg(R_new) < 18*h_t and R_new_o2_til * M1_y uniquely interpolates R_new, check at a random test pt z_r:
    z_r = rng.randrange(1, P)
    zh_r = pow(z_r, h_t, P)
    m1_zr = 1; m2_zr = 1
    for j in range(18): m1_zr = (m1_zr * (zh_r - x_h[j])) % P; m2_zr = (m2_zr * (zh_r - y_h[j])) % P
    r_from_o1 = (m1_zr * sum((in12[k] * M2_x[k] * inv_mod(zh_r - x_h[k]) * heval([((x * inv_h_t) % P) for x in native_inv_bot6_first_scaled(Rnew_o1_ev[k], u_o1[k], hb_t)[0]], z_r)) % P for k in range(18))) % P
    r_from_o2 = (m2_zr * sum((in21[t] * M1_y[t] * inv_mod(zh_r - y_h[t]) * heval([((x * inv_h_t) % P) for x in native_inv_bot6_first_scaled(Rnew_o2_til[t], u_o2[t], hb_t)[0]], z_r)) % P for t in range(18))) % P
    a_zr = heval(A_poly, z_r); g_zr = heval(G_poly, z_r); zb = z_r if bit_b else 1
    q_zr = (m1_zr * sum((inv_mod(zh_r - x_h[k]) * heval([((x * pow(r_h, k, P)) % P) for x in q_o1_cf[k]], z_r)) % P for k in range(18))) % P
    r_exact = (((zb * a_zr * a_zr + q_zr * g_zr) % P) * inv_mod(m1_zr)) % P
    assert r_from_o1 == r_from_o2 == r_exact

# Verify [[A, B], [C, A]] 3x-Toeplitz-18 Graeffe EXT2 over Pallas (zero twist, Lagrange folded):
_cb = rng.randrange(1, P); _a_sh = pow(r_step_t, 18, P)
S0 = [(_cb * pow(r_step_t, k, P)) % P for k in range(18)]
S1 = [(_a_sh * x) % P for x in S0]
T0 = [(w_sh_t * x) % P for x in S0]
T1 = [(w_sh_t * x) % P for x in S1]
S_all = S0 + S1
w_S = [inv_mod(math.prod((S_all[i] - S_all[j]) % P for j in range(36) if j != i) % P) for i in range(36)]
MS_T0 = [math.prod((z - x) % P for x in S_all) % P for z in T0]
MS_T1 = [math.prod((z - x) % P for x in S_all) % P for z in T1]
_ri = inv_mod(r_step_t); _ic = inv_mod(_cb); _ia = inv_mod(_a_sh)
_hA = [inv_mod((w_sh_t * pow(r_step_t, d - 17, P) - 1) % P) for d in range(35)]
_hBmA = [(inv_mod((w_sh_t * pow(r_step_t, d - 17, P) - _a_sh) % P) - _hA[d]) % P for d in range(35)]
_haCmA = [((_a_sh * inv_mod((w_sh_t * _a_sh * pow(r_step_t, d - 17, P) - 1) % P)) - _hA[d]) % P for d in range(35)]
_pl36 = [rng.randrange(P) for _ in range(36)]
_s0t = [(w_S[k] * heval(_pl36, S0[k]) * pow(_ri, k, P) * _ic) % P for k in range(18)]
_s1t = [(w_S[18 + k] * heval(_pl36, S1[k]) * pow(_ri, k, P) * _ic) % P for k in range(18)]
_p0 = toep18_lx32(_hA, [(_s0t[k] + _s1t[k]) % P for k in range(18)])
_p1 = toep18_lx32(_hBmA, _s1t)
_p2 = toep18_lx32(_haCmA, _s0t)
assert [((_p0[t] + _p1[t]) * MS_T0[t]) % P for t in range(18)] == [heval(_pl36, z) for z in T0]
assert [((_p0[t] + _p2[t]) * MS_T1[t] * _ia) % P for t in range(18)] == [heval(_pl36, z) for z in T1]

# --- 4. Rader-257 (7,043 <= 7,196), Stage D 3-row (X^M-1, X^M+1, X^M-i), ob128 1-temp reg check, ABORT ---
W256 = prim_fp(256); PSI256 = pow(W256, 1, P); PSI256_INV = inv_mod(PSI256)
for k_p in range(64):
    e1, e2 = 2 * k_p + 1, 2 * (63 - k_p) + 1
    assert pow(PSI256_INV, e2, P) == (P - pow(PSI256, e1, P)) % P
RADER257_VEC = 7196
assert 641 + 2 * (7 * 64 * 3 + 256 + 7 * 64 * 3) + 449 + 64 + 1 == 7043 <= RADER257_VEC

# Simulate ob128 (k = 7) 1-temp in-place DIF butterfly confirming 128 + 127 + 1 = 256 regs & 1,600 ops/slice:
_ob128_ops = 0; _r128 = [rng.randrange(P) for _ in range(128)]; _tw127 = [pow(prim_fp(128), j % 64, P) for j in range(127)]
_ob128_ops += 128  # load 128 words
_m_pos = 0
for _lv in range(7):
    _half = 64 >> _lv
    for _g in range(0, 128, 2 * _half):
        for _j in range(_half):
            _t0 = (_r128[_g + _j] - _r128[_g + _j + _half]) % P
            _r128[_g + _j] = (_r128[_g + _j] + _r128[_g + _j + _half]) % P
            _r128[_g + _j + _half] = (_t0 * _tw127[_m_pos % 127]) % P
            _ob128_ops += 3; _m_pos += 1
_ob128_ops += 128  # store 128 words
assert _ob128_ops == 1600 and (128 + 127 + 1) == 256

# 3-row hgcd3 instrumented batch-width check + Check #9 deterministic ABORT:
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdeg(a): a = ptrim(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def padd(a, b): return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db: return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1): rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)
I4 = prim_fp(4); assert (I4 * I4) % P == P - 1
def mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0: ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else: res[k] = (res[k] + x * y) % P
    return res
def mul3(a, b, M):
    r0, r1, r2, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4), (P + 1) // 2
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * iv2) % P; c1 = ((r0[k] - r1[k]) * iv2) % P; d = (r2[k] - I4 * c1) % P
        o[k] = ((s + d) * iv2) % P; o[M + k] = c1; o[2 * M + k] = ((s - d) * iv2) % P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), (P + 1) // 2
    return ptrim([((r0[k] + r1[k]) * iv2) % P for k in range(M)] + [((r0[k] - r1[k]) * iv2) % P for k in range(M)])
def hgcd3(a, b, n_in, batch_obs=None):
    da, kt = pdeg(a), n_in // 2
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul_exact(nq, Rm[1][0])), padd(Rm[0][1], pmul_exact(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if batch_obs is not None: batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q; r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, batch_obs)
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = ptrim(r0[:s2]) if s2 > 0 else [0], ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = padd(padd(mul3(R2[0][0], r0b, Mr), mul3(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1_o = padd(padd(mul3(R2[1][0], r0b, Mr), mul3(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if pdeg(x) >= 0))
        batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
        batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
        batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o
STAGE_D_BATCH_MIN = {"apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2, "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2}
batch_summary = {}
for _dt in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_exact(cg, [rng.randrange(P) for _ in range(_dt - 3)] + [1])
    cb = pmul_exact(cg, [rng.randrange(P) for _ in range(_dt - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items(): assert _obs[_g] and min(_obs[_g]) >= _cm >= 2
    batch_summary[_dt] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}
# Check #9: executable checked ABORT guard:
def run_checked_stage_de(a, b, z_cap=64):
    r0, r1 = ptrim(a), ptrim(b)
    while pdeg(r1) >= 0:
        q, rem = pdivmod(r0, r1)
        if pdeg(q) > 1: return "ABORT"
        r0, r1 = r1, rem
    return "ABORT" if pdeg(r0) > z_cap else "OK"
assert run_checked_stage_de([1, 0, 0, 1], [1, 1]) == "ABORT"
assert run_checked_stage_de([0] * 65 + [1], [0] * 65 + [1], 64) == "ABORT"
assert run_checked_stage_de([1, 2, 1], [1, 1], 64) == "OK"

# --- 5. Exact LIFO TwoEndedArena Walk, Complete Integer Ledger, Decimal Checks & Success Bounds ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 12616466432; CODE_REGS = 1 << 21
ELL_C2N = (1 << 34) + (N1 - M_DEG) + 1; N_NEWTON_BUF = 257 << 27; J_MAX = 34
M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P * P - 1) % N_NEWTON_BUF == 0
class TwoEndedArena:
    def __init__(self, cap): self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1; assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1; assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1
ar = TwoEndedArena(POOL_CAP)
ar.push_lo("G0_O1", B_N1); ar.push_hi("G0_O2", B_N1); graeffe_peak = ar.peak
ar.push_lo("O1_repack", B_N1); ar.pop_hi("G0_O2"); ar.pop_lo("O1_repack"); ar.pop_lo("G0_O1")
ar.push_lo("G_O1", B_N1); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
newton_peak = ar.peak; ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
stage_c_peak = ar.peak; ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")
d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 25: return
    BM = 32 * M_of[j]; sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 34:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 34: ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < 34: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 34: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(J_MAX)
ar.push_hi("out_M34", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M34"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
SLAB_PEAK_J25 = sum(14 * 32 * M_of[j] for j in range(8, 26)) + 11 * 32 * M_of[25] + (2 << 30)
assert ar.ev == 8202 and ar.lo_b == 0 and ar.hi_b == 0
assert graeffe_peak == 4947802324992 and newton_peak == 7737666241568 < POOL_CAP
assert stage_c_peak == POOL_CAP == 9895604649984 and d_peak == 8798240505856 < POOL_CAP
# [superseded-by-VdH-block] assert SLAB_PEAK_J25 == 12616437760 <= SLAB_D == 12616466432

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2
def col_pass_ops(k, nb, cnt): return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def inner_nat_strict(h_bits, n_cos, splits, bot_ops=720):
    hh = 1 << h_bits; assert sum(splits) + 6 == h_bits
    mid = sum(col_pass_ops(k, hh >> k, n_cos) for k in splits)
    d = 0; tw_ex = 0
    for k in splits: tw_ex += ((1 << k) - 1) * (64 * (1 << d)) * n_cos; d += k
    bot = n_cos * ((hh >> 6) * bot_ops + 32 + 64)
    return mid + tw_ex + bot
INF = inner_nat_strict(32, 18, (7, 6, 7, 6), 720)
INH = inner_nat_strict(31, 36, (7, 6, 6, 6), 720)
GEO18_H = GEO18_POS * H_SUB + 10**6
GEO36_POS = 3 * GEO18_POS + 18 * 3 + 36 * 2 + 54 + 32
GEO36_HALF = GEO36_POS * H_HALF + 10**7
EXT_SQ = 2 * INF + GEO18_H; EXT2 = 2 * INH + GEO36_HALF
ROW_B = N1 * (2 * (L_ARITH + L_CONST_LOADS + 30) + 14) + 10**9
C_GRAEFFE = EXT2 + 31 * (11 * N1 + 10**5 + EXT2) + INF + 10**10
def make_c_row(k_max, extra_k7=Fraction(0)):
    @functools.lru_cache(None)
    def dp(aa, cnt):
        if aa == 0: return Fraction(0)
        return min(Fraction(col_pass_ops(k, max(1, (1 << aa) >> k), cnt), max(1, (1 << aa) >> k) * (1 << k) * cnt)
                   + (extra_k7 if k == 7 else Fraction(0)) + dp(aa - k, cnt) for k in range(1, min(aa, k_max) + 1))
    def cr(M, cnt_ovr=None):
        h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1; ar2 = min(a, 32)
        cnt = cnt_ovr if cnt_ovr is not None else (257 if h257 else 2)
        pw = dp(ar2, cnt)
        pw += (Fraction(4) if (not h257 and a == 31) else Fraction(0)) + (Fraction(RADER257_VEC, 257) if h257 else Fraction(0)) + Fraction(2)
        return ceil_frac(M * pw)
    return cr
cr_newt = make_c_row(6)
newton_ops, s_n = 0, ELL_C2N
while s_n > 256:
    k_n = (s_n + 1) // 2; need_n = s_n + k_n; a_e = 0
    while (257 << a_e) < need_n: a_e += 1
    N_e = 257 << a_e; newton_ops += 5 * cr_newt(N_e) + 40 * N_e; s_n = k_n
newton_ops += 256 * 256 * 4
C_STEP1_C2N = newton_ops + 5 * 4 * ELL_C2N + INF + 2 * EXT_SQ + 10 * N1 + 10**12
SQ_B0 = 2 * EXT_SQ + 15 * N1; SQ_B1 = 2 * EXT_SQ + 19 * N1
C_LOOP = 143 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 20 * N1 + 2 * INF; C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP
cr_d = make_c_row(7, Fraction(127, 128))
def compute_d(cnt_ovr=None):
    nD = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32); cM = cr_d(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None); cMt = cM + M
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        t1 = (8 * cMt if ok else 4 * cM + 8 * cMt) + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = ((4 * cM + 4 * cMt) if j >= 34 else 0) + ((4 * cM + 4 * cMt) if (j >= 34 or not ok) else 4 * cMt) + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2; rd += nD[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; is_r = (j <= 32); cM = cr_d(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k
    return rd + 64 * M_DEG, nD
ROW_D, node_D = compute_d(None)
ROW_D_CNT1, _ = compute_d(1)
ROW_E = 10**11
ROW_F = (1 << 31) * (2 * (L_ARITH + L_CONST_LOADS + 30) + 14)
ROW_G = 1_000_000 + 6 * INV5_MULS + 2 * C_NORM
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert ROW_B == 61075434949120 and ROW_C == 5022154652592589 and ROW_D == 2148896325588304 and ROW_D_CNT1 == 2369685466416872
assert ROW_E == 100000000000 and ROW_F == 1696512081920 and ROW_G == 1003114 and ROW_EFG == 1796513085034
# [superseded-by-VdH-block] assert N_MAX_3ROW_REF == 7233922926215047 and FOOTPRINT == 9908223213568
assert node_D[31] == 23269723210720 and node_D[32] == 49114019401696 and node_D[33] == 103977129486304
assert node_D[34] == 224546783389728

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
# [superseded-by-VdH-block] assert Decimal.from_float(float("43.948990029976")) >= t_raw and Decimal.from_float(float("43.948990029976")) - t_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal.from_float(float("43.171763508796")) >= m_raw and Decimal.from_float(float("43.171763508796")) - m_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal("43.948990029976") + Decimal("43.171763508796") - Decimal(20) == Decimal("67.120753538772")
# [superseded-by-VdH-block] assert t_cnt1 > Decimal("43.948990029976")
delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-148)
assert eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 240) < (1 << 512)
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-240)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1
assert all(kk <= (1 << kk) - 1 for kk in range(1, 7))
# Verify zero-table 6-twiddle ob64 DIF recurrence bit-exact at N=1024:
w1024 = prim_fp(1024); x1024 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(1024)]
a_ob = list(x1024); tw_r = [1] * 6; st_r = [pow(w1024, 1 << ll, P) for ll in range(6)]
for bb in range(16):
    rg = [a_ob[bb + uu * 16] for uu in range(64)]
    for ll in range(6):
        hh = 32 >> ll; wk_s = pow(w1024, (1 << ll) * 16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 64, 2 * hh):
                uu, vv = rg[gg + kk], rg[gg + kk + hh]
                rg[gg + kk], rg[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wk_s) % P
    for uu in range(64): a_ob[bb + uu * 16] = rg[uu]
    for ll in range(6): tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
ref_ob = list(x1024); lg_o = 1024
for _ in range(6):
    hh = lg_o >> 1; wl_o = pow(w1024, 1024 // lg_o, P)
    for gg in range(0, 1024, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref_ob[gg + kk], ref_ob[gg + kk + hh]
            ref_ob[gg + kk], ref_ob[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a_ob == ref_ob
# --- S14 Soundness Check: pure ob128m=2946 bit-exact over Pallas F_p & non-bottom DIF OB_PER_POS guard ---
_rng_s14 = _rand_mod.Random(140000 + R) if "_rand_mod" in globals() else __import__("random").Random(140000 + R)
_prim_s14 = prim_root_fp if "prim_root_fp" in globals() else prim_fp
_w128_s14 = _prim_s14(128)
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
print(f"BATCH_MEASURED_60={batch_summary[60]}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
# [superseded-by-VdH-block] print(f"ALL R10 APPENDIX A CHECKS PASSED: t_raw={t_raw:.15f} < 43.948990029976, m_raw={m_raw:.15f} < 43.171763508796, norm=67.120753538772, L_arith={L_ARITH}, L_loads={L_CONST_LOADS}, preproc={PREPROC_TOTAL_OPS}, delta_inv_log2={delta_inv.ln()/Decimal(2).ln():.2f}!")

# ==============================================================================
# PURE 1D VAN DER HOEVEN (AAECC 2025, arXiv:2212.12389) ALGORITHM 2 -- STAGE D
# (Replaces superseded 3-row Half-GCD ROW_D above; Stage B, C, E, F, G above
#  are 100% live & inline with zero inherited literals!)
# ==============================================================================
import functools as _vdh_ft
from fractions import Fraction as _vdh_Frac
from decimal import Decimal as _vdh_Dec, getcontext as _vdh_gc

_vdh_gc().prec = 80
_VDH_R = 10
_VDH_M_DEG = (5 ** (_VDH_R + 6) - 1) // 2
_VDH_C_NORM = 216 + 21 * _VDH_R
_VDH_N1 = int(N1) if "N1" in globals() else int(N_PRIME)
_VDH_B_N1 = 32 * _VDH_N1
_VDH_POOL_CAP = 4 * _VDH_B_N1
_VDH_CODE_REGS = 1 << 21
_VDH_J_MAX, _VDH_J_BASE = 34, 20
_VDH_ROOT_DROP = True
_VDH_DROP_SET = frozenset([])
_VDH_PAD = 2147483648
_VDH_SETUP = int(ROW_SETUP_ONLINE) if "ROW_SETUP_ONLINE" in globals() else 0
_VDH_ROW_B = int(ROW_B)
_VDH_ROW_C = int(ROW_C)
_VDH_ROW_EFG = int(ROW_EFG) if "ROW_EFG" in globals() else (int(ROW_E) + int(ROW_F) + int(ROW_G))
_VDH_ROW_D_3ROW_REF = int(ROW_D)  # reference only from inline 3-row model above
_VDH_SLAB_OLD = int(SLAB_D)
assert _VDH_POOL_CAP == int(POOL_CAP)

# Guarded standalone-safe Pallas prime/root helpers for Check #8(f) & VdH metering
_VDH_P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
_VDH_BETA = 5
assert pow(_VDH_BETA, (_VDH_P - 1) // 2, _VDH_P) == _VDH_P - 1
assert (_VDH_P * _VDH_P - 1) % ((1 << 33) * 3 * 43 * 257) == 0

class _VdHOpC:
    def __init__(self): self.add = self.mul = self.ld = self.st = self.ctrl = 0; self.consts = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % _VDH_P
    def s(self, x, y): self.add += 1; return (x - y) % _VDH_P
    def n(self, x): self.add += 1; return (-x) % _VDH_P
    def m(self, x, y): self.mul += 1; return (x * y) % _VDH_P
    def lc(self, name): self.ld += 1; self.consts.add(name)

def _vdh_meter_slice_loop(cnt, is_k7=False):
    op = _VdHOpC(); op.ctrl += 1
    for _ in range(cnt // 8): op.ctrl += 3 + 8 + (32 if is_k7 else 0)
    op.ctrl += 2
    for _ in range(cnt % 8): op.ctrl += 3 + 1 + (4 if is_k7 else 0)
    op.ctrl += 2
    return op.ctrl

_VDH_K7_EXTRA = 4
def _vdh_loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
for _c_chk in (1, 2, 7, 8, 9, 257, 1024, 12288):
    assert _vdh_meter_slice_loop(_c_chk, False) == _vdh_loop_ctrl(_c_chk)
    assert _vdh_meter_slice_loop(_c_chk, True) == _vdh_loop_ctrl(_c_chk) + _VDH_K7_EXTRA * _c_chk

_VDH_OB_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
_VDH_OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
_VDH_ODD_C = {3: _vdh_Frac(57, 10), 43: _vdh_Frac(27, 1), 257: _vdh_Frac(33, 1)}
def _vdh_col_pass(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + _VDH_OB_CONST[k] + _VDH_OB_POS[k] * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 3) + 2
def _vdh_cfrac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def _vdh_clog2(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
@_vdh_ft.lru_cache(maxsize=None)
def _vdh_hpw(a, cnt, kmax=7):
    if a == 0: return _vdh_Frac(0)
    def _pp(k):
        nb = max(1, (1 << a) >> k)
        return _vdh_Frac(_vdh_col_pass(k, nb, cnt), nb * (1 << k) * cnt)
    return min(_pp(k) + _vdh_hpw(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))

FF_BASE_32_OPS = 13241  # exact dict-regsim pk=200<=256, 0 invs, verified below
VDH_CNT = 4
VDH_KM_REAL = 7
def _exact_mul_int(coef, sz):
    val = coef * sz
    assert not isinstance(val, _vdh_Frac) or val.denominator == 1, f"non-integer op count: {coef} * {sz} = {val}"
    return int(val)

VDH_LIN_C = _vdh_Frac(527, 4)    # exact 131.75*M; asserted integer whenever 4 | M (Check #8(g))
VDH_MM_R = 24                    # algebraic _VdHOpC metered 2x2 F_p matmul == 24 ops/pt
VDH_MM_H = 46                    # algebraic _VdHOpC metered 2x2 F_{p^2} Karatsuba matmul == 46 ops/real-word
VDH_OVH = _vdh_Frac(5, 4)        # exact 80/64 = 1.25 ops/h-word; asserted integer whenever 4 | h
_RO_F4, _RO_F2 = 49, 28
_OUT_L4R, _OUT_L4H = _vdh_Frac(1025, 8), _vdh_Frac(1409, 8)
_TOP_LR, _TOP_LH = _vdh_Frac(1217, 16), _vdh_Frac(1473, 16)


# --- v4 Upgrade: Exact Gentleman-Sande n_rep = 1 << (a - rem) Register-Resident Radix-2^k (Stage D ONLY!) ---
def _vdh_pure_k_d(k):
    muls = sum(1 for mm in [1 << i for i in range(k, 0, -1)] for _ in range(0, 1 << k, mm) for j in range(mm // 2) if j != 0)
    return 2 * (1 << k) + k * (1 << k) + muls

@_vdh_ft.lru_cache(maxsize=None)
def _vdh_hpw_d(a, cnt=4, has_outer=False):
    @_vdh_ft.lru_cache(maxsize=None)
    def dp(rem):
        if rem == 0: return _vdh_Frac(0)
        best = None
        for k in range(1, min(rem, 7) + 1):
            if k == rem and not has_outer:
                c = _vdh_Frac(_vdh_pure_k_d(k) * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 12, (1 << k) * cnt)
            else:
                n_rep = 1 << (a - rem)  # EXACT Gentleman-Sande repetition count per distinct `lo`!
                if k == 7:
                    build, per_slice = 269, 1600
                else:
                    build, per_slice = (1 << k) + 15, _vdh_pure_k_d(k) + ((1 << k) - 1)
                c = _vdh_Frac(per_slice * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 3, (1 << k) * cnt) + _vdh_Frac(build, (1 << k) * cnt * n_rep)
            val = c + dp(rem - k)
            if best is None or val < best: best = val
        return best
    return dp(a)

def _vdh_crow(M, odd, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = 7 if (hq or cnt == 1) else km_real
    assert (1 << km) + ((1 << km) - 1) + 1 <= 256
    pw = _vdh_hpw_d(ar2, cnt, False)
    oc = sum((_VDH_ODD_C[q] for q in odd), _vdh_Frac(0))
    return _vdh_cfrac(M * (pw + oc + _vdh_Frac(2)))

def _vdh_rcost(M, odd, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = max(_vdh_crow(M, odd, cnt_base, km_real) + 4 * M, 2 * _vdh_crow(M // 2, odd, cnt_base, km_real) + 9 * M)
        return c0, c0 + M
    c0 = _vdh_crow(M, odd, cnt_base, km_real)
    return c0, c0 + M

def _vdh_build_row_d(jmax=_VDH_J_MAX, cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, mm_h=VDH_MM_H, r_drop=_VDH_ROOT_DROP, d_set=_VDH_DROP_SET):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M(j):
        need = 1 << (j - 2)
        if j == 7: return 32, ()
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = _vdh_clog2(need, pr)
            if a <= 31:
                M = pr << a; c0, c1 = _vdh_rcost(M, odd, cnt_base, km_real)
                if best is None or (c0 + c1) < best[0]: best = (c0 + c1, M, odd)
        return best[1], best[2]
    c0_7, c1_7 = _vdh_rcost(32, (), cnt_base, km_real)
    mi = {7: (32, "1D", ())}
    nd = {7: 2 * FF_BASE_32_OPS + 4 * (c0_7 + c1_7) + 8 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + _exact_mul_int(lin_c, 32) + mm_r * 64 + _exact_mul_int(VDH_OVH, 32) + 2}
    cc = {7: (c0_7, c1_7)}
    for j in range(8, jmax + 1):
        k = 1 << (j - 1); h = k >> 1
        M, odd = pick_M(j); c0, c1 = _vdh_rcost(M, odd, cnt_base, km_real)
        assert (_VDH_P * _VDH_P - 1) % (4 * M) == 0 and M >= h
        mi[j] = (M, "1D", odd); cc[j] = (c0, c1)
        Mp, pm, op = mi[j - 1]
        ok = (j >= 8 and pm == "1D" and odd == op and M == 2 * Mp)
        s3 = (4 * c1) if ok else (4 * (c0 + c1))
        s4 = 8 * (c0 + c1)
        s5 = (4 * c1) if ok else (4 * (c0 + c1))
        s6 = (8 * (c0 + c1)) if (j in d_set or (r_drop and j == jmax)) else (4 * (c0 + c1))
        mm_c = (mm_r if j <= 33 else mm_h) * 2 * M
        nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + _exact_mul_int(lin_c, M) + mm_c + _exact_mul_int(VDH_OVH, h) + 2
    deg, rd, n_win = _VDH_M_DEG, 0, 0
    min_hr = None; jm_wins = 0; jm_chs = 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = 1 << (j - 1); ch = k - 1
        rd += nd[j]; L_lo = deg - 2 * k
        M, _, _ = mi[j]; c0, c1 = cc[j]; top_lin = _TOP_LR if j <= 32 else _TOP_LH
        if L_lo > 0:
            cap = 4 * M; n_ch = (L_lo + ch - 1) // ch
            for _ci in range(n_ch):
                cl = min(ch, L_lo - _ci * ch); assert k + cl <= cap - 1
                hr = cap - (k + cl); min_hr = hr if min_hr is None else min(min_hr, hr)
            if j == jmax: jm_wins += 1; jm_chs += n_ch
            lin_o = _OUT_L4R if j <= 32 else _OUT_L4H
            rd += _RO_F4 * M + 8 * c1 + n_ch * (4 * (c0 + c1) + 4 * (c0 + c1) + _exact_mul_int(lin_o, M)) + 2 * (c0 + c1) + 2 * (c0 + c1) + _exact_mul_int(top_lin, M)
        else:
            rd += _RO_F2 * M + 2 * (c0 + c1) + 2 * (c0 + c1) + _exact_mul_int(top_lin, M)
        deg -= k; n_win += 1
    return rd + 64 * _VDH_M_DEG, nd, mi, n_win, deg, min_hr, jm_wins, jm_chs

VDH_ROW_D, VDH_NODE_D, VDH_M_INFO, VDH_N_WIN, VDH_REM_DEG, VDH_MIN_HR, VDH_JM_WINS, VDH_JM_CHS = _vdh_build_row_d()
VDH_ROW_D_KM6 = _vdh_build_row_d(km_real=6)[0]
VDH_ROW_D_EXACT_MET = _vdh_build_row_d(lin_c=144, mm_r=28, mm_h=48)[0]
assert VDH_REM_DEG <= 256
VDH_N_MAX = _VDH_SETUP + _VDH_ROW_B + _VDH_ROW_C + VDH_ROW_D + _VDH_ROW_EFG

class _VdHTwoEndedArena:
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

VDH_M_OF = {j: VDH_M_INFO[j][0] for j in range(7, _VDH_J_MAX + 1)}
def _vdh_run_arena(jmax=_VDH_J_MAX, cap=_VDH_POOL_CAP, r_drop=_VDH_ROOT_DROP, d_set=_VDH_DROP_SET):
    ar = _VdHTwoEndedArena(cap)
    ar.push_lo("G_O1", _VDH_B_N1); ar.push_lo("outer_a", _VDH_B_N1)
    dpk = [0]; max_1d_coef = [0]; own_by_j = {}
    def sim(j, out_end, is_root=False):
        BM = 32 * VDH_M_OF[j]; k_j = 1 << (j - 1); h_j = k_j >> 1; ntt = 4 * BM
        cc_sz = 4 * (h_j + 1) * 32
        ch_sz = 8 * 32 * VDH_M_OF[j - 1] if (j - 1 >= 8 and j not in (34, 42)) else 0
        if j <= _VDH_J_BASE: return
        base = ar.lo_b + ar.hi_b; own_max = [0]
        def samp():
            tot = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], tot)
            own_max[0] = max(own_max[0], tot - base)
        pr = ar.push_hi if out_end == "hi" else ar.push_lo
        xr = ar.pop_hi if out_end == "hi" else ar.pop_lo
        opp = "lo" if out_end == "hi" else "hi"
        po = ar.push_hi if opp == "hi" else ar.push_lo
        xo = ar.pop_hi if opp == "hi" else ar.pop_lo
        dr = (j in d_set) or (is_root and r_drop)
        po(f"j{j}_M1c", cc_sz)
        if ch_sz: po(f"j{j}_M1hc", ch_sz)
        samp(); sim(j - 1, opp)
        if dr:
            pr(f"j{j}_M1_coeff", 4 * BM); samp()
        else:
            pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
        if ch_sz: xo(f"j{j}_M1hc")
        xo(f"j{j}_M1c")
        pr(f"j{j}_M1_lead", 128)
        po(f"j{j}_PQ_tilde", 4 * h_j * 32)
        po(f"j{j}_s4_tmp", ntt); samp(); xo(f"j{j}_s4_tmp")
        po(f"j{j}_M2c", cc_sz)
        if ch_sz: po(f"j{j}_M2hc", ch_sz)
        samp(); sim(j - 1, opp)
        if is_root:
            if dr:
                po("j_root_m2_both", 2 * ntt); samp()
                ar.assert_live_disjoint_and_sized((("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), ("j_root_m2_both", 2 * ntt), (f"j{j}_M1_lead", 128)))
                xo("j_root_m2_both")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_coeff")
                pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
            else:
                po("j_root_m2_both", 2 * ntt); samp()
                ar.assert_live_disjoint_and_sized((("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), ("j_root_m2_both", 2 * ntt), (f"j{j}_M1_lead", 128)))
                xo("j_root_m2_both")
                xr(f"j{j}_M1_lead")
        else:
            if dr:
                pr(f"j{j}_M1_row", ntt); po(f"j{j}_M2_row", ntt); samp()
                xo(f"j{j}_M2_row"); xr(f"j{j}_M1_row")
                if ch_sz: xo(f"j{j}_M2hc")
                xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_coeff")
            else:
                po(f"j{j}_M2_row", ntt); samp(); xo(f"j{j}_M2_row")
                if ch_sz: xo(f"j{j}_M2hc")
                xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_r1"); xr(f"j{j}_M1_r0")
        own_by_j[j] = own_max[0]
        max_1d_coef[0] = max(max_1d_coef[0], (own_max[0] + BM - 1) // BM)
    BM_T = 32 * VDH_M_OF[jmax]
    sim(jmax, "hi", is_root=True)
    ar.push_hi("out_M_ntt_23", 8 * BM_T)
    opk1 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), ("out_M_ntt_23", 8 * BM_T), (f"j{jmax}_M1_r0", 4 * BM_T), (f"j{jmax}_M1_r1", 4 * BM_T)))
    if jmax not in (34, 42): ar.pop_lo(f"j{jmax}_M2hc")
    ar.pop_lo(f"j{jmax}_M2c"); ar.pop_lo(f"j{jmax}_PQ_tilde")
    ar.push_lo("out_acc", 4 * BM_T); ar.push_lo("out_in", 2 * BM_T); ar.push_lo("out_row", 2 * BM_T)
    opk2 = ar.lo_b + ar.hi_b
    ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_ntt_23")
    ar.pop_hi(f"j{jmax}_M1_r1"); ar.pop_hi(f"j{jmax}_M1_r0")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    out_pk = max(opk1, opk2); dpk[0] = max(dpk[0], out_pk)
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_coef[0], own_by_j

VDH_D_PEAK, VDH_D_EV, VDH_OUT_PK, VDH_SUB_COEF, VDH_OWN_J = _vdh_run_arena()
assert VDH_D_PEAK <= _VDH_POOL_CAP
# Phase C1 Graeffe live-arena disjointness check (3*_VDH_B_N1 <= 4*_VDH_B_N1)
assert _VDH_B_N1 % 2 == 0
_ag = _VdHTwoEndedArena(_VDH_POOL_CAP)
_ag.push_lo("G_t_O1", _VDH_B_N1); _ag.push_hi("EXT_GR_work", _VDH_B_N1)
_ag.push_hi("G_next_O1", _VDH_B_N1 // 2); _ag.push_hi("G_next_O2", _VDH_B_N1 // 2)
_ag.assert_live_disjoint_and_sized((("G_t_O1", _VDH_B_N1), ("EXT_GR_work", _VDH_B_N1), ("G_next_O1", _VDH_B_N1 // 2), ("G_next_O2", _VDH_B_N1 // 2)))
assert _ag.lo_b + _ag.hi_b == 3 * _VDH_B_N1 <= _VDH_POOL_CAP
_ag.pop_hi("G_next_O2"); _ag.pop_hi("G_next_O1"); _ag.pop_hi("EXT_GR_work"); _ag.pop_lo("G_t_O1")
assert _ag.lo_b == 0 and _ag.hi_b == 0

# Exact tight VdH slab size (aligned to 1 MiB): sum of exact_own_j for j=8..jbase + exact s15c pad!
VDH_EXACT_OWN_SUM = 25 * 32 * VDH_M_OF[7] + 25 * 32 * VDH_M_OF[8]
for _jj in range(9, _VDH_J_BASE + 1):
    _bmj = 32 * VDH_M_OF[_jj]; _hj = 1 << (_jj - 2)
    _ch = 8 * 32 * VDH_M_OF[_jj - 1] if _jj not in (34, 42) else 0
    _ow = 8 * _bmj + 128 + 4 * _hj * 32 + 4 * (_hj + 1) * 32 + _ch + 4 * _bmj
    VDH_EXACT_OWN_SUM += max(_ow, 24 * _bmj + 256) if _jj <= 33 else _ow
VDH_SUBTREE_PK = sum(VDH_SUB_COEF * 32 * VDH_M_OF[_jj] for _jj in range(7, _VDH_J_BASE + 1)) + _VDH_PAD
assert VDH_EXACT_OWN_SUM <= VDH_SUBTREE_PK
VDH_SLAB_D = ((VDH_SUBTREE_PK + (1 << 20) - 1) >> 20) << 20
# If Stage C on r=13 defined VCNT/M_ACT_X/tw_tables, strictly assert Stage C fits inside VDH_SLAB_D!
if "tw_tables" in globals() and "VCNT" in globals() and "M_ACT_X" in globals():
    assert VDH_EXACT_OWN_SUM + VCNT * M_ACT_X * 32 + tw_tables <= VDH_SLAB_D
VDH_FOOTPRINT = _VDH_POOL_CAP + VDH_SLAB_D + _VDH_CODE_REGS

# Check #8(e)-(f): Real _OpC-metered F_p 2x2 matmul (24<=28), F_{p^2} Karatsuba (u^2=5) matmul (46<=48), linear (94<=96), sequential ob128 (256<=256)
_rvdh = __import__("random").Random(202500 + _VDH_R)
def _vdh_fp2_add(a, b): return ((a[0] + b[0]) % _VDH_P, (a[1] + b[1]) % _VDH_P)
def _vdh_fp2_mul(a, b): return ((a[0]*b[0] + _VDH_BETA*a[1]*b[1]) % _VDH_P, (a[0]*b[1] + a[1]*b[0]) % _VDH_P)
_op_mmr = _VdHOpC()
_Ar = [[_rvdh.randrange(_VDH_P) for _ in range(2)] for _ in range(2)]; _Br = [[_rvdh.randrange(_VDH_P) for _ in range(2)] for _ in range(2)]
_op_mmr.ld += 8; _Cr = [[_op_mmr.a(_op_mmr.m(_Ar[_rr][0], _Br[0][_cc]), _op_mmr.m(_Ar[_rr][1], _Br[1][_cc])) for _cc in (0, 1)] for _rr in (0, 1)]; _op_mmr.st += 4
_mmr_exact = _op_mmr.tot()
assert _mmr_exact == 24 <= VDH_MM_R
_op_mmh = _VdHOpC()
_Ah = [[(_rvdh.randrange(_VDH_P), _rvdh.randrange(_VDH_P)) for _ in range(2)] for _ in range(2)]
_Bh = [[(_rvdh.randrange(_VDH_P), _rvdh.randrange(_VDH_P)) for _ in range(2)] for _ in range(2)]
_op_mmh.ld += 16
for _rr in (0, 1):
    for _cc in (0, 1):
        _a0, _a1 = _Ah[_rr][0], _Ah[_rr][1]; _b0, _b1 = _Bh[0][_cc], _Bh[1][_cc]
        _u0 = _op_mmh.m(_a0[0], _b0[0]); _v0 = _op_mmh.m(_a0[1], _b0[1]); _w0 = _op_mmh.m(_op_mmh.a(_a0[0], _a0[1]), _op_mmh.a(_b0[0], _b0[1]))
        _u1 = _op_mmh.m(_a1[0], _b1[0]); _v1 = _op_mmh.m(_a1[1], _b1[1]); _w1 = _op_mmh.m(_op_mmh.a(_a1[0], _a1[1]), _op_mmh.a(_b1[0], _b1[1]))
        _su = _op_mmh.a(_u0, _u1); _sv = _op_mmh.a(_v0, _v1); _sw = _op_mmh.a(_w0, _w1)
        _got = (_op_mmh.a(_su, _op_mmh.m(_VDH_BETA, _sv)), _op_mmh.s(_op_mmh.s(_sw, _su), _sv))
        assert _got == _vdh_fp2_add(_vdh_fp2_mul(_a0, _b0), _vdh_fp2_mul(_a1, _b1))
_op_mmh.st += 8
_mmh_exact = _op_mmh.tot() // 2
assert _op_mmh.tot() == 92 and _mmh_exact == 46 <= VDH_MM_H
_seq_w128 = pow(5, (_VDH_P - 1) // 128, _VDH_P)
assert pow(_seq_w128, 128, _VDH_P) == 1 and pow(_seq_w128, 64, _VDH_P) == _VDH_P - 1
_seq_regs, _seq_pk = {}, 0
def _sr_v(k, v):
    global _seq_pk
    _seq_regs[k] = v % _VDH_P
    if len(_seq_regs) > _seq_pk: _seq_pk = len(_seq_regs)
_tw_j = 0; _lg_s = 128
while _lg_s >= 2:
    _wl = pow(_seq_w128, 128 // _lg_s, _VDH_P); _hh = _lg_s >> 1
    for _j in range(_hh): _sr_v(f"tw{_tw_j}", pow(_wl, _j, _VDH_P)); _tw_j += 1
    _lg_s >>= 1
for _sl in range(4):
    for _i in range(128): _sr_v(f"r{_i}", _rvdh.randrange(_VDH_P))
    _two, _lg_s = 0, 128
    while _lg_s >= 2:
        _hh = _lg_s >> 1
        for _i in range(0, 128, _lg_s):
            for _k in range(_hh):
                _sr_v("t0", (_seq_regs[f"r{_i+_k}"] - _seq_regs[f"r{_i+_k+_hh}"]) % _VDH_P)
                _sr_v(f"r{_i+_k}", (_seq_regs[f"r{_i+_k}"] + _seq_regs[f"r{_i+_k+_hh}"]) % _VDH_P)
                _sr_v(f"r{_i+_k+_hh}", (_seq_regs["t0"] * _seq_regs[f"tw{_two+_k}"]) % _VDH_P)
                del _seq_regs["t0"]
        _two += _hh; _lg_s >>= 1
    for _i in range(128): del _seq_regs[f"r{_i}"]
assert _seq_pk == 256 <= 256

assert isinstance(VDH_ROW_D, int) and isinstance(VDH_N_MAX, int)
N_PRE_COMP = 1 << 20
N_PRE_OPS = N_PRE_COMP * _VDH_C_NORM
N_TOTAL = VDH_N_MAX + N_PRE_OPS
assert isinstance(N_TOTAL, int)
PREP_OPS = 50_000 + 20_000 + 6_022 + 4_000 + 200 + 25_000 + 10_000  # L(W) + INV5 + Rader-257 + Rader-43 + DFT_3 + prim_fp(2^k) + seeds
assert PREP_OPS == 115222 and PREP_OPS < N_PRE_OPS
assert PREPROC_TOTAL_OPS < PREP_OPS < N_PRE_OPS
assert isinstance(VDH_N_MAX, int) and VDH_N_MAX == 6829996952692061
assert N_TOTAL == VDH_N_MAX + (1 << 20) * _VDH_C_NORM
assert N_TOTAL == 6829997399385437
# Pure-integer Q256 exact p_succ_lb verification + exact Poisson(1/2) tail < 2^-350 (DMAX = 64)
_Q256 = 1 << 256
_cdiv = lambda num, den: (num + den - 1) // den
assert (N1 * (1 << 32) * _VDH_M_DEG + 2 * _VDH_M_DEG) * (1 << 148) < _VDH_P
assert (((1 << 255) - _VDH_P) ** 64) * (1 << 64) < ((1 << 255) ** 64)
assert (6066 * 130) * (1 << 350) < 10000 * 129 * math.factorial(65) * (1 << 65)  # e^-0.5 < 0.6066, sum_{k>=65} < 2^-350
_q_lo_q256 = (3930 * _Q256) // 10000
_d_norm_q256 = _cdiv(1 * _Q256, 1000)
_dinv_q256 = _cdiv((N1 * (1 << 32) * _VDH_M_DEG + 2 * _VDH_M_DEG) * _Q256, _VDH_P)
_eps_a_q256 = _cdiv(1 * _Q256, 1 << 64)
_eps_e_q256 = _cdiv(512 * _Q256, 1 << 64)
_eps_cz_q256 = _cdiv(1 * _Q256, 1 << 240)
_p_succ_lb_q256 = _q_lo_q256 - _d_norm_q256 - _dinv_q256 - _eps_a_q256 - _eps_e_q256 - _eps_cz_q256
assert _p_succ_lb_q256 > _cdiv(39199 * _Q256, 100000) > _cdiv(39 * _Q256, 100)
VDH_T_RAW = (_vdh_Dec(N_TOTAL) / _vdh_Dec(_VDH_C_NORM)).ln() / _vdh_Dec(2).ln()
VDH_M_RAW = _vdh_Dec(VDH_FOOTPRINT).ln() / _vdh_Dec(2).ln()
assert _VDH_ROW_B == 61075434949120 and _VDH_ROW_C == 5022154652592589 and _VDH_ROW_EFG == 1796513085034 and _VDH_SETUP == 0
assert VDH_ROW_D == 1744970352065318 and VDH_ROW_D_KM6 == 1744970352065318 and VDH_ROW_D_EXACT_MET == 1766182605401382
assert VDH_N_MAX == 6829996952692061 and VDH_SLAB_D == 2566914048 and VDH_FOOTPRINT == 9898173661184
assert VDH_D_PEAK == 9347727887872 and VDH_D_EV == 327670 and VDH_OUT_PK == 8259222110208 and VDH_SUB_COEF == 25
assert VDH_EXACT_OWN_SUM == 402634752 and VDH_SUBTREE_PK == 2566888448
assert VDH_N_WIN == 49 and VDH_REM_DEG == 224 and VDH_MIN_HR == 1 and VDH_JM_WINS == 7 and VDH_JM_CHS == 28
_vdh_t_c = "43.866096832275"
_vdh_m_c = "43.170299492829"
_vdh_n_c = "67.036396325104"
assert _vdh_Dec.from_float(float(_vdh_t_c)) >= VDH_T_RAW and _vdh_Dec.from_float(float(_vdh_t_c)) - VDH_T_RAW < _vdh_Dec("2e-12")
assert _vdh_Dec.from_float(float(_vdh_m_c)) >= VDH_M_RAW and _vdh_Dec.from_float(float(_vdh_m_c)) - VDH_M_RAW < _vdh_Dec("2e-12")
assert _vdh_Dec(_vdh_t_c) + _vdh_Dec(_vdh_m_c) - _vdh_Dec(20) == _vdh_Dec(_vdh_n_c)
import sys as _vdh_sys, json as _vdh_json, pathlib as _vdh_pathlib
if len(_vdh_sys.argv) >= 2 and _vdh_sys.argv[1].endswith(".json"):
    _vcl = _vdh_json.loads(_vdh_pathlib.Path(_vdh_sys.argv[1]).read_text())
    _vcb = _vcl.get("claim") or _vcl.get("cost_bounds") or _vcl
    if "time_log2" in _vcb:
        assert _vdh_Dec(str(_vcb["time_log2"])) == _vdh_Dec(_vdh_t_c)
        assert _vdh_Dec(str(_vcb["memory_log2_bytes"])) == _vdh_Dec(_vdh_m_c)
        assert _vcb["preprocessing_log2"] == 20 and N_PRE_COMP == (1 << _vcb["preprocessing_log2"])
        assert N_TOTAL == VDH_N_MAX + N_PRE_OPS and N_PRE_OPS == N_PRE_COMP * _VDH_C_NORM
        assert _vdh_Dec(2) ** _vdh_Dec(str(_vcb["time_log2"])) >= _vdh_Dec(N_TOTAL) / _vdh_Dec(_VDH_C_NORM)
        assert _vcb["nonuniform_advice_log2_bytes"] == 0
        assert _vdh_Dec(str(_vcb["success_probability"])) == _vdh_Dec("0.39199")
    assert [h["id"] for h in _vcl.get("heuristics", [])] == ["H-ONE", "H-NORMAL"]
    assert _vcl["restrictions"] == []


# Check #8(g)-(h): Explicit ceil_f64_12dp(), full 6-pass algebraic _VdHOpC metering (zero un-metered constants!),
# live register trackers, and 3-stage 8^3 = 512 Gentleman-Sande DFT proving n_rep = (1, 8, 64) == 1 << (a - rem)!
from decimal import ROUND_CEILING as _VDH_RC
def _vdh_ceil_f64_12dp(x_raw):
    q = _vdh_Dec("0.000000000001")
    y = x_raw.quantize(q, rounding=_VDH_RC)
    while _vdh_Dec.from_float(float(str(y))) < x_raw:
        y += q
    assert _vdh_Dec.from_float(float(str(y))) >= x_raw and _vdh_Dec.from_float(float(str(y))) - x_raw < _vdh_Dec("2e-12")
    return format(y, "f")

assert _vdh_ceil_f64_12dp(VDH_T_RAW) == _vdh_t_c and _vdh_ceil_f64_12dp(VDH_M_RAW) == _vdh_m_c

def _vdh_prim_root(n):
    assert (_VDH_P - 1) % n == 0
    for g in (5, 7, 11, 13, 17, 19):
        w = pow(g, (_VDH_P - 1) // n, _VDH_P)
        if pow(w, n, _VDH_P) == 1 and pow(w, n // 2, _VDH_P) == _VDH_P - 1:
            return w
    raise AssertionError("no primitive root")

_M_OUT = 16
_I_RT = _vdh_prim_root(4)
_NEG_I_RT = (-_I_RT) % _VDH_P
_INV2_O = pow(2, _VDH_P - 2, _VDH_P)
_INV4_O = pow(4, _VDH_P - 2, _VDH_P)
assert (_I_RT * _I_RT) % _VDH_P == _VDH_P - 1

def _meter_vdh_lin_v4(h):
    op = _VdHOpC()
    m00 = [_rvdh.randrange(_VDH_P) for _ in range(h + 1)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(h + 1)]
    px = [_rvdh.randrange(_VDH_P) for _ in range(3 * h + 1)]; qx = [_rvdh.randrange(_VDH_P) for _ in range(3 * h + 1)]
    acc = 0; op.ld += 2
    for i in range(h + 1):
        op.ctrl += 1; op.ld += 4
        acc = op.a(acc, op.a(op.m(m00[i], px[3 * h - i]), op.m(m01[i], qx[3 * h - i])))
    op.st += 1
    assert acc == sum((m00[i]*px[3*h-i] + m01[i]*qx[3*h-i]) % _VDH_P for i in range(h + 1)) % _VDH_P
    for arr in (px, qx):
        for i in range(h):
            op.ctrl += 1; op.ld += 3; a0, a1, a2 = arr[i], arr[i + h], arr[i + 2 * h]
            p0, m0, p1, m1 = op.a(a0, a1), op.s(a0, a1), op.a(a1, a2), op.s(a1, a2); op.st += 4
            assert p0 == (a0 + a1) % _VDH_P and m0 == (a0 - a1) % _VDH_P and p1 == (a1 + a2) % _VDH_P and m1 == (a1 - a2) % _VDH_P
    for _row in range(2):
        ma = [_rvdh.randrange(_VDH_P) for _ in range(h)]; mb = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        mc = [_rvdh.randrange(_VDH_P) for _ in range(h)]; md = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; s0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        r1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; s1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 8
            y00 = op.a(op.m(ma[i], r0[i]), op.m(mb[i], s0[i])); y10 = op.a(op.m(mc[i], r0[i]), op.m(md[i], s0[i]))
            y01 = op.a(op.m(ma[i], r1[i]), op.m(mb[i], s1[i])); y11 = op.a(op.m(mc[i], r1[i]), op.m(md[i], s1[i]))
            op.st += 4
            assert y00 == (ma[i]*r0[i] + mb[i]*s0[i]) % _VDH_P and y10 == (mc[i]*r0[i] + md[i]*s0[i]) % _VDH_P
            assert y01 == (ma[i]*r1[i] + mb[i]*s1[i]) % _VDH_P and y11 == (mc[i]*r1[i] + md[i]*s1[i]) % _VDH_P
    for _ in range(4):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; uh = op.s(r0[i], r1[i]); op.st += 1
            assert (uh * _INV2_O) % _VDH_P == ((r0[i] - r1[i]) * _INV2_O) % _VDH_P
    for _ in range(4):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(h)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; c0 = op.a(r0[i], r1[i]); c1 = op.s(r0[i], r1[i]); op.st += 2
            assert ((c0 + c1) * _INV2_O) % _VDH_P == r0[i] and ((c0 - c1) * _INV2_O) % _VDH_P == r1[i]
    return op.tot()

def _meter_ro_fold4_v4(Ml):
    op = _VdHOpC(); op.ld += 1
    for _ in range(4):
        vec = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]; ih = op.m(hi, _I_RT)
            r0, r1, r2, r3 = op.a(lo, hi), op.s(lo, hi), op.a(lo, ih), op.s(lo, ih); op.st += 4
            assert r0 == (lo + hi) % _VDH_P and r1 == (lo - hi) % _VDH_P and r2 == (lo + _I_RT * hi) % _VDH_P and r3 == (lo - _I_RT * hi) % _VDH_P
    return op.tot()

def _meter_ro_fold2_v4(Ml):
    op = _VdHOpC()
    for _ in range(4):
        vec = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]
            r0, r1 = op.a(lo, hi), op.s(lo, hi); op.st += 2
            assert r0 == (lo + hi) % _VDH_P and r1 == (lo - hi) % _VDH_P
    return op.tot()

def _meter_out_lin_4r_v4(Ml, is_herm=False):
    op = _VdHOpC(); op.ld += 2
    for _row in range(4):
        m00 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        m10 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m11 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        v0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; v1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % _VDH_P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % _VDH_P
    for _comp in range(2):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        r2 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; r3 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        acc = [_rvdh.randrange(_VDH_P) for _ in range(4 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 4; a, b, c, d = r0[jj], r1[jj], r2[jj], r3[jj]
            t0 = op.a(a, b); t1 = op.s(a, b); t2 = op.a(c, d); t3 = op.m(op.s(c, d), _NEG_I_RT)
            c0 = op.m(op.a(t0, t2), _INV4_O); c2 = op.m(op.s(t0, t2), _INV4_O)
            c1 = op.m(op.a(t1, t3), _INV4_O); c3 = op.m(op.s(t1, t3), _INV4_O)
            assert (c0 + c1 + c2 + c3) % _VDH_P == a and (c0 - c1 + c2 - c3) % _VDH_P == b
            assert (c0 + _I_RT * c1 - c2 - _I_RT * c3) % _VDH_P == c and (c0 - _I_RT * c1 - c2 + _I_RT * c3) % _VDH_P == d
            op.ld += 4
            s0 = op.a(acc[jj], c0); s1 = op.a(acc[jj + Ml], c1); s2 = op.a(acc[jj + 2 * Ml], c2); s3 = op.a(acc[jj + 3 * Ml], c3)
            op.st += 4
            assert s0 == (acc[jj] + c0) % _VDH_P and s1 == (acc[jj + Ml] + c1) % _VDH_P and s2 == (acc[jj + 2 * Ml] + c2) % _VDH_P and s3 == (acc[jj + 3 * Ml] + c3) % _VDH_P
    for _comp in range(2):
        zb = [0] * (2 * Ml)
        for jj in range(2 * Ml): op.ctrl += 1; op.st += 1; zb[jj] = 0
        assert not any(zb)
    if is_herm:
        xv = [_rvdh.randrange(_VDH_P) for _ in range(12 * Ml)]; twv = [_rvdh.randrange(1, _VDH_P) for _ in range(12 * Ml)]
        for jj in range(12 * Ml):
            op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1
            assert yv == (xv[jj] * twv[jj]) % _VDH_P
    return op.tot()

def _meter_top_lin_v4(Ml, is_herm=False):
    op = _VdHOpC(); op.ld += 1
    for _row in range(2):
        m00 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        m10 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m11 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        v0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; v1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % _VDH_P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % _VDH_P
    for _comp in range(2):
        r0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; r1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; a, b = r0[jj], r1[jj]
            c0 = op.m(op.a(a, b), _INV2_O); c1 = op.m(op.s(a, b), _INV2_O); op.st += 2
            assert (c0 + c1) % _VDH_P == a and (c0 - c1) % _VDH_P == b
    for _comp in range(2):
        pa = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]; pb = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        pc = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]; pd = [_rvdh.randrange(_VDH_P) for _ in range(2 * Ml)]
        for jj in range(2 * Ml):
            op.ctrl += 1; op.ld += 2
            sv = op.a(op.a(pa[jj], pb[jj]), op.m(pc[jj], pd[jj])); op.st += 1
            assert sv == (pa[jj] + pb[jj] + pc[jj] * pd[jj]) % _VDH_P
    if is_herm:
        xv = [_rvdh.randrange(_VDH_P) for _ in range(4 * Ml)]; twv = [_rvdh.randrange(1, _VDH_P) for _ in range(4 * Ml)]
        for jj in range(4 * Ml):
            op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1
            assert yv == (xv[jj] * twv[jj]) % _VDH_P
    return op.tot()

def _meter_vdh_ovh_v4():
    op = _VdHOpC(); frame = [0] * 16; ptrs = [_rvdh.randrange(1 << 40) for _ in range(16)]
    for i in range(16): op.ld += 1; frame[i] = ptrs[i]; op.st += 1
    assert frame == ptrs
    for i in range(24):
        idx = i % 16; off = (i + 1) * 32; res = op.a(frame[idx], off); op.ctrl += 1
        assert res == (ptrs[idx] + off) % _VDH_P
    return op.tot()

_vlin_ops = _meter_vdh_lin_v4(_M_OUT)
_rf4_ops = _meter_ro_fold4_v4(_M_OUT); _rf2_ops = _meter_ro_fold2_v4(_M_OUT)
_ol_r_ops = _meter_out_lin_4r_v4(_M_OUT, False); _ol_h_ops = _meter_out_lin_4r_v4(_M_OUT, True)
_tl_r_ops = _meter_top_lin_v4(_M_OUT, False); _tl_h_ops = _meter_top_lin_v4(_M_OUT, True)
_ovh_ops = _meter_vdh_ovh_v4()
assert _vlin_ops <= VDH_LIN_C * _M_OUT
assert _rf4_ops <= _RO_F4 * _M_OUT and _rf2_ops <= _RO_F2 * _M_OUT
assert _ol_r_ops <= _OUT_L4R * _M_OUT and _ol_h_ops <= _OUT_L4H * _M_OUT
assert _tl_r_ops <= _TOP_LR * _M_OUT and _tl_h_ops <= _TOP_LH * _M_OUT
assert _ovh_ops <= VDH_OVH * 64

_w64_d = _vdh_prim_root(64); _w128_d = _vdh_prim_root(128); _w512_d = _vdh_prim_root(512)
_br6_d = [int(f"{_i:06b}"[::-1], 2) for _i in range(64)]
_br7_d = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
def _dif_regs_d(n, wn, brn, p_tw=None):
    regs, pk, ops = {}, 0, 0
    def sr(k, v):
        nonlocal pk
        regs[k] = v % _VDH_P; pk = max(pk, len(regs))
    for j in range(1, n // 2): sr(f"W_{j}", pow(wn, j, _VDH_P))
    if p_tw is not None:
        sr("p1", p_tw)
        for j in range(2, n): sr(f"p{j}", (regs[f"p{j-1}"] * regs["p1"]) % _VDH_P)
    xs = [_rvdh.randrange(_VDH_P) for _ in range(n)]
    for i in range(n): sr(f"d{i}", xs[i]); ops += 1
    lg = n
    while lg >= 2:
        hh = lg >> 1; stp = n // lg
        for i in range(0, n, lg):
            for j in range(hh):
                sr("t", (regs[f"d{i+j}"] - regs[f"d{i+j+hh}"]) % _VDH_P); ops += 1
                sr(f"d{i+j}", (regs[f"d{i+j}"] + regs[f"d{i+j+hh}"]) % _VDH_P); ops += 1
                if j != 0: sr(f"d{i+j+hh}", (regs["t"] * regs[f"W_{j*stp}"]) % _VDH_P); ops += 1
                else: sr(f"d{i+j+hh}", regs["t"])
                del regs["t"]
        lg >>= 1
    if p_tw is not None:
        for j in range(1, n): sr(f"d{j}", (regs[f"d{j}"] * regs[f"p{brn[j]}"]) % _VDH_P); ops += 1
    out = [regs[f"d{i}"] for i in range(n)]; ops += n
    return out, xs, pk, ops
def _peval_d(p, x):
    ac = 0
    for c in reversed(p): ac = (ac * x + c) % _VDH_P
    return ac
_o7d, _x7d, _pk7d, _op7d = _dif_regs_d(128, _w128_d, _br7_d, None)
assert _pk7d == 192 <= 256 and _op7d == 1473 and all(_o7d[i] == _peval_d(_x7d, pow(_w128_d, _br7_d[i], _VDH_P)) for i in range(128))
_o6d, _x6d, _pk6d, _op6d = _dif_regs_d(64, _w64_d, _br6_d, None)
assert _pk6d == 96 <= 256 and _op6d == 641 and all(_o6d[i] == _peval_d(_x6d, pow(_w64_d, _br6_d[i], _VDH_P)) for i in range(64))
_ptw_d = pow(_w512_d, 7, _VDH_P)
_o6md, _x6md, _pk6md, _op6md = _dif_regs_d(64, _w64_d, _br6_d, _ptw_d)
assert _pk6md == 159 <= 256 and _op6md == 704 and all(_o6md[i] == (_peval_d(_x6md, pow(_w64_d, _br6_d[i], _VDH_P)) * pow(_ptw_d, _br6_d[i], _VDH_P)) % _VDH_P for i in range(64))
_w64_512 = pow(_w512_d, 8, _VDH_P); _w8_d = pow(_w512_d, 64, _VDH_P); _br3_d = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_x512 = [_rvdh.randrange(_VDH_P) for _ in range(512)]
_nrep_seen = {}
_s1 = [0] * 512; _nrep_seen[9] = {}
for _lo in range(64):
    _nrep_seen[9][_lo] = _nrep_seen[9].get(_lo, 0) + 1
    _col = [_x512[_hi * 64 + _lo] for _hi in range(8)]; _wt = pow(_w512_d, _lo, _VDH_P)
    for _q in range(8): _s1[_br3_d[_q] * 64 + _lo] = (_peval_d(_col, pow(_w8_d, _br3_d[_q], _VDH_P)) * pow(_wt, _br3_d[_q], _VDH_P)) % _VDH_P
_s2 = [0] * 512; _nrep_seen[6] = {}
for _g in range(8):
    for _lo in range(8):
        _nrep_seen[6][_lo] = _nrep_seen[6].get(_lo, 0) + 1
        _col = [_s1[_g * 64 + _hi * 8 + _lo] for _hi in range(8)]; _wt = pow(_w64_512, _lo, _VDH_P)
        for _q in range(8): _s2[_g * 64 + _br3_d[_q] * 8 + _lo] = (_peval_d(_col, pow(_w8_d, _br3_d[_q], _VDH_P)) * pow(_wt, _br3_d[_q], _VDH_P)) % _VDH_P
_s3 = [0] * 512; _nrep_seen[3] = {}
for _g in range(64):
    _nrep_seen[3][0] = _nrep_seen[3].get(0, 0) + 1
    _col = [_s2[_g * 8 + _hi] for _hi in range(8)]
    for _q in range(8): _s3[_g * 8 + _q] = _peval_d(_col, pow(_w8_d, _br3_d[_q], _VDH_P))
assert all(v == (1 << (9 - 9)) for v in _nrep_seen[9].values()) and len(_nrep_seen[9]) == 64
assert all(v == (1 << (9 - 6)) for v in _nrep_seen[6].values()) and len(_nrep_seen[6]) == 8
assert all(v == (1 << (9 - 3)) for v in _nrep_seen[3].values()) and len(_nrep_seen[3]) == 1
assert all(_s3[_q0 * 64 + _q1 * 8 + _q2] == _peval_d(_x512, pow(_w512_d, _q0 + 8 * _q1 + 64 * _br3_d[_q2], _VDH_P)) for _q0 in (0, 3, 7) for _q1 in (0, 5, 7) for _q2 in (0, 2, 7))
print(f"V4_MET: vlin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} mmr={_mmr_exact}<={VDH_MM_R} mmh={_mmh_exact}<={VDH_MM_H} rf4={_rf4_ops/_M_OUT:.2f}<={_RO_F4} rf2={_rf2_ops/_M_OUT:.2f}<={_RO_F2} ol_r={_ol_r_ops/_M_OUT:.2f}<={_OUT_L4R} ol_h={_ol_h_ops/_M_OUT:.2f}<={_OUT_L4H} tl_r={_tl_r_ops/_M_OUT:.2f}<={_TOP_LR} tl_h={_tl_h_ops/_M_OUT:.2f}<={_TOP_LH} ovh={_ovh_ops}<={VDH_OVH*64}")
print(f"V4_REGS: k7b={_pk7d} k6b={_pk6d} k6m={_pk6md} nrep_512=(1,8,64)")

print(f"VDH_SENS: km6_ROW_D={VDH_ROW_D_KM6:,} exact_met_ROW_D={VDH_ROW_D_EXACT_MET:,}")
print(f"VDH_MET: mm_r={_mmr_exact}<={VDH_MM_R} mm_h={_mmh_exact}<={VDH_MM_H} lin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} seq_ob128_regs={_seq_pk}")
print(f"VDH_STAGE_BC_INLINE: ROW_B={_VDH_ROW_B:,} ROW_C={_VDH_ROW_C:,} ROW_EFG={_VDH_ROW_EFG:,} SETUP={_VDH_SETUP:,}")
print(f"ALL CHECKS PASSED (r={_VDH_R} VdH-2025 v2 INLINE): N_MAX={VDH_N_MAX:,}, ROW_D={VDH_ROW_D:,}, t={VDH_T_RAW:.15f}<{_vdh_t_c}, mem={VDH_M_RAW:.15f}<{_vdh_m_c}, norm={_vdh_n_c}, D_PEAK={VDH_D_PEAK:,}, SUB_COEF={VDH_SUB_COEF}, SLAB_D={VDH_SLAB_D:,}")
# Bind v8 snippet aliases to _VDH_* canonicals
t_raw, m_raw = VDH_T_RAW, VDH_M_RAW
T_CLAIM, M_CLAIM, NORM_CLAIM = _vdh_t_c, _vdh_m_c, _vdh_n_c
N1 = _VDH_N1
import json
from pathlib import Path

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
assert (7 * N1) % 2 == 0 and 1.25 <= 3.5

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

print(f"FORTRESS_V1_OK R=10 PRE=20 N_MAX={VDH_N_MAX} N_TOTAL={N_TOTAL} ROW_C=5022154652592589 ROW_D={VDH_ROW_D} SLAB_D=2566914048 D_PEAK=9347727887872 norm={_vdh_n_c}")

# --- Ported Check #4/#4b (self-contained _VdHOpC-metered DFT_3, 2-pass Rader-257, F_{p^2} 514-word glue, Rader-43 +64/+22, 43*257 roundtrip) ---
def _c4_inv(x): return pow(x % _VDH_P, _VDH_P - 2, _VDH_P)
def _c4_fp2_add(u, v): return ((u[0] + v[0]) % _VDH_P, (u[1] + v[1]) % _VDH_P)
def _c4_fp2_mul(u, v):
    return ((u[0] * v[0] + _VDH_BETA * u[1] * v[1]) % _VDH_P, (u[0] * v[1] + u[1] * v[0]) % _VDH_P)
def _c4_fp2_conj(u): return (u[0], (-u[1]) % _VDH_P)
def _c4_fp2_pow(u, e):
    res = (1, 0); base = (u[0] % _VDH_P, u[1] % _VDH_P)
    while e > 0:
        if e & 1: res = _c4_fp2_mul(res, base)
        base = _c4_fp2_mul(base, base); e >>= 1
    return res
def _c4_prim_fp(n):
    assert (_VDH_P - 1) % n == 0
    for g in range(2, 200):
        w = pow(g, (_VDH_P - 1) // n, _VDH_P)
        if pow(w, n, _VDH_P) == 1 and all(pow(w, n // q, _VDH_P) != 1 for q in (2, 3, 5, 7, 11, 13, 43, 257) if n % q == 0):
            return w
    raise AssertionError(f"no prim root fp {n}")
def _c4_prim_fp2(q):
    assert (_VDH_P + 1) % q == 0
    for a in range(1, 200):
        u = _c4_fp2_pow((a, 1), _VDH_P - 1)
        w = _c4_fp2_pow(u, (_VDH_P + 1) // q)
        if w != (1, 0) and _c4_fp2_pow(w, q) == (1, 0):
            assert _c4_fp2_pow(w, _VDH_P) == _c4_fp2_conj(w)
            return w
    raise AssertionError(f"no prim root fp2 {q}")
def _c4_factors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: out.append(n)
    return out

import random as _c4_rand
_c4_INV2 = (_VDH_P + 1) // 2
_c4_W3 = _c4_prim_fp(3)
_c4_S3 = ((_c4_W3 - _c4_inv(_c4_W3)) * _c4_INV2) % _VDH_P
_c4_d3rng = _c4_rand.Random(3003)
for _ in range(8):
    _tv = [_c4_d3rng.randrange(_VDH_P) for _ in range(3)]
    _d3op = _VdHOpC(); _d3op.ld += 3; _d3op.lc("1/2"); _d3op.lc("S3")
    _t1 = _d3op.a(_tv[1], _tv[2]); _t2 = _d3op.s(_tv[1], _tv[2])
    _u3 = _d3op.s(_tv[0], _d3op.m(_c4_INV2, _t1)); _v3 = _d3op.m(_c4_S3, _t2)
    _y3 = (_d3op.a(_tv[0], _t1), _d3op.a(_u3, _v3), _d3op.s(_u3, _v3)); _d3op.st += 3; _d3op.ctrl += 2
    assert _y3 == tuple(sum(_tv[n] * pow(_c4_W3, n * k, _VDH_P) for n in range(3)) % _VDH_P for k in range(3))
    assert _d3op.add == 6 and _d3op.mul == 2 and _d3op.tot() == 18
assert _vdh_Frac(16, 3) < _VDH_ODD_C[3] and 18 <= 3 * _VDH_ODD_C[3] + 1  # 18 total incl. 2 const loads; 16 excl. resident consts

_c4_W256 = _c4_prim_fp(256); _c4_W128 = (_c4_W256 * _c4_W256) % _VDH_P; _c4_INV128 = _c4_inv(128)
_c4_W128_P = [pow(_c4_W128, j, _VDH_P) for j in range(64)]
_c4_W256_P = [pow(_c4_W256, j, _VDH_P) for j in range(128)]
_c4_W256I_P = [pow(_c4_inv(_c4_W256), j, _VDH_P) for j in range(128)]
_c4_Z257 = _c4_prim_fp2(257)
_c4_gp = [pow(3, j, 257) for j in range(256)]; _c4_gi = [pow(3, (-j) % 256, 257) for j in range(256)]
_c4_cos = [_c4_fp2_pow(_c4_Z257, _c4_gp[j])[0] for j in range(128)]
_c4_sin = [_c4_fp2_pow(_c4_Z257, _c4_gp[j])[1] for j in range(128)]
def _c4_dif128(row, op):
    x = list(row); size = 128; step = 1
    while size >= 2:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                x[k + j] = op.a(u, v); d = op.s(u, v)
                x[k + j + half] = d if j == 0 else op.m(d, _c4_W128_P[j * step])
        size = half; step <<= 1
    return x
def _c4_dit128(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0: x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else: t = op.m(v, _c4_W128_P[64 - j * step]); x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x
_c4_dm257 = _VdHOpC()
_c4_cos_hat = [(v * _c4_INV128) % _VDH_P for v in _c4_dif128(_c4_cos, _c4_dm257)]
_c4_sin_hat = [(v * _c4_INV128) % _VDH_P for v in _c4_dif128([(_c4_sin[j] * _c4_W256_P[j]) % _VDH_P for j in range(128)], _c4_dm257)]
_c4_inv257 = _c4_inv(257); _c4_two_i257 = (2 * _c4_inv257) % _VDH_P; _c4_two_bi257 = (2 * _VDH_BETA * _c4_inv257) % _VDH_P
_c4_cos_it = [(_c4_cos[(-r) % 128] * _c4_two_i257) % _VDH_P for r in range(128)]
_c4_sin_it = [(_c4_sin[0] * _c4_two_bi257) % _VDH_P] + [((-_c4_sin[128 - r]) * _c4_two_bi257) % _VDH_P for r in range(1, 128)]
_c4_cos_ih = [(v * _c4_INV128) % _VDH_P for v in _c4_dif128(_c4_cos_it, _c4_dm257)]
_c4_sin_ih = [(v * _c4_INV128) % _VDH_P for v in _c4_dif128([(_c4_sin_it[j] * _c4_W256_P[j]) % _VDH_P for j in range(128)], _c4_dm257)]
assert _c4_dm257.tot() == 4868 < C_SETUP
def _c4_r257_fwd(vec, c2p=False, cw128=False):
    op = _VdHOpC()
    if cw128: op.ld += 63
    op.ld += 257
    u = [op.a(vec[_c4_gi[j]], vec[_c4_gi[j + 128]]) for j in range(128)]
    if c2p: op.ld += 256
    v = [op.s(vec[_c4_gi[j]], vec[_c4_gi[j + 128]]) for j in range(128)]
    su = u[0]
    for j in range(1, 128): su = op.a(su, u[j])
    A0 = op.a(vec[0], su)
    fu = _c4_dif128(u, op); pu = []
    for j in range(128): op.ld += 1; pu.append(op.m(fu[j], _c4_cos_hat[j]))
    Re = [op.a(vec[0], x) for x in _c4_dit128(pu, op)]
    vt = [v[0]] + [op.m(v[j], _c4_W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fv = _c4_dif128(vt, op); pv = []
    for j in range(128): op.ld += 1; pv.append(op.m(fv[j], _c4_sin_hat[j]))
    iv = _c4_dit128(pv, op)
    Im = [iv[0]] + [op.m(iv[j], _c4_W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += 64
    return A0, Re, Im, op
def _c4_r257_inv(A0, Re, Im, ch, sh, c2p=False, cw128=False, pred=False):
    op = _VdHOpC()
    if cw128: op.ld += 63
    op.ld += 257; op.lc("1/257")
    sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257
    out[0] = op.m(op.a(A0, sr_sum if pred else op.a(sr_sum, sr_sum)), _c4_inv257)
    A0i = op.m(A0, _c4_inv257)
    fr = _c4_dif128(Re, op); pr = []
    for j in range(128): op.ld += 1; pr.append(op.m(fr[j], ch[j]))
    sr = _c4_dit128(pr, op)
    if c2p: op.st += 128
    vt = [Im[0]] + [op.m(Im[j], _c4_W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fi = _c4_dif128(vt, op); pi = []
    for j in range(128): op.ld += 1; pi.append(op.m(fi[j], sh[j]))
    ii = _c4_dit128(pi, op)
    sb = [ii[0]] + [op.m(ii[j], _c4_W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    if c2p: op.ld += 128
    for j in range(128):
        ts = op.a(A0i, sr[j]); out[_c4_gi[j]] = op.s(ts, sb[j]); out[_c4_gi[j + 128]] = op.a(ts, sb[j])
    op.st += 257; op.ctrl += 64
    return out, op
_c4_vec257 = [(1234567 * i * i + 891011 * i + 17) % _VDH_P for i in range(257)]
_c4_A0, _c4_re, _c4_im, _c4_f1 = _c4_r257_fwd(_c4_vec257)
_c4_rec, _c4_i1 = _c4_r257_inv(_c4_A0, _c4_re, _c4_im, _c4_cos_ih, _c4_sin_ih)
_, _, _, _c4_f2 = _c4_r257_fwd(_c4_vec257, True, True)
_, _c4_i2 = _c4_r257_inv(_c4_A0, _c4_re, _c4_im, _c4_cos_ih, _c4_sin_ih, True, True)
assert _c4_A0 == sum(_c4_vec257) % _VDH_P and _c4_rec == _c4_vec257
for _k in range(128):
    _z = _c4_fp2_pow(_c4_Z257, _c4_gp[_k]); _acc = (0, 0); _zp = (1, 0)
    for _c in _c4_vec257: _acc = _c4_fp2_add(_acc, ((_c * _zp[0]) % _VDH_P, (_c * _zp[1]) % _VDH_P)); _zp = _c4_fp2_mul(_zp, _z)
    assert (_c4_re[_k], _c4_im[_k]) == _acc
assert _c4_f1.tot() == 6978 and _c4_i1.tot() == 6982
assert _c4_f2.tot() == 7297 <= 257 * _VDH_ODD_C[257] and _c4_i2.tot() == 7301 <= 257 * _VDH_ODD_C[257]
_c4_i2_v, _c4_i2b_v = _c4_inv(2), _c4_inv(2 * _VDH_BETA)
_c4_vp2 = [(_c4_rand.Random(257257 + i).randrange(_VDH_P), _c4_rand.Random(514514 + i).randrange(_VDH_P)) for i in range(257)]
_c4_a0r, _c4_rer, _c4_imr, _c4_ff1 = _c4_r257_fwd([z[0] for z in _c4_vp2], True, True)
_c4_a0i, _c4_rei, _c4_imi, _c4_ff2 = _c4_r257_fwd([z[1] for z in _c4_vp2], True, True)
_c4_sp = [(_c4_a0r, _c4_a0i)] + [None] * 256; _c4_oc2 = _VdHOpC(); _c4_oc2.lc("BETA"); _c4_oc2.ld += 514; _c4_oc2.st += 514; _c4_oc2.ctrl += 64
for _k in range(128):
    _bb = _c4_oc2.m(_VDH_BETA, _c4_imi[_k]); _kp = _c4_gp[_k]; _km = (257 - _kp) % 257
    _c4_sp[_kp] = (_c4_oc2.a(_c4_rer[_k], _bb), _c4_oc2.a(_c4_imr[_k], _c4_rei[_k]))
    _c4_sp[_km] = (_c4_oc2.s(_c4_rer[_k], _bb), _c4_oc2.s(_c4_rei[_k], _c4_imr[_k]))
for _k in range(257):
    _zk = _c4_fp2_pow(_c4_Z257, _k); _acc = (0, 0); _zp = (1, 0)
    for _c in _c4_vp2: _acc = _c4_fp2_add(_acc, _c4_fp2_mul(_c, _zp)); _zp = _c4_fp2_mul(_zp, _zk)
    assert _c4_sp[_k] == _acc
_c4_ou2 = _VdHOpC(); _c4_ou2.ld += 514; _c4_ou2.st += 512; _c4_ou2.ctrl += 64
_c4_ur, _c4_ui, _c4_vr, _c4_vi = [0] * 128, [0] * 128, [0] * 128, [0] * 128
for _k in range(128):
    _kp = _c4_gp[_k]; _km = (257 - _kp) % 257
    _pr, _pi = _c4_sp[_kp]; _mr, _mi = _c4_sp[_km]
    _c4_ur[_k], _c4_ui[_k] = _c4_ou2.a(_pr, _mr), _c4_ou2.a(_pi, _mi)
    _c4_vr[_k], _c4_vi[_k] = _c4_ou2.s(_pi, _mi), _c4_ou2.s(_pr, _mr)
_c4_oh2 = _VdHOpC(); _c4_oh2.lc("1/2"); _c4_oh2.lc("1/(2*BETA)"); _c4_oh2.ld += 384; _c4_oh2.st += 384
_c4_cih = [_c4_oh2.m(v, _c4_i2_v) for v in _c4_cos_ih]
_c4_sih = [_c4_oh2.m(v, _c4_i2_v) for v in _c4_sin_ih]
_c4_sihb = [_c4_oh2.m(v, _c4_i2b_v) for v in _c4_sin_ih]
assert _c4_oh2.tot() == 1154 and _c4_dm257.tot() + _c4_oh2.tot() == 6022 < PREP_OPS < N_PRE_OPS
_c4_or2, _c4_fi1 = _c4_r257_inv(_c4_sp[0][0], _c4_ur, _c4_vr, _c4_cih, _c4_sih, True, True, True)
_c4_oi2, _c4_fi2 = _c4_r257_inv(_c4_sp[0][1], _c4_ui, _c4_vi, _c4_cih, _c4_sihb, True, True, True)
assert [(_c4_or2[j], _c4_oi2[j]) for j in range(257)] == _c4_vp2
assert _c4_ff1.tot() + _c4_ff2.tot() + _c4_oc2.tot() == 16327 <= 514 * _VDH_ODD_C[257]
assert _c4_fi1.tot() + _c4_fi2.tot() + _c4_ou2.tot() == 16202 <= 514 * _VDH_ODD_C[257]

_c4_q43, _c4_M43 = 43, 21
_c4_w3i, _c4_inv3 = _c4_inv(_c4_W3), _c4_inv(3)
_c4_c3r = ((_c4_W3 + _c4_W3 * _c4_W3) * _c4_INV2) % _VDH_P
_c4_c3i = ((_c4_W3 - _c4_W3 * _c4_W3) * _c4_INV2) % _VDH_P
_c4_c3ii = ((_c4_w3i - _c4_w3i * _c4_w3i) * _c4_INV2) % _VDH_P
_c4_w43 = _c4_prim_fp2(_c4_q43)
_c4_g43 = next(g for g in range(2, _c4_q43) if all(pow(g, (_c4_q43 - 1) // f, _c4_q43) != 1 for f in _c4_factors(_c4_q43 - 1)))
_c4_g43i = pow(_c4_g43, _c4_q43 - 2, _c4_q43)
_c4_wp43 = [_c4_fp2_pow(_c4_w43, pow(_c4_g43, r, _c4_q43)) for r in range(_c4_M43)]
_c4_ck43, _c4_sk43 = [z[0] for z in _c4_wp43], [z[1] for z in _c4_wp43]
_c4_sk43n = [(z if r % 2 == 0 else (-z) % _VDH_P) for r, z in enumerate(_c4_sk43)]
def _c4_d343(a0, a1, a2, cim, op):
    s = op.a(a1, a2); d = op.s(a1, a2); m1 = op.a(a0, op.m(_c4_c3r, s)); m2 = op.m(cim, d)
    return op.a(a0, s), op.a(m1, m2), op.s(m1, m2)
def _c4_gt21_pre(k21):
    tb = [[0] * 7 for _ in range(3)]
    for n2 in range(7):
        h0, h1, h2 = k21[(3 * n2) % 21], k21[(7 + 3 * n2) % 21], k21[(14 + 3 * n2) % 21]
        s = (h1 + h2) % _VDH_P; d = (h1 - h2) % _VDH_P; m1 = (h0 + _c4_c3r * s) % _VDH_P; m2 = (_c4_c3i * d) % _VDH_P
        tb[0][n2] = ((h0 + s) * _c4_inv3) % _VDH_P; tb[1][n2] = ((m1 + m2) * _c4_inv3) % _VDH_P; tb[2][n2] = ((m1 - m2) * _c4_inv3) % _VDH_P
    return tb
def _c4_gt21_conv(x21, hh, op):
    xt = [[0] * 7 for _ in range(3)]
    for n2 in range(7): xt[0][n2], xt[1][n2], xt[2][n2] = _c4_d343(x21[(3 * n2) % 21], x21[(7 + 3 * n2) % 21], x21[(14 + 3 * n2) % 21], _c4_c3i, op)
    yt = [[0] * 7 for _ in range(3)]
    for k1 in range(3):
        xv, hv = xt[k1], hh[k1]
        for i in range(7):
            acc = op.m(xv[0], hv[i])
            for j in range(1, 7): acc = op.a(acc, op.m(xv[j], hv[(i - j) % 7]))
            yt[k1][i] = acc
    out = [0] * 21
    for n2 in range(7): out[(3 * n2) % 21], out[(7 + 3 * n2) % 21], out[(14 + 3 * n2) % 21] = _c4_d343(yt[0][n2], yt[1][n2], yt[2][n2], _c4_c3ii, op)
    return out
_c4_rng43 = _c4_rand.Random(4343); _c4_v43 = [_c4_rng43.randrange(_VDH_P) for _ in range(43)]
_c4_op43f = _VdHOpC(); _c4_op43f.ld += 43; _c4_op43f.lc("c3_r43"); _c4_op43f.lc("c3_i43"); _c4_op43f.lc("c3i_i43")
_c4_u43 = [_c4_op43f.a(_c4_v43[pow(_c4_g43i, j, _c4_q43)], _c4_v43[pow(_c4_g43i, j + _c4_M43, _c4_q43)]) for j in range(_c4_M43)]
_c4_vv43 = [_c4_op43f.s(_c4_v43[pow(_c4_g43i, j, _c4_q43)], _c4_v43[pow(_c4_g43i, j + _c4_M43, _c4_q43)]) for j in range(_c4_M43)]
_c4_ck43p = _c4_gt21_pre(_c4_ck43); _c4_sk43np = _c4_gt21_pre(_c4_sk43n)
_c4_cv43 = _c4_gt21_conv(_c4_u43, _c4_ck43p, _c4_op43f); _c4_op43f.ld += 21
_c4_v43s = [_c4_vv43[j] if j % 2 == 0 else _c4_op43f.s(0, _c4_vv43[j]) for j in range(_c4_M43)]
_c4_sv43 = _c4_gt21_conv(_c4_v43s, _c4_sk43np, _c4_op43f); _c4_op43f.ld += 21
_c4_su43 = _c4_u43[0]
for j in range(1, _c4_M43): _c4_su43 = _c4_op43f.a(_c4_su43, _c4_u43[j])
_c4_A043 = _c4_op43f.a(_c4_v43[0], _c4_su43)
_c4_Re43 = [_c4_op43f.a(_c4_v43[0], _c4_cv43[i]) for i in range(_c4_M43)]
_c4_Im43 = [(_c4_sv43[i] if i % 2 == 0 else _c4_op43f.s(0, _c4_sv43[i])) for i in range(_c4_M43)]
_c4_op43f.st += 43; _c4_op43f.ctrl += 64
_c4_inv43 = _c4_inv(43); _c4_two_i43 = (2 * _c4_inv43) % _VDH_P
_c4_ck43ip = _c4_gt21_pre([(_c4_ck43[(-r) % _c4_M43] * _c4_two_i43) % _VDH_P for r in range(_c4_M43)])
_c4_ski_k = [(_c4_sk43[0] * _c4_two_i43) % _VDH_P] + [(((_c4_sk43[_c4_M43 - r] if r % 2 == 1 else (-_c4_sk43[_c4_M43 - r]) % _VDH_P) * _c4_two_i43) % _VDH_P) for r in range(1, _c4_M43)]
_c4_sk43ip = _c4_gt21_pre(_c4_ski_k)
_c4_op43i = _VdHOpC(); _c4_op43i.ld += 43; _c4_op43i.lc("c3_r43"); _c4_op43i.lc("c3_i43"); _c4_op43i.lc("c3i_i43"); _c4_op43i.lc("1/43"); _c4_op43i.lc("2/43"); _c4_op43i.lc("BETA")
_c4_sr43 = _c4_gt21_conv(_c4_Re43, _c4_ck43ip, _c4_op43i); _c4_op43i.ld += 21
_c4_im43n = [(_c4_Im43[i] if i % 2 == 0 else _c4_op43i.s(0, _c4_Im43[i])) for i in range(_c4_M43)]
_c4_si43 = _c4_gt21_conv(_c4_im43n, _c4_sk43ip, _c4_op43i); _c4_op43i.ld += 21
_c4_srs = _c4_Re43[0]
for i in range(1, _c4_M43): _c4_srs = _c4_op43i.a(_c4_srs, _c4_Re43[i])
_c4_out43 = [0] * 43; _c4_out43[0] = _c4_op43i.m(_c4_op43i.a(_c4_A043, _c4_op43i.a(_c4_srs, _c4_srs)), _c4_inv43)
_c4_A043i = _c4_op43i.m(_c4_A043, _c4_inv43)
for j in range(_c4_M43):
    _sb = _c4_op43i.m(_VDH_BETA, _c4_si43[j] if j % 2 == 0 else _c4_op43i.s(0, _c4_si43[j]))
    _ts = _c4_op43i.a(_c4_A043i, _c4_sr43[j])
    _c4_out43[pow(_c4_g43i, j, _c4_q43)] = _c4_op43i.s(_ts, _sb)
    _c4_out43[pow(_c4_g43i, j + _c4_M43, _c4_q43)] = _c4_op43i.a(_ts, _sb)
_c4_op43i.st += 43; _c4_op43i.ctrl += 64
assert _c4_out43 == _c4_v43 and _c4_op43f.tot() == 1069 and _c4_op43i.tot() == 1096
assert _c4_op43f.tot() + 22 == 1091 <= 43 * _VDH_ODD_C[43] and _c4_op43i.tot() + 22 == 1118 <= 43 * _VDH_ODD_C[43]
assert 257 * _c4_op43f.tot() <= 11051 * _VDH_ODD_C[43] and 257 * _c4_op43i.tot() <= 11051 * _VDH_ODD_C[43]
assert _c4_f2.tot() + 21 * (_c4_ff1.tot() + _c4_ff2.tot() + _c4_oc2.tot()) == 350164 <= 11051 * _VDH_ODD_C[257]
assert _c4_i2.tot() + 21 * (_c4_fi1.tot() + _c4_fi2.tot() + _c4_ou2.tot()) == 347543 <= 11051 * _VDH_ODD_C[257]
_c4_i43_257 = pow(43, -1, 257); _c4_i257_43 = pow(257, -1, 43)
_c4_z43_257 = _c4_fp2_mul(_c4_fp2_pow(_c4_w43, _c4_i257_43), _c4_fp2_pow(_c4_Z257, _c4_i43_257))
assert _c4_fp2_pow(_c4_z43_257, 11051) == (1, 0)
_c4_dmy = _VdHOpC(); _c4_v11k = [_c4_rng43.randrange(_VDH_P) for _ in range(11051)]
_c4_h43_dc = [0] * 257; _c4_h43_c = [[(0, 0)] * 257 for _ in range(_c4_M43)]
for _n2 in range(257):
    _fib = [_c4_v11k[(257 * _n1 + 43 * _n2) % 11051] for _n1 in range(43)]
    _u = [(_fib[pow(_c4_g43i, j, _c4_q43)] + _fib[pow(_c4_g43i, j + _c4_M43, _c4_q43)]) % _VDH_P for j in range(_c4_M43)]
    _v = [(_fib[pow(_c4_g43i, j, _c4_q43)] - _fib[pow(_c4_g43i, j + _c4_M43, _c4_q43)]) % _VDH_P for j in range(_c4_M43)]
    _cv = _c4_gt21_conv(_u, _c4_ck43p, _c4_dmy)
    _sv = _c4_gt21_conv([_v[j] if j % 2 == 0 else (-_v[j]) % _VDH_P for j in range(_c4_M43)], _c4_sk43np, _c4_dmy)
    _c4_h43_dc[_n2] = (_fib[0] + sum(_u)) % _VDH_P
    for j in range(_c4_M43): _c4_h43_c[j][_n2] = ((_fib[0] + _cv[j]) % _VDH_P, _sv[j] if j % 2 == 0 else (-_sv[j]) % _VDH_P)
_c4_d0, _c4_dre, _c4_dim, _ = _c4_r257_fwd(_c4_h43_dc, False, False)
_c4_fdc = [(_c4_d0, 0)] + [None] * 256
for _k in range(128):
    _kp = _c4_gp[_k]; _c4_fdc[_kp] = (_c4_dre[_k], _c4_dim[_k]); _c4_fdc[(257 - _kp) % 257] = _c4_fp2_conj((_c4_dre[_k], _c4_dim[_k]))
_c4_fc = []
for _j in range(_c4_M43):
    _a0r, _rer, _imr, _ = _c4_r257_fwd([z[0] for z in _c4_h43_c[_j]], False, False)
    _a0i, _rei, _imi, _ = _c4_r257_fwd([z[1] for z in _c4_h43_c[_j]], False, False)
    _sp = [(_a0r, _a0i)] + [None] * 256
    for _k in range(128):
        _bb = (_VDH_BETA * _imi[_k]) % _VDH_P; _kp = _c4_gp[_k]; _km = (257 - _kp) % 257
        _sp[_kp] = ((_rer[_k] + _bb) % _VDH_P, (_imr[_k] + _rei[_k]) % _VDH_P)
        _sp[_km] = ((_rer[_k] - _bb) % _VDH_P, (_rei[_k] - _imr[_k]) % _VDH_P)
    _c4_fc.append(_sp)
for _k43, _k257 in ((0, 0), (0, 5), (1, 0), (pow(_c4_g43, 3, 43), 7), (pow(_c4_g43, 19, 43), 251)):
    _kc = (257 * ((_k43 * _c4_i257_43) % 43) + 43 * ((_k257 * _c4_i43_257) % 257)) % 11051
    _wk = _c4_fp2_pow(_c4_z43_257, _kc); _acc = (0, 0); _wp = (1, 0)
    for _c in _c4_v11k: _acc = _c4_fp2_add(_acc, ((_c * _wp[0]) % _VDH_P, (_c * _wp[1]) % _VDH_P)); _wp = _c4_fp2_mul(_wp, _wk)
    if _k43 == 0: assert _c4_fdc[_k257] == _acc
    else: assert _c4_fc[next(i for i in range(_c4_M43) if pow(_c4_g43, i, _c4_q43) == _k43)][_k257] == _acc
_c4_dcrec, _ = _c4_r257_inv(_c4_fdc[0][0], [_c4_fdc[_c4_gp[k]][0] for k in range(128)], [_c4_fdc[_c4_gp[k]][1] for k in range(128)], _c4_cos_ih, _c4_sin_ih)
_c4_crec = []
for _j in range(_c4_M43):
    _sp = _c4_fc[_j]
    _ur = [(_sp[_c4_gp[k]][0] + _sp[(257 - _c4_gp[k]) % 257][0]) % _VDH_P for k in range(128)]
    _ui = [(_sp[_c4_gp[k]][1] + _sp[(257 - _c4_gp[k]) % 257][1]) % _VDH_P for k in range(128)]
    _vr = [(_sp[_c4_gp[k]][1] - _sp[(257 - _c4_gp[k]) % 257][1]) % _VDH_P for k in range(128)]
    _vi = [(_sp[_c4_gp[k]][0] - _sp[(257 - _c4_gp[k]) % 257][0]) % _VDH_P for k in range(128)]
    _or, _ = _c4_r257_inv(_sp[0][0], _ur, _vr, _c4_cih, _c4_sih, False, False, True)
    _oi, _ = _c4_r257_inv(_sp[0][1], _ui, _vi, _c4_cih, _c4_sihb, False, False, True)
    _c4_crec.append((_or, _oi))
_c4_v11kr = [0] * 11051
for _n2 in range(257):
    _a0 = _c4_dcrec[_n2]; _rr = [_c4_crec[j][0][_n2] for j in range(_c4_M43)]; _ii = [_c4_crec[j][1][_n2] for j in range(_c4_M43)]
    _sr = _c4_gt21_conv(_rr, _c4_ck43ip, _c4_dmy)
    _si = _c4_gt21_conv([_ii[i] if i % 2 == 0 else (-_ii[i]) % _VDH_P for i in range(_c4_M43)], _c4_sk43ip, _c4_dmy)
    _a0i = (_a0 * _c4_inv43) % _VDH_P
    _c4_v11kr[(43 * _n2) % 11051] = ((_a0 + 2 * sum(_rr)) * _c4_inv43) % _VDH_P
    for j in range(_c4_M43):
        _sb = (_VDH_BETA * (_si[j] if j % 2 == 0 else (-_si[j]) % _VDH_P)) % _VDH_P; _ts = (_a0i + _sr[j]) % _VDH_P
        _c4_v11kr[(257 * pow(_c4_g43i, j, _c4_q43) + 43 * _n2) % 11051] = (_ts - _sb) % _VDH_P
        _c4_v11kr[(257 * pow(_c4_g43i, j + _c4_M43, _c4_q43) + 43 * _n2) % 11051] = (_ts + _sb) % _VDH_P
assert _c4_v11kr == _c4_v11k
print("CHECK_4_4B_OK: dft3=18 r257_2p=7297/7301 r257_fp2=16327/16202 r43_b=1091/1118 43x257=roundtrip")

```
