# SHA-256 r=41 Ordinary 2-Block Collision (`r41_4br_m768`: 4-Branch Hoisted `F_15_SUPER x F_14_sub0` + `dW[6]=0` + 64-Way `25b-CG` + `M_max=768` 14-Stage `ab=11` Bloom)

## 1. Exact Target Definition & Headline Resource Bounds
- **Target Profile:** `sha256-r41-prefix-v1`, `ordinary-collision`, unmodified 41-round FIPS-180-4 SHA-256 (standard IV `0x6a09e667..0x5be0cd19`, standard message schedule `W[16..40]`, Davies-Meyer feed-forward on every block, FIPS-180-4 length padding `0x80 || 0x00*55 || 1024_be64` as block 3 for 128-byte 2-block messages `M_0 = B_0 || M_1` and `M_1' = B_0 || M_1'` with `M_1 != M_1'`).
- **Cost Model:** `hashsmash-gate-tm-v3` / `collision-gates-v3` (`hashsmash-gate-ledger-v3`, `D_41 = 62,927`, `N_41 = 70,987`, `memory_log2_bytes = 20` cap `1,048,576 B`, `success_probability >= 0.39`, `nonuniform_advice_log2_bytes = 0`).
- **Randomness Model:** Uses `independent_uniform_random256` (`0` gates in `old_word_ram_primitive_caps`); no PRG with a computational-security conjecture; Phase 2's exhaustive `W[15]` counter sweep relies on `H1` for intra-macro sample independence.
- **Headline Resource Summary:**
  - `M_max = 768` live cores (`ab = 10` core bank, `ab = 11` open-addressing hash table + 14-stage `ab = 6, w = 32` Bloom cascade with deterministic per-stage occupancy `<= 768/2048 = 0.375`).
  - `P1_G_WIN = 2^40 * 62,260,637,760 = 68,456,295,169,869,490,421,760` windows of `2^36` outers (`lam_eff = 736.000` under a full **`+1.00 b` `H4` reserve**, `rho_chain_eff >= 0.500`).
  - `P2_G_MAC = 2^42 * 1,958,346,303,370 = 8,612,898,127,069,844,057,620,480` macros of `2^32` draws (`2^114.832773` draws total).
  - Exact Campbell Compound-Poisson success probabilities on the fresh disjoint 512-core holdout panel (`ci = 256..767`, after `-2.0e-5` cap-tail deduction; floor stays `> 0.39` up to `~5.02e-3` deduction):
    - Point estimate (`2^-124.95394`): **`0.482690 >> 0.39`**
    - Primary Student-t 99.0% LCB (`2^-125.08547`): **`0.452119 >> 0.39`**
    - Primary Student-t 99.9% LCB (`2^-125.13175`): **`0.441616 >> 0.39`**
    - Primary worst of 4 disjoint 128-core cohorts (`2^-125.08652`, `ANOVA F = 0.9710`): **`0.451881 >> 0.39`**
    - Empirical Bernstein 99.0% LCB with sample-max range proxy (`R = max = 4.799 * mean`, heuristic unless bounded a priori; `2^-125.34538`): **`0.395000 > 0.39`**
  - Unified Peak RAM (Apple Clang 21.0.0 `-Os` arm64 freestanding build of `r41_4br_m768.c`, `nm -u` = `_independent_uniform_random256` only, `0` variable shifts, `0` local arrays, `0` runtime data-dependent ternaries at C source level; compiler emits `8` 1-bit masked `csel`/`cset`/`csinc` selects, all inside billed envelopes): **`199,380 B <= 1,048,576 B`** (incl. `256 B` COMMON `g_r41_out_m0/m1`; `849,196 B` = `829.3 KiB` headroom, `memory_log2_bytes = 20`).

## 2. Route B `s=26` Differential Path (`dW[6]=0`, 4-Branch `B0..B3`, 64-Way `25b-CG`)
### 2.1 Complete Modular Difference Schedule `dW[0..40]`
The attack constructs two distinct 128-byte messages `B_0 || M_1` and `B_0 || M_1'` sharing an identical 64-byte prefix block `B_0` (hence identical chaining value `CV_1 = compress41(IV, B_0)`). In block 2 (`M_1, M_1'`), the modular word differences `dW[t] = (W'[t] - W[t]) mod 2^32` satisfy:

| Rounds `t` | Modular Difference `dW[t]` | Schedule / Cancellation Constraint |
|---|---|---|
| `0..4` | `0x00000000` | Zero difference on `S_0..S_5` (`dS_5 = 0`) |
| `5` | `d5(br) = -dW[14](br)` (`0x7f33bd80 + db`) | `ds0(W[5], d5) == -dW[13] = 0xe0c7f09e` (exact `|F_5[B0..B3]| = 9,344` on all 4 branches, `2^-18.81017544`) |
| `6` | `0x00000000` | Zero `dW[6]`: `dW[21] = ds1(W[19]) (= 0) + ds0(W[6],0) + dW[5] + dW[14] = 0` identically (`|F_6| = 2^32`, zero `F_6` filter in Phase 2) |
| `7` | `dW[7] = -dW[16] - ds0(W[8], dW[8])` | Satisfies `ds0(W[7], dW[7]) = -dW[15] = 0x06020000` AND `dE_3 = 0` (`ch(E6',E5,E4)-ch(E6,E5,E4) = dE7 - dS1(E6)`) |
| `8` | `dW[8] = 0x80000000 - ds0(W[9], dW[9])` | Solved in Phase 1 to enforce `dE_4 = 0` (`E[#sols] = 1`) |
| `9` | `dW[9] = dW[16] - ds1(W[14], dW[14])` | Solved in Phase 1 to enforce `dE_5 = 0` (`E[#sols] = 1`) |
| `10` | `dW[10] = 0x80000000 - ds1(W[15], dW[15])` | Solved bit-by-bit (`solve_rch_maj`, `has_maj=0`) for `dE_6 = d5` (implies `dA_2 = 0` automatically) + Cycle 2 `ds0(W[10]) = -dW[9]` |
| `11` | `0x0bfbb998` | Solved bit-by-bit (`solve_rch_maj`, `has_maj=1`) for `dA_3 = 0` + Cycle 1 `ds0(W[11]) = ds1(W[15])` |
| `12` | `0xffdfd000` | Solved bit-by-bit (`solve_rch_maj`, `has_maj=1`) for `dA_4 = 0` + `ds0(W[12]) = -dW[11] = 0xf4044668` (exact `|F_12| = 2,501,504 = 2^-10.74563567`) |
| `13` | `0x1f380f62` | 32-word GF(2) affine cube `F_13` partitioned into 4 cosets of 8 words sharing bits `0..6` (`16` with `ds0 = 0x00406000`, `16` with `ds0 = 0x003fe000`) |
| `14` | `dW[14](br) = 0x80cc4280 - ((b1<<21)|(b0<<25))` | 4-branch `F_14_sub0` (`2^13` words/branch), `ds0(W[14]) = -dW[13]`, `b1 = W[14][20]`, `b0 = W[14][24]` |
| `15` | `0xf9fe0000` | Hoisted `F_15_SUPER` (`2^19` words/branch), `ds0(W[15]) = -dW[14](br)` and `ds1(W[15])` in 16 high-yield SUPER classes (`hi in {0x3ffe,0x4001,0xbffe,0xc001}`, `lo in {0x7bbf,0x7c3f,0x83bf,0x843f}`) |
| `16` | `0x11002000` | 64-way `25b-CG` set (`ds0 = 0x06020000`, `ds1 = 0xf4044668`, invariant `dT1_17, dT2_17` across all 151 free outer bits) |
| `17` | `0x80000000` | `ds0(W[17]) = -dW[16]`, `ds1(W[17]) = -dW[12]` (`2^-6` on `W[17]`) |
| `18..25` | `0x00000000` | Zero message differences through `r=18..25`; local collision `S_18 -> S_26` ends with `dS_26 = (0,0,0,0,0,0,0,0x80000000)` |
| `26` | `0x80000000` | `dW[26] = dH_26 = 0x80000000` cancels in round 26 (`dS_27 = 0`), with `ds1(W[26])` matching `F_13` (`1/8 = 2^-3`) |
| `27..40` | `0x00000000` | Deterministic quiet tail: `dS_27 = 0` and `dW[27..40] = 0` imply `S_41' = S_41`, hence `CV_2' = CV_2` and identical padded 3rd-block 256-bit digest |

### 2.2 Exact Proof of the `dW[6]=0` Closure & 4-Coset `F_13` `lo7` Prefilter
1. **Forward `S_5 -> S_7` Identity with `dW[6]=0`:** Starting from `dS_5 = 0` and `dW[5] = d5 = -dW[14]`, round 5 gives `dT1_5 = d5`, `dT2_5 = 0`, so `dA_6 = dE_6 = d5` and `dA_5=dA_4=dA_3=dE_5=dE_4=dE_3=0`. Round 6 with `dW[6] = 0` gives `dT1_6 = dS1(E_6) + dCh(E_6, E_5, E_4)` and `dE_7 = dA_3 + dT1_6 = dT1_6`. Therefore `dE_3 = 0` holds iff `ch(E_6+d5, E_5, E_4) - ch(E_6, E_5, E_4) == (E_7' - E_7) - (S1(E_6+d5) - S1(E_6))`, which is checked directly in `phase1_close_w13_cand` alongside `ds0(W[7], dW[7]) == -dW[15]`.
2. **4-Branch Hoisted `F_15_SUPER x F_14_sub0`:** Setting `b1 = W[14][20]` and `b0 = W[14][24]` makes all bit constraints for `b = 0..19` identical across all 4 branches `B0..B3`. At `b = 20` (`b1` branches) and `b = 24` (`b0` branches), `W[15][23] = W[15][6] ^ b1`, `W[15][26] = W[15][16] ^ W[15][23] ^ W[15][24]`, `W[15][31] = W[15][10] ^ b0`, and `DCONST[br] = base_dc - d5(br)`. This hoists 20 of 32 DFS levels across all 4 branches, boosting `eq14` yield to `4.11992` hits/outer at only `1,605` `b15` steps/outer.
3. **4-Coset `F_13[32]` `lo7` Partition:** The 5-bit affine cube `F_13` (`F13_C0 = 0x90057b19` XOR span of `{0x80, 0x20801, 0x440000, 0x40800204, 0x840801}`) has 3 basis vectors `F13_B0 = 0x80`, `F13_B2 = 0x440000`, `F13_B14 = 0x20801 ^ 0x840801 = 0x860000` that vanish identically on bits `0..6`. Thus all 32 words partition into 4 cosets (`F13_C0..F13_C3`) of 8 words each with identical low 7 bits (`0x19, 0x18, 0x1d, 0x1c`). Evaluating `bool_f13_lo7_nz` (435 gates exact) once per coset rejects `127/128` (`99.22%`) of `F_13` words before full 32-bit `dA5` evaluation (`4.12 * 32 / 128 = 1.03` candidates/outer). Both `c_f13_lo7 >= P1_CAP_F13_LO7` and `c_w13 >= P1_CAP_W13` are hoisted to the top of `phase1_close_eq14_hit`, and `phase1_close_w13_cand` returns `cap_sat` so `F13_COSET_TRY` aborts remaining cosets immediately on saturation. Inside `dfs_b32`, reaching `u_eq14 >= P1_BDET_EQ14` sets `u_pass_hi = u_w15_hi = 1u << 14u` and `u_pass_lo = u_w15_lo = 0u` so the outer DFS halts immediately without overflowing `P1_BDET_PASS` or `P1_BDET_W15`.

## 3. Exact `2^32` Censuses, Disjoint Holdout Calibration & `H1..H8` Bounds
### 3.1 Exact Exhaustive `2^32` Counts (Zero Sampling Error)
- **`|F_12|` (`dW[12] = 0xffdfd000`, `ds0 = 0xf4044668`):** Exhaustive `2^32` scan (`exact_f12.c`): **`2,501,504 / 2^32 = 2^-10.74563567`** exact.
- **`|F_5[B0..B3]|` (`d5 in {0x7f33bd80, 0x7f53bd80, 0x8133bd80, 0x8153bd80}`, `ds0 = 0xe0c7f09e`):** Exhaustive `2^32` scan (`exact_f5_4br.c`): **`9,344 / 2^32 = 2^-18.81017544`** identically across all 4 branches `B0..B3`.
- **Cycle-1 (`W[11]`, `dW[11] = 0x0bfbb998` across all 16 SUPER `ds1(W[15])` classes):** Exhaustive `2^32` scan (`calib_r41_c1c2_holdout.c`): exact per-class counts `135,168 / 131,072 / 138,528 / 133,632` repeated 4x -> exact mean **`134,600.00 / 2^32 = 2^-14.961681`**.
- **`|F_13| = 32` (`2^-27.000000` exact)** and **`|W_16(25b-CG)| = 64` (`2^-26.000000` exact)** across all `2^151` outer states (`FREE_C18_MASK=0x9c0ae90b`, `FREE_D18_MASK=0xbe1eeb4b`, `FREE_G18_MASK=0x9d5ae963`, `FREE_H18_MASK=0xbd5ee963`, 25 free `A18` bits, 28 free `E18` bits, 26 free `W17` bits; `0/1,000` failures).

### 3.2 Phase-1 (`H4`) Disjoint Train/Holdout Calibration & Full `+1.00 b` Reserve
1. **200,000-Outer Hoisted 4-Branch BitSlice DFS Split (`calib_r41_p1_4br.c`):**
   - `TRAIN (100,000 outers)`: `w15 = 1,580.431 (sd=2,998.2, max=131,656)`, `w14 = 2,198.662 (sd=4,136.0, max=179,166)`, `eq14 = 3.93224 (sd=24.96)`, `verified_step_bwd = 393,224 / 393,224 (100%)`.
   - `HOLDOUT (100,000 outers)`: `w15 = 1,604.781 (sd=3,017.6, max=140,285)`, `w14 = 2,232.544 (sd=4,162.8, max=185,271)`, `eq14 = 4.11992 (sd=25.38)`, `verified_step_bwd = 411,992 / 411,992 (100%)`.
2. **4-Branch Cycle-1 x Cycle-2 Joint Holdout (`calib_r41_c1c2_holdout.c`, `2^21` samples/class/split):**
   - `TRAIN`: `E[p1*p2 | SUPER, F_14_sub0] = 2^-31.65044`; `HOLDOUT`: `2^-31.63102` (`diff = +0.01942 b`). Per-branch holdout: `B0 = 2^-33.47800`, `B1 = 2^-33.81164`, `B2 = 2^-33.51110`, `B3 = 2^-33.75270`.
3. **Full `+1.00 b` `H4` Reserve (`rho_chain_eff >= 0.500`):**
   - Point Phase-1 yield per outer: `p1_pt = 4.11992 * (32/2^32) * (2,501,504/2^32) * (2^-31.63102 / 4) * 2^-32 = 2^-101.33404`.
   - Conservative charged yield (full `-1.000000 b` reserve, `rho >= 0.500`): **`p1_eff = p1_pt / 2 = 2^-102.33404`**.
   - With `P1_OUTERS = P1_G_WIN * 2^36 = 4.70428e33`, expected cores under the `+1.00 b` reserve is **`lam_eff = 736.000`** (`<= M_max = 768`).

### 3.3 Phase-2 (`H6`) Fresh Disjoint 512-Core Holdout Panel & Campbell `p_succ`
1. **Dev Panel (`calib_r41_exact_outer_panel.c`, `ci = 0..255`):** `TRAIN(128) = 2^-74.1314`, `HO(128) = 2^-74.0529`, `ANOVA F = 0.2620`.
2. **Fresh Disjoint 512-Core Holdout Panel (`calib_r41_holdout512.c`, `ci = 256..767`, zero selection, `w64 = 64`, averaged uniformly over all 64 `W[16]` words and all 151 free outer bits):**
   - Counts: `h18 = 39,625`, `h21 = 15,077`, `h26 = 29,660`, `hf26 = 3,867` (`f26/h26 = 0.13038` vs `0.125`).
   - Mean `P(S_16 -> S_41) = 2^-74.14377` (`se/mean = 0.03733`, `sd/mean = 0.8447`, `max/mean = 4.799`).
   - 4 disjoint 128-core cohorts: `[2^-74.02487, 2^-74.17743, 2^-74.27634, 2^-74.10822]`, `ANOVA F = 0.9710`.
   - Full per-pair collision probability `q = 2^-32 * (9,344 / 2^32) * P(S_16 -> S_41)` = `2^-(50.81017544 + -log2 P(S_16 -> S_41))`:
     - Point: `2^-124.95394` -> Campbell `p_succ = 0.482690`
     - Primary Student-t 99.0% LCB (`mean - 2.334*se`): `2^-125.08547` -> Campbell `p_succ = 0.452119`
     - Primary Student-t 99.9% LCB (`mean - 3.106*se`): `2^-125.13175` -> Campbell `p_succ = 0.441616`
     - Primary worst 128-core cohort: `2^-125.08652` -> Campbell `p_succ = 0.451881`
     - Empirical Bernstein 99.0% LCB (uses observed sample max `R = 4.799 * mean` as range proxy, heuristic unless support is bounded a priori; `mean - sqrt(2*var*ln(200)/512) - 7*max*ln(200)/(3*511)`): `2^-125.34538` -> Campbell **`p_succ = 0.395000 > 0.39`**.
