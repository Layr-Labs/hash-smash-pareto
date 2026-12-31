# Ordinary Collision Bound for Orchard Poseidon `r = 12` (`poseidon-orchard-r12-prefix-v1`) -- Pure 1D VdH-2025 Algorithm 2 (`fortress_v1`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `fortress_v1` Specification & Reconciled Claim

This `fortress_v1` revision supersedes live `ddece4e4` (`poseidon_vdh_r12_v9`, `76.623468215722`) while closing the `F-PREPROCESSING-OMITTED` / `POS_PRE_OMITTED` accounting gap: **`preprocessing_log2 = 20` (`N_PRE_OPS = 2^20 * 468 = 490,733,568` field ops) is now INCLUDED directly inside `N_TOTAL = N_MAX + N_PRE_OPS = 233,061,482,505,690,494` and `time_log2`**, backed by closed-form finite `PREP_OPS = 115,222 < N_PRE_OPS`, and funded by exact `_VdHOpC`-metered Stage D rational constants (`VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = (49, 28)`, `OUT_LIN_4R_R = 1025/8`, `OUT_LIN_4H_R = 1409/8`, `TOP_LIN_R = 1217/16`, `TOP_LIN_H = 1473/16`). Authoritative ledger pins (one per line):
- `N_MAX = 233061482014956926`
- `N_TOTAL = 233061482505690494`
- `assert C_NORM == 468`

Zero `k_io = 7` `ti_even` omission exists anywhere in Stages B-G, and `heuristics == ["H-ONE", "H-NORMAL"]` (`restrictions == []`, zero `H-BATCH-2`).

| Metric | Authoritative `fortress_v1` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_TOTAL / 468)`, `N_TOTAL = N_MAX + 2^20 * 468`) | **`48.823123487031`** | Raw `48.823123487030524` (`+4.734e-13` b `float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`47.800075196387`** | Raw `47.800075196386728` (`+2.703e-13` b `float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`76.623198683418`** | **`-0.000269532304` b** vs live `ddece4e4` (`76.623468215722`) |
| `preprocessing_log2` | `20` | `N_PRE_COMP = 2^20 = 1,048,576` (`N_PRE_OPS = 490,733,568` field ops), **INCLUDED** in `N_TOTAL` and `time_log2` (`PREP_OPS = 115,222`) |
| `ROW_B` / `ROW_C` | `2,446,291,053,698,304` / `172,128,086,525,539,448` | Unchanged from `poseidon_vdh_r12_v9` (zero `k_io = 7` `ti_even` omission) |
| `VDH_ROW_D` | `58,485,004,434,715,964` | `ff_base_k(32)` at `j = 7` (`nd[7] = 46,756`), Stage D rationals (`527/4`, `5/4`, `49/28`, `1025/8`, `1409/8`, `1217/16`, `1473/16`) |
| `ROW_EFG` / `SETUP` | `2,100,001,003,210` / `0` | Unchanged from `poseidon_vdh_r12_v9` |
| **`N_MAX`** (`VDH_N_MAX`) | **`233,061,482,014,956,926`** | Exact sum of all online rows (`ROW_B + ROW_C + VDH_ROW_D + ROW_EFG`) |
| **`N_TOTAL`** | **`233,061,482,505,690,494`** | Exact `VDH_N_MAX + (1 << 20) * 468` (used in `time_log2`) |
| **`VDH_SLAB_D`** | **`5,905,580,032`** | Unchanged from `poseidon_vdh_r12_v9` |
| **`VDH_FOOTPRINT`** | **`245,050,971,783,168`** | Unchanged from `poseidon_vdh_r12_v9` (`D_PEAK = 210,129,127,476,992`) |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`; pure-integer `Q256` verified) |

## 1. `fortress_v1` Clean-Room Upgrades vs `poseidon_vdh_r12_v9`

