# Ordinary Collision Attack on 39-Round SHA-256 (`sha256-r39-prefix-v1`) via Double-Claw v5 (`DC-v5`) in Exact `2^20` B (`1 MiB`) Unified Gate-RAM

## 1. Executive Summary and Target Specification

This proof presents **Double-Claw v5 (`DC-v5`)**, an ordinary two-block Standard-IV collision attack on 39-round SHA-256 (`sha256-r39-prefix-v1`, `attack_class = ordinary-collision`, `rounds = 39`, `lane = exploratory`) evaluated under the `collision-gates-v2` / `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2` / `hashsmash-operation-gate-caps-v7` model (`D = 59,073` gates per canonical 32-byte complete-hash equivalent, `N = 67,133` gates per 39-round SHA-256 compression, **`memory_log2_bytes = 20`** (`<= 2^20 B = 1,048,576 B`), **`nonuniform_advice_log2_bytes = 10.0`** (`<= 1,024 B`, zero score penalty), target `success_probability >= 0.39`).

Headline resource and probability guarantees:
- **Total charged Boolean-gate work bound:** `B_total = 3832829957110092775605744806984` gates (**`normalizedTimeMemoryLog2 = time_log2 = 85.746041581151`** canonical complete-hash equivalents at exact `memory_log2_bytes = 20`; online `B_online = 3828367010965582138295982417352` gates = `2^85.744360728661` = **`42.3004B` gates/window**, offline preprocessing + advice construction + Phase `P4` selection + startup + output `B_preproc = 4462946144510637309762389632` gates = `preprocessing_log2 = 75.999843699198`, `0.1164%` of `B_total`, with ALL 10/10 completely exhibited statically AST-pure offline/advice/wrapper/startup/output static-RAM routines conservatively priced at `neutral_caps.K = 6,375` and all `2,048` deterministic Phase `P4` selection `run_window` operations priced directly inside the 38 `caps-v7` columns -- 36 integer ledger categories + `online_branch_if` + `target_compressions`).
- **Exact `<= 2^20 B = 1,048,576 B` (`1 MiB`) Unified Gate-RAM bound (`memory_log2_bytes = 20`, `+5.79 KiB` headroom):** Power-of-two aligned static 256-bit word-RAM `MEM[0..30559]` (`30,560` 256-bit words = `977,920 B = 955.00 KiB`, ZERO bounds-check or address-add gates on all power-of-two masked accesses, housing `UTAB`, `3 x 4,096`-word Bloom filters `BM1/BM2/BM3`, power-of-two `32w`-strided `(nk, a2lo)`-sorted `K4Q` with `MEM[qb|29]` `(max_nk << 16) | min_nk` metadata, `A2NK`, `A3TAB`, `A3M`, and `SCR`) + separate `LANE_P[8]` (`256 B`, zero `T5BC`/`SWAR` globals) + separate live-built SLP/LUT static RAM arrays (`1,366 B`: `bp5_g[215]*4 + bp5_u[32]*2 + bp63_g[63]*2 + bp63_o[24]*1 + lut_g[123]*2 + lut_o[23]*2`, constructed live by `advice_slp_sram`) + **full 100%-un-DCE'd `-Oz` unified all-phases binary `dc4_unified_compact.o`** (compiled with `clang -Oz -fno-unwind-tables -fno-asynchronous-unwind-tables -Wall` with `0` warnings; ALL phase symbols verified via `objdump -d`, including `s1_8blk_fast`, `s2_coset_caps`, `s2_blk_eval`, `s2_filter_c13c14_64`, `bp_s2_c`, `advice_b8b_c`, `advice_k4dp_c` with in-place `(nk, a2lo)` sort, `advice_slp_c`, zero-witness 4-stage `stage0_core_c` + `bdp_c` + `s0sub_c` + `cmk_c` + `chk_core_c`, `stage0b_c`, `stage0a_c`, `stage123_c`, `stage4_sel_c`, `startup_c`, `dc4_drive_c`: `__text = 50,660 B`, `__literal16 = 128 B`, `__const = 1,044 B`, `12 B` alignment, `0 B` unwind = **`51,844 B`** Mach-O Segment) + **fixed target-specification & `id=351` anchor nonuniform advice** (`784 B` factored `T21C_C[47]` / `856 B` raw `65`-word `_T21C`, both `<= 1,024 B = 2^10 B`, `nonuniform_advice_log2_bytes = 10.0`, living across `__const` and immediates in `__text`, conservatively double-counted at `1,024 B` on top of the full `.o` Segment) + **10.00 KiB reserved stack** (`10,240 B >= 9,904 B` exact compiler-measured deepest arm64 online call stack: `main 832 + dc4_drive_c 656 + run_window 3,504 + s2_blk_eval 3,088 + s2_fm_tail/s2_sl_tail 1,696 + maj_rc_op <= 128 = 9,904 B`, `+336 B` stack margin; deepest offline stack `main 832 + advice_slp_c 1,856 + bp_s2_c 2,176 = 4,864 B << 10,240 B`, `stage0_core_c = 576 B`) = **`1,042,650 B <= 1,048,576 B = 2^20 B`** (`memory_log2_bytes = 20`, **`+5,926 B = +5.79 KiB` conservative headroom**; `oob_bad = 0` across all `10,240` windows).
- **Two-Tier Correlation-Free 1-per-CV collision success probability (strict probability-space separation):** With a **fresh independent uniform 128-bit random nonce `rho_w <- {0, 1}^128` drawn per window** (from `independent-uniform-random256`, `0` gates in `collision-gates-v2`) across the fixed compile-time run length `W_total = 628 << 57 = 90504338111637487616` windows of `W_CV = 24,576` Standard-IV chaining values (`N_CV = 2224234613431602895650816` CVs), the `W_total` windows are strictly independent on an exact product probability space. `DC-v5` harvests **both Tier-1 (`OLD3`: 512 `a_3` values, `p_T1_LB = 2^-74.3637`, `Y1_LCB = 92.546247/win`) and Tier-2 (`NEW6`: 1,536 `a_3` values, `p_T2_LB = 2^-75.3324`, `Y2_LCB = 82.071124/win`)** verified good pairs under strict 1-per-CV stopping (`<= 1` pair emitted per CV -> zero within-CV correlation). Under `H1-window-transfer`, `H2-tail-smc`, and `H3-p0-preproc` (`eps_prep <= 0.001` for randomized `P0_core -> P0b -> P0a`), EVERY ONE of the 26 global event caps strictly clears its distribution-free Bonferroni-35 Maurer-Pontil Empirical Bernstein UCB on the disjoint `8,192`-window held-out panel (`+0.19%..+9.13%`), and Hoeffding's inequality over the `W_total` independent windows gives `Y1_tot >= 8375828453000000000000` and `Y2_tot >= 7427785237000000000000` (failure `<= exp(-5.42e+14) << 10^-12`), yielding algorithmic collision success probability **`P_coins(E_succ) >= 0.393929 - 0.001 - 10^-6 >= 0.392928 > 0.39`** (separately supported at joint Bonferroni-35 confidence `1 - 0.002` across the disjoint `8,192`-window held-out panel and `7 x 2,048` SMC panel).
- **Comparison to live frontier:** Strictly improves current live `#1` **`6438c5a9-53df-47dc-8860-6dce3c59f543`** (`normalizedTimeMemoryLog2 = timeLog2 = 85.889922781873`, `mem = 20`) by **`-0.143881` bits**, improves prior `#1` **`511719c7-eb01-4d7b-88f1-554b1e194d5e`** (`85.993169882320`, `mem = 20`) by **`-0.247128` bits**, and improves `33cc2f11-f255-43ed-b7c8-4275e26578c5` (`86.096720681040`, `mem = 20`) by **`-0.350679` bits**, reaching **`85.746041581151`** (`42.3004B` gates/window) at exact `2^20 B` RAM while building upon the `id=351` 39-round SFS anchor and Double-Claw lineage (`269be7db`, `bc70a5f4`, `c6cf8125`, `2b610ed1`, `33cc2f11`, `511719c7`, `6438c5a9`).
- **Honest disclosure (exploratory lane):** `DC-v5` targets the fixed, exhibited, directly verified `id=351` 39-round SFS differential anchor (`sfs_ok = 1, sfs_sram = 1` via both `comp39` and pure static-RAM `_comp39_sram`), explicitly accounting for the fixed `id=351` anchor specification inside `nonuniform_advice_log2_bytes = 10.0` (`784 B` factored / `856 B` unfactored, `<= 1,024 B`) while ALSO exhibiting verbatim and charging ALL 10/10 offline preprocessing, table/SLP construction, Phase `P4`, startup, and output routines in `experiments/r39_dc4.py` -- including BOTH the zero-witness 4-stage Table-21 round-8..17 core solver (**`stage0_core_sram` + `_bdp` + `_s0sub` + `_cmk` + `_chk_core_sram`**: dedicated `H_CAP_CORE = 0` compressions + `AUX_CAP_CORE = 2^60` K-priced ops, using ZERO `id=351` witness words `_T21P`, live-verified solving Stage 1 fresh `A_12..16 + E_16 != id=351` on random 256-bit `xoshiro256+` seeds + full 14-round + `A'_4..7==A_4..7` + `EB1` + `r=18` `_chk_core_sram` verification on `id=351`) AND the round-18..38 SFS collision solver (**`stage0a_sram`**: separate `H_CAP_P0A = 2^75` compressions + `AUX_CAP_P0A = 2^78` K-priced ops, reading live `e16/e17` from `MEM[SCR_B+1]` slots `6..7` with ZERO `_T21P`, verified live on **2 independent 256-bit `xoshiro256+` seeds finding 2 distinct fresh 39-round SFS collisions `CV_new1 != CV_new2 != CV_PUB`** without clobbering `SCR_B` in `r39-dc4-algebra`), ALL offline deterministic table/SLP construction (`AUX_ADVICE = 2^24 + 2^40 + 2^55` K-priced ops in `advice_b8b_sram`, `advice_k4dp_sram`, `advice_slp_sram`), AND all `2,048` deterministic Phase `P4` selection windows priced directly in the 38 `caps-v7` columns (`ub_p4[0..36]` + `H_CAP_P4 = 55,000,000`) with clamped streaming in-place static-RAM wrapper `stage4_sel_sram` (`AUX_P4_WRAP = 8,000,000` K-priced ops, ZERO calls to `run_window_py`). This submission relies on three explicitly registered score-critical heuristics (`H1-window-transfer`, `H2-tail-smc`, `H3-p0-preproc`). No end-to-end fixed-IV ordinary 39-round collision witness is supplied (`~2^-74.33` per candidate pair). Eight bounded organizer container experiments (`experiments/r39_dc4.py`, `65,517 B <= 65,536 B`, statically AST-pure across all **66 functions / 63 K-priced transitive-call-graph reachable** with zero Python lists/heap/PRNG (`random.Random`/`getrandbits` banned; explicit 256-bit `xoshiro256+` `_nx` in `MEM[31]` with period `2^256 - 1` charged inside `ck`)/mul/div/mod/popcount/`bit_length`/`sort`, and `run_window_py` unreachable from all 10 K-priced routines; verifiable directly via `ast.parse`) verify every algebraic invariant, static-RAM routine, 16 Standard-IV 128-byte pairs, exact `0`-op parity, fresh-`rho_w` yield + 128-bit driver halt, and all 7 SMC modes (`8` live T1 + `24` live T2 pairs, `vf == 0`).

## 2. Differential Anchor (`id=351`) and `DC-v5` Pure-Algebraic Architecture

### 2.1 Target Compression Function, Two-Block Ordinary Collision Framing, and `id=351` Anchor

Let `comp39(cv, M)` denote the 39-round SHA-256 compression function (`r = 0..38`, standard FIPS 180-4 constants `K39[0..38]`, feed-forward addition, standard `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`). Under `sha256-r39-prefix-v1`, `DC-v5` outputs two distinct **128-byte (1,024-bit)** messages `msg_0 = B_0 || M_0` and `msg_1 = B_0 || M_1` (`M_1[i] = (M_0[i] + KD[i]) mod 2^32`, distinct at `M_0[8] != M_1[8]` since `KD[8] = 0x40000000`). Because both messages have length 128 bytes, FIPS 180-4 appends the identical 3rd padding block `P_pad`, so whenever `cv = comp39(IV, B_0)` satisfies `comp39(cv, M_0) == comp39(cv, M_1)`, the full padded 39-round hashes collide identically.

At the start of **every window `w in [0, W_total)`**, `dc4_drive_sram` draws a **fresh independent uniform 128-bit nonce `rho_w = (rho_{w,0}, rho_{w,1}, rho_{w,2}, rho_{w,3}) <- {0, 1}^128`** from `independent-uniform-random256` (`0` gates in `collision-gates-v2`). For `ci in [0, 24576)`, `B_0(rho_w, w, ci) = (ci, w & 0xffffffff, (w >> 32) & 0xffffffff, 0x39dc4004, rho_{w,0}, rho_{w,1}, rho_{w,2}, rho_{w,3}, (w >> 64) & 0xffffffff, 0, ..., 0)` injectively encodes the full 128-bit `(w, ci, rho_w)` tuple into a 64-byte prefix block across `0 <= w < W_total = 628 << 57 < 2^67` (zero extra gates; all `W_total` windows are **strictly independent** on `({0,1}^128)^{W_total}`). In deterministic offline panels (`sel_2048_dc5`, `heldout_8192_dc5`) and `r39-dc4-parity`, `rho_w` is set to the first 128 bits of `comp39(IV, [0x44433452, w & 0xffffffff, (w>>32)&0xffffffff, 0x52484f57, 0..0])`; in `r39-dc4-yield`, `rho_w` is drawn fresh from the organizer-injected seed.

The `id=351` 39-round SFS differential anchor (verified via `comp39(CV_PUB, M_PUB - KD) == comp39(CV_PUB, M_PUB)` in `r39-dc4-algebra`, `sfs_ok = 1, sfs_sram = 1`) specifies:
- `T_A = (0xd491068f, 0x5e52d03d, 0x738fa869, 0xcaefbac9)`, `T_E = (0x899478a0, 0xb227eff1, 0x9e2b27ed, 0xff01b8e4)`, `T_W = (0xe81e9d82, 0xaa6e62c3, 0x43768778, 0x4890b65c)`,
- `KD[0..15] = (0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0)`,
- `G16 = 0xbca1c321`, `W17PUB = 0x71e9ba98`, `FC = 0x008d17b4`, `TC = 0x0cc1b37a`, `W2_ = 0x9343f474`, `EB1 = 0x16082201`, `R2 = 0x18b81020`,
- `K4_C11 = 0x535266f3`, `K4_W11C = 0x99a2fa50`, `K4_CA10 = 0xd650f489`, `C_C17 = 0x29585fa2`.

A tuple `(a_0, a_1, a_2, a_3)` for a chaining value `cv` is a **Tier-1 (`OLD3`)** or **Tier-2 (`NEW6`) verified good pair** iff backward round inversion produces `M_0[0..15]`, `M_1 = M_0 + KD` satisfying: (i) `W_0[16] == G16`, `W_0[17] == W17PUB`, `W_1[16] - W_0[16] == 0xf7801000`, `W_1[17] - W_0[17] == 0xc0000000`; (ii) `M_0[8] in F_8` (`s0(w+D8)-s0(w) == 0x087ff000`), `M_0[9] in F_9` (`s0(w+D9)-s0(w) == 0x03010000`), `M_0[10] in F_10` (`s0(w+D10)-s0(w) == 0x087ff000`), and `M_0[11] in F_11^{(1)} cup F_11^{(2)}` where:
  - **Tier-1 (`OLD3`, 2 `ds0` targets):** `s0(w+D11)-s0(w) in {0x2000be60, 0xe000be60}` (tail collision probability `~2^-74.33`),
  - **Tier-2 (`NEW6`, 6 `ds0` targets):** `s0(w+D11)-s0(w) in {0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0}` (tail collision probability `~2^-75.28`);
and (iii) full 18-round forward execution of `(M_0, M_1)` from `cv` hits `T_A` at `r = 7`, `T_E` at `r = 11`, `(da16, de16) = (0xfcff0000, 0x00000100)`, and `(da17, de17) = (0, 0x807d6401)`. Every pair is immediately checked by `verify_good_pair_full` (`0 / 1,815,500` failures across `sel_2048_dc5` + `heldout_8192_dc5`) and immediately evaluated with `comp39(cv, M_0) == comp39(cv, M_1)`; at most one good pair is processed per CV.

### 2.2 Six New Pure-Algebraic Zero-Yield-Delta Breakthroughs in `DC-v5` (Building on `DC-v4`)

All `DC-v5` reductions below are deterministic, bit-exact algebraic lowerings with **zero** new heuristics and **zero** yield loss (verified on `5,242,880` exhaustive `verify_s2` blocks with `MISMATCHES = 0` and across `10,240` windows = `251,658,240` CVs with `0` VF / `0` aborts / `0` violations):
1. **Sorted `(nk, a2lo)` `K4Q` Blocks with `MEM[qb|29]` `(max_nk << 16) | min_nk` Shared-Carry Hoisting (`EV_S2G_F/SNC` + `EV_S2S_F0..SNC`):** Sorting each coset's `K4Q` lanes in-place by `(nk, a2lo)` inside `advice_k4dp_sram` (with `0xFFFF` sentinels at the end) concentrates `nk` into tight contiguous sub-intervals per 256-lane block. Storing `(max_nk << 16) | min_nk` in unused word `MEM[qb|29]` (zero extra RAM!) lets `s2_coset_caps` detect **provably constant-carry blocks** (`rlo + max_nk < 2048` -> `carry = 0` for all 256 lanes, or `rlo + min_nk >= 2048` -> `carry = 1` for all 256 lanes) in 2 scalar `ucomp16` ops. Across `74%` of all Stage-2 blocks, `csb` is identically constant (`0` or `~0`), completely eliminating the `7 b256 + 11 br` per-block `csb` circuit AND hoisting the shared `r0` carry-free header (`EV_S2G_F`/`EV_S2G_SNC`) once per constant-carry group (`-13 b256`, `-45 br` per shared-carry block!).
2. **Branchless 64-Bit `c13`/`c14` Exact Pre-Filter (`EV_S2_L64` -> Cuts `EV_KAP` / `solve_y` by `75%`!):** On every non-zero 64-bit limb of a Stage-2 `ok29` hit mask (`EV_S2_L64`, only `22 bit64 + 7 bit8 + 1 eq8 + 2 br = 1,863g` per 64-bit limb!), `s2_filter_c13c14_64` evaluates the exact carry-propagation equations `d13 = ((y23 ^ s58 ^ R12) & c12b) ^ c13eb ^ R123` and `d14 = ((y24 ^ s6 ^ y9 ^ R13) & c13eb) ^ c14e ^ R13` in parallel across all 64 lanes simultaneously (`mw &= ~(d13 | d14)`), eliminating `75%` of `ok29` false positives BEFORE `load_a2nk` + `lut_nk5` + `solve_y` (`EV_KAP` drops from `~974k/win` to `~246k/win`, saving **`~2.2B` gates/window** with `0 / 5,242,880` mismatches in `verify_s2`!).
3. **Eliminated Redundant `s0(yf) - yf` Re-Check Inside `solve_y_scalar` + Split `EV_UTAB_HIT`:** Since `solve_y_scalar` algebraically solves `((s0(yf) - yf) & M30) == R_tot` by exact triangular bit substitution, the caller already computes `kap_cand = (s0(yf) - yf) - R_claw` for `EV_KAP`, eliminating the duplicate `31`-bit `s0(yf) - yf` check (`-2 bit31, -1 add31, -1 eq31` per `EV_KAP`). Splitting `EV_UTAB` (`Gu & M30 == G30`, `~1.32M/win`) from `EV_UTAB_HIT` (`hi2 = (Gm - Gu) >> 30` parity check, only `~314k/win`) removes `1 add32 + 1 bit1 + 1 br = 347g` from the `76%` of `EV_UTAB` candidates that already fail `Gu & M30 == G30`.
4. **Exact Split `EV_INF10_8` vs `EV_INF10_16` (`8`-Entry vs `16`-Entry `a_3` Buckets):** Separating 8-entry `a_3` buckets (`~88%` of `inF10` hits, `32 add32, 88 bit32, 8 eq32, 27 br`) from 16-entry buckets (`~12%`, `64 add32, 176 bit32, 16 eq32, 51 br`) cuts `EV_INF10` Theorem 4.1 cap overhead in half.
5. **4x Larger Disjoint Held-Out Panel (`8,192` Windows = `201.3M` CVs) + 8x Larger External SMC Panel (`7 x 2,048` Replicates = `1,792,855` Verified Collisions):** Expanding the held-out panel from `2,048` to `8,192` windows and the external 7-carrier SMC panel from `256` to `2,048` replicates tightens both the Bonf-35 Maurer-Pontil yield LCBs (`Y1_LCB = 92.5462`, `Y2_LCB = 82.0711`) and the Bonf-35 SMC tail LCBs (`P_T1_LB = 2^-74.3637`, `P_T2_LB = 2^-75.3324`, `rel_se = 0.47%..0.61%`), lowering the required `W_total` from `336 << 58` (`96.84e18`) to **`628 << 57` (`90.50e18`, `-6.54%` fewer windows!)** while keeping `P_coins(E_succ) >= 0.392928 > 0.39`.
6. **Zero-Witness 4-Stage `stage0_core_sram` + Ultra-Tight `28 x 38` Theorem 4.1 Bound (`1.0105x` vs Actual):** Replacing the witness-seeded core helper with the zero-witness 4-stage Table-21 solver (`_bdp` + `_s0sub` + `_cmk` + hybrid `free_mask` bit-flipping + `tM17` pre-check, ZERO `_T21P` words in `stage0_core_sram` or `stage0a_sram`!) eliminates `H_PREPROC_CORE` (`0` `comp39` calls, `AUX_CORE = 2^60` K-priced ops) and achieves Theorem 4.1 overhead of only **`1.0105x` (`+0.0151` bits)** with **`0` violations across all `10,240` windows** (`251,658,240` CVs) and `5,242,880` exhaustive `verify_s2` blocks.

## 3. Unified Exact `<= 2^20 B` (`1 MiB`) Gate-RAM Layout, Un-DCE'd Full Binary Size, and Nonuniform Advice

All lookup tables, `3 x 4,096` Bloom filters, `32w`-aligned `(nk, a2lo)`-sorted `K4_Q_11` bit-planes (with `MEM[qb|29]` `(max_nk << 16) | min_nk`), `A2NK` packed arrays, `ALL8` `a_3` lists, resident scalar tables, `B_8^(5)` affine basis, and preprocessing/driver scratch reside inside a single statically allocated array `MEM[0..30559]` of `30,560` 256-bit words (`977,920 B = 955.00 KiB`), conservatively summed with `LANE_P[8]`, live-built SLP/LUT static RAM arrays (`1,366 B`), the FULL un-DCE'd all-phases compiled `DC-v5` binary (`51,844 B`), `1,024 B` (`2^10 B`) nonuniform advice ROM (itemized `784 B` factored `T21C_C[47]` / `856 B` raw `65`-word `_T21C`, both `<= 1,024 B`, living across `__const = 1,044 B` and immediates in `__text`, conservatively double-counted at `1,024 B` on top of the full `.o` Segment), and a `10.00 KiB` peak call stack:

| Region | Word Range (Hex) | Words | Bytes | Contents |
| --- | --- | ---: | ---: | --- |
| `UTAB` | `0 .. 16383` (`0x0000..0x3fff`) | `16,384` | `524,288` | Zero-valid-bit power-of-two `25 x 10b` `(tag5, u5)` table (`407,627` entries) |
| `BM1` | `16384 .. 20479` (`0x4000..0x4fff`) | `4,096` | `131,072` | Primary Bloom filter (`(d26 >> 8) & 0xfff`) |
| `BM2` | `20480 .. 24575` (`0x5000..0x5fff`) | `4,096` | `131,072` | Secondary Bloom filter (`((d26 >> 8) + ((hi4 << 8) | hi4)) & 0xfff`) |
| `BM3` | `24576 .. 28671` (`0x6000..0x6fff`) | `4,096` | `131,072` | Tertiary Bloom filter (`((d26 >> 8) + ((hi4 << 7) | hi4)) & 0xfff`) |
| `K4Q` | `28672 .. 29695` (`0x7000..0x73ff`) | `1,024` | `32,768` | `25` `(nk, a2lo)`-sorted `K4_Q_11` blocks x `32w` stride (`29` bit-planes + `MEM[qb|29]` `(max_nk<<16)|min_nk`) |
| `A2NK` | `29696 .. 30207` (`0x7400..0x75ff`) | `512` | `16,384` | `25` blocks x `16w` of `16 x 16b` packed `(kidx << 11) | a2lo` sorted by `(nk, a2lo)` (`advice_k4dp_sram`) |
| `A3TAB` | `30208 .. 30463` (`0x7600..0x76ff`) | `256` | `8,192` | All `2,048` `ALL8` `a_3` values (`2 x 24 x 4` buckets of 8 or 16 `uint32`s) |
| `A3M` | `30464 .. 30495` (`0x7700..0x771f`) | `32` | `1,024` | Packed `a3_meta` (`0..11`, `384 B`) + `k11` (`12..17`, `192 B`) + `B_8^(5)` Gray `cB`/`cU` (`18..23`, `192 B`) + `coset_blk` (`24..25`, `64 B`) + `id=351` scalars (`26..31`) |
| `SCR` | `30496 .. 30559` (`0x7720..0x775f`) | `64` | `2,048` | Preprocessing (`SCR_B+1[6..7]` live `e16/e17`, `SCR_B+12` `stage0a` output), `stage123` `A3M` counters (`SCR_B+40..45`), Stage-4 buffer (`0..29`), `dc4_drive_sram` 26x128b counters, `rho_w`, `OUT_BUF` |
| **Static RAM subtotal** | **`0 .. 30559`** | **`30,560`** | **`977,920`** | **`955.00 KiB` (all hot-path loads power-of-two masked, `oob_bad = 0`)** |
| `LANE_P[8]` | -- | `8` | `256` | Stage-1 lane bit-planes (`0 B` SWAR/T5BC globals) |
| Live-built SLP/LUT RAM | -- | -- | `1,366` | Separate static RAM for live-synthesized gate arrays built by `advice_slp_sram`: `bp5_g[215]*4` (`860 B`) + `bp5_u[32]*2` (`64 B`) + `bp63_g[63]*2` (`126 B`) + `bp63_o[24]*1` (`24 B`) + `lut_g[123]*2` (`246 B`) + `lut_o[23]*2` (`46 B`) |
| Full unified binary | -- | -- | `51,844` | Measured 100%-un-DCE'd `clang -Oz -fno-unwind-tables -fno-asynchronous-unwind-tables -Wall` (`0` warnings) `dc4_unified_compact.o` (ALL phase symbols verified via `objdump -d`, including `s1_8blk_fast`, `s2_coset_caps`, `s2_blk_eval`, `s2_filter_c13c14_64`, `maj_rc_op`, `bp_s2_c`, `advice_b8b_c`, `advice_k4dp_c`, `advice_slp_c`, zero-witness 4-stage `stage0_core_c` + `bdp_c` + `s0sub_c` + `cmk_c` + `chk_core_c`, `stage0b_c`, `stage0a_c`, `stage123_c`, `stage4_sel_c`, `startup_c`, `dc4_drive_c`): `__text = 50,660 B` + `__literal16 = 128 B` + `__const = 1,044 B` + `12 B` alignment (`0 B` unwind; Mach-O Segment `51,844 B`) |
| Fixed spec & anchor ROM | -- | -- | `1,024` | Fixed target-specific Table-21 `C00` (`112 B`) + 47-word round-8..17 core path constants `T21C_C[47]` (`188 B`, with 18 compile-time differences derived deterministically from `T21C_C[0..46]` + `KD[9..12]`; `260 B` if stored unfactored as 65 words in `r39_dc4.py`; ZERO `_T21P`!) + `PAAR_T[24]` (`96 B`) + `COSET_OFF`/`HI19`/`k11`/`coset_blk_cnt` (`96 B`) + `EV_LOOSE[26]` (`104 B`) + `F11` diffs (`32 B`) + `B_8^(5)`/`stage0a` masks (`36 B`) + `BP63` seed (`8 B`) + fixed `id=351` anchor scalars (`28 x 4 = 112 B`) = `784 B` factored (`856 B` unfactored), both `<= 1,024 B = 2^10 B` (`nonuniform_advice_log2_bytes = 10.0`; living across `__const = 1,044 B` and immediates in `__text`, conservatively double-counted at `1,024 B` on top of the full `.o` Segment; `__const` also includes standard FIPS 180-4 `IV` `32 B` + `K39` `156 B`) |
| Stack / register frame | -- | -- | `10,240` | `10.00 KiB` reserved stack (`>= 9,904 B` exact compiler-measured deepest arm64 online call stack: `main 832 + dc4_drive_c 656 + run_window 3,504 + s2_blk_eval 3,088 + s2_fm_tail/s2_sl_tail 1,696 + maj_rc_op <= 128 = 9,904 B`, `+336 B` stack margin; deepest offline stack `main 832 + advice_slp_c 1,856 + bp_s2_c 2,176 = 4,864 B << 10,240 B`, `stage0_core_c = 576 B`) |
| **Unified RAM Total** | -- | -- | **`1,042,650`** | **`<= 1,048,576 B = 2^20 B` (`memory_log2_bytes = 20`, `+5,926 B = +5.79 KiB` headroom)** |

Itemized nonuniform advice (`784 B` factored `T21C_C[47]` / `856 B` unfactored 65-word `_T21C`, both `<= 1,024 B = 2^10 B`, `nonuniform_advice_log2_bytes = 10.0`, `+168 B..+240 B` headroom below `2^10 B`, zero score penalty): ALL fixed target-specific differential/combinatorial specification constants and fixed `id=351` anchor scalars not generated on the fly -- ePrint 2026/1120 Table-21 `C00` constraints (`112 B`) + 47 `uint32` round-8..17 core path constants `T21C_C[47]` (`188 B`, or `260 B` if all 65 words stored raw; ZERO witness words `_T21P`!), `PAAR_T[24]` (`96 B`), `COSET_OFF[16]` + `HI19_N/K` + `k11[24]` + `coset_blk_cnt[16]` (`96 B`), `EV_LOOSE[26]` (`104 B`), `F11` target diffs (`32 B`), `B_8^(5)` constraint masks + `stage0a` `a18` masks (`36 B`), deterministic `BP63` seed `0xfbd64db4b2015106` (`8 B`, executed deterministically inside `advice_slp_sram`), and fixed `id=351` anchor scalars (`T_A[4], T_E[4], T_W[4], KD[5 nonzero], G16, W17PUB, FC, TC, W2_, EB1, R2, K4_C11, K4_W11C, K4_CA10, C_C17`, `28 x 4 = 112 B`). All derived runtime tables (`A3TAB`/`A3M`, `B_8^(5)` Gray basis `cB`/`cU`, `25`-block `(nk, a2lo)`-sorted `A2NK` schedule + `coset_blk`, `rec_u5_bp`/`BP63`/`ANF-LUT3` circuits, `UTAB`/`BM1..3`/`K4Q` + `MEM[qb|29]`, and `EV_WIN`/`GB_E`) are constructed deterministically inside `MEM` + the `1,366 B` SLP/LUT static RAM in strict acyclic phase order: **`startup_sram (loads k11 into MEM[A3M_B+12..17] and zeroes SCR) -> P0_core -> P0b -> P0a -> P2_a3 (stage123_sram p1=0,do_k4=0,p2=2^24 builds A3TAB+A3M using SCR_B+40..45) -> advice_b8b -> advice_k4dp (reads A3TAB+k11, writes (nk,a2lo)-sorted A2NK + coset_blk at MEM[A3M_B+24..25] using scratch MEM[0..12546] before UTAB exists, peak offline working RAM <= 425 KiB << 955 KiB) -> advice_slp (reads k11 + coset_blk at MEM[A3M_B+24..25], synthesizes rec_u5_bp + BP63 + ANF-LUT3) -> P1+P3 (stage123_sram p1=2^19,do_k4=1,p2=0 builds UTAB+BM1..3+K4Q+MEM[qb|29]) -> deterministic P4 (win_id=0..2047 with derive_rho_w + clamped 26-event stage4_sel_sram)`**.

**Explicit container test-harness cache disclosure (`experiments/r39_dc4.py`):** To keep all 8 organizer container experiments well under the 30-second container timeout (`<= 6.2s` each), the test harness `experiments/r39_dc4.py` embeds two LZMA-compressed test caches in `_B`: (i) `_K` (`12,864 B`), the cached deterministic output of `advice_k4dp_sram` (`k11[24]`, `coset_blk_cnt[16]`, and the `25 x 256` `(nk, a2lo)`-sorted `A2NK` table, which would otherwise take ~15 minutes in pure Python at `na3 = 2,048` although it runs in `< 2^40` ops in C); and (ii) `_L_` (`512 B`), `32` genuine live Standard-IV pairs (`8` T1 + `24` T2) used by `r39-dc4-live-pairs` (`8` T1 + `8` T2 = `16` pairs) and the live-pair SMC experiments (`r39-dc4-smc-t1-m1` using `8` live T1 pairs, `r39-dc4-smc-t2-m5` using `24` live T2 pairs). Neither cache is nonuniform advice of the attack: in the attack algorithm, `advice_k4dp_sram` computes `(nk, a2lo)`-sorted `A2NK` and `coset_blk` (`MEM[A3M_B+24..25]`) deterministically from scratch (live-verified on `nc = 2` cosets + non-clobbering `A3M+24` + tight-cap stop in `r39-dc4-algebra`, charged at `AUX_ADV_K4DP = 2^40`), while `advice_b8b_sram`, `advice_slp_sram` (`rec_u5_bp`, `BP63`, `ANF-LUT3`), and `stage123_sram` (`UTAB`, `BM1..3`, `K4Q`) already execute live at full scale inside `DC4Tables.__init__` with zero cached circuits or tables.

