# Ordinary Collision Bound for Orchard Poseidon `r = 17` (`poseidon-orchard-r17-prefix-v1`) -- Pure VdH-2025 Algorithm 2 (`0` `H-BATCH-2`, `4 * B_N1`, Sub-100)

## 0. Authoritative `v7` Specification & Reconciled Claim (Polish Patch of `v6`; Identical Appendix A & Scores)

This `v7` revision (polish-only patch of `v6`; identical Appendix A, formulas, constants, and scores) keeps Stage B, Stage C (strict `4 * B_N1`, `ob128m = 2,946`, `GEO_EXT`), Stage E/F/G, `certificates/`, and `experiments/` **100% byte-identical** to `poseidon_vdh_r17_v2` (paired with live own `f13b27af-ae8f-49f8-858c-af57b0121082`, `100.029396681796`), and upgrades **Stage D ONLY** (strictly `["H-ONE", "H-NORMAL"]`, **ZERO `H-BATCH-2`**, Python `>= 3.10` for `int.bit_count`):

| Metric | Authoritative `v7` (= `v6` = `v5` = `v4`) Value | Notes / Delta |
| --- | ---: | --- |
| **`time_log2`** (`log2(N_MAX / 573)`) | **`60.571785649503`** | Raw `80`-digit `Decimal` `60.57178564950226727...` (`+7.319e-13` b `Decimal(float64(claim))-raw` / `+7.327e-13` b `Decimal(claim)-raw`, `ceil_f64_12dp`) |
| **`memory_log2_bytes`** | **`59.404398620603`** | Raw `80`-digit `Decimal` `59.40439862060293320...` (`+6.382e-14` b `Decimal(float64(claim))-raw` / `+6.680e-14` b `Decimal(claim)-raw`, `ceil_f64_12dp`) |
| **`normalizedTimeMemoryLog2`** | **`99.976184270106`** | **`-0.037884` b** vs live `#1` `1b996a90` (`100.01406802102`) |
| `ROW_B` / `ROW_C` / `ROW_D` | `7,684,836,565,844,535,574` / `619,819,714,388,443,516,918` / **`354,421,857,475,437,146,640`** | Stage B & C unchanged (`4 * B_N1`) |
| **`N_MAX`** / **`FOOTPRINT`** | **`981,926,528,429,726,200,278`** / **`762,967,184,483,811,328`** B | `D_PEAK = 741,757,757,010,477,056` B (`97.22%` of `POOL_CAP = 762,939,573,641,674,752` B) |
| `success_probability` | `0.39199` | Conditional on `H-ONE`, `H-NORMAL` ONLY (`0` `H-BATCH-2`) |

### `v4` Soundness & Speed Upgrades (Verified in Appendix A Check #8(g)-(h))
- **Full 6-pass algebraic `_OpC`-metered `VDH_LIN_C = 132`** (`131.75 * h <= 132 * h`, zero dummy counters!): fixes the legacy bare-sum `94 * h` under-charge where Step-4 `2x2` mat-vec spans `k = 2 * h` points reusing `M_hat`.
- **Tight algebraic `_OpC`-metered outer-loop / matmul / overhead constants:** `VDH_MM_R = 24`, `VDH_MM_H = 46`, `VDH_OVH = 2` (`80 <= 128`), `RO_FOLD4_COEF = 50` (`48.06 <= 50`), `RO_FOLD2_COEF = 30` (`28.00 <= 30`), `OUT_LIN_4R_R = 130` (`128.12 <= 130`), `OUT_LIN_4R_H = 178` (`176.12 <= 178`), `OUT_LIN_4R_2D = 194` (`192.12 <= 194`), `OUT_LIN_4R_2D_HYB = 274`, `TOP_LIN_R = 78` (`76.06 <= 78`), `TOP_LIN_H = 94` (`92.06 <= 94`), `TOP_LIN_2D = 94` (`92.06 <= 94`), `TOP_LIN_2D_HYB = 106`.
- **Exact Gentleman-Sande `n_rep = 1 << (a - rem)` register-resident radix-`2^k` `1D` FFT (`fft_1d_cost_pw_d`, Stage D ONLY, zero `tw_disc` double-count!):** `n_rep = 1` at outermost pass `rem == a`, `2^k` at pass 1, `2^{2k}` at pass 2, zero twist at bottom pass `rem == k` (`k7b = 192`, `k6b = 96`, `k6m = 159`, `seq_ob128 = 256 <= 256` regs). Verified end-to-end on a 3-stage `8^3 = 512` DFT asserting exact `n_rep = (1, 8, 64)` in Check #8(h). Note: `1 << (rem - k)` would over-amortize `rem == a` and is rejected.
- **Sensitivities:** `cons(144/28/48) = 99.979668021547`, `no_2d_reuse = 99.977735515677`.
- **Historical context:** Sections 1-7 below retain the full mathematical exposition of the inherited `poseidon_vdh_r17_v2` design; where any inherited `ROW_D`, `N_MAX`, `time_log2`, `normalizedTimeMemoryLog2`, or legacy `VDH_LIN_C = 96` figure appears below, every such inherited figure is superseded and this Section 0 table and Appendix A govern.

---


**Target:** `poseidon-orchard-r17-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 17` partial rounds `4..20`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(17) = 216 + 21 * 17 = 573`), projected by `hashsmash-orchard-tm-v1`.
**Provenance:** Clean-room upgrade built on own `r = 17` submission `f13b27af-ae8f-49f8-858c-af57b0121082` (`S15b`, `100.029396681796`), adopting Joris van der Hoeven's *Optimizing the half-gcd algorithm* (AAECC 2025, `arXiv:2212.12389`, Algorithm 2) for Stage D (also adopted on the live board in `1b996a90-3321-41cc-bcb1-745b28930e9b` `100.014068021020` and on our live `r = 20` `#1` submission `cae31ced-8e1b-4dde-b2f2-1f7afb9cab48`). Zero code copied from external submissions.
**Superseded Inherited Baseline (`v2`/`v1` prior revision; governing ledger is Section 0 + Appendix A):**
- `time_log2 = 60.585278669097` (`N_MAX = 991,153,221,846,114,008,222` primitive operations; raw `log2(N_MAX / 573) = 60.585278669096836`, `+1.644e-13` bits IEEE-754 `ceil_f64_12dp` margin)
- `memory_log2_bytes = 59.404398620603` (`FOOTPRINT = 762,967,184,483,811,328` bytes; raw `log2(FOOTPRINT) = 59.404398620602933`, `+6.382e-14` bits IEEE-754 `ceil_f64_12dp` margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Superseded inherited baseline normalized cost: `60.585278669097 + max(0, 59.404398620603 - 20) = 99.989677289700` (**`-0.024390731320` bits** vs live `#1` `1b996a90` `100.014068021020`; **`-0.039719392096` bits** vs own base `f13b27af` `100.029396681796`; **`-0.057225771244` bits** vs `473987ec` `100.046903060944`)
- **Declared heuristics:** **`H-ONE` and `H-NORMAL` ONLY (`H-BATCH-2` completely removed!)**

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

Target function: fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 17)`:
1. **Field:** Pallas prime `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
2. **Domain & Output:** Canonical 64-byte input `(nk, rho) in [0, p)^2` (32-byte LE), initial state `[nk, rho, 2^65]`, full rounds `0..3`, partial rounds `4..20` (`x^5` on lane 0), full rounds `60..63`, digest = coordinate 0 (32-byte LE).
3. **Exact Pallas Smooth Divisors (asserted in Appendix A):** `gcd(5, p - 1) = 1`; `2^32 || (p - 1)`; `3 * 2^32 | (p - 1)`; `2 * 43 * 257 | (p + 1)`; `2^33 * 3 * 43 * 257 | (p^2 - 1)`; `C(17) = 216 + 21 * 17 = 573`.

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