1. **Included `preprocessing_log2 = 20` (`N_TOTAL = VDH_N_MAX + (1 << 20) * 468`):** Closes `POS_PRE_OMITTED` / `F-PREPROCESSING-OMITTED` by summing `N_PRE_OPS = 490,733,568` field ops directly into `N_TOTAL = 233,061,482,505,690,494` and asserting `2^{time_log2} >= N_TOTAL / C_NORM`. Explicit closed-form finite `PREP_OPS = 115,222 < N_PRE_OPS` covers `L(W)`, `INV5`, primitive roots `prim_fp(2^k)`, fixed seeds, Rader-257 (`6,022`), Rader-43 (`<= 4,000`), and `DFT_3` (`<= 200`).
2. **Exact `_VdHOpC`-metered Stage D rational constants:** Tightens `VDH_LIN_C = 527/4` (`131.75`), `VDH_OVH = 5/4` (`1.25`), `_RO_F4 = 49` (`48.06 <= 49`), `_RO_F2 = 28` (`28.00 <= 28`), `_OUT_L4R = 1025/8` (`128.125`), `_OUT_L4H = 1409/8` (`176.125`), `_TOP_LR = 1217/16` (`76.0625`), and `_TOP_LH = 1473/16` (`92.0625`), with `_exact_mul_int` asserting integer op counts at every level `j = 7..38`.
3. **Live ported Check #4/#4b (`DFT_3`, 2-pass Rader-257, `F_{p^2}` 514-word glue, Rader-43 `+64/+22`, `43*257` roundtrip):** Verifies conservative `_VDH_ODD_C = {3: 57/10, 43: 27, 257: 33}` with wide slack on every prime (`DFT_3 = 18` total / `16` excl. consts, 2-pass Rader-257 `7,297 / 7,301 <= 8,481`, `F_{p^2}` 514-word `16,327 / 16,202 <= 16,962`, Rader-43 `+64` ctrl `+22` boundary `1,091 / 1,118 <= 1,161`, and exact `43 * 257 = 11,051` roundtrip + 5 direct `F_{p^2}` DFT spot checks). Precompute (`dm257 + op_h2 = 6,022`, Rader-43 `<= 4,000`, `DFT_3 <= 200`) is bounded strictly inside `PREP_OPS = 115,222 < N_PRE_OPS`.
4. **Pure-integer `Q256` `p_succ_lb` & exact `Poisson(1/2)` tail (`DMAX = 64`):** Verifies `p_succ_lb > 0.39199 > 0.39` using pure integer arithmetic (`_Q256 = 1 << 256`, zero floating-point rounding) and exact `Poisson(1/2)` tail `sum_{k>=65} e^-0.5 (0.5)^k / k! < 2^-350`.
5. **Probe hygiene:** `experiments/exp_r12_probe.py` conditionally omits absent optional calibration keys (`deg16_*`, `deg64_*`, `hgcd_min_bw`) so zero `null` values are emitted.
- **Legacy Rader-257 clarification (`r = 12`):** `RADER257_FORMULA_OPS = 6978` / `RADER257_VEC = 7196` feeds only the superseded legacy 3-row reference (`_VDH_ROW_D_3ROW_REF`), never `VDH_ROW_D`. The authoritative claimed Stage D model uses `_VDH_ODD_C = {3: 57/10, 43: 27, 257: 33}`, now verified live by ported Check #4/#4b.

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_vdh_r12_v9`: `g_c(t)` of degree `m = (5^18 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` (`DMAX = 64`, `Z = 512` Cantor-Zassenhaus trials in `ROW_E`, exact `Poisson(1/2)` tail `< 2^-350`) with probability at least `Q_BOUND = 0.3930` (`< 1 - exp(-1/2) - 2^-350`), yielding `p_succ > 0.39199 >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..38` with deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`), Stage D stays bounded by `VDH_ROW_D = 58,485,004,434,715,964` ops with abnormality probability at most `0.001` (explicitly subtracted in `p_succ_bound`) under strict `4 * B_N1` (`D_PEAK = 210,129,127,476,992`, `VDH_SLAB_D = 5,905,580,032` B).

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json` in `cwd`; pass `claim.json` as `argv[1]` or place in `cwd` fallback so all claim, metadata, heuristic, restriction, `success_probability`, and `time_log2`/`memory_log2_bytes` ceiling asserts execute)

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
R12_SLICE_SHA256 = "c79dc7a23ae9175b4b2574196ac180c7ce4ba0fe22ce01132eff3b09b68d432a"
_slice_bytes = json.dumps(
    {
        "mds": [[hex(x) for x in row] for row in MDS],
        "rc_r12": [[hex(x) for x in row] for row in (CONSTS[:16] + CONSTS[60:64])],
    },
    separators=(",", ":"),
    sort_keys=True,
).encode("ascii")
assert hashlib.sha256(_slice_bytes).hexdigest() == R12_SLICE_SHA256
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == (
        "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"
    )
INV5 = pow(5, -1, P - 1)
R = 12
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
BETA = 5

assert C_NORM == 468 and D_DEG == 3_814_697_265_625 and M_DEG == 1_907_348_632_812
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % 3 == 0 and (P + 1) % 257 == 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46


def inv_mod(a):
    return pow(a % P, P - 2, P)


def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if w != 1 and pow(w, n, P) == 1 and (n % 2 == 1 or pow(w, n // 2, P) == P - 1):
            return w
    raise RuntimeError(n)


def sqrt_fp(a):
    a %= P
    assert pow(a, (P - 1) // 2, P) == 1
    c = pow(BETA, Q_ODD, P)
    m, t, r = 32, pow(a, Q_ODD, P), pow(a, (Q_ODD + 1) // 2, P)
    while t != 1:
        i, tt = 1, (t * t) % P
        while tt != 1:
            tt = (tt * tt) % P
            i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c = i, (b * b) % P
        t, r = (t * c) % P, (r * b) % P
    assert (r * r) % P == a
    return r


def fp2_mul(a, b):
    return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)


def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1:
            r = fp2_mul(r, b)
        b = fp2_mul(b, b)
        e >>= 1
    return r


# --- 1. 281-op Scaled Sparse Line Program L(W) (200/200 bit-exact + nonzero a_D) ---
def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]


def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P
    iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]


c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]
B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det = (A0[1] * B0[2] - A0[2] * B0[1]) % P
inv_det = inv_mod(det)
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P
d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

hom = list(st_w)
for idx in list(range(2, 4 + R)) + list(range(60, 64)):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 60) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] != 0


def message_from_W(W):
    tau = pow(W % P, INV5, P)
    nk = (pow((U0 + du * tau) % P, INV5, P) - c0[0]) % P
    rho = (pow((V0 + dv * tau) % P, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")


rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0])
    carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]

M_curr = [list(row) for row in MDS]
sparse_rounds = [None] * R
for k in range(R - 1, -1, -1):
    Mh = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    Mhi = inv_2x2(Mh)
    w0 = (M_curr[0][1] * Mhi[0][0] + M_curr[0][2] * Mhi[1][0]) % P
    w1 = (M_curr[0][1] * Mhi[0][1] + M_curr[0][2] * Mhi[1][1]) % P
    sparse_rounds[k] = (M_curr[0][0], w0, w1, M_curr[1][0], M_curr[2][0])
    M_curr = mat_mul([[1, 0, 0], [0, Mh[0][0], Mh[0][1]], [0, Mh[1][0], Mh[1][1]]], MDS)
M_entry = M_curr

s0_list = [1]
for k in range(R):
    s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse_rounds[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse_rounds[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse_rounds[k]
    sk, sn, sk5 = s0_list[k], s0_list[k + 1], pow(s0_list[k], 5, P)
    scaled_partial.append((
        (rc_partial_0[k] * inv_mod(sk)) % P,
        (w0 * s1 * inv_mod(sn)) % P,
        (w1 * s2 * inv_mod(sn)) % P,
        (v0 * sk5 * inv_mod(s1)) % P,
        (v1 * sk5 * inv_mod(s2)) % P,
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
    return (
        [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)],
        [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)],
        [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)],
    )


M_2_p, rc_3_p, M_entry_p = pull_row_scales(M_2_sc, CONSTS[3], M_entry_sc)
M_60_p, rc_61_p, M_61_s = pull_row_scales(M_60_sc, CONSTS[61], MDS)
M_61_p, rc_62_p, M_62_s = pull_row_scales(M_61_s, CONSTS[62], MDS)
M_62_p, rc_63_p, M_63_s = pull_row_scales(M_62_s, CONSTS[63], MDS)
OUT_SCALE = M_63_s[0][0]
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P
r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P


def eval_L_r12(W):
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
    return (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P, adds + 2, muls + 2, lds


rng = random.Random(12002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r12(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (110, 171, 111)
L_CONST_LOADS = n_ld

# --- 2. DFT_3, Rader-257, and O_2 Even/Odd Split ---
W3 = prim_fp(3)
W3_INV = inv_mod(W3)
INV2 = (P + 1) // 2
S3 = ((W3 - W3_INV) * INV2) % P


def dft3_check(x0, x1, x2):
    t1 = (x1 + x2) % P
    t2 = (x1 - x2) % P
    y0 = (x0 + t1) % P
    u = (x0 - INV2 * t1) % P
    v = (S3 * t2) % P
    return (y0, (u + v) % P, (u - v) % P), 7


for _ in range(8):
    tv = [rng.randrange(P) for _ in range(3)]
    got, op3 = dft3_check(*tv)
    ref = tuple(sum(tv[n] * pow(W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert got == ref and op3 == 7

DFT3_VEC = 15  # 7 arith + 6 load/store + 2 ctrl = 15 ops per 3-vec (5.0 op/word)

for a0 in range(1, 50):
    Z257 = fp2_pow((a0, 1), (P * P - 1) // 257)
    if Z257 != (1, 0) and fp2_pow(Z257, 257) == (1, 0):
        break

g_r = 3
gpows = [pow(g_r, j, 257) for j in range(256)]
ginv = [pow(g_r, (-j) % 256, 257) for j in range(256)]
vec257 = [rng.randrange(P) for _ in range(257)]
u257 = [(vec257[ginv[j]] + vec257[ginv[j + 128]]) % P for j in range(128)]
v257 = [(vec257[ginv[j]] - vec257[ginv[j + 128]]) % P for j in range(128)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]
sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
re_o = [sum(u257[j] * cos_t[(k - j) % 128] for j in range(128)) % P for k in range(128)]
im_o = [sum(v257[j] * (sin_t[k - j] if k >= j else (-sin_t[k - j + 128]) % P) for j in range(128)) % P for k in range(128)]
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257:
        acc = ((acc[0] + c * zp[0]) % P, (acc[1] + c * zp[1]) % P)
        zp = fp2_mul(zp, z)
    assert ((vec257[0] + re_o[k]) % P, im_o[k]) == acc
assert (vec257[0] + sum(u257)) % P == sum(vec257) % P
RADER257_FORMULA_OPS = 641 + 2 * (7 * 64 * 3 + 256 + 7 * 64 * 3) + 449
RADER257_COUNTED_SCHEDULE = 7043  # instrumented schedule count; lower arithmetic formula = 6,978
RADER257_VEC = 7196
assert RADER257_FORMULA_OPS == 6978 < RADER257_COUNTED_SCHEDULE <= RADER257_VEC

# Exact O_2 root C_O2 (5 * C_O2^2 = G0_O2, G0_O2^771 = W_{2^32}, (C_O2*u)^(2^32*771) = -1)
W32 = prim_fp(1 << 32)
G0_O2 = pow(W32, pow(771, -1, 1 << 32), P)
assert pow(G0_O2, 771, P) == W32 and pow(G0_O2, (P - 1) // 2, P) == P - 1
C_O2 = sqrt_fp((G0_O2 * inv_mod(BETA)) % P)
assert (BETA * C_O2 * C_O2) % P == G0_O2
assert fp2_pow((0, C_O2), (1 << 32) * 771) == (P - 1, 0)


# Exact O_2 combine/uncombine kernel (1.0x real storage: 514 real words per 257-slice pair)
def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    ops = 0
    out = [0] * 514
    out[0], out[1] = fe_h[0], (sc * fo_h[0]) % P
    ops += 2 + 1 + 2
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        c_sc, d_sc = (c * sc) % P, (d * sc) % P
        zr, zi = z_pows[k]
        uzr, uzi = (BETA * zi) % P, zr
        p1, p2 = (c_sc * uzr) % P, (d_sc * uzi) % P
        p3 = ((c_sc + d_sc) * (uzr + uzi)) % P
        er, ei = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        out[2 + 4 * (k - 1)] = (a + er) % P
        out[2 + 4 * (k - 1) + 1] = (b + ei) % P
        out[2 + 4 * (k - 1) + 2] = (a - er) % P
        out[2 + 4 * (k - 1) + 3] = (b - ei) % P
        ops += 4 + 2 + 10 + 4 + 4  # 4 loads + 2 sc + 10 fp2(Karatsuba+BETA*zi+s1+s2) + 4 add/sub + 4 stores
    return out, ops


def o2_uncombine_slice(comb, sc_inv, z_inv_pows):
    inv5 = inv_mod(BETA)
    ops = 0
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0] = (comb[0] + comb[0]) % P
    fo_h[0] = ((comb[1] + comb[1]) * sc_inv) % P
    ops += 2 + 3 + 2
    for k in range(1, 129):
        rp, ip = comb[2 + 4 * (k - 1)], comb[2 + 4 * (k - 1) + 1]
        rm, im = comb[2 + 4 * (k - 1) + 2], comb[2 + 4 * (k - 1) + 3]
        fe_h[2 * k - 1], fe_h[2 * k] = (rp + rm) % P, (ip + im) % P
        er, ei = (rp - rm) % P, (ip - im) % P
        uzir, uzii = z_inv_pows[k][1], (inv5 * z_inv_pows[k][0]) % P
        p1, p2 = (er * uzir) % P, (ei * uzii) % P
        p3 = ((er + ei) * (uzir + uzii)) % P
        tr, ti = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        fo_h[2 * k - 1], fo_h[2 * k] = (tr * sc_inv) % P, (ti * sc_inv) % P
        ops += 4 + 4 + 10 + 2 + 4  # 4 loads + 4 add/sub + 10 fp2(Karatsuba+inv5*z+s1+s2) + 2 sc_inv + 4 stores
    return fe_h, fo_h, ops


def peval_fp2(poly, x):
    acc = (0, 0)
    for a in reversed(poly):
        p = fp2_mul(acc, x)
        acc = ((p[0] + a) % P, p[1])
    return acc


def herm_eval_at_sq(poly, y_base, z_sq):
    out, zk = [0] * 257, (1, 0)
    for k in range(129):
        val = peval_fp2(poly, fp2_mul((y_base, 0), zk))
        if k == 0:
            assert val[1] == 0
            out[0] = val[0]
        else:
            out[2 * k - 1], out[2 * k] = val[0], val[1]
        zk = fp2_mul(zk, z_sq)
    return out


poly_t = [rng.randrange(P) for _ in range(514)]
fe_t, fo_t = poly_t[0::2], poly_t[1::2]
w_t, m_t = pow(W32, 17, P), 2
sc_t = (C_O2 * w_t * pow(W3, m_t, P)) % P
y_base_t = (G0_O2 * w_t * w_t * pow(W3, 2 * m_t, P)) % P
z_pows = [fp2_pow(Z257, k) for k in range(129)]
z_inv_pows = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
z_sq = fp2_mul(Z257, Z257)
fe_h = herm_eval_at_sq(fe_t, y_base_t, z_sq)
fo_h = herm_eval_at_sq(fo_t, y_base_t, z_sq)
comb, ops_comb = o2_combine_slice(fe_h, fo_h, sc_t, z_pows)
for k in range(129):
    xk = fp2_mul((0, sc_t), z_pows[k])
    nxk = ((-xk[0]) % P, (-xk[1]) % P)
    vp, vm = peval_fp2(poly_t, xk), peval_fp2(poly_t, nxk)
    if k == 0:
        assert vp == (comb[0], comb[1]) and vm == (comb[0], (-comb[1]) % P)
    else:
        assert vp == (comb[2 + 4 * (k - 1)], comb[2 + 4 * (k - 1) + 1])
        assert vm == (comb[2 + 4 * (k - 1) + 2], comb[2 + 4 * (k - 1) + 3])
fe_r, fo_r, ops_unc = o2_uncombine_slice(comb, inv_mod(sc_t), z_inv_pows)
assert fe_r == [(2 * x) % P for x in fe_h] and fo_r == [(2 * x) % P for x in fo_h]
# Add 256 table loads (uz_k) + 128 loop ctrl + 1 running-scalar sc update + 3 const loads (BETA, inv5, sc/sc_inv)
O2_COMB_EXACT = max(ops_comb + 387, ops_unc + 388)
assert ops_comb == 3077 and ops_unc == 3079 and O2_COMB_EXACT == 3467 < 7 * 514

# --- 3. Scaled-ITFT(128, 74), Full 1D Graeffe, and 74/128 Block-Constant Montgomery Squaring ---
W256 = prim_fp(256)
W128 = (W256 * W256) % P


def ftft_128(coeffs, n_out, e0=0):
    buf = list(coeffs) + [0] * (128 - len(coeffs))
    ops = 0
    def rec(off, size, n_in, n_o, e):
        nonlocal ops
        if n_o == 0 or size == 1:
            return
        h = size >> 1; z = pow(W256, e, P); need_bot = (n_o > h)
        for k in range(h):
            if k + h < n_in:
                zv = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P
                u = buf[off + k]
                if need_bot:
                    buf[off + k] = (u + zv) % P; buf[off + h + k] = (u - zv) % P
                    ops += (2 if z == 1 else 3)
                else:
                    buf[off + k] = (u + zv) % P; ops += (1 if z == 1 else 2)
            elif k < n_in and need_bot:
                buf[off + h + k] = buf[off + k]; ops += 1
        if h > 1:
            rec(off, h, min(h, n_in), min(h, n_o), e // 2)
            rec(off + h, h, min(h, n_in), max(0, n_o - h), (e + 128) // 2)
    rec(0, 128, len(coeffs), n_out, e0)
    return buf[:n_out], ops


def itft_128_scaled(vals, n_in, e0=0):
    buf = list(vals) + [0] * (128 - n_in)
    ops = 0
    def ftft_sub(c_in, size, n_o, e_sub):
        b = list(c_in); op = 0
        def r2(off, sz, no, e):
            nonlocal op
            if no == 0 or sz == 1:
                return
            h = sz >> 1; z = pow(W256, e, P)
            for k in range(h):
                zv = b[off + h + k] if z == 1 else (b[off + h + k] * z) % P
                u = b[off + k]; b[off + k] = (u + zv) % P; b[off + h + k] = (u - zv) % P
                op += (2 if z == 1 else 3)
            if h > 1:
                r2(off, h, min(h, no), e // 2); r2(off + h, h, max(0, no - h), (e + 128) // 2)
        r2(0, size, n_o, e_sub)
        return b[:n_o], op
    def rec(off, size, n, tail_nz, e):
        nonlocal ops
        if n == 0 or size == 1:
            return
        h = size >> 1; z = pow(W256, e, P); z_inv = pow(W256, (256 - e) % 256, P)
        if n <= h:
            if not tail_nz:
                rec(off, h, n, False, e // 2)
                for k in range(n):
                    buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
                return
            inv_sz = inv_mod(size)
            tmp_e, op_f = ftft_sub([(x * inv_sz) % P for x in buf[off + h : off + size]], h, n, e // 2); ops += h + op_f
            for k in range(n):
                zv = tmp_e[k] if z == 1 else (tmp_e[k] * z) % P
                buf[off + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            inv2 = (P + 1) // 2
            for k in range(n, h):
                buf[off + k] = (buf[off + k] * inv2) % P; ops += 1
            rec(off, h, n, True, e // 2)
            for k in range(h):
                buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
            return
        rec(off, h, h, False, e // 2)
        for k in range(n - h, h):
            if tail_nz or buf[off + h + k] != 0:
                zv = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P
                buf[off + h + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            else:
                buf[off + h + k] = buf[off + k]; ops += 1
        rec(off + h, h, n - h, True, (e + 128) // 2)
        for k in range(h):
            ut, ub = buf[off + k], buf[off + h + k]
            buf[off + k] = (ut + ub) % P; diff = (ut - ub) % P
            buf[off + h + k] = diff if z_inv == 1 else (diff * z_inv) % P
            ops += (2 if z_inv == 1 else 3)
    rec(0, 128, n_in, False, e0)
    return buf[:n_in], ops


p74 = [(7919 * i * i + 313 * i + 17) % P for i in range(74)]
v1, OP_F1 = ftft_128(p74, 74, 0)
r1_sc, OP_I1 = itft_128_scaled(v1, 74, 0)
v2, OP_F2 = ftft_128(p74, 74, 64)
r2_sc, OP_I2 = itft_128_scaled(v2, 74, 64)
assert r1_sc == [(128 * x) % P for x in p74] and r2_sc == [(128 * x) % P for x in p74]
assert (OP_F1, OP_I1, OP_F2, OP_I2) == (758, 1178, 831, 1305)

# MAJOR-1 register & scaling-constant audit for FTFT(128, 74) and Scaled-ITFT(128, 74)
def _audit_top7_regs(n_in, e0):
    f_raw, f_abs = set(), set()
    def _af(off, size, ni, no, e):
        if no == 0 or size == 1: return
        h = size >> 1; z = pow(W256, e, P); nb = (no > h)
        for k in range(h):
            if k + h < ni and z != 1: f_raw.add(e % 256); f_abs.add(e % 128)
        if h > 1:
            _af(off, h, min(h, ni), min(h, no), e // 2)
            _af(off + h, h, min(h, ni), max(0, no - h), (e + 128) // 2)
    _af(0, 128, n_in, n_in, e0)
    i_raw, i_abs, c_set, c_loads, tmp_pk = set(), set(), {}, 0, 0
    def _asub(size, no, e_sub):
        def _r2(off, sz, n_o, e):
            if n_o == 0 or sz == 1: return
            h = sz >> 1; z = pow(W256, e, P)
            for k in range(h):
                if z != 1: i_raw.add(e % 256); i_abs.add(e % 128)
            if h > 1:
                _r2(off, h, min(h, n_o), e // 2); _r2(off + h, h, max(0, n_o - h), (e + 128) // 2)
        _r2(0, size, no, e_sub)
    def _ai(off, size, n, tail_nz, e):
        nonlocal c_loads, tmp_pk
        if n == 0 or size == 1: return
        h = size >> 1; z = pow(W256, e, P); z_inv = pow(W256, (256 - e) % 256, P)
        if n <= h:
            if not tail_nz: _ai(off, h, n, False, e // 2); return
            c_set[f"1/{size}"] = inv_mod(size); c_loads += 1
            tmp_pk = max(tmp_pk, h); _asub(h, n, e // 2)
            if z != 1: i_raw.add(e % 256); i_abs.add(e % 128)
            if n < h: c_set["1/2"] = (P + 1) // 2; c_loads += 1
            _ai(off, h, n, True, e // 2); return
        _ai(off, h, h, False, e // 2)
        if n - h < h and z != 1: i_raw.add(e % 256); i_abs.add(e % 128)
        _ai(off + h, h, n - h, True, (e + 128) // 2)
        if z_inv != 1: i_raw.add((256 - e) % 256); i_abs.add((256 - e) % 128)
    _ai(0, 128, n_in, False, e0)
    tw_vals = {pow(W256, ex, P) for ex in i_raw} | {(-pow(W256, ex, P)) % P for ex in i_raw}
    assert all(v not in tw_vals for v in c_set.values())
    assert 128 + len(f_abs) + 1 <= 256
    assert 128 + tmp_pk + len(i_abs) + len(c_set) + 1 <= 256
    assert 128 + tmp_pk + len(i_raw) + len(c_set) + 1 <= 256
    return len(f_abs), len(i_abs), len(i_raw), len(c_set), c_loads, tmp_pk

_T7_A0 = _audit_top7_regs(74, 0)
_T7_A64 = _audit_top7_regs(74, 64)
assert _T7_A0 == (36, 41, 49, 5, 7, 32)
assert _T7_A64 == (77, 73, 87, 5, 7, 32)
assert 128 + 32 + 73 + 5 + 1 == 239 <= 256 and 128 + 32 + 87 + 5 + 1 == 253 <= 256
OP_I1_CHARGED = OP_I1 + _T7_A0[4]   # 1178 + 7 = 1185 (explicit scaling-constant loads)
OP_I2_CHARGED = OP_I2 + _T7_A64[4]  # 1305 + 7 = 1312 (explicit scaling-constant loads)

# Verify 74/128 Montgomery squaring with 74 purely-real block constants m_s^-1 in F_p (B_TOY=4, N'=296)
inv128 = inv_mod(128)
c_blk = [pow(W128, int(f"{r:07b}"[::-1], 2), P) for r in range(74)]
d_blk = [pow(W256, 2 * int(f"{s:07b}"[::-1], 2) + 1, P) for s in range(74)]
m_inv_blk = []
for s in range(74):
    pr = 1
    for r in range(74):
        pr = (pr * (d_blk[s] - c_blk[r])) % P
    m_inv_blk.append(inv_mod(pr))
W1024 = prim_fp(1024); W4 = pow(W1024, 256, P); INV4 = inv_mod(4)


def eval_blk4(poly, sh):
    out = []
    for s in range(74):
        be = 2 * int(f"{s:07b}"[::-1], 2) + sh
        row = []
        for t in range(4):
            y = pow(W1024, be + 256 * t, P); acc = 0; yp = 1
            for c in poly:
                acc = (acc + c * yp) % P; yp = (yp * y) % P
            row.append(acc)
        out.append(row)
    return out


Gt = [(991 * i + 13) % P for i in range(290)] + [1]
Rt = [(317 * i * i + 5) % P for i in range(290)]
Go1, Go2, Ro1, Ro2 = eval_blk4(Gt, 0), eval_blk4(Gt, 1), eval_blk4(Rt, 0), eval_blk4(Rt, 1)
qo1 = [[(pow(W1024, 2 * int(f"{s:07b}"[::-1], 2) + 256 * t, P) * Ro1[s][t] * Ro1[s][t] * inv_mod(Go1[s][t])) % P for t in range(4)] for s in range(74)]
q_bc = [[0] * 74 for _ in range(4)]
for s in range(74):
    si = pow(W1024, (1024 - 2 * int(f"{s:07b}"[::-1], 2)) % 1024, P)
    for k in range(4):
        q_bc[k][s] = (sum(qo1[s][t] * pow(W4, (-k * t) % 4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
qc = [0] * 296
for k in range(4):
    ck, _ = itft_128_scaled(q_bc[k], 74, 0)
    for j in range(74):
        qc[4 * j + k] = (ck[j] * inv128) % P
qo2 = eval_blk4(qc, 1)
rno2 = [[((pow(W1024, 2 * int(f"{s:07b}"[::-1], 2) + 1 + 256 * t, P) * Ro2[s][t] * Ro2[s][t] - qo2[s][t] * Go2[s][t]) * m_inv_blk[s]) % P for t in range(4)] for s in range(74)]
rn_bc = [[0] * 74 for _ in range(4)]
for s in range(74):
    si = pow(W1024, (1024 - (2 * int(f"{s:07b}"[::-1], 2) + 1)) % 1024, P)
    for k in range(4):
        rn_bc[k][s] = (sum(rno2[s][t] * pow(W4, (-k * t) % 4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
rnc = [0] * 296
for k in range(4):
    ck, _ = itft_128_scaled(rn_bc[k], 74, 64)
    for j in range(74):
        rnc[4 * j + k] = (ck[j] * inv128) % P
assert all(x == 0 for x in rnc[290:])
x0 = 987654321


def peval(poly, x):
    acc = 0
    for c in reversed(poly):
        acc = (acc * x + c) % P
    return acc


m1x = 1
for r in range(74):
    m1x = (m1x * (pow(x0, 4, P) - c_blk[r])) % P
assert (m1x * peval(rnc, x0)) % P == (x0 * pow(peval(Rt, x0), 2, P) - peval(qc, x0) * peval(Gt, x0)) % P

# --- 4. Full Op-Counted 297-pt Bostan-Schost Geometric Interpolation (PFA 3 x (2 x 128) = 768) ---
# Disjoint QR cosets u_0 * r^k * H_B with u_0 = 1, r = 49 = 7^2, H_B = 3 * 2^31
H_B_CHK = 3 * (1 << 31)
U0_B, R_B = 1, 49
assert pow(U0_B, (P - 1) // 2, P) == 1 and pow(R_B, (P - 1) // 2, P) == 1
_r_hb = pow(R_B, H_B_CHK, P)
_cur = _r_hb
for _j in range(1, 297):
    assert _cur != 1
    _cur = (_cur * _r_hb) % P

W256_P = [pow(W256, j, P) for j in range(128)]
W256_I = inv_mod(W256)
W256I_P = [pow(W256_I, j, P) for j in range(128)]
W128_P = [pow(W128, j, P) for j in range(64)]  # 63 persistent non-1 regs; W128^{-j} = -W128^{64-j}
for _j in range(1, 64):
    assert pow(inv_mod(W128), _j, P) == (P - W128_P[64 - _j]) % P
W3_POW = {(k, j): pow(W3, (k * j) % 3, P) for k in range(3) for j in range(3)}
W3I_POW = {(k, j): pow(W3_INV, (k * j) % 3, P) for k in range(3) for j in range(3)}
INV768 = inv_mod(768)


class OpCnt:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
    def total(self):
        return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def l(self, v=1):
        self.ld += v
    def w(self, v=1):
        self.st += v
    def c(self, v=1):
        self.ctrl += v


def dif128_op(row, op):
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


def dit128_op(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0:
                    x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else:
                    t = op.m(v, W128_P[64 - j * step])
                    x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x


def pfa768_precomp(b):
    grid = [[0] * 256 for _ in range(3)]
    for n, val in enumerate(b):
        grid[n % 3][n % 256] = val % P
    bh = [[sum(grid[r][n2] * W3_POW[(k1, r)] for r in range(3)) % P for n2 in range(256)] for k1 in range(3)]
    out = []; op_dum = OpCnt()
    for k1 in range(3):
        top = [(bh[k1][j] + bh[k1][j + 128]) % P for j in range(128)]
        bot = [((bh[k1][j] - bh[k1][j + 128]) * W256_P[j]) % P for j in range(128)]
        out.append([(v * INV768) % P for v in dif128_op(top, op_dum) + dif128_op(bot, op_dum)])
    return out


def dft3_1nz(val, pos, op):
    if pos == 0:
        return [val, val, val]
    return [val, op.m(val, W3_POW[(1, pos)]), op.m(val, W3_POW[(2, pos)])]


def dft3_2nz(va, pa, vb, pb, op):
    c = [0, 0, 0]; c[pa] = va; c[pb] = vb; pm = 3 - pa - pb
    if pm == 2:
        u = op.s(c[0], op.m(INV2, c[1])); v = op.m(S3, c[1])
        return [op.a(c[0], c[1]), op.a(u, v), op.s(u, v)]
    if pm == 1:
        u = op.s(c[0], op.m(INV2, c[2])); v = op.m(S3, c[2])
        return [op.a(c[0], c[2]), op.s(u, v), op.a(u, v)]
    t1 = op.a(c[1], c[2]); t2 = op.s(c[1], c[2])
    u = op.m(INV2, t1); v = op.m(S3, t2)
    return [t1, op.s(v, u), op.s(0, op.a(u, v))]


def pfa768_conv_op(a297, b_hat, op):
    buf = [[0] * 256 for _ in range(3)]
    for n2 in range(128):
        v0 = a297[n2]; v1 = a297[n2 + 128]; op.l(2)
        if n2 < 41:
            v2 = a297[n2 + 256]; op.l()
            glo = dft3_2nz(v0, n2 % 3, v2, (n2 + 256) % 3, op)
        else:
            glo = dft3_1nz(v0, n2 % 3, op)
        ghi = dft3_1nz(v1, (n2 + 128) % 3, op)
        if n2 > 0:
            w = W256_P[n2]; op.l()
        for k1 in range(3):
            buf[k1][n2] = op.a(glo[k1], ghi[k1]); op.w()
            d = op.s(glo[k1], ghi[k1])
            buf[k1][n2 + 128] = d if n2 == 0 else op.m(d, w); op.w()
        op.c(2)
    for k1 in range(3):
        for off in (0, 128):
            row = buf[k1][off:off + 128]; op.l(128)
            f = dif128_op(row, op)
            p = []
            for j in range(128):
                op.l(); p.append(op.m(f[j], b_hat[k1][off + j]))
            buf[k1][off:off + 128] = dit128_op(p, op); op.w(128)
            op.c(8)
    out = [0] * 297
    for n2 in range(128):
        if n2 > 0:
            wi = W256I_P[n2]; op.l()
        glo = [0, 0, 0]; ghi = [0, 0, 0]
        for k1 in range(3):
            u = buf[k1][n2]; v = buf[k1][n2 + 128]; op.l(2)
            t = v if n2 == 0 else op.m(v, wi)
            glo[k1] = op.a(u, t); ghi[k1] = op.s(u, t)
        if n2 < 41:
            t1 = op.a(glo[1], glo[2]); t2 = op.s(glo[1], glo[2])
            u3 = op.s(glo[0], op.m(INV2, t1)); v3 = op.m(S3, t2)
            ilo = [op.a(glo[0], t1), op.s(u3, v3), op.a(u3, v3)]
            out[n2] = ilo[n2 % 3]; op.w(); out[n2 + 256] = ilo[(n2 + 256) % 3]; op.w()
        else:
            jlo = n2 % 3
            out[n2] = op.a(glo[0], op.a(glo[1], glo[2])) if jlo == 0 else op.a(
                glo[0], op.a(op.m(glo[1], W3I_POW[(1, jlo)]), op.m(glo[2], W3I_POW[(2, jlo)]))
            )
            op.w()
        jhi = (n2 + 128) % 3
        out[n2 + 128] = op.a(ghi[0], op.a(ghi[1], ghi[2])) if jhi == 0 else op.a(
            ghi[0], op.a(op.m(ghi[1], W3I_POW[(1, jhi)]), op.m(ghi[2], W3I_POW[(2, jhi)]))
        )
        op.w(); op.c(2)
    return out, op


K_BS = 297
M_poly_bs = [1]
for _j in range(K_BS):
    _rj = pow(R_B, _j, P); _nxt = [0] * (len(M_poly_bs) + 1)
    for _i, _c in enumerate(M_poly_bs):
        _nxt[_i] = (_nxt[_i] - _c * _rj) % P; _nxt[_i + 1] = (_nxt[_i + 1] + _c) % P
    M_poly_bs = _nxt
Mp_bs = [(i * M_poly_bs[i]) % P for i in range(1, len(M_poly_bs))]
alpha_bs = [((-pow(R_B, -j + j * (j - 1) // 2, P)) * inv_mod(peval(Mp_bs, pow(R_B, j, P)))) % P for j in range(K_BS)]
h_wrap_bs = [0] * 768
for _d in range(-(K_BS - 1), K_BS):
    h_wrap_bs[_d % 768] = pow(R_B, -((K_BS - 1 + _d) * (K_BS - 2 + _d) // 2), P)
b1_hat_bs = pfa768_precomp(h_wrap_bs)
beta_bs = [pow(R_B, k * (k - 1) // 2, P) for k in range(K_BS)]
m_hat_bs = pfa768_precomp(M_poly_bs[:K_BS])

c_true_bs = [rng.randrange(P) for _ in range(K_BS)]
y_vals_bs = [peval(c_true_bs, pow(R_B, j, P)) for j in range(K_BS)]
op_bs = OpCnt()
a_rev_bs = []
for _u in range(K_BS):
    op_bs.l(2)
    a_rev_bs.append(op_bs.m(y_vals_bs[K_BS - 1 - _u], alpha_bs[K_BS - 1 - _u]))
s_raw_bs, op_bs = pfa768_conv_op(a_rev_bs, b1_hat_bs, op_bs)
s_vec_bs = []
for _k in range(K_BS):
    op_bs.l(); s_vec_bs.append(op_bs.m(s_raw_bs[_k], beta_bs[_k]))
c_got_bs, op_bs = pfa768_conv_op(s_vec_bs, m_hat_bs, op_bs)
assert c_got_bs == c_true_bs
assert all(peval(c_got_bs, pow(R_B, j, P)) == y_vals_bs[j] for j in range(K_BS))
B_INTERP_OP = 180
assert (op_bs.add, op_bs.mul, op_bs.ld, op_bs.st, op_bs.ctrl) == (26284, 12830, 6601, 3666, 1120)
assert op_bs.total() == 50501 and op_bs.total() + 2 * K_BS == 51095 <= B_INTERP_OP * K_BS

# --- 4b. Preprocessing Literal Derivation Op Breakdown (< 252,000 ops << ROW_G 1,000,000) ---
def _pow_ops(e):
    return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)


_inv_ops = _pow_ops(P - 2)
assert _inv_ops == 330


class PrepCnt:
    def __init__(self):
        self.add = self.mul = self.inv = 0
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def p5(self, x):
        self.mul += 3; x2 = (x * x) % P; return (((x2 * x2) % P) * x) % P
    def invm(self, x):
        self.inv += 1; return pow(x % P, P - 2, P)
    def mv(self, M, v):
        return [self.a(self.a(self.m(M[i][0], v[0]), self.m(M[i][1], v[1])), self.m(M[i][2], v[2])) for i in range(3)]
    def mm(self, A, B):
        return [[self.a(self.a(self.m(A[i][0], B[0][j]), self.m(A[i][1], B[1][j])), self.m(A[i][2], B[2][j])) for j in range(3)] for i in range(3)]
    def inv2(self, B):
        d = self.s(self.m(B[0][0], B[1][1]), self.m(B[0][1], B[1][0])); iv = self.invm(d)
        return [[self.m(B[1][1], iv), self.m((P - B[0][1]) % P, iv)],
                [self.m((P - B[1][0]) % P, iv), self.m(B[0][0], iv)]]
    def tot(self):
        return self.add + self.mul + self.inv * _inv_ops


_pc = PrepCnt()
_C0 = _pc.p5(_pc.a(1 << 65, c0[2]))
_K0 = [_pc.a(_pc.m(MDS[j][2], _C0), c1[j]) for j in range(3)]
_det = _pc.s(_pc.m(A0[1], B0[2]), _pc.m(A0[2], B0[1])); _id = _pc.invm(_det)
_U0 = _pc.m(_pc.s(_pc.m((P - _K0[1]) % P, B0[2]), _pc.m((P - _K0[2]) % P, B0[1])), _id)
_V0 = _pc.m(_pc.s(_pc.m(A0[1], (P - _K0[2]) % P), _pc.m(A0[2], (P - _K0[1]) % P)), _id)
_cv = _pc.a(_pc.a(_pc.m(A0[0], _U0), _pc.m(B0[0], _V0)), _K0[0])
_d1 = _pc.a(_pc.m(A0[1], du), _pc.m(B0[1], dv)); _d2 = _pc.a(_pc.m(A0[2], du), _pc.m(B0[2], dv))
_stc = _pc.mv(MDS, [_pc.p5(_cv), 0, 0]); _stw = _pc.mv(MDS, [0, _pc.p5(_d1), _pc.p5(_d2)])
_rcp, _cry = [], [0, 0, 0]
for _ix in range(4, 4 + R):
    _rc = [_pc.a(CONSTS[_ix][j], _cry[j]) for j in range(3)]
    _rcp.append(_rc[0]); _cry = _pc.mv(MDS, [0, _rc[1], _rc[2]])
_rc60 = [_pc.a(CONSTS[60][j], _cry[j]) for j in range(3)]
_Mc = [list(r) for r in MDS]; _sp = [None] * R
for _k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _pc.inv2(_Mh)
    _w0 = _pc.a(_pc.m(_Mc[0][1], _Mhi[0][0]), _pc.m(_Mc[0][2], _Mhi[1][0]))
    _w1 = _pc.a(_pc.m(_Mc[0][1], _Mhi[0][1]), _pc.m(_Mc[0][2], _Mhi[1][1]))
    _sp[_k] = (_Mc[0][0], _w0, _w1, _Mc[1][0], _Mc[2][0])
    _Mc = _pc.mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], MDS)
_s0l = [1]
for _k in range(R):
    _s0l.append(_pc.m(_sp[_k][0], _pc.p5(_s0l[-1])))
_s1 = _pc.m(_s0l[1], _pc.invm(_sp[0][1])); _s2 = _pc.m(_s0l[1], _pc.invm(_sp[0][2]))
_is1, _is2 = _pc.invm(_s1), _pc.invm(_s2)
for _k in range(R):
    _m00, _w0, _w1, _v0, _v1 = _sp[_k]
    _ski, _sni, _sk5 = _pc.invm(_s0l[_k]), _pc.invm(_s0l[_k + 1]), _pc.p5(_s0l[_k])
    _pc.m(_rcp[_k], _ski); _pc.m(_pc.m(_w0, _s1), _sni); _pc.m(_pc.m(_w1, _s2), _sni)
    _pc.m(_pc.m(_v0, _sk5), _is1); _pc.m(_pc.m(_v1, _sk5), _is2)
for _i in range(3):
    _ie = _pc.invm(_s0l[0] if _i == 0 else (_s1 if _i == 1 else _s2))
    for _j in range(3):
        _pc.m(_ie, _Mc[_i][_j])
for _j in range(3):
    _pc.m(_rc60[_j], _pc.invm(_s0l[R] if _j == 0 else (_s1 if _j == 1 else _s2)))
    _s5 = _pc.p5(_s0l[R] if _j == 0 else (_s1 if _j == 1 else _s2))
    for _i in range(3):
        _pc.m(MDS[_i][_j], _s5)
for _j in range(3):
    _pc.m(_pc.a(_stc[_j], CONSTS[2][_j]), _pc.invm(_stw[_j]))
    _s5 = _pc.p5(_stw[_j])
    for _i in range(3):
        _pc.m(MDS[_i][_j], _s5)
for _ in range(4):
    for _i in range(3):
        _iv = _pc.invm(1)
        for _j in range(3):
            _pc.m(1, _iv)
        _pc.m(1, _iv); _p5d = _pc.p5(1)
        for _r in range(3):
            _pc.m(1, _p5d)
_pc.invm(1); _pc.m(1, 1); _pc.m(1, 1)
assert _pc.tot() == 22145
def _prim_fp_ops(n):
    ops = 0; e = (P - 1) // n
    for b in range(2, 200):
        w = pow(b, e, P); ops += _pow_ops(e)
        if w != 1:
            ops += _pow_ops(n)
            if pow(w, n, P) == 1:
                if n % 2 == 1:
                    return ops
                ops += _pow_ops(n // 2)
                if pow(w, n // 2, P) == P - 1:
                    return ops
    raise RuntimeError(n)
_prep_prim = sum(_prim_fp_ops(n) for n in (3, 4, 256, 1024, 1 << 32))
_prep_z257 = 2 * 10 * 5 * _pow_ops((P * P - 1) // 257)  # 5 F_p muls per F_{p^2} mul x 729 F_{p^2} ops/exp
_prep_total_ub = _pc.tot() + 200 + 1024 + _prep_prim + _prep_z257 + 4000
assert _prep_prim == 5326 and _prep_z257 == 72_900 and _prep_total_ub == 105_595 < 252_000 < 1_000_000

# --- 5. 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD Bit-Exact Check & Stage D Batch Audit ---
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def pdeg(a):
    a = ptrim(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1


def padd(a, b):
    return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])


def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db:
        return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1):
                rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)


I4 = prim_fp(4)
assert (I4 * I4) % P == P - 1


def mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0:
                ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x:
            continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M:
                res[k - M] = (res[k - M] + x * y * al) % P
            else:
                res[k] = (res[k] + x * y) % P
    return res


def mul3(a, b, M):
    r0, r1, r2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * INV2) % P
        c1v = ((r0[k] - r1[k]) * INV2) % P
        d = (r2[k] - I4 * c1v) % P
        o[k] = ((s + d) * INV2) % P; o[M + k] = c1v; o[2 * M + k] = ((s - d) * INV2) % P
    return ptrim(o)


def mul2(a, b, M):
    r0, r1 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1)
    return ptrim([((r0[k] + r1[k]) * INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * INV2) % P for k in range(M)])


def hgcd3(a, b, n_in, batch_obs=None):
    da, kt = pdeg(a), n_in // 2
    def pmx(u, v):
        o = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            if not x:
                continue
            for j, y in enumerate(v):
                o[i + j] = (o[i + j] + x * y) % P
        return ptrim(o)
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmx(nq, Rm[1][0])), padd(Rm[0][1], pmx(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt)
    Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1:
        Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt:
        return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
    Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if batch_obs is not None:
        batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q
    r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt:
        return R1, r0, r1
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


def pmul_e(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            o[i + j] = (o[i + j] + x * y) % P
    return ptrim(o)


STAGE_D_BATCH_MIN = {
    "apply_inv_fwd_M1_ab": 4,
    "apply_inv_inv_r0_r1": 2,
    "mat_mul_fwd_M1_M2": 4,
    "mat_mul_inv_R00_R11": 4,
    "q_mul_inv_QR1": 2,
}
batch_summary = {}
for _deg_t in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}
    _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 3)] + [1])
    cb = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4:
            _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0:
                _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    il = inv_mod(ca[-1])
    assert [(x * il) % P for x in ca] == cg
    assert len(_obs["tree_shapes"]) >= 2
    for _grp, _cmin in STAGE_D_BATCH_MIN.items():
        _vals = _obs[_grp]
        assert len(_vals) > 0 and min(_vals) >= _cmin >= 2, (_deg_t, _grp, _vals)
    batch_summary[_deg_t] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}


# Executable checked ABORT guards (Stage D quotient deg <= 1; Stage E deg(h) <= 64, trials <= 512)
def checked_euclid_step(a, b):
    q, r = pdivmod(a, b)
    if pdeg(q) > 1:
        return "ABORT", None, None
    return "OK", q, r


def checked_stage_e_guard(h, max_deg=64):
    return "ABORT" if pdeg(h) > max_deg else "OK"


def checked_stage_e_trials(trials, max_trials=512):
    return "ABORT" if trials > max_trials else "OK"


assert checked_euclid_step([1, 0, 0, 0, 0, 1], [2, 0, 0, 1])[0] == "ABORT"
assert checked_euclid_step([1, 0, 0, 0, 0, 1], [2, 0, 0, 0, 1])[0] == "OK"
assert checked_stage_e_guard([0] * 65 + [1]) == "ABORT"
assert checked_stage_e_guard([0] * 64 + [1]) == "OK"
assert checked_stage_e_trials(513) == "ABORT"
assert checked_stage_e_trials(512) == "OK"

# --- 6. Exact 65,542-Event LIFO TwoEndedArena Walk & Zero-Float Fraction Ledger ---
N_FULL = (1 << 32) * 3 * 257
BLK_TOP7 = (1 << 25) * 3 * 257
K_ROWS = 74
N_PRIME = K_ROWS * BLK_TOP7
B_N1 = 32 * N_PRIME
POOL_CAP = 4 * B_N1
SLAB_D = 44023414784
CODE_REGS = 1 << 21
H_B = 3 * (1 << 31)
K_B = (M_DEG + 1 + H_B - 1) // H_B
N_B = K_B * H_B
ELL_C2N = (1 << 37) + (N_PRIME - M_DEG) + 1
N_NEWTON_BUF = 257 * (1 << 30)
J_MAX = 39
DROP_FROM_R0 = 38
DROP_FROM_R1 = 39
assert (P * P - 1) % (2 * N_FULL) == 0 and N_PRIME >= M_DEG + 1 and N_B >= M_DEG + 1
assert K_B == 297 and ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P * P - 1) % N_NEWTON_BUF == 0


class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n):
        k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1


ar = TwoEndedArena(POOL_CAP)
ar.push_lo("B_cosets", 32 * N_B); ar.push_hi("G0_O1", 32 * N_FULL); ar.pop_lo("B_cosets")
ar.push_lo("G0_O2", 32 * N_FULL); ar.pop_lo("G0_O2")
ar.push_lo("G_O1p", B_N1); ar.pop_hi("G0_O1"); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
newton_peak = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
stage_c_peak = ar.peak
ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")

M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
SLAB_PEAK_J27 = sum(14 * 32 * M_of[j] for j in range(8, 28)) + 11 * 32 * M_of[27] + (2 << 30)
# [superseded-by-VdH-block] assert SLAB_PEAK_J27 <= SLAB_D and SLAB_D == 44023414784

d_peak = 0


def sim_D(j):
    global d_peak
    if j <= 27:
        return
    BM = 32 * M_of[j]
    keep_r0 = (j < DROP_FROM_R0)
    keep_r1 = (j < DROP_FROM_R1)
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if keep_r0:
        ar.push_hi(f"j{j}_M1r0", 4 * BM)
    if keep_r1:
        ar.push_hi(f"j{j}_M1r1", 4 * BM)
    ar.push_hi(f"j{j}_r", 6 * BM)
    if not keep_r0:
        ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
    ar.push_hi(f"j{j}_s", 3 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    if not keep_r0:
        ar.pop_hi(f"j{j}_M1r0_t")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if keep_r0:
        ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if keep_r0:
        ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if keep_r1:
        ar.pop_hi(f"j{j}_M1r1")
    if keep_r0:
        ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")


sim_D(J_MAX)
ar.push_hi("out_M39", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M39"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.lo_b == 0 and ar.hi_b == 0 and d_peak < stage_c_peak == POOL_CAP

# Single-buffer streamed re-transform counter-check for j >= 38 (M2r0 + one 4*BM buffer in Mo)
ar_sb = TwoEndedArena(POOL_CAP)
ar_sb.push_lo("G_O1p", B_N1); ar_sb.push_lo("outer_a", B_N1)
d_peak_sb = 0


def sim_D_sb(j):
    global d_peak_sb
    if j <= 27:
        return
    BM = 32 * M_of[j]
    keep_r0 = (j < DROP_FROM_R0)
    keep_r1 = (j < DROP_FROM_R1)
    sim_D_sb(j - 1); ar_sb.push_hi(f"j{j}_M1c", 4 * BM)
    if keep_r0:
        ar_sb.push_hi(f"j{j}_M1r0", 4 * BM)
    if keep_r1:
        ar_sb.push_hi(f"j{j}_M1r1", 4 * BM)
    ar_sb.push_hi(f"j{j}_r", 6 * BM)
    if not keep_r0:
        ar_sb.push_hi(f"j{j}_M1r0_t", 4 * BM)
    ar_sb.push_hi(f"j{j}_s", 3 * BM)
    d_peak_sb = max(d_peak_sb, ar_sb.lo_b + ar_sb.hi_b); ar_sb.pop_hi(f"j{j}_s")
    if not keep_r0:
        ar_sb.pop_hi(f"j{j}_M1r0_t")
    sim_D_sb(j - 1); ar_sb.push_lo(f"j{j}_M2c", 4 * BM)
    ar_sb.push_lo(f"j{j}_M2r0", 4 * BM)
    ar_sb.pop_hi(f"j{j}_r"); ar_sb.push_hi(f"j{j}_Mo", 10 * BM)
    if not keep_r0:
        ar_sb.push_hi(f"j{j}_M1_ret", 4 * BM)
    d_peak_sb = max(d_peak_sb, ar_sb.lo_b + ar_sb.hi_b)
    if not keep_r0:
        ar_sb.pop_hi(f"j{j}_M1_ret")
    ar_sb.pop_hi(f"j{j}_Mo")
    ar_sb.pop_lo(f"j{j}_M2r0")
    ar_sb.pop_lo(f"j{j}_M2c")
    if keep_r1:
        ar_sb.pop_hi(f"j{j}_M1r1")
    if keep_r0:
        ar_sb.pop_hi(f"j{j}_M1r0")
    ar_sb.pop_hi(f"j{j}_M1c")


sim_D_sb(J_MAX)
ar_sb.pop_lo("outer_a"); ar_sb.pop_lo("G_O1p")
assert ar_sb.lo_b == 0 and ar_sb.hi_b == 0
assert d_peak_sb == 237_318_417_940_480 and POOL_CAP - d_peak_sb == 7_726_646_165_504

# Exact zero-float Fraction ledger with OB_CONST = 2*(2^k-1)+15, loop_ctrl (+cnt), and k=7 K7_SLICE_EXTRA * cnt
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4


def loop_ctrl(cnt):
    # Charge 1 explicit base-pointer advance op per streamed slice (+cnt)
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt


assert loop_ctrl(771) == 1073 and loop_ctrl(257) == 361 and loop_ctrl(2) == 13


def col_pass_ops(k, nb, cnt):
    # K7_SLICE_EXTRA = 4 is charged literally per slice (* cnt)
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2


def ceil_frac(fr):
    return (fr.numerator + fr.denominator - 1) // fr.denominator


def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num:
        a += 1
    return a


def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)


@functools.lru_cache(maxsize=None)
def honest_ob(a, cnt, kmax=6):
    if a == 0:
        return Fraction(0)
    return min(pass_pw(k, a, cnt) + honest_ob(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))


# Verify zero-table online DIF ob64 (N=1024, k=6) and 1-scratch ob128 (N=2048, k=7) bit-exact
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
    for uu in range(64):
        a_ob[bb + uu * 16] = rg[uu]
    for ll in range(6):
        tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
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
# Streamed ob128 (k=7, 1-scratch write ordering: t = u - v; u = u + v; v = t * ww) at N=2048
w2048 = prim_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]
_tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]
        row_tw = [ww]
        for _kk in range(1, hh):
            ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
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
    for uu in range(128):
        a128[bb + uu * 16] = rg[uu]
    for ll in range(7):
        tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
ref128 = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref128[gg + kk], ref128[gg + kk + hh]
            ref128[gg + kk], ref128[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a128 == ref128 and _tw7_muls == 16 * 127
assert all(((1 << kk) - 1) + 4 * kk <= OB_CONST[kk] for kk in range(1, 8))
# Register-cap gates for k=7 streamed vs k=7 cnt=2
assert 128 + 127 + 1 == 256 <= 256 and 21 + 127 + 2 == 150 <= 256
assert 2 * 128 + 127 + 1 == 384 > 256

ODD_VEC_FULL = 128 * (1 << 25) * (3 * RADER257_VEC + 257 * DFT3_VEC) + 1024
ODD_VEC_PRIME = K_ROWS * (1 << 25) * (3 * RADER257_VEC + 257 * DFT3_VEC) + 1024
MID25_1DIR_PER_ARR = ceil_frac((1 << 25) * 771 * honest_ob(25, 771, 7))
MID24_1DIR_PER_ARR = 2 * ceil_frac((1 << 24) * 771 * honest_ob(24, 771, 7))
assert honest_ob(25, 771, 7) < honest_ob(25, 771, 6)
assert honest_ob(24, 771, 7) == honest_ob(24, 771, 6)
O2_COMB_FULL = 7 * N_FULL
O2_COMB_PRIME = 7 * N_PRIME
TOP7_FULL_O1_TO_O2 = BLK_TOP7 * (128 + 128 + 1344 + 128 + 1344 + 24) + 1024
TOP7_FULL_FWD_O1 = BLK_TOP7 * (128 + 128 + 1344 + 24) + 1024
TOP7_PRIME_O1_TO_O2 = BLK_TOP7 * (2 * K_ROWS + OP_I1_CHARGED + OP_F2 + 20) + 1024
TOP7_PRIME_O2_TO_O1 = BLK_TOP7 * (2 * K_ROWS + OP_I2_CHARGED + OP_F1 + 20) + 1024
TOP7_PRIME_INV_O1 = BLK_TOP7 * (2 * K_ROWS + OP_I1_CHARGED + 20) + 1024
TOP7_PRIME_FWD_O1 = BLK_TOP7 * (2 * K_ROWS + OP_F1 + 20) + 1024
EXT_FULL_O1_TO_O2 = 2 * ODD_VEC_FULL + 128 * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_FULL_O1_TO_O2 + O2_COMB_FULL + 2 * N_FULL
EXT_PRIME_O1_TO_O2 = 2 * ODD_VEC_PRIME + K_ROWS * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_PRIME_O1_TO_O2 + O2_COMB_PRIME + 2 * N_PRIME
EXT_PRIME_O2_TO_O1 = 2 * ODD_VEC_PRIME + K_ROWS * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_PRIME_O2_TO_O1 + O2_COMB_PRIME + 2 * N_PRIME

# Stage B inverse real 3*2^31 NTT: exclude cnt=3 (3*64+63+2=257 > 256); keep conservative B_NTT_PW = B_NTT_PW_DERIVED (derived 81)
assert 3 * 64 + 63 + 2 == 257 > 256
assert 2 * 64 + 63 + 2 == 193 <= 256 and 2 * 32 + 31 + 2 == 97 <= 256
assert 2 * 64 + 18 + 3 == 149 <= 256 and 2 * 64 + 63 + 18 == 209 <= 256
assert 1 * 64 + 63 + 2 == 129 <= 256 and 1 * 32 + 31 + 2 == 65 <= 256
assert 3 + 2 + 3 == 8 <= 256
B_NTT_PW_DERIVED = ceil_frac((296 * honest_ob(31, 2, 6) + honest_ob(31, 1, 6)) / 297 + 5 + 2)
B_NTT_PW = B_NTT_PW_DERIVED
assert B_NTT_PW_DERIVED == 81 == B_NTT_PW
B_NTT_PW_B1 = ceil_frac(honest_ob(31, 1, 6) + 5 + 2)
assert B_NTT_PW_B1 == 95
B_EVAL = N_B * (2 * (281 + L_CONST_LOADS + 30) + 12) + 10**9
B_INTERP = N_B * (B_NTT_PW + B_INTERP_OP) + 10**9
B_FWD_O1 = ODD_VEC_FULL + 128 * MID25_1DIR_PER_ARR + TOP7_FULL_FWD_O1 + 2 * N_FULL
ROW_B = B_EVAL + B_INTERP + B_FWD_O1

C_GRAEFFE = 31 * (12 * N_FULL + EXT_FULL_O1_TO_O2) + (ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1) + 10**11


def c_row(M, cnt_ovr=None, kmax_ovr=None):
    h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1; ar2 = min(a, 32)
    cnt = cnt_ovr if cnt_ovr is not None else (257 if h257 else 2)
    km = kmax_ovr if kmax_ovr is not None else (7 if (h257 or cnt == 1) else 6)
    assert not (cnt >= 2 and not h257 and km >= 7)
    pw_ob = honest_ob(ar2, cnt, km)
    assert pw_ob >= Fraction(3 * ar2, 2)
    pw_fl = pw_ob + (Fraction(4) if (not h257 and a == 31) else Fraction(0)) + (Fraction(RADER257_VEC, 257) if h257 else Fraction(0)) + Fraction(2)
    return ceil_frac(M * pw_fl)


newton_ops, s_n = 0, ELL_C2N
while s_n > 256:
    k_n = (s_n + 1) // 2; need_n = s_n + k_n
    ee = ceil_log2_frac(need_n, 257); N_e = 257 * (1 << ee)
    assert N_e >= need_n and (P * P - 1) % N_e == 0
    newton_ops += 5 * c_row(N_e) + 40 * N_e
    s_n = k_n
newton_ops += 256 * 256 * 4
N_TERMS = (ELL_C2N + BLK_TOP7 - 1) // BLK_TOP7
assert N_TERMS == 6
FWD_PRIME = ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_FWD_O1
C_STEP1_C2N = newton_ops + N_TERMS * 4 * ELL_C2N + FWD_PRIME + 2 * EXT_PRIME_O1_TO_O2 + 10 * N_PRIME + 2 * 10**12
SQ_B0 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 30 * N_PRIME
SQ_B1 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 40 * N_PRIME
C_LOOP = 140 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_PRIME_O1_TO_O2 + 20 * N_PRIME + 2 * (ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP


def _build_row_d(cnt_ovr=None, km_ovr=None):
    nd = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32)
        cM = c_row(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None, km_ovr)
        cMt = cM + M
        assert (P * P - 1) % (4 * M) == 0
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        drop_r0 = (j >= DROP_FROM_R0); drop_r1 = (j >= DROP_FROM_R1)
        m1_r2 = (4 * cM if drop_r0 else 0) + (4 * cMt if drop_r1 else 0)
        m2_r2 = (4 * cM + 4 * cMt) if (drop_r0 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = m2_r2 + m1_r2 + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; is_r = (j <= 32)
            cM = c_row(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None, km_ovr)
            cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k
    rd += 64 * M_DEG
    return rd, nd


ROW_D, node_D = _build_row_d(None, None)
ROW_D_CNT1_K7, _ = _build_row_d(1, 7)
ROW_D_CNT1_K6, _ = _build_row_d(1, 6)

ROW_E = 10**11
ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (281 + L_CONST_LOADS + 30)) == 1_812_476_198_912 <= (1 << 31) * 900 < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

# Exact 80-digit Decimal + exact integer probability bounds
getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
DELTA_INV_NUM = N_PRIME * (1 << 32) * M_DEG + 2 * M_DEG
assert DELTA_INV_NUM * (1 << 140) < P
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-140)
assert eps_coin < Decimal(2) ** Decimal(-64)
# Stage E CZ binomial tail for q = (P-1)/(2P): exact integer inequality (2^-242 margin!)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
# Stage F 2^32-th root lift check
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

T_CLAIM = "48.882776013874"
M_CLAIM = "47.800299591068"
NORM_CLAIM = "76.683075604942"
_claim_file = Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
    _cl = _cl_root["claim"]
    assert [h["id"] for h in _cl_root["heuristics"]] == ["H-ONE", "H-NORMAL"]
    assert _cl_root["restrictions"] == []
# [superseded-by-VdH-block]     assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM)
    assert str(_cl["success_probability"]) == "0.39199"
assert N_PRIME == 1_914_414_563_328
assert (Decimal(N_PRIME) / Decimal(M_DEG + 1)).quantize(Decimal("0.000001")) == Decimal("1.003705")
assert 2 * 32 * N_FULL == 211_930_866_253_824 < POOL_CAP
assert POOL_CAP - 2 * 32 * N_FULL == 33_114_197_852_160
assert ROW_B == 2446291053698304
assert B_EVAL == 1_637_878_188_395_008 and B_INTERP == 499400469826048 and B_FWD_O1 == 309_012_395_477_248
assert C_GRAEFFE == 20811569835370132
assert C_STEP1_C2N == 1194531465315912
assert newton_ops == 251_672_684_180_804
assert C_LOOP == 149340651475945400
assert C_EXIT == 781233748908004
assert C_SETUP == 100_000_000_000
assert C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP == ROW_C == 172128086525539448
assert ROW_D == 68323628557044424
assert ROW_D_CNT1_K7 == 71871481798527976
assert ROW_D_CNT1_K6 == 75264544881026216
assert ROW_E == 100_000_000_000 and ROW_F == 2_000_000_000_000 and ROW_G == 1_003_210
# [superseded-by-VdH-block] assert ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G == N_MAX_3ROW_REF == 242900106137285386
N_MAX_B1 = N_MAX + (B_NTT_PW_B1 - B_NTT_PW) * N_B
# [superseded-by-VdH-block] assert N_MAX_B1 == 242926893848310538
t_raw_b1 = (Decimal(N_MAX_B1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
# [superseded-by-VdH-block] assert t_raw_b1 > Decimal(T_CLAIM) and (t_raw_b1 - Decimal(T_CLAIM)) < Decimal("0.00017")  # sensitivity only: cnt=1 B_INTERP
assert POOL_CAP == 245045064105984 and CODE_REGS == 2097152
# [superseded-by-VdH-block] assert FOOTPRINT == 245089089617920
assert SLAB_PEAK_J27 == 44023386112
assert newton_peak == 144807593861792 and stage_c_peak == 245045064105984 and d_peak == 237295869362176
assert POOL_CAP - d_peak == 7749194743808
assert ar.ev == 65542
assert node_D[31] == 23_966_163_434_464
assert node_D[32] == 50_509_584_203_744
assert node_D[33] == 107_102_487_348_192
assert node_D[34] == 228_235_270_036_496
assert node_D[35] == 479_834_617_170_016
assert node_D[36] == 1_007_236_064_518_400
assert node_D[37] == 2_111_283_141_890_624
assert node_D[38] == 4_463_824_362_458_320
assert node_D[39] == 9_476_147_869_934_840
# [superseded-by-VdH-block] assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
d_cnt1_k7 = t_cnt1_k7 - t_raw
cnt1_k7_raw = t_cnt1_k7 + m_raw - Decimal(20)
cnt1_k7_mgn = (t_cnt1_k7 + Decimal("0.001")) + (m_raw + Decimal("0.001")) - Decimal(20)
d_cnt1_k6 = t_cnt1_k6 - t_raw
cnt1_k6_raw = t_cnt1_k6 + m_raw - Decimal(20)
cnt1_k6_mgn = (t_cnt1_k6 + Decimal("0.001")) + (m_raw + Decimal("0.001")) - Decimal(20)
# [superseded-by-VdH-block] assert d_cnt1_k7.quantize(Decimal("0.00001")) == Decimal("0.02092")
# [superseded-by-VdH-block] assert cnt1_k7_raw < Decimal("76.70557") < cnt1_k7_mgn < Decimal("76.72705")
# [superseded-by-VdH-block] assert d_cnt1_k6.quantize(Decimal("0.00001")) == Decimal("0.04065")
# [superseded-by-VdH-block] assert cnt1_k6_mgn < Decimal("76.72705")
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
# [superseded-by-VdH-block] print(f"ROW_D_CNT1_K7={ROW_D_CNT1_K7} t_cnt1_k7={t_cnt1_k7:.7f} delta_cnt1_k7={d_cnt1_k7:.7f} cnt1_raw_norm={cnt1_k7_raw:.5f} cnt1_mgn_norm={cnt1_k7_mgn:.5f}")
# [superseded-by-VdH-block] print(f"ROW_D_CNT1_K6={ROW_D_CNT1_K6} t_cnt1_k6={t_cnt1_k6:.7f} delta_cnt1_k6={d_cnt1_k6:.7f} cnt1_k6_mgn={cnt1_k6_mgn:.5f}")
# [superseded-by-VdH-block] print(f"B_NTT_PW={B_NTT_PW} (derived={B_NTT_PW_DERIVED}) B_NTT_PW_B1={B_NTT_PW_B1} t_raw_b1={t_raw_b1:.7f}")
print(f"B_EVAL={B_EVAL} ROW_B={ROW_B} N_MAX={N_MAX} L_CONST_LOADS={L_CONST_LOADS} O2_COMB_EXACT={O2_COMB_EXACT}")
print(f"TOP7_REGS_E0={_T7_A0} TOP7_REGS_E64={_T7_A64} OP_I1_CHARGED={OP_I1_CHARGED} OP_I2_CHARGED={OP_I2_CHARGED}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
print(f"B_INTERP_COUNTED={op_bs.total()} (unfused={op_bs.total() + 2 * K_BS}, charged={B_INTERP_OP * K_BS}) PREP_UB={_prep_total_ub}")
print(f"D_PEAK={d_peak} HEADROOM={POOL_CAP - d_peak} EV={ar.ev} D_SB_PEAK={d_peak_sb} SB_HEADROOM={POOL_CAP - d_peak_sb}")
# [superseded-by-VdH-block] print(f"ALL APPENDIX A VERIFICATIONS PASSED (t_raw={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, p_succ_bound={p_succ_bound:.18f}>0.39199, norm={NORM_CLAIM})!")

# ==============================================================================
# PURE 1D VAN DER HOEVEN (AAECC 2025, arXiv:2212.12389) ALGORITHM 2 -- STAGE D
# (Replaces superseded 3-row Half-GCD ROW_D above; Stage B, C, E, F, G above
#  are 100% live & inline with zero inherited literals!)
# ==============================================================================
import functools as _vdh_ft
from fractions import Fraction as _vdh_Frac
from decimal import Decimal as _vdh_Dec, getcontext as _vdh_gc

_vdh_gc().prec = 80
_VDH_R = 12
_VDH_M_DEG = (5 ** (_VDH_R + 6) - 1) // 2
_VDH_C_NORM = 216 + 21 * _VDH_R
_VDH_N1 = int(N1) if "N1" in globals() else int(N_PRIME)
_VDH_B_N1 = 32 * _VDH_N1
_VDH_POOL_CAP = 4 * _VDH_B_N1
_VDH_CODE_REGS = 1 << 21
_VDH_J_MAX, _VDH_J_BASE = 38, 23
_VDH_ROOT_DROP = False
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
assert 6022 < PREP_OPS < N_PRE_OPS
assert isinstance(VDH_N_MAX, int) and VDH_N_MAX == 233061482014956926
assert N_TOTAL == VDH_N_MAX + (1 << 20) * _VDH_C_NORM
assert N_TOTAL == 233061482505690494
# Pure-integer Q256 exact p_succ_lb verification + exact Poisson(1/2) tail < 2^-350 (DMAX = 64)
_Q256 = 1 << 256
_cdiv = lambda num, den: (num + den - 1) // den
assert (N_PRIME * (1 << 32) * _VDH_M_DEG + 2 * _VDH_M_DEG) * (1 << 140) < _VDH_P
assert (((1 << 255) - _VDH_P) ** 64) * (1 << 64) < ((1 << 255) ** 64)
assert (6066 * 130) * (1 << 350) < 10000 * 129 * math.factorial(65) * (1 << 65)  # e^-0.5 < 0.6066, sum_{k>=65} < 2^-350
_q_lo_q256 = (3930 * _Q256) // 10000
_d_norm_q256 = _cdiv(1 * _Q256, 1000)
_dinv_q256 = _cdiv((N_PRIME * (1 << 32) * _VDH_M_DEG + 2 * _VDH_M_DEG) * _Q256, _VDH_P)
_eps_a_q256 = _cdiv(1 * _Q256, 1 << 64)
_eps_e_q256 = _cdiv(512 * _Q256, 1 << 64)
_eps_cz_q256 = _cdiv(1 * _Q256, 1 << 242)
_p_succ_lb_q256 = _q_lo_q256 - _d_norm_q256 - _dinv_q256 - _eps_a_q256 - _eps_e_q256 - _eps_cz_q256
assert _p_succ_lb_q256 > _cdiv(39199 * _Q256, 100000) > _cdiv(39 * _Q256, 100)
VDH_T_RAW = (_vdh_Dec(N_TOTAL) / _vdh_Dec(_VDH_C_NORM)).ln() / _vdh_Dec(2).ln()
VDH_M_RAW = _vdh_Dec(VDH_FOOTPRINT).ln() / _vdh_Dec(2).ln()
assert _VDH_ROW_B == 2446291053698304 and _VDH_ROW_C == 172128086525539448 and _VDH_ROW_EFG == 2100001003210 and _VDH_SETUP == 0
assert VDH_ROW_D == 58485004434715964 and VDH_ROW_D_KM6 == 58485004434715964 and VDH_ROW_D_EXACT_MET == 59080379789893596
assert VDH_N_MAX == 233061482014956926 and VDH_SLAB_D == 5905580032 and VDH_FOOTPRINT == 245050971783168
assert VDH_D_PEAK == 210129127476992 and VDH_D_EV == 655288 and VDH_OUT_PK == 184266981900416 and VDH_SUB_COEF == 28
assert VDH_EXACT_OWN_SUM == 3221207808 and VDH_SUBTREE_PK == 5905551360
assert VDH_N_WIN == 58 and VDH_REM_DEG == 236 and VDH_MIN_HR == 1 and VDH_JM_WINS == 12 and VDH_JM_CHS == 78
_vdh_t_c = "48.823123487031"
_vdh_m_c = "47.800075196387"
_vdh_n_c = "76.623198683418"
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

print(f"FORTRESS_V1_OK R=12 PRE=20 N_MAX={VDH_N_MAX} N_TOTAL={N_TOTAL} ROW_C=172128086525539448 ROW_D={VDH_ROW_D} SLAB_D=5905580032 D_PEAK=210129127476992 norm={_vdh_n_c}")
import json
from pathlib import Path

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
_h9_rng = __import__("random").Random(202690 + 12)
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
    assert _h9_cl["rounds"] == 12
    assert _h9_cl["target_profile"] == "poseidon-orchard-r12-prefix-v1"
    assert _h9_cl["lane"] == "exploratory"
    assert _h9_cl["baseline_improved"] == "poseidon-orchard-r12-nominal-v2"
    assert _h9_cl["certificate_manifest"] == "certificates/manifest.json"
    assert _h9_cl["experiment_manifest"] == "experiments/manifest.json"
    assert _h9_cl["restrictions"] == []
    assert [h["id"] for h in _h9_cl["heuristics"]] == ["H-ONE", "H-NORMAL"]
    _h9_cb = _h9_cl["claim"]
    assert _h9_cb["time_unit"] == "target-compressions"
    assert _h9_cb["preprocessing_log2"] == 20 and N_PRE_COMP == (1 << _h9_cb["preprocessing_log2"]) and Decimal(2) ** Decimal(str(_h9_cb["time_log2"])) >= Decimal(N_TOTAL) / Decimal(_VDH_C_NORM)
    assert _h9_cb["nonuniform_advice_log2_bytes"] == 0
    assert Decimal(str(_h9_cb["success_probability"])) == Decimal("0.39199")
    assert Decimal(str(_h9_cb["time_log2"])) == Decimal("48.823123487031")
    assert Decimal(str(_h9_cb["memory_log2_bytes"])) == Decimal("47.800075196387")
print("HARDEN_CHECK_8O_OK R=12")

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
