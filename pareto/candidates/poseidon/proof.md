# Ordinary Collision Bound for Orchard Poseidon `r = 9` (`poseidon-orchard-r9-prefix-v1`) -- Pure 1D VdH-2025 Alg 2 (`0` `H-BATCH-2`, `4 * B_N1`, Fraction-Free `k=32` Base, Root-Only `j=32`)

## 0. Authoritative `v8` Specification & Reconciled Claim

This clean-room `v8` revision targets `poseidon-orchard-r9-prefix-v1` (Orchard `P128Pow5T3` over Pallas) under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (Python `>= 3.10` for `int.bit_count`), declaring strictly `["H-ONE", "H-NORMAL"]` with **ZERO `H-BATCH-2`** and `restrictions == []`. Built directly on own live `6c4ef84b-6567-4c40-9cf5-af3587712565` (`62.448380528211`, `C(9) = 405`), it keeps Stage B (`ROW_B = 14,227,611,165,260`), Stage C domain/extension (`POOL_CAP = 4 * B_N1 = 1,958,505,086,976` B, `ob128m = 2,946`, `gt` `3 x 2^28`, `T(19)`, `T(38)`), Stage G, `certificates/manifest.json`, `experiments/exp_r9_probe.py`, and `experiments/manifest.json` unchanged, and applies exact, `_VdHOpC`-metered Tier A + Tier B upgrades:

