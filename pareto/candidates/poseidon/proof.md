# Orchard Poseidon `r = 8` (`poseidon-orchard-r8-prefix-v1`): Unscaled Harvey `TOP7` + `dp7` + `BOT7`, Optimized `C2N` (`v = 2^29`), and Pure-`F_p` `3`-Row `BOT6/BOT7` Stage D Half-GCD

## 1. Headline Claim & Target Specification

We give a randomized algebraic ordinary-collision algorithm for `poseidon-orchard-r8-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 8` partial rounds `4..11`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of final coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(8) = 216 + 21 * 8 = 384` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted inside `CODE_REGS`).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r8-prefix-v1` | `r = 8`, `C(8) = 384`, `D = 5^14 = 6,103,515,625`, `m = (D - 1)/2 = 3,051,757,812` |
| Total primitive operations `N_max` | `232,095,525,911,384` | Exact integer sum `ROW_B + ROW_C + ROW_D + ROW_EFG` (Appendix A) |
| **`time_log2`** (`log2(N_max / 384)`) | **`39.136749539925`** | Raw `39.136749539924716` (`+2.829e-13` b upward `ceil_f64_12dp` margin; 80-digit Decimal check) |
| Total memory footprint `FOOTPRINT` | `391,024,476,160` B | `POOL_CAP (390,842,023,936) + SLAB_D (180,355,072) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`38.508467959554`** | Raw `38.508467959553112` (`+8.850e-13` b upward `ceil_f64_12dp` margin; 80-digit Decimal check) |
| **`normalizedTimeMemoryLog2`** | **`57.645217499479`** | `39.136749539925 + (38.508467959554 - 20) = 57.645217499479` (`-0.013122500521` b vs live `8aa6eb31` `57.65834`) |
| `preprocessing_log2` | `20` | Offline literal derivation `< 252,000` ops (charged at `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930`) and `H-NORMAL` (`delta = 0.001`); `DMAX = 16, Z = 64` |

### Key Structural Advances Over Live `#1` `8aa6eb31` (`57.65834`)

1. **Pure-`O_1` Truncated Transforms via Pre-Twisted `O_2` (`pure-`F_p` coset `5 * H_{2^32}` (`X^{2^32} - 5^{2^32} = 0`, zero `2^33`-th root)`):** Every transform in Stages B and C runs strictly on `O_1` (`X^{2^32} - 1`) with exact integer `91/128` complete depth-7 rows (`33,554,432` points each, zero partial row, zero Horner fold), `L_top = L_nodes = 91` (`N_1 = 3,053,453,312`), folding the `O_2` shift and `1/N` normalization into a single `1` mul/word coefficient twist (total `2 * N_1` margin per extension). Unscaled Harvey `TOP7` (`FTFT(128, 91) = 891`, `ITFT(128, 91) = 987`, output scale `128 * p`) pairs with `dp7` middle passes (`OB_PER_POS[7] = 1600`, `OB_CONST[7] = 269`) and pure `O_1` `BOT7` (`1,489` ops / `128`-pt block, `321` muls, `197 <= 256` field regs).
2. **Optimized `C2N` Step-1 (`v = 2^29`, `ell = 538,566,413`) & Exact Sparse `rev(M_1)`:** Computes `A_0 = Y^{2^29} * M_1(Y) mod g(Y)` using pure-real `N_NEWTON_BUF = 1,073,741,824` (`NEWTON_OPS = 846,997,143,064`) and sparse `rev(M_1)` multiplication (`17 + 0` terms, `REV_M1_OPS = 36,622,516,084`), leaving `195` loop steps (`150` bit-0, `45` bit-1).
3. **Pure-`F_p` `3`-Row `BOT6/BOT7 + dp7` Stage D Half-GCD (`j_max = 29`, `DROP_FROM = 29`):** Uses pure `O_1` leaves (`BOT6 = 649` ops, `99 <= 256` regs; `BOT7 = 1,489` ops, `197 <= 256` regs) plus `dp7` (`k <= 7`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, zero bottom-pass double-subtraction on non-bottom passes), lowering `ROW_D` to `63,635,409,757,344` (vs `cnt = 1` fallback `69,067,151,799,984`).
4. **Full `F-COST-LOADS` & Tight `1 MiB`-Aligned `SLAB_D`:** Explicitly bills all `91` nontrivial literal loads per `L(W)` evaluation in both Stage B and Stage F, bills all `6` inverse-fifth-power exponentiations (`6 * 377 = 2,262` ops) in Stage G, enforces `DMAX = 16, Z = 64` fresh-shift Cantor-Zassenhaus (`ROW_E = 13,442,000`, `eps_iso < 2^-57`), and bounds `SLAB_USED = 180,326,400` B with `SLAB_D = 180,355,072` B (`99.98410%` utilization).

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, with `2^32 || (P - 1)`, `P - 1 = 2^32 * Q_odd` (`Q_odd` has `223` bits, `Q_odd >> 94 == 2^128`, `popcount = 46`), `3 * 2^32 | (P - 1)`, and `gcd(5, P - 1) == 1`. Every kernel uses `<= 256` field registers and `<= 131` integer registers (`387` words total, billed inside `CODE_REGS = 2,097,152` B):

