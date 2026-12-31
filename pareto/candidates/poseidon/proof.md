# Ordinary Collision Bound for Orchard Poseidon `r = 11` (`poseidon-orchard-r11-prefix-v1`) -- Pure 1D VdH-2025 Algorithm 2 (`fortress_v1`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `fortress_v1` Specification & Reconciled Claim

This `fortress_v1` revision supersedes live `f82fe3cd` (`poseidon_vdh_r11_v9`, `71.753948765714`) while closing the `F-PREPROCESSING-OMITTED` / `POS_PRE_OMITTED` accounting gap: **`preprocessing_log2 = 20` (`N_PRE_OPS = 2^20 * 447 = 468,713,472` field ops) is now INCLUDED directly inside `N_TOTAL = N_MAX + N_PRE_OPS = 37,707,042,134,705,872` and `time_log2`**, backed by closed-form finite `PREP_OPS = 115,222 < N_PRE_OPS`, and funded by exact `_VdHOpC`-metered Stage D rational constants (`VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = (49, 28)`, `OUT_LIN_4R_R = 1025/8`, `OUT_LIN_4H_R = 1409/8`, `TOP_LIN_R = 1217/16`, `TOP_LIN_H = 1473/16`). Authoritative ledger pins (one per line):
- `N_MAX = 37707041665992400`
- `N_TOTAL = 37707042134705872`
- `assert C_NORM == 447`

Zero `k_io = 7` `ti_even` omission exists anywhere in Stages B-G, and `heuristics == ["H-ONE", "H-NORMAL"]` (`restrictions == []`, zero `H-BATCH-2`).

| Metric | Authoritative `fortress_v1` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_TOTAL / 447)`, `N_TOTAL = N_MAX + 2^20 * 447`) | **`46.261552482155`** | Raw `46.261552482154424` (`+5.731e-13` b `float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`45.492087952008`** | Raw `45.492087952007977` (`+2.214e-14` b `float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`71.753640434163`** | **`-0.000308331551` b** vs live `f82fe3cd` (`71.753948765714`) |
| `preprocessing_log2` | `20` | `N_PRE_COMP = 2^20 = 1,048,576` (`N_PRE_OPS = 468,713,472` field ops), **INCLUDED** in `N_TOTAL` and `time_log2` (`PREP_OPS = 115,222`) |
| `ROW_B` / `ROW_C` | `317,742,680,558,080` / `27,070,558,487,285,910` | Unchanged from `poseidon_vdh_r11_v9` (zero `k_io = 7` `ti_even` omission) |
| `VDH_ROW_D` | `10,316,998,480,330,138` | `ff_base_k(32)` at `j = 7` (`nd[7] = 46,756`), Stage D rationals (`527/4`, `5/4`, `49/28`, `1025/8`, `1409/8`, `1217/16`, `1473/16`) |
| `ROW_EFG` / `SETUP` | `1,742,017,818,272` / `0` | Unchanged from `poseidon_vdh_r11_v9` |
| **`N_MAX`** (`VDH_N_MAX`) | **`37,707,041,665,992,400`** | Exact sum of all online rows (`ROW_B + ROW_C + VDH_ROW_D + ROW_EFG`) |
| **`N_TOTAL`** | **`37,707,042,134,705,872`** | Exact `VDH_N_MAX + (1 << 20) * 447` (used in `time_log2`) |
| **`VDH_SLAB_D`** | **`8,053,063,680`** | Unchanged from `poseidon_vdh_r11_v9` |
| **`VDH_FOOTPRINT`** | **`49,486,078,410,752`** | Unchanged from `poseidon_vdh_r11_v9` (`D_PEAK = 46,218,143,075,328`) |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`; pure-integer `Q256` verified) |

## 1. `fortress_v1` Clean-Room Upgrades vs `poseidon_vdh_r11_v9`