## 4. Exact Boolean-Gate Accounting (`caps-v7` / `hashsmash-gate-ledger-v2`)

### 4.1 Theorem 4.1 (Unconditional Program-Enforced Online Gate Upper Bound)

All online primitive counts follow the exact published `hashsmash-operation-gate-caps-v7.json` cap table (`not = 0`, `extend w=256 = 0`, `fixed_shift = 0`, `fixed_rotate = 0`, `bit1 = 1`, `sel1 = 3`, `bit8 = 8`, `eq8 = 15`, `add8 = 34`, `ucomp8 = 29`, `sel8 = 24`, `bit16 = 16`, `eq16 = 31`, `sel16 = 48`, `ctz16 = 58`, `ucomp16 = 61`, `add16 = 74`, `bit23 = 23`, `ucomp23 = 89`, `add23 = 109`, `bit25 = 25`, `eq25 = 49`, `ctz25 = 100`, `add25 = 119`, `add28 = 134`, `bit31 = 31`, `eq31 = 61`, `add31 = 149`, `bit32 = 32`, `eq32 = 63`, `sel32 = 96`, `ctz32 = 137`, `add32 = 154`, `bit64 = 64`, `ctz64 = 312`, `add64 = 314`, `sel64 = 192`, `ucomp128 = 509`, `add128 = 634`, `bit256 = 256`, `branch_if = 192`, `comp39 = 67,133`).

In every window `w`, `run_window` maintains 26 exact 23-bit event counters `e_w[0..25]` guarded BEFORE increment by hard per-window caps `EV_WIN[0..25]`, and the outer driver `dc4_drive_sram` maintains 128-bit cumulative counters `G[0..25]` guarded BEFORE launching window `w` by `G[k] + EV_WIN[k] <= GB_E[k]`. Therefore, across EVERY execution path (regardless of randomness, aborts, or collisions), `sum_w e_w[k] <= GB_E[k]` holds **unconditionally** (program-enforced limit, zero sample scaling!).

Fixed a-priori compile-time run length and pure shift-add Stage-4 derived limits (from `sel_2048_dc5.json` ONLY, SHA-256 `ab3a0e61651bd6b7fbe9528d7c2651d9f881adb52dfd304fda29ed8cf2581d70`, zero reads of `heldout_8192_dc5` or `smc_dc5_7x2048_v2`):
- `W_total = 628 << 57 = 90504338111637487616`, `W_CV = 24576`, `N_CV = W_total * W_CV = 2224234613431602895650816`.
- `EV_WIN[0..25] = (2048, 1231740, 438074, 181, 1397498, 1412425, 339062, 169991, 133894, 9241, 91621, 52778, 52921, 13525, 22437, 12987, 12903, 6594, 3404, 1057, 924519, 261589, 16526, 2446, 3318, 286)`.
- `GB_E[0..25] = (159343714180516972333056, 105348470762880444893678460, 37340542360224746808192826, 5022946573624536989877, 119347721068295455914676986, 120541303592353995056057673, 28869090519455665014254710, 14433617082059117771790343, 11352290742894052243540742, 761269241351625540379673, 7733150638324422193276389, 4419463160988853443022378, 4419827653069295233060537, 1104873910448447742293205, 1866153360053053648033701, 1066936462856131230839483, 1066902965645052802511463, 536681665729884869106114, 268252383434898273209676, 76672818196812576850977, 78384576900951451609471847, 22149957644368586891066837, 1367448737563409131782286, 190589497273704287046030, 246285548768292323200246, 17352925277337524633886)`.
- Specifically, `GB_E[25] (EV_GOOD) = 17352925277337524633886`.

**Theorem 4.1 (`28 x 38` Static Upper-Bound Matrix):** For every window (completed or cap-aborted) and for the full `W_total`-window execution, every operation count `C_op` (`op in 0..37`) satisfies `C_op <= sum_{r=0}^{27} mult_r * M[r][op]` where `M[0..27][0..37]` (exact nonzero terms per row, matching `dc4_prod_v5.c` `thm41_window_bound` and `r39_dc4.py` `_TM28` 1-to-1) is:

| Row | Multiplier | Exact Nonzero `caps-v7` Operation Coefficients (`op: count`) |
| --- | ---: | --- |
| W_total (outer loop + packed SCR 128b counter mask/merge + <=1 abort) | `90504338111637487616` | `bit1:136`, `eq8:2`, `add8:1`, `ucomp8:2`, `bit16:1`, `sel16:129`, `ctz16:1`, `ucomp16:130`, `add16:131`, `ucomp23:2`, `add23:2`, `bit25:1`, `ctz25:1`, `add25:1`, `bit32:9`, `sel32:1`, `ctz32:1`, `add32:8`, `bit64:1`, `ctz64:1`, `add64:1`, `sel64:1`, `ucomp128:28`, `add128:53`, `bit256:128`, `branch_if:61` |
| N_CV = W_total * 24576 (comp39 + CV-hoist + s1_8blk_fast + byte-OR limbs) | `2224234613431602895650816` | `bit1:28`, `bit8:192`, `eq8:64`, `add8:12`, `ucomp8:8`, `ucomp16:4`, `add16:1`, `add23:2`, `bit32:24`, `add32:28`, `bit256:119`, `branch_if:149`, `comp39:1` |
| GB_E[0] (EV_S1_SLOW: rare 8x s1_blk_slow fallback) | `159343714180516972333056` | `bit1:40`, `eq8:16`, `add8:8`, `ucomp8:8`, `bit23:48`, `ucomp23:1`, `add23:41`, `bit256:156`, `branch_if:212` |
| GB_E[1] (EV_BAND_FAST: 3x4096 aligned BM + 4-line br + 132-sel1) | `105348470762880444893678460` | `bit1:1`, `sel1:132`, `bit8:3`, `eq8:1`, `ucomp8:1`, `eq16:1`, `add16:2`, `ucomp23:2`, `add23:1`, `bit32:9`, `ctz32:1`, `add32:8`, `bit256:2`, `branch_if:9` |
| GB_E[2] (EV_BAND_SLOW: pos<67 splice + 3-line br + 132-sel1) | `37340542360224746808192826` | `sel1:132`, `bit8:3`, `eq8:1`, `ucomp8:1`, `eq16:1`, `add16:5`, `ucomp23:2`, `add23:1`, `bit32:9`, `ctz32:1`, `add32:8`, `bit256:4`, `branch_if:8` |
| GB_E[3] (EV_PF_WRAP: d26_max < 67 16-coset fallback) | `5022946573624536989877` | `sel1:4080`, `bit8:3`, `eq8:1`, `eq16:1`, `add16:32`, `ucomp23:2`, `add23:1`, `add28:16`, `bit32:9`, `ctz32:1`, `add32:8`, `bit256:32`, `branch_if:4` |
| GB_E[4] (EV_BMH: 38g lut_coset_off + direct 225-bit1 25x5 tag cmp) | `119347721068295455914676986` | `bit1:263`, `bit8:2`, `add8:4`, `ucomp8:1`, `sel8:1`, `bit16:1`, `eq16:1`, `ctz16:1`, `add16:1`, `ucomp23:1`, `add23:1`, `eq25:1`, `add28:1`, `branch_if:3` |
| GB_E[5] (EV_UTAB: 120-sel1 u5 mux + 215g rec_u5_bp + Gu&M30 check) | `120541303592353995056057673` | `bit1:215`, `sel1:120`, `ucomp23:1`, `add23:1`, `bit25:1`, `eq25:1`, `ctz25:1`, `add25:1`, `eq31:1`, `bit32:2`, `add32:1`, `branch_if:3` |
| GB_E[6] (EV_UTAB_HIT: hi2 = (Gm-Gu)>>30 parity check on Gu&M30 hits only) | `28869090519455665014254710` | `bit1:1`, `ucomp23:1`, `add23:1`, `add32:1`, `branch_if:2` |
| GB_E[7] (EV_CLAW: 29g lut_cb + 1 add8 COSET + claw setup + wrs) | `14433617082059117771790343` | `bit1:29`, `add8:1`, `add16:1`, `ucomp23:1`, `add23:1`, `bit32:24`, `add32:19`, `branch_if:24` |
| GB_E[8] (EV_S2G_F: shared-carry coset header fast-class) | `11352290742894052243540742` | `bit1:10`, `eq8:2`, `ucomp23:1`, `add23:3`, `branch_if:33` |
| GB_E[9] (EV_S2G_SNC: shared-carry coset header slow-no-carry) | `761269241351625540379673` | `bit1:10`, `eq8:2`, `ucomp23:1`, `add23:3`, `branch_if:29` |
| GB_E[10] (EV_S2S_F0: shared-carry block BP63 + fast-0, 286 b256, 20 br) | `7733150638324422193276389` | `bit8:112`, `eq8:16`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:1`, `bit256:286`, `branch_if:20` |
| GB_E[11] (EV_S2S_F1: shared-carry block BP63 + fast-1, 291 b256, 20 br) | `4419463160988853443022378` | `bit8:112`, `eq8:16`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:1`, `bit256:291`, `branch_if:20` |
| GB_E[12] (EV_S2S_F2: shared-carry block BP63 + fast-2, 297 b256, 20 br) | `4419827653069295233060537` | `bit8:112`, `eq8:16`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:1`, `bit256:297`, `branch_if:20` |
| GB_E[13] (EV_S2S_SNC: shared-carry block BP63 + snc, 305 b256, 20 br) | `1104873910448447742293205` | `bit8:112`, `eq8:16`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:1`, `bit256:305`, `branch_if:20` |
| GB_E[14] (EV_S2V_F0: variable-carry block csb + BP63 + fast-0, 299 b256, 65 br) | `1866153360053053648033701` | `bit1:10`, `bit8:112`, `eq8:18`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:3`, `bit256:299`, `branch_if:65` |
| GB_E[15] (EV_S2V_F1: variable-carry block csb + BP63 + fast-1, 304 b256, 65 br) | `1066936462856131230839483` | `bit1:10`, `bit8:112`, `eq8:18`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:3`, `bit256:304`, `branch_if:65` |
| GB_E[16] (EV_S2V_F2: variable-carry block csb + BP63 + fast-2, 310 b256, 65 br) | `1066902965645052802511463` | `bit1:10`, `bit8:112`, `eq8:18`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:3`, `bit256:310`, `branch_if:65` |
| GB_E[17] (EV_S2V_MID: variable-carry block csb + BP63 + mid, 345 b256, 69 br) | `536681665729884869106114` | `bit1:10`, `bit8:112`, `eq8:18`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `bit23:2`, `ucomp23:1`, `add23:5`, `bit256:345`, `branch_if:69` |
| GB_E[18] (EV_S2V_SNC: variable-carry block csb + BP63 + snc, 314 b256, 61 br) | `268252383434898273209676` | `bit1:10`, `bit8:112`, `eq8:19`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `ucomp23:1`, `add23:3`, `bit256:314`, `branch_if:61` |
| GB_E[19] (EV_S2V_SC: variable-carry block csb + BP63 + sc, 454 b256, 212 br) | `76672818196812576850977` | `bit1:12`, `bit8:112`, `eq8:19`, `add8:1`, `ucomp8:1`, `ucomp16:2`, `add16:2`, `bit23:2`, `ucomp23:1`, `add23:5`, `bit256:454`, `branch_if:212` |
| GB_E[20] (EV_S2_L64: branchless 64b c13/c14 pre-filter on non-zero limbs) | `78384576900951451609471847` | `bit8:7`, `eq8:1`, `ucomp23:1`, `add23:1`, `bit64:22`, `branch_if:2` |
| GB_E[21] (EV_KAP: 1-br load_a2nk + 68g lut_nk5 + 180b1 solve_y + inF10) | `22149957644368586891066837` | `bit1:248`, `bit8:7`, `eq8:1`, `sel16:1`, `add16:2`, `ucomp23:1`, `add23:1`, `add31:1`, `bit32:6`, `eq32:1`, `sel32:1`, `add32:7`, `bit64:1`, `ctz64:1`, `add64:1`, `sel64:1`, `branch_if:4` |
| GB_E[22] (EV_INF10_8: 1-br load_a3_meta + 1 a3 load + 8 a3 filter iters) | `1367448737563409131782286` | `bit1:8`, `add8:4`, `sel16:1`, `ucomp23:1`, `add23:1`, `bit32:88`, `eq32:8`, `sel32:1`, `add32:32`, `sel64:1`, `branch_if:27` |
| GB_E[23] (EV_INF10_16: 1-br load_a3_meta + 2 a3 loads + 16 a3 filter iters) | `190589497273704287046030` | `bit1:16`, `add8:5`, `sel16:1`, `ucomp23:1`, `add23:1`, `bit32:176`, `eq32:16`, `sel32:1`, `add32:64`, `sel64:1`, `branch_if:51` |
| GB_E[24] (EV_F10: E9/E8/w8 + inF8 check) | `246285548768292323200246` | `ucomp23:1`, `add23:1`, `bit32:19`, `eq32:1`, `add32:13`, `branch_if:2` |
| GB_E[25] (EV_GOOD: verify_good_pair_full + 2x comp39) | `17352925277337524633886` | `bit1:14`, `ucomp23:1`, `add23:1`, `bit32:596`, `eq32:35`, `add32:420`, `branch_if:29`, `comp39:2` |

Line-by-line justification of `M` (zero cross-category headroom borrowing; every single category is bounded explicitly on its own width): Row `0` (`W_total`) bounds the entire per-window outer driver `dc4_drive_sram` (unrolled `k = 0..25` packed `SCR` 128-bit counter loads/stores/merges plus exact `<=1` cap-abort pre-guard headroom for `s2_coset_caps`/`load_a3_meta`, charged at `136 bit1, 129 sel16, 130 ucomp16, 131 add16, 128 bit256, 28 ucomp128, 53 add128, 61 branch_if, 1 add8, 2 eq8, 2 ucomp8, 2 add23, 1 sel32, 1 sel64` -- verified with `0` violations across `200` single-CV windows and `150 x 26` cap-abort paths!). Row `1` (`N_CV`) bounds prefix `comp39` (`1`), CV setup with hoisted `cw_fc_m`/`CA1_m_FC_p`, `s1_prep` (`9 bit1`), `s1_8blk_fast` (`19 bit1`, `119 b256`, `149 br` -> exact `28 bit1` per CV!), and `64` byte-OR limb checks (`192 bit8, 64 eq8`). Row `2` (`EV_S1_SLOW`) bounds rare `8x s1_blk_slow` fallback (`156 b256, 212 br`). Rows `3-5` (`EV_BAND_FAST`, `EV_BAND_SLOW`, `EV_PF_WRAP`) bound aligned `3 x 4,096` Bloom lookup + 4-line/3-line branch-hoisted constant shift + 4-stage `132-sel1` (`54+37+25+16`) sparse barrel shift (`9/8 br, 132 sel1`) and rare `d26_max < 67` wrap (`4080 sel1`). Row `6` (`EV_BMH`) bounds `33<=38g lut_coset_off` + `225-bit1` direct `25x5` tag compare (`263 b1`) + exact narrow `u5` tag hash (`4 add8, 2 bit8, 1 ucomp8, 1 sel8`). Row `7` (`EV_UTAB`) bounds `120-sel1` `25x5` `u5` MUX + `215g rec_u5_bp` + `Gu & M30 == G30` (`215 b1, 120 s1, 3 br`). Row `8` (`EV_UTAB_HIT`) bounds the `hi2 = (Gm - Gu) >> 30` parity check (`1 add32, 1 bit1, 2 br`) evaluated ONLY on `Gu & M30 == G30` hits. Row `9` (`EV_CLAW`) bounds `27<=29g lut_cb` + `1 add8` `COSET_OFF` + claw setup + `wrs` (`add16=1`, `24 br` covering `21` carry-free half-adder loop branches + `3` setup branches). Rows `10-11` (`EV_S2G_F`, `EV_S2G_SNC`) bound the shared-carry coset header evaluated ONCE per constant-carry block group (`<= 33/29 br`). Rows `12-15` (`EV_S2S_F0/F1/F2/SNC`) bound shared-carry `BP63` blocks (`0` `csb` gates! `286/291/297/305 b256`, `20 br` each). Rows `16-21` (`EV_S2V_F0/F1/F2/MID/SNC/SC`) bound variable-carry `csb` + `BP63` blocks (`299/304/310/345/314/454 b256`, `65/65/65/69/61/212 br`, verified exhaustively across `5,242,880` blocks in `dc4_prod_v5 verify_s2`, `MISMATCHES = 0`!). Row `22` (`EV_S2_L64`) bounds the branchless 64-bit `c13`/`c14` pre-filter (`22 bit64, 7 bit8, 1 eq8, 2 br`) executed once per non-zero 64-bit limb of `ok29`. Row `23` (`EV_KAP`) bounds 1-branch `load_a2nk` (`sel64+sel32+sel16`) + `68g lut_nk5+decomp` + `180b1 solve_y` (`248 b1`, zero redundant `s0(yf)-yf`!) + full 32-bit `kap/K_/w10` + `inF10` (`7 add32, 6 bit32, 1 eq32`). Rows `24-25` (`EV_INF10_8`, `EV_INF10_16`) separately bound 1-branch `load_a3_meta` + 8-entry (`32 add32, 88 bit32, 8 eq32, 27 br`) vs 16-entry (`64 add32, 176 bit32, 16 eq32, 51 br`) `a_3` filter loops. Row `26` (`EV_F10`) bounds `E9, E8, w8 + inF8`. Row `27` (`EV_GOOD`) bounds `verify_good_pair_full` (`14 b1, 596 b32, 420 a32, 35 e32, 29 br`) + `2 x comp39`.

Exact program-enforced global online + Phase `P4` selection (`2,048` `EV_LOOSE` windows via identical Theorem 4.1 `run_window` lowering) category counts `ub_online[0..36] + ub_p4[0..36]` (summing `M_ROWS` + `2,048 * thm41_ub(24576, EVL)` directly, zero rounding):
- `online_bit1`: online = `63603814396965340663547025986`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `4432301670400`, total count = `63603814396965345095848696386`, cap = `1` gates, subtotal = `63603814396965345095848696386` gates.
- `online_sel1`: online = `33320399785352752822292628672`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `2452409548800`, total count = `33320399785352755274702177472`, cap = `3` gates, subtotal = `99961199356058265824106532416` gates.
- `online_bit8`: online = `4324170820041382811381504297`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `261056626688`, total count = `4324170820041383072438130985`, cap = `8` gates, subtotal = `34593366560331064579505047880` gates.
- `online_eq8`: online = `783407151092090300307623278`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `46046121984`, total count = `783407151092090346353745262`, cap = `15` gates, subtotal = `11751107266381355195306178930` gates.
- `online_add8`: online = `548771814389571433569023360`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `38260443136`, total count = `548771814389571471829466496`, cap = `34` gates, subtotal = `18658241689245430042201860864` gates.
- `online_ucomp8`: online = `303664456839720681847598403`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `21332234240`, total count = `303664456839720703179832643`, cap = `29` gates, subtotal = `8806269248351900392215146647` gates.
- `online_sel8`: online = `119347721068295455914676986`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8589934592`, total count = `119347721068295464504611578`, cap = `24` gates, subtotal = `2864345305639091148110677872` gates.
- `online_bit16`: online = `119347811572633567552164602`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8589936640`, total count = `119347811572633576142101242`, cap = `16` gates, subtotal = `1909564985162137218273619872` gates.
- `online_eq16`: online = `262041757137974272153538149`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `19328401408`, total count = `262041757137974291481939557`, cap = `31` gates, subtotal = `8123294471277203035940126267` gates.
- `online_sel16`: online = `23719670938822101545797617`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `1225000960`, total count = `23719670938822102770798577`, cap = `48` gates, subtotal = `1138544205063460932998331696` gates.
- `online_ctz16`: online = `119347811572633567552164602`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8589936640`, total count = `119347811572633576142101242`, cap = `58` gates, subtotal = `6922173071212747416241872036` gates.
- `online_ucomp16`: online = `54026534055174628480401190`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `3137605632`, total count = `54026534055174631618006822`, cap = `61` gates, subtotal = `3295618577365652528698416142` gates.
- `online_add16`: online = `622995561775550287911534475`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `42748614656`, total count = `622995561775550330660149131`, cap = `74` gates, subtotal = `46101671571390724468851035694` gates.
- `online_bit23`: online = `8875207248518209563900870`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `889192448`, total count = `8875207248518210453093318`, cap = `23` gates, subtotal = `204129766715918840421146314` gates.
- `online_ucomp23`: online = `705768015381573918045135796`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `50042245120`, total count = `705768015381573968087380916`, cap = `89` gates, subtotal = `62813353368960083159776901524` gates.
- `online_add23`: online = `609113225354155403751756345`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `43095429120`, total count = `609113225354155446847185465`, cap = `109` gates, subtotal = `66393341563602943706343215685` gates.
- `online_bit25`: online = `120541394096692106693545289`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8589936640`, total count = `120541394096692115283481929`, cap = `25` gates, subtotal = `3013534852417302882087048225` gates.
- `online_eq25`: online = `239889024660649450970734659`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `17179869184`, total count = `239889024660649468150603843`, cap = `49` gates, subtotal = `11754562208371823939379588307` gates.
- `online_ctz25`: online = `120541394096692106693545289`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8589936640`, total count = `120541394096692115283481929`, cap = `100` gates, subtotal = `12054139409669211528348192900` gates.
- `online_add25`: online = `120541394096692106693545289`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8589936640`, total count = `120541394096692115283481929`, cap = `119` gates, subtotal = `14344425897506361718734349551` gates.
- `online_add28`: online = `119428088213473448506515018`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8606711808`, total count = `119428088213473457113226826`, cap = `134` gates, subtotal = `16003363820605443253172394684` gates.
- `online_bit31`: online = `0`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `0`, total count = `0`, cap = `31` gates, subtotal = `0` gates.
- `online_eq31`: online = `120541303592353995056057673`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `8589934592`, total count = `120541303592354003645992265`, cap = `61` gates, subtotal = `7353019519133594222405528165` gates.
- `online_add31`: online = `22149957644368586891066837`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `1073741824`, total count = `22149957644368587964808661`, cap = `149` gates, subtotal = `3300343689010919606756490489` gates.
- `online_bit32`: online = `2226918942226491835303786373`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `163578923008`, total count = `2226918942226491998882709381`, cap = `32` gates, subtotal = `71261406151247743964246700192` gates.
- `online_eq32`: online = `36992617434730234223447861`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `2506096640`, total count = `36992617434730236729544501`, cap = `63` gates, subtotal = `2330534898388004913961303563` gates.
- `online_sel32`: online = `23708086383543811947382769`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `1224738816`, total count = `23708086383543813172121585`, cap = `96` gates, subtotal = `2275976292820206064523672160` gates.
- `online_ctz32`: online = `142694126574016927876348779`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `10738468864`, total count = `142694126574016938614817643`, cap = `137` gates, subtotal = `19549095340640320590230017091` gates.
- `online_add32`: online = `1848976432127749037196624229`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `132439359488`, total count = `1848976432127749169635983717`, cap = `154` gates, subtotal = `284742370547673372123941492418` gates.
- `online_bit64`: online = `1746610739969638633936935087`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `95563024384`, total count = `1746610739969638729499959471`, cap = `64` gates, subtotal = `111783087358056878687997406144` gates.
- `online_ctz64`: online = `22150048148706698528554453`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `1073743872`, total count = `22150048148706699602298325`, cap = `312` gates, subtotal = `6910815022396490275917077400` gates.
- `online_add64`: online = `22150048148706698528554453`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `1073743872`, total count = `22150048148706699602298325`, cap = `314` gates, subtotal = `6955115118693903675121674050` gates.
- `online_sel64`: online = `23708086383543811947382769`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `1224738816`, total count = `23708086383543813172121585`, cap = `192` gates, subtotal = `4551952585640412129047344320` gates.
- `online_ucomp128`: online = `2534121467125849653248`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `57344`, total count = `2534121467125849710592`, cap = `509` gates, subtotal = `1289867826767057502691328` gates.
- `online_add128`: online = `4796729919916786843648`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `108544`, total count = `4796729919916786952192`, cap = `634` gates, subtotal = `3041126769227242927689728` gates.
- `online_bit256`: online = `7314457527530528440119213355`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `468252360704`, total count = `7314457527530528908371574059`, cap = `256` gates, subtotal = `1872501127047815400543122959104` gates.
- `online_branch_if`: online = `4108793357491587617592503861`, Phase `P4` (`2,048` `EV_LOOSE` windows) = `287374960640`, total count = `4108793357491587904967464501`, cap = `192` gates, subtotal = `788888324638384877753753184192` gates.
- `online_comp39`: online = `2258940463986277944918588`, Phase `P4` (`2,048` `EV_LOOSE` windows + `2,048` `derive_rho_w`) = `54528000` (bounded by `H_CAP_P4 = 55000000`), cap = `67133` gates.
- **Online total:** `B_online = 3828367010965582138295982417352` gates (`2^85.744360728661` canonical complete-hash equivalents = `42.3004B` g/win); **Phase `P4` `run_window` non-`comp39` total (charged directly in the 37 `caps-v7` categories above):** `B_P4_win_nonc39 = 244738252761088` gates.

### 4.2 Offline Preprocessing (`P0_core -> P0b -> P0a -> P2_a3 -> advice_* -> P1+P3 -> P4`), Startup Init, and Terminal Output (`S13_out`)

