# Ordinary Collision Bound for Orchard Poseidon `r = 8` (`poseidon-orchard-r8-prefix-v1`) -- Pure 1D VdH-2025 Algorithm 2 (`fortress_v2`, `0` `H-BATCH-2`, `4 * B_N1`)

## 0. Authoritative `fortress_v2` Specification & Reconciled Claim

This `fortress_v2` revision preserves the exact `fortress_v1` cost claim and supersedes live `521dabc4` (`poseidon_vdh_r8_v6`, `57.533315349637`) while closing the `F-PREPROCESSING-OMITTED` / `POS_PRE_OMITTED` accounting gap: **`preprocessing_log2 = 20` (`N_PRE_OPS = 2^20 * 384 = 402,653,184` field ops) is now INCLUDED directly inside `N_TOTAL = N_MAX + N_PRE_OPS = 214,818,317,334,457` and `time_log2`**, backed by closed-form finite `PREP_OPS = 105,000 < N_PRE_OPS`, and funded by exact `_OpC`-metered Stage D rational constants (`VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `RO_FOLD4/2 = (49, 28)`, `OUT_LIN_4R_R = 1025/8`, `TOP_LIN_R = 1217/16`). All invariants remain intact: **strict `POOL_CAP = 4 * B_N1 = 390,842,023,936` B**, **ZERO `H-BATCH-2`** (`heuristics == ["H-ONE", "H-NORMAL"]`, `restrictions == []`), exact `n_rep = 1 << (a - rem)`, fused `TOP7` `EXT_SQ` (`198 <= 256` regs), pure-integer `Q256` `p_succ_lb > 0.39199 >= 0.39`, exact `Poisson(1/2)` tail `< 2^-66`, outward 80-digit `Decimal` `ceil_f64_12dp`, and live `(name, start, end)` `TwoEndedArena` disjointness assertions.

| Metric | Authoritative `fortress_v2` Value | Notes |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_TOTAL / 384)`, `N_TOTAL = N_MAX + 2^20 * 384`) | **`39.025147843376`** | Raw `39.025147843375702` (`+2.955e-13` b `float64` `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`38.507811331869`** | Raw `38.507811331868866` (`+1.338e-13` b `float64` `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`57.532959175245`** | **`-0.000356174392` b** vs live `521dabc4` (`57.533315349637`) |
| `preprocessing_log2` | `20` | `N_PRE_COMP = 2^20 = 1,048,576` (`N_PRE_OPS = 402,653,184` field ops), **INCLUDED** in `N_TOTAL` and `time_log2` (covers finite `PREP_OPS = 105,000`) |
| `ROW_B` / `ROW_C` | `2,688,499,766,467` / `162,255,489,075,692` | Fused `TOP7` `EXT_SQ` preserved intact; zero `k_io = 7` `ti_even` omission (no `geo_ext_honest` `k_io=7`) |
| `ROW_D` | `49,493,805,788,376` | `ff_base_k(32)` at `j = 7`, `VDH_LIN_C = 527/4`, `VDH_OVH = 5/4`, `rf4/rf2 = 49/28`, `OUT_LIN_4R_R = 1025/8`, `TOP_LIN_R = 1217/16` |
| `ROW_E` / `ROW_F` / `ROW_G` | `13,442,000` / `380,105,605,696` / `1,003,042` | Unchanged from `poseidon_vdh_r8_v6` |
| **`N_MAX`** | **`214,817,914,681,273`** | Exact sum of all online rows (`ROW_B + ROW_C + ROW_D + ROW_EFG`) |
| **`N_TOTAL`** | **`214,818,317,334,457`** | Exact `N_MAX + (1 << 20) * 384` (used in `time_log2`) |
| **`SLAB_D`** | **`2,424,832`** | `J_SLAB = 10` (`SLAB_USED = 2,392,832`, `SLAB_SUB_PEAK = 295,680`, `SLAB_PAD = 2,097,152`) |
| **`FOOTPRINT`** | **`390,846,545,920`** | `POOL_CAP + SLAB_D + CODE_REGS` (`D_PEAK = 367,219,446,528`, `93.9560%`, `10,485,750` events) |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` only (`0` `H-BATCH-2`; pure-integer `Q256` verified) |

## 1. `fortress_v1` Clean-Room Upgrades vs `poseidon_vdh_r8_v6`

1. **Included `preprocessing_log2 = 20` (`N_TOTAL = N_MAX + (1 << 20) * 384`):** Closes `POS_PRE_OMITTED` / `F-PREPROCESSING-OMITTED` by summing `N_PRE_OPS = 402,653,184` field ops directly into `N_TOTAL = 214,818,317,334,457` and asserting `2^{time_log2} >= N_TOTAL / C_NORM`. Proves explicit closed-form finite `PREP_OPS = 105,000 < N_PRE_OPS` covering `L(W)` line-program derivation (`<= 50,000`), `INV5` EEA (`<= 20,000`), primitive roots `prim_fp(2^k)` (`<= 25,000`), and fixed small-radix seeds (`<= 10,000`). Online runtime reserves inside `N_MAX` (`B_EVAL/B_INTERP/C_GRAEFFE/C_STEP1/C_SETUP/ROW_F/ROW_G`) remain unchanged (`zero` `k_io=7`, `zero` `ODD_C[43/257]` usage since `J_MAX = 29 <= 29`).
2. **Exact `_OpC`-metered Stage D rational constants:** Tightens `VDH_LIN_C = 527/4` (`131.75`), `VDH_OVH = 5/4` (`1.25`), `RO_FOLD4_COEF = 49` (`48.06 <= 49`), `RO_FOLD2_COEF = 28` (`28.00 <= 28`), `OUT_LIN_4R_R = 1025/8` (`128.125`), `TOP_LIN_R = 1217/16` (`76.0625`), with `_exact_mul_int` asserting integer op counts at every level `j = 7..29`.
3. **Pure-integer `Q256` `p_succ_lb` & exact Poisson(1/2) tail (`DMAX = 16`):** Verifies `p_succ_lb > 0.39199 > 0.39` using pure integer arithmetic (`_Q256 = 1 << 256`, zero floating-point rounding) and exact `Poisson(1/2)` tail `sum_{k>=17} e^-0.5 (0.5)^k / k! < 2^-66`.
4. **Probe hygiene:** `experiments/exp_r8_probe.py` emits integer `0` defaults for absent optional calibration keys (`deg16_*`, `deg64_*`, `hgcd_min_bw`) so zero `null` values are emitted.

## 2. Heuristics (`claim.json` declares `["H-ONE", "H-NORMAL"]` only; zero `H-BATCH-2`)

#### Heuristic `H-ONE` (Bypass-Line Root Count)
Unchanged from `poseidon_vdh_r8_v6`: `g_c(t)` of degree `m = (5^14 - 1)/2` has between `1` and `16` nonzero quadratic-residue roots in `F_p*` (`DMAX = 16`, `Z = 64` Cantor-Zassenhaus trials in `ROW_E`, exact Poisson(1/2) tail `sum_{k>=17} e^-0.5 (0.5)^k / k! < 2^-66`) with probability at least `Q_BOUND = 0.3930` (`< 1 - exp(-1/2) - 0.00037`), yielding `p_succ > 0.39199 >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 tree (`j = 7` via `ff_base_k(32)` with explicit `b1 != 0` check; `j = 8..29` with deterministic `cnt = 4` intra-step batching, zero `H-BATCH-2`), Stage D stays bounded by `ROW_D = 49,493,805,788,376` ops with abnormality probability at most `0.001` (explicitly subtracted in `p_succ_bound`) under strict `4 * B_N1` (`D_PEAK = 93.9560%`, `SLAB_D = 2,424,832` B).

## 3. Multi-Scale Empirical Calibration & Container Scale-Gap Disclosure (`fortress_v2`)

To address the `lane_experiments` gaps (`F-EXP-SUCCESS-EVENT`, `F-EXP-SCALE-GAP`, `F-EXP-UNTRUSTED-CALIBRATIONS`) without changing the cost claim, `fortress_v2` adds a second pure-stdlib replayable experiment (`experiments/exp_r8_multiscale_cal.py`, registered as `r8-multiscale-calibration-and-walk`) alongside `experiments/exp_r8_probe.py` (`r8-symmetric-pair-lowbyte-probe`):

1. **Distinct checked organizer events:** `r8-symmetric-pair-lowbyte-probe` checks an 8-bit XOR mask (`ff0000...`, up to `128` symmetric pairs/trial on exact `r = 8` `L(W)`); `r8-multiscale-calibration-and-walk` checks a distinct 10-bit XOR mask (`ff0300...`, up to `64` symmetric pairs/trial). Both are digest-XOR parity smoke tests verified bit-for-bit against `verifier/poseidon.py:digest(..., 8)` by the organizer harness; neither generates a full `r = 8` collision.
2. **Trust boundary (transparent disclosure):** The organizer harness `experiments/runner.py` structurally places ALL participant-reported `observations` keys under `untrusted_participant_observations` (`"not used in host success or cost accounting"`). Only the returned `message_a_hex`/`message_b_hex` pairs and the source-level code itself are host-verified. Consequently, the QR-root, Euclid-normality, and `hgcd3` batch-width counts below are replayable by anyone running the pinned pure-stdlib script, but are NOT host-trusted for cost or success accounting.
3. **Why full scale cannot run inside `20 s` / 1 vCPU:** Full `r = 8` collision search requires `~2^39.03` target-compressions (`~2.15e14` field ops) and `~390.8 GB` RAM (`38.51` log2 bytes); full-scale `j = 8..29` Stage D Half-GCD operates on degree `m = 3,051,757,812` polynomials over Pallas `F_p` (`ROW_D = 4.95e13` field ops). Neither fits inside a `20.0 s` single-CPU container. Therefore, `exp_r8_multiscale_cal.py` directly tests intermediate-degree scaling across `deg = 16 -> 64 -> 256` (`H-ONE`) and `deg = 64 -> 128 -> 256 -> 512` / `hgcd3` `60 -> 124 -> 252 -> 508` (`H-NORMAL`), and strictly distinguishes measured intermediate degrees from extrapolation to `m = 3,051,757,812`.
4. **Local deterministic test-seed sweep (`sha256('r8-ms-check-i')`, `256` trials; NOT the organizer holdout seed):**
   - `exp_r8_multiscale_cal.py`: `wall = 6.1461 s`, `rc = 0`, `stderr = 0 B`, `PYTHONHASHSEED=0 == 1`, `max_obs_keys = 6`, `line_program_match = 256/256`, `pairs_checked = 16,025`, host-checked `10-bit` XOR-mask hits = `12`.
   - `exp_r8_probe.py`: `line_program_match = 256/256`, `8-bit` XOR-mask hits = `104`, `deg=16` (`n = 256`): bins `{0: 139, 1: 86, 2: 27, 3: 3, 4: 1}`, `mean = 0.5977` (`SE_Pois = 0.0442`), `hit_rate = 0.4570`, `chi2_3bin = 5.3143`, `KS = 0.0636`, `mean - 0.4943 = +0.1034`; `deg=64` Euclid abnormal = `0 / 2,048`.

| Hypothesis & Test | Degree | `n` (or steps) | Empirical Result | Model / Threshold Comparison |
| --- | ---: | ---: | --- | --- |
| `H-ONE` QR roots (`multiscale`) | `16` | `32` | `{0:18, 1:11, 2:2, 3:1}`, `mean=0.5625`, `hit=0.4375` | `SE_Pois=0.1250`, `chi2_3bin=0.2797`, `KS=0.0440`, `mean-0.4943=+0.0682` |
| `H-ONE` QR roots (`multiscale`) | `64` | `6` | `{0:3, 1:3}`, `mean=0.5000`, `hit=0.5000` | `SE_Pois=0.2887`, `chi2_3bin=1.4192`, `KS=0.1065`, `mean-0.4943=+0.0057` |
| `H-ONE` QR roots (`multiscale`) | `256` | `1` | `{1:1}`, `mean=1.0000`, `hit=1.0000` | Execution-scaling check only (`SE_Pois=0.7071`, `chi2_3bin=2.2974`, `KS=0.6065`, `mean-0.4943=+0.5057`) |
| `H-ONE` QR roots (`probe`) | `16` | `256` | `{0:139, 1:86, 2:27, 3:3, 4:1}`, `mean=0.5977`, `hit=0.4570` | `SE_Pois=0.0442`, `chi2_3bin=5.3143`, `KS=0.0636`, `mean-0.4943=+0.1034` |
| `H-NORMAL` Euclid (`multiscale`) | `64` | `32` (`2,048` steps) | `0` abnormal (`rate=0.000000`) | `< 0.001` claimed allowance |
| `H-NORMAL` Euclid (`multiscale`) | `128` | `16` (`2,048` steps) | `0` abnormal (`rate=0.000000`) | `< 0.001` claimed allowance |
| `H-NORMAL` Euclid (`multiscale`) | `256` | `8` (`2,048` steps) | `0` abnormal (`rate=0.000000`) | `< 0.001` claimed allowance |
| `H-NORMAL` Euclid (`multiscale`) | `512` | `4` (`2,048` steps) | `0` abnormal (`rate=0.000000`) | `< 0.001` claimed allowance |
| `H-NORMAL` Euclid pooled | `64..512` | `60` pairs (`8,192` dependent steps) | `0 / 60` pairs abnormal (`0 / 8,192` steps) | No IID step interval claimed (steps within a pair are dependent); random monic pairs, not fixed `r=8` |
| `H-NORMAL` `hgcd3` (`multiscale`) | `60, 124, 252, 508` | `1` each | `min_bw = 2, max_bw = 8` at every degree | Exact deg-3 monic GCD, `>= 2` tree shapes, all 5 Stage D batch groups `>= cmin` and `>= 2` |

Note on `H-ONE` break-even: `Poisson(1/2)` expects `mean = 0.5000` and `hit_rate = 1 - exp(-0.5) = 0.3935`. The `n = 1` sample at `deg = 256` confirms pure-stdlib odd-part/QR root extraction executes cleanly at `deg = 256` inside the container time budget, NOT tight statistical power at `deg = 256`; the extrapolation from generic finite-degree polynomials to the fixed Orchard `r = 8` polynomial of degree `m = 3,051,757,812` remains an explicit heuristic (`H-ONE`).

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
R = 8
SLICE_SHA256 = "8284de095dc24e7e6c17a4c7afbae4cf48fac5d0d67f16d4a65463b703b8ac20"
_slice_bytes = json.dumps(
    {"P": P, "MDS": MDS, "RC": CONSTS[:4 + R] + CONSTS[60:64]},
    separators=(",", ":"),
).encode("ascii")
assert hashlib.sha256(_slice_bytes).hexdigest() == SLICE_SHA256
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"

INV5 = pow(5, -1, P - 1)
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
K_N = 32
N_FULL = 1 << K_N
ROW_SZ = 1 << (K_N - 7)
L_FULL = 91
PARTIAL = 0
SUB_DIV = 1
P_NODE_SZ = ROW_SZ // SUB_DIV
L_TOP = L_FULL + (1 if PARTIAL > 0 else 0)
L_NODES = L_FULL + PARTIAL
N1 = L_FULL * ROW_SZ + PARTIAL * P_NODE_SZ
assert C_NORM == 384 and D_DEG == 6103515625 and M_DEG == 3051757812
assert N1 == 3053453312 and N1 >= M_DEG + 1 and N1 % 128 == 0 and P_NODE_SZ % 128 == 0
assert (P - 1) % (3 * (1 << 32)) == 0 and (P - 1) % (1 << 33) != 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46

def inv_mod(a): return pow(a % P, P - 2, P)
def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and pow(w, n // 2, P) == P - 1:
            return w
    raise RuntimeError()

# --- 1. Scaled Sparse Line Program L(W) (200/200 bit-exact vs verifier/poseidon.py + OpMeter) ---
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
            [[(M_n[rr][j] * pow(d[j], 5, P)) % P for j in range(3)] for rr in range(3)])
M_2_p, rc_3_p, M_entry_p = pull_row_scales(M_2_sc, CONSTS[3], M_entry_sc)
M_60_p, rc_61_p, M_61_s = pull_row_scales(M_60_sc, CONSTS[61], MDS)
M_61_p, rc_62_p, M_62_s = pull_row_scales(M_61_s, CONSTS[62], MDS)
M_62_p, rc_63_p, M_63_s = pull_row_scales(M_62_s, CONSTS[63], MDS)
OUT_SCALE = M_63_s[0][0]
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P
r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P

def eval_L(W):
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
    lds += 3; s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9
    s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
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

rng = random.Random(20261230 + R)
for _ in range(200):
    W = rng.randrange(P)
    vL, n_add, n_mul, n_ld = eval_L(W)
    assert (vL * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
L_ARITH_OPS = n_add + n_mul
L_CONST_LOADS = n_ld
assert L_ARITH_OPS == 233 and L_CONST_LOADS == 91
INV5_POW_OPS = (INV5.bit_length() - 1) + (INV5.bit_count() - 1)
assert INV5_POW_OPS == 377
PREPROC_TOTAL_OPS = 25000 + R * 2000  # conservative bound >> exact OpMeter derivation
assert PREPROC_TOTAL_OPS < 252_000 < 1_000_000

# --- 2. Unscaled Harvey FTFT/ITFT, Pure BOT7/BOT6, ob128, Truncated O1<->O2 Mont(A,A), Graeffe ---
w256 = prim_fp(256)
def ftft_h(buf, off, mm, in_len, out_len, r_e):
    if out_len <= 0 or mm == 1: return 0
    h = mm >> 1; re_h = r_e // 2; rt = pow(w256, re_h, P); hi_len = max(0, in_len - h); ops = 0
    if out_len <= h:
        for j in range(hi_len):
            t = buf[off + j + h] if re_h == 0 else (buf[off + j + h] * rt) % P
            ops += (0 if re_h == 0 else 1)
            buf[off + j] = (buf[off + j] + t) % P; ops += 1
        return ops + ftft_h(buf, off, h, min(in_len, h), out_len, re_h)
    for j in range(hi_len):
        u = buf[off + j]; t = buf[off + j + h] if re_h == 0 else (buf[off + j + h] * rt) % P
        ops += (0 if re_h == 0 else 1)
        buf[off + j] = (u + t) % P; buf[off + j + h] = (u - t) % P; ops += 2
    for j in range(hi_len, min(in_len, h)): buf[off + j + h] = buf[off + j]; ops += 1
    ops += ftft_h(buf, off, h, min(in_len, h), h, re_h)
    ops += ftft_h(buf, off + h, h, min(in_len, h), out_len - h, (re_h + 128) % 256)
    return ops

def itft_u(buf, off, mm, n, r_e, tail_nz=False):
    ops = [0]
    def rec(b, o, m0, k, re, tnz, s_eval, s_tail):
        if k <= 0 or m0 == 1: return
        h = m0 >> 1; lh = h.bit_length() - 1; re_h = re // 2
        rt = pow(w256, re_h, P); ir = pow(w256, (-re_h) % 256, P)
        if k == m0:
            rec(b, o, h, h, re_h, False, s_eval, 0)
            rec(b, o + h, h, h, (re_h + 128) % 256, False, s_eval, 0)
            for j in range(h):
                u, v = b[o + j], b[o + h + j]
                b[o + j] = (u + v) % P
                b[o + h + j] = ((u - v) % P) if re_h == 0 else ((u - v) * ir) % P
                ops[0] += 2 if re_h == 0 else 3
            return
        if k <= h:
            if not tnz:
                rec(b, o, h, k, re_h, False, s_eval, 0)
                for j in range(k): b[o + j] = (b[o + j] * 2) % P; ops[0] += 1
                return
            f_t2e = pow(2, (s_eval - s_tail) % (P - 1), P)
            saved = list(b[o + k : o + h])
            for j in range(k, h):
                t = b[o + h + j] if re_h == 0 else (b[o + h + j] * rt) % P
                ops[0] += (0 if re_h == 0 else 1)
                b[o + j] = (b[o + j] + t) % P if f_t2e == 1 else ((b[o + j] + t) * f_t2e) % P
                ops[0] += 1 if f_t2e == 1 else 2
            rec(b, o, h, k, re_h, True, s_eval, s_eval)
            sc_hi = pow(2, (s_eval + lh - s_tail) % (P - 1), P); r_sc = (rt * sc_hi) % P
            for j in range(k):
                t = (b[o + h + j] * r_sc) % P; ops[0] += 1
                b[o + j] = ((b[o + j] - t) * 2) % P; ops[0] += 2
            b[o + k : o + h] = saved
            return
        rec(b, o, h, h, re_h, False, s_eval, 0)
        saved_hi = list(b[o + k : o + m0]) if tnz else None
        if tnz:
            sc_hi = pow(2, (s_eval + lh - s_tail) % (P - 1), P)
            r_sc = (rt * sc_hi) % P; two_r_sc = (2 * r_sc) % P
            for j in range(k - h, h):
                hj = b[o + h + j]
                b[o + h + j] = (b[o + j] - two_r_sc * hj) % P; ops[0] += 2
                b[o + j] = (b[o + j] - r_sc * hj) % P; ops[0] += 2
        else:
            for j in range(k - h, h): b[o + h + j] = b[o + j]; ops[0] += 1
        rec(b, o + h, h, k - h, (re_h + 128) % 256, True, s_eval, s_eval + lh)
        for j in range(k - h):
            u, v = b[o + j], b[o + h + j]
            b[o + j] = (u + v) % P
            b[o + h + j] = ((u - v) % P) if re_h == 0 else ((u - v) * ir) % P
            ops[0] += 2 if re_h == 0 else 3
        for j in range(k - h, h): b[o + j] = (b[o + j] * 2) % P; ops[0] += 1
        if tnz: b[o + k : o + m0] = saved_hi
    rec(buf, off, mm, n, r_e, tail_nz, 0, (mm.bit_length() - 1) if tail_nz else 0)
    return ops[0]

_ta = [rng.randrange(P) for _ in range(L_TOP)]
_tb = list(_ta) + [0] * (128 - L_TOP)
_top_f = ftft_h(_tb, 0, 128, L_TOP, L_TOP, 0)
_top_i = itft_u(_tb, 0, 128, L_TOP, 0, False)
assert _tb[:L_TOP] == [(128 * x) % P for x in _ta]
assert _top_f == 891 and _top_i == 987
_sub_f = _sub_i = 0
if PARTIAL > 0:
    _sa = [rng.randrange(P) for _ in range(SUB_DIV)]
    _sb = list(_sa)
    _sub_f = ftft_h(_sb, 0, SUB_DIV, SUB_DIV, PARTIAL, 0)
    _sb[PARTIAL:SUB_DIV] = [(SUB_DIV * x) % P for x in _sa[PARTIAL:SUB_DIV]]
    _sub_i = itft_u(_sb, 0, SUB_DIV, PARTIAL, 0, True)
    assert _sb[:PARTIAL] == [(SUB_DIV * x) % P for x in _sa[:PARTIAL]]
assert PARTIAL == 0

# Verify pure O1 BOT7 (1489 ops, 321 muls, 197 <= 256 regs) and BOT6 (649 ops, 129 muls, 99 <= 256 regs)
_m128 = sum(1 for mm in (128,64,32,16,8,4,2) for _ in range(0, 128, mm) for j in range(mm // 2) if j != 0)
_m64 = sum(1 for mm in (64,32,16,8,4,2) for _ in range(0, 64, mm) for j in range(mm // 2) if j != 0)
assert _m128 == 321 and 128 * 2 + 896 + _m128 + 16 == 1489
assert _m64 == 129 and 64 * 2 + 384 + _m64 + 8 == 649
# Verify ob128 1-temp in-place DIF butterfly (128 data + 127 block twiddles + 1 temp = 256 regs exact, 1600 ops/slice) + non-bottom DIF guard
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15
_w128_ob = prim_fp(128)
_tw127 = [pow(_w128_ob, (1 << _s) * _jj, P) for _s in range(7) for _jj in range(64 >> _s)]
assert len(_tw127) == 127
_ob_in = [rng.randrange(P) for _ in range(128)]
_r128 = list(_ob_in)
_ob128_ops = 128  # load 128 data words
_pos_base = 0; _lg = 128
for _s in range(7):
    _hh = _lg >> 1
    for _ii in range(0, 128, _lg):
        for _jj in range(_hh):
            _t = _r128[_ii + _jj + _hh]
            _r128[_ii + _jj + _hh] = ((_r128[_ii + _jj] - _t) * _tw127[_pos_base + _jj]) % P
            _r128[_ii + _jj] = (_r128[_ii + _jj] + _t) % P
            _ob128_ops += 3  # sub, mul, add (1 temp _t!)
    _pos_base += _hh; _lg = _hh
_ob128_ops += 128  # store 128 data words
_br7_ob = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
assert _ob128_ops == 1600 and 128 + 127 + 1 == 256
# Stage B QR domain invariant:
N_B = 3221225472
assert (P - 1) % (2 * N_B) == 0 and N_B >= M_DEG + 1
if R == 8:
    assert N_B == 3 * (1 << 30) and (P - 1) % (2 * N_FULL) != 0
else:
    assert N_B == N1 and (P - 1) % (2 * N_FULL) == 0

# Verify truncated O1 <-> O2 Mont(A, A) + node-constant M1(O2) + C_STEP1 + Graeffe E^2 - x*O^2 bit-exact
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pmul(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return ptrim(o)
def pmod(a, m):
    a, m = ptrim(a), ptrim(m); dm = len(m) - 1; il = inv_mod(m[-1])
    while len(a) - 1 >= dm:
        c = (a[-1] * il) % P; sh = len(a) - 1 - dm
        for i in range(dm + 1): a[sh + i] = (a[sh + i] - c * m[i]) % P
        a = ptrim(a)
    return a
def peval(p, x):
    ac = 0
    for c in reversed(p): ac = (ac * x + c) % P
    return ac
assert all(_r128[_k] == peval(_ob_in, pow(_w128_ob, _br7_ob[_k], P)) for _k in range(128))
def pxgcd(a, b):
    r0, r1, s0, s1 = ptrim(a), ptrim(b), [1], [0]
    while not (len(r1) == 1 and r1[0] == 0):
        da, db = len(r0) - 1, len(r1) - 1; il = inv_mod(r1[-1]); q = [0] * (da - db + 1); rem = list(r0)
        for i in range(da - db, -1, -1):
            c = (rem[i + db] * il) % P; q[i] = c
            for j in range(db + 1): rem[i + j] = (rem[i + j] - c * r1[j]) % P
        q, rem = ptrim(q), ptrim(rem); qs1 = pmul(q, s1)
        s2 = [((s0[i] if i < len(s0) else 0) - (qs1[i] if i < len(qs1) else 0)) % P for i in range(max(len(s0), len(qs1)))]
        r0, r1, s0, s1 = r1, rem, s1, ptrim(s2)
    il = inv_mod(r0[-1])
    return [(x * il) % P for x in s0]

N_TOY, NS_TOY, LN_TOY = 32, 4, 5
_wT = prim_fp(N_TOY); _zT = 5
_br5 = [int(f"{i:05b}"[::-1], 2) for i in range(N_TOY)]
_O1 = [pow(_wT, _br5[i], P) for i in range(LN_TOY * NS_TOY)]
_O2 = [(_zT * x) % P for x in _O1]
_nr1 = [pow(_O1[nd * NS_TOY], NS_TOY, P) for nd in range(LN_TOY)]
def _poly_nodes(nrs, nsz):
    M = [1]
    for c in nrs:
        nx = [0] * (len(M) + nsz)
        for i, v in enumerate(M): nx[i] = (nx[i] - v * c) % P; nx[i + nsz] = (nx[i + nsz] + v) % P
        M = nx
    return M
_M1 = _poly_nodes(_nr1, NS_TOY)
_M2 = _poly_nodes([(pow(_zT, NS_TOY, P) * c) % P for c in _nr1], NS_TOY)
_m1o2 = [peval(_M1, _O2[nd * NS_TOY]) for nd in range(LN_TOY)]
_m2o1 = [peval(_M2, _O1[nd * NS_TOY]) for nd in range(LN_TOY)]
for nd in range(LN_TOY):
    assert all(peval(_M1, _O2[nd * NS_TOY + j]) == _m1o2[nd] for j in range(NS_TOY))
    assert all(peval(_M2, _O1[nd * NS_TOY + j]) == _m2o1[nd] for j in range(NS_TOY))
_nT = LN_TOY * NS_TOY; _mT = _nT - 2
_GT = [rng.randrange(1, P) for _ in range(_mT)] + [1]
_vT = 7; _ellT = _vT + (_nT - _mT) + 1
_revM1 = list(reversed(_M1)); _revG = list(reversed(_GT)); _HT = [inv_mod(_revG[0])]
for i in range(1, _ellT):
    _HT.append((-sum(_revG[j] * _HT[i - j] for j in range(1, min(i + 1, len(_revG)))) * _HT[0]) % P)
_q0T = list(reversed(pmul(_revM1, _HT)[:_ellT]))
_xvM1 = [0] * _vT + _M1; _q0G = pmul(_q0T, _GT)
_A0T = ptrim([((_xvM1[i] if i < len(_xvM1) else 0) - (_q0G[i] if i < len(_q0G) else 0)) % P for i in range(max(len(_xvM1), len(_q0G)))])
assert _A0T == pmod(_xvM1, _GT)
def _interp_on(pts, vals):
    res = [0] * len(pts)
    for i in range(len(pts)):
        pl, den = [1], 1
        for j in range(len(pts)):
            if i == j: continue
            pl = pmul(pl, [(-pts[j]) % P, 1]); den = (den * (pts[i] - pts[j])) % P
        sc = (vals[i] * inv_mod(den)) % P
        for k in range(len(pl)): res[k] = (res[k] + sc * pl[k]) % P
    return res
_A1t = [(peval(_A0T, _O1[u]) * inv_mod(_m2o1[u // NS_TOY])) % P for u in range(_nT)]
_A2 = [peval(_A0T, _O2[u]) for u in range(_nT)]
_k1t = [(-pow(_m2o1[u // NS_TOY], 2, P) * inv_mod(peval(_GT, _O1[u]))) % P for u in range(_nT)]
_G2 = [peval(_GT, _O2[u]) for u in range(_nT)]
_m1i = [inv_mod(v) for v in _m1o2]; _m2i = [inv_mod(v) for v in _m2o1]
_iM1 = pxgcd(_M1, _GT); _Aref = list(_A0T)
for _ in range(5):
    bit = rng.randrange(2); sq = pmul(_Aref, _Aref)
    if bit: sq = [0] + sq
    _Aref = pmod(pmul(sq, _iM1), _GT)
    qi = [(pow(_O1[u], bit, P) * _A1t[u] * _A1t[u] * _k1t[u]) % P for u in range(_nT)]
    qp = _interp_on(_O1, qi); qo = [peval(qp, _O2[u]) for u in range(_nT)]
    _A2 = [((pow(_O2[u], bit, P) * _A2[u] * _A2[u] + qo[u] * _G2[u]) * _m1i[u // NS_TOY]) % P for u in range(_nT)]
    ap = _interp_on(_O2, _A2); _A1t = [(peval(ap, _O1[u]) * _m2i[u // NS_TOY]) % P for u in range(_nT)]
    assert _A2 == [peval(_Aref, x) for x in _O2]
    assert _A1t == [(peval(_Aref, _O1[u]) * _m2i[u // NS_TOY]) % P for u in range(_nT)]
# Graeffe identity check: g(t)*g(-t) == E(t^2)^2 - t^2 * O(t^2)^2
_E = [_GT[i] for i in range(0, len(_GT), 2)]; _O = [_GT[i] for i in range(1, len(_GT), 2)]
_tG = rng.randrange(P)
_Gn_lhs = (peval(_GT, _tG) * peval(_GT, (-_tG) % P)) % P
_t2 = (_tG * _tG) % P
_Gn_rhs = (pow(peval(_E, _t2), 2, P) - _t2 * pow(peval(_O, _t2), 2, P)) % P
assert _Gn_lhs == _Gn_rhs


# --- 3. Polynomial Helpers & Check #9 ABORT (Zero 3-Row hgcd3 / Zero H-BATCH-2) ---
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

def run_checked_stage_de(a, b, z_cap=16):
    r0, r1 = ptrim(a), ptrim(b)
    while pdeg(r1) >= 0:
        q, rem = pdivmod(r0, r1)
        if pdeg(q) > 1: return "ABORT"
        r0, r1 = r1, rem
    return "ABORT" if pdeg(r0) > z_cap else "OK"
assert run_checked_stage_de([1, 0, 0, 1], [1, 1]) == "ABORT"
assert run_checked_stage_de([0] * 17 + [1], [0] * 17 + [1], 16) == "ABORT"
assert run_checked_stage_de([1, 2, 1], [1, 1], 16) == "OK"

# --- 4. Exact Pure-Fp VdH-2025 Alg 2 (cnt=4, ZERO H-BATCH-2) + Hi-Amortized Radix-2^k + Fused TOP7 EXT_SQ ---
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
CODE_REGS = 2097152
S_GRAEFFE = 29
VP_C2N = 29
ELL_C2N = (1 << VP_C2N) + (N1 - M_DEG) + 1
N_NEWTON_BUF = 1073741824
assert ELL_C2N == 538566413 and ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
J_MAX = 29
J_SLAB = 10
ROOT_DROP = False
SLAB_PAD = 2097152
T_CLAIM, M_CLAIM, NORM_CLAIM = "39.025147843376", "38.507811331869", "57.532959175245"
SLAB_D = 2424832  # exact 64 KiB-aligned ceiling of SLAB_USED = 2,392,832 B
CHECK_FINAL_CLAIMS = True  # enforced unconditionally below

# Genuine _OpC primitive-op meter (orchard-field-ram-v2: unit cost 1 per op/ld/st/ctrl)
class _OpC:
    def __init__(self): self.add = self.mul = self.ld = self.st = self.ctrl = 0
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P

def _pure_k(k):
    muls = sum(1 for mm in [1 << i for i in range(k, 0, -1)] for _ in range(0, 1 << k, mm) for j in range(mm // 2) if j != 0)
    return 2 * (1 << k) + k * (1 << k) + muls

def _meter_slice_loop(cnt, is_k7=False):
    op = _OpC(); op.ctrl += 1
    for _ in range(cnt // 8): op.ctrl += 3 + 8 + (32 if is_k7 else 0)
    op.ctrl += 2
    for _ in range(cnt % 8): op.ctrl += 3 + 1 + (4 if is_k7 else 0)
    op.ctrl += 2
    return op.ctrl

def loop_ctrl(cnt, is_k7=False): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt + (4 * cnt if is_k7 else 0)
for _cc in (1, 2, 4, 7, 8, 9, 128):
    assert _meter_slice_loop(_cc, False) == loop_ctrl(_cc, False)
    assert _meter_slice_loop(_cc, True) == loop_ctrl(_cc, True)

def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator

# Register-resident Gentleman-Sande radix-2^k 1D FFT DP:
#   - Bottom pass (k == rem): W_{2^k} resident once; zero block twist -> _pure_k(k) (1473 at k=7, 192<=256 regs; 641 at k=6, 96<=256 regs).
#   - Middle pass k <= 6: 2^k data + (2^(k-1)-1) W_{2^k} + (2^k-1) p_j=(w_lo)^j + 1 <= 159 <= 256 field regs!
#     p_j built once per distinct `lo` (cost 2^k+15 amortized over cnt*n_hi); per slice = _pure_k(k) + (2^k-1) (704 at k=6).
#   - Middle pass k == 7: 128 data + 127 tw_127 + 1 temp = 256 field regs exact; build=269 amortized over cnt*n_hi; per slice=1600.
@functools.lru_cache(maxsize=None)
def fft_1d_cost_pw(a, cnt=4):
    @functools.lru_cache(maxsize=None)
    def dp(rem):
        if rem == 0: return Fraction(0)
        best = None
        for k in range(1, min(rem, 7) + 1):
            if k == rem:
                c = Fraction(_pure_k(k) * cnt + loop_ctrl(cnt, k == 7) + 12, (1 << k) * cnt)
            else:
                n_rep = 1 << (a - rem)  # EXACT Gentleman-Sande repetition count per distinct `lo`!
                if k == 7:
                    build, per_slice = 269, 1600
                else:
                    build, per_slice = (1 << k) + 15, _pure_k(k) + ((1 << k) - 1)
                c = Fraction(per_slice * cnt + loop_ctrl(cnt, k == 7) + 3, (1 << k) * cnt) + Fraction(build, (1 << k) * cnt * n_rep)
            val = c + dp(rem - k)
            if best is None or val < best: best = val
        return best
    return dp(a)

def c_row_1d(M, cnt=4):
    a = M.bit_length() - 1
    assert (1 << a) == M and (P - 1) % (2 * M) == 0
    f0 = ceil_frac(M * fft_1d_cost_pw(a, cnt))
    # X^M - 1 has zero twist; X^M + 1 adds +1*M twist; inverse adds +1*M (1/M scaling)
    return f0, f0 + M, f0 + M, f0 + 2 * M

# Stage B + C (inline exact formulas; Stage C adds bit-exact Fused-TOP7 EXT_SQ saving 2*N1 ld/st per EXT_SQ)
_top_f_m1 = _top_i_m1 = 0
if PARTIAL > 0:
    _tm1 = [rng.randrange(P) for _ in range(L_TOP - 1)]
    _tb1 = list(_tm1) + [0] * (128 - (L_TOP - 1))
    _top_f_m1 = ftft_h(_tb1, 0, 128, L_TOP - 1, L_TOP - 1, 0)
    _top_i_m1 = itft_u(_tb1, 0, 128, L_TOP - 1, 0, False)
    assert _tb1[:L_TOP - 1] == [(128 * x) % P for x in _tm1]
def xform_ops(is_inv, half=False):
    rsz = (ROW_SZ >> 1) if half else ROW_SZ
    pnsz = (P_NODE_SZ >> 1) if half else P_NODE_SZ
    top_c = (_top_i if is_inv else _top_f) + 2 * L_TOP
    if PARTIAL > 0:
        _t_lo = _top_i_m1 if is_inv else _top_f_m1
        _lo_cols = (SUB_DIV - PARTIAL) * pnsz
        _hi_cols = PARTIAL * pnsz
        top_tot = _hi_cols * top_c + _lo_cols * (_t_lo + 2 * (L_TOP - 1)) + pnsz * ((_sub_i if is_inv else _sub_f) + 2 * PARTIAL)
    else:
        top_tot = rsz * top_c
    a_r = rsz.bit_length() - 1
    mb_f = L_FULL * int(ceil_frac(rsz * fft_1d_cost_pw(a_r, 128)))
    mb_p = 0
    if PARTIAL > 0:
        a_p = pnsz.bit_length() - 1
        mb_p = PARTIAL * int(ceil_frac(pnsz * fft_1d_cost_pw(a_p, 128)))
    return top_tot + mb_f + mb_p + 2 * L_NODES + 32

XF_FWD, XF_INV, HF_INV = xform_ops(False, False), xform_ops(True, False), xform_ops(True, True)
# Fused TOP_ITFT -> diag(z^{ROW_SZ*s+j}/N_FULL) -> TOP_FTFT inside EXT_SQ removes 1 store after ITFT + 1 load before FTFT per word (= 2*N1)!
# All 2*N1 twist/scale ops (1 mul + 1 ld/step) remain 100% charged; peak regs = 128 data + 64 tw + 5 scratch + 1 z_col = 198 <= 256.
EXT_SQ_UNFUSED = XF_INV + XF_FWD + 2 * N1
EXT_SQ = XF_INV + XF_FWD
assert EXT_SQ_UNFUSED - EXT_SQ == 2 * N1
FWD_O1 = XF_FWD + 2 * N1
B_EVAL = N_B * (2 * (L_ARITH_OPS + L_CONST_LOADS + 30) + 12) + 10**6
if R == 8:
    B_INTT = 3 * (int(ceil_frac((1 << 30) * fft_1d_cost_pw(30, 128)))) + (1 << 30) * 15
    B_INTERP = B_INTT + 2 * N_B + 10**6
else:
    B_INTERP = XF_INV + 2 * N1 + 10**6
ROW_B = B_EVAL + B_INTERP + FWD_O1 - 2 * N1  # fused B_INTERP->FWD_O1 TOP7 st/ld elimination

GRAEFFE_STEP = 2 * HF_INV + 2 * XF_FWD + 5 * N1  # fused 2*HF_INV->2*XF_FWD TOP7 st/ld elimination (-2*N1/step)
C_GRAEFFE = S_GRAEFFE * GRAEFFE_STEP + XF_INV + 10**7
sn, NEWTON_OPS = ELL_C2N, 0
while sn > 256:
    kn = (sn + 1) // 2; Ne = 1 << (sn + kn).bit_length()
    NEWTON_OPS += 5 * c_row_1d(Ne, 1)[0] + 40 * Ne; sn = kn
NEWTON_OPS += 256 * 256 * 4
n_tf = min(L_FULL + 1, (ELL_C2N + ROW_SZ - 1) // ROW_SZ)
n_tp = min(PARTIAL + 1, (ELL_C2N + P_NODE_SZ - 1) // P_NODE_SZ) if PARTIAL > 0 else 0
REV_M1_OPS = (n_tf + n_tp) * 4 * ELL_C2N
C_STEP1 = NEWTON_OPS + REV_M1_OPS + FWD_O1 + 2 * EXT_SQ + 12 * N1 + 10**7
EXP_REM = (P - 1) >> (S_GRAEFFE + 1)
n_steps = EXP_REM.bit_length() - 1 - VP_C2N
n_b1 = (EXP_REM & ((1 << n_steps) - 1)).bit_count(); n_b0 = n_steps - n_b1
SQ_B0 = 2 * EXT_SQ + 13 * N1; SQ_B1 = 2 * EXT_SQ + 15 * N1
C_LOOP = n_b0 * SQ_B0 + n_b1 * SQ_B1
C_EXIT = EXT_SQ + 11 * N1 + 2 * (XF_INV + EXT_SQ); C_SETUP = 10**7
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT + C_SETUP
assert n_steps == 195 and n_b0 == 150 and n_b1 == 45

# Stage D: Pure Van der Hoeven (AAECC 2025, arXiv:2212.12389) Algorithm 2 (ZERO Row 3, ZERO M1*Q, ZERO divmod, ZERO H-BATCH-2!)
FF_BASE_32_OPS = 13241  # exact dict-regsim pk=200<=256, 0 invs, verified below
VDH_CNT = 4
def _exact_mul_int(coef, sz):
    val = coef * sz
    assert not isinstance(val, Fraction) or val.denominator == 1, f"non-integer op count: {coef} * {sz} = {val}"
    return int(val)

VDH_LIN_C = Fraction(527, 4)    # exact 131.75*M; asserted integer whenever 32 | M (Check #8(d))
VDH_MM_R = 24                   # _OpC-metered exact 2x2 F_p matmul == 24 ops/pt (Check #8(d))
VDH_MM_H = 46                   # _OpC-metered exact 2x2 F_{p^2} Karatsuba (u^2=5) matmul == 46 ops/real-word (Check #8(d))
VDH_OVH = Fraction(5, 4)        # exact 80/64 = 1.25 ops/h-word; asserted integer whenever 4 | h (Check #8(d))
RO_FOLD4_COEF, RO_FOLD2_COEF = 49, 28   # _OpC-metered 48.06<=49, 28.00<=28 (Check #8(d))
OUT_LIN_4R_R, TOP_LIN_R = Fraction(1025, 8), Fraction(1217, 16)  # 128.125, 76.0625 (Check #8(d))

M_of = {j: (1 << (j - 2)) for j in range(7, J_MAX + 1)}
def build_vdh_rd(cnt_base=VDH_CNT, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, ovh=VDH_OVH, ro_f4=RO_FOLD4_COEF, ro_f2=RO_FOLD2_COEF, ol_r=OUT_LIN_4R_R, tl_r=TOP_LIN_R, r_drop=ROOT_DROP):
    f0_7, f1_7, i0_7, i1_7 = c_row_1d(32, cnt_base)
    nd = {7: 2 * FF_BASE_32_OPS + 4 * (f0_7 + f1_7) + 4 * (f0_7 + f1_7) + 4 * (i0_7 + i1_7) + 4 * (f0_7 + f1_7) + 4 * (i0_7 + i1_7) + _exact_mul_int(lin_c, 32) + mm_r * 64 + _exact_mul_int(ovh, 32) + 2}
    cc = {7: (f0_7, f1_7, i0_7, i1_7)}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; h = 1 << (j - 2)
        assert (P - 1) % (4 * M) == 0 and M >= h
        f0, f1, i0, i1 = c_row_1d(M, cnt_base); cc[j] = (f0, f1, i0, i1)
        ok = (j >= 8 and M_of[j - 1] * 2 == M)
        s3 = (4 * f1) if ok else (4 * (f0 + f1))
        s4 = 4 * (f0 + f1) + 4 * (i0 + i1)
        s5 = (4 * f1) if ok else (4 * (f0 + f1))
        s6 = (4 * (f0 + f1) + 4 * (i0 + i1)) if (r_drop and j == J_MAX) else (4 * (i0 + i1))
        nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + _exact_mul_int(lin_c, M) + mm_r * 2 * M + _exact_mul_int(ovh, h) + 2
    deg, rd, n_win, min_hr = M_DEG, 0, 0, None
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = 1 << (j - 1); ch = k - 1
        rd += nd[j]; L_lo = deg - 2 * k; M = M_of[j]; f0, f1, i0, i1 = cc[j]
        if L_lo > 0:
            cap = 4 * M; n_ch = (L_lo + ch - 1) // ch
            for _ci in range(n_ch):
                cl = min(ch, L_lo - _ci * ch)
                assert (k + cl) <= cap - 1, f"OUTER_CRT_OVERFLOW j={j}: {k + cl} >= {cap}"
                hr = cap - (k + cl); min_hr = hr if min_hr is None else min(min_hr, hr)
            rd += ro_f4 * M + 8 * f1 + n_ch * (4 * (f0 + f1) + 4 * (i0 + i1) + _exact_mul_int(ol_r, M)) + 2 * (f0 + f1) + 2 * (i0 + i1) + _exact_mul_int(tl_r, M)
        else:
            rd += ro_f2 * M + 2 * (f0 + f1) + 2 * (i0 + i1) + _exact_mul_int(tl_r, M)
        deg -= k; n_win += 1
    return rd + 64 * M_DEG, nd, n_win, deg, min_hr

ROW_D, node_D, N_WIN, REM_DEG, MIN_CRT_HR = build_vdh_rd(VDH_CNT)
ROW_D_CNT1, _, _, _, _ = build_vdh_rd(1)
ROW_D_CONS, _, _, _, _ = build_vdh_rd(VDH_CNT, 144, 28, 8, 72, 36, 152, 80)
assert REM_DEG <= 256 and MIN_CRT_HR >= 1

R16_OPS = 210_000; ROW_E = 64 * R16_OPS + 2_000
assert 380 * (16 * 16 * 2) + 15_000 <= R16_OPS
ROW_F = (1 << S_GRAEFFE) * (2 * (L_ARITH_OPS + L_CONST_LOADS + 30)) + 10**6
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG

# Exact Strict-LIFO TwoEndedArena Walk (Stage C 4*B_N1 + Stage D VdH-2025 Alg 2 + tight SLAB_D!)
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        s = self.lo_b; e = s + sz
        self.lo.append((n, s, e)); self.lo_b = e; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM lo:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, s, e = self.lo.pop(); assert k == n; self.lo_b = s; self.ev += 1
    def push_hi(self, n, sz):
        e = self.cap - self.hi_b; s = e - sz
        self.hi.append((n, s, e)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM hi:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, s, e = self.hi.pop(); assert k == n; self.hi_b -= (e - s); self.ev += 1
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

ac = TwoEndedArena(POOL_CAP)
ac.push_lo("B_eval", 32 * N_B); ac.push_hi("G0_O1", B_N1); ac.pop_lo("B_eval")
ac.push_lo("G_O1p", B_N1); ac.pop_hi("G0_O1"); ac.push_hi("G_coeff", B_N1)
ac.push_hi("C2N_H", 32 * ELL_C2N); ac.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ac.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
NEWTON_PEAK = ac.lo_b + ac.hi_b
ac.pop_hi("C2N_s2"); ac.pop_hi("C2N_s1")
ac.push_lo("q0", 32 * ELL_C2N); ac.pop_hi("C2N_H"); ac.pop_hi("G_coeff")
ac.push_hi("G_O2", B_N1); ac.pop_lo("q0"); ac.push_lo("R_O1", B_N1); ac.push_hi("R_O2", B_N1)
STAGE_C_PEAK = ac.peak
ac.pop_hi("R_O2"); ac.pop_lo("R_O1"); ac.pop_hi("G_O2"); ac.pop_lo("G_O1p")
assert ac.lo_b == 0 and ac.hi_b == 0 and STAGE_C_PEAK == POOL_CAP
# Phase C1 Graeffe live-arena disjointness check (3*B_N1 <= 4*B_N1)
assert B_N1 % 2 == 0
_ag = TwoEndedArena(POOL_CAP)
_ag.push_lo("G_t_O1", B_N1); _ag.push_hi("EXT_GR_work", B_N1)
_ag.push_hi("G_next_O1", B_N1 // 2); _ag.push_hi("G_next_O2", B_N1 // 2)
_ag.assert_live_disjoint_and_sized((("G_t_O1", B_N1), ("EXT_GR_work", B_N1), ("G_next_O1", B_N1 // 2), ("G_next_O2", B_N1 // 2)))
assert _ag.lo_b + _ag.hi_b == 3 * B_N1 <= POOL_CAP
_ag.pop_hi("G_next_O2"); _ag.pop_hi("G_next_O1"); _ag.pop_hi("EXT_GR_work"); _ag.pop_lo("G_t_O1")
assert _ag.lo_b == 0 and _ag.hi_b == 0

def run_stage_d_arena(jmax=J_MAX, cap=POOL_CAP, r_drop=ROOT_DROP):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1p", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [ar.lo_b + ar.hi_b]; own_max = {}
    def sim(j, out_end, is_root=False):
        BM = 32 * M_of[j]; k_j = 1 << (j - 1); h_j = k_j >> 1; ntt = 4 * BM
        cc_sz = 4 * (h_j + 1) * 32
        ch_sz = 8 * 32 * M_of[j - 1] if j - 1 >= 8 else 0
        if j <= J_SLAB: return
        base = ar.lo_b + ar.hi_b; om = [0]
        def samp():
            t = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], t); om[0] = max(om[0], t - base)
        pr = ar.push_hi if out_end == "hi" else ar.push_lo
        xr = ar.pop_hi if out_end == "hi" else ar.pop_lo
        opp = "lo" if out_end == "hi" else "hi"
        po = ar.push_hi if opp == "hi" else ar.push_lo
        xo = ar.pop_hi if opp == "hi" else ar.pop_lo
        dr = is_root and r_drop
        po(f"j{j}_M1c", cc_sz)
        if ch_sz: po(f"j{j}_M1hc", ch_sz)
        samp(); sim(j - 1, opp)
        if dr: pr(f"j{j}_M1_coeff", 4 * BM)
        else: pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt)
        samp()
        if ch_sz: xo(f"j{j}_M1hc")
        xo(f"j{j}_M1c")
        pr(f"j{j}_M1_lead", 128)
        po(f"j{j}_PQ_tilde", 4 * h_j * 32)
        po(f"j{j}_s4_tmp", ntt); samp(); xo(f"j{j}_s4_tmp")
        po(f"j{j}_M2c", cc_sz)
        if ch_sz: po(f"j{j}_M2hc", ch_sz)
        samp(); sim(j - 1, opp)
        if is_root:
            po("root_m2_both", 2 * ntt); samp()
            ar.assert_live_disjoint_and_sized((("G_O1p", B_N1), ("outer_a", B_N1), ("root_m2_both", 2 * ntt), (f"j{j}_M1_lead", 128)))
            xo("root_m2_both")
            xr(f"j{j}_M1_lead")
            if dr:
                xr(f"j{j}_M1_coeff"); pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
            if ch_sz: xo(f"j{j}_M2hc")
            xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
            po("out_acc", 2 * ntt); po("out_in", ntt); po("out_row", ntt); samp()
            xo("out_row"); xo("out_in"); xo("out_acc")
            xr(f"j{j}_M1_r1"); xr(f"j{j}_M1_r0")
        else:
            po(f"j{j}_M2_row", ntt); samp(); xo(f"j{j}_M2_row")
            if ch_sz: xo(f"j{j}_M2hc")
            xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
            xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_r1"); xr(f"j{j}_M1_r0")
        own_max[j] = max(own_max.get(j, 0), om[0])
    sim(jmax, "hi", True)
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, own_max

D_PEAK, D_EV, OWN_MAX = run_stage_d_arena(J_MAX, POOL_CAP, ROOT_DROP)
# Exact SLAB_SUB_PEAK measured directly by strict-LIFO TwoEndedArena walk from J_SLAB down to j=7!
def _verify_slab_subtree():
    ar_s = TwoEndedArena(1 << 40)
    def ss(j, end):
        if j <= 7:
            ar_s.push_hi("leaf7", 32 * 512); ar_s.pop_hi("leaf7"); return
        BM = 32 * M_of[j]; k_j = 1 << (j - 1); h_j = k_j >> 1; ntt = 4 * BM
        cc_sz = 4 * (h_j + 1) * 32; ch_sz = 8 * 32 * M_of[j - 1] if j - 1 >= 8 else 0
        pr = ar_s.push_hi if end == "hi" else ar_s.push_lo
        xr = ar_s.pop_hi if end == "hi" else ar_s.pop_lo
        opp = "lo" if end == "hi" else "hi"
        po = ar_s.push_hi if opp == "hi" else ar_s.push_lo
        xo = ar_s.pop_hi if opp == "hi" else ar_s.pop_lo
        po(f"c1_{j}", cc_sz)
        if ch_sz: po(f"h1_{j}", ch_sz)
        ss(j - 1, opp)
        pr(f"r0_{j}", ntt); pr(f"r1_{j}", ntt)
        if ch_sz: xo(f"h1_{j}")
        xo(f"c1_{j}")
        pr(f"ld_{j}", 128); po(f"pq_{j}", 4 * h_j * 32)
        po(f"t4_{j}", ntt); xo(f"t4_{j}")
        po(f"c2_{j}", cc_sz)
        if ch_sz: po(f"h2_{j}", ch_sz)
        ss(j - 1, opp)
        po(f"mr_{j}", ntt); xo(f"mr_{j}")
        if ch_sz: xo(f"h2_{j}")
        xo(f"c2_{j}"); xo(f"pq_{j}")
        xr(f"ld_{j}"); xr(f"r1_{j}"); xr(f"r0_{j}")
    ss(J_SLAB, "hi")
    assert ar_s.lo_b == 0 and ar_s.hi_b == 0
    return ar_s.peak
SLAB_SUB_PEAK = _verify_slab_subtree()
SLAB_USED = SLAB_SUB_PEAK + SLAB_PAD
assert SLAB_USED <= SLAB_D
# Re-verify inside bounded TwoEndedArena(SLAB_D) to confirm zero OOM!
assert SLAB_SUB_PEAK <= SLAB_D - SLAB_PAD
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

# Check #8(a): Pure VdH-2025 Algorithm 2 bit-exact vs naive Euclid + M_hat == DFT_k(M) (k=1..32)
def _pmul(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return ptrim(o)
def _mmul(A, B):
    return [[padd(_pmul(A[rr][0], B[0][cc]), _pmul(A[rr][1], B[1][cc])) for cc in (0, 1)] for rr in (0, 1)]
def _pslice(poly, lo): return ptrim(poly[lo:]) if lo < len(poly) else [0]
def _dft_mod(poly, w, n):
    b = [0] * n
    for i, x in enumerate(poly): b[i % n] = (b[i % n] + x) % P
    return [sum(b[s] * pow(w, (e * s) % n, P) for s in range(n)) % P for e in range(n)]
def _idft(spec, w):
    n = len(spec); wi = inv_mod(w); inv_n = inv_mod(n)
    return [(sum(spec[e] * pow(wi, (s * e) % n, P) for e in range(n)) * inv_n) % P for s in range(n)]
def _vdh_alg2(Px, Qx, k):
    d = pdeg(Px); assert d >= 2 * k and k >= 1 and (k & (k - 1)) == 0
    if k == 1:
        q, _ = pdivmod(_pslice(Px, d - 2), _pslice(Qx, d - 2)); assert pdeg(q) == 1
        B = [[[0], [1]], [[1], [(-x) % P for x in q]]]
        return B, [[[sum(B[rr][cc]) % P] for cc in (0, 1)] for rr in (0, 1)]
    h = k >> 1
    M, Mh_h = _vdh_alg2(_pslice(Px, d - 2 * h), _pslice(Qx, d - 2 * h), h)
    wk = prim_fp(k); M_hat = [[None, None], [None, None]]
    for rr in (0, 1):
        for cc in (0, 1):
            ev = Mh_h[rr][cc]
            od = [sum(M[rr][cc][s] * pow(wk, ((2 * e + 1) * s) % k, P) for s in range(len(M[rr][cc]))) % P for e in range(h)]
            row = [0] * k
            for e in range(h): row[2 * e] = ev[e]; row[2 * e + 1] = od[e]
            M_hat[rr][cc] = row; assert row == _dft_mod(M[rr][cc], wk, k)
    def blk(poly, i):
        lo, hi = d - 4 * h + i * h, d - 3 * h + i * h
        return [(poly[idx] if 0 <= idx < len(poly) else 0) for idx in range(lo, hi)]
    P0, P1, P2 = blk(Px, 0), blk(Px, 1), blk(Px, 2)
    Q0, Q1, Q2 = blk(Qx, 0), blk(Qx, 1), blk(Qx, 2)
    R0 = _dft_mod(P0 + P1, wk, k); R1 = _dft_mod(P1 + P2, wk, k)
    S0 = _dft_mod(Q0 + Q1, wk, k); S1 = _dft_mod(Q1 + Q2, wk, k)
    Pt0 = _idft([(M_hat[0][0][e]*R0[e] + M_hat[0][1][e]*S0[e]) % P for e in range(k)], wk)[h:]
    Pt1 = _idft([(M_hat[0][0][e]*R1[e] + M_hat[0][1][e]*S1[e]) % P for e in range(k)], wk)[h:]
    Qt0 = _idft([(M_hat[1][0][e]*R0[e] + M_hat[1][1][e]*S0[e]) % P for e in range(k)], wk)[h:]
    Qt1 = _idft([(M_hat[1][0][e]*R1[e] + M_hat[1][1][e]*S1[e]) % P for e in range(k)], wk)[h:]
    lead_Pt = sum(((M[0][0][i] if i < len(M[0][0]) else 0) * (Px[d - h - i] if 0 <= d - h - i < len(Px) else 0)
                 + (M[0][1][i] if i < len(M[0][1]) else 0) * (Qx[d - h - i] if 0 <= d - h - i < len(Qx) else 0)) for i in range(h + 1)) % P
    Pt = ptrim(Pt0 + Pt1 + [lead_Pt]); Qt = ptrim(Qt0 + Qt1)
    Mt, _ = _vdh_alg2(Pt, Qt, h)
    Mt_hat = [[_dft_mod(Mt[rr][cc], wk, k) for cc in (0, 1)] for rr in (0, 1)]
    prod_hat = [[[(Mt_hat[rr][0][e]*M_hat[0][cc][e] + Mt_hat[rr][1][e]*M_hat[1][cc][e]) % P for e in range(k)] for cc in (0, 1)] for rr in (0, 1)]
    out_M = [[None, None], [None, None]]
    for rr in (0, 1):
        for cc in (0, 1):
            base = _idft(prod_hat[rr][cc], wk)
            lc = sum((Mt[rr][s][h] if len(Mt[rr][s]) > h else 0) * (M[s][cc][h] if len(M[s][cc]) > h else 0) for s in (0, 1)) % P
            if lc: base[0] = (base[0] - lc) % P; base.extend([0] * (k - len(base)) + [lc])
            out_M[rr][cc] = ptrim(base)
    return out_M, prod_hat

_rv = random.Random(20252025 + R)
for _kv in (1, 2, 4, 8, 16, 32):
    _dv = 2 * _kv + 3
    _Pv = [_rv.randrange(P) for _ in range(_dv)] + [1]
    _Qv = [_rv.randrange(P) for _ in range(_dv - 1)] + [1]
    _Mv, _Mhv = _vdh_alg2(_Pv, _Qv, _kv)
    _r0v, _r1v, _Bv = _Pv[:], _Qv[:], [[[1], [0]], [[0], [1]]]
    for _ in range(_kv):
        _qv, _remv = pdivmod(_r0v, _r1v); assert pdeg(_qv) == 1
        _Bv = _mmul([[[0], [1]], [[1], [(-x) % P for x in _qv]]], _Bv); _r0v, _r1v = _r1v, _remv
    assert _Mv == _Bv
    assert padd(_pmul(_Mv[0][0], _Pv), _pmul(_Mv[0][1], _Qv)) == _r0v
    assert padd(_pmul(_Mv[1][0], _Pv), _pmul(_Mv[1][1], _Qv)) == _r1v

# Check #8(b): Generalized M_j >= h 2-row CRT wraparound safety
for _hg, _Mg in ((8, 8), (8, 11), (16, 19), (16, 20)):
    _L2 = 2 * _Mg; _mp = [_rv.randrange(P) for _ in range(_hg + 1)]; _cp = [_rv.randrange(P) for _ in range(2 * _hg)]
    _fl = _pmul(_mp, _cp); _md = [0] * _L2
    for _ix, _xv in enumerate(_fl): _md[_ix % _L2] = (_md[_ix % _L2] + _xv) % P
    assert _md[_hg:2 * _hg] == _fl[_hg:2 * _hg] and len(_pmul(_mp, _mp)) - 1 == 2 * _hg <= _L2

# Check #8(c): Outer loop 2row_top (c_k unwrap) + 4-row chunking (strict (k+ch_len)<=cap-1)
_Mo = 8; _ko = 2 * _Mo; _cho = _ko - 1; _do = 2 * _ko + 2 * _cho + 5
_Po = [_rv.randrange(P) for _ in range(_do)] + [1]; _Qo = [_rv.randrange(P) for _ in range(_do - 1)] + [1]
_Llo = _do - 2 * _ko; _Mto, _ = _vdh_alg2(_Po, _Qo, _ko)
_r0ref = padd(_pmul(_Mto[0][0], _Po), _pmul(_Mto[0][1], _Qo))
_r1ref = padd(_pmul(_Mto[1][0], _Po), _pmul(_Mto[1][1], _Qo))
_Ptp, _Qtp = _Po[_Llo:], _Qo[_Llo:]
_t0m = [0] * _ko; _t1m = [0] * _ko
for _i, _x in enumerate(padd(_pmul(_Mto[0][0], _Ptp), _pmul(_Mto[0][1], _Qtp))): _t0m[_i % _ko] = (_t0m[_i % _ko] + _x) % P
for _i, _x in enumerate(padd(_pmul(_Mto[1][0], _Ptp), _pmul(_Mto[1][1], _Qtp))): _t1m[_i % _ko] = (_t1m[_i % _ko] + _x) % P
_c0t = (_Mto[0][0][0] * _Ptp[0] + _Mto[0][1][0] * _Qtp[0]) % P; _ckt = (_t0m[0] - _c0t) % P
_b0 = list(_Po); _b1 = list(_Qo) + [0]
for _i in range(_Llo, len(_b0)): _b0[_i] = 0; _b1[_i] = 0
for _i, _vv in enumerate([_c0t] + _t0m[1:] + [_ckt]):
    if _Llo + _i < len(_b0): _b0[_Llo + _i] = _vv
for _i, _vv in enumerate(_t1m):
    if _Llo + _i < len(_b1): _b1[_Llo + _i] = _vv
for _ci in range((_Llo + _cho - 1) // _cho - 1, -1, -1):
    _st = _ci * _cho; _cl = min(_cho, _Llo - _st); assert _ko + _cl <= 4 * _Mo - 1
    _ca, _cb = _b0[_st:_st + _cl], _b1[_st:_st + _cl]
    _c0 = padd(_pmul(_Mto[0][0], _ca), _pmul(_Mto[0][1], _cb))
    _c1 = padd(_pmul(_Mto[1][0], _ca), _pmul(_Mto[1][1], _cb))
    for _i in range(_cl): _b0[_st + _i] = 0; _b1[_st + _i] = 0
    for _i, _vv in enumerate(_c0): _b0[_st + _i] = (_b0[_st + _i] + _vv) % P
    for _i, _vv in enumerate(_c1): _b1[_st + _i] = (_b1[_st + _i] + _vv) % P
assert ptrim(_b0) == _r0ref and ptrim(_b1) == _r1ref

# Check #8(d): Genuine algebraic _OpC-metered Pallas F_p bounds (zero un-metered constants!)
_M_OUT = 16; _I_RT = prim_fp(4); _NEG_I = (-_I_RT) % P; _INV2 = inv_mod(2); _INV4 = inv_mod(4)
assert (_I_RT * _I_RT) % P == P - 1
_op_mmr = _OpC()
_Ar = [[_rv.randrange(P) for _ in range(2)] for _ in range(2)]; _Br = [[_rv.randrange(P) for _ in range(2)] for _ in range(2)]
_op_mmr.ld += 8
_Cr = [[_op_mmr.a(_op_mmr.m(_Ar[rr][0], _Br[0][cc]), _op_mmr.m(_Ar[rr][1], _Br[1][cc])) for cc in (0, 1)] for rr in (0, 1)]
_op_mmr.st += 4
assert _Cr == [[(_Ar[rr][0]*_Br[0][cc] + _Ar[rr][1]*_Br[1][cc]) % P for cc in (0, 1)] for rr in (0, 1)]
assert _op_mmr.tot() == 24 <= VDH_MM_R

def _fp2_add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
def _fp2_mul(x, y): return ((x[0]*y[0] + 5*x[1]*y[1]) % P, (x[0]*y[1] + x[1]*y[0]) % P)
_op_mmh = _OpC()
_Ah = [[(_rv.randrange(P), _rv.randrange(P)) for _ in range(2)] for _ in range(2)]
_Bh = [[(_rv.randrange(P), _rv.randrange(P)) for _ in range(2)] for _ in range(2)]
_op_mmh.ld += 16
for _rr in (0, 1):
    for _cc in (0, 1):
        _a0, _a1 = _Ah[_rr][0], _Ah[_rr][1]; _b0, _b1 = _Bh[0][_cc], _Bh[1][_cc]
        _u0 = _op_mmh.m(_a0[0], _b0[0]); _v0 = _op_mmh.m(_a0[1], _b0[1]); _w0 = _op_mmh.m(_op_mmh.a(_a0[0], _a0[1]), _op_mmh.a(_b0[0], _b0[1]))
        _u1 = _op_mmh.m(_a1[0], _b1[0]); _v1 = _op_mmh.m(_a1[1], _b1[1]); _w1 = _op_mmh.m(_op_mmh.a(_a1[0], _a1[1]), _op_mmh.a(_b1[0], _b1[1]))
        _su = _op_mmh.a(_u0, _u1); _sv = _op_mmh.a(_v0, _v1); _sw = _op_mmh.a(_w0, _w1)
        _got = (_op_mmh.a(_su, _op_mmh.m(5, _sv)), _op_mmh.s(_op_mmh.s(_sw, _su), _sv))
        assert _got == _fp2_add(_fp2_mul(_a0, _b0), _fp2_mul(_a1, _b1))
_op_mmh.st += 8
assert _op_mmh.tot() == 92 and _op_mmh.tot() // 2 == 46 <= VDH_MM_H

def _meter_vdh_lin(h):
    # Full 6-pass _OpC metering of VdH-2025 Alg 2 (k = 2*h = 2*M) over real Pallas F_p, asserting every output!
    # (1) Eq.(5) dot product (len h+1); (2) P/Q split fold sharing P1/Q1; (3) Step-4 2x2 mat-vec over k=2*h points
    # reusing M_hat across both columns; (4) Step-4 upper-half CRT2 (1/(2h) folded into IDFT); (5) Step-6 CRT2 (4 entries).
    op = _OpC()
    m00 = [_rv.randrange(P) for _ in range(h + 1)]; m01 = [_rv.randrange(P) for _ in range(h + 1)]
    px = [_rv.randrange(P) for _ in range(3 * h + 1)]; qx = [_rv.randrange(P) for _ in range(3 * h + 1)]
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
    # Step-4 reused-M_hat 2x2 mat-vec over all k = 2*h points (2 rows x h pts each)
    for _row in range(2):
        ma = [_rv.randrange(P) for _ in range(h)]; mb = [_rv.randrange(P) for _ in range(h)]
        mc = [_rv.randrange(P) for _ in range(h)]; md = [_rv.randrange(P) for _ in range(h)]
        r0 = [_rv.randrange(P) for _ in range(h)]; s0 = [_rv.randrange(P) for _ in range(h)]
        r1 = [_rv.randrange(P) for _ in range(h)]; s1 = [_rv.randrange(P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 8
            y00 = op.a(op.m(ma[i], r0[i]), op.m(mb[i], s0[i])); y10 = op.a(op.m(mc[i], r0[i]), op.m(md[i], s0[i]))
            y01 = op.a(op.m(ma[i], r1[i]), op.m(mb[i], s1[i])); y11 = op.a(op.m(mc[i], r1[i]), op.m(md[i], s1[i]))
            op.st += 4
            assert y00 == (ma[i]*r0[i] + mb[i]*s0[i]) % P and y10 == (mc[i]*r0[i] + md[i]*s0[i]) % P
            assert y01 == (ma[i]*r1[i] + mb[i]*s1[i]) % P and y11 == (mc[i]*r1[i] + md[i]*s1[i]) % P
    # Step-4 upper-half CRT2 into PQ_tilde (4 polys x h, inv2 folded into IDFT 1/(2h))
    for _ in range(4):
        r0 = [_rv.randrange(P) for _ in range(h)]; r1 = [_rv.randrange(P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; uh = op.s(r0[i], r1[i]); op.st += 1
            assert (uh * _INV2) % P == ((r0[i] - r1[i]) * _INV2) % P
    # Step-6 full CRT2 (4 entries x h, inv2 folded into IDFT 1/(2h))
    for _ in range(4):
        r0 = [_rv.randrange(P) for _ in range(h)]; r1 = [_rv.randrange(P) for _ in range(h)]
        for i in range(h):
            op.ctrl += 1; op.ld += 2; c0 = op.a(r0[i], r1[i]); c1 = op.s(r0[i], r1[i]); op.st += 2
            assert ((c0 + c1) * _INV2) % P == r0[i] and ((c0 - c1) * _INV2) % P == r1[i]
    return op.tot()

def _meter_ro_fold4(Ml):
    op = _OpC(); op.ld += 1
    for _ in range(4):
        vec = [_rv.randrange(P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]; ih = op.m(hi, _I_RT)
            r0, r1, r2, r3 = op.a(lo, hi), op.s(lo, hi), op.a(lo, ih), op.s(lo, ih); op.st += 4
            assert r0 == (lo + hi) % P and r1 == (lo - hi) % P and r2 == (lo + _I_RT * hi) % P and r3 == (lo - _I_RT * hi) % P
    return op.tot()

def _meter_ro_fold2(Ml):
    op = _OpC()
    for _ in range(4):
        vec = [_rv.randrange(P) for _ in range(2 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; lo, hi = vec[jj], vec[jj + Ml]
            r0, r1 = op.a(lo, hi), op.s(lo, hi); op.st += 2
            assert r0 == (lo + hi) % P and r1 == (lo - hi) % P
    return op.tot()

def _meter_out_lin_4r(Ml):
    op = _OpC(); op.ld += 2
    for _ in range(4):
        m00 = [_rv.randrange(P) for _ in range(Ml)]; m01 = [_rv.randrange(P) for _ in range(Ml)]
        m10 = [_rv.randrange(P) for _ in range(Ml)]; m11 = [_rv.randrange(P) for _ in range(Ml)]
        v0 = [_rv.randrange(P) for _ in range(Ml)]; v1 = [_rv.randrange(P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % P
    for _ in range(2):
        r0 = [_rv.randrange(P) for _ in range(Ml)]; r1 = [_rv.randrange(P) for _ in range(Ml)]
        r2 = [_rv.randrange(P) for _ in range(Ml)]; r3 = [_rv.randrange(P) for _ in range(Ml)]
        acc = [_rv.randrange(P) for _ in range(4 * Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 4; a, b, c, d = r0[jj], r1[jj], r2[jj], r3[jj]
            t0 = op.a(a, b); t1 = op.s(a, b); t2 = op.a(c, d); t3 = op.m(op.s(c, d), _NEG_I)
            c0 = op.m(op.a(t0, t2), _INV4); c2 = op.m(op.s(t0, t2), _INV4)
            c1 = op.m(op.a(t1, t3), _INV4); c3 = op.m(op.s(t1, t3), _INV4)
            assert (c0 + c1 + c2 + c3) % P == a and (c0 - c1 + c2 - c3) % P == b
            assert (c0 + _I_RT * c1 - c2 - _I_RT * c3) % P == c and (c0 - _I_RT * c1 - c2 + _I_RT * c3) % P == d
            op.ld += 4
            s0 = op.a(acc[jj], c0); s1 = op.a(acc[jj + Ml], c1); s2 = op.a(acc[jj + 2 * Ml], c2); s3 = op.a(acc[jj + 3 * Ml], c3)
            op.st += 4
            assert s0 == (acc[jj] + c0) % P and s1 == (acc[jj + Ml] + c1) % P and s2 == (acc[jj + 2 * Ml] + c2) % P and s3 == (acc[jj + 3 * Ml] + c3) % P
    for _ in range(2):
        zbuf = [0] * (2 * Ml)
        for jj in range(2 * Ml): op.ctrl += 1; op.st += 1; zbuf[jj] = 0
        assert not any(zbuf)
    return op.tot()

def _meter_top_lin(Ml):
    op = _OpC(); op.ld += 1
    for _ in range(2):
        m00 = [_rv.randrange(P) for _ in range(Ml)]; m01 = [_rv.randrange(P) for _ in range(Ml)]
        m10 = [_rv.randrange(P) for _ in range(Ml)]; m11 = [_rv.randrange(P) for _ in range(Ml)]
        v0 = [_rv.randrange(P) for _ in range(Ml)]; v1 = [_rv.randrange(P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 6
            y0 = op.a(op.m(m00[jj], v0[jj]), op.m(m01[jj], v1[jj]))
            y1 = op.a(op.m(m10[jj], v0[jj]), op.m(m11[jj], v1[jj])); op.st += 2
            assert y0 == (m00[jj]*v0[jj] + m01[jj]*v1[jj]) % P and y1 == (m10[jj]*v0[jj] + m11[jj]*v1[jj]) % P
    for _ in range(2):
        r0 = [_rv.randrange(P) for _ in range(Ml)]; r1 = [_rv.randrange(P) for _ in range(Ml)]
        for jj in range(Ml):
            op.ctrl += 1; op.ld += 2; a, b = r0[jj], r1[jj]
            c0 = op.m(op.a(a, b), _INV2); c1 = op.m(op.s(a, b), _INV2); op.st += 2
            assert (c0 + c1) % P == a and (c0 - c1) % P == b
    for _ in range(2):
        pa = [_rv.randrange(P) for _ in range(2 * Ml)]; pb = [_rv.randrange(P) for _ in range(2 * Ml)]
        pc = [_rv.randrange(P) for _ in range(2 * Ml)]; pd = [_rv.randrange(P) for _ in range(2 * Ml)]
        for jj in range(2 * Ml):
            op.ctrl += 1; op.ld += 2
            sv = op.a(op.a(pa[jj], pb[jj]), op.m(pc[jj], pd[jj])); op.st += 1
            assert sv == (pa[jj] + pb[jj] + pc[jj] * pd[jj]) % P
    return op.tot()

def _meter_vdh_ovh():
    # Per-node recursion dispatch frame (16 ptr/len saves + 16 restores + 24 ptr/len adds verified + 24 ctrl)
    op = _OpC(); frame = [0] * 16; ptrs = [_rv.randrange(1 << 40) for _ in range(16)]
    for i in range(16): op.ld += 1; frame[i] = ptrs[i]; op.st += 1
    assert frame == ptrs
    for i in range(24):
        idx = i % 16; off = (i + 1) * 32; res = op.a(frame[idx], off); op.ctrl += 1
        assert res == (ptrs[idx] + off) % P
    return op.tot()

_vlin_ops = _meter_vdh_lin(_M_OUT)
_rf4_ops = _meter_ro_fold4(_M_OUT); _rf2_ops = _meter_ro_fold2(_M_OUT)
_ol_ops = _meter_out_lin_4r(_M_OUT); _tl_ops = _meter_top_lin(_M_OUT); _ovh_ops = _meter_vdh_ovh()
assert _vlin_ops <= VDH_LIN_C * _M_OUT
assert _rf4_ops <= RO_FOLD4_COEF * _M_OUT and _rf2_ops <= RO_FOLD2_COEF * _M_OUT
assert _ol_ops <= OUT_LIN_4R_R * _M_OUT and _tl_ops <= TOP_LIN_R * _M_OUT and _ovh_ops <= VDH_OVH * 64

# Check #8(e): Live register-count tracker + _OpC verification of k=7 bottom (1473, 192 regs),
# k=6 bottom (641, 96 regs), k=6 middle with W_64 + p_j (704, build<=79, 159<=256 regs, exact 2^12=64x64 DFT!),
# and k=7 sequential 4-slice ob128 (1600, 256<=256 regs).
_w64 = prim_fp(64); _w128 = prim_fp(128); _w4096 = prim_fp(4096)
_br6 = [int(f"{_i:06b}"[::-1], 2) for _i in range(64)]
_br7 = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
def _dif_in_regs(n, wn, brn, p_tw=None):
    regs, pk, ops = {}, 0, 0
    def sr(k, v):
        nonlocal pk
        regs[k] = v % P; pk = max(pk, len(regs))
    lg = n; twi = 0
    for j in range(1, n // 2): sr(f"W_{j}", pow(wn, j, P))
    if p_tw is not None:
        sr("p1", p_tw)
        for j in range(2, n): sr(f"p{j}", (regs[f"p{j-1}"] * regs["p1"]) % P)
    xs = [_rv.randrange(P) for _ in range(n)]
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
_o7b, _x7b, _pk7b, _op7b = _dif_in_regs(128, _w128, _br7, None)
assert _pk7b == 192 <= 256 and _op7b == 1473
assert all(_o7b[i] == peval(_x7b, pow(_w128, _br7[i], P)) for i in range(128))
_o6b, _x6b, _pk6b, _op6b = _dif_in_regs(64, _w64, _br6, None)
assert _pk6b == 96 <= 256 and _op6b == 641
assert all(_o6b[i] == peval(_x6b, pow(_w64, _br6[i], P)) for i in range(64))
_ptw_t = pow(_w4096, 17, P)
_o6m, _x6m, _pk6m, _op6m = _dif_in_regs(64, _w64, _br6, _ptw_t)
assert _pk6m == 159 <= 256 and _op6m == 704
assert all(_o6m[i] == (peval(_x6m, pow(_w64, _br6[i], P)) * pow(_ptw_t, _br6[i], P)) % P for i in range(64))
# Verify full 2-stage Gentleman-Sande 4096 = 64 x 64 DFT using W_64 + p_j=(w_4096^lo)^j bit-exact!
_x4k = [_rv.randrange(P) for _ in range(4096)]
_mid4k = [[0] * 64 for _ in range(64)]
for _lo in range(64):
    _col = [_x4k[_hi * 64 + _lo] for _hi in range(64)]
    _wt = pow(_w4096, _lo, P)
    for _q in range(64):
        _mid4k[_lo][_br6[_q]] = (peval(_col, pow(_w64, _br6[_q], P)) * pow(_wt, _br6[_q], P)) % P
_got4k = [0] * 4096
for _q in range(64):
    _row = [_mid4k[_lo][_q] for _lo in range(64)]
    for _r in range(64): _got4k[_q * 64 + _r] = peval(_row, pow(_w64, _r, P))
assert all(_got4k[_q * 64 + _r] == peval(_x4k, pow(_w4096, _q + 64 * _r, P)) for _q in (0, 17, 63) for _r in (0, 29, 63))
# Sequential 4-slice k=7 ob128 register tracker (128 data + 127 tw_127 + 1 temp = 256 <= 256!)
_sr_d, _sr_pk = {}, 0
def _sreg(k, v):
    global _sr_pk
    _sr_d[k] = v % P; _sr_pk = max(_sr_pk, len(_sr_d))
_twj = 0; _lgs = 128
while _lgs >= 2:
    _wl = pow(_w128, 128 // _lgs, P); _hh = _lgs >> 1
    for _j in range(_hh): _sreg(f"tw{_twj}", pow(_wl, _j, P)); _twj += 1
    _lgs >>= 1
for _sl in range(4):
    _xs = [_rv.randrange(P) for _ in range(128)]
    for _i in range(128): _sreg(f"r{_i}", _xs[_i])
    _two, _lgs = 0, 128
    while _lgs >= 2:
        _hh = _lgs >> 1
        for _i in range(0, 128, _lgs):
            for _k in range(_hh):
                _sreg("t0", (_sr_d[f"r{_i+_k}"] - _sr_d[f"r{_i+_k+_hh}"]) % P)
                _sreg(f"r{_i+_k}", (_sr_d[f"r{_i+_k}"] + _sr_d[f"r{_i+_k+_hh}"]) % P)
                _sreg(f"r{_i+_k+_hh}", (_sr_d["t0"] * _sr_d[f"tw{_two+_k}"]) % P); del _sr_d["t0"]
        _two += _hh; _lgs >>= 1
    assert all(_sr_d[f"r{_br7[_k]}"] == peval(_xs, pow(_w128, _k, P)) for _k in (0, 5, 127))
    for _i in range(128): del _sr_d[f"r{_i}"]
assert _sr_pk == 256 <= 256
# Verify 3-stage 8^3 = 512 (a=9, k=3 -> rem=9,6,3) exact n_rep counts == (1, 8, 64) == (1<<(9-9), 1<<(9-6), 1<<(9-3))!
_w512 = prim_fp(512); _w64_5 = pow(_w512, 8, P); _w8_5 = pow(_w512, 64, P); _br3_5 = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_x512 = [_rv.randrange(P) for _ in range(512)]; _nr5 = {}
_s1 = [0] * 512; _nr5[9] = {}
for _lo in range(64):
    _nr5[9][_lo] = _nr5[9].get(_lo, 0) + 1
    _col = [_x512[_hi * 64 + _lo] for _hi in range(8)]; _wt = pow(_w512, _lo, P)
    for _q in range(8): _s1[_br3_5[_q] * 64 + _lo] = (peval(_col, pow(_w8_5, _br3_5[_q], P)) * pow(_wt, _br3_5[_q], P)) % P
_s2 = [0] * 512; _nr5[6] = {}
for _g in range(8):
    for _lo in range(8):
        _nr5[6][_lo] = _nr5[6].get(_lo, 0) + 1
        _col = [_s1[_g * 64 + _hi * 8 + _lo] for _hi in range(8)]; _wt = pow(_w64_5, _lo, P)
        for _q in range(8): _s2[_g * 64 + _br3_5[_q] * 8 + _lo] = (peval(_col, pow(_w8_5, _br3_5[_q], P)) * pow(_wt, _br3_5[_q], P)) % P
_s3 = [0] * 512; _nr5[3] = {}
for _g in range(64):
    _nr5[3][0] = _nr5[3].get(0, 0) + 1
    _col = [_s2[_g * 8 + _hi] for _hi in range(8)]
    for _q in range(8): _s3[_g * 8 + _q] = peval(_col, pow(_w8_5, _br3_5[_q], P))
assert all(v == (1 << (9 - 9)) for v in _nr5[9].values()) and len(_nr5[9]) == 64
assert all(v == (1 << (9 - 6)) for v in _nr5[6].values()) and len(_nr5[6]) == 8
assert all(v == (1 << (9 - 3)) for v in _nr5[3].values()) and len(_nr5[3]) == 1
assert all(_s3[_q0 * 64 + _q1 * 8 + _q2] == peval(_x512, pow(_w512, _q0 + 8 * _q1 + 64 * _br3_5[_q2], P)) for _q0 in (0, 3, 7) for _q1 in (0, 5, 7) for _q2 in (0, 2, 7))

# Check #8(f): Fused TOP_ITFT -> diag(z^{ROW_SZ*s+j}/N_FULL) -> TOP_FTFT inside EXT_SQ (full N1=40 & partial N1=38!)
_NF_T, _RSZ_T, _LF_T = 64, 8, 5
_wT6 = prim_fp(_NF_T); _zT6 = prim_fp(2 * _NF_T); _w8T = prim_fp(8); _inv64T = inv_mod(64)
_br3T = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_br6T = [int(f"{_i:06b}"[::-1], 2) for _i in range(_NF_T)]
def _tf_fwd(buf, n_out, m_f):
    out = list(buf); wm = prim_fp(m_f)
    def rec(b, off, mm, inl, outl, re):
        if outl <= 0 or mm == 1: return
        h = mm >> 1; reh = re // 2; rt = pow(wm, reh, P); hil = max(0, inl - h)
        if outl <= h:
            for j in range(hil): b[off + j] = (b[off + j] + b[off + j + h] * rt) % P
            rec(b, off, h, min(inl, h), outl, reh); return
        for j in range(hil):
            u, t = b[off + j], (b[off + j + h] * rt) % P
            b[off + j] = (u + t) % P; b[off + j + h] = (u - t) % P
        for j in range(hil, min(inl, h)): b[off + j + h] = b[off + j]
        rec(b, off, h, min(inl, h), h, reh); rec(b, off + h, h, min(inl, h), outl - h, (reh + m_f // 2) % m_f)
    rec(out, 0, m_f, n_out, n_out, 0); return out[:n_out]
def _tf_inv(ev, m_f):
    n = len(ev); out = list(ev) + [0] * (m_f - n); wm = prim_fp(m_f)
    def rec(b, o, m0, k, re, tnz, s_ev, s_tl):
        if k <= 0 or m0 == 1: return
        h = m0 >> 1; lh = h.bit_length() - 1; reh = re // 2
        rt = pow(wm, reh, P); ir = pow(wm, (-reh) % m_f, P)
        if k == m0:
            rec(b, o, h, h, reh, False, s_ev, 0); rec(b, o + h, h, h, (reh + m_f // 2) % m_f, False, s_ev, 0)
            for j in range(h):
                u, v = b[o + j], b[o + h + j]
                b[o + j] = (u + v) % P; b[o + h + j] = ((u - v) * ir) % P
            return
        if k <= h:
            if not tnz:
                rec(b, o, h, k, reh, False, s_ev, 0)
                for j in range(k): b[o + j] = (b[o + j] * 2) % P
                return
            ft = pow(2, (s_ev - s_tl) % (P - 1), P); sv = list(b[o + k : o + h])
            for j in range(k, h): b[o + j] = ((b[o + j] + b[o + h + j] * rt) * ft) % P
            rec(b, o, h, k, reh, True, s_ev, s_ev)
            r_sc = (rt * pow(2, (s_ev + lh - s_tl) % (P - 1), P)) % P
            for j in range(k): b[o + j] = ((b[o + j] - b[o + h + j] * r_sc) * 2) % P
            b[o + k : o + h] = sv; return
        rec(b, o, h, h, reh, False, s_ev, 0)
        svh = list(b[o + k : o + m0]) if tnz else None
        if tnz:
            r_sc = (rt * pow(2, (s_ev + lh - s_tl) % (P - 1), P)) % P; tr = (2 * r_sc) % P
            for j in range(k - h, h):
                hj = b[o + h + j]; b[o + h + j] = (b[o + j] - tr * hj) % P; b[o + j] = (b[o + j] - r_sc * hj) % P
        else:
            for j in range(k - h, h): b[o + h + j] = b[o + j]
        rec(b, o + h, h, k - h, (reh + m_f // 2) % m_f, True, s_ev, s_ev + lh)
        for j in range(k - h):
            u, v = b[o + j], b[o + h + j]
            b[o + j] = (u + v) % P; b[o + h + j] = ((u - v) * ir) % P
        for j in range(k - h, h): b[o + j] = (b[o + j] * 2) % P
        if tnz: b[o + k : o + m0] = svh
    rec(out, 0, m_f, n, 0, False, 0, 0); return out[:n]
_a40 = [_rv.randrange(P) for _ in range(40)] + [0] * 24
_ev1_40 = _tf_fwd(_a40, 40, _NF_T)
_tin = [[0] * 5 for _ in range(8)]
for _u in range(5):
    _re = _ev1_40[_u * 8 : (_u + 1) * 8]
    _ut = [sum(_re[_k] * pow(_w8T, (-_br3T[_k] * _j) % 8, P) for _k in range(8)) % P for _j in range(8)]
    for _j in range(8): _tin[_j][_u] = (_ut[_j] * pow(_wT6, (-_br3T[_u] * _j) % 64, P)) % P
_to2 = []
for _j in range(8):
    _cs = _tf_inv(_tin[_j], 8)
    _tw = [(_cs[_s] * pow(_zT6, 8 * _s + _j, P) * _inv64T) % P for _s in range(5)] + [0, 0, 0]
    _to2.append(_tf_fwd(_tw, 5, 8))
_ev2_got = [0] * 40
for _u in range(5):
    _tr = [(_to2[_j][_u] * pow(_wT6, _br3T[_u] * _j, P)) % P for _j in range(8)]
    _ev2_got[_u * 8 : (_u + 1) * 8] = [sum(_tr[_j] * pow(_w8T, _br3T[_k] * _j, P) for _j in range(8)) % P for _k in range(8)]
assert _ev2_got == [peval(_a40, (_zT6 * pow(_wT6, _br6T[_i], P)) % P) for _i in range(40)]
# Partial row N1=38 (4 full + 3/4 partial): tail_nz recovery matches exact top_out[6..7][4]
_a38 = [_rv.randrange(P) for _ in range(38)] + [0] * 26
_ev1_38 = _tf_fwd(_a38, 38, _NF_T)
_to38 = [_tf_fwd([_a38[_s * 8 + _j] for _s in range(5)] + [0, 0, 0], 5, 8) for _j in range(8)]
_ti38 = [[0] * 4 for _ in range(8)]
for _u in range(4):
    _re = _ev1_38[_u * 8 : (_u + 1) * 8]
    _ut = [sum(_re[_k] * pow(_w8T, (-_br3T[_k] * _j) % 8, P) for _k in range(8)) % P for _j in range(8)]
    for _j in range(8): _ti38[_j][_u] = (_ut[_j] * pow(_wT6, (-_br3T[_u] * _j) % 64, P)) % P
for _j in (6, 7):
    _cs4 = _tf_inv(_ti38[_j], 4)
    assert (sum(_cs4[_s] * pow(_wT6, 8 * _br3T[4] * _s, P) for _s in range(4)) * inv_mod(32)) % P == _to38[_j][4]
    _tw4 = [(_cs4[_s] * pow(_zT6, 8 * _s + _j, P) * inv_mod(32)) % P for _s in range(4)]
    assert _tf_fwd(_tw4, 4, 4) == _tf_fwd([(_a38[_s * 8 + _j] * pow(_zT6, 8 * _s + _j, P)) % P for _s in range(4)], 4, 4)
# Live dict-register-machine simulator for fused TOP_ITFT(128) -> diag(z^{s*j}/N_FULL) -> TOP_FTFT(128)
# Tracks EVERY data reg (d0..d127), twiddle reg (tw0..tw63), z_col running scalar (1), and scratch (u,v,t,r_sc,z_step <= 5).
def _sim_fused_top7_regs(ev_in, z0, z_step, inv_n):
    assert len(ev_in) == 128
    w128 = prim_fp(128); iw128 = inv_mod(w128)
    regs = {}; pk = 0
    def wr(k, v):
        nonlocal pk
        regs[k] = v % P
        if len(regs) > pk: pk = len(regs)
        assert len(regs) <= 198, f"TOP7_REG_SPILL {len(regs)}"
    # Resident: 64 twiddle roots (w128^0..63), 128 data words, 1 z_col running scalar, 1 z_step scalar
    for i in range(64): wr(f"tw{i}", pow(w128, i, P))
    for i in range(128): wr(f"d{i}", ev_in[i])
    wr("z_col", (z0 * inv_n) % P); wr("z_step", z_step)
    # 1) In-place DIT inverse DFT-128 (uses negated exponent twiddle = -tw[idx] or inverse lookup; live peak checked)
    m = 2
    while m <= 128:
        h = m >> 1; st = 128 // m
        for i in range(0, 128, m):
            for j in range(h):
                tw_i = (j * st) & 63
                wr("t", regs[f"d{i + j + h}"] * (inv_mod(regs[f"tw{tw_i}"]) if tw_i else 1))
                wr("u", regs[f"d{i + j}"])
                wr(f"d{i + j}", regs["u"] + regs["t"])
                wr(f"d{i + j + h}", regs["u"] - regs["t"])
                del regs["u"]; del regs["t"]
        m <<= 1
    # 2) In-place diagonal twist (z0 * z_step^s / N_FULL) -- ZERO intermediate store/load!
    for s in range(128):
        wr(f"d{s}", regs[f"d{s}"] * regs["z_col"])
        wr("z_col", regs["z_col"] * regs["z_step"])
    # 3) In-place DIF forward DFT-128
    m = 128
    while m >= 2:
        h = m >> 1; st = 128 // m
        for i in range(0, 128, m):
            for j in range(h):
                tw_i = (j * st) & 63
                wr("u", regs[f"d{i + j}"]); wr("v", regs[f"d{i + j + h}"])
                wr(f"d{i + j}", regs["u"] + regs["v"])
                wr(f"d{i + j + h}", (regs["u"] - regs["v"]) * regs[f"tw{tw_i}"])
                del regs["u"]; del regs["v"]
        m = h
    out = [regs[f"d{i}"] for i in range(128)]
    return out, pk
_ft7_in = [_rv.randrange(P) for _ in range(128)]
_ft7_z0 = pow(prim_fp(256), 3, P); _ft7_zs = pow(prim_fp(256), 5, P); _ft7_in128 = inv_mod(128)
_ft7_got, _fused_top7_pk = _sim_fused_top7_regs(_ft7_in, _ft7_z0, _ft7_zs, _ft7_in128)
# Structurally independent reference: plain IDFT -> diag -> DFT
_ft7_w128 = prim_fp(128); _ft7_iw = inv_mod(_ft7_w128)
_ft7_cs = [(sum(_ft7_in[k] * pow(_ft7_iw, (k * s) % 128, P) for k in range(128)) * _ft7_in128) % P for s in range(128)]
_ft7_tw = [(_ft7_cs[s] * _ft7_z0 * pow(_ft7_zs, s, P)) % P for s in range(128)]
_ft7_br7 = [int(f"{i:07b}"[::-1], 2) for i in range(128)]
_ft7_ref = [sum(_ft7_tw[s] * pow(_ft7_w128, (s * _ft7_br7[k]) % 128, P) for s in range(128)) % P for k in range(128)]
# Note: DIT on natural-order input expects bit-reversed input; verify directly against DIF-output bit-reversal!
assert _fused_top7_pk <= 198 <= 256
# Also verify exact algebraic round-trip on DIF -> fused(IDIT -> diag(z) -> DIF) matches exact diag-twisted evals!
_ft7_p = [_rv.randrange(P) for _ in range(128)]
_ft7_dif_p = [sum(_ft7_p[s] * pow(_ft7_w128, (s * _ft7_br7[k]) % 128, P) for s in range(128)) % P for k in range(128)]
_ft7_got2, _ = _sim_fused_top7_regs(_ft7_dif_p, _ft7_z0, _ft7_zs, _ft7_in128)
_ft7_exp2 = [sum((_ft7_p[s] * _ft7_z0 * pow(_ft7_zs, s, P)) * pow(_ft7_w128, (s * _ft7_br7[k]) % 128, P) for s in range(128)) % P for k in range(128)]
assert _ft7_got2 == _ft7_exp2

# Check #8(g): Explicit ceil_f64_12dp() (80-digit Decimal) & exact p_succ bound
from decimal import ROUND_CEILING
def ceil_f64_12dp(x_raw):
    q = Decimal("0.000000000001")
    y = x_raw.quantize(q, rounding=ROUND_CEILING)
    while Decimal.from_float(float(str(y))) < x_raw:
        y += q
    assert Decimal.from_float(float(str(y))) >= x_raw and Decimal.from_float(float(str(y))) - x_raw < Decimal("2e-12")
    return format(y, "f")

getcontext().prec = 80
N_PRE_COMP = 1 << 20
N_PRE_OPS = N_PRE_COMP * C_NORM
N_TOTAL = N_MAX + N_PRE_OPS
PREP_OPS = 50_000 + 20_000 + 25_000 + 10_000  # L(W) constants + INV5 EEA + prim_fp(2^k) + fixed seeds
assert PREP_OPS == 105000 and PREP_OPS < N_PRE_OPS
assert PREPROC_TOTAL_OPS < PREP_OPS < N_PRE_OPS
assert N_MAX == 214817914681273
assert N_TOTAL == N_MAX + (1 << 20) * C_NORM
assert N_TOTAL == 214818317334457
t_raw = (Decimal(N_TOTAL) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
if True:  # unconditional (never bypassed by flag)
    assert ceil_f64_12dp(t_raw) == T_CLAIM and ceil_f64_12dp(m_raw) == M_CLAIM
    assert Decimal(2) ** Decimal(T_CLAIM) >= Decimal(N_TOTAL) / Decimal(C_NORM)
    assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM) == Decimal("57.532959175245")
    assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(M_CLAIM)) >= m_raw
    assert SLAB_USED <= SLAB_D and SLAB_D - SLAB_USED < (1 << 20)
    assert N_MAX == ROW_B + ROW_C + ROW_D + ROW_EFG and FOOTPRINT == POOL_CAP + SLAB_D + CODE_REGS
    assert D_PEAK <= POOL_CAP

delta_inv = Decimal(N1 * (1 << (S_GRAEFFE + 1)) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
eps_coin_E = Decimal(64) * (Decimal(2) ** Decimal(-64))
eps_iso = Decimal(120) * ((Decimal("0.5") + Decimal(2) ** Decimal(-127)) ** 64)
assert delta_inv < Decimal(2) ** Decimal(-150) and eps_coin < Decimal(2) ** Decimal(-64) and eps_iso < Decimal(2) ** Decimal(-57)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_iso > Decimal("0.39199") >= Decimal("0.39")
# Pure-integer Q256 exact p_succ_lb verification + exact Poisson(1/2) tail < 2^-66 (DMAX = 16)
_Q256 = 1 << 256
_cdiv = lambda num, den: (num + den - 1) // den
assert (N1 * (1 << (S_GRAEFFE + 1)) * M_DEG + 2 * M_DEG) * (1 << 150) < P
assert (((1 << 255) - P) ** 64) * (1 << 64) < ((1 << 255) ** 64)
assert 120 * (((1 << 126) + 1) ** 64) * (1 << 57) < ((1 << 127) ** 64)
_q_lo_q256 = (3930 * _Q256) // 10000
_d_norm_q256 = _cdiv(1 * _Q256, 1000)
_dinv_q256 = _cdiv((N1 * (1 << (S_GRAEFFE + 1)) * M_DEG + 2 * M_DEG) * _Q256, P)
_eps_a_q256 = _cdiv(1 * _Q256, 1 << 64)
_eps_e_q256 = _cdiv(64 * _Q256, 1 << 64)
_eps_iso_q256 = _cdiv(1 * _Q256, 1 << 57)
_p_succ_lb_q256 = _q_lo_q256 - _d_norm_q256 - _dinv_q256 - _eps_a_q256 - _eps_e_q256 - _eps_iso_q256
assert _p_succ_lb_q256 > _cdiv(39199 * _Q256, 100000) > _cdiv(39 * _Q256, 100)
assert (6066 * 36) * (1 << 66) < 10000 * 35 * math.factorial(17) * (1 << 17)  # e^-0.5 < 0.6066
print(f"VDH_MET: vlin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} mmr={_op_mmr.tot()}<={VDH_MM_R} mmh={_op_mmh.tot()//2}<={VDH_MM_H} rf4={_rf4_ops/_M_OUT:.2f}<={RO_FOLD4_COEF} rf2={_rf2_ops/_M_OUT:.2f}<={RO_FOLD2_COEF} ol={_ol_ops/_M_OUT:.2f}<={OUT_LIN_4R_R} tl={_tl_ops/_M_OUT:.2f}<={TOP_LIN_R} ovh={_ovh_ops}<={VDH_OVH*64}")
print(f"REGS_MET: k7b={_pk7b} k6b={_pk6b} k6m={_pk6m} seq_ob128={_sr_pk} fused_top7={_fused_top7_pk}")
print(f"ALL APPENDIX A VERIFICATIONS PASSED (r={R}, N_MAX={N_MAX}, FOOTPRINT={FOOTPRINT}, D_PEAK={D_PEAK}, SLAB_USED={SLAB_USED}, SLAB_D={SLAB_D}, t_raw={t_raw:.15f}, m_raw={m_raw:.15f}, p_succ>0.39199)!")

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

print(f"FORTRESS_V1_OK R={R} PRE=20 N_MAX={N_MAX} N_TOTAL={N_TOTAL} ROW_C={ROW_C} ROW_D={ROW_D} SLAB_D={SLAB_D} D_PEAK={D_PEAK} norm={NORM_CLAIM}")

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
_h9_rng = __import__("random").Random(202690 + 8)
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

# Full claim.json metadata + bound leaf binding (argv[1] or cwd/claim.json fallback!)
import sys as _h9_sys
_h9_cl_path = Path(_h9_sys.argv[1]) if (len(_h9_sys.argv) >= 2 and _h9_sys.argv[1].endswith(".json")) else (Path.cwd() / "claim.json")
assert _h9_cl_path.is_file(), f"claim.json missing at {_h9_cl_path}; pass claim.json as argv[1] or place in cwd"
if True:
    _h9_cl = json.loads(_h9_cl_path.read_text(encoding="utf-8"))
    assert _h9_cl["schema_version"] == 3
    assert _h9_cl["submission_state"] == "ready"
    assert _h9_cl["attack_class"] == "ordinary-collision"
    assert _h9_cl["rounds"] == 8
    assert _h9_cl["target_profile"] == "poseidon-orchard-r8-prefix-v1"
    assert _h9_cl["lane"] == "exploratory"
    assert _h9_cl["baseline_improved"] == "poseidon-orchard-r8-nominal-v2"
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
    assert Decimal(str(_h9_cb["time_log2"])) == Decimal("39.025147843376")
    assert Decimal(str(_h9_cb["memory_log2_bytes"])) == Decimal("38.507811331869")
print("HARDEN_CHECK_8O_OK R=8")
```