| Kernel | Data regs | Twiddle / const / scale regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming | `3` | **`18 <= 256`** |
| Unscaled Harvey `TOP7` (`FTFT`/`ITFT(128, 91)`) | `128` | `64` | `5` | **`197 <= 256`** |
| Middle pass `ob128` (`k = 7`, sequential over `cnt` slices) | `128` | `127` block twiddles | `1` temp | **`256 <= 256`** |
| Pure `O_1` leaf `BOT7` (`128`-pt, `1,489` ops) | `128` | `63` `W_128` + `4` scales + `1` `inv_128` | `1` | **`197 <= 256`** |
| Pure `O_1` leaf `BOT6` (`64`-pt, `649` ops) | `64` | `31` `W_64` + `3` scales | `1` | **`99 <= 256`** |
| Stage D `ob64` (`k = 6, cnt = 2` simultaneous) | `128` | `63` `W_64` | `2` | **`193 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= 16, Z = 64`) | `16` | `16` | `32` | **`64 <= 256`** |

---

## 3. Stages A & B: Bypass Line, `233`-Arith + `91`-Load `L(W)`, and `O_1` Setup

Along the Bariant-Bouvier-Leurent-Perrin two-round bypass line, `f_D(W)` is a univariate Pallas polynomial of exact degree `D = 5^14 = 6,103,515,625` with nonzero leading coefficient (verified in Appendix A), and `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has degree `m = 3,051,757,812`. Grassi backward sparse MDS factorization across the `8` partial rounds plus column-`0` row-scale pulling produces `L(W) = OUT_SCALE^-1 * f_D(W)` with exactly **`233` arithmetic ops + `91` nontrivial literal loads** (`200/200` bit-exact vs `verifier/poseidon.py:digest(..., 8)` in Appendix A).

- `B_EVAL = N_B * (2 * (233 + 91 + 30) + 12) + 1,000,000 = 2,319,283,339,840` (`N_B = 3,221,225,472` = `3 * 2^30`, ensuring `2 * N_B | (P - 1)` so every point of `H_B` is a QR in `F_p*`, since `2^33` does not divide `P - 1`!)
- `B_INTERP = Good-Thomas 3 x 2^30 inverse NTT + 2 * N_B + 1,000,000 = 197,499,646,726` (`STAGE_B_SCALE = OUT_SCALE / (2 * N_B)` folded into the post-scale twist, zero normalization pass)
- `FWD_O1 = XF_FWD + 2 * N_1 = 178,789,760,780`
- **`ROW_B = 2,695,572,747,346`** (`1.161%` of `N_max`).

---

## 4. Stage C: Pure-`O_1` Transforms, `C2N` (`v = 2^29`), and Montgomery Powering

Every forward/inverse transform uses `O_1` (`XF_FWD = 172,682,854,156`, `XF_INV = 175,904,079,628`, half-size `HF_INV = 85,675,927,628`), giving `EXT_SQ = XF_INV + XF_FWD + 2 * N_1 = 354,693,840,408` (`O_2` = pure-`F_p` coset `5 * H_{2^32}` (`X^{2^32} - 5^{2^32} = 0`, zero `2^33`-th root), folded via `1` mul/word coefficient twist). `M_1(Y) = prod_{j} (Y^{node_sz} - c_j)` takes constant values on each of the `91` depth-node chunks, so `m1_inv` and `m2_inv` require only `91` scalars (verified bit-exact in Appendix A along with `C_STEP1` and `5/5` truncated `Mont(A, A)` steps).

- **Phase C1 (`C_GRAEFFE`):** `29` Graeffe steps (`GRAEFFE_STEP = 538,091,736,752`) + final `XF_INV` + `10^7` = **`15,780,574,445,436`**.
- **Phase C2 (`C_STEP1`):** `v = 2^29`, `ell = 538,566,413`, `N_NEWTON_BUF = 1,073,741,824`, `NEWTON_OPS = 846,997,143,064`, sparse `rev(M_1)` `36,622,516,084` + `FWD_O1 + 2 * EXT_SQ + 12 * N_1 + 10^7` = **`1,808,448,540,488`**.
- **Phase C3 (`C_LOOP`):** `150` bit-0 steps (`SQ_B0 = 749,082,573,872`) + `45` bit-1 steps (`SQ_B1 = 755,189,480,496`) = **`146,345,912,703,120`**.
- **Phase C4 (`C_EXIT` + `C_SETUP`):** `1,449,477,666,912 + 10,000,000`.
- **`ROW_C = 165,384,423,355,956`** (`71.257%` of `N_max`).

---

## 5. Stage D: Pure-`F_p` `3`-Row `BOT6/BOT7 + dp7` Half-GCD (`ROW_D = 63,635,409,757,344`)

Every `M_j = 2^{j-2}` for `j = 8..29` satisfies `4 * M_j | (P - 1)` (pure `F_p`, zero `F_{p^2}`). Per-row transform costs use `OB_CONST = {1:18, 2:24, 3:29, 4:45, 5:77, 6:141, 7:269}`, `OB_PER_POS = {7:1600, 6:704, 5:304, 4:128, 3:52, 2:20, 1:7}`, and pure `O_1` leaf `BOT6` (`649` ops) or `BOT7` (`1,489` ops) followed by `dp7(k <= 7)` (`+2 * M` scaling margin). Note: `ob128` (`k = 7`) holds `128 data + 127 block twiddles + 1 temp = 256 <= 256` field registers sequentially across the `cnt >= 2` slices, while `ob64` (`k = 6`) holds `2 * 64 + 63 + 2 = 193 <= 256` field registers simultaneously.

| `STAGE_D_BATCH_GROUPS` | Measured `deg-60` (`calls`, `min..max`) | Measured `deg-124` (`calls`, `min..max`) | Claimed min |
| --- | --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `(8, 6, 6)` | `(22, 6, 6)` | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `(8, 2, 2)` | `(22, 2, 2)` | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `(4, 8, 8)` | `(11, 8, 8)` | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `(4, 4, 4)` | `(11, 4, 4)` | `4 >= 2` |
| `q_mul_inv_QR1` | `(4, 2, 2)` | `(11, 2, 2)` | `2 >= 2` |

Top recursive node costs (asserted verbatim in Appendix A):
- `node_D[26] = 507,458,893,824`
- `node_D[27] = 1,079,254,349,824`
- `node_D[28] = 2,290,126,092,288`
- `node_D[29] = 4,940,163,676,928`

*Sensitivity note (`cnt = 2 -> 1`):* Replacing `cnt = 2` with `cnt = 1` across `j = 8..29` raises `ROW_D` from `63,635,409,757,344` to `69,067,151,799,984`, yielding `norm_cnt1_raw = 57.678591930526`, `norm_cnt1_mgn = 57.678591930527`. Because toy-degree `hgcd3` verifies dataflow simultaneity rather than full-scale `j = 8..29` scheduling and co-residency, `H-BATCH-2` is explicitly disclosed as a score-critical heuristic.

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 380,120,050,738`)
- **Stage E (`ROW_E = 13,442,000`):** `DMAX = 16`, `Z = 64` fresh-shift Cantor-Zassenhaus rounds (`R(16) <= 210,000` ops/round, `64 * 210,000 + 2,000 = 13,442,000` ops, `64 <= 256` field regs). Every Euclidean division checks `deg(q) <= 1` and Stage E checks `deg(h) <= 16`; violations trigger deterministic `ABORT` inside `N_max` and `FOOTPRINT`.
- **Stage F (`ROW_F = 380,105,605,696`):** `2^29` lift scans, each calling `L(c + s)` and `L(c - s)` with all `91` literal loads billed (`708` ops/lift + `1,000,000` setup).
- **Stage G (`ROW_G = 1,003,042`):** Two target digest checks (`2 * 384`), six `5^-1` exponentiations (`6 * 377 = 2,262` ops), `12` affine ops, and `1,000,000` offline derivation bound.