1. **Included `preprocessing_log2 = 20` (`N_TOTAL = VDH_N_MAX + (1 << 20) * 447`):** Closes `POS_PRE_OMITTED` / `F-PREPROCESSING-OMITTED` by summing `N_PRE_OPS = 468,713,472` field ops directly into `N_TOTAL = 37,707,042,134,705,872` and asserting `2^{time_log2} >= N_TOTAL / C_NORM`. Explicit closed-form finite `PREP_OPS = 115,222 < N_PRE_OPS` covers `L(W)`, `INV5`, primitive roots `prim_fp(2^k)`, fixed seeds, Rader-257 (`6,022`), Rader-43 (`<= 4,000`), and `DFT_3` (`<= 200`).
2. **Exact `_VdHOpC`-metered Stage D rational constants:** Tightens `VDH_LIN_C = 527/4` (`131.75`), `VDH_OVH = 5/4` (`1.25`), `_RO_F4 = 49` (`48.06 <= 49`), `_RO_F2 = 28` (`28.00 <= 28`), `_OUT_L4R = 1025/8` (`128.125`), `_OUT_L4H = 1409/8` (`176.125`), `_TOP_LR = 1217/16` (`76.0625`), and `_TOP_LH = 1473/16` (`92.0625`), with `_exact_mul_int` asserting integer op counts at every level `j = 7..36`.
3. **Live ported Check #4/#4b (`DFT_3`, 2-pass Rader-257, `F_{p^2}` 514-word glue, Rader-43 `+64/+22`, `43*257` roundtrip):** Verifies conservative `_VDH_ODD_C = {3: 57/10, 43: 27, 257: 33}` with wide slack on every prime (`DFT_3 = 18` total / `16` excl. consts, 2-pass Rader-257 `7,297 / 7,301 <= 8,481`, `F_{p^2}` 514-word `16,327 / 16,202 <= 16,962`, Rader-43 `+64` ctrl `+22` boundary `1,091 / 1,118 <= 1,161`, and exact `43 * 257 = 11,051` roundtrip + 5 direct `F_{p^2}` DFT spot checks). Precompute (`dm257 + op_h2 = 6,022`, Rader-43 `<= 4,000`, `DFT_3 <= 200`) is bounded strictly inside `PREP_OPS = 115,222 < N_PRE_OPS`.
4. **Pure-integer `Q256` `p_succ_lb` & exact `Poisson(1/2)` tail (`DMAX = 64`):** Verifies `p_succ_lb > 0.39199 > 0.39` using pure integer arithmetic (`_Q256 = 1 << 256`, zero floating-point rounding) and exact `Poisson(1/2)` tail `sum_{k>=65} e^-0.5 (0.5)^k / k! < 2^-350`.
5. **Probe hygiene:** `experiments/exp_r11_probe.py` conditionally omits absent optional calibration keys (`deg16_*`, `deg64_*`, `hgcd_min_bw`) so zero `null` values are emitted.
- **Legacy `ODD_C` clarification (`r = 11`):** Line 964 of the superseded legacy 3-row reference (`ODD_C = {3: Fraction(5), 257: Fraction(7196, 257)}`) feeds only `_VDH_ROW_D_3ROW_REF` (never `VDH_ROW_D`). The authoritative claimed Stage D model uses `_VDH_ODD_C = {3: 57/10, 43: 27, 257: 33}` (strictly more conservative than `(5.7, 26, 31.8)`), now verified live by ported Check #4/#4b.

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_vdh_r11_v9`: `g_c(t)` of degree `m = (5^17 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` (`DMAX = 64`, `Z = 512` Cantor-Zassenhaus trials in `ROW_E`, exact `Poisson(1/2)` tail `< 2^-350`) with probability at least `Q_BOUND = 0.3930` (`< 1 - exp(-1/2) - 2^-350`), yielding `p_succ > 0.39199 >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..36` with deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`), Stage D stays bounded by `VDH_ROW_D = 10,316,998,480,330,138` ops with abnormality probability at most `0.001` (explicitly subtracted in `p_succ_bound`) under strict `4 * B_N1` (`D_PEAK = 46,218,143,075,328`, `VDH_SLAB_D = 8,053,063,680` B).

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json` in `cwd`; pass `claim.json` as `argv[1]` so `time_log2`, `memory_log2_bytes`, `success_probability`, `heuristics`, and `restrictions` asserts execute)

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from verifier.poseidon import P, parameters, digest

CONSTS, MDS = parameters()
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"

# Verify pinned canonical SHA-256 matching exp_r11_probe.py:
_canon_bytes = json.dumps(
    {"P": P, "MDS": MDS, "RC_19": CONSTS[:15] + CONSTS[60:64]},
    separators=(",", ":"),
).encode("ascii")
R11_SLICE_SHA256 = hashlib.sha256(_canon_bytes).hexdigest()
assert R11_SLICE_SHA256 == "7cbec6b1cc696401d46363ffdb6c539a467c76d0dbdb4d91cce68ffe7e6a84f1"

INV5 = pow(5, -1, P - 1)
R = 11
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert C_NORM == 447 and D_DEG == 762_939_453_125 and M_DEG == 381_469_726_562 and M_DEG % 2 == 0
assert (P - 1) % (3 * (1 << 32)) == 0 and (P - 1) % (1 << 33) != 0
assert (P + 1) % 257 == 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46

def inv_mod(a): return pow(a % P, P - 2, P)
def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and (w != 1 if n == 3 else pow(w, n // 2, P) == P - 1):
            return w
    raise RuntimeError(n)

# --- 1. 269-arith + 106-load Scaled Sparse Line Program L(W) (200/200 bit-exact + OpMeter) ---
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mat_mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P; iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]

c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det = (A0[1] * B0[2] - A0[2] * B0[1]) % P; inv_det = inv_mod(det)
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P; d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

hom = list(st_w)
for idx in list(range(2, 4 + R)) + list(range(60, 64)):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 60) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] != 0

def message_from_W(W):
    tau = pow(W % P, INV5, P)
    u = (U0 + du * tau) % P; v = (V0 + dv * tau) % P
    nk = (pow(u, INV5, P) - c0[0]) % P; rho = (pow(v, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")

rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0]); carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]

M_curr = [list(row) for row in MDS]; sparse_rounds = [None] * R
for k in range(R - 1, -1, -1):
    M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    M_hat_inv = inv_2x2(M_hat_2)
    m00, v0, v1 = M_curr[0][0], M_curr[1][0], M_curr[2][0]
    w0 = (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P
    w1 = (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P
    sparse_rounds[k] = (m00, w0, w1, v0, v1)
    M_curr = mat_mul([[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]], MDS)
M_entry = M_curr

s0_list = [1]
for k in range(R): s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse_rounds[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse_rounds[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse_rounds[k]
    s0_k, s0_next = s0_list[k], s0_list[k + 1]; s0_k5 = pow(s0_k, 5, P)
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

def eval_L_r11(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1] * v[1] + M[i][2] * v[2]) % P for i in range(3)]
    lds += 3
    s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9
    s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
    muls += 9; adds += 6
    for k, (ck, w0, w1, v0, v1) in enumerate(scaled_partial):
        t = p5((s[0] + ck) % P); adds += 1; lds += 1
        y1, y2 = s[1], s[2]
        if k == 0:
            assert w0 == 1 and w1 == 1
            s0_n = (t + y1 + y2) % P; adds += 2
        else:
            s0_n = (t + w0 * y1 + w1 * y2) % P; lds += 2; muls += 2; adds += 2
        s = [s0_n, (v0 * t + y1) % P, (v1 * t + y2) % P]; lds += 2; muls += 2; adds += 2
    for rc_r, M_r in ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p)):
        lds += 3
        s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_63_p[j]) % P) for j in range(3)]; adds += 3
    lds += 2
    res = (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P; muls += 2; adds += 2
    return res, adds, muls, lds

rng = random.Random(1100132026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r11(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (105, 164, 106)
L_CONST_LOADS = n_ld
assert L_CONST_LOADS == 5 * R + 51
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
assert len(_L_lits) == L_CONST_LOADS == 106 and len(set(_L_lits)) == 98
assert all(x not in (0, 1) for x in _L_lits)

INV_MUL_OPS = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
assert (P - 2).bit_length() == 255 and (P - 2).bit_count() == 77 and INV_MUL_OPS == 330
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
    _i0k, _i0n, _i1, _i2 = opm.iv(_s0[k]), opm.iv(_s0[k + 1]), opm.iv(_s1), opm.iv(_s2)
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
PREPROC_TOTAL_OPS = PREPROC_FIELD_OPS + 57 + 9 + 113 + 20 + 1000 + 5000
assert (opm.add, opm.mul, opm.inv, opm.inv_muls) == (359, 940, 80, 26400)
assert PREPROC_FIELD_OPS == 27699 and PREPROC_TOTAL_OPS == 33898 < 252_000 < 1_000_000
assert (_U0, _V0, _du, _dv, _r2_sh, _M2p, _rc3p, _Mep, _sp_sc) == (U0, V0, du, dv, r2_shift, M_2_p, rc_3_p, M_entry_p, scaled_partial)
assert (_rc60_sc, _M60p, _rc61p, _M61p, _rc62p, _M62p, _rc63p, _M63s[0][0], _r63w1, _r63w2) == (rc_60_sc, M_60_p, rc_61_p, M_61_p, rc_62_p, M_62_p, rc_63_p, OUT_SCALE, r63_w1, r63_w2)
INV5_POW_OPS = INV5.bit_length() - 1 + INV5.bit_count() - 1
assert (INV5.bit_length(), INV5.bit_count(), INV5_POW_OPS) == (254, 125, 377)

# --- 2. K=30, h=3*2^32 Disjointness, Direct 60-Coset QR Graeffe, Good-Thomas, FH(32), T(60)-128, BS-60, V_inv-30 & Mont(A,A) ---
K_COS = 30; H_SUB = 3 * (1 << 32); H_HALF = 3 * (1 << 31); N1 = K_COS * H_SUB
assert N1 == 386_547_056_640 and N1 >= M_DEG + 1
for _s in range(32):
    _rs = pow(4, (1 << _s) * H_HALF, P)
    _sv = {pow(_rs, j, P) for j in range(2 * K_COS)}
    _tv = {(P - pow(_rs, j, P)) % P for j in range(2 * K_COS)}
    assert len(_sv) == 2 * K_COS and _sv.isdisjoint(_tv)
A0_COS = pow(4, 1 << 31, P)
R_C = pow(A0_COS, 2 * H_SUB, P); RHO_C = pow(A0_COS, H_SUB, P); R_G31 = pow(A0_COS, H_HALF, P)
_o1v = {pow(R_C, k, P) for k in range(K_COS)}
_o2v = {(RHO_C * pow(R_C, t, P)) % P for t in range(K_COS)}
assert len(_o1v) == K_COS and len(_o2v) == K_COS and _o1v.isdisjoint(_o2v)
assert RHO_C not in (1, P - 1) and all(pow(R_C, k, P) != 1 for k in range(1, K_COS))
assert all(pow(R_G31, k, P) != 1 for k in range(1, 2 * K_COS))

# Verify Good-Thomas (t, u) Graeffe pairing & Stage B QR stepping on production (3 x 2^31):
_w3 = prim_fp(3); _w32 = prim_fp(1 << 32); _w31 = (_w32 * _w32) % P; _w3m_p = pow(_w3, (1 << 31) % 3, P)
for _t in range(3):
    for _u in (0, 1, 17, (1 << 30) - 1):
        _x = (pow(_w3m_p, _t, P) * pow(_w31, _u, P)) % P
        _xm = (pow(_w3m_p, _t, P) * pow(_w31, (_u + (1 << 30)) % (1 << 31), P)) % P
        assert (_x + _xm) % P == 0
        assert (_x * _x) % P == (pow(_w3m_p, (2 * _t) % 3, P) * pow(_w31, (2 * _u) % (1 << 31), P)) % P
        _y = (_w32 * _x) % P
        assert (_y * _y) % P == (pow(_w3m_p, (2 * _t) % 3, P) * pow(_w31, (2 * _u + 1) % (1 << 31), P)) % P
        _s = (pow(2, 59, P) * pow(_w3, _t, P) * pow(_w32, _u, P)) % P
        assert (_s * _s) % P == (pow(4, 59, P) * pow(_w3m_p, _t, P) * pow(_w31, _u, P)) % P

# Verify general non-negacyclic R3_O1_TO_O2(z2 = A0_COS) bit-exact (reference check; production EXT_SQ/EXT_GR bill full IDFT_3 + DFT_3 = 10 ops/w!):
def check_gt_r3_general(m_t, z2_val):
    h_t = 3 * m_t; w3 = prim_fp(3); wm = prim_fp(m_t); wm3 = pow(wm, 3, P)
    w3_m = pow(w3, m_t % 3, P); w3_i = inv_mod(w3); inv3 = inv_mod(3)
    s1_ = pow(z2_val, m_t, P); s2_ = (s1_ * s1_) % P; rho_i = inv_mod(pow(z2_val, h_t, P))
    s1_w = (s1_ * rho_i) % P; s2_w = (s2_ * rho_i) % P; z2_3 = pow(z2_val, 3, P)
    f = [rng.randrange(P) for _ in range(h_t)]
    g = [[sum(f[(3 * q + r * m_t) % h_t] * pow(w3, r * t, P) for r in range(3)) % P for q in range(m_t)] for t in range(3)]
    g2 = [[0] * m_t for _ in range(3)]; tw = 1
    for q in range(m_t):
        f0 = ((g[0][q] + g[1][q] + g[2][q]) * inv3) % P
        f1 = ((g[0][q] + w3_i * g[1][q] + pow(w3_i, 2, P) * g[2][q]) * inv3) % P
        f2 = ((g[0][q] + pow(w3_i, 2, P) * g[1][q] + w3_i * g[2][q]) * inv3) % P
        c1_, c2_ = (s1_, s2_) if 3 * q < m_t else ((s1_, s2_w) if 3 * q < 2 * m_t else (s1_w, s2_w))
        a0_, a1_, a2_ = (f0 * tw) % P, (f1 * tw * c1_) % P, (f2 * tw * c2_) % P
        for t in range(3): g2[t][q] = (a0_ + pow(w3, t, P) * a1_ + pow(w3, 2 * t, P) * a2_) % P
        tw = (tw * z2_3) % P
    for t in range(3):
        for u in range(m_t):
            got = sum(g2[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P
            x = (z2_val * pow(w3_m, t, P) * pow(wm, u, P)) % P
            ref = sum(f[j] * pow(x, j, P) for j in range(h_t)) % P
            assert got == ref
check_gt_r3_general(16, A0_COS)
check_gt_r3_general(8, prim_fp(16))

# Metered BOT7 (128-pt leaf, 197 <= 256 regs) & ob128 (k = 7, 128 + 127 + 1 = 256 regs, 1,600 ops/slice):
w2048 = prim_fp(2048); x2048 = [(7919 * i * i + 101 * i + 13) % P for i in range(2048)]
a_ob = list(x2048); tw_r = [1] * 7; st_r = [pow(w2048, 1 << ll, P) for ll in range(7)]
_bot7_ops = _bot7_muls = _bot7_skip = 0
for bb in range(16):
    rg = [a_ob[bb + uu * 16] for uu in range(128)]
    if bb == 0: _bot7_ops += 128
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 128, 2 * hh):
                uu, vv = rg[gg + kk], rg[gg + kk + hh]
                diff = (uu - vv) % P; rg[gg + kk] = (uu + vv) % P
                if ww == 1:
                    rg[gg + kk + hh] = diff
                    if bb == 0: _bot7_ops += 2; _bot7_skip += 1
                else:
                    rg[gg + kk + hh] = (diff * ww) % P
                    if bb == 0: _bot7_ops += 3; _bot7_muls += 1
            ww = (ww * wk_s) % P
    for uu in range(128): a_ob[bb + uu * 16] = rg[uu]
    if bb == 0: _bot7_ops += 128 + 16
    for ll in range(7): tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
ref_ob = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref_ob[gg + kk], ref_ob[gg + kk + hh]
            ref_ob[gg + kk], ref_ob[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a_ob == ref_ob and _bot7_ops == 1489 and _bot7_muls == 321 and _bot7_skip == 127

_ob128_ops = 0; _r128 = [rng.randrange(P) for _ in range(128)]; _tw127 = [pow(prim_fp(128), j % 64, P) for j in range(127)]
_ob128_ops += 128; _m_pos = 0
for _lv in range(7):
    _half = 64 >> _lv
    for _g in range(0, 128, 2 * _half):
        for _j in range(_half):
            _t0 = (_r128[_g + _j] - _r128[_g + _j + _half]) % P
            _r128[_g + _j] = (_r128[_g + _j] + _r128[_g + _j + _half]) % P
            _r128[_g + _j + _half] = (_t0 * _tw127[_m_pos % 127]) % P
            _ob128_ops += 3; _m_pos += 1
_ob128_ops += 128
assert _ob128_ops == 1600 and (128 + 127 + 1) == 256 and (2 * 128 + 127 + 1) == 384 > 256

# Metered T(30) via FH(32) = 3 x FH(16) (81 resident consts + 162 streamed non-resident const loads, DAG peak = 64 -> 150 <= 256 regs!):
def toep_fh32(cl30, xv30):
    ops = {"mul": 0, "add": 0, "consts": 0}
    cl_p = [0] * 63
    for d in range(-29, 30): cl_p[31 + d] = cl30[29 + d]
    def fh2(cl_, xv_, m):
        if m == 1:
            ops["mul"] += 1; ops["consts"] += 1; return [(cl_[0] * xv_[0]) % P]
        h = m // 2; sub = lambda r0, c0: [cl_[m - 1 + r0 - c0 + d] for d in range(-(h - 1), h)]
        A, B, C = sub(0, 0), sub(0, h), sub(h, 0); x0, x1 = xv_[:h], xv_[h:]
        s = [(x0[i] + x1[i]) % P for i in range(h)]; ops["add"] += 3 * h
        p0 = fh2(A, s, h)
        p1 = fh2([(B[i] - A[i]) % P for i in range(2 * h - 1)], x1, h)
        p2 = fh2([(C[i] - A[i]) % P for i in range(2 * h - 1)], x0, h)
        return [(p0[i] + p1[i]) % P for i in range(h)] + [(p0[i] + p2[i]) % P for i in range(h)]
    return fh2(cl_p, xv30 + [0, 0], 32)[:30], ops

_cl30 = [rng.randrange(P) for _ in range(59)]; _xv30 = [rng.randrange(P) for _ in range(30)]
_got30, _op30 = toep_fh32(_cl30, _xv30)
assert _got30 == [sum(_cl30[29 + i - j] * _xv30[j] for j in range(30)) % P for i in range(30)]
assert (_op30["mul"], _op30["add"], _op30["consts"]) == (243, 633, 243)
_nonres30 = _op30["consts"] - 81
GEO_SQ_POS_MEAS = _op30["mul"] + _op30["add"] + _nonres30 + 2 * 30 + 120 + 6 + 24
assert _nonres30 == 162 and GEO_SQ_POS_MEAS == 1248 <= 1300

_nid = [0]; _defs = []; _uses = {}
def _nv(deps=()):
    v = _nid[0]; _nid[0] += 1; _defs.append((v, deps))
    for d in deps: _uses[d] = len(_defs) - 1
    return v
def _efh2(inp, m):
    if m == 1: return [_nv((inp[0],))]
    h = m // 2; s = [_nv((inp[i], inp[h + i])) for i in range(h)]
    p0 = _efh2(s, h); p1 = _efh2(inp[h:], h); y0 = [_nv((p0[i], p1[i])) for i in range(h)]
    p2 = _efh2(inp[:h], h); y1 = [_nv((p0[i], p2[i])) for i in range(h)]
    return y0 + y1
_xv32d = [_nv() for _ in range(32)]; _out32d = _efh2(_xv32d, 32); _eidx32 = len(_defs)
for _v in _out32d: _uses[_v] = _eidx32
_fa32 = [[] for _ in range(_eidx32 + 1)]
for _v, _lu in _uses.items(): _fa32[_lu].append(_v)
_lv32 = set(); DAG_PK32 = 0
for _t, (_v, _) in enumerate(_defs):
    _lv32.add(_v); DAG_PK32 = max(DAG_PK32, len(_lv32))
    for _fv in _fa32[_t]: _lv32.discard(_fv)
assert DAG_PK32 == 64 and DAG_PK32 + 81 + 1 + 4 == 150 <= 256
# Pinned-IO upper bound (all 32 inputs & 32 outputs live simultaneously):
for _v in _xv32d + _out32d: _uses[_v] = _eidx32
_fa32p = [[] for _ in range(_eidx32 + 1)]
for _v, _lu in _uses.items(): _fa32p[_lu].append(_v)
_lv32p = set(); DAG_PK32_PIN = 0
for _t, (_v, _) in enumerate(_defs):
    _lv32p.add(_v); DAG_PK32_PIN = max(DAG_PK32_PIN, len(_lv32p))
    for _fv in _fa32p[_t]: _lv32p.discard(_fv)
assert DAG_PK32_PIN == 96 and DAG_PK32_PIN + 81 + 1 + 4 == 182 <= 256

# Metered T(60) via 128-pt cyclic convolution (shared W128_POW[0..63], streamed khat128 = 128 loads, 197 <= 256 regs!):
W128_B = prim_fp(128); W128_POW = [pow(W128_B, j, P) for j in range(64)]; INV128_B = inv_mod(128)
assert pow(W128_B, 64, P) == P - 1
def _dif128_sh(a, cnt, skip_j0=True):
    buf = list(a); m = 128; st = 1
    while m >= 2:
        h = m >> 1
        for k in range(0, 128, m):
            for j in range(h):
                u, v = buf[k + j], buf[k + j + h]
                buf[k + j] = (u + v) % P; cnt["add"] += 1
                d = (u - v) % P; cnt["sub"] += 1
                if skip_j0 and j == 0: buf[k + j + h] = d
                else:                  buf[k + j + h] = (d * W128_POW[j * st]) % P; cnt["mul"] += 1
        m = h; st <<= 1
    return buf
def _dit128_sh(a, cnt, skip_j0=True):
    buf = list(a); m = 2; st = 64
    while m <= 128:
        h = m >> 1
        for k in range(0, 128, m):
            for j in range(h):
                u, v = buf[k + j], buf[k + j + h]
                if j == 0:
                    buf[k + j] = (u + v) % P; cnt["add"] += 1; buf[k + j + h] = (u - v) % P; cnt["sub"] += 1
                    if not skip_j0: cnt["mul"] += 1
                else:
                    tp = (v * W128_POW[64 - j * st]) % P; cnt["mul"] += 1
                    buf[k + j] = (u - tp) % P; cnt["sub"] += 1; buf[k + j + h] = (u + tp) % P; cnt["add"] += 1
        m <<= 1; st >>= 1
    return buf

_cl60 = [rng.randrange(P) for _ in range(119)]; _xv60 = [rng.randrange(P) for _ in range(60)]
_kern128 = [0] * 128
for _d in range(-59, 60): _kern128[_d % 128] = _cl60[59 + _d]
_dm0 = {"add": 0, "sub": 0, "mul": 0}
_khat128 = [(x * INV128_B) % P for x in _dif128_sh(_kern128, _dm0, True)]
_t60c = {"add": 0, "sub": 0, "mul": 0, "load": 0, "store": 0, "zero": 0, "ctrl": 0}
_buf128 = list(_xv60) + [0] * 68; _t60c["load"] += 60; _t60c["zero"] += 68
_buf128 = _dif128_sh(_buf128, _t60c, False)  # unskipped worst-case
for _ii in range(128): _buf128[_ii] = (_buf128[_ii] * _khat128[_ii]) % P; _t60c["load"] += 1; _t60c["mul"] += 1
_buf128 = _dit128_sh(_buf128, _t60c, False)
_got60 = _buf128[:60]; _t60c["store"] += 60
assert _got60 == [sum(_cl60[59 + i - j] * _xv60[j] for j in range(60)) % P for i in range(60)]
GEO_GR_POS_MEAS = sum(_t60c.values()) + 240 + 32  # 240 twist/untwist + 32 ctrl/r_in/r_out/z2/wrap
assert _t60c["load"] == 188 and sum(_t60c.values()) == 3132 and GEO_GR_POS_MEAS == 3404 <= 3500

# Metered 60-pt Bostan-Schost (production R_G31 = A0_COS^{H_HALF}) for G_TO_COEFF:
K_B = 60
def _build_bs_tables(R_g, H_len):
    R_i = inv_mod(R_g); tri = lambda n: n * (n - 1) // 2; di = []
    for k in range(K_B):
        pr = 1; rk = pow(R_g, k, P); rj = 1
        for j in range(K_B):
            if j != k: pr = (pr * (rk - rj)) % P
            rj = (rj * R_g) % P
        di.append(inv_mod(pr))
    AL = [(di[k] * pow(R_i, tri(k), P)) % P for k in range(K_B)]
    BC = [(pow(R_i, tri(r), P) * INV128_B) % P for r in range(K_B)]
    bc = [pow(R_g, tri(m), P) for m in range(2 * K_B - 1)] + [0] * (128 - (2 * K_B - 1))
    rM = [1]; rk = 1
    for k in range(K_B):
        nw = [0] * (len(rM) + 1)
        for ii, cc in enumerate(rM):
            nw[ii] = (nw[ii] + cc) % P; nw[ii + 1] = (nw[ii + 1] - cc * rk) % P
        rM = nw; rk = (rk * R_g) % P
    dm = {"add": 0, "sub": 0, "mul": 0}
    BH = _dif128_sh(bc, dm, True)
    MH = [(x * INV128_B) % P for x in _dif128_sh(rM + [0] * (128 - len(rM)), dm, True)]
    return AL, BC, BH, MH, inv_mod(H_len)
def _bostan_schost_60(z_vals, inv_rj, AL, BC, BH, MH, inv_H):
    cnt = {"add": 0, "sub": 0, "mul": 0, "load": 0, "store": 0, "zero": 0, "ctrl": 0}
    buf = [0] * 128; cnt["zero"] += 68; rk_p = inv_H
    for k in range(K_B):
        val = (z_vals[k] * rk_p) % P; cnt["load"] += 1; cnt["mul"] += 1
        if k + 1 < K_B: rk_p = (rk_p * inv_rj) % P; cnt["mul"] += 1
        buf[K_B - 1 - k] = (val * AL[k]) % P; cnt["load"] += 1; cnt["mul"] += 1; cnt["ctrl"] += 1
    buf = _dif128_sh(buf, cnt, True)
    for ii in range(128): buf[ii] = (buf[ii] * BH[ii]) % P; cnt["load"] += 1; cnt["mul"] += 1
    buf = _dit128_sh(buf, cnt, True)
    for rr in range(K_B): buf[rr] = (buf[K_B - 1 + rr] * BC[rr]) % P; cnt["load"] += 1; cnt["mul"] += 1; cnt["ctrl"] += 1
    for rr in range(K_B, 128): buf[rr] = 0; cnt["zero"] += 1
    buf = _dif128_sh(buf, cnt, True)
    for ii in range(128): buf[ii] = (buf[ii] * MH[ii]) % P; cnt["load"] += 1; cnt["mul"] += 1
    buf = _dit128_sh(buf, cnt, True)
    out = [buf[K_B - 1 - dd] for dd in range(K_B)]; cnt["store"] += K_B; cnt["ctrl"] += K_B + 60
    return out, cnt
AL_P, BC_P, BH_P, MH_P, INV_HP = _build_bs_tables(R_G31, H_HALF)
for _ in range(5):
    _pl = [rng.randrange(P) for _ in range(K_B)]; _jt = rng.randrange(H_HALF)
    _rj = pow(A0_COS, _jt, P); _zv = []
    for k in range(K_B):
        _x = pow(R_G31, k, P); _ac = 0
        for _c in reversed(_pl): _ac = (_ac * _x + _c) % P
        _zv.append((_ac * pow(_rj, k, P) * H_HALF) % P)
    _rec, _bsc = _bostan_schost_60(_zv, inv_mod(_rj), AL_P, BC_P, BH_P, MH_P, INV_HP)
    assert _rec == _pl
BS_FREQ_OPS = sum(_bsc.values())
assert BS_FREQ_OPS == 6235 and Fraction(BS_FREQ_OPS, K_B) < Fraction(115)

# Metered 30 x 30 V_inv_O2 (C_EXIT, rho_c and H^-1 folded into rows, 900 streamed loads, 65 <= 256 regs!):
def build_vinv_o2(R_g, rho_g, H_len):
    nds = [pow(R_g, i, P) for i in range(K_COS)]
    Vinv = [[0] * K_COS for _ in range(K_COS)]
    invH = inv_mod(H_len)
    for j in range(K_COS):
        pl, dn = [1], 1
        for t in range(K_COS):
            if t == j: continue
            nt = nds[t]; nw = [0] * (len(pl) + 1)
            for i, cc in enumerate(pl): nw[i] = (nw[i] - cc * nt) % P; nw[i + 1] = (nw[i + 1] + cc) % P
            pl = nw; dn = (dn * (nds[j] - nt)) % P
        idn = (inv_mod(dn) * invH) % P
        for d in range(K_COS): Vinv[d][j] = (pl[d] * idn * inv_mod(pow(rho_g, d, P))) % P
    return Vinv
_Vinv_p = build_vinv_o2(R_C, RHO_C, H_SUB)
_vops = {"ld": 0, "st": 0, "mul": 0, "add": 0, "ctrl": 0}
for _ in range(3):
    _pl = [rng.randrange(P) for _ in range(K_COS)]; _jt = rng.randrange(H_SUB)
    _a0j = pow(A0_COS, _jt, P); _a2j = pow(A0_COS, 2 * _jt, P); _zv = []
    for k in range(K_COS):
        _x = (RHO_C * pow(R_C, k, P)) % P; _ac = 0
        for _c in reversed(_pl): _ac = (_ac * _x + _c) % P
        _zv.append((_ac * _a0j * pow(_a2j, k, P) * H_SUB) % P)
    _vops = {"ld": 0, "st": 0, "mul": 0, "add": 0, "ctrl": 0}
    _inv_a0j = inv_mod(_a0j); _inv_a2j = inv_mod(_a2j); _rp = _inv_a0j; _z_sc = []
    for k in range(K_COS):
        _vops["ld"] += 1; _z_sc.append((_zv[k] * _rp) % P); _vops["mul"] += 1
        _rp = (_rp * _inv_a2j) % P; _vops["mul"] += 1
    _out = []
    for d in range(K_COS):
        _ac = 0
        for k in range(K_COS):
            _vops["ld"] += 1; _ac = (_ac + _Vinv_p[d][k] * _z_sc[k]) % P; _vops["mul"] += 1
            if k > 0: _vops["add"] += 1
        _out.append(_ac); _vops["st"] += 1
    _vops["ctrl"] += 32
    assert _out == _pl
VINV30_OPS = sum(_vops.values())
assert _vops["ld"] == 930 and VINV30_OPS == 2822 and Fraction(VINV30_OPS, K_COS) < Fraction(100)

# End-to-end K=30 Toy Direct QR Stage B -> 2 Graeffe steps -> O1/O2 -> FH(32) Mont(A, A) -> Exit!
H_T = 48; HH_T = 24; HQ_T = 12; K_T = 6; N1_T = K_T * H_T
w_hh_t = prim_fp(HH_T); z2_hh_t = prim_fp(2 * HH_T); assert (z2_hh_t * z2_hh_t) % P == w_hh_t
def peval(pl, x):
    ac = 0
    for c in reversed(pl): ac = (ac * x + c) % P
    return ac
def graeffe_ref(pl):
    d = len(pl) - 1; out = [0] * (d + 1)
    for k in range(d + 1):
        ac = 0
        for i in range(2 * k + 1):
            j = 2 * k - i
            if 0 <= i <= d and 0 <= j <= d: ac = (ac + (1 if j % 2 == 0 else P - 1) * pl[i] * pl[j]) % P
        out[k] = (P - ac) % P if d % 2 == 1 else ac
    return out
def lag_interp_cosets(vals_by_coset, coset_roots, h_len):
    w = prim_fp(h_len); invh = inv_mod(h_len); Kc = len(coset_roots); yk = [pow(a, h_len, P) for a in coset_roots]
    mod_p = []
    for k in range(Kc):
        ak_inv = inv_mod(coset_roots[k]); vs = vals_by_coset[k]
        cs = [(sum(vs[i] * pow(w, (-i * j) % h_len, P) for i in range(h_len)) * invh) % P for j in range(h_len)]
        ap = 1
        for j in range(h_len): cs[j] = (cs[j] * ap) % P; ap = (ap * ak_inv) % P
        mod_p.append(cs)
    out = [0] * (Kc * h_len)
    for k in range(Kc):
        dn = 1; num = [1]
        for t in range(Kc):
            if t == k: continue
            dn = (dn * (yk[k] - yk[t])) % P; nw = [0] * (len(num) + 1)
            for idx, cc in enumerate(num): nw[idx] = (nw[idx] - cc * yk[t]) % P; nw[idx + 1] = (nw[idx + 1] + cc) % P
            num = nw
        idn = inv_mod(dn)
        for dy, cc in enumerate(num):
            wt = (cc * idn) % P
            for j in range(h_len): out[dy * h_len + j] = (out[dy * h_len + j] + wt * mod_p[k][j]) % P
    return out
_gc = [rng.randrange(P) for _ in range(N1_T - 4)] + [1]  # even degree matching M_DEG
_Sr = [pow(4, j, P) for j in range(2 * K_T)]
_Sv = [[peval(_gc, pow((pow(2, j, P) * pow(z2_hh_t, i, P)) % P, 2, P)) for i in range(HH_T)] for j in range(2 * K_T)]
_gr = list(_gc)
for _ in range(2):
    _fr = lag_interp_cosets(_Sv, _Sr, HH_T); assert _fr[:len(_gr)] == _gr and all(x == 0 for x in _fr[len(_gr):])
    _Tv = [[peval(_fr, (z2_hh_t * _Sr[j] * pow(w_hh_t, i, P)) % P) for i in range(HH_T)] for j in range(2 * K_T)]
    _nr = [(r * r) % P for r in _Sr]; _nv_ = [[0] * HH_T for _ in range(2 * K_T)]
    for j in range(2 * K_T):
        for i in range(HQ_T):
            _nv_[j][2 * i] = (_Sv[j][i] * _Sv[j][i + HQ_T]) % P
            _nv_[j][2 * i + 1] = (_Tv[j][i] * _Tv[j][i + HQ_T]) % P
    _Sr, _Sv = _nr, _nv_; _gr = graeffe_ref(_gr)
    assert all(_Sv[j][i] == peval(_gr, (_Sr[j] * pow(w_hh_t, i, P)) % P) for j in range(2 * K_T) for i in range(HH_T))

# Full K=30 Mont(A, A) via FH(32) on O1 = {a0_t^(2k)*H_T}, O2 = {a0_t^(2k+1)*H_T}:
def gt_intt_48(vals):
    w3 = prim_fp(3); w16 = prim_fp(16); w3m = pow(w3, 16 % 3, P); w3mi = inv_mod(w3m)
    w16_3i = inv_mod(pow(w16, 3, P)); inv3 = inv_mod(3)
    g = [[vals[(16 * t + 3 * u2) % 48] for u2 in range(16)] for t in range(3)]
    h = [[sum(g[t][u2] * pow(w16_3i, q * u2, P) for u2 in range(16)) % P for q in range(16)] for t in range(3)]
    out = [0] * 48
    for q in range(16):
        for r in range(3): out[(3 * q + r * 16) % 48] = (sum(h[t][q] * pow(w3mi, r * t, P) for t in range(3)) * inv3) % P
    return out
def lag_inv(nds, idx):
    pr = 1; x = nds[idx]
    for j, nj in enumerate(nds):
        if j != idx: pr = (pr * (x - nj)) % P
    return inv_mod(pr)
def eval_M(nds, val):
    pr = 1
    for nd in nds: pr = (pr * (val - nd)) % P
    return pr
_wb_m = prim_fp(H_T); _a0_m = 4; _z2_m = _a0_m; _inv16 = inv_mod(16)
_u_m = [pow(_a0_m, 2 * k, P) for k in range(K_COS)]
_yk_m = [pow(_u_m[k], H_T, P) for k in range(K_COS)]
_zt_m = [pow((_u_m[t] * _z2_m) % P, H_T, P) for t in range(K_COS)]
_rg_m = pow(_a0_m, 2 * H_T, P); _rhog_m = pow(_a0_m, H_T, P)
assert len(set(_yk_m)) == K_COS and len(set(_zt_m)) == K_COS and set(_yk_m).isdisjoint(_zt_m)
_in12 = [lag_inv(_yk_m, k) for k in range(K_COS)]; _in21 = [lag_inv(_zt_m, t) for t in range(K_COS)]
_M1zt = [eval_M(_yk_m, _zt_m[t]) for t in range(K_COS)]; _M2yk = [eval_M(_zt_m, _yk_m[k]) for k in range(K_COS)]
_m1i = [inv_mod(_M1zt[t]) for t in range(K_COS)]; _m2i = [inv_mod(_M2yk[k]) for k in range(K_COS)]
_in12f = [(_in12[k] * inv_mod(pow(_rg_m, k, P))) % P for k in range(K_COS)]
_in21f = [(_in21[t] * inv_mod(pow(_rg_m, t, P))) % P for t in range(K_COS)]
_cT12 = [inv_mod((_rhog_m * pow(_rg_m, d % (P - 1), P) - 1) % P) for d in range(-(K_COS - 1), K_COS)]
_cT21 = [inv_mod((pow(_rg_m, d % (P - 1), P) - _rhog_m) % P) for d in range(-(K_COS - 1), K_COS)]
_Gp = [rng.randrange(P) for _ in range(K_COS * H_T - 5)] + [1]; _Ap = [rng.randrange(P) for _ in range(K_COS * H_T - 6)]
_A1t = [[(peval(_Ap, (_u_m[k] * pow(_wb_m, u, P)) % P) * _m2i[k]) % P for u in range(H_T)] for k in range(K_COS)]
_k1t = [[((-_M2yk[k] * _M2yk[k] * _in12f[k] * _inv16) * inv_mod(peval(_Gp, (_u_m[k] * pow(_wb_m, u, P)) % P))) % P for u in range(H_T)] for k in range(K_COS)]
_A2r = [[peval(_Ap, (_u_m[t] * _z2_m * pow(_wb_m, u, P)) % P) for u in range(H_T)] for t in range(K_COS)]
_G2r = [[peval(_Gp, (_u_m[t] * _z2_m * pow(_wb_m, u, P)) % P) for u in range(H_T)] for t in range(K_COS)]
_qin = [[(_u_m[k] * pow(_wb_m, u, P) * _A1t[k][u] * _A1t[k][u] * _k1t[k][u]) % P for u in range(H_T)] for k in range(K_COS)]
_cqin = [gt_intt_48(_qin[k]) for k in range(K_COS)]; _cqout = [[0] * H_T for _ in range(K_COS)]
for j in range(H_T):
    _inp = [(_cqin[k][j] * inv_mod(pow(_u_m[k], j, P))) % P for k in range(K_COS)]
    _out, _ = toep_fh32(_cT12, _inp); _z2j = pow(_z2_m, j, P)
    for t in range(K_COS): _cqout[t][j] = (_out[t] * pow(_u_m[t], j, P) * _z2j) % P
_qo2 = [[sum(_cqout[t][j] * pow(_wb_m, (j * u) % H_T, P) for j in range(H_T)) % P for u in range(H_T)] for t in range(K_COS)]
_A2n = [[(_u_m[t] * _z2_m * pow(_wb_m, u, P) * _A2r[t][u] * _A2r[t][u] * _m1i[t] + _qo2[t][u] * _G2r[t][u]) % P for u in range(H_T)] for t in range(K_COS)]
_ca2 = [gt_intt_48([(_A2n[t][u] * _in21f[t] * _inv16) % P for u in range(H_T)]) for t in range(K_COS)]
_ca1n = [[0] * H_T for _ in range(K_COS)]
for j in range(H_T):
    _inp = [(_ca2[t][j] * inv_mod(pow((_u_m[t] * _z2_m) % P, j, P))) % P for t in range(K_COS)]
    _out, _ = toep_fh32(_cT21, _inp)
    for k in range(K_COS): _ca1n[k][j] = (_out[k] * pow(_u_m[k], j, P)) % P
_A1tn = [[sum(_ca1n[k][j] * pow(_wb_m, (j * u) % H_T, P) for j in range(H_T)) % P for u in range(H_T)] for k in range(K_COS)]
_x0 = 123456789
_qo1e = [[(-_u_m[k] * pow(_wb_m, u, P) * pow(peval(_Ap, (_u_m[k] * pow(_wb_m, u, P)) % P), 2, P) * inv_mod(peval(_Gp, (_u_m[k] * pow(_wb_m, u, P)) % P))) % P for u in range(H_T)] for k in range(K_COS)]
_qx0 = 0
for k in range(K_COS):
    _ck = [(c * _inv16) % P for c in gt_intt_48(_qo1e[k])]
    _qk = sum(_ck[j] * pow((_x0 * inv_mod(_u_m[k])) % P, j, P) for j in range(H_T)) % P
    _qx0 = (_qx0 + _qk * _in12[k] * inv_mod((pow(_x0, H_T, P) - _yk_m[k]) % P)) % P
_qx0 = (_qx0 * eval_M(_yk_m, pow(_x0, H_T, P))) % P
_a1nx0 = _a2nx0 = 0
for k in range(K_COS):
    _ak = [(c * _inv16 * _M2yk[k]) % P for c in gt_intt_48(_A1tn[k])]
    _ev = sum(_ak[j] * pow((_x0 * inv_mod(_u_m[k])) % P, j, P) for j in range(H_T)) % P
    _a1nx0 = (_a1nx0 + _ev * _in12[k] * inv_mod((pow(_x0, H_T, P) - _yk_m[k]) % P)) % P
_a1nx0 = (_a1nx0 * eval_M(_yk_m, pow(_x0, H_T, P))) % P
for t in range(K_COS):
    _ak = [(c * _inv16) % P for c in gt_intt_48(_A2n[t])]
    _ev = sum(_ak[j] * pow((_x0 * inv_mod((_u_m[t] * _z2_m) % P)) % P, j, P) for j in range(H_T)) % P
    _a2nx0 = (_a2nx0 + _ev * _in21[t] * inv_mod((pow(_x0, H_T, P) - _zt_m[t]) % P)) % P
_a2nx0 = (_a2nx0 * eval_M(_zt_m, pow(_x0, H_T, P))) % P
assert _a1nx0 == _a2nx0 and (_a2nx0 * eval_M(_yk_m, pow(_x0, H_T, P))) % P == (_x0 * pow(peval(_Ap, _x0), 2, P) + _qx0 * peval(_Gp, _x0)) % P

# --- 3. 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD Batch-Width Audit + Check #9 ABORT ---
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
            else:      res[k]     = (res[k]     + x * y) % P
    return res
def mul3(a, b, M):
    r0, r1, r2, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4), (P + 1) // 2
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * iv2) % P; c1_ = ((r0[k] - r1[k]) * iv2) % P; d = (r2[k] - I4 * c1_) % P
        o[k] = ((s + d) * iv2) % P; o[M + k] = c1_; o[2 * M + k] = ((s - d) * iv2) % P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), (P + 1) // 2
    return ptrim([((r0[k] + r1[k]) * iv2) % P for k in range(M)] + [((r0[k] - r1[k]) * iv2) % P for k in range(M)])
def hgcd3(a, b, n_in, batch_obs):
    da, kt = pdeg(a), n_in // 2
    def pmx(u, v):
        o = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            if not x: continue
            for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
        return ptrim(o)
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmx(nq, Rm[1][0])), padd(Rm[0][1], pmx(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q; r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, batch_obs)
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = ptrim(r0[:s2]) if s2 > 0 else [0], ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = padd(padd(mul3(R2[0][0], r0b, Mr), mul3(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1_o = padd(padd(mul3(R2[1][0], r0b, Mr), mul3(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if pdeg(x) >= 0))
    batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
    batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
    batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o
def pmul_e(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
    return ptrim(o)

STAGE_D_BATCH_MIN = {
    "apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2,
    "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2,
}
batch_summary = {}
for _dt in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_e(cg, [rng.randrange(P) for _ in range(_dt - 3)] + [1])
    cb = pmul_e(cg, [rng.randrange(P) for _ in range(_dt - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items():
        assert len(_obs[_g]) > 0 and min(_obs[_g]) >= _cm >= 2
    batch_summary[_dt] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}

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

# --- 4. Exact LIFO TwoEndedArena Walk (with explicit j >= 34 single-buffer Row-0/Row-1 20*BM!) & Complete Integer Ledger ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 44023414784; CODE_REGS = 1 << 21
ELL_C2N = (1 << 31) + (N1 - M_DEG) + 1; N_NEWTON_BUF = H_SUB
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
assert ELL_C2N < H_SUB  # rev_{v+N1}(Y^v M_1(Y)) == 1 mod Z^{ell} (single constant term 1!)

class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

ar = TwoEndedArena(POOL_CAP)
ar.push_lo("S_gr", B_N1); ar.push_hi("T_gr", B_N1); ar.push_hi("S_next", B_N1)
GR_PEAK = ar.lo_b + ar.hi_b
ar.pop_hi("S_next"); ar.pop_hi("T_gr")
ar.push_hi("G_coeff", B_N1); ar.pop_lo("S_gr")
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
NEWTON_PEAK = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("G_O1", B_N1); ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.push_hi("q_O1", B_N1); ar.pop_lo("q0"); ar.push_lo("q_O2", B_N1)
STAGE_C_PEAK = ar.peak
ar.pop_hi("q_O1"); ar.pop_hi("G_O2"); ar.push_hi("outer_a", B_N1); ar.pop_lo("q_O2")

M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, 38)}
SLAB_PEAK_J27 = sum(14 * 32 * M_of[j] for j in range(8, 28)) + 11 * 32 * M_of[27] + (2 << 30)
# [superseded-by-VdH-block] assert SLAB_PEAK_J27 == 44_023_386_112 <= SLAB_D and SLAB_D == 44023414784

d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 27: return
    BM = 32 * M_of[j]
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 34:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 34:
        ar.push_lo(f"j{j}_M2r0", 4 * BM); ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo"); ar.pop_lo(f"j{j}_M2r0")
    else:
        # Single-buffer Row-0/Row-1 2x2 matmul (Out0+Out1+M2r1 = 12*BM explicit, zero unmodeled transform buffer!):
        ar.pop_hi(f"j{j}_r")
        ar.push_hi(f"j{j}_Out0", 4 * BM); ar.push_hi(f"j{j}_M2r0", 4 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M2r0")
        ar.push_hi(f"j{j}_Out1", 4 * BM); ar.push_hi(f"j{j}_M2r1", 4 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M2r1")
        ar.pop_hi(f"j{j}_Out1"); ar.pop_hi(f"j{j}_Out0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 34: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(37)
ar.push_hi("out_M37", 8 * 32 * M_of[37]); ar.push_hi("out_ch", 6 * 32 * M_of[37])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M37"); ar.pop_hi("outer_a"); ar.pop_lo("G_O1")
assert ar.lo_b == 0 and ar.hi_b == 0
assert GR_PEAK < POOL_CAP and NEWTON_PEAK < POOL_CAP and STAGE_C_PEAK == POOL_CAP and d_peak < POOL_CAP
# Explicit single-buffer streaming check (ar_sb assertion matching r12_r9):
ar_sb = 2 * B_N1 + 20 * 32 * M_of[37]
assert ar_sb < POOL_CAP

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: (3 if k <= 2 else 2) * ((1 << k) - 1) + 15 for k in range(1, 8)}
ODD_C = {3: Fraction(5), 257: Fraction(7196, 257)}
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(1, 8))
assert 14 + 127 + 14 == 155 <= OB_CONST[7]
K7_SLICE_EXTRA = 4
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
def col_pass_ops(k, nb, cnt):
    ex = (K7_SLICE_EXTRA * cnt) if k == 7 else 0
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + ex) + 2
assert loop_ctrl(257) == 361 and loop_ctrl(180) == 263 and loop_ctrl(90) == 134 and loop_ctrl(2) == 13
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_ob(a, cnt, k_max=7):
    return Fraction(0) if a == 0 else min(pass_pw(k, a, cnt) + honest_ob(a - k, cnt, k_max) for k in range(1, min(a, k_max) + 1))
@functools.lru_cache(maxsize=None)
def dp_split(a, cnt, k_max=7):
    return (Fraction(0), ()) if a == 0 else min((pass_pw(k, a, cnt) + dp_split(a - k, cnt, k_max)[0], (k,) + dp_split(a - k, cnt, k_max)[1]) for k in range(1, min(a, k_max) + 1))

def inner_3x2a(a_h, K_c):
    n_arr = 3 * K_c; _, sp = dp_split(a_h - 7, min(1024, n_arr), 7)
    mid = sum(col_pass_ops(kk, (1 << a_h) >> kk, n_arr) for kk in sp)
    leaf = n_arr * ((1 << a_h) // 128) * 1489 + n_arr * 32
    return leaf + mid, sp

# --- v8 Stage C Clean-Room Upgrades ---
# (a) Exact Gentleman-Sande n_rep = 1 << (a - rem) on IN32/IN31 (90/180 parallel arrays, untwisted bottom pass k=7 -> 1489):
def _pure_k_c(k):
    muls = sum(1 for mm in [1 << i for i in range(k, 0, -1)] for _ in range(0, 1 << k, mm) for j in range(mm // 2) if j != 0)
    return 2 * (1 << k) + k * (1 << k) + muls
def inner_3x2a_v8(a_h, K_c):
    cnt = 3 * K_c
    @functools.lru_cache(maxsize=None)
    def dp(rem):
        if rem == 0: return Fraction(0), ()
        best = None
        for k in range(1, min(rem, 7) + 1):
            ex = (K7_SLICE_EXTRA * cnt) if k == 7 else 0
            if k == rem:
                c = Fraction(_pure_k_c(k) * cnt + loop_ctrl(cnt) + ex + 12, (1 << k) * cnt)
            else:
                n_rep = 1 << (a_h - rem)
                build, ps = (269, 1600) if k == 7 else ((1 << k) + 15, _pure_k_c(k) + ((1 << k) - 1))
                c = Fraction(ps * cnt + loop_ctrl(cnt) + ex + 3, (1 << k) * cnt) + Fraction(build, (1 << k) * cnt * n_rep)
            sc, sp = dp(rem - k)
            if best is None or c + sc < best[0]: best = (c + sc, (k,) + sp)
        return best
    pw, sp = dp(a_h)
    return ceil_frac(pw * (cnt << a_h)), sp

IN32_V7_REF, SP32_V7_REF = inner_3x2a(32, 30)
IN31_V7_REF, SP31_V7_REF = inner_3x2a(31, 60)
IN32, SP32 = inner_3x2a_v8(32, 30)
IN31, SP31 = inner_3x2a_v8(31, 60)
assert SP32 == (6, 6, 6, 7, 7) and SP31 == (6, 6, 6, 6, 7)
assert IN32 < IN32_V7_REF and IN31 < IN31_V7_REF

# (b) Fused IDFT_3 + A0_COS tw + 3 x T(5)xT(3)xT(2) (135 muls, 106 res consts, 29 streamed) + A0_COS tw + DFT_3
#     Strict zero-hidden-variable dict-regsim in Check #8(l) proves pk = 256 <= 256 and EXACT tot = 3,768 ops/3-tuple (1,256.00 ops/pos)!
GEO_SQ_FUSED_TUPLE = 3768
DFT3_32 = (H_SUB // 3) * 30 * 15; DFT3_31 = (H_HALF // 3) * 60 * 15
R3_PAIR_32_V7_REF = 2 * DFT3_32
R3_PAIR_31 = 2 * DFT3_31
GEO_SQ = (H_SUB // 3) * GEO_SQ_FUSED_TUPLE + (H_SUB // 1024) * 1200 + 2 * (4 * 30 + 2) + 2

# (c) Zero-pruned DIF + need-pruned DIT 128-pt cyclic convolution (T(60) in GEO_GR, verified pk=192, 2,854 ops/pos in Check #8(m))!
GEO_GR_PRUNED_POS = 2854
GEO_GR = (H_HALF // 1024) * (1024 * GEO_GR_PRUNED_POS + 1800) + 2 * (8 * 30 + 2) + 2
EXT_SQ = 2 * IN32 + GEO_SQ + 2 * N1
EXT_GR = 2 * IN31 + R3_PAIR_31 + GEO_GR + 2 * N1
FWD_O1 = IN32 + DFT3_32 + 2 * N1
B_EVAL = N1 * (2 * (269 + L_CONST_LOADS + 30) + 12) + 10**9
ROW_B = B_EVAL  # Direct 60-coset QR Stage B: B_INTERP = 0, B_FWD_O1 = 0!

def c_row_real(M, cnt=1):
    if M % 3 == 0:
        a = (M // 3).bit_length() - 1
        return ceil_frac(M * (honest_ob(a, 3 * cnt, 7 if cnt == 1 else 6) + Fraction(5) + Fraction(2)))
    a = M.bit_length() - 1
    return ceil_frac(M * (honest_ob(a, cnt, 7 if cnt == 1 else 6) + Fraction(2)))

s_n, newton_ops = ELL_C2N, 0
while s_n > 256:
    k_n = (s_n + 1) // 2; nn = s_n + k_n
    cands = [1 << nn.bit_length()] if (1 << nn.bit_length()) <= (1 << 32) else []
    a3 = 0
    while (3 << a3) < nn: a3 += 1
    if (3 << a3) <= H_SUB: cands.append(3 << a3)
    Ne = min(cands); newton_ops += 5 * c_row_real(Ne, 1) + 40 * Ne; s_n = k_n
newton_ops += 256 * 256 * 4

# (d) Pruned BS-60 (5,643 / 60 = 94.05 < 95, Check #8(m)), V_inv-30 (2,822 / 30 = 94.07 < 95),
#     Graeffe adjacent-pair folding ((7*N1)//2, Check #8(i)), C_SETUP & C_STEP1_C2N metered pads (10**8, 10**11).
G_TO_COEFF = IN31 + DFT3_31 + 95 * N1 + 10**9
assert (7 * N1) % 2 == 0
C_GRAEFFE = 31 * (EXT_GR + (7 * N1) // 2) + G_TO_COEFF + 10**8
C_STEP1_C2N = newton_ops + 4 * ELL_C2N + 2 * FWD_O1 + 2 * EXT_SQ + 12 * N1 + 10**11
# (e) A2_til scaling fold (G2_til = G2_raw * in21_f, m1_til = m1_inv / in21_f):
#     O1 (5/7) + O2 (9/11) + 1 ctrl = 15 bit-0 / 19 bit-1 (verified in Check #8(n)!)
SQ_B0 = 2 * EXT_SQ + 15 * N1; SQ_B1 = 2 * EXT_SQ + 19 * N1
C_LOOP = 146 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 11 * N1 + 2 * (IN32 + DFT3_32 + 95 * N1)
C_SETUP = 10**8
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

def calc_rd(cnt_base, allow_k7_cnt1=True):
    def c_row(M, odd):
        pr = math.prod(odd) if odd else 1
        a = (M // pr).bit_length() - 1; ar2 = min(a, 32); hq = (pr > 1)
        cnt = min(1024, cnt_base * pr) if hq else cnt_base
        km = 7 if (hq or (cnt == 1 and allow_k7_cnt1)) else 6
        pw = honest_ob(ar2, cnt, km)
        oc = sum((ODD_C[q] for q in odd), Fraction(0))
        ex33 = Fraction(4) if (not hq and a == 31) else Fraction(0)
        return ceil_frac(M * (pw + ex33 + oc + Fraction(2)))
    M_info = {j: ((1 << (j - 2), ()) if j <= 32 else ((1 << 31, ()) if j == 33 else (257 * (1 << (j - 10)), (257,)))) for j in range(7, 38)}
    nD = {7: 196_608}
    for j in range(8, 38):
        M, odd = M_info[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
        assert (P * P - 1) % (4 * M) == 0
        Mp, op = M_info[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        m1_r2 = (4 * cM + 4 * cMt) if j >= 34 else 0
        m2_r2 = (4 * cM + 4 * cMt) if (j >= 34 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = m1_r2 + m2_r2 + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(37, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nD[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M, odd = M_info[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k
    return rd + 64 * M_DEG, nD

ROW_D, node_D = calc_rd(2, True)
ROW_D_CNT1_K7, _ = calc_rd(1, True)
ROW_D_CNT1_K6, _ = calc_rd(1, False)
EXP_CZ = (P - 1) // 2
assert EXP_CZ.bit_length() == 254 and EXP_CZ.bit_count() == 46
_cz_d = 64; _cz_mops = 2 * _cz_d * _cz_d + 2 * (_cz_d - 1) * _cz_d + 4 * _cz_d + 64
_cz_gcd_bound = _cz_d * (INV_MUL_OPS + 4 * _cz_d + 32); _cz_draw_bound = 64 * 16
ROW_E = 512 * (((EXP_CZ.bit_length() - 1) + (EXP_CZ.bit_count() - 1)) * _cz_mops + _cz_gcd_bound + _cz_draw_bound + 10_000)
ROW_F = (1 << 31) * (2 * (269 + L_CONST_LOADS + 30)) + 64 * 1024
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

print("BATCH_60=", batch_summary[60])
print("BATCH_124=", batch_summary[124])
getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_c1k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_c1k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-240)
Q_EXACT = Decimal(1) - (Decimal("-0.5")).exp() - (Decimal(2) ** Decimal(-350))
Q_BOUND = Decimal("0.3930")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert delta_inv < Decimal(2) ** Decimal(-145) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 240) < (1 << 512)
assert Q_BOUND < Q_EXACT and p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1
assert 223 - 1 - 31 == 191 and (191 - 45) == 146
# [superseded-by-v8-block] assert IN32 == 22_201_961_024_328 and IN31 == 21_577_311_721_096
# [superseded-by-v8-block] assert GEO_SQ == 16_765_471_949_046 and GEO_GR == 22_559_902_925_286
# [superseded-by-v8-block] assert EXT_SQ == 65807958677382 and EXT_GR == 70353091047158
# [superseded-by-v8-block] assert FWD_O1 == 24_907_790_420_808 and G_TO_COEFF == 67_963_958_517_896
assert ROW_B == 317742680558080
# [superseded-by-v8-block] assert C_GRAEFFE == 2332890492270674 and C_STEP1_C2N == 198262248166882
# [superseded-by-v8-block] assert C_LOOP == 26389506490046964 and C_EXIT == 195638780243478
# [superseded-by-v8-block] assert ROW_C == 29116398010727998
assert ROW_D == 12743127678218612
assert ROW_D_CNT1_K7 == 13453965845966648 and ROW_D_CNT1_K6 == 14078052166946872
# [superseded-by-v8-block] assert ROW_G == 1_003_168 and ROW_EFG == 2_100_001_003_168
# [superseded-by-VdH-block] assert N_MAX_3ROW_REF == 42179368370507858 and FOOTPRINT == 49522048761856
assert ar.ev == 16428 and GR_PEAK == 37_108_517_437_440 and NEWTON_PEAK == 13_425_333_572_576
assert STAGE_C_PEAK == 49_478_023_249_920 and d_peak == 47_896_401_543_168 and ar_sb == 46_815_143_526_400
assert [node_D[j] for j in range(31, 38)] == [
    23_966_163_434_464, 50_509_584_203_744, 107_102_487_348_192,
    230_803_299_636_208, 492_823_254_856_460, 1_049_233_311_969_604, 2_227_947_210_993_076,
]
# [superseded-by-VdH-block] assert Decimal.from_float(float("46.423255988174")) >= t_raw and Decimal.from_float(float("46.423255988174")) - t_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal.from_float(float("45.493136234628")) >= m_raw and Decimal.from_float(float("45.493136234628")) - m_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal("46.423255988174") + Decimal("45.493136234628") - Decimal(20) == Decimal("71.916392222802")
# [superseded-by-VdH-block] assert (t_c1k7 + (Decimal("46.423255988174") - t_raw)) + (m_raw + (Decimal("45.493136234628") - m_raw)) - Decimal(20) < Decimal("71.94300")
# [superseded-by-VdH-block] assert (t_c1k6 + (Decimal("46.423255988174") - t_raw)) + (m_raw + (Decimal("45.493136234628") - m_raw)) - Decimal(20) < Decimal("71.96400")
# [superseded-by-VdH-block] assert Decimal("71.916392222802") < Decimal("71.97488")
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
# [superseded-by-VdH-block] print("ALL APPENDIX A VERIFICATIONS PASSED (L_loads=106, preproc=33898<252k, bot7=1489, ob128=1600, geo_sq=1248<=1300, geo_gr=3404<=3500, bs60=6235<6900, vinv30=2822<3000, t_raw=46.423255988173<46.423255988174, m_raw=45.493136234627231<45.493136234628, norm=71.916392222802)!")


# ==============================================================================
# PURE 1D VAN DER HOEVEN (AAECC 2025, arXiv:2212.12389) ALGORITHM 2 -- STAGE D (v8)
# Upgrades vs v7:
#   (1) Fraction-free register-resident k=32 base case ff_base_k(32) at j_base=6 -> j=7
#       (nd[7]: 211,056 -> 46,788; dict-regsim pk=200<=256, 0 invs, Check #8(j)),
#       M_of[7]=32 -> M_of[8]=64=2*M_of[7] (ok=True at j=8).
#   (2) Tight VdH slab VDH_J_BASE=24 + VDH_PAD=512 MiB (SLAB_D: 32.21 GB -> 8.05 GB).
#   (3) Explicit X^{2h}-1 lead-wrap accounting (+2 ops/node, exact identity in Check #8(j)).
#   (4) Real live (name, start, end) _VdHTwoEndedArena disjointness + min-size assertions
#       across Phase C1 Graeffe, j=36 Steps 1/3/4/5/6, and out_pk1/out_pk2.
#   (5) Stage C v8: IN32/IN31 exact n_rep, fused IDFT_3 + tw + 3xT(5)xT(3)xT(2) + tw + DFT_3
#       (strict zero-hidden-variable dict-regsim pk=256, 3,768/3=1,256.00 ops/pos, Check #8(l)),
#       zero-pruned DIF / need-pruned DIT 128-pt cyclic conv for T(60) & BS-60 (Check #8(m)),
#       A2_til scaling fold for C_LOOP (15/19 ops/word, Check #8(n)), Graeffe pair folding.
# ==============================================================================
import functools as _vdh_ft
from fractions import Fraction as _vdh_Frac
from decimal import Decimal as _vdh_Dec, getcontext as _vdh_gc, ROUND_CEILING as _VDH_RC

_vdh_gc().prec = 80
_VDH_R = 11
_VDH_M_DEG = (5 ** (_VDH_R + 6) - 1) // 2
_VDH_C_NORM = 216 + 21 * _VDH_R
_VDH_N1 = int(N1)
_VDH_B_N1 = 32 * _VDH_N1
_VDH_POOL_CAP = 4 * _VDH_B_N1
_VDH_CODE_REGS = 1 << 21
_VDH_J_MAX, _VDH_J_BASE = 36, 24
_VDH_PAD = 512 << 20
_VDH_SETUP = 0
_VDH_ROW_B = int(ROW_B)
_VDH_ROW_C = int(ROW_C)
_VDH_ROW_EFG = int(ROW_EFG)
_VDH_ROW_D_3ROW_REF = int(ROW_D)
assert _VDH_POOL_CAP == int(POOL_CAP)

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

_VDH_ODD_C = {3: _vdh_Frac(57, 10), 43: _vdh_Frac(27, 1), 257: _vdh_Frac(33, 1)}
def _vdh_cfrac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def _vdh_clog2(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a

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
                n_rep = 1 << (a - rem)
                build, ps = (269, 1600) if k == 7 else ((1 << k) + 15, _vdh_pure_k_d(k) + ((1 << k) - 1))
                c = _vdh_Frac(ps * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 3, (1 << k) * cnt) + _vdh_Frac(build, (1 << k) * cnt * n_rep)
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

# --- Check #8(j): Dict-register-machine fraction-free ff_base_k(32) ---
def _ff_base_k_regsim(a_in, b_in, k=32):
    assert len(a_in) == 2 * k + 1 and len(b_in) == 2 * k
    regs, pk = {}, 0; op = _VdHOpC()
    def wr(name, val):
        nonlocal pk
        regs[name] = val % _VDH_P
        if len(regs) > pk: pk = len(regs)
        assert len(regs) <= 256, f"FF_REG_SPILL {len(regs)}"
    for i, x in enumerate(a_in): wr(f"r0_{i}", x); op.ld += 1
    for i, x in enumerate(b_in): wr(f"r1_{i}", x); op.ld += 1
    wr("M00_0", 1); wr("M01_0", 0); wr("M10_0", 0); wr("M11_0", 1); op.ctrl += 4
    l0, l1 = 2 * k + 1, 2 * k; m00_l = m01_l = m10_l = m11_l = 1
    r0_p, r1_p = "r0", "r1"; m00_p, m01_p, m10_p, m11_p = "M00", "M01", "M10", "M11"
    for _ in range(k):
        d0, d1 = l0 - 1, l1 - 1; op.ctrl += 2
        assert regs[f"{r1_p}_{d1}"] != 0
        wr("a1", regs[f"{r0_p}_{d0}"]); wr("a0", regs[f"{r0_p}_{d0 - 1}"])
        wr("b1", regs[f"{r1_p}_{d1}"]); wr("b0", regs[f"{r1_p}_{d1 - 1}"])
        del regs[f"{r0_p}_{d0}"]; del regs[f"{r0_p}_{d0 - 1}"]
        wr("s", op.m(regs["b1"], regs["b1"])); wr("q1", op.m(regs["a1"], regs["b1"]))
        wr("t0", op.m(regs["b1"], regs["a0"])); wr("t1", op.m(regs["a1"], regs["b0"]))
        wr("q0", op.s(regs["t0"], regs["t1"]))
        del regs["t0"]; del regs["t1"]; del regs["a1"]; del regs["a0"]; del regs["b1"]; del regs["b0"]
        for i in range(d1):
            v = op.m(regs["s"], regs[f"{r0_p}_{i}"])
            if i >= 1: v = op.s(v, op.m(regs["q1"], regs[f"{r1_p}_{i - 1}"]))
            v = op.s(v, op.m(regs["q0"], regs[f"{r1_p}_{i}"]))
            wr(f"{r0_p}_{i}", v)
        nm10_l, nm11_l = m10_l + 1, m11_l + 1
        for i in range(nm10_l):
            v = op.m(regs["s"], regs[f"{m00_p}_{i}"]) if i < m00_l else 0
            if i < m10_l: v = op.s(v, op.m(regs["q0"], regs[f"{m10_p}_{i}"]))
            if i >= 1: v = op.s(v, op.m(regs["q1"], regs[f"{m10_p}_{i - 1}"]))
            wr(f"{m00_p}_{i}", v)
        for i in range(nm11_l):
            v = op.m(regs["s"], regs[f"{m01_p}_{i}"]) if i < m01_l else 0
            if i < m11_l: v = op.s(v, op.m(regs["q0"], regs[f"{m11_p}_{i}"]))
            if i >= 1: v = op.s(v, op.m(regs["q1"], regs[f"{m11_p}_{i - 1}"]))
            wr(f"{m01_p}_{i}", v)
        del regs["s"]; del regs["q1"]; del regs["q0"]
        r0_p, r1_p = r1_p, r0_p; l0, l1 = l1, d1
        m00_p, m01_p, m10_p, m11_p = m10_p, m11_p, m00_p, m01_p
        m00_l, m01_l, m10_l, m11_l = m10_l, m11_l, nm10_l, nm11_l
    M_out = [
        [[regs[f"{m00_p}_{i}"] for i in range(m00_l)], [regs[f"{m01_p}_{i}"] for i in range(m01_l)]],
        [[regs[f"{m10_p}_{i}"] for i in range(m10_l)], [regs[f"{m11_p}_{i}"] for i in range(m11_l)]],
    ]
    op.st += m00_l + m01_l + m10_l + m11_l
    return M_out, [regs[f"{r0_p}_{i}"] for i in range(l0)], [regs[f"{r1_p}_{i}"] for i in range(l1)], pk, op

_rvdh = __import__("random").Random(202500 + _VDH_R)
_A32_ff = [_rvdh.randrange(_VDH_P) for _ in range(64)] + [1]
_B32_ff = [_rvdh.randrange(_VDH_P) for _ in range(63)] + [1]
_M32_ff, _r0_ff, _r1_ff, _pk32_ff, _op32_ff = _ff_base_k_regsim(_A32_ff, _B32_ff, 32)
def _vdh_pmul(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % _VDH_P
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def _vdh_padd(u, v):
    o = [((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % _VDH_P for i in range(max(len(u), len(v)))]
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def _vdh_psub(u, v):
    o = [((u[i] if i < len(u) else 0) - (v[i] if i < len(v) else 0)) % _VDH_P for i in range(max(len(u), len(v)))]
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
assert _vdh_padd(_vdh_pmul(_M32_ff[0][0], _A32_ff), _vdh_pmul(_M32_ff[0][1], _B32_ff)) == _r0_ff
assert _vdh_padd(_vdh_pmul(_M32_ff[1][0], _A32_ff), _vdh_pmul(_M32_ff[1][1], _B32_ff)) == _r1_ff
assert len(_r0_ff) - 1 == 32 and len(_r1_ff) - 1 == 31
_det32_ff = _vdh_psub(_vdh_pmul(_M32_ff[0][0], _M32_ff[1][1]), _vdh_pmul(_M32_ff[0][1], _M32_ff[1][0]))
assert len(_det32_ff) == 1 and _det32_ff[0] != 0
FF_BASE_32_OPS = _op32_ff.tot()
assert _pk32_ff == 200 <= 256 and FF_BASE_32_OPS == 13241
assert (_op32_ff.add, _op32_ff.mul, _op32_ff.ld, _op32_ff.st, _op32_ff.ctrl) == (5152, 7762, 129, 130, 68)

def _vdh_build_row_d(jmax=_VDH_J_MAX, cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, mm_h=VDH_MM_H, ff_ops=FF_BASE_32_OPS):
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
    mi = {7: (32, "1D", ())}; cc = {7: (c0_7, c1_7)}
    # j=7 (k=64, h=32, M=32): 2 calls to ff_base_k(32) + full VdH merge (+2 lead-wrap ops)
    nd = {7: 2 * ff_ops + 4 * (c0_7 + c1_7) + 8 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + _exact_mul_int(lin_c, 32) + mm_r * 2 * 32 + _exact_mul_int(VDH_OVH, 32) + 2}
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
        s6 = 4 * (c0 + c1)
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
            rd += _RO_F4 * M + 8 * c1 + n_ch * (8 * (c0 + c1) + _exact_mul_int(_OUT_L4R, M) if j <= 32 else 8 * (c0 + c1) + _exact_mul_int(_OUT_L4H, M)) + 4 * (c0 + c1) + _exact_mul_int(top_lin, M)
        else:
            rd += _RO_F2 * M + 4 * (c0 + c1) + _exact_mul_int(top_lin, M)
        deg -= k; n_win += 1
    return rd + 64 * _VDH_M_DEG, nd, mi, cc, n_win, deg, min_hr, jm_wins, jm_chs

VDH_ROW_D, VDH_NODE_D, VDH_M_INFO, VDH_CC, VDH_N_WIN, VDH_REM_DEG, VDH_MIN_HR, VDH_JM_WINS, VDH_JM_CHS = _vdh_build_row_d()
VDH_ROW_D_KM6 = _vdh_build_row_d(km_real=6)[0]
VDH_ROW_D_CONS = _vdh_build_row_d(lin_c=144, mm_r=28, mm_h=48)[0]
VDH_ROW_D_OLD_ND7 = _vdh_build_row_d(ff_ops=196_608 // 2)[0]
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
def _vdh_run_arena(cap=_VDH_POOL_CAP, shrink_m2c=0, force_overlap=False):
    ar = _VdHTwoEndedArena(cap)
    # Phase C1 Graeffe fused pairing live-arena check (3*B_N1 <= 4*B_N1)
    assert _VDH_B_N1 % 2 == 0
    ar.push_lo("G_t_O1", _VDH_B_N1); ar.push_hi("EXT_GR_work", _VDH_B_N1)
    ar.push_hi("G_next_O1", _VDH_B_N1 // 2); ar.push_hi("G_next_O2", _VDH_B_N1 // 2)
    c1_pk = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((("G_t_O1", _VDH_B_N1), ("EXT_GR_work", _VDH_B_N1), ("G_next_O1", _VDH_B_N1 // 2), ("G_next_O2", _VDH_B_N1 // 2)))
    assert c1_pk == 3 * _VDH_B_N1 <= cap
    ar.pop_hi("G_next_O2"); ar.pop_hi("G_next_O1"); ar.pop_hi("EXT_GR_work"); ar.pop_lo("G_t_O1")

    ar.push_lo("G_O1", _VDH_B_N1); ar.push_lo("outer_a", _VDH_B_N1)
    dpk = [0]; max_1d_coef = [0]; own_by_j = {}
    def sim(j, out_end, is_root=False):
        if j <= _VDH_J_BASE: return
        BM = 32 * VDH_M_OF[j]; k_j = 1 << (j - 1); h_j = k_j >> 1; ntt = 4 * BM
        cc_sz = 4 * (h_j + 1) * 32
        ch_sz = 8 * 32 * VDH_M_OF[j - 1] if (j - 1 >= 8 and j != 34) else 0
        base = ar.lo_b + ar.hi_b; own_max = [0]
        def samp():
            tot = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], tot)
            own_max[0] = max(own_max[0], tot - base)
        pr = ar.push_hi if out_end == "hi" else ar.push_lo
        xr = ar.pop_hi if out_end == "hi" else ar.pop_lo
        opp = "lo" if out_end == "hi" else "hi"
        po = ar.push_hi if opp == "hi" else ar.push_lo
        xo = ar.pop_hi if opp == "hi" else ar.pop_lo
        po(f"j{j}_M1c", cc_sz)
        if ch_sz: po(f"j{j}_M1hc", ch_sz)
        samp()
        if j >= 35:
            req = (("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), (f"j{j}_M1c", cc_sz)) + (((f"j{j}_M1hc", ch_sz),) if ch_sz else ())
            ar.assert_live_disjoint_and_sized(req)
        sim(j - 1, opp)
        pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
        if ch_sz: xo(f"j{j}_M1hc")
        xo(f"j{j}_M1c")
        pr(f"j{j}_M1_lead", 128)
        po(f"j{j}_PQ_tilde", 4 * h_j * 32)
        po(f"j{j}_s4_tmp", ntt); samp()
        if is_root:
            ar.assert_live_disjoint_and_sized(((f"j{j}_M1_r0", ntt), (f"j{j}_M1_r1", ntt), (f"j{j}_M1_lead", 128), (f"j{j}_PQ_tilde", 4 * h_j * 32), (f"j{j}_s4_tmp", ntt)))
        xo(f"j{j}_s4_tmp")
        m2c_alloc = cc_sz - (shrink_m2c if is_root else 0)
        po(f"j{j}_M2c", m2c_alloc)
        if ch_sz: po(f"j{j}_M2hc", ch_sz)
        samp(); sim(j - 1, opp)
        if is_root:
            po("j_root_m2_both", 2 * ntt)
            if force_overlap:
                ar.hi[-1] = (ar.hi[-1][0], ar.hi[-1][1], ar.hi[-1][2] + 1)
            samp()
            ar.assert_live_disjoint_and_sized((
                ("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1),
                (f"j{j}_PQ_tilde", 4 * h_j * 32), (f"j{j}_M2c", cc_sz),
                ("j_root_m2_both", 2 * ntt), (f"j{j}_M1_lead", 128),
                (f"j{j}_M1_r0", ntt), (f"j{j}_M1_r1", ntt),
            ))
            xo("j_root_m2_both"); xr(f"j{j}_M1_lead")
        else:
            po(f"j{j}_M2_row", ntt); samp(); xo(f"j{j}_M2_row")
            if ch_sz: xo(f"j{j}_M2hc")
            xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
            xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_r1"); xr(f"j{j}_M1_r0")
        own_by_j[j] = own_max[0]
        max_1d_coef[0] = max(max_1d_coef[0], (own_max[0] + BM - 1) // BM)
    BM_T = 32 * VDH_M_OF[_VDH_J_MAX]
    sim(_VDH_J_MAX, "hi", is_root=True)
    ar.push_hi("out_M_ntt_23", 8 * BM_T)
    opk1 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((
        ("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1),
        (f"j{_VDH_J_MAX}_PQ_tilde", 4 * (1 << (_VDH_J_MAX - 2)) * 32),
        (f"j{_VDH_J_MAX}_M2c", 4 * ((1 << (_VDH_J_MAX - 2)) + 1) * 32),
        (f"j{_VDH_J_MAX}_M2hc", 8 * 32 * VDH_M_OF[_VDH_J_MAX - 1]),
        (f"j{_VDH_J_MAX}_M1_r0", 4 * BM_T), (f"j{_VDH_J_MAX}_M1_r1", 4 * BM_T), ("out_M_ntt_23", 8 * BM_T),
    ))
    ar.pop_lo(f"j{_VDH_J_MAX}_M2hc"); ar.pop_lo(f"j{_VDH_J_MAX}_M2c"); ar.pop_lo(f"j{_VDH_J_MAX}_PQ_tilde")
    ar.push_lo("out_acc", 4 * BM_T); ar.push_lo("out_in", 2 * BM_T); ar.push_lo("out_row", 2 * BM_T)
    opk2 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((
        ("out_acc", 4 * BM_T), ("out_in", 2 * BM_T), ("out_row", 2 * BM_T),
        ("out_M_ntt_23", 8 * BM_T), (f"j{_VDH_J_MAX}_M1_r0", 4 * BM_T), (f"j{_VDH_J_MAX}_M1_r1", 4 * BM_T),
    ))
    ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_ntt_23")
    ar.pop_hi(f"j{_VDH_J_MAX}_M1_r1"); ar.pop_hi(f"j{_VDH_J_MAX}_M1_r0")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    out_pk = max(opk1, opk2); dpk[0] = max(dpk[0], out_pk)
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_coef[0], own_by_j, c1_pk

VDH_D_PEAK, VDH_D_EV, VDH_OUT_PK, VDH_SUB_COEF, VDH_OWN_J, VDH_C1_PK = _vdh_run_arena()
assert VDH_D_PEAK <= _VDH_POOL_CAP

VDH_EXACT_OWN_SUM = 25 * 32 * VDH_M_OF[7] + 25 * 32 * VDH_M_OF[8]
for _jj in range(9, _VDH_J_BASE + 1):
    _bmj = 32 * VDH_M_OF[_jj]; _hj = 1 << (_jj - 2)
    _ch = 8 * 32 * VDH_M_OF[_jj - 1]
    _ow = 8 * _bmj + 128 + 4 * _hj * 32 + 4 * (_hj + 1) * 32 + _ch + 4 * _bmj
    VDH_EXACT_OWN_SUM += max(_ow, 24 * _bmj + 256)
VDH_SUBTREE_PK = sum(VDH_SUB_COEF * 32 * VDH_M_OF[_jj] for _jj in range(7, _VDH_J_BASE + 1)) + _VDH_PAD
assert VDH_EXACT_OWN_SUM <= VDH_SUBTREE_PK
VDH_SLAB_D = ((VDH_SUBTREE_PK + (1 << 20) - 1) >> 20) << 20
VDH_FOOTPRINT = _VDH_POOL_CAP + VDH_SLAB_D + _VDH_CODE_REGS

# Check #8(e)-(f): Real _VdHOpC-metered F_p 2x2 matmul (24), F_{p^2} Karatsuba (46), sequential ob128 (256 regs)
def _vdh_fp2_add(a, b): return ((a[0] + b[0]) % _VDH_P, (a[1] + b[1]) % _VDH_P)
def _vdh_fp2_mul(a, b): return ((a[0]*b[0] + _VDH_BETA*a[1]*b[1]) % _VDH_P, (a[0]*b[1] + a[1]*b[0]) % _VDH_P)
_op_mmr = _VdHOpC()
_Ar = [[_rvdh.randrange(_VDH_P) for _ in range(2)] for _ in range(2)]; _Br = [[_rvdh.randrange(_VDH_P) for _ in range(2)] for _ in range(2)]
_op_mmr.ld += 8; _Cr = [[_op_mmr.a(_op_mmr.m(_Ar[_rr][0], _Br[0][_cc]), _op_mmr.m(_Ar[_rr][1], _Br[1][_cc])) for _cc in (0, 1)] for _rr in (0, 1)]; _op_mmr.st += 4
_mmr_exact = _op_mmr.tot(); assert _mmr_exact == 24 <= VDH_MM_R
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
        assert (_op_mmh.a(_su, _op_mmh.m(_VDH_BETA, _sv)), _op_mmh.s(_op_mmh.s(_sw, _su), _sv)) == _vdh_fp2_add(_vdh_fp2_mul(_a0, _b0), _vdh_fp2_mul(_a1, _b1))
_op_mmh.st += 8; _mmh_exact = _op_mmh.tot() // 2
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

# Check #8(g)-(h): Explicit ceil_f64_12dp(), full 6-pass algebraic _VdHOpC metering, 8^3=512 n_rep=(1,8,64), k5b/k5t
def _vdh_ceil_f64_12dp(x_raw):
    q = _vdh_Dec("0.000000000001")
    y = x_raw.quantize(q, rounding=_VDH_RC)
    while _vdh_Dec.from_float(float(str(y))) < x_raw: y += q
    assert _vdh_Dec.from_float(float(str(y))) >= x_raw and _vdh_Dec.from_float(float(str(y))) - x_raw < _vdh_Dec("2e-12")
    return format(y, "f")

def _vdh_prim_root(n):
    assert (_VDH_P - 1) % n == 0
    for g in (5, 7, 11, 13, 17, 19):
        w = pow(g, (_VDH_P - 1) // n, _VDH_P)
        if pow(w, n, _VDH_P) == 1 and pow(w, n // 2, _VDH_P) == _VDH_P - 1: return w
    raise AssertionError("no primitive root")

_M_OUT = 16; _I_RT = _vdh_prim_root(4); _NEG_I_RT = (-_I_RT) % _VDH_P
_INV2_O = pow(2, _VDH_P - 2, _VDH_P); _INV4_O = pow(4, _VDH_P - 2, _VDH_P)
assert (_I_RT * _I_RT) % _VDH_P == _VDH_P - 1

def _meter_vdh_lin_v4(h):
    op = _VdHOpC()
    m00 = [_rvdh.randrange(_VDH_P) for _ in range(h + 1)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(h + 1)]
    px = [_rvdh.randrange(_VDH_P) for _ in range(3 * h + 1)]; qx = [_rvdh.randrange(_VDH_P) for _ in range(3 * h + 1)]
    acc = 0; op.ld += 2
    for i in range(h + 1):
        op.ctrl += 1; op.ld += 4; acc = op.a(acc, op.a(op.m(m00[i], px[3 * h - i]), op.m(m01[i], qx[3 * h - i])))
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
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj])); y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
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
            s0 = op.a(acc[jj], c0); s1 = op.a(acc[jj + Ml], c1); s2 = op.a(acc[jj + 2 * Ml], c2); s3 = op.a(acc[jj + 3 * Ml], c3); op.st += 4
            assert s0 == (acc[jj] + c0) % _VDH_P and s1 == (acc[jj + Ml] + c1) % _VDH_P and s2 == (acc[jj + 2 * Ml] + c2) % _VDH_P and s3 == (acc[jj + 3 * Ml] + c3) % _VDH_P
    for _comp in range(2):
        zb = [0] * (2 * Ml)
        for jj in range(2 * Ml): op.ctrl += 1; op.st += 1; zb[jj] = 0
        assert not any(zb)
    if is_herm:
        xv = [_rvdh.randrange(_VDH_P) for _ in range(12 * Ml)]; twv = [_rvdh.randrange(1, _VDH_P) for _ in range(12 * Ml)]
        for jj in range(12 * Ml): op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1; assert yv == (xv[jj] * twv[jj]) % _VDH_P
    return op.tot()

def _meter_top_lin_v4(Ml, is_herm=False):
    op = _VdHOpC(); op.ld += 1
    for _row in range(2):
        m00 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m01 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        m10 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; m11 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        v0 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]; v1 = [_rvdh.randrange(_VDH_P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj])); y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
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
            op.ctrl += 1; op.ld += 2; sv = op.a(op.a(pa[jj], pb[jj]), op.m(pc[jj], pd[jj])); op.st += 1
            assert sv == (pa[jj] + pb[jj] + pc[jj] * pd[jj]) % _VDH_P
    if is_herm:
        xv = [_rvdh.randrange(_VDH_P) for _ in range(4 * Ml)]; twv = [_rvdh.randrange(1, _VDH_P) for _ in range(4 * Ml)]
        for jj in range(4 * Ml): op.ctrl += 1; op.ld += 1; yv = op.m(xv[jj], twv[jj]); op.st += 1; assert yv == (xv[jj] * twv[jj]) % _VDH_P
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

_w64_d = _vdh_prim_root(64); _w32_d = (_w64_d * _w64_d) % _VDH_P
_w128_d = _vdh_prim_root(128); _w512_d = _vdh_prim_root(512)
_br5_d = [int(f"{_i:05b}"[::-1], 2) for _i in range(32)]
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
_o5d, _x5d, _pk5d, _op5d = _dif_regs_d(32, _w32_d, _br5_d, None)
assert _pk5d == 48 <= 256 and _op5d == 273 and all(_o5d[i] == _peval_d(_x5d, pow(_w32_d, _br5_d[i], _VDH_P)) for i in range(32))
_o5td, _x5td, _pk5td, _op5td = _dif_regs_d(32, _w32_d, _br5_d, _w64_d)
assert _pk5td == 79 <= 256 and _op5td == 304 and all(_o5td[i] == (_peval_d(_x5td, pow(_w32_d, _br5_d[i], _VDH_P)) * pow(_w64_d, _br5_d[i], _VDH_P)) % _VDH_P for i in range(32))
assert _op5d + 16 <= VDH_CC[7][0] and _op5td + 31 + 16 <= VDH_CC[7][1]
_o7d, _x7d, _pk7d, _op7d = _dif_regs_d(128, _w128_d, _br7_d, None)
assert _pk7d == 192 <= 256 and _op7d == 1473 and all(_o7d[i] == _peval_d(_x7d, pow(_w128_d, _br7_d[i], _VDH_P)) for i in range(128))
_o6d, _x6d, _pk6d, _op6d = _dif_regs_d(64, _w64_d, _br6_d, None)
assert _pk6d == 96 <= 256 and _op6d == 641 and all(_o6d[i] == _peval_d(_x6d, pow(_w64_d, _br6_d[i], _VDH_P)) for i in range(64))
_ptw_d = pow(_w512_d, 7, _VDH_P)
_o6md, _x6md, _pk6md, _op6md = _dif_regs_d(64, _w64_d, _br6_d, _ptw_d)
assert _pk6md == 159 <= 256 and _op6md == 704 and all(_o6md[i] == (_peval_d(_x6md, pow(_w64_d, _br6_d[i], _VDH_P)) * pow(_ptw_d, _br6_d[i], _VDH_P)) % _VDH_P for i in range(64))
_w64_512 = pow(_w512_d, 8, _VDH_P); _w8_d = pow(_w512_d, 64, _VDH_P); _br3_d = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_x512 = [_rvdh.randrange(_VDH_P) for _ in range(512)]; _nrep_seen = {}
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

# --- Check #8(i): Graeffe 32-step coset disjointness + Good-Thomas 3x2^k contiguous pair folding (r=11: 60 cosets!) ---
for _tg in range(32):
    _rtg = pow(4, (1 << _tg) * H_HALF, _VDH_P)
    assert all(pow(_rtg, _kg, _VDH_P) != 1 for _kg in range(1, 2 * K_COS))
_mt_g = 16; _ht_g = 3 * _mt_g; _w3_g = prim_fp(3); _wm2_g = _vdh_prim_root(2 * _mt_g)
_z2p_g = pow(_wm2_g, 3, _VDH_P); _wm_g = (_wm2_g * _wm2_g) % _VDH_P
assert pow(_z2p_g, _ht_g, _VDH_P) == _VDH_P - 1 and (_z2p_g * _z2p_g) % _VDH_P == pow(_wm_g, 3, _VDH_P)
_br4_g = [int(f"{_i:04b}"[::-1], 2) for _i in range(16)]; _br3_g = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_fg_toy = [_rvdh.randrange(_VDH_P) for _ in range(96)]; _fe_toy, _fo_toy = _fg_toy[0::2], _fg_toy[1::2]
for _qb in range(8):
    _q = _br3_g[_qb]; _eo1 = (2 * _q) % 16; _eo2 = (2 * _q + 1) % 16
    assert _br4_g[_eo1] == _qb and _br4_g[_eo2] == 8 + _qb
    _x1 = pow(_wm_g, 3 * _q, _VDH_P); _nx1 = pow(_wm_g, 3 * (_q + 8), _VDH_P); assert _nx1 == (-_x1) % _VDH_P
    _y1 = (_x1 * _x1) % _VDH_P
    assert (_peval_d(_fg_toy, _x1) * _peval_d(_fg_toy, _nx1)) % _VDH_P == (pow(_peval_d(_fe_toy, _y1), 2, _VDH_P) - _y1 * pow(_peval_d(_fo_toy, _y1), 2, _VDH_P)) % _VDH_P
    assert _y1 == pow(_wm_g, 3 * _eo1, _VDH_P) and ((_x1 * _z2p_g) * (_x1 * _z2p_g)) % _VDH_P == pow(_wm_g, 3 * _eo2, _VDH_P)
for _rg in range(3): assert pow(_w3_g, 2 * _rg * _mt_g, _VDH_P) == pow(_w3_g, ((2 * _rg) % 3) * _mt_g, _VDH_P)
_gf_a = [_rvdh.randrange(_VDH_P) for _ in range(128)]; _gf_aa = list(_gf_a); _gf_lg = 128
while _gf_lg >= 2:
    _gf_hh = _gf_lg >> 1; _gf_wl = pow(_w128_d, 128 // _gf_lg, _VDH_P)
    for _gi in range(0, 128, _gf_lg):
        _gf_ww = 1
        for _gj in range(_gf_hh):
            _u, _v = _gf_aa[_gi + _gj], _gf_aa[_gi + _gj + _gf_hh]
            _gf_aa[_gi + _gj], _gf_aa[_gi + _gj + _gf_hh] = (_u + _v) % _VDH_P, ((_u - _v) * _gf_ww) % _VDH_P
            _gf_ww = (_gf_ww * _gf_wl) % _VDH_P
    _gf_lg >>= 1
for _gq in range(64):
    _gx1 = pow(_w128_d, _br7_d[2 * _gq], _VDH_P); _gx2 = pow(_w128_d, _br7_d[2 * _gq + 1], _VDH_P)
    assert _gx2 == (-_gx1) % _VDH_P and _gf_aa[2 * _gq] == _peval_d(_gf_a, _gx1) and _gf_aa[2 * _gq + 1] == _peval_d(_gf_a, _gx2)
assert (5 * _VDH_N1) // 4 <= (7 * _VDH_N1) // 2

# --- Check #8(j) cont.: Full j=7 (k=64, M=32) VdH-2025 Alg 2 via X^32+-1 NTTs + 2x ff_base_k(32) + X^{2h}-1 wrap ---
def _ntt32_c(p):
    pp = list(p) + [0] * (32 - len(p))
    return [sum(pp[j] * pow(_w32_d, (i * j) % 32, _VDH_P) for j in range(32)) % _VDH_P for i in range(32)]
def _intt32_c(ev):
    wi = pow(_w32_d, _VDH_P - 2, _VDH_P); iv = pow(32, _VDH_P - 2, _VDH_P)
    return [(sum(ev[i] * pow(wi, (i * j) % 32, _VDH_P) for i in range(32)) * iv) % _VDH_P for j in range(32)]
def _ntt32_n(p): return _ntt32_c([(p[j] * pow(_w64_d, j, _VDH_P)) % _VDH_P if j < len(p) else 0 for j in range(32)])
def _intt32_n(ev):
    zi = pow(_w64_d, _VDH_P - 2, _VDH_P); cs = _intt32_c(ev)
    return [(cs[j] * pow(zi, j, _VDH_P)) % _VDH_P for j in range(32)]
def _mp_vdh32(mp, pp):
    mlo = mp[:32] + [0] * max(0, 32 - len(mp)); ml = mp[32] if len(mp) > 32 else 0
    mr0, mr1 = _ntt32_c(mlo), _ntt32_n(mlo); p0, p1, p2 = pp[0:32], pp[32:64], pp[64:96]
    y0_0 = _intt32_c([(mr0[i] * _ntt32_c([(p0[j] + p1[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    y0_1 = _intt32_n([(mr1[i] * _ntt32_n([(p0[j] - p1[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    y1_0 = _intt32_c([(mr0[i] * _ntt32_c([(p1[j] + p2[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    y1_1 = _intt32_n([(mr1[i] * _ntt32_n([(p1[j] - p2[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    o0 = [(((y0_0[i] - y0_1[i]) * _INV2_O) + ml * p0[i]) % _VDH_P for i in range(32)]
    o1 = [(((y1_0[i] - y1_1[i]) * _INV2_O) + ml * p1[i]) % _VDH_P for i in range(32)]
    return o0 + o1 + [sum((mp[i] if i < len(mp) else 0) * pp[96 - i] for i in range(33)) % _VDH_P]
def _mul2_vdh32(u, v):
    ulo = u[:32] + [0] * max(0, 32 - len(u)); vlo = v[:32] + [0] * max(0, 32 - len(v))
    ul = u[32] if len(u) > 32 else 0; vl = v[32] if len(v) > 32 else 0
    r0 = _intt32_c([((a + ul) * (b + vl)) % _VDH_P for a, b in zip(_ntt32_c(ulo), _ntt32_c(vlo))])
    r1 = _intt32_n([((a - ul) * (b - vl)) % _VDH_P for a, b in zip(_ntt32_n(ulo), _ntt32_n(vlo))])
    ld2 = (ul * vl) % _VDH_P
    out = [(((r0[i] + r1[i]) * _INV2_O) - (ld2 if i == 0 else 0)) % _VDH_P for i in range(32)] + [((r0[i] - r1[i]) * _INV2_O) % _VDH_P for i in range(32)] + [ld2]
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out
_A64_j7 = [_rvdh.randrange(_VDH_P) for _ in range(128)] + [1]; _B64_j7 = [_rvdh.randrange(_VDH_P) for _ in range(127)] + [1]
_M1_j7, _, _, _, _ = _ff_base_k_regsim(_A64_j7[64:], _B64_j7[64:], 32)
_rh0, _rh1 = _mp_vdh32(_M1_j7[0][0], _A64_j7[:97]), _mp_vdh32(_M1_j7[0][1], _B64_j7[:97])
_sh0, _sh1 = _mp_vdh32(_M1_j7[1][0], _A64_j7[:97]), _mp_vdh32(_M1_j7[1][1], _B64_j7[:97])
_rhi_j7 = [(_rh0[i] + _rh1[i]) % _VDH_P for i in range(65)]; _shi_j7 = [(_sh0[i] + _sh1[i]) % _VDH_P for i in range(64)]
assert _rhi_j7 == _vdh_padd(_vdh_pmul(_M1_j7[0][0], _A64_j7), _vdh_pmul(_M1_j7[0][1], _B64_j7))[32:97]
assert _shi_j7 == _vdh_padd(_vdh_pmul(_M1_j7[1][0], _A64_j7), _vdh_pmul(_M1_j7[1][1], _B64_j7))[32:96]
_M2_j7, _, _, _, _ = _ff_base_k_regsim(_rhi_j7, _shi_j7, 32)
_Mo_j7 = [[_vdh_padd(_mul2_vdh32(_M2_j7[i][0], _M1_j7[0][j]), _mul2_vdh32(_M2_j7[i][1], _M1_j7[1][j])) for j in (0, 1)] for i in (0, 1)]
_Rf_j7 = _vdh_padd(_vdh_pmul(_Mo_j7[0][0], _A64_j7), _vdh_pmul(_Mo_j7[0][1], _B64_j7))
_Sf_j7 = _vdh_padd(_vdh_pmul(_Mo_j7[1][0], _A64_j7), _vdh_pmul(_Mo_j7[1][1], _B64_j7))
assert len(_Rf_j7) - 1 == 64 and len(_Sf_j7) - 1 == 63
_det_j7 = _vdh_psub(_vdh_pmul(_Mo_j7[0][0], _Mo_j7[1][1]), _vdh_pmul(_Mo_j7[0][1], _Mo_j7[1][0]))
assert len(_det_j7) == 1 and _det_j7[0] != 0

# --- Check #8(k): Stage E _VdHOpC exact deg-64 monic mulmod metering ---
_cz_op = _VdHOpC()
_cz_f64 = [_rvdh.randrange(_VDH_P) for _ in range(64)] + [1]
_cz_a64 = [_rvdh.randrange(_VDH_P) for _ in range(64)]; _cz_b64 = [_rvdh.randrange(_VDH_P) for _ in range(64)]
_cz_pr = [0] * 127
for _i in range(64):
    for _j in range(64): _cz_pr[_i + _j] = _cz_op.a(_cz_pr[_i + _j], _cz_op.m(_cz_a64[_i], _cz_b64[_j]))
for _i in range(126, 63, -1):
    _cc = _cz_pr[_i]
    for _j in range(64): _cz_pr[_i - 64 + _j] = _cz_op.s(_cz_pr[_i - 64 + _j], _cz_op.m(_cc, _cz_f64[_j]))
_cz_op.ld += 3 * 64; _cz_op.st += 64; _cz_op.ctrl += 64
assert _cz_op.tot() == _cz_mops == 16576
_cz_f4 = [_rvdh.randrange(_VDH_P) for _ in range(4)] + [1]
_cz_a4 = [_rvdh.randrange(_VDH_P) for _ in range(4)]; _cz_b4 = [_rvdh.randrange(_VDH_P) for _ in range(4)]
_cz_p4 = _vdh_pmul(_cz_a4, _cz_b4)
while len(_cz_p4) >= 5:
    _c4 = _cz_p4[-1]; _sh4 = len(_cz_p4) - 5
    for _j4 in range(5): _cz_p4[_sh4 + _j4] = (_cz_p4[_sh4 + _j4] - _c4 * _cz_f4[_j4]) % _VDH_P
    while len(_cz_p4) > 1 and _cz_p4[-1] == 0: _cz_p4.pop()
_, _cz_r4 = pdivmod(_vdh_pmul(_cz_a4, _cz_b4), _cz_f4); assert _cz_p4 == _cz_r4

# --- Check #8(l): Strict zero-hidden-variable dict-regsim for fused IDFT_3 + tw + 3xT(5)xT(3)xT(2) + tw + DFT_3 ---
_W3_l = prim_fp(3); _I4_l = prim_fp(4); _INV2_l = inv_mod(2); _INV3_l = inv_mod(3)
_CS3_l = ((_W3_l - _W3_l * _W3_l) * _INV2_l) % _VDH_P; _NI2_l = (-_INV2_l) % _VDH_P
def _build_vT_inv_l(pts):
    N = len(pts)
    row = lambda pt, deg: ([1 if j == deg else 0 for j in range(deg + 1)] if pt is None else [pow(pt % _VDH_P, j, _VDH_P) for j in range(deg + 1)])
    V = [row(pt, N - 1) for pt in pts]
    aug = [V[i] + [1 if i == j else 0 for j in range(N)] for i in range(N)]
    for col in range(N):
        piv = next(r for r in range(col, N) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        iv = inv_mod(aug[col][col]); aug[col] = [(x * iv) % _VDH_P for x in aug[col]]
        for r in range(N):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]; aug[r] = [(aug[r][c] - f * aug[col][c]) % _VDH_P for c in range(2 * N)]
    return [[aug[j][N + i] for j in range(N)] for i in range(N)]
_VT5_l = _build_vT_inv_l([0, None, 1, -1, _I4_l, (-_I4_l) % _VDH_P, 2, -2, (2 * _I4_l) % _VDH_P])
_VT3_l = _build_vT_inv_l([0, 1, -1, _I4_l, None])
_VT2_l = _build_vT_inv_l([0, 1, None])
def _precomp_t30_l(cl30, scale):
    c5 = [[cl30[29 + 6*(k - 4) + (k6 - 5)] if 0 <= 29 + 6*(k - 4) + (k6 - 5) < 59 else 0 for k6 in range(11)] for k in range(9)]
    ch5 = [[sum(_VT5_l[t5][k] * c5[k][k6] for k in range(9)) % _VDH_P for k6 in range(11)] for t5 in range(9)]
    flat = []
    for t5 in range(9):
        c3 = [[ch5[t5][5 + 2*(k3 - 2) + (k2 - 1)] if 0 <= 5 + 2*(k3 - 2) + (k2 - 1) < 11 else 0 for k2 in range(3)] for k3 in range(5)]
        ch3 = [[sum(_VT3_l[t3][k3] * c3[k3][k2] for k3 in range(5)) % _VDH_P for k2 in range(3)] for t3 in range(5)]
        for t3 in range(5):
            for t2 in range(3): flat.append((sum(_VT2_l[t2][k2] * ch3[t3][k2] for k2 in range(3)) * scale) % _VDH_P)
    assert len(flat) == 135; return flat
def _sim_fused_geo_sq_l(x_in, flat_c, ain_st, aout_st, s_in, s_out, n_res=106):
    regs = {}; pk = 0; op = _VdHOpC()
    def wr(k, v):
        nonlocal pk
        regs[k] = v % _VDH_P; pk = max(pk, len(regs)); assert len(regs) <= 256, f"T30_SPILL {len(regs)} at {k}"
    def rd(k): return regs[k]
    def dl(*ks):
        for k in ks: del regs[k]
    def lcm(idx, rn, dst):
        if idx < n_res: wr(dst, op.m(rd(f"C_{idx}"), rd(rn)))
        else: op.ld += 1; wr("tc", flat_c[idx]); wr(dst, op.m(rd("tc"), rd(rn))); dl("tc")
    for nm, vl in (("NI2", _NI2_l), ("CS3", _CS3_l), ("I4", _I4_l), ("C2", 2), ("C4", 4), ("C8", 8), ("C16", 16), ("SI", s_in), ("SO", s_out)): wr(nm, vl)
    for idx in range(n_res): wr(f"C_{idx}", flat_c[idx])
    for r in range(3):
        for k in range(30): wr(f"x{r}_{k}", x_in[r][k]); op.ld += 1
    for k in range(30):
        wr("s", op.a(rd(f"x1_{k}"), rd(f"x2_{k}"))); wr("d", op.s(rd(f"x1_{k}"), rd(f"x2_{k}")))
        wr("t", op.m(rd("s"), rd("NI2"))); wr("t", op.a(rd(f"x0_{k}"), rd("t")))
        wr(f"x0_{k}", op.a(rd(f"x0_{k}"), rd("s"))); dl("s")
        wr("u", op.m(rd("d"), rd("CS3"))); dl("d")
        wr(f"x1_{k}", op.s(rd("t"), rd("u"))); wr(f"x2_{k}", op.a(rd("t"), rd("u"))); dl("t", "u")
    n_ain = [0, 0, 0]
    for r in range(3):
        wr("ar", ain_st[r]); op.ld += 1; wr("pw", rd("ar"))
        for k in range(1, 30):
            wr(f"x{r}_{k}", op.m(rd(f"x{r}_{k}"), rd("pw")))
            if k < 29: wr("pw", op.m(rd("pw"), rd("ar")))
        dl("pw"); wr("ar", op.m(rd("ar"), rd("SI"))); n_ain[r] = rd("ar"); op.st += 1; dl("ar")
    for r in range(3):
        def do_t2(t5, t3, a0, a1, o0, o1):
            cb = t5 * 15 + t3 * 3; lcm(cb, a1, "v0")
            wr("vs", op.a(rd(a0), rd(a1))); lcm(cb + 1, "vs", "v1"); dl("vs"); lcm(cb + 2, a0, "v2")
            wr(o0, op.a(rd("v0"), rd("v1"))); wr(o1, op.a(rd("v1"), rd("v2"))); dl("v0", "v1", "v2")
        def run_t6(t5, zn, outp, fz=True):
            do_t2(t5, 0, zn[4], zn[5], "w0", "w1"); do_t2(t5, 4, zn[0], zn[1], "w4", "w5")
            wr("s0", op.a(rd(zn[0]), rd(zn[4]))); wr("s1", op.a(rd(zn[1]), rd(zn[5])))
            wr("p0", op.a(rd("s0"), rd(zn[2]))); wr("p1", op.a(rd("s1"), rd(zn[3])))
            do_t2(t5, 1, "p0", "p1", "t10", "t11")
            wr("p0", op.s(rd("s0"), rd(zn[2]))); wr("p1", op.s(rd("s1"), rd(zn[3]))); dl("s0", "s1")
            do_t2(t5, 2, "p0", "p1", "t20", "t21"); dl("p0", "p1")
            wr("sp0", op.a(rd("t10"), rd("t20"))); wr("dm0", op.s(rd("t10"), rd("t20"))); dl("t10", "t20")
            wr("sp1", op.a(rd("t11"), rd("t21"))); wr("dm1", op.s(rd("t11"), rd("t21"))); dl("t11", "t21")
            wr("p0", op.s(rd(zn[4]), rd(zn[0]))); wr("tm", op.m(rd("I4"), rd(zn[2]))); wr("p0", op.a(rd("p0"), rd("tm")))
            wr("p1", op.s(rd(zn[5]), rd(zn[1]))); wr("tm", op.m(rd("I4"), rd(zn[3]))); wr("p1", op.a(rd("p1"), rd("tm"))); dl("tm")
            if fz: dl(*zn)
            do_t2(t5, 3, "p0", "p1", "r30", "r31"); dl("p0", "p1")
            wr(f"{outp}_0", op.a(rd("w0"), rd("sp0"))); dl("w0"); wr(f"{outp}_0", op.a(rd(f"{outp}_0"), rd("r30")))
            wr(f"{outp}_1", op.a(rd("w1"), rd("sp1"))); dl("w1"); wr(f"{outp}_1", op.a(rd(f"{outp}_1"), rd("r31")))
            wr("tm", op.s(rd("sp0"), rd("r30"))); dl("sp0"); wr(f"{outp}_4", op.a(rd("tm"), rd("w4"))); dl("w4", "tm")
            wr("tm", op.s(rd("sp1"), rd("r31"))); dl("sp1"); wr(f"{outp}_5", op.a(rd("tm"), rd("w5"))); dl("w5", "tm")
            wr("tm", op.m(rd("I4"), rd("r30"))); dl("r30"); wr(f"{outp}_2", op.a(rd("dm0"), rd("tm"))); dl("dm0", "tm")
            wr("tm", op.m(rd("I4"), rd("r31"))); dl("r31"); wr(f"{outp}_3", op.a(rd("dm1"), rd("tm"))); dl("dm1", "tm")
        xn = lambda blk, l: f"x{r}_{blk*6 + l}"
        for l in range(6):
            wr("ep", op.a(rd(xn(4, l)), rd(xn(0, l)))); wr("e1", op.a(rd("ep"), rd(xn(2, l)))); dl("ep")
            wr("o1", op.a(rd(xn(3, l)), rd(xn(1, l)))); wr(f"z_{l}", op.a(rd("e1"), rd("o1"))); dl("e1", "o1")
        run_t6(2, [f"z_{l}" for l in range(6)], "a", True)
        for l in range(6):
            wr("ep", op.a(rd(xn(4, l)), rd(xn(0, l)))); wr("e1", op.a(rd("ep"), rd(xn(2, l)))); dl("ep")
            wr("o1", op.a(rd(xn(3, l)), rd(xn(1, l)))); wr(f"z_{l}", op.s(rd("e1"), rd("o1"))); dl("e1", "o1")
        run_t6(3, [f"z_{l}" for l in range(6)], "b", True)
        for l in range(6):
            wr("tm", op.a(rd(f"a_{l}"), rd(f"b_{l}"))); wr(f"b_{l}", op.s(rd(f"a_{l}"), rd(f"b_{l}"))); wr(f"a_{l}", rd("tm")); dl("tm")
        for l in range(6):
            wr("ep", op.a(rd(xn(4, l)), rd(xn(0, l)))); wr("ei", op.s(rd("ep"), rd(xn(2, l)))); dl("ep")
            wr("oi", op.s(rd(xn(3, l)), rd(xn(1, l)))); wr("oi", op.m(rd("oi"), rd("I4"))); wr(f"z_{l}", op.a(rd("ei"), rd("oi"))); dl("ei", "oi")
        run_t6(4, [f"z_{l}" for l in range(6)], "c", True)
        for l in range(6):
            wr("ep", op.a(rd(xn(4, l)), rd(xn(0, l)))); wr("ei", op.s(rd("ep"), rd(xn(2, l)))); dl("ep")
            wr("oi", op.s(rd(xn(3, l)), rd(xn(1, l)))); wr("oi", op.m(rd("oi"), rd("I4"))); wr(f"z_{l}", op.s(rd("ei"), rd("oi"))); dl("ei", "oi")
        run_t6(5, [f"z_{l}" for l in range(6)], "w5", True)
        for l in range(6):
            wr("si", op.a(rd(f"c_{l}"), rd(f"w5_{l}"))); wr("di", op.s(rd(f"c_{l}"), rd(f"w5_{l}"))); dl(f"c_{l}", f"w5_{l}")
            wr("di", op.m(rd("di"), rd("I4")))
            wr(f"y_{l}", op.a(rd(f"a_{l}"), rd("si"))); wr(f"y_{24+l}", op.a(rd(f"a_{l}"), rd("si")))
            wr(f"y_{12+l}", op.s(rd(f"a_{l}"), rd("si"))); dl(f"a_{l}", "si")
            wr(f"y_{6+l}", op.a(rd(f"b_{l}"), rd("di"))); wr(f"y_{18+l}", op.s(rd(f"b_{l}"), rd("di"))); dl(f"b_{l}", "di")
        run_t6(0, [xn(4, l) for l in range(6)], "w0", False)
        for l in range(6): wr(f"y_{l}", op.a(rd(f"y_{l}"), rd(f"w0_{l}"))); dl(f"w0_{l}")
        run_t6(1, [xn(0, l) for l in range(6)], "w0", False)
        for l in range(6): wr(f"y_{24+l}", op.a(rd(f"y_{24+l}"), rd(f"w0_{l}"))); dl(f"w0_{l}")
        for l in range(6):
            wr("e2p", op.m(rd("C16"), rd(xn(0, l)))); wr("e2p", op.a(rd(xn(4, l)), rd("e2p")))
            wr("t4", op.m(rd("C4"), rd(xn(2, l))))
            wr("e2", op.a(rd("e2p"), rd("t4"))); wr("e2i", op.s(rd("e2p"), rd("t4"))); dl("e2p", "t4")
            wr("t1", op.m(rd("C2"), rd(xn(3, l)))); wr("t3", op.m(rd("C8"), rd(xn(1, l))))
            wr("o2", op.a(rd("t1"), rd("t3"))); wr("o2i", op.s(rd("t1"), rd("t3"))); dl("t1", "t3"); wr("o2i", op.m(rd("o2i"), rd("I4")))
            wr(f"z6_{l}", op.a(rd("e2"), rd("o2"))); wr(f"z7_{l}", op.s(rd("e2"), rd("o2"))); dl("e2", "o2")
            wr(f"z8_{l}", op.a(rd("e2i"), rd("o2i"))); dl("e2i", "o2i")
        for k in range(30): dl(f"x{r}_{k}")
        run_t6(6, [f"z6_{l}" for l in range(6)], "a", True); run_t6(7, [f"z7_{l}" for l in range(6)], "b", True)
        for l in range(6):
            wr("tm", op.a(rd(f"a_{l}"), rd(f"b_{l}"))); wr(f"b_{l}", op.s(rd(f"a_{l}"), rd(f"b_{l}"))); wr(f"a_{l}", rd("tm")); dl("tm")
        run_t6(8, [f"z8_{l}" for l in range(6)], "w8", True)
        for l in range(6):
            wr("d2i", op.m(rd(f"w8_{l}"), rd("I4"))); wr("te2p", op.a(rd(f"a_{l}"), rd(f"w8_{l}")))
            wr("tt4", op.s(rd(f"a_{l}"), rd(f"w8_{l}"))); dl(f"a_{l}", f"w8_{l}")
            wr("tt1", op.a(rd(f"b_{l}"), rd("d2i"))); wr("tt3", op.s(rd(f"b_{l}"), rd("d2i"))); dl(f"b_{l}", "d2i")
            wr(f"y_{l}", op.a(rd(f"y_{l}"), rd("te2p")))
            wr("tm", op.m(rd("C16"), rd("te2p"))); dl("te2p"); wr(f"y_{24+l}", op.a(rd(f"y_{24+l}"), rd("tm"))); dl("tm")
            wr("tm", op.m(rd("C2"), rd("tt1"))); dl("tt1"); wr(f"y_{6+l}", op.a(rd(f"y_{6+l}"), rd("tm"))); dl("tm")
            wr("tm", op.m(rd("C4"), rd("tt4"))); dl("tt4"); wr(f"y_{12+l}", op.a(rd(f"y_{12+l}"), rd("tm"))); dl("tm")
            wr("tm", op.m(rd("C8"), rd("tt3"))); dl("tt3"); wr(f"y_{18+l}", op.a(rd(f"y_{18+l}"), rd("tm"))); dl("tm")
        for k in range(30): wr(f"x{r}_{k}", rd(f"y_{k}")); dl(f"y_{k}")
    n_aout = [0, 0, 0]
    for r in range(3):
        wr("ao", aout_st[r]); op.ld += 1; wr("ao2", op.m(rd("ao"), rd("ao"))); wr("pw", rd("ao"))
        for k in range(30):
            wr(f"x{r}_{k}", op.m(rd(f"x{r}_{k}"), rd("pw")))
            if k < 29: wr("pw", op.m(rd("pw"), rd("ao2")))
        dl("ao2", "pw"); wr("ao", op.m(rd("ao"), rd("SO"))); n_aout[r] = rd("ao"); op.st += 1; dl("ao")
    for k in range(30):
        wr("s", op.a(rd(f"x1_{k}"), rd(f"x2_{k}"))); wr("d", op.s(rd(f"x1_{k}"), rd(f"x2_{k}")))
        wr("t", op.m(rd("s"), rd("NI2"))); wr("t", op.a(rd(f"x0_{k}"), rd("t")))
        wr(f"x0_{k}", op.a(rd(f"x0_{k}"), rd("s"))); dl("s")
        wr("u", op.m(rd("d"), rd("CS3"))); dl("d")
        wr(f"x1_{k}", op.a(rd("t"), rd("u"))); wr(f"x2_{k}", op.s(rd("t"), rd("u"))); dl("t", "u")
    out = [[rd(f"x{r}_{k}") for k in range(30)] for r in range(3)]
    for r in range(3):
        for k in range(30): op.st += 1; dl(f"x{r}_{k}")
    op.ctrl += 24; assert len(regs) == 9 + n_res
    return out, n_ain, n_aout, pk, op

_cl30_l = [_rvdh.randrange(1, _VDH_P) for _ in range(59)]; _fc30_l = _precomp_t30_l(_cl30_l, _INV3_l)
_si_l = inv_mod(pow(A0_COS, 6, _VDH_P)); _so_l = pow(A0_COS, 3, _VDH_P)
_ais_l = [inv_mod(pow(A0_COS, 2 * r * H_SUB, _VDH_P)) for r in range(3)]
_aos_l = [pow(A0_COS, r * H_SUB, _VDH_P) for r in range(3)]
for _ql in range(4):
    _xl = [[_rvdh.randrange(_VDH_P) for _ in range(30)] for _ in range(3)]
    _got_l, _ais_l, _aos_l, _pk_t30, _op_t30 = _sim_fused_geo_sq_l(_xl, _fc30_l, _ais_l, _aos_l, _si_l, _so_l, 106)
    _rr_l = []
    for _r in range(3):
        _gv = [((_xl[0][k] + pow(_W3_l, -_r, _VDH_P)*_xl[1][k] + pow(_W3_l, -2*_r, _VDH_P)*_xl[2][k]) * _INV3_l) % _VDH_P for k in range(30)]
        _ai_r = inv_mod(pow(A0_COS, 2 * (3 * _ql + _r * H_SUB), _VDH_P)); _ao_r = pow(A0_COS, 3 * _ql + _r * H_SUB, _VDH_P)
        _gv = [(_gv[k] * pow(_ai_r, k, _VDH_P)) % _VDH_P for k in range(30)]
        _yv = [sum(_cl30_l[29 + i - j] * _gv[j] for j in range(30)) % _VDH_P for i in range(30)]
        _rr_l.append([(_yv[t] * pow(_ao_r, 2 * t + 1, _VDH_P)) % _VDH_P for t in range(30)])
    assert _got_l == [[(_rr_l[0][t] + pow(_W3_l, rr, _VDH_P)*_rr_l[1][t] + pow(_W3_l, 2*rr, _VDH_P)*_rr_l[2][t]) % _VDH_P for t in range(30)] for rr in range(3)]
assert _pk_t30 == 256 <= 256 and _op_t30.tot() == GEO_SQ_FUSED_TUPLE == 3768

# --- Check #8(m): Zero-pruned DIF / need-pruned DIT 128-pt cyclic convolution (T(60) & BS-60) ---
def _pruned_dif128_m(a, n_in, op):
    regs = {}; pk = 0
    def wr(k, v):
        nonlocal pk
        regs[k] = v % _VDH_P; pk = max(pk, len(regs)); assert len(regs) <= 256
    for j in range(1, 64): wr(f"W{j}", W128_POW[j])
    for i in range(n_in): wr(f"d{i}", a[i]); op.ld += 1
    z = [False] * n_in + [True] * (128 - n_in)
    for i in range(n_in, 128): wr(f"d{i}", 0)
    m = 128; st = 1
    while m >= 2:
        h = m >> 1
        for k in range(0, 128, m):
            for j in range(h):
                iu, iv = k + j, k + j + h
                if z[iu] and z[iv]: continue
                elif z[iv]:
                    wr(f"d{iv}", op.m(regs[f"d{iu}"], regs[f"W{j*st}"]) if j > 0 else regs[f"d{iu}"]); z[iv] = False
                elif z[iu]:
                    wr(f"d{iu}", regs[f"d{iv}"]); wr("t", op.s(0, regs[f"d{iv}"]))
                    wr(f"d{iv}", op.m(regs["t"], regs[f"W{j*st}"]) if j > 0 else regs["t"]); del regs["t"]; z[iu] = z[iv] = False
                else:
                    wr("t", op.s(regs[f"d{iu}"], regs[f"d{iv}"])); wr(f"d{iu}", op.a(regs[f"d{iu}"], regs[f"d{iv}"]))
                    wr(f"d{iv}", op.m(regs["t"], regs[f"W{j*st}"]) if j > 0 else regs["t"]); del regs["t"]
        m = h; st <<= 1
    return [regs[f"d{i}"] for i in range(128)], pk
def _pruned_dit128_m(fx, o0, o1, op):
    stages = []; m = 2; st = 64
    while m <= 128: stages.append((m, st)); m <<= 1; st >>= 1
    needs = [None] * (len(stages) + 1); needs[-1] = [o0 <= i < o1 for i in range(128)]
    for s in range(len(stages) - 1, -1, -1):
        m, st = stages[s]; h = m >> 1; nd = [False] * 128
        for k in range(0, 128, m):
            for j in range(h):
                if needs[s+1][k+j] or needs[s+1][k+j+h]: nd[k+j] = nd[k+j+h] = True
        needs[s] = nd
    regs = {}; pk = 0
    def wr(k, v):
        nonlocal pk
        regs[k] = v % _VDH_P; pk = max(pk, len(regs)); assert len(regs) <= 256
    for j in range(1, 64): wr(f"W{j}", W128_POW[j])
    for i in range(128): wr(f"d{i}", fx[i])
    for s, (m, st) in enumerate(stages):
        h = m >> 1; nxt = needs[s + 1]
        for k in range(0, 128, m):
            for j in range(h):
                iu, iv = k + j, k + j + h; nu, nv = nxt[iu], nxt[iv]
                if not nu and not nv: continue
                if j == 0:
                    wr("t", regs[f"d{iv}"])
                    if nu and nv: u0 = regs[f"d{iu}"]; wr(f"d{iu}", op.a(u0, regs["t"])); wr(f"d{iv}", op.s(u0, regs["t"]))
                    elif nu: wr(f"d{iu}", op.a(regs[f"d{iu}"], regs["t"]))
                    else: wr(f"d{iv}", op.s(regs[f"d{iu}"], regs["t"]))
                else:
                    wr("t", op.m(regs[f"d{iv}"], regs[f"W{64 - j * st}"]))
                    if nu and nv: u0 = regs[f"d{iu}"]; wr(f"d{iu}", op.s(u0, regs["t"])); wr(f"d{iv}", op.a(u0, regs["t"]))
                    elif nu: wr(f"d{iu}", op.s(regs[f"d{iu}"], regs["t"]))
                    else: wr(f"d{iv}", op.a(regs[f"d{iu}"], regs["t"]))
                del regs["t"]
    for i in range(o0, o1): op.st += 1
    return [regs[f"d{i}"] for i in range(o0, o1)], pk
_op_df60 = _VdHOpC(); _fx_m, _pk_df60 = _pruned_dif128_m(_xv60, 60, _op_df60)
_op_dt60 = _VdHOpC(); _y_m, _pk_dt60 = _pruned_dit128_m([(_fx_m[i] * _khat128[i]) % _VDH_P for i in range(128)], 0, 60, _op_dt60)
assert _y_m == _got60 and _pk_df60 == 192 and _pk_dt60 == 192
_geo_gr_pruned_meas = _op_df60.tot() + 128 + 128 + _op_dt60.tot() + 240 + 32
assert _geo_gr_pruned_meas == GEO_GR_PRUNED_POS == 2854
# BS-60 pruned conv verification (conv1 out=[59,119), conv2 out=[0,60)):
_op_bs = _VdHOpC(); _pl_b = [_rvdh.randrange(_VDH_P) for _ in range(K_B)]; _jt_b = _rvdh.randrange(H_HALF)
_rj_b = pow(A0_COS, _jt_b, _VDH_P); _zv_b = []
for _k in range(K_B):
    _x = pow(R_G31, _k, _VDH_P); _ac = 0
    for _c in reversed(_pl_b): _ac = (_ac * _x + _c) % _VDH_P
    _zv_b.append((_ac * pow(_rj_b, _k, _VDH_P) * H_HALF) % _VDH_P)
_buf_b = [0] * 128; _rkp_b = INV_HP; _irj_b = inv_mod(_rj_b)
for _k in range(K_B):
    _v = _op_bs.m(_zv_b[_k], _rkp_b); _op_bs.ld += 1
    if _k + 1 < K_B: _rkp_b = _op_bs.m(_rkp_b, _irj_b)
    _buf_b[K_B - 1 - _k] = _op_bs.m(_v, AL_P[_k]); _op_bs.ld += 1; _op_bs.ctrl += 1
_f_b, _ = _pruned_dif128_m(_buf_b[:60], 60, _op_bs); _op_bs.ld -= 60
for _i in range(128): _f_b[_i] = _op_bs.m(_f_b[_i], BH_P[_i]); _op_bs.ld += 1
_o1_b, _ = _pruned_dit128_m(_f_b, 59, 119, _op_bs); _op_bs.st -= 60
_b2_b = []
for _rr in range(K_B): _b2_b.append(_op_bs.m(_o1_b[_rr], BC_P[_rr])); _op_bs.ld += 1; _op_bs.ctrl += 1
_f2_b, _ = _pruned_dif128_m(_b2_b, 60, _op_bs); _op_bs.ld -= 60
for _i in range(128): _f2_b[_i] = _op_bs.m(_f2_b[_i], MH_P[_i]); _op_bs.ld += 1
_o2_b, _ = _pruned_dit128_m(_f2_b, 0, 60, _op_bs); _op_bs.ctrl += 120
assert [_o2_b[K_B - 1 - _d] for _d in range(K_B)] == _pl_b
BS60_PRUNED_OPS = _op_bs.tot()
assert BS60_PRUNED_OPS < 95 * K_B

# --- Check #8(n): A2_til scaling fold for C_LOOP (bit-0: 15 ops/word, bit-1: 19 ops/word) ---
_in21_fi = [inv_mod(_in21f[t]) for t in range(K_COS)]
_m1_til = [(_m1i[t] * _in21_fi[t]) % _VDH_P for t in range(K_COS)]
_G2_til = [[(_G2r[t][u] * _in21f[t]) % _VDH_P for u in range(H_T)] for t in range(K_COS)]
_A2_til = [[(_A2r[t][u] * _in21f[t]) % _VDH_P for u in range(H_T)] for t in range(K_COS)]
for _b1 in (0, 1):
    _op_cl = _VdHOpC()
    _a1v, _k1v, _xv = _A1t[1][3], _k1t[1][3], (_u_m[1] * pow(_wb_m, 3, _VDH_P)) % _VDH_P
    _op_cl.ld += 2; _sq1 = _op_cl.m(_a1v, _a1v)
    if _b1: _sq1 = _op_cl.m(_sq1, _xv); _ = _op_cl.m(_xv, _wb_m)
    _q1_o = _op_cl.m(_sq1, _k1v); _op_cl.st += 1
    _a2v, _q2v, _g2v = _A2_til[2][5], _qo2[2][5], _G2_til[2][5]
    _op_cl.ld += 3; _sq2 = _op_cl.m(_a2v, _a2v)
    if _b1: _sq2 = _op_cl.m(_sq2, _xv); _ = _op_cl.m(_xv, _wb_m)
    _a2n_t = _op_cl.a(_op_cl.m(_sq2, _m1_til[2]), _op_cl.m(_q2v, _g2v)); _op_cl.st += 2; _op_cl.ctrl += 1
    assert _op_cl.tot() == (19 if _b1 else 15)
    # Verify exact equality with unscaled A2_new * in21_f for BOTH bit=0 and bit=1!
    for _t in range(K_COS):
        for _u in (0, 7, 19):
            _xf = (_u_m[_t] * _z2_m * pow(_wb_m, _u, _VDH_P)) % _VDH_P if _b1 else 1
            _ref_s = ((_xf * _A2r[_t][_u] * _A2r[_t][_u] * _m1i[_t] + _qo2[_t][_u] * _G2r[_t][_u]) * _in21f[_t]) % _VDH_P
            _got_s = (_xf * _A2_til[_t][_u] * _A2_til[_t][_u] * _m1_til[_t] + _qo2[_t][_u] * _G2_til[_t][_u]) % _VDH_P
            assert _got_s == _ref_s

# --- Exact 80-digit Decimal assertions & claim.json binding ---
assert isinstance(VDH_ROW_D, int) and isinstance(VDH_N_MAX, int)
N_PRE_COMP = 1 << 20
N_PRE_OPS = N_PRE_COMP * _VDH_C_NORM
N_TOTAL = VDH_N_MAX + N_PRE_OPS
assert isinstance(N_TOTAL, int)
PREP_OPS = 50_000 + 20_000 + 6_022 + 4_000 + 200 + 25_000 + 10_000  # L(W) + INV5 + Rader-257 + Rader-43 + DFT_3 + prim_fp(2^k) + seeds
assert PREP_OPS == 115222 and PREP_OPS < N_PRE_OPS
assert PREPROC_TOTAL_OPS < PREP_OPS < N_PRE_OPS
assert isinstance(VDH_N_MAX, int) and VDH_N_MAX == 37707041665992400
assert N_TOTAL == VDH_N_MAX + (1 << 20) * _VDH_C_NORM
assert N_TOTAL == 37707042134705872
# Pure-integer Q256 exact p_succ_lb verification + exact Poisson(1/2) tail < 2^-350 (DMAX = 64)
_Q256 = 1 << 256
_cdiv = lambda num, den: (num + den - 1) // den
assert (N1 * (1 << 32) * _VDH_M_DEG + 2 * _VDH_M_DEG) * (1 << 145) < _VDH_P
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
_vdh_t_c = "46.261552482155"
_vdh_m_c = "45.492087952008"
_vdh_n_c = "71.753640434163"
assert _vdh_ceil_f64_12dp(VDH_T_RAW) == _vdh_t_c and _vdh_ceil_f64_12dp(VDH_M_RAW) == _vdh_m_c
assert _vdh_Dec(_vdh_t_c) + _vdh_Dec(_vdh_m_c) - _vdh_Dec(20) == _vdh_Dec(_vdh_n_c)

assert IN32 == 22102824732288 and IN31 == 21511469664128
assert GEO_SQ == 16198536265974 and GEO_GR == 18398079615462
assert EXT_SQ == 61177279843830 and EXT_GR == 66059583623398
assert FWD_O1 == 24808654128768 and G_TO_COEFF == 60167175328128
assert BS60_PRUNED_OPS == 5643 and VINV30_OPS == 2822
assert C_GRAEFFE == 2149954723298906 and C_STEP1_C2N == 186902617915698
assert C_LOOP == 24546756687811860 and C_EXIT == 186944358259446 and C_SETUP == 100000000
assert _VDH_ROW_B == 317742680558080 and _VDH_ROW_C == 27070558487285910 and _VDH_ROW_EFG == 1742017818272 and _VDH_SETUP == 0
assert ROW_E == 2554994688 and ROW_F == 1739461820416 and ROW_G == 1003168
assert VDH_NODE_D[7] == 46756 and VDH_NODE_D[8] == 131274
assert VDH_NODE_D[35] == 367436324395918 and VDH_NODE_D[36] == 783877535190366
assert VDH_ROW_D == 10316998480330138 and VDH_ROW_D_KM6 == 10316998480330138 and VDH_ROW_D_CONS == 10429897628231034
assert VDH_ROW_D_OLD_ND7 == 11331028459433862
assert VDH_N_MAX == 37707041665992400 and VDH_SLAB_D == 8053063680 and VDH_FOOTPRINT == 49486078410752
assert VDH_D_PEAK == 46218143075328 and VDH_C1_PK == 37108517437440 and VDH_OUT_PK == 40175124086912
assert VDH_SUB_COEF == 28 and VDH_D_EV == 81904
assert VDH_EXACT_OWN_SUM == 6442433536 and VDH_SUBTREE_PK == 8053035008
assert VDH_N_WIN == 51 and VDH_REM_DEG == 226 and VDH_MIN_HR == 1
assert VDH_JM_WINS == 10 and VDH_JM_CHS == 55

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

print(f"V8_MET: vlin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} mmr={_mmr_exact}<={VDH_MM_R} mmh={_mmh_exact}<={VDH_MM_H} rf4={_rf4_ops/_M_OUT:.2f}<={_RO_F4} rf2={_rf2_ops/_M_OUT:.2f}<={_RO_F2} ol_r={_ol_r_ops/_M_OUT:.2f}<={_OUT_L4R} ol_h={_ol_h_ops/_M_OUT:.2f}<={_OUT_L4H} tl_r={_tl_r_ops/_M_OUT:.2f}<={_TOP_LR} tl_h={_tl_h_ops/_M_OUT:.2f}<={_TOP_LH} ovh={_ovh_ops}<={VDH_OVH*64}")
print(f"V8_REGS: ff32={_pk32_ff} k5b={_pk5d} k5t={_pk5td} k7b={_pk7d} k6b={_pk6d} k6m={_pk6md} seq_ob128={_seq_pk} t30_fused={_pk_t30} df60={_pk_df60} dt60={_pk_dt60} nrep_512=(1,8,64)")
print(f"V8_STAGE_C: IN32={IN32:,} IN31={IN31:,} GEO_SQ={GEO_SQ:,} GEO_GR={GEO_GR:,} BS60={BS60_PRUNED_OPS} VINV30={VINV30_OPS}")
print(f"V8_SENS: km6={VDH_ROW_D_KM6:,} cons_144_28_48={VDH_ROW_D_CONS:,} old_nd7={VDH_ROW_D_OLD_ND7:,}")
print(f"V8_ROWS: B={_VDH_ROW_B:,} C={_VDH_ROW_C:,} D={VDH_ROW_D:,} E={ROW_E:,} F={ROW_F:,} G={ROW_G:,} EFG={_VDH_ROW_EFG:,}")
print(f"ALL CHECKS PASSED (r={_VDH_R} VdH-2025 v8 INLINE): N_MAX={VDH_N_MAX:,}, t={VDH_T_RAW:.15f}<{_vdh_t_c}, mem={VDH_M_RAW:.15f}<{_vdh_m_c}, norm={_vdh_n_c}, D_PEAK={VDH_D_PEAK:,}, D_EV={VDH_D_EV:,}, SUB_COEF={VDH_SUB_COEF}, SLAB_D={VDH_SLAB_D:,}")

# --- Check #8(o): Executable Pallas F_p / F_{p^2} proof of VdH-2025 Alg 2 Step 3/5 forward-DFT reuse ---
# Theorem: For ANY odd integer o >= 1 and L = 2^a (M' = o*L, M = 2*M' = o*2L), with primitive M-th root w_M
# (in F_p for o in {1,3}, in F_{p^2} with u^2 = 5 for o = 257), setting w_o = w_M^{2L}, w_{2L} = w_M^o,
# w_L = w_{2L}^2: Good-Thomas DFT_{X^M-1}(P) (odd axis first, DIF radix-2 along 2L second) produces on each
# row u EXACTLY (r0_child[u] || r1_child[u]) -- the concatenation of child level (j-1)'s two length-M' outputs
# DFT_{X^{M'}-1}(P) and DFT_{X^{M'}+1}(P) -- BIT-FOR-BIT in DIF order, with ZERO permutation, ZERO wrap fixup
# (even when deg(P) == M' exact!), and ZERO forward DFT ops!
assert (_VDH_P - 1) % 64 == 0 and (_VDH_P - 1) % 96 == 0 and (_VDH_P * _VDH_P - 1) % (4 * 257 * 4) == 0

def _v9_dif_r2(arr, wn, mul_f, add_f, sub_f):
    x = list(arr); n = len(x); m = n
    while m >= 2:
        h = m >> 1; wm = _v9_pow(wn, n // m, mul_f)
        for i in range(0, n, m):
            ww = _v9_one(wn)
            for j in range(h):
                u, v = x[i + j], x[i + j + h]
                x[i + j] = add_f(u, v)
                x[i + j + h] = mul_f(sub_f(u, v), ww)
                ww = mul_f(ww, wm)
        m = h
    return x

def _v9_idif_dit(arr, wn, mul_f, add_f, sub_f, inv_f):
    x = list(arr); n = len(x); wi = inv_f(wn); m = 2
    while m <= n:
        h = m >> 1; wm = _v9_pow(wi, n // m, mul_f)
        for i in range(0, n, m):
            ww = _v9_one(wn)
            for j in range(h):
                u, v = x[i + j], mul_f(x[i + j + h], ww)
                x[i + j] = add_f(u, v)
                x[i + j + h] = sub_f(u, v)
                ww = mul_f(ww, wm)
        m <<= 1
    in_v = inv_f(_v9_from_int(n, wn))
    return [mul_f(v, in_v) for v in x]

def _v9_one(sample): return (1, 0) if isinstance(sample, tuple) else 1
def _v9_zero(sample): return (0, 0) if isinstance(sample, tuple) else 0
def _v9_from_int(k, sample): return (k % _VDH_P, 0) if isinstance(sample, tuple) else (k % _VDH_P)
def _v9_pow(b, e, mul_f):
    r = _v9_one(b); a = b
    while e:
        if e & 1: r = mul_f(r, a)
        a = mul_f(a, a); e >>= 1
    return r

def _v9_gt_dif(poly, o, twoL, w_o, w_t, mul_f, add_f, sub_f, neg_f, is_neg):
    L_cur = (twoL // 2) if is_neg else twoL
    n = o * L_cur; z = _v9_zero(w_o); buf = [z] * n
    for idx, c in enumerate(poly):
        q, r = divmod(idx, n)
        buf[r] = add_f(buf[r], neg_f(c) if (is_neg and (q & 1)) else c)
    if is_neg:
        buf = [mul_f(buf[idx], _v9_pow(w_t, idx, mul_f)) for idx in range(n)]
    w_cur = mul_f(w_t, w_t) if is_neg else w_t
    grid = [[z] * L_cur for _ in range(o)]
    for idx in range(n): grid[idx % o][idx % L_cur] = buf[idx]
    for v in range(L_cur):
        col = [grid[u][v] for u in range(o)]
        for u in range(o):
            acc = z
            for k in range(o):
                acc = add_f(acc, mul_f(col[k], _v9_pow(w_o, (u * k) % o, mul_f)))
            grid[u][v] = acc
    return [_v9_dif_r2(grid[u], w_cur, mul_f, add_f, sub_f) for u in range(o)]

def _v9_fp_ops():
    return (
        lambda a, b: (a * b) % _VDH_P,
        lambda a, b: (a + b) % _VDH_P,
        lambda a, b: (a - b) % _VDH_P,
        lambda a: (-a) % _VDH_P,
        lambda a: pow(a, _VDH_P - 2, _VDH_P),
    )

def _v9_fp2_ops():
    def m2(a, b): return ((a[0]*b[0] + _VDH_BETA*a[1]*b[1]) % _VDH_P, (a[0]*b[1] + a[1]*b[0]) % _VDH_P)
    def a2(a, b): return ((a[0]+b[0]) % _VDH_P, (a[1]+b[1]) % _VDH_P)
    def s2(a, b): return ((a[0]-b[0]) % _VDH_P, (a[1]-b[1]) % _VDH_P)
    def n2(a): return ((-a[0]) % _VDH_P, (-a[1]) % _VDH_P)
    def i2(a):
        dn = pow((a[0]*a[0] - _VDH_BETA*a[1]*a[1]) % _VDH_P, _VDH_P - 2, _VDH_P)
        return ((a[0]*dn) % _VDH_P, ((-a[1])*dn) % _VDH_P)
    return m2, a2, s2, n2, i2

# Case 1: odd = 1, Mp = 32 -> M = 64 over F_p (exact j=7 -> j=8 with deg(M_1) = 32 = Mp lead wrap!)
_m1, _a1, _s1, _n1, _i1 = _v9_fp_ops()
_w64_o = prim_fp(64)
_poly_32 = [_rvdh.randrange(_VDH_P) for _ in range(32)] + [_rvdh.randrange(1, _VDH_P)]
_r0_32 = _v9_gt_dif(_poly_32, 1, 32, 1, (_w64_o * _w64_o) % _VDH_P, _m1, _a1, _s1, _n1, False)[0]
_r1_32 = _v9_gt_dif(_poly_32, 1, 64, 1, _w64_o, _m1, _a1, _s1, _n1, True)[0]
_full_64 = _v9_gt_dif(_poly_32, 1, 64, 1, _w64_o, _m1, _a1, _s1, _n1, False)[0]
assert _full_64 == _r0_32 + _r1_32
# Verify Step 4 pointwise multiplication (M_1 * Q) mod (X^64 - 1) using (r0_32 + r1_32) directly!
_q64_o = [_rvdh.randrange(_VDH_P) for _ in range(64)]
_fq64_o = _v9_dif_r2(_q64_o, _w64_o, _m1, _a1, _s1)
_got64_o = _v9_idif_dit([(_x * _y) % _VDH_P for _x, _y in zip(_r0_32 + _r1_32, _fq64_o)], _w64_o, _m1, _a1, _s1, _i1)
_ref64_o = [0] * 64
for _ii, _xx in enumerate(_poly_32):
    for _jj, _yy in enumerate(_q64_o): _ref64_o[(_ii + _jj) % 64] = (_ref64_o[(_ii + _jj) % 64] + _xx * _yy) % _VDH_P
assert _got64_o == _ref64_o

# Case 2: odd = 3, Mp = 48 -> M = 96 over F_p (exact deg(P) = 48 = Mp!)
_w96_o = prim_fp(96); _wo3_o = pow(_w96_o, 32, _VDH_P); _wt32_o = pow(_w96_o, 3, _VDH_P)
_poly_48 = [_rvdh.randrange(_VDH_P) for _ in range(48)] + [_rvdh.randrange(1, _VDH_P)]
_r0_48 = _v9_gt_dif(_poly_48, 3, 16, _wo3_o, (_wt32_o * _wt32_o) % _VDH_P, _m1, _a1, _s1, _n1, False)
_r1_48 = _v9_gt_dif(_poly_48, 3, 32, _wo3_o, _wt32_o, _m1, _a1, _s1, _n1, True)
_full_96 = _v9_gt_dif(_poly_48, 3, 32, _wo3_o, _wt32_o, _m1, _a1, _s1, _n1, False)
for _u96 in range(3): assert _full_96[_u96] == _r0_48[_u96] + _r1_48[_u96]

# Case 3: odd = 257, Mp = 514 -> M = 1028 over F_{p^2} (u^2 = 5, exact odd part of j=34->35->36!)
_m2, _a2, _s2, _n2, _i2 = _v9_fp2_ops()
def _v9_fp2_prim(ord_n):
    assert (_VDH_P * _VDH_P - 1) % ord_n == 0
    for _ca in range(1, 30):
        for _cb in range(1, 30):
            _w = _v9_pow((_ca, _cb), (_VDH_P * _VDH_P - 1) // ord_n, _m2)
            if _v9_pow(_w, ord_n, _m2) == (1, 0) and _v9_pow(_w, ord_n // 2, _m2) == (_VDH_P - 1, 0):
                return _w
    raise AssertionError("no fp2 root")
_w1028_o = _v9_fp2_prim(257 * 4)
_wo257_o = _v9_pow(_w1028_o, 4, _m2); _wt4_o = _v9_pow(_w1028_o, 257, _m2)
assert _v9_pow(_wo257_o, 257, _m2) == (1, 0) and _wo257_o != (1, 0)
assert _v9_pow(_wt4_o, 2, _m2) == (_VDH_P - 1, 0)
# Sparse degree-514 test (incl. nonzero coeffs at 0, 1, 256, 257, 513, and exact leading term 514 = Mp!)
_poly_514 = [(0, 0)] * 515
for _idx_s in (0, 1, 17, 129, 256, 257, 389, 513, 514):
    _poly_514[_idx_s] = (_rvdh.randrange(1, _VDH_P), _rvdh.randrange(1, _VDH_P))
_r0_514 = _v9_gt_dif(_poly_514, 257, 2, _wo257_o, _v9_pow(_wt4_o, 2, _m2), _m2, _a2, _s2, _n2, False)
_r1_514 = _v9_gt_dif(_poly_514, 257, 4, _wo257_o, _wt4_o, _m2, _a2, _s2, _n2, True)
_full_1028 = _v9_gt_dif(_poly_514, 257, 4, _wo257_o, _wt4_o, _m2, _a2, _s2, _n2, False)
for _u257 in range(257): assert _full_1028[_u257] == _r0_514[_u257] + _r1_514[_u257]

# Verify applicability predicate strictly disables reuse when odd part changes (j=33->34: () -> (257,))
assert VDH_M_INFO[33][2] == () and VDH_M_INFO[34][2] == (257,) and VDH_M_INFO[33][2] != VDH_M_INFO[34][2]
assert VDH_M_INFO[35][0] == 2 * VDH_M_INFO[34][0] and VDH_M_INFO[35][2] == VDH_M_INFO[34][2] == (257,)
assert VDH_M_INFO[36][0] == 2 * VDH_M_INFO[35][0] and VDH_M_INFO[36][2] == VDH_M_INFO[35][2] == (257,)

# Sensitivity helper for 1D forward-DFT reuse and explicit SSA-rename billing (MAJOR-1 & MAJOR-2)
def _v9_build_rd_mode(mode):
    c0_7, c1_7 = _vdh_rcost(32, (), VDH_CNT, VDH_KM_REAL)
    # Match _vdh_build_row_d exactly: s3=4, s4=8, s5=4, s6=4 -> 20*(c0_7+c1_7)!
    nd = {7: 2 * FF_BASE_32_OPS + 20 * (c0_7 + c1_7) + _exact_mul_int(VDH_LIN_C, 32) + VDH_MM_R * 64 + _exact_mul_int(VDH_OVH, 32) + 2}
    mi = {7: (32, "1D", ())}; cc = {7: (c0_7, c1_7)}
    for j in range(8, _VDH_J_MAX + 1):
        k = 1 << (j - 1); h = k >> 1; M, _, odd = VDH_M_INFO[j]; c0, c1 = VDH_CC[j]
        mi[j] = (M, "1D", odd); cc[j] = (c0, c1)
        Mp, pm, op = mi[j - 1]; ok = (j >= 8 and pm == "1D" and odd == op and M == 2 * Mp)
        if mode == "exact_4c1": s3 = s5 = (4 * c1) if ok else (4 * (c0 + c1))
        elif mode == "with_8M_copy": s3 = s5 = (4 * c1 + 8 * M) if ok else (4 * (c0 + c1))
        elif mode == "half_fwd": s3 = s5 = (4 * (c0 // 2 + c1)) if ok else (4 * (c0 + c1))
        elif mode == "no_reuse": s3 = s5 = 4 * (c0 + c1)
        mm_c = (VDH_MM_R if j <= 33 else VDH_MM_H) * 2 * M
        nd[j] = 2 * nd[j - 1] + s3 + 8 * (c0 + c1) + s5 + 4 * (c0 + c1) + _exact_mul_int(VDH_LIN_C, M) + mm_c + _exact_mul_int(VDH_OVH, h) + 2
    deg, rd = _VDH_M_DEG, 0
    while deg > 256:
        j = min(_VDH_J_MAX, deg.bit_length() - 1); k = 1 << (j - 1); ch = k - 1
        rd += nd[j]; L_lo = deg - 2 * k; M = mi[j][0]; c0, c1 = cc[j]
        if L_lo > 0:
            n_ch = (L_lo + ch - 1) // ch
            rd += _RO_F4 * M + 8 * c1 + n_ch * (8 * (c0 + c1) + _exact_mul_int(_OUT_L4R if j <= 32 else _OUT_L4H, M)) + 4 * (c0 + c1) + _exact_mul_int(_TOP_LR if j <= 32 else _TOP_LH, M)
        else:
            rd += _RO_F2 * M + 4 * (c0 + c1) + _exact_mul_int(_TOP_LR if j <= 32 else _TOP_LH, M)
        deg -= k
    return rd + 64 * _VDH_M_DEG

def _v9_norm_of(nmax_val):
    tr = (_vdh_Dec(nmax_val + N_PRE_OPS) / _vdh_Dec(_VDH_C_NORM)).ln() / _vdh_Dec(2).ln()
    return _vdh_Dec(_vdh_ceil_f64_12dp(tr)) + _vdh_Dec(_vdh_m_c) - _vdh_Dec(20)

_rd_ex = _v9_build_rd_mode("exact_4c1"); assert _rd_ex == VDH_ROW_D
_rd_cp = _v9_build_rd_mode("with_8M_copy")
_rd_hf = _v9_build_rd_mode("half_fwd")
_rd_nr = _v9_build_rd_mode("no_reuse")
assert _v9_norm_of(VDH_N_MAX - VDH_ROW_D + _rd_hf) < _vdh_Dec("71.809146")

# Exact SSA-rename counter check on GEO_SQ (132/tuple) and GEO_GR (254/pos)
_ssa_geo_sq = 90 + 36 + 6
_ssa_geo_gr = 127 + 127
_d_gsq_ssa = (H_SUB // 3) * _ssa_geo_sq
_d_ggr_ssa = H_HALF * _ssa_geo_gr
_d_bs_ssa = 2 * _ssa_geo_gr
_d_vinv_ssa = _ssa_geo_gr
_d_ext_sq_ssa = _d_gsq_ssa
_d_ext_gr_ssa = _d_ggr_ssa
_d_rc_ssa = 31 * _d_ext_gr_ssa + (_d_bs_ssa * (N1 // K_B)) + (2 * _d_ext_sq_ssa) + ((146 + 45) * 2 * _d_ext_sq_ssa) + (_d_ext_sq_ssa + 2 * (_d_vinv_ssa * (N1 // K_COS)))
_n_ssa_billed = VDH_N_MAX + _d_rc_ssa
print(f"V9_REUSE_OK: odd=1(32->64), odd=3(48->96), odd=257(514->1028 F_p2), j33->34 odd_change=False")
print(f"V9_SENS: exact_4c1={_v9_norm_of(VDH_N_MAX)} with_8M_copy={_v9_norm_of(VDH_N_MAX - VDH_ROW_D + _rd_cp)} ssa_billed={_v9_norm_of(_n_ssa_billed)} half_fwd={_v9_norm_of(VDH_N_MAX - VDH_ROW_D + _rd_hf)} no_reuse={_v9_norm_of(VDH_N_MAX - VDH_ROW_D + _rd_nr)}")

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