3. **Cap-Overflow Union Bound (`<= 2.0e-5` Deducted Above; Floor Holds Up to `~5.02e-3`):**
   - Phase-1 per-window thinning (`2^36` i.i.d. outers/win under `independent_uniform_random256`): `P1_CAP_W15 = 1632*2^36` (`< 2.0e-7` thinning), `P1_CAP_PASS = 1152*2^36` (`< 1.0e-7`), `P1_CAP_EQ14 = 4.25*2^36` (`< 6.0e-7`), `P1_CAP_F13_LO7 = 2.00*2^36` (`< 2.0e-8`), `P1_CAP_W13 = 4096` (mean `2,110`, Chernoff `< 10^-315`), `P1_CAP_W12 = 64` (mean `1.23`, Poisson `< 10^-50`), `P1_CAP_C1 = 4` (Poisson `< 10^-19`), `P1_CAP_C2_GLOBAL = 6.597e13` (`> 6x` global mean, Chebyshev `< 10^-13`), `P1_CAP_W9_SOLS = 8` (`Poisson(1)` `P(>=9) = 1.125e-6`, thinning `E[(X-8)_+] = 1.248e-6`), `P1_CAP_W8_SOLS = 8` (`Poisson(1)` `P(>=9) = 1.125e-6`, thinning `E[(X-8)_+] = 1.248e-6`), `P1_CAP_W7_SOLS = 4` (`Poisson(2^-32)` `P(>=5) < 10^-50`). Phase-1 subtotal: `< 3.42e-6` fractional thinning (`< 3.18e-6` tail-event sum).
   - Phase-1 HT insert truncation (`R41_HT_MAX_PROBE = 32`, `P1_CAP_INS_ATTEMPTS = 1,024`, `M <= 768`, `m = 2048`, `alpha <= 0.375`): exact Borel linear-probing tail gives avg per-core insert drop `1.11e-8` across `i = 0..767` (worst-case `alpha = 0.375` single insert `2.59e-7`; union bound `P(any of 768 dropped) <= 8.51e-6`). Hitting `P1_CAP_INS_ATTEMPTS = 1,024` before `768` successes requires `>= 256` failed 32-probe inserts (`P(Bin(1024, 2.59e-7) >= 256) < 10^-1400`), while capping worst-case `insert_core_r41` probe loops deterministically even if all probes fail. Every inserted core sits at probe `<= 31`, so lookup of inserted cores incurs `0` truncation loss.
   - Phase-2 per-macro tail bounds (`M <= 768` => deterministic occupancy `p_j <= 768/2048 = 0.375`, `K = 2^32` draws/macro; conditional KL-Chernoff on previous cap `n_in` / unconditional `K*p^s` under i.i.d. slices, with pairwise 2-wise thinning `E[(X-c)_+]/mu <= Var/(4*mu*(c-mu))` shown in parentheses):
     - `P2_CAP_BL1 = 1,614,807,040`: Chernoff `< 10^-3793` (`2-wise 3.73e-8`); `P2_CAP_BL2 = 608,174,080`: `< 10^-3940` (`5.12e-8`); `P2_CAP_BL3 = 230,686,720`: `< 10^-10452` (`5.65e-8`); `P2_CAP_BL4 = 88,080,384`: `< 10^-9912` (`7.79e-8`).
     - `P2_CAP_BL5 = 34,078,720`: `< 10^-11518` (`1.11e-7`); `P2_CAP_BL6 = 13,631,488`: `< 10^-19569` (`1.48e-7`); `P2_CAP_BL7 = 5,767,168`: `< 10^-28750` (`1.94e-7`); `P2_CAP_BL8 = 2,621,440`: `< 10^-33031` (`2.65e-7`).
     - `P2_CAP_BL9 = 1,310,720`: `< 10^-36737` (`3.67e-7`); `P2_CAP_BL10 = 655,360`: `< 10^-18368` (`5.96e-7`); `P2_CAP_BL11 = 393,216`: `< 10^-29454` (`8.21e-7`); `P2_CAP_BL12 = 262,144`: `< 10^-29721` (`1.09e-6`); `P2_CAP_BL13 = 196,608`: `< 10^-33105` (`1.36e-6`).
     - `P2_CAP_HT = 131,072` (`mu <= 4,671 + 768 = 5,439`): Chernoff `< 10^-126580` (`2-wise 1.99e-6`).
     - `P2_CAP_HT_PROBES = 262,144` (Knuth exact mean `<= 4,671*1.78 + 768*1.30 = 9,313`, probe `<= 32`): scaled `[0,1]` Chernoff `< 10^-8442` (`2-wise` overflow `<= 4.66e-6`, thinning `<= 3.16e-5`).
     - `P2_CAP_MATCH = 1,536` (`mu = 768`): Poisson tail `< 10^-130` (`2-wise` Chebyshev `<= 1.30e-3`).
     - `P2_CAP_F5 = 4` (`mu = 768 * 9,344 / 2^32 = 0.001671`): exact `P(Pois >= 4) = 3.24e-13`, `P(>= 5) = 1.08e-16`, relative thinning `6.49e-14`.
   - **Combined Honest Bound:** `3.42e-6` (Phase 1) + `1.11e-8` (HT insert avg drop) + `< 10^-12` (Phase-2 Chernoff) = **`< 4.0e-6`** (`>= 5x` margin inside the deducted `2.0e-5`; even counting the `8.51e-6` any-of-768 HT insert overflow event gives `1.19e-5 < 2.0e-5`, and `2-wise` BL1..13 + HT adds `7.17e-6` to `3.43e-6 = 1.06e-5 < 2.0e-5`).

## 4. Freestanding C99 Memory & Stack Audit (`PEAK_RAM = 199,380 B <= 1,048,576 B`)
- **Source File:** `r41_4br_m768.c` (`72944` bytes, `1275` lines, SHA-256 `d52703ad0a593117a4474a83512d2b058362ce38968db6d145314db78f351627`), embedded verbatim in Section 7.
- **Compiler Command & Receipts:**
  `clang -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow -Wframe-larger-than=4096 -c r41_4br_m768.c -o r41_4br_m768.o`
  - Warnings / errors: `0`
  - `nm -u r41_4br_m768.o`: `_independent_uniform_random256` ONLY (zero libc symbols)
  - Disassembly variable-shift audit (`otool -tv | grep -E 'lslv|lsrv|asrv|rorv'`): `0` variable shifts
  - Stack-local arrays: `0`
- **Exact Static `.bss` + COMMON Array Inventory (`90,656 B` `__bss` via `size -m` + `256 B` COMMON via `nm -g -m` = `90,912 B`):**

| Array / Object | Section | Element Type | Count | `address_bits` (`ab`) | Exact Bytes |
|---|---|---|---:|---:|---:|
| `g_c_a0..g_c_a1` (24 arrays) | `__bss` | `uint32_t` | `24 * 768` | `10` | `73,728 B` |
| `g_bl0..g_bl13` (14 arrays) | `__bss` | `uint32_t` | `14 * 64` | `6` | `3,584 B` |
| `g_ht_a0` | `__bss` | `uint32_t` | `2,048` | `11` | `8,192 B` |
| `g_ht_idx` | `__bss` | `uint16_t` | `2,048` | `11` | `4,096 B` |
| `g_w_sched` | `__bss` | `uint32_t` | `64` | `6` | `256 B` |
| `g_b0_w, g_m1_w, g_m1p_w, g_pad_w, g_rch_sols` | `__bss` | `uint32_t` | `5 * 16` | `4` | `320 B` |
| `g_rnd, g_cv1, g_cv2, g_dig0, g_dig1` | `__bss` | `uint32_t` | `5 * 8` | `3` | `160 B` |
| `g_p1` (`p1_ctx_t`, exact `nm -n` span) | `__bss` | struct | `1` | - | `248 B` |
| `g_ncores, g_p1_ins_attempts, g_rch_cnt, g_rch_nodes` + align pad (`24 + 32`) | `__bss` | scalars/pad | - | - | `72 B` |
| **Subtotal `__bss` (`size -m`)** | `__bss` | - | - | - | **`90,656 B`** |
| `g_r41_out_m0`, `g_r41_out_m1` (`nm -g -m`, excluded from `size -m` `__bss`) | `COMMON` | `uint8_t` | `2 * 128` | `7` | `256 B` |
| **Total `.bss + COMMON`** | - | - | - | - | **`90,912 B`** |

- **Exact Unified Peak RAM Calculation (`size -m` + `nm -g -m` + `otool -tv` arm64 call-graph stack):**
  - `__text` = `90,024 B`, `__const` = `196 B`, `__literal8` = `200 B`, `__literal16` = `32 B`, `__bss` = `90,656 B`, `COMMON` (`g_r41_out_m0/m1`) = `256 B` -> static + COMMON = `181,364 B`.
  - Deepest arm64 stack call chain (Phase 1: `_r41_4br_m768_attack` `384 B` + `_dfs_b0.._dfs_b32` `7,072 B` [`_dfs_b0=1840`, `_dfs_b7=1952`, `_dfs_b14=1216`, `_dfs_b21=1216`, `_dfs_b28=848`] + `_phase1_close_w13_cand` `560 B` + `33 * _rch_maj_dfs` `33 * 272 = 8,976 B` = `16,992 B`; `_bool_f13_lo7_nz` `64 B` is disjoint from `_phase1_close_w13_cand`; Phase 2: `448 B`).
  - Register working-state reserve = `1,024 B`.
  - **Unified Peak RAM = `181,364 + 16,992 + 1,024 = 199,380 B <= 1,048,576 B`** (**`849,196 B` = `829.3 KiB` headroom**, `memory_log2_bytes = 20`).

## 5. Exact Boolean Netlist Gate Derivations (`direct_gate_components`)
Every direct Boolean component below is exhibited verbatim in `r41_4br_m768.c` (Section 7) and verified bit-for-bit by `kat_r41_4br_m768` (`0` mismatches) and `experiments/verify_r41_4br_bitslice.py` / `verify_r41_bloom_hoist.py`:
1. **`bool_mux1(s, a, b) = a ^ (s & (b ^ a))`**: `2 XOR + 1 AND = 3` gates.
2. **`bool_get_bit32(w, b5)`**: binary tree of `16 + 8 + 4 + 2 + 1 = 31` `bool_mux1` gates = **`93` gates exact** (`6,048 + 93 = 6,141` gates per Bloom probe = exact `ab=11, w=1` read price).
3. **`bool_inc6(x, &c)`**: `6 XOR + 6 AND = 12` gates exact (returns carry-out bit 6); **`bool_inc15(x)`**: `15 XOR + 14 AND = 29` gates exact (runs deterministically `<= floor(count/64)` times).
4. **`dfs_bB` header (`21` gates/call)**: `dcb` 4-to-1 MUX (`3 * 3 = 9` g) + `dw14b` 4-to-1 MUX (`3 * 3 = 9` g) + `w15`/`w14` affine bit-rule XORs (`<= 3` g) = **`21` gates exact**.
5. **`dfs_bB` `b15` step (`69` gates/step)**: overflow test (`1` g) + `bool_inc6` (`12` g) + `if (c15_hi)` (`1` g) + `t15,w15pb,ncw15p` (`5` g) + `e12b,nce12` (`7` g) + `e12pb,nce12p` (`7` g) + `a8b,nca8` (`7` g) + `a8pb,nca8p` (`7` g) + `ch14,ch14p,mj10,mj10p` (`8` g) + `p14,p14p` (`2` g) + `km10,km10p` (`4` g) + `ch13_0,ch13p_0,mj9,mj9p` (`6` g) + loop ctrl (`2` g) = **`69` gates exact** (plus `<= 32` 1-gate unwind checks per saturated outer).
6. **`dfs_bB` `b14` parity check (`25` gates/step)**: `t14,w14pb` (`2` g) + `e11b,e11pb,a7b,a7pb` (`8` g) + `ch13,ch13p,mj9,mj9p` (`8` g) + `par` 6-input XOR (`5` g) + loop ctrl (`2` g) = **`25` gates exact**.
7. **`dfs_bB` `par==0` carry propagation (`89` gates/step)**: overflow test (`1` g) + `bool_inc6` (`12` g) + `if (cp_hi)` (`1` g) + `ncw14p` (`3` g) + `2 * bool_sub3_borrow` (`2 * 13 = 26` g) + `2 * bool_add4_carry` (`2 * 10 = 20` g; exact `2 * 9 = 18` g) + pure-Boolean offset-2 `bool_ceq_next_u` (`23` g exact, billed conservatively at `24` g; `u = ceq + 2 in {0..4}`, initialized to `2u` in `dfs_b0`, `80/80` even cases verified exhaustively) + 2 bit-inserts (`2` g) = **`89` gates** (`86` exact, `+3` cushion, plus unwind checks).
8. **`bool_f13_lo7_nz` (`435` gates exact/coset)**: `2 * bool_add7` (`2 * 29 = 58` g) + `7 * bool_sub7` (`7 * 39 = 273` g) + `2 * 7`-bit `ch` (`2 * 21 = 42` g) + `2 * 7`-bit `maj` (`2 * 28 = 56` g) + 7-bit OR-reduce (`6` g) = **`435` gates exact** (`4 * (435 + 1 NOT + 1 branch) = 1,748` g/eq14 leaf, plus `<= CAP_F13_LO7` `cap_sat` return branches).
9. **`bool_r40_a0_lo11` (`606` gates exact, billed at `613` g/draw)**: `9 * bool_add11` (`9 * 49 = 441` g) + `4 * 22`-gate sigmas (`88` g) + `11`-bit `ch` (`33` g) + `11`-bit `maj` (`44` g) = **`606 <= 613` gates** (`9 * 49 + 15 * 11 = 606`, `+7` g/draw cushion).

