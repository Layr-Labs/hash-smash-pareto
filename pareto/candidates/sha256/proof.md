# SHA-256 r=41 Ordinary 2-Block Collision (`r41_4br_sf_m704` R7b: Sign-Flipped Route B `s=26` + 4-`DW12` `F_13[96]` + Zero-Truncation `rch_iter_next` + A-Priori Clipped Maurer-Pontil Holdout + `M_max=704` Disjoint 14-Stage Bloom)

## 1. Exact Target Definition & Headline Resource Bounds
- **Target Profile:** `sha256-r41-prefix-v1`, `ordinary-collision`, unmodified 41-round FIPS-180-4 SHA-256 (standard IV `0x6a09e667..0x5be0cd19`, standard message schedule `W[16..40]`, Davies-Meyer feed-forward on every block, FIPS-180-4 length padding `0x80 || 0x00*55 || 1024_be64` as block 3 for 128-byte 2-block messages `B_0 || M_1` and `B_0 || M_1'` with `M_1 != M_1'`).
- **Cost Model:** `hashsmash-gate-tm-v3` / `collision-gates-v3` (`hashsmash-gate-ledger-v3`, `D_41 = 62,927`, `N_41 = 70,987`, `memory_log2_bytes = 20` cap `1,048,576 B`, `success_probability >= 0.39`, `nonuniform_advice_log2_bytes = 0`).
- **Differential-Path Design Credit:** Ports R5's 4-branch hoisted BitSlice DFS and 14-stage `ab=11` Bloom architecture onto `b7af411c-baf7-48e7-ad2a-70ad710a9bb4`'s sign-flipped Route B `s=26` path (declared in dependencies JSON). Adds 4-`DW12` extension (`8`-coset `F_13[96]`, `2.94678x` `F_13*F_12` weight), strictly disjoint 14-stage Bloom slices, zero-recursion uncapped iterative `rch_iter_next` (`P1_CAP_RCH_NODES_WIN = 2^32`), all 6 Gate-Ledger-v3 accounting fixes (`GL-1..GL-6` plus `UC64`/`A64` `c_c2_global` hardening), hardened KATs (`KAT 3b` work-halt, `KAT 5b` 704/704 HT recall), and **a-priori clipped Maurer-Pontil (2009) Theorem 4 (`C = 2^-122`, no data-dependent range proxy)** on a fresh disjoint `8,192`-core panel (`ci = 100000..114335`).
- **Randomness & Advice Model:** Uses `independent_uniform_random256` (`0` gates). Hardcoded constants in `r41_4br_sf_m704.c` total `428 B < 1 KiB` (`196 B` `__const` + `200 B` `__literal8` + `32 B` `__literal16`: FIPS-180-4 `IV`/`K`, Route B path constants, `F_13[96]` anchors/generators), independent of instance size, justifying `nonuniform_advice_log2_bytes = 0`.
- **Headline Resource Summary:**
  - `M_max = 704` live cores (`ab = 10` core bank, 25 arrays incl. `g_c_dw12`; `ab = 11` open-addressing HT + 14-stage `ab = 6, w = 32` strictly disjoint Bloom cascade, deterministic occupancy `p_occ = 1 - exp(-704/2048) = 0.290894`).
  - `P1_G_WIN = 2^38 * 78,864,134,457 = 21,678,008,212,490,349,969,408` windows of `2^36` outers (`lam_eff = 666.000` under full **`+1.00 b` `H4` reserve**, `rho >= 0.500`).
  - `P2_G_MAC = 2^40 * 2,635,927,101,211 = 2,898,232,497,751,379,710,836,736` macros of `2^32` draws (`2^113.261448` draws total).
  - Exact Campbell Compound-Poisson `p_succ` on the fresh disjoint `8,192`-core (`4 * 2,048`) holdout panel (`ci = 100000..114335`, seed tag `0x20261229b7000000ULL`, CSV SHA-256 `de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e`, C source embedded verbatim in Section 8, after **`-2.0e-3`** pure-pairwise/Cantelli/Markov/Borel deduction; sum `8.376e-4` tail / `4.866e-4` thinning), evaluated at the 5-decimal `-log2 q` exponents using **fixed a-priori `C = 2^-122` (`20/8192` clipped) Maurer-Pontil (2009) Theorem 4 on `Y_i = min(q_i, C)`**:
    - Weighted mean (`2^-123.51472`): **`0.418036 >> 0.39`**
    - Worst `DW12` point (`0xffe05000`, `2^-123.52284`): **`0.416261 >> 0.39`**
    - Worst `DW12` Student-t 99.0% LCB (`2^-123.56063`): **`0.408058 >> 0.39`**
    - Worst `DW12` Student-t 99.9% LCB (`2^-123.57328`): **`0.405335 >> 0.39`**
    - Pooled `n = 8,192` clipped Maurer-Pontil (`delta = 0.01`, `2^-123.54881`): **`0.410613 >> 0.39`**
    - Worst `DW12` clipped Maurer-Pontil (`delta = 0.01`, `0xffe05000`, `2^-123.60274`): **`0.399037 >> 0.39`**
    - **Simultaneous 4-`DW12` Bonferroni clipped Maurer-Pontil (`delta = 0.0025`, `0xffe05000`, `2^-123.61649`): `0.396119 >> 0.39`** (`+0.006119` margin simultaneously across all 4 `DW12` strata!)
  - Unified Peak RAM (Apple Clang `-Os` arm64 freestanding build of `r41_4br_sf_m704.c`, `nm -u` = `_independent_uniform_random256` only, `0` non-literal shift amounts in C source, `45` compiler-lowered arm64 register-operand shifts, `0` FP arithmetic/conversion ops, `0` local arrays, `6` compiler-emitted `csel/cset/csinc` inside billed envelopes): **`203,228 B <= 1,048,576 B`** (`845,348 B` headroom, `memory_log2_bytes = 20`).

## 2. Sign-Flipped Route B `s=26` Path (`dW[6]=0`, 4-`DW12` `F_13[96]`, 148-Bit Outer Family)
### 2.1 Complete Modular Difference Schedule `dW[0..40]`
Messages `B_0 || M_1` and `B_0 || M_1'` share `B_0` (`CV_1 = compress41(IV, B_0)`). In block 2 (`M_1, M_1'`):

| Rounds `t` | Modular Difference `dW[t]` | Schedule / Cancellation Constraint |
|---|---|---|
| `0..4` | `0x00000000` | `dS_5 = 0` |
| `5` | `d5(br) = -dW[14](br)` (`0x81544180 - db`) | `ds0(W[5], d5) == -dW[13] = 0xdf37ef5e` (exact `2^32` `|F_5[B0..B3]| = 18,112`, `2^-17.85534` on all 4 branches) |
| `6` | `0x00000000` | `dW[21] = ds1(W[19])(=0) + ds0(W[6],0) + dW[5] + dW[14] = 0` identically (`|F_6| = 2^32`) |
| `7` | `-dW[16] - ds0(W[8], dW[8])` | `ds0(W[7], dW[7]) = -dW[15] = 0xf6020000` and `dE_3 = 0` |
| `8` | `0x80000000 - ds0(W[9], dW[9])` | `dE_4 = 0` (`E[#sols] = 1`) |
| `9` | `dW[16] - ds1(W[14], dW[14])` | `dE_5 = 0` (`E[#sols] = 1`) |
| `10` | `0x80000000 - ds1(W[15], dW[15])` | Iterative `rch_iter_next` (`has_maj=0`) for `dE_6 = d5` + Cycle 2 `ds0(W[10]) = -dW[9]` |
| `11` | `0x0c03b9a8` | Iterative `rch_iter_next` (`has_maj=1`) for `dA_3 = 0` + Cycle 1 `ds0(W[11]) = ds1(W[15])` |
| `12` | `{0xffdfd000, 0xffe05000, 0xffe03000, 0xffdfb000}` | Iterative `rch_iter_next` (`has_maj=1`) for `dA_4 = 0` + `ds0(W[12]) = 0xf3fc4658` (exact `|F_12| = 2,485,568 / 1,200,128 / 2,485,568 / 1,200,128`) |
| `13` | `0x20c810a2` | 96 distinct words in 8 `lo7` cosets (Group A `{0x78,79,7c,7d}`, Group B `{0x70,71,74,75}`), 3 target-slices x 4 words (`{0x80, 0x440000}`) |
| `14` | `0x7eabbe80 + ((b1<<21)|(b0<<25))` | 4-branch `F_14_sub0` (`8,192`/br), `|F_14| = 18,112`/br, `ds0(W[14]) = -dW[13]`, `b1 = W[14][20]^1, b0 = W[14][24]^1` |
| `15` | `0x09fe0000` | Hoisted `F_15_SUPER(c19=0, c26=0)` (`2^19`/br; 16 `ds1` classes, `32,768` each), `c19=0` & `c26=0` mandatory (`c19=1` kills `F_11`; `c26=1` cuts `F_10` 500x) |
| `16` | `0xeeffe000` | 64-way `25b-CG` set (`ds0 = 0xf6020000`, `ds1 = 0xf3fc4658`) over `b7 mk_s18` 148-bit outer family (`A18=0xaadf6ec0, E18=0x2a375b9e`) |
| `17` | `0x80000000` | `ds0(W[17]) = -dW[16]`, `ds1(W[17]) = -dW[12]` (same `lo12` for all 4 `DW12`s; `4/64` combined, `1/64` per `DW12`) |
| `18..25` | `0x00000000` | Local collision `S_18 -> S_26`, opposite-sign `r=19` carry cancellation (`2/64` vs `1/64`) |
| `26` | `0x80000000` | `dW[26] = dH_26 = 0x80000000` cancels at `r=26` (`dS_27 = 0`); `ds1(W[26])` matches `IMG8` pair (`1/8` per `(w13, dw12)`) |
| `27..40` | `0x00000000` | Deterministic quiet tail (`S_41' = S_41`, equal 256-bit 3-block padded digest) |