ALL **ten** offline preprocessing, table/SLP construction, streaming Phase `P4` aggregation wrapper, startup, and terminal output routines in `offline_preprocessing_and_output_aux_ops` (`stage0_core_sram`, `stage0b_sram`, `stage0a_sram`, `advice_b8b_sram`, `advice_k4dp_sram`, `advice_slp_sram`, `stage123_sram`, `stage4_sel_sram`, `startup_sram`, `s13_out_sram`) are implemented **100% verbatim** as complete, hard-capped static-RAM functions operating inside `MEM[0..30559]` in `experiments/r39_dc4.py` (ZERO unexhibited external search routines!). Statically over the exhibited source of `experiments/r39_dc4.py` (directly verifiable via `ast.parse`), all **66 static-RAM functions (`63` K-priced transitive-call-graph reachable, `run_window_py` NOT reachable!)** contain ZERO Python lists/heap allocations (`List`/`Dict`/`Set`/`ListComp`), ZERO Python PRNG calls (`random.Random`/`getrandbits`/`randrange`/`randint` are absent across all 63 K-priced reachable functions; all pseudorandom sampling in `stage0_core_sram`/`stage0b_sram`/`stage0a_sram` uses the explicit exhibited 256-bit **`xoshiro256+`** word-RAM generator `_nx(mem)` stored in `MEM[31]` with period `2^256 - 1`, 100% charged inside each step's `ck(step)` guard!), ZERO `bit_count`, ZERO `bit_length`, ZERO multiplication/division/mod, ZERO `sort()`/`sorted()`, and ZERO floats -- with an explicit pre-work hard-stop guard `ck(step)` BEFORE every loop step (`program_enforced_limit`). Every auxiliary primitive in these 10 routines is conservatively priced at **`neutral_caps.K = 6,375`** gates, while the `2,048` deterministic Phase `P4` `run_window` executions are priced directly inside the 38 `caps-v7` columns (36 integer ledger categories + `online_branch_if` + `target_compressions`) in Section 4.1:
- **Offline Phase `P0_core` (`stage0_core_sram` + `_bdp` + `_s0sub` + `_cmk` + `_chk_core_sram`, zero-witness 4-stage Table-21 round-8..17 core solver):** Executes the complete zero-witness 4-stage Table-21 bit-condition-guided core search directly in static RAM using ONLY pure Table-21 differential path constants `_T21C` (`188 B` factored `T21C_C[47]` / `260 B` unfactored 65-word `_T21C` in advice ROM, ZERO `id=351` witness words `_T21P`!): (Stage 1) builds `GF(2)` `dS0` affine subspaces for `(A_13, A_14, A_16)` via `_s0sub`, samples `(A_13, A_14)`, solves `(A_15, A_12)` via hybrid `_bdp` + `free_mask` bit-flipping (`m_ = fm & ~(dx & M31)`) with `tM17` pre-check, and solves `(A_16, E_16)`; (Stage 2) solves `(A_11, E_15, E_14, A_10, E_13, A_9, E_12, A_8)` via `_bdp` + `_cmk` carry-feasibility guards; (Stage 3) solves `(E_11, A_7, E_10, E_9, E_8, W_12..15)` satisfying `ds0(W_12) == -D11`; (Stage 4) samples `E_17` into `MEM[SCR_B+1]` slot `7` (with `E_16` at slot `6`) and runs full 14-round + `A'_4..7 == A_4..7` + `EB1` + `r=18` verification via `_chk_core_sram` (`0` `comp39` calls!). Every inner loop step is pre-guarded by `ck(step)` strictly dominating actual non-free word-RAM ops (`ck(512)` outer `2x _ssamp`, `ck(2048)` `c16 + _cmk`, `ck(2048)` `tc13 _cmk`, `ck(8192)` per `_bdp`, `ck(64)` per `u`-submask iter, `ck(1024)` before `e12..15/w12..15` write, `ck(18432)` per `_chk_core_sram`), enforcing dedicated caps `H_CAP_CORE = 0` compressions + `AUX_CAP_CORE = 2^60 = 1152921504606846976` K-priced ops (live-verified in `r39-dc4-algebra` solving Stage 1 fresh `A_12..16 + E_16 != id=351` on random 256-bit seeds inside `ac = 2^28` + tight-cap stop at `ac = 10,000` + full `_chk_core_sram` pass on `id=351`; full 4-stage convergence registered under `H3-p0-preproc`).
- **Offline Phase `P0b` (`stage0b_sram`, randomized `(T_W, T_A, T_E, R2, EB1)` extraction from `MEM[0..8]`):** Writes live `(T_W, T_A, T_E, EB1, R2)` into `MEM[SCR_B..SCR_B+1]`, hard-guarded at `AUX_CAP_P0B = 2^50 = 1125899906842624` K-priced ops (`p0b_ok = 1` in `r39-dc4-algebra`).
- **Offline Phase `P0a` (`stage0a_sram`, randomized round-18..38 SFS collision solver consuming live `MEM[0..8]` + `MEM[SCR_B..SCR_B+1]` including live `e16/e17` in `SCR_B+1[6..7]` -- ZERO `_T21P`!):** Writes candidate `CV` to non-clobbering `MEM[SCR_B+12]` (preserving `MEM[SCR_B..SCR_B+1]`), with separate dedicated cap `H_CAP_P0A = 2^75 = 37778931862957161709568` compressions + `AUX_CAP_P0A = 2^78 = 302231454903657293676544` K-priced ops; **verified LIVE in `r39-dc4-algebra` on 2 independent 256-bit `xoshiro256+` seeds finding 2 distinct fresh 39-round SFS collisions `CV_new1 != CV_new2 != CV_PUB`** (asserting `SCR_B` uncorrupted) plus tight-cap stop at `ac = 2048` (`p0a_live_ok = 1`).
- **Offline Deterministic Table/SLP Synthesis (`AUX_ADVICE = 2^24 + 2^40 + 2^55 = 36029896547368960` K-priced ops, executed AFTER `P2_a3` builds `A3TAB+A3M` and BEFORE `P1+P3` builds `UTAB`, peak offline working RAM `<= 425 KiB << 955 KiB`):** (i) **`advice_b8b_sram` (`2^24 = 16777216`):** exact deterministic `B_8^(5)` GF(2) + Gray solver (`704 B`, verified bit-exact live at full scale); (ii) **`advice_k4dp_sram` (`2^40 = 1099511627776`):** reads `A3TAB` (`MEM[30208..30463]`) + `k11` (`MEM[A3M_B+12..17]`), runs exact deterministic `step_1cls` backward-DP + forward DFS + `2.2e9` top-block packer (`ck(128)` per pack) + in-place insertion sort by `(nk, a2lo)` (`ck(128)` per outer/inner step) with `0xFFFF` sentinels using scratch `MEM[0..12546]` (`423 KiB <= 425 KiB << 955 KiB`), and writes `(nk, a2lo)`-sorted `A2NK` (`MEM[29696..30095]`) and non-clobbering `coset_blk` (`MEM[A3M_B+24..25]`; verified live on **`nc = 2` cosets** asserting BOTH `c = 0` and `c = 1` survive in `A3M_B+24` + tight-cap stop at `ac = 2048`); and (iii) **`advice_slp_sram` (`2^55 = 36028797018963968`):** **FULL-SCALE LIVE 0-ERROR DETERMINISTIC SYNTHESIS** of ALL THREE circuits directly in `MEM`: `rec_u5_bp` (`208 <= 215` gates, **exhaustively verified `524,288 / 524,288` live with `0` failures**), **`BP63`** via `_bp_sram` (`63` XORs, **`24 / 24` exact live**, executed deterministically with itemized seed `0xfbd64db4b2015106` inside `AUX_ADV_SLP = 2^55`), and `ANF-LUT3` (`33 + 27 + 59 = 119 <= 123` gates, `<= 38 / 29 / 64`, reading `coset_blk` from `MEM[A3M_B+24..25]`, **`56 / 56` exact live**; tight-cap stop at `ac = 4096` -> `adv_sram_ok = 1`).
- **Phases `P2_a3` & `P1+P3` (`stage123_sram`, deterministic dirty-RAM clear + aligned `MEM` table build):** Split cleanly into `P2_a3` (`p1=0, do_k4=0, p2=2^24` building `A3TAB` + `A3M` using `SCR_B+40..45` before `advice_k4dp_sram`) and `P1+P3` (`p1=2^19, do_k4=1, p2=0` building `UTAB`, `3 x 4,096` `BM1/BM2/BM3`, and `32w`-aligned `K4Q` with `MEM[qb|29] = (max_nk << 16) | min_nk` after `advice_slp_sram`). Exact combined guarded count across both calls = `34,631,822,528 <= AUX_CAP_P13 = 2^37 = 137438953472` K-priced ops (`3.97x` headroom; verified live in `r39-dc4-algebra`, `p13_ok = 1`).
- **Phase `P4` (deterministic `2,048` `EV_LOOSE` calibration windows `win_id = 0..2047` with `derive_rho_w(w)` priced in the 38 `caps-v7` categories + clamped streaming 3-mode in-place static-RAM wrapper `stage4_sel_sram`):** Phase `P4` executes **deterministically** (zero randomness) on `win_id = 0..2047` using `derive_rho_w(w)` and loose per-window caps `EV_LOOSE[0..25] = (8192, 4194304, 1048576, 512, 4194304, 4194304, 1048576, 524288, 524288, 32768, 262144, 131072, 131072, 32768, 65536, 32768, 32768, 16384, 8192, 4096, 2097152, 524288, 65536, 8192, 8192, 1024)`, reproducing the exact `EV_WIN[0..25]` and `GB_E[0..25]` limits; furthermore, `stage4_sel_sram` (`mode = 2`) unconditionally clamps outputs at `(EV_WIN[k], GB_E[k])` so `gate-ledger.json` bounds hold across every possible input! All `2,048 * thm41_ub(24576, EV_LOOSE)` operations (`ub_p4[0..36]`, `244,738,252,761,088` gates) are priced directly inside the 36 `caps-v7` integer categories + `online_branch_if` (`192` gates) + `target_compressions` (`H_CAP_P4 = 55000000 >= 2,048*(24576 + 2*1024) + 2,048 = 54,528,000`). Decoupled streaming `stage4_sel_sram` operates 100% in-place inside `MEM[SCR_B..SCR_B+29]` (`960 B`, ZERO calls to `run_window_py`, exact `6,819,432 <= AUX_P4_WRAP = 8000000` K-priced ops, `p4_exact_ok = 1`).
- **Once-Per-Run Startup (`startup_sram`):** Loads `6` words (`k11[0..23]`) into `MEM[A3M_B+12..17]` and zeroes `16` `SCR` words (`1,408 <= AUX_STARTUP = 1000000` K-priced ops, verified live).
- **Terminal Output (`s13_out_sram`):** Serializes the colliding 128-byte big-endian pair `(B_0||M_0, B_0||M_1)` into `MEM[SCR_B+32..SCR_B+39]` (`768 <= AUX_CAP_OUT = 1024` K-priced ops, verified live).
- **Total auxiliary preprocessing, table/SLP construction, Phase `P4` wrapper, startup & output ops (`offline_preprocessing_and_output_aux_ops`, strict `program_enforced_limit` across all 10 exhibited AST-pure static-RAM routines):** `AUX_TOT = 1152921504606846976 + 302231454903657293676544 + 1125899906842624 + 16777216 + 1099511627776 + 36028797018963968 + 137438953472 + 8000000 + 1000000 + 1024 = 302232644981095802689600` ops at `K = 6,375`.
- **Total target compressions (`target_compressions`, all terms strictly separated; `H_CAP_CORE = 0`):** `H_total = N_CV + 2 * GB_E[25] + H_CAP_P0A + H_CAP_P4 = 2224234613431602895650816 + 2 * 17352925277337524633886 + 37778931862957161709568 + 55000000 = 2296719395849235161628156` compressions at `N = 67,133` gates.
- **Offline preprocessing + table/SLP synthesis + Phase `P4` + startup + output total:** `B_preproc = 4462946144510637309762389632` gates (`preprocessing_log2 = 75.999843699198`).
- **Grand total charged gate work bound:** `B_total = B_online + B_preproc = 3832829957110092775605744806984` gates -> **`normalizedTimeMemoryLog2 = time_log2 = ceil_12(log2(B_total / 59073)) = 85.746041581151`** at exact `memory_log2_bytes = 20`.

## 5. Statistical Validation and Two-Tier Theorem 5.1 (Success Probability >= 0.39)

### 5.1 Strictly Disjoint Held-Out 8,192-Window Panel (`heldout_8192_dc5.json`) & Joint Bonferroni-35 Bounds

All per-window caps `EV_WIN[0..25]` and global caps `GB_E[0..25]` were derived strictly from `sel_2048_dc5.json` (`win_id = 0..2047`, `50,331,648` CVs, SHA-256 `ab3a0e61651bd6b7fbe9528d7c2651d9f881adb52dfd304fda29ed8cf2581d70`, `192,231` T1 + `171,112` T2 verified good pairs, `0` VF, `0` aborts, `0` OOB, `0` Theorem 4.1 violations, mean `41,856,506,514.5` gates/win) and frozen before running the strictly disjoint `8,192`-window held-out validation panel `heldout_8192_dc5.json` (`win_id = 10000..18191`, `8,192` windows = `201,326,592` CVs, SHA-256 `3d0d4790096a43a92be3bb959d5c560b4b476fe295bd4fab26c1a7920dd429b4`): **`769,079` Tier-1 + `683,078` Tier-2 verified good pairs (`1,452,157` total), `0` VF, `0 / 8,192` cap aborts, `0` OOB, `0` Theorem 4.1 violations, mean `41,859,542,786.4` gates/win (`1,703,269.2` gates/CV, `sd = 76.24M`)**.

Across all `N_BONF = 35` simultaneous statistical statements (`26` distribution-free Maurer-Pontil Empirical Bernstein event-cap UCBs + `2` two-tier yield LCBs + `7` SMC tail LCBs) at joint family-wise error `alpha_tot = 0.002` (`delta = 0.002 / 35 = 5.71428571e-05`, `ln(2/delta) = 10.463103`):

| k | Event | `sel_2048` mean | `EV_WIN[k]` | `ho_8192` mean | `ho_8192` sd | `ho_8192` max | Bonf-35 `UCB_EB` | `(GB_E[k]-EV_WIN[k])/W_total` | Margin vs `UCB_EB` | Post-UCB Hoeffding exp |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | `s1_slow` | 1738.04 | `2048` | 1738.44 | 40.00 | 1913 | 1746.56 | 1760.62 | `+0.80%` | `8.52e+15` |
| 1 | `band_fast` | 1157089.08 | `1231740` | 1157080.48 | 646.22 | 1159414 | 1160784.44 | 1164015.70 | `+0.28%` | `1.25e+15` |
| 2 | `band_slow` | 410124.24 | `438074` | 410140.62 | 544.60 | 412224 | 411473.86 | 412582.90 | `+0.27%` | `1.16e+15` |
| 3 | `pf_wrap` | 49.96 | `181` | 49.96 | 6.97 | 80 | 50.86 | 55.50 | `+9.13%` | `1.19e+17` |
| 4 | `bmh` | 1310845.16 | `1397498` | 1310855.36 | 1174.79 | 1315717 | 1315080.09 | 1318696.14 | `+0.27%` | `1.21e+15` |
| 5 | `utab` | 1323952.93 | `1412425` | 1323994.43 | 1620.71 | 1331245 | 1328286.18 | 1331884.26 | `+0.27%` | `1.17e+15` |
| 6 | `utab_hit` | 317078.37 | `339062` | 317094.96 | 581.98 | 319392 | 318134.98 | 318980.19 | `+0.27%` | `1.12e+15` |
| 7 | `claw` | 158527.58 | `169991` | 158543.92 | 411.24 | 159905 | 159071.38 | 159479.84 | `+0.26%` | `1.05e+15` |
| 8 | `s2g_f` | 124684.11 | `133894` | 124694.25 | 382.97 | 126084 | 125112.69 | 125433.66 | `+0.26%` | `1.04e+15` |
| 9 | `s2g_snc` | 8309.40 | `9241` | 8313.51 | 97.35 | 8665 | 8345.98 | 8411.41 | `+0.78%` | `9.08e+15` |
| 10 | `s2s_f0` | 84933.36 | `91621` | 84954.02 | 411.43 | 86320 | 85247.90 | 85445.08 | `+0.23%` | `8.38e+14` |
| 11 | `s2s_f1` | 48537.82 | `52778` | 48539.38 | 308.80 | 49738 | 48712.29 | 48831.51 | `+0.24%` | `9.24e+14` |
| 12 | `s2s_f2` | 48541.56 | `52921` | 48541.20 | 309.71 | 49749 | 48714.59 | 48835.53 | `+0.25%` | `9.45e+14` |
| 13 | `s2s_snc` | 12133.16 | `13525` | 12136.45 | 154.17 | 12720 | 12184.55 | 12207.97 | `+0.19%` | `5.42e+14` |
| 14 | `s2v_f0` | 20494.61 | `22437` | 20499.27 | 148.83 | 21099 | 20573.67 | 20619.49 | `+0.22%` | `7.55e+14` |
| 15 | `s2v_f1` | 11716.65 | `12987` | 11714.21 | 112.74 | 12154 | 11758.62 | 11788.79 | `+0.26%` | `9.77e+14` |
| 16 | `s2v_f2` | 11716.45 | `12903` | 11714.06 | 111.28 | 12162 | 11758.14 | 11788.42 | `+0.26%` | `9.97e+14` |
| 17 | `s2v_mid` | 5857.38 | `6594` | 5857.80 | 79.62 | 6169 | 5881.48 | 5929.90 | `+0.82%` | `9.76e+15` |
| 18 | `s2v_snc` | 2926.81 | `3404` | 2928.15 | 55.39 | 3143 | 2941.10 | 2963.97 | `+0.78%` | `8.17e+15` |
| 19 | `s2v_sc` | 835.52 | `1057` | 837.04 | 30.33 | 966 | 841.73 | 847.17 | `+0.65%` | `4.80e+15` |
| 20 | `s2_l64` | 860916.75 | `924519` | 861003.75 | 2746.21 | 870753 | 863898.14 | 866086.41 | `+0.25%` | `1.01e+15` |
| 21 | `kap` | 243276.97 | `261589` | 243306.93 | 882.86 | 246725 | 244131.23 | 244739.18 | `+0.25%` | `9.78e+14` |
| 22 | `inf10_8` | 15017.27 | `16526` | 15017.81 | 134.31 | 15499 | 15073.85 | 15109.21 | `+0.23%` | `8.28e+14` |
| 23 | `inf10_16` | 2079.06 | `2446` | 2080.18 | 47.51 | 2258 | 2089.87 | 2105.86 | `+0.77%` | `7.74e+15` |
| 24 | `f10` | 2686.31 | `3318` | 2686.28 | 102.63 | 3097 | 2701.35 | 2721.26 | `+0.74%` | `6.51e+15` |
| 25 | `good` | 177.41 | `286` | 177.27 | 13.16 | 226 | 178.78 | 191.74 | `+7.25%` | `3.71e+17` |

Distribution-free Maurer-Pontil Empirical Bernstein yield lower confidence bounds on `[0, B_GOOD = 286]` from the 8,192 disjoint held-out windows (`win_t1`, `win_t2` embedded losslessly in Appendix A.1):
- **Tier-1 (`OLD3`):** `mu_T1 = 93.881714`, `sd_T1 = 9.5569`, `rad_EB = 1.335467` -> **`Y1_LCB = 92.546247`** (floored `Y1_LCB_fl = 92.546247` verified Tier-1 pairs/window).
- **Tier-2 (`NEW6`):** `mu_T2 = 83.383545`, `sd_T2 = 9.1009`, `rad_EB = 1.312421` -> **`Y2_LCB = 82.071124`** (floored `Y2_LCB_fl = 82.071123` verified Tier-2 pairs/window).

### 5.2 Strictly External 7-Mode x 2,048-Replicate x 7-Carrier Exact-Schedule SMC (`smc_dc5_7x2048_v2.json`)

To bound the rounds `18..38` full 39-round collision tail across the `7` provably pairwise-bit-disjoint carriers `C00..C06` (`21/21` distinct `(a18^A18, e20^E20, e22^E22)` tuples, verified live in `r39-dc4-algebra`), we executed `smc39_dc4_prod.c` (`smc_dc5_7x2048_v2.json`, SHA-256 `c4d633a5fadf2a1d92d959802d6a02c1bb37b5833ecbc743085c4a722341751c`, `2,048` independent replicates x `512` particles x `512` trials per carrier, **zero schedule overwrites, zero retries**) across all 7 modes -- including `T1_live_dc4` (directly ingesting `4,096` genuine live Standard-IV `DC-v5` Tier-1 pairs), `T2_live_dc4` (directly ingesting `4,096` genuine live Standard-IV `DC-v5` Tier-2 pairs), `T1_projA_B8` / `T2_projA_B8`, and `T1_P0b_id351` -- obtaining **`1,792,855` independently `comp39`-verified full 39-round collisions with `0` VF**. In Table 5.2, `zrep_car` counts rare single-carrier zero-hit sub-replicates occurring only on minor carriers `C04..C06` (`2..5` out of `7 x 2,048 = 14,336` carrier-replicates per mode, retained unmodified as `0.0` inside each carrier mean and 7-carrier replicate sum; **`0 / 2,048` 7-carrier replicate sums are zero** across all 7 modes, matching Appendix A.2):

| Mode | Verified Hits | VF | `zrep_car` (/14,336) | Mean (`log2`) | Rel SE | Skew | Kurt | Bonf-35 t-LCB (`t=3.866`) | 25k Boot-t LCB (`t_q`) | Conservative LCB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `T1_uniform_F9` | `322,289` | `0` | `4` | `2^-74.33414` | `0.48%` | `+0.57` | `+0.66` | `2^-74.36131` | `2^-74.36170` (`3.92`) | **`2^-74.36170`** |
| `T1_live_dc4` | `323,083` | `0` | `2` | `2^-74.33258` | `0.49%` | `+0.51` | `+0.57` | `2^-74.36042` | `2^-74.36058` (`3.89`) | **`2^-74.36058`** |
| `T1_projA_B8` | `321,817` | `0` | `4` | `2^-74.33262` | `0.49%` | `+0.39` | `+0.08` | `2^-74.36010` | `2^-74.35890` (`3.70`) | **`2^-74.36010`** |
| `T1_P0b_id351` | `323,043` | `0` | `5` | `2^-74.33219` | `0.47%` | `+0.43` | `+0.31` | `2^-74.35884` | `2^-74.35936` (`3.94`) | **`2^-74.35936`** |
| `T2_uniform_F9` | `166,107` | `0` | `3` | `2^-75.29652` | `0.60%` | `+0.61` | `+0.62` | `2^-75.33039` | `2^-75.33032` (`3.86`) | **`2^-75.33039`** |
| `T2_live_dc4` | `170,286` | `0` | `5` | `2^-75.25514` | `0.61%` | `+0.55` | `+0.22` | `2^-75.28982` | `2^-75.28788` (`3.65`) | **`2^-75.28982`** |
| `T2_projA_B8` | `166,230` | `0` | `5` | `2^-75.27700` | `0.60%` | `+0.58` | `+0.50` | `2^-75.31059` | `2^-75.31193` (`4.02`) | **`2^-75.31193`** |

Taking the conservative minimum across ALL Tier-1 modes and ALL Tier-2 modes (both Student-t `df = 2,047` and 25,000-resample studentized bootstrap-t): **`p_T1_LB = 2^-74.3637 = 4.1142976859e-23`** (strictly below `min T1 LCB = 2^-74.36170`) and **`p_T2_LB = 2^-75.3324 = 2.1022673948e-23`** (strictly below `min T2 LCB = 2^-75.33039`).

### 5.3 Theorem 5.1 (Correlation-Free Two-Tier Success Probability Bound)

We maintain strict probability-space separation between: (a) the finite-sample statistical confidence statement (`1 - 0.002` joint Bonferroni-35 confidence over the external `8,192`-window held-out panel and `7 x 2,048` SMC panel supporting `H1-window-transfer` and `H2-tail-smc`), and (b) the algorithmic collision probability `P_coins(E_succ)` over the attack's own random coins (`W_total = 628 << 57` fresh independent per-window 128-bit `rho_w` nonces and randomized offline `P0_core -> P0b -> P0a` coins) conditioned on `H1`, `H2`, and `H3`.

Under `H1-window-transfer`, Hoeffding's inequality over the `W_total = 628 << 57` strictly independent bounded windows (with `E[e_w[k]] <= UCB_EB[k] < (GB_E[k] - EV_WIN[k])/W_total` for all `k in 0..25`) gives:
- `P_coins(sum_w e_w[k] > GB_E[k] - EV_WIN[k]) <= exp(-5.42e+14) << 10^-12` for all `k in 0..25` (zero premature global-cap halt),
- `P_coins(Y1_tot < Y1_tot_min) <= exp(-2 * W_total * (10^-6 * Y1_LCB_fl / 286)^2) << 10^-12` where `Y1_tot_min = 8375828453000000000000`,
- `P_coins(Y2_tot < Y2_tot_min) <= exp(-2 * W_total * (10^-6 * Y2_LCB_fl / 286)^2) << 10^-12` where `Y2_tot_min = 7427785237000000000000`.
Conditioning on `Y1_tot >= Y1_tot_min` and `Y2_tot >= Y2_tot_min` distinct-CV verified good pairs with independent tail collision probabilities `>= p_T1_LB` and `>= p_T2_LB` (`H2-tail-smc`), and subtracting the `H3-p0-preproc` randomized offline allowance `eps_prep <= 0.001` plus `10^-6` Hoeffding union margin yields:
$$\lambda_{\min} = Y_{1,\min} \cdot p_{T1,\mathrm{LB}} + Y_{2,\min} \cdot p_{T2,\mathrm{LB}} = 0.50075842, \quad P_{\mathrm{coins}}(E_{\mathrm{succ}}) \ge 1 - e^{-\lambda_{\min}} - 0.001 - 10^{-6} = 0.393929 - 0.001001 \ge \mathbf{0.392928} > 0.39.$$

## 6. Registered Score-Critical Heuristics and Executable Verification Suite

- **`H1-window-transfer` (score-critical):** Transfers the Bonferroni-35 held-out `heldout_8192_dc5` expectations `(E[e_w[0..25]], E[Y1_w], E[Y2_w])` to the `W_total = 628 << 57` fresh-`rho_w` online windows (supported by strictly disjoint `8,192`-window held-out panel with ALL 26 event caps clearing their distribution-free Maurer-Pontil EB UCBs, lossless raw yield vectors in Appendix A.1, exact `0`-op parity `r39-dc4-parity`, and unplanted fresh organizer-random `rho_w` natural yield + tight-cap + 128-bit global-cap driver check in `r39-dc4-yield`).
- **`H2-tail-smc` (score-critical):** Transfers the 7-carrier rounds `18..38` exact-schedule SMC tail bounds (`p_T1_LB = 2^-74.3637`, `p_T2_LB = 2^-75.3324`) from backward-solved free-start `W[18..23]` trajectories to distinct-CV online Standard-IV `DC-v5` good pairs (supported by `1,792,855` verified collisions across all 7 modes in Appendix A.2, including direct ingestion of 4,096 live T1 and 4,096 live T2 pairs, plus 4 live unbiased zero-retry organizer container SMC experiments `r39-dc4-smc-t1-m1`, `r39-dc4-smc-t1-m023`, `r39-dc4-smc-t2-m46`, `r39-dc4-smc-t2-m5` covering ALL 7 modes with non-vacuous `vf == 0`).
- **`H3-p0-preproc` (score-critical):** Full-scale convergence of the **100%-exhibited randomized** offline anchor-discovery pipeline `P0_core -> P0b -> P0a` (zero-witness 4-stage `stage0_core_sram` + `_bdp` + `_s0sub` + `_cmk` + `_chk_core_sram` at dedicated `H_CAP_CORE = 0` compressions / `AUX_CAP_CORE = 2^60` K-priced ops in `< 16 KiB` RAM, live-verified solving Stage 1 fresh `A_12..16 + E_16 != id=351` on random 256-bit seeds + full 14-round `_chk_core_sram` check on `id=351`; `stage0b_sram` at `2^50`; `stage0a_sram` consuming live `MEM[SCR_B+1]` `e16/e17` with ZERO `_T21P` at `H_CAP_P0A = 2^75` / `AUX_CAP_P0A = 2^78` in `< 2 KiB` RAM, verified live on 2 independent 256-bit `xoshiro256+` seeds finding 2 distinct fresh 39-round SFS collisions `CV_new1 != CV_new2 != CV_PUB`) succeeds within the unconditionally enforced program caps with failure probability `eps_prep <= 0.001`. All downstream offline table/SLP synthesis routines (`advice_b8b_sram`, `advice_k4dp_sram`, `advice_slp_sram`, `stage123_sram`) and Phase `P4` (`win_id = 0..2047` with `derive_rho_w` + clamped 26-event `stage4_sel_sram`) are **100% deterministic**, leaving zero probabilistic failure outside `P0_core -> P0b -> P0a`.

## Appendix A. Complete Self-Contained Raw Validation Data & Exact 0-Op Parity Trace

### A.1 Lossless Raw `heldout_8192_dc5.json` Two-Tier Yield Vectors (`n = 8,192`, `win_id = 10000..18191`)

- File SHA-256 (`heldout_8192_dc5.json`): `3d0d4790096a43a92be3bb959d5c560b4b476fe295bd4fab26c1a7920dd429b4` (sum `win_t1 = 769079`, sum `win_t2 = 683078`, `max(t1+t2) = 226 <= EV_WIN[25] = 286`, `verif_fail = 0`, `cap_aborts = 0`, `oob_bad = 0`, `thm41_viols = 0`).
- Exact lossless binary payload `<8192H8192H` (`win_t1[0..8191] || win_t2[0..8191]`, raw SHA-256 `c00b96515e4f9efa4e31c1920cbb7117ec428f4c940a46d812dc2d7e64494ea6`, replay via `struct.unpack('<8192H8192H', zlib.decompress(base64.b85decode(s)))`):
```text
c-l>!hjv>_j;{4ocV>D{pJOFva_1bGNl}s|`-JYESvS1-1wO!Dv%G9m<mTR0DB#DBP^I%-bGN$-?pAlFyX3CB+ur?kcf70Qy~Evjca#4M`Q#v1UGDO`Px)zg
x0l!T-SRHJd%e5L)v>%6-3@a6MZTZOU2gK~boaZw8s%>(@15?x%Uz4Rg<SV8R~_XJ8+reqa^>}|y-Vc@-{sD&Tz`<yDtWb*Pcr$AKBbhOGkHIkJ5}<ky6fes
mE1p-d!6NVFaN*X{X^c{%QIs6UMuf?mCq^}Pa;?5GRj8YJ;~3N%(;`F&vI=mPblQ6CEpn2niqNXDNlQozlpq4%3M@V@5o_y7s@yF+O2#Z%BzZz_3~*W&(S-d
<+Gj0sFP1latFO@EdQS6bGv#gPf27ZseHe<`$J}1$r!#N;YgmOQaB_1lU)0|y#6lly~~XDB9BD=>Z){d^{d=vD|Z}Z6>swAB;VRHnovGT<n<u00{Op?r;YO5
H&&&*`@ix@F3;`cZZGnUnzegD54Lx6c|ygQTX{E?Pmgj<&I+AnyecPM!$v;QwMgatxm;PIHNAXm$GWJ@BYEaUKGAW`<hy5i|C{_Av%)9&cO!S($+ZXhxkSrO
tm`NvxXE7~T`VJLMXEQ(HOi;oxOOV9b!@7c`efCCP_FOg4h@>1GSk&cS)UuDO=K)*`DBNN??sMp=y5IAwDSF4o>$A&f5|tmXm2DV|6Rs;K^Coip2}=`x!;GZ
OD8|+-AcJ@D)&;IOSosnI$e=eC2JUQ?@>noE}!)B^jyBVmv?lGwcP)VX7%!&fxG7NyaMU9q6a0mr<S)BX>5@}E1%V9{2<RfAmfvKQec%EY;1>oc4%ZN+M<$D
t?RJ$0UKG%`>MxRdG{pG(El%JkZS7%JK4#rNbdK}ob>*&th}!Go4g9KC)MmvY@?OW_i~rLjPD@#j76e5(B>kaeZBi{`AIRSk@pVry;dYVFkjPSwYoij)D}As
LA7flpRVL@Bx|JT6d=n2UBAlz0hT(GJ4fi1%4j8bDbZJz)Kxxt!B!izu0*?1c~75v6000Uw~ivcnmcbnn@E0|$a_b0^1F;ClKURyr;d@<^7kn3ydZIX(n_RS
$kS9mJFH6Yr#3Oj`#0CuuX3HP%SArfi$?9S2bJJNzLm>6qdcob2h@IbCg0`tLB3JRXg}qD#lA|$R-o^(T$^DDq1<T;u4VGA6Y_gwT~Ej`Wt|2jTqB=>KUevt
>fj4lyF=?Q%u2N<1Ah~d;2T#el8ub7#DYp0TOfD)l=-Xt_0BD*rFIa@j8rxS$dJmYE4hCT24(W+n_SVO7bCja%BNqk&RqWPk@5*&qF&}GPe{;_qx>zA!%^;9
f}1b$IzYcF8R?FHGqk*s*Kd6P${YvAX0m_gerlbH6df3`mv?Ir<IKp+ZeHYX3C344?j3q?0Sii`b;6%CpzTJyVD2+2#1_<|L$E>-{6oIcVN-k1?-k$EqLCre
S3OXFb;Wm7Na+Rb%+N~JIF-T{Ti-E*GkT|1b;A#ppq+lUW1MTb*GcYnm7iX~OGW%E??mu{1`ICUW9VErXx$09p5(fJiLG4GqZ^}nK@<K$3W?lp4ce=OE?7$A
QoEpwqg>g8l#epXP)4wo*A?;$U=%I>=?LNsXqvvx@C%9~?|7gby>0RBC%pX!erJj{pXK#YzOVPM(17CZPsaSGT%+3j7l@*Eu|^kOLEjV~sYtKZRN(v7J6EjY
C~K4<;TGH<L<a^?qm%!4th4&*ocUH<p|1>6LbQFy%5Aa1fN#CZl_6g66_4`nTuOaohW+nlj4dP4vFuq9z4jm)^^Q%2j6DQj)LQoF%fYSVJ3eCoxpVYJr8D5Y
wrHQ~?T0+=O|IXv`X!P-!)OLpti*mptmwO3yJrLu_iLF=BzJjZWdiK~EGxhF)z_yhD;i-~H{OZmxfebSU<y5a?S`$Yg*52a3%)2pas#qAl(tnrfUa*`U5K2%
gE~iK_QEq4@RY_`oFT5-UWfM`;0-Fj2J2LPR!jKrpPWzEK9Z~6c}~UHPIC1>8UL11{Q>H!HEr<_ub^G#7&Ae~mFY~7dCdwa+UV+jl`*TeynxIFc(-9@2gbIP
pF+^I;r^<ZUqR&^GP}ur3cg?Ryb{JS$8IY5zegKxtn3c1vy<^I<!-&NjjeSgGH&paUwLi=HZ|yBEmwYXYnY29j7O_Is*lRJ>mZ*djP8al6>{Z@k*c-yjO_%r
KjSyf@S`o7^bRXJpnC;gyoDVNvWhpnn_~S7Y*~G|TJ#e6CO;#PoaZYto%xo|L^XcKvkT;XMN@jX*$!W&=+Mim6f#!TtSb!b05+?K>OsN{dYTZG{0Uz4@^g(2
HK5bL_y%OWW!z`bBtkMT+_3}?RQs;ja|?@!xMuT{H<%21qOu$hy#v>k0mNb-1$NzmN2AOn2XAzhQ#9rXw>om~H&)^R#tcMjHCFioLrX;S)KhdY+XkPz=3ZO$
><Tx#p}hescY>Q9@Dqk`pWuw~TV>7a(bSh8k<7DvZ<PC-?(StQ>ieh6N;$Sl<W0WcU?V9ST{DIVi8Wx4+UW;YZT?}$Y;)#wfcYzizYu?9Nbjrr?}1pYg|CHZ
NWr*cwD|;XUWuD_pz$YK8H37^%%p@fy<#VZ7aEm*bChV2jOoD{?^VKR8{*?n7@ToX9oI@`s@PMok{Zw4h>Q|6^$5=Fk!?YQt6bp(uRX)QGLW`+{#c+PN5)oz
nzcM3fr)jn_8zI$L_+#{4F(tsxDZWMSV)HU1~R%*)+Q!$+<II#BG(FE(P2L=cX@>e_IS}>M1mh+R_bxJNjZnRk76q^>!4cqA$Qr3Bd9=^o}Z03O~?<Z5B#0`
e3MUl)@X}e*h(vwy&=&T`S+WArqR)-AVG~)^dLzpe{SRrMsRfxPVHgMikAzlPoog^$|rEOLuXIO=g3H}#CbVb|1QtigHBsC?7OT%04q6=RVbNJMx?nV*38kk
0=egCNQEpj`S;4xYT`j1<tJH=hMC=n^m6oD<*e(!frqLs8yol}XOlCM49;l!G2%m2L$BznY1x2wAJEo;QS|s*U5Oh^QCZ^=oGjc+Z^^uzi5V?NbK*1e1n<c7
E4bZZ32Jk%a;<9ekqBC`F=G`PxOj`d>ygC~j@yHlXVyxwDke6mnTbk2MwS}w?TPa=vcF=_>fLgpl|444ma)aM^?AR;cK;u1dj<D05T)gFi)lhoBgIl0^syv*
tX#8RU=RarH$@YTlWe(1arX~rvxDoy0sAZP5jx{neD^(;rC#(CK9aetUy=8oT$nNU5)S)HR8qp2Dtt$RmA9bp@2t%YeN;yBCJc6jKkdMw2vqtYgHVI*NAgRi
S6lAaAd7=zR)v2b$x3Zm^#E?X_9*E<{8$lTe&8408Pkz5CS+|Y@<=t(N$&nPoM#j}{lt<6_ZA6AqpNFdpaU^(;DvdniU`d(QbyGAF5~_Y#fEVG41Kxs1bu!F
106xR1wQT#8{A_HE%vVL@s&AU8BO4vAtt+!5l7UlhidNu@3Ti^)m#4o+iURJnoCi}u|$e3df0pPyT|5ZP`Se1RDL(O{2Oy$Ft?EWg))lo*v*j)j<UU1w5jvx
c}pfkb50+`5EWLV7LdCa+If`sN)DkVPt%f7I)Pa!n%cN_S^no6__qY{LwV**u8o+%7T?-2_W>I%(8)Lac#gC##5E;a)-#7I<LvQ4iY`|yZ;$+xE5z`lo}A-}
u`7mO$m8@#Y|Fjh?;e;{CQnG<I!Bnn0lPmE0jq3YoLh}(?>qU^EnG|^t1Ef58+M)(H@w0J)Xp!$Iy5(&@HFMWDfTiDMI>Z!W9;h$YuU@s##bL@9ExZ;QqAEE
Eh{p`PcGyebA0%KOwL4Z2O_WpyqS@;_>`-3TpB<8%VVP*8P670nIo$P{xHX*ys&m#vgnpi+2QXGaCXIZ%jY(D(1pxriuUZWkUc1pqqPBcz9xq1h%6NUE77gL
KsWnNN_1MIS#R>xk@&(i|Adz8K%OmrIwp^s!*62G*A1YTYL_zf8;Fx4$qIH`!Lq*+Lk9S~o5ux~QTYy5j2>}xV4}s*idPH#Z{=R-Aop0IpK8-5UcDiU0Z+2~
AJLp<VqaO8$XQ29+^(3}F`pw^8j^(>i3)Rk;0qD&4ZqwFm#jTAGJ$KK(V-JwM6Gz^Hl4~WLuQo{^9AnR66d*ZWb&<sP=X&@G^Zyv*?Z3U8EYItqmi7^SK{Ly
efbW{Eq#SFH?+ZXszxnD>N=;3uW2LSRXl%o_In`G8_?vD6)DNa^sHn`1?9p#b*0unqm3L}*pem7sBjd{*IUq|bW6=W6RxXPA;SY+()dm&>!DAoK>t^`eL!YB
CHwpe>#M=D7|Xhl(HYRd4qwyZ-EOQ_%$+i<r^g%W{ocXnl5rjIHy7~Wos7J$a3V8*!Jb~2g=PD<$o~x-N|=M?7tcKXl^TtDk~i@D1eWZ@%C|q`;csx|f~f8a
jw#>xiWDxahFZfXUhNYs9pTb3Bie(tXP)^7So{_C6(Nz3ynE*rJB=On32XUA1MfXi#o3{2M=bD#RXc%oCF{EdKN_#2MCe)!o2sb_7$4h{ZE8Rk!`@L=s-Z?V
pfQagnPnfh#5I-YD{}Wx4Vj{mCylITOAhu-Tr|L33heHi*vJtai>TZbU~u95_ABdsf&HAos|3$=A<w9|`Uwl3QHil!<w)F_5bql9Hq_D9ps_~e|8$=odPFiu
r(c*w=}h3vyk79#IXIFMAw}q03cvpXDqnfRg>mlTBALf81yOs4NABSW2}r&r>t~s)7QJ5M71N)YgqC%xx%x={rX(J}@OkO}p+%ln$;lXL%N<LsbBk@H$R}aG
F?q@t5a8m`-IkTliG4?60bK?4nQJ1X0q*vSSL?z512}OY;_1M?(c`i+OyB(09xYL6bgW7W+H1YYa=J&V4h^jB3<GHJ>sw?{;XPE34KF&;1gq?faFY)*aXnIc
1A+E%g)K9?c?R?a&bf8o@F7}~!rI?NvoBt=Hf<|GjuR}Z1e;2)8s22ZOFW!LG9TzriVrV+?h(2Y;<L6~cfqG;$a};lKUkRxys`?xH^vpiiUw?^#HYsKn68-S
OA2B-9oduoe1<h&J?oW`FKEc#Y{A%2q-$C9E&S{S9e5-!W7U*1`H%`JSR6BY=0rX3pCE~Gvl8Dt5G(KC#|@*=Y?a}v)p`eNU<E8J!;2lkq8!w+bv@wkcKD87
kmQ9=EJAo?bP<uB@k?EgjuAGj&KbSAP#y2^Oy7xhEX)5&Jk*e#xVV-bMRy<M=TCfc2CvzJ%zA&#RV$WkJuXi`^NM&rCw{&7s&(*It8edN_bV7jgD-8+K&@qT
u(=UbYmsE*HhcqrVzlN$OmO4rM>x_RbhRjJfMaW>^TTU@mUTXRl{v#}Sbn6&8caWb__>Z%&#6IoJm0cpd$gqUywF7?6T-q8{P}lc@DM8rVK1RvpMZn8=X5k{
QDYG)?4=-T2=THft~fID0A!2Nuv+wW@XG!`lyz`is$sc<*S9JdT?lp?15H4f57wq3PcoA`zA~0G)zg3RtSgzHn9O<M+*mV5103P%5p>OyMr3<LuXgx&<pPSG
5!J8Jds<r0O+;kM)FZ6HT#azP<KH8=awL{=p}J6^7Y%qgct1o;%|5~+b(Oxs0H)wrNyg%U2eCS6?HRlZi7$~+;|TkP2G(FvM`yx|qr*sC(qerzwpEE&E3m^O
`n!d9h2BxIM=F-9OYz1zbJ-Gis(!>U{w?{jSG=nt#tQsNu%Rn>nz9}xc>97+h-9?}{C-OQBO~IA$PSLI@K)Gog$^FU6XV8P;v}tV&d4$xvAB@gyvWa%$IFrA
D}14ZVP<Ig(fc?K_*l)+YgAhk>s7?Zd*^*A)_DWhMr^DCD;un@l>2NLX#!T<sAKHN4Hq!ef1&}E-}Q@E&n#9R!LghQ@7_`K1#MhYt6Q<EFY<rqT|+l2NqhX~
2N<H+iomO8@!fyHJB%l%V8q_z^8xgY;p&5TT{YafA+uR}o~t3sZa~WxyHC)|E4j@b99AXwJG@UNU3>NNAMnkN_j8zM3iGPuePw`i@ML5xA!GRD-US)L8i_q3
iNf`N&ATVBPbXyWGWQ4Xc>W9M^Foej;oVLjaM=w}#eboz|BY1?AlgU-we?)%o<23jqCen&)|JrWK}*nRkCw*Z%Ze<L<tTS}s$OPw0pX6G<81g|={1`pS*n1z
K5$k!c;>K%H{6iL8)#g3_Nc-l_h{4+u4Nr}C%oN(euj+yckqFpXxPTv691bQs<5;l-48iDt@C=Bu}q7;&UlN4%zN!?l));F9#QH1zR@{!B)>d(r;+7zT1Gab
KH7P_UtkR>C~_cYu!H6I=tzll-r&RUa7^W|){nE7l`M$oD(?#Fo%M8Rd(NyYknjiY)Zj}=U42JXe?{k}_#Hzd`^EvC+rx$q=xyiq;~jWf5FylF$4vQGb;o>)
a$DovTkQIs_`9VBa`qg?Coxe^+@d*@53h%JE{O&&xZ=*1vv_lawJLuOO8tTES7^(KrCFwHU^X`_^1H}fqx%|fshwmi>iv7FQZ@P$k=5OK%_4T6e}r{K+{3cD
2fSkr53}lz^287Cq}qa&u`|@I=Pf%r!3M7<oY1RQWO5<*{^8oZ!m>2ey64#+{BQpK#%hk_3ktMjk6*g6I@U|@>D7i2q_3!uZi#x{yvj7<n>rZDncT`Ne(sf-
pIC_%WBwBiIKa{exY!XpD##OD$wTyTEz273TrvqPB=xS6GdUuSe%9X6GkQd@qkr`ZryfD3o!4?J(4j{HR%;oE2(D<1j{pC77pQTf75#X7Fnjd4=SnOSlSRHV
W2@jdbUp0_i;ACF*az}88{U~R`zzK~!lpK405d99rsX*mg9x8xQAk5greHjlFKoTvW{z(h!O4IXxxzJjkk_hTN2>IV=Q$eh71_e96pa@6fxqzYmg$X&qDJm%
mGl9xYn8(bKefctJ=S1ewfD}aGald#uC_<>j3>8VyFN0qk-jFYB*h{XtKwKDMJ@9i9gA0Z#!{rZCDQyr|3^^jN>#@yIIlz?R#!j5@<vdo14T;LgB`VqExtVR
3d2Eo!2vJT!TEOBQ^@MS!vhk!Q#$_k-XB?bH^`NFcYLCmpCeka`pF9muV$xYu5&6Dxp!pju&K@~SOeZJVn(G{M~5%8eD?`<oYEikM!stYCRbdgb~`72J+N*e
5pGM(s_>lGg&FVhw;@qt?iE!Vq4rTO$x~HyP#5H%M~^2O>e3DQ>IAHQC%a+QkO7W$L?c@~am*@apiS%bpiXeqI<0FE>K}Y|AuqB6xd+cySKc#mrPHh<jxaxZ
fUBgi3*~e-B0<%n5b5iE?7bVWHD9}CUMc-6F<xLVR(K|Qtms*?-eB!f?cI;|Fq0kp@D(<6L)xdGdHfVjuV9Gp;7Uv;F@%A%-17}9*^%?8(6k#C_@gIX`R_Xn
W{I9H<U3c`u~~jcRpv^4u0-oc&otdcTW_p{R>%K==Q+t!4&L2=@qA!G*8E4zyI`Cxwo?+>e0csU_w4Np7Lj4oF`7ES>PnA?mEm8=GJPk9cO^30z@$q?_Y1at
C8|mB5nuV&ux`tJ8&LR$WDc;-3tV@Nwi`dTo^*{wCdk69yk-8cKWk}w{AWR}=LMeLICrnGxdDC@$ulD?`v5i$L`;>}Ei+=z9{FVKc+eV_b>-eX&dorNf$HeU
d?NDuBidhiS6fM6x%R?ZY*>3lc|;2iXh4mvG-MwxXjy@jcQB?`{O_K7#UR<0RV`qsIsEkG_308H^@=Y~S^W$IztNAfhi{x2*9{D@K9LZw*|8Ru^)o9}9kKk|
iEc_`f{l9%&60idD(w=#QGq50xL|=sFWg_IFjZr6s^x#c)>3{tkU_T&v`)T}P|LlLUr*fIoxt$MqlAi4?pU)1F8=2Dq8h(M*K$^|gPk4mN+n}@BX+P|93%ZZ
HI=|MvDJoXE+?<K!#?+TrI5U;W(1euy4BrZS)(O3Sb(CR;C4&h#`={S?s6g9P`MA?fs|LG$sDF{ag24d?#XY&TyOQvug<M|dIn?I+&jBKGS*Bz+;_67r=MBh
rSJUMgJ+}H{J+5k_ISGld0b&F)~_&nHTDR$jOgv)HK7DX*3(<m!%D24y6~>B9vvCb{ZBM<05PugMU<?Ebt%{`fe1^i(MpX>4s<76k*V?=MW_i8q;mU|Z(B{>
cFid2{z<fKy%JyLI~lJIUe5~Pkqut+N?+i3_YATb7wf3mbYM*;7<Gda#>{cVm#B{X;q}%KyL^MckM8Xno^!)T&B?eHFk7u?eu7SWe8?Pcr?{~6Y>HMU{{(GJ
^9S!q)T~f}rJP|v4VM2wS58Ntzja3J(HYHigjllnEj8fO2v7LI>1=mI=b6%!cN(;!fKS%2(JNNfyUkc$AOe+ok=UQ$ivD?nG3~MRHO%b7Xuio$M`T$N3lH9J
W_pqFozxk_&Ar%;^;x(TTFkP7Ic{0OfqtZpoP7n}rQn^`EknMS!@E1G5aZo{v+u28rL2copFEK<Z+xd(O9y-EyEh8)_pkW2hK$q}JnX#|XJbgIL?7Tu1AR+J
ukfe7|Dor-DOul<d}il89DD8=!1q!{QDN0Ra<OdLm3*hJ#fI-|mg9F`g<RXh8DsADMoh7zYBj>o2J!JZdNP7Zwr8hgY$IO$=#lr~?!RDIFU+R%j^8Pg{OVb(
D;iybj@B#E!uBp8$cg7z9x!75dzeb$yBs=Dp>rnv24~)qwJTZ08?|QZg3Z}c@=sXfiU?=)3e1)|OMw?J!RjlSq#GWh!q*ls(1d$5Fq52F##o_sX>X8%buDa(
na=c$He{(<dIzrL+%qD&9o#R)TQ;ESkM6e-W;HUG7__g6hO~0kf_a~O-gtzsyCw8aAFz}&nxtL8Gwj4V$}?EC?zF4OPwa?VwXXGwY-^DG1%?;kPp4!{ZP!%6
PK=mqEcS?aO6eUFg;#AVr1UD|dx5k416;fDtcF#v{PI9td?VVa*=uB70u`~`E1q==Dzw;SflV5diLtesEdEGu+7WN_Nzc?0->TC27hLN|407=fR;&GJ3^hYv
uB`P{EW2l=Z4abY6Q<r#9eAJH9y~2PH)}ifDs~)|?#GU3ielcQYiR1)bD{&lb~)`lKCf8GlpSDmGA7FNmaJ+H6N!;+?_K#FTxU;)^+*r%#bdV>7Bs*p2Y82i
ioZa;E!J-G%RDyC(5cGvu!b59Ilu++_KICGbFw16VA+#*Na!5D%f0@h!*3);4CqlAs2<fG=RU%i6e$-(i?$~zV4jx0dxL>?^q#D-x*qIFc$G6=>)Vge+?@VR
>$HjKzI*rhK9*4)z~`74xuc4ALFXIK<d;6S6y2PYCp>vnRd9{*W{X8G_^Z8VOmo(D^c_1#up~k6JM3C>pMPSf75y^_JU8*KSDVKLtx5Pd#&7iWd%aU-teLq*
^VSji=iLJ_cF$@x!~`e$n5}kr!N2u%falnIk1lsa>w7xA7hcIL$Q5mzui30CcAx0{-Wj=Nsw38Oa3(ikFCAWCLzLB{F`v$tcaHoK7`X=vj$Rww;gQeSTt|Fa
^ZW}}SwF<9$Ik<D8$E|(`RN*#@Pa2D=*1YQA<VHo+o!vtf<53-G|%;cw%p)QE4XCs{VQ9z&C0U_uh`fNjP!)Wx}Q6Ax5Rdu6TG0oHL+{<vxm`gEw=yl0;8}i
Eu(+I>OP3mt&j0al(iL~vx9TZ!Mj+H$Fe;yZjFX2R^d&(YB{jN2@KA9EneX^XZ-5#j@}2*M&<AUmL>R=7R1w@<p_pYkVi{d!`|7QV(V9`@H;91sk1h<zfX8s
fQ4_Vy1$aK*s)VI@%_y$J5n0*Ju&^(1^M~8-1!TLzM(s&@IH_TsXT)LE!n=g{5!*IR>*$^##`Mjq(ed@gqeIN!g6<L<fB}vRh%bz#yzzv?UVZ=tNKLtdhe{S
!Y62!AVw#a?8#mbm(S(@kX?_esn4*Y8Ed_R$^MECn!i)q{5w*Z^PLB|*E3m~7$4TjvlDstN<I(BMX!kOHmvaiEiUA9v-yxZT0uu`j2trgYzhnPsBA4fuk?%`
j~S`1j`kKjz+F~;FUvdGj_RfSiP*_8V+a0(>q@k3gJ)SYjsWgHlPhK-$vII?1@E?9YXS8r#nvaU1uneLKJgv+0a$H&nU!IL@W?fz$%wog8K+hH|Aq(L_|C-;
PF%>UDW*)&iwK06;q`QXYv9!hWl{@xM~x>)_|D*+fsOB_T$6!c(^F=9>Qs9YP(FYyq*%UYJTGWa>RtKDaU*7u%6MYFlfapb=RCnOb9~s`>rPvFJ%#5s#N*Z@
aO67MOR`}ecHTq^&W$ksgq`LKY;g46`Xw=4!<Bjt!6S8^l+2seg*(R8@b8LxNra3CI8IEY7Q64O$hZf-!(;^}DMxvLmyXQl3EeOb8xui~9$^IJoCo}gW)>cu
fj;qM%fF?}V2*@$U~AwfQamBenXG8x+~rrgqE_CcpE1r}#-h2g5T-e@avj|gKlYkV<oz#LV~f5l$&7~1$Z~XcL_UGntPA$GsHJKrQ;N1GL=*SqOd`-l|1No6
NpJO<KBxhC=EMaN)}?Dap@VkBa(3AH27AxYoTGfMYjrQrnIPq@_vm->bBrw1+s@_cIWggkCl~ZZ*CLk;yG_WmWN_0Jm4kq~$Ri$H@BP4>*XUb|bXH*A3~RGE
?TN~>?bDy21v5G+a`bq_inM1bK$mJTwrBMQP})xZ7|^8?$ekdmnEz9H2}<_xHmrkMN+C}wz3+H0tEJL<!k_4PEdDM*+z2KRVmlq<pUa(Qbd0az2QAtjqK75%
-V*GYuo4BxVLL2T$EWD}Go6(&96w`q>~s#b>c8UyBClF0N4f`JQat&d+RX}kwC*M2<GMokX!`_jS)n0oS&N9e=>ZR9J1#0bMoOM-P1lok*aUbi+b!P0Pk%!W
)<qG?69#;7j#ig=_zh#$ywMV^DDg}xpCxBv6rk(K?)TXHA{XSKb95%9JEJBZn_>?Ewp~&uPtfv_xFRCHF#OED!!HK8J7&H7S<^0<(@LbccJ95z)1`2YneQj8
yk|89*>qmoDf@S#Z_`eT&sN|>&d-Xr5BN1ZY2XE4bRdgdk#nq&LFYS)zxqi$XKXv>q#?^iFMS_eD666}{0$V#u_?>6#CYl+|5ji-0Xi4K8D6-0gMVtUqkHdl
p3sMX50;hmsfXy!gN*D8-02=RQ28F)-g#x_{k>E7fSSdg;-So^h3s2R_)HNifQ=|;SmK!%U~!DKtjH}Ivq+G{Bk^to@6!Bgfrf;Pu|hHnMq7eZisp~>Z<|-P
uI|G9WJO*kMrULC&^D}H52sksiTLPqSJpUZm1@>Ned?C0Ge;S<mJL~yfXI95x$4l@qrt)pJV+0t3|wz==G5R7R8~1sxDb;^;Fcou7gnHlbWO;nMaWN)V!>(|
d#xRHa_+sMPM$MPWkPH4EQfP;jP?mMF42yKtj#+dC*b=f96Uq|p4sP;z;q%ySW3q6z|(bq>mI~f^YkSid`*@x=8pQk37Qk)d#v(M!-P7ydruF6@_-H8@m}7$
=PaEB`>e^>1a$3I)IBxwS%6_1P@&?x8GgccW9ZDDsd~?d%a=sZQ{>!$5CN-bb%Ck#;Q%H(@s-;m=>zYsS;-xl{S3~v6CF`5IEBS*Sd%GO^N40YvoeNQdo=Tb
O4tEyT!7rxiTs~PXN|_IrcL3CD}2QY+<5SPA^$-{xAY8gjoztcKVfrrZHL{@y>cJ(UJ3H0@PraixCSeGP;o&#H-|ZG!0}eJu5i}6BIc~<09>F?E3Ck(r5T8}
@qKbSuQh#!3v44mDv!MC=}j$&TQZO?bF0w1{N48+C45`EX`hgeoiU@c`VD(XS?R5J@n(49BX}2}3p2EQ<9oJy@-HVDp|S|&V-2=qHWh(45qD|Gz%D?ODQLJN
4z?bF9iA$nLSf%n$*N81L)vjZlx1z6<qj)nqct}1!pfFd)Eq?F!=~5RqB6BJvfG0$q3=0dv2HQnGA}lRCsjm1F?~W2KBB?jtvtesJv&m8Z7Ybe3ZB<`%wQc{
IT{-y&)zXJ0Mi3_)7*E>eDR%83-*JkWoCX-l=1ceyw}M6nYc2;Vm0y&i2&5wEU=u!_pEKWVhyK=@a|gkUa)=%TAlem*dDe}z-L2hfRQug9db<JQza{7y0XN_
_1NcxKFyMx<^q2(_Z@YbL!S9w(+EaqR{r?2Pxt|Uzu{T6=j4{ed>zbc2cjLB$&~SxGUJG+MD*@h2c?~~m!X*p^2;^rePI{cqwA`Ak-uRlx(jy3isZytBO?ou
atjNO8IkQV`hjd6vG$2td4~Q?u<+JrVVrRVXIR0=Hu#5$#~f=a@umAF<(ywwl?{K5#aBd9g`XAlgzen$;2rs&gh;CM{pJBDBIR^HA6b!xe~+M;TFMl=t?__X
kMGf1J*#U(o*UL;1zTOit=7)iGOC9?*`}wve}^OM$}W67wVxb!fEjJz$HoIQ^k|L0DEK#JBnReb*B<F5jy>W(ARFcMC6bBxY>9WU3_;AF4hslD_APq#3_e#p
EpT66;18EDx|w&^EIpUDbW53{z4zp^R-9axG3PBgcH_QFZ2Akj{~Ow=I{8Etrdm4jD8A+Nw$3BT+9hRJU7{@&-(C8dHyd#8fEI`R8=#LBo-O6R3#7R6b8QOu
Ko%?2@TWOeY8<>qssXX_nw8Exma)2i@9|7bx8Ob6{eo}S8vn%i!IsVsrtsy0S<Zd^IzRa=MgkGnr)cAbZrOKEq|4yomNETg#b&Iw?X@yr5j(rFbEhibxjP|(
@91;fU{@;{$6B6sg!jxHfdiztrdCmc<0*Wj0+mAIs0^0cu^JKjI48?jIt~o5kqqQ&iI7wDrpKBhe1Y{GnXfybU7_1XiVU{+7qgRqb=mqULMiq<^WMPN*X~hf
_#1ke<6G>kzGpwlBlQmV159#F++D-Xmc$AR-xVK_?@IB`NBnaPv#ha%fIgr{v~P=Sw!Uw;B7YDwyI+V~j_Bl?&Tq?qJ;RQc<Sb^4X#@A1aK(~yIhOdWH|A`o
4h6i|d;V1|?pOJ<@SMXBW*WlP8)BFxIjJ5WpV7;_WW*8rr3g5|SIl@<U)xDZ0eWF)2!*h=&i(b2J>om~TSN?Az=cAv>d8CZ6J%l8<R_}34Oyy%_p%f)sOawB
!0$CSxrW&mKWqIX7Ez;@8}9+mxOeRN)xpQJ1e@)2lfb!jh+VJo5)IPTiu$kIJ7=~rIfVrtcLBRx)5owT_hDzQ9T?BdPX;wM84^8Z$bCg#C-&W_H8ybXoe>G^
SHK{jJYyDn*I4bH5gD=g3f5MD5s`EMkkc%-o^@IB{WBQ2VuiLaij>@U?>jP;<t>oa&Uf3E-dX#`v!9XYiq+lF-4}ANDG_T9_lf)*s)%gdlB`{W_nYBiV$ki%
a~|PNYU7Wvmj&6Q7+uTJeB)IGJj8P68SB!bPqt_Gj1?EGM2Y37?rQA+o7hhcDwyWHu)_Zivu)r<J9Nk9R*}gc$!=@b@>lY98{}tr@;BtK*`z0rNEDA-q_IY_
*0r{V(JjbB4CICt+5Q(R`R4r)5n7@7{W%`D^D|nk<JdAnv7drrk)~y@DmYb(ejmw}E?Du{&)uBS?e?Q{c+S2=`(}cSA3=i3PwBf7$sOQgh3DN<&!X9$&;=N{
#^N7+JfY`27p$1=+Ma=PR`Cwd$rEd}!g9=0yt<qcFn-SG1y6bQszc8GZ0AXYbdN;TU&!~GXI}V;vcGvHD)UpX)K|`_vu;4&EgsVLoP|W2h3|+ylTXU9trT{x
IpirCXE}{bMzmy>A^2&hB+a~fHYK(W!QY4)WClA+$tW1t%iy6CGPb4>8!8($S;~-_z?QRi7U*c>`(F+DLL@tfZA`J{6gE1-K{hbV2Aoa2Pdvsa)l|AFct%04
af`jKsK2kt6IuPuJmH$Wf}O^Y6N@C|oi=Fj3v2otchmD0bM!djn{%>;=9iYladTL;<sD|!39KSe!94?zv-cfPQ?a3Eay|zc@jVDN!QMCIyjPwhSfaf#mR(c%
=+T;lx@G`lKf#d9tK8G&@(g;$9tGyC%nB<$qPGdFUa%v~dI>W4^c*DA-GfulN4|SRb)x!I{`74nRjn2|?5QJe@xKMWUt_BUbvI)?E8l~mUh;3SpBH3O5Iarq
={cR)88%<z+j{3Lu~!10Km}tAOZe8t`=wXB{voR`@I~YQ5Aw`_81Wfqk;BOgRxhQKPuF1uu3A-jO@8B7@Hzf@7TX%Eujqs-k?#!KI5Mx5Gt$C2>C(?VT2tlB
v6lv%OkgcnKf!3th%8GUv+uZ~t1kjA2CU?nE*Puas6PM7tk>|z1JcjnaUH0TgK=NT=O%u3?}7Ls@@zx`u4ue?Pq&uFs|z}1=B!A94r^Y@c6e^Q`!FD4Z>VMU
u2(a3ZOWKeSX4>XDkdX7$Y;;k>&i1EDJWMV_qBJO+U~v$r$1W;V1WP4+3gn7A$mb;XCT%AJ!;5R7&A#g*o3-8fo)r46@ttQxLky6mq_Fc>K5K-{e=u!32(GM
qdDiCY+3OYnxBG<_f!OaoB=mQE*-Pcsz8OkuaV*m865Fww(le-zy8EKk6vL&nZ+a7z8UCd)zJTtpLX6+y+O|E|M%W46XA_&V&IU|?R(f<L2prxo$oz&xFjO8
^O18jDj-|X!k;2CeP^#?#CU}nQg}vp=Z;?`>pUX8!1uFPq90H6zghhugP$CjTf}&#JYhy$xAVT-7$0l>OApv#2J-FEK+6`Uj5s3ux<{uMjtY->zutAX!_Nk=
$_T$-dFHgD>!XBS2VRYe#Lg4qlNAxlKreIZy%Q7iMOIahWn?XOya9J2IszK*vVmy^jBANzX7F*1CBBdYi9F91v4c!|XXo7Eft+CMSyJtD{0+o=^h%w2v?&a>
gR!6BG7~It=4VE1=t)R;J;jS?%=8GNEJPx9iognq2e2s1?ys?h2`A%P7ftCqG`@Jxd5qMjtmU)!BJRj&yvff`++$7eSc6urK>i8#xb~Q0?Ko}m!;)NI1!5Wt
)NVr6<$L5Bdk4mptk#pu+B{T8KGfn1t3d7eMv3pUGmta#+b!KR8+<{+z2?ksh4nr9$%}JztZ+#@pv{F>=NH~nF!d9-*S^E+!L>FcvY&d6q=gZc<eEb7v>Ch)
AoUD$Ph7Hq8`+880UT^jEOGBU;uFW47rF|q@5s6{?6)MO)TVPHy1n0d;hE?qQOlmLywcB$FZ`^)8vDG5D=d)B%J(7#e(HUON15?=id}WQo8k9=^?juWD&np8
zI}m}PT)@|+2RdSi+KJS%dviiz<;Mi$LtdLO3FA&&pWNSc3^ewgu8@u@^YkVJBmBOKs{aN-fL+S<{#l1D(4o3v$zoN`*)9gc1U)E_02toTu|+tz^ZH)Rf|sU
;JO)j7da0$#F%*wDsz1^2D##?0dkpQB>`HS@a)ddOS97ft-mXw+oB}K9ekBT>Rxk37o!`UpP4**rDy?$%)!DKUC+_a%<*OoGn>J{tmCG}^98KP4a-OvRmh*f
vsznxj-6q%LGpuJ|J>0nBUkx^E+|_6hCW3<W8xLDeCCz!-~7x>MYMayzhZr3VyVKjE?YW7b8O)mmbRetVh?7_y=MBvn$~jnBfW&NcX%nM{6#)}WDGO%rz^0<
Vu{kdUQVp>D=TUzG(4j7C6%n!Pl8sBeDob4Rv!r2c^P{~B%=?nA}^{PCsVIcExa$LV*GYOwXJ=PM_G`!30cpMI`s}uvSGXth~Hol#$;m86P2F#+~Zqg{6XPe
k5k_tZ*}_?xmu^d67-reO6w#lvBM=CS^GJ@pnD;f6%!*YSnCNkc0vdLh7}y>;InhH=HzEGo@kwePvn`_u#^%E=!xd{VC4o24$%p#JKA|IRvU}GV{CvoKQR-_
)i3e9OOFYx&v@!lLhI-BFW6aA_^GrZ5yq5%SH$v<e#)O!#VS@MX1>3&kK0b)PeG`!_>QTcX3+R9o6<R=<v>HOX|c9vdRLeD)sl?gNcFh%J^g{_3LnY3G$3j0
+3g7ZK7ux}$Jn9gN+!&6g}0mIR|3!T7yMQJ@C(fS1<kd6eGBlShDXk@xW><ms$fweW44OX8jk;jZ|-1ZA*kKL<XU<uR7S60bmU%7YvK>y1=@mHwvWU(a){;S
%q#)J8qNmadVMD%N15ZdpS`N_#0qv)yspHD7H96ktHE(}$-1@P+h@7r9Q2K0_kpvD2o$#y6Jm6Ajjom0(VA+<7L9MbC((NN8=ldz;xQS9fsB7hWU4ISkv!lA
Z<YIrFg22$VRa*WkeBcl%~Ktn@muCGAZug2x(WSDwV!l3qD3hTZ3<`K(0!WviF<QKvmldpk6z93bfedibLxeqpKB9()}ivVL`yL0$#?gB0dpRi?bhpbD?g>X
^}6#Kzy9d;xPWXzOkO2M7kkf|?itg@xsml<Jo_1gCz#Za-+MI>iCdT60iA8}nsZQT3$~2jqZQ#p?R3i}_-y^7Ybwc>w+@M>YUesjH0}|ND7`ns`mNTUCl9%A
?R#am-kG8r^BdWl6;h}`u}43nHT2zN6^Ljt`xkgl0on&hevX8v$SNT3T=}UG0alrN$5c!wn4OI?!gy9cPt}}yY<cji(i1({Q!q61YWfLZF!$d#5r7wa?*Q4M
V-@{p*1M7V+28^3cS;<7f=$oiCbpw)h8zs-rhbCY0c5H`&lC%~(PywGb`N>);=lWAj`rE_Mk>KjmCiHFbj$qh6uW?xoq{Zi-gEYb)$~{g|HHdk^kzBLC$OpZ
Gg5P}4+X5<(oc1p5lv*^S^!H_pB@o+FX)WO@MG4Wp7~Dq%CnG`VYA=k)nelTdtP<#!xJ&plp2iHjbc!7g{DS7&(EzHyX7)#Y{lxjwO11p?weDKO7H$1pO%Bd
&s2_<jA2G3zo5UUM4M~x3tRh6!U?=FMdO}f?;#p{51vP`pnI}|Gu9*bC^Yjk>({=cpyl2_e!oqQcVBpx?|^m2$ZE-aEoNIVU&}H*!lO!$G0$WqQn0LLd;xO#
!aSFF9NSs2!8`vO-Y$_DtU;<6hG+<7eH6b?Kb(PrI~Y{s)m`ILOOLrWM9~8lT)@B@G<1i2YgTH7pI*_YWAe&;cT`9Y*M4im3JkK|#s&VZ!Xwq_`jRMOj$RMG
3*wnIvz4mpYdWFX8Q#e-(md@GuP3nlIVjzDkI4kzX%&Jsd^)BgW4$|euEpQ+kyfkx!tXMw*fp$P;uq#Kf*p2lde2JO?$jJv%sk>+5KSp|P0*<oh?=5zmIYpL
b%qQZKkqN%+X?JG#m`*9;u*;C<~@}&;;$6ls>x?(j#D@M<Al{Q>v`~#<?KwOrL%^Z3SPpVpNUtep7AaddV>{LZ#?;tsG&wHOV2S|-7KV^KJ-%-WABPsa}K!e
B`9I8&wO|E+_s&;l%w?ltZ9kn{DNNC@8_`|Nb5I@$h1$ro5Xs2Q~w<<Yce$z)@GST>&lpW4$98loTCW|<Bz>ImS7VPd}Hdp^}0`Z4PHNBR|mXR3Q{KU&B}RJ
<XNl;PyIj!+~V-1|E4he-3hi=&CVhT>E*VXZHUhw;9M)biT1-hfQ^CYgEHi{r=N5}2FJ3w9olW@a-7K)1mpxex_mbHlsR5^M;;@BC9J3%8q>_M>j_pD3UXI;
hpdQ*zQ8f;e1SPgoO#DcKzy_zrm>1zLC2}aKTGu3x|b_f-1>m#j69aLO*jW+2QyfDCFz~odV-JcT%HZJ#u4tgrd!E+tEOI|EB*XG+uhdCJzc{@YtT2qUoCmA
?W(?bPfEb*+(63AGnldO&diWp?mHfGMrS?X8_?W3Zl-=Fl2v!DW2p1&#xox5fVKC&>&I%+c6U7uW=d9ipnA80sap)&6QNA8f`WB7c2zL@f*3!*h7zyy8{5-Z
{sGn<BdwZe&&Vj*ZxuXn%J~`{NZ?MX=l?TSXy!Ynv>*1yw=@6USCOBfzl1&R9H&F7uxm%@2A*JjfK&3FmYrPtE~1*u<&Nh(dyXc=PON8O?fa##o`(qi9MBoj
Yld!^eb+G0De>JBpS|#!$K3hOJ$f2}4)&}y`eSxDXBA@K&C!#e3h7;Y0F(Db7b`mV60|RemqhT}fjnYLXL<OuOTy01ue_Tzf)571x3m9Q=d|AhXT9wgG}nHA
#)VN&of*u$Lp!CTGD1@qTs4O?H2!-86Y{(b=XFfLveY^6(oe9-z1o|wJ`ovO>wevV9t+}^!FN6sFq8pqJBNP<#D4)1#+thP1V%jfv&Uy-Dhe{6d!p8o+;-@_
ey#K06>DR8E8~$5oNH%w@f@y_vUV$Cu$Av@%pLuVH-%(UY%k6dA3F8lO4stVNB=z(Q?G1gcsi?G=Uy-UPeC86@7fNgDI78N{YNcw49GAnJ)Vv6Ei0I3N)LtQ
{+HP1K(;&ae)NPYTMuKI@zmeocw4X6l+H6l7(oPDY`mTjf@%wNed!Y15(`=-%erzysxg*bnZeXsqEq`_a@JusMe9!F7aJ_*NUrtZ`x?)%`!gJ|^-5^(Cj^Wh
i8V04K>R`J`*`>0$CjK(2}jScx&*th4wi@vZ4Glz96gQaq`q^h!221?vRwgohDq!vt*zm2k6uULVuwrYGrRj6{wycUX1sLHKE+4$EM@Jku!73_i%R@z>UkFH
9?jkB7HFJR7*>qAV+F5h_R4>cLc#vd(ogB$fj$vWi(vYh_s_-f?*sV>+ZS_Se}?rB1>^uG{LZKz%&0{(=8k7S&cu8MC7xxT6aSsHmHc$&E(fHL6J1UGT<zS?
54a%FkO<!TA4~QaM9lUJxsVPnT!TE3@1U8vhras$w3@o`Fa8^fQ?xDf8cR;~;^dwB8Tt4vsBZPbo>w(idg6S8Eo)@ItE+LYyT*@L#&PYxcX1B;(oV(Be|t<!
r&LOh?BG3pIbLq*_0No1@8R|-8k*vFBJZ4=U|*x7zzSaxc|F*6!dTU*AX+TFj#qj2y#7`w<3KawNvqz@xMzw!K9VP}y3ZQqpHiVud_Q<W4l4KkI1!x9IA=<1
VtbgD=#h05Z9tAW^KH<Kf_ibv6EfekZhc)(__ZZ?*Ms&`V!IOgR^*CvW>r(AnfN~66a=06Z%@tryxGEc=C0k(4QNRWJF?#buX4C~|Aw8^`giXP&V29e42|4?
HZ$K3+xqDk5jm;?PMCP4Suv-bcNxvFf*5V6ecl(}hxhE>)M^nKI}-2t9kxp{TyywE!Ma(!utwG`UOZr(a(H!u<vq&(_x}5Imaw*ea{vDixBw~0
```

### A.2 Complete `smc_dc5_7x2048_v2.json` 7-Mode x 2,048-Replicate SMC Data (`1,792,855` Verified Collisions, `0` VF)

- File SHA-256 (`smc_dc5_7x2048_v2.json`): `c4d633a5fadf2a1d92d959802d6a02c1bb37b5833ecbc743085c4a722341751c` (`n_reps = 2,048`, `n_part = 512`, `n_car = 7`, `0` VF, `0` retries, `0` schedule overwrites). Per-carrier means (`car_means * 1e25`) across `C00..C06`:
- `T1_uniform_F9` `car_means*1e25[C00..C06]`: `[389.8372,12.0976,10.3211,6.9951,0.3249,0.2071,0.1649]`
- `T1_live_dc4` `car_means*1e25[C00..C06]`: `[390.3790,12.0074,10.2986,7.0263,0.3252,0.2023,0.1621]`
- `T1_projA_B8` `car_means*1e25[C00..C06]`: `[390.3532,12.1948,10.2403,6.9162,0.3224,0.2029,0.1606]`
- `T1_P0b_id351` `car_means*1e25[C00..C06]`: `[390.1028,12.3895,10.4233,6.9205,0.3184,0.1995,0.1594]`
- `T2_uniform_F9` `car_means*1e25[C00..C06]`: `[200.0326,6.2298,5.3255,3.5741,0.1658,0.1059,0.0865]`
- `T2_live_dc4` `car_means*1e25[C00..C06]`: `[205.8493,6.4872,5.4291,3.6666,0.1699,0.1074,0.0828]`
- `T2_projA_B8` `car_means*1e25[C00..C06]`: `[202.8132,6.2929,5.4352,3.5600,0.1688,0.1030,0.0828]`
- Complete `7 x 2,048 = 14,336` replicate sums in `MODE_ORDER` above, scaled by `10^28` and packed as `<14336I` (relative error `< 10^-6` vs float64, raw SHA-256 `a5e14642c53a2329c37ef4c9d8ddce54912687aeeef7d98087daa2c046453aa7`, replay via `[v*1e-28 for v in struct.unpack('<14336I', zlib.decompress(base64.b85decode(s)))]` sliced in 2,048-element blocks to independently verify every Student-t and bootstrap-t LCB directly from `proof.md`):
```text
c-kbKb9|gz7ll_d=T%Z0sckoPn;NNYx3{)!+qP}nwr$(~p6T~Te>XRodEax+-g~WQO=gm=i>+%lT-`e1DONR0uQJ%mu-w*{Dgnw+-&M6Cw$@BAsuX0)T^gt}
YmCn3wDs_cqYXtY6^`es#$!vXzS&B+#OT3rOQV0-ioeiO&1kmXPj@w=lcUMaY(?W*LnrZb?lW|d(awjqDrC2n@|UHfjg3m&v{W*oQ9ya_Th6HCN=M&&+RBy3
Rjj_AhTXPx=cTQT=`4L)Zxr0xRv3?aJ<!&bEw+xGG>W#**5>54O8u~OAhx5GT`Zk>>C=_9wtgkDRd<1<ZRH(R|LEx2ZcEvs*vfmuR+glJs`bfI`goSUPjeJ^
f}_jVEL|An)3e;Jve)(W_AU3?ZWQ#xr=<lPt=ehpTM<Xe=NQeJ?<nOdqs>o^z7@9QR<<>!lB<zVZS4&V(!_n1n)i2gsHCl}n;qruYm|Sat*>_+#VcoPU~^lW
`q`SgjO$dllxwNcol&l8K6JEnm(iq|M!(YAD$E(j&0(vBYpdY`9zVs>{adz<eD<mGDO<bxQ<poob{w<xj>jylZ7HY?YrO1gc5I{Ewykjwj5;-P)GeE(*ZCZ!
Zg1(@bEA|aJoU?MYsxhqA7(4*4oejmyISK|%3RS=(NeZ<bh5SWl~K17wo0D16u*O`3NamBT4pKgF;C?#8ZD=$-NG!jXw6#g+q!(-(xQZxI?@a2D_B~2*VgQv
KK;z?XjxH58C*wMZd+=S+)?@Qj>^=q^oeUWNoK2aTt{76I$Afw(a+Jg1`n{6v#q7xYb_mm!`JyOWtn5?+;3a4>C;cQe7c#^R?QGcgUh=5?sGI^tfga3S^pec
Nq(~abVk<?yINV+R=Pm0wTZslWVFC?bd$BLd~NAH_c(l%S%_@w@Nj0NvZLNhUG0u*=~NX<8}AxbFt*NydOEw89@}f{Z49GEKP^pQpT`PwKDlfy?r$qPdpQ)(
){ha69Ikh;yr(%cEbaJWDZ+Brmf2Fb-Hw(waWs><6%KOLca)=EOKml}=4vMOoRiE`J<iqF#!{kzp85n>Dwxk!`;SKVIj`lM#dqq_bE2ht2U*_%M<Wm0O8>-`
38atSa@{z#CY>;<($Ug}CbmipcQiabbKlx%ar!`2EpBUCJNA*rR$_X7!BR(?KU&Ik2o30MX&UqSgZ|3d*HS3GS?@UgPd^+S=IX*$OHbNanxEFzf?baOPI8rm
pQkBGk2T^PdfBSi%TWyKG4zX3V*0ZBccawtjoNg#b)0+mWM)$?v2~8;)f(+6_&K$?8lVg4QMG!unonoHVUBXdvXq1M3|nEz?q#Xm8~PDl=-=7VqSmfTqX$R$
`t}v(^^wt=)Q%=J;=E2d(g35v?ESz1ORY0mI^PhDxnwCxJV$A%@s#GSa(qPJLLEi>Wi<R0deOqx*!i4mT}#hPGUEj-#peFu=$mN?JXK^iv(#iw+{e1)X&n7G
tff!Q?^?<*(N>|SmL4-ppAQ->q^D|Rv1K*0)Hj{0(06D_8*1dUb)k}{WN78m{I=G=@~LJ9BbOdYKF!s{>6WT7?|adfDri?geV@L5a#eVkt()A#S!fip9^L(7
>)Ari61|Ckhwr5}nz7MR!evI@B1a8AbDc@HVl=m8j$5k5dJYeD)Um0p*66~pjgE#bL4O={qQ9lcjcsjg;ArO)PxC7J^rn|l<V%hoqE|_ey1Jgy)$qZN>Yuaa
p+PyQRm5jTS6Vr0G}F>3W@FhNOItRe)y!B~*7&EiqZ5%V&0t2HthVm0b+zG>qm$XugR_nnez3H4gT?vtyau-ZOOIYN7rCZdDrMQ)P}))gyx=8$cw(?6C!M1g
^hK-VJ`GOd>S1k15hJpH^z=(HOPy!gD)+%wP*+=@vN}4&8OFSCDb-`VXPvFUBdp~u+DVPuwR5zfCA#{_DBB%N55gO@N9XrdcNMb3R^N!WB9F5)m)UCDiWz2J
3MX(>1Ffw%4Da~t==vD?G^(S0XMJkC*;2pxMq>`xdVqd*zvNT<+O|gD2~dr>wtDdW?vX9EKg}FxadebEjh4t!q1UcPgt_|J$>`=9M{Cf6ZrNPDXSQ3k@>Jy_
U&psqiP;NAD-tt94-)gZMV20+uVXorLQ{;6;ctnq8AW97i{qtf&)b@rg84k@D$XBQc?Q{v!d#T(`2o@K&mCxRQtCR5+MKg=Bo?!jg?sF>G_fZB$==WYq4rN4
J;zg9W^y#HANu~A8jNDDu5#}lw#MVNMMrYRk1TynVe3&ObZ`V-G|*8S^zPMsPX+7PdR2%X>*?xoSECL|Y@H8h>uN&Iry=*mW3nZ;bU7>fN*_Nrj{YRIR3wzT
Mlg!M7*9YGC(N+bi@vP4j>odMpH(fb-%VYH;NL&-Cgv|2_3%Y;HEFV|8-?HqI3dq(qid-Gb@d|kribG(Lz{=<EA*)EougMBnT^}@!(gNGob^h4zttXmyF9uK
%k-hAOa5|{ce1Tf@Q~-Y>UY)EVD_|~{^&E0`g_dvA4}=#ILb$_%q;F`G@ekIbyTCbui}vxINKIC;T*Jj7;C=BY&3b|Y8msNgFQViZqyt<yMY((_(7jPvh^HK
3l0rZG|s9c9y*Tmt%;9kTtj^lbAEWwP4v3=eQJ${7pLbMru39#F03^jZCm2VMc@9Sk6qA#cxdkk_Erh~d4{G&fQ8m{qwhJ(T)%zlhVJF3mlNf5wSw<Om}+!1
1iv_AYe)}E^_kmL<t+s;KaFeIN-@z@_2TeU8EW3sQM0U^HGJ^(wo%|7>fQl1qURq4(6cZ{7+kh%r>l9K&0Xg5_X|hcTiKet##PrCj*e_)R?yhC%;sY>ZpL;v
vYxAyEnW4hXz6Z<tJ={l6-BRJpv|{pQXAXV>70(rMTdPVaouvBPM@_j9?dL)ZyiCu=VtKK`X1VVM)m3IDAG8Xg}r~FKR%|iR35Ln-Gm<fYUu;MpX032OLXY#
NTao>;m{Ir+j+D&y{p5_R+@)K<zT}{MQt70Z?uR0%)r^_D}=X9fV0rVq#4j4dN|usxN0|j-QFnIei*QX(e7hLL*UYe_wlrC+yg$ShW>r7;i+hVr+oNC?=FsJ
zch+**HNBrmaNv6l8v?${(`0b^j)2L)Z-^-yB=+%$M<e@6?6k{{cQAoq@%H0EOm#Qn!t_S(BOAyV^6+!h(77WyiVo(4;FUSZUplTPo$oT=i+7AvpE{r7e35y
)Br6J&%HATE{bM!Cbp|3=vS1^oIkofF_TeUX6^^9o^7>H%V3H5uWZd{=DVXU0r+pk7|acR6pU9SJm)A7HVeOpTEn?@Vdp9rjQ;dDYMUFKXWrk8HA+QKFN=s?
<ZyHhrW{HC`0&s4=X{#;jPEli%kaDIO^s$>a`lzEzsIjLr?Ir;o>3y^I0zr?_s6L5bff)kVP$%&^Z}#pFy!aBcr1+5>J0qIUI)){Rlg}d1X~ZlBkHiO)o|Zq
{H9VBSCvQM={@n2tggo9A>Y7mucx{?fft-gz&wY;=jrQqjX1MowhGjs1_kkDyr9E-d<l-*(ace&?m<fO*i}UOHv=qJt$?kQg8~(eyfp9`>@dct8NF4H$A*JX
7Y>Ed$R6kaS_-5#2|uA(-N;$gIU;P_2G%<jlNrq5ssx&ucayCTbN$@m)9P7x6x<WG!>7wp$!(n1O1!UR4o~&TH>1&yC-Br1a#!2ZM$e}BbTv90z!?OrL<hGp
>#O19eU4&Mvt-+Bt;H8U7BgCdM%)~T-!V^x=&uR%WSN@GMrK>ZFBxqQ#ka_Ux8T8<?a*)=zRck&X?;um>Am3z*jsyBq4?JIg^se~w-Lw&m*M8RlZ}qY_Oy60
KWphJ02Vky9*751PC4gl7ko02+Qn<)sy}?bC^o#C-Os}K#XYW1Z!Niq)-i)OnB8Ta=`H;A{ts6zPFRY>UjE=+U-75jWXV48XSj>7_GdUBJy}u`?yW#?u>Lv&
U?8~oYBFlF+S0!FKBYuQPrwz|$iKmOYC<?5FY9nib4K4>?adDV;0>F$8reNOxfguOTFd&EiCxP_UU1Yf78wB6Ncz}O5Dd1dxTo3w8U19|isv?(#+>(upWgJL
7Wiq0^yo<kOM5umam-Xh_I$ApevAg>97q=7@v*L;58cT#9hfhezf=#SyD!+^SWmSRl1=FQgaNkdqepG1@oZ|4^|_xT@sduimac*g6S#Vw$5H0?o*v_wEn#bi
o=Eb}R_zt&LR3pXIkQdle@678$9GHl>EY<yyAj-Ui=5gK4_S`>Uw&^X1ik(OUwpvxm-tz_x1%i$=_8mk0yEH}x+8-J9t$zb${tFc4%8QFmvx(?Z7}2Ax<TkH
KFE2uO6sUCdh`a4OMT1eG^|sYEItd5eLoxjTn1Ng&+lExc(C%cRhFh)f{U2JM=(mt9u8*#Pr9CtkyWSBvuj}J#AC>2+`B9Dmu4**INQ}d&T0N5pI)p->*%e?
@Ihs?qbW0(I+$K1)0gV#XcN8^kr~P!(b4XmFf|$CEVa#rpZq9KwnAry`n|lCQK@QZ&p3Fy7<r7|>i3=8#hI5QZ(OO1hmn)A!E~$9`^?N#rP*YP!hR+qpZnKC
P4B?-OX(Ry&b*^Qt@8VeKkLF5;WxQTgGP6Qi~rVz6Ub<@(SQWZ)TeE*_eIvbmH$sh=9~-5laGtR&wI(8UoPW?<f6#r;n;K0d1^ctzmA8Nrx|bb0gapnmt7?9
&w)u>v!-1(n#zpsMYHbXiRXgQsQCC7x?Y}r?S<QO;cH>=_zWI5a}oZGuTMgME<J};nf*iLf&Np;lAL||^+w;Wq7%1Vm1X~vvji$JzLSc6I6mCdizoCg{IrQI
vOKP<vl-F4a^&5SuFjKVpTG^r$W%wjwR1~2O3IqH(0{Mv8l|8f6PB@8SR*6Xcna%9xbLYyT3MX_J5d<6zh>#q8l!O3I5+D}Lx%i@zOBvWX<$rC_tB1W)bnCn
<`@4P0aK5HdkQ9J)_QrG!TS5$bM=CKj;nw+!Py4RZ^TUhhGWXy@M%>eSC5LoBTtM{)-{?mk8GO?tz~|ivd^e!O*_`oFgy$oqd!POKWD}_@YPLlMjkY4B0U`n
ix-Gzw4S^_dk$X0y~n~WRYKs({~RTPK?cXS)R>HwkjK7V4Zjs-E*5&42*0)B4ECjUlrG=@8KNorI-NY;jXv4d84o23WljhG-f%R8jBm5YmGo7eTmR3~M_{{e
D~&`=BA+t~j!7<Ho=cW@6r0(aavH5f_baS}Sr<5J0e{9vj|1PZNBnyoy}cSHSh)r*9%0n_P@ra!A%F0=_jvE5vCcoXtBDSThYeou_o+ou*oT~+5?w3>x4i95
Uz7Xl)kBY7p^4<#(lC34ex8QG%P--76B4AAEvRE_c%>R1QN>Yu{P`;!^7aO-S=-XDhGg*fMmfpi?{>4^?Y8!#4JBdcnH7y@ekJEHFYUfL`t}!AfDQY?%ro)k
E^z#F@<UOWZW%c=$6rs8@Uhxt#c_Ca-IuO@!Rm$B?<pRa2z~xi!&RZO+&jCg_^;4qYI-n<r}OA@uR-KG%Tn_)u5xj{ec;&YtZ4@8=*+(Tua`_gPxHoum+`}!
r96$o^V}NrCmeN~YbIh=3*TWTsPU4j^if$)uP+<;2G)r0s>5S+ncgTm(AHn$Dhg-39Y%Su%TWND8S5r>MiY~+Gdggbvn5;ofonIDlas=ha}uLROFgA)LT;i~
Ct-R64@B=seUCDKQ7pY7tIce|Jfg{;>CyMM997K6T+d*}VAmaF^{=rV&BKS|;Csc-;-#FC%Uq4e?|Nr}%hCF9%=ZqmRUFn^>ZzynkKv=`J{`%ydc!-qJPG~h
jHaW5OHbo1KP^3Z%0B7!A?VMwT$bWmoY@wmJM7^rKK6m!HRTnYM$b1Oha82q+mwZ!>F?fTrv)Wo=1a_3PNPw<?G^lbGg)Lb+A+0>(a_<pexL{c{V;j}SJkIK
M)Y#^cY>|9$vvg2Y-t1RHuF05q(<`^Icgrsrvf~#34VJ!j-!azTxCGV*XF?Y$g*Bm^5uD028|w!PF;a-Q?H}{zq(qL%+m5XfqITc{vp@xrSI=DE3eq!6Y6u2
89of#tcdFADZQ8Su}{sT!+k$}YR7d~gpoa{#Y8+K1TRknzpN^PXU#FXYJ$`q-HF&0y%^%C5!{*~f~Q)rdna<^8h9_?)$rOuzPe9d+Paa9+#HQyFFm`u>H(()
j>Cr=Sb7KNzku^nMY9#PhpS7}vkWXUmL6;ihYqjj>C;G0{qT*l)FX&lpWWEfr&;VP8|=btg)+xM^n!k)TliV)d`7hv8SQ}WM{uuPWRE}SV?Vew3SM{;znB2a
Y=nne;=Qf9+p5SugAN<b?+b@8pM$Agmsv*b@U{qZ@U6VAW^kRuS6HXvaW{>&GNa}2(TL1Wvie2^V5%`EEp5i<H?Odj8ix4M(9(hVXwO^t6#l$Y&`~n(`8bKA
3=haneV9x7ZzJFTSe<jAUt%pK1E7@!_M=_s(8=O>(=|u4IIETL{}*yedibkV5E%oW{7cpu%)R4`XJ*(#Sy(L29iz=K#Z;fAny;Cs@Nf&B64H*mLQX0Vi$#KW
PCr7Q(ET>CjnZbd^kTWEC7s~TXGV?CjU#ZtoU6<b_2^H($0D;mCkKBdJ8hsR9z=E&wUDd1L+INK%;{vZ_oV-O$5nddLrVI0zXJ=q8im$fYrw45x7D6=3WwHJ
g(1qY=f@k+p9x02;LNCTm}U5)$!1q?;DXO+)!g-*L3P*!{ki^zzRzN5JM8_5zAr;wPs9F)vi^hk?TMVW@~3vSc&5?Aq_&n-<IM58c>MP%>rKYY?StP><g>LE
ZTQN(@6GF|2sw4jFh?VHc#3_|sPZQA6!+eH($<)FWKJ~Z;$)xR!du1QuRG=FhXrJhYj6y`Jp_;1L%*~li_NP+j=#>=toJ`M`+WFmC)s(+L-r2y&%>jWe1-AI
4ROdB!}D6|at&^#Uw)twuZIOHjCqX6Tx5W4){+mp)6)Uy;ncF0=HY8a$=@5$)gc+l=6F~bXTKo1t3&WhDf0Q<6t2RK;A328OH1?uPS_S^D>iv<coYBc?#M*s
(Xq^LFzh`B{d_jw(T1n^5P2wWv_KVwK~^z0N2qPZmPXsq`$qR{r9k_=;^aC%Bc$`R5+*8<i`mcQsy(xyE@(GvJ{gF{KY|IE?b)jX_2!VLWczHTY(~$KK^wt`
&Ei?AQ{Jd9x$R*^&is?n3wrM3>+t%3pZzGsW0}Xe!LSXzyZI*BwVkU!XxT#;|M7ILM;{C!FW<WFstj{;JQ`<<_Ql*}DM~j>oj(|POI;P*1^bYX_A?JTVe0<N
9d)E%6QLDT;g7_JT$K-p-r+f0@R9l3$+^W{)!J(73O(WshOOby+pt96%&;Ic`x<ZmL_a1YXZ@wlrJmTzjdx{y0*5lkhgr+`x@cY~+z|o;wQx0L7}|$tBtuuO
4lybU%gq?#{`;L+*eDna?e*us_vGkomHlT--xh@(yTDO+(KptdEg3lh9nXPpz8qu}wJLp(4ef+?YUgH#7So@LEEP*l&Ok3m(I*ct`jjHj*2rM8KR>hKt>>Xe
4GWS_HgcbAL8=}^_Ss1`<sO&lsTj<+KS%7P4$q4lwSeDh_Qapa^oetN8ck-{8sFBGZ=5xZT@a4Sg;r%DgJ0s_;bU7G_#!}~@t>c}$r1l+)o}RkK1R9lh$4G!
*=WJA^hQx~*(we1{|6s5CaX@tb0(4zo{$f}UU5`usHFzfZ8G=xipT!s{F-@qI=%i0e)@>U^?K@4*L1FG^Yu-5_aZs$3Fmm3+;)OInI8{ZiI=?j!u~dU>U9pT
bnsR5q*irUw@i3-LYrrB?!iCMDe~q({;gtviQvm)cz}gR*Pt(YG6%uu9lg$gK273W;iQghjY1EQYkRVOv@R{W6NaDXBBO8Qni0^k{+DeH+hM6Ydpk>}nF-^~
#t-kY|2ouS9~`}VucLQl@wszdJ%d}K$MpXF&a6yYSDmTRXLzeL=i+dFX~?ggq6DhSAxFQ^!MSAcL5<L0^!}5L_O!RuA5HSXd<84g-yJ;-W=?wY^#=0d8ay>8
=U!~SQAU3DhhC3WhMG<^%01N82hY<oxFIV{d^$53;;^N~3mr`)-#^2L5_W-y(30GTeEQLpS;OOQk&PCAG0M?^K8)k4+dMKR8rU1}+{moWolg(?&x!r#gY#Rg
M5o}q8(cpTd>ezzKeDu^7*3$J)b+Fp&03Dfb^J!{nV<aRodOYH;Y!Rq+_w;B%pJkjL*~01{g<kwt?l1!tu0`y250>%0zQdn@5J}(KC*P4v;4J~EJE(gyBVG(
lh0;;Q?;>Ff}Tym9;Puj>8W=wQAcuZzl-ER_;j_uH_-O{{(Ok`#e-WM&bH(NSL@kRc(Pq<a%}njtc|?UI-a8}V?C85OWf_}YSS=V7dW3vXn9riDeYUle40<y
VD192a2otIJGrR}*(b_xJe}vQgfF+^X*tPjKRAbLtgGoXOBvCwdjT+c<3JTg3r}#?EAWFRC2XbRUW4%L=y4qdt#|YzoTbU^=>%G_EsTtc?nH$lC)VelZQ-Vj
tUt1=-p~L4yQU()$umtH6^B(@d-O?PydJ$-8s61KdM7^&`LqGr4I5?U9O^O`-SO|5tZQ-;GBRHGm{~7bm7c|mUXk_w<#oQkbllNB*!?#1d)@I=nBHiY)m1RQ
`imSMM%IcmnCEst?^_$SENB$76pS0!QZ?qd1U=i~gsqt4@jDnfj=vY!-)ruhAD-(&=3fhEy&x->o(_XE(^*=P6Y=F;*&Ov4>8SE3Ta|`$uD@ONT200w!^OwX
1GeE289a3!ZOI3JwSe8*{9#syx$+L8qwr|QuSQAAII`L~%0o^1C8kH7xZ1%SAAth~;5DmY+s(&)s)}|lqTZ?K!<cz(MXPNzJtt@P%h4<U?~~z|BxuF46fnX}
7#OaM6X<A-UqkV{uH^Uu&3#G@<0j$Sv$`;o%!`k`{MrV;zr-geL{I?U{s;bR1jE%IOBRCBlAM8U$H249d8^Wvii|<a^5a!iTxC0gR^RlL7cF@{4ew9RbN-`e
r{c*^EyW|tcP0Z_)!-1cc+qlOlQuX?l*U#$7iJ-+zdM5tk*!|gg<+gu@K8r{$Pk&*z(~xJsZ1t>0m`C3VOx#PG3%Mo%2rz(RbVcjMYdF72flE@lSOW<M*kXo
FgqOGjG2r{U#3S_^VRadH^x&&dh#9me+V{e0Gp4W4^ug0waR=SUG2=8kMgsTT;m;nJrX`Ik;748e~<sNbd#SQ%;#ub0W_I&?Y1;f7e2sMf%sr%S0Pnk{7pvL
?|F(&zcs*jZ&XKL$=a8A{P5L2Wob&rerW00J4d6pprHlPiMKxGBbP3RM?VK!YX6nFq!)a%(K~!%81;$^8+Iy$kKoM{V61Uxj0_sIawEF%!01p%H1v;A+e>J6
R-<fiav?u^kU6iw{BPKItxcXH!iRs4_<#THX)1jdx{rCIH%pR-=5K+^mpB>=&y^#eZi?t?G+fZSyHO1Cv-;vC<f;^SUYa&&ZA3H;tqNiW#__z+0I~)if0f>P
#+==Qu}U3tH50v?Pya1@?&>sNc^ZCc4|kl!yQ)ry+sOWx*z2afMg!6KOi?YZIN&PBB!?Mx6vAW1w55j6ID2X_>jQa&y!kttrBj_;#bEC<W1&rCjz&$<+Gn;-
U7$X@;3-)BCpwX4gwYp+e;%_H$c&ep#mwz=bRJ$gpVCq~_%Xp0R~8J~m)x^C2R&GTx%m^I^@AO?U>4fu;ViP+D#CNy!Y;|k`VZ;B<M3fM>f1Yqs}bb*bGEDR
c;O5()=K)fKpy6OU!X3pF^aQ}`g1mu$!)m?p~t<^6Y71MS}wR1sNdv}y=YQ@GT-gWuF@rR@qbsRIvDNVVKf;QO3R%8$2^{ILT;rGeDiE|9ZnYgZgheF@AaK)
(I>^pR;SU#JNRcX8kRLVb5zw)gxA!4tgHW+-S=aeF*LsmdF2>h@&F$Rz3Ed+<|-3f9*caH3;l@(Tfbs$<4&@-Afxx_%Yx6A@{sXAJ#<tqx2K=W$r>q)UitzR
i!9aSg{8aPW8Yg(O$r2R&Ir5&4>^rjCQafhJ^I=h1_@<P`<kO4r+f;B#?&Qito&;!0ll)It*f*3&`zJNH)Prq!RR|4y&)}p%Got60SkO|)s!sOvVx-m<i@zv
GF5a-$zQ@LaAOr_`8t}tBL%FMkpIFrF>BK2y<JV;Ox9;_X?vkJ_l?F=lec7%d+^_J_^&a(c9<MDh|F*<JAJ*+RlM=c8J-sNaDWEjJ0JL2X>_>XN3=Z(y2QTD
RkO4X{oNHGhK=w2dp#jaM@M~Tb02!?I{KBNCOSjEMj7B!e>Ars_sftL&7?jV$s{+s+A7q;Xg+zmW=%^kKUq538t+FJ=ag_b7c_MM9=rnID2q<QoRce~>-5J4
eB;y|t^t4A{?~`dr3YAJ&?tV6P8E!3DFPnTuNh|?iS>~Gew}6g)U)&)R~=_MI*r~2Uv-rd?ze^--O5ikND8|SbhH|VD%_J9e(PxQQu^+ctC4tSKNu@qra+B;
YX8&s-FJ;L!@i?ZS&EAeEIH^hi`4wRqqLv#Av`}3ERnIQQ8fC`bIEF5nMwNd+FCepwNZ7lV8s`<YLdb4u7T^)8dZS1eB`3qg9DY0ES!aWGmaU^N9NqX`45ds
pThuuYZ~qUMm~Tqer0t2y-pJ)vn}6Aqy8}7M!we#4u~6oCR}h80e$J-k!x|rQRv0Y^h0IzU{)o#1>gP(TaBPr?U<*b`0?zAo=V@r12THLJb`RXHVB6E4kaXu
qkYo{&@*WAq@8F>WAe&UPm_vRYRdUPsKcJgY;)L;A)my+!xkMxuUJb-W;Iu^(NR2pFj{afjB_|jpH79B2f-N!V1wTQin-g;Mzkt@H&;0=OMSUt#k#g49Wq*V
lp2RQN--E6C(rIj`+mZ6t?<4U<6NzQ1(VF<xgnl@;B_Ax(kIM(vbvo8)gbknV986wyj5UcYEz51WJMTicU+^@X!ShwuHGu6!S!IQZLA$XYsU<{AftcB`#X`9
e?JINp+)dsJXhIcSc-Gk(Fbx&!RByiZCk0);J#>LLI3ZBxOWo#Xxcraj%UgI^!#yr>J+nG63@9%$<c7MVnbI;JL<w~@M9PBEn#FbOYA_6isETc9a|5`c_Z+}
x_69(W`CLC)8{unIn=E59b4a5+giL4CVS(m5&s4~Hkt<aBz){@4n5cmCO=IcxPrcnASa(W<mtm<_6f&T;`~0tDjU(U1)s<jc+yh1DHiN|VYZ`bFUUt|`{{G|
ANS}@rt%ipGPxc7NzQ)Y+O^E}5WW{$%+;6V9zJjD&JuDfdR~*>$^6A9x0kJ?<hfH*;QbiPJGpjAAzLfRTC2M=Pu%ayd!rd}{TMQ2RC2*){|ux=V=G!Z8OhN_
&hJQk=72qC<Y&X9J4#Z;(q-;7G8!7Z-BCWWOz;3#lY6=<0*f3b1Bc{y^{Tf|gYf=#<cICy&=7p(2fbE^yxj)9i-(r&YDKn3OP0bn4Wf{n$q7F<8bv1~q=CC0
w{*1%egB*R|88aLJbkxwF&Pz>i22smGQ8&99;0G-MMw5F#aRE|2X&CFbq2oPfHp_oZ0pA<GzGs+hnG%#W)xV<)k(akA7>wzy^Sg9s6KwQt8IY#(4U)1kt5f0
PMlwK`fV>>c@{pcImOfVOg`P`nu!y`ee~Lx-tay-ChczerJkesrCi--=Jz*tG^n|&=c8?nfOEp`p);p_vbW=T<7~a(;?wzajyB_ubvB@@uB&!Mm@PCbLqA73
5?HFm{G7!vZuWtn@xgrMUA-7-bon)Bnafj#M@A*_)7Z>Mfho+^BIckooDknt9Q5-q8u1d3YE;HkMRIsc?(0T%H6C_8f7R2PFnk$ZJTe1+Csz*~LN9X9S3iu(
p!G{f2WtCMyb5l}QiEJT{#skwRq~|dt^P(Inbq^?PgWRUK3VtaO8kO;9o)uIGPM2`S$ZrPyt3<m-yJ@<7Y#fI%k?AUaDHox;FmDaUjDy9?m(4<@y0H4HE)j5
Gc@u9J{}ogz5mKmt{yNjJ~RfF-PhmK!n|-qPgo}g*`7IQMW5!R|Kiv%AKu`9y<);9_yCPOlfY;x8TV@fSKD)u&(WXpoZ&Qb<DJ5e4#4C?(Wb7<`H`zeyP6t}
!@I(f!~1=-WWmKZVEb}pud&R<6Y}qgI+g<edV2H9=r`xpH#kV0$-O16k!|qP1u)fo^m0Dye)8GX&MH17!Y@MZdpfzp)1|Tg-}4)7hbxD|Tg~uHx0`=ns0aF6
U|pa}!v>EhS;|Z=Jf)s*U>A?s39$l|l6?Q}t0N;<Z6i_J|L8r=IUSj@J34%t+?79mczp?UmGCeA@WIj4*7#L=bcsG0gnkCF|3S52=sZC>MLxU|$5A%Up+Fy7
olc@fFiKVC?+`N<oZhH1J<*5j_JC*87q*o*6Ir;dr+NilO<cy@9LFcnw-yyVRf6R^RPn!05Z#8UHr+?7$Pu03!Z;IrdX7(bTkGj5+4nZwb*duIMOQs|_yTi(
U_bmpE(wo+-Q*0{U2wD>ZOVoY+99@HpQqRGL;w4>e=$?PPrLtqm$DNcip2cS=fB<1q2J_^TLG?~)%0nRUnl8{4{+|&{f<WBNqxvn*U5w{13WcCQ}(cL3vDuu
{jWdT>NU(!n`f3T{rdm=&X;%gX>nt`@)&)#%94u~9;A*F99w75h49Q#C1&kOK38=HIoh_~QfD;xX3s#aqBcEap)=@RMl#6Zo#+*PG^;b2o!t8!&uw{++(%t{
qm$Fg;wRy~hUizec}6Gc$Be@)-D0kWlR2+(|N3$0nQP(I2H)CG1}#JOZHaHz>B!eZT(yLmN+xi0f-_r8Rv*8~RX8;8as^A<V_TZd+0A0^)*p2=FB2IG4ZVhL
UxJD5=ch+=IsbCyhH~7Cj8TdV_PK$r^!VLQ@={06wEAtMQkKz^aA+NC2$*4MD-84$|MZ1(^^LtOCqv|74Kwq3dIaP2|IRFCrvKrb6!Fp4`m8?!nY9$U%e>!3
a|YJK)6w0sc<5EK*Kb%NbSk>_-cr|g=s(;UKn}ba!Bg5>=x{aWlKDQp%~Bce{j>(U3e%P+8}xk#Ymv)C->|=9M#(PX0o1h^`g5(gqliu6zSy>!v%mMLTt$X8
s^V8o@y%Q3@isWG26=ZmGm>~OJqUl_VIFsVa`YOm&kRd<tm{*ziS$HN_=G*oft}i-g+H>=PeY8h!kbI*!|@+IWn^aelPR`ywrAOQ>5JrpCANOmb+iKC$w|iF
%={EUn})Y=bsPrXh*wO+x4y#hQQ+nK_k6kq-(NwWI+9tYvCp*R-7IkKMgQxxYmMH{x0N9#deGKV2l7ija_#mdM!E5TZ{&w>_(mj{Nc2(&8MMV*N13QoheTw4
vTVpSSR;$2A$1(ReBkIQ47<FYr8Qfb?~#_KaJ}N5r;F_GF8&pR+!%7u{Choa+a4H|T(J+mnT4)>9#5}Qo9>ZZ?Yd_x5jA{26gDK+7OQTQ17><0Y^iK)qdmRQ
n;G~!8Fm^yT>UWXdWH6^a#R8aS_ALjMfbZTvsF7O%yQgO(FZ<dVWzgj{E=aZwMocr=ynp;eY}lPe#@tG>v%4+^8nT_dzkCO2@zny@wLgbJja8Ll3gMv1^85n
tmJ<UdFW_Z46Uh49cROGX|J)rkB%mz`@33^4`7v=@N=g<=u!zwc}v<7`zTK~dGQTB<LqBlw6%Sl|NW4ba&vxP(6x~8WOp<pE_yqHd!&8GnZqIzsCjWbVg+7W
GSpRhJg(4Gav_{sk(sE1&rG7X(sH(s;QiBF>jhcjGdb!mT0fuM(TMZjnA+6<a$5mdF(1r%F4Vs!GCFyDGa6~p?|C`@Etl{@a&mg=Fc7X!LvKaP=_oS36S~N!
A}f3vjt}>mX4La=pmLS>DKokD3;FmU>}BJ{;SB#c!<Su*sxtq_srBy<u8!0uH?jVX13WFi!Tzb^33PPKWLK#l@LYUlC%qj;um2oksXf<OIMh+PA$Sw{a8E|G
7kxa$oW93<GoaJo@x&D{w;`k7%}I8O%h^uH?>fRj@hoL4&0N*-sg}cY|H6XQWP2@i=AqHmX8a>RJb>B!uf@N=$^2HuZ_(_vXVEA$Bj!z`$LN2O_WVDO9U24e
_-Rz1e&0ghSHTNbJ-78Tx~t`x9o_C{bSaqL;H+)9E+Ssr8-7fPcE2K<HscHf7W)*FwS_x?Zowao$n%vh<CV<*74&RwMb?9!4yRYoHi7BUy1nSY=clf=h8Ueb
MgGodX&CwV;y6cV$a}5v>H|H<Gw@qU{BorK{lHmm1x~jVeiK<b9eHlx|39C0Au>6roue*jwU3NYW-h&k-`%|d$0j3t@pY{TMnUK4OYSiQUCP_e)wVpA3d1o&
ACe`|wXjw6D?YGxq^&M++eT`W27kZyA9)JDK7wEVpwC=9<Q6@j7Y|9-6aR<XKc*#5F11yhc}=#~R-yW?I*<)(!2<r@GdO5&x6$OI2CjOuZY!<d`y34<x6c0$
4}zt;b}~womYyP0x1+9+f8wurY)Dz_-{-8#vep5UIh$hm6M147XLXa_9UbJT-~^-WoZ(6yyZj`*K@ONs{Zrss&(XOqFx5o-JJMO7wqIvf-lH$@ci<d&pUgip
A=xsMts>-#Ys`4=rIyNZtq~nu#X9Zi${XrJMyf^c_rVX2QNM%e`RZTz5;LC<ofrnc1ao$Y*!P>ew&r-Y(s-^a!G;;r|Npg?Q)qKi&NigHqb9IM5^_sUbZ#YQ
+tB~M7s0<RJY8W%=l?ePOAdbp*OVII|17DaQmY;1h1-6U<!j8Rp0Guh@XYpO7=;WOcRDi)8?}LN#=+C?x7*5b+-O9IPYs*ds#F|}Cf8JD{@XJ9Psz_Q(c5Do
cp^T%lzv@Y18!gHXdLtX6y9A8*ZjCjJx2I{zl<IqpiX3~o6J?6{*DHBcXSA!&oR=ckw@{P`$iGagEIJY@lR+Bc{ChMnSe}j4OW=`0$;lAQw;d{G}pS!_qVZ^
6L{A4FMK`A(`ndi@D=nK4(@OqHphFi!zOK5Tg-<6ifOqT@{)R`;=Ez5>sRp``ruG`qp*GC<C8w!fb;$DtscCIjJ%URqdtAe&%1tk%EzoM&B)y29U*7nc=}*C
zPcw1)QwmFIpdI3xo$dUpZczt#vb798)!l0*8zH#-_b#4;3_#JUrbMt*1PJM%vDonH5WB)+y+k`kKg-Wqb0X2z2xa}DduQ}qh6eSV?3(Y2+kS)2_(mz<64Iv
dKyj^KRS_~cxRL+kE`4C_$JOP=Q;oH@@-|R?&v>yD+YBc44)O*g)Y)RZ(zk*2RJKu!R&*ZURWwhu50f9yZ|ioowHa1udU|3ui)~aQ<f5<@0(ZJii(E!Li@hM
p%Dwg0O)Ej`fiLYHKF&K!dE9Iz{tC8Ew}{_!82tp;~%YHaoFr9vm8opT;PA7DSey-|LF)1Z;K8eu*RIb$zRl{({oFy`T4OluC88U4tLo~O`hG!%w4`|>pnT9
cRsj<nq|1)Q=6fl%G0j{qrkbhnQ46SEoWDNY&q-}o=$(A$>Ast9vfW5)w(V)KzjQ1gHa|ty;wx%pPsH3!>BXtI}hH=G1F7u=Z@}DlfGX(70YHRV@{+0$~iiX
Zus9%+nDud%K*3Gr;S(nUoUVp)***(@PD@3Ru%H@u14f`&cxze2eZeEQ;ni?p2^91u?P6GhD%nqb)dSdMe*VG&a54OFR|UHv1FwIjo>}9;Ml@s-GgX4ep2+1
PrvEWr1M<OUQXVC1*RN@Z=bTZ1f1n7N6(qXZOr^i{Iuj9awWNHLuK>|rki!iRz&<F+(w()(bMT{btmskegc!Dz0GH#JM8-_|NX&w@~0*v<@D4Azx<Qf)d>2&
#6mnbFPe>xWhLj<ih{?%)t6Z7dzkMlwd%!nt1NO9H6imz#;J{Wwl0r;oV4``Motc=H=$Q&b;bM8_8c(T(Tujvry);Q##8X%5oqbDNJjnO?TBzf2y8JAt{;l-
tVh#N<z|lPsY=sb4W;)#N2Sl<*b&_CZ#8PhzE?0OLqBpYve-v@?@wEJo78-S-VMHIsXDsdk2Cy8&%~pqGov^fQH35wC)UAclh|LlBJ?mE9Sr-I>Tfibx?H)=
nYQM+P4GaT+kKs*`{bMhlj&i+yP%(4;q0>CeDVdN!7%oE@=ne^^ldmt2k1waoKcc9%CXzibA0yc9{l4!^N-Dnk;zU*bTtso+5gE?eSBgmUU&r^tX0ER%`X9}
0DB+EZ`AAxKF(~ciRmhIf~9mx;0o8%JkO^uV_~!{czzaFJ=Pfo(Bm)B;|^UMh0gM+53}2c-28}~RfKDwf~&?f@D#PQr@IfxS#QZd)HUrIpMvp?gVP+fd*+kF
b4oJfN$4|Yk^S%e0uJ8t5REATACwquY2yu__FrIDisJKd((|eG8_Yeiy{qb+=hBt<aX&}-;NU%ls5!n_s2S|@9L-OGuCxf$0JtFRGkU|^oGtFEGg+^1BDfaD
T!CjzZehWv^g<R}*~uAKC&B)oVb{E{Jb9sJZck;&_f65r%}aecONLvS4qhAM=_z_zi;Qyzj^0I&)SiOohB&IgO#X+ikD@QSk0E0+Cl}7!iqsXq@_#00xu<Mr
Eya<e@YFWaBS(Mmp{j8meL&~#zn~WIRD`=^vh$V#$R?l9phc|d#yLlys6meEJ{1VV>-?XU!mG=}5#uaddHl}}b~ToqvZWsxkDR)oIoX?@y3v>YxUk1tPeH%%
rv3N<{n;E={fQRE#e<dv1S#!dS6P{jU}n7+Z2XROg-$l=6bKKH|DRs-$yomPgTnPYZ1ulpD@k3WUMm8X?G|Sp)lr$oXz&zzzB(BXCK-?$zl5LL_J+kdw-H5b
O-3WG!sJm3Fdvg(ku>PU75o7f97(;V!I25#J1T-Mjjmxd0jB8)W3NbTtNt@bg_)nCoA5w##5c}&&{NK!k)vwNRKA)<AM)6G$Qo3_RlsZW@4e-@8X0wOO+LkY
O$VcG=#&3FA@T64yl8({c>OniH?$7yHVls=8x?`YW>L3<VK5;XXDJ*$oj$w;GZb$GdzE#xv#(D($d0i~TB=)sxg_sC&g|-OH#G4C{+^w6&*AK0*Eg9sgW}G=
_rYB}=%^XYS*j=;faVNC6GO=hlhOEM4aj+$JoTr37rA!GDo=A?lZEK-(UmOqo8c)9TE4rNt!Vi@&F1=%pK%?0{SDl)j*QvAjH6g+buik{0Y2^lV}Jca?cUpJ
PrmbiMlggNI%7Hd(#2B?vUnJE7)2J@O8;JAw(4YOF8%MTIO_g;o#H2au`?{ZTHx_R`UL3}d0`p*>Ack_b!S&abGYh7FNHr~{rg?aa`NJ~ftG%el|Kep(n6#7
{kYx<quZ(Q0eW%MAaeU_pYFayYw?j``(0J$oLc0dK4j4k`z%Gnhrho<vpjT`p1-xis6$nBKb);7)bbpD>?MIizPU<C9XpNU{%sx2Ov5a1!z1|DgFcDY(9w)g
qsC;`5%6$)I3f*PI38~N#vE2C<LYN@_~oQgNqqN3s3)7=YS7VA&h+%cL|2L6(f59q$pB;jv|(x=4Cm<gT1T0g!6j*3y}{QCJh9bzs;h$V+SVLovd`p=ZD_1<
l!+X&jvO+hva6gY;6Bb_6j>-<YczbEr=u{@h_!r=%vXk7--<c(vd~9(SM1Y9S(wAKM}10D%+uvkj+&-M=lQ-3C%=s7QxtlmBbxMJyip5uG8%gE-&h!djIt#w
HKU*ZP>X8#NGtrMUlCYwzNf`-_^p(#>VCI0{w@7`$yKCaG7#*yGnBd<C6ka}e!}XN(d?XCE&a#ZbF;U}_`=UhunRL#w1cGzOI+>dJPMIl{Q40D-=&R4#vBZ5
7sofqc^f$66$yNb{K3}W*q*A9zrI9aCZ~`&c<#@op2EYKZ}5p8aL=&|<SdwKE!m+dGd-6+iDla=S`Qz9mEWW3_wmC9seO6^6CA6?{K0l3;L@!ydH^*p$XTpL
PpiU#ukpAkF8QDR)xZ;{!m7RTh&1?MI+&*?S!UV>@>^D;W%%wCv@{Jh$;6)K74dYanx|5kV1rOw$64cSa>%Knj;=B{<v5q4xjcEyZ%bxBT}D@(7P1fKVSIP=
ma|&6+W*-b_~#A`zuDC<=E;zm>T|8A@Uj2%Rqej}{^|Ay`mp^6S0fX_i!uH033t@Mv9+68&b)7{M&&?-!32>~1}a(iKs|ti*W;&`V46?MU2P&ewI>Hhy-dc)
;b{ze=|{${G|*_~2BVnFkP8pzBd6G~^8(H&CH%SWr>kKL{eM#-Q2R?8&022M1I9dIS*kbR)vO1wV=G5<>e!mP*Hz(KWZqb?8QCURc3X>v*=iXVHekJ@zcN?!
Orb+$^wQ`gbM*qxIL!SI({mHaQVq$T>*&!e<o@~F;pm<)Hf--4_No71TdhvvJ58vc|L=0ZgT2Tq-J)B1e-U<tMc<BMUeJ*X_wh=6r1Dfp`{1_AtjGVkxl7z9
GudKAGC19#Z{k`?Hl5jcZ<GKQe;kimpb4+K@*MI@vAsS8aCWUa;fe6%f9SyN?XKpQGCBc!q(_4*)0^GNMq%WqCuEk{6&?M8dGpVQCE>5)<M9fv`vo?PRmst;
4rs_jayJ~bH3j?YiWiPHs=|EV#P@8pG8g-<NOs%M-={*Wd>ZHfT<0&c5Wco+D7_SfSF*3Exm>;Dd=}!HU(?tc3_l0#LHF^3tOv<>#{auoOA+DuG-SOTXwmv4
u8wk!fz)weCcKv%-!1|Sk&X;SR_+3;w?|uV=P@dH&S(pL7#;?XA16?i>M~=jcPO)5j*J;$xKTLH?i=}Zr2joH_dWG`VzdG++Wi#v*>6<ipsn~xsH;CikfDNO
!{cb+{kvp`9<IJ{wtw*Yxa4d9=NG%7`wzb1A2*Di;zgn5ITQLa5QcnK(x)rE9JO!n_hC!b(4=ktzlDSc-CgV|6`8a{3ZubK{hxQn8(O=%klNPi>z1Y+a5WBp
dI0l}KVnoEE$CC+C<06#8$X_9yNW{2m<4lun_%QHC$AFFpKw?v|LYz*JOwl3dElp-u=Fdka?`i|zmb8*FoUV+*^R|m|5;d!tn>t)>;`ugj7Gkv=FT6qi%bwN
1seOD$G{n53ga8o%)j4DzKuXGNa_50k6=IY<j4B(KO7wlN6vz!{J*dDzph-Qg3&H|G#30>?cM)>|C$y*$voYsYBkYpW;@{^pB9rVT0b>PIfuUE-Z?qXoF~YU
oW+{%_}*_<zu}M1zkPa(PmP6ND-EV!;N@Pc*k@@NJT}};E<a9vW~0+_8XG;_LjJk!sE3W8bYm9gS=xXnbRk1kg~>YO@#EfbhWM`kJs%z5>5QED0X+S|U{~Vo
*0b)EDLrK(>-#?w8SVu&IRuycHK4nvrvA?ap}~7R7#XI$imo(;@$!(ZY7H@ZKgE^3(NZQ@z7n~wLRIVE->CY#k9<geYm*SIhgCmz@@qL+3BP^@LyRJugfX+r
#u}}HLt{<1wGigIP{`BopY&r%mt2G<<RXL4@M-!|qi)ST)rewi&aFU&!kuUEo656{2Biy9@wfCkby&wd*XBGr;2EK?z=Bk^mb2c!EgYpM!}cX7w4;~0_AzRS
K8z1%6x!6%9k{XbOzOy-jap!<Y)$kr*w)b=upcv!9F1Re&!`^SHkIoPrw`u3mPe^m?Q4z((kH`V?P}vJMI{#}9Y$Z0ahBDxG<yd;e$&!meDx;Ykmj1F*yvDP
+f(<;)Dvd^`OZ}iazKC1vUYN#GB8O4o<G?CcMO=b0>6B!THV!iGFEzeBK#~e^g*K{XmFQzjux@c_<cRC7-K00^=q@$(e0@Ls`Qc?j6`F5)6eu)#ssb+Gn*^$
-FNiMdHO#h`RiB?&hZ95+u2f;fiU=cS5@#Ri(V_|e|>=c=Q;1Fm~Heit*voQjMn10E9sXA%y<W8)`$Q2Gg!OP{=d)QC?5TKiJVb`J<rSM=L0km9hm9=+fqGU
mE(Nhk{44%;vCKx9m`^={0N^!&$V4;l+JNgrxJQp5ayZ)SLNe;Lu~D2Zq9Mt7DtVSF_({*csdf@$RgY9gV}0PgKn%hC_XwyemdyE&G`8F_l~BLVRpmB`N`aE
k{Dee3!QSQ)f?)7hdz4bQ^dAD#i94M<0mKB|GPEl5`6NE`A@*wrrmOM<1RYK%+}|AkH`Y+_8L9=VQB)hl?g42PA^Y}F+2L-TZ)%Vhg)i*6;sgZNu1xZ`tS?-
u#cQvAu8FJjB$mtf7_g#i#BAh=*b~>hu;vWll*_7x&QxMf;Kz4Og@?V(b8^uxifv5t3O_!)aVB}a6lwWdk5Lt(Sm+uj#l6ksXmcy@yO?MJ?-j?=Ch}!eJ$N?
z;($brN+`bcz6<YuSHZ(-8#cH^lDdfS&FLE0F8-`XSaNVj&c7A_gu{<A9uhXPICq$YP(vOk!(etx{h`grcd{Ay%=Pry|G<2Cz~#Zw+6?7f6E%R3Urm8tTijE
qlSDxEHnK}hD)8qrx5aJvd4~ElTEJAHcG|3A35PuxXJh}n)-UQPhaqa4iBkGK393jQwMH(N(R$hyuduesa40>+K)bTI_;>Z|8KBmcXf)h?S-cl*o03pPd&(=
FW`w7^hf2L<TNtb0=%V$|Fhx?m}i*fG925TzO9lUE+X${x#7>$ut_&d_6sx(ZMgRfUd!m$L;v@=J~=(}O*}i3^Y3#Vwa9PV@RY3heb{>R2krmMynZIDOpoa5
+5}5qnVq!cnebUW-J1qm)bzg|N6w{gDbR#B%*Gw`@%TQnCcd3MFWmczdch0FhLbDsgpAbl4s|o@Z4E(}x)gI&;2^o`Fbt2L{bbhObMMDw$3J;IrH0`$vxb!D
*rmR<CXfRn;g=?Xr(^I}4xUp3CVGD!ZKCeY;EY(+0+kS^t_w>{<9uhtW@h$ydK5^#N>~~TH&y$~e3F%Voq<W?!qU;vb$of=RHL-a$sK0&G_$!QzNH%6vr&CZ
(KnMf!jsux^L=pr_gJ>ZZ1w5QXY`oN@Raqv*u&$P`7se;6uhlA|EiH2W70cwe;TbvTP|=$)!_VQcYKOU=6Kc6Rt6X|acf(VbCK7UIU0m^$0)$M$(QM-x&M4{
=2HLbzt+FMYc?XkrO(Mc<=@En(A>EFT@88T>fSn|S{r#jUV4LE(jmlEc6#sGb)%i!cPhS~Ho#UrH2dKd|7V4$V<)4z30*B@F1Erx4_6yyAUAE<jK`3t!|<DT
%xi`!uFjDw!*Mo+8Zkp?s=tnl@sl@^9Sw#tn>}$gbvyINnVx~EYoM_|=D6yx!>C^m&X?~!qGuYw(sSUcEcEM4`sgBzavgrWsz5EM?tlNHr*iGdiA4ip9%kJ|
%g*~WYAWXrw~dEC50$rd299~#*3uaA#GDU~>Ty2*(N~+-;z6w~?&p7hf}?ZPvSJn(<}uf1E~2uAiD*Ub<F@A3GHM1x``;6j7%i!B7VTPt4rloP=g;GJvGpaU
tDW3y><Xi%?C%k0yJHn=NB1M+;Ti6d>DQQlpQ*|LbN_^~-tQ+L;^{ted@Ztayq&J{ma(*&%(<KV-JcwN0PpHPnR$Un{O=V%ivEpe7Bi6Th9>s3Gr&=dx@5}Y
ff_}|F1N_l4|@1maZmgDI!gYD+{~FopXh(jx2@cR=*>x<0$}@P@O19#w$j0%bxs-;`hwn+bM!qT{>?15BKJqCYE&8yYJ+~fV#dp$i_3qY3-s^<GTtrfzl7ON
hQ^&;?P?MEaT;vVjs9#I1|zZd<S_SV^rdV%n1vj@J`fKMkAB9Wzwm=J<b$c@;o-!#hOS2ke^C2NmIBFCS3cp5)NbQ5_=BvoguK`ehFhD(C>}E$HI}C~22Unq
{yAmT6RrF4%%@ps>+giNHlP)g7J8bqo4f_<t(#=2;conutT5C6zAZm@alP1!$WC|3H1v3W{QeyEtXsfQ#x0JvFmtb;lLc-X<$*bh)pB&ci_tqcBm6fQ1or!J
*;UJn&cDA6Rp*CKeYWv<=Jd&Kqrfqa%Azr?@Jt{5GKcS#n&)b4AJ~a|<Q!=$3NyEzJeQmN9tYizJ%h~L$<t|30~kM5GxVp5r6<Ao3%=9!tWj$J-$*Rw=-m=m
pZ)LKpK2)u{nQJe*v_n-jti$VuM2vR>%#lFhPvUm1Gm_^1}BdBO-;#moyg|XBjdNs{|L@>9(&JPjLeDe$2y01b|pKZ2L;L1F8$r-vQMwbTo>QK!ppe+7qW31
OFbf^DfRG%_<?FhHhf4=4NU6DMfXZo#hVjYy3Tpc^<d1oK7GAHmO!WcS#cB0F_hfpe;?91w0$O=RN}Hx9J0jrmee7!QCoU{9s2NxjNU1er6}mSMHc##)z*vv
a#>|Z8(`<DqsRr!*D}1-|F>wGMzeIHwm;)r`uW?@F!-lESuY>CVg;G%GyFV)efhJ;5Llzwch(!%C^tS>l=XKfXO_mhO2EMWzkPFvY!V&bI^lEGl)ip|-aYsK
z1XC#M(1_3c&wwdkD190mP*5xjp3Ya{`Vu|m)8$Cs=^uB%=j66WA=Fb+@j{S9c4@Ce@!4z!*jwkoNFj~x(f`Hfb4$`O?vZ(^T8kYqX}zZrv04N;0w0$($g>D
p-hF~D7dzIQM8AC4yI;3$U}yohms?YkH+IyJ8D#loLbmbadKQgw0{~po2`Sbo}air3|3+=8I}CH8#Zc}(^d$)aT`7?>;D`>kf)H3oB_<y4t=RamOl?m7DMwg
<99=;?e1l+VpO1SSyRz==x!=UV>yd+7nl?LE!gL2H2Tqr%(jsAZREK_VZ#fHjgD3!AL3&R=5of<IAb)cwn1Ou<G1AIyJXfZ@mw8;LC36xXJDS4Xw<jGmQFcv
K^hpSnJbTes(T(^9fsd0CqLphU8=(M1B^b^a#cB=(HAuQDK&5}xr)y7(~a=-HMOgoFv$cm;+Wc=a%U&Eqo*z4$ZDfq<>LE&(Y)zs(suasLl}NaZb*e*W+NZ0
gG0;Ub#1QNDhLnPBCqAmZ7DbRzkudk>*LetQS>u&ycb4%Mo;b`M~1M+9-PyJiH>S;{Ue#E&sI;vm*F$8U6+-PI+1zCqN&y3lY*b91>C=ieZGQ!Gm|;09Drq*
-@W4<y-bSFz>!aW1SxAz)`yogXy7X24FBJH#j~P1dW7x{MBn`E_BI?DyaH#o)~C<~XnsdW7dY=64UAgDf2lw7y$~`q+8=&8vjJPIAy1#^>}p#wOO5WJw`9ED
XnkNdbc4t3#gpH2Mn&S2|EcQ(II%nIpAQ{>%$^RHrN24<BprRaQqKR`Sxd30%?z^Fw3m(os-Tl(u^Y9G!Zm?E(7i|g_dcNaMPSF&=g1rz;ofhKs-JT8H=$7&
v)&0tu8;Oqh26Fs;b-XYXf&?-7_t~Td9I14b7aqvE73J(FWe+s7s>8%ms=YD%v1YQmOjD1Js-LXyn_B0G3u1TR@y`GDPG;IG+83dl_B?kAiK7LTW+Awqbyq`
vjr+T^M3`d>{@}n;wQIX__PK+91kBq=l++_!Zt9;A=or;4_D4EqnPLLVIE(P{2emiR<uHX9kz6TuKD+S>CxncCm$?r;``}N!I3{%FI>19#w|b&{Q#@QISn^5
b5m~llm<_G$P6xrYlg+LRGD)+`p{8?s-Aw~TgyA!T8l163Lt~fKRvz}1(V?$jHY)_`_%p_JcgcjA?p;J3Y#AxkI-uk;?N^0$RjY*$G1k!-=p1ld9Hmv6~|XH
S28-%&(VKvU2X0H_xI+0kBzb~cJzr}cu2M@S05&+XmswR|Med<mKx_6ia(Jr!!zeY=#Nq`S96%BtN(99!>qHJzfgYm4QB6o(WufN{O6w0%@VFoZ?*Liof*@d
EQ<b@>f(Pr(&%J#^7mEe-{&<hE`;q$z+0niy+m81kyD>ean%Ve_rC_8f?T|KfvaT9N~F}Dt`D^JDW_3FdThWZv=%Rafxg{ABiEq&S75%{U3^MRE`5Mby`tZ9
`+v6vU*5P)?&Zvqq_$Lkh^>|T=~;9xDjHb%X`sr&$$#OLb?9I*%hkvn@T*PFKK=h^O8u`L7i#9{=nYFF;i))emg>*Q#DPXV{O?)#My7`=$JIg8(Ub3FiMq^O
3HCcB6h`zp%8u4_TMqle<r6A<3Pm@Hz?;j8lV5*XDnY;AzHjuM8jOx?)E;k(O3fb(g<*Z@K3=g6eTd5}hT=i3sMFHNe$Gc*$RWAW<+`p>H1suYKm4f~dL6^n
M|7*XXKNZf@q)hg{|&)YcX^Eevm#~D<#4XXp>bpJo6=}o|NM@=;?2EwISPU!!jb3J)bo@Q4j;{#B!CyoTyu2h3%bB8mtc-g*LBo!D}9Pjyi7^nf+?=G@{~0*
efZd?4RBQWGM?_Y4^-_!j`EeWlpSwgj;7?LH+Ip-y~+HMnfrLZ$W0?`we|m<)>}p&*~jHiKBb`MN!mEt&%9p84@ZRBO5WX5mcK>?M!DLH7Ud#y-u3^@Rqmgu
sHHsc&mv~#`6Ffm{>WO-|G6<o`+|%jp?{ZO<ICtl894VG{WB7s|4GlRJwyLyW(Hxd4{&6)&92I}HM);)9hirPOm)?+30^psOcm-X>J?Y%OFLS%6uu!_^rPQa
z;mb9k!{Aa4>aI09<;3=Sv!@j=Sc&#8$XDP&o=e{4R>l69tQ7A-iaUR$-owwsC7c>ca<}I3Paw>z?_qT&f}STW4ZcCE^M;P(`C*p9ofUjd<Bqk?&4*2>E}Du
c>HXiPSEogVaz!V9SuRNPY=My&ielSjhU5&JS9qlo}mjfU~K>21o@KEQ=v5QEA0IQJxegp(HOEutYP$dOILYd(m3$R=!lNCrh+|dI7$?Rx1n{-V2~eV|4rnn
IYTThcmmhKaTR8vO|Y{6ZxBx;WAurR_o8Fz@Tmj*d(J%h$W0+|R3WnSRn}WQH+w|$Uy=<Y%%D!(w<y`@YDzM4ar7R)$oAaPQa?K{v2-;Nxox|nOZZ0<SY<Lg
l?}$;mB*IHnSG$9pAWfu$!r!zSN4*F*VJ(|5^kG~cJ*uTsu*59kbU%IUZ%&Vk9y!!+}lEr&XNcB3^7U!%huUPhUiHhXVUjw@J#f2CG1m=dksg+(z2e{)T--2
^r#*AX&bXf_S~AtR??fcZu(z`zfOOwgjxPa(mBV+wM9{QUCm6=rncSGww>BYZQD$3H?{55=BsU{w%w-2`)>P3e(yEO+&O2Tz1RBIWPsN%fnEEN*M7m?ANP~R
@T&M+Glcv)Zm^%8j)ckLdgUR5Hj0j>-r_pjoxh)H(Te%31^>m1?o~T-<7@WP_afPBFl$Wc=u0I(6=070F_$azqfyH&6}{xI^mt!!IJ-ah^@sC1$^K^7CXZ9o
d-UbxwPcoIj!MEYr^!~&@xA8wL>~57mn@fekx$ifkiXwh=T~s%SL%Te&1Rm5h59rz5Az8NhT+c@)_c^I^ShGARyQZII{tCr|IMpFv~4`P+;c4cgtu0ni$><R
H5+F3e6W?Co>)pR<_>WbfR65Ge&dl%4o-s8*1GRwLiVCY1B#Lvnc??e$hJk9XSB1x5auhJPovT9!;Q)30Y2@*v($pwkIWprwsh~ittoI-tJ}7spuy`ovt1z`
m2n^AMQg6vev0nCrvmr8H4`;)UsJ>WPX+oEeLL&&!USaEh)Iq*pzn7wkYUixu~pbR_4+~$CQY}b!hVYUhuq~pHjO7nB=zck2A|fm=bO2`656(v+qP=yr_|_C
-Xr+M1kNl8K26`2ndd01pH~U<vFAe6Es>+-jnU)VFckBC6ZU#XE-F^ar+F*=)TENF9c1>#&3uaE^{VM8@89>NOCAsI#V@Adi5JnN0`$?r!9LZ6ixZuN-BNp%
DK%P&m;Jz3<I?vX@#pdMWmp`KTA%~n;*p8TpAFi2bT_+C+wuGxmB}4s;-1v)Qaf7-$vP=n=NanVWsjq{yKRlbv#ta)S6A_A_S~<CN16Hg1Ny>&53BC=DufK!
Wq`llbG=RYYHRYsf&)G^B?FAd_rojt{<2Kf2)K@ONB|eUyk;rYLrZmA`?RvZS4CmmD=*Q5^d9X&j~~+46UeLX`@mOW#<KnPDIl*``-=E9oL<@tw=MkR(OUF4
ehHYqwfh_<M`NP+>v=lz*c=#x{MiwvJOBqqVlFGVuaSUHV+Y~&Xu|Bl^v8LxDlpUQ$(0i_pn>>v<9i;Z`s5=|c~yfPmYVC_$$%!VwN;GzcZM-HqKW4h!YP6O
p1X1Zzf1kws}Akpos3>3MME2`_WXUGTT!%a>Ik2v9Yf2>Y6&mllQUrw_qFB4$Z2@aepq(-QlECyzsvBw<@n=SeE%)pQzM>FlhK5h@WNxm{kyWQ`enVUcimP>
7-}|5keYQ?zz18whb`9FiqzO6&mpwt3w&G-pZVsK$<O|97FoNZGp+G%a!^**au<Kx>At_+Ok3+kPte0J@4D|d&syBaw<?mi$YHaZkWbfnRC<=BXf0rjF!nIW
*7#ib=_mK^ab#9}dUH&##u;Qb_H+u~`V2qkS?JTa1*|PM{G7y5DSYqh1kSo4%zpvRr7wSlqn$AI0D7<AR!1Ar*A#*9TwSjYEg;9k9`*3(NoZJ!+GM9bj^5)t
Df_}(WS5DyS5?RkFYt}5^(@tVWc~g7WcF}d4taksjJ1Nfs=malYUp|=&Sici_kD5DVZ6hApS??*QCI3bo19l5txv_=_f&}Dr>~q_A2M?$az#nzF9#a%qB1Om
_b-8YPK5d?lF9FPVQ;f-HH8;?p~Lq=Z3VEG<>ZLi2|a38-cLL5zC_fwBei-0|7V61v%G?-Q{cbt(Ev2XTo2RWV|n1-XTv!!*152QpPGevwH3zB)RI2tD?d5<
2^wIhwp9jAo5LELp#yny;E8z5ftHTyqN5wB?F>Ax3p((KzWc`YJI5e*a=!1-qiXQh%C3GI3ro~vMwT&i<6s|yzII=m>b}2-{|c|#(l2E?d9;{wDT9t)XogRt
F?T9@HIVbEgzlv8jJ~*!^K<<*WXa9=iDwrX!yrcubKe{A-}^rdI1Gcp;PshjHxEZ|X=^H)_6V+chc`|9Xz7&)ow@1LLHxDcFI(Yw?{;`7j0|(Pu16Q%(Kp=B
<I5fy%w^FF_&)QK08YHl+%Lzc&OW97@a0C<yOt~vdd{P7a9G2K|K1~ZJbC>dUbZ%^qqFFozq^0tp)Q^>XriM*@c$Eh$FqwyvA3q2V-#j=%nh&RlkMA5LlXu+
j`n>m>eF@fEEAb<)-du%XP724ze_eN%ARwhAAwQequjQZ(I>5vd;fl>!@3CfJuv8f=G{c=Uy!E)me>j%=v5rnVxpOeuER)ZZBSiDr#PEaWc9)5acVNaW%j=u
eT-6ooV^+DTJ4qpb4$n2vk$%fbPBHgMV2VZ`3Ati74U@FXYqMBsb?9FrZe}x{<bXqJq{VLBN--w{8%-sM@`-5Pf?d1{I^IfbdL;c)bJ=BniRtQHm-xV!MR7X
do`I%l9sQU%v9l~J~=S`%A$_Eus~$@b)w8g`~>7>^wZ4@mwu9M@bCoWq(#*G9V~gCnk9x4CM>j7FTPI+<9T%GuAh8lgC+G@cXFRvKE@-T)7$uaUwnD;8?SzF
&YQQA@7mKNaMA#B!XmuY;(oHg8NJb+_3rbT&~ooddYHM(i>GFIY3pZU_w}lN8V&0ekL;%jH+*Wxy4$w)Y8dlzBagqXA48KrdiCH49Ma3DezQHQM%E98A@g%?
b>Zu_3CS&U$UMyZ7_xk~)IJ4nBEvNC>BvN{`jCeklJmk2yMF_AUlU1Y=+4idIZE-!QMMKE9IWmBox4X%OL0znl{gtbi#NT#XsadlUV_HW9ptBN=znqaECbmr
#!b!=uN#H7uMD^JoBo@d4edW?t56P~?!kjkIj7xlrkRL-g3DGn;P)4ErpF!C!W-7mAF<d^%y+OA?3aeDp8_5W=G-Iha;}>#bQqpQ=jy|;O*7Hgx5;+-JW968
tDj_z818ewV4jVo$y)U0?pAnMHb1S&?!E_xr6g!&&Q*>Y;Y$}T+dBRMT^>jt#FyOnA~Irl<>&KLlo0oML--_fHGp1ejvwx&zEzq#YF5G4l~}ft!i2X+`*bzT
qrhWiu*i;9gnRY<A^9<yPswL_Rn~nE$rotBTw8q(`l;_yKb<2Ro~B;w>51u2$ur0Ov=q)B?|LG+E!|@B_&lEqmqLrkOY^4q)U6wQe9o)vWZb9J*L@w(fWden
+<OzPD!SRDw;QRE`+kSae|DI0=q0a$$t@eu&6w`z63p;u{RGY$K3YaC`h|Ek15Mk<92FuLSAb{z@U&$~(KhDy4-EA71#Ga~<#s<cuIAH~u|9omiRV$<6Vtpp
>2owPovn^=WYl{2h5KGGa8zg|kE(jS%1H)z3fHB}?5Au6nccd!ik9_LFgfh;ak6`PTNCD!zsL>?+xqm49vVp|5p4Y8fuk9{m@E3=8+)6?oVKJdyyU_!?Ee$<
c?~9-Lbhu$*sI6nt8iu|FTRtD+7&(JQJ+4x+Q7ykA@<+LK+~2ZW1AkeCj-3@Ucvk|g)b{+fz7F7DSRp51iVT%Sa{P<@!-b*IQA-hcb%-8fSR6x1wNU6D$5-G
XaSSnv6W*F-{ag`xQ}m7@@Us4df>CI4eWpRZa;;kcNEbO&Ah`5cJt`>fABYRa{<ka`^c-EuuknKwqn6Kp{;Fopl0(OpC-V`cQ!dn<$jJpWO6o|u#AlM{-C2>
WS0HS>Dg(1x&$Ltz+-<Nz+>>)OX$b|^5bGWDYj#)><4Oi&(U1;G~<3)qMD=f^q~71j+=Rzzq07~c<<lOCE3Nl2jgjB@cK7cbkIEbr@u!@Isf(N9E~QY22#5Q
?rX<~&=U`Bl|JoJBhKb2nwU1K`x%JjD&~3sY<MQCS1D)t>xKJz?N8K?{2T;FyvW4<GBP{x+r&d2%?pBwO51-QODvWUz2z*<Qp-Z_`}Fd?dSnaF16wO9II7*7
`K%91;RD~`uRq0o+Od^B4@S4iW<4Ug@6pKpNAamG8S7zFxUdd-$v(_F@Of02r=YEo=yz$jyjV7ux5@Mu;SaPX{~t?!c*XMj9^HZ^-2BrC4S9~9{WldR=6uq(
cT|u3I*Bu$F@V`WX(^CgG#h=3U>-y8xquDSit}!U-ko1+sUl|(kLw=lWohy;N5l8|X%J^y@R*;%@x4XxMK$*2{*A~#qfe3C_h}*bj+<)h9J8|lk0{^CtH?0(
pFsCHANT>eblF(W7;RYsM-HzIBMrq9T9RqDd-Q6Yt?M;7Z&;~L9x?*6{h$xN0M{1Hh&Pt@s5zOqC%I=mtg!Tm^Y=00DQI@6g@#x0%6rI9o=f;&8FC?7a<ep<
7;TCL^RBq&Qy07;{~Gw8HD3M#PvCtq(6poQ)xexyU4^#`ZnD+-s;v^tPuUcXqG!RwVVDD5nSXkqC7#_8ooLD$FHpb!%=!6m<azwkH{MnlXMb^rquunu&tLBI
^U#~m^c}zZb*`i7=yFLk`v_TY8yWFXe)n@>@C$1B3!c8oOzfmjp2i^aE%4I?u00Rd-C5kDzVJaLyko@}Tba<K-n%T7W*=RHJUUOF>p(9*gV#Lh=e(&tWoO>M
;FJA>$icf|{va|yQD)oyThtI{86T<UzL#QWKMh|(f1%%x@KN`1%u!jqdRp3j{V(U|jif#9`?Vy+6R4|!4(%t8MI&Rip_faek3-<WdbeyPF6`6KGalWie*J9s
HOFWnjQ_Z+PY+Asv-n>dSgpu^%=~CaJ+e9)22;gj9vWYDbPyezgieRr9=)N~hw;tQ^&PEy;itF5{j?fS-B^XaoVK(Xc6bPHY=3IY!&)D`bpKA{)iiYEYy<ji
yH^!qoi^~zJ%3n*oYR4vP=*>EB$MpHWBcQaCz!L%2RM_<UNyMLeqi@l%*E=w{(4*0Rs~q{_aalPVb!mk&sApVW?!FP;OEca$k_DYF0Q)(-wlC5*B10C1-Wh6
C|mbidDYN#^a|aHL$1HS-BvZY^70+>GmLyYyH6G2i$$=&f|2fPPi?)RZxfz$bYupZW1dGdEw5gZh5Kjr>J#<(Zu@J_L`$#nwK`)x3VQ5S`L>)ZJ+|L~FW{YI
WVe@iUA?b9<$p}Q^T1AREVYHDHj)>z;}c(C{4@T{3ryLU`*Yyz(#&bCSZIAM{*4yKg%=;Nzg&%AsP2CHk%QlbW2+Y@%k%ScaCNSV=>8b5^3u;!i`W`C6?P%l
=Pp40Wsk#NpqDV|9CAohn56M8v=+}AnaitkEBq8fmJNtaJ<+UT^l}oeIrfjAZZap?$%cJ$;!}8e@pkBMF<Z~bXLkmmK`?aQ!^}AAt6hW{Mc;Oepl<j?LBm#N
_i+Jc@grF>3VhM00{MC`dm^8%pcmZFtC_NoeYme(X7=XMk7vmYbNP7|@>-DrmagK#b-4YQ@AlvKCXCa78C=M9nMDW9S&-hRweIIM!wNs%!wokg>17$8F2c?3
=eL>k>+t)wN^!q|==<w<<j~k&)ne^Ig}o}2&ZEhEMUIY+;g@m9PB)kr_j8+4pqnwL`>AjrkB&DbpUtxL4i10P(|u1qG<1zmH#vjQLiEK*_#Unrz`Eleu#}Rl
xPd(;;cTm=`}h32EA+!;cy=b9a@_qK81jCq2Oe$p_vr3)M?LBDA4NDj&a+!3TU}tW`S?}8-mX`mQ}Fm^_AzA&vkzD9rUv`*&M5SFTl%3DnPUsuzKHX#@4l}C
*~oxNtSUYYd4U$SMF%JPbZ8;^wuKB*oqclqdlSjW2l+R8)gC{*lFCsx`Xv?h^X;c*u+uoM_Y=1I%+LEwgJYPt{pozlg&yYIZ7U7_xf|~+HrlKE^xrsib=gf@
ePM_fQ^^?}9eqd*(-iR6dd{lP9nOXPlbh^xrktOOhx@4l8KpKE?;e`e;;yYv4ztFb&O#^Zg>y~jrU*Is27SIMp-)~kqAxr=h41HpjjppFA3axYrKQMzJ|&vT
dSJh^O*|^l!=vu*=almQZP4%boNw18{`!U|^c>(mx0;?OU!5XjKV`<M7eiy+&psd*eQU&w@%stz_WI-_yC#{iA?M62|9Rtb99)4W`Ynek*h2^U`cxaQW_o>k
5Z_Oi%Q-5T8$CLTXZ+zDvM?v`=CY0+WghtNb2Z$@AU}D@0k3=tqUUq@p|t`2dR)X$pO~!{D?N&Vz81_6vvaPCne9UtyxOzS(nWfx4Sv(leVvs_p5WS1;MejQ
y(-1JilU42V8%0>$qeklyT#JLRkkYU^l5&8Pd%#H+BT9*g<sSh@AfV;1|ye#Y%9?)KdnQ%{Fs}`5pWH9*E+zX5ed8s$EV&#^Hb;_uPSt~Rjh!m)7@c2c+`PI
t0Z^yoceg?Ia<WtV_hIS<GXWV5BD{n>B!L4sBd}B@eH@?g|4kT{O@xBE@$`CLHaz593K(vQ_d`Yy5s&G&F9sVu`pChYD^F1BFiSjUkc%OGdQn~)VUP<4GwZt
q<myO=4?B+fEP-;kL7r@pr)<J9bn`$?&l(t%i5sVu$TK>m9^{G+b*<>^ZK~ZQ4m~|v=JH5WeeCU9NmkA7M9D-{L<fN;hNm{(2IPI_PDQ8`vqS-HC3dppN^pk
Uh;Q*X5gj!{2MZFXLvBG`~GHc9BqIp>*6^g2W}-_rJIL$)5|XhaSihH*e+z>lJ4JyZMB7M547@W8O&J&5BHLFXOc$($qQpYI{G=;QTI?wtH?pIUfD`r$x-|9
<k73-;(PQnIzF`te0zg>ZL#&3^Bz)`jECn$If(D0cT4E|-PA&G<<gk$XD#E&@Ko_1tPNH;Ukl%4Ejv?q^uYZLXjr}+St1oREsKUE#_uZT^jEywmU_a6)zPP(
Xrgz3PxZ+74)wW14w*;hsfpeWnu6CKx0M22_xic-D~|`kMHTzOa`53OIO#F9yRZlb*#=jQ!Pi55%7<<?BJ(9m5m_6U$qAMG(P~@MCfQmt-lKhZS<=e3w#0T{
tLoKq_kAJgn<<YxO8JhQg#P6$=2cQM*x8a?hwOXE->br<O|743>hvl2@VTWm)hzjcGgZEkrTQB!eTgu&sfMYBhb+~|=f1|=l9k(5l~$HAEQSN8nA+dN(vO~&
sx-58;IgGYbuD#yYsjy!sYJU?9eHdjRZL5HmYEv(#Z(vD)PaJg-c~ae6E=@u(NdEQmiBU%Whz+uZx$Q^<Hde$s-|rD^S!WHwvKdVuhUEw`f8|jNmF}wnQ9!x
(#|EOKC^}-OYFa|F&PuzlF<hbjbW+(Z$te8E#}o!hH3ObcT+2JTgvVaOKr21n4aFpde8MS6_LwS4ED5k1ZVz}>zA`st(K)yD@+X@YUyi`sfyPOwVZD0(@sN?
@{$=gnYy&i)JJ%CANTut47bl=YFuSY@h+OW{LECk>xO<ku~exx_qWGX|5pb5Vk&tvQ{Q0e=4;Krndj?jvIFan!<r>a1JLt?g-xwZXX_oc95)@Vi|f(H(Wdf~
4O?9|Wp1@J?yjZw>o~LY<Z#wpDvqi9#Vk$XI)Rr>CA({?H#!x}{r4+pO1(_2{9`H`jJY?z1y7qg)!bCa1g8A)jfefH4d1_W)YO9?oOe-6FY20F+|<%OKU4W8
SQ<h7ESYLa?Z3~qly5NmOb)A@Fg2j3soX=DOX_^<1!qJLB;pL}p0IRzk|i(u$av9E{d3gep{Y0gyh35-oeVfLovGUFwZ}_K;j74mv8Z7WuF;rvQp@;pEp3`-
C^qL&je6GzGgbATp}iSQ728Vo&(7M><C&a8-u0%|m9>=a9sP64l)cwfxqPNNd^L40qp9vqIE$$k>}Tsrn58<*!AW}N=|@B3w_9pepV}6sHfib2SEiyKG&Pc*
Jnl8s4!t{D)za#nmXdbiK6h9;#+grkU@EM$t$NH(YG!%|Ybcx;E#XYYOth8tt*OefEWJEnDwMuI%l9XYH`VE+seA7Gm*Y`8W11RD&+Xx?^3&g2$UcLUk`1ZT
$eGN=DNE~48d^2m)b0beR&&O=(5&BN*~iCBMSp3^!x=WuXepSrH|ET?Qme>q(OBx6Y^kk5!{|l4u61nIaM)B_>O0S4sZl*NY^0?e<eZX^Ox;;+$ir<~Ej86S
%+RFerrs|xG<~P3c&kjE$zW?3bxfDY(zE847L}!68(7-Tdbi9p)vJoBB~MJHq0fKhvb2m@Sx@KWXKe!#v&L{!gP6UvvGGy9zn~%i{a|PubqwIF`;k#!?cpr=
O3Ew-*5jPJ*y>L9`}N4u34W&(vlK?nqV%?vo0$ntVrwn+oWou^9;1HOOck7LsT*192z@>;DtVg>H*=AtPEFBz{#~pXGr`)6Gl!!&=Lg~3-vv`I(Xk3&*e~Dj
wVB({C!y!iOZu$ZJ43B%yPqLt=tD|VC(zAnqb()t#C?Vus>j*C?8iR7Gmp%F%hRTAq4{a)$!OI2)K5#D@0r^C0Ii5-D^GGu8_?Yft4-x8Vru?>te0Ff)1Ue?
o39p{O8SZU{cP$vI$HFbr4)HgC8pO0v;P?A|IMlN&Rj#qVABa%(T6cyhhCeQlleufir{DO&*4>M$smVWV|KS#-2RKDV$676)|!L-5sZGupm*A{hn?KdPiCuj
5lg%1_x-<2{bv7V(Vhbx4ZPRXuSJH^M|QNOudS_Qr%mi}UVK}1dz%WUm+~^NZ#er|WP}UMdTi$VCv$X?zUYe<<%jzRJhODPvZ2msPs9DDV&N@0y|%*Qn@Z`k
73-{}9qZt}NL+(C-o=^T=9+7mm7-fswdQxPqp5w_-&(GjnAyEdo!2E}oesS=&eZLOrXF$D0SnNgg7j5nOTPo~06$CW#u_i7$!OE)>82cJcoqJ4au#(zYN-MH
y`Rw5N6S_r`sOuya-|F$#oR7R&&*`9bY``sT)Aw`PKoDsU|+21B=^7jEI#_4pHru&mC)1qmVTjc2jHs&{Qp_@@RQnan!^mBEkll*`h*sl_?DHBb9`a_owbGS
4b?(JmbOMqI@zkgwN5M~`?h4y$1NC)J<&fUMwyCZSY$wS^o*$__-9paSCw<_7sHgn+>I@4=>g1fe}t*+%yNqC)DjIoUz=X058n^6R03{npT*K7dOz@jp%l!`
06gZ%dCrFUj)!iP;jD&Lq_@zLJoM-zw4ogy6PJHiU~Q9prXC+L6@+$<d5UJzZv`Hrfr;_*uFMp=HNbSVEe-58lb*B4=+6yJphtSsXDwl?fkWVh6_%#|Ftm(W
h{icDW6#gtp_{?vT-JPZxusdKMQ~qBQ8MGvRj9FByVr&e!gw!Y+WJ$~eXO5#k1_NDKl6hXbFt3f@9E>AXa@7Uu%oFOUzv$Vh6bVy3GuTP=w(ypATqj89$z?y
-(F!hx8#6r%bPmf8b7GzsDB+x%QK-d=^S}V(PP|aNE$qg{tZAQZ=)@18ag`C*Q1H_{x{Zh9gj;wZTb$hl%6_AB1g8_W+?dp__7B%j{F@PZYamkKBl%cf^}EG
dya8mN#~h5_!td@k-DX_m6ZN&&HgK*c_#*2YW;&+p+&uz+0A%BPHGZ84!48Xikh|-;Qjt^TLW}-{XP5(#!AcCccLGDq4|YjkMhH)*LzzY_Iri8R?a~WxxKpu
ZD;S1cUzju8UIJ`G`nRfGum_=HVKb~c2Uz>COU-=1Tc^DSbxgfw(KR`7vHOg&X1-yR)*MW>YguiTn;a71aHQq&*CSrm6_jJOHW@b;V7g68byCJg(EhjN5>y}
buB8r&-HH81Dj6R>I|QxME6EBQ-yYtzwy`JXXuB|^sv{`X;|Son)Hah=51(c8d~uHZrKSFT)biE9W~iM2|a~f9=BlqD{U<vX)7mt88E?C8~E=jIj+YJ{1<Oa
%G}kb&S8^bgQtczy`gT&$eFOk>BXj+Eim<E4ZXrF?l@>DD(mZ=mHvlIvY>hAnE#z+V1QR}D*iqXosI=xmW0#OaL!ZcpTTWm<#d*Odo3-&Z>MCjl?(04M=e9#
$NSK>yJ&AP^_vUFuB=KQFqii&Q|HmXQ_RXF)-jm5shWg+QG;>(-sW(;>kj(bihX28SL&hhoM8?4t~~ye^bH!67WNs7o}i0^VfiBLyJsG_32hu1o!={OX?`Tm
XgC_knWcoCVts(&sQrEF))2lZRKU_$dZ{2x8I0HWuVm`N23xnY+1iXgj=(32qQMPH!5OBhvSjE+^!#dAWWzj5S<&nC#knqP?L`ib(a+JRo2(CJJ6jn}VYUvV
D>?D-E+6s8G@K_I?MrBB6t!<y*rT?oOl2Yip513EBb-}gpP`SiW#$^To^s}~n2pa-$pLWeym9a<Y#Rry34}A!Ca{!^Gaj<g(lwZC4>QqqB4>kE+~WLm>^2mg
J!a!NcktUDc>Q#E=7~FRCGj3OE(~^gg<n<LOP1k!J;_8j_gP9%(1AzLV6-YJ{gKN(D|k8$S!W5}a~8dh!(1P^OqL{r{NX&Brbn01sGlQPGdi3EO<IViUWG;C
Hbd9)*s6)gkHF7DSa%O{T`p!On0nMbZR_#^`i2a)mmXTr8hhU0`mB2qI(P=}-bjBY|75Ga4=v?fU&5eW|5&<5pI$P^@_5k=djCBh`tvhv3hP(yZtKzoYC=wY
g?{8Z#Vj%7J^vUw3pZ7K%Ub<xjiU}D$pY)?n<K@TK{z-UUeqLze4T<!K~BtB)sbIY_zmrtfo`QC8@7ta+_B#niO`4)XbnAhBd4W9^vzAy^%YGk{+l{88wK&-
6Sk!}c-V(T)SELZhi>KTZz(rDm4{mFp?8LplQO@?Bk}I&Xl7daXx?FNL+ziTHLJ)1f@e>R$G70A+VuM-cz+}3vMqz5)gD_TBf&-ks7o2{7cFd6#qCovLml>d
#Mb;4d=J)qh90fM6HecSZyy^vfQ}#Jyu#q-0K9h+bAA(cxdh{+$8XZ09qE3OMW{^_&M#3%{DNz5BP-8vuM7A8WKJi9;OE??K3bN8+FR_c4R!kuFD(tLx1o-Q
*<%QE6F!`N;GAcp7e|@P^-UbjY=WK-wbczDoCA~Z#Y-HrOK*Cv3%oc9KG?%rH=#u*SjU`3wkDr(^zoLd5#tQq#wRYo6UU?DgJhtm+<*V%=mhr@sWm!HZ{{e$
&*xAp*s_XaD?KxLp84^h$2+2+wI%2;?ss#Tqm200MRIsM^!-3QQ`O+X1n6`3Zl->q+k@%ZCY_myLg*k|lbozE9JWcD#QOVMk7%}|!#8cktIj^)ulUT;&*zTz
kO|T?Wj^WIrObV5vcS>2Xe0i4uN_{vpMD~%Z}KPC^SkF^t4>_2z;{c3$iNHHrjXNya^U6ZSVQR`OMUR2wv))NXxL_Wv^~tQ?i5)pmZP2YM4cY&vAV5OgJ5QQ
Y`uHk|6t@4^eMFrAbYli2@h?CjWap=&izC|Yg2Y{6q|mip59Rr^sfxwP|4L!<{-%$OG7w=b=1qotE)D*brA-Cas{2*4r7szPH>+sw~^ssh`j;mA|4U5nV~yL
xeea*s}O85nw(A_{9%?>!yi$rdsF~T$w*J#hw}<CFV*qvF3jwsE~e^|!6wu9+3|=2oaa=0Du}*_mcyg*S;&Il*+&4ng;po!n&-I2;G*~-eQS|f+M(B3nZI20
#S-$wJD6$Ne)l;F9?fE|gB$+irBd+7ck*3@DX=EjhzaA=ufrF)J|<`4L+_`;j5FczK3ww~8XW}F<RJ$>#@}Y=wDkZFwmJVMu*gSxEHbwn0}ltn!Vlnfhpcnz
Dx5)`I-=oIsY_e@W)0q2cbED1J*@w@ul;~8pQFwD$n1B?1Q%Jyf8>|1%<Q3}4*YH@Lsmmg;EOzD?#k|aj8r49!5SxEqq+Ft=^x~~IB?G>_6Ub<p=Umm(?7tI
yJ5gF+iln$y}8O>Rv5a#JSIbfBiDx;V2`H!&e1le8gd_%4>1SS_6+CJmcIBM-PVP~wgS12jEzi9CP&_cVHd+<Yw3%8@b%up><=$%Lhnz;7kbhwbKyM)-B`j5
rXthyphjLae+b%a!(0WJ^$_y(JbJ9`DRKpR@*otwr++h{-Pz%ci{#&}<eFgCyMvl%CnJ|9&!i?VG$wzZMJqczGWB{kXK<aogbs9PChoxvuepzw<lbG^46R|`
m04$^-qbj?sRrm;B-U1*KKaeHZo>mLkC8p-gA(Xh!*=)s9GRC{JHXjQ;PpN6{u77M6?|;hU493Ke7}u-aevi=VdM?yb##wX=E95VwI=xcYlpl_Mte`rjWom3
J7%KgG%|$f0cPp!7hBak*xJQ?C!*JLWh4)xb!W)jujs`Se6Lj|ThHK)BqKaJ4_93v`y3zxeZUtk;CG?z(G<@2R&Fw8V^hUpxch<RxFwDfqAR6fq0;1*(rsW}
dS+*GSeiT^0mtOx%-+KuRk&tReqI3|YFL7E9p`8kxoa<dP$)lM9sw_8xAl{`YeHVz3un${j;4`W8__o_spJ0DhO*$Z^=re})b=zzRUhtHP|{X0bfyehyC2sH
h9UBB%{u+j<X7lC-ac_IY{JhLG8dhgpE0@7QD*B6dDVws>?6A;Bj2~?+)|QPKTU9S67A@Vmu^5aCq3bu;GDJee$keuQju*(!|dreZ=;r_uY9jFzL<(!UWs{o
OW)-|D^K9PU(v#Y)N<)Z^pBpI%~{PTXloO_*lvWQeX!<Mc;N+}{e#)7%Fn;TFn95`F=%f!xb#j*QxEaxmH1oro`#ykDYfzQLiqBmxZDP|?oi255B9l(Jq2Ba
@wiPnX7KJ8LjjzFc?50BN*1B7OT&>3nc?@f+>8t#;!C~p`g3INMdZN`znG(yXe4~n@Fz@5uT}M<|EO(4_T4!e=K{y3=L~;bBLAYT8_4DLn8iB$>@m5jEOW3D
e(!n7`1`t(>g35&PdF=BYJCXah(<Rfw=9GOTBA$h27cO?3{UTFgf%X6+vm((13alm2YdkismyHOC~oU5w~5XE!ctqBjZT(p1+%e_w#>!#`-T$p{StU?#Rx<B
($n)?H;~`aQyAwcXGtd7u^K(2kLLa~H6FfL4a<(<e5b!Rm5iLx<ASMfu8+U4)B;^d$Bf@`{Sub@gVrp7O-KJS6p1|H`@ngi^?vX~o7I;5VN-*A`DZF@joy6W
Yd9L;41MijI?4h&55(uY9mHqY`zVj4F65mi)G||H_x*qjO@RGo(f8?@{r_O#^<@57oL4URyu@f**I3iAd+-^4aiKBwWvwT<R+J&^mAToA*JgpEdyvh>d^5Fx
xw}d)$ANc7!&;+az;5)-`+c^uaPA{-8fyI&&V?HbGJ7e;*b3#m^0WVJtUH*0-@}8tagCm5>47u0hS}@^ZpcOtUd?AKQD^3#46%+LEX6FGW3MsY$6E8kq0Gut
c&JSoc#r>YTL@3)JaThZNtwUt_+;;Ih9<*atJzyd^6OBpznA^C#_wVc#BX7Ycre=5!}v6Qw(%YMSiw<AYSe&pZ5G{88S+gn7^KW2M@jIAZRk`4Uefxgqa~5x
STfl2gQmX2|E)N`63o#ivXF(=j)h(OaUTs~w=(QE0Xgg5N<-Pv`45pi8pWB9gDLy4|4htvl1_LzGkKc)-yI%aP2PCO|HsBlrUw1%!8T}a!^?(D`tuiO)SffR
jV4ChV{0y290X4$!+&m|SqGV;2(r#om@_TDyODm3@BWPl2COxK{_f74oMQjv_ayJxC-o_s*;1SUd=h{2$3s$5i;48Km-^pD=b~}W>zUhin=A#f&th{p7t5n@
Fnka9vz*c83*66;Im}!I)_^yRoMx*EXEB64{*`qE)r5t{aJ^5aGITTag<Mgmg-6rSxQbl!HNTgsBaGe?ZA81%kP}8z=XB(Z`{cbM)FX2;<_d=M!40A0pnL9f
uy&H$*i!^NRBJg}@RUq8i#f_fZf54|(w|>Avy*u6pw71Z@ZChrSp~FbB^kaptR7m2`9{C$Y(x+6=M(W^`YCu7{S*%Ol|E#tqx*Oo8FM~fnX<Mme;8!kb6d~R
whOHFP*Ua{pZSkodk-6Aa{q3I&nAFHZ{Vqyj&W|qsefBb5AliTchP}dcqi<d><Uc3)>J;`!Tn6+sc3UX`222E^aXEkg$8GWW3H0tcARInHj+>2?amH)iWx5l
Lmh(KQsi_$<IPlQGTkEbdw%xR8rHn>!O%f^EkC^36t-QBK2(55*TIcZ<DrG&^lw93pQ^(s==3Liq!?^h7_Dgbz|>MSura(niZ#ad|HsaWYV*6@U`cw!$848o
4&UHAPvFlzoOcL1y9X~`hL`Uwf@YEh8^KmT$Z{#EW%8SrQsYeq{rrJ7w5E2a`F+1<^yYl_dBf0Q*uh3iMomXsnd$cQN)2*ttjlC;vd^CyWNp?smO0J>cc+JQ
H^UwIsrPSka7i*zl39)lqKnt)?=;lnJ2eYsHZA7mE9_?Cott3QMDRy5_P?H<>VlUh-ivm^xp`8--mLfZP_9E?*ywXO98)3ozcYS>&XmPRQlZV=$>8TboWJ|t
9b~j`ocCyEGyPmkZ}Ij6oO1wtmMDxlW>%wJxAd~Et&-&2_UCOCA`?}EMINCK`<TuC`1_@<cpuDK89nrn-zNmQS>05DKIl?pTXoT(%JlzW*3v9Kd0-&-36IpF
-)As`fnG;<@Q(3!Z1p1V`S8`w^yGQ`JWuq0ecu}PISpf;ZHkUZHPtl=Jp&&f{%mL!EE_@3@4vv=QIAmg<`6U7g*i%y2WGy7x8d`h>4&$}b{8x@pPHs3yDW}k
t9vVS9FI&zwyebbOy~hK!Xww(x$m`!{^fQQK<-XSuLr>*kp^1&$xP*L$$Wn$XYGV3V8TKpnN|3CCws|H&JIBT6LaS0HrOh1&{ht3Kg|u88;$?90!_#U=Pb3g
1(w*0Zq&j@!}y)!aKm1>=w21h1m4bsj$C?T{`JAnWU=EL@r_)L9>dTBe;BI1nE7)*^NNf(8E<UG%#>sf@{|4gTy?XqsrL9=A7<f9c4`Vg)us=op_R8_pndM=
=An^25}NWSpXI=ZdvV*GksL*#NAHEW@4F2r$KgJQbH4O^LG*tEbKDc&>x|zGe`Dz02}g7L+j4Tcnn(_0-j~3L|K)~z(XS`ulbq!EcJx=W)8u}7re8rgy@{>J
?B@!%+gjaGUh=C0lhwz6HjFp4l3Ik*qj^~CwW0Vu`)KnH9>df6U%?|`nd)S~n&@yNW^2}OL*w&VN^y<(<9q$ls>^uhl9$XC`C%cwT!i|pzi+EQjJqD~y2sq+
OX_}B7HrF`U84^l;0HI+p-s$2XZ(91J<^2!sKd2_IlmToRU9(UTl_IgB2$}OHa<x&z9pBYvQ>|~I&m#Inf?!<CvQ@RSol~Z^tU4nw2huH+3VhH_z`>(GLagz
h6PyPY0h@QC+a!^{X;+3-~p@1Q$69W>G*W)jkbcR&x^Fo5?*87=4bazRm|s6d(N;lduV<d?mLEO;u8bWNI!Hu1v>nS@5h8;ufaoW;HdBTXu6bWK5Y7owQa)V
_tQfondJ)T?w1p`8Z`B&;B7R6tTBZ(2g6QdVcib+<(Z47T6Qv(mbvPkpZOzGjNv+yV1Nhkm~ox{dyI$9Mc?R)#MJR2TDcQG|AQy*!2jC!bQD5u7O;=Y=y3>Z
EXJBbYU0Om%xH8dCmOKzHEhZJoq`G4($o8x?^R=|IcLzD`6~ejeBVOd$Z&hec@eN$NBSi1IoOb_)(EX!+k*LH_I@9*w0(i2CbKyU_IbMtoW;C9;A`4^kG^px
(_pH?%WP%k+=HoK^m~TJz-2eC!7|KjPjtKh8RH0kJCl6Wi~HH02oHlD+Tj}|{cUYbVQDg2vy%R(M^2xQR&0ak_u*IJ<h)XFPb2i|^lE&VGmOKvp2JQtsGZ+f
M=u*0%7zxqp)Td=&jPVcP1)_}ejig~$&(j-mWFa(1(>HQ{7x^lyD6H{oxP@?0FT0C3Aa-7$;>@9$ct`YqmSA#pAMRu8lIUo1kNTq1i;g;2G|Ox=WEilqw$I*
FnRPfrcxiWwFh=Ajix+6BMUQ&-Pq^DVwNIvtzUTf1lL>HUp`pu6W(?nR?D3F-{aP4V$z#%abtYG5&3L2x^;v(I(o!bWBl<eetb5NGh0Re&SU@m8+M*8wwgSp
W+kaN=ah>)KZmoZJpwHrPha!Br)YQ+db|Z*{WXrMlPMj}fj&W}(%&`|fmUCFWp+@HL<P_-d|@U0b{Jh;$$CHFMLFTE)u#J?I<|^auZWt4HsNP=;DV26%sl)y
93J@(UXBh=FNI&Tk=4$8v$cwzJjHp=NkXrX=@PoH7s6BG(@*)_=M1d0)tMeyO6FVwCvW6;myk`a!gt&8$DDXv=w$v|hAceF(ufRrE;HzZkAASuH=I{Bw04fj
sQ6+#`Y8*0jXldy0eEz)<ET(wGCMl(3eP^wOmAHVH{(khVCpE$-<>QMmHhV^-8Wz2aVOvjd@<0Vr$$;D@Q@703}^jK{=u`ZKVzoQw+?9j5_sn=9D3~`KU;*3
%(itZknHr(&1x_eeeOf6LWje%^I+snw$?Mx=}s6r5@BgDoK!ary~13$tW*P!4$Exo*dX`w2&fa<9-sTJv)I<rn2xr>OAR7B8c3be!<N(Vv{cOeNY=5D{Q4HI
&4UKrA|Ku+H+)3r5BfWrjsC=VPCkGaZqlp1N~R)Jfem4l1g&f}t54<`!#T6(23)Hbo{_6MT$hj@LJPV%wsNzU#q`WaxOzQ48-rZ^GXvVetahefkK++LsddJ3
wpP%$Gc%gnhK4<NpTk2BXZ?(BZzT)iQTcYFuQ^O5k7w#Oo)FZ@(Kq%{DAdt3STZI$S!NwsbUFNU&`@c(NH6GLwCD+15bzd;=Gw!$I+{V9R>9>)b5rHWMF}U`
DnM`TgGcK#PgBqydoA9~dRvgUYch|~E3#HtFb8Y8gAPUG=Z(o7`?*cuWrkk!^ZoF8^R#Faymn?VI-idFn@65POWI84+}zK>f_Yy3F_a6h{zfmoJZmaO4ND%h
^(tE7|H4pY>NSH*d5rArUzPlczn><vUm=@zUqGJP$C|!VAM|1X8lNTv-;PUfE})NgIl9%Jy0hlYWXTa|Tz2w&J(&Hh`*$%9*|~(vA(q~e+j4!T#|#)2Uu}HV
R$Tb$$PbtRJ$jkdkx6|{H^LLiR2@4z68$=}ys3FGtFIw_ddkrpW;-uBu@h!$h>yI$Te{vxC(x~1@J`nVzL@3Ne)K-f(iR=N!F+e17jqsnv=vTHSQmcgzXzF(
1Mtvqw6zD>>@NNFo_hJXUZ#b%2BF0_^V)bfJ%_&5rXLNMX$JirL9g$FQ3MySq4(0*juz2}KhW)@%;*TtB}IQ`)zwfuJq7FOi<h4x|DR`Oyv$T(_{Tug;&Pog
<hC*C;8ys5<9l1v>A&gK9DRWGBcZuTxW8iLnhNCLG_e0=wBkA}&>io8z$_hwH8NbZm6pB>^4LmH89k&IJJm4t7=FKJlhc{Okae~apEQ)X9k-oBZYOJ;t4Th9
rMlzW&6%s|*WKr(P`jvxV$i=w@sk*^W=nETb+}<JdX_f}Y(I+`rxzn&*&q9D%}eY4eck!{c+3wx{VMf5fWAbhm+GeG8gNi`w7g4paxgR5)#K<e{vQwTJC2rq
fHS|t>uvC^0QhvyA9@Cjn6=kdHvHl){gR1#W^3RmH(Jt{b#~q9K9|7KYkFPuQmZiPO{QxACuHXTTXL?mV2u-SO-0tVhkgoyLF=G_>B#h1>G^Hsmi!m#CDyeb
&#KDzJCOl;lH=y1ky)}kS`3%mfjP52H>7xu>XXTyrZ?4p9ezS~+siqPMZYS-<{i=g(q8xP(YDHRPLVi+!)QzBVCE{`KfNA-KCf8G_sNgd(2l#@_iH$7<4L@7
HJr};S7j{*x}TA(QW?)0i0AfW&P%~C%b1m#maTDc$d*SQB@`ZkFD3d-j&0#+#|BHIxlW;|tSh&vdMC&b^mMX6uy%y|I1c(#!q&ELtO;#AOTBDrbmXH~vo_#o
_;8X6j#9yhf6_5qWW5#K?it!}te~R@c+WMwF&7N6iR%=K%-ZUC)Q0=rc9-9S<ub!>ZPBAN_<s7)rt0E_W!!ZJpt0y~fBGXC`WyrH>Ym<KIoSW=J2Zlfn2Ek_
O#hxZ#yODdr!Tj4e>1a#4s73KY6$mHggMJhZ4#492I9eUV2$Gm@KI)E2wcAbzbe$5?^CNo^i7QVwj$j!RK<NB5P4?-taO#E`xZ|=L!Xzz+vdE&L+Pnv<P9eX
UuMk-w~=R<>w4^M>rz9t;Fp5kEsY8w$HBzKnZ0-HDKc6U^x6H}87xRoXQLmQvY)+hS`eNU7Vz)yQZwkk$uLaQ-OR;DbRJLq)*f%C*S{o#=Nh=r(|~v3s9%p@
+r{|YWv*R~Jcf@yU1%r?{XUj;K65|Mo&24j+t#IrGM453&f1DY?rh${<v=vFHCeKPt&{9=%x`9JJei(aHi1J^u-=Jin!XttfyNa^KQh+i{_w6!WUGz6m`gMx
9@(Z7`#%PMmLPY;WKEx$k7F}zwWAgtC*kdQWfQn)H5t89xS{xa4UNS=I&dx(sPPQeH=3L@l#K8kjco+4AEvg+v(Z!N_89kh;Kv*lVXgwu;ZLy~Eya7r7eddd
M-4J{g2Zq$eKnk39`ex9g>7i~8N7!%s0Z70Wp2MR_r<8^;4<!KpTa0`Uj41M(!=l%GuoPgeqASzKaGyhcQfQ+uEN~E_rUYt$-PtP?Lp|Df#0>*Z0Iw4EedCj
MnC2-t0rFdjkDNUmE05$ZK96u^L(H8qhC1tw$y(i^RNJ3i;Yi5>5mVOa%7>c(fl0EN7t(J{e@E;?S1x7Pj-^ET2t@h<e;e3cr<-o8-6dC7jOJzt0H;wLVV^P
&ff9T*18LZp5AwKYzKQHe>I|a7vfLVO2T2xQG-W@zAiC!iT+);-qIrK(UqR8O-{Kvg1o#6U&Bk^#~{DJAwK5t*a0}L2{|3_$_gvFj~yI^lMb<lI*F)315=SX
>j`M;PWo{Vx=^CAts|U!SJ?Ik*X@Ll?4utqGVk4@xbF|;C^=m6__3+;OPP&rhK8879^-{Ij~Mcz|He`H8?W|<fhuKkKi3uxgWKQX=WpPx6ZlLO=Bz#b^bDQ7
igrz;ANw&+c20T;4c<z=E6LpCi!gKoFG-6(RpqSTxR2ejmQ*XrWMs9XE}Oz1(b49rIsVOJJM`cMyfWsfp>}v|FK!zfKB&%FMo^p7oMT`k>V+nxVQrnrFgM9v
otikx5zSFuX5bT=wY!p`1LTX<oKw%=tOwssNZ+rbR!98N17<!O^A?qL#HZe`Vf@|v|7d#mE@#)ioujgS;aqxT58hDcB|eSb1(v2S(B#Kt>LpEV6><MokAFR3
9e?~_z^&v={3)3FxzF`~H4IH+mMpkn6xzD~8hK_cwSw_-qr1K7v*l>yFc_iGAw%ck?Fh8AH+i%-^$0FxYA3TEO#k~acUxkkU7@x@V6!v54dsV-Pr&f8-Wb|;
-q12Uw0j+HOTD^~oyIrtXpf2aFxNHr!lTro>{K+sef%DuZ3_D&XNDKWb02Rt6rPDbCTraxf1YRmaj9Q-biWESc)t{Wz<o{3=BV2Nn6o+g^cnNP+WuQ<D0f;%
{a~v8ux)*Jrp_1|=RS|+3w#J?M~0nG4zsn$rcN#KJG8}pKHv^&6G0!p?L@C~uBDrjuQ;1y@amryww6=xGw9-_v}A3vPYTX|Jo`A#ZPJq6i<8S|;>k(So*+DC
{9=#B(yKT5z5MX@yX}T1FErH*MtO&4w~q=d!8h&6_#ffLHv`FHoQJgsE+;D;hY`l7ar7U$k~xz5*sP^#?sMBX|IS%09c)R~!zV^hgca7>>PR+D11I}9{~@d+
3}(4QhH{z8eSS(v7d!}VOHzv5NnRO@Mr0)~H%@{#+@$}Ckq?Z2e>aFv{|1*}?=W0na_VV(-#?PA9e7E6=4C8rJSsNX0v%t8hsLH4N77%Xn4erQ-GQaH%HS)V
sQdepwr0U0&zYIZYnj1=_%uD374{E@X>3?+9rK=Onfus^sbrjS7WyFJNRN^;g9*^ynlWtshhKhWUV5MdWj>fX3)3YeV-BV7qmw6MMq@66$&p{kTyT1Qa^o`m
dKmQxzHe%u`}j^#TYX@bCvaCzIB0ziu1Wq1gT+36U<R0(y5yF~c*cs^?q{x8$}@!?##0`&bu<ot$Xe0SGxUFIkfZ1Ba|+S8{bbVJcuEx*WP3hlf%<MI$K{3x
+R~R3`@q6zT<}6iyIE^XX2FYJ9dVz>egj^*WGiPEkFq{6m?2o0oE0Muti0Y(KDg;E9`|uRei+CZbKbw0t;5u0BmGqfwyT%&-*X*@!o-8>($ilI4Wr+8ry?8m
AhUHf)iMj7{mIbwEaYJBBO80(Ll4d<g8tzN?q{^u{AKIPMtXCNsnY0kkB;<R4Q33#8j5DWfSVK2a}(&ljP&ZxaWLU>I2KP`oecJXtB#Q+XW%P$(3i__Q84|R
bf>LH+-Gt0Klr$zbe!oCe(y&I`|o>av<@}YlnmxUa~?8JkMh8J%t<G7a%9DSc`rZr)vY^gfLR(BW!;->_2)e9&Vx<R_bi-I8FK67L->1VZga=bFRoR$IP+Nm
9@t^4FnszF&Nv&z*08CzCX-EGz@ll%WviLN%A9>CX8Qdo@)V2_PG*VE&l-?D?~Jk(5Nc^Ud>+8{;xRiGJ@eqQtzT$;9T+HoU-DK$TS@6nfBLKpIv9=FZNoag
zOs~pTK01vQy?RTl2gC#r3aazUTE8o0<a1USAaZGj(nIasiPTa!OXUNpYOdPn;pw#t7ue5iQue1WRLOq^FY@Ba+Iw^Xn+6m%=2kO2ECXSU46{j8^d0ASZiC(
sQpRmv)cIkH_CNz{|<U7i~G06oM;|AyqBKI8r@bEX620O=nXTM0*(m`vh|x@{r${TAM)`6G`MGZM*|ANzj$pQ=BqV1Ae^2q6bz3X`S*9{{`B>h;%NFzTiNO7
Y(1%u`&b$5v9L6Go9_*Si~2t0KGFYGoO^UKOv`tsws4)W%H-61ww}V^DfcrQSK+*ih6=)?m%Pl&I_8wMUQ1%C+<x}rBU@3^^BK?sIQj$`AQ?aJKZc$nQ_n{;
^KgG*P0<b5ui9KZf`89IhX#x?v>zr|>OQaeg)I}EtUzyn;(Y2+yQR}%yp@iwN1(m<qL{hTaQ;hbm>1UR%A6G>V-#U-%A*+@$xvfp#1`y7=!c_CXxE=0I5ahS
=udCKTD8%c0rd1iG;36IG=e#tL_P{IsWrKA1?zg&3x8r=@A2>tWU?feES*ND4xoc`+~>kawN(vXork6b^8175!r2!%7xLr|?*9ro;39pPj-LBQzKDgVCP{|g
Fvla|`y^;mD16zZimmr#gEt%T;|ZpIK5$<<%I%oJZDf4+wJbw9=UebVbNVPQ+}D@f+29Uyz17hobhtCzlm|V$0Z+Tn@4FrB=rNwZ1P>{MmXzmQf5G^(;m?em
(`A>d%5vRfwwAhoqr~58HgRA3jh{YuKhuzNLGvCA<vuIJKJU@=e2&8K?{L0;u;)_DbSjuMayfd8St-c1N6~xk`&JEJVrV2@e({%~KxXSIdw5mZ)YZexq>ZMd
SHGF-HNj|$?WhOmF^xG|0MDOhEeYu7=ZDGvtk3<N?S0HiX?*@G`z#69c6@>_^1Ut0!=_=d$7J@1UL9&f-4fy(%zFs4pV-y3Cos!Je38DN6&GGTZmR)0dUTFQ
p;>K>-o*@XMnl+lJI>phN?)Nb6&5hl%=$Srq3ct(<}Q0O+jv(y`ujsi&IkVJPR3b^&mW%+Pg46^>1;XpL)|=ZH2j~1T9ym2^_G0UtvY@^3*Ux&0@1qfWU%#L
sdp}Pe&D}(_K)Xki=px4iOOW?=$zAx9q7pp7@c$9-qX@Tysa>P@&xT#?7o%`U0H!gJjJ)4l3TJ}vE`!&Kb>&YAOl>x+EJMW^a?&7AI(fp)_HlFdQafo%8{dT
b4JWx^TK4^-G;t}a~*WxDa?3jkD-R}QbOjr@(;Kioytd6NYD9RgFR;dvJ_68_QTnIsbLc`Wp#A0)ou2`+LvT@bdxjtN|t$7#?kq0^bc9{VM=ld+P#9l-vmn*
x@PDqInKFG_9LsFW^WbAJMH_qvrEsyf_q?`yC2EBap~1!@E{tn6`oy>{vTyVOOmM?Qk(a9Q5Q6)CUq|7pdH;|JoN82j8K}a?uU<EM}M=D^|r$ryI$ZCcyD&J
<|`WTgT8+>$X4^dj(T-t@8qp%)F>0@o@0Wg>XXn$IHpfz^pY75XYL=+Gm&A1_t|U(kYDTL(;?H{*&(CPF}0Zc+=LgVf6UtNl6%pUo}C<>%k5}+K}SW&u2s>N
8Dxjc@RFGpJ|rVlD(omDzB9huzrISd(b2W@j>>aBNto*zXnF!zYRMAxyAJb=CMV#!CbM!M7Fq}wpO|IoTrPB(-o8s7jR$MqCdVH6P7mPYDg8{vifrow>&%+O
(oJ--)P4AX-U=nhq`znDGCb~y2E(AUv!<a1=xPqQK9t@)>EPw)OC@S?gx;t=+|_0HiCi*}%ye{%p?7e?S=cw*eR>rx+J>jUgxk)+Mo;mVeHF+_9z2mubsf#x
ixzaL2(#}&!#0tf@$o;LVM{!&NDVS4+P0Q?4-a!+8;@?$JMMFt)1e)w(U$jc*Gblw6K!5w7<R_f7FV}a1J8fS_cpGvm4-Z1j%>R-mZ?GH{3v;C<)KD<smUq&
<2Uy;N$%g!&<*AzFpa6@<lX8UIOj!Z0rQfZnv5lv9AP$_3}qhStMTsNy?(-5E)Qph!RdowdaV$7FNtC6?kl_peeMjCCWdwXgJ;Kc-A_fWzwduLnf&|+ZCZdP
jG<;3+*)y7`{}KsT-(b$p2G(_qe*cOlW!hVcQnj>Eu?=s821)u49~CUD+3(9hwPQaeZ1zitwu26Ch9kGAGwR!dkm8=N$BVb+7SWAjD!uU*CF?k3%--FH*v1z
|AU|A!WMlD^&*SRAyf3gcTeI+x4C^Ae0twBzNk|#&bc7o`jxB|!1~s}qYm}#00%50zs|*ro6xuEchj@?3>Cp=yQ3owa>4`DEM%ymJjuwOoM~ImYpMHu9d!2?
^Oz(K`$K>7(_=5mc9+@17;<y0S?1r*EvbWFZlw?ElH-rC{+zJ$N4%*!=XCcBxhkRiUft9sqoa=R4E6hDX$d`EjBIoT4jo*DIql}CcX3C*I+InI_YUpxRQg~K
*>DZ{;2^v-)qPI|vcOt=a6P^0>A=k5%juTV+i~$#W@AV<azkHy?<d?reIjw+O|O!};m|Csts3)jgWf((p82rL(4PEo1^FfP3iDdneLgul`y0lFi)%J?6e%P5
0<X`?%zS{ka^jt*;D@&K%g#-Pa^!{OE7{5dr$=Ibj79VbbKvRgzE0HE<2m#yIcLBx^5}6(vq!^?_|i8x>k0eX)!5b<{O5ft_q8s}ay>&^>Cf8uMO=6^6M1P5
8dwGHj>-(JLu2FN?>*edmpPmHtg}ZA_cP?sRN3m$*P{*eLI?P%B3?AU2erRtsUrFHG`<-0(9jQRe~h)%u5N2JdiM<7^kZiB-TwESjSetdX8PkZUw1d-lQ7Rc
*4P7Y{)N_8=Xb)2*s1|@PK3phqT&19$8G83Da=BEn*+w+w`A>hR}9@^jye~!R2~hwT*^{Wcyb=IaEP;P>&`ve^M$!ClL`*!%nO|6TJYE$7{Mfeyhi6jPO^9M
d@5LG3E6#o5%vIgRy>O)#ez-O(Wh|B!*E*}hZyRQpFScRR;O<ZlO4Om#4lmZr|8XN{3}Ok>d73YrI*vg4=eFy_i^;hj;%}Z%`2~|Wq9};v|}9kr$kEj!`zL6
ql8Z;X10s;HWf;yYfi6bYHuiXHO#TW)Sk1f@j6)+Pd$YGm8g$auBPws(L3zn6Z?J((|)aC>gESSU0}FxevZmbgk$K<#`NPeeC-9gvmgat4Y%)Z&3VBd`(T0I
%ylBN&TBMn3cghaZg0wU3!z6XO448WOf52TAbUMTFYKl7)xlJYH+U4cjoX&|g+6>nW9pOb%adE@UNM#Ug{h)tn8&5IGQdp_$W%L-wU%U_wq%UTXzn9?rw{e3
Ll(-o%Fq?`H6fnYzlulu>5WHtsr&id&0&i-bKK`~l9k}C+s!PsX-fVj!(D(e%ArdMR+CFp*xH3pWQE)Mqk%6DxzBU3Ri11%3V!VSz}7VwD<89wf;0FG#}%gD
6*%)$tbO2m&JA5iz`Ug9Oy{EMVb|RED51aT@tfqdjCjMBALifZg;(ROW5M2u$#=I`p|2J`8i<CGt;5j&{xH}^e&+cK4;|(A(S&{c-hB4i<UJZqjtzpz24--d
2LM~674N9$Z|=VkUOj{B2cfe)(4>TJhCvr*GDG2mEaig{t1{d3b25wc-VFL8IeDxPp6I@&dpcTn2F5-eAMYDys3!B%o@||}k*QUj`!KvHFFzZOX6F23sv3Fu
BE2Czs|UPuj%!|I|DDK}8R_fRX)V>g?<gG}vJY=4gNHR?{ncLDf3wo4<#;`_`GV{BiHZK<>j&uR5v+gpdqcUd8tRB|O=f;p@ZVtSd;>0<RK(FAv>=?Cu9yM0
wL*)?$3d`JX}rV^#k*j~T=cB_n&Gtc-k1L@jgEjnHXHIMBbMUquaUb#w~&eG;bySX)D!d%IV}oWaV83V_12Kkg$G$-6neiJT+$dXTFN@yzgb*@&l91=VdzTL
S}+D{AB*n~peD88)-iBfpQ>IJBilr6Wh(;RN`UsXCFAX&FZT?#v>%^K%DkOx3M0{nanb1>o#~muj=JN+`QW<zw=MN{pC?oj7R1}uakf2nqCY1LjbPn%sr3l_
VGCzncC4vZth4`VLu31q(YK@D*U1mu@6jgA1NkZk_g|?J+46>=&CF^8&SBGUIC2{70?Vgm7GtvCWMq+%uyI2eJ`Ve=lGs#l_wmVZmI}7RqtN@Z=v^axv>WqQ
70vk6(9(zU<Qq8r(I;CU=;3H&yj3Cp*ykdiGoIRi!n<SOZI?G#dd~g%ldmSxQ;}ed5N6=&e~$Xn55J3;>czY}Y4KrLe<<AVp=YAfALY=%{PbrMW}wdzLu=NW
dcm1SW@h4&Ehm2Z_nglIXz#3*upa;4;0bIr-q3Dlr%3}x$%|WBKrXF_*EB>UwllX^_}vide3=~Sf!X%J8eiPkW<>Ys1ADE;yv<_0H=~m4$)M>kkjr9{HOag2
#yNULKP=`eg!3<q29D<T5285g9~BO8_0fGl1N5yZS!O$H3dVOPpl{vyS)}Nej^n3GQ^6raO}$O&=rz63nwn%MpM1viTA8+Hkgxl3I};u2#o7P7U}*4Y7?AAH
iSs{-23CkfRwi>L<g8lsbkvCZtWnER!Mlc<u>Nn${{1Z?16mhIR_g|n?ptcA09mw-n=xUN4D|XsgS@xZmbx%+iw!-yfERHV20gUvmizi%`~i+H4L6-3_a5i$
a}MFUF#h-qZr&to;?Z@fTbEt*$|g&-)>zt#<~%3Y-Gm|DvF4~5$s>3~^SYJ_uYwPm|LUwcknG!VAlaUtOoi^Ar5BTs1>eJmjp5Ndb8H3S|CeBbPn<=EWAJ1O
OY!NGgyfpX_`uYzXc{_l(EYm$XFRt*^|=Udbam8;Iy&^Y4TD6==4e7?Gy^^=?&{iDL+6;?RtGJ;BKrpM??(91efD$#rfYy!REfmg;}O>vn>s)*eL+Ktbz_Fn
+smu|{Vn|%a}ko=(27fj);)r;$$<r`*!lvW?k4m6a39;o6MrN^YnYb-tgjJ%Uw(l3_c=3H7oxMT@Ws~TMYL}=*Z$MoWnn|N;a>MO19@P|#>~ZbIQcMK9l?yv
qBpkk`<>9GK{M$kxGfz$)-bL6I!#lPxm|3yYzumn4u0ywY-}gXyN`bj?*l({f?r24*JxGt&-5TZGXf6%jplwp-+z(iceyoZ7T#4u7c5)x51=avy{bwN$Hniz
&m(i;Z7a}->wVxa*rEPN7$1gS3q$r|7N5~?C1#Vy@tCXMxjpNhQji&gyOOidL@@AMepZ*<_Xwta3*VkaXOBIkZiC@2>TRJl)#>LFL*4hNp&saC#CBUYde`7J
{tWlmI1Yp0g&Akq8hzMN%6E>I!m|sh;XpFVTJreFUY0EUwssEI(As@3FnTa4bB+c-&PUFNEn~9Z%H029JZCyH*Pgm=;`hppBQG9xw1vD}03WYRO}dh4_P~Ly
@QiY3+NpA;+LL`oF<WWjgEs|CrDnzk;AcPR$z3P#`(8Gz2IG~XcIat;wEa&!M>m+kKx(lae%nWFVwZ8B%gZc~`G!%aV~K3Nz)LHUhq}P3zhSeIXixy>6cRyw
snKyfVPJgpCpTFReqBT+cmivVp&yph!;ia?&tS0x=WXpX91TZnd~pA8=5QLC^dEk<7;l+Rouk3qxyerhV3RG~;i~42vXTuOQcL5rrGPEA0?7so;LoY(@kTT%
H+lXO_wyqwEJC)9(d6IjdfLMu9~;6V@M&SPN0zki>(<c@IJF+N>jc|`RzL&D3u(FUhIsRL)|?G~*+}hLa;?bB#noW^3_T4VPMztyFRLAOfIX5k2chuwfcB2^
J~wpunyp04%2)P#2%RsEwnu|2FQJi#@lg*mJ&W^SnTa{YQ!b%d+t$Imc*sloH!AggIGT0Ba50#vinUGk^Vk}~oQ%UmR=V#4MeVw{??nXrecf#;ZP9-@GIAvP
f}TGgh-PndKkJC>MV+Ri7xB=Z_vp)N^e#yPTemptS^UmtwERFNyaU#8pMMiZCQ1o+wc+O#>F);kYEBrWGy0MeR>){rT0`at$1_8jvmDg(GqXFUr>SPlSoyiO
Vz9?+fwn%@W1r;IQz;DnX8zsRr(MrXPf@oOa88v%wl<@;wb0)oo5=`pV8jJHmYJ?y&epVwraIEQA&IHc5A+94E=Y~rltu69qs=gJD?H;q``?_|)+U%I0L_j^
-__)7PZVW8?Q9)IE2hpT3)JJx+2d-~9C(gBp>6fx?soL=Aih6>bFWP;zMx(6;p`05{W-lhgZ!48Jn$NAPDa*$OwFFfa1?`{JI-xeQj0h6_yEp++CfKQ%<!PR
Fdci^O<f8f#qY_hG2c6SOMT9Nz`w_Ee$4qm{4z7=cma*;k<rmAGTw=;=;&ob+b%eYN4=+V#_oGG6-E;q+=Yp#_qCm{Pc2gs%=9|^ZBhWWfCb8*GE^02?+n9k
!T(mV_5k!X7x(!JPP;|+7()I&!@lQ{HENRk(vU^>?4|B^VL`6By*zx>0Is68>;5n4+~cyU?>PQF&-tBa&D(+ya)_jWc}ocq3<R-~<t0H>dU+vKnudx?ZA?>1
L<xte=ujr}@(QV`pfL7g^MZ50Q(-8TR}gTTGlssD0wpkG@1M^fy!7?(aL)PtexEDPIX~e2NpiI>UgZ~Ii92hyg4Yy!TL@P5^H*odjUS^w-{TKkAD~%eF88sl
74xCzC!IVK#W+jB#c}$U&t~+5F_z=Qjw|{;4<$kR`Cal+J8K#d0G8q2J-aD$-&C@Jp43A3tEr{uEM{C}sKRwhZnNI+-Bz-f>|KZ#Cg3{{_nVSgP4<D`uali@
U`;;*pOkBg3z#~h@1;Q7Z}Q$D3rzWz^PC5l+q3ZR9}PK;2W`c-^|Mw->23Sa!v$fML~O%v>5l8si8(=NB;2}j%aH$FckV;>m=2Ikwhko^@BJkm7W_2e4JQ5h
;X!-|JcQGG8|`#(^7y2_wx|1W`GUiJ^u0dh-dEtu`|#lqnKlEwhTxqSa>&Hwn=SLvpjf-iW8T)CrH7-D^T|XXkRx)y=7#&GlyJT}Fu8N6UHs8zty#s4cPm~W
Qt!O~s2SZzq_2j9k59Os>GSk{A9w;8Ev1lbN3Q#X&SH#XE&8Gp@HUxl@UTcpXqh2?y_ie=3?}{hG#;}bp9lk&iFnFpxUKi@$OLog?n=_p#TYca3$2SGC+WZ4
u$M7zL8Es}*8BZ|8~7S~+!Sv-_?aWl4mKRke1tB)MUF1Hh(}%^w}GF7_?ZLE4~m5UV0#?z@pmYBClrj632V8o6f*J`IZA#-Zd;DG{OOn>Nvv-pnmYvj+X+wa
#n|Mte){th`U<_sz!$#mt>k@rY){4>_=O?Q>U})P#rwF{x%g8sdA|}K6w~_>Sl_Fx$EGGF<#4F%CnZH-CK11PLzmVvm%)s~frhty1uwmv$L#%*C9CL*Zp{6h
9C8nOlYq`P;4h<!@m1!cc#R?c@O2#>`sQ7F)n`hsfUALwr*w>x9(1m49;SGKyQN%P0T>>eq2vjD?Nq5H$I-s^cWg3aJ-A^0E|c@e!QJiG49VzVeShK9?|(9<
8T6aad9Mx3<PSyn@XMuR=yoMa?kqN>6+g)cx8#)xN@nu^XnbWgKGX6@$-D5WVmjHhjrAu-MzH3k{Vho$M|{~AjxWcn$uJ#3^feDO1q{yt?-gX7S#<qMu=y8y
)>JaqIla#y$7p}vE}7_34xLZm8{C_(f%sN`^4N|K@RBUn?3{BSMGNll!5fMKEr}$5<?%I$>v0@*en#m@_Ec3$eny90277&2zdd25<dGj9%p>2=XD-3)*eJNL
*Cs2$x<OWNr31wJD5-+`?&LN7`xx)*HdzQ}qR7>+p#iDG?2?OLR{3!b^5$)HFNw7a;M)AjY871bBQnSLZH6rDHe~ZeumU$GpJFXS$RBjI+ACycvc~v)a0!2X
UPi||4S5c~4d>jO=&+CB!P_;aOo7W$XzfgNr*5T^>|HhqBg+qfo1V;b6`5oTeS0uHySCMoBV^oxWSN@pcuhZp0FHCvNC8>nn{M;zXWeOf|0lA*s!>XE(ae2h
+WbT%e<oY>n29fuu|vsIwdms%vRpYl*Y~x5e#s{B{A@K@zd8VoxoVTk$$BpjLp-PRGbJ`D!^eBRX_xc#3U9J#CY<d?L+akM<O!HtyNYv+wj>$PtH(?IH<H(Q
t=vmLgUUM6Gkd_b>$8>YE=T)4(NX4a$$CTVXjrcPye-NSFLGZI{*?-MUM2TzLu>5l^o0qQoPlpA$*wW1<x#Y^Rqv?>_TBN4EO6A$7)!|=f8`u6(f20eKR4)0
zGQ?Y+tC+%&VCOKVx9f?-rr_B_q{5=i!YK#GSlqhl4Q!&PW+g0c*DU_tgE?8N#2iSw-8Id!>dm=>*ryVbT3E42AYzM)+f+Ito=$(y~wqq1#8gC-SEnTJf00N
Uqed{;PH3yAfIUc_pq6N#`E`5G?fgQyb?S<CeJs+Z}7RBjFQ!*<aczwXpR?<s_*xNH|WoZcfbP2P6e0W;-`7=_7WQYgzUK-&IFP7!olS~j^h>Jy?~DKsy7)S
-ja&{qCI3&{k!2f=Hxyd`gEiriY#3Y?(*p$p>EE5_*atIw8sy|d-Ldawfgyf{j3ytSi&_{fxQWqU5=88e?sT`qO)EXm1N=pwdBSLXz$OfEeWK9ok8Pj(Suuf
`iES50~&FH?~Ojm{L!D9n>hDxY;uhC^5c7JncJSVmSltVM6O}ccyyC%zD##&CFAW`s()9hWEmdVRzd&Fx5Un|n(&Khbd{zUB`LRTG6r3JNMD$bx4W`7M-r5r
N9Wx*mLK{z7cShydtPvZS75;74Lav`C24fBui<q+eD%%})?g}`0#0P1rNw#Ri!rwiCAXssEqX6!^llS#e_)xCyTM9+3&#i01q;#r+04_5Ks>FIY>I~U;#lLs
L=Cuqfvk`kVwc~~;=O+$3z9pY-APA<JBMP?mN>E*Uc51aP7l`><6%?CP4VdGH2Bd^?@^9M4I#s9BoiEjV~fZ}SE5XrL}ne)lMGOA6ORLQPX3*t?_UhCOWCLR
8@f@*d^ggSM&7byoqh&wHgiJ0T9^jr@s3$^wT}vvOb5U1%twDbB@hf>n}J^4wmt1(htM(?_*ac~{}FyI{>mmJnWr}x-;1nYFx}Iqf%)Xz8_=Ihe8rUvHX5JH
qic5NDsj*)9&a^dGWa??+>%}Y#xM1A!A0;DueZpi%jhhvo|cs0xv&3VNdS0V0k;R?%aK1A;z|a*c$W3X|NaA4hNEM{$<n<z&b#pG0R6amHQZ)=Ysl=!z)M^m
84)bI))`VC$=Wgp4a`;g4mtw4<J^~~#B=^W^zkw>a$~e5_tBhRHz?@@vvF<c3p_bmil=}fa~Pe4Y<!&@apD+!&opEa*D+wKk}lr2leHZ{Mu?&NWRL|n;fo{a
8ga~FG_QZ!NKT?tchN7qIcHabDGQnB9{O*Vr&&_dVUwY(aTxj;3&zs%IDfDlp#R46H<r8&{uOIF%T8yZ^SFSGNvzRxgOya{9gbop?dZi)G$ayUYX2OD23oA0
8+|Y-gN(v_Tw^}%GnFi$H{M5+Gu|@f(mf?N%FtE1a^=T#e*C1KF>gfUJ5N~Bfrc~<;%DeFzKrQ`iy?jR*Mxr=B7XP+ygLJax9I15@M~AHoXbQdBjMnO=fT4m
oAf4I#IyF3=r*It&C>)vkcVUFeA!A#K_0vZ+bQ@_s4uw$E;+#UgM;8?80W1fmp_lMlII-7hU_u*o_=^rhcizElii{i>(tZmdajaZz-bIw;r~sz8Yu
```

### A.3 Exact 0-Op Parity Trace (`Held-Out Window 10000`, `n_cvs = 1,024`)

Both offline `dc4_prod_v5 trace 10000 1024` (C) and live `r39-dc4-parity` (`experiments/r39_dc4.py`, SHA-256 `a6d6ddb7ec4dd5168b5c9bf93d6dd86af056f07cfc0df8918b2d2b53310f5300`, `65,517 B`) produce bit-for-bit identical event and operation vectors (`CDIFF = (0,)*38`, `EDIFF = (0,)*26`, `good_t1 = 9`, `good_t2 = 5`, `verif_fail = 0`, `aborts = 0`, `thm41_viol = 0`, `gates = 1,755,532,125 <= thm41_ub = 1,764,147,786`, `0.44%` bound gap!):
- `EV[0..25] = (71, 48025, 16990, 1, 54479, 54898, 13087, 6698, 5245, 342, 3677, 1973, 1992, 503, 929, 448, 518, 237, 116, 43, 36366, 10298, 615, 80, 137, 14)`
- `OP[0..37] = (29055920, 15173820, 1992820, 360489, 250425, 138633, 54479, 54479, 119481, 11121, 54479, 25096, 284829, 3968, 322798, 278986, 54898, 109363, 54898, 54898, 54495, 0, 54898, 10298, 1020730, 17082, 10993, 65016, 848422, 810350, 10298, 10298, 10993, 27, 53, 3352264, 1880659, 1052)`
- Exhaustive `rec_u5_bp` verification across all `524,288 / 524,288` elements of `B_8^{(5)}`: `0` failures (re-executed exhaustively live inside `r39-dc4-algebra`).
- Exhaustive `s2_blk_eval` + `s2_filter_c13c14_64` Theorem 4.1 additive factorization + bit-exact equivalence verification: `csb` verified over all `2,048 x 24` `(rb_lo, nk)` pairs LIVE in `r39-dc4-algebra` (`csb_2048_ok = 1`, exact `7 b256, 11 br`) AND full `s2_blk_eval + c13/c14` verified across `5,242,880` exhaustive blocks (`dc4_prod_v5 verify_s2`: `c13_ref = c13_got = 5,089,280`, **`MISMATCHES = 0`**) with `0` Theorem 4.1 violations across all 10 shared-carry and variable-carry Stage-2 arms.