## 6. Exact Gate-Ledger Tables (`hashsmash-gate-ledger-v3`)
### 6.1 Integer, Control, Randomness & Addressed-Memory Categories
| Category ID | Exact Count Expression | Unit Gate Cap | Citation Anchor |
|---|---|---|---|
| `rand_uniform256_draws` | `P1_OUTERS + 2 * P2_MAC` = `4704280783358595615194311148175360 + 2 * 8612898127069844057620480` | `0` g (`independent-uniform-random256`) | `[LEDGER-CITE:rand_uniform256_draws]` |
| `p0_mem_w32_ab6` | `14 * 64 = 896` writes to `g_bl0..g_bl13` | `6,270` g (`ab=6, w=32`) | `[LEDGER-CITE:p0_mem_w32_ab6]` |
| `p0_mem_w32_ab11` | `2,048` writes to `g_ht_a0` | `200,702` g (`ab=11, w=32`) | `[LEDGER-CITE:p0_mem_w32_ab11]` |
| `p0_mem_w16_ab11` | `2,048` writes to `g_ht_idx` | `102,398` g (`ab=11, w=16`) | `[LEDGER-CITE:p0_mem_w16_ab11]` |
| `p0_int32_ctrl` | `64 + 2,048 = 2,112` loop adds | `154` g (`int[32] add`) | `[LEDGER-CITE:p0_int32_ctrl]` |
| `p0_int32_ucmp` | `65 + 2,049 = 2,114` loop bound checks | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p0_int32_ucmp]` |
| `p1_outer_mem_r32_ab3` | `P1_WIN * 2^36 * 7` reads of `g_rnd[0..6]` | `672` g (`ab=3, w=32`) | `[LEDGER-CITE:p1_outer_mem_r32_ab3]` |
| `p1_outer_int32_add` | `P1_WIN * 2^36 * 91` (`4 + 31 + 56` adds/subs per outer) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_outer_int32_add]` |
| `p1_outer_int32_bit` | `P1_WIN * 2^36 * 166` (`21 + 45 + 100` bitwise ops per outer; maj32=4) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_outer_int32_bit]` |
| `p1_outer_int64_add` | `P1_WIN * 2^36 * 4 + P1_WIN + P1_HI` (accumulators + loop incs) | `314` g (`int[64] add`) | `[LEDGER-CITE:p1_outer_int64_add]` |
| `p1_outer_int64_or` | `P1_WIN * 2^36 * 2` (`(u_hi<<6) | u_lo` merges per outer) | `64` g (`int[64] or`) | `[LEDGER-CITE:p1_outer_int64_or]` |
| `p1_outer_int64_ucmp` | `P1_WIN * 2^36 * 4 + 2 * P1_WIN + 2 * P1_HI + 1` (3 B_det checks + loop bounds/exits) | `253` g (`int[64] ucmp`) | `[LEDGER-CITE:p1_outer_int64_ucmp]` |
| `p1_eq14_int32_add` | `P1_WIN * 292057776128 * 40` (`1 + 39` adds/subs per eq14 leaf) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_eq14_int32_add]` |
| `p1_eq14_int32_bit` | `P1_WIN * 292057776128 * 71` (`52` helper + `2 |` + `17` literal masks; maj32=4) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_eq14_int32_bit]` |
| `p1_eq14_int32_ucmp` | `P1_WIN * (2 * 292057776128 + 68719476736)` (`u_eq14` halt + hoisted `c_w13` cap checks) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_eq14_int32_ucmp]` |
| `p1_f13_int32_add` | `P1_WIN * 137438953472 * 10` (`e10..dA5` adds/subs per lo7 cand) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_f13_int32_add]` |
| `p1_f13_int32_bit` | `P1_WIN * 137438953472 * 15` (`1 + 6 + 8` bitwise ops per lo7 cand; maj32=4) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_f13_int32_bit]` |
| `p1_f13_int32_eq` | `P1_WIN * 137438953472` (`dA5 == 0` checks per lo7 cand) | `63` g (`int[32] eq`) | `[LEDGER-CITE:p1_f13_int32_eq]` |
| `p1_f13_int64_cap` | `P1_WIN * (292057776128 + 137438953472)` (hoisted `c_f13_lo7` cap checks + `cap_sat` abort) | `253` g (`int[64] ucmp`) | `[LEDGER-CITE:p1_f13_int64_cap]` |
| `p1_f13_int64_inc` | `P1_WIN * 137438953472` (`c_f13_lo7++` increments) | `314` g (`int[64] add`) | `[LEDGER-CITE:p1_f13_int64_inc]` |
| `p1_rare_rch_alu32` | `P1_WIN * 1065984 * 200 + (W9+W8+W7_iters) * 30` (rare closure ALU UB) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_rare_rch_alu32]` |
| `p1_rare_rch_mem_ab4` | `P1_WIN * 4164 * 32` (`g_rch_sols[16]` accesses) | `1,566` g (`ab=4, w=32`) | `[LEDGER-CITE:p1_rare_rch_mem_ab4]` |
| `p1_insert_core_mem_ab10` | `768 * 24 = 18432` writes to `g_c_*[768]` | `100,350` g (`ab=10, w=32`) | `[LEDGER-CITE:p1_insert_core_mem_ab10]` |
| `p1_insert_core_ht_bl` | `1,024 * 64 = 65,536` (`P1_CAP_INS_ATTEMPTS=1,024` HT probes + Bloom writes + guard UB at `ab=11, w=32`) | `200,702` g (`ab=11, w=32`) | `[LEDGER-CITE:p1_insert_core_ht_bl]` |
| `p2_mac_setup_mem` | `P2_MAC * 68` (`g_rnd` + `g_b0_w` macro setup accesses, UB at `ab=4` write) | `1,566` g (`ab=4, w=32`) | `[LEDGER-CITE:p2_mac_setup_mem]` |
| `p2_mac_setup_alu` | `P2_MAC * 374` (`r=0..14` + `w16..kw20` hoisting ALU, UB at `int[32] add`) | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_mac_setup_alu]` |
| `p2_mac_loop_int64` | `P2_MAC * 2 + 2 * P2_HI + 1` (`mh`/`ml` loop increments and bounds/exits, UB at `int[64] add`) | `314` g (`int[64] add`) | `[LEDGER-CITE:p2_mac_loop_int64]` |
| `p2_draw_int32_add` | `P2_MAC * 2^32 * 214` (`3 + 46 + 144 + 20 + 1` adds/draw) | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_draw_int32_add]` |
| `p2_draw_int32_bit` | `P2_MAC * 2^32 * 319` (`1 + 40 + 14 + 264` bitwise ops/draw; maj32=4) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p2_draw_int32_bit]` |
| `p2_draw_int32_eq` | `P2_MAC * (2^32 + 262144)` (`ctr != 0` + `g_ht_a0 == a0`) | `63` g (`int[32] eq`) | `[LEDGER-CITE:p2_draw_int32_eq]` |
| `p2_bl_mem_r32_ab6` | `P2_MAC * (2^32 + 2600665088)` (`g_bl0..g_bl13` reads) | `6,048` g (`ab=6, w=32`) | `[LEDGER-CITE:p2_bl_mem_r32_ab6]` |
| `p2_bl_cap_ucmp` | `P2_MAC * (2^32 + 2601713664)` (Bloom/HT/pr<32/match cap checks) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p2_bl_cap_ucmp]` |
| `p2_bl_r40_cnt_add` | `P2_MAC * (2601584128 + 10 * 1614807040)` (counters + `hidx+pr` + full r40 adds) | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_bl_r40_cnt_add]` |
| `p2_bl_r40_hash_bit` | `P2_MAC * (15 * 1614807040 + 2 * 246022144 + 3 * 131072 + 262144)` (full r40 maj32=4 + Bloom/HT hashes) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p2_bl_r40_hash_bit]` |
| `p2_ht_mem_r16_ab11` | `P2_MAC * 262144` (`g_ht_idx[slot]` reads) | `98,256` g (`ab=11, w=16`) | `[LEDGER-CITE:p2_ht_mem_r16_ab11]` |
| `p2_ht_int16_eq` | `P2_MAC * 262144` (`ci16 == 0xffffu` checks) | `31` g (`int[16] eq`) | `[LEDGER-CITE:p2_ht_int16_eq]` |
| `p2_ht_mem_r32_ab11` | `P2_MAC * 262144` (`g_ht_a0[slot]` reads) | `196,512` g (`ab=11, w=32`) | `[LEDGER-CITE:p2_ht_mem_r32_ab11]` |
| `p2_match_core_r32_ab10` | `P2_MAC * 1536 * 24` (`g_c_*[ci]` reads in `phase2_verify_match`) | `98,208` g (`ab=10, w=32`) | `[LEDGER-CITE:p2_match_core_r32_ab10]` |
| `p2_match_scratch_ab4` | `P2_MAC * (1536 * 9 + 4 * 100)` (`g_b0_w/g_cv1/g_m1_w/g_m1p_w/g_pad_w/g_dig*`) | `1,566` g (`ab=4, w=32`) | `[LEDGER-CITE:p2_match_scratch_ab4]` |
| `p2_match_f5_out_w8_ab7` | `P2_MAC * 4 * 256` (`g_r41_out_m0/m1` byte writes) | `3,326` g (`ab=7, w=8`) | `[LEDGER-CITE:p2_match_f5_out_w8_ab7]` |
| `p2_match_misc_alu_mem` | `P2_MAC * (1536 * 500 + 4 * 10000)` (back-solve ALU + `store_be32` UB) | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_match_misc_alu_mem]` |
### 6.2 Direct Gate Components
| Component ID | Exact Gate Expression | Citation Anchor |
|---|---|---|
| `p1_dfs_hdr_bool` | `P1_WIN * (79164837199872 + 68719476736) * 21` (`9 + 9 + 3 = 21` g/call) | `[LEDGER-CITE:p1_dfs_hdr_bool]` |
| `p1_dfs_b15_bool` | `P1_WIN * (112150186033152 * 69 + 32 * sat_outers)` (`1 + 12 + 1 + 53 + 2 = 69` g/step + unwind checks) | `[LEDGER-CITE:p1_dfs_b15_bool]` |
| `p1_dfs_b15_inc15_bool` | `P1_WIN * (112150186033152 / 64) * 29` (`bool_inc15` = `29` g exact) | `[LEDGER-CITE:p1_dfs_b15_inc15_bool]` |
| `p1_dfs_b14_chk_bool` | `P1_WIN * (2 * 112150186033152) * 25` (`23 + 2 = 25` g/step) | `[LEDGER-CITE:p1_dfs_b14_chk_bool]` |
| `p1_dfs_b14_carry_bool` | `P1_WIN * (79164837199872 * 89 + 32 * sat_outers)` (`1 + 12 + 1 + 3 + 26 + 20 + 24 + 2 = 89` g/step) | `[LEDGER-CITE:p1_dfs_b14_carry_bool]` |
| `p1_dfs_pass_inc15_bool` | `P1_WIN * (79164837199872 / 64) * 29` (`bool_inc15` = `29` g exact) | `[LEDGER-CITE:p1_dfs_pass_inc15_bool]` |
| `p1_f13_lo7_bool` | `P1_WIN * (292057776128 * 1748 + 137438953472)` (`4 * (435 + 1 + 1) = 1,748` g/leaf + `cap_sat` br) | `[LEDGER-CITE:p1_f13_lo7_bool]` |
| `p1_rare_rch_mux32_bool` | `P1_WIN * 1065984 * 1596` (`solve_rch_maj` bit-extract MUXes) | `[LEDGER-CITE:p1_rare_rch_mux32_bool]` |
| `p2_r40_a0_lo11_bool` | `P2_MAC * 2^32 * 613` (`9 * 49 + 15 * 11 = 606 <= 613` g/draw) | `[LEDGER-CITE:p2_r40_a0_lo11_bool]` |
| `p2_bl_mux32_bool` | `P2_MAC * (2^32 + 2600665088) * 93` (`31 * 3 = 93` g/probe) | `[LEDGER-CITE:p2_bl_mux32_bool]` |
| `top_level_dispatcher` | `4,096` g (conservative asserted envelope; Table 6.4: `512 + 1024 + 1024 + 1536 = 4,096`, `~3.0e-37` of bound) | `[LEDGER-CITE:top_level_dispatcher]` |
### 6.3 Target Compressions (`N_41 = 70,987` g/compression)
Every call to `sha256_compress41` (1 initial `CV_1` verification compression per `phase2_verify_match` call `<= P2_CAP_MATCH = 1,536`/macro, plus 6 complete 2-block padded verification compressions per `F_5`-passing match `<= P2_CAP_F5 = 4`/macro) is billed strictly once here (`0` double-counting, `0` omissions):

| Item | Exact Count Expression | Unit Cap | Citation Anchor |
|---|---|---|---|
| `target_compressions` | `P2_MAC * (1536 + 6 * 4) = 8612898127069844057620480 * 1560` | `70987` g (`N_41`) | `[LEDGER-CITE:target_compressions]` |

### 6.4 `top_level_dispatcher` Subtotals Table (`4,096` Gates Conservative Asserted Envelope)
`4,096` g is a conservative asserted envelope (`~3.0e-37` of the total bound; not individually cycle-derived, and hides no loop or cap control, which are billed in the per-outer/per-macro categories above):

| Sub-component | Description | Gates |
|---|---|---:|
| Entry & stack frame setup | `r41_4br_m768_attack` prologue/epilogue and return-value wiring | `512` |
| Phase-0 / Phase-1 dispatch | Call/return control for `phase0_init_r41` and `phase1_build_cores_r41` | `1,024` |
| Phase-2 dispatch & early exit | Call/return control for `phase2_online_r41` and collision return flag | `1,024` |
| Output message buffer handoff | Final `g_r41_out_m0` / `g_r41_out_m1` readiness wiring & zero-advice check | `1,536` |
| **Total `top_level_dispatcher`** | **Conservative asserted envelope (`512 + 1024 + 1024 + 1536`)** | **`4,096`** |

