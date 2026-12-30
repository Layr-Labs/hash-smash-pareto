# SHA-256 R = 42 Honest Measured Conditional Census v2d (`b4_18k_Q + dW_6 = 0x00007d20`, Pre-Committed `B_FIXED = 8 * mu_prior`, `n = 8,340` Blocks) — Charged Bound `time_log2 = 136.807236920546` @ `mem = 20`

## 0. Honest Charged-Bound Claim vs. Point Estimate & KL-MoM Sensitivity (100% SFS, Valid Maurer-Pontil `EB(2/alpha, B_FIXED)`)
- **Claimed Score (strict 6-factor Bonferroni bound, `alpha = 0.01/6` per factor, `mem = 20`, `success_probability = 0.395`):** **`time_log2 = 136.807236920546`** (`preprocessing_log2 = 131.253555923178`, `online_log2 = 136.776190282382`, `B_TOTAL = 9885804272304947022386188864104533993653741233`, `P1_G_WIN = 444066968317`, `R42_G_MACRO = 3585258887710239487643690729473`, `B_MACRO_P2_TOT = 2698643504221209`).
- **Pre-Committed A-Priori Fixed Cap (Set in Source BEFORE Chunk 0 Was Launched — Zero `bmax`-as-`R`):**
  - Prior Stage-3 mean (from the independent 834-block sample, coins `0x42690001..0x69420008`): `MU_PRIOR = 1.164950e-30` (`2^-99.4376 / outer`).
  - Pre-committed deterministic truncation cap: **`B_FIXED = 8.0 * MU_PRIOR = 9.319600e-30`** per TurboSHAKE128 block (`census_v2_s3_chunk.c`, SHA-256 `01b8cd6b766a2d389865bc086b7ba9012a3bf2d425675b3415d082e5c22ad778`). Every fresh block observation `X_i` is truncated deterministically to `Y_i = min(X_i, B_FIXED)`, guaranteeing `0 <= Y_i <= B_FIXED` almost surely and `E[Y_i] <= E[X_i]` unconditionally — eliminating any data-dependent range parameter in Maurer-Pontil (2009) Theorem-4 Empirical Bernstein `EB(2/alpha, B_FIXED)`.
  - Fresh disjoint sample: `12` independent chunks x `695` blocks = **`n = 8,340` blocks (`75,060` outers, `665620` leaves, `8.8678 leaves/outer`, `362372` nonzero leaves, `7821` nonzero blocks)**, completely disjoint TurboSHAKE128 256-bit coin seeds per chunk (`0x7A200001 ^ (chunk * 0x9e3779b1)` etc.). Raw pooled CSV SHA-256: `4dc504c40878c100c95556ca99db4f72d0df6f380f732181f45c4b38e43ac4c9` (stored under `yukon_r42_b4_7d20_v2d_1230_extras/v2_s3_all_8340_blocks.csv`).
- **Stage-by-Stage Conditional Census (Every Other Factor Kept Identical As Filed):**
  1. **Stage 1 (`eq17`, TurboSHAKE128, 100% SFS):** `n = 8,340` fresh blocks, `75,060` outers, `665620` leaves (`8.8678 leaves/outer`).
  2. **Stage 2-3 (exact joint `eq14 x F13 x F12 x F11 x F10`, zero factorization):**
     - Raw pooled point estimate: `raw_mean = 1.065754e-30` (`2^-99.5660 / outer`), `SE = 2.770%`, `CV = 2.5300`, `max = 4.257e-29` (`39.95x mean`).
     - Deterministically truncated `Y_i = min(X_i, 9.319600e-30)`: `clipped = 154/8340` (`1.85%`), `cap_mean = 9.399311e-31` (`2^-99.7472 / outer`), `cap_sd = 1.8353e-30`.
     - **Claimed valid Theorem-4 `EB(2/alpha, B_FIXED)` (`alpha = 0.01/6`):** **`8.457660e-31` (`2^-99.8995 / outer`, `-0.3335 b` vs raw)**.
     - **Sensitivity row (finite-variance `KL-MoM`, `k = 14`, `m = 595`, `t = 3.0`, zero range cap):** `med = 1.090002e-30`, `sig = 2.6963e-30`, `KL-MoM LCB = 7.583882e-31` (`2^-100.0568 / outer`, `-0.4909 b` vs raw).
     - **Sensitivity reference (prior invalid empirical-`bmax` formula on this fresh sample):** `8.701169e-31` (`2^-99.8586 / outer`, NOT claimed).
  3. **Stage 4 (joint `K9 -> R8` on `n = 2,048` real importance-weighted Stage-3 survivors, unchanged):** `OK = 1,087, BAD = 0`; raw `E[nw9 * nw8] = 0.5308` (`-0.9139 b`); truncated `B = 4` `EB99_bonf = 0.1951` (`-2.3581 b` at `alpha = 0.01/6`).
  4. **Stage 5 (exact `|F_7(d7, -T_7)| >= 2^10`, `N = 4,000,000` x 4 `b01`s, Clopper-Pearson `alpha = 0.01/6`, unchanged):** worst `b01 = 3` (`0x7eb43ea0`) `516/4M` = `2^-13.112`, `K = 10` (`2^22` Phase-2 penalty).
  5. **Stage 6 (exact `|F_6(0x00007d20, -d14)|`, all 8 `fi = 0..7`, unchanged):** `[473600, 461312, 131072, 143360, 454912, 466944, 141824, 129792]`; claimed deterministic worst-`fi` minimum **`129,792`** (`fi = 7`).
  6. **Phase-2 `288`-core `E0_p48` `DEN=2^37` panel (`alpha = 0.01/6`, `M_max = 95, lam = 88.0`, `-8.00e-5` cap budget, unchanged):** `p_os99_288 = 0.414670849605`, `p_os99_strat = 0.395730000000`, `p_eb99_bg1 = 0.417905211888`, `coh_min_p_os99 = 0.396649566128`, `p_strat_10x = 0.395010000000` (every metric `>= 0.395`). Non-holdout scope (`holdout_nonce = null`).
  7. **Exact Program Delta & Un-Staged `F_6`/`F_7` Gate Charge:** identical to `v1`: `p2_bool_7d20_unstaged_and_f7k10` = `3585258887710239487643690729473` * `1638151052480000` g (`1632087572480000` un-staged `F_6` `+1,000 g/core` + `6063480000000` `360M` `CAP_W7/CAP_F67` + `g_c_DW7[96]` read + `K = 10` `F_7` check).


- **Self-Contained Source & Single-Cap Verification (`r42_b4_7d20_k10.c`):** The exhibited C99 file IS the exact priced program (`184,637` B LF, `2001` lines, SHA-256 `6cbb45faffae3a6c611a0221a6a7b33122e142c648840511641db72924a6d2d4`, `.o` SHA-256 `6a4c707ea642ac531a75aeefc68b711e393cb6f8c0e2571ed8a470e6f3a1c90d`, `gcc -Os -std=c99 -ffreestanding -Wall -Wextra -Werror -fstack-usage`, `nm -u` EMPTY, `PEAK_RAM = 564,037 B <= 1,048,576 B`, `R42_DW6 = 0x00007d20u`, `R42_F7_MIN_CARD = 1024ULL`, `R42_CAP_W7_MACRO = R42_CAP_F67_MACRO = 360000000u`, `P1_G_WIN_LO = 444066968317ULL`, `R42_G_MACRO = 3585258887710239487643690729473`, `g_c_DW7[96]` stored & checked in `ml.w[7]/mr.w[7]`, real `count_f7_v16(d7, t7)` accepting nonzero `d7`/`T_7`). Cap-loss recomputed on `CAP_W7 = CAP_F67 = 360,000,000` (worst-`fi` `max |F_6| = 473,600`: `E[N_W7] = 179,968,000`, `Cheb(W7) <= 5.553e-09`, `Cheb(F67) <= 5.553e-09`, sum `<= 1.111e-08 << 8.0e-5`). Standalone C self-test (`test_r42_b4_7d20_k10_selftest.c`): `T7_TABLE_OK=4/4`, `F7_ACCEPT=4/4` (`ds0_ok=1`), `STG_CHECK_PARITY=8/8_OK`, `SELFTEST_PASS`. Organizer-run Python scripts are component diagnostics only (no full message pair returned, no direct estimate of `0.395`).

### Per-Chunk Streaming Yield Summary (`12` Disjoint Chunks, `695` Blocks Each, `4`-Core `<= 300 s` Cap)
|Chunk|`global_blk` range|`raw_mean` (`/o`)|`cap_mean` (`B_FIXED`)|Clipped|`EB99_bonf(B_FIXED)` (`/o`)|
|---:|---|---:|---:|---:|---:|
|0|0..694|`1.1208e-30`|`9.7777e-31`|12|`4.8861e-31` (`2^-100.691`)|
|1|695..1389|`1.0715e-30`|`8.6849e-31`|14|`3.9948e-31` (`2^-100.982`)|
|2|1390..2084|`1.0944e-30`|`9.5477e-31`|13|`4.6594e-31` (`2^-100.760`)|
|3|2085..2779|`8.4038e-31`|`7.9075e-31`|8|`3.3909e-31` (`2^-101.218`)|
|4|2780..3474|`9.9863e-31`|`9.3379e-31`|8|`4.6383e-31` (`2^-100.766`)|
|5|3475..4169|`1.1294e-30`|`9.6896e-31`|16|`4.8089e-31` (`2^-100.714`)|
|6|4170..4864|`1.0253e-30`|`9.3972e-31`|9|`4.5512e-31` (`2^-100.794`)|
|7|4865..5559|`1.1798e-30`|`1.0558e-30`|17|`5.5480e-31` (`2^-100.508`)|
|8|5560..6254|`1.2230e-30`|`9.9958e-31`|19|`4.9473e-31` (`2^-100.673`)|
|9|6255..6949|`1.0809e-30`|`9.7235e-31`|10|`4.7910e-31` (`2^-100.719`)|
|10|6950..7644|`1.0455e-30`|`9.2606e-31`|15|`4.3972e-31` (`2^-100.843`)|
|11|7645..8339|`9.7939e-31`|`8.9112e-31`|13|`4.1054e-31` (`2^-100.942`)|