BBLP two-round bypass gives degree `D = 5^23 = 11,920,928,955,078,125` with odd-part degree `m = (D - 1) / 2 = 5,960,464,477,539,062`. Random centre `c in F_p` (`<= 64` rejection draws) yields monic `g^(31)(Y)` after `31` Graeffe squarings, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` splits completely over `F_p*` whenever `g_tilde_c` has `>= 1` nonzero QR root (`p - 1 = 2^32 * Q_odd`, `223` bits, popcount `46`, `128` zero bits after bit `222`).

## 3. Machine Model & Hardened Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` (387 registers: 256 field + 131 integer, `12,384` B inside `CODE_REGS`):
- Unit charge `1` each for canonical `F_p` add/sub/mul, load, store, modular add/sub, bitwise, shift, compare, branch, uniform random draw.
- Upgraded from `f13b27af` to the stricter `r = 18..22` ledger conventions: adds conservative `L_LOADS = 136` literal loads per `L(W)` call (`B_PER_PT = 2 * (341 + 136 + 29) + 8 = 1,020` ops/pt), `K7_SLICE_EXTRA = 4` per `k = 7` slice, `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`, exact `honest_perword(ar2, cnt, km)` DP (`hp >= 0`, zero legacy floor), and `Q_BOUND = 0.3930` (`success_probability = 0.39199`).
- **Sequential-slice `k = 7` register safety (`cnt = 4` inside VdH-2025 Algorithm 2):** Twiddles load once (`OB_CONST[7]`); `OB_PER_POS[7] = 1,600` bills `128` loads + `128` stores + `1,344` butterfly ops per slice; `K7_SLICE_EXTRA = 4` bills loop/bank overhead per slice. Live field-register peak is `128 + 127 + 1 = 256 <= 256` (live-tracked in Appendix A Check #8(f); simultaneous `k = 7, cnt >= 2` remains forbidden).

## 4. Stage B: `341`-Op + `136`-Load `L(W)`

`L_OPS = 137 + 12 * 17 = 341` ops + conservative `L_LOADS = 136` literal loads (`B_PER_PT = 1,020` ops/pt; `experiments/exp_r17_probe.py` checks `r = 17` bypass-line parity `16/16` against pinned `halo2_poseidon 0.2.0` constants). With `h = 3 * 2^32`, `K = 462,593`, `n1 = 5,960,465,419,075,584`:
- **`ROW_B = 7,684,836,565,844,535,574`** ops.

## 5. Stage C: `4 * B_N1` Montgomery Exponentiation (`ob128m = 2,946`, `pow2 113/128`)

Strictly retains all four `B_N1` buffers (`POOL_CAP = 4 * B_N1 = 762,939,573,641,674,752` B), pure `ob128m = 2,946` static `w_128^0 = 1` skip (verified bit-exact + non-bottom DIF guard in Appendix A), full `ob32`, `VCNT = 3,072`, `31` Graeffe steps (`7 * n1 + EXT_GR + 10^15` per step + `INNER_F_TOT + GEO_EXT`), Step-1-first chunked C2N (`v = 2^50`, `+9 * n1`), `127` bit-0 (`+13 * n1`) + `45` bit-1 (`+15 * n1`) squarings + exit (`+11 * n1`):
- **Stage C cost decomposition (all recomputed verbatim in Appendix A):** `C_GRAEFFE = 31 * (7 * n1 + EXT_GR + 10^15) + INNER_F_TOT + GEO_EXT`, `C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * 2^50 + EXT_SQ + 9 * n1`, `C_LOOP = 127 * (2 * EXT_SQ + 13 * n1) + 45 * (2 * EXT_SQ + 15 * n1)`, `C_EXIT = EXT_SQ + 11 * n1 + 2 * (INNER_F_TOT + GEO_EXT)`. Note on arena vs closed-form slab scope: levels `j = 37..50` are event-simulated directly against `POOL_CAP`, while closed-form `SUB_COEF = 24` covers `j = 8..J_BASE = 36` (`exact_own_sum = 25,896,505,271,296 <= subtree_pk = 26,480,620,814,336` B, incl. `2 GiB` pad).
- **`ROW_C = 619,819,714,388,443,516,918`** ops.

## 6. Stage D: Pure Van der Hoeven (AAECC 2025) Algorithm 2 (`J_MAX = 50`, `cnt = 4` Intra-Step, ZERO `H-BATCH-2`)

### 6.1 Exact Algorithm (`arXiv:2212.12389` Algorithm 2 & Proposition 7)

Pure 2-row `(X^{M_j} - 1, X^{M_j} + 1)` matrix middle-product recursion (zero Row 3, zero `M_1 * Q`, zero `divmod` inside `node(j)`):
- `j = 7` base leaf (`k = 64, h = 32, M_7 = 128`): schoolbook Euclid (`<= 196,608`) + `4 * (c0 + c1)`.
- `j = 8..32`: pure `F_p` (`M_j = 2^{j-2}`); `j = 33`: Hermitian `2^31`; `j = 34..41`: `257 * 2^{j-10}`; `j = 42..48`: `3 * 43 * 257 * 2^{j-17}`; `j = 49..50`: pure `F_p` 2D (`n2 = 2^30, B = 2^{j-32}`).
- Full Proposition 7 transform counts (`Step 4` = `8 * (c0 + c1)` in 1D / `4 * (f0 + f1) + 4 * (i0 + i1)` in `2D_fp`; `Step 6` = `4 * (c0 + c1)` in 1D / `8 * fi_c + 4 * (i0 + i1)` in `2D_fp` under `m1_odft_2d`).
- Superseded inherited baseline budgets (governing `v5`/`v4` values in Section 0 & Appendix A: `VDH_LIN_C = 132`, `VDH_MM_R = 24`, `VDH_MM_H = 46`, `VDH_OVH = 2`, `RO_FOLD4_COEF = 50`, `RO_FOLD2_COEF = 30`, `OUT_LIN_4R_R = 130`, `OUT_LIN_4R_H = 178`, `TOP_LIN_R = 78`, `TOP_LIN_H = 94`; legacy figures below retained for provenance only): `VDH_LIN_C = 96 >= 94`, `VDH_MM_R = 28 >= 24`, `VDH_MM_H = 48 >= 46` (Karatsuba `u^2 = 5`), `VDH_OVH = 8` (`80 <= 512` at min `h = 64`), `RO_FOLD4_COEF = 72 >= 48.06`, `RO_FOLD2_COEF = 36 >= 28.00`, `OUT_LIN_4R_R = 152 >= 128.12`, `OUT_LIN_4R_H = 212 >= 176.12`, `OUT_LIN_4R_2D = 232 >= 192.12`, `OUT_LIN_4R_2D_HYB = 312 >= 216.12`, `TOP_LIN_R = 80 >= 76.06`, `TOP_LIN_H = 112 >= 92.06`, `TOP_LIN_2D = 116 >= 92.06`, `TOP_LIN_2D_HYB = 128 >= 100.06`.
- **Deterministic intra-step `cnt = 4` (ZERO `H-BATCH-2`!):** Every Step 3/5/6 transforms `4` matrix entries `(M_00, M_01, M_10, M_11)`, and every Step 4 transforms `4` same-length polynomials. `H-BATCH-2` is absent from `claim.json`.

### 6.2 `2D_fp` Outer-DFT Doubling (`j = 50`) & `m1_odft_2d` Schedule

At `j = 50` (`n2 = 2^30`, `B = 2^18 = 2 * B'`), parent outer-DFT rows come directly from child `(r0, r1)` rows via CRT2 (`+8 * M` charged in `s3` and `s5`, verified bit-exact at `(n2 = 4, B = 4 -> 8)` in Appendix A Check #8(c)). `m1_odft_2d` frees `M1_inner` (`8 * BM_j`) before Step 5 while retaining `M1_odft` (`8 * BM_j`), explicitly charging `+8 * fi_c` in Step 6 to re-expand Row 0 and Row 1 one row at a time.

### 6.3 Outer Loop (`70` Windows, `j = 50` `40 * BM_50` Hybrid) & Sensitivities

The outer loop runs `70` windows (`ch = k - 1`, `4`-row CRT headroom `>= +1`, `9` windows / `45` chunks at `j = 50` using the `40 * BM_50` hybrid paying `+8 * fi_c` and `OUT_LIN_4R_2D_HYB = 312`, `2row_top` exact `c_k` unwrap) to `rem_deg = 246 <= 256` plus `64 * m`, giving **`ROW_D = 363,648,550,891,824,954,584`** ops.

| Superseded Inherited Baseline Sensitivity Variant (v2 `96/28/48`) (`4 * B_N1`, `0` `H-BATCH-2`) | `ROW_D` (ops) | Raw Norm | Margined Norm | Delta vs `1b996a90` (`100.014068021020`) |
| --- | ---: | ---: | ---: | ---: |
| **Superseded inherited baseline (`km = 7`, `2D` outer-DFT reuse, `96/28/48`)** | **`363,648,550,891,824,954,584`** | `99.989677289700` | **`99.989677289700`** | **`-0.024390731320` b** |
| `ob64`-only (`km = 6`, zero `k = 7` in 1D real) | `368,084,036,737,970,094,232` | `99.996119056464` | **`99.996119056465`** | `-0.017948964555` b |
| Exact `_OpC`-metered (`94/24/46`, `km = 7`) | `362,551,225,256,237,617,624` | `99.988079168229` | **`99.988079168230`** | `-0.025988852790` b |
| Zero `2D_fp` outer-DFT reuse (`km = 7`, superseded legacy `96/28/48`) | `364,705,166,766,887,521,496` | `99.991214451159` | `99.991214451159` | `-0.022853569861` b |

## 7. Stages E, F, G and Online Materialization

- `ROW_SETUP_ONLINE = 10^13` ops (covers twiddle, Rader-43/257, `15 x 15` `V_inv`, and both `D_br` diagonals).
- `ROW_E = 10^14` ops (`T_max = 512`, `deg(h) <= 64`, `eps_CZ < 2^-240`, `eps_coin_E <= 2^-55`).
- `ROW_F = 10^13` ops (`u_32`, `2^31 * 1,020 = 2,190,433,320,960 << 10^13`).
- `ROW_G = 1,001,146` ops (`2 * 573 + 10^6`).

## 8. Superseded Inherited Baseline Operation Ledger (Governing Ledger is Section 0 + Appendix A) & Exact Strict-LIFO `TwoEndedArena` Memory Proof

### 8.1 Superseded Inherited Baseline Operation Budget (`C(17) = 573`)

| Stage | Description | **Superseded Inherited Baseline (`v2`)** | Share |
| --- | --- | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `15 x 15` `V_inv`, both `D_br` diagonals | `10,000,000,000,000` | `0.0000%` |
| **`ROW_B`** | `341`-op + `136`-load `L(W)` on `O1'` (`1,020` ops/pt) + `EXT_GR` + `2 * n1` | `7,684,836,565,844,535,574` | `0.7753%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N + `172` `pow2 113/128` (`ob128m=2,946`) + exit | `619,819,714,388,443,516,918` | `62.5352%` |
| **`ROW_D`** | Pure VdH-2025 Alg 2 (`J_MAX=50`, `cnt=4` intra-step, `0` `H-BATCH-2`, superseded legacy `96/28/48`) | `363,648,550,891,824,954,584` | `36.6894%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,001,146`) | `110,000,001,001,146` | `0.0000%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | **`991,153,221,846,114,008,222`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 573)` (raw `60.585278669096836`, `+1.644e-13` b) | **`60.585278669097`** | vs `60.60892147364` |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `59.404398620602933`, `+6.382e-14` b) | **`59.404398620603`** | vs `59.40514654738` |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | **`0.39199`** | `>= 0.39` (`+0.00199` slack) |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | **`99.989677289700`** | **`-0.024390731320` b vs `1b996a90`** |

### 8.2 Exact Zero-Relocation Strict-LIFO `TwoEndedArena` Memory Proof

- **Stage C peak (`POOL_CAP`):** `4 * 32 * n1 = 762,939,573,641,674,752` B (all four `B_N1` buffers resident).
- **Stage D VdH-2025 Alg 2 (`J_MAX = 50`, `J_BASE = 36`, `m1_odft_2d`, `40 * BM_50` hybrid):** Peak **`D_PEAK = OUT_PK = 741,757,757,010,477,056` B (`97.2237%` of `POOL_CAP`, `21,181,816,631,197,696` B = `2.7763%` headroom, `326,658` events, `lo_b == 0` and `hi_b == 0` at exit)**.
- **Tightness / OOM proofs (asserted in Appendix A):** `keep_2d_full_m1 = True` OOMs `POOL_CAP`; naive `48 * BM_50` cache (`813,815,351,048,404,992` B) and `lo`-pinned `out_M_coeff` (`813,815,351,048,405,120` B) strictly exceed `POOL_CAP`.
- **Static slab (`SLAB_D = 27,610,840,039,424` B):** **Aggregate** bound `SUB_COEF = 24` (`subtree_pk = 26,480,620,814,336` B incl. `2 GiB` pad; individual pure power-of-2 levels `j = 9..33` run at `24 * BM_j + 256 B`, while ring transitions `j = 34, 42` run below `20 * BM_j`, so exact aggregate own-frame sum `25,896,505,271,296` B `<= subtree_pk` strictly!) + `tile_2d = 137,438,953,472` B + `tile_c = 545,997,717,504` B + `tbl_bytes = 446,782,390,368` B (incl. `W_{2^31}` half-table and `33,153` `F_{p^2}` `j = 42..48` table) = **`slab_used = 27,610,839,875,680` B (`100.0000%` of `SLAB_D`, padding `163,744` B)**.
- **`CODE_REGS = 2^21 = 2,097,152` B.**
- **Total footprint:** `762,939,573,641,674,752 + 27,610,840,039,424 + 2,097,152 = 762,967,184,483,811,328` B (`log2 = 59.404398620602933 < 59.404398620603`, `+6.382e-14` b margin).

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

`Pr[success] >= Q_BOUND - delta_norm - delta_inv - eps_coin - eps_coin_E - eps_cz = 0.3930 - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39` (asserted in 80-digit `Decimal` in Appendix A; `delta_inv < 2^-117`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_cz < 2^-240`).