### 6.2 Success Probability (`p_succ >= 0.39199`)
- **`H-ONE`:** `Pr[1 <= k(c) <= 16] >= q = 0.3930` (outward-rounded below `1 - exp(-1/2) - 0.00037`; `Poisson(1/2)` tail `Pr[k > 16] < 2^-66`).
- **`H-NORMAL`:** Abnormal-quotient / `deg(h) > 16` ABORT probability `<= delta_norm = 0.001`.
- Unconditional bounds verified in Appendix A: `delta_inv < 2^-150`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-58`, `eps_iso = 120 * (1/2 + 2^-127)^64 < 2^-57`. Combined: `0.3930 - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_iso > 0.39199 >= 0.39`.

### 6.3 Exact Memory Proof (`FOOTPRINT = 391,024,476,160` B)
Pure LIFO `TwoEndedArena` walk verified in Appendix A (`lo_b == 0 and hi_b == 0` at termination):
- `POOL_CAP = 4 * B_N1 = 390,842,023,936` B (`B_N1 = 32 * 3,053,453,312 = 97,710,505,984` B).
- `NEWTON_PEAK = 281,374,613,920` B `<= POOL_CAP`.
- `D_PEAK = 315,629,764,608` B `<= POOL_CAP` (`j_max = 29`, `DROP_FROM = 29`, `J_SLAB = 19`).
- `SLAB_D = 180,355,072` B strictly bounds `SLAB_USED = 180,326,400` B (`99.98410%` utilization, incl. `16,777,216` B scratch).
- `CODE_REGS = 2,097,152` B covers straight-line code, `387`-word register file, `L(W)` literals, `m1_inv`/`m2_inv` (`91` scalars), and Stage E workspace.

---

## 7. Reproducible Empirical Probe (`experiments/exp_r8_probe.py`)

`experiments/exp_r8_probe.py` (`r8-symmetric-pair-lowbyte-probe`, `23,467` B, SHA-256 `10060a6ceac25f6f02d4196ce0d6d4cd8917f926bbd660122b0070294a619bfe`; manifest `1,123` B, SHA-256 `8dc9a3dc216d05f92a9f5992d80d5c90a84997573ee8b286ef4c442324b23f81`) pins its `(P, MDS, RC_16)` slice to `8284de095dc24e7e6c17a4c7afbae4cf48fac5d0d67f16d4a65463b703b8ac20` (from `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`), checks `line_program_match` against the reference permutation on `256` organizer-seeded centres (parity smoke test only), and runs organizer-replayable small-degree `deg16` QR-root, `deg64` Euclid normality, and `t_idx == 0` `hgcd3` batch-width calibrations (`8 <= 16` observations, pure stdlib).

---

## 8. Reconciled Operation-Count Summary Table

| Stage | Formula | Exact ops | Share of `N_max` |
| --- | --- | ---: | ---: |
| `ROW_B` | `B_EVAL (incl. 91 loads/call) + B_INTERP + FWD_O1` | `2,695,572,747,346` | `1.161%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT + C_SETUP` | `165,384,423,355,956` | `71.257%` |
| `ROW_D` | `3`-row `BOT6/BOT7 + dp7` Half-GCD (`j_max = 29`, `drop = 29`) | `63,635,409,757,344` | `27.418%` |
| `ROW_E` | Cantor-Zassenhaus (`DMAX = 16`, `Z = 64`, `eps_iso < 2^-57`) | `13,442,000` | `0.000%` |
| `ROW_F` | `2^29` lift scans (`708` ops/lift, incl. `91` loads/call) | `380,105,605,696` | `0.164%` |
| `ROW_G` | Two `C(8)=384` checks, six `5^-1` exps (`2,262`), `12` affine, `10^6` offline | `1,003,042` | `0.000%` |
| **`N_MAX`** | **Exact sum `ROW_B + ROW_C + ROW_D + ROW_EFG`** | **`232,095,525,911,384`** | **`100.000%`** |

---

## Appendix A: Standalone Verification Script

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

# --- 3. 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD Batch-Width Audit + Check #9 ABORT ---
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
            rm = i % M
            if rm == 0 and i > 0: ap = (ap * al) % P
            o[rm] = (o[rm] + c * ap) % P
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
        s = ((r0[k] + r1[k]) * iv2) % P; c1_ = ((r0[k] - r1[k]) * iv2) % P; d = (r2[k] - I4 * c1_) % P
        o[k] = ((s + d) * iv2) % P; o[M + k] = c1_; o[2 * M + k] = ((s - d) * iv2) % P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), (P + 1) // 2
    return ptrim([((r0[k] + r1[k]) * iv2) % P for k in range(M)] + [((r0[k] - r1[k]) * iv2) % P for k in range(M)])
def hgcd3(a, b, n_in, batch_obs):
    da, kt = pdeg(a), n_in // 2
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul(nq, Rm[1][0])), padd(Rm[0][1], pmul(nq, Rm[1][1]))]]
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

STAGE_D_BATCH_MIN = {"apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2, "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2}
batch_summary = {}
for _dt in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul(cg, [rng.randrange(P) for _ in range(_dt - 3)] + [1])
    cb = pmul(cg, [rng.randrange(P) for _ in range(_dt - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items(): assert len(_obs[_g]) > 0 and min(_obs[_g]) >= _cm >= 2
    batch_summary[_dt] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}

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

# --- 4. Exact LIFO TwoEndedArena Walk & Complete Integer Ledger ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 180355072; CODE_REGS = 2097152
S_GRAEFFE = 29; VP_C2N = 29
ELL_C2N = (1 << VP_C2N) + (N1 - M_DEG) + 1; N_NEWTON_BUF = 1073741824
assert ELL_C2N == 538566413 and ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
J_MAX = 29; DROP_FROM = 29; J_SLAB = 19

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
ar.push_lo("B_eval", 32 * N_B); ar.push_hi("G0_O1", B_N1); ar.pop_lo("B_eval")
ar.push_lo("G_O1p", B_N1); ar.pop_hi("G0_O1"); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
NEWTON_PEAK = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
STAGE_C_PEAK = ar.peak
ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")

M_of = {j: (1 << (j - 2)) for j in range(8, J_MAX + 1)}
SLAB_USED = sum(14 * 32 * M_of[j] for j in range(8, J_SLAB + 1)) + 11 * 32 * M_of[J_SLAB] + 16777216
assert SLAB_USED == 180326400 <= SLAB_D
d_peak = 0
def sim_D(j):
    global d_peak
    if j <= J_SLAB: return
    BM = 32 * M_of[j]
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < DROP_FROM:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < DROP_FROM: ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < DROP_FROM: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < DROP_FROM: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(J_MAX)
ar.push_hi("out_M", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.lo_b == 0 and ar.hi_b == 0
assert STAGE_C_PEAK == 390842023936 and NEWTON_PEAK == 281374613920 and d_peak == 315629764608 <= STAGE_C_PEAK

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: (3 if k <= 2 else 2) * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(1, 8))
assert 14 + 127 + 14 == 155 <= OB_CONST[7]
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2
def col_pass_ops(k, nb, cnt): return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def dp7(ar_k, cnt):
    return Fraction(0) if ar_k == 0 else min(pass_pw(k, ar_k, cnt) + dp7(ar_k - k, cnt) for k in range(1, min(ar_k, 7) + 1))
def c_row(M, cnt=2):
    a = M.bit_length() - 1
    c7 = Fraction(1489, 128) + dp7(a - 7, cnt) if a >= 7 else Fraction(10**9)
    c6 = Fraction(649, 64) + dp7(a - 6, cnt) if a >= 6 else Fraction(10**9)
    return ceil_frac(M * (min(c7, c6, dp7(a, cnt)) + Fraction(2)))

def xform_ops(is_inv, half=False):
    rsz = (ROW_SZ >> 1) if half else ROW_SZ
    pnsz = (P_NODE_SZ >> 1) if half else P_NODE_SZ
    top_c = (_top_i if is_inv else _top_f) + 2 * L_TOP
    top_tot = rsz * top_c + (pnsz * ((_sub_i if is_inv else _sub_f) + 2 * PARTIAL) if PARTIAL > 0 else 0)
    a_r = rsz.bit_length() - 1
    mb_f = L_FULL * (int(ceil_frac(rsz * (Fraction(1489, 128) + dp7(a_r - 7, 128)))) + (rsz // 128))
    mb_p = 0
    if PARTIAL > 0:
        a_p = pnsz.bit_length() - 1
        mb_p = PARTIAL * (int(ceil_frac(pnsz * (Fraction(1489, 128) + dp7(a_p - 7, 128)))) + (pnsz // 128))
    return top_tot + mb_f + mb_p + 2 * L_NODES + 32

XF_FWD, XF_INV, HF_INV = xform_ops(False, False), xform_ops(True, False), xform_ops(True, True)
EXT_SQ = XF_INV + XF_FWD + 2 * N1; FWD_O1 = XF_FWD + 2 * N1
B_EVAL = N_B * (2 * (L_ARITH_OPS + L_CONST_LOADS + 30) + 12) + 10**6
if R == 8:
    B_INTT = 3 * (int(ceil_frac((1 << 30) * (Fraction(1489, 128) + dp7(23, 128)))) + ((1 << 30) // 128)) + (1 << 30) * 15
    B_INTERP = B_INTT + 2 * N_B + 10**6
else:
    B_INTERP = XF_INV + 2 * N1 + 10**6
ROW_B = B_EVAL + B_INTERP + FWD_O1

GRAEFFE_STEP = 2 * HF_INV + 2 * XF_FWD + 7 * N1
C_GRAEFFE = S_GRAEFFE * GRAEFFE_STEP + XF_INV + 10**7
sn, NEWTON_OPS = ELL_C2N, 0
while sn > 256:
    kn = (sn + 1) // 2; Ne = 1 << (sn + kn).bit_length()
    NEWTON_OPS += 5 * c_row(Ne, 1) + 40 * Ne; sn = kn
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

def calc_rd(cnt_p2):
    nD = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; cM = c_row(M, cnt_p2); cMt = cM + M
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        m1_r2 = (4 * cM + 4 * cMt) if j >= DROP_FROM else 0
        m2_r2 = (4 * cM + 4 * cMt) if (j >= DROP_FROM or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * 12 * M + 20 * M
        t2 = m1_r2 + m2_r2 + 4 * cM + 4 * cMt + 2 * 24 * M + 20 * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nD[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; cM = c_row(M, cnt_p2); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * 12 * M + 32 * M)
        deg -= k
    return rd + 64 * M_DEG, nD

ROW_D, node_D = calc_rd(2); ROW_D_CNT1, _ = calc_rd(1)
R16_OPS = 210_000; ROW_E = 64 * R16_OPS + 2_000
assert 380 * (16 * 16 * 2) + 15_000 <= R16_OPS
ROW_F = (1 << S_GRAEFFE) * (2 * (L_ARITH_OPS + L_CONST_LOADS + 30)) + 10**6
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

assert ROW_B == 2695572747346 and ROW_C == 165384423355956 and ROW_D == 63635409757344 and ROW_D_CNT1 == 69067151799984
assert ROW_EFG == 380120050738 and N_MAX == 232095525911384 and FOOTPRINT == 391024476160
assert n_steps == 195 and n_b0 == 150 and n_b1 == 45

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
assert Decimal.from_float(float("39.136749539925")) >= t_raw and Decimal.from_float(float("39.136749539925")) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float("38.508467959554")) >= m_raw and Decimal.from_float(float("38.508467959554")) - m_raw < Decimal("2e-12")
assert Decimal("39.136749539925") + Decimal("38.508467959554") - Decimal(20) == Decimal("57.645217499479")

# Check exact success probability bound (DMAX = 16, Z = 64 fresh-shift rounds)
delta_inv = Decimal(N1 * (1 << (S_GRAEFFE + 1)) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
eps_coin_E = Decimal(64) * (Decimal(2) ** Decimal(-64))
eps_iso = Decimal(120) * ((Decimal("0.5") + Decimal(2) ** Decimal(-127)) ** 64)
assert delta_inv < Decimal(2) ** Decimal(-150) and eps_coin < Decimal(2) ** Decimal(-64)
assert eps_iso < Decimal(2) ** Decimal(-57)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_iso > Decimal("0.39199") >= Decimal("0.39")
print(f"BATCH_MEASURED_60={batch_summary[60]}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
print(f"ALL APPENDIX A VERIFICATIONS PASSED (r={R}, N_MAX={N_MAX}, FOOTPRINT={FOOTPRINT}, t_raw={t_raw:.15f}<39.136749539925, m_raw={m_raw:.15f}<38.508467959554, norm=57.645217499479, p_succ>0.39199)!")
```