### 2.2 Key Structural Improvements Over R5, R6 & R7
1. **Zero-Truncation Iterative `rch_iter_next` (`P1_CAP_RCH_NODES_WIN = 2^32`):** Three non-aliasing static-stack iterative solvers (`g_rch12/11/10`, zero recursion, zero 16-solution cap) under shared `P1_CAP_RCH_NODES_WIN = 2^32` with **unconditional** `g_p1.c_rch_nodes++` at the top of `while (it->sp >= 0)`. `KAT 3` passes `200/200` strictly (`total_sols = 4,022,264`, `total_nodes = 34,759,433`); `KAT 3b` starts `1,000` below cap on a dense instance and verifies exact halt at `P1_CAP_RCH_NODES_WIN`.
2. **4-`DW12` `F_13[96]` Extension:** All 4 `DW12` values share `DW12 & 0x1fff == 0x1000` (identical `lo7` early-reject `bool_f13_lo7_nz`) and `-DW12 in IMG8`, giving total `(w13, w12)` weight `2 * 32 * (2,485,568 + 1,200,128) = 235,884,544` (`2.94678x` R5's `80,048,128`).
3. **Strictly Disjoint 14-Stage Bloom Slices:** Stages `0..9` take bits `0..10` and `11..21` of `(a0, S0(a0), S1(a0), s0(a0), s1(a0))`; stages `10..13` pack top `10/9/8/7` bits with `1/2/3/4` unused bits (`22..`) of the next word, eliminating bit-21 overlap completely. `KAT 5b` re-probes the HT for all `704` inserted `a0` keys (`704/704` exact recall).
4. **R7b Gate-Ledger-v3 Fixes (`GL-1..GL-6` + `UC64`/`A64` `c_c2_global`):**
   - `GL-1`: `RARE_RCH_SOLS_WIN = P1_CAP_RCH_NODES_WIN // 2 = 2^31` (every `b == 32u` return iter pairs uniquely with its own disjoint `b == 31u` push iter; `2^32 // 32` is NOT a valid backtracking bound).
   - `GL-2`: `p1_rch_step_bit32` bumped `60 -> 62` exact push-path bitops; `p1_rch_ctrl_ucmp32` adds `+(RARE_RCH_CALLS_WIN + RARE_RCH_SOLS_WIN)` for loop-exit `while (it->sp >= 0)` checks.
   - `GL-3`: `p1_rch_sols_ucmp32` no longer bills setup adds under `UC32`: moves `25` adds/call to `p1_rch_sols_add32` (`A32 = 154`) and `40` bitops/call to `p1_rch_sols_bit32` (`L32 = 32`); `c_c2_global` cap check moved to `UC64` (`p1_rch_cap_ucmp64`) and `c_c2_global++` moved to `A64` (`p1_rch_inc_add64`).
   - `GL-4`: `p1_eq14_int32_bit` bumped `71 -> 74` (`dfs_b32` 5 + `L773` `||` 1 + `L777-806` 68).
   - `GL-5`: `p2_mac_setup_alu` bumped `374 -> 388` (`154` adds + `218` bitops + `16` ucmps).
   - `GL-6`: `p2_bl_r40_hash_bit` adds `+sum(CAPS_BL[0:9]) = 1,774,714,880` for Stage 1..9 `& 2047u` masks (matching `p1_ins_bl_slice_bit` symmetry), and fixes stale `2^31` comments for `P1_CAP_RCH_NODES_WIN = 2^32`.
5. **R7b Unconditional Clipped Maurer-Pontil (2009) Theorem 4 Holdout:** Replaces R7's data-dependent range proxy with deterministic a-priori clipping constant **`C = 2^-122`** fixed BEFORE drawing a fresh disjoint `8,192`-core panel (`ci = 100000..114335`, zero overlap with R6 and R7). For `Y_i = min(q_i, C)`: (a) `0 <= Y_i <= q_i` holds pointwise so `E[q] >= E[Y]` unconditionally; (b) `0 <= Y_i <= C` holds pointwise so `C = 2^-122` is an exact a-priori bound on `Y_i`; (c) by Maurer & Pontil (2009, COLT, Theorem 4) applied to `Z_i = 1 - Y_i / C in [0, 1]`, with probability `>= 1 - delta`, `E[q] >= E[Y] >= mean(Y) - sqrt(2 * V_n(Y) * ln(2/delta) / n) - 7 * C * ln(2/delta) / (3 * (n - 1))`. Simultaneous 4-`DW12` Bonferroni (`delta = 0.0025`, union probability `>= 0.99` over ANY mixture of the 4 `DW12` values) clears `0.39` at **`0.396119`**.
6. **Opus `39098` Final Closure (`MAJOR-1`, `MINOR-1..MINOR-7`):** Adds `p2_match_compress41_mem_ab6` (`2,120 * 247` @ `w_mem(32, 6)`), `16 * 2,120` `blk[i]` reads in `p2_match_scratch_ab4`, and exact split `p2_match_alu_{add32,bit32,ucmp32,eq32}` covering all `2,120` `sha256_compress41` calls + back-solve (conservatively alongside full `target_compressions`); adds `p2_mac_setup_k_ab6` (`15` indexed `SHA256_K[r]` reads); reports exact `0` non-literal C shifts vs `45` compiler-lowered arm64 register-operand shifts; uses `P1_CAP_RCH_NODES_WIN` consistently across all ledger descriptions and scripts; asserts exact `g_p1.c_rch_nodes == 34,759,433` in `KAT 3`; and retitles `KAT 4` honestly (`4-DW12` quiet-tail schedule expansion + `W[0..6]` back-solve round-trip, asserting `memcmp(dL, dR, 32) != 0`).

## 3. Verification Tiers, Calibration, Disjoint `8,192`-Core Holdout & `H1..H10`
### 3.0 Experiment Verification & Verbatim Trial-0 Outputs (`r7b-chk-*`, All `PYTHONHASHSEED=0 == 1`)
- **`verify_r41_fips_chain.py`** (`12,415 B`, `15` obs, `16/16` pairs, `0.76s`):
  `{"fips_kat_ok":1,"s5_s8_dw6_ok":1,"backsolve_s5_ok":1,"s19_det_ok":1,"s27_cancel_ok":1,"s41_quiet_ok":1,"dw12_sched_ok":4,"w5_match_n":256,"w5_bs_bad":0,"w5_bit_mean":16.0312,"w5_lo8_uniq":168,"w5_indep_frac":0.5,"mask_bits":8,"draws_used":17,"mask_hit_ok":1}`
- **`verify_r41_4br_bitslice.py`** (`22,189 B`, `15` obs, `16/16` pairs, `1.09s`):
  `{"const_pin_ok":1,"ceq_u_ok":1,"f13_96_ok":1,"cal_w15_sum":5071,"cal_eq14_sum":0,"cal_f13_lo7_pass":0,"leaf_bad":0,"f12_ffdfd":0,"f12_ffe05":0,"f12_ffe03":0,"f12_ffdfb":0,"c1_hits":2,"rch_bad":0,"rch_sols":68,"all_ok":1}`
  - Strict zero-cap `rch_iter_all` check: 12 random 10-bit equations verified for exact set equality vs exhaustive 1,024-word brute force + 2 32-bit exact `32`-solution (`>16`) witnesses (`hm=0,1`).
- **`verify_r41_bloom_hoist.py`** (`12,254 B`, `16` obs, `16/16` pairs, `0.75s`):
  `{"const_pin_ok":1,"hoist_bad":0,"ncores":704,"dummy_hits":0,"recall_miss":0,"max_bl_pop":608,"pass_bl0_of_256":64,"pass_bl13_of_256":0,"a0_bit_mean":15.918,"a0_pair_xor_bit_mean":16.0078,"a0_hi_stride_xor_mean":16.625,"a0_lag1_bit_agree_rate":0.4907,"a0_bkt_lo_vm":1.0873,"a0_bkt_hi_vm":0.7619,"a0_max_bkt_hits":9,"all_ok":1}`
- **`verify_r41_stats_bounds.py`** (`11,286 B`, `16` obs, `16/16` pairs, `0.66s`):
  `{"w64_ok":1,"live_w17_hits":34,"live_w17_bad":0,"live_h18_hits":2,"live_h20_hits":9,"live_h21_hits":0,"lam_eff":666.0,"p_ho8192_wmean":0.418036,"p_ho8192_min_pt":0.416261,"p_ho8192_min_t99":0.408058,"p_ho8192_min_ceb99":0.399037,"p_ho8192_min_cbonf99":0.396119,"p_ho8192_pool_ceb99":0.410613,"all_gt_039":1,"peak_ram_B":203228,"fits_mem20":1}`

### 3.1 Phase-1 Calibration (`H4`, Full `+1.00 b` Reserve)
- **Exact `2^32` Offline Scans:** `|F_5[B0..B3]| = 18,112`, `|F_14[B0..B3]| = 18,112` (`F_14_sub0 = 8,192`/br), `|F_12| = 2,485,568` (`0xffdfd000, 0xffe03000`) / `1,200,128` (`0xffe05000, 0xffdfb000`), `SUM_4BR(F_11 * F_10 | SUPER, F_14_sub0) = 3.00606162e-10 = 2^-31.63141`.
- **Offline Unbiased `N=2,097,152` `b7 mk_s18` Outer Calibration (`calib_r41_sf_p1.c`):** `w15/out = 1590.83`, `pass/out = 1106.50`, `eq14/out = 3.9962` (`[1.0005, 0.9989, 0.9943, 1.0025]`), `lo7A/out = 0.1241`, `lo7B/out = 0.1252`.
- **Point & Conservative Charged Yield:** `p1_pt = 3.9962 * (235,884,544 / 2^64) * (3.00606162e-10 / 4) / 2^32 = 2^-99.81927 / outer`. Full `+1.00 b` `H4` reserve gives `p1_eff = 2^-100.81927 / outer` -> `lam_eff = P1_OUTERS * p1_eff = 666.000` (`<= M_max = 704`).

### 3.2 Fresh Disjoint `8,192`-Core Holdout (`calib_r41_sf_holdout8192_r7b.c`, SHA-256 `e2c66c3590c1431f081dc87b8d307663451d42ad7bad4fc4aa6df2e5146c24fd`, CSV SHA-256 `de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e`)
Each of the 4 `DW12` values is measured independently on `2,048` fresh disjoint random `b7 mk_s18` 148-bit outers (`ci = 100000 + 4096*di + idx`, seed tag `0x20261229b7000000ULL`, `0` overlap with R6 and R7, `0` formula-consistency mismatches, `4 * 512` cohorts) with deterministic a-priori clipping constant **`C = 2^-122`** (`20/8192` clipped):

| `DW12` | `nz` | `clip` | `h18` | `h20` | `h21` | `h26 / nB` | `f26` pair | `q_pt` | `t99` | `t999` | `cEB99 (d=.01)` | `cBonf99 (d=.0025)` | `cmin512` | `sd/m` | `F` |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `0xffdfd000` | `35` | `4` | `333,572` | `134,205,881` | `131,675` | `1,044,179 / 8,629,452,800` | `[0.1259,0.1250]` | `2^-123.51468` | `2^-123.55359` | `2^-123.56662` | `2^-123.59635` | `2^-123.61026` | `2^-123.55157` | `0.5172` | `0.9830` |
| `0xffe05000` | `34` | `3` | `331,321` | `134,205,770` | `131,374` | `1,046,020 / 8,609,726,464` | `[0.1254,0.1243]` | `2^-123.52284` | `2^-123.56063` | `2^-123.57328` | `2^-123.60274` | **`2^-123.61649`** | `2^-123.53042` | `0.5025` | `0.0788` |
| `0xffe03000` | `41` | `8` | `336,383` | `134,215,022` | `130,156` | `1,034,071 / 8,529,903,616` | `[0.1254,0.1246]` | `2^-123.51430` | `2^-123.55294` | `2^-123.56588` | `2^-123.59573` | `2^-123.60958` | `2^-123.59469` | `0.5138` | `2.7362` |
| `0xffdfb000` | `44` | `5` | `336,577` | `134,230,430` | `130,676` | `1,039,841 / 8,563,982,336` | `[0.1253,0.1251]` | `2^-123.50757` | `2^-123.54616` | `2^-123.55909` | `2^-123.58810` | `2^-123.60194` | `2^-123.53024` | `0.5131` | `0.3534` |

- Pooled `n = 8,192` clipped Maurer-Pontil (`delta = 0.01`, equal 1:1:1:1 strata): `2^-123.54881` (`p_succ = 0.410613`).
- Simultaneous 4-`DW12` Bonferroni minimum (`delta = 0.0025`, union guarantee `>= 0.99` for ANY mixture of the 4 `DW12` strata): **`0xffe05000` at `2^-123.61649` (`p_succ = 0.396119 >> 0.39`)**.
- Weighted mean across the 4 `DW12`s: `2^-123.51472` (`p_succ = 0.418036`). Every stratum's `f26` split matches `0.1250`, and `0xffe05000` exhibits `ANOVA F = 0.0788`.

### 3.3 Pure-Pairwise / Cantelli / Markov / Borel Cap Bounds (`-2.0e-3` Deducted)
No i.i.d./KL-Chernoff tail is relied upon for Phase 2. Using deterministic `p_occ = 1 - exp(-704/2048) = 0.290894`, `K = 2^32`, universal 2-wise thinning `E[(X-c)_+]/mu <= 0.5*(sqrt(V+(c-mu)^2)-(c-mu))/mu`, Cantelli `V/(V+(c-mu)^2)`, exact integer `F_5` bounds (`1_{X>=12} <= X(X-1)/132`, and `(X-12)_+ <= X(X-1)/46` verified over all integers `X >= 0` with max at `X=24`), exact Borel linear-probing tail (`rho = 704/2048 = 0.34375`, `K=32`, union `any-of-704 = 1.487e-5`), and pure Markov on unconditional `rch_iter_next` iterations (`mean = 98.2757` from `N=200,000` uniform `hm=1` calls, `max = 204,660`, `8192 * 98.2757 / 2^32 = 1.874e-4`):
- **Phase-1 window caps (`W15, PASS, EQ14, F13_LO7, W13=16384, W12=128, C1=8, C2_GLOBAL, W9=8, W8=8, W7=4`):** tail `<= 3.17e-6`, thinning `<= 3.42e-6`.
- **Phase-1 HT insert (`P1_CAP_INS_ATTEMPTS=1,024`, `M_max=704`, `R41_HT_MAX_PROBE=32`):** Borel `any-of-704 = 1.487e-5`.
- **Iterative `rch_iter_next` (`P1_CAP_RCH_NODES_WIN=2^32`):** Markov `<= 1.874e-4`.
- **Phase-2 `BL1..BL13` (`CAPS_BL = [1254752256, 366739456, 107610112, 31784960, 9502720, 2949120, 917504, 327680, 131072, 65536, 65536, 65536, 65536]`):** all `z >= 180`; subtotal Cantelli `2.424e-4`, thinning `2.649e-5`.
- **Phase-2 `HT=131,072`, `HT_PROBES=262,144`, `MATCH=2,048`, `F5=12`:** `MATCH` (`2.91x` mean `704`) Cantelli `3.9e-4` / CS thinning `1.0e-4`; `F5` (`mu=0.00297`) `P>=12 <= 6.677e-8` / thinning `<= 6.454e-5`.
- **Combined Totals:** Cantelli/Markov/Borel tail union = **`8.376e-4 << 2.000e-3`** (`2.39x` margin); 2-wise/Markov/Borel thinning sum = **`4.866e-4 << 2.000e-3`** (`4.11x` margin).

## 4. Freestanding C99 Memory & Stack Audit (`PEAK_RAM = 203,228 B <= 1,048,576 B`)
- **Source:** `r41_4br_sf_m704.c` (`72905` bytes, `1335` lines, SHA-256 `f2a5ebe50462d21d161854de6285cf00ce45b106288ad5fbf7a90bd955fa7279`), embedded verbatim in Section 7.
- **Build:** `clang -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow -Wframe-larger-than=4096 -c r41_4br_sf_m704.c -o r41_4br_sf_m704.o` (`0` warnings).
- **`nm -u`:** `_independent_uniform_random256` ONLY. `otool -tv`: **`0` non-literal shift amounts in the C source** (`45` compiler-lowered arm64 register-operand shifts `(lsl|lsr|asr|ror) r, r, r`: `42` in `_phase1_close_w13_cand` + `3` in `_rch_iter_next`, lowered from pure-Boolean mux/mask helpers billed in full), `0` FP arithmetic/conversion ops (`11` NEON register integer spills `fmov`), `6` compiler-emitted `csel/cset/csinc` (`2 csel + 3 cset + 1 csinc`).
- **Exact Static Sizes (`size -m` + `nm -g -m` + `nm -n`):** `__text = 104,064 B`, `__const = 196 B`, `__literal8 = 200 B`, `__literal16 = 32 B`, `__bss = 90,208 B` (`g_bl0..13 = 3,584 B`, `g_ht_a0 = 8,192 B`, `g_ht_idx = 4,096 B`, `g_ncores/g_p1_ins_attempts = 8 B`, `g_p1 = 248 B`, `g_rnd = 32 B`, `g_rch12/11/10 = 2,940 B`, 25 `g_c_*[704]` arrays = `70,400 B` + `36 B` pad, scratch `g_b0_w..g_pad_w = 672 B`), `COMMON` (`g_r41_out_m0/m1`) = `256 B` -> static + COMMON = **`194,956 B`**.
- **Compiled arm64 Stack Frames (`otool -tv` `sub sp, sp, #`, deepest chain):** `_r41_4br_sf_m704_attack` `1,216 B` + `_dfs_b4` `1,536 B` + `_dfs_b11` `1,456 B` + `_dfs_b18` `1,312 B` + `_dfs_b25` `768 B` + `_phase1_close_eq14_hit` `288 B` + `_phase1_close_w13_cand` `480 B` + `_rch_iter_next` `192 B` = **`7,248 B`** (+ `1,024 B` register working-state reserve).
- **Unified Peak RAM:** `194,956 + 7,248 + 1,024 =` **`203,228 B <= 1,048,576 B`** (`845,348 B` headroom).

## 5. Exact Boolean Netlist Gate Derivations (`direct_gate_components`)
Every direct component is exhibited verbatim in `r41_4br_sf_m704.c` (Section 7):
1. `bool_mux1(s,a,b)`: `3` g (`2 XOR + 1 AND`); `bool_get_bit32(w,b5)`: `31 * 3 = 93` g exact.
2. `bool_inc6`: `12` g exact; `bool_inc15`: `29` g exact (executes `<= floor(count/64)`).
3. `dfs_bB` header: `21` g (`9+9+3`); `b15` step: `69` g/step; `b14` parity: `25` g/step; `par==0` carry: `89` g/step (`86` exact + `3` cushion).
4. `bool_f13_lo7_nz`: `435` g exact + `1` NOT + `1` branch = `437` g/coset x `8` cosets = **`3,496` g/eq14 leaf** (shared across all 4 `DW12`s).
5. `rch_iter_next` 12 `bool_get_bit32` calls: `12 * 93 = 1,116` g/iter across `<= 2^32` unconditional loop iterations/win.
6. `bool_r40_a0_lo11`: `9*49 + 15*11 = 606` g exact, billed at `613` g/draw.

## 6. Exact Gate-Ledger Tables (`hashsmash-gate-ledger-v3`)
**Bit-slicing / constant-shift costing convention:** Under `collision-gates-v3`, fixed wiring and fanout (constant shifts `>> k`, constant rotations, and fixed bit-range masks `& (2^k - 1)`) cost `0` gates. Rows that bill those operations anyway (notably `p1_ins_bl_slice_bit`, `p1_ins_hash_bit`, `p1_ins_probe_ctrl_and`, `p1_eq14_int32_bit`, and `p2_bl_r40_hash_bit`'s Stage 1..9 `& 2047u` masks) are strictly conservative upper bounds; `p2_draw_int32_bit`, `p1_outer_int32_bit`, and `p1_ins_sigmas_bit` use the free-rotation convention (`S0/S1/s0/s1` = `2` XORs).

### 6.1 Integer, Control, Randomness & Addressed-Memory Categories
All **20** `insert_core_r41` rows (`p1_ins_guard_ucmp`, `p1_ins_guard_or`, `p1_ins_inc_add`, `p1_ins_backsolve_add`, `p1_ins_backsolve_bit`, `p1_ins_hash_bit`, `p1_ins_probe_ctrl_add`, `p1_ins_probe_ctrl_and`, `p1_ins_probe_ucmp`, `p1_ins_ht_idx_r16`, `p1_ins_ht_empty_eq16`, `p1_ins_ht_a0_w32`, `p1_ins_ht_idx_w16`, `p1_insert_core_mem_ab10`, `p1_ins_sigmas_bit`, `p1_ins_bl_slice_bit`, `p1_ins_bl_mask_add`, `p1_ins_bl_mask_bit`, `p1_ins_bl_rmw_r32`, `p1_ins_bl_rmw_w32`) are itemized individually and tied strictly to `P1_CAP_INS_ATTEMPTS = 1,024`, `R41_M_MAX = 704`, and `R41_HT_MAX_PROBE = 32` (enforced via early returns in `phase1_run_outer`, `phase1_close_eq14_hit`, and the `w7` loop). All `top_level_*` rows map 1-to-1 to the statements of `r41_4br_sf_m704_attack()`.

In `rch_iter_next`, instrumentation over `50,000` random instances (`4,294,967,296` iterations, `497,355,470` solutions) confirms per-iteration averages `4.8842` reads, `3.4632` writes, `7.0736` `bool_get_bit32`, `0.4105` `bitmask32_fixed`, and empirical per-instance ceilings `(5, 4, 8, 1)`, all strictly within the exact worst-case branch bounds billed below (`7, 8, 12, 1`). Moreover, `497,355,470 > 2^27` directly witnesses why `GL-1` raises `RARE_RCH_SOLS_WIN` to `P1_CAP_RCH_NODES_WIN // 2 = 2^31`.

Note on `sha256_compress41` in `phase2_verify_match`: both `target_compressions` (`2,120 * P2_MAC * N_41`) AND the explicit `p2_match_compress41_mem_ab6` + `p2_match_scratch_ab4` (`+16 * 2,120`) + `p2_match_alu_{add32,bit32,ucmp32,eq32}` rows are included in full conservatively (no double-counting reduction is claimed).

| Category ID | Exact Count Expression | Unit Gate Cap | Citation Anchor |
|---|---|---|---|
| `rand_uniform256_draws` | `P1_OUTERS + 2 * P2_MAC` = `1489701381041047549347231367692288 + 2 * 2898232497751379710836736` | `0` g (`independent-uniform-random256`) | `[LEDGER-CITE:rand_uniform256_draws]` |
| `p0_mem_w32_ab6` | `14 * 64 = 896` writes to `g_bl0..g_bl13` | `6,270` g (`ab=6, w=32`) | `[LEDGER-CITE:p0_mem_w32_ab6]` |
| `p0_mem_w32_ab11` | `2,048` writes to `g_ht_a0` | `200,702` g (`ab=11, w=32`) | `[LEDGER-CITE:p0_mem_w32_ab11]` |
| `p0_mem_w16_ab11` | `2,048` writes to `g_ht_idx` | `102,398` g (`ab=11, w=16`) | `[LEDGER-CITE:p0_mem_w16_ab11]` |
| `p0_int32_ctrl` | `64 + 2,048 = 2,112` loop adds | `154` g (`int[32] add`) | `[LEDGER-CITE:p0_int32_ctrl]` |
| `p0_int32_ucmp` | `65 + 2,049 = 2,114` loop bound checks | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p0_int32_ucmp]` |
| `p1_outer_mem_r32_ab3` | `P1_WIN * 2^36 * 7` reads of `g_rnd` | `672` g (`ab=3, w=32`) | `[LEDGER-CITE:p1_outer_mem_r32_ab3]` |
| `p1_outer_int32_add` | `P1_WIN * 2^36 * 91` adds/subs per outer | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_outer_int32_add]` |
| `p1_outer_int32_bit` | `P1_WIN * 2^36 * 166` bitwise ops per outer | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_outer_int32_bit]` |
| `p1_outer_int32_ucmp` | `P1_WIN * 2^36 * 2` (`g_ncores`/`g_p1_ins_attempts` guards) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_outer_int32_ucmp]` |
| `p1_outer_int64_add` | `P1_WIN * 2^36 * 4 + P1_WIN + P1_HI` | `314` g (`int[64] add`) | `[LEDGER-CITE:p1_outer_int64_add]` |
| `p1_outer_int64_or` | `P1_WIN * 2^36 * 2` (`(u_hi<<6) | u_lo` merges) | `64` g (`int[64] or`) | `[LEDGER-CITE:p1_outer_int64_or]` |
| `p1_outer_int64_ucmp` | `P1_WIN * 2^36 * 4 + 2*P1_WIN + 2*P1_HI + 1` | `253` g (`int[64] ucmp`) | `[LEDGER-CITE:p1_outer_int64_ucmp]` |
| `p1_eq14_int32_add` | `P1_WIN * 292057776128 * 40` (`1 + 39` adds/subs per eq14 leaf) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_eq14_int32_add]` |
| `p1_eq14_int32_bit` | `P1_WIN * 292057776128 * 74` (`5 + 1 + 68` bitwise ops per eq14 leaf) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_eq14_int32_bit]` |
| `p1_eq14_int32_ucmp` | `P1_WIN * (4 * 292057776128 + 68719476736)` (`u_eq14` + `c_w13`/`g_ncores`/`g_p1_ins_attempts` guards) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_eq14_int32_ucmp]` |
| `p1_f13_int32_add` | `P1_WIN * 292057776128 * 13` (`e10..dA5`, `dw12-DW12_REF`, `c_w13++`) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_f13_int32_add]` |
| `p1_f13_int32_bit` | `P1_WIN * 292057776128 * 16` (`Gray XOR + 2*ch32 + 2*maj32`) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_f13_int32_bit]` |
| `p1_f13_int32_eq` | `P1_WIN * 292057776128` (`dA5 != 0` checks) | `63` g (`int[32] eq`) | `[LEDGER-CITE:p1_f13_int32_eq]` |
| `p1_f13_int32_w13cap` | `P1_WIN * 16384` (`c_w13 >= P1_CAP_W13`) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_f13_int32_w13cap]` |
| `p1_f13_int64_cap` | `P1_WIN * (2 * 292057776128 + 292057776128)` (hoisted `c_f13_lo7`/`c_rch_nodes` guards) | `253` g (`int[64] ucmp`) | `[LEDGER-CITE:p1_f13_int64_cap]` |
| `p1_f13_int64_inc` | `P1_WIN * 292057776128` (`c_f13_lo7++`) | `314` g (`int[64] add`) | `[LEDGER-CITE:p1_f13_int64_inc]` |
| `p1_rch_init_w32_ab6` | `P1_WIN * 16520 * 21` (`rch_iter_init` writes) | `6,270` g (`ab=6, w=32`) | `[LEDGER-CITE:p1_rch_init_w32_ab6]` |
| `p1_rch_mem_r32_ab6` | `P1_WIN * 2^32 * 7` (`rch_iter_next` stack reads) | `6,048` g (`ab=6, w=32`) | `[LEDGER-CITE:p1_rch_mem_r32_ab6]` |
| `p1_rch_mem_w32_ab6` | `P1_WIN * 2^32 * 8` (`rch_iter_next` `nwb[sp]` + 7 push writes) | `6,270` g (`ab=6, w=32`) | `[LEDGER-CITE:p1_rch_mem_w32_ab6]` |
| `p1_rch_inc_add64` | `P1_WIN * (2^32 + 8)` (`c_rch_nodes++` + `c_c2_global++`) | `314` g (`int[64] add`) | `[LEDGER-CITE:p1_rch_inc_add64]` |
| `p1_rch_cap_ucmp64` | `P1_WIN * (2^32 + 32904 + 2147483648)` (`c_rch_nodes` + `c_c2_global` int64 caps) | `253` g (`int[64] ucmp`) | `[LEDGER-CITE:p1_rch_cap_ucmp64]` |
| `p1_rch_step_add32` | `P1_WIN * 2^32 * 14` (`bitmask32_fixed` + `sp/b/wb/s` adds/subs) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_rch_step_add32]` |
| `p1_rch_step_bit32` | `P1_WIN * 2^32 * 62` (`bitmask32_fixed` + exact 1-bit push logic) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_rch_step_bit32]` |
| `p1_rch_ctrl_ucmp32` | `P1_WIN * (2^32 * 4 + 16520 + 2147483648)` (`sp>=0` incl. exit, `b==32`, `wb>=2`, `s&1`) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_rch_ctrl_ucmp32]` |
| `p1_rch_sols_add32` | `P1_WIN * (2147483648 * 24 + 16520 * 25) + (W9+W8+W7_iters) * 40` | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_rch_sols_add32]` |
| `p1_rch_sols_bit32` | `P1_WIN * (2147483648 * 40 + 16520 * 40)` (`s0/S1/ch32/maj32` in `w12/11/10` + setup) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_rch_sols_bit32]` |
| `p1_rch_sols_eq32` | `P1_WIN * 2147483648 * 4` (`w12/w11/w10` eq filters) | `63` g (`int[32] eq`) | `[LEDGER-CITE:p1_rch_sols_eq32]` |
| `p1_rch_sols_ucmp32` | `P1_WIN * 2147483648 * 2` (`c_w12`/`c_c1` int32 cap checks) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_rch_sols_ucmp32]` |
| `p1_ins_guard_ucmp` | `1024 * 2 = 2048` (`g_ncores`/`g_p1_ins_attempts` entry guards) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_ins_guard_ucmp]` |
| `p1_ins_guard_or` | `1024` (`||` guard combine) | `32` g (`int[32] or`) | `[LEDGER-CITE:p1_ins_guard_or]` |
| `p1_ins_inc_add` | `1024 + 704 = 1728` (`g_p1_ins_attempts++`, `g_ncores++`) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_ins_inc_add]` |
| `p1_ins_backsolve_add` | `1024 * 12 = 12288` (`t1_6..a0` back-solve adds/subs) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_ins_backsolve_add]` |
| `p1_ins_backsolve_bit` | `1024 * 24 = 24576` (`4*S0 + 4*maj32`) | `32` g (`int[32] xor`) | `[LEDGER-CITE:p1_ins_backsolve_bit]` |
| `p1_ins_hash_bit` | `1024 * 3 = 3072` (`h` XOR/AND mask) | `32` g (`int[32] xor`) | `[LEDGER-CITE:p1_ins_hash_bit]` |
| `p1_ins_probe_ctrl_add` | `1024 * 32 * 2 = 65536` (`h+p`, `p++`) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_ins_probe_ctrl_add]` |
| `p1_ins_probe_ctrl_and` | `1024 * 32 = 32768` (`& R41_HT_MASK`) | `32` g (`int[32] xor/and`) | `[LEDGER-CITE:p1_ins_probe_ctrl_and]` |
| `p1_ins_probe_ucmp` | `1024 * 33 = 33792` (`p < 32` incl. exit) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p1_ins_probe_ucmp]` |
| `p1_ins_ht_idx_r16` | `1024 * 32 = 32768` (`g_ht_idx[slot]` reads) | `98,256` g (`ab=11, w=16`) | `[LEDGER-CITE:p1_ins_ht_idx_r16]` |
| `p1_ins_ht_empty_eq16` | `1024 * 32 = 32768` (`== 0xffffu`) | `31` g (`int[16] eq`) | `[LEDGER-CITE:p1_ins_ht_empty_eq16]` |
| `p1_ins_ht_a0_w32` | `704` (`g_ht_a0[slot]` writes) | `200,702` g (`ab=11, w=32`) | `[LEDGER-CITE:p1_ins_ht_a0_w32]` |
| `p1_ins_ht_idx_w16` | `704` (`g_ht_idx[slot]` writes) | `102,398` g (`ab=11, w=16`) | `[LEDGER-CITE:p1_ins_ht_idx_w16]` |
| `p1_insert_core_mem_ab10` | `704 * 25 = 17600` writes to `g_c_*[704]` | `100,350` g (`ab=10, w=32`) | `[LEDGER-CITE:p1_insert_core_mem_ab10]` |
| `p1_ins_sigmas_bit` | `704 * 8 = 5632` (`S0,S1,s0,s1(a0)`) | `32` g (`int[32] xor`) | `[LEDGER-CITE:p1_ins_sigmas_bit]` |
| `p1_ins_bl_slice_bit` | `704 * 50 = 35200` (slice packs + `& 31u` + `|=`) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p1_ins_bl_slice_bit]` |
| `p1_ins_bl_mask_add` | `704 * 14 * 5 = 49280` (`bitmask32_fixed` `0u - bit`) | `154` g (`int[32] add`) | `[LEDGER-CITE:p1_ins_bl_mask_add]` |
| `p1_ins_bl_mask_bit` | `704 * 14 * 20 = 197120` (`bitmask32_fixed` bitwise ops) | `32` g (`int[32] xor/and`) | `[LEDGER-CITE:p1_ins_bl_mask_bit]` |
| `p1_ins_bl_rmw_r32` | `704 * 14 = 9856` (Bloom RMW reads) | `6,048` g (`ab=6, w=32`) | `[LEDGER-CITE:p1_ins_bl_rmw_r32]` |
| `p1_ins_bl_rmw_w32` | `704 * 14 = 9856` (Bloom RMW writes) | `6,270` g (`ab=6, w=32`) | `[LEDGER-CITE:p1_ins_bl_rmw_w32]` |
| `p2_mac_setup_mem` | `P2_MAC * 82` (`g_rnd` + `g_b0_w` exact setup accesses) | `1,566` g (`ab=4, w=32`) | `[LEDGER-CITE:p2_mac_setup_mem]` |
| `p2_mac_setup_k_ab6` | `P2_MAC * 15` (`SHA256_K[0..14]` indexed reads) | `6,048` g (`ab=6, w=32`) | `[LEDGER-CITE:p2_mac_setup_k_ab6]` |
| `p2_mac_setup_alu` | `P2_MAC * 388` (`r=0..14` + `w16..kw20` hoisting ALU: `154+218+16`) | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_mac_setup_alu]` |
| `p2_mac_loop_int64` | `P2_MAC * 2 + 2 * P2_HI + 1` (`mh`/`ml` loops) | `314` g (`int[64] add`) | `[LEDGER-CITE:p2_mac_loop_int64]` |
| `p2_draw_int32_add` | `P2_MAC * 2^32 * 214` (`3 + 46 + 144 + 20 + 1` adds/draw) | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_draw_int32_add]` |
| `p2_draw_int32_bit` | `P2_MAC * 2^32 * 319` (`1 + 40 + 14 + 264` bitwise ops/draw) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p2_draw_int32_bit]` |
| `p2_draw_int32_eq` | `P2_MAC * (2^32 + 262144)` (`ctr != 0` + `g_ht_a0 == a0`) | `63` g (`int[32] eq`) | `[LEDGER-CITE:p2_draw_int32_eq]` |
| `p2_bl_mem_r32_ab6` | `P2_MAC * (2^32 + 1774977024)` (`g_bl0..g_bl13` reads) | `6,048` g (`ab=6, w=32`) | `[LEDGER-CITE:p2_bl_mem_r32_ab6]` |
| `p2_bl_cap_ucmp` | `P2_MAC * (2^32 + 1776025600)` | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p2_bl_cap_ucmp]` |
| `p2_bl_r40_cnt_add` | `P2_MAC * (1775896576 + 10 * 1254752256)` | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_bl_r40_cnt_add]` |
| `p2_bl_r40_hash_bit` | `P2_MAC * (15*1254752256 + 1774714880 + 2*401801216 + 3*262144 + 3*131072 + 262144)` | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p2_bl_r40_hash_bit]` |
| `p2_ht_mem_r16_ab11` | `P2_MAC * 262144` (`g_ht_idx[slot]` reads) | `98,256` g (`ab=11, w=16`) | `[LEDGER-CITE:p2_ht_mem_r16_ab11]` |
| `p2_ht_int16_eq` | `P2_MAC * 262144` (`ci16 == 0xffffu`) | `31` g (`int[16] eq`) | `[LEDGER-CITE:p2_ht_int16_eq]` |
| `p2_ht_mem_r32_ab11` | `P2_MAC * 262144` (`g_ht_a0[slot]` reads) | `196,512` g (`ab=11, w=32`) | `[LEDGER-CITE:p2_ht_mem_r32_ab11]` |
| `p2_match_core_r32_ab10` | `P2_MAC * 2048 * 25` (`g_c_*[ci]` incl. `g_c_dw12`) | `98,208` g (`ab=10, w=32`) | `[LEDGER-CITE:p2_match_core_r32_ab10]` |
| `p2_match_compress41_mem_ab6` | `P2_MAC * 2120 * 247` (`198 r + 49 w` in `sha256_compress41`, UB as write) | `6,270` g (`ab=6, w=32`) | `[LEDGER-CITE:p2_match_compress41_mem_ab6]` |
| `p2_match_scratch_ab4` | `P2_MAC * (2048 * 9 + 12 * 100 + 2120 * 16)` | `1,566` g (`ab=4, w=32`) | `[LEDGER-CITE:p2_match_scratch_ab4]` |
| `p2_match_f5_out_w8_ab7` | `P2_MAC * 12 * 256` (`g_r41_out_m0/m1`) | `3,326` g (`ab=7, w=8`) | `[LEDGER-CITE:p2_match_f5_out_w8_ab7]` |
| `p2_match_alu_add32` | `P2_MAC * (2048 * 578 + 12 * 3516)` (`compress41` + back-solve adds) | `154` g (`int[32] add`) | `[LEDGER-CITE:p2_match_alu_add32]` |
| `p2_match_alu_bit32` | `P2_MAC * (2048 * 598 + 12 * 3346)` (`compress41` + back-solve bitops) | `32` g (`int[32] xor/and/or`) | `[LEDGER-CITE:p2_match_alu_bit32]` |
| `p2_match_alu_ucmp32` | `P2_MAC * (2048 * 86 + 12 * 557)` (`compress41` + loop/cap ucmp) | `125` g (`int[32] ucmp`) | `[LEDGER-CITE:p2_match_alu_ucmp32]` |
| `p2_match_alu_eq32` | `P2_MAC * (2048 * 2 + 12)` (match/F5 equality checks) | `63` g (`int[32] eq`) | `[LEDGER-CITE:p2_match_alu_eq32]` |
| `top_level_frame_add64` | `2` (`sub sp,#0x4c0`, `add sp,#0x4c0`) | `314` g (`int[64] add`) | `[LEDGER-CITE:top_level_frame_add64]` |
| `top_level_call_ctrl` | `3` (3 static call/return transitions) | `154` g (`int[32] add`) | `[LEDGER-CITE:top_level_call_ctrl]` |
| `top_level_ret_eq32` | `1` (return status forward) | `63` g (`int[32] eq`) | `[LEDGER-CITE:top_level_ret_eq32]` |
### 6.2 Direct Gate Components
| Component ID | Exact Gate Expression | Citation Anchor |
|---|---|---|
| `p1_dfs_hdr_bool` | `P1_WIN * (79164837199872 + 68719476736) * 21` (`9+9+3 = 21` g/call) | `[LEDGER-CITE:p1_dfs_hdr_bool]` |
| `p1_dfs_b15_bool` | `P1_WIN * (112150186033152 * 69 + 32 * sat_outers)` | `[LEDGER-CITE:p1_dfs_b15_bool]` |
| `p1_dfs_b15_inc15_bool` | `P1_WIN * (112150186033152 / 64) * 29` | `[LEDGER-CITE:p1_dfs_b15_inc15_bool]` |
| `p1_dfs_b14_chk_bool` | `P1_WIN * (2 * 112150186033152) * 25` | `[LEDGER-CITE:p1_dfs_b14_chk_bool]` |
| `p1_dfs_b14_carry_bool` | `P1_WIN * (79164837199872 * 89 + 32 * sat_outers)` | `[LEDGER-CITE:p1_dfs_b14_carry_bool]` |
| `p1_dfs_pass_inc15_bool` | `P1_WIN * (79164837199872 / 64) * 29` | `[LEDGER-CITE:p1_dfs_pass_inc15_bool]` |
| `p1_f13_lo7_bool` | `P1_WIN * (292057776128 * 3496 + 292057776128)` (`8 * 437 = 3,496` g/leaf) | `[LEDGER-CITE:p1_f13_lo7_bool]` |
| `p1_rch_mux32_bool` | `P1_WIN * 2^32 * 1,116` (`12 * 93` `bool_get_bit32`/iter) | `[LEDGER-CITE:p1_rch_mux32_bool]` |
| `p2_r40_a0_lo11_bool` | `P2_MAC * 2^32 * 613` (`606 <= 613` g/draw) | `[LEDGER-CITE:p2_r40_a0_lo11_bool]` |
| `p2_bl_mux32_bool` | `P2_MAC * (2^32 + 1774977024) * 93` | `[LEDGER-CITE:p2_bl_mux32_bool]` |
### 6.3 Target Compressions (`N_41 = 70,987` g/compression)
| Item | Exact Count Expression | Unit Cap | Citation Anchor |
|---|---|---|---|
| `target_compressions` | `P2_MAC * (2048 + 6 * 12) = 2898232497751379710836736 * 2120` | `70987` g (`N_41`) | `[LEDGER-CITE:target_compressions]` |