### 9.2 Declared Score-Critical Heuristics (`H-ONE`, `H-NORMAL` ONLY; `0` `H-BATCH-2`)

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 17` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, `g_c(t)` of degree `m = (5^23 - 1)/2` has between `1` and `64` nonzero QR roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 17` polynomial of degree `5^23`. Organizer-executed `experiments/exp_r17_probe.py` checks `r = 17` bypass-line and `341`-op `L(W)` parity (pigeonhole low-byte smoke test only, not a statistical estimate of `H-ONE`).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Van der Hoeven Algorithm 2 Euclidean remainder sequence of `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1` or `d0 - d1 > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^23` (union bound `m/p < 2^-190 << 0.001` for uniform polynomials).

---

## Appendix A: Verification Script (Python `>= 3.10`, accepts `claim.json` via `argv[1]`, `cwd`, or script dir; `verifier/poseidon.py` parity is optional and reports unavailable when absent)

```python
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
import functools
import json
import math
from pathlib import Path
import random as _rand_mod
import sys

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 17
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
L_LOADS = 136
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 50, 36
V_C2N = 50
CODE_REGS = 1 << 21
Q_BOUND = Decimal("0.3930")
DELTA_NORM = Decimal("0.001")
T_CLAIM, M_CLAIM, NORM_CLAIM = "60.571785649503", "59.404398620603", "99.976184270106"
_INV2 = pow(2, P - 2, P)

# Verify claim.json sync unconditionally (MINOR-5: never depends on verifier/)
_cands = [Path.cwd() / "claim.json"] + ([Path(__file__).resolve().parent / "claim.json"] if "__file__" in globals() else [])
if len(sys.argv) > 1:
    _cands.insert(0, Path(sys.argv[1]))
_cp = next((c for c in _cands if c.is_file()), None)
assert _cp is not None, f"claim.json missing in {_cands}"
_cl = json.loads(_cp.read_text(encoding="utf-8"))
assert _cl["rounds"] == R and _cl["target_profile"] == f"poseidon-orchard-r{R}-prefix-v1"
assert _cl["claim"]["time_log2"] == float(T_CLAIM)
assert _cl["claim"]["memory_log2_bytes"] == float(M_CLAIM)
assert _cl["claim"]["success_probability"] == 0.39199
assert [h["id"] for h in _cl["heuristics"]] == ["H-ONE", "H-NORMAL"]
assert _cl["restrictions"] == []

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1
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

def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a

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

def _poly_divmod_toy(num, den):
    a = list(num); d = len(den) - 1; iv = inv_mod(den[d])
    q = [0] * max(0, len(a) - d)
    for i in range(len(a) - 1, d - 1, -1):
        c = (a[i] * iv) % P; q[i - d] = c
        for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
    return q, a[:d]

# 2. Exact Zero-Truncation Stage B & Stage C DP (from s15b_r18 standard: K7_SLICE_EXTRA=4, ODD_C={5.7,27,33})
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
# 2. Metered per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA=4*cnt derivation + Zero-Truncation Ledger
def _meter_slice_loop(cnt, is_k7=False):
    # Explicit 8-way unrolled slice loop counter:
    # 1 init + 3*(cnt//8) body branch/ctr/jmp + 2 tail guard + 3*(cnt%8) tail + 2 epilogue + cnt base-ptr advances
    op = _OpC()
    op.ctrl += 1  # init slice counter
    for _ in range(cnt // 8):
        op.ctrl += 3  # loop cmp/branch/counter-dec for 8-slice group
        op.ctrl += 8  # 8 base-pointer advances
        if is_k7:
            op.ctrl += 8 * 4  # per-slice: 2 ptr-step + 2 tw-bank/spill-select ops on full 256-reg file
    op.ctrl += 2  # tail entry check/branch
    for _ in range(cnt % 8):
        op.ctrl += 3  # tail cmp/branch/counter-dec
        op.ctrl += 1  # 1 base-pointer advance
        if is_k7:
            op.ctrl += 4  # per-slice k=7 overhead
    op.ctrl += 2  # loop epilogue
    return op.ctrl

K7_SLICE_EXTRA = 4
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 257, 1024, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2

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
def top_opt(rem, a, cnt, kmax=7):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt, kmax) for k in range(1, min(kmax, rem) + 1))
def pow2_c(a, zu=False, cnt=2, kmax=7):
    if a == 0: return Fraction(0)
    kl = min(a, kmax)
    hp = honest_perword(a, cnt, kmax) - Fraction(3 * a, 2)
    assert hp >= 0
    return Fraction(3 * a, 2) + hp - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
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

def geo_ext_honest(K_in, h_pos, is_gr=False):
    a_r2 = 21 if is_gr else 20
    k_io = 7 if is_gr else 6
    splits = (7,) if is_gr else (7,)
    m_num = 113 if is_gr else 113
    Lx = 1 << a_r2; assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and K_in <= (1 << (a_r2 - 1))
    unit = 1 << (a_r2 - 7)
    M_act = m_num * unit; assert M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a_r2 and (1 << k_io) + ((1 << k_io) - 1) <= 256
    VCNT = 3 * (1 << 10); n_grp = h_pos // VCNT
    nb_io = M_act // (1 << k_io)
    io_setup = nb_io * ((2 * (1 << k_io) + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3) + 2
    io_p = 4 * K_in + (M_act // 2) + (3 * (k_io - 1) * M_act) // 2 + 2 * M_act
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    nb128 = M_act // 128
    ctr = nb128 * (662 + 2946 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * (2 * (io_p * VCNT + io_setup) + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_honest(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_honest(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(27, 1), 257: Fraction(33, 1)}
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


# Stage D: Pure Van der Hoeven (AAECC 2025, arXiv:2212.12389) Algorithm 2
# 2-row CRT (X^M - 1, X^M + 1), ZERO Row 3, ZERO M1*Q, ZERO divmod inside node(j),
# deterministic intra-step cnt=4 batching (ZERO H-BATCH-2!), conservative linear/matmul budgets.
VDH_CNT = 4
VDH_KM_REAL = 7
VDH_LIN_C = 132    # full 6-pass algebraic _OpC metered = 131.75*M <= 132*M (Check #8(g))
VDH_MM_R = 24      # algebraic _OpC metered 2x2 F_p matmul == 24 ops/pt (Check #8(e))
VDH_MM_H = 46      # algebraic _OpC metered 2x2 F_{p^2} Karatsuba matmul == 46 ops/real-word (Check #8(e))
VDH_OVH = 2        # algebraic _OpC metered frame/dispatch == 80 <= 128 = 2*64 (Check #8(g))
RO_FOLD4_COEF, RO_FOLD2_COEF = 50, 30
OUT_LIN_4R_R, OUT_LIN_4R_H, OUT_LIN_4R_2D, OUT_LIN_4R_2D_HYB = 130, 178, 194, 274
TOP_LIN_R, TOP_LIN_H, TOP_LIN_2D, TOP_LIN_2D_HYB = 78, 94, 94, 106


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

def _build_row_d_vdh(jmax=J_MAX, cnt_base=VDH_CNT, km_real=VDH_KM_REAL, lin_c=VDH_LIN_C, mm_r=VDH_MM_R, mm_h=VDH_MM_H, use_2d_odft_reuse=True):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M(j):
        need = 1 << (j - 2)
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
    c0_7, c1_7, _ = row_costs_1d(128, (), cnt_base, km_real)
    mi = {7: (128, "1D", ())}
    nd = {7: 196_608 + 4 * (c0_7 + c1_7)}
    cc = {7: (c0_7, c1_7, c1_7, c0_7, c1_7, c1_7, 0, 0)}
    for j in range(8, jmax + 1):
        k = 1 << (j - 1); h = k >> 1
        if j <= 48:
            M, odd = pick_M(j); c0, c1, _ = row_costs_1d(M, odd, cnt_base, km_real)
            assert (P * P - 1) % (4 * M) == 0 and M >= h
            mi[j] = (M, "1D", odd); cc[j] = (c0, c1, c1, c0, c1, c1, 0, 0)
            Mp, pm, op = mi[j - 1]
            ok = (j >= 9 and pm == "1D" and odd == op and M == 2 * Mp)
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
            nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + lin_c * M + mm_c + VDH_OVH * h
        else:
            _, M, (n2, B), o_c, cf, ci = best_2d_3row(1 << (j - 2), cnt_base)
            assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0 and M == n2 * B and M >= h
            fi_c = cf - o_c
            f0, f1, f2 = cf, cf + M, cf + M; i0, i1, i2 = ci, ci + M, ci + M
            mi[j] = (M, "2D_fp", (n2, B)); cc[j] = (f0, f1, f2, i0, i1, i2, o_c, fi_c)
            Mp, pm, op = mi[j - 1]
            ok = use_2d_odft_reuse and (pm == "2D_fp" and op[0] == n2 and B == 2 * op[1])
            # m1_odft_2d arena schedule: frees M1_inner (8*BM) before Step 5 and keeps M1_odft (8*BM),
            # paying +8*fi_c honestly in Step 6 to re-expand Row 0 and Row 1 one row at a time!
            s3 = (4 * (fi_c + f1) + 8 * M) if ok else (4 * (f0 + f1))
            s4 = 4 * (f0 + f1) + 4 * (i0 + i1)
            s5 = (4 * (fi_c + f1) + 8 * M) if ok else (4 * (f0 + f1))
            s6 = 8 * fi_c + 4 * (i0 + i1)
            nd[j] = 2 * nd[j - 1] + s3 + s4 + s5 + s6 + lin_c * M + mm_r * 2 * M + VDH_OVH * h
    deg, rd, n_win = M_DEG, 0, 0
    min_crt_headroom = None; jmax_wins = 0; jmax_chs = 0; top_wins = 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1)
        k = 1 << (j - 1); ch = k - 1
        rd += nd[j]; L_lo = deg - 2 * k
        M, mode, _ = mi[j]; f0, f1, f2, i0, i1, i2, _, fi_c = cc[j]
        f3, i3 = f2, i2
        top_lin = (TOP_LIN_2D_HYB if j == jmax else TOP_LIN_2D) if mode == "2D_fp" else (TOP_LIN_R if j <= 32 else TOP_LIN_H)
        if L_lo > 0:
            cap = 4 * M
            n_ch = (L_lo + ch - 1) // ch
            for _ci in range(n_ch):
                ch_len = min(ch, L_lo - _ci * ch)
                assert (k + ch_len) <= cap - 1, f"OUTER_CRT_OVERFLOW j={j}: {k + ch_len} >= {cap}"
                hr = cap - (k + ch_len)
                if min_crt_headroom is None or hr < min_crt_headroom: min_crt_headroom = hr
            if mode == "2D_fp" and j == jmax:
                # 40*BM_50 hybrid: Rows 0,1 already in M1_r0+M1_r1 from Step 6; compute Rows 2,3 outer-DFT (4*(f2+f3)).
                extra_dft = 8 * fi_c
                lin_o = OUT_LIN_4R_2D_HYB
                jmax_wins += 1; jmax_chs += n_ch
            else:
                extra_dft = 0
                lin_o = OUT_LIN_4R_2D if mode == "2D_fp" else (OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H)
            top_cost = 2 * (f0 + f1) + 2 * (i0 + i1) + top_lin * M
            rd += RO_FOLD4_COEF * M + 4 * (f2 + f3) + n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + extra_dft + lin_o * M) + top_cost
        else:
            rd += RO_FOLD2_COEF * M + 2 * (f0 + f1) + 2 * (i0 + i1) + top_lin * M
        top_wins += 1; deg -= k; n_win += 1
    if jmax == J_MAX and cnt_base == VDH_CNT and km_real == VDH_KM_REAL and lin_c == VDH_LIN_C and mm_r == VDH_MM_R and mm_h == VDH_MM_H and use_2d_odft_reuse:
        assert min_crt_headroom == 1 and jmax_wins == 9 and jmax_chs == 45 and top_wins == 70
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, VDH_LIN_C, VDH_MM_R, VDH_MM_H, True)
ROW_D_KM6 = _build_row_d_vdh(J_MAX, VDH_CNT, 6, VDH_LIN_C, VDH_MM_R, VDH_MM_H, True)[0]
ROW_D_NO_2D_REUSE = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, VDH_LIN_C, VDH_MM_R, VDH_MM_H, False)[0]
ROW_D_EXACT_MET = _build_row_d_vdh(J_MAX, VDH_CNT, VDH_KM_REAL, 144, 28, 48, True)[0]
assert n_win == 70 and rem_deg == 246 <= 256
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert [M_info[j][1:] for j in range(49, J_MAX + 1)] == [("2D_fp", (1 << 30, 1 << (j - 32))) for j in range(49, J_MAX + 1)]
_c33_0, _c33_1, _ = row_costs_1d(M_info[33][0], M_info[33][2], VDH_CNT, VDH_KM_REAL)
assert _c33_1 > 2 * _c_row_pure(M_info[33][0] // 2, (), VDH_CNT, VDH_KM_REAL) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2 = row_costs_1d(M_info[41][0], M_info[41][2], VDH_CNT, VDH_KM_REAL)
_c48_0, _c48_1, _c48_2 = row_costs_1d(M_info[48][0], M_info[48][2], VDH_CNT, VDH_KM_REAL)
assert _c41_2 > _c41_1 and _c48_2 > _c48_1



c_35 = best_1d_c2n(1 << 35, 1)[0]
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1))[0] + 2 * best_2d_c2n(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1))[:2]
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = Q_BIN[1 + V_C2N:].count("0"), Q_BIN[1 + V_C2N:].count("1")
assert N_BIT0 == 127 and N_BIT1 == 45
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT
ROW_SETUP_ONLINE = 10**13
ROW_E = 10**14
ROW_F = 10**13
ROW_G = 2 * C_NORM + 10**6
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G

# 4. Exact Strict-LIFO TwoEndedArena (Stage C 4*B_N1, Stage D VdH-2025 Alg 2 m1_odft_2d, jm=50, 40*BM_50 outer hybrid)
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM lo:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap, f"OOM hi:{n}: {self.lo_b + self.hi_b} > {self.cap}"
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n):
        k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena(POOL_CAP)
ac.push_lo("G_O1", B_N1); ac.push_hi("G_O2_gr", B_N1); ac.pop_hi("G_O2_gr")
ac.push_hi("c2n", 2 * B_N1); ac.pop_hi("c2n")
ac.push_lo("G_O2", B_N1); ac.push_hi("R_O1", B_N1); ac.push_hi("R_O2", B_N1)
for e, nm in (("hi", "R_O2"), ("hi", "R_O1"), ("lo", "G_O2"), ("lo", "G_O1")):
    (ac.pop_hi if e == "hi" else ac.pop_lo)(nm)
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == 4 * B_N1 == POOL_CAP

M_of = {j: M_info[j][0] for j in range(8, J_MAX + 1)}
def run_stage_d_vdh_arena(jmax, cap=POOL_CAP, keep_2d_full_m1=False, use_2d_odft_reuse=True, full_4row_top=False, pin_out_M_lo=False):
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
        push_o(f"j{j}_M1c", child_c_sz)
        if child_hc_sz: push_o(f"j{j}_M1hc", child_hc_sz)
        samp(); sim(j - 1, opp)
        if is2d and not keep_2d_full_m1:
            push_r(f"j{j}_M1_odft", 8 * BM); push_r(f"j{j}_M1_inner", 8 * BM); samp()
            if child_hc_sz: pop_o(f"j{j}_M1hc")
            pop_o(f"j{j}_M1c")
            push_r(f"j{j}_M1_lead", 128)
            push_o(f"j{j}_PQ_tilde", 4 * h_j * 32)
            push_o(f"j{j}_s4_tmp", ntt_row); samp(); pop_o(f"j{j}_s4_tmp")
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
            if is_root: push_o("out_M_coeff", 4 * (k_j + 1) * 32); samp()
            else: pop_r(f"j{j}_M1_r1"); pop_r(f"j{j}_M1_r0")
        if not is2d:
            max_1d_coef[0] = max(max_1d_coef[0], (own_max[0] + BM - 1) // BM)
    BM_T = 32 * M_of[jmax]
    sim(jmax, "hi", is_root=True)
    if full_4row_top:
        ar.push_hi("out_M_ntt_23", 16 * BM_T)
        opk1 = ar.lo_b + ar.hi_b; ar.pop_lo("out_M_coeff")
        ar.push_lo("out_acc", 8 * BM_T); ar.push_lo("out_in", 4 * BM_T); ar.push_lo("out_row", 4 * BM_T)
        opk2 = ar.lo_b + ar.hi_b
        ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_ntt_23")
    elif pin_out_M_lo:
        ar.push_hi("out_M_odft_23", 8 * BM_T)
        opk1 = ar.lo_b + ar.hi_b
        ar.push_lo("out_acc", 8 * BM_T); ar.push_lo("out_in", 4 * BM_T); ar.push_lo("out_row", 4 * BM_T)
        opk2 = ar.lo_b + ar.hi_b
        ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_odft_23")
        ar.pop_lo("out_M_coeff")
    else:
        ar.push_hi("out_M_odft_23", 8 * BM_T)
        opk1 = ar.lo_b + ar.hi_b; ar.pop_lo("out_M_coeff")
        ar.push_lo("out_acc", 8 * BM_T); ar.push_lo("out_in", 4 * BM_T); ar.push_lo("out_row", 4 * BM_T)
        opk2 = ar.lo_b + ar.hi_b
        ar.pop_lo("out_row"); ar.pop_lo("out_in"); ar.pop_lo("out_acc"); ar.pop_hi("out_M_odft_23")
    ar.pop_hi(f"j{jmax}_M1_r1"); ar.pop_hi(f"j{jmax}_M1_r0")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    out_pk = max(opk1, opk2); dpk[0] = max(dpk[0], out_pk)
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_coef[0]

D_PEAK, D_EV, OUT_PK, SUB_COEF = run_stage_d_vdh_arena(J_MAX, POOL_CAP, False, True, False, False)
assert D_PEAK == 741757757010477056 and D_PEAK <= POOL_CAP and D_EV == 326658 and OUT_PK == 741757757010477056 and SUB_COEF == 24
_oom_full_m1_caught = False
try: run_stage_d_vdh_arena(J_MAX, POOL_CAP, True, True, False, False)
except AssertionError: _oom_full_m1_caught = True
assert _oom_full_m1_caught
_, _, _oom_full48, _ = run_stage_d_vdh_arena(J_MAX, 1 << 68, False, True, True, False)
_, _, _oom_lo48, _ = run_stage_d_vdh_arena(J_MAX, 1 << 68, False, True, False, True)
assert _oom_full48 == 813815351048404992 > POOL_CAP and _oom_lo48 == 813815351048405120 > POOL_CAP
# Aggregate subtree bound (MINOR-1): power-of-2 levels j=9..33 are 24*BM_j + 256 B individually,
# while ring-transition nodes j=34,42 run below 20*BM_j, so aggregate sum <= sum(24*BM_j) + 2 GiB pad!
subtree_pk = sum(SUB_COEF * 32 * M_of[j] for j in range(8, J_BASE + 1)) + (2 << 30)
_exact_own_sum = 25 * 32 * M_of[8]
for _jj in range(9, J_BASE + 1):
    _bmj = 32 * M_of[_jj]; _hj = 1 << (_jj - 2)
    _ch = 8 * 32 * M_of[_jj - 1] if _jj not in (34, 42, 49) else 0
    _ow = 8 * _bmj + 128 + 4 * _hj * 32 + 4 * (_hj + 1) * 32 + _ch + 4 * _bmj
    _exact_own_sum += max(_ow, 24 * _bmj + 256) if _jj <= 33 else _ow
assert _exact_own_sum <= subtree_pk
VCNT = 3 * (1 << 10)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
W231_TBL_BYTES = (1 << 30) * 32
K3_43_257_WORDS = 2 * 3 * 43 * 257
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W231_TBL_BYTES
slab_used = subtree_pk + tile_2d + tile_c + tbl_bytes
SLAB_D = 27610840039424
assert K3_43_257_WORDS * 32 == 2121792 and slab_used == 27610839875680 and slab_used <= SLAB_D and SLAB_D - slab_used < (1 << 20)
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert ROW_B == 7684836565844535574 and ROW_C == 619819714388443516918 and ROW_D == 354421857475437146640 and N_MAX == 981926528429726200278 and FOOTPRINT == 762967184483811328
assert ROW_D_KM6 == 354421857475437146640 and ROW_D_NO_2D_REUSE == 355478233450804949520 and ROW_D_EXACT_MET == 356795832131228534800
getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert format(Decimal(T_CLAIM) + max(Decimal(0), Decimal(M_CLAIM) - Decimal(20)), "f") == NORM_CLAIM
delta_inv = Decimal((1 << 32) * M_DEG * N1 + 2 * M_DEG) / Decimal(P)
assert delta_inv < (Decimal(2) ** -117)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 240) < (1 << 512)
p_succ_lo = Q_BOUND - DELTA_NORM - (Decimal(2) ** -64) - delta_inv - (Decimal(2) ** -55) - (Decimal(2) ** -240)
assert p_succ_lo > Decimal("0.39199") >= Decimal("0.39")

# 5. Kernel Check #1: Fused r3-ob64 (192-pt Good-Thomas 3x64, exact 2,467 ops)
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
    a0, a1, a2 = x192[3*n2], x192[(64 + 3*n2) % 192], x192[(128 + 3*n2) % 192]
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

# 6. Kernel Check #2: Fused center pass ob128m (streamed D_br, exact 3,200 ops, 192 <= 256 regs)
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
y_ref = [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert a == y_ref and (128 * 4 + op_f + op_t) == 2946

# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage, 43 parallel real streams) + 258->516 Reuse
N_c, N_p, N_r, N_h = 258, 516, 12, 43
assert (P * P - 1) % N_p == 0 and (P - 1) % N_r == 0 and (P + 1) % N_h == 0
w_r_p, w_h = prim_root_fp(N_r), prim_root_fp2(N_h)
assert fp2_pow(w_h, P) == fp2_conj(w_h)
zeta_p = fp2_mul((w_r_p, 0), w_h); zeta_c = fp2_mul(zeta_p, zeta_p)
def dft_1d_fp2(poly, N, z):
    out = []
    for k in range(N):
        zk, acc, zp = fp2_pow(z, k), (0, 0), (1, 0)
        for c in poly: acc = fp2_add(acc, ((c*zp[0]) % P, (c*zp[1]) % P)); zp = fp2_mul(zp, zk)
        out.append(acc)
    return out
A_h = [(137 * i * i + 29 * i + 11) % P for i in range(N_c)]
B_h = [(419 * i * i + 53 * i + 7) % P for i in range(N_c)]
spec_c, spec_p, spec_b = dft_1d_fp2(A_h, N_c, zeta_c), dft_1d_fp2(A_h, N_p, zeta_p), dft_1d_fp2(B_h, N_p, zeta_p)
# Verify explicit PFA decomposition: 43 independent real F_p length-12 NTTs (intrinsic cnt=43) -> 12 Hermitian length-43 DFTs
A_pad = A_h + [0] * (N_p - N_c)
real_slices = [[sum(A_pad[(N_h * n_r + N_r * n_h) % N_p] * pow(w_r_p, (N_h * k_r * n_r) % N_r, P) for n_r in range(N_r)) % P for k_r in range(N_r)] for n_h in range(N_h)]
for k in range(N_p):
    k_r, k_h = k % N_r, k % N_h
    acc = (0, 0)
    for n_h in range(N_h):
        wh_e = fp2_pow(w_h, (N_r * k_h * n_h) % N_h)
        acc = fp2_add(acc, ((real_slices[n_h][k_r] * wh_e[0]) % P, (real_slices[n_h][k_r] * wh_e[1]) % P))
    assert acc == spec_p[k]
inv_Nh = pow(N_h, -1, N_r)
for k in range(N_p):
    kc = ((-k) % N_h + N_h * ((((k % N_r) - ((-k) % N_h)) * inv_Nh) % N_r)) % N_p
    assert spec_p[kc] == fp2_conj(spec_p[k])
    if k % N_h == 0: assert spec_p[k][1] == 0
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

# 8. Kernel Check #4: Real-to-Hermitian Rader-257 (M=128, 1.0x storage, cyclic + negacyclic split)
q_r, M_r = 257, 128
assert (P + 1) % q_r == 0 and (P - 1) % (2 * M_r) == 0
w257 = prim_root_fp2(q_r); assert fp2_pow(w257, P) == fp2_conj(w257)
g257 = next(g for g in range(2, q_r) if all(pow(g, (q_r - 1) // f, q_r) != 1 for f in factor_distinct(q_r - 1)))
g257_inv = pow(g257, q_r - 2, q_r)
wp = [fp2_pow(w257, pow(g257, r, q_r)) for r in range(M_r)]
ck, sk = [z[0] for z in wp], [z[1] for z in wp]
def fwd_rader257(vec):
    u = [(vec[pow(g257_inv, j, q_r)] + vec[pow(g257_inv, j + M_r, q_r)]) % P for j in range(M_r)]
    v = [(vec[pow(g257_inv, j, q_r)] - vec[pow(g257_inv, j + M_r, q_r)]) % P for j in range(M_r)]
    A0 = (vec[0] + sum(u)) % P
    Re, Im = [0] * M_r, [0] * M_r
    for i in range(M_r):
        ar, ai = vec[0], 0
        for j in range(M_r):
            idx = i - j
            if idx >= 0: ar = (ar + u[j]*ck[idx]) % P; ai = (ai + v[j]*sk[idx]) % P
            else: ar = (ar + u[j]*ck[idx + M_r]) % P; ai = (ai - v[j]*sk[idx + M_r]) % P
        Re[i], Im[i] = ar, ai
    return A0, Re, Im
def inv_rader257(A0, Re, Im):
    iq_r, out = inv_mod(q_r), [0] * q_r
    out[0] = (A0 + 2 * sum(Re)) * iq_r % P
    for j in range(M_r):
        sr = si = 0
        for i in range(M_r):
            idx = i - j
            if idx >= 0: sr = (sr + Re[i]*ck[idx]) % P; si = (si + Im[i]*sk[idx]) % P
            else: sr = (sr + Re[i]*ck[idx + M_r]) % P; si = (si - Im[i]*sk[idx + M_r]) % P
        sb = (BETA * si) % P
        out[pow(g257_inv, j, q_r)] = (A0 + 2 * (sr - sb)) * iq_r % P
        out[pow(g257_inv, j + M_r, q_r)] = (A0 + 2 * (sr + sb)) * iq_r % P
    return out
ar257 = [(1234567*i*i + 891011*i + 17) % P for i in range(q_r)]
br257 = [(7654321*i*i + 111098*i + 42) % P for i in range(q_r)]
A0, Ar, Ai = fwd_rader257(ar257); B0, Br, Bi = fwd_rader257(br257)
C0 = (A0 * B0) % P
Cr_Ci = [fp2_mul((Ar[i], Ai[i]), (Br[i], Bi[i])) for i in range(M_r)]
c257_got = inv_rader257(C0, [z[0] for z in Cr_Ci], [z[1] for z in Cr_Ci])
c257_ref = [0] * q_r
for i in range(q_r):
    for j in range(q_r): c257_ref[(i + j) % q_r] = (c257_ref[(i + j) % q_r] + ar257[i] * br257[j]) % P
assert c257_got == c257_ref

# 9. Kernel Check #5: Port A 28/32 Pure Power-of-2 V^T D V Truncated FFT (4x4 annihilator + scale in D)
K_t, Lx_t, Mt_t = 14, 32, 28
assert (P - 1) % Lx_t == 0 and Mt_t >= 2 * K_t - 1 and K_t <= Lx_t // 2
w32 = prim_root_fp(Lx_t)
t_ker = {d: (10007*(d + 50)**2 + 313*(d + 50) + 19) % P for d in range(-(K_t - 1), K_t)}
x_in = [(8887*i*i + 1234*i + 77) % P for i in range(K_t)]
y_t_ref = [sum(t_ker[j - i] * x_in[i] for i in range(K_t)) % P for j in range(K_t)]
h_tgt = [t_ker[r - (K_t - 1)] for r in range(2*K_t - 1)] + [0] * (Mt_t - (2*K_t - 1))
dropped = [28, 29, 30, 31]
rhs = [(-sum(h_tgt[r] * pow(w32, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in range(Mt_t))) % P for k in dropped]
mat = [[pow(w32, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in dropped] + [rhs[idx]] for idx, k in enumerate(dropped)]
for col in range(len(dropped)):
    piv = next(r for r in range(col, len(dropped)) if mat[r][col] != 0)
    mat[col], mat[piv] = mat[piv], mat[col]
    iv = inv_mod(mat[col][col]); mat[col] = [(v * iv) % P for v in mat[col]]
    for r in range(len(dropped)):
        if r != col: f = mat[r][col]; mat[r] = [(mat[r][c] - f * mat[col][c]) % P for c in range(len(dropped) + 1)]
c_full = h_tgt + [mat[i][len(dropped)] for i in range(len(dropped))]
inv_Lx_t = inv_mod(Lx_t); D_w = {}
for k in range(Lx_t):
    val = (sum(c_full[r] * pow(w32, (Lx_t - (k*r) % Lx_t) % Lx_t, P) for r in range(Lx_t)) * inv_Lx_t) % P
    if k in dropped: assert val == 0
    else: D_w[k] = val
x_rev = [x_in[K_t - 1 - i] for i in range(K_t)]
Vx_t = {k: sum(x_rev[i] * pow(w32, (k*i) % Lx_t, P) for i in range(K_t)) % P for k in D_w}
y_t_got = [sum(D_w[k] * Vx_t[k] * pow(w32, (k*j) % Lx_t, P) for k in D_w) % P for j in range(K_t)]
assert y_t_got == y_t_ref

# 10. Kernel Check #6: Within-Node 2D 50% m1_in_cached (n2_1=12, n2_2=8, gcd=4=n2_2/2, B=8)
#     + Exact Boundary-Peeled Degree-(n2_2*B) Product + Explicit C1 Negative Counterexample
B2, n2_1t, n2_2t = 8, 12, 8
assert (P - 1) % (2*B2) == 0 and (P - 1) % n2_1t == 0 and (P - 1) % n2_2t == 0 and 2*math.gcd(n2_1t, n2_2t) == n2_2t
w24 = prim_root_fp(24); w_o1, w_o2, w_i2 = pow(w24, 2, P), pow(w24, 3, P), prim_root_fp(2*B2)
assert pow(w_o1, 3, P) == pow(w_o2, 2, P)
def poly_eval_2d(poly, Bs, n2, wo):
    rows = []
    for k in range(n2):
        yk, row, yp = pow(wo, k, P), [0] * Bs, 1
        for blk in range(0, len(poly), Bs):
            for r in range(min(Bs, len(poly) - blk)): row[r] = (row[r] + poly[blk + r] * yp) % P
            yp = (yp * yk) % P
        rows.append(row)
    return rows
def dft_fp(vec, w):
    n = len(vec)
    return [sum(vec[j] * pow(w, (k*j) % n, P) for j in range(n)) % P for k in range(n)]
M1t = [(19*i + 3) % P for i in range(33)]
M2t = [(23*i + 7) % P for i in range(33)]
m1_in1 = [dft_fp(row + [0]*B2, w_i2) for row in poly_eval_2d(M1t, B2, n2_1t, w_o1)]
m1_out2_full = poly_eval_2d(M1t, B2, n2_2t, w_o2)
m1_in2 = [m1_in1[3 * (k // 2)] if k % 2 == 0 else dft_fp(m1_out2_full[k] + [0]*B2, w_i2) for k in range(n2_2t)]
m2_in2 = [dft_fp(row + [0]*B2, w_i2) for row in poly_eval_2d(M2t, B2, n2_2t, w_o2)]
wi_inv, inv_2B2, wo2_inv, inv_n2t = inv_mod(w_i2), inv_mod(2*B2), inv_mod(w_o2), inv_mod(n2_2t)
f_rows = []
for k in range(n2_2t):
    ph = [(m1_in2[k][r] * m2_in2[k][r]) % P for r in range(2*B2)]
    pc = [(v * inv_2B2) % P for v in dft_fp(ph, wi_inv)]
    yk = pow(w_o2, k, P)
    f_rows.append([(pc[r] + pc[r + B2] * yk) % P for r in range(B2)])
C2_cyc = [0] * (n2_2t * B2)
for r in range(B2):
    cc = [(v * inv_n2t) % P for v in dft_fp([f_rows[k][r] for k in range(n2_2t)], wo2_inv)]
    for blk in range(n2_2t): C2_cyc[blk * B2 + r] = cc[blk]
c_top = (M1t[32] * M2t[32]) % P
C2_got = [(C2_cyc[0] - c_top) % P] + C2_cyc[1:] + [c_top]
C2_ref = [0] * (len(M1t) + len(M2t) - 1)
for i in range(len(M1t)):
    for j in range(len(M2t)): C2_ref[i + j] = (C2_ref[i + j] + M1t[i] * M2t[j]) % P
assert C2_got == C2_ref
yk1 = pow(w_o2, 1, P); assert yk1 != 1 and yk1 != P - 1
assert [(m1_in2[1][r] * m2_in2[1][r]) % P for r in range(2*B2)] != dft_fp(f_rows[1] + [0]*B2, w_i2)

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
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])  # deg 12, vanishes on pts_o1
g_toy = [(73*i*i + 19*i + 5) % P for i in range(10)] + [1]   # monic deg 10 (Delta = 2)
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
assert len(q0_toy) == 3 and len(M1_star) == 10
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
assert len(qv_toy) == 4  # strictly < 2^v = 4!
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    lhs = poly_eval_p(R0_ref, y)
    rhs = (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P
    assert lhs == rhs



# 14. Check #7 (MINOR-5 guarded): optional verifier.poseidon parity (skips cleanly if verifier/ absent)
try:
    from verifier.poseidon import digest as _ref_digest_fn
    _has_verifier = True
except ImportError:
    _has_verifier = False
    print("CHECK_7_VERIFIER_PARITY: unavailable (verifier package absent)")
if _has_verifier:
    _d0 = _ref_digest_fn(bytes(64), R)
    _d1 = _ref_digest_fn((1).to_bytes(32, "little") + bytes(32), R)
    assert _d0 != bytes(32) and _d1 != bytes(32) and _d0 != _d1
    print("CHECK_7_VERIFIER_PARITY: OK (verifier.poseidon present)")

_dft_fp = dft_fp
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
# Documented register budgets (k=7 live-tracked above; non-binding kernels have >= 27 spare regs):
#   pow2 113/128 Pass 0 (twist spilled) & seq k=7: 128 + 127 + 1 = 256 <= 256
#   r3-ob64 + e2_til + 2 temps: 192 + 34 + 1 + 2 = 229 <= 256
#   ob128m (streamed D_br + 1 temp): 128 + 63 + 1 + 1 = 193 <= 256
#   Rader-257 strict 2-pass: 128 + 63 + 4 = 195 <= 256; Rader-43: 43 + 42 + 10 = 95 <= 256
#   eval_L_r17 resident bound: 136 + 15 = 151 <= 256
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


# Check #8(g): Explicit ceil_f64_12dp() & full algebraic _OpC metering (ZERO Blindzaehlerli!)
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

print(f"VDH_SENS: km6_ROW_D={ROW_D_KM6:,} no_2d_reuse_ROW_D={ROW_D_NO_2D_REUSE:,} exact_met_ROW_D={ROW_D_EXACT_MET:,}")
print(f"VDH_MET: mm_r={_op_mmr.tot()}<={VDH_MM_R} mm_h={_op_mmh.tot()//2}<={VDH_MM_H} lin={_vlin_ops/_M_OUT:.2f}<={VDH_LIN_C} seq_ob128_regs={_seq_pk}")
print(f"ALL CHECKS PASSED (r=17 VdH-2025): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, D_PEAK={D_PEAK:,}, D_EV={D_EV:,}, OUT_PK={OUT_PK:,}, SUB_COEF={SUB_COEF}, SLAB_USED={slab_used:,}, SLAB_D={SLAB_D:,}, CODE_REGS={CODE_REGS:,}")
```