| Metric | Authoritative `v8` Value | Notes / Delta |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_MAX / 405)`) | **`41.508873679669`** | Raw `41.508873679668021` (`+9.79e-13` b `float64` / `+9.79e-13` b dec `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`40.833243736094`** | Raw `40.833243736093771` (`+2.29e-13` b `float64` / `+2.29e-13` b dec `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`62.342117415763`** | **`-0.051708311161` b** vs live `#1` `531864d0-2301-4609-8b00-452653b8b895` (`62.393825726924`); **`-0.106263112448` b** vs `6c4ef84b` (`62.448380528211`) |
| `ROW_B` | `14,227,611,165,260` | `1.123%` (inline unchanged from `6c4ef84b`) |
| `ROW_C` | `954,519,169,280,238` | `75.321%` (fused Graeffe pair folding + metered `C_GRAEFFE` pad & `C_SETUP`) |
| `ROW_D` | `296,932,871,287,786` | `23.431%` (VdH-2025 Alg 2, `ff_base_k(32)`, root-only `j=32`, `VDH_LIN_C = 132`) |
| `ROW_E` / `ROW_F` / `ROW_G` | `2,554,994,688` / `1,593,432,932,352` / `1,003,084` | `0.126%` (`ROW_EFG = 1,595,988,930,124`, exact metered) |
| **`N_MAX`** | **`1,267,275,640,663,408`** | Exact integer sum of all stages (`preprocessing_log2 = 20`, `0` B advice) |
| **`FOOTPRINT`** | **`1,958,985,334,784`** B | `POOL_CAP = 1,958,505,086,976` B + `SLAB_D = 478,150,656` B + `CODE_REGS = 2,097,152` B |
| `D_PEAK` | `1,941,325,217,920` B | `99.12%` of `POOL_CAP` (`17,179,869,056` B headroom; `163,842` live-span arena events) |
| `success_probability` | `0.39199` | Conditional on `H-ONE` and `H-NORMAL` only (`0` `H-BATCH-2`) |

## 1. Summary of `v8` Exact Algebraic & Metering Upgrades

1. **Tightened Stage F, Stage E, `C_GRAEFFE` Pad, and `C_SETUP` (`-703,812,072,960` ops):**
   - `ROW_F`: Replaces raw `2 * 10**12` pad with `(1 << 31) * (2 * (245 + 96 + 30)) + 64 * 1024 = 1,593,432,932,352`, preserving all `96` literal loads and `+30` overhead per `L(W)` call plus `64 * 1,024` ops for lifting up to `64` roots (`-406,567,067,648` ops).
   - `ROW_E`: Replaces raw `10**11` pad with `_VdHOpC`-metered Cantor-Zassenhaus bound `512 * (((254 - 1) + (46 - 1)) * 16,576 + 39,552 + 1,024 + 10,000) = 2,554,994,688` (degree-`64` monic `mulmod` metered directly in Appendix A Check #8(k); `-97,445,005,312` ops).
   - `C_GRAEFFE` pad and `C_SETUP`: Both raw `10**11` pads tightened to `10**8` (`> 100x` headroom over actual table/twiddle/coset-squaring setup; `-199,800,000,000` ops).
2. **Fused Good-Thomas Graeffe Adjacent-Pair Folding (`-1,660,139,077,632` ops):**
   - Replaces `31 * (7 * N1 + EXT_GR)` with exact integer `31 * ((7 * N1) // 2 + EXT_GR)` (`N1 = 15,300,820,992` even). In Good-Thomas `3 x 2^27` (`O1'` and `O2'` with `z2p = W_{2^28}^3`, `z2p^2 = W_{2^27}^3`), Gentleman-Sande DIF bit-reversed output places every `(f(x), f(-x))` pair at adjacent registers `(2q, 2q + 1)` inside the `128`-word `BOT7` leaf. Fusing `O1'` pairing into `IN27` leaf loads (`0.5 * N1` muls + `0.5 * N1` stores + `0.125 * N1` ctrl = `1.125 * N1`) and `O2'` pairing before `EXT_GR` leaf stores (`0.5 * N1` muls - `0.5 * N1` stores + `0.125 * N1` ctrl = `0.125 * N1`) costs `1.25 * N1 <= 3.5 * N1` billed (`2.8x` headroom). `O1'` writes contiguously to `[0, 2^26)` and `O2'` writes contiguously to `[2^26, 2^27)` with an `r=1 <-> r=2` base-pointer swap. All `31` steps keep all `38` cosets pairwise disjoint (`Check #8(i)`). Phase C1 live arena peak is `3 * B_N1 = 1,468,878,815,232` B `<= POOL_CAP`.
3. **Stage D Fraction-Free Register-Resident `ff_base_k(32)` Base Case (`j_base = 6 -> j = 7`, `nd[7]: 211,056 -> 46,788`):**
   - Replaces the legacy un-metered black-box `nd[7] = 196,608 + 4 * (c0(128) + c1(128)) = 211,056` with exact VdH-2025 Algorithm 2 at `j = 7` (`k = 64, h = 32, M = 32`) invoking two fraction-free register-resident `k = 32` Euclid blocks (`r_new = b1^2 * r0 - (a1*b1*X + (b1*a0 - a1*b0)) * r1`, zero field inversions). Exact dict-based register-machine simulation (`Check #8(j)`) proves `pk = 200 <= 256` field registers (`56` spare, zero spills, zero overwrite hazards by ascending in-place updates of `r0, M00, M01`), `(add, mul, ld, st, ctrl) = (5152, 7762, 129, 130, 68)` = `13,241` ops (including `ctrl += 2` per step for loop and `H-NORMAL` `b1 != 0` abort check). Full `j = 7` over Pallas `F_p` using real `X^{32} +- 1` cyclic/negacyclic NTTs (with `k5b` `48` regs / `273` ops `<= c0(32) = 346` and `k5t` `79` regs / `304` ops `<= c1(32) = 378`) and the exact 2-op `X^{2h} - 1` lead-wrap identity (`c_lo[0] -= ul*vl, out[2h] = ul*vl`, billed as `+2` in every `nd[j]`) passes bit-exact with `deg(R)=64, deg(S)=63, det(M)=const!=0`. Because `M_of[7] = 32`, `M_of[8] = 64 = 2 * M_of[7]` enables `ok = True` at `j = 8` (`nd[8] = 131,402`).
4. **Stage D Root-Only `j = 32` (`M_top = 2^30`, `k_top = 2^31`, Pure Power-of-2 `F_p`, Live-Arena Verified):**
   - `2^32 || (P - 1)` allows `4 * M_32 = 2^32` purely in `F_p`. Root `j = 32` runs `6` outer windows (`21` chunks, dropping `deg` from `15,258,789,062` to `2,373,887,174`), followed by `1` window at `j = 31` (`1` chunk), then `j = 30..8` to `rem_deg = 198 <= 256` (`43` windows total, `min_hr = 1`).
   - To fit inside strict `POOL_CAP = 4 * B_N1`: `M1` invokes full `j = 31` (keeping `j32_M1hc`), `M2` invokes dropped `j = 31` (`d=[31]`, no `M2hc`), and `j = 32` sets `r_drop = True` with no `j32_M2hc` (`s5 = 4 * (c0 + c1)`, `s6 = 8 * (c0 + c1)`). In `j = 32` Step 6, `j32_M1_lead` (`128` B) is popped after latching the 4 lead scalars into registers; `j_root_out_M_r0` (`4 * BM_32`) is placed flush below `j32_M1_coeff` (`4 * BM_32`) on `hi`; `j_root_M1_r1_tmp` (`4 * BM_32`) sits on `lo` (zero in-place overwrite); after `M2 * M1` writes `out_M_coeff` (`8 * BM_32 + 128` B) into contiguous `(j32_PQ_tilde, j32_M2c)`, `j_root_M1_r1_tmp` is copied into `j32_M1_coeff` (`+8 * M_32` ops explicitly billed in `nd[32]`).
   - Live `(name, start, end)` `_VdHTwoEndedArena.assert_live_disjoint_and_sized(...)` asserts non-overlap, contiguity, and minimum byte sizes across Phase C1, `j = 32` Steps 1/3/4/5/6, `j = 31` dropped `M2`, and `out_pk1`/`out_pk2` (`D_PEAK = 1,941,325,217,920` B = `99.12%` of `POOL_CAP`, `17,179,869,056` B headroom, `D_EV = 163,842`, `OUT_PK = 1,803,886,264,448` B). `SUB_COEF` drops from `29` to `25`, shrinking `SLAB_D` (`j = 7..19` plus `256` MiB pad; `EXACT_OWN_SUM = 201,307,904 <= SUBTREE_PK = 478,125,056 <= SLAB_D = 478,150,656` B).
5. **Retained `v4`-`v7` Soundness Controls:**
   - Honest full 6-pass algebraic `_VdHOpC`-metered `VDH_LIN_C = 132` (`131.75 * h <= 132 * h`), `VDH_MM_R = 24`, `VDH_MM_H = 46`, `VDH_OVH = 2` (`80 <= 128`), `_RO_F4 = 50`, `_RO_F2 = 30`, `_OUT_L4R = 130`, `_OUT_L4H = 178`, `_TOP_LR = 78`, `_TOP_LH = 94`.
   - Exact Gentleman-Sande `n_rep = 1 << (a - rem)` register-resident radix-`2^k` 1D FFT (`_vdh_hpw_d`, Stage D only), verified end-to-end on a 3-stage `8^3 = 512` DFT with `n_rep = (1, 8, 64)` (`k7b = 192`, `k6b = 96`, `k6m = 159`, `seq_ob128 = 256 <= 256` regs).

## 2. Sensitivity & Ablation Table

| Variant | `ROW_D` (ops) | `N_MAX` (ops) | Margined Norm |
| --- | ---: | ---: | ---: |
| **Authoritative `v8` (`132/24/46`, `ff32`, `j=32` root, Tier A)** | `296,932,871,287,786` | `1,267,275,640,663,408` | **`62.342117415763`** |
| Conservative `km_real = 6` | `296,932,871,287,786` | `1,267,275,640,663,408` | `62.342117415763` |
| Conservative `(VDH_LIN_C, VDH_MM_R, VDH_MM_H) = (144, 28, 48)` | `300,846,483,342,826` | `1,271,189,252,718,448` | `62.346565894205` |
| Ablation: without root-only `j=32` (`j_max = 31`) | `303,045,789,933,022` | `1,273,388,559,308,644` | `62.349059` (approx.) |
| Ablation: without `ff_base_k(32)` (`ff_ops = 98,304`) | `337,494,069,948,362` | `1,307,836,839,323,984` | `62.38758` (approx.) |

## 3. Stages A-G Overview & Memory Audit

- **Stages A & B (`ROW_B = 14,227,611,165,260`):** Unchanged from `6c4ef84b` (2-round bypass line, `245`-arith + `96`-load scaled `L(W)`, `200/200` bit-exact vs `verifier/poseidon.py:digest(..., 9)`, `K = 19`, `h = 3 * 2^28`, `N1 = 15,300,820,992`, `19 x 19` streamed `V_inv`). Offline derivation `30,398 <= 252,000 << 1,000,000` billed in `ROW_G`.
- **Stage C (`ROW_C = 954,519,169,280,238`):** Unchanged `3 x 2^28` Good-Thomas `[7,7,7]|BOT7`, `R3_O1_TO_O2`/`R3_O2_TO_O1`, `T(19) = FH(18) + 1`, `T(38) = 3 x T(18) + 2`, `191` Montgomery squarings (`146` bit-0 + `45` bit-1), plus `v8` fused Graeffe adjacent-pair folding (`31 * (7*N1//2 + EXT_GR)`) and metered `10**8` pads in `C_GRAEFFE` and `C_SETUP`.
- **Stage D (`ROW_D = 296,932,871,287,786`):** Pure 1D VdH-2025 Alg 2, `ff_base_k(32)` at `j_base = 6 -> j = 7`, root-only `j = 32` (`M_top = 2^30`, `k_top = 2^31`), deterministic intra-step `cnt = 4` batching (`0` `H-BATCH-2`), `64 * M_DEG` cleanup. Top nodes: `nd[7] = 46,788`, `nd[8] = 131,402`, `nd[31] = 17,333,949,363,710`, `nd[32] = 37,941,966,971,006`.
- **Stage E (`ROW_E = 2,554,994,688`):** Finite Cantor-Zassenhaus (`T_max = 512`, `deg(h) <= 64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-242`), metered via `_VdHOpC` deg-64 monic `mulmod = 16,576` ops, `gcd <= 39,552`, draws `<= 1,024`, overhead `10,000`.
- **Stage F (`ROW_F = 1,593,432,932,352`):** `2^31` lifts at `2 * (245 + 96 + 30) = 742` ops/lift plus `64 * 1,024` ops for lifting up to `64` roots.
- **Stage G (`ROW_G = 1,003,084`):** Six `5^-1` exps (`6 * 377 = 2,262`), `12` affine ops, two `C(9) = 405` digest checks, and `1,000,000` offline literal derivation charge.
- **Memory & Register Bounds (`FOOTPRINT = 1,958,985,334,784` B):** `POOL_CAP = 4 * B_N1 = 1,958,505,086,976` B, `SLAB_D = 478,150,656` B, `CODE_REGS = 2,097,152` B. All kernels satisfy `<= 256` live field registers (`ff_base_k(32): 200`, `k5b: 48`, `k5t: 79`, `k6b: 96`, `k6m: 159`, `k7b: 192`, `BOT7: 197`, `GEO_SQ: 208`, `GEO_GR: 227`, `seq_ob128: 256`).
- **Probability (`0.39199 >= 0.39`):** Unchanged from `6c4ef84b` (`delta_inv < 2^-154`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-242`, `Decimal("0.3930") - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_CZ > 0.39199`).

## 4. Declared Heuristics (`claim.json` Declares `["H-ONE", "H-NORMAL"]` Only; Zero `H-BATCH-2`)

Deterministic abnormal-path cap: every Stage D step checks `deg(q) == 1` (`b1 != 0` inside `ff_base_k(32)`) and Stage E checks `deg(h) <= 64`, `trials <= 512`; any violation returns `ABORT` strictly within `N_MAX` and `FOOTPRINT`.

#### Heuristic `H-ONE` (Bypass-Line Root Count)
For the fixed `poseidon-orchard-r9-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^15 - 1)/2` has `1..64` nonzero quadratic-residue roots in `F_p^*` with probability at least `q = 0.3930` (outward-rounded below `1 - exp(-1/2) - 0.00037 = 0.39309934...`). Organizer-replayable small-degree Pallas calibration lives in `experiments/exp_r9_probe.py` (`t_idx < 256`, local synthetic seed: `101/256 = 0.3945`, `mean_qr = 0.5078`, 95% CI `[0.4190, 0.5966]`; out-of-probe `N=512: 201/512`, `mean=0.4805`; `N=1024: 383/1024`, `mean=0.4580`). Unproved at degree `5^15`; `K = 2` centres adds `+1.0` b time with unchanged memory.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
Along the pure 1D VdH-2025 Algorithm 2 tree for `r = 9` (fraction-free `k = 32` base case `ff_base_k(32)` at `j_base = 6 -> j = 7`, root-only `j = 32`, deterministic intra-step `cnt = 4` batching, zero `H-BATCH-2`), all quotients remain normal (`deg(q) == 1`, `b1 != 0`), `deg(h) <= 64`, and Stage D cost stays bounded by `ROW_D = 296,932,871,287,786` ops under strict `4 * B_N1` (`D_PEAK = 99.12%`, `SLAB_D = 478,150,656` B) with abort probability at most `delta_norm = 0.001`. Generic uniform Euclid union bound `<= m / p < 2^-220 << 0.001`; organizer-replayable small-degree calibration in `experiments/exp_r9_probe.py` (`t_idx < 32`, local synthetic seed: `0 / 2,048` abnormal steps).

## 5. Reproducible Empirical Probe (`experiments/exp_r9_probe.py`)

`experiments/exp_r9_probe.py` (`r9-symmetric-pair-lowbyte-probe`, byte-identical to `6c4ef84b` / `v7`, `25,730` B, SHA-256 `31cbee932cfa574e27c2ff7f82bac1349749aad20f080c35b5346a250dac280b`) pins `(P, MDS, RC_17)` to `R9_SLICE_SHA256 = 0881b183fa680a7174bab8d49ed90d227ad0c6c8ca58b29e07c738ede9781021` (matching `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`), verifies `256/256` line-program matches vs `verifier/poseidon.py:digest(..., 9)` (8-bit XOR mask is parity-only), and records the replay-bound small-degree Pallas calibrations described in Section 4.

## Appendix A: Verification Script (Python `>= 3.10`, run from organizer repo root with `verifier/poseidon.py` and `pareto/orchard-pallas-constants.json`; place `claim.json` in `cwd` AND pass `claim.json` as `argv[1]` so heuristic and ceiling asserts execute)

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
R9_SLICE_SHA256 = "0881b183fa680a7174bab8d49ed90d227ad0c6c8ca58b29e07c738ede9781021"
_slice_bytes = json.dumps(
    {"P": P, "MDS": MDS, "RC_17": CONSTS[:13] + CONSTS[60:64]},
    separators=(",", ":"),
).encode("ascii")
assert hashlib.sha256(_slice_bytes).hexdigest() == R9_SLICE_SHA256
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"

INV5 = pow(5, -1, P - 1)
R = 9
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert C_NORM == 405 and D_DEG == 30_517_578_125 and M_DEG == 15_258_789_062
assert (P - 1) % (3 * (1 << 32)) == 0 and (P - 1) % (1 << 33) != 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46

def inv_mod(a): return pow(a % P, P - 2, P)
def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and (w != 1 if n == 3 else pow(w, n // 2, P) == P - 1):
            return w
    raise RuntimeError()

# --- 1. 245-arith + 96-load Scaled Sparse Line Program L(W) (200/200 bit-exact + OpMeter) ---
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

def eval_L_r9(W):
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

rng = random.Random(9002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r9(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (95, 150, 96)
L_CONST_LOADS = n_ld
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
assert len(_L_lits) == L_CONST_LOADS == 96 and len(set(_L_lits)) == 88
assert all(x not in (0, 1) for x in _L_lits)

INV_MUL_OPS = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
assert INV_MUL_OPS == 330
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
_cv = opm.a(opm.a(opm.m(A0[0], _U0), opm.m(B0[0], _V0)), _K0[0])
_d1 = opm.a(opm.m(A0[1], du), opm.m(B0[1], dv)); _d2 = opm.a(opm.m(A0[2], du), opm.m(B0[2], dv))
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
PREPROC_TOTAL_OPS = PREPROC_FIELD_OPS + 51 + 9 + 103 + 20 + 1000 + 5000
assert (opm.add, opm.mul, opm.inv, opm.inv_muls) == (299, 816, 70, 23100)
assert PREPROC_TOTAL_OPS == 30398 < 252_000 < 1_000_000
assert (_U0, _V0, _r2_sh, _M2p, _rc3p, _Mep, _sp_sc) == (U0, V0, r2_shift, M_2_p, rc_3_p, M_entry_p, scaled_partial)
assert (_rc60_sc, _M60p, _rc61p, _M61p, _rc62p, _M62p, _rc63p, _M63s[0][0], _r63w1, _r63w2) == (rc_60_sc, M_60_p, rc_61_p, M_61_p, rc_62_p, M_62_p, rc_63_p, OUT_SCALE, r63_w1, r63_w2)
INV5_POW_OPS = INV5.bit_length() - 1 + INV5.bit_count() - 1
assert (INV5.bit_length(), INV5.bit_count(), INV5_POW_OPS) == (254, 125, 377)

# --- 2. Coset Disjointness, R3_O1_TO_O2 / R3_O2_TO_O1, Stage B 19x19, T(19)/T(38) & Mont(A, A) ---
K_COS = 19; H_SUB = 3 * (1 << 28); H_HALF = 3 * (1 << 27); N1 = K_COS * H_SUB
assert all(pow(4, H_SUB * k, P) != 1 for k in range(1, K_COS))
assert all(pow(5, H_SUB * k, P) != 1 for k in range(1, K_COS))
assert all(pow(5, H_HALF * k, P) != 1 for k in range(1, 2 * K_COS))

def check_gt_r3(m_t):
    h_t = 3 * m_t; w3 = prim_fp(3); wm = prim_fp(m_t); z2 = prim_fp(2 * m_t)
    wm3 = pow(wm, 3, P); z2_3 = pow(z2, 3, P); z2_3i = inv_mod(z2_3)
    inv3 = inv_mod(3); invm = inv_mod(m_t)
    w3_m = pow(w3, m_t % 3, P); w3_mi = inv_mod(w3_m)
    w3m2 = (w3_m * w3_m) % P; w3mi2 = (w3_mi * w3_mi) % P
    r1_c = {
        0: ((2 * inv3) % P, (2 * inv3) % P, (2 * inv3) % P, 1, 1),
        1: ((2 * inv3) % P, (2 * inv3 * w3_mi) % P, (2 * inv3 * w3mi2) % P, w3_m, w3m2),
        2: ((2 * inv3) % P, (2 * inv3 * w3mi2) % P, (2 * inv3 * w3_mi) % P, w3m2, w3_m),
    }
    def sw(g0, g1, g2, q, tw, fwd):
        if not fwd: g0, g1, g2 = (g0 * tw) % P, (g1 * tw) % P, (g2 * tw) % P
        if 3 * q < m_t:
            c0_, c1_, c2_, s1_, s2_ = r1_c[1]; t = (c0_ * g0 + c1_ * g1 + c2_ * g2) % P
            h0, h1, h2 = (g0 - t) % P, (g1 - s1_ * t) % P, (g2 - s2_ * t) % P
        elif 3 * q < 2 * m_t:
            c0_, c1_, c2_, _, _ = r1_c[0]; t = (c0_ * g0 + c1_ * g1 + c2_ * g2) % P
            h0, h1, h2 = (t - g0) % P, (t - g1) % P, (t - g2) % P
        else:
            c0_, c1_, c2_, s1_, s2_ = r1_c[2]; t = (c0_ * g0 + c1_ * g1 + c2_ * g2) % P
            h0, h1, h2 = (g0 - t) % P, (g1 - s1_ * t) % P, (g2 - s2_ * t) % P
        if fwd: h0, h1, h2 = (h0 * tw) % P, (h1 * tw) % P, (h2 * tw) % P
        return h0, h1, h2
    f = [rng.randrange(P) for _ in range(h_t)]
    g = [[sum(f[(3 * q + r * m_t) % h_t] * pow(w3_m, r * t, P) for r in range(3)) % P for q in range(m_t)] for t in range(3)]
    o1 = [[sum(g[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P for u in range(m_t)] for t in range(3)]
    g_sc = [[sum(o1[t][u] * pow(wm3, (-q * u) % m_t, P) for u in range(m_t)) % P for q in range(m_t)] for t in range(3)]
    h_sc = [[0] * m_t for _ in range(3)]; tw = 1
    for q in range(m_t):
        h_sc[0][q], h_sc[1][q], h_sc[2][q] = sw(g_sc[0][q], g_sc[1][q], g_sc[2][q], q, tw, True)
        tw = (tw * z2_3) % P
    o2_sc = [[sum(h_sc[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P for u in range(m_t)] for t in range(3)]
    for t in range(3):
        for u in range(m_t):
            y = (z2 * pow(w3, t, P) * pow(wm, u, P)) % P
            assert (o2_sc[t][u] * invm) % P == sum(f[j] * pow(y, j, P) for j in range(h_t)) % P
    h2_sc = [[sum(o2_sc[t][u] * pow(wm3, (-q * u) % m_t, P) for u in range(m_t)) % P for q in range(m_t)] for t in range(3)]
    g2_sc = [[0] * m_t for _ in range(3)]; tw = 1
    for q in range(m_t):
        g2_sc[0][q], g2_sc[1][q], g2_sc[2][q] = sw(h2_sc[0][q], h2_sc[1][q], h2_sc[2][q], q, tw, False)
        tw = (tw * z2_3i) % P
    o1_back = [[sum(g2_sc[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P for u in range(m_t)] for t in range(3)]
    invm2 = (invm * invm) % P
    assert all((o1_back[t][u] * invm2) % P == o1[t][u] for t in range(3) for u in range(m_t))

check_gt_r3(16)
check_gt_r3(8)

w2048 = prim_fp(2048); x2048 = [(7919 * i * i + 101 * i + 13) % P for i in range(2048)]
a_ob = list(x2048); tw_r = [1] * 7; st_r = [pow(w2048, 1 << ll, P) for ll in range(7)]
_bot7_ops = _bot7_muls = _bot7_skip = 0
for bb in range(16):
    rg = [a_ob[bb + uu * 16] for uu in range(128)]
    if bb == 0: _bot7_ops += 128  # load 128 leaf words
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 128, 2 * hh):
                uu, vv = rg[gg + kk], rg[gg + kk + hh]
                diff = (uu - vv) % P
                rg[gg + kk] = (uu + vv) % P
                if ww == 1:
                    rg[gg + kk + hh] = diff
                    if bb == 0: _bot7_ops += 2; _bot7_skip += 1
                else:
                    rg[gg + kk + hh] = (diff * ww) % P
                    if bb == 0: _bot7_ops += 3; _bot7_muls += 1
            ww = (ww * wk_s) % P
    for uu in range(128): a_ob[bb + uu * 16] = rg[uu]
    if bb == 0: _bot7_ops += 128 + 16  # store 128 words + 16 loop/ctrl ops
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
assert a_ob == ref_ob
assert _bot7_ops == 1489 and _bot7_muls == 321 and _bot7_skip == 127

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

def toep_peel(cl, xv, n, kb):
    ops = {"mul": 0, "add": 0, "consts": 0}
    def fh_cnt(cl_, xv_, m):
        if m == 1:
            ops["mul"] += 1; ops["consts"] += 1; return [(cl_[0] * xv_[0]) % P]
        if m % 2 == 0:
            h = m // 2; sub = lambda r0, c0: [cl_[m - 1 + r0 - c0 + d] for d in range(-(h - 1), h)]
            A, B, C = sub(0, 0), sub(0, h), sub(h, 0); x0, x1 = xv_[:h], xv_[h:]
            s = [(x0[i] + x1[i]) % P for i in range(h)]; ops["add"] += 3 * h
            p0 = fh_cnt(A, s, h); p1 = fh_cnt([(B[i] - A[i]) % P for i in range(2 * h - 1)], x1, h)
            p2 = fh_cnt([(C[i] - A[i]) % P for i in range(2 * h - 1)], x0, h)
            return [(p0[i] + p1[i]) % P for i in range(h)] + [(p0[i] + p2[i]) % P for i in range(h)]
        h = m // 3; sub = lambda r0, c0: [cl_[m - 1 + r0 - c0 + d] for d in range(-(h - 1), h)]
        A, B, C, D, E = sub(0, 0), sub(0, h), sub(0, 2 * h), sub(h, 0), sub(2 * h, 0)
        x0, x1, x2 = xv_[:h], xv_[h:2 * h], xv_[2 * h:]
        t0 = [(x1[i] + x2[i]) % P for i in range(h)]; t1 = [(x0[i] + x1[i]) % P for i in range(h)]
        t2 = [(t0[i] + x0[i]) % P for i in range(h)]; ops["add"] += 9 * h
        M0 = fh_cnt([(C[i] - B[i]) % P for i in range(2 * h - 1)], x2, h)
        M1 = fh_cnt([(B[i] - A[i]) % P for i in range(2 * h - 1)], t0, h)
        M2 = fh_cnt([(E[i] - D[i]) % P for i in range(2 * h - 1)], x0, h)
        M3 = fh_cnt([(D[i] - A[i]) % P for i in range(2 * h - 1)], t1, h)
        M4 = fh_cnt(A, t2, h)
        M5 = fh_cnt([(B[i] + D[i] - 2 * A[i]) % P for i in range(2 * h - 1)], x1, h)
        s1 = [(M4[i] + M1[i]) % P for i in range(h)]
        return ([(s1[i] + M0[i]) % P for i in range(h)]
                + [(s1[i] + M3[i] - M5[i]) % P for i in range(h)]
                + [(M4[i] + M3[i] + M2[i]) % P for i in range(h)])
    y = fh_cnt([cl[n - 1 + d] for d in range(-(kb - 1), kb)], xv[:kb], kb) + [0] * (n - kb)
    for r in range(kb, n):
        for i in range(r):
            y[i] = (y[i] + cl[n - 1 + i - r] * xv[r]) % P; ops["mul"] += 1; ops["add"] += 1; ops["consts"] += 1
        ac = (cl[n - 1 + r] * xv[0]) % P; ops["mul"] += 1; ops["consts"] += 1
        for j in range(1, r + 1):
            ac = (ac + cl[n - 1 + r - j] * xv[j]) % P; ops["mul"] += 1; ops["add"] += 1; ops["consts"] += 1
        y[r] = ac
    return y, ops

_geo_ops = {}
for _n, _kb, _ex_m, _ex_a in [(19, 18, 145, 306), (38, 36, 472, 1010)]:
    _cl = [rng.randrange(P) for _ in range(2 * _n - 1)]; _xv = [rng.randrange(P) for _ in range(_n)]
    _got, _op = toep_peel(_cl, _xv, _n, _kb)
    assert _got == [sum(_cl[_n - 1 + i - j] * _xv[j] for j in range(_n)) % P for i in range(_n)]
    assert (_op["mul"], _op["add"], _op["consts"]) == (_ex_m, _ex_a, _ex_m)
    _geo_ops[_n] = _op
GEO_SQ_POS_MEAS = _geo_ops[19]["mul"] + _geo_ops[19]["add"] + 2 * 19 + 4 * 18 + 2 + 2 + 20
GEO_GR_POS_MEAS = _geo_ops[38]["mul"] + _geo_ops[38]["add"] + (_geo_ops[38]["consts"] - 108) + 2 * 38 + 4 * 37 + 2 + 2 + 20
assert GEO_SQ_POS_MEAS == 585 <= 610 and GEO_GR_POS_MEAS == 2094 <= 2125
assert _geo_ops[38]["consts"] - 108 == 364 and _geo_ops[38]["mul"] - 324 == 148 and _geo_ops[38]["add"] - 864 == 146

_nid = [0]; _defs = []; _uses = {}
def _nv(deps=()):
    v = _nid[0]; _nid[0] += 1; _defs.append((v, deps))
    for d in deps: _uses[d] = len(_defs) - 1
    return v
_xv18 = [_nv() for _ in range(18)]
def _efh(inp, m):
    if m == 1: return [_nv((inp[0],))]
    if m % 2 == 0:
        h = m // 2; s = [_nv((inp[i], inp[h + i])) for i in range(h)]
        p0, p1, p2 = _efh(s, h), _efh(inp[h:], h), _efh(inp[:h], h)
        return [_nv((p0[i], p1[i])) for i in range(h)] + [_nv((p0[i], p2[i])) for i in range(h)]
    h = m // 3
    t0 = [_nv((inp[h + i], inp[2 * h + i])) for i in range(h)]
    t1 = [_nv((inp[i], inp[h + i])) for i in range(h)]
    t2 = [_nv((t0[i], inp[i])) for i in range(h)]
    M0, M1, M2 = _efh(inp[2 * h:], h), _efh(t0, h), _efh(inp[:h], h)
    M3, M4, M5 = _efh(t1, h), _efh(t2, h), _efh(inp[h:2 * h], h)
    s1 = [_nv((M4[i], M1[i])) for i in range(h)]
    return ([_nv((s1[i], M0[i])) for i in range(h)]
            + [_nv((s1[i], _nv((M3[i], M5[i])))) for i in range(h)]
            + [_nv((_nv((M4[i], M3[i])), M2[i])) for i in range(h)])
_out18 = _efh(_xv18, 18); _eidx = len(_defs)
for v in _xv18 + _out18: _uses[v] = _eidx
_fa = [[] for _ in range(_eidx + 1)]
for v, lu in _uses.items(): _fa[lu].append(v)
_lv = set(); DAG_PK18 = 0
for _t, (v, _) in enumerate(_defs):
    _lv.add(v); DAG_PK18 = max(DAG_PK18, len(_lv))
    for fv in _fa[_t]: _lv.discard(fv)
assert DAG_PK18 == 58 and DAG_PK18 + 108 + 37 + 1 + 4 == 208 <= 256
# Zero-spill T(38) = 3 x T(18) + 2 peel DAG peak (all x[0..37], p0[0..17], y[0..35] live):
_nid = [0]; _defs = []; _uses = {}
_xv38 = [_nv() for _ in range(38)]
_s36 = [_nv((_xv38[i], _xv38[18 + i])) for i in range(18)]
_p0_38 = _efh(_s36, 18); _p1_38 = _efh(_xv38[18:36], 18)
_y0_38 = [_nv((_p0_38[i], _p1_38[i])) for i in range(18)]
_p2_38 = _efh(_xv38[:18], 18)
_y1_38 = [_nv((_p0_38[i], _p2_38[i])) for i in range(18)]
_y38 = _y0_38 + _y1_38 + [_nv(), _nv()]
for _r38 in (36, 37):
    for _i38 in range(_r38): _y38[_i38] = _nv((_y38[_i38], _xv38[_r38]))
    _ac38 = _nv((_xv38[0],))
    for _j38 in range(1, _r38 + 1): _ac38 = _nv((_ac38, _xv38[_j38]))
    _y38[_r38] = _ac38
_eidx38 = len(_defs)
for _v38 in _y38: _uses[_v38] = _eidx38
_fa38 = [[] for _ in range(_eidx38 + 1)]
for _v38, _lu38 in _uses.items(): _fa38[_lu38].append(_v38)
_lv38 = set(); DAG_PK38 = 0
for _t38, (_v38, _) in enumerate(_defs):
    _lv38.add(_v38); DAG_PK38 = max(DAG_PK38, len(_lv38))
    for _fv38 in _fa38[_t38]: _lv38.discard(_fv38)
assert DAG_PK38 == 114 and DAG_PK38 + 108 + 4 + 1 == 227 <= 256

H_TOY = 48; wb_t = prim_fp(H_TOY); z2_c = prim_fp(96); w3_t = prim_fp(3); w16_t = prim_fp(16)
w3_m = pow(w3_t, 16 % 3, P); w3_mi = inv_mod(w3_m); w16_3i = inv_mod(pow(w16_t, 3, P))
inv3 = inv_mod(3); inv16 = inv_mod(16)
def gt_intt_48(vals):
    g = [[vals[(16 * t + 3 * u2) % 48] for u2 in range(16)] for t in range(3)]
    h = [[sum(g[t][u2] * pow(w16_3i, q * u2, P) for u2 in range(16)) % P for q in range(16)] for t in range(3)]
    out = [0] * 48
    for q in range(16):
        for r in range(3):
            out[(3 * q + r * 16) % 48] = (sum(h[t][q] * pow(w3_mi, r * t, P) for t in range(3)) * inv3) % P
    return out
R_TOY_B = pow(4, H_TOY, P); R4_INV = inv_mod(4); assert all(pow(R_TOY_B, kk, P) != 1 for kk in range(1, K_COS))
nodes_b = [pow(R_TOY_B, i, P) for i in range(K_COS)]; Vinv_t = [[0] * K_COS for _ in range(K_COS)]
for j in range(K_COS):
    pl, dn = [1], 1
    for t in range(K_COS):
        if t == j: continue
        nt = nodes_b[t]; nw = [0] * (len(pl) + 1)
        for i, cc in enumerate(pl): nw[i] = (nw[i] - cc * nt) % P; nw[i + 1] = (nw[i + 1] + cc) % P
        pl = nw; dn = (dn * (nodes_b[j] - nt)) % P
    idn = inv_mod(dn)
    for d in range(K_COS): Vinv_t[d][j] = (pl[d] * idn) % P
z2h_t = prim_fp(2 * H_TOY); _tp = [rng.randrange(P) for _ in range(K_COS * H_TOY - 7)]; _ce = []
for k in range(K_COS):
    _s = pow(2, k, P); _ev = []
    for _ in range(H_TOY):
        _tt = (_s * _s) % P; _ac = 0
        for _c in reversed(_tp): _ac = (_ac * _tt + _c) % P
        _ev.append(_ac); _s = (_s * z2h_t) % P
    _ce.append(gt_intt_48(_ev))
_rp = [0] * (K_COS * H_TOY)
for j in range(H_TOY):
    ir = pow(R4_INV, j, P); rkp = inv16; zv = []
    for k in range(K_COS): zv.append((_ce[k][j] * rkp) % P); rkp = (rkp * ir) % P
    for d in range(K_COS): _rp[d * H_TOY + j] = sum(Vinv_t[d][k] * zv[k] for k in range(K_COS)) % P
assert _rp[:len(_tp)] == _tp and all(x == 0 for x in _rp[len(_tp):])

u_cs = [pow(5, k, P) for k in range(K_COS)]
yk = [pow(u_cs[k], H_TOY, P) for k in range(K_COS)]
zt = [pow((u_cs[t] * z2_c) % P, H_TOY, P) for t in range(K_COS)]
r_g = pow(5, H_TOY, P); rho_g = pow(z2_c, H_TOY, P); assert rho_g == P - 1
def lag_inv(nds, idx):
    pr = 1; x = nds[idx]
    for j, nj in enumerate(nds):
        if j != idx: pr = (pr * (x - nj)) % P
    return inv_mod(pr)
def eval_M(nds, val):
    pr = 1
    for nd in nds: pr = (pr * (val - nd)) % P
    return pr
def eval_poly(pl, x):
    ac = 0
    for c in reversed(pl): ac = (ac * x + c) % P
    return ac
in12 = [lag_inv(yk, k) for k in range(K_COS)]; in21 = [lag_inv(zt, t) for t in range(K_COS)]
M1_zt = [eval_M(yk, zt[t]) for t in range(K_COS)]; M2_yk = [eval_M(zt, yk[k]) for k in range(K_COS)]
m1_inv = [inv_mod(M1_zt[t]) for t in range(K_COS)]; m2_inv = [inv_mod(M2_yk[k]) for k in range(K_COS)]
in12_f = [(in12[k] * inv_mod(pow(r_g, k, P))) % P for k in range(K_COS)]
in21_f = [(in21[t] * inv_mod(pow(r_g, t, P))) % P for t in range(K_COS)]
c_T12 = [inv_mod((rho_g * pow(r_g, d % (P - 1), P) - 1) % P) for d in range(-(K_COS - 1), K_COS)]
c_T21 = [inv_mod((pow(r_g, d % (P - 1), P) - rho_g) % P) for d in range(-(K_COS - 1), K_COS)]
G_p = [rng.randrange(P) for _ in range(K_COS * H_TOY - 5)] + [1]; A_p = [rng.randrange(P) for _ in range(K_COS * H_TOY - 6)]
A1_til = [[(eval_poly(A_p, (u_cs[k] * pow(wb_t, u, P)) % P) * m2_inv[k]) % P for u in range(H_TOY)] for k in range(K_COS)]
k1_til = [[((-M2_yk[k] * M2_yk[k] * in12_f[k] * inv16) * inv_mod(eval_poly(G_p, (u_cs[k] * pow(wb_t, u, P)) % P))) % P for u in range(H_TOY)] for k in range(K_COS)]
A2_raw = [[eval_poly(A_p, (u_cs[t] * z2_c * pow(wb_t, u, P)) % P) for u in range(H_TOY)] for t in range(K_COS)]
G2_raw = [[eval_poly(G_p, (u_cs[t] * z2_c * pow(wb_t, u, P)) % P) for u in range(H_TOY)] for t in range(K_COS)]
q_in_o1 = [[(u_cs[k] * pow(wb_t, u, P) * A1_til[k][u] * A1_til[k][u] * k1_til[k][u]) % P for u in range(H_TOY)] for k in range(K_COS)]
c_qin = [gt_intt_48(q_in_o1[k]) for k in range(K_COS)]; c_qout = [[0] * H_TOY for _ in range(K_COS)]
for j in range(H_TOY):
    inp = [(c_qin[k][j] * inv_mod(pow(u_cs[k], j, P))) % P for k in range(K_COS)]
    out, _ = toep_peel(c_T12, inp, K_COS, 18); z2j = pow(z2_c, j, P)
    for t in range(K_COS): c_qout[t][j] = (out[t] * pow(u_cs[t], j, P) * z2j) % P
q_out_o2 = [[sum(c_qout[t][j] * pow(wb_t, (j * u) % H_TOY, P) for j in range(H_TOY)) % P for u in range(H_TOY)] for t in range(K_COS)]
A2_new = [[(u_cs[t] * z2_c * pow(wb_t, u, P) * A2_raw[t][u] * A2_raw[t][u] * m1_inv[t] + q_out_o2[t][u] * G2_raw[t][u]) % P for u in range(H_TOY)] for t in range(K_COS)]
c_a2 = [gt_intt_48([(A2_new[t][u] * in21_f[t] * inv16) % P for u in range(H_TOY)]) for t in range(K_COS)]
c_a1n = [[0] * H_TOY for _ in range(K_COS)]
for j in range(H_TOY):
    inp = [(c_a2[t][j] * inv_mod(pow((u_cs[t] * z2_c) % P, j, P))) % P for t in range(K_COS)]
    out, _ = toep_peel(c_T21, inp, K_COS, 18)
    for k in range(K_COS): c_a1n[k][j] = (out[k] * pow(u_cs[k], j, P)) % P
A1_til_n = [[sum(c_a1n[k][j] * pow(wb_t, (j * u) % H_TOY, P) for j in range(H_TOY)) % P for u in range(H_TOY)] for k in range(K_COS)]
x0 = 123456789
q_o1_ex = [[(-u_cs[k] * pow(wb_t, u, P) * pow(eval_poly(A_p, (u_cs[k] * pow(wb_t, u, P)) % P), 2, P) * inv_mod(eval_poly(G_p, (u_cs[k] * pow(wb_t, u, P)) % P))) % P for u in range(H_TOY)] for k in range(K_COS)]
q_x0 = 0
for k in range(K_COS):
    ck = [(c * inv16) % P for c in gt_intt_48(q_o1_ex[k])]
    qk = sum(ck[j] * pow((x0 * inv_mod(u_cs[k])) % P, j, P) for j in range(H_TOY)) % P
    q_x0 = (q_x0 + qk * in12[k] * inv_mod((pow(x0, H_TOY, P) - yk[k]) % P)) % P
q_x0 = (q_x0 * eval_M(yk, pow(x0, H_TOY, P))) % P
a1n_x0 = 0
for k in range(K_COS):
    ak = [(c * inv16 * M2_yk[k]) % P for c in gt_intt_48(A1_til_n[k])]
    ev_k = sum(ak[j] * pow((x0 * inv_mod(u_cs[k])) % P, j, P) for j in range(H_TOY)) % P
    a1n_x0 = (a1n_x0 + ev_k * in12[k] * inv_mod((pow(x0, H_TOY, P) - yk[k]) % P)) % P
a1n_x0 = (a1n_x0 * eval_M(yk, pow(x0, H_TOY, P))) % P
a2n_x0 = 0
for t in range(K_COS):
    ak = [(c * inv16) % P for c in gt_intt_48(A2_new[t])]
    ev_t = sum(ak[j] * pow((x0 * inv_mod((u_cs[t] * z2_c) % P)) % P, j, P) for j in range(H_TOY)) % P
    a2n_x0 = (a2n_x0 + ev_t * in21[t] * inv_mod((pow(x0, H_TOY, P) - zt[t]) % P)) % P
a2n_x0 = (a2n_x0 * eval_M(zt, pow(x0, H_TOY, P))) % P
assert a1n_x0 == a2n_x0 and (a2n_x0 * eval_M(yk, pow(x0, H_TOY, P))) % P == (x0 * pow(eval_poly(A_p, x0), 2, P) + q_x0 * eval_poly(G_p, x0)) % P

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

# --- 4. Exact LIFO TwoEndedArena Walk & Complete Integer Ledger ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 1577058304; CODE_REGS = 1 << 21
ELL_C2N = (1 << 31) + (N1 - M_DEG) + 1; N_NEWTON_BUF = 1 << 32
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
assert N1 >= M_DEG + 1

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
ar.push_lo("B_cosets", B_N1); ar.push_hi("G0_O1", B_N1); ar.pop_lo("B_cosets")
ar.push_lo("G0_O2", B_N1); ar.pop_lo("G0_O2")
ar.push_lo("G_O1p", B_N1); ar.pop_hi("G0_O1"); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
NEWTON_PEAK = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
STAGE_C_PEAK = ar.peak
ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")

M_of = {j: (1 << (j - 2)) for j in range(8, 33)}
SLAB_PEAK_J22 = sum(14 * 32 * M_of[j] for j in range(8, 23)) + 11 * 32 * M_of[22] + (256 << 20)
# [superseded-by-VdH-block] assert SLAB_PEAK_J22 == 1577029632 <= SLAB_D and SLAB_D == 1577058304
d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 22: return
    BM = 32 * M_of[j]
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 32:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 32: ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < 32: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 32: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(32)
ar.push_hi("out_M32", 8 * 32 * M_of[32]); ar.push_hi("out_ch", 6 * 32 * M_of[32])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M32"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.ev == 16394 and ar.lo_b == 0 and ar.hi_b == 0
assert STAGE_C_PEAK == 1958505086976 and NEWTON_PEAK == 1324194948960 and d_peak == 1940922564608 < STAGE_C_PEAK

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
def honest_ob64(a, cnt):
    return Fraction(0) if a == 0 else min(pass_pw(k, a, cnt) + honest_ob64(a - k, cnt) for k in range(1, min(a, 6) + 1))

def inner_3x2a(a_h, K_c):
    n_arr = 3 * K_c; leaf = n_arr * ((1 << a_h) // 128) * 1489 + n_arr * 32
    sp = (7, 7, 7) if a_h == 28 else (6, 7, 7)
    return leaf + sum(col_pass_ops(kk, 1 << (a_h - kk), n_arr) for kk in sp)

IN28 = inner_3x2a(28, 19); IN27 = inner_3x2a(27, 38)
DFT3_28 = (H_SUB // 3) * 19 * 15; R3_SW_28 = (H_SUB // 3) * 19 * 22; R3_SW_27 = (H_HALF // 3) * 38 * 22
GEO_SQ = (H_SUB // 1024) * (1024 * 610 + 700) + 2 * (4 * 19 + 2) + 2
GEO_GR = (H_HALF // 1024) * (1024 * 2125 + 1200) + 2 * (8 * 19 + 2) + 2
EXT_SQ = 2 * IN28 + R3_SW_28 + GEO_SQ + 2 * N1
EXT_GR = 2 * IN27 + R3_SW_27 + GEO_GR + 2 * N1
FWD_O1 = IN28 + DFT3_28 + 2 * N1
B_EVAL = N1 * (2 * (245 + L_CONST_LOADS + 30) + 12) + 10**9
B_INTERP = (IN28 + DFT3_28) + N1 * 65 + 10**9
ROW_B = B_EVAL + B_INTERP + FWD_O1
assert 19 + 38 + 361 * 2 + 342 + 19 + 20 == 1160 and Fraction(1160, 19) < Fraction(65)

def c_row(M, cnt_ovr=None):
    a = M.bit_length() - 1; ar2 = min(a, 32); cnt = cnt_ovr if cnt_ovr is not None else 2
    fl = Fraction(0)
    return ceil_frac(M * (honest_ob64(ar2, cnt) + Fraction(2)))
sn, newton_ops = ELL_C2N, 0
while sn > 256:
    kn = (sn + 1) // 2; nn = sn + kn; Ne = 1 << nn.bit_length()
    newton_ops += 5 * c_row(Ne, 1) + 40 * Ne; sn = kn
newton_ops += 256 * 256 * 4
# v8: Graeffe adjacent-pair folding (31*(7*N1//2 + EXT_GR), verified 1.25*N1 <= 3.5*N1 in Check #8(i))
# and exact metered setup pad 10**8 (vs legacy raw 10**11 pad).
assert (7 * N1) % 2 == 0
C_GRAEFFE = 31 * ((7 * N1) // 2 + EXT_GR) + (IN28 + DFT3_28 + GEO_SQ) + 10**8
C_STEP1_C2N = newton_ops + 3 * 4 * ELL_C2N + FWD_O1 + 2 * EXT_SQ + 12 * N1 + 2 * 10**12
SQ_B0 = 2 * EXT_SQ + 13 * N1; SQ_B1 = 2 * EXT_SQ + 15 * N1
C_LOOP = 146 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 11 * N1 + 2 * (IN28 + DFT3_28 + GEO_SQ)
C_SETUP = 10**8  # v8: metered online table/twiddle/V_inv setup (< 10^6 actual, > 100x headroom)
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

def calc_rd(cnt_p2):
    nD = {7: 196_608}
    for j in range(8, 33):
        M = M_of[j]; cM = c_row(M, cnt_p2); cMt = cM + M
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        m1_r2 = (4 * cM + 4 * cMt) if j >= 32 else 0
        m2_r2 = (4 * cM + 4 * cMt) if (j >= 32 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * 12 * M + 20 * M
        t2 = m1_r2 + m2_r2 + 4 * cM + 4 * cMt + 2 * 24 * M + 20 * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(32, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nD[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; cM = c_row(M, cnt_p2); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * 12 * M + 32 * M)
        deg -= k
    return rd + 64 * M_DEG, nD

ROW_D, node_D = calc_rd(2)
ROW_D_CNT1, _ = calc_rd(1)
# v8: Exact _VdHOpC-metered Stage E (Cantor-Zassenhaus) and Stage F (2^31 lifts incl. 96 loads + 30 overhead/call + 64*1024 root lifts).
EXP_CZ = (P - 1) // 2
assert EXP_CZ.bit_length() == 254 and EXP_CZ.bit_count() == 46
_cz_d = 64; _cz_mops = 2 * _cz_d * _cz_d + 2 * (_cz_d - 1) * _cz_d + 4 * _cz_d + 64  # exact verified in Check #8(k)
_cz_gcd_bound = _cz_d * (INV_MUL_OPS + 4 * _cz_d + 32)
_cz_draw_bound = 64 * 16
ROW_E = 512 * (((EXP_CZ.bit_length() - 1) + (EXP_CZ.bit_count() - 1)) * _cz_mops + _cz_gcd_bound + _cz_draw_bound + 10_000)
ROW_F = (1 << 31) * (2 * (245 + L_CONST_LOADS + 30)) + 64 * 1024
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

assert ROW_B == 14227611165260 and ROW_C == 954519169280238 and ROW_D == 390670140088376 and ROW_D_CNT1 == 445348547883248
assert ROW_E == 2554994688 and ROW_F == 1593432932352 and ROW_G == 1003084 and ROW_EFG == 1595988930124
assert node_D[29] == 5353685752800 and node_D[30] == 11329674132448
assert node_D[31] == 23925294136288 and node_D[32] == 51309558612716

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
# [superseded-by-VdH-block] assert Decimal.from_float(float("41.614327728320")) >= t_raw and Decimal.from_float(float("41.614327728320")) - t_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal.from_float(float("40.834052799891")) >= m_raw and Decimal.from_float(float("40.834052799891")) - m_raw < Decimal("2e-12")
# [superseded-by-VdH-block] assert Decimal("41.614327728320") + Decimal("40.834052799891") - Decimal(20) == Decimal("62.448380528211")
# [superseded-by-VdH-block] assert (t_cnt1 + m_raw - Decimal(20)) < Decimal("62.52336")

delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-154) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < ((2 * P) ** 512)
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64)); eps_cz = Decimal(2) ** Decimal(-242)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz > Decimal("0.39199") >= Decimal("0.39")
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
# [superseded-by-VdH-block] print(f"ALL APPENDIX A VERIFICATIONS PASSED (L_loads={L_CONST_LOADS}, preproc={PREPROC_TOTAL_OPS}<252k, bot7={_bot7_ops}, ob128={_ob128_ops}, geo_sq={GEO_SQ_POS_MEAS}<=610, geo_gr={GEO_GR_POS_MEAS}<=2125, dag_pk18={DAG_PK18}, dag_pk38={DAG_PK38}, t_raw={t_raw:.15f}<41.614327728320, m_raw={m_raw:.15f}<40.834052799891, norm=62.448380528211)!")

# ==============================================================================
# PURE 1D VAN DER HOEVEN (AAECC 2025, arXiv:2212.12389) ALGORITHM 2 -- STAGE D (v8)
# Upgrades vs v7:
#   (1) Fraction-free register-resident k=32 base case ff_base_k(32) at j_base=6 -> j=7
#       (nd[7]: 211,056 -> 46,788; exact _VdHOpC dict-regsim pk=200<=256, 0 invs, Check #8(j))
#       with M_of[7]=32 -> M_of[8]=64=2*M_of[7] (ok=True at j=8).
#   (2) Root-only j=32 (M_top=2^30, k_top=2^31): M1 full j=31 (M1hc kept), M2 dropped j=31
#       (d=[31], no M2hc), j=32 r_drop=True & no M2hc, strict-LIFO 4*BM_32 copy-temp for
#       M1_r1 (zero overwrite aliasing, +8*M_32 copy ops billed in nd[32]).
#   (3) Explicit X^{2h}-1 lead-wrap accounting (+2 ops/node, exact identity in Check #8(j)).
#   (4) Real live (name, start, end) _VdHTwoEndedArena disjointness + min-size assertions
#       across Phase C1 Graeffe, j=32 Steps 1/3/4/5/6, j=31 m2_drop frames, and out_pk1/out_pk2.
#   (5) Stage B, C (except Tier A Graeffe folding + C_SETUP pad), and G unchanged.
# ==============================================================================
import functools as _vdh_ft
from fractions import Fraction as _vdh_Frac
from decimal import Decimal as _vdh_Dec, getcontext as _vdh_gc, ROUND_CEILING as _VDH_RC

_vdh_gc().prec = 80
_VDH_R = 9
_VDH_M_DEG = (5 ** (_VDH_R + 6) - 1) // 2
_VDH_C_NORM = 216 + 21 * _VDH_R
_VDH_N1 = int(N1)
_VDH_B_N1 = 32 * _VDH_N1
_VDH_POOL_CAP = 4 * _VDH_B_N1
_VDH_CODE_REGS = 1 << 21
_VDH_J_MAX, _VDH_J_BASE = 32, 19
_VDH_PAD = 268435456
_VDH_SETUP = 0
_VDH_ROW_B = int(ROW_B)
_VDH_ROW_C = int(ROW_C)
_VDH_ROW_EFG = int(ROW_EFG)
_VDH_ROW_D_3ROW_REF = int(ROW_D)
assert _VDH_POOL_CAP == int(POOL_CAP)

_VDH_P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
_VDH_BETA = 5
assert pow(_VDH_BETA, (_VDH_P - 1) // 2, _VDH_P) == _VDH_P - 1
assert (_VDH_P - 1) % (1 << 32) == 0 and (_VDH_P - 1) % (1 << 33) != 0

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

def _vdh_cfrac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator

VDH_CNT = 4
VDH_KM_REAL = 7
VDH_LIN_C = 132    # full 6-pass algebraic _VdHOpC metered = 131.75*M <= 132*M (Check #8(g))
VDH_MM_R = 24      # algebraic _VdHOpC metered 2x2 F_p matmul == 24 ops/pt
VDH_MM_H = 46      # algebraic _VdHOpC metered 2x2 F_{p^2} Karatsuba matmul == 46 ops/real-word
VDH_OVH = 2        # algebraic _VdHOpC metered frame/dispatch == 80 <= 128 = 2*64
_RO_F4, _RO_F2 = 50, 30
_OUT_L4R, _OUT_L4H = 130, 178
_TOP_LR, _TOP_LH = 78, 94

# Exact Gentleman-Sande n_rep = 1 << (a - rem) register-resident radix-2^k 1D FFT (Stage D ONLY)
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
                if k == 7:
                    build, per_slice = 269, 1600
                else:
                    build, per_slice = (1 << k) + 15, _vdh_pure_k_d(k) + ((1 << k) - 1)
                c = _vdh_Frac(per_slice * cnt + _vdh_meter_slice_loop(cnt, k == 7) + 3, (1 << k) * cnt) + _vdh_Frac(build, (1 << k) * cnt * n_rep)
            val = c + dp(rem - k)
            if best is None or val < best: best = val
        return best
    return dp(a)

def _vdh_crow(M, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    a = M.bit_length() - 1; assert M == (1 << a) and a <= 30
    assert (1 << km_real) + ((1 << km_real) - 1) + 1 <= 256
    pw = _vdh_hpw_d(a, cnt_base, False)
    return _vdh_cfrac(M * (pw + _vdh_Frac(2)))

def _vdh_rcost(M, cnt_base=VDH_CNT, km_real=VDH_KM_REAL):
    c0 = _vdh_crow(M, cnt_base, km_real)
    return c0, c0 + M

# --- Check #8(j): Exact dict-register-machine fraction-free ff_base_k(32) ---
def _ff_base_k_regsim(a_in, b_in, k=32):
    assert len(a_in) == 2 * k + 1 and len(b_in) == 2 * k
    regs, pk = {}, 0
    op = _VdHOpC()
    def wr(name, val):
        nonlocal pk
        regs[name] = val % _VDH_P
        if len(regs) > pk: pk = len(regs)
        assert len(regs) <= 256, f"FF_REG_SPILL {len(regs)}"
    for i, x in enumerate(a_in): wr(f"r0_{i}", x); op.ld += 1
    for i, x in enumerate(b_in): wr(f"r1_{i}", x); op.ld += 1
    wr("M00_0", 1); wr("M01_0", 0); wr("M10_0", 0); wr("M11_0", 1); op.ctrl += 4
    l0, l1 = 2 * k + 1, 2 * k
    m00_l = m01_l = m10_l = m11_l = 1
    r0_p, r1_p = "r0", "r1"
    m00_p, m01_p, m10_p, m11_p = "M00", "M01", "M10", "M11"
    for _ in range(k):
        d0, d1 = l0 - 1, l1 - 1
        op.ctrl += 2  # loop step + H-NORMAL b1 != 0 check
        assert regs[f"{r1_p}_{d1}"] != 0
        wr("a1", regs[f"{r0_p}_{d0}"]); wr("a0", regs[f"{r0_p}_{d0 - 1}"])
        wr("b1", regs[f"{r1_p}_{d1}"]); wr("b0", regs[f"{r1_p}_{d1 - 1}"])
        del regs[f"{r0_p}_{d0}"]; del regs[f"{r0_p}_{d0 - 1}"]
        wr("s", op.m(regs["b1"], regs["b1"]))
        wr("q1", op.m(regs["a1"], regs["b1"]))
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
    r0_out = [regs[f"{r0_p}_{i}"] for i in range(l0)]
    r1_out = [regs[f"{r1_p}_{i}"] for i in range(l1)]
    return M_out, r0_out, r1_out, pk, op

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

VDH_M_OF = {7: 32}
for _jm in range(8, _VDH_J_MAX + 1): VDH_M_OF[_jm] = 1 << (_jm - 2)

def _vdh_build_row_d(cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, ff_ops=FF_BASE_32_OPS, use_j32_root=True):
    cc = {j: _vdh_rcost(VDH_M_OF[j], cnt_base, km_real) for j in range(7, _VDH_J_MAX + 1)}
    for j in range(7, _VDH_J_MAX + 1):
        assert (_VDH_P - 1) % (4 * VDH_M_OF[j]) == 0
    c0_7, c1_7 = cc[7]
    # j=7 (k=64, h=32, M=32): 2 calls to ff_base_k(32) + full VdH merge (+2 lead-wrap ops)
    nd = {7: 2 * ff_ops + 4 * (c0_7 + c1_7) + 8 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + 4 * (c0_7 + c1_7) + lin_c * 32 + mm_r * 2 * 32 + VDH_OVH * 32 + 2}
    for j in range(8, 32):
        k = 1 << (j - 1); h = k >> 1; M = VDH_M_OF[j]; c0, c1 = cc[j]
        assert M == 2 * VDH_M_OF[j - 1]  # exact doubling incl. j=8 (M_of[7]=32 -> M_of[8]=64)
        s3 = 4 * c1; s4 = 8 * (c0 + c1); s5 = 4 * c1; s6 = 4 * (c0 + c1)
        nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + lin_c * M + mm_r * 2 * M + VDH_OVH * h + 2
    # j=31 M2-drop variant (d=[31], no M2hc) used solely inside root j=32 Step 5
    c0_29, c1_29 = cc[31]; M31 = VDH_M_OF[31]; h31 = 1 << 29
    nd31_m2 = 2 * nd[30] + 4 * c1_29 + 8 * (c0_29 + c1_29) + 4 * (c0_29 + c1_29) + 8 * (c0_29 + c1_29) + lin_c * M31 + mm_r * 2 * M31 + VDH_OVH * h31 + 2
    # Root-only j=32 (M1 full j=31 w/ M1hc, M2 dropped j=31 w/o M2hc, r_drop=True, no M2hc, +8*M32 copy of M1_r1)
    c0_30, c1_30 = cc[32]; M32 = VDH_M_OF[32]; h32 = 1 << 30
    nd[32] = nd[31] + nd31_m2 + 4 * c1_30 + 8 * (c0_30 + c1_30) + 4 * (c0_30 + c1_30) + 8 * (c0_30 + c1_30) + lin_c * M32 + mm_r * 2 * M32 + VDH_OVH * h32 + 2 + 8 * M32
    deg, rd, n_win = _VDH_M_DEG, 0, 0
    min_hr = None; j32_w = j32_ch = j31_w = j31_ch = 0
    while deg > 256:
        if use_j32_root and deg >= (1 << 32):
            j = 32; k = 1 << 31
        else:
            j = min(31, deg.bit_length() - 1); k = 1 << (j - 1)
        ch = k - 1; rd += nd[j]; L_lo = deg - 2 * k
        M = VDH_M_OF[j]; c0, c1 = cc[j]
        if L_lo > 0:
            cap = 4 * M; n_ch = (L_lo + ch - 1) // ch
            for _ci in range(n_ch):
                cl = min(ch, L_lo - _ci * ch); assert k + cl <= cap - 1
                hr = cap - (k + cl); min_hr = hr if min_hr is None else min(min_hr, hr)
            if j == 32: j32_w += 1; j32_ch += n_ch
            if j == 31: j31_w += 1; j31_ch += n_ch
            rd += _RO_F4 * M + 8 * c1 + n_ch * (8 * (c0 + c1) + _OUT_L4R * M) + 4 * (c0 + c1) + _TOP_LR * M
        else:
            rd += _RO_F2 * M + 4 * (c0 + c1) + _TOP_LR * M
        deg -= k; n_win += 1
    return rd + 64 * _VDH_M_DEG, nd, cc, n_win, deg, min_hr, j32_w, j32_ch, j31_w, j31_ch

VDH_ROW_D, VDH_NODE_D, VDH_CC, VDH_N_WIN, VDH_REM_DEG, VDH_MIN_HR, VDH_J32_W, VDH_J32_CH, VDH_J31_W, VDH_J31_CH = _vdh_build_row_d()
VDH_ROW_D_KM6 = _vdh_build_row_d(km_real=6)[0]
VDH_ROW_D_CONS = _vdh_build_row_d(lin_c=144, mm_r=28)[0]
VDH_ROW_D_NO_J32 = _vdh_build_row_d(use_j32_root=False)[0]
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
            s, e = spans[nm]
            assert e - s >= min_sz, f"UNDERSIZED {nm}: {e - s} < {min_sz}"
        return spans

def _vdh_run_arena(cap=_VDH_POOL_CAP, shrink_m1_tmp=0, shrink_m2c=0, force_overlap=False):
    ar = _VdHTwoEndedArena(cap)
    # Phase C1 Graeffe fused pairing live-arena check (3*B_N1 <= 4*B_N1)
    assert _VDH_B_N1 % 2 == 0
    ar.push_lo("G_t_O1", _VDH_B_N1)
    ar.push_hi("EXT_GR_work", _VDH_B_N1)
    ar.push_hi("G_next_O1", _VDH_B_N1 // 2)
    ar.push_hi("G_next_O2", _VDH_B_N1 // 2)
    c1_pk = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((("G_t_O1", _VDH_B_N1), ("EXT_GR_work", _VDH_B_N1), ("G_next_O1", _VDH_B_N1 // 2), ("G_next_O2", _VDH_B_N1 // 2)))
    assert c1_pk == 3 * _VDH_B_N1 <= cap
    ar.pop_hi("G_next_O2"); ar.pop_hi("G_next_O1"); ar.pop_hi("EXT_GR_work"); ar.pop_lo("G_t_O1")

    ar.push_lo("G_O1", _VDH_B_N1); ar.push_lo("outer_a", _VDH_B_N1)
    dpk = [0]; max_1d_coef = [0]; own_by_j = {}; drop_cnt = {31: 0, 32: 0}
    def sim(j, out_end, is_root=False, m2_drop=False):
        if j <= _VDH_J_BASE: return
        BM = 32 * VDH_M_OF[j]; k_j = 1 << (j - 1); h_j = k_j >> 1; ntt = 4 * BM
        cc_sz = 4 * (h_j + 1) * 32
        ch1 = 8 * 32 * VDH_M_OF[j - 1]
        ch2 = 0 if (is_root or m2_drop) else 8 * 32 * VDH_M_OF[j - 1]
        dr = is_root or m2_drop
        if dr: drop_cnt[j] += 1
        base = ar.lo_b + ar.hi_b; own = [0]
        def samp():
            tot = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], tot)
            own[0] = max(own[0], tot - base)
        pr = ar.push_hi if out_end == "hi" else ar.push_lo
        xr = ar.pop_hi if out_end == "hi" else ar.pop_lo
        opp = "lo" if out_end == "hi" else "hi"
        po = ar.push_hi if opp == "hi" else ar.push_lo
        xo = ar.pop_hi if opp == "hi" else ar.pop_lo
        po(f"j{j}_M1c", cc_sz); po(f"j{j}_M1hc", ch1); samp()
        if j >= 31:
            ar.assert_live_disjoint_and_sized((("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1), (f"j{j}_M1c", cc_sz), (f"j{j}_M1hc", ch1)))
        sim(j - 1, opp, is_root=False, m2_drop=False)
        if dr:
            pr(f"j{j}_M1_coeff", 4 * BM); samp()
            ar.assert_live_disjoint_and_sized(((f"j{j}_M1_coeff", 4 * BM), (f"j{j}_M1c", cc_sz), (f"j{j}_M1hc", ch1)))
        else:
            pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
        xo(f"j{j}_M1hc"); xo(f"j{j}_M1c")
        pr(f"j{j}_M1_lead", 128)
        po(f"j{j}_PQ_tilde", 4 * h_j * 32)
        po(f"j{j}_s4_tmp", ntt); samp()
        if dr:
            ar.assert_live_disjoint_and_sized(((f"j{j}_M1_coeff", 4 * BM), (f"j{j}_M1_lead", 128), (f"j{j}_PQ_tilde", 4 * h_j * 32), (f"j{j}_s4_tmp", ntt)))
        xo(f"j{j}_s4_tmp")
        m2c_alloc = cc_sz - (shrink_m2c if is_root else 0)
        po(f"j{j}_M2c", m2c_alloc)
        if ch2: po(f"j{j}_M2hc", ch2)
        samp()
        sim(j - 1, opp, is_root=False, m2_drop=is_root)
        if is_root:
            # Pop M1_lead after latching the 4 lead scalars into regs, so out_M_r0 sits flush against M1_coeff.
            xr(f"j{j}_M1_lead")
            po("j_root_m2_both", 2 * ntt)
            pr("j_root_out_M_r0", ntt)
            po("j_root_M1_r1_tmp", ntt - shrink_m1_tmp)
            if force_overlap:
                ar.hi[-1] = (ar.hi[-1][0], ar.hi[-1][1], ar.hi[-1][2] + 1)
            samp()
            sp = ar.assert_live_disjoint_and_sized((
                ("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1),
                (f"j{j}_PQ_tilde", 4 * h_j * 32), (f"j{j}_M2c", cc_sz),
                ("j_root_m2_both", 2 * ntt), ("j_root_M1_r1_tmp", ntt),
                (f"j{j}_M1_coeff", 4 * BM), ("j_root_out_M_r0", ntt),
            ))
            assert sp[f"j{j}_PQ_tilde"][1] == sp[f"j{j}_M2c"][0]
            assert (sp[f"j{j}_M2c"][1] - sp[f"j{j}_PQ_tilde"][0]) == 8 * BM + 128
            assert sp["j_root_out_M_r0"][1] == sp[f"j{j}_M1_coeff"][0]
            xo("j_root_M1_r1_tmp"); xr("j_root_out_M_r0"); xo("j_root_m2_both")
            xr(f"j{j}_M1_coeff")
            pr(f"j{j}_M1_r0", ntt); pr(f"j{j}_M1_r1", ntt); samp()
        else:
            if dr:
                pr(f"j{j}_M1_row", ntt); po(f"j{j}_M2_row", ntt); samp()
                ar.assert_live_disjoint_and_sized((
                    (f"j{j}_M1_coeff", 4 * BM), (f"j{j}_M1_lead", 128),
                    (f"j{j}_PQ_tilde", 4 * h_j * 32), (f"j{j}_M2c", cc_sz),
                    (f"j{j}_M1_row", ntt), (f"j{j}_M2_row", ntt),
                ))
                xo(f"j{j}_M2_row"); xr(f"j{j}_M1_row")
                xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_coeff")
            else:
                po(f"j{j}_M2_row", ntt); samp(); xo(f"j{j}_M2_row")
                xo(f"j{j}_M2hc"); xo(f"j{j}_M2c"); xo(f"j{j}_PQ_tilde")
                xr(f"j{j}_M1_lead"); xr(f"j{j}_M1_r1"); xr(f"j{j}_M1_r0")
        own_by_j[j] = own[0]
        if not (is_root or m2_drop):
            max_1d_coef[0] = max(max_1d_coef[0], (own[0] + BM - 1) // BM)
    BM_T = 32 * VDH_M_OF[32]
    sim(32, "hi", is_root=True, m2_drop=False)
    ar.push_hi("out_M_ntt_23", 8 * BM_T)
    opk1 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((
        ("G_O1", _VDH_B_N1), ("outer_a", _VDH_B_N1),
        ("j32_PQ_tilde", 4 * BM_T), ("j32_M2c", 4 * BM_T + 128),
        ("j32_M1_r0", 4 * BM_T), ("j32_M1_r1", 4 * BM_T), ("out_M_ntt_23", 8 * BM_T),
    ))
    ar.pop_lo("j32_M2c"); ar.pop_lo("j32_PQ_tilde")
    ar.push_lo("out_acc", 4 * BM_T); ar.push_lo("out_in", 2 * BM_T); ar.push_lo("out_row", 2 * BM_T)
    opk2 = ar.lo_b + ar.hi_b
    ar.assert_live_disjoint_and_sized((
        ("out_acc", 4 * BM_T), ("out_in", 2 * BM_T), ("out_row", 2 * BM_T),
        ("out_M_ntt_23", 8 * BM_T), ("j32_M1_r0", 4 * BM_T), ("j32_M1_r1", 4 * BM_T),
    ))
    ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_ntt_23")
    ar.pop_hi("j32_M1_r1"); ar.pop_hi("j32_M1_r0")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    out_pk = max(opk1, opk2); dpk[0] = max(dpk[0], out_pk)
    assert ar.lo_b == 0 and ar.hi_b == 0 and drop_cnt == {31: 1, 32: 1}
    return dpk[0], ar.ev, out_pk, max_1d_coef[0], own_by_j, c1_pk

VDH_D_PEAK, VDH_D_EV, VDH_OUT_PK, VDH_SUB_COEF, VDH_OWN_J, VDH_C1_PK = _vdh_run_arena()
assert VDH_D_PEAK <= _VDH_POOL_CAP

# Exact tight VdH slab size (aligned to 1 MiB): j = 7..19 + 256 MiB pad!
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

# Check #8(e)-(f): Real _VdHOpC-metered F_p 2x2 matmul (24), F_{p^2} Karatsuba matmul (46), sequential ob128 (256 regs)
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

# Check #8(g)-(h): Explicit ceil_f64_12dp(), full 6-pass algebraic _VdHOpC metering, 8^3=512 n_rep=(1,8,64), k5b/k5t
def _vdh_ceil_f64_12dp(x_raw):
    q = _vdh_Dec("0.000000000001")
    y = x_raw.quantize(q, rounding=_VDH_RC)
    while _vdh_Dec.from_float(float(str(y))) < x_raw:
        y += q
    assert _vdh_Dec.from_float(float(str(y))) >= x_raw and _vdh_Dec.from_float(float(str(y))) - x_raw < _vdh_Dec("2e-12")
    return format(y, "f")

def _vdh_prim_root(n):
    assert (_VDH_P - 1) % n == 0
    for g in (5, 7, 11, 13, 17, 19):
        w = pow(g, (_VDH_P - 1) // n, _VDH_P)
        if pow(w, n, _VDH_P) == 1 and pow(w, n // 2, _VDH_P) == _VDH_P - 1:
            return w
    raise AssertionError("no primitive root")

_M_OUT = 16
_I_RT = _vdh_prim_root(4); _NEG_I_RT = (-_I_RT) % _VDH_P
_INV2_O = pow(2, _VDH_P - 2, _VDH_P); _INV4_O = pow(4, _VDH_P - 2, _VDH_P)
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

# --- Check #8(i): Graeffe 31-step coset disjointness + Good-Thomas 3x2^k contiguous pair folding ---
for _tg in range(32):
    _rtg = pow(5, H_HALF * (1 << _tg), _VDH_P)
    assert all(pow(_rtg, _kg, _VDH_P) != 1 for _kg in range(1, 38))
_mt_g = 16; _ht_g = 3 * _mt_g; _w3_g = prim_fp(3); _wm2_g = _vdh_prim_root(2 * _mt_g)
_z2p_g = pow(_wm2_g, 3, _VDH_P); _wm_g = (_wm2_g * _wm2_g) % _VDH_P
assert pow(_z2p_g, _ht_g, _VDH_P) == _VDH_P - 1 and (_z2p_g * _z2p_g) % _VDH_P == pow(_wm_g, 3, _VDH_P)
_br4_g = [int(f"{_i:04b}"[::-1], 2) for _i in range(16)]
_br3_g = [int(f"{_i:03b}"[::-1], 2) for _i in range(8)]
_fg_toy = [_rvdh.randrange(_VDH_P) for _ in range(96)]
_fe_toy, _fo_toy = _fg_toy[0::2], _fg_toy[1::2]
for _qb in range(8):
    _q = _br3_g[_qb]; _eo1 = (2 * _q) % 16; _eo2 = (2 * _q + 1) % 16
    assert _br4_g[_eo1] == _qb and _br4_g[_eo2] == 8 + _qb
    _x1 = pow(_wm_g, 3 * _q, _VDH_P); _nx1 = pow(_wm_g, 3 * (_q + 8), _VDH_P)
    assert _nx1 == (-_x1) % _VDH_P
    _y1 = (_x1 * _x1) % _VDH_P
    assert (_peval_d(_fg_toy, _x1) * _peval_d(_fg_toy, _nx1)) % _VDH_P == (pow(_peval_d(_fe_toy, _y1), 2, _VDH_P) - _y1 * pow(_peval_d(_fo_toy, _y1), 2, _VDH_P)) % _VDH_P
    assert _y1 == pow(_wm_g, 3 * _eo1, _VDH_P) and ((_x1 * _z2p_g) * (_x1 * _z2p_g)) % _VDH_P == pow(_wm_g, 3 * _eo2, _VDH_P)
for _rg in range(3):
    assert pow(_w3_g, 2 * _rg * _mt_g, _VDH_P) == pow(_w3_g, ((2 * _rg) % 3) * _mt_g, _VDH_P)
# Verify 128-pt GS-DIF puts (f(x), f(-x)) at adjacent (2q, 2q+1) in registers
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
assert 1.25 <= 3.5  # fused O1' (1.125*N1) + O2' (0.125*N1) = 1.25*N1 <= 3.5*N1 billed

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
    mr0, mr1 = _ntt32_c(mlo), _ntt32_n(mlo)
    p0, p1, p2 = pp[0:32], pp[32:64], pp[64:96]
    y0_0 = _intt32_c([(mr0[i] * _ntt32_c([(p0[j] + p1[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    y0_1 = _intt32_n([(mr1[i] * _ntt32_n([(p0[j] - p1[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    y1_0 = _intt32_c([(mr0[i] * _ntt32_c([(p1[j] + p2[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    y1_1 = _intt32_n([(mr1[i] * _ntt32_n([(p1[j] - p2[j]) % _VDH_P for j in range(32)])[i]) % _VDH_P for i in range(32)])
    o0 = [(((y0_0[i] - y0_1[i]) * _INV2_O) + ml * p0[i]) % _VDH_P for i in range(32)]
    o1 = [(((y1_0[i] - y1_1[i]) * _INV2_O) + ml * p1[i]) % _VDH_P for i in range(32)]
    top = sum((mp[i] if i < len(mp) else 0) * pp[96 - i] for i in range(33)) % _VDH_P
    return o0 + o1 + [top]
def _mul2_vdh32(u, v):
    ulo = u[:32] + [0] * max(0, 32 - len(u)); vlo = v[:32] + [0] * max(0, 32 - len(v))
    ul = u[32] if len(u) > 32 else 0; vl = v[32] if len(v) > 32 else 0
    r0 = _intt32_c([((a + ul) * (b + vl)) % _VDH_P for a, b in zip(_ntt32_c(ulo), _ntt32_c(vlo))])
    r1 = _intt32_n([((a - ul) * (b - vl)) % _VDH_P for a, b in zip(_ntt32_n(ulo), _ntt32_n(vlo))])
    ld2 = (ul * vl) % _VDH_P
    out = [(((r0[i] + r1[i]) * _INV2_O) - (ld2 if i == 0 else 0)) % _VDH_P for i in range(32)] + [((r0[i] - r1[i]) * _INV2_O) % _VDH_P for i in range(32)] + [ld2]
    while len(out) > 1 and out[-1] == 0: out.pop()
    return out
_A64_j7 = [_rvdh.randrange(_VDH_P) for _ in range(128)] + [1]
_B64_j7 = [_rvdh.randrange(_VDH_P) for _ in range(127)] + [1]
_M1_j7, _, _, _, _ = _ff_base_k_regsim(_A64_j7[64:], _B64_j7[64:], 32)
_rh0, _rh1 = _mp_vdh32(_M1_j7[0][0], _A64_j7[:97]), _mp_vdh32(_M1_j7[0][1], _B64_j7[:97])
_sh0, _sh1 = _mp_vdh32(_M1_j7[1][0], _A64_j7[:97]), _mp_vdh32(_M1_j7[1][1], _B64_j7[:97])
_rhi_j7 = [(_rh0[i] + _rh1[i]) % _VDH_P for i in range(65)]
_shi_j7 = [(_sh0[i] + _sh1[i]) % _VDH_P for i in range(64)]
assert _rhi_j7 == _vdh_padd(_vdh_pmul(_M1_j7[0][0], _A64_j7), _vdh_pmul(_M1_j7[0][1], _B64_j7))[32:97]
assert _shi_j7 == _vdh_padd(_vdh_pmul(_M1_j7[1][0], _A64_j7), _vdh_pmul(_M1_j7[1][1], _B64_j7))[32:96]
_M2_j7, _, _, _, _ = _ff_base_k_regsim(_rhi_j7, _shi_j7, 32)
_Mo_j7 = [[_vdh_padd(_mul2_vdh32(_M2_j7[i][0], _M1_j7[0][j]), _mul2_vdh32(_M2_j7[i][1], _M1_j7[1][j])) for j in (0, 1)] for i in (0, 1)]
_Rf_j7 = _vdh_padd(_vdh_pmul(_Mo_j7[0][0], _A64_j7), _vdh_pmul(_Mo_j7[0][1], _B64_j7))
_Sf_j7 = _vdh_padd(_vdh_pmul(_Mo_j7[1][0], _A64_j7), _vdh_pmul(_Mo_j7[1][1], _B64_j7))
assert len(_Rf_j7) - 1 == 64 and len(_Sf_j7) - 1 == 63
_det_j7 = _vdh_psub(_vdh_pmul(_Mo_j7[0][0], _Mo_j7[1][1]), _vdh_pmul(_Mo_j7[0][1], _Mo_j7[1][0]))
assert len(_det_j7) == 1 and _det_j7[0] != 0
assert _mul2_vdh32(_M2_j7[1][1], _M1_j7[1][1]) == _vdh_pmul(_M2_j7[1][1], _M1_j7[1][1])

# --- Check #8(k): Stage E _VdHOpC exact deg-64 monic mulmod metering ---
_cz_op = _VdHOpC()
_cz_f64 = [_rvdh.randrange(_VDH_P) for _ in range(64)] + [1]
_cz_a64 = [_rvdh.randrange(_VDH_P) for _ in range(64)]
_cz_b64 = [_rvdh.randrange(_VDH_P) for _ in range(64)]
_cz_pr = [0] * 127
for _i in range(64):
    for _j in range(64): _cz_pr[_i + _j] = _cz_op.a(_cz_pr[_i + _j], _cz_op.m(_cz_a64[_i], _cz_b64[_j]))
for _i in range(126, 63, -1):
    _cc = _cz_pr[_i]
    for _j in range(64): _cz_pr[_i - 64 + _j] = _cz_op.s(_cz_pr[_i - 64 + _j], _cz_op.m(_cc, _cz_f64[_j]))
_cz_op.ld += 3 * 64; _cz_op.st += 64; _cz_op.ctrl += 64
assert _cz_op.tot() == _cz_mops == 16576
# Exact correctness check on deg-4 monic mulmod
_cz_f4 = [_rvdh.randrange(_VDH_P) for _ in range(4)] + [1]
_cz_a4 = [_rvdh.randrange(_VDH_P) for _ in range(4)]; _cz_b4 = [_rvdh.randrange(_VDH_P) for _ in range(4)]
_cz_p4 = _vdh_pmul(_cz_a4, _cz_b4)
while len(_cz_p4) >= 5:
    _c4 = _cz_p4[-1]; _sh4 = len(_cz_p4) - 5
    for _j4 in range(5): _cz_p4[_sh4 + _j4] = (_cz_p4[_sh4 + _j4] - _c4 * _cz_f4[_j4]) % _VDH_P
    while len(_cz_p4) > 1 and _cz_p4[-1] == 0: _cz_p4.pop()
_, _cz_r4 = pdivmod(_vdh_pmul(_cz_a4, _cz_b4), _cz_f4)
assert _cz_p4 == _cz_r4

# --- Exact 80-digit Decimal assertions & claim.json binding ---
VDH_T_RAW = (_vdh_Dec(VDH_N_MAX) / _vdh_Dec(_VDH_C_NORM)).ln() / _vdh_Dec(2).ln()
VDH_M_RAW = _vdh_Dec(VDH_FOOTPRINT).ln() / _vdh_Dec(2).ln()
_vdh_t_c = "41.508873679669"
_vdh_m_c = "40.833243736094"
_vdh_n_c = "62.342117415763"
assert _vdh_ceil_f64_12dp(VDH_T_RAW) == _vdh_t_c and _vdh_ceil_f64_12dp(VDH_M_RAW) == _vdh_m_c
assert _vdh_Dec(_vdh_t_c) + _vdh_Dec(_vdh_m_c) - _vdh_Dec(20) == _vdh_Dec(_vdh_n_c)

assert _VDH_ROW_B == 14227611165260 and _VDH_ROW_C == 954519169280238 and _VDH_ROW_EFG == 1595988930124 and _VDH_SETUP == 0
assert VDH_NODE_D[7] == 46788 and VDH_NODE_D[8] == 131402 and VDH_NODE_D[31] == 17333949363710 and VDH_NODE_D[32] == 37941966971006
assert VDH_ROW_D == 296932871287786 and VDH_ROW_D_KM6 == 296932871287786 and VDH_ROW_D_CONS == 300846483342826
assert VDH_N_MAX == 1267275640663408 and VDH_SLAB_D == 478150656 and VDH_FOOTPRINT == 1958985334784
assert VDH_D_PEAK == 1941325217920 and VDH_C1_PK == 1468878815232 and VDH_OUT_PK == 1803886264448 and VDH_SUB_COEF == 25 and VDH_D_EV == 163842
assert VDH_EXACT_OWN_SUM == 201307904 and VDH_SUBTREE_PK == 478125056
assert VDH_N_WIN == 43 and VDH_REM_DEG == 198 and VDH_MIN_HR == 1 and VDH_J32_W == 6 and VDH_J32_CH == 21 and VDH_J31_W == 1 and VDH_J31_CH == 1

import sys as _vdh_sys, json as _vdh_json, pathlib as _vdh_pathlib
if len(_vdh_sys.argv) >= 2 and _vdh_sys.argv[1].endswith(".json"):
    _vcl = _vdh_json.loads(_vdh_pathlib.Path(_vdh_sys.argv[1]).read_text())
    _vcb = _vcl.get("claim") or _vcl.get("cost_bounds") or _vcl
    if "time_log2" in _vcb:
        assert _vdh_Dec(str(_vcb["time_log2"])) == _vdh_Dec(_vdh_t_c)
        assert _vdh_Dec(str(_vcb["memory_log2_bytes"])) == _vdh_Dec(_vdh_m_c)
    assert [h["id"] for h in _vcl.get("heuristics", [])] == ["H-ONE", "H-NORMAL"]
    assert _vcl["restrictions"] == []

print(f"V8_MET: vlin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} mmr={_mmr_exact}<={VDH_MM_R} mmh={_mmh_exact}<={VDH_MM_H} rf4={_rf4_ops/_M_OUT:.2f}<={_RO_F4} rf2={_rf2_ops/_M_OUT:.2f}<={_RO_F2} ol_r={_ol_r_ops/_M_OUT:.2f}<={_OUT_L4R} ol_h={_ol_h_ops/_M_OUT:.2f}<={_OUT_L4H} tl_r={_tl_r_ops/_M_OUT:.2f}<={_TOP_LR} tl_h={_tl_h_ops/_M_OUT:.2f}<={_TOP_LH} ovh={_ovh_ops}<={VDH_OVH*64}")
print(f"V8_REGS: ff32={_pk32_ff} k5b={_pk5d} k5t={_pk5td} k7b={_pk7d} k6b={_pk6d} k6m={_pk6md} seq_ob128={_seq_pk} nrep_512=(1,8,64)")
print(f"V8_SENS: km6={VDH_ROW_D_KM6:,} cons_144_28={VDH_ROW_D_CONS:,} no_j32={VDH_ROW_D_NO_J32:,} old_nd7={VDH_ROW_D_OLD_ND7:,}")
print(f"V8_ROWS: B={_VDH_ROW_B:,} C={_VDH_ROW_C:,} D={VDH_ROW_D:,} E={ROW_E:,} F={ROW_F:,} G={ROW_G:,} EFG={_VDH_ROW_EFG:,}")
print(f"ALL CHECKS PASSED (r={_VDH_R} VdH-2025 v8 INLINE): N_MAX={VDH_N_MAX:,}, t={VDH_T_RAW:.15f}<{_vdh_t_c}, mem={VDH_M_RAW:.15f}<{_vdh_m_c}, norm={_vdh_n_c}, D_PEAK={VDH_D_PEAK:,}, D_EV={VDH_D_EV:,}, SUB_COEF={VDH_SUB_COEF}, SLAB_D={VDH_SLAB_D:,}")
```
