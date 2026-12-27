# Self-Contained Two-Phase `p = 10` Zero-Bit `CV_1` Pin + Fixed `W[10]` (`0.0000 b` Online `F_10`) + Zero-State-Equation `W[11]` + Exact Full-`2^32` Zero-RAM `find_rch_exact` (`r = 13, 12`) + 16x64-Hoisted Dual-Coset `{0x1b, 0x31}` Top-6-Bit `ER19` BS64 Stage 0 + Pinned-`W[21]` + Single-Core (`M_max = 1`) Separable `W[0] x W[1]` `k = 17` MITM Phase-2 Engine on 46-Round SHA-256 (`R46 v2 FORTRESS-2B`, `218.926304194861 b`, `memory_log2_bytes = 20`)

- **Target Profile:** `sha256-r46-prefix-v1` (unmodified 46-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Probability Space (Fresh Independent Algorithmic Coins Input, Fixed Selected Target):** The claimed success probability (`>= 0.39`) is defined strictly over the uniform choice of the 256-bit fresh independent algorithmic coins `(seed0, seed1, seed2, seed3)` received as explicit input parameters by the exhibited entry point `u32 r46_p10_v2_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` for the fixed selected target `sha256-r46-prefix-v1`. Immediately on entry, `sha256_ctr_init(seed0, seed1, seed2, seed3)` compresses those input coins into the 256-bit keyed midstate `g_rng_h0..h7` (billed in `P0_sha256_ctr_init`), and every pseudorandom draw in BOTH Phase 1 (`sha256_ctr256(1u)`, billed in `D1_rng_sha256_ctr`) and Phase 2 (`sha256_ctr256(2u/3u)`, billed in `A2_rng_sha256_ctr`) is expanded deterministically from `(seed0..seed3, domain, 256-bit monotonic counter)` through that exhibited, gate-counted 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG (zero hardcoded-constant-only seeding). The input coins `(seed0..seed3)` are fresh algorithmic randomness; treating the keyed SHA-256 CTR-DRBG stream expansion as independent uniform 256-bit draws across the used events is a declared PRF heuristic (`H1`, `H11`). The 7 deterministic public-seed experiments (`H12`) are reproducibility and reduced-scale diagnostic evidence only and do not establish ideal independent coins for the full attack.
- **Attack Class & Scope Note:** Exploratory differential `ordinary-collision` construction (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`). Its evaluated work `time_log2 = board_score = 218.926304194861` (`memory_log2_bytes = 20`) remains above the `2^128` generic birthday collision security bound (`128` bits) and is evaluated strictly on the `sha256-r46-prefix-v1` exploratory Pareto track against baseline `sha256-r46-nominal-v2`.
- **Zero Advice, Zero ROM, Zero Bloom, Zero `static const` Arrays, Zero Runtime-Indexed Local Arrays, Zero RCH DFS Caps / Zero `Q -> P` Transfer Premise, ONLY 3 Standard `direct_gate_components`, Single-Core `M_max = 1` `k = 17` MITM (`512 KiB` RAM Built Online Once & Billed Explicitly in `gate-ledger.json`):** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables, `0` `static const` arrays in C99 (all FIPS IV / `K[0..45]` / `IMG_DS1_K4` values are compile-time hex literals; ELF `.rodata* = 0 B`), `0` `int8_*`/`int16_*` ledger rows (strictly `int32_*`/`int64_*`), `0` runtime-indexed function-local automatic arrays (every local/struct array is strictly compile-time literal-indexed), `0` unpriced bank/lane selectors (explicit 30-mux `int64_select` bank routing in `r46v2_mitm_k17_top6_bs64`, explicit 8-mux `int32_select` lane write in `build_mitm_k17_table`, explicit 7-mux `int32_select` lane read in `run_p2_subwindow_r46`), `0` nested-loop dynamic reads, `0` Bloom arrays, and **ZERO RCH DFS caps or reverse-constructed arrival transfer premises** (both `r = 13` and `r = 12` use exact zero-RAM full-`2^32` `find_rch_exact`, eliminating all RCH RAM banks and proving exact structural `0` cap loss!). The `16,384`-line `k = 17` inverse table `g_inv_w1[16384]` (`w256_u256_t`, `ab = 14`, `width = 256`, `524,288 B`, `8` `u32` lanes/line = `131,072` slots) is built deterministically online once per attack by `build_mitm_k17_table()` (`P2P_build_mitm_k17`, explicitly billed in `gate-ledger.json` categories `p2pre_*` at `B_P2_PREPROC = 7,031,737,784,850` g = `2^26.5304 D_46`, ZERO offline advice!). The single retained core `C_1` (`M_max = 1`) lives in 19 plain static `u32` scalars, so Phase 2 executes **ZERO shared draws across multiple cores** and **ZERO multi-core correlation**! Every counted `for`/`while` loop in `r46_p10_v2.c` explicitly bills `iterations + 1` terminating exit tests and `+ 1` terminating exit control decisions. Fresh-coin cap-loss upper-bound rows sum strictly to **`8.823e-20 << EPS_CAP_TOTAL = 5.000e-5`** (`2x` stress `2.873e-18 << 5.000e-5`; Phase-2 `R46_SUB_CAP_R17` Bernstein `0.00e+00` + pairwise-`H1` `R46_CAP_G1` Markov `3.289e-28` + `H8` Stage-0 Bernstein `0.00e+00` + `H10` Phase-1 downstream hitting-sub-window loss `8.823e-20` [Appendix G]; ZERO RCH DFS loss, ZERO bank-fill loss, ZERO dedup TV, ZERO Poisson/Le Cam approximation, and ZERO statistical UCB confidence `alpha` mixed into `EPS_CAP_TOTAL`!). Unified peak static memory **`646,822` bytes** (`631.7 KiB <= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `401,754` bytes headroom, `0` memory surcharge -> `board_score = time_log2`).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_46 = 72,546` gates/hash (`N_46 = 80,606`, `M_proc = 1`, total work summed over both phases and one-time deterministic MITM table preprocessing).

---

## 1. Two-Phase `R46-P10` (`p = 10`, Fixed `W[10]`, Zero-State-Equation `W[11]`, Exact Zero-RAM `find_rch_exact`, 16x64-Hoisted Dual-Coset BS64 Stage 0 `0.04284 D_46/outer`) + Single-Core `M_max = 1` Separable `W[0] x W[1]` `k = 17` MITM Phase-2 Engine (`0.015353 D_46/draw`)

This submission defines one unified freestanding C99 procedure `u32 r46_p10_v2_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` (complete verbatim source in Appendix A & D, `r46_p10_v2.c`, SHA-256 `22b5b4e884311afca103570b70a164f87430a7e4310caf01d11ebe352b08b56e`, `148,171` bytes) on the fixed public mathematical constants of the `b = 31` (`DK = 2^31`) `R46-P10` differential skeleton (`p = 10`, `K = 31`, `Q = 14`, `dW[0..9] = 0`, **FIXED `W[10]^L = 0x23a3fcdd` / `dW[10] = 0x54f956d5`**, **`T_11 = 0x2daadfab` with ZERO state equation on `W[11]`**, `W[22]^L_ref = 0xabf1dfbc`, Pinned `W[21]^L = 0xd1f7a842`, `W[20]^L in F_20_joint` [`64` words, base `0x16659a9b`, 6-dim affine space partitioned into two exact low-7-bit cosets `0x1b` and `0x31`], FIXED `W[19]^L = 0x0a7441e5`, `W[18]^L in F_18_8` [`8` words, base `0xe75aa2f2`, 3-dim affine space], FIXED `W[15]^L = 0xbfefe5fa`, FIXED `W[14]^L = 0xba1286f7`, `dW[21] = 0x11002000`, `dW[20] = 0x0a020000`, `dW[19] = 0x7d5bc980`, `dW[18] = 0x01f66194`, `dW[17] = 0xffdfd000`, `dW[16] = 0x040bbe58`, `dW[15] = 0xc00482bf`, `dW[14] = 0xb4cd5254`, `dW[13] = 0x6c36fc2b`). Combining: (a) the **16x64-Hoisted Dual-Coset `{0x1b, 0x31}` Top-6-Bit `ER19` Pure-Stock `u64` BS64 `eq19[0..6]` Stage-0 Filter** (`3,107.8 g/outer = 0.04284 D_46/outer`), (b) **exact zero-RAM full-`2^32` `find_rch_exact` at BOTH `r = 13` and `r = 12`** (`0` DFS cap loss, `0` RCH RAM banks, `0` `Q -> P` arrival transfer premise), and (c) the **Single-Core `M_max = 1` Separable `W[0] x W[1]` `k = 17` MITM Phase-2 Engine** (`w256_u256_t[16384]` = `512 KiB`, `ab = 14`, `width = 256`, `82,631 / 131,072` populated slots, Top-6-Bit `W[0]` hoisted 64-lane BS64 filter with explicit 30-mux `int64_select` bank routing at `1,113.82 g/draw = 0.015353 D_46/draw`), this `FORTRESS-2B` construction achieves **`time_log2 = board_score = 218.926304194861`** in **`631.7 KiB <= 1 MiB` (`memory_log2_bytes = 20`)**:

1. **Exact `p = 10` Zero-Bit `CV_1` Pin + TWO Free Equal Words (`W[0]`, `W[1]`) + Fixed `W[10]` (`0.0000 b` Online `F_10`) + Zero-State-Equation `W[11]` (`find_f11_wit`):**
   - Because `p = 10 = 8 + 2`, back-solving `W[2..9]` across rounds `r = 2..9` from ANY unmodified standard-IV `CV_1 = compress46(IV, B_0)` (`0` bits of `CV_1` pinned!) AND ANY pair of free 32-bit words `(W[0], W[1])` lands identically on ALL 8 words of the target state `S_10 = (A_9, A_8, A_7, A_6, E_9, E_8, E_7, E_6)` with ZERO adjustment to `W[10]` or `W[11]` (verified `8,192 / 8,192` live in `verify_r46_binding_path_v1.py`)!
   - Crucially, the back-solved word `W[9]` splits additively across `W[1]` and `W[0]`: `W[9] = C_a1 - (cv1[6] + K[1] + S0(a0) + MAJ(a0, cv1[0], cv1[1]) + S1(e0) + CH(e0, cv1[4], cv1[5]) + W[1])`, where `a0 = c_a0 + W[0]` and `e0 = c_e0 + W[0]` depend ONLY on `(CV_1, W[0])`. Substituting into `W[16]' = s1(W[14]) + W[9] + s0(W[1]) + W[0]` yields the exact **Separable `W[0] x W[1]` MITM Identity**:
     - `W[16]' == W[16]_core  <==>  (s0(W[1]) - W[1]) == R(CV_1, W[0]) (mod 2^32)`,
     where `R(CV_1, W[0]) = g_c_CR_BASE + cv1[6] + K[1] + S0(a0) + MAJ(a0, cv1[0], cv1[1]) + S1(e0) + CH(e0, cv1[4], cv1[5]) - W[0]` depends strictly on `(CV_1, W[0])`!
   - `W[10]` is fixed at `W[10]^L = 0x23a3fcdd`, `dW[10] = 0x54f956d5` (`ds0(W[10]^L, dW[10]) == -dW[18]`), injecting `dA_10 = dE_10 = dW[10]` deterministically at `r = 10` with **`0.0000 b` online `F_10` cost**!
   - The 8 words `W[19..12]` satisfy ALL 8 differential state equalities of `S_11`, leaving **`W[11]` with ZERO state equation**: ANY `w11 in F_11(dW[11], T_11 = 0x2daadfab)` guarantees `dW[26] = dW[19] + T_11 + dW[10] = 0` AND preserves `E_7^L == E_7^R` and `E_6^L == E_6^R` identically!
2. **16x64-Hoisted Dual-Coset `{0x1b, 0x31}` Top-6-Bit `ER19` BS64 Single-Core Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^218.118598 D_46`):** Executes up to `P1_G_WIN = 2105411740993646002374692533468883876` independent `2^102`-outer windows (`P1_WIN_SUBS = 2^46` sub-windows x `P1_SUB_SGRPS = 2^46` super-groups x `1,024` outers [`16` `lo26` x `64` `top6` lanes] = `2^102` `S_23` outers/win = `2^108` `F_20_joint` leaves/win), stopping immediately (`return 1u`) on the first valid core `C_1`:
   - **Stage 0 (`D1_rng..D1f`):** All 64 affine words of `F_20_joint` satisfy `(w20 & 0x7F) in {0x1b, 0x31}` (32 words per coset, all odd). Each `1,024`-outer super-group draws `1` exhibited, fully gate-counted 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG block (`sha256_ctr256(1u)`, keyed once via `sha256_ctr_init(seed0..seed3)` with a full 256-bit monotonic counter `g_rng_c0..c3` of period `2^256 >> 2^213` — ZERO counter wrap-around, billed at `145,456 g/draw` = `142.05 g/outer`, ZERO external oracle, ZERO zero-cost randomness rows!), hoists all `u4`-invariant rounds `r = 22..19` and `96` top-6-bit broadcasts once across `16` `lo26` offsets, runs a pure-bitwise bit-0 fast-kill (`50%` immediate kill valid across all 64 `top6` lanes and both cosets simultaneously!), and on bit-0 survivors calls straight-line branchless `r46v2_p1_u4_top6_eq19_bs64` (`K_f = 1`, `0` loops, `0` RAM, `0` `.rodata`, evaluating `eq19[0..6] == 0` simultaneously across all 64 `top6` lanes for BOTH `0x1b` and `0x31` cosets!). Surviving `lo7` lanes (`~1.55%` of outers) call straight-line unrolled `r46v2_eq19_pfx5_dual` (`0`-child reuse over the surviving coset(s), `0.057165` evals/outer vs `1.0416` in scalar `pfx6`!), and surviving `eq19` hits execute the zero-ROM 3-dim `GF(2)` Gray walk over all `8` exact `F_18_8` constants (`P1_CAP_F18 = 32` per `2^56`-outer sub-window, `E = 2.000`). Per-`2^56`-sub-window Bernstein caps `(585,000,000,000,000, 1,200,000,000,000,000, 4,900,000,000,000,000, 60,000,000,000)` have `exp(-1.33e6) < 10^-100` overflow, giving **`B_WIN_P1 = 15,758,582,571,482,158,248,442,235,799,480,090` g/win (`3,107.8 g/outer = 0.04284 D_46/outer = 2^-4.5449 D_46/outer`)**.
   - **Stage 2 & Stage 3 (`D5..D7`):** Pure-`u32` BitWave `eq17 + F_17` (`P1_OUT_CAP_R17 = 32` checked after `F_17`, matching native `400M` `c32_eb99_b = 15.911394 b` 1-to-1!) and `eq16 + F_16` (`P1_CAP_EQ16 = 4`, `P1_OUT_CAP_R16 = 32`) sharing ONE contiguous 64-word (`ab = 6`, `2 KiB`) union RAM `g_r17_r16_union[64]` (with `g_r16_buf[i16].v` isolated in `phase1_scan_r16_buf`, `0` nested-loop dynamic reads!), fixed `W[15] = 0xbfefe5fa` and `W[14] = 0xba1286f7`, **exact zero-RAM full-`2^32` `find_rch_exact` at BOTH `r = 13` and `r = 12`** (`K_f = 2`, `0` DFS cap loss, `0` RCH RAM banks!), and exact zero-RAM full-`2^32` `find_f11_wit` (`K_f = 1`, `P1_CAP_F11 = 1 == P1_CAP_R13`). The first valid core `C_1` (`M_max = 1`) is stored directly into 19 plain static `u32` scalars `g_c_*`, returning immediately! Across up to `P1_G_WIN = 2105411740993646002374692533468883876` windows (`2^222.663514` outers), charged density `2^-221.949818` yields **`lam_LCB = 1.640000`** (`lam_base = 3.280000`, `FORTRESS-2B`!) and exact non-empty core probability **`P(N >= 1) >= 1 - exp(-1.640000) = 0.80601996`** (`P(N = 0) <= 1.940e-01`).
3. **One-Time Deterministic `k = 17` MITM Table Build (`build_mitm_k17_table()`, Billed Explicitly at `2^26.5304 D_46`) + Single-Core Separable `W[0] x W[1]` `k = 17` MITM Phase 2 (`phase2_online_r46()`, Appendix A — Charged in Full via `B_online = 2^217.704380 D_46`):**
   - Immediately after Phase 1 returns `C_1`, `build_mitm_k17_table()` runs once (`P2P_build_mitm_k17`, full `2^32` loop filling `g_inv_w1[16384]` [`w256_u256_t`, `ab = 14`, `width = 256`, `524,288 B`, explicit 8-mux `int32_select` lane update] with all `131,075` preimages having `(s0(w) - w) < 131,072`, populating `82,631 / 131,072 = 0.63042450` distinct slots, `0` offline advice!).
   - Phase 2 executes up to `R46_G_WIN = 4408448292667708506614409403045945310` (`0x035109482C213961_840EAB28705E9FDE`) independent `2^102`-draw windows (`2^26` sub-windows x `2^60` fresh standard-IV `B_0 -> CV_1` compressions x `65,536` Free-`W[0]` sweeps `w0 = (m << 16) | (l << 26)`). For each `CV_1`, straight-line unrolled `r46v2_mitm_k17_top6_bs64` (`1,024` calls per `CV_1`, explicit 30-mux `int64_select` bank routing, billed strictly under standard stock `int32_*`/`int64_*` caps!) evaluates `R(CV_1, W[0]) >> 17 == 0` across 64 `top6` lanes simultaneously (`2^-15` pass rate -> `2.0` triggers per `CV_1`!). Surviving lanes read the full 256-bit line `ln = g_inv_w1[r_val >> 3u]` (`mem_r256_ab14` under per-`2^60`-`CV_1` sub-window Bernstein cap `R46_SUB_CAP_R17 = 2.35e18`, `0` per-`CV_1` drops, `exp(-1.01e+12) = 0.00e+00`!), extract `w1p` via the explicitly billed 7-mux `int32_select` lane tree, verify `(s0(w1p) - w1p) == r_val` (guaranteeing exact 32-bit `W[16]' == W[16]_core` at `2^-15 * 82,631/131,072 = 82,631/2^32 = 2^-15.665604` instead of `2^-32`!), and confirm `W[16..21]' == core/pin`, `1q-SG(W[22]')`, and `compress46_reg` (`R46_CAP_G1 = 3` per `2^102` win -> `6` calls/win billed under `target_compressions = 6 * R46_G_WIN` at `N_46 = 80,606`), at ONLY `1,113.82 g/draw = 0.015353 D_46/draw = 2^-6.0253 D_46/draw`, delivering **`time_log2 = board_score = 218.926304194861`**!

---

## 2. Exact Round-by-Round Differential Mechanism (`S_31 -> Round 31 -> S_32 -> S_46`) & Full-Domain `2^32` / `2^64` Schedule Fiber Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 10..22`, `dW[0..9] = 0`, FIXED `W[10]^L = 0x23a3fcdd` / `dW[10] = 0x54f956d5`, ZERO-state-eq `W[11]` with `ds0(W[11], dW[11]) = 0x2daadfab`, FIXED `W[14] = 0xba1286f7`, FIXED `W[15] = 0xbfefe5fa`, `W[18]^L in F_18_8`, FIXED `W[19]^L = 0x0a7441e5`, `W[20]^L in F_20_joint`, Pinned `W[21]^L = 0xd1f7a842`, `dW[22] = 2^31`):** Drives `S_10^L == S_10^R` into `S_23 in CORE_b31` with `W[22] in 1q-SG` (`63,488 / 2^32`, `16.045804 b`). Because `dW[25] = dW[18] + ds0(W[10], dW[10]) + dW[9] = dW[18] - dW[18] + 0 = 0` and `dW[26] = dW[19] + ds0(W[11], dW[11]) + dW[10] = 0x7d5bc980 + 0x2daadfab + 0x54f956d5 = 0` identically, the schedule difference satisfies `dW[23..30] = 0, dW[31] = 2^31, dW[32..45] = 0` (`Q = 14`) identically!
2. **Round 23 (`dW[23] = 0`, deterministic `P = 1`):** Yields `dA_23 = 2^31, dE_23 = 0` (`bad0 = 0` across all `288` independent cores).
3. **7-Step Conditional Convergence (`r = 24..30`, `dW[24..30] = 0`):** Arrives at `dS_31 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`.
4. **Round 31 Exact Cancellation (`dW[31] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 32..45`, `dW[32..45] = 0`):** Cancels `dh_31` identically in `T1_31`, yielding `S_32^L == S_32^R`, `S_46^L == S_46^R`, equal Davies-Meyer output `CV_2^L == CV_2^R`, and equal complete 3-block 46-round digests after identical FIPS-180-4 Block-3 `PAD3` (`len = 1024` bits).

Verbatim bit-exact 46-round FIPS-180-4 recurrence replay witness (checked live in `experiments/verify_r46_fips_s32_witness.py`, Trial 0):
```text
  ML[0..15]: 6cd8b5a9 1f5794e0 f27183d8 075f8c6c 26970f42 6ba66781 14464f49 dc061663 f1d4f3c5 679a4a73 23a3fcdd d34e536e cb534940 546bb695 ba1286f7 bfefe5fa
  MR[0..15]: 6cd8b5a9 1f5794e0 f27183d8 075f8c6c 26970f42 6ba66781 14464f49 dc061663 f1d4f3c5 679a4a73 789d53b2 ffb4bad8 52aefad0 c0a2b2c0 6edfd94b 7ff468b9
  dW[0..9] = 0, W[10]^L = 23a3fcdd FIXED (dW[10]=54f956d5, ds0=-dW[18]), W[11] ZERO-STATE-EQ (ds0=2daadfab), W[16..21]^L = (0eeb0966, 20c67590, e75aa2f2, 0a7441e5, 16659a9b, d1f7a842), dW[22] = 80000000, dW[23..30] = 0, dW[31] = 80000000, dW[32..45] = 0 (Q=14)
  S_23: dA=(00000000 00000000 22140240 80000000) dE=(00000000 00082200 20040200 7ffffe00) | r=23 dW=00000000 -> dA_23=80000000 dE_23=0
  S_31: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=31 dW=80000000 -> S_32^L == S_32^R
  S_32..S_46: r=32..45 dW=00000000 -> S_46^L == S_46^R (equal Davies-Meyer CV_2^L == CV_2^R -> equal 3-block PAD3 digest)
```

Exact full-domain `2^32` / `2^64` schedule fiber cardinalities (verified by exact arithmetic over full `2^32`, zero sampling error):
- Online fibers (`p = 10`, `0`-bit `CV_1` pin + two free equal words `(W[0], W[1])`, FIXED `W[10]` -> `0.0000 b` online `F_10`, ZERO-state-eq `W[11]` -> `0.0000 b` online `F_11`, `k = 17` MITM table occupancy `82,631 / 131,072` for `W[16]' == W[16]_core`, per-core `W[17..20]_core`, Pinned `W[21]`): `R(CV_1, W[0]) >> 17 == 0` (`15.000000 b`) x MITM slot occupancy `82,631 / 131,072` (`0.665604 b`) -> exact 32-bit `W[16]' == W[16]_core` (`15.665604 b`, saving `-16.334396 b` per draw!); `W[17..21]' == core/pin` (`160.000000 b`); `|1q-SG(W[22])| = 63,488 / 2^32` (`16.045804 b`); `|F_31(k31=4)| = 2^29 / 2^32 = 1/8` (`3.000000 b`) -> exact product `base_pin_f = 2.432347601040e-59` (`194.711407 b`).
- Phase-1 100%-coverage exact 11-word joint `J_8` (`lim = 0`, ZERO `d12`-independence assumption, ZERO sampling error, per `S_23` outer = `64` leaves in `F_20_joint`): `|F_20_joint| = 64 = 2^6` -> `E[eq19 | outer] = 64 / 2^32 = 2^-26` (`26.000000 b`); `|F_18_8| = 8 / 2^32` (`29.000000 b`); `|F_17| = 81,920 / 2^32` (`15.678072 b`); `|F_16| = 1,024 / 2^32` (`22.000000 b`); fixed `W[15]` (`32.000000 b`) and `W[14]` (`32.000000 b`), plus exact 100%-coverage joint `(dW[12], W[13], W[12], dW[11], W[11])` integration (`63.547064 b`) -> exact 11-word **`H4_EXACT_J8 = 220.225136 b` per `S_23` outer**! Seven distinct 46-round `R46-P10` schedules are replayed live in `experiments/verify_r46_p10_v1.py` (`sched7_ok = 7/7`, `fixed_w10_14_15_ok = 1`).

---

## 3. Phase 1 (`Appendix D`): Per-Site / Per-Loop AST Gate Matrix & Exact Category Reconciliation (`B_WIN_P1 = 15,758,582,571,482,158,248,442,235,799,480,090` g/win = `0.04284 D_46/outer`)

### 3.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (Phase 1)

*Exact Loop-Termination Accounting (`iterations + 1` terminating exit tests & `+ 1` exit control decisions):* Every counted Phase-1 loop (`sh < P1_WIN_SUBS_HI` `8,388,608 + 1`, `sl < P1_WIN_SUBS_LO` `8,388,608 + 1`, `sup < P1_WIN_SUPER` `1,048,576 + 1`, `blk < P1_WIN_BLOCKS` `64 + 1`, `tr < P1_WIN_TRIALS` `1,048,576 + 1` in `D0_p1_win_ctrl` + `D1a_sgrp_base_1024`; `mu < P1_LO26_GRP` `16 + 1` split across `D1b_lo26_bit0_chk` + `D1a_sgrp_base_1024`; `ln < 64` `64 + 1 = 65` in `D1c_bs64_dual_lo7`; `j < 64` = `64 + 1 = 65` in `D1f_eq19_f18_gray8`; `b < 32` = `32 + 1 = 33`, `i17 < n17` `<= 32 + 1`, `i16 < n16` `<= 32 + 1`, `iter < P1_DFS_ITERS_HOST` `<= 4,194,304 + 1` in `D5_close_eq17_f17` & `D6_ext16_f16_w15w14`; nested `hi < 65,536` `65,536 + 1` x `lo < 65,536` `65,536 + 1` = `2^32 + 131,073` terminating tests in BOTH `D6b_r13_r12_rch_exact` and `D7_f11_wit_and_core`) explicitly bills `iterations + 1` unsigned compares and `+ 1` terminating exit control decisions in Table 3.1 and Table 3.2.

| Site ID (One-Time Startup CTR-DRBG Midstate Init, Count = `1` Per Attack) | Mult | `dc` | `wb` | Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates |
|---|---:|---:|---:|---|---:|
| `P0_sha256_ctr_init` | `1` | `1` | `512` | `int32_add:600, int32_and:192, int32_or:576, int32_xor:704` | `141,043` |

| Site ID (Per `2^102`-Outer Phase-1 Window, Multiplied by `P1_G_WIN`) | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `19,184,614,118,132,943,945,742` | `151,115,731,955,428,811,082,176` | `int32_add:4796153881376956874756, int32_equal:281474976710660, int32_ucompare:19184615173664089833473, int64_add:2, int64_equal:2, int64_ucompare:2` | `3,647,585,650,393,671,385,753,271` |
| `D1_rng_sha256_ctr` | `4,951,760,157,141,521,099,596,496,896` | `6` | `512` | `int32_add:600, int32_and:192, int32_or:576, int32_xor:704, int64_add:4, int64_equal:3, int64_or:4` | `707,859,066,223,537,582,708,418,827,780,096` |
| `D1a_sgrp_base_1024` | `4,951,760,157,141,521,099,596,496,896` | `10` | `8,192` | `int32_add:16, int32_and:128, int32_not_equal:96, int32_or:52, int32_subtract:28, int32_ucompare:4, int32_xor:58, int64_select:100, int64_subtract:4, int64_ucompare:4` | `331,837,255,170,681,894,968,359,642,988,544` |
| `D1b_lo26_bit0_chk` | `79,228,162,514,264,337,593,543,950,336` | `6` | `2,048` | `int32_add:18, int32_and:42, int32_not_equal:1, int32_or:36, int32_subtract:44, int32_ucompare:4, int32_xor:74` | `1,674,645,671,064,005,303,714,738,478,252,032` |
| `D1c_bs64_dual_lo7` | `41,165,715,343,933,440,000,000,000,000` | `140` | `1,536` | `int32_add:92, int32_and:370, int32_not_equal:202, int32_or:36, int32_subtract:46, int32_ucompare:106, int32_xor:50, int64_and:781, int64_not_equal:65, int64_or:323, int64_select:242, int64_xor:663` | `9,659,740,934,030,701,363,200,000,000,000,000` |
| `D1d_lo7_scalar_surv` | `84,442,493,013,196,800,000,000,000,000` | `10` | `960` | `int32_add:18, int32_and:52, int32_not_equal:3, int32_or:38, int32_select:12, int32_subtract:54, int32_ucompare:6, int32_xor:74, int64_not_equal:1` | `1,812,473,670,035,256,115,200,000,000,000,000` |
| `D1e_pfx5_eval_eq19` | `344,806,846,470,553,600,000,000,000,000` | `3` | `160` | `int32_add:2, int32_and:12, int32_equal:2, int32_or:2, int32_subtract:16, int32_ucompare:2, int32_xor:10` | `1,518,874,158,702,788,608,000,000,000,000,000` |
| `D1f_eq19_f18_gray8` | `4,222,124,650,659,840,000,000,000` | `84` | `1,440` | `int32_add:96, int32_and:63, int32_equal:10, int32_or:20, int32_select:8, int32_subtract:68, int32_ucompare:71, int32_xor:68, int64_and:64, int64_equal:64, int64_not_equal:1` | `241,860,188,488,398,274,560,000,000,000` |
| `D5_close_eq17_f17` | `2,251,799,813,685,248` | `4,194,464` | `8,389,632` | `int32_add:75498892, int32_and:172039188, int32_equal:58720288, int32_or:50358400, int32_select:25180384, int32_subtract:50332460, int32_ucompare:25167063, int32_xor:41972574, int64_and:9248, int64_equal:4195425, int64_or:12512, int64_select:8960, mem_r32_ab6:32, mem_r64_ab6:4194370, mem_r8_ab6:4194304, mem_w32_ab6:32, mem_w64_ab6:66, mem_w8_ab6:8388608` | `244,757,360,122,976,818,666,930,176` |
| `D6_ext16_f16_w15w14` | `281,474,976,710,656` | `4,194,528` | `8,390,656` | `int32_add:75497892, int32_and:171971728, int32_equal:58720388, int32_or:50333056, int32_select:25166656, int32_subtract:50332704, int32_ucompare:25166015, int32_xor:41945360, int64_and:800, int64_equal:4194369, int64_or:896, int64_select:512, mem_r32_ab6:32, mem_r64_ab6:4194370, mem_r8_ab6:4194304, mem_w32_ab6:32, mem_w64_ab6:66, mem_w8_ab6:8388608` | `30,592,295,338,220,284,001,910,784` |
| `D6b_r13_r12_rch_exact` | `140,737,488,355,328` | `12,885,033,025` | `274,877,907,968` | `int32_add:12884967488, int32_and:12884901952, int32_equal:8589934608, int32_or:17179869248, int32_subtract:21474836544, int32_ucompare:4295098385, int32_xor:25769803840` | `1,269,375,896,717,524,168,289,026,048` |
| `D7_f11_wit_and_core` | `70,368,744,177,664` | `8,590,067,713` | `137,438,957,568` | `int32_add:12884968424, int32_and:700, int32_equal:4294967360, int32_not_equal:64, int32_or:17179869684, int32_subtract:4294967896, int32_ucompare:4295098433, int32_xor:17179870184` | `351,194,866,118,582,884,372,578,304` |

### 3.2 Exact Phase-1 Category-by-Category Ledger Reconciliation (`B_P0_INIT + P1_G_WIN * B_WIN_P1`, Per-Window `B_WIN_P1 = 15,758,582,571,482,158,248,442,235,799,480,090` g/win)

| Ledger Category ID | Per-Win Count (plus `P0` once where noted) | Unit Cap (g) | Per-Win Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p1_int32_add` | `10,473,623,800,995,245,278,412,830,408,708` | `154` | `1,612,938,065,353,267,772,875,575,882,941,032` | `D0_p1_win_ctrl(1*4796153881376956874756) + D1_rng_sha256_ctr(4,951,760,157,141,521,099,596,496,896*600) + D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*16) + D1b_lo26_bit0_chk(79,228,162,514,264,337,593,543,950,336*18) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*92) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*18) + D1e_pfx5_eval_eq19(344,806,846,470,553,600,000,000,000,000*2) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*96) + D5_close_eq17_f17(2,251,799,813,685,248*75498892) + D6_ext16_f16_w15w14(281,474,976,710,656*75497892) + D6b_r13_r12_rch_exact(140,737,488,355,328*12884967488) + D7_f11_wit_and_core(70,368,744,177,664*12884968424)` |
| `p1_int32_and` | `28,672,420,790,517,967,406,636,287,918,080` | `32` | `917,517,465,296,574,957,012,361,213,378,560` | `D1_rng_sha256_ctr(4,951,760,157,141,521,099,596,496,896*192) + D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*128) + D1b_lo26_bit0_chk(79,228,162,514,264,337,593,543,950,336*42) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*370) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*52) + D1e_pfx5_eval_eq19(344,806,846,470,553,600,000,000,000,000*12) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*63) + D5_close_eq17_f17(2,251,799,813,685,248*172039188) + D6_ext16_f16_w15w14(281,474,976,710,656*171971728) + D6b_r13_r12_rch_exact(140,737,488,355,328*12884901952) + D7_f11_wit_and_core(70,368,744,177,664*700)` |
| `p1_int32_equal` | `689,657,574,099,548,776,245,674,115,076` | `63` | `43,448,427,168,271,572,903,477,469,249,788` | `D0_p1_win_ctrl(1*281474976710660) + D1e_pfx5_eval_eq19(344,806,846,470,553,600,000,000,000,000*2) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*10) + D5_close_eq17_f17(2,251,799,813,685,248*58720288) + D6_ext16_f16_w15w14(281,474,976,710,656*58720388) + D6b_r13_r12_rch_exact(140,737,488,355,328*8589934608) + D7_f11_wit_and_core(70,368,744,177,664*4294967360)` |
| `p1_int32_not_equal` | `9,123,399,116,114,000,146,754,435,022,848` | `63` | `574,774,144,315,182,009,245,529,406,439,424` | `D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*96) + D1b_lo26_bit0_chk(79,228,162,514,264,337,593,543,950,336*1) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*202) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*3) + D7_f11_wit_and_core(70,368,744,177,664*64)` |
| `p1_int32_or` | `11,342,401,605,857,628,579,036,387,082,240` | `32` | `362,956,851,387,444,114,529,164,386,631,680` | `D1_rng_sha256_ctr(4,951,760,157,141,521,099,596,496,896*576) + D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*52) + D1b_lo26_bit0_chk(79,228,162,514,264,337,593,543,950,336*36) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*36) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*38) + D1e_pfx5_eval_eq19(344,806,846,470,553,600,000,000,000,000*2) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*20) + D5_close_eq17_f17(2,251,799,813,685,248*50358400) + D6_ext16_f16_w15w14(281,474,976,710,656*50333056) + D6b_r13_r12_rch_exact(140,737,488,355,328*17179869248) + D7_f11_wit_and_core(70,368,744,177,664*17179869684)` |
| `p1_int32_select` | `1,013,343,756,940,534,789,928,090,861,568` | `96` | `97,281,000,666,291,339,833,096,722,710,528` | `D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*12) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*8) + D5_close_eq17_f17(2,251,799,813,685,248*25180384) + D6_ext16_f16_w15w14(281,474,976,710,656*25166656)` |
| `p1_int32_subtract` | `15,595,406,063,618,337,259,205,167,153,152` | `154` | `2,401,692,533,797,223,937,917,595,741,585,408` | `D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*28) + D1b_lo26_bit0_chk(79,228,162,514,264,337,593,543,950,336*44) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*46) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*54) + D1e_pfx5_eval_eq19(344,806,846,470,553,600,000,000,000,000*16) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*68) + D5_close_eq17_f17(2,251,799,813,685,248*50332460) + D6_ext16_f16_w15w14(281,474,976,710,656*50332704) + D6b_r13_r12_rch_exact(140,737,488,355,328*21474836544) + D7_f11_wit_and_core(70,368,744,177,664*4294967896)` |
| `p1_int32_ucompare` | `5,896,854,928,674,501,151,094,688,710,657` | `125` | `737,106,866,084,312,643,886,836,088,832,125` | `D0_p1_win_ctrl(1*19184615173664089833473) + D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*4) + D1b_lo26_bit0_chk(79,228,162,514,264,337,593,543,950,336*4) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*106) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*6) + D1e_pfx5_eval_eq19(344,806,846,470,553,600,000,000,000,000*2) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*71) + D5_close_eq17_f17(2,251,799,813,685,248*25167063) + D6_ext16_f16_w15w14(281,474,976,710,656*25166015) + D6b_r13_r12_rch_exact(140,737,488,355,328*4295098385) + D7_f11_wit_and_core(70,368,744,177,664*4295098433)` |
| `p1_int32_xor` | `21,391,516,027,176,177,505,605,280,333,824` | `32` | `684,528,512,869,637,680,179,368,970,682,368` | `D1_rng_sha256_ctr(4,951,760,157,141,521,099,596,496,896*704) + D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*58) + D1b_lo26_bit0_chk(79,228,162,514,264,337,593,543,950,336*74) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*50) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*74) + D1e_pfx5_eval_eq19(344,806,846,470,553,600,000,000,000,000*10) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*68) + D5_close_eq17_f17(2,251,799,813,685,248*41972574) + D6_ext16_f16_w15w14(281,474,976,710,656*41945360) + D6b_r13_r12_rch_exact(140,737,488,355,328*25769803840) + D7_f11_wit_and_core(70,368,744,177,664*17179870184)` |
| `p1_int64_add` | `19,807,040,628,566,084,398,385,987,586` | `314` | `6,219,410,757,369,750,501,093,200,102,004` | `D0_p1_win_ctrl(1*2) + D1_rng_sha256_ctr(4,951,760,157,141,521,099,596,496,896*4)` |
| `p1_int64_and` | `32,150,693,899,610,708,694,418,329,698,304` | `64` | `2,057,644,409,575,085,356,442,773,100,691,456` | `D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*781) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*64) + D5_close_eq17_f17(2,251,799,813,685,248*9248) + D6_ext16_f16_w15w14(281,474,976,710,656*800)` |
| `p1_int64_equal` | `15,125,507,076,933,942,980,118,577,154` | `127` | `1,920,939,398,770,610,758,475,059,298,558` | `D0_p1_win_ctrl(1*2) + D1_rng_sha256_ctr(4,951,760,157,141,521,099,596,496,896*3) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*64) + D5_close_eq17_f17(2,251,799,813,685,248*4195425) + D6_ext16_f16_w15w14(281,474,976,710,656*4194369)` |
| `p1_int64_not_equal` | `2,760,218,212,493,521,059,840,000,000,000` | `127` | `350,547,712,986,677,174,599,680,000,000,000` | `D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*65) + D1d_lo7_scalar_surv(84,442,493,013,196,800,000,000,000,000*1) + D1f_eq19_f18_gray8(4,222,124,650,659,840,000,000,000*1)` |
| `p1_int64_or` | `13,316,333,096,747,493,925,246,348,558,336` | `64` | `852,245,318,191,839,611,215,766,307,733,504` | `D1_rng_sha256_ctr(4,951,760,157,141,521,099,596,496,896*4) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*323) + D5_close_eq17_f17(2,251,799,813,685,248*12512) + D6_ext16_f16_w15w14(281,474,976,710,656*896)` |
| `p1_int64_select` | `10,457,279,128,966,364,831,478,345,367,552` | `192` | `2,007,797,592,761,542,047,643,842,310,569,984` | `D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*100) + D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*242) + D5_close_eq17_f17(2,251,799,813,685,248*8960) + D6_ext16_f16_w15w14(281,474,976,710,656*512)` |
| `p1_int64_subtract` | `19,807,040,628,566,084,398,385,987,584` | `314` | `6,219,410,757,369,750,501,093,200,101,376` | `D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*4)` |
| `p1_int64_ucompare` | `19,807,040,628,566,084,398,385,987,586` | `253` | `5,011,181,279,027,219,352,791,654,859,258` | `D0_p1_win_ctrl(1*2) + D1a_sgrp_base_1024(4,951,760,157,141,521,099,596,496,896*4)` |
| `p1_int64_xor` | `27,292,869,273,027,870,720,000,000,000,000` | `64` | `1,746,743,633,473,783,726,080,000,000,000,000` | `D1c_bs64_dual_lo7(41,165,715,343,933,440,000,000,000,000*663)` |
| `p1_mem_r32_ab6` | `81,064,793,292,668,928` | `6,048` | `490,279,869,834,061,676,544` | `D5_close_eq17_f17(2,251,799,813,685,248*32) + D6_ext16_f16_w15w14(281,474,976,710,656*32)` |
| `p1_mem_r64_ab6` | `10,625,491,782,592,867,860,480` | `12,096` | `128,525,948,602,243,329,640,366,080` | `D5_close_eq17_f17(2,251,799,813,685,248*4194370) + D6_ext16_f16_w15w14(281,474,976,710,656*4194370)` |
| `p1_mem_r8_ab6` | `10,625,324,586,456,701,730,816` | `1,512` | `16,065,490,774,722,533,016,993,792` | `D5_close_eq17_f17(2,251,799,813,685,248*4194304) + D6_ext16_f16_w15w14(281,474,976,710,656*4194304)` |
| `p1_mem_w32_ab6` | `81,064,793,292,668,928` | `6,270` | `508,276,253,945,034,178,560` | `D5_close_eq17_f17(2,251,799,813,685,248*32) + D6_ext16_f16_w15w14(281,474,976,710,656*32)` |
| `p1_mem_w64_ab6` | `167,196,136,166,129,664` | `12,414` | `2,075,572,834,366,333,648,896` | `D5_close_eq17_f17(2,251,799,813,685,248*66) + D6_ext16_f16_w15w14(281,474,976,710,656*66)` |
| `p1_mem_w8_ab6` | `21,250,649,172,913,403,461,632` | `1,662` | `35,318,578,925,382,076,553,232,384` | `D5_close_eq17_f17(2,251,799,813,685,248*8388608) + D6_ext16_f16_w15w14(281,474,976,710,656*8388608)` |
| `p1_ctrl_wb_frame_direct` | `1` (`1,539` once + `2105411740993646002374692533468883876` x `1,291,988,915,449,394,541,657,630,443,576,781`) | `direct` | `1,291,988,915,449,394,541,657,630,443,576,781` | `P0_sha256_ctr_init (3*1 + 3*512 = 1,539) + P1_G_WIN * [3*8,196,999,861,454,640,911,531,903,025,166 (dc) + 3*404,829,953,122,111,861,414,900,866,746,816 (wb) + 52,908,056,498,695,034,678,332,134,260,835 (Table 3.3 call-frame mux)]` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`15,758,582,571,482,158,248,442,235,799,480,090`** | **One-time `B_P0_INIT = 141,043` g + `P1_G_WIN = 2105411740993646002374692533468883876` x `B_WIN_P1` (`33,178,304,767,416,377,752,052,868,949,556,866,427,149,531,167,365,621,488,934,153,384,028,840` g) `+ B_P2_PREPROC = 7,031,737,784,850` g => `B_pre = 33,178,304,767,416,377,752,052,868,949,556,866,427,149,531,167,365,621,488,941,185,121,954,733` g = `2^218.118598 D_46`** |

### 3.3 Phase-1 Call-Frame Mux (`Table 4.2C` — Every Phase-1 `LOCAL_NOINLINE` Callee Enumerated)

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r46v2_p1_u4_top6_eq19_bs64` | `1` | `7616` | `128` | `41,165,715,343,933,440,000,000,000,000` | `387` | `15,931,131,838,102,241,280,000,000,000,000` | phase1_run_subwindow (single call site after bit-0 pass -> K_f=1, W_r=128 -> 387 g/call) |
| `r46v2_eq19_pfx5_dual` | `1` | `640` | `96` | `84,442,493,013,196,800,000,000,000,000` | `291` | `24,572,765,466,840,268,800,000,000,000,000` | phase1_run_subwindow (single call site per dual-coset lo7 survivor -> K_f=1, W_r=96 -> 291 g/call) |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `74,309,393,851,613,184` | `1,446` | `107,451,383,509,432,664,064` | phase1_close_f18_survivor (eq17, eq16) |
| `extract_lsbeq_fiber` | `2` | `608` | `32` | `2,533,274,790,395,904` | `2,022` | `5,122,281,626,180,517,888` | phase1_close_f18_survivor (eq17, eq16 c32 on g_r17_r16_union[64] ab=6) |
| `find_rch_exact` | `2` | `320` | `64` | `140,737,488,355,328` | `1,350` | `189,995,609,279,692,800` | phase1_scan_r16_buf (exact zero-RAM full-2^32 r=13, r=12 -> 0 DFS cap loss!) |
| `find_f11_wit` | `1` | `96` | `64` | `70,368,744,177,664` | `195` | `13,721,905,114,644,480` | phase1_scan_r16_buf (exact zero-RAM full-2^32 zero-state-eq W[11] in F_11) |
| `verify_phase1_core_r46` | `1` | `416` | `32` | `70,368,744,177,664` | `99` | `6,966,505,673,588,736` | phase1_scan_r16_buf (R46-P10 core verify, literal-only ML[33]/MR[33]) |
| `phase1_close_f18_survivor` | `1` | `0` | `32` | `2,251,799,813,685,248` | `99` | `222,928,181,554,839,552` | phase1_run_subwindow (inline g_surv_f18 close) |
| `phase1_run_subwindow` | `1` | `0` | `32` | `70,368,744,177,664` | `99` | `6,966,505,673,588,736` | phase1_run_window (2^46 sub-windows of 2^56 outers) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores (D0) |
| `sha256_ctr256` | `3` | `32` | `256` | `4,951,760,157,141,521,099,596,496,896` | `2,505` | `12,404,159,193,639,510,354,489,224,724,480` | phase1_run_subwindow (dom=1) + run_p2_subwindow_r46 (dom=2, dom=3) |

---

## 4. Phase 2 (`Appendix A`): One-Time Deterministic `k = 17` MITM Preprocessing (`B_P2_PREPROC = 7,031,737,784,850` g), Per-Site / Per-Loop AST Gate Matrix (`B_WIN_P2_TOT = 5,647,758,812,053,687,365,976,469,212,850,665` g/win = `0.015353 D_46/draw`), Addressed-Memory Proofs, & Direct Boolean Circuits

### 4.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (One-Time `P2P_build_mitm_k17` + Per-Window Phase 2)

*Exact Loop-Termination Accounting (`iterations + 1` terminating exit tests & `+ 1` exit control decisions):* Every counted Phase-2 loop (`zi < R46_MITM_LINES` `16,384 + 1`, nested `hi < 65,536` `65,536 + 1` x `lo < 65,536` `65,536 + 1` = `2^32 + 131,073` terminating exit tests in `P2P_build_mitm_k17`; `ws < R46_WIN_SUBS` `67,108,864 + 1`, `st < R46_SUB_TOP` `1,048,576 + 1`, `sm < R46_SUB_MID` `1,048,576 + 1`, `si < R46_SUB_IN` `1,048,576 + 1` in `A1_win_ctrl`; `m < 1,024` `1,024 + 1` split across `A3_mitm_k17_top6_bs64` + `A2_b0_cv1_prep`; `l < 64` `64 + 1 = 65` in `A3b_r17_scan64_lookup`) explicitly bills `iterations + 1` unsigned compares and `+ 1` terminating exit control decisions in Table 4.1 and Table 4.2.

| Site ID (One-Time Deterministic Preprocessing, Count = `1` Per Attack) | Mult | `dc` | `wb` | Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates |
|---|---:|---:|---:|---|---:|
| `P2P_build_mitm_k17` | `1` | `8,590,082,051` | `137,480,897,632` | `int32_add:4295180295, int32_and:131075, int32_equal:1048600, int32_or:12884901888, int32_select:1048600, int32_subtract:4294967296, int32_ucompare:8590213125, int32_xor:8589934592, mem_r256_ab14:131075, mem_w256_ab14:147459` | `7,031,737,784,850` |

| Site ID (Per `2^102`-Draw Phase-2 Window, Multiplied by `R46_G_WIN`) | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `A1_win_ctrl` | `1` | `295,148,186,654,597,971,974` | `2,361,185,493,236,783,775,872` | `int32_add:77371326242382930830688256, int32_ucompare:77371400029429594480181249, int64_add:2, int64_equal:2, int64_ucompare:2` | `21,586,617,214,006,710,332,093,892,475` |
| `A2_rng_sha256_ctr` | `154,742,504,910,672,534,362,390,528` | `6` | `512` | `int32_add:600, int32_and:192, int32_or:576, int32_xor:704, int64_add:4, int64_equal:3, int64_or:4` | `22,120,595,819,485,549,459,638,088,368,128` |
| `A2_b0_cv1_prep` | `77,371,252,455,336,267,181,195,264` | `12` | `4,096` | `int32_add:460, int32_and:600, int32_not_equal:130, int32_or:408, int32_ucompare:4, int32_xor:540, int64_and:140, int64_or:70, int64_select:130, int64_xor:200` | `14,900,929,510,373,211,696,426,395,893,760` |
| `A3_mitm_k17_top6_bs64` | `79,228,162,514,264,337,593,543,950,336` | `6` | `512` | `int32_add:8, int32_and:76, int32_not_equal:68, int32_or:6, int32_select:2, int32_subtract:1, int32_ucompare:1, int32_xor:6, int64_and:97, int64_not_equal:1, int64_or:56, int64_select:96, int64_ucompare:1, int64_xor:100` | `3,593,868,679,809,544,617,580,747,131,191,296` |
| `A3b_r17_scan64_lookup` | `157,705,830,400,000,000,000,000,000` | `72` | `512` | `int32_add:72, int32_and:9, int32_equal:1, int32_not_equal:3, int32_or:9, int32_select:10, int32_subtract:2, int32_ucompare:65, int32_xor:12, int64_add:1, int64_and:64, int64_equal:64, int64_ucompare:2, mem_r256_ab14:1` | `1,990,031,995,777,843,200,000,000,000,000,000` |
| `A4a_confirm_bridge_wc` | `157,705,830,400,000,000,000,000,000` | `28` | `4,096` | `int32_add:186, int32_and:116, int32_equal:10, int32_not_equal:17, int32_or:96, int32_subtract:88, int32_ucompare:2, int32_xor:194` | `10,962,289,976,934,400,000,000,000,000,000` |
| `A4c_confirm_out_wc` | `3` | `4` | `2,112` | `int32_not_equal:1, int32_or:7, int32_xor:8` | `20,673` |
| `A5_compress46_wc` | `6` | `1` | `256` | `int32_add:424, int32_and:230, int32_or:396, int32_xor:496` | `611,826` |

### 4.2 Exact Phase-2 Category-by-Category Ledger Reconciliation (`SUM(p2pre_*) + SUM(p2_*) + p2_ctrl_wb_frame_direct + 6 * N_46 * R46_G_WIN`)

| Ledger Category ID | Count (`p2pre`: Once; `p2`: Per Win) | Unit Cap (g) | Gates (`p2pre`: Once; `p2`: Per Win) | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p2pre_int32_add` | `4,295,180,295` | `154` | `661,457,765,430` | `P2P_build_mitm_k17(1*4295180295)` |
| `p2pre_int32_and` | `131,075` | `32` | `4,194,400` | `P2P_build_mitm_k17(1*131075)` |
| `p2pre_int32_equal` | `1,048,600` | `63` | `66,061,800` | `P2P_build_mitm_k17(1*1048600)` |
| `p2pre_int32_or` | `12,884,901,888` | `32` | `412,316,860,416` | `P2P_build_mitm_k17(1*12884901888)` |
| `p2pre_int32_select` | `1,048,600` | `96` | `100,665,600` | `P2P_build_mitm_k17(1*1048600)` |
| `p2pre_int32_subtract` | `4,294,967,296` | `154` | `661,424,963,584` | `P2P_build_mitm_k17(1*4294967296)` |
| `p2pre_int32_ucompare` | `8,590,213,125` | `125` | `1,073,776,640,625` | `P2P_build_mitm_k17(1*8590213125)` |
| `p2pre_int32_xor` | `8,589,934,592` | `32` | `274,877,906,944` | `P2P_build_mitm_k17(1*8589934592)` |
| `p2pre_mem_r256_ab14` | `131,075` | `12,582,144` | `1,649,204,524,800` | `P2P_build_mitm_k17(1*131075)` |
| `p2pre_mem_w256_ab14` | `147,459` | `12,615,678` | `1,860,295,262,202` | `P2P_build_mitm_k17(1*147459)` |
| `p2_int32_add` | `803,027,054,759,415,287,199,966,431,728` | `154` | `123,666,166,432,949,954,228,794,830,486,112` | `A1_win_ctrl(1*77371326242382930830688256) + A2_rng_sha256_ctr(154,742,504,910,672,534,362,390,528*600) + A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*460) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*8) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*72) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*186) + A5_compress46_wc(6*424)` |
| `p2_int32_and` | `6,117,186,892,300,140,544,015,636,366,692` | `32` | `195,749,980,553,604,497,408,500,363,734,144` | `A2_rng_sha256_ctr(154,742,504,910,672,534,362,390,528*192) + A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*600) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*76) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*9) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*116) + A5_compress46_wc(6*230)` |
| `p2_int32_equal` | `1,734,764,134,400,000,000,000,000,000` | `63` | `109,290,140,467,200,000,000,000,000,000` | `A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*1) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*10)` |
| `p2_int32_not_equal` | `5,400,727,430,397,168,671,094,544,007,171` | `63` | `340,245,828,115,021,626,278,956,272,451,773` | `A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*130) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*68) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*3) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*17) + A4c_confirm_out_wc(3*1)` |
| `p2_int32_or` | `612,627,241,107,910,602,363,928,316,253` | `32` | `19,604,071,715,453,139,275,645,706,120,096` | `A2_rng_sha256_ctr(154,742,504,910,672,534,362,390,528*576) + A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*408) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*6) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*9) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*96) + A4c_confirm_out_wc(3*7) + A5_compress46_wc(6*396)` |
| `p2_int32_select` | `160,033,383,332,528,675,187,087,900,672` | `96` | `15,363,204,799,922,752,817,960,438,464,512` | `A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*2) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*10)` |
| `p2_int32_subtract` | `93,421,687,250,264,337,593,543,950,336` | `154` | `14,386,939,836,540,707,989,405,768,351,744` | `A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*1) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*2) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*88)` |
| `p2_int32_ucompare` | `90,181,309,560,915,112,256,748,912,641` | `125` | `11,272,663,695,114,389,032,093,614,080,125` | `A1_win_ctrl(1*77371400029429594480181249) + A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*4) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*1) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*65) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*2)` |
| `p2_int32_xor` | `658,575,575,930,981,074,030,232,079,288` | `32` | `21,074,418,429,791,394,368,967,426,537,216` | `A2_rng_sha256_ctr(154,742,504,910,672,534,362,390,528*704) + A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*540) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*6) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*12) + A4a_confirm_bridge_wc(157,705,830,400,000,000,000,000,000*194) + A4c_confirm_out_wc(3*8) + A5_compress46_wc(6*496)` |
| `p2_int64_add` | `776,675,850,042,690,137,449,562,114` | `314` | `243,876,216,913,404,703,159,162,503,796` | `A1_win_ctrl(1*2) + A2_rng_sha256_ctr(154,742,504,910,672,534,362,390,528*4) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*1)` |
| `p2_int64_and` | `7,706,056,912,372,987,823,979,130,519,552` | `64` | `493,187,642,391,871,220,734,664,353,251,328` | `A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*140) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*97) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*64)` |
| `p2_int64_equal` | `10,557,400,660,332,017,603,087,171,586` | `127` | `1,340,789,883,862,166,235,592,070,791,422` | `A1_win_ctrl(1*2) + A2_rng_sha256_ctr(154,742,504,910,672,534,362,390,528*3) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*64)` |
| `p2_int64_not_equal` | `79,228,162,514,264,337,593,543,950,336` | `127` | `10,061,976,639,311,570,874,380,081,692,672` | `A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*1)` |
| `p2_int64_or` | `4,442,812,058,490,319,134,078,594,449,408` | `64` | `284,339,971,743,380,424,581,030,044,762,112` | `A2_rng_sha256_ctr(154,742,504,910,672,534,362,390,528*4) + A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*70) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*56)` |
| `p2_int64_select` | `7,615,961,864,188,570,123,713,774,616,576` | `192` | `1,462,264,677,924,205,463,753,044,726,382,592` | `A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*130) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*96)` |
| `p2_int64_ucompare` | `79,543,574,175,064,337,593,543,950,338` | `253` | `20,124,524,266,291,277,411,166,619,435,514` | `A1_win_ctrl(1*2) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*1) + A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*2)` |
| `p2_int64_xor` | `7,938,290,501,917,501,012,790,634,086,400` | `64` | `508,050,592,122,720,064,818,600,581,529,600` | `A2_b0_cv1_prep(77,371,252,455,336,267,181,195,264*200) + A3_mitm_k17_top6_bs64(79,228,162,514,264,337,593,543,950,336*100)` |
| `p2_mem_r256_ab14` | `157,705,830,400,000,000,000,000,000` | `12,582,144` | `1,984,277,467,732,377,600,000,000,000,000,000` | `A3b_r17_scan64_lookup(157,705,830,400,000,000,000,000,000*1)` |
| `p2_ctrl_wb_frame_direct` | `1` (`438,212,939,049` once + `4408448292667708506614409403045945310` x `142,394,729,413,888,511,464,507,151,792,271`) | `direct` | `142,394,729,413,888,511,464,507,151,792,271` / win (`+438,212,939,049` once) | `P2P_build_mitm_k17 (3*8,590,082,051 + 3*137,480,897,632 = 438,212,939,049) + R46_G_WIN * [3*492,996,468,479,662,282,628,210,360,344 (dc) + 3*41,687,668,488,719,048,029,099,006,107,456 (wb) + 15,852,734,542,292,380,529,325,502,388,871 (Table 4.2C call-frame mux) = 142,394,729,413,888,511,464,507,151,792,271]` |
| `target_compressions` (`compress46_reg`) | `6` / win | `80,606` | `483,636` / win | `2 * R46_CAP_G1 (3) = 6 calls/win x R46_G_WIN` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`5,647,758,812,053,687,365,976,469,212,850,665`** | **Exact sum x `R46_G_WIN = 4408448292667708506614409403045945310` => `B_online = 24,897,852,692,397,083,682,955,683,116,770,705,347,484,976,892,044,819,341,492,874,787,131,150` g (`2^217.704380 D_46`), plus one-time `B_P2_PREPROC = 7,031,737,784,850` g (`2^26.5304 D_46`)** |

Phase-2 Call-Frame Mux (`Table 4.2C` — Every Phase-2 `LOCAL_NOINLINE` Callee Enumerated; `phase1_collect_routeB_cores`, `build_mitm_k17_table`, & `phase2_online_r46` appear in `top_level_dispatcher` Table 4.4 below):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r46v2_mitm_k17_top6_bs64` | `1` | `3232` | `64` | `79,228,162,514,264,337,593,543,950,336` | `195` | `15,449,491,690,281,545,830,741,070,315,520` | run_p2_subwindow_r46 (single call site in m<1024 loop -> K_f=1, W_r=64 -> 195 g/call) |
| `compress46_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r46 (hl, hr) |
| `confirm_candidate_r46` | `1` | `832` | `32` | `157,705,830,400,000,000,000,000,000` | `99` | `15,612,877,209,600,000,000,000,000,000` | run_p2_subwindow_r46 (M_max=1 k=17 MITM W[16]'->W[22]' confirm, SUB_CAP_R17=2.35e18/sub-win) |
| `run_p2_subwindow_r46` | `1` | `0` | `32` | `67,108,864` | `99` | `6,643,777,536` | run_window_r46 (2^26 sub-windows of 2^60 CV_1s x 2^16 W[0]s) |
| `run_window_r46` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r46 (A1) |
| `sha256_ctr256` | `3` | `32` | `256` | `154,742,504,910,672,534,362,390,528` | `2,505` | `387,629,974,801,234,698,577,788,272,640` | run_p2_subwindow_r46 (dom=2, dom=3) + phase1_run_subwindow (dom=1) |

### 4.3 Complete Per-Row Addressed-Memory Access, Domain, Width & Alignment Proofs (`ab = 6` in Phase 1 + `ab = 14, width = 256` MITM Table in Phase 2, Zero Runtime-Indexed Local Arrays!)
Every dynamically indexed array in `r46_p10_v2.c` is a dedicated static bank realized BOTH in C99 as a 32-byte (256-bit) aligned logical-word array (`w256_u8_t`, `w256_u32_t`, `w256_u64_t`, or `w256_u256_t`, `_Static_assert(sizeof==32u)`, `__attribute__((aligned(32)))`) AND in the circuit as its own word-RAM of `2^ab` words of the declared width (`8`, `32`, `64`, or `256` bits), so every access is one aligned `read`/`write` of `addressed_memory_caps` (`collision-gates-v3`). For `g_inv_w1[16384]` (`w256_u256_t`, `width = 256`, `ab = 14`), the 8 `u32` lanes are named struct fields `v0..v7` selected strictly by explicitly billed `int32_select` Boolean mux trees (`8` muxes on write, `7` muxes on read). Every function-local automatic array in `r46_p10_v2.c` (`r46v2_d1a_hoist_t`, `state8_t`, `blk16_t`, `L/R/S10/WL/WR/ML/MR`) is strictly compile-time literal-indexed scalar register wiring with ZERO runtime indexing:

[LEDGER-CITE:MEM_P1_mem_r32_ab6] p1_mem_r32_ab6 (width=32b w256_u32_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx): phase1_close_f18_survivor reads g_r17_buf[i17].v (D5, words 0..31, bank_bit=0) and phase1_scan_r16_buf reads g_r16_buf[i16].v (D6, words 32..63, bank_bit=1) from ONE contiguous physical 64-word (ab=6) union RAM g_r17_r16_union[64] using 6-bit address (bank_bit<<5)|idx => total 81,064,793,292,668,928/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab6] p1_mem_r64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx): extract_lsbeq_fiber (D5+D6) reads g_ext_reach[b].v and g_ext_valid[sp+1].v (0..32 subset 0..63) => total 10,625,491,782,592,867,860,480/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab6] p1_mem_r8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx): extract_lsbeq_fiber (D5+D6) reads g_ext_stk_su[sp].v => total 10,625,324,586,456,701,730,816/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab6] p1_mem_w32_ab6 (width=32b w256_u32_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx): shared callee extract_lsbeq_fiber (K_f=2 callers passing g_r17_buf [D5, bank_bit=0] or g_r16_buf [D6, bank_bit=1]) writes through out_w[cnt++].v into ONE single contiguous physical 64-word (ab=6) union RAM g_r17_r16_union[64] using 6-bit address (bank_bit<<5)|cnt (1-bit bank_bit carried in billed K_f=2 W_a=608 call-frame MUX) => total 81,064,793,292,668,928/win.
[LEDGER-CITE:MEM_P1_mem_w64_ab6] p1_mem_w64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx): extract_lsbeq_fiber (D5+D6) writes g_ext_reach[0..32].v and g_ext_valid[32..0].v => total 167,196,136,166,129,664/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab6] p1_mem_w8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx): extract_lsbeq_fiber (D5+D6) writes g_ext_stk_su[sp].v => total 21,250,649,172,913,403,461,632/win.
[LEDGER-CITE:MEM_P2P_mem_r256_ab14] p2pre_mem_r256_ab14 (width=256b w256_u256_t, ab=14, domain {0..16383}, 32-byte aligned — one 256-bit (32-byte) physical line per addressed word (w256_u256_t with 8 named u32 struct fields v0..v7, _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*line_idx, with lane extraction/update lowered explicitly via billed 7-mux / 8-mux int32_select Boolean trees (ZERO dynamic subword array indexing)): one-time deterministic preprocessing build_mitm_k17_table (P2P_build_mitm_k17, count=1 per attack, ZERO offline advice) reads g_inv_w1[gv>>3] once per written preimage (131,075 reads) before applying the billed 8-mux int32_select lane update => total 131,075 reads once per attack.
[LEDGER-CITE:MEM_P2P_mem_w256_ab14] p2pre_mem_w256_ab14 (width=256b w256_u256_t, ab=14, domain {0..16383}, 32-byte aligned — one 256-bit (32-byte) physical line per addressed word (w256_u256_t with 8 named u32 struct fields v0..v7, _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*line_idx, with lane extraction/update lowered explicitly via billed 7-mux / 8-mux int32_select Boolean trees (ZERO dynamic subword array indexing)): one-time deterministic preprocessing build_mitm_k17_table (P2P_build_mitm_k17, count=1 per attack, ZERO offline advice) zeroes g_inv_w1[0..16383] (16,384 writes) and writes back all 131,075 updated lines with (s0(w)-w) < 131072 into g_inv_w1[gv>>3] => total 147,459 writes once per attack.
[LEDGER-CITE:MEM_P2_mem_r256_ab14] p2_mem_r256_ab14 (width=256b w256_u256_t, ab=14, domain {0..16383}, 32-byte aligned — one 256-bit (32-byte) physical line per addressed word (w256_u256_t with 8 named u32 struct fields v0..v7, _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*line_idx, with lane extraction/update lowered explicitly via billed 7-mux / 8-mux int32_select Boolean trees (ZERO dynamic subword array indexing)): run_p2_subwindow_r46 (A3b_r17_scan64_lookup, strictly capped at R46_SUB_CAP_R17=2,350,000,000,000,000,000 per 2^60-CV_1 sub-win) reads full 256-bit line g_inv_w1[r_val>>3] at 14-bit address (r_val>>3) & 0x3FFFu and extracts lane r_val & 7u via the explicitly billed 7-mux int32_select tree => total 157,705,830,400,000,000,000,000,000/win.

[LEDGER-CITE:PTR_TARGET_AUDIT] Complete Pointer-Parameter, Bank-Selection & Function-Local Automatic-Array Audit (every pointer, static bank, and automatic local array in r46_p10_v2.c): (1) ZERO runtime-indexed function-local automatic arrays exist anywhere in r46_p10_v2.c — every local/struct array (r46v2_d1a_hoist_t fields [0..5]/[0..2], state8_t.w[0..7], blk16_t.w[0..15], verify_phase1_core_r46 L[0..7]/R[0..7]/S10[0..7]/WL[0..15]/WR[0..15]/ML[0..32]/MR[0..32]) is strictly compile-time literal-indexed scalar register wiring (zero automatic-array addressed-memory accesses); (2) r46v2_p1_u4_top6_eq19_bs64 (K_f=1) and r46v2_eq19_pfx5_dual (K_f=1) receive by-value structs with zero pointer args and zero dynamic RAM indexing; (3) extract_lsbeq_fiber (K_f=2, out_w in {g_r17_buf, g_r16_buf}) targets ONE contiguous 64-word union RAM g_r17_r16_union[64] (ab=6; bank_bit=0 words 0..31, bank_bit=1 words 32..63; 6-bit addr (bank_bit<<5)|cnt; billed in full by p1_mem_w32_ab6 & p1_mem_r32_ab6), with g_r16_buf[i16].v isolated in top-level loop phase1_scan_r16_buf (0 nested-loop dynamic reads); (4) find_rch_exact (K_f=2: r=13, r=12) and find_f11_wit (K_f=1) take scalar u32 arguments ONLY with ZERO RAM accesses (full 2^32 loops, eliminating all ab=5/ab=10 RCH RAM banks); (5) build_mitm_k17_table (K_f=1, count=1) reads/writes dedicated 16,384-line 256-bit RAM g_inv_w1[16384] (ab=14, width=256, 512 KiB, billed by p2pre_mem_r256_ab14 & p2pre_mem_w256_ab14) with an explicitly billed 8-mux int32_select lane update; (6) r46v2_mitm_k17_top6_bs64 (K_f=1) receives by-value r46v2_mitmctx_t + 5 u32 scalars with explicit 30-mux int64_select bank routing (zero dynamic array indexing, strictly standard stock int64_select/xor/and/or caps); (7) run_p2_subwindow_r46 reads strictly dedicated RAM g_inv_w1[r_val>>3] (ab=14, width=256, billed by p2_mem_r256_ab14) with an explicitly billed 7-mux int32_select lane extraction; (8) ALWAYS_INLINE sha256_round & store_u32_be perform zero dynamic RAM indexing. Zero unpriced bank/chunk/lane selection exists anywhere in Phase 1 or Phase 2.

| Callee (`r46_p10_v2.c`) | `K_f` | Pointer / Array Param(s) | All Static Call Sites | Single Physical Target RAM / Registers | Effective Address & Bank Selection | Ledger Read / Write Row(s) |
|---|---:|---|---|---|---|---|
| `r46v2_p1_u4_top6_eq19_bs64` | `1` | None (by-value `h, s`) | Single site in `phase1_run_subwindow` (D1c) | Compile-time literal scalar struct fields (`h.*[0..5]/[0..2]`) | Zero dynamic indexing | Standard `int32_*`/`int64_*` rows |
| `r46v2_eq19_pfx5_dual` | `1` | None (by-value `o`) | Single site in `phase1_run_subwindow` (D1d/D1e) | Compile-time constant scalar struct fields | Zero dynamic indexing | Scalar `int32_*` rows |
| `extract_lsbeq_fiber` | `2` | `w256_u32_t *out_w` | `g_r17_buf` (D5), `g_r16_buf` (D6) | Single contiguous `64`-word union RAM `g_r17_r16_union[64]` (`ab=6`) | 6-bit `(bank_bit<<5)\|cnt` (`bank_bit` in billed `W_a=608` MUX) | `p1_mem_r32_ab6`, `p1_mem_w32_ab6` |
| `find_rch_exact` | `2` | None (scalar `u32` args) | `r=13, r=12` in `phase1_scan_r16_buf` (D6b) | Scalar registers only (exact full `2^32` loop, ZERO RAM!) | Zero RAM access | Scalar `int32_*` rows |
| `find_f11_wit` | `1` | None (scalar `u32` args) | Single site in `phase1_scan_r16_buf` (D7) | Scalar registers only (exact full `2^32` loop, ZERO RAM!) | Zero RAM access | Scalar `int32_*` rows |
| `verify_phase1_core_r46` | `1` | `S10[8], WL[16], WR[16]` | Single call (D7) | Compile-time literal-indexed local scalars (`ML[0..32]/MR[0..32]`) | Zero dynamic indexing | `p1_ctrl_wb_frame_direct` (`D7`) |
| `build_mitm_k17_table` | `1` | None | Single site in `r46_p10_v2_attack` (P2P) | Dedicated `16,384`-line 256-bit RAM `g_inv_w1[16384]` (`ab=14, w=256`, `512 KiB`) | 14-bit `zi` / `gv>>3` + billed 8-mux `int32_select` lane update | `p2pre_mem_r256_ab14`, `p2pre_mem_w256_ab14` |
| `r46v2_mitm_k17_top6_bs64` | `1` | None (by-value `ctx` + 5 `u32`s) | Single site in `run_p2_subwindow_r46` (A3) | Compile-time constant scalar struct fields + billed 30-mux `int64_select` routing | Zero dynamic indexing | Standard stock `int32_*`/`int64_*` rows |
| `run_p2_subwindow_r46` | `1` | None | Single site in `run_window_r46` (A3b) | Dedicated `16,384`-line 256-bit RAM `g_inv_w1[16384]` (`ab=14, w=256`) | 14-bit `(r_val>>3) & 0x3FFFu` + billed 7-mux `int32_select` lane read | `p2_mem_r256_ab14` |
| `sha256_round` (`ALWAYS_INLINE`) | inl | `u32 *a..*h` | Inline round expansions | Local scalar registers `(a..h)` | Zero RAM access | Scalar integer & `wb` rows |
| `store_u32_be` (`ALWAYS_INLINE`) | inl | `u8 *dst` | `OUT_W(0..15)` inside `confirm_candidate_r46` | Fixed-destination `g_r46_out_m0/m1[0..127]` at literal byte offsets | Compile-time constant byte offsets | `p2_ctrl_wb_frame_direct` (`A4c wb=2,112`) |

### 4.4 Direct Boolean Circuit Derivations, Zero-ROM / Zero-Narrow-Cap / Unsigned Proofs, `top_level_dispatcher` Gate-by-Gate Lowering, & Grand Total Gate Reconciliation
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates; (2) w-bit conditional write-enable register mux: 3*w gates (wb term); (3) 1-hot branch/guard control-predicate decode per site: 3 gates/site (dc term); (4) K_f-site call-frame mux for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f gates/call; (5) ZERO static const .rodata arrays exist anywhere in r46_p10_v2.c (all FIPS IV, K[0..45], and IMG_DS1_K4 values are compile-time hex literals; ELF .rodata* = 0 B); (6) ONLY the 3 standard direct_gate_components (p1_ctrl_wb_frame_direct, p2_ctrl_wb_frame_direct, top_level_dispatcher) exist in gate-ledger.json, each with an explicit gate-by-gate lowering derivation below.
[LEDGER-CITE:C99_INT32_PROMOTION] Exact C99 Integer Promotion Width Billing (hashsmash-operation-gate-caps-v7 integer_caps_by_width 32-bit/64-bit ONLY — ZERO int8_* or int16_* categories anywhere in gate-ledger.json): r46_p10_v2.c uses strictly u32 and u64 arithmetic in Stage-0 Dual-Coset BS64, pfx5_dual, pure-u32 BitWave, find_rch_exact, find_f11_wit, build_mitm_k17_table, and Phase-2 k=17 MITM BS64 (zero uint16_t types anywhere), and every C99-promoted u8 stack-flag read/comparison in Stage-2 DFS is billed strictly at full 32-bit published stock caps (int32_* / int64_* ONLY).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons exist anywhere in r46_p10_v2.c: all DFS stack pointers use unsigned u32 sp with unsigned bounds sp <= 32u, and all carry-balance checks use strictly nonnegative offset unsigned sums. Every comparison is strictly unsigned covered by int32_ucompare and int64_ucompare.
- **Top-Level Entry-Point Dispatcher (`top_level_dispatcher`, `count = 1`, once per attack, Section 7 `[LEDGER-CITE:TOP_LEVEL_DISPATCHER]`):** Explicit gate-by-gate lowering of EVERY line of `r46_p10_v2_attack(seed0..seed3)` (`657 g`, invoking `sha256_ctr_init(seed0..seed3)` whose `141,043 g` body is billed in `P0_sha256_ctr_init`) plus one-time outer loop entry/exit boundaries of `phase1_collect_routeB_cores()` (`1,343 g`) and `phase2_online_r46()` (`1,122 g`) = `657 + 1,343 + 1,122 = 3,122` gates in `gate-ledger.json` `direct_gate_components` (Table 4.4 below):

| Lowered C99 Operation (`top_level_dispatcher` gate-by-gate lowering) | Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `r46_p10_v2_attack(seed0..seed3): call sha256_ctr_init(seed0..seed3)` | `K_f=1, W_a=256, W_r=0` call-frame (`3*0*256 + 3*1*0 + 3*1`; body in `P0_sha256_ctr_init`) | `3` |
| `r46_p10_v2_attack(seed0..seed3): g_ncores = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r46_p10_v2_attack(seed0..seed3): g_r46_found = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r46_p10_v2_attack(seed0..seed3): call phase1_collect_routeB_cores()` | `K_f=1, W_a=0, W_r=32` call-frame (`3*0*0 + 3*1*32 + 3*1`) | `99` |
| `r46_p10_v2_attack(seed0..seed3): if (!ret_p1) return 0u` | `int32_equal` (`63`) + `dc=1` (`3`) + `wb=32` (`96`) | `162` |
| `r46_p10_v2_attack(seed0..seed3): call build_mitm_k17_table()` | `K_f=1, W_a=0, W_r=0` call-frame (`3*0*0 + 3*1*0 + 3*1`) | `3` |
| `r46_p10_v2_attack(seed0..seed3): return phase2_online_r46()` | `K_f=1, W_a=0, W_r=32` frame (`99`) + `dc=1` (`3`) + `wb=32` (`96`) | `198` |
| `phase1_collect_routeB_cores(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase1_collect_routeB_cores(): final while exit compare` | `2 * int64_ucompare (506)` + `int64_equal (127)` + `dc=2 (6)` | `639` |
| `phase1_collect_routeB_cores(): return (g_ncores > 0u) ? 1u : 0u` | `int32_ucompare (125)` + `int32_select (96)` + `wb=32 (96)` + `dc=1 (3)` | `320` |
| `phase2_online_r46(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase2_online_r46(): final while exit compare` | `2 * int64_ucompare (506)` + `int64_equal (127)` + `dc=2 (6)` | `639` |
| `phase2_online_r46(): return 0u` | `dc=1 (3)` + `wb=32 (96)` | `99` |
| **Total `top_level_dispatcher`** | `3 + 96 + 96 + 99 + 162 + 3 + 198 + 384 + 639 + 320 + 384 + 639 + 99 = 3,122` | **`3,122`** |

- **Exact Grand Total Reconciliation (`B_TOTAL`):** `B_P0_INIT (141,043) + P1_G_WIN (2105411740993646002374692533468883876) * B_WIN_P1 (15,758,582,571,482,158,248,442,235,799,480,090) + B_P2_PREPROC (7,031,737,784,850) + R46_G_WIN (4408448292667708506614409403045945310) * B_WIN_P2_TOT (5,647,758,812,053,687,365,976,469,212,850,665) + top_level_dispatcher (3,122)` = **`58,076,157,459,813,461,435,008,552,066,327,571,774,634,508,059,410,440,830,434,059,909,089,005` gates** => `time_log2 = log2(B_TOTAL / 72,546) = 218.926304194861` (exact 12-digit upward rounding matching `gate_ledger_engine.py --addressed-memory`).
[LEDGER-CITE:P1_DIRECT_SUM] Gate-by-gate lowering of p1_ctrl_wb_frame_direct: one-time P0_sha256_ctr_init direct (3*1 + 3*512 = 1,539 g [P0_sha256_ctr_init:1*(3*1+3*512)]) + P1_G_WIN=2105411740993646002374692533468883876 windows * per-window direct [control_decode (3*8,196,999,861,454,640,911,531,903,025,166=24,590,999,584,363,922,734,595,709,075,498) + write_enable_mux (3*404,829,953,122,111,861,414,900,866,746,816=1,214,489,859,366,335,584,244,702,600,240,448) [D0_p1_win_ctrl:1*(3*19184614118132943945742+3*151115731955428811082176) + D1_rng_sha256_ctr:4,951,760,157,141,521,099,596,496,896*(3*6+3*512) + D1a_sgrp_base_1024:4,951,760,157,141,521,099,596,496,896*(3*10+3*8192) + D1b_lo26_bit0_chk:79,228,162,514,264,337,593,543,950,336*(3*6+3*2048) + D1c_bs64_dual_lo7:41,165,715,343,933,440,000,000,000,000*(3*140+3*1536) + D1d_lo7_scalar_surv:84,442,493,013,196,800,000,000,000,000*(3*10+3*960) + D1e_pfx5_eval_eq19:344,806,846,470,553,600,000,000,000,000*(3*3+3*160) + D1f_eq19_f18_gray8:4,222,124,650,659,840,000,000,000*(3*84+3*1440) + D5_close_eq17_f17:2,251,799,813,685,248*(3*4194464+3*8389632) + D6_ext16_f16_w15w14:281,474,976,710,656*(3*4194528+3*8390656) + D6b_r13_r12_rch_exact:140,737,488,355,328*(3*12885033025+3*274877907968) + D7_f11_wit_and_core:70,368,744,177,664*(3*8590067713+3*137438957568)] + call-frame mux (52,908,056,498,695,034,678,332,134,260,835) [r46v2_p1_u4_top6_eq19_bs64:41,165,715,343,933,440,000,000,000,000*387 + r46v2_eq19_pfx5_dual:84,442,493,013,196,800,000,000,000,000*291 + bitwave_lsb_exists_full:74,309,393,851,613,184*1446 + extract_lsbeq_fiber:2,533,274,790,395,904*2022 + find_rch_exact:140,737,488,355,328*1350 + find_f11_wit:70,368,744,177,664*195 + verify_phase1_core_r46:70,368,744,177,664*99 + phase1_close_f18_survivor:2,251,799,813,685,248*99 + phase1_run_subwindow:70,368,744,177,664*99 + phase1_run_window:1*99 + sha256_ctr256:4,951,760,157,141,521,099,596,496,896*2505] = 1,291,988,915,449,394,541,657,630,443,576,781 gates/win].
[LEDGER-CITE:P2_DIRECT_SUM] Gate-by-gate lowering of p2_ctrl_wb_frame_direct: one-time P2P_build_mitm_k17 direct (3*8,590,082,051 + 3*137,480,897,632 = 438,212,939,049 g [P2P_build_mitm_k17:1*(3*8590082051+3*137480897632)]) + R46_G_WIN=4408448292667708506614409403045945310 windows * per-window direct [control_decode (3*492,996,468,479,662,282,628,210,360,344=1,478,989,405,438,986,847,884,631,081,032) + write_enable_mux (3*41,687,668,488,719,048,029,099,006,107,456=125,063,005,466,157,144,087,297,018,322,368) [A1_win_ctrl:1*(3*295148186654597971974+3*2361185493236783775872) + A2_rng_sha256_ctr:154,742,504,910,672,534,362,390,528*(3*6+3*512) + A2_b0_cv1_prep:77,371,252,455,336,267,181,195,264*(3*12+3*4096) + A3_mitm_k17_top6_bs64:79,228,162,514,264,337,593,543,950,336*(3*6+3*512) + A3b_r17_scan64_lookup:157,705,830,400,000,000,000,000,000*(3*72+3*512) + A4a_confirm_bridge_wc:157,705,830,400,000,000,000,000,000*(3*28+3*4096) + A4c_confirm_out_wc:3*(3*4+3*2112) + A5_compress46_wc:6*(3*1+3*256)] + call-frame mux (15,852,734,542,292,380,529,325,502,388,871) [r46v2_mitm_k17_top6_bs64:79,228,162,514,264,337,593,543,950,336*195 + compress46_reg:6*3846 + confirm_candidate_r46:157,705,830,400,000,000,000,000,000*99 + run_p2_subwindow_r46:67,108,864*99 + run_window_r46:1*99 + sha256_ctr256:154,742,504,910,672,534,362,390,528*2505] = 142,394,729,413,888,511,464,507,151,792,271 gates/win] (256-byte fixed-destination output write included inline in A4c wb=2,112).

---

## 5. Declared `H4_r46_v2 = 221.949818 b` Factorization/Transfer Heuristic (100%-Coverage Exact 11-Word `J_8` + Route-Own `2^27`-Outer Production-vs-Constructed `H4` Assay + `96 x 2^27`-Outer `197`-Root Full-32-Bit `eq19` Assay + Native `400M` `F_17` `EB99` + `640B`-Eval Full-32-Bit `L7` Peak Clustering + Explicit Conservative Collective Effective Floor `rho_chain_eff >= 0.500000` [`Delta_P1 = +1.000000 b`] + `FORTRESS-2B` Fixed-Bound `+2.00 b` Cushion & `>= +0.75 b` Online Margin), Standard-IV `p = 10` Separable `W[0] x W[1]` `k = 17` MITM Binding, `288`-Core Order-Stat `99.0%` LCB, Exact Single-Core `H11` Composition, & `sha256-r31` Calibration

### 5.1 Declared Factorization/Transfer Heuristic `H4_r46_v2 = 221.949818 b` per `S_23` Outer (`H4-phase1-core` — Exact 11-Word `J_8` + Route-Own `2^27`-Outer & `96 x 2^27`-Outer Assays + Native `400M` `F_17 EB99` + `640B`-Eval `L7` Peak Clustering + Explicit Conservative Collective Effective Floor `rho_chain_eff >= 0.500000` [`Delta_P1 = +1.000000 b`])

The submitted Phase-1 density is conditional on a collective production-to-constructed transfer ratio. For each charged link `j in {1..8}`, let `rho_j = mu_prod,j / mu_Q,j`, where `mu_prod,j` is the capped root mean under this program's own production contexts and `mu_Q,j` is the mean under its specified constructed ensemble, with per-link shortfall `delta_j = max(0, 1 - rho_j) = 1 - min(1, rho_j)`. We discard all gains above one: **`rho_chain_eff = prod_j (1 - delta_j) = prod_j min(1, rho_j) = 2^(-Delta_P1)`** (the unclipped raw product `rho_chain_raw = prod_j rho_j >= rho_chain_eff` is strictly distinct and is NOT equated to `2^(-Delta_P1)` whenever any link has `rho_j > 1`). We **declare** `rho_chain_eff >= 0.500000` (`Delta_P1 = -log2(0.500000) = +1.000000 b`, a **more conservative charge / weaker assumed lower-bound floor** than `0.90`, `0.90^3 = 0.7290`, and `0.90^4 = 0.6561`), plus the native `400M`-state `eq17 + F_17 [CAP=32]` Maurer-Pontil 99% LCB excess (`+0.233322 b`, `c32_eb99_b = 15.911394 b` vs exact marginal `15.678072 b`) and the direct `640B`-eval `L7 eq12` clustering charge (`+0.491360 b`) added to the exact 100%-coverage 11-word joint `J_8 = 220.225136 b`/outer (`lim = 0`). This is the score premise for `R46-P10`; the exact total `H4` used to size `P1_G_WIN` is **`221.949818 b`** per `S_23` outer (`+1.203055 b` above point `220.746763 b`). With `P1_G_WIN = 2105411740993646002374692533468883876` windows of `2^102` outers (`2^222.663514` outers), the corresponding arrival parameter is **`lam_LCB = P1_G_WIN * 2^(102 - 221.949818) = 1.640000`** (`lam_base = 3.280000` at `H4_BASE_B = 220.949818 b`). The fixed-program success bounds at this charged density are **`p_eb99_bg1 = 0.659532`**, **`p_os99_288 = 0.605245`**, and **`p_os99_strat = 0.602596`**, after `5.000e-5` cap deduction — and under **`FORTRESS-2B`**, even at `rho_chain_eff = 0.2500` (`Delta_P1 = +2.0000 b` total above `H4_BASE_B`, i.e., `+1.0000 b` further beyond the paid `+1.0000 b` charge!), the exact fixed submitted program keeps BOTH `p_os99_288 = 0.4202 > 0.39` AND `p_os99_strat = 0.4183 > 0.39`!

- **Route-Own `R = 46` `96 x 2^27`-Outer (`12,884,901,888` Outers = `824.6B` `F_20_joint` Leaves, `verify_bad = 0`) Full-32-Bit `eq19` Assay (Participant-Run, Receipt SHA-256 `86e8b6e4cd2ca02f8964c9106d9e8e63bceaca9702a6f57bc477070f5bff3364`):** Running the exact `R = 46` Stage-0 solver across `96` disjoint `2^27`-outer windows emitted **`197`** genuine full-32-bit `eq19` roots against expected `192.0` (`ratio = 1.026042`, `Fano = 1.3375`, `max_per_outer = 4`, `verify_bad = 0`), plus `lo24 = 49,333` (`ratio = 1.003682`, `Fano = 1.2832`).
- **Route-Own `R = 46` `2^27`-Outer (`134,217,728` Outers, `32` Disjoint Windows, `verify_bad = 0`) Production-vs-Constructed `H4` Confirmatory Assay (Participant-Run, Predeclared Seed `0x2026122746104801`, Receipt SHA-256 `e0d3f7e21bc84092e0f42cc6eb8a0c621c144c266665d8ce3a5c9c8f48dd530e`):** Paired 1-to-1 against matched constructed `Q` contexts across `Stage-0 eq19` (`lo8..lo20`, `536,870,912` leaf evals/arm) and `eq18 + F_18` (`lo8..lo16`, `4,188,416` evals/arm from `523,552` genuine `R46` Stage-0 contexts):

| Route-Own `R = 46` Production-vs-Constructed Link (`32` Disjoint Windows, `2^27` Outers, `verify_bad = 0`) | Evals / Arm | Prod Hits | Constr `Q` Hits | Point Ratio `rho` | `99%` Delta LCB | `99%` `t_31` Window LCB |
|---|---:|---:|---:|---:|---:|---:|
| `Stage-0 eq19` (`lo8`, `64` exact `F_20_joint` words) | `536,870,912` | `2,096,455` | `2,097,690` | `0.99941` | `0.99715` | `0.99690` |
| `Stage-0 eq19` (`lo12`, `64` exact `F_20_joint` words) | `536,870,912` | `131,034` | `130,841` | `1.00147` | `0.99241` | `0.99182` |
| `Stage-0 eq19` (`lo16`, `64` exact `F_20_joint` words) | `536,870,912` | `8,164` | `8,162` | `1.00025` | `0.96448` | `0.95978` |
| `Stage-0 eq19` (`lo20`, `64` exact `F_20_joint` words) | `536,870,912` | `490` | `507` | `0.96647` | `0.83403` | `0.85949` |
| `eq18 + F_18` (`lo8`, genuine `R46` Stage-0 contexts) | `4,188,416` | `16,304` | `16,476` | `0.98956` | `0.96450` | `0.93908` |
| `eq18 + F_18` (`lo12`, genuine `R46` Stage-0 contexts) | `4,188,416` | `924` | `1,064` | `0.86842` | `0.78217` | `0.72826` |
| `eq18 + F_18` (`lo16`, genuine `R46` Stage-0 contexts; `F_18_8` collapses `4:1` mod `2^18`) | `4,188,416` | `48` | `92` | `0.52174` | `0.34480` | `0.50756` |

- **Key `L7 eq12` Within-Context Clustering Audit (`640.0 BILLION` Full-32-Bit Direct Evals — Charged Verbatim!):** Direct full-32-bit `eq12 ChEq` evaluation on `dW[10] = 0x54f956d5` (ZERO mask-depth extrapolation!):
  - `PEAK1_320B` (`d12 = 0x635bd190, d11 = 0xd74666ba, |F_12| = 98`, `320.0B` evals): `h32 = 64, ctx32 = 53` (`h32/ctx32 = 1.2075`, **`+0.491360 b`**, `W99 = +0.999185 b`), XOR control `78/57`.
  - `PEAK2_160B` (`d12 = 0x9b5bd190, d11 = 0xd76656ba, |F_12| = 90`, `160.0B` evals): `h32 = 41, ctx32 = 27` (`h32/ctx32 = 1.5185`, `+0.464393 b`, `W99 = +1.172437 b`), XOR control `43/27`.
  - `PEAK5_160B` (`d12 = 0x675bb150, d11 = 0x3f86676a, |F_12| = 139`, `160.0B` evals): `h32 = 43, ctx32 = 36` (`h32/ctx32 = 1.1944`, `+0.049356 b`, `W99 = +0.664052 b`), XOR control `38/31`.
- **Contextual Sibling-Route `R40` Stage A Methodology Evidence (`0` Direct Numerical Credit on `R46`):** The `R40 CH28-FUSED` Stage A census used predeclared seed `0xcecafb6e2afe21a8` and 32 disjoint `2^38`-tid windows (`2^43` production outer trials). It observed 304 admitted full-32-bit `F_12` roots among `19,055,263` `F_13` contexts, a point ratio `1.0671x` against its **own `R40`** constructed-law point `1.495e-5`. The 32 window counts have mean `9.5`, sample variance `106.903`, and variance/mean `11.253`. For any different route (`R46`) it is contextual methodology evidence and gives zero direct numerical credit. A model-dependent calculation on those 32 `R40` Stage A windows gives a one-sided 99% Student-t mean lower value of `5.0168` roots/window, or `0.5634x` the constructed expectation `8.904` (a separate cluster-aware distribution-free window lower value is `1.318` roots/window and is kept strictly separate from Student-t rows). Treating the sample variance as exact, a Cantelli calculation is vacuous at 99%. All `R46` scoring rests on `R46`'s own declared component rows, route-own `96 x 2^27`-outer and `2^27`-outer assays, `+1.000000 b` collective effective floor reserve, and `FORTRESS-2B` fixed-program margin.

| Sibling-Route `R40` Stage A Population & Calculation (Context Only — `0` Credit on `R46`) | Windows | `F_12` Roots / `F_13` Contexts | `F_12` Roots/Win | Prod / Constr Ratio | Status |
|---|---:|---:|---:|---:|---|
| `R40` Stage A finite census | `32` | `304 / 19,055,263` | `9.5000` | `1.0671x` point | Measured finite set on `R40` (`0` credit on `R46`) |
| 99% one-sided Student-t on `R40` Stage A | `32` | same census | `5.0168` lower | `0.5634x` lower | Model-dependent single-link inference (`1.318` cluster-aware DF kept separate) |
| Cantelli at 99%, sample variance treated as exact | `32` | same census | `-8.686` lower | vacuous | Vacuous at 99% under sample-variance Cantelli |

| Sequential Full-32-Bit Link on `R46-P10` (Per `S_23` Outer = `64` Leaves) | Point / Exact (b) | Charged Bound (b) | Participant-Run Source & Organizer Public-Seed Check (Diagnostic / Replication Only) |
|---|---:|---:|---|
| `1. Stage-0 eq19 (dim=6 F_20_joint) + Exact 11-Word J_8` | `182.547064` | `182.547064` | Exact `100%`-coverage 11-word `J_8 = 220.225136 b` (`lim=0`, minus `F_17` & `F_16` broken out below) + route-own `96 x 2^27`-outer full-32-bit `eq19` assay (`197/192 = 1.0260x, verify_bad = 0`) + `2^27`-outer `32`-window production-vs-Q assay (`eq19_lo8..lo20`, `eq18_F_18_lo8..lo16`). Public-seed check: `verify_r46_p10_v1.py`, `verify_r46_h4_eq19_live.py`, `verify_r46_h8_h10_census.py` (reduced-width diagnostic only; enters no bound). |
| `2. eq17 + F_17(32b) [CAP=32]` | `15.708339` | **`15.911394`** | **Native `400,000,000`-state `R46` constructed-law harness `c32_eb99_b` (`eq17_hits=3,153`, `gt65k=5`, `c32_sum=7,471`, `c32_sq=32,325`, `bad=0`, matching C99 `P1_OUT_CAP_R17=32u` 1-to-1; excess `+0.233322 b` over exact `|F_17|=81,920` `15.678072 b`).** Public-seed arithmetic check: `verify_r46_h4_eq19_live.py` (`c32_eb99_b=15.911394`, enters no bound). |
| `3. eq16 + F_16(32b) [CAP=32]` | `22.000000` | `22.000000` | Exact `|F_16| = 1,024 / 2^32` (`22.000000 b`; `E[F_16 | eq16] = 2^-22 << 32`, zero `CAP=32` truncation). |
| `4. Deepest L7 eq12 ChEq Full-32-Bit Clustering (640B Evals)` | `+0.491360` | **`+0.491360`** | **Participant-run `640.0B`-eval direct full-32-bit audit (ZERO mask-depth extrapolation!): `PEAK1_320B` `h32=64, ctx32=53` (`+0.491360 b`), `PEAK2_160B` `h32=41, ctx32=27` (`+0.464393 b`), `PEAK5_160B` `h32=43, ctx32=36` (`+0.049356 b`).** |
| **Constructed + Empirical `F_17 EB99` + `L7` Clustering Baseline** | **`220.746763`** | **`220.949818`** | **Exact 11-word `J_8` (`220.225136 b`) + `F_17 EB99` excess (`+0.233322 b`) + `L7` peak clustering (`+0.491360 b`).** |
| **Submitted Collective Effective Floor (`rho_chain_eff >= 0.50`)** | **`+1.000000`** | **`+1.000000`** | **Explicit conservative non-zero deep-link transfer floor (`rho_chain_eff = prod_j min(1, rho_j) >= 0.500000`, `Delta_P1 = +1.000000 b`, more conservative charge / weaker assumed lower-bound floor than `0.90`, `0.90^3`, `0.90^4`; sibling-route `R40` Stage A carries `0` charged credit on `R46`).** |
| **Total Charged `H4_r46_v2` (Per `S_23` Outer)** | **`221.949818`** | **`221.949818`** | **Charged directly under fixed `P1_G_WIN = 2105411740993646002374692533468883876` -> `lam_LCB = 1.640000`, `p_os99_288 = 0.605245`, `p_eb99_bg1 = 0.659532` (`FORTRESS-2B` keeps fixed `p_os99 > 0.39` past `+2.00 b`)!** |

#### Fixed-Bound Sensitivity Tables (Submitted Program Bounds FIXED: `P1_G_WIN = 2105411740993646002374692533468883876`, `R46_G_WIN = 4408448292667708506614409403045945310`, `time_log2 = board_score = 218.926304 b`)

**Table 5.1A — Unified `H4` Collective Effective-Ratio Transfer Sensitivity (`Delta_P1 = sum_j -log2(min(1, rho_j))` Above `H4_BASE_B = 220.9498 b`; Submitted Floor Charged at `rho_chain_eff = 0.500000` / `Delta_P1 = +1.000000 b` -> `lam_LCB = 1.6400`; FIXED Submitted `P1_G_WIN` & `R46_G_WIN`; Re-Pricing Rule: Scale `P1_G_WIN = ceil(lam_LCB * 2^H4_true / 2^102)` at Fixed `R46_G_WIN` to Restore `lam = 1.6400` & `p_os99_288 = 0.6052`):**

| `H4` Collective Transfer Scenario (`Delta_P1` Above `220.9498 b`) | True `H4` (b) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed Status | Work to Restore `0.6052` (Different Program) |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`220.7468 b`, `Delta_P1 = -0.2031 b`) | `220.7468 b` | `0.7337` | `0.7305` | `0.7995` | `PASS >= 0.39` | `218.3632 b` |
| Sibling-route `R40` Stage A reference (`1.0671x` raw on `R40` only; `0` credit on `R46`, clipped `rho_chain_eff = 1.0000`) | `220.9498 b` | `0.7227` | `0.7195` | `0.7875` | `PASS >= 0.39` | `218.4410 b` |
| Benchmark `0.90x` floor (`rho_chain_eff = 0.900000`, `Delta_P1 = +0.152003 b`, `lam = 2.9520`) | `221.1018 b` | `0.7117` | `0.7086` | `0.7755` | `PASS >= 0.39` | `218.5037 b` |
| Assumed 3-deep-link `rho_chain_eff = 0.90^3 = 0.7290` (`Delta_P1 = +0.4560 b`) | `221.4058 b` | `0.6822` | `0.6792` | `0.7434` | `PASS >= 0.39` | `218.6410 b` |
| Assumed 4-link `rho_chain_eff = 0.90^4 = 0.6561` (`Delta_P1 = +0.6080 b`) | `221.5578 b` | `0.6636` | `0.6607` | `0.7231` | `PASS >= 0.39` | `218.7155 b` |
| **SUBMITTED FLOOR (`rho_chain_eff = 0.500000`, `Delta_P1 = +1.000000 b`, `H4 = 221.9498 b`, `lam_LCB = 1.6400`)** | `221.9498 b` | `0.6052` | `0.6026` | `0.6595` | `PASS >= 0.39` | `218.9263 b` |
| Worst-case `L7 PEAK2` `Wilson99` LCB + `+1.00 b` floor (`+1.6811 b`) | `222.6309 b` | `0.4809` | `0.4788` | `0.5240` | `PASS >= 0.39` | `219.3536 b` |
| **FORTRESS-2B stress `rho_chain_eff = 0.2500` (`Delta_P1 = +2.0000 b` above baseline, `+1.00 b` further beyond paid charge)** | `222.9498 b` | `0.4202` | `0.4183` | `0.4579` | `PASS >= 0.39` | `219.5783 b` |
| **Fixed-bound sensitivity cushion (`Delta_P1 = +2.1530 b` `p_os99_strat` boundary; crossing `+2.1535 b`)** | `223.1033 b` | `0.3916` | `0.3899` | `0.4268` | `BELOW-0.39 (p_st)` | `219.6915 b` |
| **Fixed-bound sensitivity cushion (`Delta_P1 = +2.1624 b`, `rho_chain_eff = 0.2234`, `p_os99_288` boundary; crossing `+2.1629 b`)** | `223.1127 b` | `0.3899` | `0.3882` | `0.4249` | `BELOW-0.39 (RE-PRICE)` | `219.6985 b` |
| Severe transfer stress `rho_chain_eff = 0.1250` (`Delta_P1 = +3.0000 b`) | `223.9498 b` | `0.2525` | `0.2514` | `0.2752` | `BELOW-0.39 (RE-PRICE)` | `220.3667 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Public-Seed Departure Sensitivity (FIXED Submitted `P1_G_WIN` & `R46_G_WIN`; Re-Pricing Rule: Scale `R46_G_WIN = ceil(R46_G_WIN * 2^drop_b)` at Fixed `P1_G_WIN` to Restore `p_os99_288 = 0.6052`):**

| Online Rate / Protocol Departure (`H1/H2/H3/H5/H12`) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed `min p_coh` | Fixed Status | Work to Restore `0.6052` (Different Program) |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.6052` | `0.6026` | `0.6595` | `0.5862` | `PASS >= 0.39` | `218.9263 b` |
| Online `-0.1000 b` (`0.933x` rate) | `0.5862` | `0.5852` | `0.6439` | `0.5678` | `PASS >= 0.39` | `218.9700 b` |
| Online `-0.2500 b` (`0.841x` rate) | `0.5569` | `0.5580` | `0.6186` | `0.5393` | `PASS >= 0.39` | `219.0388 b` |
| Online `-0.5000 b` (`0.707x` rate) | `0.5066` | `0.5108` | `0.5726` | `0.4907` | `PASS >= 0.39` | `219.1621 b` |
| Online `-0.7500 b` (`0.595x` rate) | `0.4562` | `0.4625` | `0.5233` | `0.4419` | `PASS >= 0.39` | `219.2962 b` |
| **Just past `p_os99_strat < 0.39` (`-1.1332 b`, crossing `-1.1327 b`)** | `0.3818` | `0.3899` | `0.4452` | `0.3697` | `BELOW-0.39 (RE-PRICE)` | `219.5224 b` |
| **Just past `p_os99_288 < 0.39` (`-1.0899 b`, crossing `-1.0894 b`)** | `0.3899` | `0.3979` | `0.4540` | `0.3776` | `BELOW-0.39 (RE-PRICE)` | `219.4956 b` |
| Online `-1.2500 b` (`0.420x` rate) | `0.3602` | `0.3686` | `0.4215` | `0.3489` | `BELOW-0.39 (RE-PRICE)` | `219.5962 b` |
| Drop all 7 public-seed experiments from bounds (`H12`, `0.0000 b` shift) | `0.6052` | `0.6026` | `0.6595` | `0.5862` | `PASS >= 0.39` | `218.9263 b` |

### 5.2 Public-Seed Standard-IV `IV -> CV_1 -> S_10 -> S_12` `p = 10` Binding, Separable `W[0] x W[1]` `k = 17` MITM Audit, & Zero-State-Equation `W[11]` Consistency Check (`verify_r46_binding_path_v1.py`)
End-to-end standard-IV `IV -> CV_1 -> S_10 -> S_12` binding (`p = 10` => `0`-bit `CV_1` pin + two free equal 32-bit words `(W[0], W[1])` hitting ALL 8 words of `S_10` identically!), FIXED `W[10] = 0x23a3fcdd` (`dW[10] = 0x54f956d5`), ZERO-state-eq `W[11]` differential invariance, Separable `W[0] x W[1]` MITM identity `(W[16]' - W[16]_core) == (s0(W[1]) - W[1]) - R(CV_1, W[0])`, and full-46R `S_22 -> S_46` tail agreement are checked deterministically by `experiments/verify_r46_binding_path_v1.py` across `256` seeds x `32` fresh standard-IV Block-0 messages (`N = 8,192`) plus committed `B0_REF` self-test: `back_solve_s10_ok = w10_w11_zero_eq_ok = mitm_sep_eq_ok = pin_w16_hit_ok = 8,192 / 8,192`, `tail46_ok = 256 / 256`, `self_test_binding_ok = 256 / 256` (consistency check only; enters no bound). The participant-run `2^33` (`8.590B`-draw) live `k = 17` MITM uniformity audit (`131,072` real `compress46(IV, B_0)` `CV_1`s x `65,536` `W[0] = (m<<16)|(l<<26)` sweeps, receipt SHA-256 `1d823632c45f3f955168b354f56548a0da7abbc12c298cc218602ed92a27aa65`) verified exact table build (`n_pop = 82,631/131,072`, `total_pre = 131,075`, `verify_bad = 0`, 1M-draw Top-6-Bit BS64 KAT `bs64_kat_bad = 0`) and observed `triggers = 261,782` (`ratio = 0.998619, Fano = 0.9762, max_per_cv1 = 10`), exact 32-bit `W[16]' == W[16]_core` hits = `165,254` (`ratio = 0.999952, Fano = 0.9876, replay_bad = 0`), `0 / 160` biased `W[17..21]'` bits (`max_z = 2.6518`), and joint `(W[17]' lo7, W[18]' lo7)` `j1718_34 = 1272` (`ratio = 0.985247`). The reduced-mask 46-round two-block instance in `experiments/verify_r46_fips_s32_witness.py` verifies the stated 8-bit digest-XOR-mask event across `19` distinct returned pairs (`backsolve_s10_ok = 19/19`; it does not return a full collision or estimate full-scale success, and enters no bound).

### 5.3 Participant-Run Archival `288`-Core (`3 x 96`) Unmodified 46-Round FIPS-180-4 Panel (`H3`, `H5`, `H6`, `H11`), Distribution-Free Order-Stat `99.0%` LCB Under Declared `H6`, Exact Law of Total Variance & Jensen Bound, Exact Single-Core `H11` Composition, & Two-Arm Reduced-Scale Selection Observation
Using a pre-declared deterministic consecutive index schedule (`cid = 0..287` across `3` disjoint cohorts of `96`, `COH_SEEDS = (0x202612274610C001, 0x202612274610C102, 0x202612274610C203)`, `src_seed = COH_SEEDS[cid // 96] ^ ((cid + 1) * 0xD1B54A32D192ED03ULL)`), **`288` candidate cores were generated and `288` retained (`100%`, `0` dropped/discarded)** strictly prior to Phase-2 46-round FIPS-180-4 SMC evaluation (**zero outcome selection**), forming the participant-run deterministic archival `288`-core panel (non-holdout frame) evaluated with the exact 10-word triangular bijection `(W[0..9]) <-> (W[16..25])` (`ZERO inv_s0`) + unmodified `expand46` (`N_0 = 262,144`, `BF = (1, 2048, 64)`, `denom = 2^35`, `bad0 = 0`, `biject_err = 0`; `r46_v1_panel288_rows.jsonl` SHA-256 `6166296dec9dace075bf557d729a8da6219b651f1d88ae115ce67831f553f2db`, canonical 288-row panel SHA-256 **`88fbb54933f70640d17adda06e37cfa98ceeb5810ae56126854da0cb4ce140ce`**). In `R = 46 v2`, all 10 words `(W[0..9])` are completely free and map bijectively onto `(W[16..25])`, randomizing `(W[22..25])` across full `2^32` (with `W[22] in 1q-SG`) and driving exact `dW[23..30] = 0, dW[31] = 2^31, dW[32..45] = 0` identically for every runtime core. **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness` (no bound depends on any public-seed experiment):**
- **Panel Summary & 3-Cohort Stationarity:** `36,903` 46-round tail state convergences (`S_32 -> S_46` equal, `bad0 = 0`, `biject_err = 0`), `p_mean = 3.729231e-09` (`2^-27.998475`), `p_min = 2.648449e-09` (`2^-28.492205`), Cohort 0/1/2 means `2^-28.0183 / 2^-28.0027 / 2^-27.9922 b` (`sd_b = 0.1319 / 0.1303 / 0.1328 b`), joint `P(F_31 | 46R) = 4,629/36,903 = 0.125437` (`2.9950 b` vs exact `3.0000 b`), one-way ANOVA `F(2, 285) = 0.9550`, and 3-cohort 90% TOST **`max_ci90_tost = 0.057652 b < 0.060 b`** (passing `Delta_eq = +-0.060 b`).
- **Exact Law of Total Variance & Jensen Direction:** Let `hat_p(C)` be the unbiased Tower-Law SMC estimator for core `C` (`E[hat_p(C) | C] = p_pin(C)`), and let `hat_g(C) = 1 - exp(-fac_R46 * hat_p(C))` vs true `g_1(C) = 1 - exp(-fac_R46 * p_pin(C))`. Because `x -> 1 - exp(-fac_R46 * x)` is strictly concave on `[0, infty)`, **Jensen's inequality guarantees `E[hat_g(C) | C] <= g_1(C)` and unconditionally `E[hat_g(C)] <= E[g_1(C)]`** (conservative downward bias). By the **exact Law of Total Variance**, `Var(hat_g(C)) = Var(E[hat_g(C) | C]) + E[Var(hat_g(C) | C)]`, so the observed sample variance of `hat_g(c_i)` rigorously includes both between-core variation and within-core SMC estimation noise.
- **Distribution-Free Order-Statistic `99.0%` LCBs & Pooled `B_g = 1.0` `EB99` Under Declared `H6` (ZERO Data-Derived EB Range!):**
  - **Primary Pooled `B_g = 1.0` Maurer-Pontil `EB99` (`n = 288`, ZERO data-derived range!):** `q_eb1 = 0.8183193281` => **`p_eb99_bg1 = (1 - exp(-lam_LCB)) * q_eb1 - 5e-5 = 0.659532 >> 0.39`** (`+0.269532` margin!).
  - **Distribution-Free `n = 288` Order-Stat `99.0%` LCB Under `H6`:** `delta_99 = 1 - 0.01^(1/288) = 0.0158630101`, `min_i hat_g(c_i) = 0.7630722413` -> `q_os99 = (1 - delta_99) * min(hat_g) = 0.7509676186` => **`p_os99_288 = (1 - exp(-lam_LCB)) * q_os99 - 5e-5 = 0.605245 >> 0.39`** (`+0.215245` margin!).
  - **Stratified `96/96/96` Order-Stat `99.0%` LCB Under `H6` (Bonferroni `0.01 / 3` per cohort):** `delta_strat = 1 - (0.01/3)^(1/96) = 0.0576838083`, `q_strat = 0.7476810373` => **`p_os99_strat = (1 - exp(-lam_LCB)) * q_strat - 5e-5 = 0.602596 >> 0.39`** (`+0.212596` margin!).
  - **Individual `96`-Core Cohort Order-Stat `99.0%` LCBs (`alpha = 0.01`):** Cohort 0 = **`0.586194`**, Cohort 1 = **`0.620038`**, Cohort 2 = **`0.622364`** (all 3 cohort values `[0.586194, 0.620038, 0.622364]` exceed `0.500`, with minimum `0.586194 > 0.39`).
- **Exact Single-Core `M_max = 1` Independent Two-Phase Composition (`H11-single-core-twophase-composition` — ZERO Shared Phase-2 Draws Across Cores, ZERO Poisson/Le Cam Approximation, ZERO Bank-Fill or Dedup Loss):**
  - *Exact Binomial First-Hit Bound (`P(N >= 1) >= 1 - exp(-lam_LCB)`):* Phase 1 (`phase1_collect_routeB_cores()`) executes up to `P1_G_WIN = 2105411740993646002374692533468883876` independent `2^102`-outer windows and terminates immediately (`return 1u`) on the first core-emitting window `tau`, storing that single core `C_1` (`M_max = 1`) into 19 plain static `u32` scalars `g_c_*`. Letting `N ~ Bin(P1_G_WIN, p_win)` (`E[N] = lam = P1_G_WIN * p_win >= lam_LCB = 1.640000`, `p_win >= p_win_0 = lam_LCB / P1_G_WIN = 7.789450e-37` `~2^-119.950`), the universal inequality `(1 - x)^n <= exp(-nx)` gives **EXACTLY**:
    - `P(N >= 1) = 1 - (1 - p_win)^{P1_G_WIN} >= 1 - exp(-lam_LCB) = 0.80601996` (`P(N = 0) <= 1.940e-01`).
  - *Exact Independence of Phase-2 Fresh Coins From `C_1` and `{N >= 1}`:* Conditioned on `{N >= 1}`, `C_1` follows the single-core production distribution `mu_core` independently of `tau`, `build_mitm_k17_table()` is deterministic and core-independent, and Phase 2 (`phase2_online_r46()`) tests **ONLY `C_1`** against `R46_G_WIN = 4408448292667708506614409403045945310` fresh domain-separated `2^102`-draw windows generated by the exhibited 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG `sha256_ctr256(2u/3u)` (full 256-bit caller seed + 256-bit monotonic counter of period `2^256 >> 2^213`, modeled under standard PRF indistinguishability as uniform independent 256-bit draws under `H1`, billed in full at `145,456 g/draw` in `A2_rng_sha256_ctr`). By exact Law of Total Probability:
    - `P(collision) = P(N >= 1) * E_{C_1 ~ mu_core}[g_1(C_1)] - eps_cap >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL`,
    where `eps_cap = p2_bern_r17 (0.00e+00) + p2_markov_g1 (3.289e-28) + h8_bern (0.00e+00) + h10_downstream (8.823e-20) = 8.823e-20 << EPS_CAP_TOTAL = 5.000e-5`.
- **Archival Provenance Replay & Two-Arm Reduced-Scale Core-Selection Observation (`verify_r46_h6_panel_provenance.py` — Enters No Bound):** Public-seed `experiments/verify_r46_h6_panel_provenance.py` checks all `288/288` canonical row digests (`prov_ok = 288, panel_digest_ok = 1`), checks LCB arithmetic, replays `6` seed-selected archival cores on Trial 0 (`live_r46_hits = 3`, `live_biject_err = 0`), AND runs a two-arm reduced-scale core-selection observation across Trials `1..255` with `n_core_slots = 2` independent core slots per arm per trial comparing Arm A (archival panel `mod 288`, `510` core draws, `2` intra-trial collisions, `4,080` exact 46R draws) against Arm R (frozen submitted Phase-1 Stage-0 low-4-bit `eq19` first-emitted core, up to 64 candidate outers/slot, `497` emitted cores + `13` explicit `rt_no_core` with zero silent fallback, mean draws/slot `16.34`, `3,976` exact 46R draws) on an independent outcome tape (`H6-outcome-v1`, `biject_err = 0`): predeclared unforced residual byte `E8 = ((L46[0] ^ R46[0]) & 0xFF) == 0` observed **`9 / 4,080`** (`0.002206`) on Arm A vs **`25 / 3,976`** (`0.006288`) on Arm R (expected `1/256 = 0.003906`), and low-8-bit `tail8` (`r = 24` `dE_24` byte 0) observed **`4080 / 4,080`** on Arm A vs **`3976 / 3,976`** on Arm R. This reduced-scale public-seed experiment is a deterministic provenance and sanity observation only; it enters no bound and does not substitute for full-mask `H6` population transfer. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Raw verbatim `288`-core unmodified 46-round FIPS-180-4 schedule-expanded receipt table (`N_0 = 262144, BF = (1, 2048, 64), denom = 34359738368`, canonical SHA-256 `88fbb54933f70640d17adda06e37cfa98ceeb5810ae56126854da0cb4ce140ce`):
```json
{"core":0,"cohort":0,"r46":139,"f31":18,"p_pin":4.0454324e-09,"g1_i":0.8891481262}
{"core":1,"cohort":0,"r46":123,"f31":11,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":2,"cohort":0,"r46":128,"f31":19,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":3,"cohort":0,"r46":113,"f31":10,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":4,"cohort":0,"r46":122,"f31":14,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":5,"cohort":0,"r46":131,"f31":18,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":6,"cohort":0,"r46":98,"f31":15,"p_pin":2.8521754e-09,"g1_i":0.7879152311}
{"core":7,"cohort":0,"r46":126,"f31":17,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":8,"cohort":0,"r46":148,"f31":24,"p_pin":4.3073669e-09,"g1_i":0.9038627116}
{"core":9,"cohort":0,"r46":127,"f31":12,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":10,"cohort":0,"r46":147,"f31":11,"p_pin":4.2782631e-09,"g1_i":0.9023293179}
{"core":11,"cohort":0,"r46":123,"f31":14,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":12,"cohort":0,"r46":125,"f31":21,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":13,"cohort":0,"r46":130,"f31":19,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":14,"cohort":0,"r46":134,"f31":20,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":15,"cohort":0,"r46":119,"f31":14,"p_pin":3.4633558e-09,"g1_i":0.8478786807}
{"core":16,"cohort":0,"r46":132,"f31":19,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":17,"cohort":0,"r46":130,"f31":11,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":18,"cohort":0,"r46":125,"f31":10,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":19,"cohort":0,"r46":124,"f31":22,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":20,"cohort":0,"r46":128,"f31":16,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":21,"cohort":0,"r46":113,"f31":16,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":22,"cohort":0,"r46":134,"f31":22,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":23,"cohort":0,"r46":137,"f31":16,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":24,"cohort":0,"r46":118,"f31":17,"p_pin":3.434252e-09,"g1_i":0.8454523394}
{"core":25,"cohort":0,"r46":131,"f31":19,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":26,"cohort":0,"r46":135,"f31":19,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":27,"cohort":0,"r46":139,"f31":13,"p_pin":4.0454324e-09,"g1_i":0.8891481262}
{"core":28,"cohort":0,"r46":131,"f31":23,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":29,"cohort":0,"r46":147,"f31":15,"p_pin":4.2782631e-09,"g1_i":0.9023293179}
{"core":30,"cohort":0,"r46":123,"f31":19,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":31,"cohort":0,"r46":132,"f31":18,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":32,"cohort":0,"r46":112,"f31":18,"p_pin":3.259629e-09,"g1_i":0.8300596341}
{"core":33,"cohort":0,"r46":123,"f31":29,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":34,"cohort":0,"r46":136,"f31":17,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":35,"cohort":0,"r46":106,"f31":15,"p_pin":3.085006e-09,"g1_i":0.8131338395}
{"core":36,"cohort":0,"r46":112,"f31":18,"p_pin":3.259629e-09,"g1_i":0.8300596341}
{"core":37,"cohort":0,"r46":111,"f31":17,"p_pin":3.2305252e-09,"g1_i":0.8273490783}
{"core":38,"cohort":0,"r46":131,"f31":12,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":39,"cohort":0,"r46":134,"f31":11,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":40,"cohort":0,"r46":119,"f31":11,"p_pin":3.4633558e-09,"g1_i":0.8478786807}
{"core":41,"cohort":0,"r46":120,"f31":17,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":42,"cohort":0,"r46":128,"f31":15,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":43,"cohort":0,"r46":114,"f31":16,"p_pin":3.3178367e-09,"g1_i":0.8353537497}
{"core":44,"cohort":0,"r46":137,"f31":15,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":45,"cohort":0,"r46":124,"f31":19,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":46,"cohort":0,"r46":107,"f31":24,"p_pin":3.1141099e-09,"g1_i":0.8160675693}
{"core":47,"cohort":0,"r46":91,"f31":10,"p_pin":2.6484486e-09,"g1_i":0.7630722413}
{"core":48,"cohort":0,"r46":137,"f31":18,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":49,"cohort":0,"r46":130,"f31":9,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":50,"cohort":0,"r46":132,"f31":15,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":51,"cohort":0,"r46":137,"f31":24,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":52,"cohort":0,"r46":134,"f31":17,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":53,"cohort":0,"r46":131,"f31":12,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":54,"cohort":0,"r46":118,"f31":8,"p_pin":3.434252e-09,"g1_i":0.8454523394}
{"core":55,"cohort":0,"r46":127,"f31":10,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":56,"cohort":0,"r46":108,"f31":9,"p_pin":3.1432137e-09,"g1_i":0.8189552406}
{"core":57,"cohort":0,"r46":142,"f31":15,"p_pin":4.1327439e-09,"g1_i":0.8942875881}
{"core":58,"cohort":0,"r46":127,"f31":12,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":59,"cohort":0,"r46":122,"f31":17,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":60,"cohort":0,"r46":134,"f31":14,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":61,"cohort":0,"r46":128,"f31":16,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":62,"cohort":0,"r46":142,"f31":17,"p_pin":4.1327439e-09,"g1_i":0.8942875881}
{"core":63,"cohort":0,"r46":138,"f31":16,"p_pin":4.0163286e-09,"g1_i":0.8873800343}
{"core":64,"cohort":0,"r46":111,"f31":14,"p_pin":3.2305252e-09,"g1_i":0.8273490783}
{"core":65,"cohort":0,"r46":105,"f31":9,"p_pin":3.0559022e-09,"g1_i":0.8101533165}
{"core":66,"cohort":0,"r46":128,"f31":19,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":67,"cohort":0,"r46":146,"f31":17,"p_pin":4.2491592e-09,"g1_i":0.9007714665}
{"core":68,"cohort":0,"r46":121,"f31":17,"p_pin":3.5215635e-09,"g1_i":0.8526176833}
{"core":69,"cohort":0,"r46":142,"f31":17,"p_pin":4.1327439e-09,"g1_i":0.8942875881}
{"core":70,"cohort":0,"r46":113,"f31":12,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":71,"cohort":0,"r46":136,"f31":18,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":72,"cohort":0,"r46":125,"f31":17,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":73,"cohort":0,"r46":112,"f31":14,"p_pin":3.259629e-09,"g1_i":0.8300596341}
{"core":74,"cohort":0,"r46":132,"f31":22,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":75,"cohort":0,"r46":131,"f31":14,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":76,"cohort":0,"r46":135,"f31":18,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":77,"cohort":0,"r46":141,"f31":10,"p_pin":4.1036401e-09,"g1_i":0.8926014708}
{"core":78,"cohort":0,"r46":113,"f31":15,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":79,"cohort":0,"r46":125,"f31":16,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":80,"cohort":0,"r46":135,"f31":11,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":81,"cohort":0,"r46":137,"f31":18,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":82,"cohort":0,"r46":135,"f31":9,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":83,"cohort":0,"r46":118,"f31":11,"p_pin":3.434252e-09,"g1_i":0.8454523394}
{"core":84,"cohort":0,"r46":124,"f31":19,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":85,"cohort":0,"r46":122,"f31":20,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":86,"cohort":0,"r46":136,"f31":18,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":87,"cohort":0,"r46":131,"f31":20,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":88,"cohort":0,"r46":120,"f31":14,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":89,"cohort":0,"r46":145,"f31":21,"p_pin":4.2200554e-09,"g1_i":0.8991887673}
{"core":90,"cohort":0,"r46":146,"f31":22,"p_pin":4.2491592e-09,"g1_i":0.9007714665}
{"core":91,"cohort":0,"r46":121,"f31":23,"p_pin":3.5215635e-09,"g1_i":0.8526176833}
{"core":92,"cohort":0,"r46":133,"f31":18,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":93,"cohort":0,"r46":117,"f31":15,"p_pin":3.4051482e-09,"g1_i":0.8429872978}
{"core":94,"cohort":0,"r46":124,"f31":13,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":95,"cohort":0,"r46":118,"f31":12,"p_pin":3.434252e-09,"g1_i":0.8454523394}
{"core":96,"cohort":1,"r46":134,"f31":16,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":97,"cohort":1,"r46":129,"f31":11,"p_pin":3.7543941e-09,"g1_i":0.8701426425}
{"core":98,"cohort":1,"r46":109,"f31":17,"p_pin":3.1723175e-09,"g1_i":0.8217975766}
{"core":99,"cohort":1,"r46":111,"f31":16,"p_pin":3.2305252e-09,"g1_i":0.8273490783}
{"core":100,"cohort":1,"r46":122,"f31":20,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":101,"cohort":1,"r46":122,"f31":15,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":102,"cohort":1,"r46":141,"f31":23,"p_pin":4.1036401e-09,"g1_i":0.8926014708}
{"core":103,"cohort":1,"r46":128,"f31":11,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":104,"cohort":1,"r46":134,"f31":20,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":105,"cohort":1,"r46":136,"f31":18,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":106,"cohort":1,"r46":120,"f31":15,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":107,"cohort":1,"r46":115,"f31":18,"p_pin":3.3469405e-09,"g1_i":0.8379386351}
{"core":108,"cohort":1,"r46":115,"f31":15,"p_pin":3.3469405e-09,"g1_i":0.8379386351}
{"core":109,"cohort":1,"r46":134,"f31":15,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":110,"cohort":1,"r46":147,"f31":15,"p_pin":4.2782631e-09,"g1_i":0.9023293179}
{"core":111,"cohort":1,"r46":112,"f31":10,"p_pin":3.259629e-09,"g1_i":0.8300596341}
{"core":112,"cohort":1,"r46":133,"f31":20,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":113,"cohort":1,"r46":115,"f31":17,"p_pin":3.3469405e-09,"g1_i":0.8379386351}
{"core":114,"cohort":1,"r46":125,"f31":11,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":115,"cohort":1,"r46":115,"f31":16,"p_pin":3.3469405e-09,"g1_i":0.8379386351}
{"core":116,"cohort":1,"r46":149,"f31":19,"p_pin":4.3364707e-09,"g1_i":0.9053720316}
{"core":117,"cohort":1,"r46":128,"f31":15,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":118,"cohort":1,"r46":128,"f31":20,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":119,"cohort":1,"r46":124,"f31":12,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":120,"cohort":1,"r46":123,"f31":16,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":121,"cohort":1,"r46":122,"f31":18,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":122,"cohort":1,"r46":122,"f31":15,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":123,"cohort":1,"r46":140,"f31":20,"p_pin":4.0745363e-09,"g1_i":0.8908884598}
{"core":124,"cohort":1,"r46":133,"f31":19,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":125,"cohort":1,"r46":104,"f31":10,"p_pin":3.0267984e-09,"g1_i":0.8071252541}
{"core":126,"cohort":1,"r46":106,"f31":12,"p_pin":3.085006e-09,"g1_i":0.8131338395}
{"core":127,"cohort":1,"r46":131,"f31":20,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":128,"cohort":1,"r46":126,"f31":16,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":129,"cohort":1,"r46":122,"f31":20,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":130,"cohort":1,"r46":133,"f31":17,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":131,"cohort":1,"r46":125,"f31":13,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":132,"cohort":1,"r46":124,"f31":15,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":133,"cohort":1,"r46":113,"f31":18,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":134,"cohort":1,"r46":140,"f31":18,"p_pin":4.0745363e-09,"g1_i":0.8908884598}
{"core":135,"cohort":1,"r46":122,"f31":19,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":136,"cohort":1,"r46":141,"f31":10,"p_pin":4.1036401e-09,"g1_i":0.8926014708}
{"core":137,"cohort":1,"r46":126,"f31":6,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":138,"cohort":1,"r46":122,"f31":19,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":139,"cohort":1,"r46":122,"f31":12,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":140,"cohort":1,"r46":157,"f31":15,"p_pin":4.5693014e-09,"g1_i":0.9166240687}
{"core":141,"cohort":1,"r46":134,"f31":19,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":142,"cohort":1,"r46":136,"f31":18,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":143,"cohort":1,"r46":137,"f31":16,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":144,"cohort":1,"r46":142,"f31":18,"p_pin":4.1327439e-09,"g1_i":0.8942875881}
{"core":145,"cohort":1,"r46":120,"f31":13,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":146,"cohort":1,"r46":122,"f31":22,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":147,"cohort":1,"r46":143,"f31":14,"p_pin":4.1618478e-09,"g1_i":0.895947234}
{"core":148,"cohort":1,"r46":132,"f31":21,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":149,"cohort":1,"r46":143,"f31":20,"p_pin":4.1618478e-09,"g1_i":0.895947234}
{"core":150,"cohort":1,"r46":135,"f31":7,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":151,"cohort":1,"r46":127,"f31":13,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":152,"cohort":1,"r46":105,"f31":10,"p_pin":3.0559022e-09,"g1_i":0.8101533165}
{"core":153,"cohort":1,"r46":123,"f31":18,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":154,"cohort":1,"r46":127,"f31":22,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":155,"cohort":1,"r46":120,"f31":16,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":156,"cohort":1,"r46":117,"f31":21,"p_pin":3.4051482e-09,"g1_i":0.8429872978}
{"core":157,"cohort":1,"r46":133,"f31":16,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":158,"cohort":1,"r46":129,"f31":15,"p_pin":3.7543941e-09,"g1_i":0.8701426425}
{"core":159,"cohort":1,"r46":128,"f31":19,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":160,"cohort":1,"r46":120,"f31":16,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":161,"cohort":1,"r46":142,"f31":18,"p_pin":4.1327439e-09,"g1_i":0.8942875881}
{"core":162,"cohort":1,"r46":140,"f31":16,"p_pin":4.0745363e-09,"g1_i":0.8908884598}
{"core":163,"cohort":1,"r46":113,"f31":19,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":164,"cohort":1,"r46":149,"f31":15,"p_pin":4.3364707e-09,"g1_i":0.9053720316}
{"core":165,"cohort":1,"r46":113,"f31":11,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":166,"cohort":1,"r46":131,"f31":22,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":167,"cohort":1,"r46":128,"f31":13,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":168,"cohort":1,"r46":129,"f31":9,"p_pin":3.7543941e-09,"g1_i":0.8701426425}
{"core":169,"cohort":1,"r46":136,"f31":20,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":170,"cohort":1,"r46":134,"f31":19,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":171,"cohort":1,"r46":126,"f31":18,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":172,"cohort":1,"r46":156,"f31":18,"p_pin":4.5401976e-09,"g1_i":0.9152942191}
{"core":173,"cohort":1,"r46":142,"f31":28,"p_pin":4.1327439e-09,"g1_i":0.8942875881}
{"core":174,"cohort":1,"r46":113,"f31":20,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":175,"cohort":1,"r46":110,"f31":10,"p_pin":3.2014214e-09,"g1_i":0.824595289}
{"core":176,"cohort":1,"r46":126,"f31":16,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":177,"cohort":1,"r46":149,"f31":22,"p_pin":4.3364707e-09,"g1_i":0.9053720316}
{"core":178,"cohort":1,"r46":125,"f31":14,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":179,"cohort":1,"r46":152,"f31":9,"p_pin":4.4237822e-09,"g1_i":0.9097592992}
{"core":180,"cohort":1,"r46":132,"f31":16,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":181,"cohort":1,"r46":113,"f31":11,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":182,"cohort":1,"r46":140,"f31":20,"p_pin":4.0745363e-09,"g1_i":0.8908884598}
{"core":183,"cohort":1,"r46":130,"f31":16,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":184,"cohort":1,"r46":113,"f31":12,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":185,"cohort":1,"r46":126,"f31":14,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":186,"cohort":1,"r46":133,"f31":19,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":187,"cohort":1,"r46":124,"f31":18,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":188,"cohort":1,"r46":130,"f31":14,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":189,"cohort":1,"r46":130,"f31":20,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":190,"cohort":1,"r46":125,"f31":18,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":191,"cohort":1,"r46":152,"f31":17,"p_pin":4.4237822e-09,"g1_i":0.9097592992}
{"core":192,"cohort":2,"r46":135,"f31":17,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":193,"cohort":2,"r46":135,"f31":20,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":194,"cohort":2,"r46":132,"f31":15,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":195,"cohort":2,"r46":138,"f31":15,"p_pin":4.0163286e-09,"g1_i":0.8873800343}
{"core":196,"cohort":2,"r46":121,"f31":12,"p_pin":3.5215635e-09,"g1_i":0.8526176833}
{"core":197,"cohort":2,"r46":111,"f31":15,"p_pin":3.2305252e-09,"g1_i":0.8273490783}
{"core":198,"cohort":2,"r46":141,"f31":15,"p_pin":4.1036401e-09,"g1_i":0.8926014708}
{"core":199,"cohort":2,"r46":119,"f31":14,"p_pin":3.4633558e-09,"g1_i":0.8478786807}
{"core":200,"cohort":2,"r46":131,"f31":15,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":201,"cohort":2,"r46":127,"f31":17,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":202,"cohort":2,"r46":127,"f31":17,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":203,"cohort":2,"r46":131,"f31":12,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":204,"cohort":2,"r46":126,"f31":21,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":205,"cohort":2,"r46":110,"f31":16,"p_pin":3.2014214e-09,"g1_i":0.824595289}
{"core":206,"cohort":2,"r46":130,"f31":11,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":207,"cohort":2,"r46":129,"f31":23,"p_pin":3.7543941e-09,"g1_i":0.8701426425}
{"core":208,"cohort":2,"r46":142,"f31":14,"p_pin":4.1327439e-09,"g1_i":0.8942875881}
{"core":209,"cohort":2,"r46":152,"f31":18,"p_pin":4.4237822e-09,"g1_i":0.9097592992}
{"core":210,"cohort":2,"r46":120,"f31":20,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":211,"cohort":2,"r46":133,"f31":10,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":212,"cohort":2,"r46":146,"f31":11,"p_pin":4.2491592e-09,"g1_i":0.9007714665}
{"core":213,"cohort":2,"r46":135,"f31":11,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":214,"cohort":2,"r46":132,"f31":12,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":215,"cohort":2,"r46":107,"f31":12,"p_pin":3.1141099e-09,"g1_i":0.8160675693}
{"core":216,"cohort":2,"r46":111,"f31":21,"p_pin":3.2305252e-09,"g1_i":0.8273490783}
{"core":217,"cohort":2,"r46":133,"f31":15,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":218,"cohort":2,"r46":116,"f31":14,"p_pin":3.3760443e-09,"g1_i":0.8404829388}
{"core":219,"cohort":2,"r46":116,"f31":22,"p_pin":3.3760443e-09,"g1_i":0.8404829388}
{"core":220,"cohort":2,"r46":112,"f31":16,"p_pin":3.259629e-09,"g1_i":0.8300596341}
{"core":221,"cohort":2,"r46":127,"f31":12,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":222,"cohort":2,"r46":123,"f31":21,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":223,"cohort":2,"r46":157,"f31":26,"p_pin":4.5693014e-09,"g1_i":0.9166240687}
{"core":224,"cohort":2,"r46":116,"f31":12,"p_pin":3.3760443e-09,"g1_i":0.8404829388}
{"core":225,"cohort":2,"r46":132,"f31":15,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":226,"cohort":2,"r46":110,"f31":15,"p_pin":3.2014214e-09,"g1_i":0.824595289}
{"core":227,"cohort":2,"r46":136,"f31":15,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":228,"cohort":2,"r46":127,"f31":12,"p_pin":3.6961865e-09,"g1_i":0.865967146}
{"core":229,"cohort":2,"r46":129,"f31":18,"p_pin":3.7543941e-09,"g1_i":0.8701426425}
{"core":230,"cohort":2,"r46":139,"f31":19,"p_pin":4.0454324e-09,"g1_i":0.8891481262}
{"core":231,"cohort":2,"r46":122,"f31":7,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":232,"cohort":2,"r46":133,"f31":16,"p_pin":3.8708095e-09,"g1_i":0.878107453}
{"core":233,"cohort":2,"r46":114,"f31":14,"p_pin":3.3178367e-09,"g1_i":0.8353537497}
{"core":234,"cohort":2,"r46":108,"f31":8,"p_pin":3.1432137e-09,"g1_i":0.8189552406}
{"core":235,"cohort":2,"r46":126,"f31":21,"p_pin":3.6670826e-09,"g1_i":0.8638293164}
{"core":236,"cohort":2,"r46":137,"f31":19,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":237,"cohort":2,"r46":139,"f31":14,"p_pin":4.0454324e-09,"g1_i":0.8891481262}
{"core":238,"cohort":2,"r46":138,"f31":12,"p_pin":4.0163286e-09,"g1_i":0.8873800343}
{"core":239,"cohort":2,"r46":113,"f31":7,"p_pin":3.2887328e-09,"g1_i":0.8327276352}
{"core":240,"cohort":2,"r46":128,"f31":16,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":241,"cohort":2,"r46":120,"f31":17,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":242,"cohort":2,"r46":131,"f31":12,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":243,"cohort":2,"r46":128,"f31":16,"p_pin":3.7252903e-09,"g1_i":0.8680714124}
{"core":244,"cohort":2,"r46":141,"f31":13,"p_pin":4.1036401e-09,"g1_i":0.8926014708}
{"core":245,"cohort":2,"r46":125,"f31":17,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":246,"cohort":2,"r46":135,"f31":22,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":247,"cohort":2,"r46":135,"f31":18,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":248,"cohort":2,"r46":136,"f31":17,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":249,"cohort":2,"r46":145,"f31":17,"p_pin":4.2200554e-09,"g1_i":0.8991887673}
{"core":250,"cohort":2,"r46":132,"f31":19,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":251,"cohort":2,"r46":132,"f31":21,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":252,"cohort":2,"r46":112,"f31":12,"p_pin":3.259629e-09,"g1_i":0.8300596341}
{"core":253,"cohort":2,"r46":125,"f31":21,"p_pin":3.6379788e-09,"g1_i":0.8616573884}
{"core":254,"cohort":2,"r46":130,"f31":16,"p_pin":3.783498e-09,"g1_i":0.8721813552}
{"core":255,"cohort":2,"r46":115,"f31":10,"p_pin":3.3469405e-09,"g1_i":0.8379386351}
{"core":256,"cohort":2,"r46":149,"f31":20,"p_pin":4.3364707e-09,"g1_i":0.9053720316}
{"core":257,"cohort":2,"r46":122,"f31":13,"p_pin":3.5506673e-09,"g1_i":0.8549315314}
{"core":258,"cohort":2,"r46":109,"f31":19,"p_pin":3.1723175e-09,"g1_i":0.8217975766}
{"core":259,"cohort":2,"r46":118,"f31":18,"p_pin":3.434252e-09,"g1_i":0.8454523394}
{"core":260,"cohort":2,"r46":161,"f31":22,"p_pin":4.6857167e-09,"g1_i":0.9217379375}
{"core":261,"cohort":2,"r46":118,"f31":8,"p_pin":3.434252e-09,"g1_i":0.8454523394}
{"core":262,"cohort":2,"r46":134,"f31":14,"p_pin":3.8999133e-09,"g1_i":0.880021121}
{"core":263,"cohort":2,"r46":138,"f31":17,"p_pin":4.0163286e-09,"g1_i":0.8873800343}
{"core":264,"cohort":2,"r46":131,"f31":18,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":265,"cohort":2,"r46":135,"f31":17,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":266,"cohort":2,"r46":137,"f31":23,"p_pin":3.9872248e-09,"g1_i":0.8855837412}
{"core":267,"cohort":2,"r46":150,"f31":14,"p_pin":4.3655746e-09,"g1_i":0.9068576558}
{"core":268,"cohort":2,"r46":121,"f31":19,"p_pin":3.5215635e-09,"g1_i":0.8526176833}
{"core":269,"cohort":2,"r46":119,"f31":14,"p_pin":3.4633558e-09,"g1_i":0.8478786807}
{"core":270,"cohort":2,"r46":131,"f31":11,"p_pin":3.8126018e-09,"g1_i":0.8741880608}
{"core":271,"cohort":2,"r46":124,"f31":12,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":272,"cohort":2,"r46":150,"f31":13,"p_pin":4.3655746e-09,"g1_i":0.9068576558}
{"core":273,"cohort":2,"r46":147,"f31":22,"p_pin":4.2782631e-09,"g1_i":0.9023293179}
{"core":274,"cohort":2,"r46":136,"f31":13,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":275,"cohort":2,"r46":148,"f31":14,"p_pin":4.3073669e-09,"g1_i":0.9038627116}
{"core":276,"cohort":2,"r46":135,"f31":15,"p_pin":3.9290171e-09,"g1_i":0.8819047452}
{"core":277,"cohort":2,"r46":105,"f31":14,"p_pin":3.0559022e-09,"g1_i":0.8101533165}
{"core":278,"cohort":2,"r46":136,"f31":24,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":279,"cohort":2,"r46":120,"f31":15,"p_pin":3.4924597e-09,"g1_i":0.8502669293}
{"core":280,"cohort":2,"r46":132,"f31":17,"p_pin":3.8417056e-09,"g1_i":0.8761632619}
{"core":281,"cohort":2,"r46":136,"f31":14,"p_pin":3.9581209e-09,"g1_i":0.8837587972}
{"core":282,"cohort":2,"r46":123,"f31":20,"p_pin":3.5797711e-09,"g1_i":0.8572090528}
{"core":283,"cohort":2,"r46":124,"f31":20,"p_pin":3.608875e-09,"g1_i":0.8594508181}
{"core":284,"cohort":2,"r46":121,"f31":17,"p_pin":3.5215635e-09,"g1_i":0.8526176833}
{"core":285,"cohort":2,"r46":140,"f31":21,"p_pin":4.0745363e-09,"g1_i":0.8908884598}
{"core":286,"cohort":2,"r46":115,"f31":16,"p_pin":3.3469405e-09,"g1_i":0.8379386351}
{"core":287,"cohort":2,"r46":147,"f31":20,"p_pin":4.2782631e-09,"g1_i":0.9023293179}
```

### 5.4 End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`

To validate the identical two-phase standard-IV `B_0 -> CV_1` + constructive `S_p` core-collection + online fiber/tail closure pipeline and `hashsmash-gate-ledger-v3` (`--addressed-memory`, `D_31 = 43,779`) cost model against realized end-to-end work with zero retroactive tuning, we executed a pre-declared 12-seed calibration benchmark against the official `sha256-r31-prefix-v1` profile (`M = 2^20 = 1,048,576` distinct 32-bit `CV_1[0]` targets, direct-mapped 1-probe `2^21`-slot `u64` table, `memory_log2_bytes = 26`, pure-C99 zero-SAT solver).

- **Pre-Declaration Lock (Before Running Any Benchmark Seed):** All stage probabilities (`P(CV_1[0]) = 2^-12`, `P(F_6) = 2^-9`, `P(W[20]_relax64) = 2^-12.661938` via exact `W_5 x 2^26` stratified integration, `P(E_13 & E_15 | W[20]) = 1 - 1.1e-14`), exact `v3 --addressed-memory` gate ledger (`46.831470 log2 D_31`, `norm_tm = 52.831470`), ALU-only prediction (`33.550938 log2 D_31`), and 12 fresh pre-committed seeds (`ca11b20261226001..00c`) were locked and hashed (`predeclared_prediction.json` SHA-256 `41b18e6925166ffabbca1ab3aaeb1a766f09337c450cd5c259208c2de09d17c7`) at `2026-12-26T10:12:07Z`, prior to execution (`10:14:21Z..10:20:24Z`, `362 s` total).
- **12/12 Real Verified Ordinary `sha256-r31` Collisions:** All 12 seeds produced strictly distinct 128-byte two-block ordinary collisions `(m0 = B_0 || M_L, m1 = B_0 || M_R)` (3 padded blocks under standard IV) verified bit-exact by `verifier/hash_functions.py:digest(m, "sha256", 31)` with `m0 != m1`, shared `B_0`, and unequal digests at `r in {29, 30, 32, 64}`.
- **Measured vs. Pre-Declared Calibration (`169.17B` Total Sweeps Executed):**
  - Official `hashsmash-gate-ledger-v3 --addressed-memory`: realized 12-seed mean **`46.883524 log2 D_31`** (engine-verified) vs pre-declared **`46.831470 log2 D_31`** -> **`1.0367x` (`+0.0521 b`)**, 95% CI `[0.436x, 1.637x]`.
  - Word-RAM ALU-only: realized **`33.6392 log2 D_31`** vs pre-declared **`33.5509 log2 D_31`** -> **`1.0631x` (`+0.0883 b`)**, 95% CI `[0.503x, 1.623x]`.
  - Phase-2 sweeps to first collision: mean `14,097,276,650` vs predicted `13,591,050,351` -> **`1.0372x` (`+0.0528 b`)**, inside the 95% `Gamma(12,12)` band `[0.517x, 1.637x]`, KS `D = 0.1682` (`p > 0.80`) vs `Exp(1)`.
  - Pooled conditional stage rates across `169.17B` sweeps (zero hidden dependencies): `P(CV_1[0]) = 1.00010x` (`z = +0.67`), `P(F_6 | CV_1[0]) = 1.00062x` (`z = +0.18`), `P(W[20]_relax64 | F_6) = 0.96339x` (`z = -0.13`), `P(E_13 & E_15 | W[20]) = 12/12 = 100%`, combined `P(collision/sweep) = 0.96409x` (`z = -0.13`).
  - Fixed-budget success rates: `8/12 (66.7%)` at `lambda = 1` vs `63.2%` (`p = 1.0000`); `9/12 (75.0%)` at `lambda = 2` vs `86.5%` (`p = 0.2149`; `12/12` by `2.60x`).
  - Phase-1 single-pilot variance note: anchoring Phase 1 to one disjoint pilot yielded `1.106x` on `anchors` and `1.014x` on `cores/anchor` (`2,760.8 vs 2,723.6`), while `outer` ran `1.786x` (`CV = 47.9%`) and `f7_pass` ran `0.500x` (`p1_tot = 0.642x`), empirically demonstrating why multi-seed CIs and cluster `DEFF` are enforced whenever Phase 1 is material.
- **Verified Witness #1 (`seed = ca11b20261226001`, full 128-byte hex):**
  - `m0 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`
  - `m1 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`
  - `digest(m0, "sha256", 31) == digest(m1, "sha256", 31) = d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3`
- **Archived Standalone `sha256-r31` Calibration Probe (omitted from this 46-round experiment manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).
*Methodology Scope Note:* The pre-declared `sha256-r31` calibration (`12/12` realized ordinary collisions at `1.0367x / +0.0521 b`, archived with verbatim 128-byte witness re-verified bit-exact inside `experiments/verify_r46_fips_s32_witness.py` as `r31_cal_wit_ok = 1`) is cited here strictly as **methodology evidence** for the two-phase standard-IV `B_0 -> CV_1` architecture and `hashsmash-gate-ledger-v3` accounting; it is NOT declared as a 46-round experiment in `experiments/manifest.json`.

### 5.5 Seven Pure-Python Deterministic Public-Seed Consistency & Reduced-Scale Sampling Experiments (`H12-public-seed-replication`, `55,912 B <= 65,536 B`, Scalar Finite Keys `<= 15`, ZERO `elapsed_ms` in JSON, ZERO `subprocess`/`gcc`, Byte-Identical x2 — `0.0000 b` Sensitivity, ZERO Bounds Sourced From Public-Seed Trials)
Verbatim Trial-0 observations under exact `sha256-r46-prefix-v1` public-seed derivation (`domain = "hashsmash-experiments-v1"`, `seed = "hashsmash-public-seed-v1"`, `holdout_nonce = null`, `target_config_sha256 = f84cc6899e4325886dd4fc21f7fcb1101ccd7943246f965667d9d7ec2dd8d444`). **Literal Scope Under `H12-public-seed-replication`:** Every organizer-executed experiment below is a 100% pure-Python stdlib sandbox script (zero `subprocess`, zero compiler calls, zero file reads) that performs strictly hash/digest identity checks, pure-Python FIPS-180-4 / algebraic recomputation, and reduced-scale diagnostic sampling — and enters NO charged bound. Every arrival-rate bound, Order-Stat LCB, and EB99 allowance in the cost chain is sourced exclusively from exact full-domain arithmetic or participant-run large samples under declared `H4`, `H6`, `H8`, and `H10`. Freestanding C99 compilation (`gcc -Os -std=c99 -ffreestanding -Werror`), ELF `size -A`/`nm -u`/`objdump -d` verification, compiled C KAT execution, and AST-exact Boolean-circuit gate counts (Sections 3, 4, and 6) are strictly **participant-run evidence**, named as such; removing all 7 public-seed runs shifts `time_log2`, `board_score`, `p_os99_288`, `p_os99_strat`, and `p_eb99_bg1` by `0.0000 b` / `0.000000` (Table 5.1B). Timing is logged strictly to `stderr`, never inside JSON `observations`, guaranteeing `100%` `2x` byte-identical stdout:
1. **`r46-p10-v1-consistency` (`experiments/verify_r46_p10_v1.py`, SHA-256 `fd40608969e3b00e0f4c285344aedf8a7fee4c642ef6b70bb672c2d59ef5f841`):** Deterministic consistency check of `7/7` 46R schedules, `64/64` `F_20_joint`, `8/8` `F_18_8` Gray walk, FIXED `W[10]/W[14]/W[15]` & `W[11]` `ds0`, Stage-0 sub-window Bernstein across all 4 caps, exact `H11` single-core miss `exp(-lam_LCB)`, plus 256 seeded reduced-scale `H11` `M_max=1` first-hit trials (`161/256`); enters no bound. Trial 0: `{"c46_ok":1,"core23_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f20_64_ok":1,"f18_gray8_ok":1,"fixed_w10_14_15_ok":1,"h8_min_exp_e6":1.3344,"h11_p1_miss":0.19398004,"all_kat_ok":1}`
2. **`r46-p10-fips-s32-witness` (`experiments/verify_r46_fips_s32_witness.py`, SHA-256 `e64c0f3837ac14d4c42675de38c0dd3706edf8682ab9a79baba5ceb38d2e6b3c`):** Deterministic consistency check of the 46R FIPS recurrence witness (`S_22 -> S_46`), `r31` witness, 255 perturbed 10-word triangular bijection schedules, and stated 8-bit reduced digest-mask event; enters no bound. Trial 0: `{"fips_sched_dw_ok":1,"s23_core_ok":1,"s24_r23_det_ok":1,"s31_only_h_msb":1,"s32_r31_cancel_eq":1,"s46_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":1109,"p2_prefix_hits":284,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. **`r46-p10-h1h2-h3-smc` (`experiments/verify_r46_h3_smc_tail.py`, SHA-256 `64efd80dc8fbf506d5450e0c5b371976f90793de431f2ee659cbf927ded088b8`):** Small-scale sampling check of the 46R 10-word triangular bijection + `expand46` SMC replay, full `65,536`-draw Separable MITM `R(CV_1, W[0])` `H1` uniformity sample on the exact `R = 46 v2` Top-6-Bit `W[0]` grid, and `32x1,024 = 32,768` `p = 10` reduced-width `H1/H2` joint-event sample (`h2_joint_cnt = 132` vs `E = 128`, exact 1-sided CP99 ratio lower bound `h2_cp99_rat_lo = 0.8343`); enters no bound. Trial 0: `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r46_eq":14,"smc_f31_46r":3,"smc_pool_b":28.1926,"h1_col24":101,"h1_hit16":2,"h1_hit12":13,"h2_w1617_cnt":1003,"h2_f31_cnt":4084,"h2_joint_cnt":132,"h2_exp_prod":125.01,"h2_cp99_rat_lo":0.8343,"complete":1}`
4. **`r46-p10-h4-eq19-live` (`experiments/verify_r46_h4_eq19_live.py`, SHA-256 `b20f39aa762359c4b6e435c4ed5cb658533f17a4c479db6e7024428d3de67a20`):** Reduced-width diagnostic-only route-own `R = 46` production-vs-constructed `H4` check of `Stage-0 eq19` across all `64` exact `F_20_joint` words (`n_bridge_fail = 0`) plus `c32_eb99_b` arithmetic (full-width `H4` transfer remains a declared premise; enters no bound). Trial 0 (`262,144` leaf evals/arm): `{"n_arm":262144,"prod_lo6":4096,"q_lo6":4224,"rho_lo6":0.9697,"lcb99_lo6":0.92184,"prod_lo8":1056,"q_lo8":880,"rho_lo8":1.2,"lcb99_lo8":1.07932,"n_bridge_fail":0,"complete":1,"f20_card_exact":64,"c32_eb99_b":15.911394}`; 256-trial aggregate (`10,706,944` leaf evals/arm, `0/256` zero-root trials, `n_bridge_fail = 0`): `lo6` **`168,992` prod vs `163,744` Q** (`rho = 1.03205`, 99% delta-method `LCB99 = 1.02382`), `lo8` **`42,176` prod vs `40,704` Q** (`rho = 1.03616`, 99% delta-method `LCB99 = 1.01958`).
5. **`r46-p10-iv-to-s10-binding` (`experiments/verify_r46_binding_path_v1.py`, SHA-256 `747189de93ce537923cf0a189d8d7c8eab79ee0d5f5f22b36c2f3088bb728793`):** Deterministic consistency check of standard-IV `p = 10` (`0`-bit `CV_1` pin + two free equal words `(W[0], W[1])` hitting `S_10` identically), FIXED `W[10]`, ZERO-state-eq `W[11]`, Separable `W[0] x W[1]` MITM identity, and 46R tail agreement across `8,192` messages; enters no bound. Trial 0: `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_eq_ok":32,"pin_w16_hit_ok":32,"tail46_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. **`r46-p10-h6-panel-provenance` (`experiments/verify_r46_h6_panel_provenance.py`, SHA-256 `fc2dac026934bd6702087905372b1b0cc8dc5b221e7750bf7effec01c66e7409`):** Provenance/digest check of archival 288-core panel + LCB arithmetic (`k = 17` MITM) + 6 archival cores (Trial 0) + `255`-trial (`510` core slots/arm) two-arm Arm A (`9/4,080` `E8`, `4080/4,080` `tail8`, `arch_col = 2`) vs Arm R (`497` emitted, `13` `rt_no_core`, `25/3,976` `E8`, `3976/3,976` `tail8`, `biject_err = 0`) reduced-scale selection observation on independent outcome tape; enters no bound. Trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.605245,"p_os99_strat":0.602596,"p_eb99_bg1":0.659532,"coh_min_p_os99":0.586194,"anova_F":0.954966,"tost90_b":0.057652,"f31_given_46r":0.125437,"live_cores":6,"live_r46_hits":3,"live_biject_err":0,"live_p_mean_e9":1.862645,"complete":1}`
7. **`r46-p10-h8-h10-census` (`experiments/verify_r46_h8_h10_census.py`, SHA-256 `4a6d7eb7dd5cab58372ec88cae4cb777dc93af155942446ce6bef19288deef5a`):** In-sandbox reduced-scale regeneration of native `R = 46 v2` Stage-0 Dual-Coset `{0x1b, 0x31}` `lo7 + pfx5_dual` counters plus live verification of `find_rch_exact` on planted `r = 13` and `r = 12` `CH + ds0` targets (`dual_kat_ok = 256/256`, `b0_top6_inv_ok = 256/256`, `rch_exact_ok = 256/256`, `trips_grp = 0/256`); enters no bound. Trial 0: `{"n_lo26":16,"n_out":1024,"sum_b0_bs64":8,"sum_lo7_surv":5,"sum_pfx5":20,"sum_eq19":0,"max_lo7_bs64":3,"dual_kat_ok":1,"b0_top6_inv_ok":1,"rch_exact_ok":1,"trips_grp":0,"complete":1}`; pooled counts across `256` full `16 x 64` super-groups (`262,144` `S_23` outers = `16,777,216` leaves): `b0_bs64 = 2,055` (`8.027/sgrp`), `lo7_surv = 3,975` (`15.527/sgrp`), `pfx5_eval = 14,576` (`56.938/sgrp`), `eq19 = 0`, `trips_grp = 0 / 256`.

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, Zero-Unitemized `.bss` Table, Live C KAT, & Exact Unified Memory Map (`memory_log2_bytes = 20`)

- **Build (Participant-Run):** `gcc -Os -std=c99 -ffreestanding -Wall -Wextra -Werror -c r46_p10_v2.c` -> `PASS`.
- **`nm -u`:** EMPTY (`0` external undefined symbols — 100% self-contained freestanding C99 with exhibited 64-round FIPS-180-4 SHA-256 CTR-DRBG `sha256_ctr256(dom)`, `0` external oracle, `0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`); `0` `static const` `.rodata` arrays in C99 source (all FIPS IV, `K[0..45]`, and `IMG_DS1_K4` values are compile-time hex literals; total compiler-emitted ELF `.rodata*` = `0` B, `0 B`!); maximum compiled single-function stack frame = `1,584` B.
- **Live Compiled C KAT (Participant-Run):** `LIVE_R46_V2_C_KAT_PASS f20_64_dual=1 f18_gray8=1 f10_14_15=1 rch_exact_r13_r12=1 f11_wit=1 p1_bs64_1M=1 pfx5_pl64=1 mitm_k17_82631=1 p2_bs64_262k_hits=21 c46_256=1 bit64_64=1 sha256_ctr64_256c=1`.
- **Verbatim `size -A r46_p10_v2.o` Section Listing:**
```text
r46_p10_v2.o  :
section                size   addr
.text                104058      0
.data                     0      0
.bss                 533060      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
.eh_frame              1480      0
Total                638669
```
- **Exact `.bss` Symbol-by-Symbol Reconciliation (`0 B` unitemized):**

| `.bss` Region (`r46_p10_v2.o`) | Exact Bytes |
|---|---:|
| `g_inv_w1[16384]` (`ab=14`, `width=256`, `w256_u256_t` MITM `k = 17` inverse table, built online once in `build_mitm_k17_table`) | `524,288` B |
| 19 single-core scalar registers `g_c_*` + `g_ncores` (`M_max = 1`, `19 x 4 B`, incl. `g_c_A2..A9`, `g_c_WL_11..13`, `g_c_W16..18`, `g_c_W20`, `g_c_DW11..12`, `g_c_CR_BASE`) | `76` B |
| `g_r17_r16_union[64]` (`ab=6` union RAM for `g_r17_buf[32]` + `g_r16_buf[32]`) | `2,048` B |
| `g_ext_reach/valid/stk_su[64]` (`ab=6`, ZERO RCH RAM banks!) | `6,144` B |
| `g_surv_f18` (single inline `f18_surv_t` scalar slot) | `100` B |
| Output buffers `g_r46_out_m0/m1[128]` + scalar counters (`g_r46_found`, `g_win_*`, `g_rng_h0..h7/c0..c3` 64 B 2-block SHA-256 CTR-DRBG midstate + 256-bit counter) | `344` B |
| ELF 32-byte section-alignment padding between symbols | `60` B |
| **Total `.bss` (`0 B` unitemized)** | **`533,060` B** |

- **Exact Memory Prose Arithmetic:**
  - Static ELF sections (`size r46_p10_v2.o`, combining `.text` + `.rodata*` [`0` B] + `.eh_frame` + `.note.gnu.property` into Berkeley `text = 105,570` B): `text = 105,570` B + `data = 0` B + `bss = 533,060` B -> ELF subtotal = `638,630` B.
  - Exact call-chain stack & live scalar working-state ceiling: deepest static call depth is `<= 4` nested frames (`4 * 1,584 = 6,336` B) + `64` B return addresses + `256` B live Phase-2 scalar working state (`cr_base` + loop locals) + `512` B ABI margin = **`7,168` B `<= 8,192` B** (the exact `8,192` B stack-and-live-state envelope charged into the unified peak, which **counts the live scalar register working state in the bytes**).
  - **Unified Peak Memory (Exact Sum, counting the live scalar register working state in the bytes):** `105,570 + 0 + 533,060 + 8,192` = **`646,822` B (631.7 KiB) `<= 1,048,576` B** (`401,754` B headroom) => **`memory_log2_bytes = 20`** (`0` memory surcharge, so `board_score = time_log2`).

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R46_MAX_CORES=1 | R46_CORE_BANK=1 | R46_MITM_K=17 | R46_MITM_LINES=16384 | R46_MITM_SLOTS=131072 | R46_MITM_PRE_TOT=131075 | R46_SUB_CAP_R17=2350000000000000000 | R46_CAP_G1=3 | P1_WIN_SUBS=70368744177664 | P1_WIN_SUPER=1048576 | P1_WIN_BLOCKS=64 | P1_WIN_TRIALS=1048576 | P1_SUB_SGRPS=70368744177664 | P1_SUB_WIN=72057594037927936 | P1_WIN=5070602400912917605986812821504 | P1_WIN_CAP_BS64=585000000000000 | P1_WIN_CAP_LO7=1200000000000000 | P1_WIN_CAP_PFX=4900000000000000 | P1_WIN_CAP_EQ19=60000000000 | P1_CAP_F18=32 | P1_CAP_EQ16=4 | P1_OUT_CAP_R17=32 | P1_OUT_CAP_R16=32 | P1_CAP_R13=1 | P1_CAP_R12=1 | P1_CAP_F11=1 | R46_WIN_SUBS=67108864 | R46_SUB_TOP=1048576 | R46_SUB_MID=1048576 | R46_SUB_IN=1048576 | WIN_P2_DRAWS=5070602400912917605986812821504 | P1_G_WIN=2105411740993646002374692533468883876 (0x01957CD0309775E6_7B5C3DB1B4EF6BA4) | R46_G_WIN=4408448292667708506614409403045945310 (0x035109482C213961_840EAB28705E9FDE) | N_46=80606 | D_46=72546 | TOP_DISP_G=3122 | memory_log2_bytes=20 (peak=646822 B <= 1048576 B)
[LEDGER-CITE:TARGET_COMP_A5] Target compressions (compress46_reg, Site A5_compress46_wc): at most 2 * (R46_CAP_G1) = 6 calls/window across R46_G_WIN = 4408448292667708506614409403045945310 windows -> target_compressions.count = 6 * 4408448292667708506614409403045945310 = 26450689756006251039686456418275671860 target compressions billed at N_46 = 80606 gates/compression (483,636 gates/win; A5_compress46_wc integer/direct ops remain conservatively retained in p2_* and p2_ctrl_wb_frame_direct as a loose upper bound).
[LEDGER-CITE:P1_int32_add] Phase-1 startup P0_sha256_ctr_init once (600) + Appendix-D per-window count (10473623800995245278412830408708) across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 startup P0_sha256_ctr_init once (192) + Appendix-D per-window count (28672420790517967406636287918080) across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 689657574099548776245674115076 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_not_equal] Phase-1 Appendix-D per-window count = 9123399116114000146754435022848 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 startup P0_sha256_ctr_init once (576) + Appendix-D per-window count (11342401605857628579036387082240) across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D per-window count = 1013343756940534789928090861568 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 15595406063618337259205167153152 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 5896854928674501151094688710657 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 startup P0_sha256_ctr_init once (704) + Appendix-D per-window count (21391516027176177505605280333824) across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 19807040628566084398385987586 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 32150693899610708694418329698304 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 15125507076933942980118577154 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_not_equal] Phase-1 Appendix-D per-window count = 2760218212493521059840000000000 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 13316333096747493925246348558336 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_select] Phase-1 Appendix-D per-window count = 10457279128966364831478345367552 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 192 g).
[LEDGER-CITE:P1_int64_subtract] Phase-1 Appendix-D per-window count = 19807040628566084398385987584 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 19807040628566084398385987586 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_int64_xor] Phase-1 Appendix-D per-window count = 27292869273027870720000000000000 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 81064793292668928 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D per-window count = 10625491782592867860480 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 10625324586456701730816 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 81064793292668928 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D per-window count = 167196136166129664 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 21250649172913403461632 across P1_G_WIN = 2105411740993646002374692533468883876 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 direct gates (p1_ctrl_wb_frame_direct gate-by-gate lowering): one-time P0_sha256_ctr_init direct (1539 g) + P1_G_WIN (2105411740993646002374692533468883876) windows * per-window direct [control_decode (3*8196999861454640911531903025166 = 24590999584363922734595709075498) + write_enable_mux (3*404829953122111861414900866746816 = 1214489859366335584244702600240448) + call-frame mux (52908056498695034678332134260835) = 1291988915449394541657630443576781 g/win].
[LEDGER-CITE:P2P_int32_add] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 4295180295 (unit_cap = 154 g).
[LEDGER-CITE:P2P_int32_and] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 131075 (unit_cap = 32 g).
[LEDGER-CITE:P2P_int32_equal] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 1048600 (unit_cap = 63 g).
[LEDGER-CITE:P2P_int32_or] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 12884901888 (unit_cap = 32 g).
[LEDGER-CITE:P2P_int32_select] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 1048600 (unit_cap = 96 g).
[LEDGER-CITE:P2P_int32_subtract] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 4294967296 (unit_cap = 154 g).
[LEDGER-CITE:P2P_int32_ucompare] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 8590213125 (unit_cap = 125 g).
[LEDGER-CITE:P2P_int32_xor] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 8589934592 (unit_cap = 32 g).
[LEDGER-CITE:P2P_mem_r256_ab14] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 131075 (unit_cap = 12582144 g).
[LEDGER-CITE:P2P_mem_w256_ab14] Phase-2 one-time deterministic k=17 MITM table preprocessing (build_mitm_k17_table, count = 1) exact op count = 147459 (unit_cap = 12615678 g).
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 803027054759415287199966431728 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A inline-capped worst-case per-window count = 6117186892300140544015636366692 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 1734764134400000000000000000 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 5400727430397168671094544007171 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A inline-capped worst-case per-window count = 612627241107910602363928316253 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_select] Phase-2 Appendix-A inline-capped worst-case per-window count = 160033383332528675187087900672 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 96 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A inline-capped worst-case per-window count = 93421687250264337593543950336 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 90181309560915112256748912641 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A inline-capped worst-case per-window count = 658575575930981074030232079288 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 776675850042690137449562114 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_and] Phase-2 Appendix-A inline-capped worst-case per-window count = 7706056912372987823979130519552 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 64 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 10557400660332017603087171586 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 79228162514264337593543950336 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_or] Phase-2 Appendix-A inline-capped worst-case per-window count = 4442812058490319134078594449408 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 64 g).
[LEDGER-CITE:P2_int64_select] Phase-2 Appendix-A inline-capped worst-case per-window count = 7615961864188570123713774616576 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 192 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 79543574175064337593543950338 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_int64_xor] Phase-2 Appendix-A inline-capped worst-case per-window count = 7938290501917501012790634086400 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 64 g).
[LEDGER-CITE:P2_mem_r256_ab14] Phase-2 Appendix-A inline-capped worst-case per-window count = 157705830400000000000000000 across R46_G_WIN = 4408448292667708506614409403045945310 windows (unit_cap = 12582144 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A direct gates (p2_ctrl_wb_frame_direct gate-by-gate lowering): one-time build_mitm_k17_table direct (438212939049 g) + R46_G_WIN (4408448292667708506614409403045945310) windows * per-window direct [control_decode (3*492996468479662282628210360344 = 1478989405438986847884631081032) + write_enable_mux (3*41687668488719048029099006107456 = 125063005466157144087297018322368) + call-frame mux (15852734542292380529325502388871) = 142394729413888511464507151792271 g/win] (output write included inline inside A4c wb=2,112).
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] Gate-by-gate lowering of top_level_dispatcher (count = 1, once per attack, exact line-by-line billing of r46_p10_v2_attack(seed0..seed3) + one-time entry/exit loop boundaries of phase1_collect_routeB_cores() and phase2_online_r46()): (1) r46_p10_v2_attack(seed0..seed3): LOCAL_NOINLINE sha256_ctr_init(seed0..seed3) call frame (K_f=1, W_a=256, W_r=0 -> 3 g; body 141,043 g billed in P0_sha256_ctr_init) + g_ncores = 0u (wb=32 -> 96 g) + g_r46_found = 0u (wb=32 -> 96 g) + LOCAL_NOINLINE phase1_collect_routeB_cores() call frame (K_f=1, W_a=0, W_r=32 -> 3*1*32 + 3*1 = 99 g) + if (!ret_p1) return 0u (63 g + dc/wb 99 g = 162 g) + LOCAL_NOINLINE build_mitm_k17_table() call frame (K_f=1, W_a=0, W_r=0 -> 3 g) + return phase2_online_r46() (K_f=1, W_a=0, W_r=32 -> 99 g + dc/wb 99 g = 198 g) = 657 g; (2) phase1_collect_routeB_cores() one-time entry/exit: hi=0ULL, lo=0ULL (wb=128 -> 384 g) + final loop-exit check (2*253 + 127 + dc=2 -> 639 g) + return (g_ncores > 0u) ? 1u : 0u (125 + 96 + 96 + 3 = 320 g) = 1,343 g; (3) phase2_online_r46() one-time entry/exit: hi=0ULL, lo=0ULL (384 g) + final loop-exit check (639 g) + return 0u (99 g) = 1,122 g. Total top_level_dispatcher = 657 + 1,343 + 1,122 = 3,122 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r46_p10_v2.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == 22b5b4e884311afca103570b70a164f87430a7e4310caf01d11ebe352b08b56e` (`148,171` bytes).

```c
/*
 * r46_p10_v2.c — Self-Contained Two-Phase R46-P10 (p=10 0-bit CV_1 pin + TWO free equal words W[0] & W[1],
 *   K=31, Q=14, b=31, dW[0..9]=0, FIXED W[10]=0x23a3fcdd / dW[10]=0x54f956d5 [0.0000 b online F_10],
 *   ZERO W[11] state equation [T_11=0x2daadfab, exact zero-RAM full-2^32 find_f11_wit],
 *   EXACT ZERO-RAM FULL-2^32 find_rch_exact for BOTH r=13 and r=12 [0 DFS cap, 0 RAM, exact 0.0000e+00 cap loss!],
 *   Pinned W[21]=0xd1f7a842 (fixed constant), FIXED W[19]=0x0a7441e5, FIXED W[15]=0xbfefe5fa, FIXED W[14]=0xba1286f7,
 *   Phase-1 16x64-Hoisted Dual-Coset {0x1b, 0x31} Top-6-Bit ER19 Straight-Line Pure-Stock u64 BS64 eq19[0..6] Filter
 *   + Straight-Line Unrolled Dual-Coset pfx5_dual Solver (0-child reuse over all 64 F_20_joint words),
 *   Zero-ROM 3-Dim Affine Gray-Walk over all 8 exact F_18_8 constants,
 *   Pure-u32 BitWave eq17+F_17 [CAP=32] & eq16+F_16 [CAP=32] on ab=6 64-word union RAM (2 KiB),
 *   Single-Core M_max=1 Separable W[0] x W[1] k=17 MITM Phase-2 Engine
 *   [w256_u256_t[16384]=512 KiB, ab=14, width=256 + explicit 7-mux int32_select lane selection,
 *    one-time deterministic build_mitm_k17_table explicitly billed in gate-ledger.json,
 *    straight-line unrolled Top-6-Bit W[0] Hoisted 64-lane BS64 R>>17==0 filter with explicit 30 int64_select bank muxes])
 *   Freestanding C99 Ordinary 2-Block Collision Construction on 46-Round SHA-256
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO .rodata arrays, ZERO Bloom arrays, ZERO libc, ZERO dynamic memory,
 * ZERO variable shifts, ZERO signed integers, ZERO 16-bit arithmetic (strictly u32/u64 integer caps ONLY!).
 * Compiles cleanly with: gcc -Os -std=c99 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): NONE (0 external symbols — exhibited 64-round FIPS-180-4 SHA-256 CTR-DRBG!).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

/* 256-bit return type for exhibited 64-round FIPS-180-4 SHA-256 CTR-DRBG (ZERO external oracle!) */
typedef struct { u64 w0, w1, w2, w3; } u256_t;

/* Phase-1 Stage-0 16x64-Hoisted Dual-Coset BS64 2^102-outer window = 2^46 sub-windows x 2^46 super-groups x 1,024 outers */
#ifndef P1_WIN_SUBS_HI
#define P1_WIN_SUBS_HI     8388608u      /* Outer u32 sub-window loop (2^23) */
#define P1_WIN_SUBS_LO     8388608u      /* Inner u32 sub-window loop (2^23; P1_WIN_SUBS = 2^46) */
#define P1_WIN_SUPER       1048576u        /* Outer u32 super-blocks per 2^56-outer sub-window (2^20) */
#define P1_WIN_BLOCKS      64u       /* Middle u32 blocks per super-block (2^6) */
#define P1_WIN_TRIALS      1048576u       /* Inner 1,024-outer super-groups per block (2^20; P1_SUB_SGRPS=2^46, P1_SUB_WIN=2^56) */
#endif
#define P1_LO26_GRP        16u                    /* 16 consecutive lo26 offsets x 64 top6 lanes = 1,024 outers / super-group */
#ifndef P1_WIN_CAP_BS64
#define P1_WIN_CAP_BS64    585000000000000ULL      /* Enforced per-2^56-sub-win Bernstein cap on bit-0 passing 64-lane BS64 calls */
#define P1_WIN_CAP_LO7     1200000000000000ULL       /* Enforced per-2^56-sub-win Bernstein cap on dual-coset lo7 surviving lanes */
#define P1_WIN_CAP_PFX     4900000000000000ULL       /* Enforced per-2^56-sub-win Bernstein cap on pfx5_dual eq19 evals */
#define P1_WIN_CAP_EQ19    60000000000ULL      /* Enforced per-2^56-sub-win Bernstein cap on eq19 hit-mask scans */
#endif
#ifndef P1_CAP_F18
#define P1_CAP_F18         32u             /* Sub-window cap on F_18_8 survivors (E=2.000) */
#define P1_CAP_EQ16        4u            /* Sub-window cap on eq16 calls (E=3.81e-5) */
#define P1_CAP_R13         1u             /* Sub-window cap on exact full-2^32 r=13 find_rch_exact calls */
#define P1_CAP_R12         1u             /* Sub-window cap on exact full-2^32 r=12 find_rch_exact calls (== CAP_R13) */
#define P1_CAP_F11         1u             /* Sub-window cap on exact full-2^32 find_f11_wit calls (== CAP_R13) */
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST      65536u                 /* Exact degree gate for eq17/eq16 */
#define P1_OUT_CAP_R17     32u                    /* Multi-root cap=32 for eq17+F_17 (matches 400M c32_eb99_b, ab=6 union RAM) */
#define P1_OUT_CAP_R16     32u                    /* Multi-root cap=32 for eq16+F_16 (ab=6 union RAM [32..63]) */
#define P1_DFS_ITERS_HOST  4194304u               /* Worst-case DFS iter cap for eq17/eq16 */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK      0xFFFFFFFFu            /* FULL 32-bit schedule fibers in production */
#endif

/* Phase-2 Separable W[0] x W[1] k=17 MITM parameters (p=10, M_max=1 single-core, Pinned W[21]) */
#define R46_MITM_K         17u
#define R46_MITM_LINES     16384u                 /* 2^14 256-bit lines x 8 u32/line = 131,072 entries = 524,288 B (ab=14, w=256) */
#define R46_MITM_SLOTS     131072u                /* 2^17 total k=17 MITM slots */
#define R46_MITM_PRE_TOT   131075u                /* Exact 2^32 preimage count for (s0(w)-w) < 131072 (0 drops!) */
#define R46_WIN_SUBS       67108864u        /* Sub-windows per 2^102-draw Phase-2 window (2^26) */
#define R46_SUB_TOP        1048576u         /* Outer u32 loop (2^20) */
#define R46_SUB_MID        1048576u         /* Middle u32 loop (2^20) */
#define R46_SUB_IN         1048576u          /* Inner u32 loop (2^20; 2^60 fresh B_0->CV_1 per sub-win) */
#define R46_WIN_W0_SUB     65536u                 /* Free-W[0] sweeps per CV_1 (1,024 x 64-lane Top-6-Bit BS64 -> 2^76/sub-win) */
#define R46_MAX_CORES      1u
#define R46_CORE_BANK      1u
#define R46_SUB_CAP_R17    2350000000000000000ULL       /* Enforced per-2^60-CV_1 sub-win Bernstein cap on R>>17==0 lookups (0 per-CV_1 drops!) */
#define R46_CAP_G1         3u              /* Per 2^102-draw Phase-2 window full-confirmation cap (6 compress46_reg/win) */
#define P1_G_WIN_HI        0x01957CD0309775E6ULL
#define P1_G_WIN_LO        0x7B5C3DB1B4EF6BA4ULL
#define R46_G_WIN_HI       0x035109482C213961ULL
#define R46_G_WIN_LO       0x840EAB28705E9FDEULL

/* Public FIPS-180-4 SHA-256 IV and K[0..45] as compile-time hex literals (ZERO .rodata arrays!) */
#define SHA256_IV_0        0x6a09e667u
#define SHA256_IV_1        0xbb67ae85u
#define SHA256_IV_2        0x3c6ef372u
#define SHA256_IV_3        0xa54ff53au
#define SHA256_IV_4        0x510e527fu
#define SHA256_IV_5        0x9b05688cu
#define SHA256_IV_6        0x1f83d9abu
#define SHA256_IV_7        0x5be0cd19u

#define SHA256_K_0         0x428a2f98u
#define SHA256_K_1         0x71374491u
#define SHA256_K_2         0xb5c0fbcfu
#define SHA256_K_3         0xe9b5dba5u
#define SHA256_K_4         0x3956c25bu
#define SHA256_K_5         0x59f111f1u
#define SHA256_K_6         0x923f82a4u
#define SHA256_K_7         0xab1c5ed5u
#define SHA256_K_8         0xd807aa98u
#define SHA256_K_9         0x12835b01u
#define SHA256_K_10        0x243185beu
#define SHA256_K_11        0x550c7dc3u
#define SHA256_K_12        0x72be5d74u
#define SHA256_K_13        0x80deb1feu
#define SHA256_K_14        0x9bdc06a7u
#define SHA256_K_15        0xc19bf174u
#define SHA256_K_16        0xe49b69c1u
#define SHA256_K_17        0xefbe4786u
#define SHA256_K_18        0x0fc19dc6u
#define SHA256_K_19        0x240ca1ccu
#define SHA256_K_20        0x2de92c6fu
#define SHA256_K_21        0x4a7484aau
#define SHA256_K_22        0x5cb0a9dcu
#define SHA256_K_23        0x76f988dau
#define SHA256_K_24        0x983e5152u
#define SHA256_K_25        0xa831c66du
#define SHA256_K_26        0xb00327c8u
#define SHA256_K_27        0xbf597fc7u
#define SHA256_K_28        0xc6e00bf3u
#define SHA256_K_29        0xd5a79147u
#define SHA256_K_30        0x06ca6351u
#define SHA256_K_31        0x14292967u
#define SHA256_K_32        0x27b70a85u
#define SHA256_K_33        0x2e1b2138u
#define SHA256_K_34        0x4d2c6dfcu
#define SHA256_K_35        0x53380d13u
#define SHA256_K_36        0x650a7354u
#define SHA256_K_37        0x766a0abbu
#define SHA256_K_38        0x81c2c92eu
#define SHA256_K_39        0x92722c85u
#define SHA256_K_40        0xa2bfe8a1u
#define SHA256_K_41        0xa81a664bu
#define SHA256_K_42        0xc24b8b70u
#define SHA256_K_43        0xc76c51a3u
#define SHA256_K_44        0xd192e819u
#define SHA256_K_45        0xd6990624u
#define SHA256_K_46        0xf40e3585u
#define SHA256_K_47        0x106aa070u
#define SHA256_K_48        0x19a4c116u
#define SHA256_K_49        0x1e376c08u
#define SHA256_K_50        0x2748774cu
#define SHA256_K_51        0x34b0bcb5u
#define SHA256_K_52        0x391c0cb3u
#define SHA256_K_53        0x4ed8aa4au
#define SHA256_K_54        0x5b9cca4fu
#define SHA256_K_55        0x682e6ff3u
#define SHA256_K_56        0x748f82eeu
#define SHA256_K_57        0x78a5636fu
#define SHA256_K_58        0x84c87814u
#define SHA256_K_59        0x8cc70208u
#define SHA256_K_60        0x90befffaU
#define SHA256_K_61        0xa4506cebu
#define SHA256_K_62        0xbef9a3f7u
#define SHA256_K_63        0xc67178f2u

/* Fixed public mathematical constants of the R=46 v2 R46-P10 (p=10, K=31, Q=14, b=31) differential skeleton */
#define B31_DK             0x80000000u
#define RING_CA            0x0b4d133cu
#define RING_CE            0x8aa5001au
#define RING_APM           0xa2140240u
#define R46_W22_REF        0xabf1dfbcu
#define R46_W21_PIN        0xd1f7a842u
#define R46_W19_PIN        0x0a7441e5u
#define R46_W15_EXACT      0xbfefe5fau
#define R46_W14_EXACT      0xba1286f7u
#define R46_W10_WIT        0x23a3fcddu
#define R46_DW21           0x11002000u
#define R46_DW20           0x0a020000u
#define R46_DW19           0x7d5bc980u
#define R46_DW18           0x01f66194u
#define R46_DW17           0xffdfd000u
#define R46_DW16           0x040bbe58u
#define R46_DW15           0xc00482bfu
#define R46_DW14           0xb4cd5254u
#define R46_DW13           0x6c36fc2bu
#define R46_DW10           0x54f956d5u
#define R46_T11            0x2daadfabu            /* (0u - R46_DW19 - R46_DW10): ZERO state eq on W[11]! */
#define R46_NEG_DW18       0xfe099e6cu            /* (0u - R46_DW18): ds0(R46_W10_WIT, R46_DW10) == R46_NEG_DW18 */
#define IMG_DS1_K4         0xffe05000u

/* CORE_b31 S_23 structural masks (12-bit 1q Super-Gauge template; Pinned-W[21], FIXED-W[19], dim=6 F_20_joint) */
#define CORE_XA            0xa2140240u
#define CORE_ME4           0x201c2000u
#define CORE_VE4           0x20140000u
#define CORE_M_A21         0x22140240u
#define CORE_A1_21         0x02000040u
#define CORE_A2_21         0x20140200u
#define CORE_M_E22         0x00082200u
#define CORE_E1_22         0x00000200u
#define CORE_E2_22         0x00082000u
#define CORE_M_E21         0x20040200u
#define CORE_E1_21         0x20040200u
#define CORE_E2_21         0x00000000u
#define CORE_DE20          0x7ffffe00u

typedef struct {
    u32 AL13, AR13, AL12, AR12, AL11, AR11;
    u32 EL17, ER17, EL16, ER16, EL15, ER15;
    u32 T1_17_L, T1_17_R, T1_16_L, T1_16_R, T1_15_L, T1_15_R, T1_14_L, T1_14_R;
    u32 CE14_L, CE14_R;
    u32 w20, w18, t4;
} f18_surv_t;

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
typedef struct { u32 v0, v1, v2, v3, v4, v5, v6, v7; } __attribute__((aligned(32))) w256_u256_t;
_Static_assert(sizeof(w256_u8_t)   == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t)  == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t)  == 32u, "w256_u64_t must be one 256-bit word");
_Static_assert(sizeof(w256_u256_t) == 32u, "w256_u256_t must be one 256-bit word");

static f18_surv_t g_surv_f18;
static u32 g_win_n_eq16 = 0u, g_win_n_r13 = 0u, g_win_n_r12 = 0u, g_win_n_f11 = 0u;

/* Single-core M_max=1 plain static scalar state (19 u32 scalars = 76 B, ZERO multi-core shared Phase-2 draws!) */
static u32 g_c_A2 = 0u, g_c_A3 = 0u, g_c_A4 = 0u, g_c_A5 = 0u;
static u32 g_c_A6 = 0u, g_c_A7 = 0u, g_c_A8 = 0u, g_c_A9 = 0u;
static u32 g_c_WL_11 = 0u, g_c_WL_12 = 0u, g_c_WL_13 = 0u;
static u32 g_c_W16 = 0u, g_c_W17 = 0u, g_c_W18 = 0u, g_c_W20 = 0u;
static u32 g_c_DW11 = 0u, g_c_DW12 = 0u;
static u32 g_c_CR_BASE = 0u;
static u32 g_ncores = 0u;

/* k=17 MITM Inverse Table g_inv_w1[16384] (ab=14, width=256, 524,288 B = 512 KiB, 8 u32 lanes per 256-bit line,
 * explicit 7-mux int32_select lane read & 8-mux int32_select write, built online once in build_mitm_k17_table!) */
static w256_u256_t g_inv_w1[R46_MITM_LINES] __attribute__((aligned(32)));

/* ONE single contiguous 64-word union RAM (ab=6, 2,048 B) for extract_lsbeq_fiber (K_f=2: bank_bit=0 eq17 [0..31], bank_bit=1 eq16 [32..63]) */
static w256_u32_t g_r17_r16_union[64] __attribute__((aligned(32)));
#define g_r17_buf (&g_r17_r16_union[0])
#define g_r16_buf (&g_r17_r16_union[32])

/* Dedicated 256-bit-aligned Phase-1 BitWave DP/DFS logical-word banks (ab=6 ONLY — ZERO r=13/r=12 RCH RAM banks!) */
static w256_u64_t g_ext_reach[64]   __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]   __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64]  __attribute__((aligned(32)));

static u32 g_win_n_g1 = 0u;
static u32 g_rng_h0 = 0u, g_rng_h1 = 0u, g_rng_h2 = 0u, g_rng_h3 = 0u;
static u32 g_rng_h4 = 0u, g_rng_h5 = 0u, g_rng_h6 = 0u, g_rng_h7 = 0u;
static u64 g_rng_c0 = 0ULL, g_rng_c1 = 0ULL, g_rng_c2 = 0ULL, g_rng_c3 = 0ULL;
u8  g_r46_out_m0[128];
u8  g_r46_out_m1[128];
u32 g_r46_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32_1(u32 x) { return (x >> 1u) | (x << 31u); }
ALWAYS_INLINE u32 rl32_1(u32 x) { return (x << 1u) | (x >> 31u); }
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ ((a ^ b) & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

LOCAL_NOINLINE state8_t compress46_reg(state8_t cv, blk16_t blk) {
    u32 w0=blk.w[0],  w1=blk.w[1],  w2=blk.w[2],  w3=blk.w[3];
    u32 w4=blk.w[4],  w5=blk.w[5],  w6=blk.w[6],  w7=blk.w[7];
    u32 w8=blk.w[8],  w9=blk.w[9],  w10=blk.w[10], w11=blk.w[11];
    u32 w12=blk.w[12], w13=blk.w[13], w14=blk.w[14], w15=blk.w[15];
    u32 a=cv.w[0], b=cv.w[1], c=cv.w[2], d=cv.w[3];
    u32 e=cv.w[4], f=cv.w[5], g=cv.w[6], h=cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R46_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45;
    R46_CSTEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R46_CSTEP(SHA256_K_17, w17, w15, w10, w2,  w1);
    R46_CSTEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R46_CSTEP(SHA256_K_19, w19, w17, w12, w4,  w3);
    R46_CSTEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R46_CSTEP(SHA256_K_21, w21, w19, w14, w6,  w5);
    R46_CSTEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R46_CSTEP(SHA256_K_23, w23, w21, w16, w8,  w7);
    R46_CSTEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R46_CSTEP(SHA256_K_25, w25, w23, w18, w10, w9);
    R46_CSTEP(SHA256_K_26, w26, w24, w19, w11, w10); R46_CSTEP(SHA256_K_27, w27, w25, w20, w12, w11);
    R46_CSTEP(SHA256_K_28, w28, w26, w21, w13, w12); R46_CSTEP(SHA256_K_29, w29, w27, w22, w14, w13);
    R46_CSTEP(SHA256_K_30, w30, w28, w23, w15, w14); R46_CSTEP(SHA256_K_31, w31, w29, w24, w16, w15);
    R46_CSTEP(SHA256_K_32, w32, w30, w25, w17, w16); R46_CSTEP(SHA256_K_33, w33, w31, w26, w18, w17);
    R46_CSTEP(SHA256_K_34, w34, w32, w27, w19, w18); R46_CSTEP(SHA256_K_35, w35, w33, w28, w20, w19);
    R46_CSTEP(SHA256_K_36, w36, w34, w29, w21, w20); R46_CSTEP(SHA256_K_37, w37, w35, w30, w22, w21);
    R46_CSTEP(SHA256_K_38, w38, w36, w31, w23, w22); R46_CSTEP(SHA256_K_39, w39, w37, w32, w24, w23);
    R46_CSTEP(SHA256_K_40, w40, w38, w33, w25, w24); R46_CSTEP(SHA256_K_41, w41, w39, w34, w26, w25);
    R46_CSTEP(SHA256_K_42, w42, w40, w35, w27, w26); R46_CSTEP(SHA256_K_43, w43, w41, w36, w28, w27);
    R46_CSTEP(SHA256_K_44, w44, w42, w37, w29, w28); R46_CSTEP(SHA256_K_45, w45, w43, w38, w30, w29);
#undef R46_CSTEP
    state8_t out;
    out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
    out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
    return out;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* Exhibited, fully gate-counted 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG (ZERO external oracle, ZERO local arrays, ZERO .rodata!)
 * Keyed by 256-bit runtime caller seed (Block-0 midstate g_rng_h0..h7 initialized once in sha256_ctr_init),
 * 32-bit domain tag dom, and full 256-bit monotonic counter (g_rng_c0..c3, period 2^256 >> 2^213 draws, ZERO counter wrap-around!). */
ALWAYS_INLINE state8_t compress64_block(state8_t cv,
    u32 w0, u32 w1, u32 w2,  u32 w3,  u32 w4,  u32 w5,  u32 w6,  u32 w7,
    u32 w8, u32 w9, u32 w10, u32 w11, u32 w12, u32 w13, u32 w14, u32 w15) {
    u32 a = cv.w[0], b = cv.w[1], c = cv.w[2], d = cv.w[3];
    u32 e = cv.w[4], f = cv.w[5], g = cv.w[6], h = cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R64_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    R64_STEP(SHA256_K_16, w0,  w14, w9,  w1,  w0);  R64_STEP(SHA256_K_17, w1,  w15, w10, w2,  w1);
    R64_STEP(SHA256_K_18, w2,  w0,  w11, w3,  w2);  R64_STEP(SHA256_K_19, w3,  w1,  w12, w4,  w3);
    R64_STEP(SHA256_K_20, w4,  w2,  w13, w5,  w4);  R64_STEP(SHA256_K_21, w5,  w3,  w14, w6,  w5);
    R64_STEP(SHA256_K_22, w6,  w4,  w15, w7,  w6);  R64_STEP(SHA256_K_23, w7,  w5,  w0,  w8,  w7);
    R64_STEP(SHA256_K_24, w8,  w6,  w1,  w9,  w8);  R64_STEP(SHA256_K_25, w9,  w7,  w2,  w10, w9);
    R64_STEP(SHA256_K_26, w10, w8,  w3,  w11, w10); R64_STEP(SHA256_K_27, w11, w9,  w4,  w12, w11);
    R64_STEP(SHA256_K_28, w12, w10, w5,  w13, w12); R64_STEP(SHA256_K_29, w13, w11, w6,  w14, w13);
    R64_STEP(SHA256_K_30, w14, w12, w7,  w15, w14); R64_STEP(SHA256_K_31, w15, w13, w8,  w0,  w15);
    R64_STEP(SHA256_K_32, w0,  w14, w9,  w1,  w0);  R64_STEP(SHA256_K_33, w1,  w15, w10, w2,  w1);
    R64_STEP(SHA256_K_34, w2,  w0,  w11, w3,  w2);  R64_STEP(SHA256_K_35, w3,  w1,  w12, w4,  w3);
    R64_STEP(SHA256_K_36, w4,  w2,  w13, w5,  w4);  R64_STEP(SHA256_K_37, w5,  w3,  w14, w6,  w5);
    R64_STEP(SHA256_K_38, w6,  w4,  w15, w7,  w6);  R64_STEP(SHA256_K_39, w7,  w5,  w0,  w8,  w7);
    R64_STEP(SHA256_K_40, w8,  w6,  w1,  w9,  w8);  R64_STEP(SHA256_K_41, w9,  w7,  w2,  w10, w9);
    R64_STEP(SHA256_K_42, w10, w8,  w3,  w11, w10); R64_STEP(SHA256_K_43, w11, w9,  w4,  w12, w11);
    R64_STEP(SHA256_K_44, w12, w10, w5,  w13, w12); R64_STEP(SHA256_K_45, w13, w11, w6,  w14, w13);
    R64_STEP(SHA256_K_46, w14, w12, w7,  w15, w14); R64_STEP(SHA256_K_47, w15, w13, w8,  w0,  w15);
    R64_STEP(SHA256_K_48, w0,  w14, w9,  w1,  w0);  R64_STEP(SHA256_K_49, w1,  w15, w10, w2,  w1);
    R64_STEP(SHA256_K_50, w2,  w0,  w11, w3,  w2);  R64_STEP(SHA256_K_51, w3,  w1,  w12, w4,  w3);
    R64_STEP(SHA256_K_52, w4,  w2,  w13, w5,  w4);  R64_STEP(SHA256_K_53, w5,  w3,  w14, w6,  w5);
    R64_STEP(SHA256_K_54, w6,  w4,  w15, w7,  w6);  R64_STEP(SHA256_K_55, w7,  w5,  w0,  w8,  w7);
    R64_STEP(SHA256_K_56, w8,  w6,  w1,  w9,  w8);  R64_STEP(SHA256_K_57, w9,  w7,  w2,  w10, w9);
    R64_STEP(SHA256_K_58, w10, w8,  w3,  w11, w10); R64_STEP(SHA256_K_59, w11, w9,  w4,  w12, w11);
    R64_STEP(SHA256_K_60, w12, w10, w5,  w13, w12); R64_STEP(SHA256_K_61, w13, w11, w6,  w14, w13);
    R64_STEP(SHA256_K_62, w14, w12, w7,  w15, w14); R64_STEP(SHA256_K_63, w15, w13, w8,  w0,  w15);
#undef R64_STEP
    state8_t out;
    out.w[0] = cv.w[0] + a; out.w[1] = cv.w[1] + b; out.w[2] = cv.w[2] + c; out.w[3] = cv.w[3] + d;
    out.w[4] = cv.w[4] + e; out.w[5] = cv.w[5] + f; out.w[6] = cv.w[6] + g; out.w[7] = cv.w[7] + h;
    return out;
}

LOCAL_NOINLINE void sha256_ctr_init(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    state8_t iv = {{ SHA256_IV_0, SHA256_IV_1, SHA256_IV_2, SHA256_IV_3,
                       SHA256_IV_4, SHA256_IV_5, SHA256_IV_6, SHA256_IV_7 }};
    state8_t st = compress64_block(iv,
        (u32)(seed0), (u32)(seed0 >> 32u), (u32)(seed1), (u32)(seed1 >> 32u),
        (u32)(seed2), (u32)(seed2 >> 32u), (u32)(seed3), (u32)(seed3 >> 32u),
        0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u);
    g_rng_h0 = st.w[0]; g_rng_h1 = st.w[1]; g_rng_h2 = st.w[2]; g_rng_h3 = st.w[3];
    g_rng_h4 = st.w[4]; g_rng_h5 = st.w[5]; g_rng_h6 = st.w[6]; g_rng_h7 = st.w[7];
    g_rng_c0 = 0ULL; g_rng_c1 = 0ULL; g_rng_c2 = 0ULL; g_rng_c3 = 0ULL;
}

LOCAL_NOINLINE u256_t sha256_ctr256(u32 dom) {
    g_rng_c0++;
    if (g_rng_c0 == 0ULL) {
        g_rng_c1++;
        if (g_rng_c1 == 0ULL) {
            g_rng_c2++;
            if (g_rng_c2 == 0ULL) g_rng_c3++;
        }
    }
    state8_t cv = {{ g_rng_h0, g_rng_h1, g_rng_h2, g_rng_h3,
                       g_rng_h4, g_rng_h5, g_rng_h6, g_rng_h7 }};
    state8_t st = compress64_block(cv, dom,
        (u32)(g_rng_c0), (u32)(g_rng_c0 >> 32u),
        (u32)(g_rng_c1), (u32)(g_rng_c1 >> 32u),
        (u32)(g_rng_c2), (u32)(g_rng_c2 >> 32u),
        (u32)(g_rng_c3), (u32)(g_rng_c3 >> 32u),
        0x80000000u, 0u, 0u, 0u, 0u, 0u, 800u);
    u256_t out;
    out.w0 = (u64)st.w[0] | ((u64)st.w[1] << 32u);
    out.w1 = (u64)st.w[2] | ((u64)st.w[3] << 32u);
    out.w2 = (u64)st.w[4] | ((u64)st.w[5] << 32u);
    out.w3 = (u64)st.w[6] | ((u64)st.w[7] << 32u);
    return out;
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: 16x64-HOISTED DUAL-COSET {0x1b, 0x31} TOP-6-BIT ER19 BS64 STAGE-0
 *   + DUAL-COSET pfx5_dual (dim=6 F_20_joint) + ZERO-ROM F_18_8 GRAY WALK +
 *   PURE-U32 BITWAVE (eq17, eq16 on ab=6 union RAM) + FIXED W[15]/W[14] +
 *   EXACT ZERO-RAM FULL-2^32 find_rch_exact (r=13, r=12) + ZERO-STATE-EQ W[11] find_f11_wit
 * ========================================================================================== */
typedef struct {
    u32 cEL16, cER16, cAL12, cAR12;
    u32 EL15_cL, EL15_cR, ne18L, ne18R;
    u32 T1_15_cL, T1_15_cR, a1413xL, a1413xR;
    u32 AL13, AR13, EL17, ER17, rhs19;
} r46v2_outer_t;

typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct {
    u32 a1_mb, a1_mx, a2_mb, a2_mx;
    u32 e1_cb, e1_ce, e2_cb, e2_ce;
    u32 ca1, ca2, ce1, ce2, rhs;
    u64 cur;
} bw_stream_t;

typedef struct { u32 ok, w; } root1_t;

ALWAYS_INLINE u32 r46_eval_eq19(const r46v2_outer_t *o, u32 w20) {
    u32 EL16 = o->cEL16 - w20, ER16 = o->cER16 - w20;
    u32 AL12 = o->cAL12 - w20, AR12 = o->cAR12 - w20;
    u32 EL15 = o->EL15_cL - (o->ne18L & EL16), ER15 = o->EL15_cR - (o->ne18R & ER16);
    u32 T1_15_L = o->T1_15_cL - (o->a1413xL & AL12), T1_15_R = o->T1_15_cR - (o->a1413xR & AR12);
    u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
    return (MAJ(o->AR13, AR12, AR11) - MAJ(o->AL13, AL12, AL11))
         - (CH(o->ER17, ER16, ER15) - CH(o->EL17, EL16, EL15)) - o->rhs19;
}

typedef struct {
    u64 ne21L[6], ne21R[6], cEL18[6], cER18[6];
    u64 EL20[6],  ER20[6],  cEL17[6], cER17[6];
    u64 T1_19L[3], T1_19R[3];
    u64 AL18[3],  AR18[3],  s0a17L[3], s0a17R[3];
    u64 m18xL[3], m18aL[3], m18xR[3],  m18aR[3];
    u64 AL17[3],  AR17[3],  s0a16L[3], s0a16R[3];
    u64 AL16[3],  AR16[3];
} r46v2_d1a_hoist_t;

typedef struct {
    u32 EL19_0, ER19_0, EL18_0, ER18_0, EL17_0, ER17_0;
    u32 AL15_0, AR15_0, T1_18_L0, T1_18_R0, AL14_0, AR14_0, T1_17_L0, T1_17_R0, AL13_0, AR13_0;
    u32 AL18, AR18, AL17, AR17, AL16, AR16;
    u32 T1_20_L, T1_20_R, T1_19_L, T1_19_R, cEL18_b, cER18_b, cEL17_b, cER17_b;
    u32 ne21L, ne21R, s0_al17, s0_ar17, s0_al16, s0_ar16;
    u32 ch17L_0, ch17R_0, mj18L_0, mj18R_0, s18L_0, s18R_0, mj17L_0, mj17R_0, s17L_0, s17R_0;
} r46v2_lo26_t;

typedef struct { u64 m1b, m31; } bs64_dual_t;

#define R46P_FA(A,B,C,S,CO) do{u64 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
#define R46P_HA(A,B,S,CO) do{u64 _a=(A),_b=(B);(S)=_a^_b;(CO)=_a&_b;}while(0)
#define R46P_B(X,M) ((((X)&(M))!=0u)?~0ULL:0ULL)
#define R46P_X(X,M,V) ((((X)&(M))!=0u)?~(V):(V))
/* Straight-line unrolled (loop_depth=0, branchless, K_f=1, 0 pointer args, 0 RAM, 0 .rodata)
 * 64-lane Dual-Coset {0x1b, 0x31} Top-6-Bit ER19 eq19[0..6]==0 BS64 filter over all 64 F_20_joint words. */
LOCAL_NOINLINE bs64_dual_t r46v2_p1_u4_top6_eq19_bs64(r46v2_d1a_hoist_t h, r46v2_lo26_t s) {
  const u32 KW19L=SHA256_K_19+R46_W19_PIN, KW19R=SHA256_K_19+(R46_W19_PIN+R46_DW19), K20R=SHA256_K_20+R46_DW20;
  const u64 L0=0xaaaaaaaaaaaaaaaaULL,L1=0xccccccccccccccccULL,L2=0xf0f0f0f0f0f0f0f0ULL,L3=0xff00ff00ff00ff00ULL,L4=0xffff0000ffff0000ULL,L5=0xffffffff00000000ULL;
  u64 e19b_0=R46P_B(s.EL19_0,0x4000000u),e19b_1=R46P_B(s.EL19_0,0x8000000u),e19b_2=R46P_B(s.EL19_0,0x10000000u),e19b_3=R46P_B(s.EL19_0,0x20000000u),e19b_4=R46P_B(s.EL19_0,0x40000000u),e19b_5=R46P_B(s.EL19_0,0x80000000u);
  u64 EL19t_0,EL19t_1,EL19t_2,EL19t_3,EL19t_4,EL19t_5,EL19t__c; R46P_HA(e19b_0,L0,EL19t_0,EL19t__c); R46P_FA(e19b_1,L1,EL19t__c,EL19t_1,EL19t__c); R46P_FA(e19b_2,L2,EL19t__c,EL19t_2,EL19t__c); R46P_FA(e19b_3,L3,EL19t__c,EL19t_3,EL19t__c); R46P_FA(e19b_4,L4,EL19t__c,EL19t_4,EL19t__c); EL19t_5=e19b_5^L5^EL19t__c;
    u64 mEL19_0 = h.ne21L[0] & EL19t_0, mER19_0 = h.ne21R[0] & L0;
    u64 mEL19_1 = h.ne21L[1] & EL19t_1, mER19_1 = h.ne21R[1] & L1;
    u64 mEL19_2 = h.ne21L[2] & EL19t_2, mER19_2 = h.ne21R[2] & L2;
    u64 mEL19_3 = h.ne21L[3] & EL19t_3, mER19_3 = h.ne21R[3] & L3;
    u64 mEL19_4 = h.ne21L[4] & EL19t_4, mER19_4 = h.ne21R[4] & L4;
    u64 mEL19_5 = h.ne21L[5] & EL19t_5, mER19_5 = h.ne21R[5] & L5;
  u64 EL18t_0,EL18t_1,EL18t_2,EL18t_3,EL18t_4,EL18t_5,EL18t__c=((s.cEL18_b & 0x03FFFFFFu) < ((s.ne21L & s.EL19_0) & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.cEL18[0],~(mEL19_0),EL18t__c,EL18t_0,EL18t__c); R46P_FA(h.cEL18[1],~(mEL19_1),EL18t__c,EL18t_1,EL18t__c); R46P_FA(h.cEL18[2],~(mEL19_2),EL18t__c,EL18t_2,EL18t__c); R46P_FA(h.cEL18[3],~(mEL19_3),EL18t__c,EL18t_3,EL18t__c); R46P_FA(h.cEL18[4],~(mEL19_4),EL18t__c,EL18t_4,EL18t__c); EL18t_5=h.cEL18[5]^(~(mEL19_5))^EL18t__c;
  u64 ER18t_0,ER18t_1,ER18t_2,ER18t_3,ER18t_4,ER18t_5,ER18t__c=((s.cER18_b & 0x03FFFFFFu) < ((s.ne21R & s.ER19_0) & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.cER18[0],~(mER19_0),ER18t__c,ER18t_0,ER18t__c); R46P_FA(h.cER18[1],~(mER19_1),ER18t__c,ER18t_1,ER18t__c); R46P_FA(h.cER18[2],~(mER19_2),ER18t__c,ER18t_2,ER18t__c); R46P_FA(h.cER18[3],~(mER19_3),ER18t__c,ER18t_3,ER18t__c); R46P_FA(h.cER18[4],~(mER19_4),ER18t__c,ER18t_4,ER18t__c); ER18t_5=h.cER18[5]^(~(mER19_5))^ER18t__c;
    u64 ch17L_0 = (h.EL20[0] & EL19t_0) | ((~h.EL20[0]) & EL18t_0);
    u64 ch17R_0 = (h.ER20[0] & L0) | ((~h.ER20[0]) & ER18t_0);
    u64 ch17L_1 = (h.EL20[1] & EL19t_1) | ((~h.EL20[1]) & EL18t_1);
    u64 ch17R_1 = (h.ER20[1] & L1) | ((~h.ER20[1]) & ER18t_1);
    u64 ch17L_2 = (h.EL20[2] & EL19t_2) | ((~h.EL20[2]) & EL18t_2);
    u64 ch17R_2 = (h.ER20[2] & L2) | ((~h.ER20[2]) & ER18t_2);
    u64 ch17L_3 = (h.EL20[3] & EL19t_3) | ((~h.EL20[3]) & EL18t_3);
    u64 ch17R_3 = (h.ER20[3] & L3) | ((~h.ER20[3]) & ER18t_3);
    u64 ch17L_4 = (h.EL20[4] & EL19t_4) | ((~h.EL20[4]) & EL18t_4);
    u64 ch17R_4 = (h.ER20[4] & L4) | ((~h.ER20[4]) & ER18t_4);
    u64 ch17L_5 = (h.EL20[5] & EL19t_5) | ((~h.EL20[5]) & EL18t_5);
    u64 ch17R_5 = (h.ER20[5] & L5) | ((~h.ER20[5]) & ER18t_5);
  u64 EL17t_0,EL17t_1,EL17t_2,EL17t_3,EL17t_4,EL17t_5,EL17t__c=((s.cEL17_b & 0x03FFFFFFu) < (s.ch17L_0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.cEL17[0],~(ch17L_0),EL17t__c,EL17t_0,EL17t__c); R46P_FA(h.cEL17[1],~(ch17L_1),EL17t__c,EL17t_1,EL17t__c); R46P_FA(h.cEL17[2],~(ch17L_2),EL17t__c,EL17t_2,EL17t__c); R46P_FA(h.cEL17[3],~(ch17L_3),EL17t__c,EL17t_3,EL17t__c); R46P_FA(h.cEL17[4],~(ch17L_4),EL17t__c,EL17t_4,EL17t__c); EL17t_5=h.cEL17[5]^(~(ch17L_5))^EL17t__c;
  u64 ER17t_0,ER17t_1,ER17t_2,ER17t_3,ER17t_4,ER17t_5,ER17t__c=((s.cER17_b & 0x03FFFFFFu) < (s.ch17R_0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.cER17[0],~(ch17R_0),ER17t__c,ER17t_0,ER17t__c); R46P_FA(h.cER17[1],~(ch17R_1),ER17t__c,ER17t_1,ER17t__c); R46P_FA(h.cER17[2],~(ch17R_2),ER17t__c,ER17t_2,ER17t__c); R46P_FA(h.cER17[3],~(ch17R_3),ER17t__c,ER17t_3,ER17t__c); R46P_FA(h.cER17[4],~(ch17R_4),ER17t__c,ER17t_4,ER17t__c); ER17t_5=h.cER17[5]^(~(ch17R_5))^ER17t__c;
  u64 AL15t_0,AL15t_1,AL15t_2,AL15t__c=((s.EL19_0 & 0x03FFFFFFu) < (s.T1_19_L & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(EL19t_0,~(h.T1_19L[0]),AL15t__c,AL15t_0,AL15t__c); R46P_FA(EL19t_1,~(h.T1_19L[1]),AL15t__c,AL15t_1,AL15t__c); AL15t_2=EL19t_2^(~(h.T1_19L[2]))^AL15t__c;
  u64 AR15t_0,AR15t_1,AR15t_2,AR15t__c=((s.ER19_0 & 0x03FFFFFFu) < (s.T1_19_R & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(L0,~(h.T1_19R[0]),AR15t__c,AR15t_0,AR15t__c); R46P_FA(L1,~(h.T1_19R[1]),AR15t__c,AR15t_1,AR15t__c); AR15t_2=L2^(~(h.T1_19R[2]))^AR15t__c;
    u64 mj18L_0 = h.m18aL[0] ^ (h.m18xL[0] & AL15t_0);
    u64 mj18R_0 = h.m18aR[0] ^ (h.m18xR[0] & AR15t_0);
    u64 mj18L_1 = h.m18aL[1] ^ (h.m18xL[1] & AL15t_1);
    u64 mj18R_1 = h.m18aR[1] ^ (h.m18xR[1] & AR15t_1);
    u64 mj18L_2 = h.m18aL[2] ^ (h.m18xL[2] & AL15t_2);
    u64 mj18R_2 = h.m18aR[2] ^ (h.m18xR[2] & AR15t_2);
  u64 s18Lt_0,s18Lt_1,s18Lt_2,s18Lt__c=(((((s.s0_al17 & 0x03FFFFFFu) + (s.mj18L_0 & 0x03FFFFFFu)) >> 26u) & 1u) != 0u)?~0ULL:0ULL; R46P_FA(h.s0a17L[0],mj18L_0,s18Lt__c,s18Lt_0,s18Lt__c); R46P_FA(h.s0a17L[1],mj18L_1,s18Lt__c,s18Lt_1,s18Lt__c); s18Lt_2=h.s0a17L[2]^mj18L_2^s18Lt__c;
  u64 s18Rt_0,s18Rt_1,s18Rt_2,s18Rt__c=(((((s.s0_ar17 & 0x03FFFFFFu) + (s.mj18R_0 & 0x03FFFFFFu)) >> 26u) & 1u) != 0u)?~0ULL:0ULL; R46P_FA(h.s0a17R[0],mj18R_0,s18Rt__c,s18Rt_0,s18Rt__c); R46P_FA(h.s0a17R[1],mj18R_1,s18Rt__c,s18Rt_1,s18Rt__c); s18Rt_2=h.s0a17R[2]^mj18R_2^s18Rt__c;
  u64 T18Lt_0,T18Lt_1,T18Lt_2,T18Lt__c=((s.AL18 & 0x03FFFFFFu) < (s.s18L_0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.AL18[0],~(s18Lt_0),T18Lt__c,T18Lt_0,T18Lt__c); R46P_FA(h.AL18[1],~(s18Lt_1),T18Lt__c,T18Lt_1,T18Lt__c); T18Lt_2=h.AL18[2]^(~(s18Lt_2))^T18Lt__c;
  u64 T18Rt_0,T18Rt_1,T18Rt_2,T18Rt__c=((s.AR18 & 0x03FFFFFFu) < (s.s18R_0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.AR18[0],~(s18Rt_0),T18Rt__c,T18Rt_0,T18Rt__c); R46P_FA(h.AR18[1],~(s18Rt_1),T18Rt__c,T18Rt_1,T18Rt__c); T18Rt_2=h.AR18[2]^(~(s18Rt_2))^T18Rt__c;
  u64 AL14t_0,AL14t_1,AL14t_2,AL14t__c=((s.EL18_0 & 0x03FFFFFFu) < (s.T1_18_L0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(EL18t_0,~(T18Lt_0),AL14t__c,AL14t_0,AL14t__c); R46P_FA(EL18t_1,~(T18Lt_1),AL14t__c,AL14t_1,AL14t__c); AL14t_2=EL18t_2^(~(T18Lt_2))^AL14t__c;
  u64 AR14t_0,AR14t_1,AR14t_2,AR14t__c=((s.ER18_0 & 0x03FFFFFFu) < (s.T1_18_R0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(ER18t_0,~(T18Rt_0),AR14t__c,AR14t_0,AR14t__c); R46P_FA(ER18t_1,~(T18Rt_1),AR14t__c,AR14t_1,AR14t__c); AR14t_2=ER18t_2^(~(T18Rt_2))^AR14t__c;
    u64 mj17L_0 = (AL15t_0 & AL14t_0) | (h.AL16[0] & (AL15t_0 ^ AL14t_0));
    u64 mj17R_0 = (AR15t_0 & AR14t_0) | (h.AR16[0] & (AR15t_0 ^ AR14t_0));
    u64 mj17L_1 = (AL15t_1 & AL14t_1) | (h.AL16[1] & (AL15t_1 ^ AL14t_1));
    u64 mj17R_1 = (AR15t_1 & AR14t_1) | (h.AR16[1] & (AR15t_1 ^ AR14t_1));
    u64 mj17L_2 = (AL15t_2 & AL14t_2) | (h.AL16[2] & (AL15t_2 ^ AL14t_2));
    u64 mj17R_2 = (AR15t_2 & AR14t_2) | (h.AR16[2] & (AR15t_2 ^ AR14t_2));
  u64 s17Lt_0,s17Lt_1,s17Lt_2,s17Lt__c=(((((s.s0_al16 & 0x03FFFFFFu) + (s.mj17L_0 & 0x03FFFFFFu)) >> 26u) & 1u) != 0u)?~0ULL:0ULL; R46P_FA(h.s0a16L[0],mj17L_0,s17Lt__c,s17Lt_0,s17Lt__c); R46P_FA(h.s0a16L[1],mj17L_1,s17Lt__c,s17Lt_1,s17Lt__c); s17Lt_2=h.s0a16L[2]^mj17L_2^s17Lt__c;
  u64 s17Rt_0,s17Rt_1,s17Rt_2,s17Rt__c=(((((s.s0_ar16 & 0x03FFFFFFu) + (s.mj17R_0 & 0x03FFFFFFu)) >> 26u) & 1u) != 0u)?~0ULL:0ULL; R46P_FA(h.s0a16R[0],mj17R_0,s17Rt__c,s17Rt_0,s17Rt__c); R46P_FA(h.s0a16R[1],mj17R_1,s17Rt__c,s17Rt_1,s17Rt__c); s17Rt_2=h.s0a16R[2]^mj17R_2^s17Rt__c;
  u64 T17Lt_0,T17Lt_1,T17Lt_2,T17Lt__c=((s.AL17 & 0x03FFFFFFu) < (s.s17L_0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.AL17[0],~(s17Lt_0),T17Lt__c,T17Lt_0,T17Lt__c); R46P_FA(h.AL17[1],~(s17Lt_1),T17Lt__c,T17Lt_1,T17Lt__c); T17Lt_2=h.AL17[2]^(~(s17Lt_2))^T17Lt__c;
  u64 T17Rt_0,T17Rt_1,T17Rt_2,T17Rt__c=((s.AR17 & 0x03FFFFFFu) < (s.s17R_0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(h.AR17[0],~(s17Rt_0),T17Rt__c,T17Rt_0,T17Rt__c); R46P_FA(h.AR17[1],~(s17Rt_1),T17Rt__c,T17Rt_1,T17Rt__c); T17Rt_2=h.AR17[2]^(~(s17Rt_2))^T17Rt__c;
  u64 AL13t_0,AL13t_1,AL13t_2,AL13t__c=((s.EL17_0 & 0x03FFFFFFu) < (s.T1_17_L0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(EL17t_0,~(T17Lt_0),AL13t__c,AL13t_0,AL13t__c); R46P_FA(EL17t_1,~(T17Lt_1),AL13t__c,AL13t_1,AL13t__c); AL13t_2=EL17t_2^(~(T17Lt_2))^AL13t__c;
  u64 AR13t_0,AR13t_1,AR13t_2,AR13t__c=((s.ER17_0 & 0x03FFFFFFu) < (s.T1_17_R0 & 0x03FFFFFFu))?0ULL:~0ULL; R46P_FA(ER17t_0,~(T17Rt_0),AR13t__c,AR13t_0,AR13t__c); R46P_FA(ER17t_1,~(T17Rt_1),AR13t__c,AR13t_1,AR13t__c); AR13t_2=ER17t_2^(~(T17Rt_2))^AR13t__c;
    u32 cEL16_base = s.T1_20_L - CH(s.EL19_0, s.EL18_0, s.EL17_0) - SHA256_K_20;
    u32 cER16_base = s.T1_20_R - CH(s.ER19_0, s.ER18_0, s.ER17_0) - K20R;
    u32 s1_e19_lo = S1(s.EL19_0 & 0x03FFFFFFu), s1_r19_lo = S1(s.ER19_0 & 0x03FFFFFFu);
    u32 s1_e18_lo = S1(s.EL18_0 & 0x03FFFFFFu), s1_r18_lo = S1(s.ER18_0 & 0x03FFFFFFu);
    u32 s1_e17_lo = S1(s.EL17_0 & 0x03FFFFFFu), s1_r17_lo = S1(s.ER17_0 & 0x03FFFFFFu);
    u32 s0_a15_lo = S0(s.AL15_0 & 0x03FFFFFFu), s0_r15_lo = S0(s.AR15_0 & 0x03FFFFFFu);
    u32 s0_a14_lo = S0(s.AL14_0 & 0x03FFFFFFu), s0_r14_lo = S0(s.AR14_0 & 0x03FFFFFFu);
    u32 s0_a13_lo = S0(s.AL13_0 & 0x03FFFFFFu), s0_r13_lo = S0(s.AR13_0 & 0x03FFFFFFu);
    u32 K_rhs = R46_DW10 + R46_DW18 + (s.T1_18_L0 - s.T1_18_R0) + (s.AR14_0 - s.AL14_0);
  u64 s1e19L_0=R46P_X(s1_e19_lo,0x2u,EL19t_0),s1e19R_0=R46P_X(s1_r19_lo,0x2u,L0),s1e18L_0=R46P_X(s1_e18_lo,0x2u,EL18t_0),s1e18R_0=R46P_X(s1_r18_lo,0x2u,ER18t_0),s1eL_0=R46P_X(s1_e17_lo,0x2u,EL17t_0),s1eR_0=R46P_X(s1_r17_lo,0x2u,ER17t_0),nkr_0=R46P_B(~K_rhs,0x2u),s0aR_0=R46P_B(s0_r13_lo,0x2u),s0aL_0=R46P_B(s0_a13_lo,0x2u);
  u64 sh_s0_0,sh_k0_0,sh_s_0,sh_k1_0; R46P_FA(s1eL_0,s0aR_0,~s1eR_0,sh_s0_0,sh_k0_0); R46P_FA(sh_s0_0,~s0aL_0,nkr_0,sh_s_0,sh_k1_0);
  u64 s1e19L_1=R46P_X(s1_e19_lo,0x4u,EL19t_1),s1e19R_1=R46P_X(s1_r19_lo,0x4u,L1),s1e18L_1=R46P_X(s1_e18_lo,0x4u,EL18t_1),s1e18R_1=R46P_X(s1_r18_lo,0x4u,ER18t_1),s1eL_1=R46P_X(s1_e17_lo,0x4u,EL17t_1),s1eR_1=R46P_X(s1_r17_lo,0x4u,ER17t_1),nkr_1=R46P_B(~K_rhs,0x4u),s0aR_1=R46P_B(s0_r13_lo,0x4u),s0aL_1=R46P_B(s0_a13_lo,0x4u);
  u64 sh_s0_1,sh_k0_1,sh_s_1,sh_k1_1; R46P_FA(s1eL_1,s0aR_1,~s1eR_1,sh_s0_1,sh_k0_1); R46P_FA(sh_s0_1,~s0aL_1,nkr_1,sh_s_1,sh_k1_1);
  u64 s1e19L_2=R46P_X(s1_e19_lo,0x8u,EL19t_2),s1e19R_2=R46P_X(s1_r19_lo,0x8u,L2),s1e18L_2=R46P_X(s1_e18_lo,0x8u,EL18t_2),s1e18R_2=R46P_X(s1_r18_lo,0x8u,ER18t_2),s1eL_2=R46P_X(s1_e17_lo,0x8u,EL17t_2),s1eR_2=R46P_X(s1_r17_lo,0x8u,ER17t_2),nkr_2=R46P_B(~K_rhs,0x8u),s0aR_2=R46P_B(s0_r13_lo,0x8u),s0aL_2=R46P_B(s0_a13_lo,0x8u);
  u64 sh_s0_2,sh_k0_2,sh_s_2,sh_k1_2; R46P_FA(s1eL_2,s0aR_2,~s1eR_2,sh_s0_2,sh_k0_2); R46P_FA(sh_s0_2,~s0aL_2,nkr_2,sh_s_2,sh_k1_2);
  u64 s1e19L_3=R46P_X(s1_e19_lo,0x10u,EL19t_3),s1e19R_3=R46P_X(s1_r19_lo,0x10u,L3),s1e18L_3=R46P_X(s1_e18_lo,0x10u,EL18t_3),s1e18R_3=R46P_X(s1_r18_lo,0x10u,ER18t_3),s1eL_3=R46P_X(s1_e17_lo,0x10u,EL17t_3),s1eR_3=R46P_X(s1_r17_lo,0x10u,ER17t_3),nkr_3=R46P_B(~K_rhs,0x10u),s0aR_3=R46P_X(s0_r13_lo,0x10u,AR13t_0),s0aL_3=R46P_X(s0_a13_lo,0x10u,AL13t_0);
  u64 sh_s0_3,sh_k0_3,sh_s_3,sh_k1_3; R46P_FA(s1eL_3,s0aR_3,~s1eR_3,sh_s0_3,sh_k0_3); R46P_FA(sh_s0_3,~s0aL_3,nkr_3,sh_s_3,sh_k1_3);
  u64 s1e19L_4=R46P_X(s1_e19_lo,0x20u,EL19t_4),s1e19R_4=R46P_X(s1_r19_lo,0x20u,L4),s1e18L_4=R46P_X(s1_e18_lo,0x20u,EL18t_4),s1e18R_4=R46P_X(s1_r18_lo,0x20u,ER18t_4),s1eL_4=R46P_X(s1_e17_lo,0x20u,EL17t_4),s1eR_4=R46P_X(s1_r17_lo,0x20u,ER17t_4),nkr_4=R46P_B(~K_rhs,0x20u),s0aR_4=R46P_X(s0_r13_lo,0x20u,AR13t_1),s0aL_4=R46P_X(s0_a13_lo,0x20u,AL13t_1);
  u64 sh_s0_4,sh_k0_4,sh_s_4,sh_k1_4; R46P_FA(s1eL_4,s0aR_4,~s1eR_4,sh_s0_4,sh_k0_4); R46P_FA(sh_s0_4,~s0aL_4,nkr_4,sh_s_4,sh_k1_4);
  u64 s1e19L_5=R46P_X(s1_e19_lo,0x40u,EL19t_5),s1e19R_5=R46P_X(s1_r19_lo,0x40u,L5),s1e18L_5=R46P_X(s1_e18_lo,0x40u,EL18t_5),s1e18R_5=R46P_X(s1_r18_lo,0x40u,ER18t_5),s1eL_5=R46P_X(s1_e17_lo,0x40u,EL17t_5),s1eR_5=R46P_X(s1_r17_lo,0x40u,ER17t_5),nkr_5=R46P_B(~K_rhs,0x40u),s0aR_5=R46P_X(s0_r13_lo,0x40u,AR13t_2),s0aL_5=R46P_X(s0_a13_lo,0x40u,AL13t_2);
  u64 sh_s_5=s1eL_5^s0aR_5^(~s1eR_5)^(~s0aL_5)^nkr_5;
    u32 mj16L = MAJ(s.AL15_0, s.AL14_0, s.AL13_0), mj16R = MAJ(s.AR15_0, s.AR14_0, s.AR13_0);
    u32 sum16L_lo4 = (s0_a15_lo & 0xFu) + (mj16L & 0xFu), sum16R_lo4 = (s0_r15_lo & 0xFu) + (mj16R & 0xFu);
    u32 t16L_lo4 = (s.AL16 - sum16L_lo4) & 0xFu, t16R_lo4 = (s.AR16 - sum16R_lo4) & 0xFu;
  u64 T16L_0=R46P_B(t16L_lo4,0x2u), T16R_0=R46P_B(t16R_lo4,0x2u);
  u64 T16L_1=R46P_B(t16L_lo4,0x4u), T16R_1=R46P_B(t16R_lo4,0x4u);
  u64 T16L_2=R46P_B(t16L_lo4,0x8u), T16R_2=R46P_B(t16R_lo4,0x8u);
    u64 c16L = (((sum16L_lo4 >> 4u) & 1u) != 0u) ? ~0ULL : 0ULL, c16R = (((sum16R_lo4 >> 4u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 b16L = ((s.AL16 & 0xFu) < (sum16L_lo4 & 0xFu)) ? 0ULL : ~0ULL, b16R = ((s.AR16 & 0xFu) < (sum16R_lo4 & 0xFu)) ? 0ULL : ~0ULL;
  u64 s0_15L_0=R46P_X(s0_a15_lo,0x10u,AL15t_0),s0_15R_0=R46P_X(s0_r15_lo,0x10u,AR15t_0),m16L_0=R46P_B(mj16L,0x10u),m16R_0=R46P_B(mj16R,0x10u),a16L_0=R46P_B(s.AL16,0x10u),a16R_0=R46P_B(s.AR16,0x10u);
  u64 sm16L_0,sm16R_0,T16L_3,T16R_3;
  R46P_FA(s0_15L_0,m16L_0,c16L,sm16L_0,c16L); R46P_FA(s0_15R_0,m16R_0,c16R,sm16R_0,c16R); R46P_FA(a16L_0,~sm16L_0,b16L,T16L_3,b16L); R46P_FA(a16R_0,~sm16R_0,b16R,T16R_3,b16R);
  u64 s0_15L_1=R46P_X(s0_a15_lo,0x20u,AL15t_1),s0_15R_1=R46P_X(s0_r15_lo,0x20u,AR15t_1),m16L_1=R46P_B(mj16L,0x20u),m16R_1=R46P_B(mj16R,0x20u),a16L_1=R46P_B(s.AL16,0x20u),a16R_1=R46P_B(s.AR16,0x20u);
  u64 sm16L_1,sm16R_1,T16L_4,T16R_4;
  R46P_FA(s0_15L_1,m16L_1,c16L,sm16L_1,c16L); R46P_FA(s0_15R_1,m16R_1,c16R,sm16R_1,c16R); R46P_FA(a16L_1,~sm16L_1,b16L,T16L_4,b16L); R46P_FA(a16R_1,~sm16R_1,b16R,T16R_4,b16R);
  u64 s0_15L_2=R46P_X(s0_a15_lo,0x40u,AL15t_2),s0_15R_2=R46P_X(s0_r15_lo,0x40u,AR15t_2),m16L_2=R46P_B(mj16L,0x40u),m16R_2=R46P_B(mj16R,0x40u),a16L_2=R46P_B(s.AL16,0x40u),a16R_2=R46P_B(s.AR16,0x40u);
  u64 sm16L_2,sm16R_2,T16L_5,T16R_5;
  sm16L_2=s0_15L_2^m16L_2^c16L; sm16R_2=s0_15R_2^m16R_2^c16R; T16L_5=a16L_2^(~sm16L_2)^b16L; T16R_5=a16R_2^(~sm16R_2)^b16R;
    u32 e15_fixL = s.T1_19_L - (s.EL18_0 & s.EL17_0) - KW19L;
    u32 e15_fixR = s.T1_19_R - (s.ER18_0 & s.ER17_0) - KW19R;
    u32 el15c_b0 = (e15_fixL - (s1_e18_lo & 1u)) & 1u, er15c_b0 = (e15_fixR - (s1_r18_lo & 1u)) & 1u;
  u64 e15cL__a0=R46P_B(e15_fixL,0x2u),e15cL__a1=R46P_B(e15_fixL,0x4u),e15cL__a2=R46P_B(e15_fixL,0x8u),e15cL__a3=R46P_B(e15_fixL,0x10u),e15cL__a4=R46P_B(e15_fixL,0x20u),e15cL__a5=R46P_B(e15_fixL,0x40u);
  u64 e15cL_0,e15cL_1,e15cL_2,e15cL_3,e15cL_4,e15cL_5,e15cL__c=((e15_fixL & 1u) < (s1_e18_lo & 1u))?0ULL:~0ULL; R46P_FA(e15cL__a0,~(s1e18L_0),e15cL__c,e15cL_0,e15cL__c); R46P_FA(e15cL__a1,~(s1e18L_1),e15cL__c,e15cL_1,e15cL__c); R46P_FA(e15cL__a2,~(s1e18L_2),e15cL__c,e15cL_2,e15cL__c); R46P_FA(e15cL__a3,~(s1e18L_3),e15cL__c,e15cL_3,e15cL__c); R46P_FA(e15cL__a4,~(s1e18L_4),e15cL__c,e15cL_4,e15cL__c); e15cL_5=e15cL__a5^(~(s1e18L_5))^e15cL__c;
  u64 e15cR__a0=R46P_B(e15_fixR,0x2u),e15cR__a1=R46P_B(e15_fixR,0x4u),e15cR__a2=R46P_B(e15_fixR,0x8u),e15cR__a3=R46P_B(e15_fixR,0x10u),e15cR__a4=R46P_B(e15_fixR,0x20u),e15cR__a5=R46P_B(e15_fixR,0x40u);
  u64 e15cR_0,e15cR_1,e15cR_2,e15cR_3,e15cR_4,e15cR_5,e15cR__c=((e15_fixR & 1u) < (s1_r18_lo & 1u))?0ULL:~0ULL; R46P_FA(e15cR__a0,~(s1e18R_0),e15cR__c,e15cR_0,e15cR__c); R46P_FA(e15cR__a1,~(s1e18R_1),e15cR__c,e15cR_1,e15cR__c); R46P_FA(e15cR__a2,~(s1e18R_2),e15cR__c,e15cR_2,e15cR__c); R46P_FA(e15cR__a3,~(s1e18R_3),e15cR__c,e15cR_3,e15cR__c); R46P_FA(e15cR__a4,~(s1e18R_4),e15cR__c,e15cR_4,e15cR__c); e15cR_5=e15cR__a5^(~(s1e18R_5))^e15cR__c;
    u32 t15_fixL = s.AL15_0 - (s.AL14_0 & s.AL13_0), t15_fixR = s.AR15_0 - (s.AR14_0 & s.AR13_0);
    u32 t15cL_lo4 = (t15_fixL - (s0_a14_lo & 0xFu)) & 0xFu, t15cR_lo4 = (t15_fixR - (s0_r14_lo & 0xFu)) & 0xFu;
  u64 t15cL_0=R46P_B(t15cL_lo4,0x2u), t15cR_0=R46P_B(t15cR_lo4,0x2u);
  u64 t15cL_1=R46P_B(t15cL_lo4,0x4u), t15cR_1=R46P_B(t15cR_lo4,0x4u);
  u64 t15cL_2=R46P_B(t15cL_lo4,0x8u), t15cR_2=R46P_B(t15cR_lo4,0x8u);
    u64 b15L = ((t15_fixL & 0xFu) < (s0_a14_lo & 0xFu)) ? 0ULL : ~0ULL, b15R = ((t15_fixR & 0xFu) < (s0_r14_lo & 0xFu)) ? 0ULL : ~0ULL;
  u64 s0_14L_0=R46P_X(s0_a14_lo,0x10u,AL14t_0),s0_14R_0=R46P_X(s0_r14_lo,0x10u,AR14t_0),f15L_0=R46P_B(t15_fixL,0x10u),f15R_0=R46P_B(t15_fixR,0x10u);
  u64 t15cL_3,t15cR_3;
  R46P_FA(f15L_0,~s0_14L_0,b15L,t15cL_3,b15L); R46P_FA(f15R_0,~s0_14R_0,b15R,t15cR_3,b15R);
  u64 s0_14L_1=R46P_X(s0_a14_lo,0x20u,AL14t_1),s0_14R_1=R46P_X(s0_r14_lo,0x20u,AR14t_1),f15L_1=R46P_B(t15_fixL,0x20u),f15R_1=R46P_B(t15_fixR,0x20u);
  u64 t15cL_4,t15cR_4;
  R46P_FA(f15L_1,~s0_14L_1,b15L,t15cL_4,b15L); R46P_FA(f15R_1,~s0_14R_1,b15R,t15cR_4,b15R);
  u64 s0_14L_2=R46P_X(s0_a14_lo,0x40u,AL14t_2),s0_14R_2=R46P_X(s0_r14_lo,0x40u,AR14t_2),f15L_2=R46P_B(t15_fixL,0x40u),f15R_2=R46P_B(t15_fixR,0x40u);
  u64 t15cL_5,t15cR_5;
  t15cL_5=f15L_2^(~s0_14L_2)^b15L; t15cR_5=f15R_2^(~s0_14R_2)^b15R;
    u32 ne18L = ~s.EL18_0, ne18R = ~s.ER18_0, ax14L = s.AL14_0 ^ s.AL13_0, ax14R = s.AR14_0 ^ s.AR13_0;
  u64 bne18L_0=R46P_B(ne18L,0x2u),bne18L_1=R46P_B(ne18L,0x4u),bne18L_2=R46P_B(ne18L,0x8u),bne18L_3=R46P_B(ne18L,0x10u),bne18L_4=R46P_B(ne18L,0x20u),bne18L_5=R46P_B(ne18L,0x40u);
  u64 bne18R_0=R46P_B(ne18R,0x2u),bne18R_1=R46P_B(ne18R,0x4u),bne18R_2=R46P_B(ne18R,0x8u),bne18R_3=R46P_B(ne18R,0x10u),bne18R_4=R46P_B(ne18R,0x20u),bne18R_5=R46P_B(ne18R,0x40u);
  u64 bax14L_0=R46P_B(ax14L,0x2u),bax14L_1=R46P_B(ax14L,0x4u),bax14L_2=R46P_B(ax14L,0x8u),bax14L_3=R46P_B(ax14L,0x10u),bax14L_4=R46P_B(ax14L,0x20u),bax14L_5=R46P_B(ax14L,0x40u);
  u64 bax14R_0=R46P_B(ax14R,0x2u),bax14R_1=R46P_B(ax14R,0x4u),bax14R_2=R46P_B(ax14R,0x8u),bax14R_3=R46P_B(ax14R,0x10u),bax14R_4=R46P_B(ax14R,0x20u),bax14R_5=R46P_B(ax14R,0x40u);
  u64 bar13_0=R46P_B(s.AR13_0,0x2u),bar13_1=R46P_B(s.AR13_0,0x4u),bar13_2=R46P_B(s.AR13_0,0x8u),bar13_3=R46P_B(s.AR13_0,0x10u),bar13_4=R46P_B(s.AR13_0,0x20u),bar13_5=R46P_B(s.AR13_0,0x40u);
  u64 bal13_0=R46P_B(s.AL13_0,0x2u),bal13_1=R46P_B(s.AL13_0,0x4u),bal13_2=R46P_B(s.AL13_0,0x8u),bal13_3=R46P_B(s.AL13_0,0x10u),bal13_4=R46P_B(s.AL13_0,0x20u),bal13_5=R46P_B(s.AL13_0,0x40u);
  u64 ber17_0=R46P_B(s.ER17_0,0x2u),ber17_1=R46P_B(s.ER17_0,0x4u),ber17_2=R46P_B(s.ER17_0,0x8u),ber17_3=R46P_B(s.ER17_0,0x10u),ber17_4=R46P_B(s.ER17_0,0x20u),ber17_5=R46P_B(s.ER17_0,0x40u);
  u64 bel17_0=R46P_B(s.EL17_0,0x2u),bel17_1=R46P_B(s.EL17_0,0x4u),bel17_2=R46P_B(s.EL17_0,0x8u),bel17_3=R46P_B(s.EL17_0,0x10u),bel17_4=R46P_B(s.EL17_0,0x20u),bel17_5=R46P_B(s.EL17_0,0x40u);
    u32 t16L_b0 = t16L_lo4 & 1u, t16R_b0 = t16R_lo4 & 1u;
    u32 t15cL_b0 = t15cL_lo4 & 1u, t15cR_b0 = t15cR_lo4 & 1u;
    u32 c1_fL = cEL16_base - 0x1bu, c1_fR = cER16_base - 0x1bu;
    u32 c1_e16L0 = (c1_fL - (s1_e19_lo & 1u)) & 1u, c1_e16R0 = (c1_fR - (s1_r19_lo & 1u)) & 1u;
  u64 c1_E16L__a0=R46P_B(c1_fL,0x2u),c1_E16L__a1=R46P_B(c1_fL,0x4u),c1_E16L__a2=R46P_B(c1_fL,0x8u),c1_E16L__a3=R46P_B(c1_fL,0x10u),c1_E16L__a4=R46P_B(c1_fL,0x20u),c1_E16L__a5=R46P_B(c1_fL,0x40u);
  u64 c1_E16L_0,c1_E16L_1,c1_E16L_2,c1_E16L_3,c1_E16L_4,c1_E16L_5,c1_E16L__c=((c1_fL & 1u) < (s1_e19_lo & 1u))?0ULL:~0ULL; R46P_FA(c1_E16L__a0,~(s1e19L_0),c1_E16L__c,c1_E16L_0,c1_E16L__c); R46P_FA(c1_E16L__a1,~(s1e19L_1),c1_E16L__c,c1_E16L_1,c1_E16L__c); R46P_FA(c1_E16L__a2,~(s1e19L_2),c1_E16L__c,c1_E16L_2,c1_E16L__c); R46P_FA(c1_E16L__a3,~(s1e19L_3),c1_E16L__c,c1_E16L_3,c1_E16L__c); R46P_FA(c1_E16L__a4,~(s1e19L_4),c1_E16L__c,c1_E16L_4,c1_E16L__c); c1_E16L_5=c1_E16L__a5^(~(s1e19L_5))^c1_E16L__c;
  u64 c1_E16R__a0=R46P_B(c1_fR,0x2u),c1_E16R__a1=R46P_B(c1_fR,0x4u),c1_E16R__a2=R46P_B(c1_fR,0x8u),c1_E16R__a3=R46P_B(c1_fR,0x10u),c1_E16R__a4=R46P_B(c1_fR,0x20u),c1_E16R__a5=R46P_B(c1_fR,0x40u);
  u64 c1_E16R_0,c1_E16R_1,c1_E16R_2,c1_E16R_3,c1_E16R_4,c1_E16R_5,c1_E16R__c=((c1_fR & 1u) < (s1_r19_lo & 1u))?0ULL:~0ULL; R46P_FA(c1_E16R__a0,~(s1e19R_0),c1_E16R__c,c1_E16R_0,c1_E16R__c); R46P_FA(c1_E16R__a1,~(s1e19R_1),c1_E16R__c,c1_E16R_1,c1_E16R__c); R46P_FA(c1_E16R__a2,~(s1e19R_2),c1_E16R__c,c1_E16R_2,c1_E16R__c); R46P_FA(c1_E16R__a3,~(s1e19R_3),c1_E16R__c,c1_E16R_3,c1_E16R__c); R46P_FA(c1_E16R__a4,~(s1e19R_4),c1_E16R__c,c1_E16R_4,c1_E16R__c); c1_E16R_5=c1_E16R__a5^(~(s1e19R_5))^c1_E16R__c;
    u32 c1_a12L0 = (c1_e16L0 - t16L_b0) & 1u, c1_a12R0 = (c1_e16R0 - t16R_b0) & 1u;
  u64 c1_A12L_0,c1_A12L_1,c1_A12L_2,c1_A12L_3,c1_A12L_4,c1_A12L_5,c1_A12L__c=(c1_e16L0 < t16L_b0)?0ULL:~0ULL; R46P_FA(c1_E16L_0,~(T16L_0),c1_A12L__c,c1_A12L_0,c1_A12L__c); R46P_FA(c1_E16L_1,~(T16L_1),c1_A12L__c,c1_A12L_1,c1_A12L__c); R46P_FA(c1_E16L_2,~(T16L_2),c1_A12L__c,c1_A12L_2,c1_A12L__c); R46P_FA(c1_E16L_3,~(T16L_3),c1_A12L__c,c1_A12L_3,c1_A12L__c); R46P_FA(c1_E16L_4,~(T16L_4),c1_A12L__c,c1_A12L_4,c1_A12L__c); c1_A12L_5=c1_E16L_5^(~(T16L_5))^c1_A12L__c;
  u64 c1_A12R_0,c1_A12R_1,c1_A12R_2,c1_A12R_3,c1_A12R_4,c1_A12R_5,c1_A12R__c=(c1_e16R0 < t16R_b0)?0ULL:~0ULL; R46P_FA(c1_E16R_0,~(T16R_0),c1_A12R__c,c1_A12R_0,c1_A12R__c); R46P_FA(c1_E16R_1,~(T16R_1),c1_A12R__c,c1_A12R_1,c1_A12R__c); R46P_FA(c1_E16R_2,~(T16R_2),c1_A12R__c,c1_A12R_2,c1_A12R__c); R46P_FA(c1_E16R_3,~(T16R_3),c1_A12R__c,c1_A12R_3,c1_A12R__c); R46P_FA(c1_E16R_4,~(T16R_4),c1_A12R__c,c1_A12R_4,c1_A12R__c); c1_A12R_5=c1_E16R_5^(~(T16R_5))^c1_A12R__c;
    u64 c1_mE16L_0 = bne18L_0 & c1_E16L_0, c1_mE16R_0 = bne18R_0 & c1_E16R_0;
    u64 c1_mA12L_0 = bax14L_0 & c1_A12L_0, c1_mA12R_0 = bax14R_0 & c1_A12R_0;
    u64 c1_mE16L_1 = bne18L_1 & c1_E16L_1, c1_mE16R_1 = bne18R_1 & c1_E16R_1;
    u64 c1_mA12L_1 = bax14L_1 & c1_A12L_1, c1_mA12R_1 = bax14R_1 & c1_A12R_1;
    u64 c1_mE16L_2 = bne18L_2 & c1_E16L_2, c1_mE16R_2 = bne18R_2 & c1_E16R_2;
    u64 c1_mA12L_2 = bax14L_2 & c1_A12L_2, c1_mA12R_2 = bax14R_2 & c1_A12R_2;
    u64 c1_mE16L_3 = bne18L_3 & c1_E16L_3, c1_mE16R_3 = bne18R_3 & c1_E16R_3;
    u64 c1_mA12L_3 = bax14L_3 & c1_A12L_3, c1_mA12R_3 = bax14R_3 & c1_A12R_3;
    u64 c1_mE16L_4 = bne18L_4 & c1_E16L_4, c1_mE16R_4 = bne18R_4 & c1_E16R_4;
    u64 c1_mA12L_4 = bax14L_4 & c1_A12L_4, c1_mA12R_4 = bax14R_4 & c1_A12R_4;
    u64 c1_mE16L_5 = bne18L_5 & c1_E16L_5, c1_mE16R_5 = bne18R_5 & c1_E16R_5;
    u64 c1_mA12L_5 = bax14L_5 & c1_A12L_5, c1_mA12R_5 = bax14R_5 & c1_A12R_5;
    u32 c1_m16L0 = (ne18L & c1_e16L0) & 1u, c1_m16R0 = (ne18R & c1_e16R0) & 1u;
    u32 c1_e15L0 = (el15c_b0 - c1_m16L0) & 1u, c1_e15R0 = (er15c_b0 - c1_m16R0) & 1u;
  u64 c1_E15L_0,c1_E15L_1,c1_E15L_2,c1_E15L_3,c1_E15L_4,c1_E15L_5,c1_E15L__c=(el15c_b0 < c1_m16L0)?0ULL:~0ULL; R46P_FA(e15cL_0,~(c1_mE16L_0),c1_E15L__c,c1_E15L_0,c1_E15L__c); R46P_FA(e15cL_1,~(c1_mE16L_1),c1_E15L__c,c1_E15L_1,c1_E15L__c); R46P_FA(e15cL_2,~(c1_mE16L_2),c1_E15L__c,c1_E15L_2,c1_E15L__c); R46P_FA(e15cL_3,~(c1_mE16L_3),c1_E15L__c,c1_E15L_3,c1_E15L__c); R46P_FA(e15cL_4,~(c1_mE16L_4),c1_E15L__c,c1_E15L_4,c1_E15L__c); c1_E15L_5=e15cL_5^(~(c1_mE16L_5))^c1_E15L__c;
  u64 c1_E15R_0,c1_E15R_1,c1_E15R_2,c1_E15R_3,c1_E15R_4,c1_E15R_5,c1_E15R__c=(er15c_b0 < c1_m16R0)?0ULL:~0ULL; R46P_FA(e15cR_0,~(c1_mE16R_0),c1_E15R__c,c1_E15R_0,c1_E15R__c); R46P_FA(e15cR_1,~(c1_mE16R_1),c1_E15R__c,c1_E15R_1,c1_E15R__c); R46P_FA(e15cR_2,~(c1_mE16R_2),c1_E15R__c,c1_E15R_2,c1_E15R__c); R46P_FA(e15cR_3,~(c1_mE16R_3),c1_E15R__c,c1_E15R_3,c1_E15R__c); R46P_FA(e15cR_4,~(c1_mE16R_4),c1_E15R__c,c1_E15R_4,c1_E15R__c); c1_E15R_5=e15cR_5^(~(c1_mE16R_5))^c1_E15R__c;
    u32 c1_m12L0 = (ax14L & c1_a12L0) & 1u, c1_m12R0 = (ax14R & c1_a12R0) & 1u;
    u32 c1_t15L0 = (t15cL_b0 - c1_m12L0) & 1u, c1_t15R0 = (t15cR_b0 - c1_m12R0) & 1u;
  u64 c1_T15L_0,c1_T15L_1,c1_T15L_2,c1_T15L_3,c1_T15L_4,c1_T15L_5,c1_T15L__c=(t15cL_b0 < c1_m12L0)?0ULL:~0ULL; R46P_FA(t15cL_0,~(c1_mA12L_0),c1_T15L__c,c1_T15L_0,c1_T15L__c); R46P_FA(t15cL_1,~(c1_mA12L_1),c1_T15L__c,c1_T15L_1,c1_T15L__c); R46P_FA(t15cL_2,~(c1_mA12L_2),c1_T15L__c,c1_T15L_2,c1_T15L__c); R46P_FA(t15cL_3,~(c1_mA12L_3),c1_T15L__c,c1_T15L_3,c1_T15L__c); R46P_FA(t15cL_4,~(c1_mA12L_4),c1_T15L__c,c1_T15L_4,c1_T15L__c); c1_T15L_5=t15cL_5^(~(c1_mA12L_5))^c1_T15L__c;
  u64 c1_T15R_0,c1_T15R_1,c1_T15R_2,c1_T15R_3,c1_T15R_4,c1_T15R_5,c1_T15R__c=(t15cR_b0 < c1_m12R0)?0ULL:~0ULL; R46P_FA(t15cR_0,~(c1_mA12R_0),c1_T15R__c,c1_T15R_0,c1_T15R__c); R46P_FA(t15cR_1,~(c1_mA12R_1),c1_T15R__c,c1_T15R_1,c1_T15R__c); R46P_FA(t15cR_2,~(c1_mA12R_2),c1_T15R__c,c1_T15R_2,c1_T15R__c); R46P_FA(t15cR_3,~(c1_mA12R_3),c1_T15R__c,c1_T15R_3,c1_T15R__c); R46P_FA(t15cR_4,~(c1_mA12R_4),c1_T15R__c,c1_T15R_4,c1_T15R__c); c1_T15R_5=t15cR_5^(~(c1_mA12R_5))^c1_T15R__c;
    u32 c1_a11L0 = (c1_e15L0 - c1_t15L0) & 1u, c1_a11R0 = (c1_e15R0 - c1_t15R0) & 1u;
  u64 c1_A11L_0,c1_A11L_1,c1_A11L_2,c1_A11L_3,c1_A11L_4,c1_A11L_5,c1_A11L__c=(c1_e15L0 < c1_t15L0)?0ULL:~0ULL; R46P_FA(c1_E15L_0,~(c1_T15L_0),c1_A11L__c,c1_A11L_0,c1_A11L__c); R46P_FA(c1_E15L_1,~(c1_T15L_1),c1_A11L__c,c1_A11L_1,c1_A11L__c); R46P_FA(c1_E15L_2,~(c1_T15L_2),c1_A11L__c,c1_A11L_2,c1_A11L__c); R46P_FA(c1_E15L_3,~(c1_T15L_3),c1_A11L__c,c1_A11L_3,c1_A11L__c); R46P_FA(c1_E15L_4,~(c1_T15L_4),c1_A11L__c,c1_A11L_4,c1_A11L__c); c1_A11L_5=c1_E15L_5^(~(c1_T15L_5))^c1_A11L__c;
  u64 c1_A11R_0,c1_A11R_1,c1_A11R_2,c1_A11R_3,c1_A11R_4,c1_A11R_5,c1_A11R__c=(c1_e15R0 < c1_t15R0)?0ULL:~0ULL; R46P_FA(c1_E15R_0,~(c1_T15R_0),c1_A11R__c,c1_A11R_0,c1_A11R__c); R46P_FA(c1_E15R_1,~(c1_T15R_1),c1_A11R__c,c1_A11R_1,c1_A11R__c); R46P_FA(c1_E15R_2,~(c1_T15R_2),c1_A11R__c,c1_A11R_2,c1_A11R__c); R46P_FA(c1_E15R_3,~(c1_T15R_3),c1_A11R__c,c1_A11R_3,c1_A11R__c); R46P_FA(c1_E15R_4,~(c1_T15R_4),c1_A11R__c,c1_A11R_4,c1_A11R__c); c1_A11R_5=c1_E15R_5^(~(c1_T15R_5))^c1_A11R__c;
    u32 c1_mjR0 = MAJ(s.AR13_0 & 1u, c1_a12R0, c1_a11R0), c1_mjL0 = MAJ(s.AL13_0 & 1u, c1_a12L0, c1_a11L0);
    u32 c1_chR0 = CH(s.ER17_0 & 1u, c1_e16R0, c1_e15R0),  c1_chL0 = CH(s.EL17_0 & 1u, c1_e16L0, c1_e15L0);
    u32 c1_P0 = c1_mjR0 + c1_chL0 + (s1_e17_lo & 1u) + (s0_r13_lo & 1u);
    u32 c1_M0 = c1_mjL0 + c1_chR0 + (s1_r17_lo & 1u) + (s0_a13_lo & 1u) + (K_rhs & 1u);
    u32 c1_u0 = (10u + c1_P0 - c1_M0) >> 1u;
  u64 c1_c0=R46P_B(c1_u0,1u),c1_c1=R46P_B(c1_u0,2u),c1_c2=R46P_B(c1_u0,4u),c1_c3=R46P_B(c1_u0,8u),c1_nz=R46P_B(10u+c1_P0-c1_M0,1u);
  u64 c1_mjR_0=(c1_A12R_0&c1_A11R_0)|(bar13_0&(c1_A12R_0^c1_A11R_0)),c1_mjL_0=(c1_A12L_0&c1_A11L_0)|(bal13_0&(c1_A12L_0^c1_A11L_0)),c1_chR_0=(ber17_0&c1_E16R_0)|((~ber17_0)&c1_E15R_0),c1_chL_0=(bel17_0&c1_E16L_0)|((~bel17_0)&c1_E15L_0);
  u64 c1_t0_0,c1_k0_0,c1_t1_0,c1_k1_0,c1_rb_0,c1_k2_0,c1_q0_0,c1_r0_0,c1_q1_0,c1_r1_0,c1_nc0_0,c1_r2_0,c1_q2_0,c1_w0_0,c1_nc1_0,c1_w1_0,c1_nc2_0,c1_nc3_0;
  R46P_FA(c1_mjR_0,c1_chL_0,~c1_mjL_0,c1_t0_0,c1_k0_0); R46P_FA(c1_t0_0,~c1_chR_0,sh_s_0,c1_t1_0,c1_k1_0); R46P_HA(c1_t1_0,c1_c0,c1_rb_0,c1_k2_0); c1_nz|=c1_rb_0;
  R46P_FA(sh_k0_0,sh_k1_0,c1_k0_0,c1_q0_0,c1_r0_0); R46P_FA(c1_k1_0,c1_k2_0,c1_c1,c1_q1_0,c1_r1_0); R46P_HA(c1_q0_0,c1_q1_0,c1_nc0_0,c1_r2_0); R46P_FA(c1_r0_0,c1_r1_0,c1_r2_0,c1_q2_0,c1_w0_0); R46P_HA(c1_q2_0,c1_c2,c1_nc1_0,c1_w1_0); R46P_FA(c1_w0_0,c1_w1_0,c1_c3,c1_nc2_0,c1_nc3_0); c1_c0=c1_nc0_0;c1_c1=c1_nc1_0;c1_c2=c1_nc2_0;c1_c3=c1_nc3_0;
  u64 c1_mjR_1=(c1_A12R_1&c1_A11R_1)|(bar13_1&(c1_A12R_1^c1_A11R_1)),c1_mjL_1=(c1_A12L_1&c1_A11L_1)|(bal13_1&(c1_A12L_1^c1_A11L_1)),c1_chR_1=(ber17_1&c1_E16R_1)|((~ber17_1)&c1_E15R_1),c1_chL_1=(bel17_1&c1_E16L_1)|((~bel17_1)&c1_E15L_1);
  u64 c1_t0_1,c1_k0_1,c1_t1_1,c1_k1_1,c1_rb_1,c1_k2_1,c1_q0_1,c1_r0_1,c1_q1_1,c1_r1_1,c1_nc0_1,c1_r2_1,c1_q2_1,c1_w0_1,c1_nc1_1,c1_w1_1,c1_nc2_1,c1_nc3_1;
  R46P_FA(c1_mjR_1,c1_chL_1,~c1_mjL_1,c1_t0_1,c1_k0_1); R46P_FA(c1_t0_1,~c1_chR_1,sh_s_1,c1_t1_1,c1_k1_1); R46P_HA(c1_t1_1,c1_c0,c1_rb_1,c1_k2_1); c1_nz|=c1_rb_1;
  R46P_FA(sh_k0_1,sh_k1_1,c1_k0_1,c1_q0_1,c1_r0_1); R46P_FA(c1_k1_1,c1_k2_1,c1_c1,c1_q1_1,c1_r1_1); R46P_HA(c1_q0_1,c1_q1_1,c1_nc0_1,c1_r2_1); R46P_FA(c1_r0_1,c1_r1_1,c1_r2_1,c1_q2_1,c1_w0_1); R46P_HA(c1_q2_1,c1_c2,c1_nc1_1,c1_w1_1); R46P_FA(c1_w0_1,c1_w1_1,c1_c3,c1_nc2_1,c1_nc3_1); c1_c0=c1_nc0_1;c1_c1=c1_nc1_1;c1_c2=c1_nc2_1;c1_c3=c1_nc3_1;
  u64 c1_mjR_2=(c1_A12R_2&c1_A11R_2)|(bar13_2&(c1_A12R_2^c1_A11R_2)),c1_mjL_2=(c1_A12L_2&c1_A11L_2)|(bal13_2&(c1_A12L_2^c1_A11L_2)),c1_chR_2=(ber17_2&c1_E16R_2)|((~ber17_2)&c1_E15R_2),c1_chL_2=(bel17_2&c1_E16L_2)|((~bel17_2)&c1_E15L_2);
  u64 c1_t0_2,c1_k0_2,c1_t1_2,c1_k1_2,c1_rb_2,c1_k2_2,c1_q0_2,c1_r0_2,c1_q1_2,c1_r1_2,c1_nc0_2,c1_r2_2,c1_q2_2,c1_w0_2,c1_nc1_2,c1_w1_2,c1_nc2_2,c1_nc3_2;
  R46P_FA(c1_mjR_2,c1_chL_2,~c1_mjL_2,c1_t0_2,c1_k0_2); R46P_FA(c1_t0_2,~c1_chR_2,sh_s_2,c1_t1_2,c1_k1_2); R46P_HA(c1_t1_2,c1_c0,c1_rb_2,c1_k2_2); c1_nz|=c1_rb_2;
  R46P_FA(sh_k0_2,sh_k1_2,c1_k0_2,c1_q0_2,c1_r0_2); R46P_FA(c1_k1_2,c1_k2_2,c1_c1,c1_q1_2,c1_r1_2); R46P_HA(c1_q0_2,c1_q1_2,c1_nc0_2,c1_r2_2); R46P_FA(c1_r0_2,c1_r1_2,c1_r2_2,c1_q2_2,c1_w0_2); R46P_HA(c1_q2_2,c1_c2,c1_nc1_2,c1_w1_2); R46P_FA(c1_w0_2,c1_w1_2,c1_c3,c1_nc2_2,c1_nc3_2); c1_c0=c1_nc0_2;c1_c1=c1_nc1_2;c1_c2=c1_nc2_2;c1_c3=c1_nc3_2;
  u64 c1_mjR_3=(c1_A12R_3&c1_A11R_3)|(bar13_3&(c1_A12R_3^c1_A11R_3)),c1_mjL_3=(c1_A12L_3&c1_A11L_3)|(bal13_3&(c1_A12L_3^c1_A11L_3)),c1_chR_3=(ber17_3&c1_E16R_3)|((~ber17_3)&c1_E15R_3),c1_chL_3=(bel17_3&c1_E16L_3)|((~bel17_3)&c1_E15L_3);
  u64 c1_t0_3,c1_k0_3,c1_t1_3,c1_k1_3,c1_rb_3,c1_k2_3,c1_q0_3,c1_r0_3,c1_q1_3,c1_r1_3,c1_nc0_3,c1_r2_3,c1_q2_3,c1_w0_3,c1_nc1_3,c1_w1_3,c1_nc2_3,c1_nc3_3;
  R46P_FA(c1_mjR_3,c1_chL_3,~c1_mjL_3,c1_t0_3,c1_k0_3); R46P_FA(c1_t0_3,~c1_chR_3,sh_s_3,c1_t1_3,c1_k1_3); R46P_HA(c1_t1_3,c1_c0,c1_rb_3,c1_k2_3); c1_nz|=c1_rb_3;
  R46P_FA(sh_k0_3,sh_k1_3,c1_k0_3,c1_q0_3,c1_r0_3); R46P_FA(c1_k1_3,c1_k2_3,c1_c1,c1_q1_3,c1_r1_3); R46P_HA(c1_q0_3,c1_q1_3,c1_nc0_3,c1_r2_3); R46P_FA(c1_r0_3,c1_r1_3,c1_r2_3,c1_q2_3,c1_w0_3); R46P_HA(c1_q2_3,c1_c2,c1_nc1_3,c1_w1_3); R46P_FA(c1_w0_3,c1_w1_3,c1_c3,c1_nc2_3,c1_nc3_3); c1_c0=c1_nc0_3;c1_c1=c1_nc1_3;c1_c2=c1_nc2_3;c1_c3=c1_nc3_3;
  u64 c1_mjR_4=(c1_A12R_4&c1_A11R_4)|(bar13_4&(c1_A12R_4^c1_A11R_4)),c1_mjL_4=(c1_A12L_4&c1_A11L_4)|(bal13_4&(c1_A12L_4^c1_A11L_4)),c1_chR_4=(ber17_4&c1_E16R_4)|((~ber17_4)&c1_E15R_4),c1_chL_4=(bel17_4&c1_E16L_4)|((~bel17_4)&c1_E15L_4);
  u64 c1_t0_4,c1_k0_4,c1_t1_4,c1_k1_4,c1_rb_4,c1_k2_4,c1_q0_4,c1_r0_4,c1_q1_4,c1_r1_4,c1_nc0_4,c1_r2_4,c1_q2_4,c1_w0_4,c1_nc1_4,c1_w1_4,c1_nc2_4,c1_nc3_4;
  R46P_FA(c1_mjR_4,c1_chL_4,~c1_mjL_4,c1_t0_4,c1_k0_4); R46P_FA(c1_t0_4,~c1_chR_4,sh_s_4,c1_t1_4,c1_k1_4); R46P_HA(c1_t1_4,c1_c0,c1_rb_4,c1_k2_4); c1_nz|=c1_rb_4;
  R46P_FA(sh_k0_4,sh_k1_4,c1_k0_4,c1_q0_4,c1_r0_4); R46P_FA(c1_k1_4,c1_k2_4,c1_c1,c1_q1_4,c1_r1_4); R46P_HA(c1_q0_4,c1_q1_4,c1_nc0_4,c1_r2_4); R46P_FA(c1_r0_4,c1_r1_4,c1_r2_4,c1_q2_4,c1_w0_4); R46P_HA(c1_q2_4,c1_c2,c1_nc1_4,c1_w1_4); R46P_FA(c1_w0_4,c1_w1_4,c1_c3,c1_nc2_4,c1_nc3_4); c1_c0=c1_nc0_4;c1_c1=c1_nc1_4;c1_c2=c1_nc2_4;c1_c3=c1_nc3_4;
  u64 c1_mjR_5=(c1_A12R_5&c1_A11R_5)|(bar13_5&(c1_A12R_5^c1_A11R_5)),c1_mjL_5=(c1_A12L_5&c1_A11L_5)|(bal13_5&(c1_A12L_5^c1_A11L_5)),c1_chR_5=(ber17_5&c1_E16R_5)|((~ber17_5)&c1_E15R_5),c1_chL_5=(bel17_5&c1_E16L_5)|((~bel17_5)&c1_E15L_5);
  c1_nz|=c1_mjR_5^c1_chL_5^(~c1_mjL_5)^(~c1_chR_5)^sh_s_5^c1_c0;
    u32 c2_fL = cEL16_base - 0x31u, c2_fR = cER16_base - 0x31u;
    u32 c2_e16L0 = (c2_fL - (s1_e19_lo & 1u)) & 1u, c2_e16R0 = (c2_fR - (s1_r19_lo & 1u)) & 1u;
  u64 c2_E16L__a0=R46P_B(c2_fL,0x2u),c2_E16L__a1=R46P_B(c2_fL,0x4u),c2_E16L__a2=R46P_B(c2_fL,0x8u),c2_E16L__a3=R46P_B(c2_fL,0x10u),c2_E16L__a4=R46P_B(c2_fL,0x20u),c2_E16L__a5=R46P_B(c2_fL,0x40u);
  u64 c2_E16L_0,c2_E16L_1,c2_E16L_2,c2_E16L_3,c2_E16L_4,c2_E16L_5,c2_E16L__c=((c2_fL & 1u) < (s1_e19_lo & 1u))?0ULL:~0ULL; R46P_FA(c2_E16L__a0,~(s1e19L_0),c2_E16L__c,c2_E16L_0,c2_E16L__c); R46P_FA(c2_E16L__a1,~(s1e19L_1),c2_E16L__c,c2_E16L_1,c2_E16L__c); R46P_FA(c2_E16L__a2,~(s1e19L_2),c2_E16L__c,c2_E16L_2,c2_E16L__c); R46P_FA(c2_E16L__a3,~(s1e19L_3),c2_E16L__c,c2_E16L_3,c2_E16L__c); R46P_FA(c2_E16L__a4,~(s1e19L_4),c2_E16L__c,c2_E16L_4,c2_E16L__c); c2_E16L_5=c2_E16L__a5^(~(s1e19L_5))^c2_E16L__c;
  u64 c2_E16R__a0=R46P_B(c2_fR,0x2u),c2_E16R__a1=R46P_B(c2_fR,0x4u),c2_E16R__a2=R46P_B(c2_fR,0x8u),c2_E16R__a3=R46P_B(c2_fR,0x10u),c2_E16R__a4=R46P_B(c2_fR,0x20u),c2_E16R__a5=R46P_B(c2_fR,0x40u);
  u64 c2_E16R_0,c2_E16R_1,c2_E16R_2,c2_E16R_3,c2_E16R_4,c2_E16R_5,c2_E16R__c=((c2_fR & 1u) < (s1_r19_lo & 1u))?0ULL:~0ULL; R46P_FA(c2_E16R__a0,~(s1e19R_0),c2_E16R__c,c2_E16R_0,c2_E16R__c); R46P_FA(c2_E16R__a1,~(s1e19R_1),c2_E16R__c,c2_E16R_1,c2_E16R__c); R46P_FA(c2_E16R__a2,~(s1e19R_2),c2_E16R__c,c2_E16R_2,c2_E16R__c); R46P_FA(c2_E16R__a3,~(s1e19R_3),c2_E16R__c,c2_E16R_3,c2_E16R__c); R46P_FA(c2_E16R__a4,~(s1e19R_4),c2_E16R__c,c2_E16R_4,c2_E16R__c); c2_E16R_5=c2_E16R__a5^(~(s1e19R_5))^c2_E16R__c;
    u32 c2_a12L0 = (c2_e16L0 - t16L_b0) & 1u, c2_a12R0 = (c2_e16R0 - t16R_b0) & 1u;
  u64 c2_A12L_0,c2_A12L_1,c2_A12L_2,c2_A12L_3,c2_A12L_4,c2_A12L_5,c2_A12L__c=(c2_e16L0 < t16L_b0)?0ULL:~0ULL; R46P_FA(c2_E16L_0,~(T16L_0),c2_A12L__c,c2_A12L_0,c2_A12L__c); R46P_FA(c2_E16L_1,~(T16L_1),c2_A12L__c,c2_A12L_1,c2_A12L__c); R46P_FA(c2_E16L_2,~(T16L_2),c2_A12L__c,c2_A12L_2,c2_A12L__c); R46P_FA(c2_E16L_3,~(T16L_3),c2_A12L__c,c2_A12L_3,c2_A12L__c); R46P_FA(c2_E16L_4,~(T16L_4),c2_A12L__c,c2_A12L_4,c2_A12L__c); c2_A12L_5=c2_E16L_5^(~(T16L_5))^c2_A12L__c;
  u64 c2_A12R_0,c2_A12R_1,c2_A12R_2,c2_A12R_3,c2_A12R_4,c2_A12R_5,c2_A12R__c=(c2_e16R0 < t16R_b0)?0ULL:~0ULL; R46P_FA(c2_E16R_0,~(T16R_0),c2_A12R__c,c2_A12R_0,c2_A12R__c); R46P_FA(c2_E16R_1,~(T16R_1),c2_A12R__c,c2_A12R_1,c2_A12R__c); R46P_FA(c2_E16R_2,~(T16R_2),c2_A12R__c,c2_A12R_2,c2_A12R__c); R46P_FA(c2_E16R_3,~(T16R_3),c2_A12R__c,c2_A12R_3,c2_A12R__c); R46P_FA(c2_E16R_4,~(T16R_4),c2_A12R__c,c2_A12R_4,c2_A12R__c); c2_A12R_5=c2_E16R_5^(~(T16R_5))^c2_A12R__c;
    u64 c2_mE16L_0 = bne18L_0 & c2_E16L_0, c2_mE16R_0 = bne18R_0 & c2_E16R_0;
    u64 c2_mA12L_0 = bax14L_0 & c2_A12L_0, c2_mA12R_0 = bax14R_0 & c2_A12R_0;
    u64 c2_mE16L_1 = bne18L_1 & c2_E16L_1, c2_mE16R_1 = bne18R_1 & c2_E16R_1;
    u64 c2_mA12L_1 = bax14L_1 & c2_A12L_1, c2_mA12R_1 = bax14R_1 & c2_A12R_1;
    u64 c2_mE16L_2 = bne18L_2 & c2_E16L_2, c2_mE16R_2 = bne18R_2 & c2_E16R_2;
    u64 c2_mA12L_2 = bax14L_2 & c2_A12L_2, c2_mA12R_2 = bax14R_2 & c2_A12R_2;
    u64 c2_mE16L_3 = bne18L_3 & c2_E16L_3, c2_mE16R_3 = bne18R_3 & c2_E16R_3;
    u64 c2_mA12L_3 = bax14L_3 & c2_A12L_3, c2_mA12R_3 = bax14R_3 & c2_A12R_3;
    u64 c2_mE16L_4 = bne18L_4 & c2_E16L_4, c2_mE16R_4 = bne18R_4 & c2_E16R_4;
    u64 c2_mA12L_4 = bax14L_4 & c2_A12L_4, c2_mA12R_4 = bax14R_4 & c2_A12R_4;
    u64 c2_mE16L_5 = bne18L_5 & c2_E16L_5, c2_mE16R_5 = bne18R_5 & c2_E16R_5;
    u64 c2_mA12L_5 = bax14L_5 & c2_A12L_5, c2_mA12R_5 = bax14R_5 & c2_A12R_5;
    u32 c2_m16L0 = (ne18L & c2_e16L0) & 1u, c2_m16R0 = (ne18R & c2_e16R0) & 1u;
    u32 c2_e15L0 = (el15c_b0 - c2_m16L0) & 1u, c2_e15R0 = (er15c_b0 - c2_m16R0) & 1u;
  u64 c2_E15L_0,c2_E15L_1,c2_E15L_2,c2_E15L_3,c2_E15L_4,c2_E15L_5,c2_E15L__c=(el15c_b0 < c2_m16L0)?0ULL:~0ULL; R46P_FA(e15cL_0,~(c2_mE16L_0),c2_E15L__c,c2_E15L_0,c2_E15L__c); R46P_FA(e15cL_1,~(c2_mE16L_1),c2_E15L__c,c2_E15L_1,c2_E15L__c); R46P_FA(e15cL_2,~(c2_mE16L_2),c2_E15L__c,c2_E15L_2,c2_E15L__c); R46P_FA(e15cL_3,~(c2_mE16L_3),c2_E15L__c,c2_E15L_3,c2_E15L__c); R46P_FA(e15cL_4,~(c2_mE16L_4),c2_E15L__c,c2_E15L_4,c2_E15L__c); c2_E15L_5=e15cL_5^(~(c2_mE16L_5))^c2_E15L__c;
  u64 c2_E15R_0,c2_E15R_1,c2_E15R_2,c2_E15R_3,c2_E15R_4,c2_E15R_5,c2_E15R__c=(er15c_b0 < c2_m16R0)?0ULL:~0ULL; R46P_FA(e15cR_0,~(c2_mE16R_0),c2_E15R__c,c2_E15R_0,c2_E15R__c); R46P_FA(e15cR_1,~(c2_mE16R_1),c2_E15R__c,c2_E15R_1,c2_E15R__c); R46P_FA(e15cR_2,~(c2_mE16R_2),c2_E15R__c,c2_E15R_2,c2_E15R__c); R46P_FA(e15cR_3,~(c2_mE16R_3),c2_E15R__c,c2_E15R_3,c2_E15R__c); R46P_FA(e15cR_4,~(c2_mE16R_4),c2_E15R__c,c2_E15R_4,c2_E15R__c); c2_E15R_5=e15cR_5^(~(c2_mE16R_5))^c2_E15R__c;
    u32 c2_m12L0 = (ax14L & c2_a12L0) & 1u, c2_m12R0 = (ax14R & c2_a12R0) & 1u;
    u32 c2_t15L0 = (t15cL_b0 - c2_m12L0) & 1u, c2_t15R0 = (t15cR_b0 - c2_m12R0) & 1u;
  u64 c2_T15L_0,c2_T15L_1,c2_T15L_2,c2_T15L_3,c2_T15L_4,c2_T15L_5,c2_T15L__c=(t15cL_b0 < c2_m12L0)?0ULL:~0ULL; R46P_FA(t15cL_0,~(c2_mA12L_0),c2_T15L__c,c2_T15L_0,c2_T15L__c); R46P_FA(t15cL_1,~(c2_mA12L_1),c2_T15L__c,c2_T15L_1,c2_T15L__c); R46P_FA(t15cL_2,~(c2_mA12L_2),c2_T15L__c,c2_T15L_2,c2_T15L__c); R46P_FA(t15cL_3,~(c2_mA12L_3),c2_T15L__c,c2_T15L_3,c2_T15L__c); R46P_FA(t15cL_4,~(c2_mA12L_4),c2_T15L__c,c2_T15L_4,c2_T15L__c); c2_T15L_5=t15cL_5^(~(c2_mA12L_5))^c2_T15L__c;
  u64 c2_T15R_0,c2_T15R_1,c2_T15R_2,c2_T15R_3,c2_T15R_4,c2_T15R_5,c2_T15R__c=(t15cR_b0 < c2_m12R0)?0ULL:~0ULL; R46P_FA(t15cR_0,~(c2_mA12R_0),c2_T15R__c,c2_T15R_0,c2_T15R__c); R46P_FA(t15cR_1,~(c2_mA12R_1),c2_T15R__c,c2_T15R_1,c2_T15R__c); R46P_FA(t15cR_2,~(c2_mA12R_2),c2_T15R__c,c2_T15R_2,c2_T15R__c); R46P_FA(t15cR_3,~(c2_mA12R_3),c2_T15R__c,c2_T15R_3,c2_T15R__c); R46P_FA(t15cR_4,~(c2_mA12R_4),c2_T15R__c,c2_T15R_4,c2_T15R__c); c2_T15R_5=t15cR_5^(~(c2_mA12R_5))^c2_T15R__c;
    u32 c2_a11L0 = (c2_e15L0 - c2_t15L0) & 1u, c2_a11R0 = (c2_e15R0 - c2_t15R0) & 1u;
  u64 c2_A11L_0,c2_A11L_1,c2_A11L_2,c2_A11L_3,c2_A11L_4,c2_A11L_5,c2_A11L__c=(c2_e15L0 < c2_t15L0)?0ULL:~0ULL; R46P_FA(c2_E15L_0,~(c2_T15L_0),c2_A11L__c,c2_A11L_0,c2_A11L__c); R46P_FA(c2_E15L_1,~(c2_T15L_1),c2_A11L__c,c2_A11L_1,c2_A11L__c); R46P_FA(c2_E15L_2,~(c2_T15L_2),c2_A11L__c,c2_A11L_2,c2_A11L__c); R46P_FA(c2_E15L_3,~(c2_T15L_3),c2_A11L__c,c2_A11L_3,c2_A11L__c); R46P_FA(c2_E15L_4,~(c2_T15L_4),c2_A11L__c,c2_A11L_4,c2_A11L__c); c2_A11L_5=c2_E15L_5^(~(c2_T15L_5))^c2_A11L__c;
  u64 c2_A11R_0,c2_A11R_1,c2_A11R_2,c2_A11R_3,c2_A11R_4,c2_A11R_5,c2_A11R__c=(c2_e15R0 < c2_t15R0)?0ULL:~0ULL; R46P_FA(c2_E15R_0,~(c2_T15R_0),c2_A11R__c,c2_A11R_0,c2_A11R__c); R46P_FA(c2_E15R_1,~(c2_T15R_1),c2_A11R__c,c2_A11R_1,c2_A11R__c); R46P_FA(c2_E15R_2,~(c2_T15R_2),c2_A11R__c,c2_A11R_2,c2_A11R__c); R46P_FA(c2_E15R_3,~(c2_T15R_3),c2_A11R__c,c2_A11R_3,c2_A11R__c); R46P_FA(c2_E15R_4,~(c2_T15R_4),c2_A11R__c,c2_A11R_4,c2_A11R__c); c2_A11R_5=c2_E15R_5^(~(c2_T15R_5))^c2_A11R__c;
    u32 c2_mjR0 = MAJ(s.AR13_0 & 1u, c2_a12R0, c2_a11R0), c2_mjL0 = MAJ(s.AL13_0 & 1u, c2_a12L0, c2_a11L0);
    u32 c2_chR0 = CH(s.ER17_0 & 1u, c2_e16R0, c2_e15R0),  c2_chL0 = CH(s.EL17_0 & 1u, c2_e16L0, c2_e15L0);
    u32 c2_P0 = c2_mjR0 + c2_chL0 + (s1_e17_lo & 1u) + (s0_r13_lo & 1u);
    u32 c2_M0 = c2_mjL0 + c2_chR0 + (s1_r17_lo & 1u) + (s0_a13_lo & 1u) + (K_rhs & 1u);
    u32 c2_u0 = (10u + c2_P0 - c2_M0) >> 1u;
  u64 c2_c0=R46P_B(c2_u0,1u),c2_c1=R46P_B(c2_u0,2u),c2_c2=R46P_B(c2_u0,4u),c2_c3=R46P_B(c2_u0,8u),c2_nz=R46P_B(10u+c2_P0-c2_M0,1u);
  u64 c2_mjR_0=(c2_A12R_0&c2_A11R_0)|(bar13_0&(c2_A12R_0^c2_A11R_0)),c2_mjL_0=(c2_A12L_0&c2_A11L_0)|(bal13_0&(c2_A12L_0^c2_A11L_0)),c2_chR_0=(ber17_0&c2_E16R_0)|((~ber17_0)&c2_E15R_0),c2_chL_0=(bel17_0&c2_E16L_0)|((~bel17_0)&c2_E15L_0);
  u64 c2_t0_0,c2_k0_0,c2_t1_0,c2_k1_0,c2_rb_0,c2_k2_0,c2_q0_0,c2_r0_0,c2_q1_0,c2_r1_0,c2_nc0_0,c2_r2_0,c2_q2_0,c2_w0_0,c2_nc1_0,c2_w1_0,c2_nc2_0,c2_nc3_0;
  R46P_FA(c2_mjR_0,c2_chL_0,~c2_mjL_0,c2_t0_0,c2_k0_0); R46P_FA(c2_t0_0,~c2_chR_0,sh_s_0,c2_t1_0,c2_k1_0); R46P_HA(c2_t1_0,c2_c0,c2_rb_0,c2_k2_0); c2_nz|=c2_rb_0;
  R46P_FA(sh_k0_0,sh_k1_0,c2_k0_0,c2_q0_0,c2_r0_0); R46P_FA(c2_k1_0,c2_k2_0,c2_c1,c2_q1_0,c2_r1_0); R46P_HA(c2_q0_0,c2_q1_0,c2_nc0_0,c2_r2_0); R46P_FA(c2_r0_0,c2_r1_0,c2_r2_0,c2_q2_0,c2_w0_0); R46P_HA(c2_q2_0,c2_c2,c2_nc1_0,c2_w1_0); R46P_FA(c2_w0_0,c2_w1_0,c2_c3,c2_nc2_0,c2_nc3_0); c2_c0=c2_nc0_0;c2_c1=c2_nc1_0;c2_c2=c2_nc2_0;c2_c3=c2_nc3_0;
  u64 c2_mjR_1=(c2_A12R_1&c2_A11R_1)|(bar13_1&(c2_A12R_1^c2_A11R_1)),c2_mjL_1=(c2_A12L_1&c2_A11L_1)|(bal13_1&(c2_A12L_1^c2_A11L_1)),c2_chR_1=(ber17_1&c2_E16R_1)|((~ber17_1)&c2_E15R_1),c2_chL_1=(bel17_1&c2_E16L_1)|((~bel17_1)&c2_E15L_1);
  u64 c2_t0_1,c2_k0_1,c2_t1_1,c2_k1_1,c2_rb_1,c2_k2_1,c2_q0_1,c2_r0_1,c2_q1_1,c2_r1_1,c2_nc0_1,c2_r2_1,c2_q2_1,c2_w0_1,c2_nc1_1,c2_w1_1,c2_nc2_1,c2_nc3_1;
  R46P_FA(c2_mjR_1,c2_chL_1,~c2_mjL_1,c2_t0_1,c2_k0_1); R46P_FA(c2_t0_1,~c2_chR_1,sh_s_1,c2_t1_1,c2_k1_1); R46P_HA(c2_t1_1,c2_c0,c2_rb_1,c2_k2_1); c2_nz|=c2_rb_1;
  R46P_FA(sh_k0_1,sh_k1_1,c2_k0_1,c2_q0_1,c2_r0_1); R46P_FA(c2_k1_1,c2_k2_1,c2_c1,c2_q1_1,c2_r1_1); R46P_HA(c2_q0_1,c2_q1_1,c2_nc0_1,c2_r2_1); R46P_FA(c2_r0_1,c2_r1_1,c2_r2_1,c2_q2_1,c2_w0_1); R46P_HA(c2_q2_1,c2_c2,c2_nc1_1,c2_w1_1); R46P_FA(c2_w0_1,c2_w1_1,c2_c3,c2_nc2_1,c2_nc3_1); c2_c0=c2_nc0_1;c2_c1=c2_nc1_1;c2_c2=c2_nc2_1;c2_c3=c2_nc3_1;
  u64 c2_mjR_2=(c2_A12R_2&c2_A11R_2)|(bar13_2&(c2_A12R_2^c2_A11R_2)),c2_mjL_2=(c2_A12L_2&c2_A11L_2)|(bal13_2&(c2_A12L_2^c2_A11L_2)),c2_chR_2=(ber17_2&c2_E16R_2)|((~ber17_2)&c2_E15R_2),c2_chL_2=(bel17_2&c2_E16L_2)|((~bel17_2)&c2_E15L_2);
  u64 c2_t0_2,c2_k0_2,c2_t1_2,c2_k1_2,c2_rb_2,c2_k2_2,c2_q0_2,c2_r0_2,c2_q1_2,c2_r1_2,c2_nc0_2,c2_r2_2,c2_q2_2,c2_w0_2,c2_nc1_2,c2_w1_2,c2_nc2_2,c2_nc3_2;
  R46P_FA(c2_mjR_2,c2_chL_2,~c2_mjL_2,c2_t0_2,c2_k0_2); R46P_FA(c2_t0_2,~c2_chR_2,sh_s_2,c2_t1_2,c2_k1_2); R46P_HA(c2_t1_2,c2_c0,c2_rb_2,c2_k2_2); c2_nz|=c2_rb_2;
  R46P_FA(sh_k0_2,sh_k1_2,c2_k0_2,c2_q0_2,c2_r0_2); R46P_FA(c2_k1_2,c2_k2_2,c2_c1,c2_q1_2,c2_r1_2); R46P_HA(c2_q0_2,c2_q1_2,c2_nc0_2,c2_r2_2); R46P_FA(c2_r0_2,c2_r1_2,c2_r2_2,c2_q2_2,c2_w0_2); R46P_HA(c2_q2_2,c2_c2,c2_nc1_2,c2_w1_2); R46P_FA(c2_w0_2,c2_w1_2,c2_c3,c2_nc2_2,c2_nc3_2); c2_c0=c2_nc0_2;c2_c1=c2_nc1_2;c2_c2=c2_nc2_2;c2_c3=c2_nc3_2;
  u64 c2_mjR_3=(c2_A12R_3&c2_A11R_3)|(bar13_3&(c2_A12R_3^c2_A11R_3)),c2_mjL_3=(c2_A12L_3&c2_A11L_3)|(bal13_3&(c2_A12L_3^c2_A11L_3)),c2_chR_3=(ber17_3&c2_E16R_3)|((~ber17_3)&c2_E15R_3),c2_chL_3=(bel17_3&c2_E16L_3)|((~bel17_3)&c2_E15L_3);
  u64 c2_t0_3,c2_k0_3,c2_t1_3,c2_k1_3,c2_rb_3,c2_k2_3,c2_q0_3,c2_r0_3,c2_q1_3,c2_r1_3,c2_nc0_3,c2_r2_3,c2_q2_3,c2_w0_3,c2_nc1_3,c2_w1_3,c2_nc2_3,c2_nc3_3;
  R46P_FA(c2_mjR_3,c2_chL_3,~c2_mjL_3,c2_t0_3,c2_k0_3); R46P_FA(c2_t0_3,~c2_chR_3,sh_s_3,c2_t1_3,c2_k1_3); R46P_HA(c2_t1_3,c2_c0,c2_rb_3,c2_k2_3); c2_nz|=c2_rb_3;
  R46P_FA(sh_k0_3,sh_k1_3,c2_k0_3,c2_q0_3,c2_r0_3); R46P_FA(c2_k1_3,c2_k2_3,c2_c1,c2_q1_3,c2_r1_3); R46P_HA(c2_q0_3,c2_q1_3,c2_nc0_3,c2_r2_3); R46P_FA(c2_r0_3,c2_r1_3,c2_r2_3,c2_q2_3,c2_w0_3); R46P_HA(c2_q2_3,c2_c2,c2_nc1_3,c2_w1_3); R46P_FA(c2_w0_3,c2_w1_3,c2_c3,c2_nc2_3,c2_nc3_3); c2_c0=c2_nc0_3;c2_c1=c2_nc1_3;c2_c2=c2_nc2_3;c2_c3=c2_nc3_3;
  u64 c2_mjR_4=(c2_A12R_4&c2_A11R_4)|(bar13_4&(c2_A12R_4^c2_A11R_4)),c2_mjL_4=(c2_A12L_4&c2_A11L_4)|(bal13_4&(c2_A12L_4^c2_A11L_4)),c2_chR_4=(ber17_4&c2_E16R_4)|((~ber17_4)&c2_E15R_4),c2_chL_4=(bel17_4&c2_E16L_4)|((~bel17_4)&c2_E15L_4);
  u64 c2_t0_4,c2_k0_4,c2_t1_4,c2_k1_4,c2_rb_4,c2_k2_4,c2_q0_4,c2_r0_4,c2_q1_4,c2_r1_4,c2_nc0_4,c2_r2_4,c2_q2_4,c2_w0_4,c2_nc1_4,c2_w1_4,c2_nc2_4,c2_nc3_4;
  R46P_FA(c2_mjR_4,c2_chL_4,~c2_mjL_4,c2_t0_4,c2_k0_4); R46P_FA(c2_t0_4,~c2_chR_4,sh_s_4,c2_t1_4,c2_k1_4); R46P_HA(c2_t1_4,c2_c0,c2_rb_4,c2_k2_4); c2_nz|=c2_rb_4;
  R46P_FA(sh_k0_4,sh_k1_4,c2_k0_4,c2_q0_4,c2_r0_4); R46P_FA(c2_k1_4,c2_k2_4,c2_c1,c2_q1_4,c2_r1_4); R46P_HA(c2_q0_4,c2_q1_4,c2_nc0_4,c2_r2_4); R46P_FA(c2_r0_4,c2_r1_4,c2_r2_4,c2_q2_4,c2_w0_4); R46P_HA(c2_q2_4,c2_c2,c2_nc1_4,c2_w1_4); R46P_FA(c2_w0_4,c2_w1_4,c2_c3,c2_nc2_4,c2_nc3_4); c2_c0=c2_nc0_4;c2_c1=c2_nc1_4;c2_c2=c2_nc2_4;c2_c3=c2_nc3_4;
  u64 c2_mjR_5=(c2_A12R_5&c2_A11R_5)|(bar13_5&(c2_A12R_5^c2_A11R_5)),c2_mjL_5=(c2_A12L_5&c2_A11L_5)|(bal13_5&(c2_A12L_5^c2_A11L_5)),c2_chR_5=(ber17_5&c2_E16R_5)|((~ber17_5)&c2_E15R_5),c2_chL_5=(bel17_5&c2_E16L_5)|((~bel17_5)&c2_E15L_5);
  c2_nz|=c2_mjR_5^c2_chL_5^(~c2_mjL_5)^(~c2_chR_5)^sh_s_5^c2_c0;
  bs64_dual_t out; out.m1b=~c1_nz; out.m31=~c2_nz; return out;
}
#undef R46P_X
#undef R46P_B
#undef R46P_HA
#undef R46P_FA

typedef struct { u64 mask; u32 npfx; } pfx6_res_t;
#define PFX_LIM() if(np>=lim_pfx){res.mask=((u64)hit_hi<<32u)|(u64)hit_lo;res.npfx=np;return res;}
/* Straight-line unrolled (loop_depth=0) dual-coset 5-level LSB-echelon eq19 solver over dim=6 F_20_joint (K_f=1, B'<=64). */
LOCAL_NOINLINE pfx6_res_t r46v2_eq19_pfx5_dual(r46v2_outer_t o, u32 do_1b, u32 do_31, u32 lim_pfx) {
  u32 hit_lo=0u, hit_hi=0u, np=0u; pfx6_res_t res;
  if(do_1b!=0u){ PFX_LIM(); np++; u32 e1b=r46_eval_eq19(&o,0x16659a9bu); if(!(e1b&0x7fu)){
   if(!(e1b&0xffu)){
    if(!(e1b&0x3ffu)){
     if(!(e1b&0x1fffu)){
      if(!(e1b&0xffffu)){
       if(!e1b){hit_lo|=0x1u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x16e49a9bu)){hit_hi|=0x1u;}
      }
      PFX_LIM(); np++; {u32 e4_16=r46_eval_eq19(&o,0x1665ba9bu); if(!(e4_16&0xffffu)){
       if(!e4_16){hit_lo|=0x10000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x16e4ba9bu)){hit_hi|=0x10000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_8=r46_eval_eq19(&o,0x1e79de9bu); if(!(e3_8&0x1fffu)){
      if(!(e3_8&0xffffu)){
       if(!e3_8){hit_lo|=0x100u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ef8de9bu)){hit_hi|=0x100u;}
      }
      PFX_LIM(); np++; {u32 e4_24=r46_eval_eq19(&o,0x1e79fe9bu); if(!(e4_24&0xffffu)){
       if(!e4_24){hit_lo|=0x1000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ef8fe9bu)){hit_hi|=0x1000000u;}
      }}
     }}
    }
    PFX_LIM(); np++; {u32 e2_4=r46_eval_eq19(&o,0x16659b9bu); if(!(e2_4&0x3ffu)){
     if(!(e2_4&0x1fffu)){
      if(!(e2_4&0xffffu)){
       if(!e2_4){hit_lo|=0x10u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x16e49b9bu)){hit_hi|=0x10u;}
      }
      PFX_LIM(); np++; {u32 e4_20=r46_eval_eq19(&o,0x1665bb9bu); if(!(e4_20&0xffffu)){
       if(!e4_20){hit_lo|=0x100000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x16e4bb9bu)){hit_hi|=0x100000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_12=r46_eval_eq19(&o,0x1e79df9bu); if(!(e3_12&0x1fffu)){
      if(!(e3_12&0xffffu)){
       if(!e3_12){hit_lo|=0x1000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ef8df9bu)){hit_hi|=0x1000u;}
      }
      PFX_LIM(); np++; {u32 e4_28=r46_eval_eq19(&o,0x1e79ff9bu); if(!(e4_28&0xffffu)){
       if(!e4_28){hit_lo|=0x10000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ef8ff9bu)){hit_hi|=0x10000000u;}
      }}
     }}
    }}
   }
   PFX_LIM(); np++; {u32 e1_2=r46_eval_eq19(&o,0x17659a1bu); if(!(e1_2&0xffu)){
    if(!(e1_2&0x3ffu)){
     if(!(e1_2&0x1fffu)){
      if(!(e1_2&0xffffu)){
       if(!e1_2){hit_lo|=0x4u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x17e49a1bu)){hit_hi|=0x4u;}
      }
      PFX_LIM(); np++; {u32 e4_18=r46_eval_eq19(&o,0x1765ba1bu); if(!(e4_18&0xffffu)){
       if(!e4_18){hit_lo|=0x40000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x17e4ba1bu)){hit_hi|=0x40000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_10=r46_eval_eq19(&o,0x1f79de1bu); if(!(e3_10&0x1fffu)){
      if(!(e3_10&0xffffu)){
       if(!e3_10){hit_lo|=0x400u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ff8de1bu)){hit_hi|=0x400u;}
      }
      PFX_LIM(); np++; {u32 e4_26=r46_eval_eq19(&o,0x1f79fe1bu); if(!(e4_26&0xffffu)){
       if(!e4_26){hit_lo|=0x4000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ff8fe1bu)){hit_hi|=0x4000000u;}
      }}
     }}
    }
    PFX_LIM(); np++; {u32 e2_6=r46_eval_eq19(&o,0x17659b1bu); if(!(e2_6&0x3ffu)){
     if(!(e2_6&0x1fffu)){
      if(!(e2_6&0xffffu)){
       if(!e2_6){hit_lo|=0x40u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x17e49b1bu)){hit_hi|=0x40u;}
      }
      PFX_LIM(); np++; {u32 e4_22=r46_eval_eq19(&o,0x1765bb1bu); if(!(e4_22&0xffffu)){
       if(!e4_22){hit_lo|=0x400000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x17e4bb1bu)){hit_hi|=0x400000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_14=r46_eval_eq19(&o,0x1f79df1bu); if(!(e3_14&0x1fffu)){
      if(!(e3_14&0xffffu)){
       if(!e3_14){hit_lo|=0x4000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ff8df1bu)){hit_hi|=0x4000u;}
      }
      PFX_LIM(); np++; {u32 e4_30=r46_eval_eq19(&o,0x1f79ff1bu); if(!(e4_30&0xffffu)){
       if(!e4_30){hit_lo|=0x40000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x1ff8ff1bu)){hit_hi|=0x40000000u;}
      }}
     }}
    }}
   }}
  }}
  if(do_31!=0u){ PFX_LIM(); np++; u32 e31=r46_eval_eq19(&o,0x96258ab1u); if(!(e31&0x7fu)){
   if(!(e31&0xffu)){
    if(!(e31&0x3ffu)){
     if(!(e31&0x1fffu)){
      if(!(e31&0xffffu)){
       if(!e31){hit_lo|=0x2u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x96a48ab1u)){hit_hi|=0x2u;}
      }
      PFX_LIM(); np++; {u32 e4_17=r46_eval_eq19(&o,0x9625aab1u); if(!(e4_17&0xffffu)){
       if(!e4_17){hit_lo|=0x20000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x96a4aab1u)){hit_hi|=0x20000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_9=r46_eval_eq19(&o,0x9e39ceb1u); if(!(e3_9&0x1fffu)){
      if(!(e3_9&0xffffu)){
       if(!e3_9){hit_lo|=0x200u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9eb8ceb1u)){hit_hi|=0x200u;}
      }
      PFX_LIM(); np++; {u32 e4_25=r46_eval_eq19(&o,0x9e39eeb1u); if(!(e4_25&0xffffu)){
       if(!e4_25){hit_lo|=0x2000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9eb8eeb1u)){hit_hi|=0x2000000u;}
      }}
     }}
    }
    PFX_LIM(); np++; {u32 e2_5=r46_eval_eq19(&o,0x96258bb1u); if(!(e2_5&0x3ffu)){
     if(!(e2_5&0x1fffu)){
      if(!(e2_5&0xffffu)){
       if(!e2_5){hit_lo|=0x20u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x96a48bb1u)){hit_hi|=0x20u;}
      }
      PFX_LIM(); np++; {u32 e4_21=r46_eval_eq19(&o,0x9625abb1u); if(!(e4_21&0xffffu)){
       if(!e4_21){hit_lo|=0x200000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x96a4abb1u)){hit_hi|=0x200000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_13=r46_eval_eq19(&o,0x9e39cfb1u); if(!(e3_13&0x1fffu)){
      if(!(e3_13&0xffffu)){
       if(!e3_13){hit_lo|=0x2000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9eb8cfb1u)){hit_hi|=0x2000u;}
      }
      PFX_LIM(); np++; {u32 e4_29=r46_eval_eq19(&o,0x9e39efb1u); if(!(e4_29&0xffffu)){
       if(!e4_29){hit_lo|=0x20000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9eb8efb1u)){hit_hi|=0x20000000u;}
      }}
     }}
    }}
   }
   PFX_LIM(); np++; {u32 e1_3=r46_eval_eq19(&o,0x97258a31u); if(!(e1_3&0xffu)){
    if(!(e1_3&0x3ffu)){
     if(!(e1_3&0x1fffu)){
      if(!(e1_3&0xffffu)){
       if(!e1_3){hit_lo|=0x8u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x97a48a31u)){hit_hi|=0x8u;}
      }
      PFX_LIM(); np++; {u32 e4_19=r46_eval_eq19(&o,0x9725aa31u); if(!(e4_19&0xffffu)){
       if(!e4_19){hit_lo|=0x80000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x97a4aa31u)){hit_hi|=0x80000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_11=r46_eval_eq19(&o,0x9f39ce31u); if(!(e3_11&0x1fffu)){
      if(!(e3_11&0xffffu)){
       if(!e3_11){hit_lo|=0x800u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9fb8ce31u)){hit_hi|=0x800u;}
      }
      PFX_LIM(); np++; {u32 e4_27=r46_eval_eq19(&o,0x9f39ee31u); if(!(e4_27&0xffffu)){
       if(!e4_27){hit_lo|=0x8000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9fb8ee31u)){hit_hi|=0x8000000u;}
      }}
     }}
    }
    PFX_LIM(); np++; {u32 e2_7=r46_eval_eq19(&o,0x97258b31u); if(!(e2_7&0x3ffu)){
     if(!(e2_7&0x1fffu)){
      if(!(e2_7&0xffffu)){
       if(!e2_7){hit_lo|=0x80u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x97a48b31u)){hit_hi|=0x80u;}
      }
      PFX_LIM(); np++; {u32 e4_23=r46_eval_eq19(&o,0x9725ab31u); if(!(e4_23&0xffffu)){
       if(!e4_23){hit_lo|=0x800000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x97a4ab31u)){hit_hi|=0x800000u;}
      }}
     }
     PFX_LIM(); np++; {u32 e3_15=r46_eval_eq19(&o,0x9f39cf31u); if(!(e3_15&0x1fffu)){
      if(!(e3_15&0xffffu)){
       if(!e3_15){hit_lo|=0x8000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9fb8cf31u)){hit_hi|=0x8000u;}
      }
      PFX_LIM(); np++; {u32 e4_31=r46_eval_eq19(&o,0x9f39ef31u); if(!(e4_31&0xffffu)){
       if(!e4_31){hit_lo|=0x80000000u;} PFX_LIM(); np++; if(!r46_eval_eq19(&o,0x9fb8ef31u)){hit_hi|=0x80000000u;}
      }}
     }}
    }}
   }}
  }}
  res.mask=((u64)hit_hi<<32u)|(u64)hit_lo; res.npfx=np; return res;
}
#undef PFX_LIM

/* Pure u32/u64 BitWave SWAR forward & backward adjoint steps (for eq17 & eq16 ONLY) */
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                  u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, gx = g1 ^ g2;
    u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 p_odd32 = p_odd | (p_odd << 16u), t1_32 = t1 | (t1 << 16u), t2_32 = t2 | (t2 << 16u);
    u32 is_O = O_lanes & p_odd32, act = (E_lanes & ~p_odd32) | is_O;
    u32 u1 = t1_32 ^ is_O, u2 = t2_32 ^ (t1_32 & is_O);
    u32 an2 = act & ~u2, ay2 = act & u2;
    u32 m00 = an2 & ~u1, m01 = an2 & u1, m10 = ay2 & ~u1, m11 = ay2 & u1;
    u32 nxt_lo = (m00 & 0xFFFFu) | (m11 >> 16u) | ((m01 << 16u) | (m00 & 0xFFFF0000u));
    u32 nxt_hi = (m10 & 0xFFFFu) | (m01 >> 16u) | ((m11 << 16u) | (m10 & 0xFFFF0000u));
    u64 nxt = (u64)nxt_lo | ((u64)nxt_hi << 32u);
    if (u == 0u) {
        nxt = ba1 ? nxt : ((nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL);
        nxt = ba2 ? nxt : ((nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL);
        nxt = be1 ? nxt : ((nxt | (nxt >> 2u)) & 0x3333333333333333ULL);
        nxt = be2 ? nxt : ((nxt | (nxt >> 1u)) & 0x5555555555555555ULL);
    } else {
        nxt = ba1 ? ((nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL) : nxt;
        nxt = ba2 ? ((nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL) : nxt;
        nxt = be1 ? ((nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL) : nxt;
        nxt = be2 ? ((nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL) : nxt;
    }
    return nxt;
}

ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                      u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        { u64 t = v & 0x5555555555555555ULL; v = be2 ? v : (t | (t << 1u)); }
        { u64 t = v & 0x3333333333333333ULL; v = be1 ? v : (t | (t << 2u)); }
        { u64 t = v & 0x0F0F0F0F0F0F0F0FULL; v = ba2 ? v : (t | (t << 4u)); }
        { u64 t = v & 0x00FF00FF00FF00FFULL; v = ba1 ? v : (t | (t << 8u)); }
    } else {
        { u64 t = v & 0xAAAAAAAAAAAAAAAAULL; v = be2 ? (t | (t >> 1u)) : v; }
        { u64 t = v & 0xCCCCCCCCCCCCCCCCULL; v = be1 ? (t | (t >> 2u)) : v; }
        { u64 t = v & 0xF0F0F0F0F0F0F0F0ULL; v = ba2 ? (t | (t >> 4u)) : v; }
        { u64 t = v & 0xFF00FF00FF00FF00ULL; v = ba1 ? (t | (t >> 8u)) : v; }
    }
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, gx = g1 ^ g2;
    u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 v0 = (u32)(v & 0xFFFFULL), v1 = (u32)((v >> 16u) & 0xFFFFULL);
    u32 v2 = (u32)((v >> 32u) & 0xFFFFULL), v3 = (u32)((v >> 48u) & 0xFFFFULL);
    u32 m00 = ((~t2) & (~t1)) & 0xFFFFu, m01 = ((~t2) & t1) & 0xFFFFu;
    u32 m10 = (t2 & (~t1)) & 0xFFFFu,    m11 = (t2 & t1) & 0xFFFFu;
    u32 c0  = ((~p_odd) & 0xFFFFu) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
    u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
    u32 c2  = ((~p_odd) & 0xFFFFu) & mid;
    u32 c1  = p_odd & mid;
    u32 c3  = p_odd & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u32 br_m  = br ? 0xFFFFu : 0u;
    u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u;
    u32 A0    = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u;
    u32 B0    = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u;
    u32 C0    = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u;
    u32 D0    = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    st.cur = bw_lsb_step_u32(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
           | bw_lsb_step_u32(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}

ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
    bw_stream_t st;
    st.a1_mb = eq.a1p & eq.a1q; st.a1_mx = eq.a1p ^ eq.a1q;
    st.a2_mb = eq.a2p & eq.a2q; st.a2_mx = eq.a2p ^ eq.a2q;
    st.e1_cb = eq.e1p & eq.e1q; st.e1_ce = ~eq.e1p;
    st.e2_cb = eq.e2p & eq.e2q; st.e2_ce = ~eq.e2p;
    st.ca1 = eq.CA1; st.ca2 = eq.CA2; st.ce1 = eq.CE1; st.ce2 = eq.CE2; st.rhs = eq.rhs;
    st.cur = 1ULL << 32u;
    return st;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1_free_u32(st);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Constant-shift pure-u32/u64 SWAR + exact adjoint multi-root extractor for eq17 (fmode=17u) and eq16 (fmode=16u) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, w256_u32_t *out_w, u32 out_cap, u32 d_max, u32 max_iters) {
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    g_ext_reach[0].v = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m  = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 A0    = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 B0    = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 C0    = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 D0    = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        cur = bw_lsb_step_u32(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u32(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
        a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
        e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
        e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
        ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
        ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
        a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
        e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
        e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
        ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
        ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m  = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 A0    = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 B0    = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 C0    = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 D0    = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev = bw_lsb_rev_step_u32(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u32(vnext, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 17u) {
                ok = (((ds0_add(w, R46_DW17) + R46_DW16) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 16u) {
                ok = (((ds0_add(w, R46_DW16) + R46_DW15 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) out_w[cnt++].v = w;
            sp--; acc <<= 1u;
            a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
            a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
            e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
            e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
            ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
            ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
                a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
                e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
                e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
                ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
                ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((u + 1u) << 6u) | s);
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
                acc = (acc >> 1u) | (u << 31u);
                a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
                a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
                e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
                e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
                ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
                ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
            }
        }
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Exact zero-RAM full-2^32 pure-CH + ds0-fiber solver (K_f=2: r=13, r=12; ZERO DFS cap, 0.0000e+00 cap loss!) */
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a, u32 er_b, u32 el_a, u32 el_b,
                                      u32 cer_md, u32 cel, u32 rhs, u32 dW, u32 ytgt, u32 start_w) {
    root1_t res; res.ok = 0u; res.w = 0u;
    u32 ner_a = ~er_a, nel_a = ~el_a;
    u32 er_ab = er_a & er_b, el_ab = el_a & el_b;
    u32 w = start_w;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 ch_r = er_ab ^ (ner_a & (cer_md - w));
            u32 ch_l = el_ab ^ (nel_a & (cel - w));
            if ((ch_r - ch_l) == rhs && (((ds0_add(w, dW) - ytgt) & P1_FIBER_MASK) == 0u)) {
                res.ok = 1u; res.w = w; return res;
            }
            w++;
        }
    }
    return res;
}

/* Exact zero-RAM full-2^32 witness loop for ZERO-STATE-EQ W[11] in F_11(d11, R46_T11) (0 cap loss, K_f=1!) */
LOCAL_NOINLINE root1_t find_f11_wit(u32 d11, u32 tgt, u32 start_w) {
    root1_t res; res.ok = 0u; res.w = 0u;
    u32 w = start_w;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        for (u32 lo = 0u; lo < 65536u; lo++) {
            if (((ds0_add(w, d11) - tgt) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w; return res;
            }
            w++;
        }
    }
    return res;
}

/* Exact R=46 v2 Phase-1 core verifier (r=10..22 -> S_23 in CORE_b31, W[0..32] FIPS-180-4 exact!) */
LOCAL_NOINLINE u32 verify_phase1_core_r46(const u32 S10[8], const u32 WL[16], const u32 WR[16],
                                          u32 w16_core, u32 w17_core, u32 w18_core, u32 w20_core) {
    u32 L[8], R[8];
    L[0]=S10[0]; L[1]=S10[1]; L[2]=S10[2]; L[3]=S10[3]; L[4]=S10[4]; L[5]=S10[5]; L[6]=S10[6]; L[7]=S10[7];
    R[0]=S10[0]; R[1]=S10[1]; R[2]=S10[2]; R[3]=S10[3]; R[4]=S10[4]; R[5]=S10[5]; R[6]=S10[6]; R[7]=S10[7];
#define V46_STEP(kval, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
    } while (0)
    V46_STEP(SHA256_K_10, WL[10], WR[10]); V46_STEP(SHA256_K_11, WL[11], WR[11]); V46_STEP(SHA256_K_12, WL[12], WR[12]);
    V46_STEP(SHA256_K_13, WL[13], WR[13]); V46_STEP(SHA256_K_14, WL[14], WR[14]); V46_STEP(SHA256_K_15, WL[15], WR[15]);
    V46_STEP(SHA256_K_16, w16_core,    w16_core    + R46_DW16);
    V46_STEP(SHA256_K_17, w17_core,    w17_core    + R46_DW17);
    V46_STEP(SHA256_K_18, w18_core,    w18_core    + R46_DW18);
    V46_STEP(SHA256_K_19, R46_W19_PIN, R46_W19_PIN + R46_DW19);
    V46_STEP(SHA256_K_20, w20_core,    w20_core    + R46_DW20);
    V46_STEP(SHA256_K_21, R46_W21_PIN, R46_W21_PIN + R46_DW21);
    V46_STEP(SHA256_K_22, R46_W22_REF, R46_W22_REF + B31_DK);
#undef V46_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A21) ^ CORE_A1_21) | ((R[2] & CORE_M_A21) ^ CORE_A2_21) | ((L[2] ^ R[2]) ^ CORE_M_A21);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E22) ^ CORE_E1_22) | ((R[5] & CORE_M_E22) ^ CORE_E2_22) | ((L[5] ^ R[5]) ^ CORE_M_E22);
    bad |= ((L[6] & CORE_M_E21) ^ CORE_E1_21) | ((R[6] & CORE_M_E21) ^ CORE_E2_21) | ((L[6] ^ R[6]) ^ CORE_M_E21);
    bad |= ((L[7] - R[7]) ^ CORE_DE20);
    bad |= ((L[0] - R46_W22_REF) ^ RING_CA) | ((L[4] - R46_W22_REF) ^ RING_CE);
    if (bad != 0u) return 0u;

    u32 w23 = 0x11111111u, w24 = 0x22222222u, w25 = 0x33333333u;
    u32 w9 = w25         - s1(w23)        - w18_core - s0(WL[10]);
    u32 w8 = w24         - s1(R46_W22_REF)- w17_core - s0(w9);
    u32 w7 = w23         - s1(R46_W21_PIN)- w16_core - s0(w8);
    u32 w6 = R46_W22_REF - s1(w20_core)   - WL[15]   - s0(w7);
    u32 w5 = R46_W21_PIN - s1(R46_W19_PIN)- WL[14]   - s0(w6);
    u32 w4 = w20_core    - s1(w18_core)   - WL[13]   - s0(w5);
    u32 w3 = R46_W19_PIN - s1(w17_core)   - WL[12]   - s0(w4);
    u32 w2 = w18_core    - s1(w16_core)   - WL[11]   - s0(w3);
    u32 w1 = w17_core    - s1(WL[15])     - WL[10]   - s0(w2);
    u32 w0 = w16_core    - s1(WL[14])     - w9       - s0(w1);
    u32 ML[33], MR[33];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3;
    ML[4]=w4; MR[4]=w4; ML[5]=w5; MR[5]=w5; ML[6]=w6; MR[6]=w6; ML[7]=w7; MR[7]=w7;
    ML[8]=w8; MR[8]=w8; ML[9]=w9; MR[9]=w9;
    ML[10]=WL[10]; MR[10]=WR[10]; ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12];
    ML[13]=WL[13]; MR[13]=WR[13]; ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
#define EXP33(t) do { \
        ML[(t)] = s1(ML[(t)-2]) + ML[(t)-7] + s0(ML[(t)-15]) + ML[(t)-16]; \
        MR[(t)] = s1(MR[(t)-2]) + MR[(t)-7] + s0(MR[(t)-15]) + MR[(t)-16]; \
    } while (0)
    EXP33(16); EXP33(17); EXP33(18); EXP33(19); EXP33(20); EXP33(21); EXP33(22); EXP33(23);
    EXP33(24); EXP33(25); EXP33(26); EXP33(27); EXP33(28); EXP33(29); EXP33(30); EXP33(31); EXP33(32);
#undef EXP33
    u32 sbad = 0u;
    sbad |= ((MR[16] - ML[16]) ^ R46_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ R46_DW17) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) ^ R46_DW18) & P1_FIBER_MASK;
    sbad |= ((MR[19] - ML[19]) ^ R46_DW19) & P1_FIBER_MASK;
    sbad |= ((MR[20] - ML[20]) ^ R46_DW20) & P1_FIBER_MASK;
    sbad |= ((MR[21] - ML[21]) ^ R46_DW21) & P1_FIBER_MASK;
    sbad |= ((MR[22] - ML[22]) ^ B31_DK)   & P1_FIBER_MASK;
    sbad |= ((MR[23] - ML[23]) | (MR[24] - ML[24]) | (MR[25] - ML[25]) | (MR[26] - ML[26])) & P1_FIBER_MASK;
    sbad |= ((MR[27] - ML[27]) | (MR[28] - ML[28]) | (MR[29] - ML[29]) | (MR[30] - ML[30])) & P1_FIBER_MASK;
    sbad |= ((MR[31] - ML[31]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= (MR[32] - ML[32]) & P1_FIBER_MASK;
    sbad |= ((ds0_add(w18_core, R46_DW18) + R46_DW17 + IMG_DS1_K4) | (ds1_add(w18_core, R46_DW18) - (R46_DW20 - R46_DW13))) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[10], R46_DW10) - R46_NEG_DW18) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[11], WR[11] - WL[11]) - R46_T11) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;
    return 1u;
}

ALWAYS_INLINE u32 phase1_scan_r16_buf(f18_surv_t sv, u32 AL10, u32 AR10, u32 A9, u32 EL14, u32 ER14,
                                      u32 EL13, u32 ER13, u32 T1_13_L, u32 T1_13_R, u32 T1_12_L, u32 T1_12_R,
                                      u32 CE12_L, u32 CE12_R, u32 w17, u32 dW12, u32 y13, u32 n16) {
    for (u32 i16 = 0u; i16 < n16 && g_win_n_r13 < P1_CAP_R13 && g_win_n_f11 < P1_CAP_F11; i16++) {
        u32 w16 = g_r16_buf[i16].v;
        u32 EL12 = CE12_L - w16, ER12 = CE12_R - (w16 + R46_DW16);
        u32 A8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
        if (A8 != AR8) continue;
        u32 T1_11_L = sv.AL11 - S0(AL10) - MAJ(AL10, A9, A8);
        u32 T1_11_R = sv.AR11 - S0(AR10) - MAJ(AR10, A9, A8);
        u32 CE11_L  = sv.T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - SHA256_K_15;
        u32 CE11_R  = sv.T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - SHA256_K_15;
        if ((CE11_R - CE11_L - R46_DW15) != (T1_11_R - T1_11_L)) continue;

        /* FIXED W[15] = R46_W15_EXACT */
        u32 w15 = R46_W15_EXACT;
        u32 EL11 = CE11_L - w15, ER11 = CE11_R - (w15 + R46_DW15);
        u32 A7 = EL11 - T1_11_L;
        u32 T1_10_L = AL10 - S0(A9) - MAJ(A9, A8, A7);
        u32 CE10_L  = sv.T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - SHA256_K_14;
        u32 CE10_R  = sv.T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - SHA256_K_14;
        if ((CE10_R - CE10_L - R46_DW14) != R46_DW10) continue;

        /* FIXED W[14] = R46_W14_EXACT */
        u32 w14 = R46_W14_EXACT;
        u32 EL10 = CE10_L - w14, ER10 = CE10_R - (w14 + R46_DW14);
        u32 A6 = EL10 - T1_10_L;
        u32 CE9_L = T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K_13;
        u32 CE9_R = T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - SHA256_K_13;
        if ((CE9_R - CE9_L) != R46_DW13) continue;
        g_win_n_r13++;

        u32 dW11 = R46_DW18 - ds1_add(w16, R46_DW16);
        u32 y12  = (0u - R46_DW20) - dW11;
        u32 rhs13 = (T1_12_R - T1_12_L) - (S1(ER11) - S1(EL11)) - dW12;
        root1_t r13 = find_rch_exact(ER11, ER10, EL11, EL10, CE9_R - R46_DW13, CE9_L, rhs13, R46_DW13, y13, sv.t4);
        if (!r13.ok) continue;
        u32 w13 = r13.w;
        u32 E9 = CE9_L - w13;
        u32 CE8_L = T1_12_L - S1(EL11) - CH(EL11, EL10, E9) - SHA256_K_12;
        u32 CE8_R = T1_12_R - S1(ER11) - CH(ER11, ER10, E9) - SHA256_K_12;
        if ((CE8_R - CE8_L) != dW12) continue;
        if (g_win_n_r12 >= P1_CAP_R12) continue;
        g_win_n_r12++;

        u32 rhs12 = (T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - dW11;
        root1_t r12 = find_rch_exact(ER10, E9, EL10, E9, CE8_R - dW12, CE8_L, rhs12, dW12, y12, sv.t4);
        if (!r12.ok) continue;
        u32 w12 = r12.w;
        u32 E8 = CE8_L - w12;
        u32 CE7_L = T1_11_L - S1(EL10) - CH(EL10, E9, E8) - SHA256_K_11;
        u32 CE7_R = T1_11_R - S1(ER10) - CH(ER10, E9, E8) - SHA256_K_11;
        if ((CE7_R - CE7_L) != dW11) continue;
        g_win_n_f11++;

        /* ZERO STATE EQUATION ON W[11]: exact full-2^32 find_f11_wit (0 cap loss!) */
        root1_t r11 = find_f11_wit(dW11, R46_T11, sv.t4);
        if (!r11.ok) continue;
        u32 w11 = r11.w;
        u32 E7 = CE7_L - w11;
        u32 E6 = T1_10_L - S1(E9) - CH(E9, E8, E7) - SHA256_K_10 - R46_W10_WIT;

        u32 S10[8] = {A9, A8, A7, A6, E9, E8, E7, E6};
        u32 WL[16] = {0u,0u,0u,0u,0u,0u,0u,0u,0u,0u, R46_W10_WIT, w11, w12, w13, w14, w15};
        u32 WR[16] = {0u,0u,0u,0u,0u,0u,0u,0u,0u,0u, R46_W10_WIT + R46_DW10, w11 + dW11,
                       w12 + dW12, w13 + R46_DW13, w14 + R46_DW14, w15 + R46_DW15};
        if (!verify_phase1_core_r46(S10, WL, WR, w16, w17, sv.w18, sv.w20)) continue;

        if (g_ncores == 0u) {
            u32 T1_9 = A9 - S0(A8) - MAJ(A8, A7, A6), A5 = E9 - T1_9;
            u32 T1_8 = A8 - S0(A7) - MAJ(A7, A6, A5), A4 = E8 - T1_8;
            u32 T1_7 = A7 - S0(A6) - MAJ(A6, A5, A4), A3 = E7 - T1_7;
            u32 T1_6 = A6 - S0(A5) - MAJ(A5, A4, A3), A2 = E6 - T1_6;
            u32 T1_5 = A5 - S0(A4) - MAJ(A4, A3, A2);
            u32 C_a1 = (T1_9 - S1(E8) - CH(E8, E7, E6) - SHA256_K_9) - T1_5;
            g_c_A2 = A2; g_c_A3 = A3; g_c_A4 = A4; g_c_A5 = A5;
            g_c_A6 = A6; g_c_A7 = A7; g_c_A8 = A8; g_c_A9 = A9;
            g_c_WL_11 = w11; g_c_WL_12 = w12; g_c_WL_13 = w13;
            g_c_W16 = w16; g_c_W17 = w17; g_c_W18 = sv.w18; g_c_W20 = sv.w20;
            g_c_DW11 = dW11; g_c_DW12 = dW12;
            g_c_CR_BASE = w16 - s1(R46_W14_EXACT) - C_a1;
            g_ncores = 1u;
            return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_close_f18_survivor(void) {
    f18_surv_t sv = g_surv_f18;
    u32 EL14 = sv.CE14_L - sv.w18, ER14 = sv.CE14_R - (sv.w18 + R46_DW18);
    u32 AL10 = EL14 - sv.T1_14_L,  AR10 = ER14 - sv.T1_14_R;
    if ((AR10 - AL10) != R46_DW10) return 0u;
    u32 T1_13_L = sv.AL13 - S0(sv.AL12) - MAJ(sv.AL12, sv.AL11, AL10);
    u32 T1_13_R = sv.AR13 - S0(sv.AR12) - MAJ(sv.AR12, sv.AR11, AR10);
    u32 CE13_L  = sv.T1_17_L - S1(sv.EL16) - CH(sv.EL16, sv.EL15, EL14) - SHA256_K_17;
    u32 CE13_R  = sv.T1_17_R - S1(sv.ER16) - CH(sv.ER16, sv.ER15, ER14) - SHA256_K_17;

    u32 rhs17 = ((sv.AR12 - sv.AL12) - (S0(sv.AR11) - S0(sv.AL11))) - ((sv.T1_16_R - sv.T1_16_L) - (S1(sv.ER15) - S1(sv.EL15)) - R46_DW16);
    lsbeq_t eq17 = {sv.AR11, AR10, sv.AL11, AL10, sv.ER15, ER14, sv.EL15, EL14, CE13_R - T1_13_R - R46_DW17, CE13_L - T1_13_L, CE13_R - R46_DW17, CE13_L, rhs17};
    if (!bitwave_lsb_exists_full(eq17)) return 0u;
    u32 n17 = extract_lsbeq_fiber(eq17, 17u, g_r17_buf, P1_OUT_CAP_R17, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);

    for (u32 i17 = 0u; i17 < n17 && g_win_n_eq16 < P1_CAP_EQ16 && g_win_n_f11 < P1_CAP_F11; i17++) {
        u32 w17 = g_r17_buf[i17].v;
        u32 EL13 = CE13_L - w17, ER13 = CE13_R - (w17 + R46_DW17);
        u32 A9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
        if (A9 != AR9) continue;
        u32 T1_12_L = sv.AL12 - S0(sv.AL11) - MAJ(sv.AL11, AL10, A9);
        u32 T1_12_R = sv.AR12 - S0(sv.AR11) - MAJ(sv.AR11, AR10, A9);
        u32 CE12_L  = sv.T1_16_L - S1(sv.EL15) - CH(sv.EL15, EL14, EL13) - SHA256_K_16;
        u32 CE12_R  = sv.T1_16_R - S1(sv.ER15) - CH(sv.ER15, ER14, ER13) - SHA256_K_16;
        u32 rhs16   = ((sv.AR11 - sv.AL11) - (S0(AR10) - S0(AL10))) - ((sv.T1_15_R - sv.T1_15_L) - (S1(ER14) - S1(EL14)) - R46_DW15);
        lsbeq_t eq16 = {AR10, A9, AL10, A9, ER14, ER13, EL14, EL13, CE12_R - T1_12_R - R46_DW16, CE12_L - T1_12_L, CE12_R - R46_DW16, CE12_L, rhs16};
        if (!bitwave_lsb_exists_full(eq16)) continue;
        g_win_n_eq16++;
        u32 n16 = extract_lsbeq_fiber(eq16, 16u, g_r16_buf, P1_OUT_CAP_R16, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
        u32 dW12 = R46_DW19 - ds1_add(w17, R46_DW17);
        u32 y13  = (0u - R46_DW21) - dW12;
        if (phase1_scan_r16_buf(sv, AL10, AR10, A9, EL14, ER14, EL13, ER13, T1_13_L, T1_13_R, T1_12_L, T1_12_R, CE12_L, CE12_R, w17, dW12, y13, n16)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
    const u32 A22   = RING_CA + R46_W22_REF, E22 = RING_CE + R46_W22_REF;
    const u32 KW22L = SHA256_K_22 + R46_W22_REF, KW22R = SHA256_K_22 + (R46_W22_REF + B31_DK);
    const u32 KW21L = SHA256_K_21 + R46_W21_PIN, KW21R = SHA256_K_21 + (R46_W21_PIN + R46_DW21);
    const u32 KW19L = SHA256_K_19 + R46_W19_PIN, KW19R = SHA256_K_19 + (R46_W19_PIN + R46_DW19);
    const u32 K20R  = SHA256_K_20 + R46_DW20;

    u32 n_f18 = 0u;
    u64 rem_bs64 = P1_WIN_CAP_BS64, rem_lo7 = P1_WIN_CAP_LO7;
    u64 rem_pfx  = P1_WIN_CAP_PFX,  rem_eq19 = P1_WIN_CAP_EQ19;
    g_win_n_eq16 = 0u; g_win_n_r13 = 0u; g_win_n_r12 = 0u; g_win_n_f11 = 0u;

    for (u32 sup = 0u; sup < P1_WIN_SUPER  && n_f18 < P1_CAP_F18; sup++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_f18 < P1_CAP_F18; blk++) {
    for (u32 tr  = 0u; tr  < P1_WIN_TRIALS && n_f18 < P1_CAP_F18; tr++) {
        u256_t rv = sha256_ctr256(1u);
        u32 u0  = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2  = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4b = (u32)(rv.w2) & 0x03FFFFF0u, u5 = (u32)(rv.w2 >> 32u);
        u32 t4  = (u32)(rv.w3);

        /* Hoisted base init + top-6-bit broadcasts shared across 16 lo26 x 64 top6 = 1,024 outers! */
        u32 A21  = (u0 & ~CORE_XA) | RING_APM;
        u32 db   = u1 & ~CORE_M_A21, AL20 = db | CORE_A1_21, AR20 = db | CORE_A2_21;
        u32 gb   = u2 & ~CORE_M_E22, EL21 = gb | CORE_E1_22, ER21 = gb | CORE_E2_22;
        u32 hb   = u3 & ~CORE_M_E21, EL20 = hb | CORE_E1_21, ER20 = hb;
        u32 AL19 = u5, AR19 = AL19 ^ B31_DK;
        u32 a22s = A22 - S0(A21);
        u32 T1_22_L = a22s - MAJ(A21, AL20, AL19), T1_22_R = a22s - MAJ(A21, AR20, AR19);
        u32 AL18 = E22 - T1_22_L, AR18 = E22 - T1_22_R;
        u32 T1_21_L = A21 - (S0(AL20) + MAJ(AL20, AL19, AL18)), T1_21_R = A21 - (S0(AR20) + MAJ(AR20, AR19, AR18));
        u32 AL17 = EL21 - T1_21_L, AR17 = ER21 - T1_21_R;
        u32 T1_20_L = AL20 - (S0(AL19) + MAJ(AL19, AL18, AL17)), T1_20_R = AR20 - (S0(AR19) + MAJ(AR19, AR18, AR17));
        u32 AL16 = EL20 - T1_20_L, AR16 = ER20 - T1_20_R;
        u32 T1_19_L = AL19 - (S0(AL18) + MAJ(AL18, AL17, AL16)), T1_19_R = AR19 - (S0(AR18) + MAJ(AR18, AR17, AR16));
        u32 cEL18_b = T1_22_L - S1(EL21) - (EL21 & EL20) - KW22L;
        u32 cER18_b = T1_22_R - S1(ER21) - (ER21 & ER20) - KW22R;
        u32 ne21L = ~EL21, ne21R = ~ER21;
        u32 s1_el20 = S1(EL20) + KW21L, s1_er20 = S1(ER20) + KW21R;
        u32 cEL17_b = T1_21_L - s1_el20, cER17_b = T1_21_R - s1_er20;
        u32 s0_al17 = S0(AL17), s0_ar17 = S0(AR17), s0_al16 = S0(AL16), s0_ar16 = S0(AR16);
        u32 m18xL = AL17 ^ AL16, m18aL = AL17 & AL16, m18xR = AR17 ^ AR16, m18aR = AR17 & AR16;

        r46v2_d1a_hoist_t h;
        h.ne21L[0u]=(((ne21L>>26u)&1u)!=0u)?~0ULL:0ULL; h.ne21L[1u]=(((ne21L>>27u)&1u)!=0u)?~0ULL:0ULL; h.ne21L[2u]=(((ne21L>>28u)&1u)!=0u)?~0ULL:0ULL; h.ne21L[3u]=(((ne21L>>29u)&1u)!=0u)?~0ULL:0ULL; h.ne21L[4u]=(((ne21L>>30u)&1u)!=0u)?~0ULL:0ULL; h.ne21L[5u]=(((ne21L>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.ne21R[0u]=(((ne21R>>26u)&1u)!=0u)?~0ULL:0ULL; h.ne21R[1u]=(((ne21R>>27u)&1u)!=0u)?~0ULL:0ULL; h.ne21R[2u]=(((ne21R>>28u)&1u)!=0u)?~0ULL:0ULL; h.ne21R[3u]=(((ne21R>>29u)&1u)!=0u)?~0ULL:0ULL; h.ne21R[4u]=(((ne21R>>30u)&1u)!=0u)?~0ULL:0ULL; h.ne21R[5u]=(((ne21R>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.cEL18[0u]=(((cEL18_b>>26u)&1u)!=0u)?~0ULL:0ULL; h.cEL18[1u]=(((cEL18_b>>27u)&1u)!=0u)?~0ULL:0ULL; h.cEL18[2u]=(((cEL18_b>>28u)&1u)!=0u)?~0ULL:0ULL; h.cEL18[3u]=(((cEL18_b>>29u)&1u)!=0u)?~0ULL:0ULL; h.cEL18[4u]=(((cEL18_b>>30u)&1u)!=0u)?~0ULL:0ULL; h.cEL18[5u]=(((cEL18_b>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.cER18[0u]=(((cER18_b>>26u)&1u)!=0u)?~0ULL:0ULL; h.cER18[1u]=(((cER18_b>>27u)&1u)!=0u)?~0ULL:0ULL; h.cER18[2u]=(((cER18_b>>28u)&1u)!=0u)?~0ULL:0ULL; h.cER18[3u]=(((cER18_b>>29u)&1u)!=0u)?~0ULL:0ULL; h.cER18[4u]=(((cER18_b>>30u)&1u)!=0u)?~0ULL:0ULL; h.cER18[5u]=(((cER18_b>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.EL20[0u]=(((EL20>>26u)&1u)!=0u)?~0ULL:0ULL; h.EL20[1u]=(((EL20>>27u)&1u)!=0u)?~0ULL:0ULL; h.EL20[2u]=(((EL20>>28u)&1u)!=0u)?~0ULL:0ULL; h.EL20[3u]=(((EL20>>29u)&1u)!=0u)?~0ULL:0ULL; h.EL20[4u]=(((EL20>>30u)&1u)!=0u)?~0ULL:0ULL; h.EL20[5u]=(((EL20>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.ER20[0u]=(((ER20>>26u)&1u)!=0u)?~0ULL:0ULL; h.ER20[1u]=(((ER20>>27u)&1u)!=0u)?~0ULL:0ULL; h.ER20[2u]=(((ER20>>28u)&1u)!=0u)?~0ULL:0ULL; h.ER20[3u]=(((ER20>>29u)&1u)!=0u)?~0ULL:0ULL; h.ER20[4u]=(((ER20>>30u)&1u)!=0u)?~0ULL:0ULL; h.ER20[5u]=(((ER20>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.cEL17[0u]=(((cEL17_b>>26u)&1u)!=0u)?~0ULL:0ULL; h.cEL17[1u]=(((cEL17_b>>27u)&1u)!=0u)?~0ULL:0ULL; h.cEL17[2u]=(((cEL17_b>>28u)&1u)!=0u)?~0ULL:0ULL; h.cEL17[3u]=(((cEL17_b>>29u)&1u)!=0u)?~0ULL:0ULL; h.cEL17[4u]=(((cEL17_b>>30u)&1u)!=0u)?~0ULL:0ULL; h.cEL17[5u]=(((cEL17_b>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.cER17[0u]=(((cER17_b>>26u)&1u)!=0u)?~0ULL:0ULL; h.cER17[1u]=(((cER17_b>>27u)&1u)!=0u)?~0ULL:0ULL; h.cER17[2u]=(((cER17_b>>28u)&1u)!=0u)?~0ULL:0ULL; h.cER17[3u]=(((cER17_b>>29u)&1u)!=0u)?~0ULL:0ULL; h.cER17[4u]=(((cER17_b>>30u)&1u)!=0u)?~0ULL:0ULL; h.cER17[5u]=(((cER17_b>>31u)&1u)!=0u)?~0ULL:0ULL;
        h.T1_19L[0u]=(((T1_19_L>>26u)&1u)!=0u)?~0ULL:0ULL; h.T1_19L[1u]=(((T1_19_L>>27u)&1u)!=0u)?~0ULL:0ULL; h.T1_19L[2u]=(((T1_19_L>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.T1_19R[0u]=(((T1_19_R>>26u)&1u)!=0u)?~0ULL:0ULL; h.T1_19R[1u]=(((T1_19_R>>27u)&1u)!=0u)?~0ULL:0ULL; h.T1_19R[2u]=(((T1_19_R>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.AL18[0u]=(((AL18>>26u)&1u)!=0u)?~0ULL:0ULL; h.AL18[1u]=(((AL18>>27u)&1u)!=0u)?~0ULL:0ULL; h.AL18[2u]=(((AL18>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.AR18[0u]=(((AR18>>26u)&1u)!=0u)?~0ULL:0ULL; h.AR18[1u]=(((AR18>>27u)&1u)!=0u)?~0ULL:0ULL; h.AR18[2u]=(((AR18>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.s0a17L[0u]=(((s0_al17>>26u)&1u)!=0u)?~0ULL:0ULL; h.s0a17L[1u]=(((s0_al17>>27u)&1u)!=0u)?~0ULL:0ULL; h.s0a17L[2u]=(((s0_al17>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.s0a17R[0u]=(((s0_ar17>>26u)&1u)!=0u)?~0ULL:0ULL; h.s0a17R[1u]=(((s0_ar17>>27u)&1u)!=0u)?~0ULL:0ULL; h.s0a17R[2u]=(((s0_ar17>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.m18xL[0u]=(((m18xL>>26u)&1u)!=0u)?~0ULL:0ULL; h.m18xL[1u]=(((m18xL>>27u)&1u)!=0u)?~0ULL:0ULL; h.m18xL[2u]=(((m18xL>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.m18aL[0u]=(((m18aL>>26u)&1u)!=0u)?~0ULL:0ULL; h.m18aL[1u]=(((m18aL>>27u)&1u)!=0u)?~0ULL:0ULL; h.m18aL[2u]=(((m18aL>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.m18xR[0u]=(((m18xR>>26u)&1u)!=0u)?~0ULL:0ULL; h.m18xR[1u]=(((m18xR>>27u)&1u)!=0u)?~0ULL:0ULL; h.m18xR[2u]=(((m18xR>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.m18aR[0u]=(((m18aR>>26u)&1u)!=0u)?~0ULL:0ULL; h.m18aR[1u]=(((m18aR>>27u)&1u)!=0u)?~0ULL:0ULL; h.m18aR[2u]=(((m18aR>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.AL17[0u]=(((AL17>>26u)&1u)!=0u)?~0ULL:0ULL; h.AL17[1u]=(((AL17>>27u)&1u)!=0u)?~0ULL:0ULL; h.AL17[2u]=(((AL17>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.AR17[0u]=(((AR17>>26u)&1u)!=0u)?~0ULL:0ULL; h.AR17[1u]=(((AR17>>27u)&1u)!=0u)?~0ULL:0ULL; h.AR17[2u]=(((AR17>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.s0a16L[0u]=(((s0_al16>>26u)&1u)!=0u)?~0ULL:0ULL; h.s0a16L[1u]=(((s0_al16>>27u)&1u)!=0u)?~0ULL:0ULL; h.s0a16L[2u]=(((s0_al16>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.s0a16R[0u]=(((s0_ar16>>26u)&1u)!=0u)?~0ULL:0ULL; h.s0a16R[1u]=(((s0_ar16>>27u)&1u)!=0u)?~0ULL:0ULL; h.s0a16R[2u]=(((s0_ar16>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.AL16[0u]=(((AL16>>26u)&1u)!=0u)?~0ULL:0ULL; h.AL16[1u]=(((AL16>>27u)&1u)!=0u)?~0ULL:0ULL; h.AL16[2u]=(((AL16>>28u)&1u)!=0u)?~0ULL:0ULL;
        h.AR16[0u]=(((AR16>>26u)&1u)!=0u)?~0ULL:0ULL; h.AR16[1u]=(((AR16>>27u)&1u)!=0u)?~0ULL:0ULL; h.AR16[2u]=(((AR16>>28u)&1u)!=0u)?~0ULL:0ULL;

        u32 lim_bs64 = (rem_bs64 < 16ULL)    ? (u32)rem_bs64 : 16u;
        u32 lim_lo7  = (rem_lo7  < 1024ULL)  ? (u32)rem_lo7  : 1024u;
        u32 lim_pfx  = (rem_pfx  < 65536ULL) ? (u32)rem_pfx  : 65536u;
        u32 lim_eq   = (rem_eq19 < 65536ULL) ? (u32)rem_eq19 : 65536u;
        u32 grp_bs64 = 0u, grp_lo7 = 0u, grp_pfx = 0u, grp_eq = 0u;

        for (u32 mu = 0u; mu < P1_LO26_GRP && n_f18 < P1_CAP_F18; mu++) {
            u32 ER19_0 = u4b + mu, EL19_0 = ER19_0 + CORE_DE20;
            u32 EL18_0 = cEL18_b - (ne21L & EL19_0), ER18_0 = cER18_b - (ne21R & ER19_0);
            u32 ch17L_0 = CH(EL20, EL19_0, EL18_0), ch17R_0 = CH(ER20, ER19_0, ER18_0);
            u32 EL17_0 = cEL17_b - ch17L_0, ER17_0 = cER17_b - ch17R_0;
            u32 AL15_0 = EL19_0 - T1_19_L, AR15_0 = ER19_0 - T1_19_R;
            u32 mj18L_0 = MAJ(AL17, AL16, AL15_0), mj18R_0 = MAJ(AR17, AR16, AR15_0);
            u32 s18L_0 = s0_al17 + mj18L_0, s18R_0 = s0_ar17 + mj18R_0;
            u32 T1_18_L0 = AL18 - s18L_0, T1_18_R0 = AR18 - s18R_0;
            u32 AL14_0 = EL18_0 - T1_18_L0, AR14_0 = ER18_0 - T1_18_R0;
            u32 mj17L_0 = MAJ(AL16, AL15_0, AL14_0), mj17R_0 = MAJ(AR16, AR15_0, AR14_0);
            u32 s17L_0 = s0_al16 + mj17L_0, s17R_0 = s0_ar16 + mj17R_0;
            u32 T1_17_L0 = AL17 - s17L_0, T1_17_R0 = AR17 - s17R_0;
            u32 AL13_0 = EL17_0 - T1_17_L0, AR13_0 = ER17_0 - T1_17_R0;

            /* Pure bitwise bit-0 fast-kill on lane 0 (shared by ALL 64 top6 lanes AND BOTH {0x1b, 0x31} cosets!) */
            u32 cEL16_0 = T1_20_L - S1(EL19_0) - CH(EL19_0, EL18_0, EL17_0) - SHA256_K_20;
            u32 cER16_0 = T1_20_R - S1(ER19_0) - CH(ER19_0, ER18_0, ER17_0) - K20R;
            u32 T1_16_L0 = AL16 - (S0(AL15_0) + MAJ(AL15_0, AL14_0, AL13_0));
            u32 T1_16_R0 = AR16 - (S0(AR15_0) + MAJ(AR15_0, AR14_0, AR13_0));
            u32 el16_0 = (cEL16_0 - 1u), er16_0 = (cER16_0 - 1u);
            u32 al12_0 = (cEL16_0 - T1_16_L0 - 1u), ar12_0 = (cER16_0 - T1_16_R0 - 1u);
            u32 e15cL0 = T1_19_L - S1(EL18_0) - (EL18_0 & EL17_0) - KW19L;
            u32 e15cR0 = T1_19_R - S1(ER18_0) - (ER18_0 & ER17_0) - KW19R;
            u32 t15cL0 = AL15_0 - S0(AL14_0) - (AL14_0 & AL13_0);
            u32 t15cR0 = AR15_0 - S0(AR14_0) - (AR14_0 & AR13_0);
            u32 el15_0 = e15cL0 ^ ((~EL18_0) & el16_0), er15_0 = e15cR0 ^ ((~ER18_0) & er16_0);
            u32 al11_0 = el15_0 ^ t15cL0 ^ ((AL14_0 ^ AL13_0) & al12_0);
            u32 ar11_0 = er15_0 ^ t15cR0 ^ ((AR14_0 ^ AR13_0) & ar12_0);
            u32 rhs0 = R46_DW10 ^ R46_DW18 ^ (T1_18_L0 ^ T1_18_R0) ^ (S1(ER17_0) ^ S1(EL17_0))
                     ^ (AR14_0 ^ AL14_0) ^ (S0(AR13_0) ^ S0(AL13_0));
            u32 err0 = MAJ(AR13_0, ar12_0, ar11_0) ^ MAJ(AL13_0, al12_0, al11_0)
                     ^ CH(ER17_0, er16_0, er15_0)  ^ CH(EL17_0, el16_0, el15_0) ^ rhs0;
            if ((err0 & 1u) != 0u || grp_bs64 >= lim_bs64) continue;
            grp_bs64++;

            r46v2_lo26_t ls;
            ls.EL19_0 = EL19_0; ls.ER19_0 = ER19_0; ls.EL18_0 = EL18_0; ls.ER18_0 = ER18_0;
            ls.EL17_0 = EL17_0; ls.ER17_0 = ER17_0; ls.AL15_0 = AL15_0; ls.AR15_0 = AR15_0;
            ls.T1_18_L0 = T1_18_L0; ls.T1_18_R0 = T1_18_R0; ls.AL14_0 = AL14_0; ls.AR14_0 = AR14_0;
            ls.T1_17_L0 = T1_17_L0; ls.T1_17_R0 = T1_17_R0; ls.AL13_0 = AL13_0; ls.AR13_0 = AR13_0;
            ls.AL18 = AL18; ls.AR18 = AR18; ls.AL17 = AL17; ls.AR17 = AR17; ls.AL16 = AL16; ls.AR16 = AR16;
            ls.T1_20_L = T1_20_L; ls.T1_20_R = T1_20_R; ls.T1_19_L = T1_19_L; ls.T1_19_R = T1_19_R;
            ls.cEL18_b = cEL18_b; ls.cER18_b = cER18_b; ls.cEL17_b = cEL17_b; ls.cER17_b = cER17_b;
            ls.ne21L = ne21L; ls.ne21R = ne21R; ls.s0_al17 = s0_al17; ls.s0_ar17 = s0_ar17;
            ls.s0_al16 = s0_al16; ls.s0_ar16 = s0_ar16;
            ls.ch17L_0 = ch17L_0; ls.ch17R_0 = ch17R_0; ls.mj18L_0 = mj18L_0; ls.mj18R_0 = mj18R_0;
            ls.s18L_0 = s18L_0; ls.s18R_0 = s18R_0; ls.mj17L_0 = mj17L_0; ls.mj17R_0 = mj17R_0;
            ls.s17L_0 = s17L_0; ls.s17R_0 = s17R_0;

            bs64_dual_t dm = r46v2_p1_u4_top6_eq19_bs64(h, ls);
            u64 m1b = dm.m1b, m31 = dm.m31, any = m1b | m31;
            if (any != 0ULL && grp_lo7 < lim_lo7) {
                for (u32 ln = 0u; ln < 64u; ln++) {
                    if ((any & 1ULL) != 0ULL && grp_lo7 < lim_lo7 && n_f18 < P1_CAP_F18) {
                        u32 d1b = bit_u64_const(m1b, ln), d31 = bit_u64_const(m31, ln);
                        grp_lo7++;
                        u32 ER19 = ER19_0 | (ln << 26u), EL19 = ER19 + CORE_DE20;
                        u32 EL18 = cEL18_b - (ne21L & EL19), ER18 = cER18_b - (ne21R & ER19);
                        u32 EL17 = cEL17_b - CH(EL20, EL19, EL18), ER17 = cER17_b - CH(ER20, ER19, ER18);
                        u32 cEL16 = T1_20_L - S1(EL19) - CH(EL19, EL18, EL17) - SHA256_K_20;
                        u32 cER16 = T1_20_R - S1(ER19) - CH(ER19, ER18, ER17) - K20R;
                        u32 AL15 = EL19 - T1_19_L, AR15 = ER19 - T1_19_R;
                        u32 T1_18_L = AL18 - (s0_al17 + MAJ(AL17, AL16, AL15));
                        u32 T1_18_R = AR18 - (s0_ar17 + MAJ(AR17, AR16, AR15));
                        u32 AL14 = EL18 - T1_18_L, AR14 = ER18 - T1_18_R;
                        u32 T1_17_L = AL17 - (s0_al16 + MAJ(AL16, AL15, AL14));
                        u32 T1_17_R = AR17 - (s0_ar16 + MAJ(AR16, AR15, AR14));
                        u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
                        u32 T1_16_L = AL16 - (S0(AL15) + MAJ(AL15, AL14, AL13));
                        u32 T1_16_R = AR16 - (S0(AR15) + MAJ(AR15, AR14, AR13));
                        u32 T1_14_Lb = AL14 - S0(AL13), T1_14_Rb = AR14 - S0(AR13);
                        u32 CE14_Lb  = T1_18_L - S1(EL17) - SHA256_K_18;
                        u32 CE14_Rb  = T1_18_R - S1(ER17) - SHA256_K_18;
                        u32 cAL12 = cEL16 - T1_16_L, cAR12 = cER16 - T1_16_R;
                        u32 ne18L = ~EL18, ne18R = ~ER18;
                        u32 EL15_cL = T1_19_L - S1(EL18) - (EL18 & EL17) - KW19L;
                        u32 EL15_cR = T1_19_R - S1(ER18) - (ER18 & ER17) - KW19R;
                        u32 T1_15_cL = AL15 - S0(AL14) - (AL14 & AL13);
                        u32 T1_15_cR = AR15 - S0(AR14) - (AR14 & AR13);
                        u32 a1413xL = AL14 ^ AL13, a1413xR = AR14 ^ AR13;
                        u32 rhs19 = R46_DW10 - (CE14_Rb - CE14_Lb - R46_DW18) + (T1_14_Rb - T1_14_Lb);

                        r46v2_outer_t o;
                        o.cEL16 = cEL16; o.cER16 = cER16; o.cAL12 = cAL12; o.cAR12 = cAR12;
                        o.EL15_cL = EL15_cL; o.EL15_cR = EL15_cR; o.ne18L = ne18L; o.ne18R = ne18R;
                        o.T1_15_cL = T1_15_cL; o.T1_15_cR = T1_15_cR; o.a1413xL = a1413xL; o.a1413xR = a1413xR;
                        o.AL13 = AL13; o.AR13 = AR13; o.EL17 = EL17; o.ER17 = ER17; o.rhs19 = rhs19;

                        u32 avail_pfx = lim_pfx - grp_pfx;
                        pfx6_res_t pr = r46v2_eq19_pfx5_dual(o, d1b, d31, avail_pfx);
                        grp_pfx += pr.npfx;
                        if (pr.mask != 0ULL && grp_eq < lim_eq) {
                            u64 m_al = pr.mask;
                            for (u32 j = 0u; j < 64u; j++) {
                                if ((m_al & 1ULL) && grp_eq < lim_eq) {
                                    grp_eq++;
                                    u32 cw20 = 0x16659a9bu;
                                    if (j &  1u) cw20 ^= 0x8040102au;
                                    if (j &  2u) cw20 ^= 0x01000080u;
                                    if (j &  4u) cw20 ^= 0x00000100u;
                                    if (j &  8u) cw20 ^= 0x081c4400u;
                                    if (j & 16u) cw20 ^= 0x00002000u;
                                    if (j & 32u) cw20 ^= 0x00810000u;

                                    u32 EL16 = cEL16 - cw20, ER16 = cER16 - cw20;
                                    u32 AL12 = cAL12 - cw20, AR12 = cAR12 - cw20;
                                    u32 EL15 = EL15_cL - (ne18L & EL16), ER15 = EL15_cR - (ne18R & ER16);
                                    u32 T1_15_L = T1_15_cL - (a1413xL & AL12), T1_15_R = T1_15_cR - (a1413xR & AR12);
                                    u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
                                    u32 T1_14_L = T1_14_Lb - MAJ(AL13, AL12, AL11), T1_14_R = T1_14_Rb - MAJ(AR13, AR12, AR11);
                                    u32 CE14_L  = CE14_Lb  - CH(EL17, EL16, EL15),  CE14_R  = CE14_Rb  - CH(ER17, ER16, ER15);
                                    u32 rhs18   = ((AR13 - AL13) - (S0(AR12) - S0(AL12)))
                                                - ((T1_17_R - T1_17_L) - (S1(ER16) - S1(EL16)) - R46_DW17);
                                    u32 ca1 = CE14_R - T1_14_R - R46_DW18, ca2 = CE14_L - T1_14_L;
                                    u32 ce1 = CE14_R - R46_DW18,           ce2 = CE14_L;
                                    u32 mar_b = AR12 & AR11, mar_x = AR12 ^ AR11;
                                    u32 mal_b = AL12 & AL11, mal_x = AL12 ^ AL11;
                                    u32 cer_b = ER16 & ER15, cer_e = ~ER16;
                                    u32 cel_b = EL16 & EL15, cel_e = ~EL16;

                                    u32 w18 = 0xe75aa2f2u;
                                    u32 hit18 = 0u, win_w18 = 0u;
#define CHK_F18_STEP(gx) do { \
                                        w18 ^= (gx); \
                                        u32 mR = mar_b ^ (mar_x & (ca1 - w18)); \
                                        u32 mL = mal_b ^ (mal_x & (ca2 - w18)); \
                                        u32 cR = cer_b ^ (cer_e & (ce1 - w18)); \
                                        u32 cL = cel_b ^ (cel_e & (ce2 - w18)); \
                                        u32 eq = (u32)((mR + cL) == (mL + cR + rhs18)); \
                                        hit18 |= eq; \
                                        win_w18 = eq ? w18 : win_w18; \
                                    } while (0)
                                    CHK_F18_STEP(0x00000000u); CHK_F18_STEP(0x00040000u);
                                    CHK_F18_STEP(0x00800000u); CHK_F18_STEP(0x00040000u);
                                    CHK_F18_STEP(0x1000000au); CHK_F18_STEP(0x00040000u);
                                    CHK_F18_STEP(0x00800000u); CHK_F18_STEP(0x00040000u);
#undef CHK_F18_STEP
                                    if (hit18 && n_f18 < P1_CAP_F18) {
                                        n_f18++;
                                        g_surv_f18.AL13 = AL13; g_surv_f18.AR13 = AR13; g_surv_f18.AL12 = AL12; g_surv_f18.AR12 = AR12;
                                        g_surv_f18.AL11 = AL11; g_surv_f18.AR11 = AR11; g_surv_f18.EL17 = EL17; g_surv_f18.ER17 = ER17;
                                        g_surv_f18.EL16 = EL16; g_surv_f18.ER16 = ER16; g_surv_f18.EL15 = EL15; g_surv_f18.ER15 = ER15;
                                        g_surv_f18.T1_17_L = T1_17_L; g_surv_f18.T1_17_R = T1_17_R;
                                        g_surv_f18.T1_16_L = T1_16_L; g_surv_f18.T1_16_R = T1_16_R;
                                        g_surv_f18.T1_15_L = T1_15_L; g_surv_f18.T1_15_R = T1_15_R;
                                        g_surv_f18.T1_14_L = T1_14_L; g_surv_f18.T1_14_R = T1_14_R;
                                        g_surv_f18.CE14_L  = CE14_L;  g_surv_f18.CE14_R  = CE14_R;
                                        g_surv_f18.w20 = cw20; g_surv_f18.w18 = win_w18; g_surv_f18.t4 = t4 ^ ((mu << 6u) | ln);
                                        if (phase1_close_f18_survivor()) return 1u;
                                    }
                                }
                                m_al >>= 1u;
                            }
                        }
                    }
                    any >>= 1u;
                }
            }
        }
        rem_bs64 -= (u64)grp_bs64; rem_lo7 -= (u64)grp_lo7; rem_pfx -= (u64)grp_pfx; rem_eq19 -= (u64)grp_eq;
    }
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    for (u32 sh = 0u; sh < P1_WIN_SUBS_HI; sh++) {
        for (u32 sl = 0u; sl < P1_WIN_SUBS_LO; sl++) {
            if (phase1_run_subwindow()) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (phase1_run_window()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: ONE-TIME DETERMINISTIC k=17 MITM TABLE BUILD + SINGLE-CORE M_max=1
 *   SEPARABLE W[0] x W[1] k=17 MITM ENGINE (w256_u256_t[16384] = 512 KiB, ab=14, width=256,
 *   explicit 7-mux int32_select lane read & 8-mux int32_select write, ZERO dynamic subword indexing,
 *   Top-6-Bit W[0] Hoisted 64-lane BS64 R>>17==0 filter with explicit 30 int64_select bank muxes,
 *   p=10 0-bit CV_1 pin, FIXED W[10], ZERO W[11] online cost, R46_SUB_CAP_R17=2.35e18, R46_CAP_G1=3!)
 * ========================================================================================== */
LOCAL_NOINLINE void build_mitm_k17_table(void) {
    w256_u256_t z;
    z.v0 = 0u; z.v1 = 0u; z.v2 = 0u; z.v3 = 0u; z.v4 = 0u; z.v5 = 0u; z.v6 = 0u; z.v7 = 0u;
    for (u32 zi = 0u; zi < R46_MITM_LINES; zi++) g_inv_w1[zi] = z;
    u32 n_wr = 0u;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 w = base | lo;
            u32 gv = s0(w) - w;
            if (gv < R46_MITM_SLOTS && n_wr < R46_MITM_PRE_TOT) {
                u32 line_idx = gv >> 3u, lane = gv & 7u;
                w256_u256_t ln = g_inv_w1[line_idx];
                ln.v0 = (lane == 0u) ? w : ln.v0;
                ln.v1 = (lane == 1u) ? w : ln.v1;
                ln.v2 = (lane == 2u) ? w : ln.v2;
                ln.v3 = (lane == 3u) ? w : ln.v3;
                ln.v4 = (lane == 4u) ? w : ln.v4;
                ln.v5 = (lane == 5u) ? w : ln.v5;
                ln.v6 = (lane == 6u) ? w : ln.v6;
                ln.v7 = (lane == 7u) ? w : ln.v7;
                g_inv_w1[line_idx] = ln;
                n_wr++;
            }
        }
    }
}

typedef struct { u64 b0, b1, b2, b3, b4, b5; } bank6_t;
typedef struct {
    bank6_t abk0, abk1, ebk0, ebk1;
    bank6_t mc0, mc1, mc2, mc3;
} r46v2_mitmctx_t;

#define R46M_FA(A,B,C,S,CO) do{u64 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
#define R46M_HA(A,B,S,CO) do{u64 _a=(A),_b=(B);(S)=_a^_b;(CO)=_a&_b;}while(0)
#define R46M_B(X,M) ((((X)&(M))!=0u)?~0ULL:0ULL)
#define R46M_X(X,M,V) ((((X)&(M))!=0u)?~(V):(V))
/* Straight-line unrolled (loop_depth=0, branchless, K_f=1, ZERO pointer args, ZERO RAM, ZERO .rodata)
 * 64-lane Top-6-Bit W[0] Hoisted k=17 MITM filter (R >> 17 == 0) with explicit 30-mux int64_select bank routing! */
LOCAL_NOINLINE u64 r46v2_mitm_k17_top6_bs64(r46v2_mitmctx_t ctx, u32 ca, u32 ce, u32 K_sc, u32 p0, u32 p1) {
  u32 ca_nz=(ca!=0u)?1u:0u, ce_nz=(ce!=0u)?1u:0u;
  u64 ab0=ca_nz?ctx.abk1.b0:ctx.abk0.b0, eb0=ce_nz?ctx.ebk1.b0:ctx.ebk0.b0, mlo0=ca_nz?ctx.mc2.b0:ctx.mc0.b0, mhi0=ca_nz?ctx.mc3.b0:ctx.mc1.b0, mc0=ce_nz?mhi0:mlo0;
  u64 ab1=ca_nz?ctx.abk1.b1:ctx.abk0.b1, eb1=ce_nz?ctx.ebk1.b1:ctx.ebk0.b1, mlo1=ca_nz?ctx.mc2.b1:ctx.mc0.b1, mhi1=ca_nz?ctx.mc3.b1:ctx.mc1.b1, mc1=ce_nz?mhi1:mlo1;
  u64 ab2=ca_nz?ctx.abk1.b2:ctx.abk0.b2, eb2=ce_nz?ctx.ebk1.b2:ctx.ebk0.b2, mlo2=ca_nz?ctx.mc2.b2:ctx.mc0.b2, mhi2=ca_nz?ctx.mc3.b2:ctx.mc1.b2, mc2=ce_nz?mhi2:mlo2;
  u64 ab3=ca_nz?ctx.abk1.b3:ctx.abk0.b3, eb3=ce_nz?ctx.ebk1.b3:ctx.ebk0.b3, mlo3=ca_nz?ctx.mc2.b3:ctx.mc0.b3, mhi3=ca_nz?ctx.mc3.b3:ctx.mc1.b3, mc3=ce_nz?mhi3:mlo3;
  u64 ab4=ca_nz?ctx.abk1.b4:ctx.abk0.b4, eb4=ce_nz?ctx.ebk1.b4:ctx.ebk0.b4, mlo4=ca_nz?ctx.mc2.b4:ctx.mc0.b4, mhi4=ca_nz?ctx.mc3.b4:ctx.mc1.b4, mc4=ce_nz?mhi4:mlo4;
  u64 ab5=ca_nz?ctx.abk1.b5:ctx.abk0.b5, eb5=ce_nz?ctx.ebk1.b5:ctx.ebk0.b5, mlo5=ca_nz?ctx.mc2.b5:ctx.mc0.b5, mhi5=ca_nz?ctx.mc3.b5:ctx.mc1.b5, mc5=ce_nz?mhi5:mlo5;
  u64 s0_24=R46M_X(p0,0x1000000u,ab0), s0_13=R46M_X(p0,0x2000u,ab0), s0_4=R46M_X(p0,0x10u,ab0);
  u64 s0_25=R46M_X(p0,0x2000000u,ab1), s0_14=R46M_X(p0,0x4000u,ab1), s0_5=R46M_X(p0,0x20u,ab1);
  u64 s0_26=R46M_X(p0,0x4000000u,ab2), s0_15=R46M_X(p0,0x8000u,ab2), s0_6=R46M_X(p0,0x40u,ab2);
  u64 s0_27=R46M_X(p0,0x8000000u,ab3), s0_16=R46M_X(p0,0x10000u,ab3), s0_7=R46M_X(p0,0x80u,ab3);
  u64 s0_28=R46M_X(p0,0x10000000u,ab4), s0_17=R46M_X(p0,0x20000u,ab4), s0_8=R46M_X(p0,0x100u,ab4);
  u64 s0_29=R46M_X(p0,0x20000000u,ab5), s0_18=R46M_X(p0,0x40000u,ab5), s0_9=R46M_X(p0,0x200u,ab5);
  u64 ex20=eb0^eb5, s1_20=R46M_X(p1,0x100000u,ex20);
  u64 s1_15=R46M_X(p1,0x8000u,eb0), s1_1=R46M_X(p1,0x2u,eb0);
  u64 s1_21=R46M_X(p1,0x200000u,eb1), s1_16=R46M_X(p1,0x10000u,eb1), s1_2=R46M_X(p1,0x4u,eb1);
  u64 s1_22=R46M_X(p1,0x400000u,eb2), s1_17=R46M_X(p1,0x20000u,eb2), s1_3=R46M_X(p1,0x8u,eb2);
  u64 s1_23=R46M_X(p1,0x800000u,eb3), s1_18=R46M_X(p1,0x40000u,eb3), s1_4=R46M_X(p1,0x10u,eb3);
  u64 s1_24=R46M_X(p1,0x1000000u,eb4), s1_19=R46M_X(p1,0x80000u,eb4), s1_5=R46M_X(p1,0x20u,eb4);
  u64 s1_25=R46M_X(p1,0x2000000u,eb5), s1_6=R46M_X(p1,0x40u,eb5);
  u64 kb1=R46M_B(K_sc,0x2u), cc1=s1_1&kb1;
  u64 kb2=R46M_B(K_sc,0x4u), cs2, cc2; R46M_HA(s1_2,kb2,cs2,cc2);
  u64 kb3=R46M_B(K_sc,0x8u), cs3, cc3; R46M_HA(s1_3,kb3,cs3,cc3);
  u64 kb4=R46M_B(K_sc,0x10u), cs4, cc4; R46M_FA(s0_4,s1_4,kb4,cs4,cc4);
  u64 kb5=R46M_B(K_sc,0x20u), cs5, cc5; R46M_FA(s0_5,s1_5,kb5,cs5,cc5);
  u64 kb6=R46M_B(K_sc,0x40u), cs6, cc6; R46M_FA(s0_6,s1_6,kb6,cs6,cc6);
  u64 kb7=R46M_B(K_sc,0x80u), cs7, cc7; R46M_HA(s0_7,kb7,cs7,cc7);
  u64 kb8=R46M_B(K_sc,0x100u), cs8, cc8; R46M_HA(s0_8,kb8,cs8,cc8);
  u64 kb9=R46M_B(K_sc,0x200u), cs9, cc9; R46M_HA(s0_9,kb9,cs9,cc9);
  u64 kb10=R46M_B(K_sc,0x400u), cs10=kb10, cc10=0ULL;
  u64 kb11=R46M_B(K_sc,0x800u), cs11=kb11, cc11=0ULL;
  u64 kb12=R46M_B(K_sc,0x1000u), cs12=kb12, cc12=0ULL;
  u64 kb13=R46M_B(K_sc,0x2000u), cs13, cc13; R46M_HA(s0_13,kb13,cs13,cc13);
  u64 kb14=R46M_B(K_sc,0x4000u), cs14, cc14; R46M_HA(s0_14,kb14,cs14,cc14);
  u64 kb15=R46M_B(K_sc,0x8000u), cs15, cc15; R46M_FA(s0_15,s1_15,kb15,cs15,cc15);
  u64 kb16=R46M_B(K_sc,0x10000u), cs16, cc16; R46M_FA(s0_16,s1_16,kb16,cs16,cc16);
  u64 kb17=R46M_B(K_sc,0x20000u), cs17, cc17; R46M_FA(s0_17,s1_17,kb17,cs17,cc17);
  u64 kb18=R46M_B(K_sc,0x40000u), cs18, cc18; R46M_FA(s0_18,s1_18,kb18,cs18,cc18);
  u64 kb19=R46M_B(K_sc,0x80000u), cs19, cc19; R46M_HA(s1_19,kb19,cs19,cc19);
  u64 kb20=R46M_B(K_sc,0x100000u), cs20, cc20; R46M_HA(s1_20,kb20,cs20,cc20);
  u64 kb21=R46M_B(K_sc,0x200000u), cs21, cc21; R46M_HA(s1_21,kb21,cs21,cc21);
  u64 kb22=R46M_B(K_sc,0x400000u), cs22, cc22; R46M_HA(s1_22,kb22,cs22,cc22);
  u64 kb23=R46M_B(K_sc,0x800000u), cs23, cc23; R46M_HA(s1_23,kb23,cs23,cc23);
  u64 kb24=R46M_B(K_sc,0x1000000u), cs24, cc24; R46M_FA(s0_24,s1_24,kb24,cs24,cc24);
  u64 kb25=R46M_B(K_sc,0x2000000u), cs25, cc25; R46M_FA(s0_25,s1_25,kb25,cs25,cc25);
  u64 kb26=R46M_B(K_sc,0x4000000u), cs26, cc26; R46M_FA(s0_26,mc0,kb26,cs26,cc26);
  u64 kb27=R46M_B(K_sc,0x8000000u), cs27, cc27; R46M_FA(s0_27,mc1,kb27,cs27,cc27);
  u64 kb28=R46M_B(K_sc,0x10000000u), cs28, cc28; R46M_FA(s0_28,mc2,kb28,cs28,cc28);
  u64 kb29=R46M_B(K_sc,0x20000000u), cs29, cc29; R46M_FA(s0_29,mc3,kb29,cs29,cc29);
  u64 kb30=R46M_B(K_sc,0x40000000u), cs30, cc30; R46M_HA(mc4,kb30,cs30,cc30);
  u64 kb31=R46M_B(K_sc,0x80000000u), cs31=mc5^kb31;
  u64 cr=0ULL,rb=0ULL,nz=0ULL; R46M_HA(cs2,cc1,rb,cr); (void)rb;
  R46M_FA(cs3,cc2,cr,rb,cr);(void)rb; R46M_FA(cs4,cc3,cr,rb,cr);(void)rb;
  R46M_FA(cs5,cc4,cr,rb,cr);(void)rb; R46M_FA(cs6,cc5,cr,rb,cr);(void)rb;
  R46M_FA(cs7,cc6,cr,rb,cr);(void)rb; R46M_FA(cs8,cc7,cr,rb,cr);(void)rb;
  R46M_FA(cs9,cc8,cr,rb,cr);(void)rb; R46M_FA(cs10,cc9,cr,rb,cr);(void)rb;
  R46M_FA(cs11,cc10,cr,rb,cr);(void)rb; R46M_FA(cs12,cc11,cr,rb,cr);(void)rb;
  R46M_FA(cs13,cc12,cr,rb,cr);(void)rb; R46M_FA(cs14,cc13,cr,rb,cr);(void)rb;
  R46M_FA(cs15,cc14,cr,rb,cr);(void)rb; R46M_FA(cs16,cc15,cr,rb,cr);(void)rb;
  R46M_FA(cs17,cc16,cr,rb,cr);nz|=rb; R46M_FA(cs18,cc17,cr,rb,cr);nz|=rb;
  R46M_FA(cs19,cc18,cr,rb,cr);nz|=rb; R46M_FA(cs20,cc19,cr,rb,cr);nz|=rb;
  R46M_FA(cs21,cc20,cr,rb,cr);nz|=rb; R46M_FA(cs22,cc21,cr,rb,cr);nz|=rb;
  R46M_FA(cs23,cc22,cr,rb,cr);nz|=rb; R46M_FA(cs24,cc23,cr,rb,cr);nz|=rb;
  R46M_FA(cs25,cc24,cr,rb,cr);nz|=rb; R46M_FA(cs26,cc25,cr,rb,cr);nz|=rb;
  R46M_FA(cs27,cc26,cr,rb,cr);nz|=rb; R46M_FA(cs28,cc27,cr,rb,cr);nz|=rb;
  R46M_FA(cs29,cc28,cr,rb,cr);nz|=rb; R46M_FA(cs30,cc29,cr,rb,cr);nz|=rb;
  rb=cs31^cc30^cr; nz|=rb; return ~nz;
}
#undef R46M_X
#undef R46M_B
#undef R46M_HA
#undef R46M_FA

ALWAYS_INLINE bank6_t r46v2_build_add6_bank(u32 base6) {
    const u64 L0 = 0xaaaaaaaaaaaaaaaaULL, L1 = 0xccccccccccccccccULL, L2 = 0xf0f0f0f0f0f0f0f0ULL;
    const u64 L3 = 0xff00ff00ff00ff00ULL, L4 = 0xffff0000ffff0000ULL, L5 = 0xffffffff00000000ULL;
    u64 a0 = ((base6 & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a1 = (((base6 >> 1u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a2 = (((base6 >> 2u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a3 = (((base6 >> 3u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a4 = (((base6 >> 4u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a5 = (((base6 >> 5u) & 1u) != 0u) ? ~0ULL : 0ULL;
    bank6_t out;
    u64 c, t;
    out.b0 = a0 ^ L0; c = a0 & L0;
    t = a1 ^ L1; out.b1 = t ^ c; c = (a1 & L1) | (t & c);
    t = a2 ^ L2; out.b2 = t ^ c; c = (a2 & L2) | (t & c);
    t = a3 ^ L3; out.b3 = t ^ c; c = (a3 & L3) | (t & c);
    t = a4 ^ L4; out.b4 = t ^ c; c = (a4 & L4) | (t & c);
    out.b5 = a5 ^ L5 ^ c;
    return out;
}

ALWAYS_INLINE bank6_t r46v2_build_mc6_bank(bank6_t abk, bank6_t ebk, u32 ab_t, u32 axb_t, u32 f_t, u32 exf_t) {
    const u64 L0 = 0xaaaaaaaaaaaaaaaaULL, L1 = 0xccccccccccccccccULL, L2 = 0xf0f0f0f0f0f0f0f0ULL;
    const u64 L3 = 0xff00ff00ff00ff00ULL, L4 = 0xffff0000ffff0000ULL, L5 = 0xffffffff00000000ULL;
#define R46MC_BIT(msk, Li, abx, ebx, si, ci) do { \
        u64 _mj = (((ab_t  & (msk)) != 0u) ? ~0ULL : 0ULL) ^ (((axb_t & (msk)) != 0u) ? (abx) : 0ULL); \
        u64 _ch = (((f_t   & (msk)) != 0u) ? ~0ULL : 0ULL) ^ (((exf_t & (msk)) != 0u) ? (ebx) : 0ULL); \
        u64 _nl = ~(Li), _t = _mj ^ _ch; \
        (si) = _t ^ _nl; (ci) = (_mj & _ch) | (_t & _nl); \
    } while (0)
    u64 s0_, c0_, s1_, c1_, s2_, c2_, s3_, c3_, s4_, c4_, s5_, c5_;
    R46MC_BIT(1u,  L0, abk.b0, ebk.b0, s0_, c0_);
    R46MC_BIT(2u,  L1, abk.b1, ebk.b1, s1_, c1_);
    R46MC_BIT(4u,  L2, abk.b2, ebk.b2, s2_, c2_);
    R46MC_BIT(8u,  L3, abk.b3, ebk.b3, s3_, c3_);
    R46MC_BIT(16u, L4, abk.b4, ebk.b4, s4_, c4_);
    R46MC_BIT(32u, L5, abk.b5, ebk.b5, s5_, c5_);
#undef R46MC_BIT
    (void)c5_;
    bank6_t out;
    u64 cr = ~0ULL, t;
    out.b0 = s0_ ^ cr; cr = s0_ & cr;
    t = s1_ ^ c0_; out.b1 = t ^ cr; cr = (s1_ & c0_) | (t & cr);
    t = s2_ ^ c1_; out.b2 = t ^ cr; cr = (s2_ & c1_) | (t & cr);
    t = s3_ ^ c2_; out.b3 = t ^ cr; cr = (s3_ & c2_) | (t & cr);
    t = s4_ ^ c3_; out.b4 = t ^ cr; cr = (s4_ & c3_) | (t & cr);
    out.b5 = s5_ ^ c4_ ^ cr;
    return out;
}

LOCAL_NOINLINE u32 confirm_candidate_r46(blk16_t b0, state8_t cv1, u32 w0_pick, u32 w1_pick) {
    if (g_ncores == 0u) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
    ml.w[0] = w0_pick; mr.w[0] = w0_pick;
    ml.w[1] = w1_pick; mr.w[1] = w1_pick;
    sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, w0_pick, SHA256_K_0);
    sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, w1_pick, SHA256_K_1);
#define R46_BACK_STEP(rk, kval, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kval); \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sh = sg; sg = sf; sf = se; se = sd + t1; \
        sd = sc; sc = sb; sb = sa; sa = (tgt); \
    } while (0)
    R46_BACK_STEP(2, SHA256_K_2, g_c_A2);
    R46_BACK_STEP(3, SHA256_K_3, g_c_A3);
    R46_BACK_STEP(4, SHA256_K_4, g_c_A4);
    R46_BACK_STEP(5, SHA256_K_5, g_c_A5);
    R46_BACK_STEP(6, SHA256_K_6, g_c_A6);
    R46_BACK_STEP(7, SHA256_K_7, g_c_A7);
    R46_BACK_STEP(8, SHA256_K_8, g_c_A8);
    R46_BACK_STEP(9, SHA256_K_9, g_c_A9);
#undef R46_BACK_STEP

    ml.w[10] = R46_W10_WIT;   mr.w[10] = R46_W10_WIT + R46_DW10;
    ml.w[11] = g_c_WL_11;     mr.w[11] = ml.w[11] + g_c_DW11;
    ml.w[12] = g_c_WL_12;     mr.w[12] = ml.w[12] + g_c_DW12;
    ml.w[13] = g_c_WL_13;     mr.w[13] = ml.w[13] + R46_DW13;
    ml.w[14] = R46_W14_EXACT; mr.w[14] = R46_W14_EXACT + R46_DW14;
    ml.w[15] = R46_W15_EXACT; mr.w[15] = R46_W15_EXACT + R46_DW15;

    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != g_c_W16) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_c_W17) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (w18 != g_c_W18) return 0u;
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    if (w19 != R46_W19_PIN) return 0u;
    u32 w20 = s1(w18)      + ml.w[13] + s0(ml.w[5]) + ml.w[4];
    if (w20 != g_c_W20) return 0u;
    u32 w21 = s1(w19)      + ml.w[14] + s0(ml.w[6]) + ml.w[5];
    if (w21 != R46_W21_PIN) return 0u;
    u32 w22 = s1(w20)      + ml.w[15] + s0(ml.w[7]) + ml.w[6];
    if (ds0_add(w22, B31_DK) != (0u - R46_DW21) || ds1_add(w22, B31_DK) != (0u - R46_DW17)) return 0u;
    if (((RING_CA + w22) & CORE_XA) != RING_APM || ((RING_CE + w22) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R46_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress46_reg(cv1, ml);
    state8_t hr = compress46_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r46_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r46_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r46_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r46_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r46_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_p2_subwindow_r46(void) {
    u32 cr_base = g_c_CR_BASE;
    u64 n_r17 = 0ULL;
    const u32 M0_VAR = (0x3Fu << 24u) | (0x3Fu << 13u) | (0x3Fu << 4u);
    const u32 M1_VAR = (0x3Fu << 20u) | (0x3Fu << 15u) | (0x3Fu << 1u);

#define R46_B0_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)

    for (u32 st = 0u; st < R46_SUB_TOP; st++) {
    for (u32 sm = 0u; sm < R46_SUB_MID; sm++) {
    for (u32 si = 0u; si < R46_SUB_IN;  si++) {
        u256_t r0 = sha256_ctr256(2u);
        u256_t r1 = sha256_ctr256(3u);
        blk16_t b0;
        u32 w0  = (u32)(r0.w0),       w1  = (u32)(r0.w0 >> 32u);
        u32 w2  = (u32)(r0.w1),       w3  = (u32)(r0.w1 >> 32u);
        u32 w4  = (u32)(r0.w2),       w5  = (u32)(r0.w2 >> 32u);
        u32 w6  = (u32)(r0.w3),       w7  = (u32)(r0.w3 >> 32u);
        u32 w8  = (u32)(r1.w0),       w9  = (u32)(r1.w0 >> 32u);
        u32 w10 = (u32)(r1.w1),       w11 = (u32)(r1.w1 >> 32u);
        u32 w12 = (u32)(r1.w2),       w13 = (u32)(r1.w2 >> 32u);
        u32 w14 = (u32)(r1.w3),       w15 = (u32)(r1.w3 >> 32u);
        b0.w[0]=w0;   b0.w[1]=w1;   b0.w[2]=w2;   b0.w[3]=w3;
        b0.w[4]=w4;   b0.w[5]=w5;   b0.w[6]=w6;   b0.w[7]=w7;
        b0.w[8]=w8;   b0.w[9]=w9;   b0.w[10]=w10; b0.w[11]=w11;
        b0.w[12]=w12; b0.w[13]=w13; b0.w[14]=w14; b0.w[15]=w15;

        /* Inline unmodified 46-round Block-0 compression IV -> CV_1 (amortized over 65,536 Free-W[0] sweeps!) */
        u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
        u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
        u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45;
        R46_B0_STEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R46_B0_STEP(SHA256_K_17, w17, w15, w10, w2,  w1);
        R46_B0_STEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R46_B0_STEP(SHA256_K_19, w19, w17, w12, w4,  w3);
        R46_B0_STEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R46_B0_STEP(SHA256_K_21, w21, w19, w14, w6,  w5);
        R46_B0_STEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R46_B0_STEP(SHA256_K_23, w23, w21, w16, w8,  w7);
        R46_B0_STEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R46_B0_STEP(SHA256_K_25, w25, w23, w18, w10, w9);
        R46_B0_STEP(SHA256_K_26, w26, w24, w19, w11, w10); R46_B0_STEP(SHA256_K_27, w27, w25, w20, w12, w11);
        R46_B0_STEP(SHA256_K_28, w28, w26, w21, w13, w12); R46_B0_STEP(SHA256_K_29, w29, w27, w22, w14, w13);
        R46_B0_STEP(SHA256_K_30, w30, w28, w23, w15, w14); R46_B0_STEP(SHA256_K_31, w31, w29, w24, w16, w15);
        R46_B0_STEP(SHA256_K_32, w32, w30, w25, w17, w16); R46_B0_STEP(SHA256_K_33, w33, w31, w26, w18, w17);
        R46_B0_STEP(SHA256_K_34, w34, w32, w27, w19, w18); R46_B0_STEP(SHA256_K_35, w35, w33, w28, w20, w19);
        R46_B0_STEP(SHA256_K_36, w36, w34, w29, w21, w20); R46_B0_STEP(SHA256_K_37, w37, w35, w30, w22, w21);
        R46_B0_STEP(SHA256_K_38, w38, w36, w31, w23, w22); R46_B0_STEP(SHA256_K_39, w39, w37, w32, w24, w23);
        R46_B0_STEP(SHA256_K_40, w40, w38, w33, w25, w24); R46_B0_STEP(SHA256_K_41, w41, w39, w34, w26, w25);
        R46_B0_STEP(SHA256_K_42, w42, w40, w35, w27, w26); R46_B0_STEP(SHA256_K_43, w43, w41, w36, w28, w27);
        R46_B0_STEP(SHA256_K_44, w44, w42, w37, w29, w28); R46_B0_STEP(SHA256_K_45, w45, w43, w38, w30, w29);

        state8_t cv1;
        cv1.w[0] = a + SHA256_IV_0; cv1.w[1] = b + SHA256_IV_1; cv1.w[2] = c + SHA256_IV_2; cv1.w[3] = d + SHA256_IV_3;
        cv1.w[4] = e + SHA256_IV_4; cv1.w[5] = f + SHA256_IV_5; cv1.w[6] = g + SHA256_IV_6; cv1.w[7] = h + SHA256_IV_7;

        u32 c_t1_0 = cv1.w[7] + S1(cv1.w[4]) + CH(cv1.w[4], cv1.w[5], cv1.w[6]) + SHA256_K_0;
        u32 c_a0   = c_t1_0 + S0(cv1.w[0]) + MAJ(cv1.w[0], cv1.w[1], cv1.w[2]);
        u32 c_e0   = cv1.w[3] + c_t1_0;
        u32 c_hdr  = cr_base + cv1.w[6] + SHA256_K_1;
        u32 AB     = cv1.w[0] & cv1.w[1];
        u32 AxB    = cv1.w[0] ^ cv1.w[1];
        u32 Fv     = cv1.w[5];
        u32 ExF    = cv1.w[4] ^ Fv;
        u32 ca0_lo = c_a0 & 0x03FFFFFFu, ce0_lo = c_e0 & 0x03FFFFFFu;

        r46v2_mitmctx_t ctx;
        ctx.abk0 = r46v2_build_add6_bank((c_a0 >> 26u) & 63u);
        ctx.abk1 = r46v2_build_add6_bank(((c_a0 >> 26u) + 1u) & 63u);
        ctx.ebk0 = r46v2_build_add6_bank((c_e0 >> 26u) & 63u);
        ctx.ebk1 = r46v2_build_add6_bank(((c_e0 >> 26u) + 1u) & 63u);
        ctx.mc0  = r46v2_build_mc6_bank(ctx.abk0, ctx.ebk0, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc1  = r46v2_build_mc6_bank(ctx.abk0, ctx.ebk1, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc2  = r46v2_build_mc6_bank(ctx.abk1, ctx.ebk0, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc3  = r46v2_build_mc6_bank(ctx.abk1, ctx.ebk1, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);

        for (u32 m = 0u; m < 1024u; m++) {
            u32 wm = m << 16u;
            u32 a0_lo = ca0_lo + wm, e0_lo = ce0_lo + wm;
            u32 ca = a0_lo >> 26u, ce = e0_lo >> 26u;
            u32 a_fix = a0_lo & 0x03FFFFFFu, e_fix = e0_lo & 0x03FFFFFFu;
            u32 mj_lo = (AB ^ (AxB & a_fix)) & 0x03FFFFFFu;
            u32 ch_lo = (Fv ^ (ExF & e_fix)) & 0x03FFFFFFu;
            u32 s0_fix = S0(a_fix), s1_fix = S1(e_fix);
            u32 K_sc = c_hdr + mj_lo + ch_lo - wm + (s0_fix & ~M0_VAR) + (s1_fix & ~M1_VAR);

            u64 alive = r46v2_mitm_k17_top6_bs64(ctx, ca, ce, K_sc, s0_fix, s1_fix);
            if (alive != 0ULL && n_r17 < R46_SUB_CAP_R17) {
                u64 m_al = alive;
                for (u32 l = 0u; l < 64u; l++) {
                    if ((m_al & 1ULL) && n_r17 < R46_SUB_CAP_R17) {
                        n_r17++;
                        u32 w0p = wm | (l << 26u);
                        u32 a0 = c_a0 + w0p, e0 = c_e0 + w0p;
                        u32 r_val = (c_hdr + S0(a0) + (AB ^ (AxB & a0)) + S1(e0) + (Fv ^ (ExF & e0)) - w0p) & 0x1FFFFu;
                        w256_u256_t ln = g_inv_w1[r_val >> 3u];
                        u32 l0 = (r_val & 1u) != 0u ? 1u : 0u;
                        u32 l1 = ((r_val >> 1u) & 1u) != 0u ? 1u : 0u;
                        u32 l2 = ((r_val >> 2u) & 1u) != 0u ? 1u : 0u;
                        u32 q0 = l0 ? ln.v1 : ln.v0;
                        u32 q1 = l0 ? ln.v3 : ln.v2;
                        u32 q2 = l0 ? ln.v5 : ln.v4;
                        u32 q3 = l0 ? ln.v7 : ln.v6;
                        u32 h0 = l1 ? q1 : q0;
                        u32 h1 = l1 ? q3 : q2;
                        u32 w1p = l2 ? h1 : h0;
                        if ((s0(w1p) - w1p) == r_val) {
                            if (confirm_candidate_r46(b0, cv1, w0p, w1p)) return 1u;
                        }
                    }
                    m_al >>= 1u;
                }
            }
        }
    }
    }
    }
#undef R46_B0_STEP
    return 0u;
}

LOCAL_NOINLINE u32 run_window_r46(void) {
    g_win_n_g1 = 0u;
    for (u32 ws = 0u; ws < R46_WIN_SUBS; ws++) {
        if (run_p2_subwindow_r46()) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r46(void) {
    const u64 lim_hi = R46_G_WIN_HI, lim_lo = R46_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r46()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r46_p10_v2_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    sha256_ctr_init(seed0, seed1, seed2, seed3);
    g_ncores    = 0u;
    g_r46_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    build_mitm_k17_table();
    return phase2_online_r46();
}
```

---

## Appendix F: Phase-1 Stage-0 Dual-Coset `{0x1b, 0x31}` Top-6-Bit BS64 + `pfx5_dual` Sub-Window & Per-Super-Group Cap Audit (`H8-phase1-window-cap-census`, Native `R = 46 v2` Participant-Run `2^17`-Super-Group = `2^27`-Outer Census + `96 x 2^27`-Outer `197`-Root Assay, `0` Trips, Bernstein Overflow `0.00e+00`)

- **1. Deterministic Per-Super-Group `B'` Caps & Native `2^17`-Super-Group (`134,217,728` Outers = `8.59e9` Leaves) Participant-Run Census (`r46_v2_stage0_h8_census.json`, SHA-256 `4d4e10112dd99ca55396e26c3efd55ce0009876314e430f21a506394af6a676f`):** Every `1,024`-outer (`16 lo26 x 64 top6`) super-group has deterministic upper bounds `B' = (16, 1024, 65536, 65536)` (0-child-reuse `pfx5_dual` evaluates each of the `64` affine words of `F_20_joint` at most once per outer!). Across `131,072` independent super-groups (`134,217,728` outers), **ZERO** trips occurred (`outer_trips = 0/0/0/0`, 1M-outer Dual-Coset BS64 KAT `bs64_kat_bad = 0`).
- **2. Per-`2^56`-Outer (`2^46`-Super-Group) Sub-Window Bernstein Bounds (`P1_WIN_SUBS = 2^46` Sub-Windows per `2^102`-Outer Window, Sourced Strictly From Native `R46 v2` Participant-Run Censuses Under Declared `H8`):**

| Sub-Window Cap (`B'` / Super-Group) | Enforced Limit / `B'` | `2^17`-Sgrp Mean (`sd`, `max`, `trips`) | `2^46`-Sgrp Obs Mean | `EB99` Sub-Win UCB | Declared `mu_decl` | Bernstein Tail (`1.25x` Var) |
|---|---|---|---:|---:|---:|---:|
| `P1_WIN_CAP_BS64` (`B'=16/sgrp`) | `585,000,000,000,000` / `16` | `8.007553` (`sd=2.6735`, `max=16`, `0` trips) | `5.635e+14` | `5.653e+14` (`0.9952x`) | `5.680e+14` | `exp(-2.01e+11) = 0.00e+00` |
| `P1_WIN_CAP_LO7` (`B'=1024/sgrp`) | `1,200,000,000,000,000` / `1,024` | `15.876526` (`sd=9.1788`, `max=91`, `0` trips) | `1.117e+15` | `1.130e+15` (`0.9911x`) | `1.140e+15` | `exp(-6.45e+10) = 0.00e+00` |
| `P1_WIN_CAP_PFX` (`B'=65536/sgrp`) | `4,900,000,000,000,000` / `65,536` | `58.536995` (`sd=34.5975`, `max=335`, `0` trips) | `4.119e+15` | `4.576e+15` (`0.9841x`) | `4.650e+15` | `exp(-5.61e+09) = 0.00e+00` |
| `P1_WIN_CAP_EQ19` (`B'=65536/sgrp`) | `60,000,000,000` / `65,536` | `0.000031` (`sd=0.0055`, `max=1`, `0` trips) | `1.102e+09` | `1.670e+09` (`0.9823x`) | `1.700e+09` | `exp(-1.33e+06) = 0.00e+00` |

- **3. Public-Seed In-Sandbox Regeneration (`verify_r46_h8_h10_census.py`, `256` Full Super-Groups = `262,144` Outers — Enters No Bound):** Trial 0 verbatim `{"n_lo26":16,"n_out":1024,"sum_b0_bs64":8,"sum_lo7_surv":5,"sum_pfx5":20,"sum_eq19":0,"max_lo7_bs64":3,"dual_kat_ok":1,"b0_top6_inv_ok":1,"rch_exact_ok":1,"trips_grp":0,"complete":1}`; `dual_kat_ok = 256/256`, `b0_top6_inv_ok = 256/256`, `rch_exact_ok = 256/256`, `trips_grp = 0/256`. This public-seed experiment is a deterministic consistency check only; it enters no bound.

---

## Appendix G: Complete Phase-1 Intermediate Cap Audit (`H10-phase1-intermediate-cap-loss`, All Stage-0 & Downstream Phase-1 Caps in `r46_p10_v2.c`, Exact Structural Zero-Loss `find_rch_exact` at BOTH `r = 13` and `r = 12`, Conditional Hitting-Sub-Window Aggregation)

### G.1 Conditional Hitting-Sub-Window Aggregation (`eps_H10 = 8.823e-20 << 5e-5`, Independent of `P1_WIN_SUBS` and `P1_G_WIN`)
Every Phase-1 window runs `P1_WIN_SUBS = 2^46` independent `2^56`-outer sub-windows, resetting all sub-window cap counters (`rem_*`, `n_f18`, `g_win_n_*`) cleanly on every call to `phase1_run_subwindow()`. Conditioned on a hitting outer `i*` landing in sub-window `sw*` of window `w`, all sibling outers in `sw*` are fresh and independent of `i*`; linearity of expectation across all sub-windows and windows bounds total Phase-1 cap intensity loss strictly by `eps_H10 = SUM_c p_hit_sub(c) = 8.823e-20` entering `EPS_CAP_TOTAL = 5.000e-5` directly.

### G.2 Complete Table of All Phase-1 Stage-0 & Downstream Caps (Upper-Bound Cap-Loss Budget — ZERO RCH DFS Caps!)
Note on tiny positive tails: Bernstein (`exp(-1.33e6)` / `exp(-1.01e12)`) and high-order Poisson rows are strictly positive probabilities below `10^-100`; the grand fresh-coin sum `8.8230e-20` (`2x` arrival stress `2.8728e-18`) is therefore stated strictly as an **upper-bound budget** (`<= 1.000e-17 << EPS_CAP_TOTAL = 5.000e-5`), never an exact zero-tail equality. Because `P1_CAP_R13 = 1` and `P1_CAP_R12 = 1` per `2^56`-outer sub-window, **`r46_p10_v2.c` executes exact zero-RAM full-`2^32` enumeration `find_rch_exact()` at BOTH `r = 13` and `r = 12`** (nested `65,536 x 65,536 = 2^32` loop, billed in full in `D6b_r13_r12_rch_exact`), requiring zero RCH DFS caps, zero RCH RAM banks, and zero `Q -> P` arrival-transfer premise (`0` structural cap loss on `r = 13`, `r = 12`, and `r = 11`!).

| C99 Cap Constant | Actual Limit | Scope | Declared Arrival Mean / Structural Basis | Analytic Hit-Sub-Win Upper Bound | `2x` Arrival Upper Bound | Accounting Status |
|---|---:|---|---|---:|---:|---|
| `P1_WIN_CAP_BS64/LO7/PFX/EQ19` | `5.85e14/1.20e15/4.90e15/6.00e10` | per `2^56` sub-win | Native `R46 v2` `2^17`-sgrp + `96x2^27`-outer censuses (`EB99 < mu_decl < W`, `exp > 1.33e6`) | `< 10^-100` | `< 10^-100` | Covered by `H8` (`EPS_CAP_TOTAL`) |
| Super-group `B'` (`16/1024/65536/65536`) | `16/1024/65536/65536` | per `1,024`-out sgrp | Deterministic 0-child-reuse structural ceiling (`0/2^17` trips) | `0` (structural) | `0` (structural) | Structural zero loss (`H8`) |
| `P1_CAP_F18` | `32` | per `2^56` sub-win | `mu = 2^30 * 8 / 2^32 = 2.0000` (`Pois(2.0) >= 32`, `2.0^32 e^-2 / 32!`) | `2.3515e-27` | `1.4611e-18` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ16` | `4` | per `2^56` sub-win | `mu = 2.0 * 81920 / 2^32 = 3.8147e-5` (`Pois >= 4`, `mu^4 / 24`) | `8.8230e-20` | `1.4116e-18` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R13` | `1` | per `2^56` sub-win | `mu = 4.9304e-31` (`eq16+F_16+w15+w14`, `1 - exp(-mu) <= mu`) | `4.9304e-31` | `9.8608e-31` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R12` | `1` | per `2^56` sub-win | `P1_CAP_R12 = 1 == P1_CAP_R13` (structurally non-binding -> `0` drops!) | `0` (structural) | `0` (structural) | Structural zero loss |
| `P1_CAP_F11` | `1` | per `2^56` sub-win | `P1_CAP_F11 = 1 == P1_CAP_R13` (structurally non-binding -> `0` drops!) | `0` (structural) | `0` (structural) | Structural zero loss |
| `P1_D_MAX_HOST` | `65,536` | per `eq17/16` | Exact degree gate; `5/400M` in native `400M` `F_17` census, absorbed in `H4` | Charged in `H4` | Charged in `H4` | Charged in `H4` Link 2 |
| `P1_OUT_CAP_R17` | `32` | per `eq17` call | Enforced multi-root `F_17` cap `32`; charged via `400M` `c32_eb99` | Charged in `H4` | Charged in `H4` | Charged in `H4` Link 2 (`15.911394 b`) |
| `P1_OUT_CAP_R16` | `32` | per `eq16` call | `F_16` roots per `eq <= 65,536`: mean `<= 0.0156` (`Pois >= 33`) | `< 10^-90` | `< 10^-80` | Negligible (`H10`) |
| `P1_DFS_ITERS_HOST` | `4,194,304` | per `eq17/16` | Exact structural DFS bound for `d <= 65,536` (`0` loss) | `0` (structural) | `0` (structural) | Structural zero loss |
| `find_rch_exact` (`r=13, r=12`) | `2^32` | per `r13/r12` call | Exact zero-RAM full-`2^32` enumeration (`0` DFS cap, `0` loss!) | `0` (structural) | `0` (structural) | Structural zero loss |
| `find_f11_wit` (`r=11`) | `2^32` | per `F_11` call | Exact zero-RAM full-`2^32` loop for zero-state-eq `W[11]` (`0` loss!) | `0` (structural) | `0` (structural) | Structural zero loss |
| `R46_MAX_CORES` | `1` | per attack | Single-core `M_max = 1`: exact `P(N >= 1) >= 1 - exp(-lam_LCB)` (`0` bank-fill loss!) | `0` (structural) | `0` (structural) | Structural zero loss (`H11`) |
| **Upper-Bound `H10` Budget** | **All P1 Caps** | **All `P1_G_WIN`** | **Upper-bound sum of all hitting-sub-window rows (`2.3515e-27 + 8.8230e-20 + 4.9304e-31`)** | **`8.8230e-20`** | **`2.8728e-18`** | **Grand fresh sum `8.8230e-20` (`2x`: `2.8728e-18`) `<< 5.000e-5`** |

- **Sensitivity (`2x` Downstream Arrival Stress):** Doubling all downstream Phase-1 and Phase-2 arrival rates raises cumulative `H10` loss from `8.8230e-20` to `2.8728e-18` and grand fresh-coin loss (`p2_bern_r17 + 2*p2_markov_g1 + h8_tot_ovf + h10_cum_loss_2x`) from `8.8230e-20` to `2.8728e-18 << EPS_CAP_TOTAL = 5.000e-5`, leaving fixed-bound `p_os99_288 = 0.605245`, `p_os99_strat = 0.602596`, and `p_eb99_bg1 = 0.659532` completely unchanged.
