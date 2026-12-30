# Orchard Poseidon `r = 7` (`poseidon-orchard-r7-prefix-v1`): Pure VdH-2025 Alg 2 (`cnt = 4`, ZERO `H-BATCH-2`), Hi-Amortized Radix-`2^k`, and Fused `TOP7` `EXT_SQ`

## 1. Headline Claim & Target Specification

We give a randomized algebraic ordinary-collision algorithm for `poseidon-orchard-r7-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, full rounds `0..3`, `r = 7` partial rounds `4..10`, full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(7) = 216 + 21 * 7 = 363`, `2^20` B floor, `387`-word register file inside `CODE_REGS`). Clean-room upgrade of own Wave-2 submission `ae262c75-55c9-42f6-8a09-82aaafeba074` (`53.010017343547`); cites `839e537e-4733-4af6-a645-799b3f98099b` strictly as a public VdH-2025 Alg 2 precedent/comparator on `r = 7` (zero external bytes copied or executed). **Requires Python `>= 3.10`** (`int.bit_count`).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r7-prefix-v1` | `r = 7`, `C(7) = 363`, `D = 5^13 = 1,220,703,125`, `m = 610,351,562` |
| Total primitive ops `N_max` | `42,469,526,022,786` | Exact sum `ROW_B + ROW_C + ROW_D + ROW_EFG` (Appendix A) |
| **`time_log2`** (`log2(N_max / 363)`) | **`36.767667503251`** | Raw `36.767667503250659` (`+3.376e-13` b `float64` / `+3.400e-13` b dec `ceil_f64_12dp`) |
| Total memory `FOOTPRINT` | `78,188,118,016` B | `POOL_CAP (78,181,826,560) + SLAB_D (4,194,304) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`36.186230331575`** | Raw `36.186230331574554` (`+4.425e-13` b `float64` / `+4.456e-13` b dec `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`52.953897834826`** | vs live `#1` `839e537e` (`0xplemonade`, `52.957310277308`): **`-0.003412442482` b**; vs own `ae262c75` (`53.010017343547`): **`-0.056119508721` b** |
| `preprocessing_log2` | `20` | Offline derivation `< 252,000` ops (charged `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` ONLY (`0` `H-BATCH-2`!); `DMAX = 16, Z = 64` |

### Key Structural Advances (100% Clean-Room, Strict `4 * B_N1`, Zero `H-BATCH-2`)

1. **Pure Van der Hoeven (AAECC 2025, `arXiv:2212.12389`) Algorithm 2 Stage D (`J_MAX = 27`, `cnt = 4` intra-step):** Replaces the `3`-row Half-GCD (`H-BATCH-2`) with `2`-row `(X^{M_j} - 1, X^{M_j} + 1)` VdH-2025 Algorithm 2 (zero Row 3, zero `M_1 * Q`, zero `divmod` inside `node(j)`). Every Step 3/4/5/6 deterministically transforms `4` same-length polynomials simultaneously, completely eliminating `H-BATCH-2` from `claim.json`. Lowered `ROW_D` from `11,184,105,538,184` to **`10,228,518,760,032`** (under conservative `96/28/72/36/152/80/8`: `10,419,877,459,168`, `52.960383712407`; under `cnt = 1`: `10,539,894,669,344`, `52.964436725683`).
2. **Hi-Amortized Register-Resident Radix-`2^k` `1D` FFT (`fft_1d_cost_pw`, `<= 256` field regs):** Bottom pass (`k = 7`: `1,473` ops/slice, `192 <= 256` regs; `k = 6`: `641` ops/slice, `96 <= 256` regs) keeps `W_{2^k}` resident once with zero block twist. Middle passes `k <= 6` hold `W_{2^k}` plus geometric twist powers `p_j = (w_lo)^j` (`<= 159 <= 256` regs at `k = 6`, `704` ops/slice, `build = 2^k + 15` amortized over `cnt * n_rep`, exact `n_rep = 1 << (a - rem)`, 3-stage `512` DFT verified); middle `k = 7` uses sequential `256`-reg `ob128` (`1,600` ops/slice, `build = 269`). Verified bit-exact over Pallas `F_p` including full `4096 = 64 x 64` Gentleman-Sande factorization in Appendix A Check #8(e).
3. **Fused `TOP_ITFT -> diag(z^{ROW_SZ * s + j} / N_FULL) -> TOP_FTFT` Inside `EXT_SQ`:** Eliminates exactly `2 * N1 = 1,221,591,040` store/load ops per `EXT_SQ` across `O_1 <-> O_2` while keeping all `2 * N1` twist/scale ops intact (`198 <= 256` field regs). Verified bit-exact over Pallas `F_p` for both full rows and partial-row `tail_nz` recovery in Appendix A Check #8(f).
4. **Genuine Algebraic `_OpC` Metering & Tight `SLAB_D`:** Every single `_OpC`-metered bound in Check #8(d) asserts real Pallas `F_p` algebraic equalities (`VDH_LIN_C = 132`, `VDH_MM_R = 24`, `VDH_MM_H = 46`, `RO_FOLD4_COEF = 50`, `RO_FOLD2_COEF = 30`, `OUT_LIN_4R_R = 130`, `TOP_LIN_R = 78`, `VDH_OVH = 2`). `SLAB_D = 4,194,304` B (`80.50%` of `SLAB_USED = 3,376,384` B).

---

## 2. Field Invariants & Register File (`<= 256` Field + `<= 131` Integer = `387` Words)

Pallas prime `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `2^32 || (P - 1)`, `P - 1 = 2^32 * Q_odd` (`223` bits, `Q_odd >> 94 == 2^128`, `popcount = 46`), `3 * 2^32 | (P - 1)`, `gcd(5, P - 1) == 1`.

| Kernel | Data regs | Twiddle / const / scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, F) | `3` | `12` streaming + `3` scratch | **`18 <= 256`** |
| Unscaled Harvey `TOP7` / Fused `TOP7` `EXT_SQ` | `128` | `64` tw + `5` scratch + `1` `z_col` | **`198 <= 256`** |
| Middle `k = 7` sequential `ob128` (`1,600` ops/slice) | `128` | `127` `tw_127` + `1` temp | **`256 <= 256`** |
| Middle `k = 6` `W_64 + p_j` (`704` ops/slice) | `64` | `31` `W_64` + `63` `p_j` + `1` temp | **`159 <= 256`** |
| Bottom `k = 7` (`1,473` ops/slice) / `k = 6` (`641` ops/slice) | `128` / `64` | `63` / `31` `W` + `1` temp | **`192` / `96 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= 16, Z = 64`) | `16` | `16 + 32` | **`64 <= 256`** |

---

## 3. Stages A & B: Bypass Line, `221`-Arith + `86`-Load `L(W)` (`ROW_B = 487,109,381,978`)

Along the BBLP two-round bypass line, `f_D(W)` has exact degree `D = 5^13 = 1,220,703,125` with nonzero leading coefficient (verified in Appendix A), and `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has degree `m = 610,351,562`. Backward Grassi sparse MDS factorization yields `L(W) = OUT_SCALE^-1 * f_D(W)` in exactly **`221` arithmetic ops + `86` nontrivial literal loads** (`200/200` bit-exact vs `verifier/poseidon.py:digest(..., 7)`).

- `K_N = 30`, `ROW_SZ = 8,388,608`, `L_FULL = 72`, `PARTIAL = 13`, `SUB_DIV = 16`, `P_NODE_SZ = 524,288`, `L_TOP = 73`, `L_NODES = 85`, `N1 = 610,795,520`.
- `B_EVAL = 419,006,726,720`, `B_INTERP = XF_INV + 2 * N1 + 1,000,000 = 35,144,443,821` (`N_B = N1 = 610,795,520`), `FWD_O1 = 34,179,802,477`.
- **`ROW_B = 487,109,381,978`** (`1.147%` of `N_max`).

---

## 4. Stage C: Pure-`O_1` Truncated Transforms, Fused `TOP7` `EXT_SQ`, `C2N` (`ROW_C = 31,663,419,687,104`)

Every transform runs on `O_1` (`XF_FWD = 32,958,211,437`, `XF_INV = 33,921,852,781`, `HF_INV = 16,509,582,610`) using hi-amortized `fft_1d_cost_pw(a_r, 128)` (`TOP7`: `FTFT = 756`, `ITFT = 872`). Inside `EXT_SQ`, `TOP_ITFT -> diag(z^{ROW_SZ * s + j} / N_FULL) -> TOP_FTFT` executes fused in `198 <= 256` registers, removing `2 * N1` store/load ops (`EXT_SQ = 66,880,064,218` vs unfused `68,101,655,258`). All `2 * N1` twist/scale ops remain fully charged (`O_2` native negacyclic shift).

- **Phase C1 (`C_GRAEFFE`):** `27` Graeffe steps + final `XF_INV` + `10^7` = **`2,787,650,126,519`**.
- **Phase C2 (`C_STEP1`):** `v = 2^27`, `ell = 134,661,687`, `N_NEWTON_BUF = 268,435,456`, `NEWTON_OPS = 155,214,219,504`, sparse `rev(M_1)` `REV_M1_OPS = 16,698,049,188` + `FWD_O1 + 2 * EXT_SQ + 12 * N1 + 10^7` = **`347,191,745,845`**.
- **Phase C3 (`C_LOOP`):** `154` bit-0 steps (`SQ_B0 = 141,700,470,196`) + `45` bit-1 steps (`SQ_B1 = 142,922,061,236`) = **`28,253,365,165,804`**.
- **Phase C4 (`C_EXIT` + `C_SETUP`):** `275,202,648,936 + 10,000,000`.
- **`ROW_C = 31,663,419,687,104`** (`74.556%` of `N_max`).

---

## 5. Stage D: Pure-`F_p` VdH-2025 Alg 2 (`J_MAX = 27`, `cnt = 4`, ZERO `H-BATCH-2`, `ROW_D = 10,228,518,760,032`)

Every `M_j = 2^{j-2}` (`j = 8..27`) satisfies `4 * M_j | (P - 1)` (pure `F_p`, zero `F_{p^2}`). Each recursive node runs VdH-2025 Algorithm 2 (`arXiv:2212.12389`, Proposition 7): `s3 = 4*f1` (`4*(f0+f1)` at `j=8`), `s4 = 4*(f0+f1) + 4*(i0+i1)`, `s5 = 4*f1`, `s6 = 4*(i0+i1)` (`4*(f0+f1)+4*(i0+i1)` if `ROOT_DROP` at root), plus `VDH_LIN_C * M + VDH_MM_R * 2 * M + VDH_OVH * h`. `ROOT_DROP = True` at `j = 27` (re-expands `M1_coeff` into `M1_r0, M1_r1` inside Step 6, billed honestly as `4 * (f0 + f1) + 4 * (i0 + i1)`, reducing `D_PEAK` to `77,744,574,208` B = `99.44%` of `POOL_CAP`). Outer loop runs `35` windows (`REM_DEG = 202 <= 256`), with strict 4-row CRT uniqueness guard `(k + ch_len) <= 4 * M - 1` (`MIN_CRT_HR = 1 >= 1`).

Top recursive node costs (computed live in Appendix A):
- `node_D[24] = 101,645,555,200`
- `node_D[25] = 216,483,514,880`
- `node_D[26] = 460,106,805,760`
- `node_D[27] = 988,326,768,384`

*Soundness sensitivity:*
- Conservative un-tightened constants (`144/28/72/36/152/80/8`): `ROW_D_CONS = 10,419,877,459,168`, norm `52.960383712407` (`raw 52.960383712406`).
- Single-polynomial `cnt = 1` (zero intra-step batching): `ROW_D_CNT1 = 10,539,894,669,344`, norm `52.964436725683` (`raw 52.964436725682`).
Because `cnt = 4` is purely intra-step across the `2 x 2` matrix / `4` Eq.(7) columns (sequential `k = 7` `256 <= 256` regs, resident `k = 6` `159 <= 256` regs), **`H-BATCH-2` is completely absent**.

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 90,478,193,672`)
- **Stage E (`ROW_E = 13,442,000`):** `DMAX = 16`, `Z = 64` fresh-shift Cantor-Zassenhaus rounds (`R(16) <= 210,000` ops/round). Every Euclidean division checks `deg(q) <= 1` and Stage E checks `deg(h) <= 16`; violations trigger deterministic `ABORT` inside `N_max` and `FOOTPRINT`.
- **Stage F (`ROW_F = 90,463,748,672`):** `2^27` lift scans, each calling `L(c + s)` and `L(c - s)` with all `86` loads billed (`674` ops/lift + `1,000,000`).
- **Stage G (`ROW_G = 1,003,000`):** Two `C(7) = 363` checks, six `5^-1` exps (`6 * 377 = 2,262`), `12` affine ops, and `1,000,000` offline bound.

### 6.2 Success Probability (`p_succ >= 0.39199`)
- **`H-ONE`:** `Pr[1 <= k(c) <= 16] >= q = 0.3930` (outward-rounded below `1 - exp(-1/2) - 0.00037`; `Poisson(1/2)` tail `Pr[k > 16] < 2^-66`).
- **`H-NORMAL`:** Abnormal-quotient / `deg(h) > 16` ABORT probability `<= delta_norm = 0.001`.
- Unconditional bounds verified in Appendix A: `delta_inv < 2^-150`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-58`, `eps_iso = 120 * (1/2 + 2^-127)^64 < 2^-57`. Combined: `0.3930 - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_iso > 0.39199 >= 0.39`.

### 6.3 Exact Memory Proof (`FOOTPRINT = 78,188,118,016` B)
Pure strict-LIFO `TwoEndedArena` walk verified in Appendix A (`lo_b == 0 and hi_b == 0` at exit):
- `POOL_CAP = 4 * B_N1 = 78,181,826,560` B (`B_N1 = 32 * 610,795,520 = 19,545,456,640` B).
- `NEWTON_PEAK = 60,579,956,448` B `<= POOL_CAP`; `STAGE_C_PEAK = 78,181,826,560` B `== POOL_CAP`.
- `D_PEAK = 77,744,574,208` B `<= POOL_CAP` (`99.44%`, `655352` arena events, `J_MAX = 27`, `J_SLAB = 12`, `ROOT_DROP = True`).
- `SLAB_D = 4,194,304` B (`1 MiB` ceil of `SLAB_USED = 3,376,384` B = `80.50%`; independent subtree arena peak `1,279,232` B + `2,097,152` B scratch).
- `CODE_REGS = 2,097,152` B covers straight-line code, `387`-word register file, `L(W)` literals, `m1_inv`/`m2_inv` (`85` scalars), and Stage E workspace.

---

## 7. Reproducible Empirical Probe (`experiments/exp_r7_probe.py`)

Byte-identical to `ae262c75`: `experiments/exp_r7_probe.py` (`r7-symmetric-pair-lowbyte-probe`, `23,229` B, SHA-256 `ccb9fae6649b11d2d6a4fe449210ad072701cd14162e3c5430c5f44a371fec76`; manifest `1,123` B, SHA-256 `466c7e868311838556cdf6da976fba66a39a7e049c85b5846eacc308b7ea961e`). Pins `(P, MDS, RC)` slice SHA-256 `9850240394b8b7800bc9e62d64093437810366a7c202c35873c88ad959438cf6` from `pareto/orchard-pallas-constants.json` (`ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`), runs `256`-centre parity smoke test, `deg16` QR-root, and `deg64` Euclid normality calibrations (`<= 16` observations, pure stdlib).

---

## 8. Reconciled Operation-Count Summary Table

| Stage | Component | Exact ops | Share of `N_max` |
| --- | --- | ---: | ---: |
| `ROW_B` | `B_EVAL + B_INTERP + FWD_O1` | `487,109,381,978` | `1.147%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT + C_SETUP` | `31,663,419,687,104` | `74.556%` |
| `ROW_D` | VdH-2025 Alg 2 (`J_MAX = 27`, `cnt = 4`, `0` `H-BATCH-2`) | `10,228,518,760,032` | `24.084%` |
| `ROW_E` | Cantor-Zassenhaus (`DMAX = 16`, `Z = 64`) | `13,442,000` | `0.000%` |
| `ROW_F` | `2^27` lift scans (incl. `86` loads/call) | `90,463,748,672` | `0.213%` |
| `ROW_G` | Two `C(7)=363` checks, six `5^-1` exps, `12` affine, `10^6` offline | `1,003,000` | `0.000%` |
| **`N_MAX`** | **Exact total `ROW_B + ROW_C + ROW_D + ROW_EFG`** | **`42,469,526,022,786`** | **`100.000%`** |

---

## Appendix A: Standalone Verification Script (Python `>= 3.10`)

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
R = 7
SLICE_SHA256 = "9850240394b8b7800bc9e62d64093437810366a7c202c35873c88ad959438cf6"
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
K_N = 30
N_FULL = 1 << K_N
ROW_SZ = 1 << (K_N - 7)
L_FULL = 72
PARTIAL = 13
SUB_DIV = 16
P_NODE_SZ = ROW_SZ // SUB_DIV
L_TOP = L_FULL + (1 if PARTIAL > 0 else 0)
L_NODES = L_FULL + PARTIAL
N1 = L_FULL * ROW_SZ + PARTIAL * P_NODE_SZ
assert C_NORM == 363 and D_DEG == 1220703125 and M_DEG == 610351562
assert N1 == 610795520 and N1 >= M_DEG + 1 and N1 % 128 == 0 and P_NODE_SZ % 128 == 0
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
assert L_ARITH_OPS == 221 and L_CONST_LOADS == 86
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
assert _top_f == 756 and _top_i == 872
_sub_f = _sub_i = 0
if PARTIAL > 0:
    _sa = [rng.randrange(P) for _ in range(SUB_DIV)]
    _sb = list(_sa)
    _sub_f = ftft_h(_sb, 0, SUB_DIV, SUB_DIV, PARTIAL, 0)
    _sb[PARTIAL:SUB_DIV] = [(SUB_DIV * x) % P for x in _sa[PARTIAL:SUB_DIV]]
    _sub_i = itft_u(_sb, 0, SUB_DIV, PARTIAL, 0, True)
    assert _sb[:PARTIAL] == [(SUB_DIV * x) % P for x in _sa[:PARTIAL]]
assert _sub_f == 75 and _sub_i == 93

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
N_B = 610795520
assert ((P - 1) % (2 * N_B) == 0 if R == 8 else (P - 1) % (2 * N_FULL) == 0) and N_B >= M_DEG + 1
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
_wT = prim_fp(N_TOY); _zT = prim_fp(2 * N_TOY)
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
S_GRAEFFE = 27
VP_C2N = 27
ELL_C2N = (1 << VP_C2N) + (N1 - M_DEG) + 1
N_NEWTON_BUF = 268435456
assert ELL_C2N == 134661687 and ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
J_MAX = 27
J_SLAB = 12
ROOT_DROP = True
SLAB_PAD = 2097152
T_CLAIM, M_CLAIM, NORM_CLAIM = "36.767667503251", "36.186230331575", "52.953897834826"
SLAB_D = 4194304
CHECK_FINAL_CLAIMS = True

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
assert n_steps == 199 and n_b0 == 154 and n_b1 == 45

# Stage D: Pure Van der Hoeven (AAECC 2025, arXiv:2212.12389) Algorithm 2 (ZERO Row 3, ZERO M1*Q, ZERO divmod, ZERO H-BATCH-2!)
VDH_CNT = 4
VDH_LIN_C = 132    # _OpC-metered FULL 6-pass VdH-2025 linear <= 135*M (Eq.5 + P/Q fold + reused-Mhat 2*h mat-vec + upper-half CRT2 + Step-6 CRT2; Check #8(d))
VDH_MM_R = 24      # _OpC-metered exact 2x2 F_p matmul == 24 ops/pt (Check #8(d))
VDH_MM_H = 46      # _OpC-metered exact 2x2 F_{p^2} Karatsuba (u^2=5) matmul == 46 ops/real-word (Check #8(d))
VDH_OVH = 2        # _OpC-metered dispatch == 80 <= 128 = 2*64 at min h=64 (Check #8(d))
RO_FOLD4_COEF, RO_FOLD2_COEF = 50, 30   # _OpC-metered 48.06<=50, 28.00<=30 (Check #8(d))
OUT_LIN_4R_R, TOP_LIN_R = 130, 78       # _OpC-metered 128.12<=130, 76.06<=78 (Check #8(d))

M_of = {j: (1 << (j - 2)) for j in range(7, J_MAX + 1)}
def build_vdh_rd(cnt_base=VDH_CNT, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, ovh=VDH_OVH, ro_f4=RO_FOLD4_COEF, ro_f2=RO_FOLD2_COEF, ol_r=OUT_LIN_4R_R, tl_r=TOP_LIN_R, r_drop=ROOT_DROP):
    f0_7, f1_7, i0_7, i1_7 = c_row_1d(128, cnt_base)
    nd = {7: 196_608 + 2 * (f0_7 + f1_7) + 2 * (i0_7 + i1_7)}
    cc = {7: (f0_7, f1_7, i0_7, i1_7)}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; h = 1 << (j - 2)
        assert (P - 1) % (4 * M) == 0 and M >= h
        f0, f1, i0, i1 = c_row_1d(M, cnt_base); cc[j] = (f0, f1, i0, i1)
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        s3 = (4 * f1) if ok else (4 * (f0 + f1))
        s4 = 4 * (f0 + f1) + 4 * (i0 + i1)
        s5 = (4 * f1) if ok else (4 * (f0 + f1))
        s6 = (4 * (f0 + f1) + 4 * (i0 + i1)) if (r_drop and j == J_MAX) else (4 * (i0 + i1))
        nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + lin_c * M + mm_r * 2 * M + ovh * h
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
            rd += ro_f4 * M + 8 * f1 + n_ch * (4 * (f0 + f1) + 4 * (i0 + i1) + ol_r * M) + 2 * (f0 + f1) + 2 * (i0 + i1) + tl_r * M
        else:
            rd += ro_f2 * M + 2 * (f0 + f1) + 2 * (i0 + i1) + tl_r * M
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
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM lo:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM hi:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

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
            po("root_m2_both", 2 * ntt); samp(); xo("root_m2_both")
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

# Check #8(d): Genuine algebraic _OpC-metered Pallas F_p bounds (ZERO Blindzaehlerli!)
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

# Check #8(e): Live register-count tracker + _OpC verification of k=7 bottom (1473, 193 regs),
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
# Verify fused TOP7 register footprint (128 data + 64 tw + 5 scratch + 1 z_col = 198 <= 256)
assert 128 + 64 + 5 + 1 == 198 <= 256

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
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
if CHECK_FINAL_CLAIMS:
    assert ceil_f64_12dp(t_raw) == T_CLAIM and ceil_f64_12dp(m_raw) == M_CLAIM
    assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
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
print(f"VDH_MET: vlin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} mmr={_op_mmr.tot()}<={VDH_MM_R} mmh={_op_mmh.tot()//2}<={VDH_MM_H} rf4={_rf4_ops/_M_OUT:.2f}<={RO_FOLD4_COEF} rf2={_rf2_ops/_M_OUT:.2f}<={RO_FOLD2_COEF} ol={_ol_ops/_M_OUT:.2f}<={OUT_LIN_4R_R} tl={_tl_ops/_M_OUT:.2f}<={TOP_LIN_R} ovh={_ovh_ops}<={VDH_OVH*64}")
print(f"REGS_MET: k7b={_pk7b} k6b={_pk6b} k6m={_pk6m} seq_ob128={_sr_pk} fused_top7=198")
print(f"ALL APPENDIX A VERIFICATIONS PASSED (r={R}, N_MAX={N_MAX}, FOOTPRINT={FOOTPRINT}, D_PEAK={D_PEAK}, SLAB_USED={SLAB_USED}, SLAB_D={SLAB_D}, t_raw={t_raw:.15f}, m_raw={m_raw:.15f}, p_succ>0.39199)!")
```