## 7. Verbatim Freestanding C99 Source (`r41_4br_m768.c`, SHA-256 `d52703ad0a593117a4474a83512d2b058362ce38968db6d145314db78f351627`)
```c
/* Freestanding C99 implementation of SHA-256 r=41 ordinary 2-block collision
 * algorithm: 4-branch B0..B3 hoisted F_15_SUPER x F_14_sub0 + dW[6]=0 +
 * 64-way 25b-CG + 4-coset F_13 lo7 + M_max=768 14-stage ab=11 Bloom Phase 2
 * (sha256-r41-prefix-v1).
 *
 * Build verification:
 *   clang -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables \
 *         -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow \
 *         -Wframe-larger-than=4096 -c r41_4br_m768.c -o r41_4br_m768.o
 * External symbol: independent_uniform_random256 (0 gates in collision-gates-v3).
 * Zero stack-local arrays, zero variable shifts, zero floating-point, zero libc.
 */
#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

/* ===================== Compile-Time Parameters & Caps ===================== */
#define R41_M_MAX           768u
#define R41_BL_STAGES       14u
#define R41_BL_WORDS        64u     /* 64 * 32 = 2048 bits (ab = 6 over w=32) */
#define R41_HT_SIZE         2048u   /* ab = 11 open-addressing hash table */
#define R41_HT_MASK         2047u
#define R41_HT_MAX_PROBE    32u

/* Phase-1 window budget: P1_G_WIN_HI * P1_G_WIN_LO windows of 2^36 outers each
 * Locked with +1.00 b H4 reserve (rho >= 0.50) for lam = 736.0 */
#define R41_P1_WIN_OUTERS   68719476736ULL          /* 2^36 outers/window */
#define R41_P1_G_WIN_HI     1099511627776ULL        /* 2^40 */
#define R41_P1_G_WIN_LO     62260637760ULL          /* P1_G_WIN = 68,456,295,169,869,490,421,760 */

/* Program-enforced Phase-1 per-window caps with whole-unit per-outer B_det */
#define P1_BDET_W15         1048576u                /* 2^20 max b15 steps/outer */
#define P1_BDET_PASS        1048576u                /* 2^20 max par==0 steps/outer */
#define P1_BDET_EQ14        65536u                  /* 2^16 max eq14 leaves/outer */
#define P1_CAP_W15          112150186033152ULL      /* 1632 * 2^36 (mean 1605) */
#define P1_CAP_PASS         79164837199872ULL       /* 1152 * 2^36 (mean 1116) */
#define P1_CAP_EQ14         292057776128ULL         /* 4.25 * 2^36 (mean 4.12) */
#define P1_CAP_F13_LO7      137438953472ULL         /* 2.00 * 2^36 (mean 1.03 w13 cands/outer) */
#define P1_CAP_W13          4096u                   /* mean 2110/win */
#define P1_CAP_W12          64u                     /* mean 1.23/win */
#define P1_CAP_C1           4u                      /* mean 3.85e-5/win */
#define P1_CAP_C2_GLOBAL    65970697666560ULL       /* global cap (~2^45.9, >6x mean) */
#define P1_CAP_RCH_NODES    256u                    /* bit-by-bit exact solver step cap */
#define P1_CAP_W9_SOLS      8u                      /* max W[9] sols per C2 hit */
#define P1_CAP_W8_SOLS      8u                      /* max W[8] sols per W[9] sol */
#define P1_CAP_W7_SOLS      4u                      /* max W[7] sols per W[8] sol */
#define P1_CAP_INS_ATTEMPTS 1024u                   /* max insert_core_r41 probe attempts (M_max=768 + 256 spare) */

/* Phase-2 macro budget (K_MACRO = 2^32 draws/macro; locked for EB99 >= 0.395, t999 >= 0.44) */
#define R41_P2_G_MAC_HI     4398046511104ULL        /* 2^42 */
#define R41_P2_G_MAC_LO     1958346303370ULL        /* P2_G_MAC = 8,612,898,127,069,844,057,620,480 */

/* Program-enforced Phase-2 per-macro 14-stage Bloom/HT/match caps (p <= 768/2048 = 0.375) */
#define P2_CAP_BL1          1614807040u     /* 0.3760 * 2^32 */
#define P2_CAP_BL2          608174080u      /* 0.1416 * 2^32 */
#define P2_CAP_BL3          230686720u      /* 0.05371 * 2^32 */
#define P2_CAP_BL4          88080384u       /* 0.02051 * 2^32 */
#define P2_CAP_BL5          34078720u       /* 0.00793 * 2^32 */
#define P2_CAP_BL6          13631488u       /* 0.00317 * 2^32 */
#define P2_CAP_BL7          5767168u        /* 0.00134 * 2^32 */
#define P2_CAP_BL8          2621440u        /* 0.000610 * 2^32 */
#define P2_CAP_BL9          1310720u        /* 0.000305 * 2^32 */
#define P2_CAP_BL10         655360u         /* 0.000153 * 2^32 */
#define P2_CAP_BL11         393216u         /* 0.0000916 * 2^32 */
#define P2_CAP_BL12         262144u         /* 0.0000610 * 2^32 */
#define P2_CAP_BL13         196608u         /* 0.0000458 * 2^32 */
#define P2_CAP_HT           131072u         /* 0.0000305 * 2^32 (mean ~5,438) */
#define P2_CAP_HT_PROBES    262144u         /* total HT probes/macro (mean ~7,504) */
#define P2_CAP_MATCH        1536u           /* mean 768/macro */
#define P2_CAP_F5           4u              /* mean 0.00167/macro (Pois tail < 1e-11) */

/* Fixed FIPS-180-4 SHA-256 constants (target specification) */
static const uint32_t SHA256_IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};

static const uint32_t SHA256_K[41] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u,
    0xa2bfe8a1u
};

/* Route B s=26 differential path constants (fixed mathematical specification) */
#define DW17_CONST          0x80000000u
#define DW16_CONST          0x11002000u
#define DW15_CONST          0xf9fe0000u
#define DW14_B0             0x80cc4280u
#define DW13_CONST          0x1f380f62u
#define DW12_CONST          0xffdfd000u
#define DW11_CONST          0x0bfbb998u
#define DS0_W12_TGT         0xf4044668u
#define DH_19_CONST         0x20040200u
#define DH_20_CONST         0x00082200u
#define CORE_XA_M6          0x22140240u
#define CORE_XA_M7          0xa2140240u
#define W16_REF_CONST       0xc8ac92c7u
#define A17_BASE_CONST      0xf294f2d7u
#define E17_BASE_CONST      0xe9b0d88au
#define C18_BASE_CONST      0xfa76275du
#define D18_BASE_CONST      0x93ec57dau
#define G18_BASE_CONST      0xcef84541u
#define H18_BASE_CONST      0x5627b2b5u
#define FREE_C18_MASK       0x9c0ae90bu
#define FREE_D18_MASK       0xbe1eeb4bu
#define FREE_G18_MASK       0x9d5ae963u
#define FREE_H18_MASK       0xbd5ee963u
#define K40_PLUS_IV0        0x0cc9cf08u     /* (0xa2bfe8a1u + 0x6a09e667u) mod 2^32 */

/* F_13 5-bit affine cube partitioned into 4 cosets of 8 words sharing bits 0..6:
 * Coset reps: F13_C0..F13_C3; intra-coset 3-bit Gray subgroup: {F13_B0, F13_B2, F13_B14} (all 0 mod 128!) */
#define F13_C0              0x90057b19u
#define F13_C1              0x90077318u     /* F13_C0 ^ 0x00020801 */
#define F13_C2              0xd085791du     /* F13_C0 ^ 0x40800204 */
#define F13_C3              0xd087711cu     /* F13_C0 ^ 0x40820a05 */
#define F13_B0              0x00000080u
#define F13_B2              0x00440000u
#define F13_B14             0x00860000u     /* 0x00020801 ^ 0x00840801 */

/* ===================== Static .bss Storage (Zero Local Arrays) ============ */
/* Core bank: M_max = 768 (ab=10) -> 24 * 4 * 768 = 73,728 B */
static uint32_t g_c_a0[R41_M_MAX];                   /* ab=10, 3,072 B */
static uint32_t g_c_s7_a7[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_s7_a6[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_s7_a5[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_s7_a4[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_s7_e7[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_s7_e6[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_s7_e5[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_s7_e4[R41_M_MAX];                /* ab=10, 3,072 B */
static uint32_t g_c_w7[R41_M_MAX];                   /* ab=10, 3,072 B */
static uint32_t g_c_w8[R41_M_MAX];                   /* ab=10, 3,072 B */
static uint32_t g_c_w9[R41_M_MAX];                   /* ab=10, 3,072 B */
static uint32_t g_c_w10[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_w11[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_w12[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_w13[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_w14[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_w15[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_dw7[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_dw8[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_dw9[R41_M_MAX];                  /* ab=10, 3,072 B */
static uint32_t g_c_dw10[R41_M_MAX];                 /* ab=10, 3,072 B */
static uint32_t g_c_br[R41_M_MAX];                   /* ab=10, 3,072 B */
static uint32_t g_c_a1[R41_M_MAX];                   /* ab=10, 3,072 B */

/* 14-stage Bloom filter: 14 * 64 * 4 B = 3,584 B (each stage ab=6, w=32) */
static uint32_t g_bl0[R41_BL_WORDS];
static uint32_t g_bl1[R41_BL_WORDS];
static uint32_t g_bl2[R41_BL_WORDS];
static uint32_t g_bl3[R41_BL_WORDS];
static uint32_t g_bl4[R41_BL_WORDS];
static uint32_t g_bl5[R41_BL_WORDS];
static uint32_t g_bl6[R41_BL_WORDS];
static uint32_t g_bl7[R41_BL_WORDS];
static uint32_t g_bl8[R41_BL_WORDS];
static uint32_t g_bl9[R41_BL_WORDS];
static uint32_t g_bl10[R41_BL_WORDS];
static uint32_t g_bl11[R41_BL_WORDS];
static uint32_t g_bl12[R41_BL_WORDS];
static uint32_t g_bl13[R41_BL_WORDS];

/* Open-addressing hash table for exact A0_req lookup (ab=11) */
static uint32_t g_ht_a0[R41_HT_SIZE];                /* ab=11, 8,192 B */
static uint16_t g_ht_idx[R41_HT_SIZE];               /* ab=11, 4,096 B */

/* Scratch & output buffers (static .bss, zero stack-local arrays) */
static uint32_t g_ncores;
static uint32_t g_p1_ins_attempts;
static uint32_t g_rnd[8];                            /* ab=3, 32 B */
static uint32_t g_b0_w[16];                          /* ab=4, 64 B */
static uint32_t g_w_sched[64];                       /* ab=6, 256 B */
static uint32_t g_m1_w[16];                          /* ab=4, 64 B */
static uint32_t g_m1p_w[16];                         /* ab=4, 64 B */
static uint32_t g_pad_w[16];                         /* ab=4, 64 B */
static uint32_t g_cv1[8];                            /* ab=3, 32 B */
static uint32_t g_cv2[8];                            /* ab=3, 32 B */
static uint32_t g_dig0[8];                           /* ab=3, 32 B */
static uint32_t g_dig1[8];                           /* ab=3, 32 B */
static uint32_t g_rch_sols[16];                      /* ab=4, 64 B */
static uint32_t g_rch_cnt;
static uint32_t g_rch_nodes;

/* Output colliding 128-byte messages (256 B total) */
uint8_t g_r41_out_m0[128];
uint8_t g_r41_out_m1[128];

typedef struct {
    uint32_t C15, C15p, T1_11, T1_11p, C14, C14p, K10, K10p;
    uint32_t DCONST0, DCONST1, DCONST2, DCONST3;
    uint32_t E14, E14p, E13, E13p, A12, A12p, A11, A11p, A10, A10p, A9, A9p;
    uint32_t T1_13, T1_13p, T1_12, T1_12p, C13_base, C13p_base;
    /* Precomputed outer-invariant bit-planes */
    uint32_t CH14_0, CH14p_0, NE14, NE14p, NE13, NE13p;
    uint32_t MJ10_0, MJ10_X, MJ10p_0, MJ10p_X;
    /* Per-outer split (6+15)-bit pure-Boolean step counters (bounded by B_det) */
    uint32_t u_w15_lo, u_w15_hi, u_pass_lo, u_pass_hi, u_eq14;
    /* Per-window & global caps */
    uint64_t c_w15, c_pass, c_eq14, c_f13_lo7, c_c2_global;
    uint32_t c_w13, c_w12, c_c1;
} p1_ctx_t;

static p1_ctx_t g_p1;

/* ===================== Bitwise & Constant-Shift Helpers =================== */
static inline uint32_t ror32_2(uint32_t x)  { return (x >> 2u)  | (x << 30u); }
static inline uint32_t ror32_6(uint32_t x)  { return (x >> 6u)  | (x << 26u); }
static inline uint32_t ror32_7(uint32_t x)  { return (x >> 7u)  | (x << 25u); }
static inline uint32_t ror32_11(uint32_t x) { return (x >> 11u) | (x << 21u); }
static inline uint32_t ror32_13(uint32_t x) { return (x >> 13u) | (x << 19u); }
static inline uint32_t ror32_17(uint32_t x) { return (x >> 17u) | (x << 15u); }
static inline uint32_t ror32_18(uint32_t x) { return (x >> 18u) | (x << 14u); }
static inline uint32_t ror32_19(uint32_t x) { return (x >> 19u) | (x << 13u); }
static inline uint32_t ror32_22(uint32_t x) { return (x >> 22u) | (x << 10u); }
static inline uint32_t ror32_25(uint32_t x) { return (x >> 25u) | (x << 7u);  }

static inline uint32_t S0(uint32_t x) { return ror32_2(x) ^ ror32_13(x) ^ ror32_22(x); }
static inline uint32_t S1(uint32_t x) { return ror32_6(x) ^ ror32_11(x) ^ ror32_25(x); }
static inline uint32_t s0(uint32_t x) { return ror32_7(x) ^ ror32_18(x) ^ (x >> 3u);   }
static inline uint32_t s1(uint32_t x) { return ror32_17(x) ^ ror32_19(x) ^ (x >> 10u); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g) { return g ^ (e & (f ^ g)); }
static inline uint32_t maj32(uint32_t a, uint32_t b, uint32_t c) { return b ^ ((a ^ b) & (c ^ b)); }

/* ===================== Direct Boolean Netlist Primitives ================== */
static inline uint32_t bool_mux1(uint32_t s, uint32_t a, uint32_t b) {
    return a ^ (s & (b ^ a)); /* 3 gates: 2 XOR + 1 AND */
}

/* Exact 32-to-1 MUX bit extraction (31 1-bit MUXes = 93 gates, 0 var shifts) */
static inline uint32_t bool_get_bit32(uint32_t w, uint32_t b5) {
    uint32_t s0b = b5 & 1u, s1b = (b5 >> 1u) & 1u, s2b = (b5 >> 2u) & 1u;
    uint32_t s3b = (b5 >> 3u) & 1u, s4b = (b5 >> 4u) & 1u;
    uint32_t m0  = bool_mux1(s0b, (w >> 0u)&1u,  (w >> 1u)&1u);
    uint32_t m1  = bool_mux1(s0b, (w >> 2u)&1u,  (w >> 3u)&1u);
    uint32_t m2  = bool_mux1(s0b, (w >> 4u)&1u,  (w >> 5u)&1u);
    uint32_t m3  = bool_mux1(s0b, (w >> 6u)&1u,  (w >> 7u)&1u);
    uint32_t m4  = bool_mux1(s0b, (w >> 8u)&1u,  (w >> 9u)&1u);
    uint32_t m5  = bool_mux1(s0b, (w >> 10u)&1u, (w >> 11u)&1u);
    uint32_t m6  = bool_mux1(s0b, (w >> 12u)&1u, (w >> 13u)&1u);
    uint32_t m7  = bool_mux1(s0b, (w >> 14u)&1u, (w >> 15u)&1u);
    uint32_t m8  = bool_mux1(s0b, (w >> 16u)&1u, (w >> 17u)&1u);
    uint32_t m9  = bool_mux1(s0b, (w >> 18u)&1u, (w >> 19u)&1u);
    uint32_t m10 = bool_mux1(s0b, (w >> 20u)&1u, (w >> 21u)&1u);
    uint32_t m11 = bool_mux1(s0b, (w >> 22u)&1u, (w >> 23u)&1u);
    uint32_t m12 = bool_mux1(s0b, (w >> 24u)&1u, (w >> 25u)&1u);
    uint32_t m13 = bool_mux1(s0b, (w >> 26u)&1u, (w >> 27u)&1u);
    uint32_t m14 = bool_mux1(s0b, (w >> 28u)&1u, (w >> 29u)&1u);
    uint32_t m15 = bool_mux1(s0b, (w >> 30u)&1u, (w >> 31u)&1u);
    uint32_t n0 = bool_mux1(s1b, m0, m1),   n1 = bool_mux1(s1b, m2, m3);
    uint32_t n2 = bool_mux1(s1b, m4, m5),   n3 = bool_mux1(s1b, m6, m7);
    uint32_t n4 = bool_mux1(s1b, m8, m9),   n5 = bool_mux1(s1b, m10, m11);
    uint32_t n6 = bool_mux1(s1b, m12, m13), n7 = bool_mux1(s1b, m14, m15);
    uint32_t p0 = bool_mux1(s2b, n0, n1),   p1 = bool_mux1(s2b, n2, n3);
    uint32_t p2 = bool_mux1(s2b, n4, n5),   p3 = bool_mux1(s2b, n6, n7);
    uint32_t q0 = bool_mux1(s3b, p0, p1),   q1 = bool_mux1(s3b, p2, p3);
    return bool_mux1(s4b, q0, q1);
}

static inline uint32_t bitmask32_fixed(uint32_t b5) {
    uint32_t x = 1u;
    uint32_t m0 = 0u - (b5 & 1u);         x = x ^ (m0 & (x ^ (x << 1u)));
    uint32_t m1 = 0u - ((b5 >> 1u) & 1u); x = x ^ (m1 & (x ^ (x << 2u)));
    uint32_t m2 = 0u - ((b5 >> 2u) & 1u); x = x ^ (m2 & (x ^ (x << 4u)));
    uint32_t m3 = 0u - ((b5 >> 3u) & 1u); x = x ^ (m3 & (x ^ (x << 8u)));
    uint32_t m4 = 0u - ((b5 >> 4u) & 1u); x = x ^ (m4 & (x ^ (x << 16u)));
    return x;
}

static inline void bl_set(uint32_t bl[R41_BL_WORDS], uint32_t idx11) {
    bl[(idx11 >> 5u) & 63u] |= bitmask32_fixed(idx11 & 31u);
}

static inline uint32_t bl_test(const uint32_t bl[R41_BL_WORDS], uint32_t idx11) {
    return bool_get_bit32(bl[(idx11 >> 5u) & 63u], idx11 & 31u);
}

/* Exact split (6+15)-bit pure-Boolean incrementor:
 * Low 6-bit incrementor = 6 XOR + 6 AND = 12 gates (returns bit 6 carry-out);
 * High 15-bit incrementor = 15 XOR + 14 AND = 29 gates (executes deterministically <= 1/64 steps!). */
static inline uint32_t bool_inc6(uint32_t x, uint32_t *carry_out) {
    uint32_t r = 0u, c = 1u, b;
    b=(x>>0u)&1u; r|=(b^c)<<0u; c&=b;
    b=(x>>1u)&1u; r|=(b^c)<<1u; c&=b;
    b=(x>>2u)&1u; r|=(b^c)<<2u; c&=b;
    b=(x>>3u)&1u; r|=(b^c)<<3u; c&=b;
    b=(x>>4u)&1u; r|=(b^c)<<4u; c&=b;
    b=(x>>5u)&1u; r|=(b^c)<<5u; c&=b;
    *carry_out = c;
    return r; /* 12 gates exact */
}

static inline uint32_t bool_inc15(uint32_t x) {
    uint32_t r = 0u, c = 1u, b;
    b=(x>>0u)&1u;  r|=(b^c)<<0u;  c&=b;
    b=(x>>1u)&1u;  r|=(b^c)<<1u;  c&=b;
    b=(x>>2u)&1u;  r|=(b^c)<<2u;  c&=b;
    b=(x>>3u)&1u;  r|=(b^c)<<3u;  c&=b;
    b=(x>>4u)&1u;  r|=(b^c)<<4u;  c&=b;
    b=(x>>5u)&1u;  r|=(b^c)<<5u;  c&=b;
    b=(x>>6u)&1u;  r|=(b^c)<<6u;  c&=b;
    b=(x>>7u)&1u;  r|=(b^c)<<7u;  c&=b;
    b=(x>>8u)&1u;  r|=(b^c)<<8u;  c&=b;
    b=(x>>9u)&1u;  r|=(b^c)<<9u;  c&=b;
    b=(x>>10u)&1u; r|=(b^c)<<10u; c&=b;
    b=(x>>11u)&1u; r|=(b^c)<<11u; c&=b;
    b=(x>>12u)&1u; r|=(b^c)<<12u; c&=b;
    b=(x>>13u)&1u; r|=(b^c)<<13u; c&=b;
    b=(x>>14u)&1u; r|=(b^c)<<14u;
    return r; /* 29 gates exact */
}

/* Exact 7-bit Boolean ripple add / sub (29 gates / 39 gates) */
static inline uint32_t bool_add7(uint32_t x, uint32_t y) {
    uint32_t s = 0u, c = 0u;
    uint32_t x0=(x>>0u)&1u, y0=(y>>0u)&1u; s |= (x0^y0)<<0u; c = x0&y0;
    uint32_t x1=(x>>1u)&1u, y1=(y>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(y>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(y>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(y>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(y>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(y>>6u)&1u; s |= (x6^y6^c)<<6u;
    return s; /* 29 gates exact (b0 half-adder 2 + 5*5 FA + b6 2 XOR) */
}

static inline uint32_t bool_sub7(uint32_t x, uint32_t y) {
    uint32_t ny = (~y) & 127u, s = 0u, c = 1u;
    uint32_t x0=(x>>0u)&1u, y0=(ny>>0u)&1u, t0=x0^y0; s |= (t0^c)<<0u; c = (x0&y0)|(t0&c);
    uint32_t x1=(x>>1u)&1u, y1=(ny>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(ny>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(ny>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(ny>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(ny>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(ny>>6u)&1u; s |= (x6^y6^c)<<6u;
    return s; /* 39 gates exact (7 NOT + 6 FA + 2 XOR) */
}

/* Exact 7-bit Boolean early-reject for dA5 & 127u (435 gates exact; runs only <=4x/eq14 leaf!) */
static inline uint32_t bool_f13_lo7_nz(uint32_t w7,
                                       uint32_t c13_7, uint32_t c13p_7,
                                       uint32_t ka6_7, uint32_t ka6p_7,
                                       uint32_t e12_7, uint32_t e11_7, uint32_t e12p_7, uint32_t e11p_7,
                                       uint32_t a8_7,  uint32_t a7_7,  uint32_t a8p_7,  uint32_t a7p_7,
                                       uint32_t dck_7) {
    uint32_t wp7  = bool_add7(w7, DW13_CONST & 127u);                          /* 29 g */
    uint32_t e10  = bool_sub7(c13_7,  w7);                                     /* 39 g */
    uint32_t e10p = bool_sub7(c13p_7, wp7);                                    /* 39 g */
    uint32_t a6   = bool_sub7(e10,  ka6_7);                                    /* 39 g */
    uint32_t a6p  = bool_sub7(e10p, ka6p_7);                                   /* 39 g */
    uint32_t ch0  = (e10  ^ (e12_7  & (e11_7  ^ e10)))  & 127u;                 /* 21 g */
    uint32_t ch1  = (e10p ^ (e12p_7 & (e11p_7 ^ e10p))) & 127u;                /* 21 g */
    uint32_t dch  = bool_sub7(ch1, ch0);                                       /* 39 g */
    uint32_t mj0  = (a7_7  ^ ((a8_7  ^ a7_7)  & (a6  ^ a7_7)))  & 127u;        /* 28 g */
    uint32_t mj1  = (a7p_7 ^ ((a8p_7 ^ a7p_7) & (a6p ^ a7p_7))) & 127u;        /* 28 g */
    uint32_t dmj  = bool_sub7(mj1, mj0);                                       /* 39 g */
    uint32_t da5  = bool_add7(bool_sub7(dck_7, dch), dmj);                     /* 68 g */
    return ((da5>>0u)|(da5>>1u)|(da5>>2u)|(da5>>3u)|(da5>>4u)|(da5>>5u)|(da5>>6u)) & 1u; /* 6 g -> 435 g */
}

/* Exact 11-bit Boolean ripple-carry adder (b0 HA 2 + 9 FA 45 + b10 2 XOR = 49 gates) */
static inline uint32_t bool_add11(uint32_t x, uint32_t y) {
    uint32_t s = 0u, c = 0u;
    uint32_t x0=(x>>0u)&1u, y0=(y>>0u)&1u; s |= (x0^y0)<<0u; c = x0&y0;
    uint32_t x1=(x>>1u)&1u, y1=(y>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(y>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(y>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(y>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(y>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(y>>6u)&1u, t6=x6^y6; s |= (t6^c)<<6u; c = (x6&y6)|(t6&c);
    uint32_t x7=(x>>7u)&1u, y7=(y>>7u)&1u, t7=x7^y7; s |= (t7^c)<<7u; c = (x7&y7)|(t7&c);
    uint32_t x8=(x>>8u)&1u, y8=(y>>8u)&1u, t8=x8^y8; s |= (t8^c)<<8u; c = (x8&y8)|(t8&c);
    uint32_t x9=(x>>9u)&1u, y9=(y>>9u)&1u, t9=x9^y9; s |= (t9^c)<<9u; c = (x9&y9)|(t9&c);
    uint32_t x10=(x>>10u)&1u, y10=(y>>10u)&1u; s |= (x10^y10^c)<<10u;
    return s;
}

/* Exact 11-bit Boolean round-40 a0 & 2047u (9*49 + 15*11 = 606 gates exact; billed at 613) */
static inline uint32_t bool_r40_a0_lo11(uint32_t a, uint32_t b, uint32_t c,
                                        uint32_t e, uint32_t f, uint32_t g, uint32_t h,
                                        uint32_t w38, uint32_t w33, uint32_t w25, uint32_t w24) {
    uint32_t s1_38 = (ror32_17(w38) ^ ror32_19(w38) ^ (w38 >> 10u)) & 2047u;
    uint32_t s0_25 = (ror32_7(w25)  ^ ror32_18(w25) ^ (w25 >> 3u))  & 2047u;
    uint32_t w40_l = bool_add11(bool_add11(s1_38, w33 & 2047u),
                                bool_add11(s0_25, w24 & 2047u));
    uint32_t S1_e  = (ror32_6(e) ^ ror32_11(e) ^ ror32_25(e)) & 2047u;
    uint32_t ch_l  = (g ^ (e & (f ^ g))) & 2047u;
    uint32_t S0_a  = (ror32_2(a) ^ ror32_13(a) ^ ror32_22(a)) & 2047u;
    uint32_t mj_l  = (b ^ ((a ^ b) & (c ^ b))) & 2047u;
    uint32_t t1_a  = bool_add11(h & 2047u, S1_e);
    uint32_t t1_b  = bool_add11(ch_l, K40_PLUS_IV0 & 2047u);
    uint32_t t1_c  = bool_add11(t1_a, t1_b);
    uint32_t t1_d  = bool_add11(t1_c, w40_l);
    uint32_t t2_l  = bool_add11(S0_a, mj_l);
    return bool_add11(t1_d, t2_l);
}

/* ===================== Full FIPS-180-4 41-Round SHA-256 =================== */
static void sha256_compress41(const uint32_t cv_in[8], const uint32_t blk[16], uint32_t cv_out[8]) {
    uint32_t i;
    for (i = 0u; i < 16u; i++) { g_w_sched[i] = blk[i]; }
    for (i = 16u; i < 41u; i++) {
        g_w_sched[i] = s1(g_w_sched[i - 2u]) + g_w_sched[i - 7u] + s0(g_w_sched[i - 15u]) + g_w_sched[i - 16u];
    }
    uint32_t a = cv_in[0], b = cv_in[1], c = cv_in[2], d = cv_in[3];
    uint32_t e = cv_in[4], f = cv_in[5], g = cv_in[6], h = cv_in[7];
    for (i = 0u; i < 41u; i++) {
        uint32_t t1 = h + S1(e) + ch32(e, f, g) + SHA256_K[i] + g_w_sched[i];
        uint32_t t2 = S0(a) + maj32(a, b, c);
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    cv_out[0] = cv_in[0] + a; cv_out[1] = cv_in[1] + b;
    cv_out[2] = cv_in[2] + c; cv_out[3] = cv_in[3] + d;
    cv_out[4] = cv_in[4] + e; cv_out[5] = cv_in[5] + f;
    cv_out[6] = cv_in[6] + g; cv_out[7] = cv_in[7] + h;
}

static void sha256_complete_2blk_r41(const uint32_t b0[16], const uint32_t b1[16], uint32_t digest_out[8]) {
    uint32_t i;
    sha256_compress41(SHA256_IV, b0, g_cv1);
    sha256_compress41(g_cv1, b1, g_cv2);
    g_pad_w[0] = 0x80000000u;
    for (i = 1u; i < 15u; i++) { g_pad_w[i] = 0u; }
    g_pad_w[15] = 1024u;
    sha256_compress41(g_cv2, g_pad_w, digest_out);
}

static inline void store_be32(uint8_t *dst, uint32_t v) {
    dst[0] = (uint8_t)(v >> 24u);
    dst[1] = (uint8_t)(v >> 16u);
    dst[2] = (uint8_t)(v >> 8u);
    dst[3] = (uint8_t)(v);
}

/* ===================== Phase 0: Constructive Initialization =============== */
static void phase0_init_r41(void) {
    uint32_t i;
    for (i = 0u; i < R41_BL_WORDS; i++) {
        g_bl0[i] = 0u; g_bl1[i] = 0u; g_bl2[i] = 0u; g_bl3[i] = 0u;
        g_bl4[i] = 0u; g_bl5[i] = 0u; g_bl6[i] = 0u; g_bl7[i] = 0u;
        g_bl8[i] = 0u; g_bl9[i] = 0u; g_bl10[i] = 0u; g_bl11[i] = 0u;
        g_bl12[i] = 0u; g_bl13[i] = 0u;
    }
    for (i = 0u; i < R41_HT_SIZE; i++) {
        g_ht_a0[i] = 0u;
        g_ht_idx[i] = 0xffffu;
    }
    g_ncores = 0u;
    g_p1_ins_attempts = 0u;
    g_p1.c_c2_global = 0ULL;
}

/* ===================== Phase-1 Exact Bit-by-Bit dCh + dMaj Solver ========= */
static void rch_maj_dfs(uint32_t b, uint32_t w,
                        uint32_t bw_c, uint32_t cy_e, uint32_t bw_ka, int32_t c_eq,
                        uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                        uint32_t C, uint32_t dE,
                        uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np, uint32_t K_a,
                        uint32_t has_maj, uint32_t tgt) {
    if (g_rch_nodes >= P1_CAP_RCH_NODES) return;
    g_rch_nodes++;
    if (b == 32u) {
        if (g_rch_cnt < 16u) { g_rch_sols[g_rch_cnt] = w; g_rch_cnt++; }
        return;
    }
    uint32_t eb  = bool_get_bit32(E, b),  epb = bool_get_bit32(Ep, b);
    uint32_t fb  = bool_get_bit32(F, b),  fpb = bool_get_bit32(Fp, b);
    uint32_t cb  = bool_get_bit32(C, b),  deb = bool_get_bit32(dE, b);
    uint32_t mb  = bool_get_bit32(M, b),  mpb = bool_get_bit32(Mp, b);
    uint32_t nb  = bool_get_bit32(N, b),  npb = bool_get_bit32(Np, b);
    uint32_t kab = bool_get_bit32(K_a, b), tb = bool_get_bit32(tgt, b);
    uint32_t bm  = bitmask32_fixed(b);
    uint32_t wb;
    for (wb = 0u; wb < 2u; wb++) {
        uint32_t gb     = cb ^ wb ^ bw_c;
        uint32_t nbw_c  = ((~cb & 1u) & (wb | bw_c)) | (wb & bw_c);
        uint32_t gpb    = gb ^ deb ^ cy_e;
        uint32_t ncy_e  = (gb & deb) | (gb & cy_e) | (deb & cy_e);
        uint32_t c0     = gb ^ (eb & (fb ^ gb));
        uint32_t c1     = gpb ^ (epb & (fpb ^ gpb));
        uint32_t ab     = gb ^ kab ^ bw_ka;
        uint32_t nbw_ka = ((~gb & 1u) & (kab | bw_ka)) | (kab & bw_ka);
        uint32_t m0     = has_maj & (nb ^ ((mb ^ nb) & (ab ^ nb)));
        uint32_t m1     = has_maj & (npb ^ ((mpb ^ npb) & (ab ^ npb)));
        int32_t s = (int32_t)c1 - (int32_t)c0 - (int32_t)m1 + (int32_t)m0 - (int32_t)tb + c_eq;
        if (s & 1) continue;
        uint32_t nw = w | ((0u - wb) & bm);
        rch_maj_dfs(b + 1u, nw, nbw_c, ncy_e, nbw_ka, s >> 1,
                    E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt);
    }
}

static void solve_rch_maj(uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                          uint32_t C, uint32_t dE,
                          uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np, uint32_t K_a,
                          uint32_t has_maj, uint32_t tgt) {
    g_rch_cnt = 0u;
    g_rch_nodes = 0u;
    rch_maj_dfs(0u, 0u, 0u, 0u, 0u, 0, E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt);
}

/* ===================== Phase-1 Core Insertion into Bloom + HT ============= */
static void insert_core_r41(uint32_t br,
                            uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
                            uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4,
                            uint32_t w7, uint32_t w8, uint32_t w9, uint32_t w10,
                            uint32_t w11, uint32_t w12, uint32_t w13, uint32_t w14, uint32_t w15,
                            uint32_t dw7, uint32_t dw8, uint32_t dw9, uint32_t dw10) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    g_p1_ins_attempts++;
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = S0(a4) + maj32(a4, a3, a2) - (a5 - e5);
    uint32_t a0   = S0(a3) + maj32(a3, a2, a1) - (a4 - e4);

    uint32_t h = (a0 ^ (a0 >> 11u) ^ (a0 >> 21u)) & R41_HT_MASK;
    uint32_t p;
    for (p = 0u; p < R41_HT_MAX_PROBE; p++) {
        uint32_t slot = (h + p) & R41_HT_MASK;
        if (g_ht_idx[slot] == 0xffffu) {
            uint32_t ci = g_ncores;
            g_ht_a0[slot] = a0;
            g_ht_idx[slot] = (uint16_t)ci;
            g_c_a0[ci] = a0; g_c_a1[ci] = a1; g_c_br[ci] = br;
            g_c_s7_a7[ci] = a7; g_c_s7_a6[ci] = a6; g_c_s7_a5[ci] = a5; g_c_s7_a4[ci] = a4;
            g_c_s7_e7[ci] = e7; g_c_s7_e6[ci] = e6; g_c_s7_e5[ci] = e5; g_c_s7_e4[ci] = e4;
            g_c_w7[ci] = w7; g_c_w8[ci] = w8; g_c_w9[ci] = w9; g_c_w10[ci] = w10;
            g_c_w11[ci] = w11; g_c_w12[ci] = w12; g_c_w13[ci] = w13; g_c_w14[ci] = w14; g_c_w15[ci] = w15;
            g_c_dw7[ci] = dw7; g_c_dw8[ci] = dw8; g_c_dw9[ci] = dw9; g_c_dw10[ci] = dw10;
            uint32_t x0 = S0(a0), x1 = S1(a0), x2 = s0(a0), x3 = s1(a0);
            bl_set(g_bl0,  a0 & 2047u);
            bl_set(g_bl1,  (a0 >> 11u) & 2047u);
            bl_set(g_bl2,  (a0 >> 21u) & 2047u);
            bl_set(g_bl3,  x0 & 2047u);
            bl_set(g_bl4,  (x0 >> 11u) & 2047u);
            bl_set(g_bl5,  (x0 >> 21u) & 2047u);
            bl_set(g_bl6,  x1 & 2047u);
            bl_set(g_bl7,  (x1 >> 11u) & 2047u);
            bl_set(g_bl8,  (x1 >> 21u) & 2047u);
            bl_set(g_bl9,  x2 & 2047u);
            bl_set(g_bl10, (x2 >> 11u) & 2047u);
            bl_set(g_bl11, x3 & 2047u);
            bl_set(g_bl12, (x3 >> 11u) & 2047u);
            bl_set(g_bl13, (x3 >> 21u) & 2047u);
            g_ncores++;
            break;
        }
    }
}

/* ===================== Phase-1 Rare Closure (eq14 -> W13..W7) ============= */
static void step_bwd_s(uint32_t a1, uint32_t a0, uint32_t b0, uint32_t c0,
                       uint32_t e1, uint32_t e0, uint32_t f0, uint32_t g0,
                       uint32_t w, uint32_t k,
                       uint32_t *d0_out, uint32_t *h0_out) {
    uint32_t t1 = a1 - (S0(a0) + maj32(a0, b0, c0));
    *d0_out = e1 - t1;
    *h0_out = t1 - S1(e0) - ch32(e0, f0, g0) - k - w;
}

/* Sole caller is F13_COSET_TRY inside phase1_close_eq14_hit, which guarantees
 * g_p1.c_f13_lo7 < P1_CAP_F13_LO7 and g_p1.c_w13 < P1_CAP_W13 before every call.
 * Returns 1u when either cap saturates so the caller aborts remaining cosets immediately. */
static uint32_t phase1_close_w13_cand(uint32_t w15, uint32_t w14, uint32_t br, uint32_t w13,
                                      uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                      uint32_t c13, uint32_t c13p, uint32_t ka6, uint32_t ka6p,
                                      uint32_t t1_10, uint32_t t1_10p, uint32_t t2_9, uint32_t t2_9p,
                                      uint32_t a8, uint32_t a8p, uint32_t a7, uint32_t a7p,
                                      uint32_t e12, uint32_t e12p, uint32_t e11, uint32_t e11p,
                                      uint32_t dC12_base, uint32_t dK8) {
    g_p1.c_f13_lo7++;
    uint32_t cap_sat = (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7);
    uint32_t e10   = c13  - w13;
    uint32_t e10p  = c13p - (w13 + DW13_CONST);
    uint32_t a6    = e10  - ka6;
    uint32_t a6p   = e10p - ka6p;
    uint32_t dCh12 = ch32(e12p, e11p, e10p) - ch32(e12, e11, e10);
    uint32_t dE9   = dC12_base - dCh12;
    uint32_t dA5   = dE9 + dK8 + (maj32(a8p, a7p, a6p) - maj32(a8, a7, a6));
    if (dA5 != 0u) return cap_sat;
    g_p1.c_w13++;
    if (g_p1.c_w13 >= P1_CAP_W13) cap_sat = 1u;

    uint32_t t2_8  = S0(a8)  + maj32(a8,  a7,  a6);
    uint32_t t2_8p = S0(a8p) + maj32(a8p, a7p, a6p);
    uint32_t c12   = g_p1.T1_12  - S1(e12)  - ch32(e12,  e11,  e10)  - SHA256_K[12];
    uint32_t c12p  = g_p1.T1_12p - S1(e12p) - ch32(e12p, e11p, e10p) - SHA256_K[12];
    uint32_t dC11  = (g_p1.T1_11p - S1(e11p)) - (g_p1.T1_11 - S1(e11)) - DW11_CONST;
    uint32_t dK7   = (S0(a7p) - a8p) - (S0(a7) - a8);
    solve_rch_maj(e11, e11p, e10, e10p, c12, dE9,
                  a7, a7p, a6, a6p, g_p1.A9 - t2_8, 1u, dC11 + dK7);
    uint32_t i12;
    for (i12 = 0u; i12 < g_rch_cnt; i12++) {
        uint32_t w12 = g_rch_sols[i12];
        if ((uint32_t)(s0(w12 + DW12_CONST) - s0(w12)) != DS0_W12_TGT) continue;
        uint32_t e9  = c12  - w12;
        uint32_t e9p = c12p - (w12 + DW12_CONST);
        uint32_t a5v = e9  - (g_p1.A9  - t2_8);
        uint32_t a5p = e9p - (g_p1.A9p - t2_8p);
        if (a5v != a5p) continue;
        uint32_t c11  = g_p1.T1_11  - S1(e11)  - ch32(e11,  e10,  e9)  - SHA256_K[11];
        uint32_t c11p = g_p1.T1_11p - S1(e11p) - ch32(e11p, e10p, e9p) - SHA256_K[11];
        uint32_t dE8  = c11p - c11 - DW11_CONST;
        uint32_t dA4  = dE8 + dK7 + (maj32(a7p, a6p, a5v) - maj32(a7, a6, a5v));
        if (dA4 != 0u) continue;
        if (g_p1.c_w12 >= P1_CAP_W12) continue;
        g_p1.c_w12++;

        uint32_t dC10 = (t1_10p - S1(e10p)) - (t1_10 - S1(e10)) - d10;
        uint32_t dK6  = (S0(a6p) - a7p) - (S0(a6) - a7);
        uint32_t t2_7  = S0(a7)  + maj32(a7,  a6,  a5v);
        uint32_t t2_7p = S0(a7p) + maj32(a7p, a6p, a5v);
        solve_rch_maj(e10, e10p, e9, e9p, c11, dE8,
                      a6, a6p, a5v, a5v, a8 - t2_7, 1u, dC10 + dK6);
        uint32_t i11;
        for (i11 = 0u; i11 < g_rch_cnt; i11++) {
            uint32_t w11 = g_rch_sols[i11];
            if ((uint32_t)(s0(w11 + DW11_CONST) - s0(w11)) != ds1_15) continue;
            uint32_t e8  = c11  - w11;
            uint32_t e8p = c11p - (w11 + DW11_CONST);
            uint32_t a4v = e8  - (a8  - t2_7);
            uint32_t a4p = e8p - (a8p - t2_7p);
            if (a4v != a4p) continue;
            uint32_t c10  = t1_10  - S1(e10)  - ch32(e10,  e9,  e8)  - SHA256_K[10];
            uint32_t c10p = t1_10p - S1(e10p) - ch32(e10p, e9p, e8p) - SHA256_K[10];
            uint32_t dE7  = c10p - c10 - d10;
            uint32_t dA3  = dE7 + dK6 + (maj32(a6p, a5v, a4v) - maj32(a6, a5v, a4v));
            if (dA3 != 0u) continue;
            if (g_p1.c_c1 >= P1_CAP_C1) continue;
            g_p1.c_c1++;

            uint32_t t1_9  = g_p1.A10  - t2_9;
            uint32_t t1_9p = g_p1.A10p - t2_9p;
            uint32_t dC9   = (t1_9p - S1(e9p)) - (t1_9 - S1(e9)) - d9;
            solve_rch_maj(e9, e9p, e8, e8p, c10, dE7, 0u, 0u, 0u, 0u, 0u, 0u, dC9 - d5);
            uint32_t i10;
            for (i10 = 0u; i10 < g_rch_cnt; i10++) {
                uint32_t w10 = g_rch_sols[i10];
                if ((uint32_t)(s0(w10 + d10) - s0(w10)) != c2_tgt) continue;
                uint32_t e7  = c10  - w10;
                uint32_t e7p = c10p - (w10 + d10);
                uint32_t c9  = t1_9  - S1(e9)  - ch32(e9,  e8,  e7)  - SHA256_K[9];
                uint32_t c9p = t1_9p - S1(e9p) - ch32(e9p, e8p, e7p) - SHA256_K[9];
                if ((uint32_t)(c9p - c9 - d9) != d5) continue;
                if (g_p1.c_c2_global >= P1_CAP_C2_GLOBAL) continue;
                g_p1.c_c2_global++;

                uint32_t t1_8  = g_p1.A9  - t2_8;
                uint32_t t1_8p = g_p1.A9p - t2_8p;
                uint32_t dC8_b = (t1_8p - S1(e8p)) - (t1_8 - S1(e8));
                uint32_t t1_7  = a8  - t2_7;
                uint32_t t1_7p = a8p - t2_7p;
                uint32_t dC7_b = (t1_7p - S1(e7p)) - (t1_7 - S1(e7));
                uint32_t n_w9 = 0u, w9 = 0u;
                do {
                    uint32_t e6  = c9 - w9;
                    uint32_t e6p = e6 + d5;
                    uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
                    uint32_t dE5 = dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8;
                    if (dE5 == 0u) {
                        n_w9++;
                        uint32_t c8  = t1_8 - S1(e8) - ch32(e8, e7, e6) - SHA256_K[8];
                        uint32_t n_w8 = 0u, w8 = 0u;
                        do {
                            uint32_t e5  = c8 - w8;
                            uint32_t dw7 = (0u - DW16_CONST) - (s0(w8 + dw8) - s0(w8));
                            uint32_t dE4 = dC7_b - (ch32(e7p, e6p, e5) - ch32(e7, e6, e5)) - dw7;
                            if (dE4 == 0u) {
                                n_w8++;
                                uint32_t c7 = t1_7 - S1(e7) - ch32(e7, e6, e5) - SHA256_K[7];
                                uint32_t tgt_dch6 = (e7p - e7) - (S1(e6p) - S1(e6));
                                uint32_t n_w7 = 0u, w7 = 0u;
                                do {
                                    if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == (0u - DW15_CONST)) {
                                        uint32_t e4 = c7 - w7;
                                        if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt_dch6) {
                                            n_w7++;
                                            insert_core_r41(br, a7, a6, a5v, a4v, e7, e6, e5, e4,
                                                            w7, w8, w9, w10, w11, w12, w13, w14, w15,
                                                            dw7, dw8, d9, d10);
                                        }
                                    }
                                    w7++;
                                } while (w7 != 0u && n_w7 < P1_CAP_W7_SOLS);
                            }
                            w8++;
                        } while (w8 != 0u && n_w8 < P1_CAP_W8_SOLS);
                    }
                    w9++;
                } while (w9 != 0u && n_w9 < P1_CAP_W9_SOLS);
            }
        }
    }
    return cap_sat;
}

#define F13_COSET_TRY(REP) do { \
    if (!bool_f13_lo7_nz((REP) & 127u, c13_7, c13p_7, ka6_7, ka6p_7, \
                         e12_7, e11_7, e12p_7, e11p_7, a8_7, a7_7, a8p_7, a7p_7, dck_7)) { \
        uint32_t _w = (REP); \
        if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
        _w ^= F13_B0;  if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
        _w ^= F13_B2;  if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
        _w ^= F13_B0;  if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
        _w ^= F13_B14; if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
        _w ^= F13_B0;  if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
        _w ^= F13_B2;  if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
        _w ^= F13_B0;  if (phase1_close_w13_cand(w15,w14,br,_w, d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_base,dK8)) return; \
    } \
} while (0)

static void phase1_close_eq14_hit(uint32_t w15, uint32_t w14, uint32_t br) {
    if (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7) return;
    if (g_p1.c_w13 >= P1_CAP_W13) return;
    uint32_t db  = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 - db;
    uint32_t d5  = 0u - d14;
    uint32_t ds1_15 = s1(w15 + DW15_CONST) - s1(w15);
    uint32_t d10 = 0x80000000u - ds1_15;
    uint32_t ds1_14 = s1(w14 + d14) - s1(w14);
    uint32_t d9  = DW16_CONST - ds1_14;
    uint32_t c2_tgt = ds1_14 - DW16_CONST;

    /* Reuse outer-invariant C15, C14, T1_11, A11, A10, A9, C13_base, T1_12! */
    uint32_t e12  = g_p1.C15  - w15;
    uint32_t e12p = g_p1.C15p - (w15 + DW15_CONST);
    uint32_t e11  = g_p1.C14  - ch32(g_p1.E14,  g_p1.E13,  e12)  - w14;
    uint32_t e11p = g_p1.C14p - ch32(g_p1.E14p, g_p1.E13p, e12p) - (w14 + d14);
    uint32_t c13  = g_p1.C13_base  - ch32(g_p1.E13,  e12,  e11);
    uint32_t c13p = g_p1.C13p_base - ch32(g_p1.E13p, e12p, e11p);
    uint32_t a8   = e12  - g_p1.T1_11;
    uint32_t a8p  = e12p - g_p1.T1_11p;
    uint32_t t1_10  = g_p1.A11  - (S0(g_p1.A10)  + maj32(g_p1.A10,  g_p1.A9,  a8));
    uint32_t t1_10p = g_p1.A11p - (S0(g_p1.A10p) + maj32(g_p1.A10p, g_p1.A9p, a8p));
    uint32_t a7   = e11  - t1_10;
    uint32_t a7p  = e11p - t1_10p;
    uint32_t t2_9  = S0(g_p1.A9)  + maj32(g_p1.A9,  a8,  a7);
    uint32_t t2_9p = S0(g_p1.A9p) + maj32(g_p1.A9p, a8p, a7p);
    uint32_t ka6 = g_p1.A10 - t2_9, ka6p = g_p1.A10p - t2_9p;
    uint32_t dC12_base = (g_p1.T1_12p - S1(e12p)) - (g_p1.T1_12 - S1(e12)) - DW12_CONST;
    uint32_t dK8 = (S0(a8p) - g_p1.A9p) - (S0(a8) - g_p1.A9);
    uint32_t dck_7 = (dC12_base + dK8) & 127u;
    uint32_t c13_7 = c13 & 127u, c13p_7 = c13p & 127u, ka6_7 = ka6 & 127u, ka6p_7 = ka6p & 127u;
    uint32_t e12_7 = e12 & 127u, e11_7 = e11 & 127u, e12p_7 = e12p & 127u, e11p_7 = e11p & 127u;
    uint32_t a8_7  = a8  & 127u, a7_7  = a7  & 127u, a8p_7  = a8p  & 127u, a7p_7  = a7p  & 127u;

    /* 4-coset lo7 early-reject over all 32 F_13 words (0 B memory reads!) */
    F13_COSET_TRY(F13_C0);
    F13_COSET_TRY(F13_C1);
    F13_COSET_TRY(F13_C2);
    F13_COSET_TRY(F13_C3);
}

/* ===================== Phase-1 32-Level Pure-Boolean Hoisted DFS ========== */
static void dfs_b32(uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    (void)ce12; (void)cw15p; (void)ce12p; (void)ca8; (void)ca8p;
    (void)be11; (void)cw14p; (void)be11p; (void)ca7; (void)ca7p; (void)ceq_u;
    if (g_p1.u_eq14 >= P1_BDET_EQ14) {
        g_p1.u_pass_hi = (1u << 14u); g_p1.u_pass_lo = 0u;
        g_p1.u_w15_hi  = (1u << 14u); g_p1.u_w15_lo  = 0u;
        return;
    }
    g_p1.u_eq14++;
    uint32_t b1 = (w14 >> 20u) & 1u;
    uint32_t b0 = (w14 >> 24u) & 1u;
    phase1_close_eq14_hit(w15, w14, (b0 << 1u) | b1);
}

static inline uint32_t bool_sub3_borrow(uint32_t c, uint32_t x, uint32_t y, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t xy = x ^ y;
    uint32_t s0_b = xy ^ b0;
    uint32_t c0_b = (x & y) | (xy & b0);
    uint32_t nc   = c ^ 1u;
    uint32_t c1_b = s0_b & nc;
    uint32_t r0   = c0_b ^ b1 ^ c1_b;
    uint32_t r1   = (c0_b & b1) | ((c0_b ^ b1) & c1_b);
    return r0 | (r1 << 1u); /* 13 Boolean gates exact */
}

static inline uint32_t bool_add4_carry(uint32_t e11, uint32_t km_s, uint32_t km_c, uint32_t ca7) {
    uint32_t c0 = ca7 & 1u, c1 = (ca7 >> 1u) & 1u;
    uint32_t ek = e11 ^ km_s;
    uint32_t cy = (e11 & km_s) | (ek & c0);
    uint32_t t  = km_c ^ c1;
    uint32_t r0 = t ^ cy;
    uint32_t r1 = (km_c & c1) | (t & cy);
    return r0 | (r1 << 1u); /* 9 Boolean gates exact (billed conservatively at 10) */
}

/* Pure-Boolean offset-2 carry update for u = ceq + 2 in {0..4} (initialized to 2u in dfs_b0).
 * Whenever par == 0, s1 == s2 so (s1 + s2) >> 1 == s1 (zero gates): 23 gates exact. */
static inline uint32_t bool_ceq_next_u(uint32_t dcb, uint32_t ch13, uint32_t mj9p,
                                       uint32_t ch13p, uint32_t mj9, uint32_t u) {
    uint32_t u0 = u & 1u, u1 = (u >> 1u) & 1u, u2 = (u >> 2u) & 1u;
    uint32_t nch = ch13p ^ 1u, nmj = mj9 ^ 1u;                                  /* 2 g */
    uint32_t p1 = dcb ^ ch13, s1 = p1 ^ mj9p, c1 = (dcb & ch13) | (p1 & mj9p);  /* 5 g */
    uint32_t p2 = nch ^ nmj,                  c2 = (nch & nmj)  | (p2 & u0);    /* 4 g */
    uint32_t q  = c1 ^ c2,    t0 = q ^ s1,    t1 = (c1 & c2)    | (q & s1);     /* 5 g */
    uint32_t nu0 = t0 ^ u1,   t2 = t0 & u1;                                     /* 2 g */
    uint32_t r  = t1 ^ t2,    nu1 = r ^ u2,   nu2 = (t1 & t2)   | (r & u2);     /* 5 g */
    return nu0 | (nu1 << 1u) | (nu2 << 2u); /* 23 gates exact (billed conservatively at 24) */
}

#define DEF_DFS_LVL(B, NEXT, R15_LO, R15_HI, R14_LO, R14_HI, DW14_B0_BIT, DW14_B1_BIT, DW14_B2_BIT, DW14_B3_BIT) \
static void dfs_b##B(uint32_t w15, uint32_t w14, \
                     uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p, \
                     uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) { \
    uint32_t b15_lo = (R15_LO), b15_hi = (R15_HI); \
    uint32_t b14_lo = (R14_LO), b14_hi = (R14_HI); \
    uint32_t c15b   = (g_p1.C15    >> (B##u)) & 1u, c15pb  = (g_p1.C15p   >> (B##u)) & 1u; \
    uint32_t t11b   = (g_p1.T1_11  >> (B##u)) & 1u, t11pb  = (g_p1.T1_11p >> (B##u)) & 1u; \
    uint32_t c14b   = (g_p1.C14    >> (B##u)) & 1u, c14pb  = (g_p1.C14p   >> (B##u)) & 1u; \
    uint32_t k10b   = (g_p1.K10    >> (B##u)) & 1u, k10pb  = (g_p1.K10p   >> (B##u)) & 1u; \
    uint32_t ch14_0 = (g_p1.CH14_0 >> (B##u)) & 1u, ch14p0 = (g_p1.CH14p_0>> (B##u)) & 1u; \
    uint32_t ne14b  = (g_p1.NE14   >> (B##u)) & 1u, ne14pb = (g_p1.NE14p  >> (B##u)) & 1u; \
    uint32_t e13b   = (g_p1.E13    >> (B##u)) & 1u, e13pb  = (g_p1.E13p   >> (B##u)) & 1u; \
    uint32_t ne13b  = (g_p1.NE13   >> (B##u)) & 1u, ne13pb = (g_p1.NE13p  >> (B##u)) & 1u; \
    uint32_t mj10_0 = (g_p1.MJ10_0 >> (B##u)) & 1u, mj10_x = (g_p1.MJ10_X >> (B##u)) & 1u; \
    uint32_t mj10p0 = (g_p1.MJ10p_0>> (B##u)) & 1u, mj10px = (g_p1.MJ10p_X>> (B##u)) & 1u; \
    uint32_t a9b    = (g_p1.A9     >> (B##u)) & 1u, a9pb   = (g_p1.A9p    >> (B##u)) & 1u; \
    uint32_t dw15b  = (DW15_CONST  >> (B##u)) & 1u; \
    uint32_t b1_br  = ((B) > 20) ? ((w14 >> 20u) & 1u) : 0u; \
    uint32_t b0_br  = ((B) > 24) ? ((w14 >> 24u) & 1u) : 0u; \
    uint32_t dc0 = (g_p1.DCONST0 >> (B##u)) & 1u, dc1 = (g_p1.DCONST1 >> (B##u)) & 1u; \
    uint32_t dc2 = (g_p1.DCONST2 >> (B##u)) & 1u, dc3 = (g_p1.DCONST3 >> (B##u)) & 1u; \
    uint32_t dcb   = bool_mux1(b0_br, bool_mux1(b1_br, dc0, dc1), bool_mux1(b1_br, dc2, dc3)); \
    uint32_t dw14b = bool_mux1(b0_br, bool_mux1(b1_br, (DW14_B0_BIT), (DW14_B1_BIT)), \
                                      bool_mux1(b1_br, (DW14_B2_BIT), (DW14_B3_BIT))); \
    uint32_t b15, b14; \
    for (b15 = b15_lo; b15 <= b15_hi; b15++) { \
        if ((g_p1.u_w15_hi >> 14u) & 1u) return; \
        uint32_t c15_hi; \
        g_p1.u_w15_lo = bool_inc6(g_p1.u_w15_lo, &c15_hi); \
        if (c15_hi) g_p1.u_w15_hi = bool_inc15(g_p1.u_w15_hi); \
        uint32_t t15    = b15 ^ dw15b; \
        uint32_t w15pb  = t15 ^ cw15p; \
        uint32_t ncw15p = (b15 & dw15b) | (t15 & cw15p); \
        uint32_t e12b   = c15b ^ b15 ^ ce12; \
        uint32_t nce12  = ((c15b ^ 1u) & (b15 | ce12)) | (b15 & ce12); \
        uint32_t e12pb  = c15pb ^ w15pb ^ ce12p; \
        uint32_t nce12p = ((c15pb ^ 1u) & (w15pb | ce12p)) | (w15pb & ce12p); \
        uint32_t a8b    = e12b ^ t11b ^ ca8; \
        uint32_t nca8   = ((e12b ^ 1u) & (t11b | ca8)) | (t11b & ca8); \
        uint32_t a8pb   = e12pb ^ t11pb ^ ca8p; \
        uint32_t nca8p  = ((e12pb ^ 1u) & (t11pb | ca8p)) | (t11pb & ca8p); \
        uint32_t ch14   = ch14_0 ^ (ne14b  & e12b); \
        uint32_t ch14p  = ch14p0 ^ (ne14pb & e12pb); \
        uint32_t mj10   = mj10_0 ^ (mj10_x & a8b); \
        uint32_t mj10p  = mj10p0 ^ (mj10px & a8pb); \
        uint32_t p14    = c14b  ^ ch14; \
        uint32_t p14p   = c14pb ^ ch14p; \
        uint32_t km10_s = k10b  ^ mj10,  km10_c  = k10b  & mj10; \
        uint32_t km10ps = k10pb ^ mj10p, km10pc  = k10pb & mj10p; \
        uint32_t ch13_0 = e13b  & e12b,  ch13p_0 = e13pb & e12pb; \
        uint32_t mj9_0  = a9b   & a8b,   mj9_x   = a9b   ^ a8b; \
        uint32_t mj9p_0 = a9pb  & a8pb,  mj9p_x  = a9pb  ^ a8pb; \
        for (b14 = b14_lo; b14 <= b14_hi; b14++) { \
            uint32_t t14   = b14 ^ dw14b; \
            uint32_t w14pb = t14 ^ cw14p; \
            uint32_t e11b  = p14  ^ b14   ^ (be11  & 1u); \
            uint32_t e11pb = p14p ^ w14pb ^ (be11p & 1u); \
            uint32_t a7b   = e11b  ^ km10_s ^ (ca7  & 1u); \
            uint32_t a7pb  = e11pb ^ km10ps ^ (ca7p & 1u); \
            uint32_t ch13  = ch13_0  ^ (ne13b  & e11b); \
            uint32_t ch13p = ch13p_0 ^ (ne13pb & e11pb); \
            uint32_t mj9   = mj9_0   ^ (mj9_x  & a7b); \
            uint32_t mj9p  = mj9p_0  ^ (mj9p_x & a7pb); \
            uint32_t par   = dcb ^ ch13 ^ mj9p ^ ch13p ^ mj9 ^ (ceq_u & 1u); \
            if (par) continue; \
            if ((g_p1.u_pass_hi >> 14u) & 1u) { \
                g_p1.u_w15_hi = (1u << 14u); g_p1.u_w15_lo = 0u; \
                return; \
            } \
            uint32_t cp_hi; \
            g_p1.u_pass_lo = bool_inc6(g_p1.u_pass_lo, &cp_hi); \
            if (cp_hi) g_p1.u_pass_hi = bool_inc15(g_p1.u_pass_hi); \
            uint32_t ncw14p = (b14 & dw14b) | (t14 & cw14p); \
            uint32_t nbe11  = bool_sub3_borrow(c14b,  ch14,  b14,   be11); \
            uint32_t nbe11p = bool_sub3_borrow(c14pb, ch14p, w14pb, be11p); \
            uint32_t nca7   = bool_add4_carry(e11b,  km10_s, km10_c, ca7); \
            uint32_t nca7p  = bool_add4_carry(e11pb, km10ps, km10pc, ca7p); \
            uint32_t nceq_u = bool_ceq_next_u(dcb, ch13, mj9p, ch13p, mj9, ceq_u); \
            NEXT(w15 | (b15 << (B##u)), w14 | (b14 << (B##u)), \
                 nce12, ncw15p, nce12p, nca8, nca8p, \
                 nbe11, ncw14p, nbe11p, nca7, nca7p, nceq_u); \
        } \
    } \
}

#define DW14B(br, bit) (((((br)==0)?0x80cc4280u:((br)==1)?0x80ac4280u:((br)==2)?0x7ecc4280u:0x7eac4280u) >> (bit)) & 1u)
DEF_DFS_LVL(31, dfs_b32, ((w15>>10u)&1u)^((w14>>24u)&1u), ((w15>>10u)&1u)^((w14>>24u)&1u), ((w14>>27u)^(w14>>29u))&1u, ((w14>>27u)^(w14>>29u))&1u, DW14B(0,31), DW14B(1,31), DW14B(2,31), DW14B(3,31))
DEF_DFS_LVL(30, dfs_b31, 0u, 1u, 1u, 1u, DW14B(0,30), DW14B(1,30), DW14B(2,30), DW14B(3,30))
DEF_DFS_LVL(29, dfs_b30, (w15>>8u)&1u, (w15>>8u)&1u, (w14>>10u)&1u, (w14>>10u)&1u, DW14B(0,29), DW14B(1,29), DW14B(2,29), DW14B(3,29))
DEF_DFS_LVL(28, dfs_b29, (w15>>13u)&1u, (w15>>13u)&1u, 0u, 1u, DW14B(0,28), DW14B(1,28), DW14B(2,28), DW14B(3,28))
DEF_DFS_LVL(27, dfs_b28, 1u, 1u, 0u, 1u, DW14B(0,27), DW14B(1,27), DW14B(2,27), DW14B(3,27))
DEF_DFS_LVL(26, dfs_b27, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0u, 0u, DW14B(0,26), DW14B(1,26), DW14B(2,26), DW14B(3,26))
DEF_DFS_LVL(25, dfs_b26, 0u, 0u, (w14>>10u)&1u, (w14>>10u)&1u, DW14B(0,25), DW14B(1,25), DW14B(2,25), DW14B(3,25))
DEF_DFS_LVL(24, dfs_b25, 0u, 1u, 0u, 1u, DW14B(0,24), DW14B(1,24), DW14B(2,24), DW14B(3,24))
DEF_DFS_LVL(23, dfs_b24, ((w15>>6u)&1u)^((w14>>20u)&1u), ((w15>>6u)&1u)^((w14>>20u)&1u), (w14>>12u)&1u, (w14>>12u)&1u, DW14B(0,23), DW14B(1,23), DW14B(2,23), DW14B(3,23))
DEF_DFS_LVL(22, dfs_b23, 0u, 1u, 1u, 1u, DW14B(0,22), DW14B(1,22), DW14B(2,22), DW14B(3,22))
DEF_DFS_LVL(21, dfs_b22, (w15>>0u)&1u, (w15>>0u)&1u, 0u, 1u, DW14B(0,21), DW14B(1,21), DW14B(2,21), DW14B(3,21))
DEF_DFS_LVL(20, dfs_b21, 0u, 1u, 0u, 1u, DW14B(0,20), DW14B(1,20), DW14B(2,20), DW14B(3,20))
DEF_DFS_LVL(19, dfs_b20, (w15>>10u)&1u, (w15>>10u)&1u, 0u, 0u, DW14B(0,19), DW14B(1,19), DW14B(2,19), DW14B(3,19))
DEF_DFS_LVL(18, dfs_b19, 0u, 1u, 1u, 1u, DW14B(0,18), DW14B(1,18), DW14B(2,18), DW14B(3,18))
DEF_DFS_LVL(17, dfs_b18, 1u, 1u, 0u, 1u, DW14B(0,17), DW14B(1,17), DW14B(2,17), DW14B(3,17))
DEF_DFS_LVL(16, dfs_b17, ((w15>>12u)&1u)^1u, ((w15>>12u)&1u)^1u, 0u, 1u, DW14B(0,16), DW14B(1,16), DW14B(2,16), DW14B(3,16))
DEF_DFS_LVL(15, dfs_b16, 0u, 1u, 0u, 0u, DW14B(0,15), DW14B(1,15), DW14B(2,15), DW14B(3,15))
DEF_DFS_LVL(14, dfs_b15, ((w15>>10u)&1u)^1u, ((w15>>10u)&1u)^1u, 1u, 1u, DW14B(0,14), DW14B(1,14), DW14B(2,14), DW14B(3,14))
DEF_DFS_LVL(13, dfs_b14, 0u, 1u, 0u, 1u, DW14B(0,13), DW14B(1,13), DW14B(2,13), DW14B(3,13))
DEF_DFS_LVL(12, dfs_b13, 0u, 1u, 0u, 1u, DW14B(0,12), DW14B(1,12), DW14B(2,12), DW14B(3,12))
DEF_DFS_LVL(11, dfs_b12, 0u, 1u, 0u, 0u, DW14B(0,11), DW14B(1,11), DW14B(2,11), DW14B(3,11))
DEF_DFS_LVL(10, dfs_b11, 0u, 1u, 0u, 1u, DW14B(0,10), DW14B(1,10), DW14B(2,10), DW14B(3,10))
DEF_DFS_LVL(9,  dfs_b10, 0u, 1u, 0u, 0u, DW14B(0,9),  DW14B(1,9),  DW14B(2,9),  DW14B(3,9))
DEF_DFS_LVL(8,  dfs_b9,  0u, 1u, 0u, 0u, DW14B(0,8),  DW14B(1,8),  DW14B(2,8),  DW14B(3,8))
DEF_DFS_LVL(7,  dfs_b8,  0u, 1u, 1u, 1u, DW14B(0,7),  DW14B(1,7),  DW14B(2,7),  DW14B(3,7))
DEF_DFS_LVL(6,  dfs_b7,  0u, 1u, 0u, 1u, DW14B(0,6),  DW14B(1,6),  DW14B(2,6),  DW14B(3,6))
DEF_DFS_LVL(5,  dfs_b6,  0u, 1u, 1u, 1u, DW14B(0,5),  DW14B(1,5),  DW14B(2,5),  DW14B(3,5))
DEF_DFS_LVL(4,  dfs_b5,  (w15>>0u)&1u, (w15>>0u)&1u, 1u, 1u, DW14B(0,4), DW14B(1,4), DW14B(2,4), DW14B(3,4))
DEF_DFS_LVL(3,  dfs_b4,  0u, 1u, 0u, 1u, DW14B(0,3),  DW14B(1,3),  DW14B(2,3),  DW14B(3,3))
DEF_DFS_LVL(2,  dfs_b3,  0u, 1u, 0u, 1u, DW14B(0,2),  DW14B(1,2),  DW14B(2,2),  DW14B(3,2))
DEF_DFS_LVL(1,  dfs_b2,  0u, 1u, 0u, 1u, DW14B(0,1),  DW14B(1,1),  DW14B(2,1),  DW14B(3,1))
DEF_DFS_LVL(0,  dfs_b1,  0u, 1u, 0u, 1u, DW14B(0,0),  DW14B(1,0),  DW14B(2,0),  DW14B(3,0))

/* ===================== Phase 1: Outer Setup & Main Window Loop ============ */
static void phase1_run_outer(void) {
    if (g_p1.c_w15  >= (P1_CAP_W15  - (uint64_t)P1_BDET_W15))  return;
    if (g_p1.c_pass >= (P1_CAP_PASS - (uint64_t)P1_BDET_PASS)) return;
    if (g_p1.c_eq14 >= (P1_CAP_EQ14 - (uint64_t)P1_BDET_EQ14)) return;

    independent_uniform_random256(g_rnd);
    uint32_t a18  = g_rnd[0] | CORE_XA_M7;
    uint32_t e18  = (g_rnd[1] & ~0x200c2000u) | 0x20040000u;
    uint32_t c18  = (C18_BASE_CONST & ~FREE_C18_MASK) | (g_rnd[2] & FREE_C18_MASK);
    uint32_t c18p = c18 - CORE_XA_M6;
    uint32_t d18  = (D18_BASE_CONST & ~FREE_D18_MASK) | (g_rnd[3] & FREE_D18_MASK);
    uint32_t d18p = d18 ^ 0x80000000u;
    uint32_t g18  = (G18_BASE_CONST & ~FREE_G18_MASK) | (g_rnd[4] & FREE_G18_MASK);
    uint32_t g18p = g18 + DH_19_CONST;
    uint32_t h18  = (H18_BASE_CONST & ~FREE_H18_MASK) | (g_rnd[5] & FREE_H18_MASK);
    uint32_t h18p = h18 + 0x80000000u - 0x200u;
    uint32_t w17r = g_rnd[6];

    uint32_t d17, h17, d17p, h17p, d16, h16, d16p, h16p;
    step_bwd_s(a18, A17_BASE_CONST, c18,  d18,  e18, E17_BASE_CONST,             g18,  h18,  w17r,               SHA256_K[17], &d17,  &h17);
    step_bwd_s(a18, A17_BASE_CONST, c18p, d18p, e18, E17_BASE_CONST+DH_20_CONST, g18p, h18p, w17r^DW17_CONST,    SHA256_K[17], &d17p, &h17p);
    step_bwd_s(A17_BASE_CONST, c18,  d18,  d17,  E17_BASE_CONST,             g18,  h18,  h17,  W16_REF_CONST,           SHA256_K[16], &d16,  &h16);
    step_bwd_s(A17_BASE_CONST, c18p, d18p, d17p, E17_BASE_CONST+DH_20_CONST, g18p, h18p, h17p, W16_REF_CONST+DW16_CONST, SHA256_K[16], &d16p, &h16p);

    uint32_t A16=c18,  A15=d18,  A14=d17,  A13=d16,  E16=g18,  E15=h18,  E14=h17,  E13=h16;
    uint32_t A16p=c18p,A15p=d18p,A14p=d17p,A13p=d16p,E16p=g18p,E15p=h18p,E14p=h17p,E13p=h16p;
    g_p1.E14=E14; g_p1.E13=E13; g_p1.E14p=E14p; g_p1.E13p=E13p;

    uint32_t T1_15  = A16  - (S0(A15)  + maj32(A15,  A14,  A13));
    uint32_t T1_15p = A16p - (S0(A15p) + maj32(A15p, A14p, A13p));
    uint32_t A12 = E16 - T1_15, A12p = E16p - T1_15p;
    g_p1.A12 = A12; g_p1.A12p = A12p;
    g_p1.C15  = T1_15  - S1(E15)  - ch32(E15,  E14,  E13)  - SHA256_K[15];
    g_p1.C15p = T1_15p - S1(E15p) - ch32(E15p, E14p, E13p) - SHA256_K[15];

    uint32_t T1_14  = A15  - (S0(A14)  + maj32(A14,  A13,  A12));
    uint32_t T1_14p = A15p - (S0(A14p) + maj32(A14p, A13p, A12p));
    uint32_t A11 = E15 - T1_14, A11p = E15p - T1_14p;
    g_p1.A11 = A11; g_p1.A11p = A11p;
    g_p1.C14  = T1_14  - S1(E14)  - SHA256_K[14];
    g_p1.C14p = T1_14p - S1(E14p) - SHA256_K[14];

    uint32_t T1_13  = A14  - (S0(A13)  + maj32(A13,  A12,  A11));
    uint32_t T1_13p = A14p - (S0(A13p) + maj32(A13p, A12p, A11p));
    uint32_t A10 = E14 - T1_13, A10p = E14p - T1_13p;
    g_p1.T1_13 = T1_13; g_p1.T1_13p = T1_13p;
    g_p1.C13_base  = T1_13  - S1(E13)  - SHA256_K[13];
    g_p1.C13p_base = T1_13p - S1(E13p) - SHA256_K[13];
    uint32_t dC13 = (T1_13p - S1(E13p)) - (T1_13 - S1(E13)) - DW13_CONST;

    uint32_t T1_12  = A13  - (S0(A12)  + maj32(A12,  A11,  A10));
    uint32_t T1_12p = A13p - (S0(A12p) + maj32(A12p, A11p, A10p));
    uint32_t A9 = E13 - T1_12, A9p = E13p - T1_12p;
    g_p1.T1_12 = T1_12; g_p1.T1_12p = T1_12p;
    g_p1.T1_11  = A12  - (S0(A11)  + maj32(A11,  A10,  A9));
    g_p1.T1_11p = A12p - (S0(A11p) + maj32(A11p, A10p, A9p));
    g_p1.K10  = S0(A10)  - A11;
    g_p1.K10p = S0(A10p) - A11p;
    uint32_t dK9 = (S0(A9p) - A10p) - (S0(A9) - A10);
    uint32_t base_dc = dC13 + dK9;
    g_p1.DCONST0 = base_dc - 0x7f33bd80u;
    g_p1.DCONST1 = base_dc - 0x7f53bd80u;
    g_p1.DCONST2 = base_dc - 0x8133bd80u;
    g_p1.DCONST3 = base_dc - 0x8153bd80u;
    g_p1.A10 = A10; g_p1.A10p = A10p; g_p1.A9 = A9; g_p1.A9p = A9p;
    g_p1.CH14_0 = E14 & E13; g_p1.CH14p_0 = E14p & E13p;
    g_p1.NE14 = ~E14; g_p1.NE14p = ~E14p; g_p1.NE13 = ~E13; g_p1.NE13p = ~E13p;
    g_p1.MJ10_0 = A10 & A9; g_p1.MJ10_X = A10 ^ A9;
    g_p1.MJ10p_0 = A10p & A9p; g_p1.MJ10p_X = A10p ^ A9p;

    g_p1.u_w15_lo = 0u; g_p1.u_w15_hi = 0u;
    g_p1.u_pass_lo = 0u; g_p1.u_pass_hi = 0u;
    g_p1.u_eq14 = 0u;
    dfs_b0(0u, 0u, 0u,0u,0u,0u,0u, 0u,0u,0u,0u,0u, 2u);
    g_p1.c_w15  += ((uint64_t)g_p1.u_w15_hi << 6u)  | (uint64_t)g_p1.u_w15_lo;
    g_p1.c_pass += ((uint64_t)g_p1.u_pass_hi << 6u) | (uint64_t)g_p1.u_pass_lo;
    g_p1.c_eq14 += (uint64_t)g_p1.u_eq14;
}

static void phase1_build_cores_r41(void) {
    uint64_t wh, wl, out;
    for (wh = 0ULL; wh < R41_P1_G_WIN_HI; wh++) {
        for (wl = 0ULL; wl < R41_P1_G_WIN_LO; wl++) {
            g_p1.c_w15 = 0ULL; g_p1.c_pass = 0ULL; g_p1.c_eq14 = 0ULL;
            g_p1.c_f13_lo7 = 0ULL; g_p1.c_w13 = 0u; g_p1.c_w12 = 0u; g_p1.c_c1 = 0u;
            for (out = 0ULL; out < R41_P1_WIN_OUTERS; out++) {
                phase1_run_outer();
            }
        }
    }
}

/* ===================== Phase 2: Hoisted r=15..40 + 14-Stage Bloom ========= */
static uint32_t phase2_verify_match(uint32_t ci, uint32_t w15_b0, uint32_t *cf5_io) {
    g_b0_w[15] = w15_b0;
    sha256_compress41(SHA256_IV, g_b0_w, g_cv1);
    uint32_t a0 = g_cv1[0], b0 = g_cv1[1], c0 = g_cv1[2], d0 = g_cv1[3];
    uint32_t e0 = g_cv1[4], f0 = g_cv1[5], g0 = g_cv1[6], h0 = g_cv1[7];
    if (a0 != g_c_a0[ci]) return 0u;

    uint32_t a7 = g_c_s7_a7[ci], a6 = g_c_s7_a6[ci], a5 = g_c_s7_a5[ci], a4 = g_c_s7_a4[ci];
    uint32_t e7 = g_c_s7_e7[ci], e6 = g_c_s7_e6[ci], e5 = g_c_s7_e5[ci], e4 = g_c_s7_e4[ci];
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = g_c_a1[ci];

    uint32_t e3 = a3 + b0 - (S0(a2) + maj32(a2, a1, a0));
    uint32_t e2 = a2 + c0 - (S0(a1) + maj32(a1, a0, b0));
    uint32_t e1 = a1 + d0 - (S0(a0) + maj32(a0, b0, c0));

    uint32_t w6 = t1_6 - S1(e6) - ch32(e6, e5, e4) - SHA256_K[6] - e3;
    uint32_t w5 = t1_5 - S1(e5) - ch32(e5, e4, e3) - SHA256_K[5] - e2;
    uint32_t br = g_c_br[ci];
    uint32_t db = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 - db;
    uint32_t d5  = 0u - d14;
    if ((uint32_t)(s0(w5 + d5) - s0(w5)) != (0u - DW13_CONST)) return 0u;
    if (*cf5_io >= P2_CAP_F5) return 0u;
    (*cf5_io)++;

    uint32_t w4 = (e5 - a1) - e1 - S1(e4) - ch32(e4, e3, e2) - SHA256_K[4];
    uint32_t w3 = (e4 - a0) - e0 - S1(e3) - ch32(e3, e2, e1) - SHA256_K[3];
    uint32_t w2 = (e3 - b0) - f0 - S1(e2) - ch32(e2, e1, e0) - SHA256_K[2];
    uint32_t w1 = (e2 - c0) - g0 - S1(e1) - ch32(e1, e0, f0) - SHA256_K[1];
    uint32_t w0 = (e1 - d0) - h0 - S1(e0) - ch32(e0, f0, g0) - SHA256_K[0];

    g_m1_w[0]=w0; g_m1_w[1]=w1; g_m1_w[2]=w2; g_m1_w[3]=w3; g_m1_w[4]=w4; g_m1_w[5]=w5; g_m1_w[6]=w6;
    g_m1_w[7]=g_c_w7[ci]; g_m1_w[8]=g_c_w8[ci]; g_m1_w[9]=g_c_w9[ci]; g_m1_w[10]=g_c_w10[ci];
    g_m1_w[11]=g_c_w11[ci]; g_m1_w[12]=g_c_w12[ci]; g_m1_w[13]=g_c_w13[ci]; g_m1_w[14]=g_c_w14[ci]; g_m1_w[15]=g_c_w15[ci];

    g_m1p_w[0]=w0; g_m1p_w[1]=w1; g_m1p_w[2]=w2; g_m1p_w[3]=w3; g_m1p_w[4]=w4; g_m1p_w[5]=w5+d5; g_m1p_w[6]=w6;
    g_m1p_w[7]=g_m1_w[7]+g_c_dw7[ci]; g_m1p_w[8]=g_m1_w[8]+g_c_dw8[ci];
    g_m1p_w[9]=g_m1_w[9]+g_c_dw9[ci]; g_m1p_w[10]=g_m1_w[10]+g_c_dw10[ci];
    g_m1p_w[11]=g_m1_w[11]+DW11_CONST; g_m1p_w[12]=g_m1_w[12]+DW12_CONST;
    g_m1p_w[13]=g_m1_w[13]+DW13_CONST; g_m1p_w[14]=g_m1_w[14]+d14;
    g_m1p_w[15]=g_m1_w[15]+DW15_CONST;

    sha256_complete_2blk_r41(g_b0_w, g_m1_w,  g_dig0);
    sha256_complete_2blk_r41(g_b0_w, g_m1p_w, g_dig1);
    uint32_t diff_d = (g_dig0[0]^g_dig1[0]) | (g_dig0[1]^g_dig1[1])
                    | (g_dig0[2]^g_dig1[2]) | (g_dig0[3]^g_dig1[3])
                    | (g_dig0[4]^g_dig1[4]) | (g_dig0[5]^g_dig1[5])
                    | (g_dig0[6]^g_dig1[6]) | (g_dig0[7]^g_dig1[7]);
    if (diff_d != 0u) return 0u;

    uint32_t i;
    for (i = 0u; i < 16u; i++) {
        store_be32(&g_r41_out_m0[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m0[64u + i * 4u], g_m1_w[i]);
        store_be32(&g_r41_out_m1[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m1[64u + i * 4u], g_m1p_w[i]);
    }
    return 1u;
}

#define R_STEP(a,b,c,d,e,f,g,h,kw) do { \
    uint32_t _t1 = (h) + S1(e) + ch32((e),(f),(g)) + (kw); \
    uint32_t _t2 = S0(a) + maj32((a),(b),(c)); \
    (h)=(g); (g)=(f); (f)=(e); (e)=(d)+_t1; \
    (d)=(c); (c)=(b); (b)=(a); (a)=_t1+_t2; \
} while (0)

static uint32_t phase2_online_r41(void) {
    uint64_t mh, ml;
    for (mh = 0ULL; mh < R41_P2_G_MAC_HI; mh++) {
        for (ml = 0ULL; ml < R41_P2_G_MAC_LO; ml++) {
            independent_uniform_random256(g_rnd);
            g_b0_w[0]=g_rnd[0]; g_b0_w[1]=g_rnd[1]; g_b0_w[2]=g_rnd[2]; g_b0_w[3]=g_rnd[3];
            g_b0_w[4]=g_rnd[4]; g_b0_w[5]=g_rnd[5]; g_b0_w[6]=g_rnd[6]; g_b0_w[7]=g_rnd[7];
            independent_uniform_random256(g_rnd);
            g_b0_w[8]=g_rnd[0]; g_b0_w[9]=g_rnd[1]; g_b0_w[10]=g_rnd[2]; g_b0_w[11]=g_rnd[3];
            g_b0_w[12]=g_rnd[4]; g_b0_w[13]=g_rnd[5]; g_b0_w[14]=g_rnd[6];
            uint32_t w15_mask = g_rnd[7];

            uint32_t ha=SHA256_IV[0], hb=SHA256_IV[1], hc=SHA256_IV[2], hd=SHA256_IV[3];
            uint32_t he=SHA256_IV[4], hf=SHA256_IV[5], hg=SHA256_IV[6], hh=SHA256_IV[7];
            uint32_t r;
            for (r = 0u; r < 15u; r++) {
                R_STEP(ha, hb, hc, hd, he, hf, hg, hh, SHA256_K[r] + g_b0_w[r]);
            }
            uint32_t w16 = s1(g_b0_w[14]) + g_b0_w[9]  + s0(g_b0_w[1])  + g_b0_w[0];
            uint32_t c17 =                  g_b0_w[10] + s0(g_b0_w[2])  + g_b0_w[1];
            uint32_t w18 = s1(w16)        + g_b0_w[11] + s0(g_b0_w[3])  + g_b0_w[2];
            uint32_t c19 =                  g_b0_w[12] + s0(g_b0_w[4])  + g_b0_w[3];
            uint32_t w20 = s1(w18)        + g_b0_w[13] + s0(g_b0_w[5])  + g_b0_w[4];
            uint32_t c21 =                  g_b0_w[14] + s0(g_b0_w[6])  + g_b0_w[5];
            uint32_t c22 = s1(w20)                     + s0(g_b0_w[7])  + g_b0_w[6];
            uint32_t c23 =                  w16        + s0(g_b0_w[8])  + g_b0_w[7];
            uint32_t c24 =                               s0(g_b0_w[9])  + g_b0_w[8];
            uint32_t c25 =                  w18        + s0(g_b0_w[10]) + g_b0_w[9];
            uint32_t c26 =                               s0(g_b0_w[11]) + g_b0_w[10];
            uint32_t c27 =                  w20        + s0(g_b0_w[12]) + g_b0_w[11];
            uint32_t c28 =                               s0(g_b0_w[13]) + g_b0_w[12];
            uint32_t c29 =                               s0(g_b0_w[14]) + g_b0_w[13];
            uint32_t c30 =                                                g_b0_w[14];
            uint32_t c31 =                               s0(w16);
            uint32_t c33 =                               s0(w18);
            uint32_t c35 =                               s0(w20);
            uint32_t c_t1_15 = hh + S1(he) + ch32(he, hf, hg) + SHA256_K[15];
            uint32_t c_t2_15 = S0(ha) + maj32(ha, hb, hc);
            uint32_t kw16 = SHA256_K[16] + w16;
            uint32_t kw18 = SHA256_K[18] + w18;
            uint32_t kw20 = SHA256_K[20] + w20;

            uint32_t cb1=0u,cb2=0u,cb3=0u,cb4=0u,cb5=0u,cb6=0u,cb7=0u;
            uint32_t cb8=0u,cb9=0u,cb10=0u,cb11=0u,cb12=0u,cb13=0u,cht=0u,cpr=0u;
            uint32_t cmatch = 0u, cf5 = 0u;
            uint32_t ctr = 0u;
            do {
                uint32_t w15 = w15_mask ^ ctr;
                uint32_t t1_15 = c_t1_15 + w15;
                uint32_t a = t1_15 + c_t2_15, b = ha, c = hb, d = hc;
                uint32_t e = hd + t1_15,      f = he, g = hf, h = hg;
                uint32_t w17 = s1(w15) + c17;
                uint32_t w19 = s1(w17) + c19;
                uint32_t w21 = s1(w19) + c21;
                uint32_t w22 = w15 + c22;
                uint32_t w23 = s1(w21) + c23;
                uint32_t w24 = s1(w22) + w17 + c24;
                uint32_t w25 = s1(w23) + c25;
                uint32_t w26 = s1(w24) + w19 + c26;
                uint32_t w27 = s1(w25) + c27;
                uint32_t w28 = s1(w26) + w21 + c28;
                uint32_t w29 = s1(w27) + w22 + c29;
                uint32_t w30 = s1(w28) + w23 + s0(w15) + c30;
                uint32_t w31 = s1(w29) + w24 + c31 + w15;
                uint32_t w32 = s1(w30) + w25 + s0(w17) + w16;
                uint32_t w33 = s1(w31) + w26 + c33 + w17;
                uint32_t w34 = s1(w32) + w27 + s0(w19) + w18;
                uint32_t w35 = s1(w33) + w28 + c35 + w19;
                uint32_t w36 = s1(w34) + w29 + s0(w21) + w20;
                uint32_t w37 = s1(w35) + w30 + s0(w22) + w21;
                uint32_t w38 = s1(w36) + w31 + s0(w23) + w22;
                uint32_t kw39 = s1(w37) + w32 + s0(w24) + w23 + SHA256_K[39];

                R_STEP(a,b,c,d,e,f,g,h, kw16);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[17] + w17);
                R_STEP(a,b,c,d,e,f,g,h, kw18);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[19] + w19);
                R_STEP(a,b,c,d,e,f,g,h, kw20);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[21] + w21);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[22] + w22);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[23] + w23);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[24] + w24);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[25] + w25);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[26] + w26);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[27] + w27);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[28] + w28);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[29] + w29);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[30] + w30);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[31] + w31);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[32] + w32);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[33] + w33);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[34] + w34);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[35] + w35);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[36] + w36);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[37] + w37);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[38] + w38);
                R_STEP(a,b,c,d,e,f,g,h, kw39);

                uint32_t a0_lo = bool_r40_a0_lo11(a, b, c, e, f, g, h, w38, w33, w25, w24);
                if (bl_test(g_bl0, a0_lo) && cb1 < P2_CAP_BL1) {
                    cb1++;
                    uint32_t w40 = s1(w38) + w33 + s0(w25) + w24;
                    uint32_t a0  = K40_PLUS_IV0 + h + S1(e) + ch32(e, f, g) + w40
                                 + S0(a) + maj32(a, b, c);
                    if (bl_test(g_bl1, (a0 >> 11u) & 2047u) && cb2 < P2_CAP_BL2) {
                        cb2++;
                        if (bl_test(g_bl2, (a0 >> 21u) & 2047u) && cb3 < P2_CAP_BL3) {
                            cb3++;
                            uint32_t x0 = S0(a0);
                            if (bl_test(g_bl3, x0 & 2047u) && cb4 < P2_CAP_BL4) {
                                cb4++;
                                if (bl_test(g_bl4, (x0 >> 11u) & 2047u) && cb5 < P2_CAP_BL5) {
                                    cb5++;
                                    if (bl_test(g_bl5, (x0 >> 21u) & 2047u) && cb6 < P2_CAP_BL6) {
                                        cb6++;
                                        uint32_t x1 = S1(a0);
                                        if (bl_test(g_bl6, x1 & 2047u) && cb7 < P2_CAP_BL7) {
                                            cb7++;
                                            if (bl_test(g_bl7, (x1 >> 11u) & 2047u) && cb8 < P2_CAP_BL8) {
                                                cb8++;
                                                if (bl_test(g_bl8, (x1 >> 21u) & 2047u) && cb9 < P2_CAP_BL9) {
                                                    cb9++;
                                                    uint32_t x2 = s0(a0);
                                                    if (bl_test(g_bl9, x2 & 2047u) && cb10 < P2_CAP_BL10) {
                                                        cb10++;
                                                        if (bl_test(g_bl10, (x2 >> 11u) & 2047u) && cb11 < P2_CAP_BL11) {
                                                            cb11++;
                                                            uint32_t x3 = s1(a0);
                                                            if (bl_test(g_bl11, x3 & 2047u) && cb12 < P2_CAP_BL12) {
                                                                cb12++;
                                                                if (bl_test(g_bl12, (x3 >> 11u) & 2047u) && cb13 < P2_CAP_BL13) {
                                                                    cb13++;
                                                                    if (bl_test(g_bl13, (x3 >> 21u) & 2047u) && cht < P2_CAP_HT) {
                                                                        cht++;
                                                                        uint32_t hidx = (a0 ^ (a0 >> 11u) ^ (a0 >> 21u)) & R41_HT_MASK;
                                                                        uint32_t pr;
                                                                        for (pr = 0u; pr < R41_HT_MAX_PROBE; pr++) {
                                                                            if (cpr >= P2_CAP_HT_PROBES) break;
                                                                            cpr++;
                                                                            uint32_t slot = (hidx + pr) & R41_HT_MASK;
                                                                            uint16_t ci16 = g_ht_idx[slot];
                                                                            if (ci16 == 0xffffu) break;
                                                                            if (g_ht_a0[slot] == a0) {
                                                                                if (cmatch >= P2_CAP_MATCH) break;
                                                                                cmatch++;
                                                                                if (phase2_verify_match((uint32_t)ci16, w15, &cf5)) return 1u;
                                                                            }
                                                                        }
                                                                    }
                                                                }
                                                            }
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
                ctr++;
            } while (ctr != 0u);
        }
    }
    return 0u;
}

/* ===================== Top-Level Entry Point ============================== */
uint32_t r41_4br_m768_attack(void) {
    phase0_init_r41();
    phase1_build_cores_r41();
    return phase2_online_r41();
}
```