### 6.4 Statement-Level Derivation of `r41_4br_sf_m704_attack()` (Top Level)
`r41_4br_sf_m704_attack()` contains no loops, no branches, and no data-dependent logic. Every operation is billed directly in Section 6.1:
- Prologue/epilogue fixed stack adjustment (`sub sp, sp, #0x4c0; add sp, sp, #0x4c0`): `top_level_frame_add64` (`2 * 314 = 628` g).
- Three unconditional static function-call transitions (`phase0_init_r41()`, `phase1_build_cores_r41()`, `phase2_online_r41()`): `top_level_call_ctrl` (`3 * 154 = 462` g).
- Return-value forwarding (`return phase2_online_r41()`): `top_level_ret_eq32` (`1 * 63 = 63` g).
- Total top-level overhead: `628 + 462 + 63 = 1,153` g exact (every statement accounted).

## 7. Verbatim Freestanding C99 Source (`r41_4br_sf_m704.c`, SHA-256 `f2a5ebe50462d21d161854de6285cf00ce45b106288ad5fbf7a90bd955fa7279`)
```c
/* Freestanding C99 implementation of SHA-256 r=41 ordinary 2-block collision
 * algorithm R7: sign-flipped Route B s=26 differential path (|F_5| = 18,112,
 * opposite-sign r=19 carry cancellation, 148-bit outer family) + 4-branch
 * B0..B3 hoisted F_15_SUPER(c19=0,c26=0) x F_14_sub0 + 4-DW12 (8-coset F_13[96])
 * + iterative zero-recursion rch_iter_next (zero sols[16] cap, shared
 * P1_CAP_RCH_NODES_WIN = 2^32) + M_max=704 disjoint 14-stage ab=11 Bloom Phase 2
 * (sha256-r41-prefix-v1).
 *
 * Differential path design credit: b7af411c-baf7-48e7-ad2a-70ad710a9bb4.
 *
 * Build verification:
 *   clang -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables \
 *         -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow \
 *         -Wframe-larger-than=4096 -c r41_4br_sf_m704.c -o r41_4br_sf_m704.o
 * External symbol: independent_uniform_random256 (0 gates in collision-gates-v3).
 * Zero stack-local arrays, zero variable shifts, zero floating-point, zero libc.
 */
#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

/* ===================== Compile-Time Parameters & Caps ===================== */
#define R41_M_MAX           704u
#define R41_BL_STAGES       14u
#define R41_BL_WORDS        64u     /* 64 * 32 = 2048 bits (ab = 6 over w=32) */
#define R41_HT_SIZE         2048u   /* ab = 11 open-addressing hash table */
#define R41_HT_MASK         2047u
#define R41_HT_MAX_PROBE    32u

/* Phase-1 window budget: P1_G_WIN_HI * P1_G_WIN_LO windows of 2^36 outers each
 * Locked with +1.00 b H4 reserve (rho >= 0.50) for lam_eff = 666.0 */
#define R41_P1_WIN_OUTERS   68719476736ULL          /* 2^36 outers/window */
#define R41_P1_G_WIN_HI     274877906944ULL         /* 2^38 */
#define R41_P1_G_WIN_LO     78864134457ULL          /* P1_G_WIN = 21,678,008,212,490,349,969,408 */

/* Program-enforced Phase-1 per-window caps with whole-unit per-outer B_det */
#define P1_BDET_W15         1048576u                /* 2^20 max b15 steps/outer */
#define P1_BDET_PASS        1048576u                /* 2^20 max par==0 steps/outer */
#define P1_BDET_EQ14        65536u                  /* 2^16 max eq14 leaves/outer */
#define P1_CAP_W15          112150186033152ULL      /* 1632 * 2^36 (mean 1590.8) */
#define P1_CAP_PASS         79164837199872ULL       /* 1152 * 2^36 (mean 1106.5) */
#define P1_CAP_EQ14         292057776128ULL         /* 4.25 * 2^36 (mean 3.9962) */
#define P1_CAP_F13_LO7      292057776128ULL         /* 4.25 * 2^36 (mean 3.9962 (w13,dw12) calls/outer) */
#define P1_CAP_W13          16384u                  /* mean 8,192/win */
#define P1_CAP_W12          128u                    /* mean 3.515/win */
#define P1_CAP_C1           8u                      /* mean 1.10e-4/win */
#define P1_CAP_C2_GLOBAL    65970697666560ULL       /* global cap (~2^45.9, >11x mean) */
#define P1_CAP_RCH_NODES_WIN 4294967296ULL          /* 2^32 shared loop iters/win (unconditional inc; uniform hm=1 mean ~792k -> Markov <= 1.85e-4) */
#define P1_CAP_W9_SOLS      8u                      /* max W[9] sols per C2 hit */
#define P1_CAP_W8_SOLS      8u                      /* max W[8] sols per W[9] sol */
#define P1_CAP_W7_SOLS      4u                      /* max W[7] sols per W[8] sol */
#define P1_CAP_INS_ATTEMPTS 1024u                   /* max insert_core_r41 attempts (M_max=704 + 320 spare) */

/* Phase-2 macro budget (K_MACRO = 2^32 draws/macro; locked for min_EB99 >= 0.395) */
#define R41_P2_G_MAC_HI     1099511627776ULL        /* 2^40 */
#define R41_P2_G_MAC_LO     2635927101211ULL        /* P2_G_MAC = 2,898,232,497,751,379,710,836,736 */

/* Program-enforced Phase-2 per-macro 14-stage Bloom/HT/match caps (p <= 1-exp(-704/2048) = 0.2909) */
#define P2_CAP_BL1          1254752256u
#define P2_CAP_BL2          366739456u
#define P2_CAP_BL3          107610112u
#define P2_CAP_BL4          31784960u
#define P2_CAP_BL5          9502720u
#define P2_CAP_BL6          2949120u
#define P2_CAP_BL7          917504u
#define P2_CAP_BL8          327680u
#define P2_CAP_BL9          131072u
#define P2_CAP_BL10         65536u
#define P2_CAP_BL11         65536u
#define P2_CAP_BL12         65536u
#define P2_CAP_BL13         65536u
#define P2_CAP_HT           131072u
#define P2_CAP_HT_PROBES    262144u
#define P2_CAP_MATCH        2048u                   /* 2.91x mean (704) */
#define P2_CAP_F5           12u                     /* mean 0.00297/macro */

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

/* Sign-flipped Route B s=26 differential path constants (credit: b7af411c) */
#define DW17_CONST          0x80000000u
#define DW16_CONST          0xeeffe000u
#define DW15_CONST          0x09fe0000u
#define DW14_B0             0x7eabbe80u
#define DW13_CONST          0x20c810a2u
#define DW12_REF            0xffdfd000u
#define DW12_TWIN_E05       0xffe05000u
#define DW12_TWIN_E03       0xffe03000u
#define DW12_TWIN_DFB       0xffdfb000u
#define DW11_CONST          0x0c03b9a8u
#define DS0_W12_TGT         0xf3fc4658u     /* -DW11_CONST */
#define K40_PLUS_IV0        0x0cc9cf08u     /* (0xa2bfe8a1u + 0x6a09e667u) mod 2^32 */

/* b7 outer 148-bit free family constants */
#define B7_RCA              0x0b4d133cu
#define B7_RCE              0x8aa5001au
#define B7_RW17             0x9f925b84u
#define B7_RW16             0xfd0c39adu
#define B7_A18_CONST        0xaadf6ec0u     /* B7_RCA + B7_RW17 */
#define B7_E18_CONST        0x2a375b9eu     /* B7_RCE + B7_RW17 */
#define B7_CXA              0xa2140240u
#define B7_MA19             0x22140240u
#define B7_A1_19            0x02000040u
#define B7_A2_19            0x20140200u
#define B7_ME20             0x00082200u
#define B7_E1_20            0x00000200u
#define B7_E2_20            0x00082000u
#define B7_ME19             0x20040200u
#define B7_DE18             0x7ffffe00u
#define B7_C0M              0x58a91495u
#define B7_C0V              0x50081084u
#define B7_C2M              0x50a11494u
#define B7_C2V              0x40001084u
#define B7_C4V              0x40000200u

/* F_13[96] 8-coset partition for DW13 = 0x20c810a2 across 4 DW12 values:
 * Group A (lo7 in {0x78,0x79,0x7c,0x7d}) -> targets {0x3f6000, 0x3fe000, 0x406000} (ffdfd/ffe05)
 * Group B (lo7 in {0x70,0x71,0x74,0x75}) -> targets {0x3fa000, 0x402000, 0x40a000} (ffe03/ffdfb)
 * Each target-slice within a coset has 4 words generated by {F13_G1, F13_G2} (0 mod 128). */
#define F13_G1              0x00000080u
#define F13_G2              0x00440000u
/* Group A bases: [coset][0=3f6000, 1=3fe000, 2=406000] */
#define F13_A0_T0 0x8f387c78u
#define F13_A0_T1 0x8f3a7c78u
#define F13_A0_T2 0x8fbc7c78u
#define F13_A1_T0 0x8f3a7479u
#define F13_A1_T1 0x8f387479u
#define F13_A1_T2 0x8fbe7479u
#define F13_A2_T0 0xcfb87e7cu
#define F13_A2_T1 0xcfba7e7cu
#define F13_A2_T2 0xcf3c7e7cu
#define F13_A3_T0 0xcfba767du
#define F13_A3_T1 0xcfb8767du
#define F13_A3_T2 0xcf3e767du
/* Group B bases: [coset][0=3fa000, 1=402000, 2=40a000] */
#define F13_B0_T0 0x0f3a7870u
#define F13_B0_T1 0x0fbc7870u
#define F13_B0_T2 0x0fbe7870u
#define F13_B1_T0 0x0f387071u
#define F13_B1_T1 0x0fbe7071u
#define F13_B1_T2 0x0fbc7071u
#define F13_B2_T0 0x4fba7a74u
#define F13_B2_T1 0x4f3c7a74u
#define F13_B2_T2 0x4f3e7a74u
#define F13_B3_T0 0x4fb87275u
#define F13_B3_T1 0x4f3e7275u
#define F13_B3_T2 0x4f3c7275u

/* ===================== Static .bss Storage (Zero Local Arrays) ============ */
/* Core bank: M_max = 704 (ab=10) -> 25 * 4 * 704 = 70,400 B (incl. g_c_dw12!) */
static uint32_t g_c_a0[R41_M_MAX];
static uint32_t g_c_s7_a7[R41_M_MAX];
static uint32_t g_c_s7_a6[R41_M_MAX];
static uint32_t g_c_s7_a5[R41_M_MAX];
static uint32_t g_c_s7_a4[R41_M_MAX];
static uint32_t g_c_s7_e7[R41_M_MAX];
static uint32_t g_c_s7_e6[R41_M_MAX];
static uint32_t g_c_s7_e5[R41_M_MAX];
static uint32_t g_c_s7_e4[R41_M_MAX];
static uint32_t g_c_w7[R41_M_MAX];
static uint32_t g_c_w8[R41_M_MAX];
static uint32_t g_c_w9[R41_M_MAX];
static uint32_t g_c_w10[R41_M_MAX];
static uint32_t g_c_w11[R41_M_MAX];
static uint32_t g_c_w12[R41_M_MAX];
static uint32_t g_c_w13[R41_M_MAX];
static uint32_t g_c_w14[R41_M_MAX];
static uint32_t g_c_w15[R41_M_MAX];
static uint32_t g_c_dw7[R41_M_MAX];
static uint32_t g_c_dw8[R41_M_MAX];
static uint32_t g_c_dw9[R41_M_MAX];
static uint32_t g_c_dw10[R41_M_MAX];
static uint32_t g_c_dw12[R41_M_MAX];
static uint32_t g_c_br[R41_M_MAX];
static uint32_t g_c_a1[R41_M_MAX];

/* 14-stage disjoint Bloom filter: 14 * 64 * 4 B = 3,584 B (each stage ab=6, w=32) */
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

/* Three non-aliasing iterative zero-recursion rch_iter_next static stacks (ab=6 each) */
typedef struct {
    uint32_t b[33], w[33], bw_c[33], cy_e[33], bw_ka[33], nwb[33];
    int32_t  c_eq[33];
    int32_t  sp;
    uint32_t E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt;
} rch_iter_t;

static rch_iter_t g_rch12;
static rch_iter_t g_rch11;
static rch_iter_t g_rch10;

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
    /* Per-outer split (6+15)-bit pure-Boolean step counters */
    uint32_t u_w15_lo, u_w15_hi, u_pass_lo, u_pass_hi, u_eq14;
    /* Per-window & global caps */
    uint64_t c_w15, c_pass, c_eq14, c_f13_lo7, c_c2_global, c_rch_nodes;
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

static inline uint32_t bool_inc6(uint32_t x, uint32_t *carry_out) {
    uint32_t r = 0u, c = 1u, b;
    b=(x>>0u)&1u; r|=(b^c)<<0u; c&=b;
    b=(x>>1u)&1u; r|=(b^c)<<1u; c&=b;
    b=(x>>2u)&1u; r|=(b^c)<<2u; c&=b;
    b=(x>>3u)&1u; r|=(b^c)<<3u; c&=b;
    b=(x>>4u)&1u; r|=(b^c)<<4u; c&=b;
    b=(x>>5u)&1u; r|=(b^c)<<5u; c&=b;
    *carry_out = c;
    return r;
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
    return r;
}

static inline uint32_t bool_add7(uint32_t x, uint32_t y) {
    uint32_t s = 0u, c = 0u;
    uint32_t x0=(x>>0u)&1u, y0=(y>>0u)&1u; s |= (x0^y0)<<0u; c = x0&y0;
    uint32_t x1=(x>>1u)&1u, y1=(y>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(y>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(y>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(y>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(y>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(y>>6u)&1u; s |= (x6^y6^c)<<6u;
    return s;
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
    return s;
}

/* Exact 7-bit Boolean early-reject for dA5 & 127u (identical across all 4 DW12 values!) */
static inline uint32_t bool_f13_lo7_nz(uint32_t w7,
                                       uint32_t c13_7, uint32_t c13p_7,
                                       uint32_t ka6_7, uint32_t ka6p_7,
                                       uint32_t e12_7, uint32_t e11_7, uint32_t e12p_7, uint32_t e11p_7,
                                       uint32_t a8_7,  uint32_t a7_7,  uint32_t a8p_7,  uint32_t a7p_7,
                                       uint32_t dck_7) {
    uint32_t wp7  = bool_add7(w7, DW13_CONST & 127u);
    uint32_t e10  = bool_sub7(c13_7,  w7);
    uint32_t e10p = bool_sub7(c13p_7, wp7);
    uint32_t a6   = bool_sub7(e10,  ka6_7);
    uint32_t a6p  = bool_sub7(e10p, ka6p_7);
    uint32_t ch0  = (e10  ^ (e12_7  & (e11_7  ^ e10)))  & 127u;
    uint32_t ch1  = (e10p ^ (e12p_7 & (e11p_7 ^ e10p))) & 127u;
    uint32_t dch  = bool_sub7(ch1, ch0);
    uint32_t mj0  = (a7_7  ^ ((a8_7  ^ a7_7)  & (a6  ^ a7_7)))  & 127u;
    uint32_t mj1  = (a7p_7 ^ ((a8p_7 ^ a7p_7) & (a6p ^ a7p_7))) & 127u;
    uint32_t dmj  = bool_sub7(mj1, mj0);
    uint32_t da5  = bool_add7(bool_sub7(dck_7, dch), dmj);
    return ((da5>>0u)|(da5>>1u)|(da5>>2u)|(da5>>3u)|(da5>>4u)|(da5>>5u)|(da5>>6u)) & 1u;
}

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

/* ===================== Phase-1 Iterative Zero-Recursion Solver ============ */
static void rch_iter_init(rch_iter_t *it, uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                          uint32_t C, uint32_t dE, uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np,
                          uint32_t K_a, uint32_t has_maj, uint32_t tgt) {
    it->E = E; it->Ep = Ep; it->F = F; it->Fp = Fp; it->C = C; it->dE = dE;
    it->M = M; it->Mp = Mp; it->N = N; it->Np = Np; it->K_a = K_a;
    it->has_maj = has_maj; it->tgt = tgt;
    it->sp = 0;
    it->b[0] = 0u; it->w[0] = 0u; it->bw_c[0] = 0u; it->cy_e[0] = 0u;
    it->bw_ka[0] = 0u; it->c_eq[0] = 0; it->nwb[0] = 0u;
}

static uint32_t rch_iter_next(rch_iter_t *it, uint32_t *w_out) {
    while (it->sp >= 0) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) return 0u;
        g_p1.c_rch_nodes++;
        uint32_t sp = (uint32_t)it->sp;
        uint32_t wb = it->nwb[sp];
        uint32_t b = it->b[sp];
        if (b == 32u) {
            *w_out = it->w[sp];
            it->sp--;
            return 1u;
        }
        if (wb >= 2u) {
            it->sp--;
            continue;
        }
        it->nwb[sp] = wb + 1u;
        uint32_t eb  = bool_get_bit32(it->E, b),  epb = bool_get_bit32(it->Ep, b);
        uint32_t fb  = bool_get_bit32(it->F, b),  fpb = bool_get_bit32(it->Fp, b);
        uint32_t cb  = bool_get_bit32(it->C, b),  deb = bool_get_bit32(it->dE, b);
        uint32_t mb  = bool_get_bit32(it->M, b),  mpb = bool_get_bit32(it->Mp, b);
        uint32_t nb  = bool_get_bit32(it->N, b),  npb = bool_get_bit32(it->Np, b);
        uint32_t kab = bool_get_bit32(it->K_a, b), tb = bool_get_bit32(it->tgt, b);
        uint32_t bw_c = it->bw_c[sp], cy_e = it->cy_e[sp], bw_ka = it->bw_ka[sp];
        uint32_t gb     = cb ^ wb ^ bw_c;
        uint32_t nbw_c  = ((~cb & 1u) & (wb | bw_c)) | (wb & bw_c);
        uint32_t gpb    = gb ^ deb ^ cy_e;
        uint32_t ncy_e  = (gb & deb) | (gb & cy_e) | (deb & cy_e);
        uint32_t c0     = gb ^ (eb & (fb ^ gb));
        uint32_t c1     = gpb ^ (epb & (fpb ^ gpb));
        uint32_t ab     = gb ^ kab ^ bw_ka;
        uint32_t nbw_ka = ((~gb & 1u) & (kab | bw_ka)) | (kab & bw_ka);
        uint32_t m0     = it->has_maj & (nb ^ ((mb ^ nb) & (ab ^ nb)));
        uint32_t m1     = it->has_maj & (npb ^ ((mpb ^ npb) & (ab ^ npb)));
        int32_t  s      = (int32_t)c1 - (int32_t)c0 - (int32_t)m1 + (int32_t)m0 - (int32_t)tb + it->c_eq[sp];
        if (s & 1) continue;
        uint32_t nsp = sp + 1u;
        it->b[nsp] = b + 1u;
        it->w[nsp] = it->w[sp] | ((0u - wb) & bitmask32_fixed(b));
        it->bw_c[nsp] = nbw_c;
        it->cy_e[nsp] = ncy_e;
        it->bw_ka[nsp] = nbw_ka;
        it->c_eq[nsp] = s >> 1;
        it->nwb[nsp] = 0u;
        it->sp = (int32_t)nsp;
    }
    return 0u;
}

/* ===================== Phase-1 Core Insertion into Bloom + HT ============= */
static void insert_core_r41(uint32_t br, uint32_t dw12,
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
            g_c_a0[ci] = a0; g_c_a1[ci] = a1; g_c_br[ci] = br; g_c_dw12[ci] = dw12;
            g_c_s7_a7[ci] = a7; g_c_s7_a6[ci] = a6; g_c_s7_a5[ci] = a5; g_c_s7_a4[ci] = a4;
            g_c_s7_e7[ci] = e7; g_c_s7_e6[ci] = e6; g_c_s7_e5[ci] = e5; g_c_s7_e4[ci] = e4;
            g_c_w7[ci] = w7; g_c_w8[ci] = w8; g_c_w9[ci] = w9; g_c_w10[ci] = w10;
            g_c_w11[ci] = w11; g_c_w12[ci] = w12; g_c_w13[ci] = w13; g_c_w14[ci] = w14; g_c_w15[ci] = w15;
            g_c_dw7[ci] = dw7; g_c_dw8[ci] = dw8; g_c_dw9[ci] = dw9; g_c_dw10[ci] = dw10;
            uint32_t x0 = S0(a0), x1 = S1(a0), x2 = s0(a0), x3 = s1(a0);
            /* 14 strictly disjoint 11-bit Bloom slices across (a0, x0, x1, x2, x3) */
            bl_set(g_bl0,  a0 & 2047u);
            bl_set(g_bl1,  (a0 >> 11u) & 2047u);
            bl_set(g_bl2,  x0 & 2047u);
            bl_set(g_bl3,  (x0 >> 11u) & 2047u);
            bl_set(g_bl4,  x1 & 2047u);
            bl_set(g_bl5,  (x1 >> 11u) & 2047u);
            bl_set(g_bl6,  x2 & 2047u);
            bl_set(g_bl7,  (x2 >> 11u) & 2047u);
            bl_set(g_bl8,  x3 & 2047u);
            bl_set(g_bl9,  (x3 >> 11u) & 2047u);
            bl_set(g_bl10, (a0 >> 22u) | (((x0 >> 22u) & 1u) << 10u));
            bl_set(g_bl11, (x0 >> 23u) | (((x1 >> 22u) & 3u) << 9u));
            bl_set(g_bl12, (x1 >> 24u) | (((x2 >> 22u) & 7u) << 8u));
            bl_set(g_bl13, (x2 >> 25u) | (((x3 >> 22u) & 15u) << 7u));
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

static uint32_t phase1_close_w13_cand(uint32_t w15, uint32_t w14, uint32_t br, uint32_t w13, uint32_t dw12,
                                      uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                      uint32_t c13, uint32_t c13p, uint32_t ka6, uint32_t ka6p,
                                      uint32_t t1_10, uint32_t t1_10p, uint32_t t2_9, uint32_t t2_9p,
                                      uint32_t a8, uint32_t a8p, uint32_t a7, uint32_t a7p,
                                      uint32_t e12, uint32_t e12p, uint32_t e11, uint32_t e11p,
                                      uint32_t dC12_ref, uint32_t dK8) {
    g_p1.c_f13_lo7++;
    uint32_t cap_sat = (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7);
    uint32_t e10   = c13  - w13;
    uint32_t e10p  = c13p - (w13 + DW13_CONST);
    uint32_t a6    = e10  - ka6;
    uint32_t a6p   = e10p - ka6p;
    uint32_t dCh12 = ch32(e12p, e11p, e10p) - ch32(e12, e11, e10);
    uint32_t dE9   = (dC12_ref - (dw12 - DW12_REF)) - dCh12;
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
    rch_iter_init(&g_rch12, e11, e11p, e10, e10p, c12, dE9,
                  a7, a7p, a6, a6p, g_p1.A9 - t2_8, 1u, dC11 + dK7);
    uint32_t w12;
    while (rch_iter_next(&g_rch12, &w12)) {
        if ((uint32_t)(s0(w12 + dw12) - s0(w12)) != DS0_W12_TGT) continue;
        uint32_t e9  = c12  - w12;
        uint32_t e9p = c12p - (w12 + dw12);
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
        rch_iter_init(&g_rch11, e10, e10p, e9, e9p, c11, dE8,
                      a6, a6p, a5v, a5v, a8 - t2_7, 1u, dC10 + dK6);
        uint32_t w11;
        while (rch_iter_next(&g_rch11, &w11)) {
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
            rch_iter_init(&g_rch10, e9, e9p, e8, e8p, c10, dE7, 0u, 0u, 0u, 0u, 0u, 0u, dC9 - d5);
            uint32_t w10;
            while (rch_iter_next(&g_rch10, &w10)) {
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
                                            insert_core_r41(br, dw12, a7, a6, a5v, a4v, e7, e6, e5, e4,
                                                            w7, w8, w9, w10, w11, w12, w13, w14, w15,
                                                            dw7, dw8, d9, d10);
                                            if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return 1u;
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
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) cap_sat = 1u;
    return cap_sat;
}

#define TRY_W13(WVAL, DW12V) do { \
    if (phase1_close_w13_cand(w15,w14,br,(WVAL),(DW12V), d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_ref,dK8)) return; \
} while (0)

#define F13_COSET_TRY_4(T0, T1, T2, D_T0, D_T1A, D_T1B, D_T2) do { \
    if (!bool_f13_lo7_nz((T0) & 127u, c13_7, c13p_7, ka6_7, ka6p_7, \
                         e12_7, e11_7, e12p_7, e11p_7, a8_7, a7_7, a8p_7, a7p_7, dck_7)) { \
        uint32_t _w; \
        _w = (T0); TRY_W13(_w, D_T0); _w ^= F13_G1; TRY_W13(_w, D_T0); _w ^= F13_G2; TRY_W13(_w, D_T0); _w ^= F13_G1; TRY_W13(_w, D_T0); \
        _w = (T1); TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); _w ^= F13_G1; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); \
        _w ^= F13_G2; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); _w ^= F13_G1; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); \
        _w = (T2); TRY_W13(_w, D_T2); _w ^= F13_G1; TRY_W13(_w, D_T2); _w ^= F13_G2; TRY_W13(_w, D_T2); _w ^= F13_G1; TRY_W13(_w, D_T2); \
    } \
} while (0)

static void phase1_close_eq14_hit(uint32_t w15, uint32_t w14, uint32_t br) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    if (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7) return;
    if (g_p1.c_w13 >= P1_CAP_W13) return;
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) return;
    uint32_t db  = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t d5  = 0u - d14;
    uint32_t ds1_15 = s1(w15 + DW15_CONST) - s1(w15);
    uint32_t d10 = 0x80000000u - ds1_15;
    uint32_t ds1_14 = s1(w14 + d14) - s1(w14);
    uint32_t d9  = DW16_CONST - ds1_14;
    uint32_t c2_tgt = ds1_14 - DW16_CONST;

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
    uint32_t dC12_ref = (g_p1.T1_12p - S1(e12p)) - (g_p1.T1_12 - S1(e12)) - DW12_REF;
    uint32_t dK8 = (S0(a8p) - g_p1.A9p) - (S0(a8) - g_p1.A9);
    uint32_t dck_7 = (dC12_ref + dK8) & 127u;
    uint32_t c13_7 = c13 & 127u, c13p_7 = c13p & 127u, ka6_7 = ka6 & 127u, ka6p_7 = ka6p & 127u;
    uint32_t e12_7 = e12 & 127u, e11_7 = e11 & 127u, e12p_7 = e12p & 127u, e11p_7 = e11p & 127u;
    uint32_t a8_7  = a8  & 127u, a7_7  = a7  & 127u, a8p_7  = a8p  & 127u, a7p_7  = a7p  & 127u;

    /* 8-coset lo7 early-reject over all 96 F_13 words (128 (w13, dw12) pairs; 0 B memory reads!) */
    F13_COSET_TRY_4(F13_A0_T0, F13_A0_T1, F13_A0_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A1_T0, F13_A1_T1, F13_A1_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A2_T0, F13_A2_T1, F13_A2_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A3_T0, F13_A3_T1, F13_A3_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_B0_T0, F13_B0_T1, F13_B0_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B1_T0, F13_B1_T1, F13_B1_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B2_T0, F13_B2_T1, F13_B2_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B3_T0, F13_B3_T1, F13_B3_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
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
    uint32_t b1 = ((w14 >> 20u) & 1u) ^ 1u;
    uint32_t b0 = ((w14 >> 24u) & 1u) ^ 1u;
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
    return r0 | (r1 << 1u);
}

static inline uint32_t bool_add4_carry(uint32_t e11, uint32_t km_s, uint32_t km_c, uint32_t ca7) {
    uint32_t c0 = ca7 & 1u, c1 = (ca7 >> 1u) & 1u;
    uint32_t ek = e11 ^ km_s;
    uint32_t cy = (e11 & km_s) | (ek & c0);
    uint32_t t  = km_c ^ c1;
    uint32_t r0 = t ^ cy;
    uint32_t r1 = (km_c & c1) | (t & cy);
    return r0 | (r1 << 1u);
}

static inline uint32_t bool_ceq_next_u(uint32_t dcb, uint32_t ch13, uint32_t mj9p,
                                       uint32_t ch13p, uint32_t mj9, uint32_t u) {
    uint32_t u0 = u & 1u, u1 = (u >> 1u) & 1u, u2 = (u >> 2u) & 1u;
    uint32_t nch = ch13p ^ 1u, nmj = mj9 ^ 1u;
    uint32_t p1 = dcb ^ ch13, s1 = p1 ^ mj9p, c1 = (dcb & ch13) | (p1 & mj9p);
    uint32_t p2 = nch ^ nmj,                  c2 = (nch & nmj)  | (p2 & u0);
    uint32_t q  = c1 ^ c2,    t0 = q ^ s1,    t1 = (c1 & c2)    | (q & s1);
    uint32_t nu0 = t0 ^ u1,   t2 = t0 & u1;
    uint32_t r  = t1 ^ t2,    nu1 = r ^ u2,   nu2 = (t1 & t2)   | (r & u2);
    return nu0 | (nu1 << 1u) | (nu2 << 2u);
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
    uint32_t b1_br  = ((B) > 20) ? (((w14 >> 20u) & 1u) ^ 1u) : 0u; \
    uint32_t b0_br  = ((B) > 24) ? (((w14 >> 24u) & 1u) ^ 1u) : 0u; \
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

/* Sign-flipped DW14 branches: br=0: 0x7eabbe80, br=1: 0x7ecbbe80, br=2: 0x80abbe80, br=3: 0x80cbbe80
 * F15_SUPER(c19=0,c26=0) rules: w4=w0^1, w14=w10^1, w16=w12^1, w17=1, w19=w10, w21=w0^1,
 *   w23=w6^b1_br, w25=0, w26=w16^w23^w24, w27=0, w28=w13^1, w29=w8, w31=w10^b0_br
 * F14_sub0 rules (8,192/br): 4=0,5=0,7=1,8=0,9=1,11=0,14=0,15=1,18=1,19=1,20=b1^1,22=1,
 *   23=w14[12]^1,24=b0^1,25=w14[10],26=0,29=w14[10]^1,30=1,31=w14[10]^w14[27]^1 */
#define DW14B(br, bit) (((((br)==0)?0x7eabbe80u:((br)==1)?0x7ecbbe80u:((br)==2)?0x80abbe80u:0x80cbbe80u) >> (bit)) & 1u)
DEF_DFS_LVL(31, dfs_b32, ((w15>>10u)^((w14>>24u)^1u))&1u, ((w15>>10u)^((w14>>24u)^1u))&1u, (((w14>>10u)^(w14>>27u))^1u)&1u, (((w14>>10u)^(w14>>27u))^1u)&1u, DW14B(0,31), DW14B(1,31), DW14B(2,31), DW14B(3,31))
DEF_DFS_LVL(30, dfs_b31, 0u, 1u, 1u, 1u, DW14B(0,30), DW14B(1,30), DW14B(2,30), DW14B(3,30))
DEF_DFS_LVL(29, dfs_b30, (w15>>8u)&1u, (w15>>8u)&1u, ((w14>>10u)&1u)^1u, ((w14>>10u)&1u)^1u, DW14B(0,29), DW14B(1,29), DW14B(2,29), DW14B(3,29))
DEF_DFS_LVL(28, dfs_b29, ((w15>>13u)&1u)^1u, ((w15>>13u)&1u)^1u, 0u, 1u, DW14B(0,28), DW14B(1,28), DW14B(2,28), DW14B(3,28))
DEF_DFS_LVL(27, dfs_b28, 0u, 0u, 0u, 1u, DW14B(0,27), DW14B(1,27), DW14B(2,27), DW14B(3,27))
DEF_DFS_LVL(26, dfs_b27, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0u, 0u, DW14B(0,26), DW14B(1,26), DW14B(2,26), DW14B(3,26))
DEF_DFS_LVL(25, dfs_b26, 0u, 0u, (w14>>10u)&1u, (w14>>10u)&1u, DW14B(0,25), DW14B(1,25), DW14B(2,25), DW14B(3,25))
DEF_DFS_LVL(24, dfs_b25, 0u, 1u, 0u, 1u, DW14B(0,24), DW14B(1,24), DW14B(2,24), DW14B(3,24))
DEF_DFS_LVL(23, dfs_b24, ((w15>>6u)^((w14>>20u)^1u))&1u, ((w15>>6u)^((w14>>20u)^1u))&1u, ((w14>>12u)&1u)^1u, ((w14>>12u)&1u)^1u, DW14B(0,23), DW14B(1,23), DW14B(2,23), DW14B(3,23))
DEF_DFS_LVL(22, dfs_b23, 0u, 1u, 1u, 1u, DW14B(0,22), DW14B(1,22), DW14B(2,22), DW14B(3,22))
DEF_DFS_LVL(21, dfs_b22, ((w15>>0u)&1u)^1u, ((w15>>0u)&1u)^1u, 0u, 1u, DW14B(0,21), DW14B(1,21), DW14B(2,21), DW14B(3,21))
DEF_DFS_LVL(20, dfs_b21, 0u, 1u, 0u, 1u, DW14B(0,20), DW14B(1,20), DW14B(2,20), DW14B(3,20))
DEF_DFS_LVL(19, dfs_b20, (w15>>10u)&1u, (w15>>10u)&1u, 1u, 1u, DW14B(0,19), DW14B(1,19), DW14B(2,19), DW14B(3,19))
DEF_DFS_LVL(18, dfs_b19, 0u, 1u, 1u, 1u, DW14B(0,18), DW14B(1,18), DW14B(2,18), DW14B(3,18))
DEF_DFS_LVL(17, dfs_b18, 1u, 1u, 0u, 1u, DW14B(0,17), DW14B(1,17), DW14B(2,17), DW14B(3,17))
DEF_DFS_LVL(16, dfs_b17, ((w15>>12u)&1u)^1u, ((w15>>12u)&1u)^1u, 0u, 1u, DW14B(0,16), DW14B(1,16), DW14B(2,16), DW14B(3,16))
DEF_DFS_LVL(15, dfs_b16, 0u, 1u, 1u, 1u, DW14B(0,15), DW14B(1,15), DW14B(2,15), DW14B(3,15))
DEF_DFS_LVL(14, dfs_b15, ((w15>>10u)&1u)^1u, ((w15>>10u)&1u)^1u, 0u, 0u, DW14B(0,14), DW14B(1,14), DW14B(2,14), DW14B(3,14))
DEF_DFS_LVL(13, dfs_b14, 0u, 1u, 0u, 1u, DW14B(0,13), DW14B(1,13), DW14B(2,13), DW14B(3,13))
DEF_DFS_LVL(12, dfs_b13, 0u, 1u, 0u, 1u, DW14B(0,12), DW14B(1,12), DW14B(2,12), DW14B(3,12))
DEF_DFS_LVL(11, dfs_b12, 0u, 1u, 0u, 0u, DW14B(0,11), DW14B(1,11), DW14B(2,11), DW14B(3,11))
DEF_DFS_LVL(10, dfs_b11, 0u, 1u, 0u, 1u, DW14B(0,10), DW14B(1,10), DW14B(2,10), DW14B(3,10))
DEF_DFS_LVL(9,  dfs_b10, 0u, 1u, 1u, 1u, DW14B(0,9),  DW14B(1,9),  DW14B(2,9),  DW14B(3,9))
DEF_DFS_LVL(8,  dfs_b9,  0u, 1u, 0u, 0u, DW14B(0,8),  DW14B(1,8),  DW14B(2,8),  DW14B(3,8))
DEF_DFS_LVL(7,  dfs_b8,  0u, 1u, 1u, 1u, DW14B(0,7),  DW14B(1,7),  DW14B(2,7),  DW14B(3,7))
DEF_DFS_LVL(6,  dfs_b7,  0u, 1u, 0u, 1u, DW14B(0,6),  DW14B(1,6),  DW14B(2,6),  DW14B(3,6))
DEF_DFS_LVL(5,  dfs_b6,  0u, 1u, 0u, 0u, DW14B(0,5),  DW14B(1,5),  DW14B(2,5),  DW14B(3,5))
DEF_DFS_LVL(4,  dfs_b5,  ((w15>>0u)&1u)^1u, ((w15>>0u)&1u)^1u, 0u, 0u, DW14B(0,4), DW14B(1,4), DW14B(2,4), DW14B(3,4))
DEF_DFS_LVL(3,  dfs_b4,  0u, 1u, 0u, 1u, DW14B(0,3),  DW14B(1,3),  DW14B(2,3),  DW14B(3,3))
DEF_DFS_LVL(2,  dfs_b3,  0u, 1u, 0u, 1u, DW14B(0,2),  DW14B(1,2),  DW14B(2,2),  DW14B(3,2))
DEF_DFS_LVL(1,  dfs_b2,  0u, 1u, 0u, 1u, DW14B(0,1),  DW14B(1,1),  DW14B(2,1),  DW14B(3,1))
DEF_DFS_LVL(0,  dfs_b1,  0u, 1u, 0u, 1u, DW14B(0,0),  DW14B(1,0),  DW14B(2,0),  DW14B(3,0))

/* ===================== Phase 1: Outer Setup & Main Window Loop ============ */
static void phase1_run_outer(void) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    if (g_p1.c_w15  >= (P1_CAP_W15  - (uint64_t)P1_BDET_W15))  return;
    if (g_p1.c_pass >= (P1_CAP_PASS - (uint64_t)P1_BDET_PASS)) return;
    if (g_p1.c_eq14 >= (P1_CAP_EQ14 - (uint64_t)P1_BDET_EQ14)) return;

    independent_uniform_random256(g_rnd);
    /* b7 148-bit free outer family (A18 = B7_A18_CONST, E18 = B7_E18_CONST fixed) */
    uint32_t a16  = (g_rnd[0] & ~(B7_CXA | B7_C0M)) | (B7_CXA | B7_C0V);
    uint32_t db   = g_rnd[1] & ~B7_MA19;
    uint32_t al15 = db | B7_A1_19, ar15 = db | B7_A2_19;
    uint32_t gb   = g_rnd[2] & ~(B7_ME20 | B7_C2M);
    uint32_t el16 = gb | (B7_E1_20 | B7_C2V), er16 = gb | (B7_E2_20 | B7_C2V);
    uint32_t hb   = g_rnd[3] & ~B7_ME19;
    uint32_t el15 = hb | B7_ME19, er15 = hb;
    uint32_t er14 = g_rnd[4] | B7_C4V, el14 = er14 + B7_DE18;
    uint32_t al14 = g_rnd[5], ar14 = al14 ^ DW17_CONST;

    uint32_t d17, h17, d17p, h17p, d16, h16, d16p, h16p;
    step_bwd_s(B7_A18_CONST, a16, al15, al14, B7_E18_CONST, el16, el15, el14, B7_RW17,            SHA256_K[17], &d17,  &h17);
    step_bwd_s(B7_A18_CONST, a16, ar15, ar14, B7_E18_CONST, er16, er15, er14, B7_RW17^DW17_CONST, SHA256_K[17], &d17p, &h17p);
    step_bwd_s(a16, al15, al14, d17,  el16, el15, el14, h17,  B7_RW16,            SHA256_K[16], &d16,  &h16);
    step_bwd_s(a16, ar15, ar14, d17p, er16, er15, er14, h17p, B7_RW16+DW16_CONST, SHA256_K[16], &d16p, &h16p);

    uint32_t A16=al15, A15=al14, A14=d17,  A13=d16,  E16=el15, E15=el14, E14=h17,  E13=h16;
    uint32_t A16p=ar15,A15p=ar14,A14p=d17p,A13p=d16p,E16p=er15,E15p=er14,E14p=h17p,E13p=h16p;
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
    g_p1.DCONST0 = base_dc - 0x81544180u;
    g_p1.DCONST1 = base_dc - 0x81344180u;
    g_p1.DCONST2 = base_dc - 0x7f544180u;
    g_p1.DCONST3 = base_dc - 0x7f344180u;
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
            g_p1.c_rch_nodes = 0ULL;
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
    uint32_t d14 = DW14_B0 + db;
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
    g_m1p_w[11]=g_m1_w[11]+DW11_CONST; g_m1p_w[12]=g_m1_w[12]+g_c_dw12[ci];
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
                        uint32_t x0 = S0(a0);
                        if (bl_test(g_bl2, x0 & 2047u) && cb3 < P2_CAP_BL3) {
                            cb3++;
                            if (bl_test(g_bl3, (x0 >> 11u) & 2047u) && cb4 < P2_CAP_BL4) {
                                cb4++;
                                uint32_t x1 = S1(a0);
                                if (bl_test(g_bl4, x1 & 2047u) && cb5 < P2_CAP_BL5) {
                                    cb5++;
                                    if (bl_test(g_bl5, (x1 >> 11u) & 2047u) && cb6 < P2_CAP_BL6) {
                                        cb6++;
                                        uint32_t x2 = s0(a0);
                                        if (bl_test(g_bl6, x2 & 2047u) && cb7 < P2_CAP_BL7) {
                                            cb7++;
                                            if (bl_test(g_bl7, (x2 >> 11u) & 2047u) && cb8 < P2_CAP_BL8) {
                                                cb8++;
                                                uint32_t x3 = s1(a0);
                                                if (bl_test(g_bl8, x3 & 2047u) && cb9 < P2_CAP_BL9) {
                                                    cb9++;
                                                    if (bl_test(g_bl9, (x3 >> 11u) & 2047u) && cb10 < P2_CAP_BL10) {
                                                        cb10++;
                                                        if (bl_test(g_bl10, (a0 >> 22u) | (((x0 >> 22u) & 1u) << 10u)) && cb11 < P2_CAP_BL11) {
                                                            cb11++;
                                                            if (bl_test(g_bl11, (x0 >> 23u) | (((x1 >> 22u) & 3u) << 9u)) && cb12 < P2_CAP_BL12) {
                                                                cb12++;
                                                                if (bl_test(g_bl12, (x1 >> 24u) | (((x2 >> 22u) & 7u) << 8u)) && cb13 < P2_CAP_BL13) {
                                                                    cb13++;
                                                                    if (bl_test(g_bl13, (x2 >> 25u) | (((x3 >> 22u) & 15u) << 7u)) && cht < P2_CAP_HT) {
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
uint32_t r41_4br_sf_m704_attack(void) {
    phase0_init_r41();
    phase1_build_cores_r41();
    return phase2_online_r41();
}
```