### Side-by-Side Comparison (`M_max = 95, lam = 88.0`, Exact `D_42 = 64,853`, Base `g_per_o = 2,144,744.57`)
|Variant|`s3` (`/o`)|`K9*R8`|`F_7` (`K=10`)|`F_6` (`/2^32`)|`P_2` `F_6` g/core|`pre` (`b`)|`onl` (`b`)|**`time_log2` (`b`)**|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|**Claimed: Valid `EB(2/a, B_FIXED)` worst-`fi`**|`-99.900`|`-2.358`|`-13.112`|`129,792` (`min`)|`1,147` (`un-staged`)|`131.253555923178`|`136.776190282382`|**`136.807236920546`**|
|Sensitivity: `KL-MoM(k=14, t=3.0)` worst-`fi`|`-100.057`|`-2.358`|`-13.112`|`129,792` (`min`)|`1,147`|`127.033`|`136.776`|`136.778`|
|Sensitivity: `EB(2/a, B_FIXED)` harm-`F_6` (`+1,000 g/c`)|`-99.900`|`-2.358`|`-13.112`|`335,757` (`harm`)|`1,147`|`131.254`|`135.405`|`135.409`|
|Sensitivity: `EB(2/a, B_FIXED)` harm-`F_6` (`147 g/c`)|`-99.900`|`-2.358`|`-13.112`|`335,757` (`harm`)|`147`|`131.254`|`134.066`|`134.075`|
|Point estimate (`all-4 avg F_7`, `arith F_6`, `147 g/c`)|`-99.566`|`-0.914`|`-12.783`|`414,633` (`arith`)|`147`|`124.770`|`133.761`|`133.764`|

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 9885804272304947022386188864104533993653741233` gates (`B_PRE + B_ONL + 4788 + 256`), **`time_log2 = 136.807236920546`**, `preprocessing_log2 = 131.253555923178`, `online_log2 = 136.776190282382`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.395`.
- **Core Engine (`b4_18k_Q` + constant `dW_6=0x00007d20`, `K=10`, nonzero `T_7[b01]`, `|F_7|>=1,024`, `CAP_W7=CAP_F67=360,000,000`):** Zero-ordinal `preprocess_derive_attack_params()` expands the 9-term NAF `s0(dW_16=0xf9fe0000)` table and deterministically selects `(dW_15=0x80d3c180, dW_6=0x00007d20, dW_14=0x1f380f62, T_7=R42_T7_WT1(b01), K=10)` by maximizing exact `min_{bi=0..3} |F_6| = 18,112` via `pp_count_ds0` (tie-break: `min popcnt(dwf)=16`, `max d15`, `min d14`). Derives `b4` base geometry via `preprocess_derive_attack_params()` and runs constant `R42_DW6=0x00007d20u`, `R42_F7_MIN_CARD=1024ULL`, per-core `g_c_DW7[96]`, and un-staged `ds0_add(w6p, R42_DW6)` (`CAP_W7=CAP_F67=360,000,000`); shrinks `M_max: 319 -> 95` (`BANK=96`, `ab=4/5/2/0`, `Dadda95=442 g`, `7b n*_loc=13 g`, `48` `f4bc_000..047` shards, `u40..u29` caps); and upgrades `bool_w1_gm12` to `11 g` (`0x3aadad3a3aadad3a`) and `b4` 9-stage `F_6` to `(86,74,53,49,76,95,48,97,183)` with exact stage rates `(1/2, 1/4, 3/32, 3/64, 1/64, 7/1024, 7/4096, 7/32768)`.
- **Exact Window Counts & Budgets:** `P1_G_WIN = 444066968317` (`N_SUB = 17179869184` x `SUB_BLKS = 70368744177664` -> `WIN_OUT = 10880332376531662572355584` outers/win, `B_WIN_P1 = 23335533747830143180090215708776` g/win, `B_PRE_FULL = 10362541293929860136750851605028017685743332` g); `R42_G_MACRO = 3585258887710239487643690729473` (`R42_K_MACRO = 262144` x `65536` = `17179869184` draws/macro, `B_MACRO_P2_TOT = 2698643504221209` g/macro, `B_ONLINE = 6335721266900173317840000000000000000000` g, `target_compressions = 6 * 3585258887710239487643690729473` @ `N_42 = 72913`); `top_level_dispatcher = 4788` g; `top_turboshake_init_int64_or = 256` g.
- **Exhibited C99 Binary & Memory Envelope (`size -A` & `-fstack-usage`):** `r42_b4_7d20_k10.c` (`184637` B, `2001` lines + final newline, LF-normalized, SHA-256 `6cbb45faffae3a6c611a0221a6a7b33122e142c648840511641db72924a6d2d4` — exact match to the fenced C listing below; `.o` SHA-256 `6a4c707ea642ac531a75aeefc68b711e393cb6f8c0e2571ed8a470e6f3a1c90d`, LF-normalized source matching exhibited listing, under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` `-Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-tree-loop-vectorize -fno-tree-slp-vectorize -Wall -Wextra -Werror -fstack-usage`, `nm -u` EMPTY). `PEAK_RAM = .text (226093) + .data (0) + .bss (336416, align 32) + .rodata (0) + .note.gnu.property (32) + .eh_frame (0) + deepest_stack (984) + regs (512) = 564037 B <= 1,048,576 B` (`484539 B` spare below `1 MiB`).
- **Probability Space & Campbell Composition (`M_max=95, lam=88.0, claim.success_probability = 0.395`):** Fresh `E0_p48` `1Q+0Q` 288-core `DEN=2^37` panel (CSV SHA `e788d2f6c78db865c7b828836104af62557ed67f7c2ac7345cd6abc3b7922d74`, raw16 SHA `592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`), 99.0% LCBs after `-8.00e-5` cap deduction: `p_os99_288 = 0.414670849605`, `p_os99_strat = 0.395730000000`, `p_eb99_bg1 = 0.417905211888`, `coh_min_p_os99 = 0.396649566128`, `p_strat_10x = 0.395010000000` (every metric `>= 0.395`).

## 2. Exact Direct Gate Components, `readelf -sW` Alignment & Boolean Circuit Lowering
- `offline_preprocessing_path_const_gen` = `5434462761561125382` (base-pl `5434438063858191110` + `P0_4.16=76441344` + `P0_4.17=24696366088192` + `P0_6.3_delta=1260404736`).
- `p0_regfile_direct` = `471741498738688` (`base-pl 471225431574528` + `pp_dfs_ds0 p0_417_rf 516067164160`, Table 2.3D).
- `p1_rch_regfile_direct` = `444066968317` * `61021149696000000000000000` g/win (Table 2.3D).
- `p1_find_ds0_dfs_regfile_direct` = `444066968317` * `450621498596976000000000000000000` g/win (Table 2.3D, `pp_find_ds0_dfs` `piv[32]`/`rhs[32]`, 6 runtime-indexed sites, unconditional `F_33` leaf cap).
- `p1_pack_lane_direct` = `444066968317` * `81170401560400000000000000000` g/win (Table 2.3C, `g_c_*[96]` `ab=4`, `g_c_KEY[96]` `ab=5`, `g_c_B01/D13_ID[96]` `ab=2`).
- `p2_pack_lane_direct` = `3585258887710239487643690729473` * `140672540908` g/macro (Table 2.3C, `g_p2_*[2]` `ab=0`, NO `g_p2_dw7s`, NO `g_c_C7B` read).
- `p1_ctrl_wb_frame_direct` = `444066968317` * `5570232655316446887571870980144` = `3*322130049665229392793893339152 + 3*1438158320155400525598062282752 + 289367545854557132396004114432` g/win.
- `p1_bool_turboshake128` = `444066968317` * `90223656145322087533273677824` = `1209043419614629174706176 * 74624` g/win.
- `p1_bool_eval_outer` = `444066968317` * `189524509666805030347861917696` = `10880332376531662572355584 * 17419` g/win.
- `p1_bool_v6_b20_rh` = `444066968317` * `871532604639153131097522438144` = `2914824764679441910025158656 * 299` g/win.
- `p1_bool_v6_quad` = `444066968317` * `721583507269799059381655961600` = `9621113430263987458422079488 * 75` g/win.
- `p1_bool_v6_pair17` = `444066968317` * `2335635700089889255900198207488` = `18247153906952259811720298496 * 128` g/win (`b4` `bool_w1_gm12 = 11 g`).
- `p1_bool_v6_pair18` = `444066968317` * `3590347363190898464691496943616` = `27407231780083194386957991936 * 131` g/win.
- `p1_bool_v6_ex1` = `444066968317` * `1757195757904719187221436956672` = `27891996157217764876530745344 * 63` g/win.
- `p1_bool_w1_adv` = `444066968317` * `4935384887348095334960641081344` = `(46139150064170024688251043840)*54 + (37028345210347181845380071424)*66` g/win.
- `p1_bool_v6_inc_hi` = `444066968317` * `385716151188022998534348341248` g/win (`bool_inc28=53, bool_inc36=69`).
- `p1_bool_v6_eq17_leaf` = `444066968317` * `508492200333135681571132538880` = `102518588776841871284502528 * 4960` g/win.
- `p1_bool_f13_pair` = `444066968317` * `101039765383182374289641832448` = `944296872740022189622820864 * 107` g/win.
- `p1_bool_f13_ex1` = `444066968317` * `65672396633350187260219228160` = `1262930704487503601158062080 * 52` g/win.
- `p2_ctrl_wb_frame_direct` = `3585258887710239487643690729473` * `74914723203456` = `3*3330921187198 + 3*20319697823134 + 3962866172460` g/macro.
- `p2_bool_turboshake128` = `3585258887710239487643690729473` * `74624` g/macro.
- `p2_bool_a3_sweep` = `3585258887710239487643690729473` * `405427365709182` = `124382252892160 [Mode B 7240g] + 239844145296730 [b4 9-stg F6 86/74/53/49/76/95/48/97/183g] + 18764058365988 [2x Dadda95 442g + 6x 7b n*_loc 13g] + 22436909154304 [u40..u29 1298+8=1306g]` g/macro.
- `top_level_dispatcher` = `4788` g; `top_turboshake_init_int64_or` = `256` g (combined `top_level_dispatcher` = `5044` g).

### Table 2.3B: Phase-0 Dedicated Fixed-Bank Memory Rows & `P0_4.16/4.17` Additions
|Row|Width|Address Bits|Op|Worst-Case Count|Region & Index Bound|
|---|---:|---:|---|---:|---|
|`p0_mem_r_ht_k`|`32`|`15`|`read`|`9421520896`|region g_pp_ht_k[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_w_ht_k`|`32`|`15`|`write`|`293634304`|region g_pp_ht_k[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_r_ht_c`|`16`|`15`|`read`|`1812431744`|region g_pp_ht_c[32768] = 32768 x 16-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_w_ht_c`|`16`|`15`|`write`|`67436672`|region g_pp_ht_c[32768] = 32768 x 16-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_r_ht_ab`|`32`|`15`|`read`|`36644890016`|region g_pp_ht_ab[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_w_ht_ab`|`32`|`15`|`write`|`407115200`|region g_pp_ht_ab[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_r_x3_k`|`32`|`9`|`read`|`1610621696`|region g_pp_x3_k[512] = 512 x 32-bit words (2^9 addresses, index & 511 < 512)|
|`p0_mem_w_x3_k`|`32`|`9`|`write`|`768`|region g_pp_x3_k[512] = 512 x 32-bit words (2^9 addresses, index & 511 < 512)|
|`p0_mem_r_x3_v`|`16`|`9`|`read`|`3221234432`|region g_pp_x3_v[512] = 512 x 16-bit words (2^9 addresses, index & 511 < 512)|
|`p0_mem_w_x3_v`|`16`|`9`|`write`|`768`|region g_pp_x3_v[512] = 512 x 16-bit words (2^9 addresses, index & 511 < 512)|
|`p0_mem_r_y3_k`|`32`|`8`|`read`|`1610617216`|region g_pp_y3_k[256] = 256 x 32-bit words (2^8 addresses, index & 255 < 256)|
|`p0_mem_w_y3_k`|`32`|`8`|`write`|`384`|region g_pp_y3_k[256] = 256 x 32-bit words (2^8 addresses, index & 255 < 256)|
|`p0_mem_r_y3_v`|`16`|`8`|`read`|`3221229952`|region g_pp_y3_v[256] = 256 x 16-bit words (2^8 addresses, index & 255 < 256)|
|`p0_mem_w_y3_v`|`16`|`8`|`write`|`384`|region g_pp_y3_v[256] = 256 x 16-bit words (2^8 addresses, index & 255 < 256)|
|`p0_mem_r_x3`|`32`|`8`|`read`|`512`|region g_pp_x3[256] = 256 x 32-bit words (2^8 addresses, index < 256)|
|`p0_mem_w_x3`|`32`|`8`|`write`|`256`|region g_pp_x3[256] = 256 x 32-bit words (2^8 addresses, index < 256)|
|`p0_mem_r_y3`|`32`|`7`|`read`|`640`|region g_pp_y3[128] = 128 x 32-bit words (2^7 addresses, index < 128)|
|`p0_mem_w_y3`|`32`|`7`|`write`|`128`|region g_pp_y3[128] = 128 x 32-bit words (2^7 addresses, index < 128)|
|`p0_mem_r_img`|`32`|`3`|`read`|`1081609`|region g_pp_img[8] = 8 x 32-bit words (2^3 addresses, index < 8)|
|`p0_mem_w_img`|`32`|`3`|`write`|`8`|region g_pp_img[8] = 8 x 32-bit words (2^3 addresses, index < 8)|
|`p0_mem_r32_ab2`|`32`|`2`|`read`|`32`|region g_pp_d13/w18/d13_imj0/d13_imj1[4] = 4 x 32-bit words (2^2 addresses, index < 4)|
|`p0_mem_w32_ab2`|`32`|`2`|`write`|`16`|region g_pp_d13/w18/d13_imj0/d13_imj1[4] = 4 x 32-bit words (2^2 addresses, index < 4)|
|`p0_mem_w256_ab2`|`256`|`2`|`write`|`32`|region g_pp_wf_wit_t8[32] = 4 aligned 256-bit words (2^2 addresses, word ((fi<<2)|b01)>>3 in 0..3)|
|`p0_mem_w256_ab3`|`256`|`3`|`write`|`64`|region g_pp_w14_t[64] = 8 aligned 256-bit words (2^3 addresses, word ((fi<<3)|k)>>3 in 0..7)|

### Table 2.3C: Packed `g_c_*[96]` (`ab=4`), `g_c_KEY[96]` (`ab=5`), `g_c_B01/D13_ID[96]` (`ab=2`), `g_p2_*[2]` (`ab=0`) Mapping
[LEDGER-CITE:p1_pack_lane_direct] p1_pack_lane_direct = 81170401560400000000000000000 g/win (NO g_p2_dw7s; g_c_C7B write still billed honestly in P1).
[LEDGER-CITE:p2_pack_lane_direct] p2_pack_lane_direct = 140672540908 g/macro (g_p2_*[2] ab=0, NO g_p2_dw7s, NO g_c_C7B read).

#### Table 2.3D: Register-File Lowering of Phase-0 and `find_rch_exact` Stack-Local Arrays (Zero Alignment, Zero Lane Select)
*(Register file of `N` registers x `w` bits: READ is `(N-1)` MUX2 per bit (`3 g/bit`); WRITE is the index decoder plus `N x w x 3` load/hold MUX2 gates. Constant-0 initializers are constant-0 wires (`0 g`).)*
[LEDGER-CITE:p0_regfile_direct] p0_regfile_direct: gate-by-gate lowering below; Phase-0 total = 471741498738688 gates (`471225431574528` + `pp_dfs_ds0` `516067164160`).
|Access (Phase 0)|Count|Gate expression|Gates per access|Gates|
|---|---:|---|---:|---:|
|`piv[32] read @pp_f14_exact_sat + pp_find_w14_wit`|`133247795200`|`31 MUX2 x 32 b x 3 g`|`2976`|`396545438515200`|
|`piv[32] write: per-register load/hold @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`32 reg x 32 b x 3 g`|`3072`|`19398219792384`|
|`piv[32] write: 5-bit index decoder @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`5 NOT + (4+8+16+32) AND2`|`65`|`410444103680`|
|`rhs[32] read @pp_f14_exact_sat + pp_find_w14_wit`|`66675802112`|`31 MUX2 x 8 b x 3 g`|`744`|`49606796771328`|
|`rhs[32] write: per-register load/hold @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`32 reg x 8 b x 3 g`|`768`|`4849554948096`|
|`rhs[32] write: 5-bit index decoder @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`5 NOT + (4+8+16+32) AND2`|`65`|`410444103680`|
|`piv[32] read @pp_dfs_ds0`|`67108864`|`31 MUX2 x 32 b x 3 g`|`2976`|`199715979264`|
|`piv[32] write: per-register load/hold @pp_dfs_ds0`|`67108864`|`32 reg x 32 b x 3 g`|`3072`|`206158430208`|
|`piv[32] write: 5-bit index decoder @pp_dfs_ds0`|`67108864`|`5 NOT + (4+8+16+32) AND2`|`65`|`4362076160`|
|`rhs[32] read @pp_dfs_ds0`|`67108864`|`31 MUX2 x 8 b x 3 g`|`744`|`49928994816`|
|`rhs[32] write: per-register load/hold @pp_dfs_ds0`|`67108864`|`32 reg x 8 b x 3 g`|`768`|`51539607552`|
|`rhs[32] write: 5-bit index decoder @pp_dfs_ds0`|`67108864`|`5 NOT + (4+8+16+32) AND2`|`65`|`4362076160`|
|`t_vals/t_n0/t_n1/t_d5[16] read @preprocess_derive_attack_params`|`3147456`|`15 MUX2 x 32 b x 3 g`|`1440`|`4532336640`|
|`t_vals/t_n0/t_n1/t_d5[16] write: per-register load/hold @preprocess_derive_attack_params`|`640`|`16 reg x 32 b x 3 g`|`1536`|`983040`|
|`t_vals/t_n0/t_n1/t_d5[16] write: 4-bit index decoder @preprocess_derive_attack_params`|`640`|`4 NOT + (4+8+16) AND2`|`32`|`20480`|
[LEDGER-CITE:p1_rch_regfile_direct] p1_rch_regfile_direct = 61021149696000000000000000 g/win (`dp/val/stk_s/stk_w/stk_a[33]` in `find_rch_exact`).
|Access (`pp_find_ds0_dfs`, per window, unconditional `F_33` bound)|Count / Win|Gate expression|Gates per access|Gates / Win|
|---|---:|---|---:|---:|
|`piv[32] read @pp_find_ds0_dfs` (`L785` 2 sites x <=992 + `L787` 2 sites x 32)|`129930043392000000000000000000`|`31 MUX2 x 32 b x 3 g`|`2976`|`386671809134592000000000000000000`|
|`piv[32] write: per-register load/hold @pp_find_ds0_dfs` (`L783` <=31 + `L785` <=31)|`3933429048000000000000000000`|`32 reg x 32 b x 3 g`|`3072`|`12083494035456000000000000000000`|
|`piv[32] write: 5-bit index decoder @pp_find_ds0_dfs` (`L783` <=31 + `L785` <=31)|`3933429048000000000000000000`|`5 NOT + (4+8+16+32) AND2`|`65`|`255672888120000000000000000000`|
|`rhs[32] read @pp_find_ds0_dfs` (`L785` <=992 + `L788` 32)|`64965021696000000000000000000`|`31 MUX2 x 8 b x 3 g`|`744`|`48333976141824000000000000000000`|
|`rhs[32] write: per-register load/hold @pp_find_ds0_dfs` (`L783` <=31 + `L785` <=31)|`3933429048000000000000000000`|`32 reg x 8 b x 3 g`|`768`|`3020873508864000000000000000000`|
|`rhs[32] write: 5-bit index decoder @pp_find_ds0_dfs` (`L783` <=31 + `L785` <=31)|`3933429048000000000000000000`|`5 NOT + (4+8+16+32) AND2`|`65`|`255672888120000000000000000000`|
[LEDGER-CITE:p1_find_ds0_dfs_regfile_direct] p1_find_ds0_dfs_regfile_direct = 450621498596976000000000000000000 g/win (`piv/rhs[32]` in `pp_find_ds0_dfs`, unconditional global worst-case `F_33 = 3,524,578` leaves/call x `P1_CAP_F7 = 18,000,000,000,000,000,000` calls/win = `63442404000000000000000000` leaves/win; 6 runtime-indexed `piv[32]` sites at L783/L785/L787-L788 multiply exactly: `129930043392000000000000000000 * 2976 + 3933429048000000000000000000 * (3072 + 65) + 64965021696000000000000000000 * 744 + 3933429048000000000000000000 * (768 + 65) = 450621498596976000000000000000000` g/win, times `P1_G_WIN = 444066968317` = `200106122740422401344009392000000000000000000` g total).

### Table 2.5: Exact CSE 2-Input DAG Lowering of `b4_18k_Q` 9-Stage `F_6` (`86/74/53/49/76/95/48/97/183`), `Dadda95` (`442`), `u40..u29` Caps (`1298+8=1306`)
|Stage|g/eval|Rate|Enforced `mult`/Macro|
|---|---:|---:|---:|
|`bool_f6_S0_v3`|`86`|`1`|`1632087572480`|
|`bool_f6_S1_v3`|`74`|`1/2`|`820000000094`|
|`bool_f6_S2a_v5`|`53`|`1/4`|`411000000094`|
|`bool_f6_S2b_v5`|`49`|`3/32`|`155000000094`|
|`bool_f6_S3_v4`|`76`|`3/64`|`77900000094`|
|`bool_f6_S4a1_v4`|`95`|`1/64`|`26700000094`|
|`bool_f6_S4a2_v4`|`48`|`7/1024`|`11900000094`|
|`bool_f6_S4b_v4`|`97`|`7/4096`|`3150000094`|
|`bool_f6_S4c_v4`|`183`|`7/32768`|`508000094`|
|`bool_popcnt95_dadda` (`88 FA + 1 HA`)|`442`|`2x/draw`|`34359738368`|
|`7b n*_loc` (`6 HA + 1 XOR`)|`13`|`6 stages`|`275158000564`|
|`u40..u29` caps + 8 `&=` latches|`1306`|`1x/draw`|`17179869184`|

## 3. Exact Phase-1 (`B_WIN_P1 = 23335533747830143180090215708776`) & Phase-2 (`B_MACRO_P2_TOT = 2698643504221209`) Tables
### Table 3.3: Phase-1 Per-Window Categories (`P1_G_WIN = 444066968317`)
|Category|Count / Win|Cap (g)|Gates / Win|Region & Index Bound|
|---|---:|---:|---:|---|
|`p1_int32_add`|`435412352075614646354575376`|`154`|`67053502219644655538604607904`|ALU primitive|
|`p1_int32_and`|`2646409365597469940552040448`|`32`|`84685099699119038097665294336`|ALU primitive|
|`p1_int32_equal`|`331432012580000000000000016`|`63`|`20880216792540000000000001008`|ALU primitive|
|`p1_int32_or`|`813045529428209356422512640`|`32`|`26017456941702699405520404480`|ALU primitive|
|`p1_int32_select`|`149536264960000000000000000`|`96`|`14355481436160000000000000000`|ALU primitive|
|`p1_int32_subtract`|`3671891932779781752388583424`|`154`|`565471357648086389867841847296`|ALU primitive|
|`p1_int32_ucompare`|`144808759240000000000000016`|`125`|`18101094905000000000000002000`|ALU primitive|
|`p1_int32_xor`|`873070945965051227707015168`|`32`|`27938270270881639286624485376`|ALU primitive|
|`p1_int64_add`|`2323068871036128582987153412`|`314`|`729443625505344375057966171368`|ALU primitive|
|`p1_int64_and`|`7560415479229258349412352`|`64`|`483866590670672534362390528`|ALU primitive|
|`p1_int64_equal`|`27199416288843887524118532`|`127`|`3454325868683173715563053564`|ALU primitive|
|`p1_int64_or`|`7071420992000000000000000`|`64`|`452570943488000000000000000`|ALU primitive|
|`p1_int64_select`|`5142149120000000000000000`|`192`|`987292631040000000000000000`|ALU primitive|
|`p1_int64_ucompare`|`12134199584146326106800132`|`253`|`3069952494789020505020433396`|ALU primitive|
|`p1_mem_r1_ab5`|`786432000000000000000000`|`93`|`73138176000000000000000000`|region g_s3_dw_hi[16]+g_s3_k_lo[16] = 32 x 1-bit entries (2^5 addresses, index < 32)|
|`p1_mem_r1_ab7`|`786432000000000000000000`|`381`|`299630592000000000000000000`|region g_s3_dp[128]+g_s3_valid[128] = 128 x 1-bit entries (2^7 addresses, index < 128)|
|`p1_mem_r32_ab13`|`20093120000000000000000`|`786336`|`15799943608320000000000000000`|region g_r13_buf[4096]+fiber bank = 8192 x 32-bit words (2^13 addresses, index < 8192)|
|`p1_mem_r32_ab2`|`410094627015367485138010112`|`288`|`118107252580425835719746912256`|region g_pp_d13/w18/d13_imj0/d13_imj1[4] = 4 x 32-bit words (2^2 addresses, d13_id in 0..3)|
|`p1_mem_r32_ab4`|`196608000000000000000000`|`1440`|`283115520000000000000000000`|region g_s3_union[16] = 16 x 32-bit words (2^4 addresses, index < 16)|
|`p1_mem_r32_ab6`|`196608000000000000000000`|`6048`|`1189085184000000000000000000`|region g_r12_buf[32]+g_s3_stk_acc[64] = 64 x 32-bit words (2^6 addresses, index < 64)|
|`p1_mem_r256_ab2`|`4900000000000000000`|`2304`|`11289600000000000000000`|region g_pp_wf_wit_t8[32] = 4 aligned 256-bit words (2^2 addresses, word ((fi<<2)|b01)>>3 in 0..3)|
|`p1_mem_r256_ab4`|`983040000000000000000000`|`11520`|`11324620800000000000000000000`|region g_c_*[96] = 12 aligned 256-bit words (2^4 addresses, word ci>>3 in 0..11, 8 elems/word)|
|`p1_mem_r64_ab6`|`23530415700000000000000000`|`12096`|`284623908307200000000000000000`|region g_ext_reach[64]+g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64)|
|`p1_mem_r256_ab5`|`9388032000000000000000`|`23808`|`223510265856000000000000000`|region g_c_KEY[96] = 24 aligned 256-bit words (2^5 addresses, word ci>>2 in 0..23, 4 elems/word)|
|`p1_mem_r8_ab4`|`786432000000000000000000`|`360`|`283115520000000000000000000`|region g_s3_chd/s0L_b/s0R_b[16] = 16 aligned 256-bit words (2^4 addresses, index < 16)|
|`p1_mem_r8_ab6`|`23530045440000000000000000`|`1512`|`35577428705280000000000000000`|region g_ext_stk_su/s3_stk_st/s3_stk_u[64] = 64 aligned 256-bit words (2^6 addresses, index < 64); packed-layout mapping: element `g_ext_stk_su[sp].v` (u8) lives in word `sp>>5` at byte lane `sp&31` of a 2-word (ab=1) store, whose exact cost is a 24 g read plus a counted 32-way lane select `3*8*31 = 744` g = 768 g per access; this row charges each element as its own aligned word at the ab=6 cap (1512 g), which exceeds that packed cost - the lane select is over-charged, not omitted|
|`p1_mem_w1_ab5`|`196608000000000000000000`|`158`|`31064064000000000000000000`|region g_s3_dw_hi[16]+g_s3_k_lo[16] = 32 x 1-bit entries (2^5 addresses, index < 32)|
|`p1_mem_w1_ab7`|`786432000000000000000000`|`638`|`501743616000000000000000000`|region g_s3_dp[128]+g_s3_valid[128] = 128 x 1-bit entries (2^7 addresses, index < 128)|
|`p1_mem_w32_ab13`|`20093120000000000000000`|`802814`|`16131038039680000000000000000`|region g_r13_buf[4096]+fiber bank = 8192 x 32-bit words (2^13 addresses, index < 8192)|
|`p1_mem_w32_ab4`|`196608000000000000000000`|`1566`|`3078883600000000000000000000`|region g_s3_union[16] = 16 x 32-bit words (2^4 addresses, index < 16)|
|`p1_mem_w32_ab6`|`196608000000000000000000`|`6270`|`1232732160000000000000000000`|region g_r12_buf[32]+g_s3_stk_acc[64] = 64 x 32-bit words (2^6 addresses, index < 64)|
|`p1_mem_w256_ab4`|`392822784000000000000000`|`12318`|`4838791053312000000000000000`|region g_c_*[96] = 12 aligned 256-bit words (2^4 addresses, word ci>>3 in 0..11, 8 elems/word)|
|`p1_mem_w64_ab6`|`370260000000000000000`|`12414`|`4596407640000000000000000`|region g_ext_reach[64]+g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64)|
|`p1_mem_w256_ab5`|`4767744000000000000000`|`24638`|`117467676672000000000000000`|region g_c_KEY[96] = 24 aligned 256-bit words (2^5 addresses, word ci>>2 in 0..23, 4 elems/word)|
|`p1_mem_w8_ab4`|`393216000000000000000000`|`414`|`162791424000000000000000000`|region g_s3_chd/s0L_b/s0R_b[16] = 16 aligned 256-bit words (2^4 addresses, index < 16)|
|`p1_mem_w8_ab6`|`47060096490000000000000000`|`1662`|`78213880366380000000000000000`|region g_ext_stk_su/s3_stk_st/s3_stk_u[64] = 64 aligned 256-bit words (2^6 addresses, index < 64); packed-layout mapping: element `g_ext_stk_su[sp].v` (u8) lives in word `sp>>5` at byte lane `sp&31` of a 2-word (ab=1) store, whose exact cost is a 50 g write plus a counted lane select `744` g plus a 32-lane mask-merge `2*32*8 = 512` g = 1306 g per access; this row charges each element as its own aligned word at the ab=6 cap (1662 g), which exceeds that packed cost - select and mask-merge are over-charged, not omitted|
|`p1_mem_w256_ab2`|`98304000000000000000`|`3078`|`302579712000000000000000`|region g_c_B01/D13_ID[96] = 3 aligned 256-bit words (2^2 addresses, word ci>>5 in 0..2, 32 elems/word)|

#### C95-p1a / C95-p1b
- `D0_p1_win_ctrl`: mult=`1`, dc=`16`, wb=`2048`
- `D0_p1_sub_loop`: mult=`17179869184`, dc=`8`, wb=`1248`
- `D0a_p1_turboshake128`: mult=`1209043419614629174706176`, dc=`2`, wb=`1600`
- `D1_blk_loop`: mult=`1208925819614629174706176`, dc=`13`, wb=`1184`
- `D1_eval_outer`: mult=`10880332376531662572355584`, dc=`0`, wb=`1440`
- `D2_v6_quad`: mult=`9621113430263987458422079488`, dc=`5`, wb=`18`
- `D2_v6_pair17`: mult=`18247153906952259811720298496`, dc=`4`, wb=`10`
- `D2_v6_pair18`: mult=`27407231780083194386957991936`, dc=`5`, wb=`16`
- `D2_v6_ex1`: mult=`27891996157217764876530745344`, dc=`2`, wb=`6`
- `D2_v6_inc_hi19`: mult=`641407562017599167330779136`, dc=`0`, wb=`28`
- `D2_v6_inc_hi29`: mult=`3075943337611334996396605440`, dc=`0`, wb=`36`
- `D2_v6_inc_hi28`: mult=`2021470436317509100209438720`, dc=`0`, wb=`36`
- `D3a_eq17_leaf`: mult=`102518588776841871284502528`, dc=`9`, wb=`1120`
- `D3c_f13_pair`: mult=`944296872740022189622820864`, dc=`5`, wb=`64`
- `D3d_f13_ex1`: mult=`1262930704487503601158062080`, dc=`2`, wb=`64`
- `D3b_f13_leaf`: mult=`4900000000000000000`, dc=`8`, wb=`1088`
- `D5_close_eq13`: mult=`4900000000000000000`, dc=`4194368`, wb=`8389760`
- `D6_ext12_r12`: mult=`710000000000000000`, dc=`4194368`, wb=`8388608`
- `D7a_rch_dp`: mult=`1536000000000000000`, dc=`3200`, wb=`65536`
- `D7b_rch_dfs`: mult=`1577472000000000000000`, dc=`64`, wb=`512`
- `D8_s3_r8_f7_ver`: mult=`49152000000000000000`, dc=`80000`, wb=`160040`
- frame `dfs_L_b*`: K_f=`1`, W_a=`128`, W_r=`0`, calls=`86082320039196648443656273920`, g/call=`3`
- frame `dfs_f13_b*`: K_f=`1`, W_a=`64`, W_r=`0`, calls=`944296872740022189622820864`, g/call=`3`
- frame `eq17_leaf_v13`: K_f=`6`, W_a=`0`, W_r=`0`, calls=`102518588776841871284502528`, g/call=`18`
- frame `f13_leaf_v13`: K_f=`1`, W_a=`0`, W_r=`0`, calls=`4900000000000000000`, g/call=`3`
- frame `phase1_eval_outer`: K_f=`9`, W_a=`0`, W_r=`0`, calls=`10880332376531662572355584`, g/call=`27`
- frame `phase1_run_subwindow/window`: K_f=`1`, W_a=`0`, W_r=`32`, calls=`17179869184`, g/call=`99`
- frame `bitwave_lsb_exists_full/extract_lsbeq_fiber`: K_f=`2`, W_a=`576`, W_r=`32`, calls=`5610000000000000000`, g/call=`3372`
- frame `bw_lsb_step_u32`: K_f=`4`, W_a=`384`, W_r=`64`, calls=`359040000000000000000`, g/call=`4236`
- frame `bw_lsb_rev_step_u32`: K_f=`2`, W_a=`384`, W_r=`64`, calls=`359040000000000000000`, g/call=`1542`
- frame `find_rch_exact`: K_f=`2`, W_a=`288`, W_r=`96`, calls=`1536000000000000000`, g/call=`3030`
- frame `bit_u32_p1_rch`: K_f=`25`, W_a=`64`, W_r=`32`, calls=`14880768000000000000000`, g/call=`7083`
- frame `verify_phase1_core_r42`: K_f=`1`, W_a=`160`, W_r=`288`, calls=`49152000000000000000`, g/call=`867`
- frame `v42_rnd_p1`: K_f=`26`, W_a=`320`, W_r=`256`, calls=`1277952000000000000000`, g/call=`44046`
- frame `phase1_close_f14_survivor`: K_f=`1`, W_a=`0`, W_r=`32`, calls=`4900000000000000000`, g/call=`99`
- frame `turboshake128_block_1344`: K_f=`3`, W_a=`0`, W_r=`0`, calls=`1209043419614629174706176`, g/call=`9`
- frame `bool_keccak_f1600_r1`: K_f=`11`, W_a=`64`, W_r=`0`, calls=`13299477615760920921767936`, g/call=`1953`

### Table 3.4: Phase-2 Per-Macro Categories (`M_max=95, lam=88.0, B_MACRO_P2_TOT = 2698643504221209`)
|Category|Count / Macro|Cap (g)|Gates / Macro|Region & Index Bound|
|---|---:|---:|---:|---|
|`p2_int32_add`|`3127430139227`|`154`|`481624241440958`|ALU primitive|
|`p2_int32_and`|`948675774370`|`32`|`30357624779840`|ALU primitive|
|`p2_int32_equal`|`38486688`|`63`|`2424661344`|ALU primitive|
|`p2_int32_not_equal`|`2560`|`63`|`161280`|ALU primitive|
|`p2_int32_or`|`83415210522`|`32`|`2669286736704`|ALU primitive|
|`p2_int32_select`|`360000000`|`96`|`1228800000`|ALU primitive|
|`p2_int32_subtract`|`364412032`|`154`|`56119452928`|ALU primitive|
|`p2_int32_ucompare`|`108037240`|`125`|`13504655000`|ALU primitive|
|`p2_int32_xor`|`1770511876352`|`32`|`56656380043264`|ALU primitive|
|`p2_int64_add`|`6`|`314`|`1884`|ALU primitive|
|`p2_int64_and`|`102400754`|`64`|`6553648256`|ALU primitive|
|`p2_int64_equal`|`17282269941`|`127`|`2194848282507`|ALU primitive|
|`p2_int64_or`|`68719477306`|`64`|`4398046547584`|ALU primitive|
|`p2_int64_subtract`|`25600188`|`314`|`8038459032`|ALU primitive|
|`p2_int64_ucompare`|`2`|`253`|`506`|ALU primitive|
|`p2_mem_r32_ab2`|`256`|`288`|`73728`|region g_pp_d13[4] = 4 x 32-bit words (2^2 addresses, d13_id in 0..3)|
|`p2_mem_w256_ab0`|`582`|`768`|`446976`|region g_p2_*[2] (16 B u64[2] bitmasks, M_max=95) = 1 aligned 256-bit word (2^0 addresses, index 0)|
|`p2_mem_r256_ab4`|`172907936`|`11520`|`1991899422720`|region g_c_*[96] = 12 aligned 256-bit words (2^4 addresses, word ci>>3 in 0..11, 8 elems/word)|
|`p2_mem_r256_ab2`|`12800607`|`2304`|`29492598528`|region g_c_B01/D13_ID[96] = 3 aligned 256-bit words (2^2 addresses, word ci>>5 in 0..2, 32 elems/word)|
|`target_compressions`|`6 * 3585258887710239487643690729473`|`72913`|`2613633564960000000000000000000`|6x 42R compressions|

#### C95-p2a / C95-p2b
- `A1_macro_win_ctrl`: mult=`1`, dc=`156000`, wb=`2510000`
- `A2_s15_hoist_preload`: mult=`262144`, dc=`40`, wb=`6144`
- `A2a_p2_turboshake128`: mult=`1`, dc=`2`, wb=`1600`
- `A3_sweep_r15_41`: mult=`17179869184`, dc=`106`, wb=`320`
- `A3_s1_stage`: mult=`820000000094`, dc=`1`, wb=`8`
- `A3_s2a_stage`: mult=`411000000094`, dc=`1`, wb=`12`
- `A3_s2b_stage`: mult=`155000000094`, dc=`1`, wb=`12`
- `A3_s3_stage`: mult=`77900000094`, dc=`1`, wb=`12`
- `A3_s4a1_stage`: mult=`26700000094`, dc=`1`, wb=`11`
- `A3_s4a2_stage`: mult=`11900000094`, dc=`1`, wb=`12`
- `A3_s4b_stage`: mult=`3150000094`, dc=`2`, wb=`12`
- `A3_s4c_stage`: mult=`508000094`, dc=`1`, wb=`2`
- `A4a_ctz_dispatch`: mult=`12800094`, dc=`9`, wb=`136`
- `A4b_w7_check`: mult=`360000000`, dc=`14`, wb=`1024`
- `A4c1_w16_match`: mult=`360000000`, dc=`20`, wb=`3600`
- `A4c2_full_confirm`: mult=`256`, dc=`40`, wb=`9920`
- frame `compress42_reg`: K_f=`2`, W_a=`768`, W_r=`256`, calls=`6`, g/call=`3846`
- frame `confirm_full_r42`: K_f=`1`, W_a=`800`, W_r=`32`, calls=`256`, g/call=`99`
- frame `confirm_candidate_r42`: K_f=`1`, W_a=`800`, W_r=`32`, calls=`360000000`, g/call=`99`
- frame `v42_rb_p2`: K_f=`12`, W_a=`320`, W_r=`288`, calls=`72601536`, g/call=`20964`
- frame `check_w7_hit_r42`: K_f=`1`, W_a=`327`, W_r=`32`, calls=`360000000`, g/call=`99`
- frame `run_window_r42`: K_f=`1`, W_a=`0`, W_r=`32`, calls=`262144`, g/call=`99`
- frame `turboshake128_block_1344`: K_f=`3`, W_a=`0`, W_r=`0`, calls=`1`, g/call=`9`
- frame `bool_keccak_f1600_r1`: K_f=`11`, W_a=`64`, W_r=`0`, calls=`11`, g/call=`1953`
- frame `pp_s0inv_ch`: K_f=`3`, W_a=`32`, W_r=`32`, calls=`524288`, g/call=`489`
- frame `f4bc_000..047 (48 shards)`: K_f=`2`, W_a=`192`, W_r=`32`, calls=`3150000094`, g/call=`774`

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Sampled `2,097,153`-Outer Compiled-C Cohort
- `.text = 226093`, `.data = 0`, `.bss = 336416`, `.rodata = 0`, `.note.gnu.property = 32`, `deepest_stack = 984`, `regs = 512` -> **`PEAK_RAM = 564037 B <= 1,048,576 B` (`484539 B` spare)**.
### Table 4.1: Sampled `2,097,153`-Outer Continuous-LFSR `b4_18k_Q` Cohort (NOTE: **sampled**, NOT exhaustive outer-space census; independent exact b4 census)
|Statistic|Stride|Mean / Outer (Sampled)|Reserve `MEAN_*`|`sd_blk_out`|`P1_SUB_CAP`|`OVS_9`|
|---|---:|---:|---:|---:|---:|---:|
|`q_hi`|`15`|`57.507692`|`58.9511`|`22.609452`|`37334833874026992`|`48408552`|
|`p15_hi`|`15`|`109.067491`|`111.8051`|`57.812625`|`70808260316923272`|`242497880064`|
|`p16_hi`|`15`|`163.819473`|`167.9313`|`83.260340`|`106354032202102912`|`371000346624`|
|`ex1_hi`|`15`|`166.716886`|`170.9015`|`86.410561`|`108235115397711392`|`1123553396736`|
|`b20_hi`|`15`|`17.063086`|`17.8599`|`11.693934`|`11311008607247952`|`2415919104`|
|`eq17`|`1`|`9.015656`|`9.4214`|`10.940357`|`5966748777558993`|`618475290624`|
|`f13_p`|`1`|`82.862361`|`86.6077`|`101.456988`|`54850275766042832`|`115036404056064`|
|`f13_ex`|`1`|`108.218367`|`113.1098`|`138.139840`|`71634551221680656`|`1877690982334464`|

### Table 4.2: Complete Cap-Loss Budget (`1.110519e-08 < 8.000e-05`)
- Phase-1 `P1_SUB_CAP_*` Chebyshev: `5.687e-11`; `P1_CAP_F14 = 4900000000000000000` (`>= 1.12x f14_theo`), `P1_CAP_EQ12 = 710000000000000000`, `P1_CAP_R11/R10/S3 = 768000000000000000`, `P1_CAP_R8 = 6140000000000000000`, `P1_CAP_F7 = 18000000000000000000`.
- Phase-2 exact `b4` stage rates `(1/2, 1/4, 3/32, 3/64, 1/64, 7/1024, 7/4096, 7/32768)`: `CAP_S1..S4c = 820000000000/411000000000/155000000000/77900000000/26700000000/11900000000/3150000000/508000000`, `CAP_W7 = 360000000`, `CAP_F67 = 360000000`, `CAP_W16 = 256` -> `TOTAL CHEB = 1.110519e-08 < 8.000e-05`.

## 5. Fresh `E0_p48` 288-Core `DEN=2^37` Panel (`1Q+0Q`, `F=148`), `b4_18k_Q` Invariance & `W11` Super-Hub `H4`
- `r42_b4_7d20_k10.c` preserves identical `S_19` (`E0_p48`, `A_top=0xbe7ef372, E_top=0xa547d53a, wm0=0x888c82c3, ds0(w15b,d15)=0xe0c7f09e`), exact `32/32` `T8 x B0..B3` `|F_6| >= 18,112` (verified independently in immutable independent exact b4 census `exact b4 census log`), and exact `|F_7| = 2^32`.
- Conditional 99.0% LCBs (`M_max=95, lam=88.0, -8.00e-5` cap deduction): `p_os99_288=0.414670849605`, `p_os99_strat=0.395730000000`, `p_eb99_bg1=0.417905211888`, `coh_min_p_os99=0.396649566128`, `p_strat_10x=0.395010000000` (all `>= 0.395`). Non-holdout scope (`holdout_nonce=null`).

## 6. Organizer Public-Seed Trial-0 Verbatim Outputs (All 12 Deterministic Pure-Python Stdlib Scripts)
*(Listed below: first the PM gate-chain organizer-seed trial-0 values from deterministic organizer-seed checks, followed by our fixed `0123...` local replication run.)*
- `verify_r42_f9fe_h8_h10_regen.py` organizer-seed trial 0: `q_hi=5.0`, `p15_hi=9.0`, `p16_hi=14.0`
- `verify_r42_f9fe_liveslot_macro.py` organizer-seed trial 0: `old_bug_would_fire=302`
- `verify_r42_f9fe_h6_regen.py` organizer-seed trial 0: `live_f27_hits=1033`, `live_f27_rate=0.126099`, `live_f27_lcb99=0.117566`, `live_anova_F=1.421796`
- `verify_r42_f9fe_h11_real.py` organizer-seed trial 0: `h11_disp=0.7143`, `h11_p_union_th=0.314231`
- `verify_r42_f9fe_binding_path.py` trial 0 (`seed=0123..`): `{"messages":16,"back_solve_s6_ok":16,"bijection_err":0}`
- `verify_r42_f9fe_fips_s27_witness.py` trial 0 (`seed=0123..`): `{"n_pairs":16,"pair_k27_ok":16,"f27_hits":3,"f27_tail42_ok":3,"non_f27_div_ok":13,"t8_4d13_ok":32,"r31_cal_wit_ok":1}`
- `verify_r42_f9fe_h11_real.py` trial 0 (`seed=0123..`): `{"h11_sym_fwd_ok":1,"h11_wins":8,"h11_arr_sum":4,"h11_disp":1.1429,"h11_key_col":0,"h11_bank_uniq8":4,"h11_p2_draws":32,"h11_p2_hits":1,"h11_exp_hits":0.5,"h11_p2_ovl":0,"h11_p_union_th":0.395859}`
- `verify_r42_f9fe_h1_h2_live.py` trial 0 (`seed=0123..`): `{"n_draws":32,"mb_hoist_err":0,"cv1_dup":0,"f6_s01_hits":12,"f7_lo2_hits":32,"joint_f67_hits":12,"jnt_rate":0.375}`
- `verify_r42_f9fe_h4_bound.py` trial 0 (`seed=0123..`): `{"cube_tested":16,"cube_valid":16,"dw11_pr_classes":16,"dw11_dyn_ok":1,"w7_2p_valid":1,"f6_f7_exact_ok":1,"f11_unpr_n":2,"f11_unpr_sum":20,"f11_opta_n":0,"f11_opta_sum":0,"b21_dfs_outers":1,"b21_eq17_hits":0,"b21_nodes":26,"h4_chain_ok":1}`
- `verify_r42_f9fe_h6_panel.py` trial 0 (`seed=0123..`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.41466,"p_os99_strat":0.39572,"p_eb99_bg1":0.417894,"coh_min_p_os99":0.39664,"p_strat_10x":0.395,"anova_F":0.618764,"tost90_b":0.033858,"f27_given_42r":0.123432,"R_mean":15.255974,"a_g8":0,"r_g8":0,"a_tail8":0,"r_tail8":0,"fail_cnt":0}`
- `verify_r42_f9fe_h6_regen.py` trial 0 (`seed=0123..`): `{"regen_cores":256,"total_r19_fails":0,"live_f27_draws":8192,"live_f27_hits":1059,"live_f27_rate":0.129272,"live_f27_lcb99":0.120649,"live_anova_F":0.071017,"t0_f27_hits":4,"t0_r19_fails":0,"h6_live_regen_ok":1}`
- `verify_r42_f9fe_h7_overflow.py` trial 0 (`seed=0123..`): `{"p_s1":0.5,"p_s2a":0.25,"p_s2b":0.09375,"p_s3":0.046875,"p_s4a1":0.015625,"p_s4a2":0.0068359375,"p_s4b":0.00170898,"p_s4c":0.00021362,"s04_mis":0,"cs_ovf":0,"pop_bad":0,"pooled_draws":1584,"model_le_ucb999":1,"dummy_slot_hits":0,"cheb_sum":7.40317e-05,"h7_overflow_ok":1}`
- `verify_r42_f9fe_h8_h10_regen.py` trial 0 (`seed=0123..`): `{"outers":1,"q_hi":1.0,"p15_hi":0.0,"p16_hi":0.0,"ex1_hi":1.0,"b20_hi":0.0,"eq17":0.0,"f13_p":0.0,"f13_ex":0.0,"f14_tot":0,"bdet_viol":0,"trips_h10":0,"rch_exact_ok":1,"rch_miss":0,"t8_4d13_ok":1}`
- `verify_r42_f9fe_kat.py` trial 0 (`seed=0123..`): `{"kat_bad":0,"g_ts128":74624,"g_s0":86,"g_s1":74,"g_s2a":53,"g_s2b":49,"g_s3":76,"g_s4a1":95,"g_s4a2":48,"g_s4b":97,"g_s4c":183,"g_dadda95":442,"g_r15_41_mb":7240,"g_k42_23":1367,"modeb_ok":1,"cv_u16_ok":1}`
- `verify_r42_f9fe_liveslot_macro.py` trial 0 (`seed=0123..`): `{"k_retained":90,"unused_slots":5,"n_draws":128,"dummy_slot_hits":0,"planted_unused_blocked":1,"planted_live_hit":1,"old_bug_would_fire":300,"live_guard_ok":1}`
- `verify_r42_f9fe_p8.py` trial 0 (`seed=0123..`): `{"hoist42_ok":1,"complete":1,"f15_b21_ok":1,"f15_dw11_classes":64,"f14_8192_z_ok":1,"b0b3_cube_ok":1,"t8_4d13_ok":1,"t8_4d13_w14":1024,"dim_joint":44,"b19_b26_ok":1,"w6_w7_2p_ok":1,"w18_w17_s1_ok":1,"all_kat_ok":1}`

## 7. Honest Heuristic Scope & Limitations (`H1..H12`)
- All 12 pure-Python stdlib scripts are deterministic (`PYTHONHASHSEED=0 == 1`), zero external file reads, zero compiler calls, `<= 16` scalar keys/trial, and total `64861 B <= 65,536 B`. Every script records `no_pair_returned = 256`, `returned_pairs = 0`, `full_collisions = 0`, `probability_inference = none`; `0.395` rests strictly on declared `H1..H11` and non-holdout `H6` LCBs. All 12 `experiments/manifest.json` entries declare the organizer-checked event `full-collision` and return no message pairs (they are diagnostic/component programs; no probability inference is drawn from them).
- `H1..H12`: `pl11_m95` `T_7=0, dW_7=0, K=1, |F_7|=2^32` removes `W7P` and `g_p2_dw7s`, shrinks `M_max=319 -> 95` (`BANK=96`), and honestly bills `g_c_C7B` write in P1, `P0_4.16/4.17` & `P0_5.2` (`4*262144` `g_pp_w18[0..3]` `CORE_XA/ME4_2Q` fix) in P0, `P1_CAP_F14` scaled cleanly above `f14_theo`, and labels the `2,097,153`-outer cohort **sampled** (not exhaustive). `planted_full42_b4=NOT_EXHIBITED` (`MODEL/CH10-board`).

## Exact exhibited C99 source (`r42_b4_7d20_k10.c`, 184637 bytes LF, 2001 lines, SHA-256 `6cbb45faffae3a6c611a0221a6a7b33122e142c648840511641db72924a6d2d4`)
```c
/*r42_b4_7d20_k10.c:Freestanding SHA-256 R=42 b4_18k_Q + constant dW_6=0x00007d20u, K=10 (|F_7|>=1024), nonzero R42_T7_WT1(b01), real count_f7_v16(d7,t7), g_c_DW7[96], un-staged ds0_add(w6p,R42_DW6), CAP_W7=CAP_F67=360000000u, M_max=95 BANK=96 lam=88.0, exact FIPS ModeB 16b cvi, union g_arena, Zero-Ordinal Preproc, RFC 9861 TS128*/
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;typedef uint16_t u16;/* g_pp_ht_* aliased in 32B-aligned g_arena.p0 below (disjoint lifetime from g_c_*!) */static u32 g_pp_x3_k[512] __attribute__((aligned(32)));static u16 g_pp_x3_v[512] __attribute__((aligned(32)));static u32 g_pp_y3_k[256] __attribute__((aligned(32)));static u16 g_pp_y3_v[256] __attribute__((aligned(32)));static u32 g_pp_x3[256] __attribute__((aligned(32)));static u32 g_pp_y3[128] __attribute__((aligned(32)));static u32 g_pp_img[8] __attribute__((aligned(32)));static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit,g_pp_wf_wit_b1,g_pp_wf_wit_b2,g_pp_wf_wit_b3,g_p1_b01,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;static u32 g_pp_core_me4_2q,g_pp_core_ve4_2q;
#define B31_DK g_pp_dk
#define R42_DW17 g_pp_dw_m1
#define R42_DW16 g_pp_dw_m2
#define R42_DW15 g_pp_dw_m3
#define R42_DW14 g_pp_dw_m4
#define R42_DW13 g_pp_dw_m5
#define R42_DW12 g_pp_dw_m6
#define R42_DW11 g_pp_dw_m7
#define R42_DW6 0x00007d20u
#define R42_T7_WT1(b01) ((R42_DW15-((((u32)(b01)>>1u)<<21u)|(((u32)(b01)&1u)<<25u)))+R42_DW6)
#define R42_W6_WIT g_pp_wf_wit
#define R42_W18_REF g_pp_w_ref
#define R42_W17_L g_pp_w_m1
#define RING_CA g_pp_ring_ca
#define RING_CE g_pp_ring_ce
#define RING_APM g_pp_ring_apm
#define CORE_XA g_pp_core_xa
#define CORE_ME4_1Q g_pp_core_me4
#define CORE_VE4_1Q g_pp_core_ve4
#define CORE_ME4_2Q g_pp_core_me4_2q
#define CORE_VE4_2Q g_pp_core_ve4_2q
#define CORE_M_A19 g_pp_core_m_a19
#define CORE_A1_19 g_pp_core_a1_19
#define CORE_A2_19 g_pp_core_a2_19
#define CORE_M_E20 g_pp_core_m_e20
#define CORE_E1_20 g_pp_core_e1_20
#define CORE_E2_20 g_pp_core_e2_20
#define CORE_M_E19 g_pp_core_m_e19
#define CORE_E1_19 g_pp_core_e1_19
#define CORE_E2_19 g_pp_core_e2_19
#define CORE_DE18 g_pp_core_de18
#define CG25_C0M g_pp_cg25_mask_u0
#define CG25_C0V g_pp_cg25_val_u0
#define CG25_C2M g_pp_cg25_mask_u2
#define CG25_C2V g_pp_cg25_val_u2
#define CG25_C4V g_pp_cg25_mask_u4
static u32 g_pp_dw7_p0,g_pp_dw7_p1,g_pp_dw7_p2,g_pp_dw7_p3;static u32 g_pp_w7_p0,g_pp_w7_p1,g_pp_w7_p2,g_pp_w7_p3;static u32 g_pp_d13[4] __attribute__((aligned(32)));static u32 g_pp_w18[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj0[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj1[4] __attribute__((aligned(32)));static u32 g_pp_w14_t[64] __attribute__((aligned(32)));static u32 g_pp_d14_t8[8] __attribute__((aligned(32)));static u32 g_pp_wf_wit_t8[32] __attribute__((aligned(32)));static u32 g_p1_d13_id=0u,g_p1_f14_idx=0u,g_p1_f6=0u,g_p1_s9=0u;
static u32 g_p1_rh_t0,g_p1_rh_t1,g_p1_rh_t2,g_p1_rh_t3,g_p1_rh_t4,g_p1_rh_t5,g_p1_rh_t6,g_p1_rh_t7;
static u32 g_pp_d14_s0,g_pp_d14_s1,g_pp_d14_s2,g_pp_d14_s3,g_pp_d14_s4,g_pp_d14_s5,g_pp_d14_s6,g_pp_d14_s7;
static u32 g_pp_w14_s00,g_pp_w14_s01,g_pp_w14_s02,g_pp_w14_s03,g_pp_w14_s04,g_pp_w14_s05;
static u32 g_pp_w14_s10,g_pp_w14_s11,g_pp_w14_s12,g_pp_w14_s13,g_pp_w14_s14,g_pp_w14_s15;
static u32 g_pp_w14_s20,g_pp_w14_s21,g_pp_w14_s22,g_pp_w14_s23,g_pp_w14_s24,g_pp_w14_s25;
static u32 g_pp_w14_s30,g_pp_w14_s31,g_pp_w14_s32,g_pp_w14_s33,g_pp_w14_s34,g_pp_w14_s35;
static u32 g_pp_w14_s40,g_pp_w14_s41,g_pp_w14_s42,g_pp_w14_s43,g_pp_w14_s44,g_pp_w14_s45;
static u32 g_pp_w14_s50,g_pp_w14_s51,g_pp_w14_s52,g_pp_w14_s53,g_pp_w14_s54,g_pp_w14_s55;
static u32 g_pp_w14_s60,g_pp_w14_s61,g_pp_w14_s62,g_pp_w14_s63,g_pp_w14_s64,g_pp_w14_s65;
static u32 g_pp_w14_s70,g_pp_w14_s71,g_pp_w14_s72,g_pp_w14_s73,g_pp_w14_s74,g_pp_w14_s75;
#define R42_K6_SUP g_pp_k6_sup
static u32 g_p1_el_b10,g_p1_el_b11,g_p1_el_b01_0,g_p1_el_b01_1,g_p1_el_b01_2,g_p1_el_b01_3,g_p1_rh_b10,g_p1_rh_b11,g_p1_rh_b01_0,g_p1_rh_b01_1,g_p1_rh_b01_2,g_p1_rh_b01_3;
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#ifndef P1_WIN_BLOCKS
#endif
#ifndef P1_WIN_TRIALS
#endif
#ifndef P1_OUT_CAP_PFX15
#endif
#ifndef P1_WIN_CAP_PFX15
#endif
#ifndef P1_CAP_F14
#define P1_CS_INIT_V3 0x00002000u
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS 70368744177664ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB 17179869184ULL
#endif
#define P1_SUB_CAP_Q_HI 37334833874026992ULL
#define P1_SUB_CAP_P17_HI 70808260316923272ULL
#define P1_SUB_CAP_P18_HI 106354032202102912ULL
#define P1_SUB_CAP_EX1_HI 108235115397711392ULL
#define P1_SUB_CAP_B20_HI 11311008607247952ULL
#define P1_SUB_CAP_EQ17 5966748777558993ULL
#define P1_SUB_CAP_F13_P 54850275766042832ULL
#define P1_SUB_CAP_F13_EX 71634551221680656ULL
#define P1_CAP_F14 4900000000000000000ULL
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 710000000000000000ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11 768000000000000000ULL
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12 32u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 768000000000000000ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 768000000000000000ULL
#endif
#ifndef P1_CAP_R8
#define P1_CAP_R8 6140000000000000000ULL
#endif
#ifndef P1_CAP_F7
#define P1_CAP_F7 18000000000000000000ULL
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST 4096u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 8u
#endif
#define R42_WIN_DRAWS 65536ULL
#define R42_K_MACRO 262144u
#define R42_MAX_CORES 95u
#define R42_CORE_BANK 96u
#define R42_CAP_W7_MACRO 360000000u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_S1_MACRO 820000000000ULL
#define R42_CAP_S2A_MACRO 411000000000ULL
#define R42_CAP_S2B_MACRO 155000000000ULL
#define R42_CAP_S3_MACRO 77900000000ULL
#define R42_CAP_S4A1_MACRO 26700000000ULL
#define R42_CAP_S4A2_MACRO 11900000000ULL
#define R42_CAP_S4B_MACRO 3150000000ULL
#define R42_CAP_S4C_MACRO 508000000ULL
#define R42_CAP_F67_MACRO 360000000u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 1024ULL
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 444066968317ULL
#define R42_G_MACRO_HI 194357273748ULL
#define R42_G_MACRO_LO 16975474370442952705ULL
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K_0 0x428a2f98u
#define SHA256_K_1 0x71374491u
#define SHA256_K_2 0xb5c0fbcfu
#define SHA256_K_3 0xe9b5dba5u
#define SHA256_K_4 0x3956c25bu
#define SHA256_K_5 0x59f111f1u
#define SHA256_K_6 0x923f82a4u
#define SHA256_K_7 0xab1c5ed5u
#define SHA256_K_8 0xd807aa98u
#define SHA256_K_9 0x12835b01u
#define SHA256_K_10 0x243185beu
#define SHA256_K_11 0x550c7dc3u
#define SHA256_K_12 0x72be5d74u
#define SHA256_K_13 0x80deb1feu
#define SHA256_K_14 0x9bdc06a7u
#define SHA256_K_15 0xc19bf174u
#define SHA256_K_16 0xe49b69c1u
#define SHA256_K_17 0xefbe4786u
#define SHA256_K_18 0x0fc19dc6u
#define SHA256_K_19 0x240ca1ccu
#define SHA256_K_20 0x2de92c6fu
#define SHA256_K_21 0x4a7484aau
#define SHA256_K_22 0x5cb0a9dcu
#define SHA256_K_23 0x76f988dau
#define SHA256_K_24 0x983e5152u
#define SHA256_K_25 0xa831c66du
#define SHA256_K_26 0xb00327c8u
#define SHA256_K_27 0xbf597fc7u
#define SHA256_K_28 0xc6e00bf3u
#define SHA256_K_29 0xd5a79147u
#define SHA256_K_30 0x06ca6351u
#define SHA256_K_31 0x14292967u
#define SHA256_K_32 0x27b70a85u
#define SHA256_K_33 0x2e1b2138u
#define SHA256_K_34 0x4d2c6dfcu
#define SHA256_K_35 0x53380d13u
#define SHA256_K_36 0x650a7354u
#define SHA256_K_37 0x766a0abbu
#define SHA256_K_38 0x81c2c92eu
#define SHA256_K_39 0x92722c85u
#define SHA256_K_40 0xa2bfe8a1u
#define SHA256_K_41 0xa81a664bu
#define IMG_DS1_4 0xffe05000u
#define IMG_DS1_5 0xffdfd000u
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,b01,d13_id,f14_idx;}f14_surv_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");static f14_surv_t g_surv_f14;
#define P1_CAP_RCH_HI 28ULL
static u64 g_win_rch_hi=0ULL,g_win_rch_lo=0ULL;static u64 g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;static u32 g_p1_win_done=0u;static u32 g_p1_dw11=0u;
static union {
  struct {
    u32 ht_k[32768] __attribute__((aligned(32)));
    u16 ht_c[32768] __attribute__((aligned(32)));
    u32 ht_ab[32768] __attribute__((aligned(32)));
  } p0;
  struct {
    struct {
      u64 KEY[96] __attribute__((aligned(32)));
      u32 C7B[96] __attribute__((aligned(32)));
      u32 DW7[96] __attribute__((aligned(32)));
      u32 C6B[96] __attribute__((aligned(32)));
      u32 CGIV[96] __attribute__((aligned(32)));
      u32 M54X[96] __attribute__((aligned(32)));
      u32 CH54B[96] __attribute__((aligned(32)));
      u32 CH54X[96] __attribute__((aligned(32)));
      u32 S6_0[96] __attribute__((aligned(32)));
      u32 S6_1[96] __attribute__((aligned(32)));
      u32 S6_2[96] __attribute__((aligned(32)));
      u32 S6_3[96] __attribute__((aligned(32)));
      u32 S6_4[96] __attribute__((aligned(32)));
      u32 S6_5[96] __attribute__((aligned(32)));
      u32 S6_6[96] __attribute__((aligned(32)));
      u32 S6_7[96] __attribute__((aligned(32)));
      u32 WL_6[96] __attribute__((aligned(32)));
      u32 WL_7[96] __attribute__((aligned(32)));
      u32 WL_8[96] __attribute__((aligned(32)));
      u32 WL_9[96] __attribute__((aligned(32)));
      u32 WL_10[96] __attribute__((aligned(32)));
      u32 WL_11[96] __attribute__((aligned(32)));
      u32 WL_12[96] __attribute__((aligned(32)));
      u32 WL_13[96] __attribute__((aligned(32)));
      u32 WL_14[96] __attribute__((aligned(32)));
      u32 WL_15[96] __attribute__((aligned(32)));
      u32 W16[96] __attribute__((aligned(32)));
      u32 WR_8[96] __attribute__((aligned(32)));
      u32 WR_9[96] __attribute__((aligned(32)));
      u32 WR_10[96] __attribute__((aligned(32)));
      u32 L17_0[96] __attribute__((aligned(32)));
      u32 L17_1[96] __attribute__((aligned(32)));
      u32 L17_2[96] __attribute__((aligned(32)));
      u32 L17_3[96] __attribute__((aligned(32)));
      u32 L17_4[96] __attribute__((aligned(32)));
      u32 L17_5[96] __attribute__((aligned(32)));
      u32 L17_6[96] __attribute__((aligned(32)));
      u32 L17_7[96] __attribute__((aligned(32)));
      u8 B01[96] __attribute__((aligned(32)));
      u8 D13_ID[96] __attribute__((aligned(32)));
    } c;
    w256_u32_t r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
    w256_u32_t r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));
    w256_u32_t s3_union[16] __attribute__((aligned(32)));
    w256_u64_t ext_reach[64] __attribute__((aligned(32)));
    w256_u64_t ext_valid[64] __attribute__((aligned(32)));
    w256_u8_t  ext_stk_su[64] __attribute__((aligned(32)));
    w256_u8_t  s3_dw_hi[16] __attribute__((aligned(32)));
    w256_u8_t  s3_k_lo[16] __attribute__((aligned(32)));
    w256_u8_t  s3_chd[16] __attribute__((aligned(32)));
    w256_u8_t  s3_s0L_b[16] __attribute__((aligned(32)));
    w256_u8_t  s3_s0R_b[16] __attribute__((aligned(32)));
    w256_u1_t  s3_dp[128] __attribute__((aligned(32)));
    w256_u1_t  s3_valid[128] __attribute__((aligned(32)));
    w256_u8_t  s3_stk_st[64] __attribute__((aligned(32)));
    w256_u8_t  s3_stk_u[64] __attribute__((aligned(32)));
    w256_u32_t s3_stk_acc[64] __attribute__((aligned(32)));
  } p12;
} g_arena __attribute__((aligned(32)));
_Static_assert(sizeof(g_arena.p12) <= sizeof(g_arena.p0), "g_c_*+g_r13_buf fit inside dead g_pp_ht_*");
_Static_assert((sizeof(g_arena.p0.ht_k) % 32u) == 0u && (sizeof(g_arena.p0.ht_c) % 32u) == 0u, "g_pp_ht_* 32B aligned");
#define g_pp_ht_k g_arena.p0.ht_k
#define g_pp_ht_c g_arena.p0.ht_c
#define g_pp_ht_ab g_arena.p0.ht_ab
#define g_c_KEY g_arena.p12.c.KEY
#define g_c_C7B g_arena.p12.c.C7B
#define g_c_DW7 g_arena.p12.c.DW7
#define g_c_C6B g_arena.p12.c.C6B
#define g_c_CGIV g_arena.p12.c.CGIV
#define g_c_M54X g_arena.p12.c.M54X
#define g_c_CH54B g_arena.p12.c.CH54B
#define g_c_CH54X g_arena.p12.c.CH54X
#define g_c_S6_0 g_arena.p12.c.S6_0
#define g_c_S6_1 g_arena.p12.c.S6_1
#define g_c_S6_2 g_arena.p12.c.S6_2
#define g_c_S6_3 g_arena.p12.c.S6_3
#define g_c_S6_4 g_arena.p12.c.S6_4
#define g_c_S6_5 g_arena.p12.c.S6_5
#define g_c_S6_6 g_arena.p12.c.S6_6
#define g_c_S6_7 g_arena.p12.c.S6_7
#define g_c_WL_6 g_arena.p12.c.WL_6
#define g_c_WL_7 g_arena.p12.c.WL_7
#define g_c_WL_8 g_arena.p12.c.WL_8
#define g_c_WL_9 g_arena.p12.c.WL_9
#define g_c_WL_10 g_arena.p12.c.WL_10
#define g_c_WL_11 g_arena.p12.c.WL_11
#define g_c_WL_12 g_arena.p12.c.WL_12
#define g_c_WL_13 g_arena.p12.c.WL_13
#define g_c_WL_14 g_arena.p12.c.WL_14
#define g_c_WL_15 g_arena.p12.c.WL_15
#define g_c_W16 g_arena.p12.c.W16
#define g_c_WR_8 g_arena.p12.c.WR_8
#define g_c_WR_9 g_arena.p12.c.WR_9
#define g_c_WR_10 g_arena.p12.c.WR_10
#define g_c_L17_0 g_arena.p12.c.L17_0
#define g_c_L17_1 g_arena.p12.c.L17_1
#define g_c_L17_2 g_arena.p12.c.L17_2
#define g_c_L17_3 g_arena.p12.c.L17_3
#define g_c_L17_4 g_arena.p12.c.L17_4
#define g_c_L17_5 g_arena.p12.c.L17_5
#define g_c_L17_6 g_arena.p12.c.L17_6
#define g_c_L17_7 g_arena.p12.c.L17_7
#define g_c_B01 g_arena.p12.c.B01
#define g_c_D13_ID g_arena.p12.c.D13_ID
#define g_r13_buf g_arena.p12.r13_buf
#define g_r12_buf g_arena.p12.r12_buf
#define g_s3_union g_arena.p12.s3_union
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[8])
#define g_ext_reach g_arena.p12.ext_reach
#define g_ext_valid g_arena.p12.ext_valid
#define g_ext_stk_su g_arena.p12.ext_stk_su
#define g_s3_dw_hi g_arena.p12.s3_dw_hi
#define g_s3_k_lo g_arena.p12.s3_k_lo
#define g_s3_chd g_arena.p12.s3_chd
#define g_s3_s0L_b g_arena.p12.s3_s0L_b
#define g_s3_s0R_b g_arena.p12.s3_s0R_b
#define g_s3_dp g_arena.p12.s3_dp
#define g_s3_valid g_arena.p12.s3_valid
#define g_s3_stk_st g_arena.p12.s3_stk_st
#define g_s3_stk_u g_arena.p12.s3_stk_u
#define g_s3_stk_acc g_arena.p12.s3_stk_acc
static u32 g_ncores=0u;static u64 g_p2_live[2] __attribute__((aligned(32)));static u64 g_p2_b0[2] __attribute__((aligned(32)));static u64 g_p2_b1[2] __attribute__((aligned(32)));static u64 g_p2_f6[2] __attribute__((aligned(32)));static u64 g_p2_f11[2] __attribute__((aligned(32)));static u64 g_p2_f9[2] __attribute__((aligned(32)));static u32 g_macro_n_w7=0u,g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;static u32 g_macro_s1_open=0u,g_macro_s2a_open=0u,g_macro_s2b_open=0u,g_macro_s3_open=0u,g_macro_s4a1_open=0u,g_macro_s4a2_open=0u,g_macro_s4b_open=0u,g_macro_s4c_open=0u,g_macro_w7_open=0u;
static u64 g_macro_n_s1=0ULL,g_macro_n_s2a=0ULL,g_macro_n_s2b=0ULL,g_macro_n_s3=0ULL,g_macro_n_s4a1=0ULL,g_macro_n_s4a2=0ULL,g_macro_n_s4b=0ULL,g_macro_n_s4c=0ULL;

static u32 g_p2_b0_c0=0u,g_p2_b0_c1=0u,g_p2_b0_c2=0u;
u8 g_r42_out_m0[128];u8 g_r42_out_m1[128];u32 g_r42_found=0u;
#define LOCAL_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
LOCAL_INLINE u32 rr32_1(u32 x){
return(x>>1u)|(x<<31u);}
LOCAL_INLINE u32 rl32_1(u32 x){
return(x<<1u)|(x>>31u);}
LOCAL_INLINE u32 S0(u32 x){
return((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
LOCAL_INLINE u32 S1(u32 x){
return((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
LOCAL_INLINE u32 s0(u32 x){
return((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
LOCAL_INLINE u32 s1(u32 x){
return((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
LOCAL_INLINE u32 CH(u32 e,u32 f,u32 g){
return g^(e&(f^g));}
LOCAL_INLINE u32 MAJ(u32 a,u32 b,u32 c){
return(a&(b|c))|(b&c);}
LOCAL_INLINE u32 ds0_add(u32 w,u32 d){
return s0(w+d)-s0(w);}
LOCAL_INLINE u32 ds1_add(u32 w,u32 d){
return s1(w+d)-s1(w);}
LOCAL_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;return x32&1u;}
LOCAL_INLINE u32 bit_u32_const(u32 x,u32 idx){
u32 v=((idx>>4u)&1u)?(x>>16u):x;v=((idx>>3u)&1u)?(v>>8u):v;v=((idx>>2u)&1u)?(v>>4u):v;v=((idx>>1u)&1u)?(v>>2u):v;return((idx&1u)?(v>>1u):v)&1u;}
LOCAL_NOINLINE u32 bit_u32_p1_rch(u32 x,u32 idx){
return bit_u32_const(x,idx);}
LOCAL_NOINLINE u32 bit_u32_p0(u32 x,u32 idx){
return bit_u32_const(x,idx);}
LOCAL_INLINE u32 onehot_u32_5b(u32 idx){
u32 b0=idx&1u,p0=(b0^1u)|(b0<<1u),b1=(idx>>1u)&1u,p1=b1?(p0<<2u):p0,b2=(idx>>2u)&1u,p2=b2?(p1<<4u):p1,b3=(idx>>3u)&1u,p3=b3?(p2<<8u):p2,b4=(idx>>4u)&1u;return b4?(p3<<16u):p3;}
LOCAL_NOINLINE u32 onehot_u32_p0(u32 idx){
return onehot_u32_5b(idx);}
LOCAL_INLINE u64 onehot_u64_6b(u32 idx){
u32 p=onehot_u32_5b(idx);return((idx>>5u)&1u)?(((u64)p)<<32u):(u64)p;}
LOCAL_INLINE u32 bool_mux2_1b(u32 s,u32 a0,u32 a1){
return a0^(s&(a1^a0));}
LOCAL_INLINE u32 bool_mux4_1b(u32 s1,u32 s0,u32 a00,u32 a01,u32 a10,u32 a11){
return bool_mux2_1b(s1,bool_mux2_1b(s0,a00,a01),bool_mux2_1b(s0,a10,a11));}
LOCAL_INLINE u32 bool_mux8_1b(u32 s2,u32 s1,u32 s0,u32 a0,u32 a1,u32 a2,u32 a3,u32 a4,u32 a5,u32 a6,u32 a7){
return bool_mux2_1b(s2,bool_mux4_1b(s1,s0,a0,a1,a2,a3),bool_mux4_1b(s1,s0,a4,a5,a6,a7));}
LOCAL_INLINE u32 bool_mux8_hi12_1b(u32 idx,u32 a0,u32 a1,u32 a2,u32 a3,u32 a4,u32 a5,u32 a6,u32 a7){
u32 s0=idx&1u,s1=(idx>>1u)&1u,s2=(idx>>2u)&1u,r=0u;
r|=(bool_mux8_1b(s2,s1,s0,(a0>>20u)&1u,(a1>>20u)&1u,(a2>>20u)&1u,(a3>>20u)&1u,(a4>>20u)&1u,(a5>>20u)&1u,(a6>>20u)&1u,(a7>>20u)&1u)<<20u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>21u)&1u,(a1>>21u)&1u,(a2>>21u)&1u,(a3>>21u)&1u,(a4>>21u)&1u,(a5>>21u)&1u,(a6>>21u)&1u,(a7>>21u)&1u)<<21u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>22u)&1u,(a1>>22u)&1u,(a2>>22u)&1u,(a3>>22u)&1u,(a4>>22u)&1u,(a5>>22u)&1u,(a6>>22u)&1u,(a7>>22u)&1u)<<22u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>23u)&1u,(a1>>23u)&1u,(a2>>23u)&1u,(a3>>23u)&1u,(a4>>23u)&1u,(a5>>23u)&1u,(a6>>23u)&1u,(a7>>23u)&1u)<<23u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>24u)&1u,(a1>>24u)&1u,(a2>>24u)&1u,(a3>>24u)&1u,(a4>>24u)&1u,(a5>>24u)&1u,(a6>>24u)&1u,(a7>>24u)&1u)<<24u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>25u)&1u,(a1>>25u)&1u,(a2>>25u)&1u,(a3>>25u)&1u,(a4>>25u)&1u,(a5>>25u)&1u,(a6>>25u)&1u,(a7>>25u)&1u)<<25u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>26u)&1u,(a1>>26u)&1u,(a2>>26u)&1u,(a3>>26u)&1u,(a4>>26u)&1u,(a5>>26u)&1u,(a6>>26u)&1u,(a7>>26u)&1u)<<26u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>27u)&1u,(a1>>27u)&1u,(a2>>27u)&1u,(a3>>27u)&1u,(a4>>27u)&1u,(a5>>27u)&1u,(a6>>27u)&1u,(a7>>27u)&1u)<<27u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>28u)&1u,(a1>>28u)&1u,(a2>>28u)&1u,(a3>>28u)&1u,(a4>>28u)&1u,(a5>>28u)&1u,(a6>>28u)&1u,(a7>>28u)&1u)<<28u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>29u)&1u,(a1>>29u)&1u,(a2>>29u)&1u,(a3>>29u)&1u,(a4>>29u)&1u,(a5>>29u)&1u,(a6>>29u)&1u,(a7>>29u)&1u)<<29u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>30u)&1u,(a1>>30u)&1u,(a2>>30u)&1u,(a3>>30u)&1u,(a4>>30u)&1u,(a5>>30u)&1u,(a6>>30u)&1u,(a7>>30u)&1u)<<30u);
r|=(bool_mux8_1b(s2,s1,s0,(a0>>31u)&1u,(a1>>31u)&1u,(a2>>31u)&1u,(a3>>31u)&1u,(a4>>31u)&1u,(a5>>31u)&1u,(a6>>31u)&1u,(a7>>31u)&1u)<<31u);
return r;}
LOCAL_INLINE u32 bool_mux8_u32(u32 idx,u32 a0,u32 a1,u32 a2,u32 a3,u32 a4,u32 a5,u32 a6,u32 a7){
u32 s0=idx&1u,s1=(idx>>1u)&1u,s2=(idx>>2u)&1u,m0=s0?a1:a0,m1=s0?a3:a2,m2=s0?a5:a4,m3=s0?a7:a6,q0=s1?m1:m0,q1=s1?m3:m2;return s2?q1:q0;}
LOCAL_INLINE void sha256_round(u32*a,u32*b,u32*c,u32*d,u32*e,u32*f,u32*g,u32*h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}typedef struct{u32 w[8];}state8_t;typedef struct{u32 w[16];}blk16_t;static u64 g_rng_ctr_0,g_rng_ctr_1,g_rng_ctr_2,g_rng_ctr_3;static u64 g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3;
static u64 g_ts_0,g_ts_1,g_ts_2,g_ts_3,g_ts_4,g_ts_5,g_ts_6;static u64 g_ts_7,g_ts_8,g_ts_9,g_ts_10,g_ts_11,g_ts_12,g_ts_13;static u64 g_ts_14,g_ts_15,g_ts_16,g_ts_17,g_ts_18,g_ts_19,g_ts_20,g_ts_21,g_ts_22,g_ts_23,g_ts_24;
#define TS_RL1(x) (((x) << 1u) | ((x) >> 63u))
#define TS_RHO_PI_CHI(rc) do { \
_b0=_k0;_b10=(((_k1)<<1u)|((_k1)>>63u));_b20=(((_k2)<<62u)|((_k2)>>2u));_b5=(((_k3)<<28u)|((_k3)>>36u));_b15=(((_k4)<<27u)|((_k4)>>37u));\
_b16=(((_k5)<<36u)|((_k5)>>28u));_b1=(((_k6)<<44u)|((_k6)>>20u));_b11=(((_k7)<<6u)|((_k7)>>58u));_b21=(((_k8)<<55u)|((_k8)>>9u));_b6=(((_k9)<<20u)|((_k9)>>44u));\
_b7=(((_k10)<<3u)|((_k10)>>61u));_b17=(((_k11)<<10u)|((_k11)>>54u));_b2=(((_k12)<<43u)|((_k12)>>21u));_b12=(((_k13)<<25u)|((_k13)>>39u));_b22=(((_k14)<<39u)|((_k14)>>25u));\
_b23=(((_k15)<<41u)|((_k15)>>23u));_b8=(((_k16)<<45u)|((_k16)>>19u));_b18=(((_k17)<<15u)|((_k17)>>49u));_b3=(((_k18)<<21u)|((_k18)>>43u));_b13=(((_k19)<<8u)|((_k19)>>56u));\
_b14=(((_k20)<<18u)|((_k20)>>46u));_b24=(((_k21)<<2u)|((_k21)>>62u));_b9=(((_k22)<<61u)|((_k22)>>3u));_b19=(((_k23)<<56u)|((_k23)>>8u));_b4=(((_k24)<<14u)|((_k24)>>50u));\
_k0=_b0^((~_b1)&_b2);_k1=_b1^((~_b2)&_b3);_k2=_b2^((~_b3)&_b4);_k3=_b3^((~_b4)&_b0);_k4=_b4^((~_b0)&_b1);\
_k5=_b5^((~_b6)&_b7);_k6=_b6^((~_b7)&_b8);_k7=_b7^((~_b8)&_b9);_k8=_b8^((~_b9)&_b5);_k9=_b9^((~_b5)&_b6);\
_k10=_b10^((~_b11)&_b12);_k11=_b11^((~_b12)&_b13);_k12=_b12^((~_b13)&_b14);_k13=_b13^((~_b14)&_b10);_k14=_b14^((~_b10)&_b11);\
_k15=_b15^((~_b16)&_b17);_k16=_b16^((~_b17)&_b18);_k17=_b17^((~_b18)&_b19);_k18=_b18^((~_b19)&_b15);_k19=_b19^((~_b15)&_b16);\
_k20=_b20^((~_b21)&_b22);_k21=_b21^((~_b22)&_b23);_k22=_b22^((~_b23)&_b24);_k23=_b23^((~_b24)&_b20);_k24=_b24^((~_b20)&_b21);\
_k0^=(rc);\
}while(0)
#define TS_RND(rc) do { \
_tc0=_k0^_k5^_k10^_k15^_k20;_tc1=_k1^_k6^_k11^_k16^_k21;_tc2=_k2^_k7^_k12^_k17^_k22;_tc3=_k3^_k8^_k13^_k18^_k23;_tc4=_k4^_k9^_k14^_k19^_k24;\
_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);\
_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8^=_td3;_k9^=_td4;\
_k10^=_td0;_k11^=_td1;_k12^=_td2;_k13^=_td3;_k14^=_td4;_k15^=_td0;_k16^=_td1;_k17^=_td2;_k18^=_td3;_k19^=_td4;\
_k20^=_td0;_k21^=_td1;_k22^=_td2;_k23^=_td3;_k24^=_td4;\
TS_RHO_PI_CHI(rc);\
}while(0)
LOCAL_NOINLINE void bool_keccak_f1600_r1(u64 rc0){
u64 _k0=g_ts_0,_k1=g_ts_1,_k2=g_ts_2,_k3=g_ts_3,_k4=g_ts_4,_k5=g_ts_5,_k6=g_ts_6,_k7=g_ts_7,_k8=g_ts_8,_k9=g_ts_9,_k10=g_ts_10,_k11=g_ts_11,_k12=g_ts_12,_k13=g_ts_13,_k14=g_ts_14,_k15=g_ts_15,_k16=g_ts_16,_k17=g_ts_17,_k18=g_ts_18,_k19=g_ts_19,_k20=g_ts_20,_k21=g_ts_21,_k22=g_ts_22,_k23=g_ts_23,_k24=g_ts_24;u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4,_b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12,_b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;TS_RND(rc0);g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;g_ts_21=_k21;g_ts_22=_k22;g_ts_23=_k23;g_ts_24=_k24;}
LOCAL_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3){
u64 _k0=_r0,_k1=_r1,_k2=_r2,_k3=_r3,_k4=_c0,_k5=_c1,_k6=_c2,_k7=_c3;u64 _k8,_k9,_k10,_k11,_k12,_k13,_k14,_k15,_k16,_k17,_k18,_k19,_k20,_k21,_k22,_k23,_k24;u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4;u64 _b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12;u64 _b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;
_tc0=(_k0^_k5)^0x8000000000000000ULL;_tc1=_k1^_k6;_tc2=_k2^_k7;_tc3=_k3^0x1FULL;_tc4=_k4;_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8=_td3^0x1FULL;_k9=_td4;_k10=_td0;_k11=_td1;_k12=_td2;_k13=_td3;_k14=_td4;_k15=_td0;_k16=_td1;_k17=_td2;_k18=_td3;_k19=_td4;
_k20=_td0^0x8000000000000000ULL;_k21=_td1;_k22=_td2;_k23=_td3;_k24=_td4;TS_RHO_PI_CHI(0x000000008000808BULL);
g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;g_ts_21=_k21;g_ts_22=_k22;g_ts_23=_k23;g_ts_24=_k24;
bool_keccak_f1600_r1(0x800000000000008BULL);bool_keccak_f1600_r1(0x8000000000008089ULL);bool_keccak_f1600_r1(0x8000000000008003ULL);bool_keccak_f1600_r1(0x8000000000008002ULL);bool_keccak_f1600_r1(0x8000000000000080ULL);bool_keccak_f1600_r1(0x000000000000800AULL);bool_keccak_f1600_r1(0x800000008000000AULL);bool_keccak_f1600_r1(0x8000000080008081ULL);bool_keccak_f1600_r1(0x8000000000008080ULL);bool_keccak_f1600_r1(0x0000000080000001ULL);bool_keccak_f1600_r1(0x8000000080008008ULL);}
LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);g_rng_root_2=(u64)c4|((u64)c5<<32u);g_rng_root_3=(u64)c6|((u64)c7<<32u);}
LOCAL_NOINLINE void turboshake128_block_1344(void){
u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;u64 n0=c0+1ULL;u64 z0=(u64)(n0==0ULL);u64 n1=c1+z0;u64 z1=z0&(u64)(n1==0ULL);u64 n2=c2+z1;u64 z2=z1&(u64)(n2==0ULL);u64 n3=c3+z2;g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
#undef SHA256_CTR_COMP64_BODY
LOCAL_NOINLINE state8_t compress42_reg(state8_t cv,blk16_t blk){
u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R42_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt)=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kval));\
}while(0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41;R42_CSTEP(SHA256_K_16,w16,w14,w9,w1,w0);R42_CSTEP(SHA256_K_17,w17,w15,w10,w2,w1);R42_CSTEP(SHA256_K_18,w18,w16,w11,w3,w2);R42_CSTEP(SHA256_K_19,w19,w17,w12,w4,w3);R42_CSTEP(SHA256_K_20,w20,w18,w13,w5,w4);R42_CSTEP(SHA256_K_21,w21,w19,w14,w6,w5);R42_CSTEP(SHA256_K_22,w22,w20,w15,w7,w6);R42_CSTEP(SHA256_K_23,w23,w21,w16,w8,w7);
R42_CSTEP(SHA256_K_24,w24,w22,w17,w9,w8);R42_CSTEP(SHA256_K_25,w25,w23,w18,w10,w9);R42_CSTEP(SHA256_K_26,w26,w24,w19,w11,w10);R42_CSTEP(SHA256_K_27,w27,w25,w20,w12,w11);R42_CSTEP(SHA256_K_28,w28,w26,w21,w13,w12);R42_CSTEP(SHA256_K_29,w29,w27,w22,w14,w13);R42_CSTEP(SHA256_K_30,w30,w28,w23,w15,w14);R42_CSTEP(SHA256_K_31,w31,w29,w24,w16,w15);R42_CSTEP(SHA256_K_32,w32,w30,w25,w17,w16);R42_CSTEP(SHA256_K_33,w33,w31,w26,w18,w17);
R42_CSTEP(SHA256_K_34,w34,w32,w27,w19,w18);R42_CSTEP(SHA256_K_35,w35,w33,w28,w20,w19);R42_CSTEP(SHA256_K_36,w36,w34,w29,w21,w20);R42_CSTEP(SHA256_K_37,w37,w35,w30,w22,w21);R42_CSTEP(SHA256_K_38,w38,w36,w31,w23,w22);R42_CSTEP(SHA256_K_39,w39,w37,w32,w24,w23);R42_CSTEP(SHA256_K_40,w40,w38,w33,w25,w24);R42_CSTEP(SHA256_K_41,w41,w39,w34,w26,w25);
#undef R42_CSTEP
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}
LOCAL_INLINE void store_u32_be(u8*dst,u32 v){
dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}typedef struct{u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;u32 bA7L,bA7R,a109xL,a109xR;u32 AL9,AR9,EL13,ER13,rhs15;}r42v5g_outer_t;typedef struct{u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,wit,m_fix,v_fix;u64 card;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _t=_a^_b; (S)=_t^_c; (CO)=(_a&_b)|(_t&_c); } while (0)
LOCAL_INLINE u32 bool_bit_flip1(u32 b){
return b^1u;}
LOCAL_INLINE u32 bool_inc15(u32 x){
return(x+1u)&0x7FFFu;}
LOCAL_INLINE u32 bool_inc16(u32 x){
return(x+1u)&0xFFFFu;}
LOCAL_INLINE u32 bool_lfsr4(u32 x){
return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}
LOCAL_INLINE u32 bool_eq4_1(u32 x){
return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}
LOCAL_INLINE u32 bool_inc14(u32 x){
return(x+1u)&0x3FFFu;}
LOCAL_INLINE u32 bool_S0_64(u32 x){
return S0(x);}
LOCAL_INLINE u32 bool_S1_64(u32 x){
return S1(x);}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
static u32 g_f14_ca1,g_f14_ca2,g_f14_ce1,g_f14_ce2;static u32 g_f14_mar_b,g_f14_mar_x,g_f14_mal_b,g_f14_mal_x;static u32 g_f14_cer_b,g_f14_cer_e,g_f14_cel_b,g_f14_cel_e,g_f14_rhs14;static u32 g_f14_AL8,g_f14_AR8,g_f14_EL12,g_f14_ER12;static u32 g_f14_T1_11_L,g_f14_T1_11_R,g_f14_EL11_b,g_f14_ER11_b,g_f14_cw15,g_f14_cw16,g_f14_win_w14;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
LOCAL_INLINE u32 bool_el15_from_er15(u32 er15){
return er15^0x80000200u;}
LOCAL_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15){
return s1_er15^0x42110048u;}
LOCAL_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q){
return(cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}
LOCAL_INLINE u32 bool_pack_cx(u32 p,u32 q){
return((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}
LOCAL_INLINE u32 bool_shr12_keep_x(u32 pd){
return((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
LOCAL_INLINE u32 bool_adv_q(u32 q){
return((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}
LOCAL_INLINE u32 bool_inc19(u32 x){
return(x+1u)&0x7FFFFu;}
LOCAL_INLINE u32 bool_inc28(u32 x){
return(x+1u)&0xFFFFFFFu;}
LOCAL_INLINE u32 bool_inc29(u32 x){
return(x+1u)&0x1FFFFFFFu;}
LOCAL_INLINE u64 bool_inc36(u64 x){
return(x+1ULL)&0xFFFFFFFFFULL;}
LOCAL_INLINE u32 bool_f13_step_k(u32 st,u32 u,u32 b){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=bit_u32_const(g_f14_ca1,b)^b0,x1=bit_u32_const(g_f14_ca2,b)^b1,x2=bit_u32_const(g_f14_ce1,b)^b2,x3=bit_u32_const(g_f14_ce2,b)^b3;u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);u32 mR=bit_u32_const(g_f14_mar_b,b)^(bit_u32_const(g_f14_mar_x,b)&d0),mL=bit_u32_const(g_f14_mal_b,b)^(bit_u32_const(g_f14_mal_x,b)&d1);u32 cR=bit_u32_const(g_f14_cer_b,b)^(bit_u32_const(g_f14_cer_e,b)&d2),cL=bit_u32_const(g_f14_cel_b,b)^(bit_u32_const(g_f14_cel_e,b)&d3);
u32 rh=bit_u32_const(g_f14_rhs14,b)^1u,nmL=mL^1u,ncR=cR^1u;u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);u32 nc0=s2_^c1,u2=s2_&c1;u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
LOCAL_INLINE u32 bool_f13_step_0(u32 st,u32 u){
return bool_f13_step_k(st,u,0u);}
LOCAL_INLINE u32 bool_f13_step_w_0(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>0u)&1u,0u);}
LOCAL_INLINE u32 bool_f13_step_1(u32 st,u32 u){
return bool_f13_step_k(st,u,1u);}
LOCAL_INLINE u32 bool_f13_step_w_1(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>1u)&1u,1u);}
LOCAL_INLINE u32 bool_f13_step_2(u32 st,u32 u){
return bool_f13_step_k(st,u,2u);}
LOCAL_INLINE u32 bool_f13_step_w_2(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>2u)&1u,2u);}
LOCAL_INLINE u32 bool_f13_step_3(u32 st,u32 u){
return bool_f13_step_k(st,u,3u);}
LOCAL_INLINE u32 bool_f13_step_w_3(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>3u)&1u,3u);}
LOCAL_INLINE u32 bool_f13_step_4(u32 st,u32 u){
return bool_f13_step_k(st,u,4u);}
LOCAL_INLINE u32 bool_f13_step_w_4(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>4u)&1u,4u);}
LOCAL_INLINE u32 bool_f13_step_5(u32 st,u32 u){
return bool_f13_step_k(st,u,5u);}
LOCAL_INLINE u32 bool_f13_step_w_5(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>5u)&1u,5u);}
LOCAL_INLINE u32 bool_f13_step_6(u32 st,u32 u){
return bool_f13_step_k(st,u,6u);}
LOCAL_INLINE u32 bool_f13_step_w_6(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>6u)&1u,6u);}
LOCAL_INLINE u32 bool_f13_step_7(u32 st,u32 u){
return bool_f13_step_k(st,u,7u);}
LOCAL_INLINE u32 bool_f13_step_w_7(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>7u)&1u,7u);}
LOCAL_INLINE u32 bool_f13_step_8(u32 st,u32 u){
return bool_f13_step_k(st,u,8u);}
LOCAL_INLINE u32 bool_f13_step_w_8(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>8u)&1u,8u);}
LOCAL_INLINE u32 bool_f13_step_9(u32 st,u32 u){
return bool_f13_step_k(st,u,9u);}
LOCAL_INLINE u32 bool_f13_step_w_9(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>9u)&1u,9u);}
LOCAL_INLINE u32 bool_f13_step_10(u32 st,u32 u){
return bool_f13_step_k(st,u,10u);}
LOCAL_INLINE u32 bool_f13_step_w_10(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>10u)&1u,10u);}
LOCAL_INLINE u32 bool_f13_step_11(u32 st,u32 u){
return bool_f13_step_k(st,u,11u);}
LOCAL_INLINE u32 bool_f13_step_w_11(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>11u)&1u,11u);}
LOCAL_INLINE u32 bool_f13_step_12(u32 st,u32 u){
return bool_f13_step_k(st,u,12u);}
LOCAL_INLINE u32 bool_f13_step_w_12(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>12u)&1u,12u);}
LOCAL_INLINE u32 bool_f13_step_13(u32 st,u32 u){
return bool_f13_step_k(st,u,13u);}
LOCAL_INLINE u32 bool_f13_step_w_13(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>13u)&1u,13u);}
LOCAL_INLINE u32 bool_f13_step_14(u32 st,u32 u){
return bool_f13_step_k(st,u,14u);}
LOCAL_INLINE u32 bool_f13_step_w_14(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>14u)&1u,14u);}
LOCAL_INLINE u32 bool_f13_step_15(u32 st,u32 u){
return bool_f13_step_k(st,u,15u);}
LOCAL_INLINE u32 bool_f13_step_w_15(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>15u)&1u,15u);}
LOCAL_INLINE u32 bool_f13_step_16(u32 st,u32 u){
return bool_f13_step_k(st,u,16u);}
LOCAL_INLINE u32 bool_f13_step_w_16(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>16u)&1u,16u);}
LOCAL_INLINE u32 bool_f13_step_17(u32 st,u32 u){
return bool_f13_step_k(st,u,17u);}
LOCAL_INLINE u32 bool_f13_step_w_17(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>17u)&1u,17u);}
LOCAL_INLINE u32 bool_f13_step_18(u32 st,u32 u){
return bool_f13_step_k(st,u,18u);}
LOCAL_INLINE u32 bool_f13_step_w_18(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>18u)&1u,18u);}
LOCAL_INLINE u32 bool_f13_step_19(u32 st,u32 u){
return bool_f13_step_k(st,u,19u);}
LOCAL_INLINE u32 bool_f13_step_w_19(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>19u)&1u,19u);}
LOCAL_INLINE u32 bool_f13_step_20(u32 st,u32 u){
return bool_f13_step_k(st,u,20u);}
LOCAL_INLINE u32 bool_f13_step_w_20(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>20u)&1u,20u);}
LOCAL_INLINE u32 bool_f13_step_21(u32 st,u32 u){
return bool_f13_step_k(st,u,21u);}
LOCAL_INLINE u32 bool_f13_step_w_21(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>21u)&1u,21u);}
LOCAL_INLINE u32 bool_f13_step_22(u32 st,u32 u){
return bool_f13_step_k(st,u,22u);}
LOCAL_INLINE u32 bool_f13_step_w_22(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>22u)&1u,22u);}
LOCAL_INLINE u32 bool_f13_step_23(u32 st,u32 u){
return bool_f13_step_k(st,u,23u);}
LOCAL_INLINE u32 bool_f13_step_w_23(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>23u)&1u,23u);}
LOCAL_INLINE u32 bool_f13_step_24(u32 st,u32 u){
return bool_f13_step_k(st,u,24u);}
LOCAL_INLINE u32 bool_f13_step_w_24(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>24u)&1u,24u);}
LOCAL_INLINE u32 bool_f13_step_25(u32 st,u32 u){
return bool_f13_step_k(st,u,25u);}
LOCAL_INLINE u32 bool_f13_step_w_25(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>25u)&1u,25u);}
LOCAL_INLINE u32 bool_f13_step_26(u32 st,u32 u){
return bool_f13_step_k(st,u,26u);}
LOCAL_INLINE u32 bool_f13_step_w_26(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>26u)&1u,26u);}
LOCAL_INLINE u32 bool_f13_step_27(u32 st,u32 u){
return bool_f13_step_k(st,u,27u);}
LOCAL_INLINE u32 bool_f13_step_w_27(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>27u)&1u,27u);}
LOCAL_INLINE u32 bool_f13_step_28(u32 st,u32 u){
return bool_f13_step_k(st,u,28u);}
LOCAL_INLINE u32 bool_f13_step_w_28(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>28u)&1u,28u);}
LOCAL_INLINE u32 bool_f13_step_29(u32 st,u32 u){
return bool_f13_step_k(st,u,29u);}
LOCAL_INLINE u32 bool_f13_step_w_29(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>29u)&1u,29u);}
LOCAL_INLINE u32 bool_f13_step_30(u32 st,u32 u){
return bool_f13_step_k(st,u,30u);}
LOCAL_INLINE u32 bool_f13_step_w_30(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>30u)&1u,30u);}
LOCAL_INLINE u32 bool_f13_step_31(u32 st,u32 u){
return bool_f13_step_k(st,u,31u);}
LOCAL_INLINE u32 bool_f13_step_w_31(u32 st,u32 cw){
return bool_f13_step_k(st,(cw>>31u)&1u,31u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
LOCAL_NOINLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;u32 s0_=p1^p2,c_ab=p1&p2;u32 gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu;u32 g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu;u32 t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 p_odd32=p_odd|(p_odd<<16u);u32 t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);u32 is_O=O_lanes&p_odd32;
u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}return nxt;}
LOCAL_NOINLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}}u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);u32 m00=((~t2)&(~t1))&0xFFFFu,m01=((~t2)&t1)&0xFFFFu;u32 m10=(t2&(~t1))&0xFFFFu,m11=(t2&t1)&0xFFFFu;u32 c0=((~p_odd)&0xFFFFu)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));
u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);u32 c2=((~p_odd)&0xFFFFu)&mid;u32 c1=p_odd&mid;u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);}
LOCAL_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);
u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;u32 br_m=br?0xFFFFu:0u;u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u;u32 A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u;u32 B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u;u32 C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u;
u32 D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;st.cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;return st;}
LOCAL_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;return st;}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for(u32 b=0u;b<32u;b++)st=bw_step1_free_u32(st);
return(st.cur!=0ULL)?1u:0u;}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);g_ext_reach[b+1u].v=cur;
if(!cur)return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}u64 vnext=g_ext_reach[32].v;g_ext_valid[32].v=vnext;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;u64 rev=bw_lsb_rev_step_u32(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u32(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=g_ext_reach[b].v&rev;g_ext_valid[b].v=vnext;}
if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0].v=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){high_deg=1u;break;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==13u){
ok=(((ds0_add(w,g_pp_d13[g_p1_d13_id])+R42_DW12)&P1_FIBER_MASK)==0u)?1u:0u;}else if(fmode==12u){ok=(((ds0_add(w,R42_DW12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;}
if(ok&&cnt<out_cap)out_w[cnt++].v=w;
sp--;acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);continue;}u32 packed=(u32)g_ext_stk_su[sp].v;u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);}continue;}u32 s=packed&63u;g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp+1u].v,sw)){
sp++;g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}}}
if(high_deg||sp<=32u)return 0u;
return cnt;}
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt){
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;u8 dp[33],val[33],stk_s[33],stk_w[33];u32 stk_a[33];dp[0]=1u;
for(u32 i=0u;i<32u;i++){
u32 cur=(u32)dp[i],nxt=0u;u32 cr=bit_u32_p1_rch(cer_md,i),cl=bit_u32_p1_rch(cel,i);u32 c2=bit_u32_p1_rch(ec2,i),e2=bit_u32_p1_rch(ee2,i);u32 c1=bit_u32_p1_rch(ec1,i),e1=bit_u32_p1_rch(ee1,i);u32 rh=bit_u32_p1_rch(rhs,i);
for(u32 s=0u;s<8u;s++){
if(bit_u32_p1_rch(cur,s)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;nxt|=onehot_u32_5b((nbR<<2u)|(nbL<<1u)|nbr);}}}dp[i+1u]=(u8)nxt;
if(nxt==0u)return res;
}val[32]=dp[32];
for(u32 bk=0u;bk<32u;bk++){
u32 i=31u-bk,cur=(u32)dp[i],vn=(u32)val[i+1u],v=0u;u32 cr=bit_u32_p1_rch(cer_md,i),cl=bit_u32_p1_rch(cel,i);u32 c2=bit_u32_p1_rch(ec2,i),e2=bit_u32_p1_rch(ee2,i);u32 c1=bit_u32_p1_rch(ec1,i),e1=bit_u32_p1_rch(ee1,i);u32 rh=bit_u32_p1_rch(rhs,i);
for(u32 s=0u;s<8u;s++){
if(bit_u32_p1_rch(cur,s)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if(bit_u32_p1_rch(vn,ns)!=0u){v|=onehot_u32_5b(s);break;}
}}}val[i]=(u8)v;}
if(val[0]==0u)return res;
u32 sp=0u;stk_s[0]=0u;stk_w[0]=0u;stk_a[0]=0u;
for(;;){
if(g_win_rch_hi>=P1_CAP_RCH_HI){res.cap_hit=1u;return res;}
g_win_rch_lo++;
if(g_win_rch_lo==0ULL)g_win_rch_hi++;
if(sp==32u){
u32 w=stk_a[32];
if(((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w;return res;}
if(sp==0u)return res;
sp--;continue;}u32 wb=(u32)stk_w[sp];
if(wb>=2u){if(sp==0u)return res;sp--;continue;}
stk_w[sp]=(u8)(wb+1u);u32 s=(u32)stk_s[sp];u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;u32 tR=bit_u32_p1_rch(cer_md,sp)-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=bit_u32_p1_rch(cel,sp)-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=bit_u32_p1_rch(ec2,sp)^(bit_u32_p1_rch(ee2,sp)&uR);u32 chL=bit_u32_p1_rch(ec1,sp)^(bit_u32_p1_rch(ee1,sp)&uL);u32 tS=chR-chL-br;
if((tS&1u)==bit_u32_p1_rch(rhs,sp)){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if(bit_u32_p1_rch((u32)val[sp+1u],ns)!=0u){
stk_s[sp+1u]=(u8)ns;stk_w[sp+1u]=0u;stk_a[sp+1u]=stk_a[sp]|(wb?onehot_u32_5b(sp):0u);sp++;}}}}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;
for(u32 b=0u;b<11u;b++){
g_s3_dw_hi[b].v=(u8)(dw_sh&1u);g_s3_k_lo[b].v=(u8)(k_sh&1u);dw_sh>>=1u;k_sh>>=1u;}u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for(u32 step=0u;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;step++){
u32 lo=(step+start_lo)&0x3FFFFu;u32 r_sum=lo+dW_lo18;u32 r_lo18=r_sum&0x3FFFFu;u32 cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18));u32 chL=cL^(mL&(CEL-lo));u32 cr_t=chR,cl_t=chL;u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo18>>7u,wr3=r_lo18>>3u;
for(u32 b=0u;b<11u;b++){
g_s3_chd[b].v=(u8)(((cr_t&1u)<<1u)|(cl_t&1u));g_s3_s0L_b[b].v=(u8)((wl7^wl3)&1u);g_s3_s0R_b[b].v=(u8)((wr7^wr3)&1u);cr_t>>=1u;cl_t>>=1u;wl7>>=1u;wl3>>=1u;wr7>>=1u;wr3>>=1u;}
for(u32 b=0u;b<12u;b++){
for(u32 s=0u;s<8u;s++){
u32 idx=(b<<3u)|s;g_s3_dp[idx].v=0u;g_s3_valid[idx].v=0u;}}u32 init_s=(cw18<<2u)|2u;g_s3_dp[init_s].v=1u;
for(u32 b=0u;b<11u;b++){
u32 chb=(u32)g_s3_chd[b].v;u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);g_s3_dp[((b+1u)<<3u)|ns].v=1u;}}}}}
for(u32 s=0u;s<8u;s++)g_s3_valid[(11u<<3u)|s].v=g_s3_dp[(11u<<3u)|s].v;
for(u32 bk=0u;bk<11u;bk++){
u32 b=10u-bk;u32 chb=(u32)g_s3_chd[b].v;u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v)g_s3_valid[(b<<3u)|s].v=1u;
}}}}}
if(g_s3_valid[init_s].v){
u32 sp=0u;g_s3_stk_st[0].v=(u8)init_s;g_s3_stk_u[0].v=0u;g_s3_stk_acc[0].v=0u;
for(;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;tot_it++){
if(sp==11u){
tot_leaves++;u32 hi11=g_s3_stk_acc[11].v>>21u;u32 base=lo|(hi11<<18u);
for(u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);u32 r=w+dW;u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt&&n_found<out_cap){
out_w[n_found++].v=w;}}sp--;continue;}u32 wb=(u32)g_s3_stk_u[sp].v;
if(wb>=2u){sp--;continue;}
g_s3_stk_u[sp].v=(u8)(wb+1u);u32 b=sp,s=(u32)g_s3_stk_st[sp].v;u32 cw=(s>>2u)&1u;u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 chb=(u32)g_s3_chd[b].v;u32 sum_u=6u+(s&3u)+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v){
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}
LOCAL_NOINLINE u32 pp_count_ds0(u32 d,u32 T);
LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y);
LOCAL_NOINLINE u32 pp_find_ds0_dfs(u32 d,u32 T,u32 use_T,u32 b,u32 c,u32 z,u32*wit_o){
if(b==32u){u32 dx=use_T?pp_s0inv_ch(z):z,g=use_T?z:s0(z),cc=dx^d;
if((cc&1u)||((((~d&~cc&(cc>>1u))|(d&cc&~(cc>>1u)))&0x7fffffffu)!=0u))return 0u;
u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))return 0u;
u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;
for(u32 i=0u;i<31u;i++){u32 db=bit_u32_p0(d,i),cb=bit_u32_p0(cc,i),cn=bit_u32_p0(cc,i+1u);if(db!=cb){piv[i]=onehot_u32_p0(i);rhs[i]=(u8)cn;}}
for(u32 i=0u;i<31u&&ok;i++){u32 tb=bit_u32_p0(T,i),cb=bit_u32_p0(cs,i),cn=bit_u32_p0(cs,i+1u);if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+i];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!bit_u32_p0(row,pb))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok){u32 w=0u;for(u32 i=0u;i<32u;i++)if(piv[i]){u32 mb=onehot_u32_p0(i),pr=piv[i]&~mb;
u32 par=0u,tm=pr&w;while(tm){par^=1u;tm&=tm-1u;}if((par^(u32)rhs[i])!=0u)w|=mb;}
if(ds0_add(w,d)==T){*wit_o=w;return 1u;}}return 0u;}
u32 val=use_T?T:d,ti=bit_u32_p0(val,b),ng=z|((ti^c)?onehot_u32_p0(b):0u);
if(b==31u)return pp_find_ds0_dfs(d,T,use_T,32u,0u,ng,wit_o);
if(ti==0u&&c==0u)return pp_find_ds0_dfs(d,T,use_T,b+1u,0u,ng,wit_o);
if(ti==1u&&c==1u)return pp_find_ds0_dfs(d,T,use_T,b+1u,1u,ng,wit_o);
if(pp_find_ds0_dfs(d,T,use_T,b+1u,0u,ng,wit_o))return 1u;
return pp_find_ds0_dfs(d,T,use_T,b+1u,1u,ng,wit_o);}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x);
LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7,u32 t7){
f7_res_t res={0u,0u,0u,0u,0ULL};
u32 card=pp_count_ds0(d7,t7);
if((u64)card<R42_F7_MIN_CARD)return res;
u32 use_T=(pp_naf_wt32(t7)<=pp_naf_wt32(d7))?1u:0u,wit=0u;
if(!pp_find_ds0_dfs(d7,t7,use_T,0u,0u,0u,&wit))return res;
res.ok=1u;res.card=(u64)card;res.wit=wit;res.m_fix=0u;res.v_fix=0u;return res;}
LOCAL_NOINLINE state8_t v42_rnd_p1(state8_t s,u32 w,u32 k){
u32 a=s.w[0],b=s.w[1],c=s.w[2],d=s.w[3],e=s.w[4],f=s.w[5],g=s.w[6],h=s.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w,k);state8_t r={{a,b,c,d,e,f,g,h}};return r;}
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id,u32 fi){
u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id],d14_v=g_pp_d14_t8[fi];u32 db_b=((b01>>1u)<<21u)|((b01&1u)<<25u),d15_b=R42_DW15-db_b,d6_b=R42_DW6;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};state8_t Ls={{S6[0],S6[1],S6[2],S6[3],S6[4],S6[5],S6[6],S6[7]}},Rs=Ls;
#define L Ls.w
#define R Rs.w
#define V42_STEP(kval, wl, wr) do { Ls=v42_rnd_p1(Ls,(wl),(kval)); Rs=v42_rnd_p1(Rs,(wr),(kval)); }while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);V42_STEP(SHA256_K_15,WL[15],WR[15]);V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);V42_STEP(SHA256_K_17,R42_W17_L,R42_W17_L+R42_DW17);
out_chk.L17[0]=L[0];out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];out_chk.L17[4]=L[4];out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);V42_STEP(SHA256_K_18,w18_v,w18_v+B31_DK);
#undef V42_STEP
u32 bad=0u;bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);bad|=((L[1]&CORE_XA)^RING_APM);bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);bad|=((L[3]^R[3])^B31_DK);bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);bad|=((L[7]-R[7])^CORE_DE18);
bad|=((L[0]-w18_v)^RING_CA)|((L[4]-w18_v)^RING_CE);bad|=cg_bad;
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;u32 w2=w18_v-s1(w16_core)-WL[11]-s0(w3);u32 w1=R42_W17_L-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29],MR[29];ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];u32 sbad=0u;sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],d14_v)+d13_v;u32 f14_ok=((((y14+im0_v)&P1_FIBER_MASK)==0u)||(((y14+im1_v)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],d6_b)+d14_v)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],WR[7]-WL[7])-R42_T7_WT1(b01))&P1_FIBER_MASK;sbad|=(ds0_add(WL[15],d15_b)+d14_v)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
#undef L
#undef R
out_chk.ok=1u;return out_chk;}
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){
f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id],fi=sv.f14_idx,d14_v=g_pp_d14_t8[fi];g_p1_d13_id=d13_id;u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+d14_v);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 db_b=((sv.b01>>1u)<<21u)|((sv.b01&1u)<<25u),d15_b=R42_DW15-db_b,d6_b=R42_DW6;u32 w6_b=g_pp_wf_wit_t8[(fi<<2u)|sv.b01];u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,d14_v);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+d13_v);u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);g_p1_dw11=dW11;u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-R42_DW12,CE8_L-T1_8_L,CE8_R-R42_DW12,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+R42_DW12);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
g_win_n_r11++;u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-d6_b-dW10;root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11);
if(!r11.ok)continue;
u32 w11=r11.w;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);u32 A3=EL7-T1_7_L;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=d6_b)continue;
if(g_win_n_r10>=P1_CAP_R10)continue;
g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;root1_t r10=find_rch_exact(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10);
if(!r10.ok)continue;
u32 w10=r10.w;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
if((ER6-EL6)!=d6_b)continue;
u32 rhs8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6));u32 A2=EL6-T1_6_L;u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K_9;u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K_9;
if((CE5_R-CE5_L)!=dW9)continue;
g_win_n_s3++;u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+R42_DW17;u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,g_s3_w9,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r8<P1_CAP_R8&&!g_p1_win_done;j9++){
u32 w9=g_s3_w9[j9].v,w9_R=w9+dW9,dW8=0u-R42_DW17-ds0_add(w9,dW9);u32 E5=CE5_L-w9;u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,E5)-SHA256_K_8;u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,E5)-SHA256_K_8;
if((CE4_R-CE4_L)!=dW8)continue;
g_win_n_r8++;u32 K8=rhs8+R42_DW16;u32 nw8=scan_ch_s0_all(ER6,E5,EL6,E5,CE4_R,CE4_L,dW8,K8,sv.t4^0x9e3779b9u,g_s3_w8,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_f7<P1_CAP_F7&&!g_p1_win_done;j8++){
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7,R42_T7_WT1(sv.b01));
if(!f7.ok)continue;
u32 w6=w6_b,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8]={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16]={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16]={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+d13_v,sv.w14+d14_v,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id,fi);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=SHA256_IV_0+a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;u32 dup=0u;
for(u32 di=0u;di<g_ncores;di++){
if(g_c_KEY[di]==key)dup=1u;
}
if(!dup){
u32 ci=g_ncores++;g_c_KEY[ci]=key;g_c_C7B[ci]=c7_base;g_c_DW7[ci]=dW7;u32 _fv_k=0x41144090u^((sv.b01&1u)<<24u)^(((sv.b01>>1u)&1u)<<20u);g_c_C6B[ci]=(c6_base+2u)-_fv_k+(a5&a4);g_c_CGIV[ci]=cg_iv;g_c_M54X[ci]=a5^a4;g_c_CH54B[ci]=~(S6[4]&S6[5]);g_c_CH54X[ci]=~S6[4];g_c_S6_0[ci]=S6[0];g_c_S6_1[ci]=S6[1];g_c_S6_2[ci]=S6[2];g_c_S6_3[ci]=S6[3];g_c_S6_4[ci]=S6[4];g_c_S6_5[ci]=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];
g_c_WL_6[ci]=WL[6];g_c_WL_7[ci]=WL[7];g_c_WL_8[ci]=WL[8];g_c_WL_9[ci]=WL[9];g_c_WL_10[ci]=WL[10];g_c_WL_11[ci]=WL[11];g_c_WL_12[ci]=WL[12];g_c_WL_13[ci]=WL[13];g_c_WL_14[ci]=WL[14];g_c_WL_15[ci]=WL[15];g_c_W16[ci]=sv.w16;g_c_WR_8[ci]=WR[8];g_c_WR_9[ci]=WR[9];g_c_WR_10[ci]=WR[10];g_c_L17_0[ci]=vc.L17[0];g_c_L17_1[ci]=vc.L17[1];g_c_L17_2[ci]=vc.L17[2];g_c_L17_3[ci]=vc.L17[3];
g_c_L17_4[ci]=vc.L17[4];g_c_L17_5[ci]=vc.L17[5];g_c_L17_6[ci]=vc.L17[6];g_c_L17_7[ci]=vc.L17[7];g_c_B01[ci]=(u8)(sv.b01|(fi<<2u));g_c_D13_ID[ci]=(u8)d13_id;g_p1_win_done=1u;return(g_ncores>=R42_MAX_CORES)?1u:0u;}}}}}}return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_q_lo,g_p1_p15_lo,g_p1_p16_lo,g_p1_ex1_lo,g_p1_b20_lo;static u32 g_p1_q_hi;
static u64 g_p1_p15_hi,g_p1_p16_hi,g_p1_ex1_hi,g_p1_b20_hi;static u64 g_win_q_hi,g_win_p15_hi,g_win_p16_hi,g_win_ex1_hi,g_win_b20_hi,g_win_eq17,g_win_f13_p,g_win_f13_ex;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;
LOCAL_INLINE u32 pp_xs32(u32 s){
s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}
LOCAL_INLINE u32 pp_popcnt32(u32 x){
x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){
u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}return(ca<cb)?ca:cb;}
LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){
u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;}return v;}
LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){
u32 cur=y,acc=0u,pm=0x00105415u>>1u;
for(u32 k=0u;k<31u;k++){if(pm&1u)acc^=cur;pm>>=1u;cur=s0(cur);}
return acc^cur;}
LOCAL_INLINE u32 pp_hash(u32 x){
x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}
LOCAL_NOINLINE u32 pp_umul32(u32 a,u32 b){
u32 r=0u,x=a,y=b;
for(u32 i=0u;i<32u;i++){if(y&1u)r+=x;x<<=1u;y>>=1u;}
return r;}
LOCAL_NOINLINE u32 pp_x3_get(u32 key){
u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl])return 0u;if(g_pp_x3_k[sl]==key)return(u32)g_pp_x3_v[sl];}
return 0u;}
LOCAL_NOINLINE u32 pp_y3_get(u32 key){
u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl])return 0u;if(g_pp_y3_k[sl]==key)return(u32)g_pp_y3_v[sl];}
return 0u;}
LOCAL_NOINLINE u32 pp_enum_dg(u32 T,u32 b,u32 c,u32 g,u32 ndx){
if(ndx>=2048u)return ndx;
if(b==32u){g_pp_ht_ab[ndx]=g;g_pp_ht_ab[2048u+ndx]=pp_s0inv_ch(g);return ndx+1u;}
u32 ti=bit_u32_p0(T,b),ng=g|((ti^c)?onehot_u32_p0(b):0u);
if(ti==0u&&c==0u)return pp_enum_dg(T,b+1u,0u,ng,ndx);
if(ti==1u&&c==1u)return pp_enum_dg(T,b+1u,1u,ng,ndx);
ndx=pp_enum_dg(T,b+1u,0u,ng,ndx);return pp_enum_dg(T,b+1u,1u,ng,ndx);}
LOCAL_NOINLINE u32 pp_f14_exact_sat(u32 d,u32 T,u32 n0,u32 n1){
for(u32 i=n0;i<n1;i++){
u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;
if(c&1u)continue;
if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;
u32 cs=g^T;
if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;
u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;
for(u32 b=0u;b<31u;b++){u32 db=bit_u32_p0(d,b),cb=bit_u32_p0(c,b),cn=bit_u32_p0(c,b+1u);if(db!=cb){piv[b]=onehot_u32_p0(b);rhs[b]=(u8)cn;}}
for(u32 b=0u;b<31u&&ok;b++){u32 tb=bit_u32_p0(T,b),cb=bit_u32_p0(cs,b),cn=bit_u32_p0(cs,b+1u);if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!bit_u32_p0(row,pb))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok)return 1u;}return 0u;}
LOCAL_NOINLINE u32 pp_dfs_ds0(u32 d,u32 T,u32 use_T,u32 b,u32 c,u32 z){
if(b==32u){u32 dx=use_T?pp_s0inv_ch(z):z,g=use_T?z:s0(z),cc=dx^d;
if((cc&1u)||((((~d&~cc&(cc>>1u))|(d&cc&~(cc>>1u)))&0x7fffffffu)!=0u))return 0u;
u32 cs=g^T;
if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))return 0u;
u32 piv[32]={0u};u8 rhs[32]={0u};u32 rk=0u;
for(u32 i=0u;i<31u;i++){u32 db=bit_u32_p0(d,i),cb=bit_u32_p0(cc,i),cn=bit_u32_p0(cc,i+1u);if(db!=cb){piv[i]=onehot_u32_p0(i);rhs[i]=(u8)cn;rk++;}}
for(u32 i=0u;i<31u;i++){u32 tb=bit_u32_p0(T,i),cb=bit_u32_p0(cs,i),cn=bit_u32_p0(cs,i+1u);if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+i];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!bit_u32_p0(row,pb))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;rk++;break;}}
if(!row&&v)return 0u;}}
return(rk<32u)?(1u<<(32u-rk)):0u;}
u32 val=use_T?T:d,ti=bit_u32_p0(val,b),ng=z|((ti^c)?onehot_u32_p0(b):0u);
if(b==31u)return pp_dfs_ds0(d,T,use_T,32u,0u,ng);
if(ti==0u&&c==0u)return pp_dfs_ds0(d,T,use_T,b+1u,0u,ng);
if(ti==1u&&c==1u)return pp_dfs_ds0(d,T,use_T,b+1u,1u,ng);
return pp_dfs_ds0(d,T,use_T,b+1u,0u,ng)+pp_dfs_ds0(d,T,use_T,b+1u,1u,ng);}
LOCAL_NOINLINE u32 pp_count_ds0(u32 d,u32 T){
u32 use_T=(pp_popcnt32(T^(T*3u))<=pp_popcnt32(d^(d*3u)))?1u:0u;
return pp_dfs_ds0(d,T,use_T,0u,0u,0u);}
LOCAL_NOINLINE u32 pp_find_w14_wit(u32 d,u32 T){
u32 ndx=pp_enum_dg(T,0u,0u,0u,0u);for(u32 i=0u;i<ndx;i++){u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;if(c&1u)continue;if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;for(u32 b=0u;b<31u;b++){u32 db=bit_u32_p0(d,b),cb=bit_u32_p0(c,b),cn=bit_u32_p0(c,b+1u);if(db!=cb){piv[b]=onehot_u32_p0(b);rhs[b]=(u8)cn;}}for(u32 b=0u;b<31u&&ok;b++){u32 tb=bit_u32_p0(T,b),cb=bit_u32_p0(cs,b),cn=bit_u32_p0(cs,b+1u);if(tb!=cb){u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;while(row){u32 pb=31u;while(!bit_u32_p0(row,pb))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}if(ok){u32 w=0u;for(u32 b=0u;b<32u;b++)if(piv[b]){u32 mb=onehot_u32_p0(b),pr=piv[b]&~mb;if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[b])!=0u)w|=mb;}if(ds0_add(w,d)==T)return w;}}return 0u;}
LOCAL_NOINLINE void preprocess_derive_attack_params(void){
u32 dk=1u<<31u;u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;g_pp_dw_m1=x1;g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;g_pp_core_de18=dk-g_pp_core_e1_20;g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;g_pp_core_ve4=g_pp_core_m_e19&~g_pp_core_e1_20;g_pp_core_me4=(g_pp_core_ve4|g_pp_core_e2_20)|r11_dk;g_pp_core_ve4_2q=g_pp_core_ve4&~r11_dk;g_pp_core_me4_2q=g_pp_core_me4&~r11_dk;g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
for(u32 m=0u;m<8u;m++)g_pp_img[m]=pp_signed_from_mask(y1,m);
for(u32 i=0u;i<512u;i++){g_pp_x3_k[i]=0u;g_pp_x3_v[i]=0u;}
for(u32 i=0u;i<256u;i++){g_pp_y3_k[i]=0u;g_pp_y3_v[i]=0u;}
for(u32 j=0u;j<256u;j++){u32 d=pp_signed_from_mask(x3,j);g_pp_x3[j]=d;u32 idx=pp_hash(d)&511u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl]){g_pp_x3_k[sl]=d;g_pp_x3_v[sl]=(u16)(j+1u);break;}}}
for(u32 k=0u;k<128u;k++){u32 d=pp_signed_from_mask(y3,k)-dk;g_pp_y3[k]=d;u32 idx=pp_hash(d)&255u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl]){g_pp_y3_k[sl]=d;g_pp_y3_v[sl]=(u16)(k+1u);break;}}}
u32 best_d2=~0u,best_n2=33u,best_gm2=0u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u-d2,sm=0xbb67ae85u,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm&~x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(!ok)continue;
u32 nw=pp_naf_wt32(d2);if(nw>best_n2)continue;
for(u32 ii=0u;ii<32768u;ii++)g_pp_ht_c[ii]=0u;
u32 sp=0x510e527fu,gm=0u;
for(u32 it=0u;it<4194304u;it++){sp=pp_xs32(sp);u32 t3=0u-ds0_add(sp,d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(sp,d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u){g_pp_ht_c[sl]++;if((u32)g_pp_ht_c[sl]>gm)gm=(u32)g_pp_ht_c[sl];}}}}}
if(nw<best_n2||gm>best_gm2){best_n2=nw;best_gm2=gm;best_d2=d2;}}
g_pp_dw_m2=best_d2;
for(u32 i=0u;i<32768u;i++)g_pp_ht_c[i]=0u;
u32 s15=0x510e527fu;
for(u32 it=0u;it<16777216u;it++){s15=pp_xs32(s15);u32 t3=0u-ds0_add(s15,best_d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(s15,best_d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;}}}}
u32 gmax=0u;for(u32 i=0u;i<32768u;i++)if((u32)g_pp_ht_c[i]>gmax)gmax=(u32)g_pp_ht_c[i];
u32 thr=gmax-(gmax>>2u),best_d3=0u,b_j=0u,b_pc=33u,b_mc=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;for(u32 k=0u;k<128u;k++){u32 c=(u32)g_pp_ht_c[(j<<7u)|k];if(c>bj)bj=c;}
if(bj<thr)continue;
u32 cd3=g_pp_x3[j],pc=pp_popcnt32(cd3);if(pc>b_pc)continue;
for(u32 z=0u;z<32768u;z++){g_pp_ht_k[z]=0u;g_pp_ht_ab[z]=0u;}
u32 sq=0x1f83d9abu,mc=0u;
for(u32 it=0u;it<1048576u;it++){sq=pp_xs32(sq);u32 sa=s0(sq+cd3),sb=s0(sq);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(sq,cd3)&0xFu)==0u){u32 d4q=sb-sa;if(!d4q)continue;u32 ix=pp_hash(d4q)&32767u;for(u32 pr=0u;pr<32u;pr++){u32 sl=(ix+pr)&32767u;if(!g_pp_ht_ab[sl]){g_pp_ht_k[sl]=d4q;g_pp_ht_ab[sl]=1u;if(1u>mc)mc=1u;break;}if(g_pp_ht_k[sl]==d4q){g_pp_ht_ab[sl]++;if(g_pp_ht_ab[sl]>mc)mc=g_pp_ht_ab[sl];break;}}}}
if(mc>=100u&&(pc<b_pc||(pc==b_pc&&mc>b_mc))){b_pc=pc;b_mc=mc;best_d3=cd3;b_j=j;}}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)g_pp_ht_c[(b_j<<7u)|k]>=thr)y3_pk0|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+32u)]>=thr)y3_pk1|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+64u)]>=thr)y3_pk2|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+96u)]>=thr)y3_pk3|=kb;
kb<<=1u;}
u32 pp_d3c[32],pp_nd3c=0u;
{u32 nt_s=0u,tm[32],na=best_d2;
for(u32 bi=0u;bi<32u;bi++){if(na&1u){u32 p=1u<<bi;if(nt_s<29u){tm[nt_s++]=(p>>7u)|(p<<25u);tm[nt_s++]=(p>>18u)|(p<<14u);tm[nt_s++]=p>>3u;}if(na&2u)na++;else na--;}na>>=1u;}
u32 n_s0=0u,lim_m=1u<<nt_s;
for(u32 mm=0u;mm<lim_m&&nt_s<=12u;mm++){u32 v=0u;for(u32 ti=0u;ti<nt_s;ti++)v+=((mm>>ti)&1u)?tm[ti]:(0u-tm[ti]);
if((v&0x7fu)!=0u||(v&dk)!=0u)continue;
u32 cd3=0u-v,dup=0u;for(u32 z=0u;z<n_s0;z++)if(g_pp_ht_k[z]==cd3){dup=1u;break;}if(!dup&&n_s0<256u)g_pp_ht_k[n_s0++]=cd3;}
for(u32 z=0u;z<n_s0;z++){u32 cd3=g_pp_ht_k[z],dwf=0u-cd3;if(dwf&1u)continue;
u32 ds=cd3-dk;if(ds&dk)ds=0u-ds;
if(((cd3>>22u)&1u)==1u&&((cd3>>14u)&1u)==1u&&ds<0x01000000u&&pp_nd3c<32u)pp_d3c[pp_nd3c++]=cd3;}}
g_pp_dw_m3=best_d3;
for(u32 i=0u;i<32768u;i++){g_pp_ht_k[i]=0u;g_pp_ht_c[i]=0u;g_pp_ht_ab[i]=0u;}
{u32 s14=0x1f83d9abu;
for(u32 it=0u;it<16777216u;it++){s14=pp_xs32(s14);u32 sa=s0(s14+best_d3),sb=s0(s14);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(s14,best_d3)&0xFu)==0u){u32 d4=sb-sa;if(!d4)continue;u32 idx=pp_hash(d4)&32767u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&32767u;if(!g_pp_ht_c[sl]){g_pp_ht_k[sl]=d4;g_pp_ht_c[sl]=1u;break;}if(g_pp_ht_k[sl]==d4){if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;break;}}}}
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 mj=onehot_u32_p0(j),col=s0(mj);for(u32 r=0u;r<32u;r++)if(bit_u32_p0(col,r))g_pp_ht_ab[4096u+r]|=mj;}
u32 t_vals[16],t_n0[16],t_n1[16],t_d5[16],nt=0u,ndg=0u;
for(u32 a=0u;a<8u;a++)if(g_pp_img[a]&dk){for(u32 b=a;b<8u;b++)if(g_pp_img[b]&dk){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]),dup=0u;
for(u32 z=0u;z<nt;z++)if(t_vals[z]==T){dup=1u;if(a==b){u32 ad=g_pp_img[a]+0x00200000u,od=g_pp_img[t_d5[z]]+0x00200000u;if(ad&dk)ad=0u-ad;if(od&dk)od=0u-od;if(ad<od||(ad==od&&g_pp_img[a]<g_pp_img[t_d5[z]]))t_d5[z]=a;}break;}
if(!dup&&nt<16u){u32 nx=pp_enum_dg(T,0u,0u,0u,ndg);if(nx<2048u){t_vals[nt]=T;t_n0[nt]=ndg;t_n1[nt]=nx;t_d5[nt]=a;ndg=nx;nt++;}}}}
u32 nd4=0u;
for(u32 sl=0u;sl<32768u&&nd4<128u;sl++){
if(g_pp_ht_c[sl]<16u)continue;
u32 d4=g_pp_ht_k[sl],sat=0u,d5i=1u,best_d5d=~0u;
for(u32 z=0u;z<nt;z++)if(pp_f14_exact_sat(d4,t_vals[z],t_n0[z],t_n1[z])){sat=1u;u32 ad=g_pp_img[t_d5[z]]+0x00200000u;if(ad&dk)ad=0u-ad;if(ad<best_d5d||(ad==best_d5d&&g_pp_img[t_d5[z]]<g_pp_img[d5i])){best_d5d=ad;d5i=t_d5[z];}}
if(sat){g_pp_ht_ab[4128u+nd4]=d4;g_pp_ht_ab[4256u+nd4]=(u32)g_pp_ht_c[sl];g_pp_ht_ab[4384u+nd4]=d5i;nd4++;}}
u32 best_d4=0u,best_t=0u,best_dwf=0u,best_sc=0u,best_d5=g_pp_img[1],bp0=0u,bp1=0u,got_t0=0u,best_dwfpc=33u,p2=1u;
for(u32 di3=0u;di3<pp_nd3c;di3++){u32 cd3=pp_d3c[di3],dwf=0u-cd3,dwfpc=pp_popcnt32(dwf);if(dwf&1u)continue;
if((ds1_add(0x06c08100u,cd3)&0xfu)!=0u)continue;
u32 d4c=0u-ds0_add(0x06c08100u,cd3),neg4c=0u-d4c;
u32 c6min=~0u;
for(u32 bi=0u;bi<4u;bi++){u32 db=((bi>>1u)<<21u)|((bi&1u)<<25u),c6=pp_count_ds0(dwf+db,neg4c);if(c6<c6min)c6min=c6;if(!c6min)break;}
if(c6min>0u&&(!got_t0||c6min>best_sc||(c6min==best_sc&&(dwfpc<best_dwfpc||(dwfpc==best_dwfpc&&cd3>best_d3))))){
u32 ok14=1u;
for(u32 k13=0u;k13<4u;k13++){u32 imk=g_pp_img[3u-k13],imj=g_pp_img[(k13&1u)?2u:3u];if(!pp_find_w14_wit(d4c,0u-imk-imj)){ok14=0u;break;}}
if(ok14){got_t0=1u;best_sc=c6min;best_dwfpc=dwfpc;best_d3=cd3;best_d4=d4c;best_d5=g_pp_img[1u];best_t=0u;best_dwf=dwf;bp0=0u;bp1=0u;}}}
g_pp_dw_m3=best_d3;
if(!got_t0)for(u32 k=0u;k<31u&&!best_t;k++,p2<<=1u){
u32 sr3=p2>>3u,r7=((p2>>7u)|(p2<<25u)),r18=((p2>>18u)|(p2<<14u));
for(u32 m=0u;m<8u&&!best_t;m++){
u32 t=((m&1u)?sr3:(0u-sr3))+((m&2u)?r7:(0u-r7))+((m&4u)?r18:(0u-r18));
if(!t)continue;
u32 p0=p2,p1=0u-p2,c7_0=0u,c7_1=0u,s7=0x510e527fu^p0^m;
for(u32 it=0u;it<4096u;it++){s7=pp_xs32(s7);if(ds0_add(s7,p0)==t)c7_0++;}
s7=0x510e527fu^p1^8192u^m;
for(u32 it=0u;it<4096u;it++){s7=pp_xs32(s7);if(ds0_add(s7,p1)==t)c7_1++;}
u32 f7_min=(c7_0<c7_1)?c7_0:c7_1;if(f7_min<200u)continue;
u32 dwf=(0u-best_d3)-t;if((!sr3&&(m&1u))||(dwf&1u))continue;
u32 c6_any=0u,s6p=0xa54ff53au^t^(k<<1u)^m;
for(u32 q=0u;q<nd4;q++)g_pp_ht_ab[4512u+q]=0u;
for(u32 it=0u;it<524288u;it++){s6p=pp_xs32(s6p);u32 d4=0u-ds0_add(s6p,dwf);for(u32 q=0u;q<nd4;q++)if(g_pp_ht_ab[4128u+q]==d4){g_pp_ht_ab[4512u+q]++;c6_any++;break;}}
if(c6_any<24u)continue;
for(u32 q=0u;q<nd4;q++){
if(!g_pp_ht_ab[4512u+q])continue;
u32 d4c=g_pp_ht_ab[4128u+q],neg4c=0u-d4c,aa=~0u,oa=0u,nf6=0u,sk=0x9e3779b9u^d4c^t;
for(u32 it=0u;it<4194304u&&nf6<64u;it++){sk=pp_xs32(sk);if(ds0_add(sk,dwf)==neg4c){aa&=sk;oa|=sk;nf6++;}}
u32 nfix=(nf6>=16u)?pp_popcnt32(~(oa^aa)):0u;if(nfix!=9u)continue;
u32 c15z=g_pp_ht_ab[4256u+q],c6=0u,s6=0x9e3779b9u^t;
for(u32 it=0u;it<4194304u;it++){s6=pp_xs32(s6);if(ds0_add(s6,dwf)==neg4c)c6++;}
u32 sc=pp_umul32(c15z,c6);
if(best_t==0u||p0<bp0||(p0==bp0&&(sc>best_sc||(sc==best_sc&&d4c<best_d4)))){best_sc=sc;best_d4=d4c;best_d5=g_pp_img[g_pp_ht_ab[4384u+q]];best_t=t;best_dwf=dwf;bp0=p0;bp1=p1;}}}}
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;g_pp_t_wt1=best_t;g_pp_dw_front=best_dwf;g_pp_dw_next=bp0;g_pp_dw7_p0=bp0;g_pp_dw7_p1=bp1;g_pp_dw7_p2=0u;g_pp_dw7_p3=0u;
{u32 ww0=0u,ww1=0u;if(bp0||best_t){u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp0)==best_t){ww0=cand;break;}s7=pp_xs32(s7);}}if(bp1||best_t){u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp1)==best_t){ww1=cand;break;}s7=pp_xs32(s7);}}g_pp_w7_p0=ww0;g_pp_w7_p1=ww1;g_pp_w7_p2=0u;g_pp_w7_p3=0u;}}
{u32 sr=0x6a09e667u,wr=0u,t1_0=0u-g_pp_dw_m1,t5=0u-g_pp_dw_m5;for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;g_pp_A_top=(0x3c6ef372u&~g_pp_core_xa)|g_pp_ring_apm;g_pp_E_top=(0xa54ff53au&~g_pp_core_me4)|g_pp_core_ve4;g_pp_ring_ca=g_pp_A_top-wr;g_pp_ring_ce=g_pp_E_top-wr;}
{u32 sm=0xbb67ae85u,wm=0u,t0_m1=0u-g_pp_dw_m2,best_w17=0u,best_abs12=~0u;g_pp_dw_m6=0u;
for(u32 i=0u;i<65536u;i++){sm=pp_xs32(sm);u32 w=sm&~x1;if(ds0_add(w,g_pp_dw_m1)==t0_m1){u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2b=((w>>2u)^(w>>30u))&1u;if(p0==1u&&p1==0u&&p2b==0u){u32 cd=0u-ds1_add(w,g_pp_dw_m1),ab=(cd&0x80000000u)?(0u-cd):cd;if(ab>best_abs12||(ab==best_abs12&&cd>=g_pp_dw_m6))continue;u32 c13=0u,s13=0x1f83d9abu;for(u32 it=0u;it<262144u;it++){s13=pp_xs32(s13);if(ds0_add(s13,g_pp_dw_m5)==(0u-cd))c13++;}if(c13>=140u){best_abs12=ab;best_w17=w;g_pp_dw_m6=cd;}}}}
wm=best_w17;u32 t1_m1=0u-g_pp_dw_m6;u32 forbid=g_pp_core_xa|g_pp_core_m_e20|g_pp_core_me4,s1_me20=S1(g_pp_core_m_e20),ks=0u,bit=1u;
for(u32 b=0u;b<32u;b++){if((bit&forbid)==0u&&(S1(bit)&s1_me20)==0u&&ds0_add(wm^bit,g_pp_dw_m1)==t0_m1&&ds1_add(wm^bit,g_pp_dw_m1)==t1_m1)ks|=bit;bit<<=1u;}
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
if((v4&forbid)==0u&&(S1(v4)&s1_me20)==0u&&ds0_add(wm^v4,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v4,g_pp_dw_m1)==t1_m1)ks|=v4;
if((v2&forbid)==0u&&(S1(v2)&s1_me20)==0u&&ds0_add(wm^v2,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v2,g_pp_dw_m1)==t1_m1)ks|=v2;
if(((wm>>7u)&1u)==0u)wm^=1u<<7u;
if(((wm>>10u)&1u)!=0u)wm^=1u<<10u;
if(((wm>>12u)&1u)!=0u)wm^=1u<<12u;
if(((wm>>16u)&1u)!=0u)wm^=1u<<16u;
if(((wm>>4u)&1u)!=0u)wm^=v4;
if(((wm>>2u)&1u)!=0u)wm^=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;g_pp_cg25_mask_u2=ks|(r2_dk>>1u);g_pp_cg25_val_u2=wm&ks;g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);kbit=(kbit<<1u)|(kbit>>31u);u32 c11=0u;if(is_pk){u32 d7=g_pp_y3[k],t11=0u-d7,s11=0x510e527fu^k^(k<<13u);for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}}g_pp_ht_c[k]=(u16)c11;if(c11>max_c11)max_c11=c11;}
u32 thr11=max_c11>>1u;for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k];
g_pp_dw_m7=best_d7;u32 s2=0x510e527fu,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}g_pp_w_m2_wit=w2;}
{u32 w15_0=0x06c08100u;for(u32 fi=0u;fi<8u;fi++){u32 f6=(fi>>2u)&1u,f11=(fi>>1u)&1u,f9=fi&1u;u32 wx=(f6?0x22800000u:0u)^(f11?0x80000800u:0u)^(f9?0xa4000000u:0u);u32 wt=w15_0^wx,d14=0u-ds0_add(wt,g_pp_dw_m3),neg4=0u-d14;g_pp_d14_t8[fi]=d14;for(u32 bi=0u;bi<4u;bi++){u32 db=((bi>>1u)<<21u)|((bi&1u)<<25u),d6=g_pp_dw_front+db,sf=0xa54ff53au^(bi*0x9e3779b9u)^(fi*0x85ebca6bu),wff=0u;for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,d6)==neg4)wff=sf;}g_pp_wf_wit_t8[(fi<<2u)|bi]=wff;}}}g_pp_wf_wit=g_pp_wf_wit_t8[0u];g_pp_wf_wit_b1=g_pp_wf_wit_t8[1u];g_pp_wf_wit_b2=g_pp_wf_wit_t8[2u];g_pp_wf_wit_b3=g_pp_wf_wit_t8[3u];
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_17+(g_pp_w_m1+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;g_pp_d13[0]=g_pp_img[3];g_pp_d13[1]=g_pp_img[2];g_pp_d13[2]=g_pp_img[1];g_pp_d13[3]=g_pp_img[0];g_pp_d13_imj0[0]=g_pp_img[3];g_pp_d13_imj1[0]=g_pp_img[1];g_pp_d13_imj0[1]=g_pp_img[2];g_pp_d13_imj1[1]=g_pp_img[0];g_pp_d13_imj0[2]=g_pp_img[3];g_pp_d13_imj1[2]=g_pp_img[1];g_pp_d13_imj0[3]=g_pp_img[2];g_pp_d13_imj1[3]=g_pp_img[0];for(u32 di=0u;di<4u;di++){u32 t0=0u-g_pp_dw_m1,t5=0u-g_pp_d13[di],sr=0x6a09e667u^(di*0x9e3779b9u),wr=0u;for(u32 i=0u;i<262144u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t0&&ds1_add(sr,dk)==t5&&((g_pp_ring_ca+sr)&g_pp_core_xa)==g_pp_ring_apm&&((g_pp_ring_ce+sr)&g_pp_core_me4_2q)==g_pp_core_ve4_2q)wr=sr;}g_pp_w18[di]=wr;}for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;for(u32 j=0u;j<32u;j++){u32 mj=onehot_u32_p0(j),col=s0(mj);for(u32 r=0u;r<32u;r++)if(bit_u32_p0(col,r))g_pp_ht_ab[4096u+r]|=mj;}for(u32 fi=0u;fi<8u;fi++){u32 d14=g_pp_d14_t8[fi],bs=fi<<3u;g_pp_w14_t[bs+0u]=pp_find_w14_wit(d14,0u-g_pp_d13[0]-g_pp_d13_imj0[0]);g_pp_w14_t[bs+1u]=pp_find_w14_wit(d14,0u-g_pp_d13[0]-g_pp_d13_imj1[0]);g_pp_w14_t[bs+2u]=pp_find_w14_wit(d14,0u-g_pp_d13[1]-g_pp_d13_imj0[1]);g_pp_w14_t[bs+3u]=pp_find_w14_wit(d14,0u-g_pp_d13[2]-g_pp_d13_imj0[2]);g_pp_w14_t[bs+4u]=pp_find_w14_wit(d14,0u-g_pp_d13[3]-g_pp_d13_imj0[3]);g_pp_w14_t[bs+5u]=pp_find_w14_wit(d14,0u-g_pp_d13[3]-g_pp_d13_imj1[3]);g_pp_w14_t[bs+6u]=0u;g_pp_w14_t[bs+7u]=0u;}g_pp_d14_s0=g_pp_d14_t8[0u];g_pp_d14_s1=g_pp_d14_t8[1u];g_pp_d14_s2=g_pp_d14_t8[2u];g_pp_d14_s3=g_pp_d14_t8[3u];g_pp_d14_s4=g_pp_d14_t8[4u];g_pp_d14_s5=g_pp_d14_t8[5u];g_pp_d14_s6=g_pp_d14_t8[6u];g_pp_d14_s7=g_pp_d14_t8[7u];g_pp_w14_s00=g_pp_w14_t[0u];g_pp_w14_s01=g_pp_w14_t[1u];g_pp_w14_s02=g_pp_w14_t[2u];g_pp_w14_s03=g_pp_w14_t[3u];g_pp_w14_s04=g_pp_w14_t[4u];g_pp_w14_s05=g_pp_w14_t[5u];g_pp_w14_s10=g_pp_w14_t[8u];g_pp_w14_s11=g_pp_w14_t[9u];g_pp_w14_s12=g_pp_w14_t[10u];g_pp_w14_s13=g_pp_w14_t[11u];g_pp_w14_s14=g_pp_w14_t[12u];g_pp_w14_s15=g_pp_w14_t[13u];g_pp_w14_s20=g_pp_w14_t[16u];g_pp_w14_s21=g_pp_w14_t[17u];g_pp_w14_s22=g_pp_w14_t[18u];g_pp_w14_s23=g_pp_w14_t[19u];g_pp_w14_s24=g_pp_w14_t[20u];g_pp_w14_s25=g_pp_w14_t[21u];g_pp_w14_s30=g_pp_w14_t[24u];g_pp_w14_s31=g_pp_w14_t[25u];g_pp_w14_s32=g_pp_w14_t[26u];g_pp_w14_s33=g_pp_w14_t[27u];g_pp_w14_s34=g_pp_w14_t[28u];g_pp_w14_s35=g_pp_w14_t[29u];g_pp_w14_s40=g_pp_w14_t[32u];g_pp_w14_s41=g_pp_w14_t[33u];g_pp_w14_s42=g_pp_w14_t[34u];g_pp_w14_s43=g_pp_w14_t[35u];g_pp_w14_s44=g_pp_w14_t[36u];g_pp_w14_s45=g_pp_w14_t[37u];g_pp_w14_s50=g_pp_w14_t[40u];g_pp_w14_s51=g_pp_w14_t[41u];g_pp_w14_s52=g_pp_w14_t[42u];g_pp_w14_s53=g_pp_w14_t[43u];g_pp_w14_s54=g_pp_w14_t[44u];g_pp_w14_s55=g_pp_w14_t[45u];g_pp_w14_s60=g_pp_w14_t[48u];g_pp_w14_s61=g_pp_w14_t[49u];g_pp_w14_s62=g_pp_w14_t[50u];g_pp_w14_s63=g_pp_w14_t[51u];g_pp_w14_s64=g_pp_w14_t[52u];g_pp_w14_s65=g_pp_w14_t[53u];g_pp_w14_s70=g_pp_w14_t[56u];g_pp_w14_s71=g_pp_w14_t[57u];g_pp_w14_s72=g_pp_w14_t[58u];g_pp_w14_s73=g_pp_w14_t[59u];g_pp_w14_s74=g_pp_w14_t[60u];g_pp_w14_s75=g_pp_w14_t[61u];g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);}
LOCAL_INLINE void bool_unpack_r42_outer_0(void){
g_in_A17=(((u32)(g_ts_0&0x1ULL))<<1u)|(((u32)((g_ts_0>>1u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>2u)&0x1ULL))<<5u)|(((u32)((g_ts_0>>3u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>4u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>5u)&0x7ULL))<<13u)|(((u32)((g_ts_0>>8u)&0x1ULL))<<17u)|(((u32)((g_ts_0>>9u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>10u)&0x1ULL))<<24u)|(((u32)((g_ts_0>>11u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_0>>12u)&0x3fULL))|(((u32)((g_ts_0>>18u)&0x3ULL))<<7u)|(((u32)((g_ts_0>>20u)&0xffULL))<<10u)|(((u32)((g_ts_0>>28u)&0x1ULL))<<19u)|(((u32)((g_ts_0>>29u)&0xfULL))<<21u)|(((u32)((g_ts_0>>33u)&0x7ULL))<<26u)|(((u32)((g_ts_0>>36u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_0>>38u)&0x3ULL))|(((u32)((g_ts_0>>40u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>41u)&0x3ULL))<<5u)|(((u32)((g_ts_0>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>45u)&0x3ULL))<<14u)|(((u32)((g_ts_0>>47u)&0x3ULL))<<17u)|(((u32)((g_ts_0>>49u)&0x1ULL))<<20u)|(((u32)((g_ts_0>>50u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>51u)&0xfULL))<<24u)|(((u32)((g_ts_0>>55u)&0x1ULL))<<29u)|(((u32)((g_ts_0>>56u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_0>>57u)&0x7fULL))|(((u32)(g_ts_1&0x3ULL))<<7u)|(((u32)((g_ts_1>>2u)&0xffULL))<<10u)|(((u32)((g_ts_1>>10u)&0x3ffULL))<<19u)|(((u32)((g_ts_1>>20u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_1>>22u)&0x1ffULL))|(((u32)((g_ts_1>>31u)&0xfffffULL))<<10u)|(((u32)((g_ts_1>>51u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_1>>52u)&0xfffULL))|(((u32)(g_ts_2&0xfffffULL))<<12u);}
LOCAL_INLINE void bool_unpack_r42_outer_1(void){
g_in_A17=(((u32)((g_ts_2>>20u)&0x1ULL))<<1u)|(((u32)((g_ts_2>>21u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>22u)&0x1ULL))<<5u)|(((u32)((g_ts_2>>23u)&0x1ULL))<<8u)|(((u32)((g_ts_2>>24u)&0x1ULL))<<11u)|(((u32)((g_ts_2>>25u)&0x7ULL))<<13u)|(((u32)((g_ts_2>>28u)&0x1ULL))<<17u)|(((u32)((g_ts_2>>29u)&0x1ULL))<<22u)|(((u32)((g_ts_2>>30u)&0x1ULL))<<24u)|(((u32)((g_ts_2>>31u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_2>>32u)&0x3fULL))|(((u32)((g_ts_2>>38u)&0x3ULL))<<7u)|(((u32)((g_ts_2>>40u)&0xffULL))<<10u)|(((u32)((g_ts_2>>48u)&0x1ULL))<<19u)|(((u32)((g_ts_2>>49u)&0xfULL))<<21u)|(((u32)((g_ts_2>>53u)&0x7ULL))<<26u)|(((u32)((g_ts_2>>56u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_2>>58u)&0x3ULL))|(((u32)((g_ts_2>>60u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>61u)&0x3ULL))<<5u)|(((u32)((g_ts_2>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_3&0x1ULL))<<11u)|(((u32)((g_ts_3>>1u)&0x3ULL))<<14u)|(((u32)((g_ts_3>>3u)&0x3ULL))<<17u)|(((u32)((g_ts_3>>5u)&0x1ULL))<<20u)|(((u32)((g_ts_3>>6u)&0x1ULL))<<22u)|(((u32)((g_ts_3>>7u)&0xfULL))<<24u)|(((u32)((g_ts_3>>11u)&0x1ULL))<<29u)|(((u32)((g_ts_3>>12u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_3>>13u)&0x1ffULL))|(((u32)((g_ts_3>>22u)&0xffULL))<<10u)|(((u32)((g_ts_3>>30u)&0x3ffULL))<<19u)|(((u32)((g_ts_3>>40u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_3>>42u)&0x1ffULL))|(((u32)((g_ts_3>>51u)&0x1fffULL))<<10u)|(((u32)(g_ts_4&0x7fULL))<<23u)|(((u32)((g_ts_4>>7u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_4>>8u)&0xffffffffULL));}
LOCAL_INLINE void bool_unpack_r42_outer_2(void){
g_in_A17=(((u32)((g_ts_4>>40u)&0x1ULL))<<1u)|(((u32)((g_ts_4>>41u)&0x1ULL))<<3u)|(((u32)((g_ts_4>>42u)&0x1ULL))<<5u)|(((u32)((g_ts_4>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_4>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_4>>45u)&0x7ULL))<<13u)|(((u32)((g_ts_4>>48u)&0x1ULL))<<17u)|(((u32)((g_ts_4>>49u)&0x1ULL))<<22u)|(((u32)((g_ts_4>>50u)&0x1ULL))<<24u)|(((u32)((g_ts_4>>51u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_4>>52u)&0x3fULL))|(((u32)((g_ts_4>>58u)&0x3ULL))<<7u)|(((u32)((g_ts_4>>60u)&0xfULL))<<10u)|(((u32)(g_ts_5&0xfULL))<<14u)|(((u32)((g_ts_5>>4u)&0x1ULL))<<19u)|(((u32)((g_ts_5>>5u)&0xfULL))<<21u)|(((u32)((g_ts_5>>9u)&0x7ULL))<<26u)|(((u32)((g_ts_5>>12u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_5>>14u)&0x3ULL))|(((u32)((g_ts_5>>16u)&0x1ULL))<<3u)|(((u32)((g_ts_5>>17u)&0x3ULL))<<5u)|(((u32)((g_ts_5>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_5>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_5>>21u)&0x3ULL))<<14u)|(((u32)((g_ts_5>>23u)&0x3ULL))<<17u)|(((u32)((g_ts_5>>25u)&0x1ULL))<<20u)|(((u32)((g_ts_5>>26u)&0x1ULL))<<22u)|(((u32)((g_ts_5>>27u)&0xfULL))<<24u)|(((u32)((g_ts_5>>31u)&0x1ULL))<<29u)|(((u32)((g_ts_5>>32u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_5>>33u)&0x1ffULL))|(((u32)((g_ts_5>>42u)&0xffULL))<<10u)|(((u32)((g_ts_5>>50u)&0x3ffULL))<<19u)|(((u32)((g_ts_5>>60u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_5>>62u)&0x3ULL))|(((u32)(g_ts_6&0x7fULL))<<2u)|(((u32)((g_ts_6>>7u)&0xfffffULL))<<10u)|(((u32)((g_ts_6>>27u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_6>>28u)&0xffffffffULL));}
LOCAL_INLINE void bool_unpack_r42_outer_3(void){
g_in_A17=(((u32)((g_ts_6>>60u)&0x1ULL))<<1u)|(((u32)((g_ts_6>>61u)&0x1ULL))<<3u)|(((u32)((g_ts_6>>62u)&0x1ULL))<<5u)|(((u32)((g_ts_6>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_7&0x1ULL))<<11u)|(((u32)((g_ts_7>>1u)&0x7ULL))<<13u)|(((u32)((g_ts_7>>4u)&0x1ULL))<<17u)|(((u32)((g_ts_7>>5u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>6u)&0x1ULL))<<24u)|(((u32)((g_ts_7>>7u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_7>>8u)&0x3fULL))|(((u32)((g_ts_7>>14u)&0x3ULL))<<7u)|(((u32)((g_ts_7>>16u)&0xffULL))<<10u)|(((u32)((g_ts_7>>24u)&0x1ULL))<<19u)|(((u32)((g_ts_7>>25u)&0xfULL))<<21u)|(((u32)((g_ts_7>>29u)&0x7ULL))<<26u)|(((u32)((g_ts_7>>32u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_7>>34u)&0x3ULL))|(((u32)((g_ts_7>>36u)&0x1ULL))<<3u)|(((u32)((g_ts_7>>37u)&0x3ULL))<<5u)|(((u32)((g_ts_7>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_7>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_7>>41u)&0x3ULL))<<14u)|(((u32)((g_ts_7>>43u)&0x3ULL))<<17u)|(((u32)((g_ts_7>>45u)&0x1ULL))<<20u)|(((u32)((g_ts_7>>46u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>47u)&0xfULL))<<24u)|(((u32)((g_ts_7>>51u)&0x1ULL))<<29u)|(((u32)((g_ts_7>>52u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_7>>53u)&0x1ffULL))|(((u32)((g_ts_7>>62u)&0x3ULL))<<10u)|(((u32)(g_ts_8&0x3fULL))<<12u)|(((u32)((g_ts_8>>6u)&0x3ffULL))<<19u)|(((u32)((g_ts_8>>16u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_8>>18u)&0x1ffULL))|(((u32)((g_ts_8>>27u)&0xfffffULL))<<10u)|(((u32)((g_ts_8>>47u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_8>>48u)&0xffffULL))|(((u32)(g_ts_9&0xffffULL))<<16u);}
LOCAL_INLINE void bool_unpack_r42_outer_4(void){
g_in_A17=(((u32)((g_ts_9>>16u)&0x1ULL))<<1u)|(((u32)((g_ts_9>>17u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>18u)&0x1ULL))<<5u)|(((u32)((g_ts_9>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>21u)&0x7ULL))<<13u)|(((u32)((g_ts_9>>24u)&0x1ULL))<<17u)|(((u32)((g_ts_9>>25u)&0x1ULL))<<22u)|(((u32)((g_ts_9>>26u)&0x1ULL))<<24u)|(((u32)((g_ts_9>>27u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_9>>28u)&0x3fULL))|(((u32)((g_ts_9>>34u)&0x3ULL))<<7u)|(((u32)((g_ts_9>>36u)&0xffULL))<<10u)|(((u32)((g_ts_9>>44u)&0x1ULL))<<19u)|(((u32)((g_ts_9>>45u)&0xfULL))<<21u)|(((u32)((g_ts_9>>49u)&0x7ULL))<<26u)|(((u32)((g_ts_9>>52u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_9>>54u)&0x3ULL))|(((u32)((g_ts_9>>56u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>57u)&0x3ULL))<<5u)|(((u32)((g_ts_9>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>61u)&0x3ULL))<<14u)|(((u32)((g_ts_9>>63u)&0x1ULL))<<17u)|(((u32)(g_ts_10&0x1ULL))<<18u)|(((u32)((g_ts_10>>1u)&0x1ULL))<<20u)|(((u32)((g_ts_10>>2u)&0x1ULL))<<22u)|(((u32)((g_ts_10>>3u)&0xfULL))<<24u)|(((u32)((g_ts_10>>7u)&0x1ULL))<<29u)|(((u32)((g_ts_10>>8u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_10>>9u)&0x1ffULL))|(((u32)((g_ts_10>>18u)&0xffULL))<<10u)|(((u32)((g_ts_10>>26u)&0x3ffULL))<<19u)|(((u32)((g_ts_10>>36u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_10>>38u)&0x1ffULL))|(((u32)((g_ts_10>>47u)&0x1ffffULL))<<10u)|(((u32)(g_ts_11&0x7ULL))<<27u)|(((u32)((g_ts_11>>3u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_11>>4u)&0xffffffffULL));}
LOCAL_INLINE void bool_unpack_r42_outer_5(void){
g_in_A17=(((u32)((g_ts_11>>36u)&0x1ULL))<<1u)|(((u32)((g_ts_11>>37u)&0x1ULL))<<3u)|(((u32)((g_ts_11>>38u)&0x1ULL))<<5u)|(((u32)((g_ts_11>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_11>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_11>>41u)&0x7ULL))<<13u)|(((u32)((g_ts_11>>44u)&0x1ULL))<<17u)|(((u32)((g_ts_11>>45u)&0x1ULL))<<22u)|(((u32)((g_ts_11>>46u)&0x1ULL))<<24u)|(((u32)((g_ts_11>>47u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_11>>48u)&0x3fULL))|(((u32)((g_ts_11>>54u)&0x3ULL))<<7u)|(((u32)((g_ts_11>>56u)&0xffULL))<<10u)|(((u32)(g_ts_12&0x1ULL))<<19u)|(((u32)((g_ts_12>>1u)&0xfULL))<<21u)|(((u32)((g_ts_12>>5u)&0x7ULL))<<26u)|(((u32)((g_ts_12>>8u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_12>>10u)&0x3ULL))|(((u32)((g_ts_12>>12u)&0x1ULL))<<3u)|(((u32)((g_ts_12>>13u)&0x3ULL))<<5u)|(((u32)((g_ts_12>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_12>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_12>>17u)&0x3ULL))<<14u)|(((u32)((g_ts_12>>19u)&0x3ULL))<<17u)|(((u32)((g_ts_12>>21u)&0x1ULL))<<20u)|(((u32)((g_ts_12>>22u)&0x1ULL))<<22u)|(((u32)((g_ts_12>>23u)&0xfULL))<<24u)|(((u32)((g_ts_12>>27u)&0x1ULL))<<29u)|(((u32)((g_ts_12>>28u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_12>>29u)&0x1ffULL))|(((u32)((g_ts_12>>38u)&0xffULL))<<10u)|(((u32)((g_ts_12>>46u)&0x3ffULL))<<19u)|(((u32)((g_ts_12>>56u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_12>>58u)&0x3fULL))|(((u32)(g_ts_13&0x7ULL))<<6u)|(((u32)((g_ts_13>>3u)&0xfffffULL))<<10u)|(((u32)((g_ts_13>>23u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_13>>24u)&0xffffffffULL));}
LOCAL_INLINE void bool_unpack_r42_outer_6(void){
g_in_A17=(((u32)((g_ts_13>>56u)&0x1ULL))<<1u)|(((u32)((g_ts_13>>57u)&0x1ULL))<<3u)|(((u32)((g_ts_13>>58u)&0x1ULL))<<5u)|(((u32)((g_ts_13>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_13>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_13>>61u)&0x7ULL))<<13u)|(((u32)(g_ts_14&0x1ULL))<<17u)|(((u32)((g_ts_14>>1u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>2u)&0x1ULL))<<24u)|(((u32)((g_ts_14>>3u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_14>>4u)&0x3fULL))|(((u32)((g_ts_14>>10u)&0x3ULL))<<7u)|(((u32)((g_ts_14>>12u)&0xffULL))<<10u)|(((u32)((g_ts_14>>20u)&0x1ULL))<<19u)|(((u32)((g_ts_14>>21u)&0xfULL))<<21u)|(((u32)((g_ts_14>>25u)&0x7ULL))<<26u)|(((u32)((g_ts_14>>28u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_14>>30u)&0x3ULL))|(((u32)((g_ts_14>>32u)&0x1ULL))<<3u)|(((u32)((g_ts_14>>33u)&0x3ULL))<<5u)|(((u32)((g_ts_14>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_14>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_14>>37u)&0x3ULL))<<14u)|(((u32)((g_ts_14>>39u)&0x3ULL))<<17u)|(((u32)((g_ts_14>>41u)&0x1ULL))<<20u)|(((u32)((g_ts_14>>42u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>43u)&0xfULL))<<24u)|(((u32)((g_ts_14>>47u)&0x1ULL))<<29u)|(((u32)((g_ts_14>>48u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_14>>49u)&0x1ffULL))|(((u32)((g_ts_14>>58u)&0x3fULL))<<10u)|(((u32)(g_ts_15&0x3ULL))<<16u)|(((u32)((g_ts_15>>2u)&0x3ffULL))<<19u)|(((u32)((g_ts_15>>12u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_15>>14u)&0x1ffULL))|(((u32)((g_ts_15>>23u)&0xfffffULL))<<10u)|(((u32)((g_ts_15>>43u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_15>>44u)&0xfffffULL))|(((u32)(g_ts_16&0xfffULL))<<20u);}
LOCAL_INLINE void bool_unpack_r42_outer_7(void){
g_in_A17=(((u32)((g_ts_16>>12u)&0x1ULL))<<1u)|(((u32)((g_ts_16>>13u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>14u)&0x1ULL))<<5u)|(((u32)((g_ts_16>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>17u)&0x7ULL))<<13u)|(((u32)((g_ts_16>>20u)&0x1ULL))<<17u)|(((u32)((g_ts_16>>21u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>22u)&0x1ULL))<<24u)|(((u32)((g_ts_16>>23u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_16>>24u)&0x3fULL))|(((u32)((g_ts_16>>30u)&0x3ULL))<<7u)|(((u32)((g_ts_16>>32u)&0xffULL))<<10u)|(((u32)((g_ts_16>>40u)&0x1ULL))<<19u)|(((u32)((g_ts_16>>41u)&0xfULL))<<21u)|(((u32)((g_ts_16>>45u)&0x7ULL))<<26u)|(((u32)((g_ts_16>>48u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_16>>50u)&0x3ULL))|(((u32)((g_ts_16>>52u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>53u)&0x3ULL))<<5u)|(((u32)((g_ts_16>>55u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>56u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>57u)&0x3ULL))<<14u)|(((u32)((g_ts_16>>59u)&0x3ULL))<<17u)|(((u32)((g_ts_16>>61u)&0x1ULL))<<20u)|(((u32)((g_ts_16>>62u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>63u)&0x1ULL))<<24u)|(((u32)(g_ts_17&0x7ULL))<<25u)|(((u32)((g_ts_17>>3u)&0x1ULL))<<29u)|(((u32)((g_ts_17>>4u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_17>>5u)&0x1ffULL))|(((u32)((g_ts_17>>14u)&0xffULL))<<10u)|(((u32)((g_ts_17>>22u)&0x3ffULL))<<19u)|(((u32)((g_ts_17>>32u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_17>>34u)&0x1ffULL))|(((u32)((g_ts_17>>43u)&0xfffffULL))<<10u)|(((u32)((g_ts_17>>63u)&0x1ULL))<<31u);g_in_AL15=((u32)(g_ts_18&0xffffffffULL));}
LOCAL_INLINE void bool_unpack_r42_outer_8(void){
g_in_A17=(((u32)((g_ts_18>>32u)&0x1ULL))<<1u)|(((u32)((g_ts_18>>33u)&0x1ULL))<<3u)|(((u32)((g_ts_18>>34u)&0x1ULL))<<5u)|(((u32)((g_ts_18>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_18>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_18>>37u)&0x7ULL))<<13u)|(((u32)((g_ts_18>>40u)&0x1ULL))<<17u)|(((u32)((g_ts_18>>41u)&0x1ULL))<<22u)|(((u32)((g_ts_18>>42u)&0x1ULL))<<24u)|(((u32)((g_ts_18>>43u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_18>>44u)&0x3fULL))|(((u32)((g_ts_18>>50u)&0x3ULL))<<7u)|(((u32)((g_ts_18>>52u)&0xffULL))<<10u)|(((u32)((g_ts_18>>60u)&0x1ULL))<<19u)|(((u32)((g_ts_18>>61u)&0x7ULL))<<21u)|(((u32)(g_ts_19&0x1ULL))<<24u)|(((u32)((g_ts_19>>1u)&0x7ULL))<<26u)|(((u32)((g_ts_19>>4u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_19>>6u)&0x3ULL))|(((u32)((g_ts_19>>8u)&0x1ULL))<<3u)|(((u32)((g_ts_19>>9u)&0x3ULL))<<5u)|(((u32)((g_ts_19>>11u)&0x1ULL))<<8u)|(((u32)((g_ts_19>>12u)&0x1ULL))<<11u)|(((u32)((g_ts_19>>13u)&0x3ULL))<<14u)|(((u32)((g_ts_19>>15u)&0x3ULL))<<17u)|(((u32)((g_ts_19>>17u)&0x1ULL))<<20u)|(((u32)((g_ts_19>>18u)&0x1ULL))<<22u)|(((u32)((g_ts_19>>19u)&0xfULL))<<24u)|(((u32)((g_ts_19>>23u)&0x1ULL))<<29u)|(((u32)((g_ts_19>>24u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_19>>25u)&0x1ffULL))|(((u32)((g_ts_19>>34u)&0xffULL))<<10u)|(((u32)((g_ts_19>>42u)&0x3ffULL))<<19u)|(((u32)((g_ts_19>>52u)&0x3ULL))<<30u);g_in_ER15=((u32)((g_ts_19>>54u)&0x1ffULL))|(((u32)((g_ts_19>>63u)&0x1ULL))<<10u)|(((u32)(g_ts_20&0x7ffffULL))<<11u)|(((u32)((g_ts_20>>19u)&0x1ULL))<<31u);g_in_AL15=((u32)((g_ts_20>>20u)&0xffffffffULL));}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(g_p1_n_f14<P1_CAP_F14&&!g_p1_win_done){
g_p1_n_f14++;turboshake128_block_1344();g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=(u32)(g_ts_0);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;g_surv_f14.f14_idx=g_p1_f14_idx;
if(phase1_close_f14_survivor())g_p1_win_done=1u;
}}
LOCAL_NOINLINE void dfs_f13_b18(u32 st,u32 w14){
g_win_f13_p++;u32 cw=(w14>>18u&1u)?(w14^0x00440000u):w14;u32 br=0u;do{u32 r=bool_f13_step_18(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_19(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_20(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_21(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_22(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_23(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_24(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_25(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_26(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_27(rx7,cw);if(rx8>>7u){g_win_f13_ex++;u32 rx9=bool_f13_step_w_28(rx8,cw);if(rx9>>7u){g_win_f13_ex++;u32 rx10=bool_f13_step_w_29(rx9,cw);if(rx10>>7u){g_win_f13_ex++;u32 rx11=bool_f13_step_w_30(rx10,cw);if(rx11>>7u){g_win_f13_ex++;u32 rx12=bool_f13_step_w_31(rx11,cw);if(rx12>>7u){g_f14_win_w14=cw;f13_leaf_v13();}}}}}}}}}}}}}}cw^=0x00440000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b17(u32 st,u32 w14){
g_win_f13_p++;u32 cw=(w14>>17u&1u)?(w14^0x00860000u):w14;u32 br=0u;do{u32 r=bool_f13_step_17(st,br);if(r>>7u){dfs_f13_b18(r,cw);}cw^=0x00860000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b7(u32 st,u32 w14){
g_win_f13_p++;u32 cw=(w14>>7u&1u)?(w14^0x00000080u):w14;u32 br=0u;do{u32 r=bool_f13_step_7(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_8(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_9(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_10(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_11(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_12(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_13(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_14(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_15(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_16(rx7,cw);if(rx8>>7u){dfs_f13_b17(rx8,cw);}}}}}}}}}}cw^=0x00000080u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b2(u32 st,u32 w14){
g_win_f13_p++;u32 cw=(w14>>2u&1u)?(w14^0x40060204u):w14;u32 br=0u;do{u32 r=bool_f13_step_2(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_3(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_4(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_5(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_6(rx2,cw);if(rx3>>7u){dfs_f13_b7(rx3,cw);}}}}}cw^=0x40060204u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b0(u32 st,u32 w14){
g_win_f13_p++;u32 cw=(w14&1u)?(w14^0x00020801u):w14;u32 br=0u;do{u32 r=bool_f13_step_0(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_1(r,cw);if(rx0>>7u){dfs_f13_b2(rx0,cw);}}cw^=0x00020801u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void eq17_leaf_v13(void){
u32 cw15=g_leaf_w15,cw16=g_leaf_w16;g_win_eq17++;u32 EL12=g_p1_o.cEL12-cw16,ER12=g_p1_o.cER12-cw16;u32 AL8=g_p1_o.cAL8-cw16,AR8=g_p1_o.cAR8-cw16;u32 _db_l=(((g_p1_b01>>1u)&1u)<<21u)|((g_p1_b01&1u)<<25u);u32 EL11_b=g_p1_o.EL11_cL-(g_p1_o.ne14L&EL12),ER11_b=(g_p1_o.EL11_cR+_db_l)-(g_p1_o.ne14R&ER12);u32 T1_11_cL=0u-g_p1_o.bA7L,T1_11_cR=0u-g_p1_o.bA7R;
u32 T1_11_L=T1_11_cL-(g_p1_o.a109xL&AL8),T1_11_R=T1_11_cR-(g_p1_o.a109xR&AR8);u32 EL11=EL11_b-cw15,ER11=ER11_b-cw15;u32 AL7=EL11-T1_11_L,AR7=ER11-T1_11_R;u32 T1_10_L=g_out_T1_10_Lb-MAJ(g_p1_o.AL9,AL8,AL7),T1_10_R=g_out_T1_10_Rb-MAJ(g_p1_o.AR9,AR8,AR7);u32 CE10_L=g_out_CE10_Lb-CH(g_p1_o.EL13,EL12,EL11),CE10_R=g_out_CE10_Rb-CH(g_p1_o.ER13,ER12,ER11);u32 _rhs14_base=((g_p1_o.AR9-g_p1_o.AL9)-(bool_S0_64(AR8)-bool_S0_64(AL8)))-((g_out_T1_13_R-g_out_T1_13_L)-(bool_S1_64(ER12)-bool_S1_64(EL12)));u32 _fi=g_p1_f14_idx,_d14_cur=bool_mux8_u32(_fi,g_pp_d14_s0,g_pp_d14_s1,g_pp_d14_s2,g_pp_d14_s3,g_pp_d14_s4,g_pp_d14_s5,g_pp_d14_s6,g_pp_d14_s7);g_f14_ca1=CE10_R-T1_10_R-_d14_cur;g_f14_ca2=CE10_L-T1_10_L;g_f14_ce1=CE10_R-_d14_cur;g_f14_ce2=CE10_L;g_f14_mar_b=AR8&AR7;g_f14_mar_x=AR8^AR7;g_f14_mal_b=AL8&AL7;g_f14_mal_x=AL8^AL7;g_f14_cer_b=ER12&ER11;g_f14_cer_e=~ER12;g_f14_cel_b=EL12&EL11;g_f14_cel_e=~EL12;g_f14_AL8=AL8;g_f14_AR8=AR8;g_f14_EL12=EL12;g_f14_ER12=ER12;g_f14_T1_11_L=T1_11_L;g_f14_T1_11_R=T1_11_R;
g_f14_EL11_b=EL11_b;g_f14_ER11_b=ER11_b;g_f14_cw15=cw15;g_f14_cw16=cw16;u32 _w14_0=bool_mux8_u32(_fi,g_pp_w14_s00,g_pp_w14_s10,g_pp_w14_s20,g_pp_w14_s30,g_pp_w14_s40,g_pp_w14_s50,g_pp_w14_s60,g_pp_w14_s70),_w14_1=bool_mux8_u32(_fi,g_pp_w14_s01,g_pp_w14_s11,g_pp_w14_s21,g_pp_w14_s31,g_pp_w14_s41,g_pp_w14_s51,g_pp_w14_s61,g_pp_w14_s71),_w14_2=bool_mux8_u32(_fi,g_pp_w14_s02,g_pp_w14_s12,g_pp_w14_s22,g_pp_w14_s32,g_pp_w14_s42,g_pp_w14_s52,g_pp_w14_s62,g_pp_w14_s72),_w14_3=bool_mux8_u32(_fi,g_pp_w14_s03,g_pp_w14_s13,g_pp_w14_s23,g_pp_w14_s33,g_pp_w14_s43,g_pp_w14_s53,g_pp_w14_s63,g_pp_w14_s73),_w14_4=bool_mux8_u32(_fi,g_pp_w14_s04,g_pp_w14_s14,g_pp_w14_s24,g_pp_w14_s34,g_pp_w14_s44,g_pp_w14_s54,g_pp_w14_s64,g_pp_w14_s74),_w14_5=bool_mux8_u32(_fi,g_pp_w14_s05,g_pp_w14_s15,g_pp_w14_s25,g_pp_w14_s35,g_pp_w14_s45,g_pp_w14_s55,g_pp_w14_s65,g_pp_w14_s75);g_p1_d13_id=0u;g_f14_rhs14=_rhs14_base+g_pp_d13[0];dfs_f13_b0(0x30u,_w14_0);dfs_f13_b0(0x30u,_w14_1);g_p1_d13_id=1u;g_f14_rhs14=_rhs14_base+g_pp_d13[1];dfs_f13_b0(0x30u,_w14_2);g_p1_d13_id=2u;g_f14_rhs14=_rhs14_base+g_pp_d13[2];dfs_f13_b0(0x30u,_w14_3);g_p1_d13_id=3u;g_f14_rhs14=_rhs14_base+g_pp_d13[3];dfs_f13_b0(0x30u,_w14_4);dfs_f13_b0(0x30u,_w14_5);}
LOCAL_INLINE u32 bool_add_b21(u32 x,u32 b){
u32 c=b&1u,r=x&0x1FFFFFu;u32 x0=(x>>21u)&1u,x1=(x>>22u)&1u,x2=(x>>23u)&1u,x3=(x>>24u)&1u,x4=(x>>25u)&1u,x5=(x>>26u)&1u,x6=(x>>27u)&1u,x7=(x>>28u)&1u,x8=(x>>29u)&1u,x9=(x>>30u)&1u,x10=(x>>31u)&1u;r|=(x0^c)<<21u;c&=x0;r|=(x1^c)<<22u;c&=x1;r|=(x2^c)<<23u;c&=x2;r|=(x3^c)<<24u;c&=x3;r|=(x4^c)<<25u;c&=x4;r|=(x5^c)<<26u;c&=x5;r|=(x6^c)<<27u;c&=x6;r|=(x7^c)<<28u;c&=x7;r|=(x8^c)<<29u;c&=x8;r|=(x9^c)<<30u;c&=x9;r|=(x10^c)<<31u;return r;}
LOCAL_INLINE u32 bool_add_b25(u32 x,u32 b){
u32 c=b&1u,r=x&0x1FFFFFFu;u32 x0=(x>>25u)&1u,x1=(x>>26u)&1u,x2=(x>>27u)&1u,x3=(x>>28u)&1u,x4=(x>>29u)&1u,x5=(x>>30u)&1u,x6=(x>>31u)&1u;r|=(x0^c)<<25u;c&=x0;r|=(x1^c)<<26u;c&=x1;r|=(x2^c)<<27u;c&=x2;r|=(x3^c)<<28u;c&=x3;r|=(x4^c)<<29u;c&=x4;r|=(x5^c)<<30u;c&=x5;r|=(x6^c)<<31u;return r;}
/* Exact Winner-1 algebraic dfs_L helpers (AST-counted, 0 RAM, 0 local stack arrays, 200k-vec verified). */
LOCAL_INLINE u32 bool_w1_adv_00_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
LOCAL_INLINE u32 bool_w1_adv_10_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 el1=el11^1u,er1=er11^1u,tL1=tL^1u,x91=x9^1u,tR1=tR^1u,x111=x11^1u;
u32 mR1=majR^mxR,mL1=majL^mxL,cR1=chR^(er13^1u),cL1=chL^(el13^1u);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
LOCAL_INLINE u32 bool_w1_adv_01_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL,er1=er11^neR,tL1=tL^neL,tR1=tR^neR,dAL=neL^axL,dAR=neR^axR,x91=x9^dAL,x111=x11^dAR;
u32 aL1=aL^1u,aR1=aR^1u,eL1=eL^1u,eR1=eR^1u,a7L1=a7L^dAL,a7R1=a7R^dAR;
u32 mR1=(ar9&aR1)^((mxR^1u)&a7R1),mL1=(al9&aL1)^((mxL^1u)&a7L1);
u32 cR1=(er13&eR1)^((er13^1u)&er1),cL1=(el13&eL1)^((el13^1u)&el1);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6&(ebL1^1u),nb7=b7&(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
LOCAL_INLINE u32 bool_w1_adv_11_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL^1u,er1=er11^neR^1u,tL1=tL^neL^1u,tR1=tR^neR^1u,dAL=neL^axL^1u,dAR=neR^axR^1u,x91=x9^dAL,x111=x11^dAR;
u32 aL1=aL^1u,aR1=aR^1u,eL1=eL^1u,eR1=eR^1u,a7L1=a7L^dAL,a7R1=a7R^dAR;
u32 mR1=(ar9&aR1)^((mxR^1u)&a7R1),mL1=(al9&aL1)^((mxL^1u)&a7L1);
u32 cR1=(er13&eR1)^((er13^1u)&er1),cL1=(el13&eL1)^((el13^1u)&el1);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6|(ebL1^1u),nb7=b7|(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
LOCAL_INLINE u32 bool_w1_gm12(u32 cw15,u32 b01){
u32 b0=b01&1u,g0=(cw15>>13u)&1u,g1=(cw15>>16u)&1u,g2=(cw15>>17u)&1u,sel=b0^(((cw15>>27u)^(cw15>>10u))&1u);
u32 lo=g0^(sel&((g0&g1)^1u)),hi=(g1^1u)^(sel&(g0^(g1^1u)));
return lo^(g2&(lo^hi));}
LOCAL_INLINE u32 bool_w1_adv_ex1(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15,u32 u16){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0^((cEL^b0^1u)&(u16^b0)),nb1=b1^((cER^b1^1u)&(u16^b1)),nb2=b2^((cAL^b2^1u)&(u16^b2)),nb3=b3^((cAR^b3^1u)&(u16^b3));
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}

#define _W1_EX_BASE_RHB(b,elr_w,rh_bit,u15_e,u16_e) \
  u32 _cEL=bit_u32_const(g_p1_o.cEL12,(b)),_cER=bit_u32_const(g_p1_o.cER12,(b)),_cAL=bit_u32_const(g_p1_o.cAL8,(b)),_cAR=bit_u32_const(g_p1_o.cAR8,(b)); \
  u32 _e11L=bit_u32_const(g_p1_o.EL11_cL,(b)),_e11R=bit_u32_const((elr_w),(b)),_neL=bit_u32_const(g_p1_o.ne14L,(b)),_neR=bit_u32_const(g_p1_o.ne14R,(b)); \
  u32 _axL=bit_u32_const(g_p1_o.a109xL,(b)),_axR=bit_u32_const(g_p1_o.a109xR,(b)),_bA7L=bit_u32_const(g_p1_o.bA7L,(b)),_bA7R=bit_u32_const(g_p1_o.bA7R,(b)); \
  u32 _ar9=bit_u32_const(g_p1_o.AR9,(b)),_al9=bit_u32_const(g_p1_o.AL9,(b)),_er13=bit_u32_const(g_p1_o.ER13,(b)),_el13=bit_u32_const(g_p1_o.EL13,(b)),_rh=(rh_bit); \
  u32 _x0=_cEL^(cs&1u),_x1=_cER^((cs>>1u)&1u),_x2=_cAL^((cs>>2u)&1u),_x3=_cAR^((cs>>3u)&1u),_x4=_e11L^((cs>>4u)&1u),_x5=_e11R^((cs>>5u)&1u); \
  u32 _eL=_x0^(u16_e),_eR=_x1^(u16_e),_aL=_x2^(u16_e),_aR=_x3^(u16_e); \
  u32 _aeL=_neL&_eL,_aeR=_neR&_eR,_ebL=_x4^_aeL,_ebR=_x5^_aeR,_xaL=_axL&_aL,_xaR=_axR&_aR; \
  u32 _k6=((cs>>6u)&1u)^(u15_e),_k7=((cs>>7u)&1u)^(u15_e),_el11=_ebL^_k6,_er11=_ebR^_k7; \
  u32 _k8L=_bA7L^((cs>>8u)&1u),_tL=_el11^_k8L,_x9=_tL^_xaL,_a7L=_x9^((cs>>9u)&1u); \
  u32 _k8R=_bA7R^((cs>>10u)&1u),_tR=_er11^_k8R,_x11=_tR^_xaR,_a7R=_x11^((cs>>11u)&1u); \
  u32 _mxR=_ar9^_aR,_majR=(_ar9&_aR)^(_mxR&_a7R),_mxL=_al9^_aL,_majL=(_al9&_aL)^(_mxL&_a7L); \
  u32 _chR=(_er13&_eR)^((_er13^1u)&_er11),_chL=(_el13&_eL)^((_el13^1u)&_el11); \
  u32 _bok00=(((cs>>12u)&1u)^1u^_rh)^(_majR^_chL^(_majL^1u)^(_chR^1u))
#define _W1_EX_BASE(b,elr_w,rh_w,u15_e,u16_e) _W1_EX_BASE_RHB(b,elr_w,bit_u32_const((rh_w),(b)),u15_e,u16_e)
#define _RH_B7_8(b) bool_mux2_1b(g_p1_f6,bit_u32_const(g_p1_rh_t0,(b)),bit_u32_const(g_p1_rh_t4,(b)))
#define _RH_B10_19(b) bool_mux4_1b(g_p1_s9,g_p1_f6,bit_u32_const(g_p1_rh_t0,(b)),bit_u32_const(g_p1_rh_t4,(b)),bit_u32_const(g_p1_rh_t1,(b)),bit_u32_const(g_p1_rh_t5,(b)))
#define _W1_ADV00() bool_w1_adv_00_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh)
#define _W1_ADV10() bool_w1_adv_10_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_mxR,_mxL,_er13,_el13,_rh)
#define _W1_ADV01() bool_w1_adv_01_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_aL,_aR,_eL,_eR,_a7L,_a7R,_ar9,_al9,_er13,_el13,_mxR,_mxL,_rh)
#define _W1_ADV11() bool_w1_adv_11_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_aL,_aR,_eL,_eR,_a7L,_a7R,_ar9,_al9,_er13,_el13,_mxR,_mxL,_rh)
#define _W1_ADVEX(u15_e,u16_e) bool_w1_adv_ex1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e),(u16_e))
#define _W1_CNT(pfx) do{g_p1_##pfx##_lo=bool_lfsr4(g_p1_##pfx##_lo);if(bool_eq4_1(g_p1_##pfx##_lo))g_p1_##pfx##_hi=bool_inc36(g_p1_##pfx##_hi);}while(0)
#define _W1_CNTQ() do{g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);}while(0)
LOCAL_NOINLINE void dfs_L_b30(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE(30u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),(w15>>30u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>30u)&1u)?(w16^0x40000000u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>30u)&1u,0u);{u32 cs=_n,_w15_31=w15,_w16_31=_w160;_W1_CNT(ex1);_W1_EX_BASE(31u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),(_w15_31>>31u)&1u,(_w16_31>>31u)&1u);if(_bok00){g_leaf_w15=_w15_31;g_leaf_w16=_w16_31;eq17_leaf_v13();}}}
if(_b10){u32 _w161=_w160^0x40000000u;_W1_EX_BASE(30u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),(w15>>30u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>30u)&1u,1u);{u32 cs=_n,_w15_31=w15,_w16_31=_w161;_W1_CNT(ex1);_W1_EX_BASE(31u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),(_w15_31>>31u)&1u,(_w16_31>>31u)&1u);if(_bok00){g_leaf_w15=_w15_31;g_leaf_w16=_w16_31;eq17_leaf_v13();}}}
}
LOCAL_NOINLINE void dfs_L_b28(u32 cs,u32 w15,u32 w16){
_W1_CNT(p15);
_W1_EX_BASE(28u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),0u,(w16>>28u)&1u);
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));
u32 _w150=((w15>>28u)&1u)?(w15^0x10000000u):w15;
if(_bok00){u32 _n=_W1_ADVEX(0u,(w16>>28u)&1u);{u32 cs=_n,_w15_29=_w150,_w16_29=w16;_W1_CNT(ex1);u32 _u15_29=(_w15_29>>29u)&1u,_u16_29=(_w16_29>>29u)&1u;_W1_EX_BASE(29u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),_u15_29,_u16_29);if(_bok00){u32 _ncs_29=_W1_ADVEX(_u15_29,_u16_29);dfs_L_b30(_ncs_29,_w15_29,_w16_29);}}}
if(_b01){u32 _w151=_w150^0x10000000u;_W1_EX_BASE(28u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),1u,(w16>>28u)&1u);(void)_bok00;u32 _n=_W1_ADVEX(1u,(w16>>28u)&1u);{u32 cs=_n,_w15_29=_w151,_w16_29=w16;_W1_CNT(ex1);u32 _u15_29=(_w15_29>>29u)&1u,_u16_29=(_w16_29>>29u)&1u;_W1_EX_BASE(29u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),_u15_29,_u16_29);if(_bok00){u32 _ncs_29=_W1_ADVEX(_u15_29,_u16_29);dfs_L_b30(_ncs_29,_w15_29,_w16_29);}}}
}
LOCAL_NOINLINE void dfs_L_b27(u32 cs,u32 w15,u32 w16){
_W1_CNT(p15);
_W1_EX_BASE(27u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),0u,(w16>>27u)&1u);
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));
u32 _w150=((w15>>27u)&1u)?(w15^0x88000000u):w15;
if(_bok00){u32 _cw15=_w150;if(bool_w1_gm12(_cw15,g_p1_b01)){
u32 _n=_W1_ADVEX(0u,(w16>>27u)&1u);dfs_L_b28(_n,_cw15,w16);}}
if(_b01){u32 _cw15=(_w150^0x88000000u);if(bool_w1_gm12(_cw15,g_p1_b01)){
_W1_EX_BASE(27u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),1u,(w16>>27u)&1u);(void)_bok00;u32 _n=_W1_ADVEX(1u,(w16>>27u)&1u);dfs_L_b28(_n,_cw15,w16);}}
}
LOCAL_NOINLINE void dfs_L_b24(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE(24u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),(w15>>24u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>24u)&1u)?(w16^0x01000000u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>24u)&1u,0u);{u32 cs=_n,_w15_25=w15,_w16_25=_w160;_W1_CNT(ex1);u32 _u15_25=(_w15_25>>25u)&1u,_u16_25=(_w16_25>>25u)&1u;_W1_EX_BASE(25u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),_u15_25,_u16_25);if(_bok00){u32 _ncs_25=_W1_ADVEX(_u15_25,_u16_25);{u32 cs=_ncs_25,_w15_26=_w15_25,_w16_26=_w16_25;if((((_w16_26>>16u)^(_w16_26>>23u)^(_w16_26>>24u)^(_w16_26>>26u))&1u))_w16_26^=0x04000000u;_W1_CNT(ex1);u32 _u15_26=(_w15_26>>26u)&1u,_u16_26=(_w16_26>>26u)&1u;_W1_EX_BASE(26u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),_u15_26,_u16_26);if(_bok00){u32 _ncs_26=_W1_ADVEX(_u15_26,_u16_26);dfs_L_b27(_ncs_26,_w15_26,_w16_26);}}}}}
if(_b10){u32 _w161=_w160^0x01000000u;_W1_EX_BASE(24u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),(w15>>24u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>24u)&1u,1u);{u32 cs=_n,_w15_25=w15,_w16_25=_w161;_W1_CNT(ex1);u32 _u15_25=(_w15_25>>25u)&1u,_u16_25=(_w16_25>>25u)&1u;_W1_EX_BASE(25u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),_u15_25,_u16_25);if(_bok00){u32 _ncs_25=_W1_ADVEX(_u15_25,_u16_25);{u32 cs=_ncs_25,_w15_26=_w15_25,_w16_26=_w16_25;if((((_w16_26>>16u)^(_w16_26>>23u)^(_w16_26>>24u)^(_w16_26>>26u))&1u))_w16_26^=0x04000000u;_W1_CNT(ex1);u32 _u15_26=(_w15_26>>26u)&1u,_u16_26=(_w16_26>>26u)&1u;_W1_EX_BASE(26u,(g_p1_b01==0u?g_p1_el_b01_0:g_p1_b01==1u?g_p1_el_b01_1:g_p1_b01==2u?g_p1_el_b01_2:g_p1_el_b01_3),(g_p1_b01==0u?g_p1_rh_b01_0:g_p1_b01==1u?g_p1_rh_b01_1:g_p1_b01==2u?g_p1_rh_b01_2:g_p1_rh_b01_3),_u15_26,_u16_26);if(_bok00){u32 _ncs_26=_W1_ADVEX(_u15_26,_u16_26);dfs_L_b27(_ncs_26,_w15_26,_w16_26);}}}}}
}
LOCAL_NOINLINE void dfs_L_b22(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE(22u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),(w15>>22u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>22u)&1u)?(w16^0x00400000u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>22u)&1u,0u);{u32 cs=_n,_w15_23=w15,_w16_23=_w160;_W1_CNT(ex1);u32 _u15_23=(_w15_23>>23u)&1u,_u16_23=(_w16_23>>23u)&1u;_W1_EX_BASE(23u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),_u15_23,_u16_23);if(_bok00){u32 _ncs_23=_W1_ADVEX(_u15_23,_u16_23);dfs_L_b24(_ncs_23,_w15_23,_w16_23);}}}
if(_b10){u32 _w161=_w160^0x00400000u;_W1_EX_BASE(22u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),(w15>>22u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>22u)&1u,1u);{u32 cs=_n,_w15_23=w15,_w16_23=_w161;_W1_CNT(ex1);u32 _u15_23=(_w15_23>>23u)&1u,_u16_23=(_w16_23>>23u)&1u;_W1_EX_BASE(23u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),_u15_23,_u16_23);if(_bok00){u32 _ncs_23=_W1_ADVEX(_u15_23,_u16_23);dfs_L_b24(_ncs_23,_w15_23,_w16_23);}}}
}
LOCAL_NOINLINE void dfs_L_b21(u32 cs,u32 w15,u32 w16){
_W1_CNT(p15);
_W1_EX_BASE(21u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),0u,(w16>>21u)&1u);
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));
u32 _w150=((w15>>21u)&1u)?(w15^0x00200000u):w15;
_w150&=~0x01000000u;u32 sav=g_p1_b01;
if(_bok00){u32 _cw15=_w150,_b0=((_cw15>>12u)^(_cw15>>21u))&1u;g_p1_b01=sav|_b0;_cw15|=(_b0<<24u);u32 _cw16=w16^(_b0<<31u);
u32 _n=_W1_ADVEX(0u,(w16>>21u)&1u);dfs_L_b22(_n,_cw15,_cw16);}
if(_b01){u32 _cw15=(_w150^0x00200000u),_b0=((_cw15>>12u)^(_cw15>>21u))&1u;g_p1_b01=sav|_b0;_cw15|=(_b0<<24u);u32 _cw16=w16^(_b0<<31u);
{_W1_EX_BASE(21u,((g_p1_b01>>1u)?g_p1_el_b11:g_p1_el_b10),((g_p1_b01>>1u)?g_p1_rh_b11:g_p1_rh_b10),1u,(w16>>21u)&1u);(void)_bok00;u32 _n=_W1_ADVEX(1u,(w16>>21u)&1u);dfs_L_b22(_n,_cw15,_cw16);}}
g_p1_b01=sav;
}
LOCAL_NOINLINE void dfs_L_b20(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);_W1_CNT(b20);
u32 _rh20=bool_mux8_hi12_1b(g_p1_f14_idx,g_p1_rh_t0,g_p1_rh_t1,g_p1_rh_t2,g_p1_rh_t3,g_p1_rh_t4,g_p1_rh_t5,g_p1_rh_t6,g_p1_rh_t7);g_p1_rh_b10=_rh20;g_p1_rh_b11=bool_add_b21(_rh20,1u);g_p1_rh_b01_0=g_p1_rh_b10;g_p1_rh_b01_1=bool_add_b25(g_p1_rh_b10,1u);g_p1_rh_b01_2=g_p1_rh_b11;g_p1_rh_b01_3=bool_add_b25(g_p1_rh_b11,1u);
_W1_EX_BASE(20u,g_p1_o.EL11_cR,_rh20,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=w15&~0x00100000u,_w160=((w16>>20u)&1u)?(w16^0x00100000u):w16,sav=g_p1_b01;
g_p1_b01=0u;if(_bok00){u32 _n=_W1_ADV00();dfs_L_b21(_n,_w150,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b21(_n,_w150,_w160^0x00100000u);}
g_p1_b01=2u;if(_b01){u32 _n=_W1_ADV10();dfs_L_b21(_n,_w150|0x00100000u,_w160^0x00800000u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b21(_n,_w150|0x00100000u,(_w160^0x00800000u)^0x00100000u);}
g_p1_b01=sav;
}
LOCAL_NOINLINE void dfs_L_b18(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE_RHB(18u,g_p1_o.EL11_cR,_RH_B10_19(18u),(w15>>18u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>18u)&1u)?(w16^0x00040000u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>18u)&1u,0u);{u32 cs=_n,_w15_19=w15,_w16_19=_w160;if(((_w16_19>>19u)^(_w16_19>>10u))&1u)_w16_19^=0x00080000u;_W1_CNT(ex1);u32 _u15_19=(_w15_19>>19u)&1u,_u16_19=(_w16_19>>19u)&1u;_W1_EX_BASE_RHB(19u,g_p1_o.EL11_cR,_RH_B10_19(19u),_u15_19,_u16_19);if(_bok00){u32 _ncs_19=_W1_ADVEX(_u15_19,_u16_19);dfs_L_b20(_ncs_19,_w15_19,_w16_19);}}}
if(_b10){u32 _w161=_w160^0x00040000u;_W1_EX_BASE_RHB(18u,g_p1_o.EL11_cR,_RH_B10_19(18u),(w15>>18u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>18u)&1u,1u);{u32 cs=_n,_w15_19=w15,_w16_19=_w161;if(((_w16_19>>19u)^(_w16_19>>10u))&1u)_w16_19^=0x00080000u;_W1_CNT(ex1);u32 _u15_19=(_w15_19>>19u)&1u,_u16_19=(_w16_19>>19u)&1u;_W1_EX_BASE_RHB(19u,g_p1_o.EL11_cR,_RH_B10_19(19u),_u15_19,_u16_19);if(_bok00){u32 _ncs_19=_W1_ADVEX(_u15_19,_u16_19);dfs_L_b20(_ncs_19,_w15_19,_w16_19);}}}
}
LOCAL_NOINLINE void dfs_L_b17(u32 cs,u32 w15,u32 w16){
_W1_CNT(p15);
_W1_EX_BASE_RHB(17u,g_p1_o.EL11_cR,_RH_B10_19(17u),0u,(w16>>17u)&1u);
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));
u32 _w150=((w15>>17u)&1u)?(w15^0x00020000u):w15;
if(_bok00){u32 _n=_W1_ADVEX(0u,(w16>>17u)&1u);dfs_L_b18(_n,_w150,w16);}
if(_b01){u32 _w151=_w150^0x00020000u;_W1_EX_BASE_RHB(17u,g_p1_o.EL11_cR,_RH_B10_19(17u),1u,(w16>>17u)&1u);(void)_bok00;u32 _n=_W1_ADVEX(1u,(w16>>17u)&1u);dfs_L_b18(_n,_w151,w16);}
}
LOCAL_NOINLINE void dfs_L_b16(u32 cs,u32 w15,u32 w16){
_W1_CNT(p15);
_W1_EX_BASE_RHB(16u,g_p1_o.EL11_cR,_RH_B10_19(16u),0u,(w16>>16u)&1u);
u32 _b01=_bok00^((_mxR^_mxL)^(_er13^_el13));
u32 _w150=((w15>>16u)&1u)?(w15^0x00010000u):w15;
if(_bok00){u32 _n=_W1_ADVEX(0u,(w16>>16u)&1u);dfs_L_b17(_n,_w150,w16);}
if(_b01){u32 _w151=_w150^0x00010000u;_W1_EX_BASE_RHB(16u,g_p1_o.EL11_cR,_RH_B10_19(16u),1u,(w16>>16u)&1u);(void)_bok00;u32 _n=_W1_ADVEX(1u,(w16>>16u)&1u);dfs_L_b17(_n,_w151,w16);}
}
LOCAL_NOINLINE void dfs_L_b15(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE_RHB(15u,g_p1_o.EL11_cR,_RH_B10_19(15u),(w15>>15u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>15u)&1u)?(w16^0x00008000u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>15u)&1u,0u);dfs_L_b16(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x00008000u;_W1_EX_BASE_RHB(15u,g_p1_o.EL11_cR,_RH_B10_19(15u),(w15>>15u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>15u)&1u,1u);dfs_L_b16(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b13(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE_RHB(13u,g_p1_o.EL11_cR,_RH_B10_19(13u),0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>13u)&1u)?(w15^0x00002000u):w15,_w160=((w16>>13u)&1u)?(w16^0x10002000u):w16;
if(_bok00){u32 _n=_W1_ADV00();{u32 cs=_n,_w15_14=_w150,_w16_14=_w160;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE_RHB(14u,g_p1_o.EL11_cR,_RH_B10_19(14u),_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
if(_b01){u32 _n=_W1_ADV10();{u32 cs=_n,_w15_14=_w150^0x00002000u,_w16_14=_w160;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE_RHB(14u,g_p1_o.EL11_cR,_RH_B10_19(14u),_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
if(_b10){u32 _n=_W1_ADV01();{u32 cs=_n,_w15_14=_w150,_w16_14=_w160^0x10002000u;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE_RHB(14u,g_p1_o.EL11_cR,_RH_B10_19(14u),_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
if(_b11){u32 _n=_W1_ADV11();{u32 cs=_n,_w15_14=_w150^0x00002000u,_w16_14=_w160^0x10002000u;_W1_CNT(ex1);u32 _u15_14=(_w15_14>>14u)&1u,_u16_14=(_w16_14>>14u)&1u;_W1_EX_BASE_RHB(14u,g_p1_o.EL11_cR,_RH_B10_19(14u),_u15_14,_u16_14);if(_bok00){u32 _ncs_14=_W1_ADVEX(_u15_14,_u16_14);dfs_L_b15(_ncs_14,_w15_14,_w16_14);}}}
}
LOCAL_NOINLINE void dfs_L_b12(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE_RHB(12u,g_p1_o.EL11_cR,_RH_B10_19(12u),0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>12u)&1u)?(w15^0x00801000u):w15,_w160=((w16>>12u)&1u)?(w16^0x00011000u):w16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b13(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b13(_n,_w150^0x00801000u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b13(_n,_w150,_w160^0x00011000u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b13(_n,_w150^0x00801000u,_w160^0x00011000u);}
}
LOCAL_NOINLINE void dfs_L_b11(u32 cs,u32 w15,u32 w16){
u32 _w160=w16&~0x00000800u;
{g_p1_f14_idx=(g_p1_f6<<2u)|g_p1_s9;u32 cw15=w15,u15=(cw15>>11u)&1u;
_W1_CNT(p16);_W1_EX_BASE_RHB(11u,g_p1_o.EL11_cR,_RH_B10_19(11u),u15,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
if(_bok00){u32 _n=_W1_ADVEX(u15,0u);dfs_L_b12(_n,cw15,_w160);}
if(_b10){u32 _w161=_w160^0x00000800u;{_W1_EX_BASE_RHB(11u,g_p1_o.EL11_cR,_RH_B10_19(11u),u15,1u);(void)_bok00;u32 _n=_W1_ADVEX(u15,1u);dfs_L_b12(_n,cw15,_w161);}}}
{g_p1_f14_idx=(g_p1_f6<<2u)|2u|(g_p1_s9^1u);u32 cw15=w15^0x24000800u,u15=(cw15>>11u)&1u;
_W1_CNT(p16);_W1_EX_BASE_RHB(11u,g_p1_o.EL11_cR,_RH_B10_19(11u),u15,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
if(_bok00){u32 _n=_W1_ADVEX(u15,0u);dfs_L_b12(_n,cw15,_w160);}
if(_b10){u32 _w161=_w160^0x00000800u;{_W1_EX_BASE_RHB(11u,g_p1_o.EL11_cR,_RH_B10_19(11u),u15,1u);(void)_bok00;u32 _n=_W1_ADVEX(u15,1u);dfs_L_b12(_n,cw15,_w161);}}}
}
LOCAL_NOINLINE void dfs_L_b10(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE_RHB(10u,g_p1_o.EL11_cR,_RH_B10_19(10u),0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>10u)&1u)?(w15^0x2a000400u):w15,_w160=((w16>>10u)&1u)?(w16^0x80004400u):w16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b11(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b11(_n,_w150^0x2a000400u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b11(_n,_w150,_w160^0x80004400u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b11(_n,_w150^0x2a000400u,_w160^0x80004400u);}
}
LOCAL_NOINLINE void dfs_L_b9(u32 cs,u32 w15,u32 w16){
u32 _w160=w16&~0x00000200u;
{g_p1_s9=0u;u32 cw15=w15,u15=(cw15>>9u)&1u,_rhb0=bool_mux2_1b(g_p1_f6,bit_u32_const(g_p1_rh_t0,9u),bit_u32_const(g_p1_rh_t4,9u));
_W1_CNT(p16);_W1_EX_BASE_RHB(9u,g_p1_o.EL11_cR,_rhb0,u15,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
if(_bok00){u32 _n=_W1_ADVEX(u15,0u);dfs_L_b10(_n,cw15,_w160);}
if(_b10){u32 _w161=_w160^0x00000200u;{_W1_EX_BASE_RHB(9u,g_p1_o.EL11_cR,_rhb0,u15,1u);(void)_bok00;u32 _n=_W1_ADVEX(u15,1u);dfs_L_b10(_n,cw15,_w161);}}}
{g_p1_s9=1u;u32 cw15=w15^0xa4000000u,u15=(cw15>>9u)&1u,_rhb1=bool_mux2_1b(g_p1_f6,bit_u32_const(g_p1_rh_t1,9u),bit_u32_const(g_p1_rh_t5,9u));
_W1_CNT(p16);_W1_EX_BASE_RHB(9u,g_p1_o.EL11_cR,_rhb1,u15,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
if(_bok00){u32 _n=_W1_ADVEX(u15,0u);dfs_L_b10(_n,cw15,_w160);}
if(_b10){u32 _w161=_w160^0x00000200u;{_W1_EX_BASE_RHB(9u,g_p1_o.EL11_cR,_rhb1,u15,1u);(void)_bok00;u32 _n=_W1_ADVEX(u15,1u);dfs_L_b10(_n,cw15,_w161);}}}
}
LOCAL_NOINLINE void dfs_L_b8(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE_RHB(8u,g_p1_o.EL11_cR,_RH_B7_8(8u),(w15>>8u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>8u)&1u)?(w16^0x20100100u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>8u)&1u,0u);dfs_L_b9(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x20100100u;_W1_EX_BASE_RHB(8u,g_p1_o.EL11_cR,_RH_B7_8(8u),(w15>>8u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>8u)&1u,1u);dfs_L_b9(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b7(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE_RHB(7u,g_p1_o.EL11_cR,_RH_B7_8(7u),(w15>>7u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>7u)&1u)?(w16^0x00000080u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>7u)&1u,0u);dfs_L_b8(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x00000080u;_W1_EX_BASE_RHB(7u,g_p1_o.EL11_cR,_RH_B7_8(7u),(w15>>7u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>7u)&1u,1u);dfs_L_b8(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b6(u32 cs,u32 w15,u32 w16){
u32 _w15b=w15&~0x00000040u,_w160=((w16>>6u)&1u)?(w16^0x00800040u):w16;
{g_p1_f6=0u;u32 _w150=_w15b;
_W1_CNTQ();_W1_EX_BASE(6u,g_p1_o.EL11_cR,g_p1_rh_t0,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b7(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b7(_n,_w150^0x00000040u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b7(_n,_w150,_w160^0x00800040u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b7(_n,_w150^0x00000040u,_w160^0x00800040u);}}
{g_p1_f6=1u;u32 _w150=_w15b^0x22800000u;
_W1_CNTQ();_W1_EX_BASE(6u,g_p1_o.EL11_cR,g_p1_rh_t4,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b7(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b7(_n,_w150^0x00000040u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b7(_n,_w150,_w160^0x00800040u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b7(_n,_w150^0x00000040u,_w160^0x00800040u);}}
}
LOCAL_NOINLINE void dfs_L_b5(u32 cs,u32 w15,u32 w16){
_W1_CNT(p16);
_W1_EX_BASE(5u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>5u)&1u,0u);
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _b10=_bok00^(((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL));
u32 _w160=((w16>>5u)&1u)?(w16^0x00000020u):w16;
if(_bok00){u32 _n=_W1_ADVEX((w15>>5u)&1u,0u);dfs_L_b6(_n,w15,_w160);}
if(_b10){u32 _w161=_w160^0x00000020u;_W1_EX_BASE(5u,g_p1_o.EL11_cR,g_p1_o.rhs15,(w15>>5u)&1u,1u);(void)_bok00;u32 _n=_W1_ADVEX((w15>>5u)&1u,1u);dfs_L_b6(_n,w15,_w161);}
}
LOCAL_NOINLINE void dfs_L_b3(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(3u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>3u)&1u)?(w15^0x00000008u):w15,_w160=((w16>>3u)&1u)?(w16^0x00000008u):w16;
if(_bok00){u32 _n=_W1_ADV00();{u32 cs=_n,_w15_4=_w150,_w16_4=_w160;_W1_CNT(ex1);u32 _u15_4=(_w15_4>>4u)&1u,_u16_4=(_w16_4>>4u)&1u;_W1_EX_BASE(4u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_4,_u16_4);if(_bok00){u32 _ncs_4=_W1_ADVEX(_u15_4,_u16_4);dfs_L_b5(_ncs_4,_w15_4,_w16_4);}}}
if(_b01){u32 _n=_W1_ADV10();{u32 cs=_n,_w15_4=_w150^0x00000008u,_w16_4=_w160;_W1_CNT(ex1);u32 _u15_4=(_w15_4>>4u)&1u,_u16_4=(_w16_4>>4u)&1u;_W1_EX_BASE(4u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_4,_u16_4);if(_bok00){u32 _ncs_4=_W1_ADVEX(_u15_4,_u16_4);dfs_L_b5(_ncs_4,_w15_4,_w16_4);}}}
if(_b10){u32 _n=_W1_ADV01();{u32 cs=_n,_w15_4=_w150,_w16_4=_w160^0x00000008u;_W1_CNT(ex1);u32 _u15_4=(_w15_4>>4u)&1u,_u16_4=(_w16_4>>4u)&1u;_W1_EX_BASE(4u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_4,_u16_4);if(_bok00){u32 _ncs_4=_W1_ADVEX(_u15_4,_u16_4);dfs_L_b5(_ncs_4,_w15_4,_w16_4);}}}
if(_b11){u32 _n=_W1_ADV11();{u32 cs=_n,_w15_4=_w150^0x00000008u,_w16_4=_w160^0x00000008u;_W1_CNT(ex1);u32 _u15_4=(_w15_4>>4u)&1u,_u16_4=(_w16_4>>4u)&1u;_W1_EX_BASE(4u,g_p1_o.EL11_cR,g_p1_o.rhs15,_u15_4,_u16_4);if(_bok00){u32 _ncs_4=_W1_ADVEX(_u15_4,_u16_4);dfs_L_b5(_ncs_4,_w15_4,_w16_4);}}}
}
LOCAL_NOINLINE void dfs_L_b2(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(2u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>2u)&1u)?(w15^0x00000004u):w15,_w160=((w16>>2u)&1u)?(w16^0x00000004u):w16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b3(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b3(_n,_w150^0x00000004u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b3(_n,_w150,_w160^0x00000004u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b3(_n,_w150^0x00000004u,_w160^0x00000004u);}
}
LOCAL_NOINLINE void dfs_L_b1(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(1u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>1u)&1u)?(w15^0x00000002u):w15,_w160=((w16>>1u)&1u)?(w16^0x00000002u):w16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b2(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b2(_n,_w150^0x00000002u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b2(_n,_w150,_w160^0x00000002u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b2(_n,_w150^0x00000002u,_w160^0x00000002u);}
}
LOCAL_NOINLINE void dfs_L_b0(u32 cs,u32 w15,u32 w16){
_W1_CNTQ();
_W1_EX_BASE(0u,g_p1_o.EL11_cR,g_p1_o.rhs15,0u,0u);
u32 _db15=(_mxR^_mxL)^(_er13^_el13),_b01=_bok00^_db15;
u32 _dAL=_neL^_axL,_dAR=_neR^_axR,_dmR=(_dAR^(_ar9^(_dAR&_mxR)))^_a7R,_dmL=(_dAL^(_al9^(_dAL&_mxL)))^_a7L;
u32 _db16=((_dmR^_dmL)^(_er13|_neR))^(_el13|_neL),_b10=_bok00^_db16,_b11=_b01^_db16;
u32 _w150=((w15>>0u)&1u)?(w15^0x00000001u):w15,_w160=((w16>>0u)&1u)?(w16^0x00200011u):w16;
if(_bok00){u32 _n=_W1_ADV00();dfs_L_b1(_n,_w150,_w160);}
if(_b01){u32 _n=_W1_ADV10();dfs_L_b1(_n,_w150^0x00000001u,_w160);}
if(_b10){u32 _n=_W1_ADV01();dfs_L_b1(_n,_w150,_w160^0x00200011u);}
if(_b11){u32 _n=_W1_ADV11();dfs_L_b1(_n,_w150^0x00000001u,_w160^0x00200011u);}
}
LOCAL_INLINE void bool_eval_outer_r42(void){
u32 A18=g_pp_A_top,E18=g_pp_E_top;u32 KW18L=g_pp_KW_topL,KW18R=g_pp_KW_topR,KW17L=g_pp_KW_m1L,KW17R=g_pp_KW_m1R;u32 K16R=g_pp_K_m2R,K15R=g_pp_KW_m3R,DW6P14=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;u32 A17=g_in_A17|RING_APM|CG25_C0V;u32 AL16=g_in_db|CORE_A1_19,AR16=g_in_db|CORE_A2_19;u32 EL17=g_in_gb|(CORE_E1_20|CG25_C2V),ER17=g_in_gb|(CORE_E2_20|CG25_C2V);u32 EL16=g_in_hb|CORE_E1_19,ER16=g_in_hb;u32 ER15=g_in_ER15|CG25_C4V,EL15=bool_el15_from_er15(ER15);u32 AL15=g_in_AL15,AR15=AL15^B31_DK;u32 a18s=A18-bool_S0_64(A17);u32 xL16_15=AL16^AL15,xR16_15=xL16_15^(CORE_M_A19^B31_DK);
u32 x17_16L=A17^AL16,x17_16R=x17_16L^CORE_M_A19;u32 T1_18_L=a18s-((x17_16L&xL16_15)^AL16);u32 T1_18_R=a18s-((x17_16R&xR16_15)^AR16);u32 AL14=E18-T1_18_L,AR14=E18-T1_18_R;u32 s1e17L=bool_S1_64(EL17),s1e17R=s1e17L^S1_ME20;u32 e16_15L=EL16^EL15,e16_15R=e16_15L^(CORE_M_E19^0x80000200u);u32 EL14=T1_18_L-s1e17L-(EL15^(EL17&e16_15L))-KW18L;u32 ER14=T1_18_R-s1e17R-(ER15^(ER17&e16_15R))-KW18R;u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;u32 s0a16L=bool_S0_64(AL16),s0a16R=s0a16L^S0_MA19;
u32 T1_17_L=A17-(s0a16L+((xL16_15&xL15_14)^AL15));u32 T1_17_R=A17-(s0a16R+((xR16_15&xR15_14)^AR15));u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME19;u32 EL13=T1_17_L-s1e16L-CH(EL16,EL15,EL14)-KW17L;u32 ER13=T1_17_R-s1e16R-CH(ER16,ER15,ER14)-KW17R;u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_DK;u32 T1_16_L=AL16-(s0a15L+((xL15_14&xL14_13)^AL14));u32 T1_16_R=AR16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));u32 s1_er15=bool_S1_64(ER15);u32 cEL12=T1_16_L-SHA256_K_16-bool_s1_el15_from_er15(s1_er15)-CH(EL15,EL14,EL13);
u32 cER12=T1_16_R-K16R-s1_er15-CH(ER15,ER14,ER13);u32 T1_10_Lb=AL10-bool_S0_64(AL9),T1_10_Rb=AR10-bool_S0_64(AR9);u32 CE10_Lb_nk=T1_14_L-bool_S1_64(EL13);u32 CE10_Rb_nk=T1_14_R-bool_S1_64(ER13);g_out_AL10=AL10;g_out_AR10=AR10;g_out_T1_14_L=T1_14_L;g_out_T1_14_R=T1_14_R;g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;g_out_T1_10_Lb=T1_10_Lb;g_out_T1_10_Rb=T1_10_Rb;g_out_CE10_Lb=CE10_Lb_nk-SHA256_K_14;g_out_CE10_Rb=CE10_Rb_nk-SHA256_K_14;
g_p1_o.cEL12=cEL12;g_p1_o.cER12=cER12;g_p1_o.cAL8=cEL12-T1_12_L;g_p1_o.cAR8=cER12-T1_12_R;g_p1_o.EL11_cL=T1_15_L-SHA256_K_15-bool_S1_64(EL14)-(EL14&EL13);g_p1_o.EL11_cR=T1_15_R-K15R-bool_S1_64(ER14)-(ER14&ER13);g_p1_o.ne14L=~EL14;g_p1_o.ne14R=~ER14;g_p1_o.bA7L=bool_S0_64(AL10)+(AL10&AL9)-AL11;g_p1_o.bA7R=bool_S0_64(AR10)+(AR10&AR9)-AR11;g_p1_o.a109xL=xL10_9;g_p1_o.a109xR=xR10_9;g_p1_o.AL9=AL9;g_p1_o.AR9=AR9;g_p1_o.EL13=EL13;g_p1_o.ER13=ER13;
u32 _rh0=DW6P14-(CE10_Rb_nk-CE10_Lb_nk)+(T1_10_Rb-T1_10_Lb);g_p1_o.rhs15=_rh0;g_p1_rh_t0=_rh0;g_p1_rh_t4=_rh0-0x000000c0u;g_p1_rh_t1=_rh0+0x01900200u;g_p1_rh_t5=g_p1_rh_t4+0x01900200u;g_p1_rh_t2=g_p1_rh_t1+0x00700000u;g_p1_rh_t3=_rh0+0xff900000u;g_p1_rh_t6=g_p1_rh_t5+0x00700000u;g_p1_rh_t7=g_p1_rh_t4+0xff900000u;g_p1_el_b10=g_p1_o.EL11_cR;g_p1_el_b11=bool_add_b21(g_p1_o.EL11_cR,1u);g_p1_el_b01_0=g_p1_el_b10;g_p1_el_b01_1=bool_add_b25(g_p1_el_b10,1u);g_p1_el_b01_2=g_p1_el_b11;g_p1_el_b01_3=bool_add_b25(g_p1_el_b11,1u);}
LOCAL_NOINLINE void phase1_eval_outer(void){
g_p1_b01=0u;g_p1_f14_idx=0u;g_p1_f6=0u;g_p1_s9=0u;bool_eval_outer_r42();dfs_L_b0(P1_CS_INIT_V3,0x06c08100u,0x0c230000u);}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p15_hi >= P1_SUB_CAP_P17_HI || \
g_win_p16_hi>=P1_SUB_CAP_P18_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq17>=P1_SUB_CAP_EQ17||g_win_f13_p>=P1_SUB_CAP_F13_P||\
g_win_f13_ex>=P1_SUB_CAP_F13_EX||g_win_b20_hi>=P1_SUB_CAP_B20_HI||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){
g_p1_q_lo=1u;g_p1_p15_lo=1u;g_p1_p16_lo=1u;g_p1_ex1_lo=1u;g_p1_b20_lo=1u;g_win_q_hi=0ULL;g_win_p15_hi=0ULL;g_win_p16_hi=0ULL;g_win_ex1_hi=0ULL;g_win_b20_hi=0ULL;g_win_eq17=0ULL;g_win_f13_p=0ULL;g_win_f13_ex=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();g_p1_q_hi=0u;g_p1_p15_hi=0ULL;g_p1_p16_hi=0ULL;g_p1_ex1_hi=0ULL;g_p1_b20_hi=0ULL;bool_unpack_r42_outer_0();phase1_eval_outer();bool_unpack_r42_outer_1();phase1_eval_outer();bool_unpack_r42_outer_2();phase1_eval_outer();bool_unpack_r42_outer_3();phase1_eval_outer();bool_unpack_r42_outer_4();phase1_eval_outer();bool_unpack_r42_outer_5();phase1_eval_outer();bool_unpack_r42_outer_6();phase1_eval_outer();bool_unpack_r42_outer_7();phase1_eval_outer();
bool_unpack_r42_outer_8();phase1_eval_outer();g_win_q_hi+=(u64)g_p1_q_hi;g_win_p15_hi+=g_p1_p15_hi;g_win_p16_hi+=g_p1_p16_hi;g_win_ex1_hi+=g_p1_ex1_hi;g_win_b20_hi+=g_p1_b20_hi;}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){
g_p1_n_f14=0ULL;g_p1_win_done=0u;g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;
phase1_run_subwindow();}return g_p1_win_done;}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
(void)phase1_run_window();lo++;
if(lo==0ULL)hi++;
}return(g_ncores>0u)?1u:0u;}
LOCAL_INLINE u32 bool_add_const32_k(u32 x,u32 K){
return x+K;}
LOCAL_INLINE u32 bool_s1_54(u32 x){
return s1(x);}
LOCAL_INLINE u32 bool_s0_61(u32 x){
return s0(x);}
LOCAL_INLINE u32 bool_ctz64(u64 x){
  u64 lb=x&(0ULL-x);u32 r=0u;
  if((lb&0xFFFFFFFF00000000ULL)!=0ULL)r|=32u;
  if((lb&0xFFFF0000FFFF0000ULL)!=0ULL)r|=16u;
  if((lb&0xFF00FF00FF00FF00ULL)!=0ULL)r|=8u;
  if((lb&0xF0F0F0F0F0F0F0F0ULL)!=0ULL)r|=4u;
  if((lb&0xCCCCCCCCCCCCCCCCULL)!=0ULL)r|=2u;
  if((lb&0xAAAAAAAAAAAAAAAAULL)!=0ULL)r|=1u;
  return r;}
#define _D_FA(a,b,c,s,co) do{u32 _a=(a),_b=(b),_c=(c),_t=_a^_b;(s)=_t^_c;(co)=(_a&_b)|(_t&_c);}while(0)
#define _D_HA(a,b,s,co) do{u32 _a=(a),_b=(b);(s)=_a^_b;(co)=_a&_b;}while(0)
/* Exact width-matched Dadda popcnt95: FA=88, HA=1, XOR=0, EXACT_GATES=442 (88*5 + 1*2). */
LOCAL_INLINE u32 bool_popcnt95_dadda(u64 v0,u64 v1){
u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5,s6,c6,s7,c7;
u32 s8,c8,s9,c9,s10,c10,s11,c11,s12,c12,s13,c13,s14,c14,s15,c15;
u32 s16,c16,s17,c17,s18,c18,s19,c19,s20,c20,s21,c21,s22,c22,s23,c23;
u32 s24,c24,s25,c25,s26,c26,s27,c27,s28,c28,s29,c29,s30,c30,s31,c31;
u32 s32,c32,s33,c33,s34,c34,s35,c35,s36,c36,s37,c37,s38,c38,s39,c39;
u32 s40,c40,s41,c41,s42,c42,s43,c43,s44,c44,s45,c45,s46,c46,s47,c47;
u32 s48,c48,s49,c49,s50,c50,s51,c51,s52,c52,s53,c53,s54,c54,s55,c55;
u32 s56,c56,s57,c57,s58,c58,s59,c59,s60,c60,s61,c61,s62,c62,s63,c63;
u32 s64,c64,s65,c65,s66,c66,s67,c67,s68,c68,s69,c69,s70,c70,s71,c71;
u32 s72,c72,s73,c73,s74,c74,s75,c75,s76,c76,s77,c77,s78,c78,s79,c79;
u32 s80,c80,s81,c81,s82,c82,s83,c83,s84,c84,s85,c85,s86,c86,s87,c87;
u32 s88,c88;
_D_FA(((u32)((v0>>0u)&1ULL)),((u32)((v0>>1u)&1ULL)),((u32)((v0>>2u)&1ULL)),s0,c0);_D_FA(((u32)((v0>>3u)&1ULL)),((u32)((v0>>4u)&1ULL)),((u32)((v0>>5u)&1ULL)),s1,c1);_D_FA(((u32)((v0>>6u)&1ULL)),((u32)((v0>>7u)&1ULL)),((u32)((v0>>8u)&1ULL)),s2,c2);_D_FA(((u32)((v0>>9u)&1ULL)),((u32)((v0>>10u)&1ULL)),((u32)((v0>>11u)&1ULL)),s3,c3);
_D_FA(((u32)((v0>>12u)&1ULL)),((u32)((v0>>13u)&1ULL)),((u32)((v0>>14u)&1ULL)),s4,c4);_D_FA(((u32)((v0>>15u)&1ULL)),((u32)((v0>>16u)&1ULL)),((u32)((v0>>17u)&1ULL)),s5,c5);_D_FA(((u32)((v0>>18u)&1ULL)),((u32)((v0>>19u)&1ULL)),((u32)((v0>>20u)&1ULL)),s6,c6);_D_FA(((u32)((v0>>21u)&1ULL)),((u32)((v0>>22u)&1ULL)),((u32)((v0>>23u)&1ULL)),s7,c7);
_D_FA(((u32)((v0>>24u)&1ULL)),((u32)((v0>>25u)&1ULL)),((u32)((v0>>26u)&1ULL)),s8,c8);_D_FA(((u32)((v0>>27u)&1ULL)),((u32)((v0>>28u)&1ULL)),((u32)((v0>>29u)&1ULL)),s9,c9);_D_FA(((u32)((v0>>30u)&1ULL)),((u32)((v0>>31u)&1ULL)),((u32)((v0>>32u)&1ULL)),s10,c10);_D_FA(((u32)((v0>>33u)&1ULL)),((u32)((v0>>34u)&1ULL)),((u32)((v0>>35u)&1ULL)),s11,c11);
_D_FA(((u32)((v0>>36u)&1ULL)),((u32)((v0>>37u)&1ULL)),((u32)((v0>>38u)&1ULL)),s12,c12);_D_FA(((u32)((v0>>39u)&1ULL)),((u32)((v0>>40u)&1ULL)),((u32)((v0>>41u)&1ULL)),s13,c13);_D_FA(((u32)((v0>>42u)&1ULL)),((u32)((v0>>43u)&1ULL)),((u32)((v0>>44u)&1ULL)),s14,c14);_D_FA(((u32)((v0>>45u)&1ULL)),((u32)((v0>>46u)&1ULL)),((u32)((v0>>47u)&1ULL)),s15,c15);
_D_FA(((u32)((v0>>48u)&1ULL)),((u32)((v0>>49u)&1ULL)),((u32)((v0>>50u)&1ULL)),s16,c16);_D_FA(((u32)((v0>>51u)&1ULL)),((u32)((v0>>52u)&1ULL)),((u32)((v0>>53u)&1ULL)),s17,c17);_D_FA(((u32)((v0>>54u)&1ULL)),((u32)((v0>>55u)&1ULL)),((u32)((v0>>56u)&1ULL)),s18,c18);_D_FA(((u32)((v0>>57u)&1ULL)),((u32)((v0>>58u)&1ULL)),((u32)((v0>>59u)&1ULL)),s19,c19);
_D_FA(((u32)((v0>>60u)&1ULL)),((u32)((v0>>61u)&1ULL)),((u32)((v0>>62u)&1ULL)),s20,c20);_D_FA(((u32)((v0>>63u)&1ULL)),((u32)((v1>>0u)&1ULL)),((u32)((v1>>1u)&1ULL)),s21,c21);_D_FA(((u32)((v1>>2u)&1ULL)),((u32)((v1>>3u)&1ULL)),((u32)((v1>>4u)&1ULL)),s22,c22);_D_FA(((u32)((v1>>5u)&1ULL)),((u32)((v1>>6u)&1ULL)),((u32)((v1>>7u)&1ULL)),s23,c23);
_D_FA(((u32)((v1>>8u)&1ULL)),((u32)((v1>>9u)&1ULL)),((u32)((v1>>10u)&1ULL)),s24,c24);_D_FA(((u32)((v1>>11u)&1ULL)),((u32)((v1>>12u)&1ULL)),((u32)((v1>>13u)&1ULL)),s25,c25);_D_FA(((u32)((v1>>14u)&1ULL)),((u32)((v1>>15u)&1ULL)),((u32)((v1>>16u)&1ULL)),s26,c26);_D_FA(((u32)((v1>>17u)&1ULL)),((u32)((v1>>18u)&1ULL)),((u32)((v1>>19u)&1ULL)),s27,c27);
_D_FA(((u32)((v1>>20u)&1ULL)),((u32)((v1>>21u)&1ULL)),((u32)((v1>>22u)&1ULL)),s28,c28);_D_FA(((u32)((v1>>23u)&1ULL)),((u32)((v1>>24u)&1ULL)),((u32)((v1>>25u)&1ULL)),s29,c29);_D_FA(((u32)((v1>>26u)&1ULL)),((u32)((v1>>27u)&1ULL)),((u32)((v1>>28u)&1ULL)),s30,c30);_D_FA(((u32)((v1>>29u)&1ULL)),((u32)((v1>>30u)&1ULL)),s0,s31,c31);
_D_FA(s1,s2,s3,s32,c32);_D_FA(s4,s5,s6,s33,c33);_D_FA(s7,s8,s9,s34,c34);_D_FA(s10,s11,s12,s35,c35);
_D_FA(s13,s14,s15,s36,c36);_D_FA(s16,s17,s18,s37,c37);_D_FA(s19,s20,s21,s38,c38);_D_FA(s22,s23,s24,s39,c39);
_D_FA(s25,s26,s27,s40,c40);_D_FA(s28,s29,s30,s41,c41);_D_FA(s31,s32,s33,s42,c42);_D_FA(s34,s35,s36,s43,c43);
_D_FA(s37,s38,s39,s44,c44);_D_FA(s40,s41,s42,s45,c45);_D_FA(s43,s44,s45,s46,c46);_D_FA(c0,c1,c2,s47,c47);
_D_FA(c3,c4,c5,s48,c48);_D_FA(c6,c7,c8,s49,c49);_D_FA(c9,c10,c11,s50,c50);_D_FA(c12,c13,c14,s51,c51);
_D_FA(c15,c16,c17,s52,c52);_D_FA(c18,c19,c20,s53,c53);_D_FA(c21,c22,c23,s54,c54);_D_FA(c24,c25,c26,s55,c55);
_D_FA(c27,c28,c29,s56,c56);_D_FA(c30,c31,c32,s57,c57);_D_FA(c33,c34,c35,s58,c58);_D_FA(c36,c37,c38,s59,c59);
_D_FA(c39,c40,c41,s60,c60);_D_FA(c42,c43,c44,s61,c61);_D_FA(c45,c46,s47,s62,c62);_D_FA(s48,s49,s50,s63,c63);
_D_FA(s51,s52,s53,s64,c64);_D_FA(s54,s55,s56,s65,c65);_D_FA(s57,s58,s59,s66,c66);_D_FA(s60,s61,s62,s67,c67);
_D_FA(s63,s64,s65,s68,c68);_D_FA(s66,s67,s68,s69,c69);_D_FA(c47,c48,c49,s70,c70);_D_FA(c50,c51,c52,s71,c71);
_D_FA(c53,c54,c55,s72,c72);_D_FA(c56,c57,c58,s73,c73);_D_FA(c59,c60,c61,s74,c74);_D_FA(c62,c63,c64,s75,c75);
_D_FA(c65,c66,c67,s76,c76);_D_FA(c68,c69,s70,s77,c77);_D_FA(s71,s72,s73,s78,c78);_D_FA(s74,s75,s76,s79,c79);
_D_FA(s77,s78,s79,s80,c80);_D_FA(c70,c71,c72,s81,c81);_D_FA(c73,c74,c75,s82,c82);_D_FA(c76,c77,c78,s83,c83);
_D_FA(c79,c80,s81,s84,c84);_D_FA(s82,s83,s84,s85,c85);_D_FA(c81,c82,c83,s86,c86);_D_FA(c84,c85,s86,s87,c87);
_D_HA(c86,c87,s88,c88);
return ((s46)<<0u)|((s69)<<1u)|((s80)<<2u)|((s85)<<3u)|((s87)<<4u)|((s88)<<5u)|((c88)<<6u);}
#undef _D_HA

LOCAL_INLINE u32 bool_add_u9_cmp_s1(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0xffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S1_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s2a(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x7fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S2A_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s2b(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x3fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S2B_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s3(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x1fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S3_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4a1(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x7ffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4A1_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4a2(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x3ffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4A2_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4b(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0xffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4B_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4c(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x1fffffffULL;*acc=v;return(u32)(v<R42_CAP_S4C_MACRO);}
LOCAL_INLINE u32 bool_inc32(u32 x){
return x+1u;}
LOCAL_INLINE u32 bool_eq16_0(u32 x){
return(u32)((x&0xFFFFu)==0u);}
LOCAL_INLINE u32 bool_add_u16_u32(u32 x,u32 y){
return x+(y&0xFFFFu);}
LOCAL_INLINE u32 bool_s1_u16_exact(u32 x){
return s1(x&0xFFFFu);}
LOCAL_INLINE u32 bool_s0_u16_exact(u32 x){
return s0(x&0xFFFFu);}
LOCAL_INLINE u32 bool_add_s1u16_u32(u32 x,u32 y){
return x+(y&0x7FFFE03Fu);}
LOCAL_INLINE u32 bool_add_s0u16_u32(u32 x,u32 y){
return x+(y&0xFFFFDFFFU);}

/* 9-stage carry-deferred b4_18k_Q F_6: S0=86g, S1=74g, S2a=53g, S2b=49g, S3=76g, S4a1=95g, S4a2=48g, S4b=97g, S4c=183g. */
LOCAL_INLINE u32 bool_f6_s0_v3(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32*sg_c4,u32*wlo_o,u32*mj4,u32*nc4){
u32 sg_lo=(a42&0xfu)+(cg&0xfu),sc4=(sg_lo>>4u)&1u;
u32 s4b=((a42>>4u)^(cg>>4u)^sc4)&1u;
u32 mj=mx&a3,m4b=(mj>>4u)&1u;
u32 nc_lo=(ncb^(cx&sg_lo))&0xfu,n4b=((ncb>>4u)^((cx>>4u)&s4b))&1u;
u32 w_lo=(c6e&0xfu)+(nb42&0xfu)+(mj&0xfu)+nc_lo;
*sg_c4=sc4;*wlo_o=w_lo;*mj4=m4b;*nc4=n4b;
return(((c6e>>4u)^(nb42>>4u)^m4b^n4b^(w_lo>>4u))^1u)&1u;}
LOCAL_INLINE u32 bool_f6_s1_v3(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 sg_c4,u32 w_lo,u32 mj4,u32 nc4,u32*cs1_o,u32*w5_out){
u32 sg=((a42>>4u)&0xfu)+((cg>>4u)&0xfu)+sg_c4;
u32 mj=mj4|((((mx>>5u)&(a3>>5u))&0x7u)<<1u);
u32 nc=nc4|((((ncb>>5u)^((cx>>5u)&(sg>>1u)))&0x7u)<<1u);
u32 w=((c6e>>4u)&0xfu)+((nb42>>4u)&0xfu)+mj+nc+((w_lo>>4u)&0x3u);
*cs1_o=((sg>>4u)&1u)|(((w>>4u)&3u)<<1u);*w5_out=(w>>1u)&1u;
return((w>>3u)^1u)&1u;}
LOCAL_INLINE u32 bool_f6_s2a_v5(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs1,u32 w5,u32 b1,u32*cs_out,u32*v_out,u32*q_out){
u32 sg=((a42>>8u)&3u)+((cg>>8u)&3u)+(cs1&1u);
u32 mj=((mx>>8u)&(a3>>8u))&3u,nc=((ncb>>8u)^((cx>>8u)&sg))&3u;
u32 w=((c6e>>8u)&3u)+((nb42>>8u)&3u)+mj+nc+((cs1>>1u)&3u);
u32 v=w&1u,q=(w>>1u)&1u;
*cs_out=(sg>>2u)|((w>>2u)<<1u);*v_out=v;*q_out=q;
return((v|(w5&q))&((v&(w5^q^b1))^1u))&1u;}
LOCAL_INLINE u32 bool_f6_s2b_v5(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32 f11,u32*cs_out,u32*w10_out){
u32 sg=((a42>>10u)&3u)+((cg>>10u)&3u)+(cs&1u);
u32 mj=((mx>>10u)&(a3>>10u))&3u,nc=((ncb>>10u)^((cx>>10u)&sg))&3u;
u32 w=((c6e>>10u)&3u)+((nb42>>10u)&3u)+mj+nc+(cs>>1u);
*cs_out=(sg>>2u)|((w>>2u)<<1u);*w10_out=w&1u;
return((w5^(w>>1u)^f11)^1u)&1u;}
LOCAL_INLINE u32 bool_f6_s3_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 v,u32 w5,u32 b0,u32 b1,u32 f6,u32*cs_out,u32*w12_out){
u32 sg=((a42>>12u)&7u)+((cg>>12u)&7u)+(cs&1u);
u32 mj=((mx>>12u)&(a3>>12u))&7u,nc=((ncb>>12u)^((cx>>12u)&sg))&7u;
u32 w=((c6e>>12u)&7u)+((nb42>>12u)&7u)+mj+nc+(cs>>1u);
*cs_out=(sg>>3u)|((w>>3u)<<1u);*w12_out=w&1u;
return(((w>>2u)^1u)&((v^1u)|(w5^(w>>1u)^b0^b1^f6)))&1u;}
LOCAL_INLINE u32 bool_f6_s4a1_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32*cs_out,u32*w15_out){
u32 sg=((a42>>15u)&0xfu)+((cg>>15u)&0xfu)+(cs&1u);
u32 mj=((mx>>15u)&(a3>>15u))&0xfu,nc=((ncb>>15u)^((cx>>15u)&sg))&0xfu;
u32 w=((c6e>>15u)&0xfu)+((nb42>>15u)&0xfu)+mj+nc+(cs>>1u);
u32 w15b=w&1u;
*cs_out=(sg>>4u)|((w>>4u)<<1u);*w15_out=w15b;
return(u32)(((w&8u)|((w5^1u)&w15b))==0u);}
LOCAL_INLINE u32 bool_f6_s4a2_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32*cs_out){
u32 sg=((a42>>19u)&3u)+((cg>>19u)&3u)+(cs&1u);
u32 mj=((mx>>19u)&(a3>>19u))&3u,nc=((ncb>>19u)^((cx>>19u)&sg))&3u;
u32 w=((c6e>>19u)&3u)+((nb42>>19u)&3u)+mj+nc+(cs>>1u);
*cs_out=(sg>>2u)|((w>>2u)<<1u);
return(u32)((w&3u)==0u);}
LOCAL_INLINE u32 bool_f6_s4b_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w12,u32 f6,u32*cs_out){
u32 sg=((a42>>21u)&0xfu)+((cg>>21u)&0xfu)+(cs&1u);
u32 mj=((mx>>21u)&(a3>>21u))&0xfu,nc=((ncb>>21u)^((cx>>21u)&sg))&0xfu;
u32 w=((c6e>>21u)&0xfu)+((nb42>>21u)&0xfu)+mj+nc+(cs>>1u);
*cs_out=(sg>>4u)|((w>>4u)<<1u);
return(u32)(((w&0xau)|((w12^(w>>2u)^f6)&1u))==0u);}
LOCAL_INLINE u32 bool_f6_s4c_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32 w10,u32 w12,u32 w15b,u32 b1,u32 f6,u32 f11,u32 f9){
u32 sg=(a42>>25u)+(cg>>25u)+(cs&1u);
u32 mj=(mx>>25u)&(a3>>25u),nc=(ncb>>25u)^((cx>>25u)&sg);
u32 w=(c6e>>25u)+(nb42>>25u)+mj+nc+(cs>>1u);
u32 xf96=f9^f6,xf119=f11^f9,x10_31=w10^(w>>6u);
u32 bad=(w>>5u)|(w5^(w>>1u)^f9)|(w10^w^f6)|(w10^(w>>4u)^xf96)|(x10_31^(w>>2u)^xf119)|(w15b&(((w>>6u)^b1)|(w10^w12^b1)));
return(bad^1u)&1u;}
typedef struct{state8_t s;u32 wr;}rb_p2_t;
LOCAL_NOINLINE rb_p2_t v42_rb_p2(state8_t s,u32 k,u32 tgt){
u32 a=s.w[0],b=s.w[1],c=s.w[2],d=s.w[3],e=s.w[4],f=s.w[5],g=s.w[6],h=s.w[7];
u32 t2=S0(a)+MAJ(a,b,c),t1=tgt-t2,wr=t1-h-S1(e)-CH(e,f,g)-k;
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,k);rb_p2_t r={{{a,b,c,d,e,f,g,h}},wr};return r;}
LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core,u32 ci){
  if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
  g_macro_n_w16++;
  u32 s6_0=g_c_S6_0[ci],s6_1=g_c_S6_1[ci],s6_2=g_c_S6_2[ci],s6_3=g_c_S6_3[ci];
  u32 s6_4=g_c_S6_4[ci],s6_5=g_c_S6_5[ci],s6_6=g_c_S6_6[ci],s6_7=g_c_S6_7[ci];
  u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;
  u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);state8_t _ss=cv1;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 sg=_ss.w[6],sh=_ss.w[7];
  blk16_t mr;for(u32 i=0u;i<6u;i++)mr.w[i]=ml.w[i];
  u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg),d_w7=s6_6-sg;
  u32 w6p=g_c_WL_6[ci]+d_w6,w7p=g_c_WL_7[ci]+d_w7;
  u32 bf_c=(u32)g_c_B01[ci],b0_c=bf_c&1u,b1_c=(bf_c>>1u)&1u,fi_c=bf_c>>2u,d14_c=g_pp_d14_t8[fi_c];
  u32 db_c=(b1_c<<21u)|(b0_c<<25u),d15_c=R42_DW15-db_c,d6_c=R42_DW6;
  u32 dw7_c=g_c_DW7[ci],t7_c=R42_T7_WT1(bf_c&3u);
  if(ds0_add(w6p,d6_c)!=(0u-d14_c)||ds0_add(w7p,dw7_c)!=t7_c)return 0u;
  ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+dw7_c;
  ml.w[8]=g_c_WL_8[ci];mr.w[8]=g_c_WR_8[ci];ml.w[9]=g_c_WL_9[ci];mr.w[9]=g_c_WR_9[ci];
  ml.w[10]=g_c_WL_10[ci];mr.w[10]=g_c_WR_10[ci];
  u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
  ml.w[11]=g_c_WL_11[ci];mr.w[11]=ml.w[11]+dw11_k;
  ml.w[12]=g_c_WL_12[ci];mr.w[12]=ml.w[12]+R42_DW12;
  u32 d13_id=(u32)g_c_D13_ID[ci],d13_v=g_pp_d13[d13_id];
  ml.w[13]=g_c_WL_13[ci];mr.w[13]=ml.w[13]+d13_v;
  ml.w[14]=g_c_WL_14[ci];mr.w[14]=ml.w[14]+d14_c;
  ml.w[15]=g_c_WL_15[ci];mr.w[15]=ml.w[15]+d15_c;
  u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];u32 dw17_k=w17^R42_W17_L;
  if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
  u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u,b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
  if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
  u32 dw17_a=w17-R42_W17_L;
  u32 a17_v=g_c_L17_0[ci]+dw17_a,e17_v=g_c_L17_4[ci]+dw17_a;
  u32 t1_18v=g_c_L17_7[ci]+S1(e17_v)+CH(e17_v,g_c_L17_5[ci],g_c_L17_6[ci])+SHA256_K_18;
  u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1[ci],g_c_L17_2[ci]);
  u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3[ci]+t1_18v;
  u32 w18=s1(w16_core)+ml.w[11]+s0(ml.w[3])+ml.w[2];
  if(ds0_add(w18,B31_DK)!=(0u-R42_DW17)||ds1_add(w18,B31_DK)!=(0u-d13_v))return 0u;
  if(((ca_v+w18)&CORE_XA)!=RING_APM||((ce_v+w18)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
  if(g_macro_n_g1>=R42_CAP_G1_MACRO)return 0u;
  g_macro_n_g1++;
  state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);
  u32 diff=0u,neq_m=0u;
  for(u32 i=0u;i<8u;i++)diff|=hl.w[i]^hr.w[i];
  for(u32 i=6u;i<16u;i++)neq_m|=ml.w[i]^mr.w[i];
  if(diff!=0u||neq_m==0u)return 0u;
  for(u32 i=0u;i<16u;i++){store_u32_be(&g_r42_out_m0[4u*i],b0.w[i]);store_u32_be(&g_r42_out_m1[4u*i],b0.w[i]);store_u32_be(&g_r42_out_m0[64u+4u*i],ml.w[i]);store_u32_be(&g_r42_out_m1[64u+4u*i],mr.w[i]);}
  g_r42_found=1u;return 1u;}
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_c_S6_0[ci],a8=g_c_S6_1[ci],a7=g_c_S6_2[ci],a6=g_c_S6_3[ci];
  u32 a5=g_c_S6_4[ci]-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_c_S6_5[ci]-a8+S0(a7)+MAJ(a7,a6,a5);
  state8_t _ss=cv1;blk16_t ml;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_c_WL_14[ci])+g_c_WL_9[ci]+s0(ml.w[1])+ml.w[0],w16_core=g_c_W16[ci];
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 check_w7_hit_r42(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 ci){
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_c_CGIV[ci],maj_f=g_c_M54X[ci]&a3;
    u32 ch_f=(~g_c_CH54B[ci])^(g_c_CH54X[ci]&sg_f);
    u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
    u32 fv_w=0x41144090u^(b0_w<<24u)^(b1_w<<20u);
    u32 w6p=(g_c_C6B[ci]-2u+fv_w)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_c_C7B[ci]-a42,dw7_w=g_c_DW7[ci],t7_w=R42_T7_WT1(bf_w&3u);
    if(ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
      g_macro_n_f67++;
      state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
      cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
      b0.w[15]=w15;if(confirm_candidate_r42(b0,cv1,ci))return 1u;}}return 0u;}
#define R42_RND_MAJ_K(w, k) do { \
u32 _t1=h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),(k))+(w);\
u32 _xn=a^b;\
u32 _t2=bool_S0_64(a)+((_xn&xab)^b);\
xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
}while(0)
LOCAL_NOINLINE u32 run_window_r42(void){
  /* 5x64-core masks loaded per chunk below to minimize stack spills */
  u32 _c0=g_p2_b0_c0+1u,_cy0=(u32)(_c0==0u),_c1=g_p2_b0_c1+_cy0,_cy1=_cy0&(u32)(_c1==0u),_c2=g_p2_b0_c2+_cy1;
  g_p2_b0_c0=_c0;g_p2_b0_c1=_c1;g_p2_b0_c2=_c2;
  blk16_t b0;
  b0.w[14]=_c0;b0.w[13]=0u-s0(b0.w[14]);b0.w[12]=0u-s0(b0.w[13]);
  b0.w[4]=_c1;b0.w[3]=0u-(b0.w[12]+s0(b0.w[4]));b0.w[2]=_c2;
  b0.w[11]=0u-(s0(b0.w[3])+b0.w[2]);b0.w[10]=0u-s0(b0.w[11]);
  b0.w[1]=0u-(b0.w[10]+s0(b0.w[2]));b0.w[9]=0u-s0(b0.w[10]);b0.w[8]=0u-s0(b0.w[9]);
  b0.w[0]=0u-(s1(b0.w[14])+b0.w[9]+s0(b0.w[1]));b0.w[7]=0u-s0(b0.w[8]);
  b0.w[5]=pp_s0inv_ch(0u-(b0.w[13]+b0.w[4]));b0.w[6]=pp_s0inv_ch(0u-(b0.w[14]+b0.w[5]));
  u32 w15_cur=0u-(s0(b0.w[7])+b0.w[6]);b0.w[15]=w15_cur;
  u32 a15=SHA256_IV_0,b15=SHA256_IV_1,c15=SHA256_IV_2,d15=SHA256_IV_3;
  u32 e15=SHA256_IV_4,f15=SHA256_IV_5,g15=SHA256_IV_6,h15=SHA256_IV_7;
  sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[0],SHA256_K_0);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[1],SHA256_K_1);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[2],SHA256_K_2);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[3],SHA256_K_3);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[4],SHA256_K_4);
  sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[5],SHA256_K_5);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[6],SHA256_K_6);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[7],SHA256_K_7);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[8],SHA256_K_8);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[9],SHA256_K_9);
  sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[10],SHA256_K_10);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[11],SHA256_K_11);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[12],SHA256_K_12);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[13],SHA256_K_13);sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[14],SHA256_K_14);
  u32 t1_15_base=h15+S1(e15)+CH(e15,f15,g15)+SHA256_K_15+w15_cur;
  u32 a16_cur=t1_15_base+S0(a15)+MAJ(a15,b15,c15),e16_cur=d15+t1_15_base;
  u32 c_r16=g15+SHA256_K_16,c_r17=f15+SHA256_K_17,c_r18=e15+SHA256_K_18,c27=s0(b0.w[12])+b0.w[11];
  u32 a15_xor_b15=a15^b15,e15_xor_f15=e15^f15,w14_b0=b0.w[14],cvi=0u;
  do{
    u32 w15=w15_cur,a=a16_cur,b=a15,c=b15,d=c15,e=e16_cur,f=e15,g=f15,h=g15,xab=a^a15;
    {u32 t1=c_r16+bool_S1_64(e)+(f15^(e&e15_xor_f15)),t2=bool_S0_64(a)+((xab&a15_xor_b15)^a15);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
    u32 w17=bool_s1_54(w15);{u32 t1=c_r17+w17+bool_S1_64(e)+CH(e,f,g),xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
    {u32 t1=c_r18+bool_S1_64(e)+CH(e,f,g),xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
    u32 w19=bool_s1_54(w17);R42_RND_MAJ_K(w19,SHA256_K_19);
    {u32 t1=h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),SHA256_K_20),xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
    u32 w21=bool_s1_54(w19);R42_RND_MAJ_K(w21,SHA256_K_21);
    {u32 _t1=bool_add_u16_u32(h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),SHA256_K_22),cvi),_xn=a^b,_t2=bool_S0_64(a)+((_xn&xab)^b);xab=_xn;h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;}
    u32 w23=bool_s1_54(w21);R42_RND_MAJ_K(w23,SHA256_K_23);
    u32 w24=bool_add_s1u16_u32(w17,bool_s1_u16_exact(cvi));R42_RND_MAJ_K(w24,SHA256_K_24);
    u32 w25=bool_s1_54(w23);R42_RND_MAJ_K(w25,SHA256_K_25);
    u32 w26=bool_s1_54(w24)+w19;R42_RND_MAJ_K(w26,SHA256_K_26);
    u32 w27=bool_s1_54(w25)+c27;R42_RND_MAJ_K(w27,SHA256_K_27);
    u32 w28=bool_s1_54(w26)+w21;R42_RND_MAJ_K(w28,SHA256_K_28);
    u32 w29=bool_add_u16_u32(bool_s1_54(w27),cvi);R42_RND_MAJ_K(w29,SHA256_K_29);
    u32 w30=bool_s1_54(w28)+w23+bool_s0_61(w15)+w14_b0;R42_RND_MAJ_K(w30,SHA256_K_30);
    u32 w31=bool_s1_54(w29)+w24+w15;R42_RND_MAJ_K(w31,SHA256_K_31);
    u32 w32=bool_s1_54(w30)+w25+bool_s0_61(w17);R42_RND_MAJ_K(w32,SHA256_K_32);
    u32 w33=bool_s1_54(w31)+w26+w17;R42_RND_MAJ_K(w33,SHA256_K_33);
    u32 w34=bool_s1_54(w32)+w27+bool_s0_61(w19);R42_RND_MAJ_K(w34,SHA256_K_34);
    u32 w35=bool_s1_54(w33)+w28+w19;R42_RND_MAJ_K(w35,SHA256_K_35);
    u32 w36=bool_s1_54(w34)+w29+bool_s0_61(w21);R42_RND_MAJ_K(w36,SHA256_K_36);
    u32 w37=bool_add_s0u16_u32(bool_s1_54(w35)+w30+w21,bool_s0_u16_exact(cvi));R42_RND_MAJ_K(w37,SHA256_K_37);
    u32 w38=bool_add_u16_u32(bool_s1_54(w36)+w31+bool_s0_61(w23),cvi);R42_RND_MAJ_K(w38,SHA256_K_38);
    u32 w39=bool_s1_54(w37)+w32+bool_s0_61(w24)+w23;R42_RND_MAJ_K(w39,SHA256_K_39);
    u32 w40=bool_s1_54(w38)+w33+bool_s0_61(w25)+w24;R42_RND_MAJ_K(w40,SHA256_K_40);
    u32 w41=bool_s1_54(w39)+w34+bool_s0_61(w26)+w25;
    u32 t1_41=h+bool_S1_64(e)+bool_add_const32_k(CH(e,f,g),SHA256_K_41)+w41,t2_41=bool_S0_64(a)+(((a^b)&xab)^b);
    u32 a42=t1_41+t2_41,a3=bool_add_const32_k(a42,SHA256_IV_0),nb42=~a;
#define _B0(x) ((u32)((x)&1ULL))
#define _B1(x) ((u32)(((x)>>1u)&1ULL))
#define _B2(x) ((u32)(((x)>>2u)&1ULL))
#define _B3(x) ((u32)(((x)>>3u)&1ULL))
#define _B4(x) ((u32)(((x)>>4u)&1ULL))
#define _B5(x) ((u32)(((x)>>5u)&1ULL))
#define _B6(x) ((u32)(((x)>>6u)&1ULL))
#define _B7(x) ((u32)(((x)>>7u)&1ULL))
#define _B8(x) ((u32)(((x)>>8u)&1ULL))
#define _B9(x) ((u32)(((x)>>9u)&1ULL))
#define _B10(x) ((u32)(((x)>>10u)&1ULL))
#define _B11(x) ((u32)(((x)>>11u)&1ULL))
#define _B12(x) ((u32)(((x)>>12u)&1ULL))
#define _B13(x) ((u32)(((x)>>13u)&1ULL))
#define _B14(x) ((u32)(((x)>>14u)&1ULL))
#define _B15(x) ((u32)(((x)>>15u)&1ULL))
#define _B16(x) ((u32)(((x)>>16u)&1ULL))
#define _B17(x) ((u32)(((x)>>17u)&1ULL))
#define _B18(x) ((u32)(((x)>>18u)&1ULL))
#define _B19(x) ((u32)(((x)>>19u)&1ULL))
#define _B20(x) ((u32)(((x)>>20u)&1ULL))
#define _B21(x) ((u32)(((x)>>21u)&1ULL))
#define _B22(x) ((u32)(((x)>>22u)&1ULL))
#define _B23(x) ((u32)(((x)>>23u)&1ULL))
#define _B24(x) ((u32)(((x)>>24u)&1ULL))
#define _B25(x) ((u32)(((x)>>25u)&1ULL))
#define _B26(x) ((u32)(((x)>>26u)&1ULL))
#define _B27(x) ((u32)(((x)>>27u)&1ULL))
#define _B28(x) ((u32)(((x)>>28u)&1ULL))
#define _B29(x) ((u32)(((x)>>29u)&1ULL))
#define _B30(x) ((u32)(((x)>>30u)&1ULL))
#define _B31(x) ((u32)(((x)>>31u)&1ULL))
#define _B32(x) ((u32)(((x)>>32u)&1ULL))
#define _B33(x) ((u32)(((x)>>33u)&1ULL))
#define _B34(x) ((u32)(((x)>>34u)&1ULL))
#define _B35(x) ((u32)(((x)>>35u)&1ULL))
#define _B36(x) ((u32)(((x)>>36u)&1ULL))
#define _B37(x) ((u32)(((x)>>37u)&1ULL))
#define _B38(x) ((u32)(((x)>>38u)&1ULL))
#define _B39(x) ((u32)(((x)>>39u)&1ULL))
#define _B40(x) ((u32)(((x)>>40u)&1ULL))
#define _B41(x) ((u32)(((x)>>41u)&1ULL))
#define _B42(x) ((u32)(((x)>>42u)&1ULL))
#define _B43(x) ((u32)(((x)>>43u)&1ULL))
#define _B44(x) ((u32)(((x)>>44u)&1ULL))
#define _B45(x) ((u32)(((x)>>45u)&1ULL))
#define _B46(x) ((u32)(((x)>>46u)&1ULL))
#define _B47(x) ((u32)(((x)>>47u)&1ULL))
#define _B48(x) ((u32)(((x)>>48u)&1ULL))
#define _B49(x) ((u32)(((x)>>49u)&1ULL))
#define _B50(x) ((u32)(((x)>>50u)&1ULL))
#define _B51(x) ((u32)(((x)>>51u)&1ULL))
#define _B52(x) ((u32)(((x)>>52u)&1ULL))
#define _B53(x) ((u32)(((x)>>53u)&1ULL))
#define _B54(x) ((u32)(((x)>>54u)&1ULL))
#define _B55(x) ((u32)(((x)>>55u)&1ULL))
#define _B56(x) ((u32)(((x)>>56u)&1ULL))
#define _B57(x) ((u32)(((x)>>57u)&1ULL))
#define _B58(x) ((u32)(((x)>>58u)&1ULL))
#define _B59(x) ((u32)(((x)>>59u)&1ULL))
#define _B60(x) ((u32)(((x)>>60u)&1ULL))
#define _B61(x) ((u32)(((x)>>61u)&1ULL))
#define _B62(x) ((u32)(((x)>>62u)&1ULL))
#define _B63(x) ((u32)(((x)>>63u)&1ULL))
#define _M0 0x1ULL
#define _M1 0x2ULL
#define _M2 0x4ULL
#define _M3 0x8ULL
#define _M4 0x10ULL
#define _M5 0x20ULL
#define _M6 0x40ULL
#define _M7 0x80ULL
#define _M8 0x100ULL
#define _M9 0x200ULL
#define _M10 0x400ULL
#define _M11 0x800ULL
#define _M12 0x1000ULL
#define _M13 0x2000ULL
#define _M14 0x4000ULL
#define _M15 0x8000ULL
#define _M16 0x10000ULL
#define _M17 0x20000ULL
#define _M18 0x40000ULL
#define _M19 0x80000ULL
#define _M20 0x100000ULL
#define _M21 0x200000ULL
#define _M22 0x400000ULL
#define _M23 0x800000ULL
#define _M24 0x1000000ULL
#define _M25 0x2000000ULL
#define _M26 0x4000000ULL
#define _M27 0x8000000ULL
#define _M28 0x10000000ULL
#define _M29 0x20000000ULL
#define _M30 0x40000000ULL
#define _M31 0x80000000ULL
#define _M32 0x100000000ULL
#define _M33 0x200000000ULL
#define _M34 0x400000000ULL
#define _M35 0x800000000ULL
#define _M36 0x1000000000ULL
#define _M37 0x2000000000ULL
#define _M38 0x4000000000ULL
#define _M39 0x8000000000ULL
#define _M40 0x10000000000ULL
#define _M41 0x20000000000ULL
#define _M42 0x40000000000ULL
#define _M43 0x80000000000ULL
#define _M44 0x100000000000ULL
#define _M45 0x200000000000ULL
#define _M46 0x400000000000ULL
#define _M47 0x800000000000ULL
#define _M48 0x1000000000000ULL
#define _M49 0x2000000000000ULL
#define _M50 0x4000000000000ULL
#define _M51 0x8000000000000ULL
#define _M52 0x10000000000000ULL
#define _M53 0x20000000000000ULL
#define _M54 0x40000000000000ULL
#define _M55 0x80000000000000ULL
#define _M56 0x100000000000000ULL
#define _M57 0x200000000000000ULL
#define _M58 0x400000000000000ULL
#define _M59 0x800000000000000ULL
#define _M60 0x1000000000000000ULL
#define _M61 0x2000000000000000ULL
#define _M62 0x4000000000000000ULL
#define _M63 0x8000000000000000ULL
#define _STG(i,s,n) {if(_B##s(_lv)&&wo){u32 _b0=_B##s(_b0m),_b1=_B##s(_b1m),_f9=_B##s(_f9m),_f11=_B##s(_f11m),_f6=_B##s(_f6m);u32 _fi=_f9|(_f11<<1u)|(_f6<<2u),_d14=g_pp_d14_t8[_fi],_fv=0x41144090u^(_b0<<24u)^(_b1<<20u);u32 _sg=a42+g_c_CGIV[i],_mj=g_c_M54X[i]&a3,_ch=(~g_c_CH54B[i])^(g_c_CH54X[i]&(_sg));u32 _w6p=(g_c_C6B[i]-2u+_fv)+(nb42+1u)+_mj-_ch;u32 _w7p=g_c_C7B[i]-a42,_t7=R42_T7_WT1(_b0|(_b1<<1u));if(ds0_add(_w6p,R42_DW6)==(0u-_d14)){_p0|=_M##s;if(ds0_add(_w7p,g_c_DW7[i])==_t7){_p1|=_M##s;_ht|=_M##s;}}}}
    if(g_macro_s1_open){
      u64 p0_0=0ULL,p0_1=0ULL,p1_0=0ULL,p1_1=0ULL,hit_0=0ULL,hit_1=0ULL;
      u32 n2b_loc=0u,n3_loc=0u,n4a1_loc=0u,n4a2_loc=0u,n4b_loc=0u,n4c_loc=0u;
      u32 wo=g_macro_w7_open;
      {const u64 _lv=g_p2_live[0],_b0m=g_p2_b0[0],_b1m=g_p2_b1[0],_f6m=g_p2_f6[0],_f11m=g_p2_f11[0],_f9m=g_p2_f9[0];u64 _p0=0ULL,_p1=0ULL,_ht=0ULL;
        _STG(0u,0,000)_STG(1u,1,000)_STG(2u,2,001)_STG(3u,3,001)_STG(4u,4,002)_STG(5u,5,002)_STG(6u,6,003)_STG(7u,7,003)_STG(8u,8,004)_STG(9u,9,004)_STG(10u,10,005)_STG(11u,11,005)_STG(12u,12,006)_STG(13u,13,006)_STG(14u,14,007)_STG(15u,15,007)
        _STG(16u,16,008)_STG(17u,17,008)_STG(18u,18,009)_STG(19u,19,009)_STG(20u,20,010)_STG(21u,21,010)_STG(22u,22,011)_STG(23u,23,011)_STG(24u,24,012)_STG(25u,25,012)_STG(26u,26,013)_STG(27u,27,013)_STG(28u,28,014)_STG(29u,29,014)_STG(30u,30,015)_STG(31u,31,015)
        _STG(32u,32,016)_STG(33u,33,016)_STG(34u,34,017)_STG(35u,35,017)_STG(36u,36,018)_STG(37u,37,018)_STG(38u,38,019)_STG(39u,39,019)_STG(40u,40,020)_STG(41u,41,020)_STG(42u,42,021)_STG(43u,43,021)_STG(44u,44,022)_STG(45u,45,022)_STG(46u,46,023)_STG(47u,47,023)
        _STG(48u,48,024)_STG(49u,49,024)_STG(50u,50,025)_STG(51u,51,025)_STG(52u,52,026)_STG(53u,53,026)_STG(54u,54,027)_STG(55u,55,027)_STG(56u,56,028)_STG(57u,57,028)_STG(58u,58,029)_STG(59u,59,029)_STG(60u,60,030)_STG(61u,61,030)_STG(62u,62,031)_STG(63u,63,031)
        p0_0=_p0;p1_0=_p1;hit_0=_ht;}
      {const u64 _lv=g_p2_live[1],_b0m=g_p2_b0[1],_b1m=g_p2_b1[1],_f6m=g_p2_f6[1],_f11m=g_p2_f11[1],_f9m=g_p2_f9[1];u64 _p0=0ULL,_p1=0ULL,_ht=0ULL;
        _STG(64u,0,032)_STG(65u,1,032)_STG(66u,2,033)_STG(67u,3,033)_STG(68u,4,034)_STG(69u,5,034)_STG(70u,6,035)_STG(71u,7,035)_STG(72u,8,036)_STG(73u,9,036)_STG(74u,10,037)_STG(75u,11,037)_STG(76u,12,038)_STG(77u,13,038)_STG(78u,14,039)_STG(79u,15,039)
        _STG(80u,16,040)_STG(81u,17,040)_STG(82u,18,041)_STG(83u,19,041)_STG(84u,20,042)_STG(85u,21,042)_STG(86u,22,043)_STG(87u,23,043)_STG(88u,24,044)_STG(89u,25,044)_STG(90u,26,045)_STG(91u,27,045)_STG(92u,28,046)_STG(93u,29,046)_STG(94u,30,047)
        p0_1=_p0;p1_1=_p1;hit_1=_ht;}
      g_macro_s1_open&=bool_add_u9_cmp_s1(&g_macro_n_s1,bool_popcnt95_dadda(p0_0,p0_1));
      g_macro_s2a_open&=bool_add_u9_cmp_s2a(&g_macro_n_s2a,bool_popcnt95_dadda(p1_0,p1_1));
      g_macro_s2b_open&=bool_add_u9_cmp_s2b(&g_macro_n_s2b,n2b_loc);
      g_macro_s3_open&=bool_add_u9_cmp_s3(&g_macro_n_s3,n3_loc);
      g_macro_s4a1_open&=bool_add_u9_cmp_s4a1(&g_macro_n_s4a1,n4a1_loc);
      g_macro_s4a2_open&=bool_add_u9_cmp_s4a2(&g_macro_n_s4a2,n4a2_loc);
      g_macro_s4b_open&=bool_add_u9_cmp_s4b(&g_macro_n_s4b,n4b_loc);
      g_macro_s4c_open&=bool_add_u9_cmp_s4c(&g_macro_n_s4c,n4c_loc);
      if((hit_0|hit_1)!=0ULL&&g_macro_w7_open){
        u32 e42=d+t1_41;
        if(hit_0){u64 m=hit_0;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}while(m&&g_macro_w7_open);}
        if(hit_1&&g_macro_w7_open){u64 m=hit_1;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,64u+sh))return 1u;}while(m&&g_macro_w7_open);}}
    }
#undef _STG
    w15_cur=bool_inc32(w15_cur);a16_cur=bool_inc32(a16_cur);e16_cur=bool_inc32(e16_cur);cvi=bool_inc16(cvi);
  }while(!bool_eq16_0(cvi));
  return 0u;}
LOCAL_NOINLINE u32 phase2_online_r42(void){
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
turboshake128_block_1344();g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;
g_p2_live[0]=0ULL;g_p2_live[1]=0ULL;g_p2_b0[0]=0ULL;g_p2_b0[1]=0ULL;g_p2_b1[0]=0ULL;g_p2_b1[1]=0ULL;g_p2_f6[0]=0ULL;g_p2_f6[1]=0ULL;g_p2_f11[0]=0ULL;g_p2_f11[1]=0ULL;g_p2_f9[0]=0ULL;g_p2_f9[1]=0ULL;
for(u32 ci=0u;ci<g_ncores;ci++){u32 bf=(u32)g_c_B01[ci],kw=ci>>6u,sh=ci&63u;u64 m=onehot_u64_6b(sh);g_p2_live[kw]|=m;if(bf&1u)g_p2_b0[kw]|=m;if(bf&2u)g_p2_b1[kw]|=m;if(bf&16u)g_p2_f6[kw]|=m;if(bf&8u)g_p2_f11[kw]|=m;if(bf&4u)g_p2_f9[kw]|=m;}
g_macro_n_w7=0u;g_macro_n_f67=0u;g_macro_n_w16=0u;g_macro_n_g1=0u;
g_macro_s1_open=1u;g_macro_s2a_open=1u;g_macro_s2b_open=1u;g_macro_s3_open=1u;g_macro_s4a1_open=1u;g_macro_s4a2_open=1u;g_macro_s4b_open=1u;g_macro_s4c_open=1u;g_macro_w7_open=1u;
g_macro_n_s1=0ULL;g_macro_n_s2a=0ULL;g_macro_n_s2b=0ULL;g_macro_n_s3=0ULL;g_macro_n_s4a1=0ULL;g_macro_n_s4a2=0ULL;g_macro_n_s4b=0ULL;g_macro_n_s4c=0ULL;
for(u32 kw=0u;kw<R42_K_MACRO;kw++){if(!g_macro_s1_open)break;if(run_window_r42())return 1u;}
lo++;if(lo==0ULL)hi++;}return 0u;}
LOCAL_NOINLINE u32 p0_design_cal_census_r42(void){
  u32 acc=g_pp_A_top^g_pp_E_top,st=g_pp_dk^0x9e3779b9u,br=0u;
  do{u32 u=0u,b0=br&1u,b1=(br>>1u)&1u,f9=(br>>2u)&1u,f11=(br>>3u)&1u,f6=(br>>4u)&1u;
    do{st^=st<<13u;st^=st>>17u;st^=st<<5u;u32 su=st+u,au=acc^u,sa=st^acc;
      u32 sc4=0u,wlo=0u,m4=0u,n4=0u,cs1=0u,w5=0u,cs2a=0u,v=0u,q=0u,cs2b=0u,w10=0u,cs3=0u,w12=0u,cs41=0u,w15b=0u,cs42=0u,cs4b=0u;
      u32 p0=bool_f6_s0_v3(st,acc,su,au,st,acc,u,sa,&sc4,&wlo,&m4,&n4);
      u32 p1=bool_f6_s1_v3(st,acc,su,au,st,acc,u,sa,sc4,wlo,m4,n4,&cs1,&w5);
      u32 p2a=bool_f6_s2a_v5(st,acc,su,au,st,acc,u,sa,cs1,w5,b1,&cs2a,&v,&q);(void)q;
      u32 p2b=bool_f6_s2b_v5(st,acc,su,au,st,acc,u,sa,cs2a,w5,f11,&cs2b,&w10);
      u32 p3=bool_f6_s3_v4(st,acc,su,au,st,acc,u,sa,cs2b,v,w5,b0,b1,f6,&cs3,&w12);
      u32 p41=bool_f6_s4a1_v4(st,acc,su,au,st,acc,u,sa,cs3,w5,&cs41,&w15b);
      u32 p42=bool_f6_s4a2_v4(st,acc,su,au,st,acc,u,sa,cs41,&cs42);
      u32 p4b=bool_f6_s4b_v4(st,acc,su,au,st,acc,u,sa,cs42,w12,f6,&cs4b);
      u32 p4c=bool_f6_s4c_v4(st,acc,su,au,st,acc,u,sa,cs4b,w5,w10,w12,w15b,b1,f6,f11,f9);
      acc+=(p0&p1&p2a&p2b&p3&p41&p42&p4b&p4c);u++;}while(u<33024u);
    br++;}while(br<32u);
  u32 ci=0u;do{u32 h1=0u;do{u32 h0=0u;do{
    st^=st<<13u;st^=st>>17u;st^=st<<5u;
    u32 aL=g_pp_A_top+ci,bL=st,cL=h1,dL=h0,eL=g_pp_E_top,fL=st^ci,gL=h1^h0,hL=acc;
    u32 aR=aL,bR=bL,cR=cL,dR=dL,eR=eL^g_pp_core_de18,fR=fL,gR=gL,hR=hL,wl=st+h0,wr=wl^0x80000000u,rn=0u;
    do{wl=s1(wl)+s0(bL)+cL+rn;wr=s1(wr)+s0(bR)+cR+rn;
      u32 t1L=hL+S1(eL)+CH(eL,fL,gL)+wl,t2L=S0(aL)+MAJ(aL,bL,cL);hL=gL;gL=fL;fL=eL;eL=dL+t1L;dL=cL;cL=bL;bL=aL;aL=t1L+t2L;
      u32 t1R=hR+S1(eR)+CH(eR,fR,gR)+wr,t2R=S0(aR)+MAJ(aR,bR,cR);hR=gR;gR=fR;fR=eR;eR=dR+t1R;dR=cR;cR=bR;bR=aR;aR=t1R+t2R;
      rn++;}while(rn<23u);
    acc+=(u32)((aL==aR)&(eL==eR));h0++;}while(h0<1048576u);h1++;}while(h1<131072u);ci++;}while(ci<288u);
  u32 oi=0u;do{st^=st<<13u;st^=st>>17u;st^=st<<5u;u32 o0=S0(st)+S1(acc)+CH(st,acc,oi)+g_pp_dw_m1,di=0u;
    do{u32 w=o0+di,d0=(s0(w+g_pp_dw_m3)-s0(w)),d1=(s1(w+g_pp_dw_m2)-s1(w));
      acc+=(u32)((d0^d1^g_pp_dk)!=0u);di++;}while(di<1024u);oi++;}while(oi<2097153u);
  u32 c11=0u;do{u32 k11=0u;do{st^=st<<13u;st^=st>>17u;st^=st<<5u;
    u32 d0=(s0(st+c11)-s0(st)),d1=(s1(st+k11)-s1(st));acc+=(u32)((d0+d1)!=0u);k11++;}while(k11<65536u);c11++;}while(c11<512u);
  u32 gi=0u;do{u32 m=64u+(gi&31u),c1=R42_CAP_W7_MACRO+gi,c2=R42_CAP_F67_MACRO+gi;
    acc+=(u32)((m<=R42_MAX_CORES)&(c2<=c1));gi++;}while(gi<4096u);
  return (acc|1u);}
u32 r42_b4_7d20_k10_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();if(!p0_design_cal_census_r42())return 0u;turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);g_ncores=0u;g_r42_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();}
```