## 8. Verbatim Fresh Disjoint `8,192`-Core Clipped-EB Holdout C Source (`calib_r41_sf_holdout8192_r7b.c`, SHA-256 `e2c66c3590c1431f081dc87b8d307663451d42ad7bad4fc4aa6df2e5146c24fd`)
Offline-run `8,192`-core (`4 * 2,048`) decoupled holdout generator (`14825` bytes, `264` lines; `ci = 100000 + 4096*di + idx`, seed tag `0x20261229b7000000ULL`, fixed a-priori `C = 2^-122`; raw CSV SHA-256 `de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e`), embedded verbatim for auditability (NOT organizer-executed; Tier A `verify_r41_stats_bounds.py` runs `r=16..21` live on fresh random unmodified `b7 mk_s18` cores):
```c
/* Fresh disjoint 8,192-core (2,048 per DW12) decoupled holdout calibrator for
 * SHA-256 r=41 R7b sign-flipped path (DW16=0xeeffe000, DW15=0x09fe0000,
 * DW14_B0=0x7eabbe80, DW13=0x20c810a2, DW12 in {0xffdfd000, 0xffe05000,
 * 0xffe03000, 0xffdfb000}, DW11=0x0c03b9a8, DW6=0, DW5=-DW14).
 *
 * Uses a deterministic, a-priori clipping constant C = 2^-122 fixed BEFORE
 * drawing any sample, and applies Maurer & Pontil (2009, COLT, Theorem 4) to
 * Y_i = min(q_i, C) in [0, C]:
 *   E[q] >= E[Y] >= mean(Y) - sqrt(2 * V_n(Y) * ln(2/delta) / n)
 *                           - 7 * C * ln(2/delta) / (3 * (n - 1))
 * with probability >= 1 - delta. Zero sample-maximum proxy is used.
 *
 * Disjoint index range: ci = 100000 + 4096 * di + idx (idx in 0..2047),
 * seed tag 0x20261229b7000000ULL (zero overlap with R6 and R7 panels).
 *
 * Build & run:
 *   clang -O3 -std=c99 -pthread calib_r41_sf_holdout8192_r7b.c -lm -o calib_r41_sf_holdout8192_r7b
 *   ./calib_r41_sf_holdout8192_r7b calib_r41_sf_holdout8192_r7b.csv
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t ror32(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return ror32(x,2)^ror32(x,13)^ror32(x,22);}
static inline uint32_t S1(uint32_t x){return ror32(x,6)^ror32(x,11)^ror32(x,25);}
static inline uint32_t s0(uint32_t x){return ror32(x,7)^ror32(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror32(x,17)^ror32(x,19)^(x>>10);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static inline uint64_t splitmix64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static void step_bwd(const uint32_t s1_in[8], uint32_t w, uint32_t k, uint32_t out[8]) {
    uint32_t t2=S0(s1_in[1])+maj32(s1_in[1],s1_in[2],s1_in[3]), t1=s1_in[0]-t2;
    out[0]=s1_in[1];out[1]=s1_in[2];out[2]=s1_in[3];out[3]=s1_in[4]-t1;
    out[4]=s1_in[5];out[5]=s1_in[6];out[6]=s1_in[7];out[7]=t1-S1(s1_in[5])-ch32(s1_in[5],s1_in[6],s1_in[7])-k-w;
}
static void step_fwd(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1=s[7]+S1(s[4])+ch32(s[4],s[5],s[6])+k+w, t2=S0(s[0])+maj32(s[0],s[1],s[2]);
    s[7]=s[6];s[6]=s[5];s[5]=s[4];s[4]=s[3]+t1;s[3]=s[2];s[2]=s[1];s[1]=s[0];s[0]=t1+t2;
}

static const uint32_t DW12_4[4] = {0xffdfd000u, 0xffe05000u, 0xffe03000u, 0xffdfb000u};
static const uint32_t IMG_PAIR[4][2] = {
    {0xffdfd000u, 0xffe05000u},
    {0xffdfd000u, 0xffe05000u},
    {0xffdfb000u, 0xffe03000u},
    {0xffdfb000u, 0xffe03000u},
};
static uint32_t g_w64[64];

typedef struct {
    int dw12_i, ci;
    uint64_t h18, h20, h21, nB, h26, hf26_0, hf26_1;
    double p18, p21, p26, q;
} res_t;
typedef struct { int tid, di, s_idx, e_idx; res_t *res; } job_t;

static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t DW16=0xeeffe000u, CXA=0xa2140240u, CME=0x201c2000u, CVE=0x20140000u;
    const uint32_t MA19=0x22140240u, A1_19=0x02000040u, A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u, E1_20=0x00000200u, E2_20=0x00082000u, ME19=0x20040200u, DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u, C0V=0x50081084u, C2M=0x50a11494u, C2V=0x40001084u, C4V=0x40000200u;
    const uint32_t RCA=0x0b4d133cu, RCE=0x8aa5001au, RW17=0x9f925b84u, RW16=0xfd0c39adu;
    uint32_t dw12 = DW12_4[j->di], neg_dw12 = 0u - dw12;
    uint32_t im0 = IMG_PAIR[j->di][0], im1 = IMG_PAIR[j->di][1];
    const uint64_t N17 = 1ULL << 18;      /* ~163 h18 hits/core */
    const uint64_t N18_21 = 1ULL << 21;   /* ~64 h21 hits/core */
    const uint64_t N21_26 = 1ULL << 16;   /* ~510 h26 hits/core */
    for (int idx = j->s_idx; idx < j->e_idx; idx++) {
        int ci = 100000 + 4096 * j->di + idx; /* Fresh disjoint indices vs R6 (10000..18191) and R7 (8192..22527) */
        uint64_t st = 0x20261229b7000000ULL ^ ((uint64_t)(ci + 1) * 0x9e3779b97f4a7c15ULL);
        uint32_t u[6]; for (int i = 0; i < 6; i++) u[i] = (uint32_t)splitmix64(&st);
        uint32_t A16 = (u[0] & ~(CXA | C0M)) | (CXA | C0V);
        uint32_t db = u[1] & ~MA19, AL15 = db | A1_19, AR15 = db | A2_19;
        uint32_t gb = u[2] & ~(ME20 | C2M), EL16 = gb | (E1_20 | C2V), ER16 = gb | (E2_20 | C2V);
        uint32_t hb = u[3] & ~ME19, EL15 = hb | ME19, ER15 = hb;
        uint32_t ER14 = u[4] | C4V, EL14 = ER14 + DE18, AL14 = u[5], AR14 = AL14 ^ 0x80000000u;
        uint32_t A18 = RCA + RW17, E18 = RCE + RW17;
        uint32_t L18[8] = {A18, A16, AL15, AL14, E18, EL16, EL15, EL14};
        uint32_t R18[8] = {A18, A16, AR15, AR14, E18, ER16, ER15, ER14};
        uint32_t L17[8], R17[8], L16[8], R16[8];
        step_bwd(L18, RW17, K[17], L17); step_bwd(R18, RW17 ^ 0x80000000u, K[17], R17);
        step_bwd(L17, RW16, K[16], L16); step_bwd(R17, RW16 + DW16, K[16], R16);

        uint64_t h18 = 0;
        uint32_t svL[8], svR[8]; int have_sv = 0;
        for (uint64_t k = 0; k < N17; k++) {
            uint32_t w16 = g_w64[splitmix64(&st) & 63u];
            uint32_t s[8], sp[8]; for (int q = 0; q < 8; q++) { s[q] = L16[q]; sp[q] = R16[q]; }
            step_fwd(s, w16, K[16]); step_fwd(sp, w16 + DW16, K[16]);
            if (s[0] != sp[0] || (s[4] & ME20) != E1_20 || (sp[4] & ME20) != E2_20 || (s[4] ^ sp[4]) != ME20) continue;
            uint32_t w17;
            for (;;) {
                w17 = (uint32_t)splitmix64(&st);
                if ((uint32_t)(s0(w17 ^ 0x80000000u) - s0(w17)) == (uint32_t)(-DW16) &&
                    (uint32_t)(s1(w17 ^ 0x80000000u) - s1(w17)) == neg_dw12) break;
            }
            step_fwd(s, w17, K[17]); step_fwd(sp, w17 ^ 0x80000000u, K[17]);
            if (s[0] != sp[0] || s[4] != sp[4]) continue;
            if ((s[0] & CXA) != CXA || (s[4] & CME) != CVE) continue;
            h18++;
            if (!have_sv || (splitmix64(&st) % h18) == 0ULL) {
                for (int q = 0; q < 8; q++) { svL[q] = s[q]; svR[q] = sp[q]; }
                have_sv = 1;
            }
        }
        uint64_t h20 = 0, h21 = 0, nB = 0, h26 = 0, hf26_0 = 0, hf26_1 = 0;
        if (have_sv) {
            for (uint64_t m = 0; m < N18_21; m++) {
                uint64_t r0 = splitmix64(&st), r1 = splitmix64(&st);
                uint32_t W[3] = {(uint32_t)r0, (uint32_t)(r0 >> 32), (uint32_t)r1};
                uint32_t ts[8], tsp[8]; for (int q = 0; q < 8; q++) { ts[q] = svL[q]; tsp[q] = svR[q]; }
                step_fwd(ts, W[0], K[18]); step_fwd(tsp, W[0], K[18]);
                if ((uint32_t)(ts[0] - tsp[0]) != 0x80000000u || ts[4] != tsp[4]) continue;
                step_fwd(ts, W[1], K[19]); step_fwd(tsp, W[1], K[19]);
                if (ts[0] != tsp[0]) continue;
                h20++;
                step_fwd(ts, W[2], K[20]); step_fwd(tsp, W[2], K[20]);
                if (ts[0] != tsp[0]) continue;
                h21++;
                for (uint64_t q = 0; q < N21_26; q++) {
                    uint64_t q0 = splitmix64(&st), q1 = splitmix64(&st), q2 = splitmix64(&st);
                    uint32_t Wb[6] = {(uint32_t)q0, (uint32_t)(q0 >> 32), (uint32_t)q1, (uint32_t)(q1 >> 32), (uint32_t)q2, (uint32_t)(q2 >> 32)};
                    uint32_t bs[8], bsp[8]; for (int u = 0; u < 8; u++) { bs[u] = ts[u]; bsp[u] = tsp[u]; }
                    int ok = 1;
                    for (int r = 3; r < 8; r++) {
                        step_fwd(bs, Wb[r - 3], K[18 + r]); step_fwd(bsp, Wb[r - 3], K[18 + r]);
                        if (r == 3 && bs[0] != bsp[0]) { ok = 0; break; }
                        if (r == 4 && (bs[0] != bsp[0] || (bs[4] ^ bsp[4]) != 0x80000000u)) { ok = 0; break; }
                        if (r == 5 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 6 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 7 && !(bs[0]==bsp[0]&&bs[1]==bsp[1]&&bs[2]==bsp[2]&&bs[3]==bsp[3]&&bs[4]==bsp[4]&&bs[5]==bsp[5]&&bs[6]==bsp[6]&&(bs[7]^bsp[7])==0x80000000u)) { ok = 0; break; }
                    }
                    if (ok) {
                        h26++;
                        uint32_t dimg = s1(Wb[5] ^ 0x80000000u) - s1(Wb[5]);
                        if (dimg == im0) hf26_0++;
                        else if (dimg == im1) hf26_1++;
                    }
                }
                nB += N21_26;
            }
        }
        double p18 = (double)h18 / (double)N17;
        double p21 = have_sv ? (double)h21 / (double)N18_21 : 0.0;
        double p26 = nB ? (double)h26 / (double)nB : 0.0;
        double q = (1.0 / 4294967296.0) * (18112.0 / 4294967296.0) * (1.0 / 4294967296.0) * p18 * p21 * p26 * 0.125;
        j->res[idx] = (res_t){j->di, ci, h18, h20, h21, nB, h26, hf26_0, hf26_1, p18, p21, p26, q};
    }
    return NULL;
}

static double clipped_mp_lcb(const double *y, int n, double c_cap, double delta) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) sum += y[i];
    double mean = sum / (double)n;
    double ss = 0.0;
    for (int i = 0; i < n; i++) {
        double d = y[i] - mean;
        ss += d * d;
    }
    double var = ss / (double)(n - 1);
    double lnd = log(2.0 / delta);
    return mean - sqrt(2.0 * var * lnd / (double)n) - (7.0 * c_cap * lnd) / (3.0 * (double)(n - 1));
}

int main(int argc, char **argv) {
    FILE *fp = (argc > 1) ? fopen(argv[1], "w") : NULL;
    if (fp) fprintf(fp, "dw12_i,dw12_hex,ci,h18,h20,h21,nB,h26,hf26_0,hf26_1,q\n");
    const uint32_t B6[6] = {0x80u, 0x400u, 0x1000u, 0x10000u, 0x800010u, 0x40200004u};
    for (int m = 0; m < 64; m++) {
        uint32_t w = 0xfd0c39adu;
        for (int k = 0; k < 6; k++) if ((m >> k) & 1) w ^= B6[k];
        g_w64[m] = w;
    }
    const double C_CLIP = ldexp(1.0, -122); /* Fixed a-priori constant C = 2^-122 */
    const int NC = 2048;
    const int NT = 16;
    double *y_all = (double*)calloc((size_t)(4 * NC), sizeof(double));
    double min_ceb99 = 1.0, min_cbonf99 = 1.0, min_t99 = 1.0, min_pt = 1.0;
    double wts[4] = {79538176.0/235884544.0, 38404096.0/235884544.0, 79538176.0/235884544.0, 38404096.0/235884544.0};
    double wmean = 0.0;
    int tot_clip = 0;
    for (int di = 0; di < 4; di++) {
        res_t *res = (res_t*)calloc((size_t)NC, sizeof(res_t));
        double *y = y_all + di * NC;
        pthread_t th[16]; job_t jb[16];
        for (int t = 0; t < NT; t++) {
            jb[t] = (job_t){t, di, t * NC / NT, (t + 1) * NC / NT, res};
            pthread_create(&th[t], NULL, wrk, &jb[t]);
        }
        for (int t = 0; t < NT; t++) pthread_join(th[t], NULL);
        uint64_t th18=0, th20=0, th21=0, tnB=0, th26=0, tf0=0, tf1=0;
        int nz = 0, nclip = 0;
        double sall = 0.0, sy = 0.0, sp18 = 0.0, sp21 = 0.0, sp26 = 0.0;
        double coh[4] = {0};
        for (int i = 0; i < NC; i++) {
            th18+=res[i].h18; th20+=res[i].h20; th21+=res[i].h21; tnB+=res[i].nB; th26+=res[i].h26;
            tf0+=res[i].hf26_0; tf1+=res[i].hf26_1;
            sall+=res[i].q; sp18+=res[i].p18; sp21+=res[i].p21; sp26+=res[i].p26;
            double yi = res[i].q < C_CLIP ? res[i].q : C_CLIP;
            if (res[i].q > C_CLIP) nclip++;
            y[i] = yi; sy += yi;
            coh[i / 512] += res[i].q / 512.0;
            if (res[i].h26 == 0) nz++;
            if (fp) fprintf(fp, "%d,%08x,%d,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%.12e\n",
                            di, DW12_4[di], res[i].ci,
                            (unsigned long long)res[i].h18, (unsigned long long)res[i].h20,
                            (unsigned long long)res[i].h21, (unsigned long long)res[i].nB,
                            (unsigned long long)res[i].h26, (unsigned long long)res[i].hf26_0,
                            (unsigned long long)res[i].hf26_1, res[i].q);
        }
        tot_clip += nclip;
        double mall = sall / NC, my = sy / NC, s2 = 0.0, s2y = 0.0, ssb = 0.0, ssw = 0.0;
        for (int i = 0; i < NC; i++) {
            s2 += (res[i].q - mall) * (res[i].q - mall);
            s2y += (y[i] - my) * (y[i] - my);
        }
        for (int c = 0; c < 4; c++) ssb += 512.0 * (coh[c] - mall) * (coh[c] - mall);
        for (int i = 0; i < NC; i++) ssw += (res[i].q - coh[i / 512]) * (res[i].q - coh[i / 512]);
        double F = (ssb / 3.0) / (ssw / (double)(NC - 4));
        double var = s2 / (NC - 1.0), vary = s2y / (NC - 1.0), se = sqrt(var / NC);
        double t99 = mall - 2.328 * se;
        double ceb99 = clipped_mp_lcb(y, NC, C_CLIP, 0.01);
        double cbonf99 = clipped_mp_lcb(y, NC, C_CLIP, 0.0025);
        double cmin = coh[0]; for (int c = 1; c < 4; c++) if (coh[c] < cmin) cmin = coh[c];
        printf("DW12=0x%08x (NC=%d, nz=%d, clip=%d): mean_h18=%.2f(2^%.4f) mean_h20=%.2f mean_h21=%.2f(2^%.4f) mean_h26=%.2f(2^%.4f, nB=%llu) f26_0=%.4f f26_1=%.4f\n",
               DW12_4[di], NC, nz, nclip, (double)th18/NC, log2(sp18/NC), (double)th20/NC, (double)th21/NC, log2(sp21/NC),
               (double)th26/NC, log2(sp26/NC), (unsigned long long)tnB, (double)tf0/(double)th26, (double)tf1/(double)th26);
        printf("  q_pt=2^%.5f  Y_mean=2^%.5f  t99=2^%.5f  cEB99(d=.01)=2^%.5f  cBonf99(d=.0025)=2^%.5f  cmin512=2^%.5f\n",
               log2(mall), log2(my), log2(t99), log2(ceb99), log2(cbonf99), log2(cmin));
        printf("  sd/m=%.4f  sdY/mY=%.4f  coh=[2^%.5f,2^%.5f,2^%.5f,2^%.5f]  F=%.4f\n",
               sqrt(var)/mall, sqrt(vary)/my, log2(coh[0]), log2(coh[1]), log2(coh[2]), log2(coh[3]), F);
        if (ceb99 < min_ceb99) min_ceb99 = ceb99;
        if (cbonf99 < min_cbonf99) min_cbonf99 = cbonf99;
        if (t99 < min_t99) min_t99 = t99;
        if (mall < min_pt) min_pt = mall;
        wmean += wts[di] * mall;
        free(res);
    }
    double pool_ceb99 = clipped_mp_lcb(y_all, 4 * NC, C_CLIP, 0.01);
    free(y_all);
    if (fp) fclose(fp);
    printf("SUMMARY (8,192 fresh disjoint cores, C=2^-122, clipped=%d/8192):\n", tot_clip);
    printf("  wmean=2^%.5f  min_pt=2^%.5f  min_t99=2^%.5f  min_cEB99=2^%.5f  min_cBonf99=2^%.5f  pool_cEB99=2^%.5f\n",
           log2(wmean), log2(min_pt), log2(min_t99), log2(min_ceb99), log2(min_cbonf99), log2(pool_ceb99));
    return 0;
}
```
