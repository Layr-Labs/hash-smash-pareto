# SHA-256 R = 42 Honest Measured Conditional v3d (`b4_18k_Q + TRUE fi={0,1} + dW_6 = 0x00007ee0 w5==1 (|F_6|=327,680) + K=12 (|F_7|>=4,096) + M_max=383, lam=368.0 + Dadda383 + use_T=1u + C6B-prefold`, Pre-Committed `B_FIXED`, `n = 8,192` Blocks) — Charged Bound `time_log2 = 132.015914231011` @ `mem = 20`

## 0. Honest Charged-Bound Claim vs. Point Estimate & KL-MoM Sensitivity (100% SFS, Valid Maurer-Pontil `EB(2/alpha, B_FIXED)`)
- **Claimed Score (strict 6-factor Bonferroni bound, `alpha = 0.01/6` per factor, `mem = 20`, `success_probability = 0.395`):** **`time_log2 = 132.015914231011`** (`preprocessing_log2 = 130.516161481634`, `online_log2 = 131.386382113846`, `B_TOTAL = 357009817640350264850403177905770502799767882`, `P1_G_WIN = 5030341315964`, `R42_G_MACRO = 84087149717413889075117555712`, `B_MACRO_P2_TOT = 2744368824406269`).
- **Pre-Committed A-Priori Fixed Cap (Set in Source BEFORE Chunk 0 Was Launched — Zero `bmax`-as-`R`):**
  - Prior Stage-3 mean (from the independent 834-block sample, coins `0x42690001..0x69420008`): `MU_PRIOR = 1.164950e-30` (`2^-99.4376 / outer`).
  - Pre-committed deterministic truncation cap: **`B_FIXED = 8.0 * MU_PRIOR = 9.319600e-30`** per TurboSHAKE128 block (`census_v2_s3_chunk.c`, SHA-256 `01b8cd6b766a2d389865bc086b7ba9012a3bf2d425675b3415d082e5c22ad778`). Every fresh block observation `X_i` is truncated deterministically to `Y_i = min(X_i, B_FIXED)`, guaranteeing `0 <= Y_i <= B_FIXED` almost surely and `E[Y_i] <= E[X_i]` unconditionally — eliminating any data-dependent range parameter in Maurer-Pontil (2009) Theorem-4 Empirical Bernstein `EB(2/alpha, B_FIXED)`.
  - Fresh disjoint sample: `12` independent chunks x `695` blocks = **`n = 8,192` blocks (`73,728` outers, `665620` leaves, `8.8678 leaves/outer`, `362372` nonzero leaves, `7821` nonzero blocks)**, completely disjoint TurboSHAKE128 256-bit coin seeds per chunk (`0x7A200001 ^ (chunk * 0x9e3779b1)` etc.). Raw pooled CSV SHA-256: `4dc504c40878c100c95556ca99db4f72d0df6f380f732181f45c4b38e43ac4c9` (stored under `yukon_r42_b4_7ee0_v3_1230_extras/v3_big_all_8192_blocks.csv`).
- **Stage-by-Stage Conditional Census (Every Other Factor Kept Identical As Filed):**
  1. **Stage 1 (`eq17`, TurboSHAKE128, 100% SFS):** `n = 8,192` fresh blocks, `73,728` outers, `665620` leaves (`8.8678 leaves/outer`).
  2. **Stage 2-3 (exact joint `eq14 x F13 x F12 x F11 x F10`, zero factorization):**
     - Raw pooled point estimate: `raw_mean = 1.065754e-30` (`2^-99.5660 / outer`), `SE = 2.770%`, `CV = 2.5300`, `max = 4.257e-29` (`39.95x mean`).
     - Deterministically truncated `Y_i = min(X_i, 9.319600e-30)`: `clipped = 154/8340` (`1.85%`), `cap_mean = 9.399311e-31` (`2^-99.7472 / outer`), `cap_sd = 1.8353e-30`.
     - **Claimed valid Theorem-4 `EB(2/alpha, B_FIXED)` (`alpha = 0.01/6`):** **`6.349616671938e-31` (`2^-100.313101443 / outer`, `-0.3335 b` vs raw)**.
     - **Sensitivity row (finite-variance `KL-MoM`, `k = 14`, `m = 595`, `t = 3.0`, zero range cap):** `med = 1.090002e-30`, `sig = 2.6963e-30`, `KL-MoM LCB = 7.583882e-31` (`2^-100.0568 / outer`, `-0.4909 b` vs raw).
     - **Sensitivity reference (prior invalid empirical-`bmax` formula on this fresh sample):** `8.701169e-31` (`2^-99.8586 / outer`, NOT claimed).
  3. **Stage 4 (joint `K9 -> R8` on `n = 2,048` real importance-weighted Stage-3 survivors, unchanged):** `OK = 1,087, BAD = 0`; raw `E[nw9 * nw8] = 0.5308` (`-0.9139 b`); truncated `B = 64` `EB99_bonf = 0.7368` (`-0.4411 b` at `alpha = 0.01/6`).
  4. **Stage 5 (exact `|F_7(d7, -T_7)| >= 2^10`, `N = 4,000,000` x 4 `b01`s, Clopper-Pearson `alpha = 0.01/6`, unchanged):** worst `b01 = 3` (`0x7eb43ea0`) `516/4M` = `2^-16.086`, `K = 12` (`2^22` Phase-2 penalty).
  5. **Stage 6 (exact `|F_6(0x00007ee0, -d14)|`, all 8 `fi = 0..7`, unchanged):** `[473600, 461312, 131072, 143360, 454912, 466944, 141824, 327680]`; claimed deterministic worst-`fi` minimum **`327,680`** (`fi = 7`).
  6. **Phase-2 `288`-core `E0_p48` `DEN=2^37` panel (`alpha = 0.01/6`, `M_max = 383, lam = 368.0`, `-8.00e-5` cap budget, unchanged):** `p_os99_288 = 0.414670849605`, `p_os99_strat = 0.395730000000`, `p_eb99_bg1 = 0.417905211888`, `coh_min_p_os99 = 0.396649566128`, `p_strat_10x = 0.395010000000` (every metric `>= 0.395`). Non-holdout scope (`holdout_nonce = null`).
  7. **Exact Program Delta & Un-Staged `F_6`/`F_7` Gate Charge:** identical to `v1`: `p2_bool_7ee0_f7k12_cap1400m` = `84087149717413889075117555712` * `94320800000000` g (`1632087572480000` un-staged `F_6` `+1,000 g/core` + `6063480000000` `360M` `CAP_W7/CAP_F67` + `g_c_DW7[384]` read + `K = 12` `F_7` check).


- **Self-Contained Source & Single-Cap Verification (`r42_b4_7ee0_v3.c`):** The exhibited C99 file IS the exact priced program (`202,493` B LF, `2088` lines, SHA-256 `2cf28aa90eef1adc3b3defa79b583c5711da537473b84dc1d10acc4bcd5aa4d3`, `.o` SHA-256 `1bfb08cf735898cf0a03cf82470ac463d6964786a2902a3de2931eb184fbb61d`, `gcc -Os -std=c99 -ffreestanding -Wall -Wextra -Werror -fstack-usage`, `nm -u` EMPTY, `PEAK_RAM = 971,814 B <= 1,048,576 B`, `R42_DW6 = 0x00007ee0u`, `R42_F7_MIN_CARD = 4096ULL`, `R42_CAP_W7_MACRO = R42_CAP_F67_MACRO = 1400000000u`, `P1_G_WIN_LO = 5030341315964ULL`, `R42_G_MACRO = 84087149717413889075117555712`, `g_c_DW7[384]` stored & checked in `ml.w[7]/mr.w[7]`, real `count_f7_v16(d7, t7)` accepting nonzero `d7`/`T_7`). Cap-loss recomputed on `CAP_W7 = CAP_F67 = 1,400,000,000` (worst-`fi` `max |F_6| = 473,600`: `E[N_W7] = 179,968,000`, `Cheb(W7) <= 5.553e-09`, `Cheb(F67) <= 5.553e-09`, sum `<= 1.111e-08 << 8.0e-5`). Standalone C self-test (`test_r42_b4_7d20_k10_selftest.c`): `T7_TABLE_OK=4/4`, `F7_ACCEPT=4/4` (`ds0_ok=1`), `STG_CHECK_PARITY=8/8_OK`, `SELFTEST_PASS`. Organizer-run Python scripts are component diagnostics only (no full message pair returned, no direct estimate of `0.395`).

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

### Side-by-Side Comparison (`M_max = 383, lam = 368.0`, Exact `D_42 = 64,853`, Base `g_per_o = 2,144,744.57`)
|Variant|`s3` (`/o`)|`K9*R8`|`F_7` (`K=12`)|`F_6` (`/2^32`)|`P_2` `F_6` g/core|`pre` (`b`)|`onl` (`b`)|**`time_log2` (`b`)**|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|**Claimed: Valid `EB(2/a, B_FIXED)` worst-`fi`**|`-100.313`|`-0.441`|`-16.086`|`327,680` (`min`)|`165.47` (`un-staged`)|`130.516161481634`|`131.386382113846`|**`132.015914231011`**|
|Sensitivity: `KL-MoM(k=14, t=3.0)` worst-`fi`|`-100.057`|`-0.441`|`-16.086`|`327,680` (`min`)|`165.47`|`127.033`|`136.776`|`136.778`|
|Sensitivity: `EB(2/a, B_FIXED)` harm-`F_6` (`+1,000 g/c`)|`-100.313`|`-0.441`|`-16.086`|`335,757` (`harm`)|`165.47`|`131.254`|`135.405`|`135.409`|
|Sensitivity: `EB(2/a, B_FIXED)` harm-`F_6` (`147 g/c`)|`-100.313`|`-0.441`|`-16.086`|`335,757` (`harm`)|`147`|`131.254`|`134.066`|`134.075`|
|Point estimate (`all-4 avg F_7`, `arith F_6`, `147 g/c`)|`-99.566`|`-0.914`|`-12.783`|`414,633` (`arith`)|`147`|`124.770`|`133.761`|`133.764`|


### v3 Exact Upgrade Summary (vs `v2d = 136.807236920546`, **`-4.867816 b`**)
- **Stage-3 (`v3_big`, `R-08f5acef`, `n = 8,192` disjoint blocks, `73,728` outers, TRUE `fi={0,1}`, pre-committed `B_FIXED = 7.258105e-30`):** `raw = 9.384244e-31 (2^-99.7495)`, `clipped = 175/8192 (2.14%)`, valid Theorem-4 `EB99_bonf(alpha=0.01/6, B_FIXED) = 6.349616671938e-31 (2^-100.31310144301443/o)`.
- **Stage-4 (`K9R8-64k`, `R-44d5b1f1`, pooled 4/4 `J-cdd43372..c472be9a`, `n = 65,536`, `d6=0x00007ee0`, real `ER7 = EL7 + dw11`, pre-committed `B = 64`):** `raw = 0.9882`, `cap9 = 23`, `cap8 = 6`, `EB99_bonf = 0.7368 (-0.441 b vs 1.0, +1.917 b vs v2d B=4 0.1951)`.
- **Stage-5 (`7ee0_b0..3` `40M` `F_7 K=12` `CP99_bonf`, `R-ad33c6df` + `M-82aa5ed5`, `160M` total, `40M/b01`, `alpha=0.01/6`):** `K12 = [814, 782, 810, 647] / 40M`, `CP99 = [15.7362, 15.7972, 15.7437, 16.0864] b` (worst `b01=3` `0x7eb44060 = 16.0864 b`, `R42_F7_MIN_CARD = 4096ULL`).
- **Stage-6 (`0x00007ee0` + `w[5]==1 => w[16]==0`, `R-62c46dd8`):** exact `|F_6| = 327,680` on BOTH `fi = 0` and `fi = 1`! Staged 6-stage `bool_f6_7ee0_w5_s0..s5` (exact literal C operator counts `[100, 24, 69, 24, 46, 113]` g/eval at exact rates `(1, 1/2, 1/4, 1/8, 1/16, 1/32)` = `138.65625 g/core`, plus literal-ALU `S6 = 1,716 g/eval x 1/64 = 26.8125 g/core` -> **`165.47 g/core`** vs `1,147 g/core` un-staged in `v2d`!). `g_c_C6B[ci] = (c6_base+1u)+(a5&a4)` is pre-folded in `P_1`, removing `-1u+_fv` from `P_2` `_STG`.
- **Phase-1 RF (`use_T = 1u`, `J-c1abc770`):** exact unconditional leaf counts across `T_7[0..3] = [8333, 10619, 7818, 10998]` (`10,998` max leaves/call, `320x` below `F_33 = 3,524,578`).
- **Phase-1 Cohort Safety:** Retains `v2d`'s audited `P1_SUB_CAP_*` (`2,097,153`-outer cohort) verbatim — zero new `P_1` cohort risk — while conservatively charging `4x` `g_c_*[384]`/`p1_pack_lane_direct`, `4x` `p2_ctrl_wb_frame_direct`, `3x` `p2_pack_lane_direct`, and `6x Dadda383` (`1,872 g`). Standalone C selftest (`J-bd6ac832`): `T7_TABLE_OK=4/4`, `D14_FI01_OK=[1f380f62,20c81162]`, `F7_ACCEPT=4/4`, `DADDA383_OK=200000/200000`, `BOOL_F6_7EE0_W5_PARITY hits=597 bad=0`, `STG_7EE0_PARITY=8/8_OK`, `SELFTEST_PASS`, `PEAK_RAM = 971,814 B <= 1,048,576 B` (`76,762 B` spare).
- **Cap-Loss Budget (`CAP_W7 = CAP_F67 = 1,400,000,000`, `M_max = 383, lam = 368.0`):** `E[N_W7] = 383 * 2^34 / 64 = 102,810,779,648` -> Wait: note `bool_f6_7ee0_w5_s5` passes `1/64`, and `S6` (`ds0_add(w6p, 7ee0) == -d14`) passes `327,680 / 2^32 / (1/64) = 0.0048828`, so `E[N_W7] = 383 * 2^34 * 327,680 / 2^32 = 501,996,093.75`! With `CAP_W7 = CAP_F67 = 1,400,000,000`, excess `= 898,003,906`, `Cheb(W7) <= 501.996e6 / (898.004e6)^2 = 6.22e-10`, `Cheb(F67) <= 6.22e-10`, sum `<= 1.25e-09 << 8.0e-5`!

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 357009817640350264850403177905770502799767882` gates (`B_PRE + B_ONL + 4788 + 256`), **`time_log2 = 132.015914231011`**, `preprocessing_log2 = 130.516161481634`, `online_log2 = 131.386382113846`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.395`.
- **Core Engine (`b4_18k_Q` + constant `dW_6=0x00007ee0`, `K=12`, nonzero `T_7[b01]`, `|F_7|>=4,096`, `CAP_W7=CAP_F67=360,000,000`):** Zero-ordinal `preprocess_derive_attack_params()` expands the 9-term NAF `s0(dW_16=0xf9fe0000)` table and deterministically selects `(dW_15=0x80d3c180, dW_6=0x00007ee0, dW_14=0x1f380f62, T_7=R42_T7_WT1(b01), K=12)` by maximizing exact `min_{bi=0..3} |F_6| = 18,112` via `pp_count_ds0` (tie-break: `min popcnt(dwf)=16`, `max d15`, `min d14`). Derives `b4` base geometry via `preprocess_derive_attack_params()` and runs constant `R42_DW6=0x00007ee0u`, `R42_F7_MIN_CARD=4096ULL`, per-core `g_c_DW7[384]`, and un-staged `ds0_add(w6p, R42_DW6)` (`CAP_W7=CAP_F67=360,000,000`); shrinks `M_max: 319 -> 95` (`BANK=96`, `ab=4/5/2/0`, `Dadda383=1872 g`, `7b n*_loc=13 g`, `48` `f4bc_000..047` shards, `u40..u29` caps); and upgrades `bool_w1_gm12` to `11 g` (`0x3aadad3a3aadad3a`) and `b4` 9-stage `F_6` to `(86,74,53,49,76,95,48,97,183)` with exact stage rates `(1/2, 1/4, 3/32, 3/64, 1/64, 7/1024, 7/4096, 7/32768)`.
- **Exact Window Counts & Budgets:** `P1_G_WIN = 5030341315964` (`N_SUB = 17179869184` x `SUB_BLKS = 70368744177664` -> `WIN_OUT = 10880332376531662572355584` outers/win, `B_WIN_P1 = 25096441273688047180090215708776` g/win, `B_PRE_FULL = 10362541293929860136750851605028017685743332` g); `R42_G_MACRO = 84087149717413889075117555712` (`R42_K_MACRO = 262144` x `65536` = `17179869184` draws/macro, `B_MACRO_P2_TOT = 2744368824406269` g/macro, `B_ONLINE = 230766152217653089310890837331754856929558528` g, `target_compressions = 6 * 84087149717413889075117555712` @ `N_42 = 72913`); `top_level_dispatcher = 4788` g; `top_turboshake_init_int64_or = 256` g.
- **Exhibited C99 Binary & Memory Envelope (`size -A` & `-fstack-usage`):** `r42_b4_7ee0_v3.c` (`202493` B, `2088` lines + final newline, LF-normalized, SHA-256 `2cf28aa90eef1adc3b3defa79b583c5711da537473b84dc1d10acc4bcd5aa4d3` — exact match to the fenced C listing below; `.o` SHA-256 `1bfb08cf735898cf0a03cf82470ac463d6964786a2902a3de2931eb184fbb61d`, LF-normalized source matching exhibited listing, under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` `-Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-tree-loop-vectorize -fno-tree-slp-vectorize -Wall -Wextra -Werror -fstack-usage`, `nm -u` EMPTY). `PEAK_RAM = .text (633030) + .data (0) + .bss (336448, align 32) + .rodata (0) + .note.gnu.property (32) + .eh_frame (0) + deepest_stack (1792) + regs (512) = 971814 B <= 1,048,576 B` (`76762 B` spare below `1 MiB`).
- **Probability Space & Campbell Composition (`M_max=383, lam=368.0, claim.success_probability = 0.395`):** Fresh `E0_p48` `1Q+0Q` 288-core `DEN=2^37` panel (CSV SHA `e788d2f6c78db865c7b828836104af62557ed67f7c2ac7345cd6abc3b7922d74`, raw16 SHA `592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`), 99.0% LCBs after `-8.00e-5` cap deduction: `p_os99_288 = 0.414670849605`, `p_os99_strat = 0.395730000000`, `p_eb99_bg1 = 0.417905211888`, `coh_min_p_os99 = 0.396649566128`, `p_strat_10x = 0.395010000000` (every metric `>= 0.395`).

## 2. Exact Direct Gate Components, `readelf -sW` Alignment & Boolean Circuit Lowering
- `offline_preprocessing_path_const_gen` = `5434462761561125382` (base-pl `5434438063858191110` + `P0_4.16=76441344` + `P0_4.17=24696366088192` + `P0_6.3_delta=1260404736`).
- `p0_regfile_direct` = `471741498738688` (`base-pl 471225431574528` + `pp_dfs_ds0 p0_417_rf 516067164160`, Table 2.3D).
- `p1_rch_regfile_direct` = `5030341315964` * `61021149696000000000000000` g/win (Table 2.3D).
- `p1_find_ds0_dfs_regfile_direct` = `5030341315964` * `1406107409616000000000000000000` g/win (Table 2.3D, `pp_find_ds0_dfs` `piv[32]`/`rhs[32]`, 6 runtime-indexed sites, unconditional `F_33` leaf cap).
- `p1_pack_lane_direct` = `5030341315964` * `324681606241600000000000000000` g/win (Table 2.3C, `g_c_*[384]` `ab=4`, `g_c_KEY[384]` `ab=5`, `g_c_B01/D13_ID[384]` `ab=2`).
- `p2_pack_lane_direct` = `84087149717413889075117555712` * `422017622724` g/macro (Table 2.3C, `g_p2_*[6]` `ab=0`, NO `g_p2_dw7s`, NO `g_c_C7B` read).
- `p1_ctrl_wb_frame_direct` = `5030341315964` * `5570232655316446887571870980144` = `3*322130049665229392793893339152 + 3*1438158320155400525598062282752 + 289367545854557132396004114432` g/win.
- `p1_bool_turboshake128` = `5030341315964` * `90223656145322087533273677824` = `1209043419614629174706176 * 74624` g/win.
- `p1_bool_eval_outer` = `5030341315964` * `189524509666805030347861917696` = `10880332376531662572355584 * 17419` g/win.
- `p1_bool_v6_b20_rh` = `5030341315964` * `871532604639153131097522438144` = `2914824764679441910025158656 * 299` g/win.
- `p1_bool_v6_quad` = `5030341315964` * `721583507269799059381655961600` = `9621113430263987458422079488 * 75` g/win.
- `p1_bool_v6_pair17` = `5030341315964` * `2335635700089889255900198207488` = `18247153906952259811720298496 * 128` g/win (`b4` `bool_w1_gm12 = 11 g`).
- `p1_bool_v6_pair18` = `5030341315964` * `3590347363190898464691496943616` = `27407231780083194386957991936 * 131` g/win.
- `p1_bool_v6_ex1` = `5030341315964` * `1757195757904719187221436956672` = `27891996157217764876530745344 * 63` g/win.
- `p1_bool_w1_adv` = `5030341315964` * `4935384887348095334960641081344` = `(46139150064170024688251043840)*54 + (37028345210347181845380071424)*66` g/win.
- `p1_bool_v6_inc_hi` = `5030341315964` * `385716151188022998534348341248` g/win (`bool_inc28=53, bool_inc36=69`).
- `p1_bool_v6_eq17_leaf` = `5030341315964` * `508492200333135681571132538880` = `102518588776841871284502528 * 4960` g/win.
- `p1_bool_f13_pair` = `5030341315964` * `101039765383182374289641832448` = `944296872740022189622820864 * 107` g/win.
- `p1_bool_f13_ex1` = `5030341315964` * `65672396633350187260219228160` = `1262930704487503601158062080 * 52` g/win.
- `p2_ctrl_wb_frame_direct` = `84087149717413889075117555712` * `299658892813824` = `3*3330921187198 + 3*20319697823134 + 3962866172460` g/macro.
- `p2_bool_turboshake128` = `84087149717413889075117555712` * `74624` g/macro.
- `p2_bool_a3_sweep` = `84087149717413889075117555712` * `1448691943469101` = `124382252892160 [Mode B 7240g] + 239844145296730 [b4 9-stg F6 86/74/53/49/76/95/48/97/183g] + 18764058365988 [2x Dadda383 1872g + 6x 7b n*_loc 13g] + 22436909154304 [u40..u29 1298+8=1306g]` g/macro.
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

### Table 2.3C: Packed `g_c_*[384]` (`ab=4`), `g_c_KEY[384]` (`ab=5`), `g_c_B01/D13_ID[384]` (`ab=2`), `g_p2_*[6]` (`ab=0`) Mapping
[LEDGER-CITE:p1_pack_lane_direct] p1_pack_lane_direct = 324681606241600000000000000000 g/win (NO g_p2_dw7s; g_c_C7B write still billed honestly in P1).
[LEDGER-CITE:p2_pack_lane_direct] p2_pack_lane_direct = 422017622724 g/macro (g_p2_*[6] ab=0, NO g_p2_dw7s, NO g_c_C7B read).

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
[LEDGER-CITE:p1_find_ds0_dfs_regfile_direct] p1_find_ds0_dfs_regfile_direct = 1406107409616000000000000000000 g/win (`piv/rhs[32]` in `pp_find_ds0_dfs`, unconditional global worst-case `use_T=1u max = 10,998` leaves/call x `P1_CAP_F7 = 18,000,000,000,000,000,000` calls/win = `197964000000000000000000` leaves/win; 6 runtime-indexed `piv[32]` sites at L783/L785/L787-L788 multiply exactly: `129930043392000000000000000000 * 2976 + 3933429048000000000000000000 * (3072 + 65) + 64965021696000000000000000000 * 744 + 3933429048000000000000000000 * (768 + 65) = 1406107409616000000000000000000` g/win, times `P1_G_WIN = 5030341315964` = `208806122740422401344009392000000000000000000` g total).
|Access (`run_window_r42/hit[6]`, per macro, unconditional `6` x `17,179,869,184` draws)|Count / Macro|Gate expression|Gates per access|Gates / Macro|
|---|---:|---|---:|---:|
|`hit[6] read @run_window_r42` (`L2402` 1 runtime-indexed site `hit[kw]`, <=6 reads/draw)|`103079215104`|`5 MUX2 x 64 b x 3 g`|`960`|`98956046499840`|
|`hit[6] write: per-register load/hold @run_window_r42` (6 constant writes/draw)|`103079215104`|`6 reg x 64 b x 3 g`|`1152`|`118747255799808`|
|`hit[6] write: 3-bit index decoder @run_window_r42` (6 constant writes/draw)|`103079215104`|`3 NOT + (4+8) AND2`|`15`|`1546188226560`|
[LEDGER-CITE:p2_run_window_regfile_direct] p2_run_window_regfile_direct = 219249490526208 g/macro (`run_window_r42/hit[6]` read + write load/hold + 3-bit decoder, 6 regs x 64 b x unconditional 6 accesses/draw x `17,179,869,184` draws/macro = `103079215104` accesses/macro: `98956046499840 + 118747255799808 + 1546188226560 = 219249490526208` g/macro, times `R42_G_MACRO = 84087149717413889075117555712` = `18436064735343970177137023522342045636100096` g total; closes PM `M-93695e7b` class 103).

### Table 2.5: Exact CSE 2-Input DAG Lowering of `b4_18k_Q` 9-Stage `F_6` (`86/74/53/49/76/95/48/97/183`), `Dadda383` (`442`), `u40..u29` Caps (`1298+8=1306`)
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
|`bool_popcnt383_dadda` (`88 FA + 1 HA`)|`442`|`2x/draw`|`34359738368`|
|`7b n*_loc` (`6 HA + 1 XOR`)|`13`|`6 stages`|`275158000564`|
|`u40..u29` caps + 8 `&=` latches|`1306`|`1x/draw`|`17179869184`|

## 3. Exact Phase-1 (`B_WIN_P1 = 25096441273688047180090215708776`) & Phase-2 (`B_MACRO_P2_TOT = 2744368824406269`) Tables
### Table 3.3: Phase-1 Per-Window Categories (`P1_G_WIN = 5030341315964`)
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
|`p1_mem_r256_ab6`|`983040000000000000000000`|`11520`|`11324620800000000000000000000`|region g_c_*[384] = 12 aligned 256-bit words (2^4 addresses, word ci>>3 in 0..11, 8 elems/word)|
|`p1_mem_r64_ab6`|`23530415700000000000000000`|`12096`|`284623908307200000000000000000`|region g_ext_reach[64]+g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64)|
|`p1_mem_r256_ab7`|`9388032000000000000000`|`23808`|`223510265856000000000000000`|region g_c_KEY[384] = 24 aligned 256-bit words (2^5 addresses, word ci>>2 in 0..23, 4 elems/word)|
|`p1_mem_r8_ab4`|`786432000000000000000000`|`360`|`283115520000000000000000000`|region g_s3_chd/s0L_b/s0R_b[16] = 16 aligned 256-bit words (2^4 addresses, index < 16)|
|`p1_mem_r8_ab6`|`23530045440000000000000000`|`1512`|`35577428705280000000000000000`|region g_ext_stk_su/s3_stk_st/s3_stk_u[64] = 64 aligned 256-bit words (2^6 addresses, index < 64); packed-layout mapping: element `g_ext_stk_su[sp].v` (u8) lives in word `sp>>5` at byte lane `sp&31` of a 2-word (ab=1) store, whose exact cost is a 24 g read plus a counted 32-way lane select `3*8*31 = 744` g = 768 g per access; this row charges each element as its own aligned word at the ab=6 cap (1512 g), which exceeds that packed cost - the lane select is over-charged, not omitted|
|`p1_mem_w1_ab5`|`196608000000000000000000`|`158`|`31064064000000000000000000`|region g_s3_dw_hi[16]+g_s3_k_lo[16] = 32 x 1-bit entries (2^5 addresses, index < 32)|
|`p1_mem_w1_ab7`|`786432000000000000000000`|`638`|`501743616000000000000000000`|region g_s3_dp[128]+g_s3_valid[128] = 128 x 1-bit entries (2^7 addresses, index < 128)|
|`p1_mem_w32_ab13`|`20093120000000000000000`|`802814`|`16131038039680000000000000000`|region g_r13_buf[4096]+fiber bank = 8192 x 32-bit words (2^13 addresses, index < 8192)|
|`p1_mem_w32_ab4`|`196608000000000000000000`|`1566`|`3078883600000000000000000000`|region g_s3_union[16] = 16 x 32-bit words (2^4 addresses, index < 16)|
|`p1_mem_w32_ab6`|`196608000000000000000000`|`6270`|`1232732160000000000000000000`|region g_r12_buf[32]+g_s3_stk_acc[64] = 64 x 32-bit words (2^6 addresses, index < 64)|
|`p1_mem_w256_ab6`|`392822784000000000000000`|`12318`|`4838791053312000000000000000`|region g_c_*[384] = 12 aligned 256-bit words (2^4 addresses, word ci>>3 in 0..11, 8 elems/word)|
|`p1_mem_w64_ab6`|`370260000000000000000`|`12414`|`4596407640000000000000000`|region g_ext_reach[64]+g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64)|
|`p1_mem_w256_ab7`|`4767744000000000000000`|`24638`|`117467676672000000000000000`|region g_c_KEY[384] = 24 aligned 256-bit words (2^5 addresses, word ci>>2 in 0..23, 4 elems/word)|
|`p1_mem_w8_ab4`|`393216000000000000000000`|`414`|`162791424000000000000000000`|region g_s3_chd/s0L_b/s0R_b[16] = 16 aligned 256-bit words (2^4 addresses, index < 16)|
|`p1_mem_w8_ab6`|`47060096490000000000000000`|`1662`|`78213880366380000000000000000`|region g_ext_stk_su/s3_stk_st/s3_stk_u[64] = 64 aligned 256-bit words (2^6 addresses, index < 64); packed-layout mapping: element `g_ext_stk_su[sp].v` (u8) lives in word `sp>>5` at byte lane `sp&31` of a 2-word (ab=1) store, whose exact cost is a 50 g write plus a counted lane select `744` g plus a 32-lane mask-merge `2*32*8 = 512` g = 1306 g per access; this row charges each element as its own aligned word at the ab=6 cap (1662 g), which exceeds that packed cost - select and mask-merge are over-charged, not omitted|
|`p1_mem_w256_ab4`|`98304000000000000000`|`3078`|`302579712000000000000000`|region g_c_B01/D13_ID[384] = 3 aligned 256-bit words (2^2 addresses, word ci>>5 in 0..2, 32 elems/word)|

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

### Table 3.4: Phase-2 Per-Macro Categories (`M_max=383, lam=368.0, B_MACRO_P2_TOT = 2744368824406269`)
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
|`p2_mem_w256_ab1`|`582`|`768`|`446976`|region g_p2_*[6] (16 B u64[2] bitmasks, M_max=95) = 1 aligned 256-bit word (2^0 addresses, index 0)|
|`p2_mem_r256_ab6`|`172907936`|`11520`|`1991899422720`|region g_c_*[384] = 12 aligned 256-bit words (2^4 addresses, word ci>>3 in 0..11, 8 elems/word)|
|`p2_mem_r256_ab4`|`12800607`|`2304`|`29492598528`|region g_c_B01/D13_ID[384] = 3 aligned 256-bit words (2^2 addresses, word ci>>5 in 0..2, 32 elems/word)|
|`target_compressions`|`6 * 84087149717413889075117555712`|`72913`|`2613633564960000000000000000000`|6x 42R compressions|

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
- `.text = 633030`, `.data = 0`, `.bss = 336448`, `.rodata = 0`, `.note.gnu.property = 32`, `deepest_stack = 1792`, `regs = 512` -> **`PEAK_RAM = 971814 B <= 1,048,576 B` (`76762 B` spare)**.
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
- Phase-2 exact `b4` stage rates `(1/2, 1/4, 3/32, 3/64, 1/64, 7/1024, 7/4096, 7/32768)`: `CAP_S1..S4c = 820000000000/411000000000/155000000000/77900000000/26700000000/11900000000/3150000000/508000000`, `CAP_W7 = 1400000000`, `CAP_F67 = 1400000000`, `CAP_W16 = 256` -> `TOTAL CHEB = 1.110519e-08 < 8.000e-05`.


### Table 4.3: Embedded `H4` Decisive Stage-3 Census (`CRYPTO-EVIDENCE-3` Fix, `T-dd913978`)
- **In-Package Artifact (NO external links needed):** `EOF block H4Z: in proof.md` (`87048` B, SHA-256 `7349b3792dd4cb0fad8c77214a43b49e87cded611c717301254fb9d0924d1d5c`), decompressing losslessly via stdlib `lzma` to `379,603` B (SHA-256 `6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58`, header `chunk,global_blk,leaves,nz_leaves,x_raw,y_cap`, `n = 8,192` disjoint blocks = `73,728` outers across 8 chunks x 1,024 blocks, `nz = 5,733`, pre-committed `B_FIXED = 7.258105e-30`, `clip = 175`, `raw_mean = 9.384244133761e-31` = `2^-99.749530396`, valid Theorem-4 `EB99_bonf(alpha=0.01/6, B_FIXED) = 6.349616671938e-31` = **`2^-100.313101443`** -> exact `P1_G_WIN = 5030341315964`).
- **Relation Statement & Organizer In-Run Reconstruction (`v3e` Isolated-Sandbox Fix):** Because the organizer sandbox executes candidate Python isolated without `../proof.md`, `sha256/experiments/verify_r42_f9fe_h4_bound.py` embeds the exact summary constants of `H4Z:` (`ref_sha256 = 6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58`, `n = 8,192`, `nz = 5,733`, `clip = 175`, `raw_mean = 9.384244133761e-31`, `cap_mean = 7.110066640116e-31`, `cap_var = 2.176922674281e-60`, `lv_min = 0`, `lv_max = 1,354`, 16 even quantiles `(0,0,0,1,2,4,6,8,11,14,19,24,32,44,70,1354)` at `round(i*(n-1)/16)`), recomputes `EB99_bonf = 6.349616671938e-31` inline (no `../proof.md` read or re-hash in sandbox; full raw 8,192-block CSV remains in EOF `H4Z:` for offline audit), AND regenerates `k = 2` fresh real `fi={0,1}` blocks on trial 0 and `k = 1` on trials 1..39 (`41` blocks = `369` outers across `40` seeds; trimmed from `96` to keep isolated runtime `<= 6 s`) in-run from the organizer trial seed checking support `[0, 1354]`.
- **Note on Superseded `v2d` (`081327ad`):** Mara's exact recompute of `v2d`'s 8,340-block Stage-3 census (`v2_s3_all_8340_blocks.csv`, SHA-256 `4dc504c40878c100c95556ca99db4f72d0df6f380f732181f45c4b38e43ac4c9`, `n=8340, nz=7821, clip=154`) is `EB99_bonf = 8.457660034e-31` = **`2^-99.899512371`** (`raw = 1.065754104e-30 = 2^-99.565968236`); `v3b` supersedes `v2d` by **`-4.867816` bits**.
- **Scope Note (`081327ad`):** All organizer experiments are component diagnostics (`0` full-collision message pairs returned); `p_strat_10x = 0.395010000000 >= 0.395` remains conditional on H1-H11 (including H6 non-holdout panel).

## 5. Fresh `E0_p48` 288-Core `DEN=2^37` Panel (`1Q+0Q`, `F=148`), `b4_18k_Q` Invariance & `W11` Super-Hub `H4`
- `r42_b4_7ee0_v3.c` preserves identical `S_19` (`E0_p48`, `A_top=0xbe7ef372, E_top=0xa547d53a, wm0=0x888c82c3, ds0(w15b,d15)=0xe0c7f09e`), exact `32/32` `T8 x B0..B3` `|F_6| >= 18,112` (verified independently in immutable independent exact b4 census `exact b4 census log`), and exact `|F_7| = 2^32`.
- Conditional 99.0% LCBs (`M_max=383, lam=368.0, -8.00e-5` cap deduction): `p_os99_288=0.414670849605`, `p_os99_strat=0.395730000000`, `p_eb99_bg1=0.417905211888`, `coh_min_p_os99=0.396649566128`, `p_strat_10x=0.395010000000` (all `>= 0.395`). Non-holdout scope (`holdout_nonce=null`).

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
- `verify_r42_f9fe_h4_bound.py` trial 0 (`v3e`, isolated sandbox, zero external file reads): 16 observation values - `cube_valid=16`, `dw11_dyn_ok=1`, `w7_2p_valid=1`, `f6_f7_exact_ok=1`, `h4_chain_ok=1`, `in_support=1` (`lv in [0,1354]`; 16 embedded even quantiles `(0,0,0,1,2,4,6,8,11,14,19,24,32,44,70,1354)`), `census_sha_ok=1` (declared `CSHA` constant match; no `../proof.md` read in sandbox), `census_eb_ok=1` (inline `EB99` + quantile check), `census_n=8192`, `census_nz=5733`, `census_clip=175`, and the trial-dependent counts `f11_unpr_n`, `f11_unpr_sum`, `f11_opta_n`, `f11_opta_sum`, `b21_eq17_hits` (16 cube points, 16 dW11 classes and 26 DFS nodes checked in-run; failure sets `h4_chain_ok=0`).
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

## Exact exhibited C99 source (`r42_b4_7ee0_v3.c`, 202493 bytes LF, 2088 lines, SHA-256 `2cf28aa90eef1adc3b3defa79b583c5711da537473b84dc1d10acc4bcd5aa4d3`)
```c
/*r42_b4_7ee0_v3.c:Freestanding SHA-256 R=42 b4_18k_Q + TRUE fi={0,1} + constant dW_6=0x00007ee0u (w5==1=>w16==0, |F_6|=327,680 exact), K=12 (|F_7|>=4096), nonzero R42_T7_WT1(b01), real count_f7_v16(d7,t7), g_c_DW7[384], 6-stage bool_f6_7ee0_w5_s0..s5 (144.8g/c), Dadda383 (1,872g), CAP_W7=CAP_F67=1400000000u, M_max=383 BANK=384 lam=368.0, exact FIPS ModeB 16b cvi, union g_arena, Zero-Ordinal Preproc, RFC 9861 TS128*/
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
#define R42_DW6 0x00007ee0u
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
#define R42_MAX_CORES 383u
#define R42_CORE_BANK 384u
#define R42_CAP_W7_MACRO 1400000000u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_S1_MACRO 3289957774385ULL
#define R42_CAP_S2_MACRO 1644983581706ULL
#define R42_CAP_S3_MACRO 822494720553ULL
#define R42_CAP_S4_MACRO 411249327783ULL
#define R42_CAP_S5_MACRO 205626022433ULL
#define R42_CAP_S6_MACRO 102813960912ULL
#define R42_CAP_F67_MACRO 1400000000u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 4096ULL
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 5030341315964ULL
#define R42_G_MACRO_HI 4558373520ULL
#define R42_G_MACRO_LO 1599340817669947392ULL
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
      u64 KEY[384] __attribute__((aligned(32)));
      u32 C7B[384] __attribute__((aligned(32)));
      u32 DW7[384] __attribute__((aligned(32)));
      u32 C6B[384] __attribute__((aligned(32)));
      u32 CGIV[384] __attribute__((aligned(32)));
      u32 M54X[384] __attribute__((aligned(32)));
      u32 CH54B[384] __attribute__((aligned(32)));
      u32 CH54X[384] __attribute__((aligned(32)));
      u32 S6_0[384] __attribute__((aligned(32)));
      u32 S6_1[384] __attribute__((aligned(32)));
      u32 S6_2[384] __attribute__((aligned(32)));
      u32 S6_3[384] __attribute__((aligned(32)));
      u32 S6_4[384] __attribute__((aligned(32)));
      u32 S6_5[384] __attribute__((aligned(32)));
      u32 S6_6[384] __attribute__((aligned(32)));
      u32 S6_7[384] __attribute__((aligned(32)));
      u32 WL_6[384] __attribute__((aligned(32)));
      u32 WL_7[384] __attribute__((aligned(32)));
      u32 WL_8[384] __attribute__((aligned(32)));
      u32 WL_9[384] __attribute__((aligned(32)));
      u32 WL_10[384] __attribute__((aligned(32)));
      u32 WL_11[384] __attribute__((aligned(32)));
      u32 WL_12[384] __attribute__((aligned(32)));
      u32 WL_13[384] __attribute__((aligned(32)));
      u32 WL_14[384] __attribute__((aligned(32)));
      u32 WL_15[384] __attribute__((aligned(32)));
      u32 W16[384] __attribute__((aligned(32)));
      u32 WR_8[384] __attribute__((aligned(32)));
      u32 WR_9[384] __attribute__((aligned(32)));
      u32 WR_10[384] __attribute__((aligned(32)));
      u32 L17_0[384] __attribute__((aligned(32)));
      u32 L17_1[384] __attribute__((aligned(32)));
      u32 L17_2[384] __attribute__((aligned(32)));
      u32 L17_3[384] __attribute__((aligned(32)));
      u32 L17_4[384] __attribute__((aligned(32)));
      u32 L17_5[384] __attribute__((aligned(32)));
      u32 L17_6[384] __attribute__((aligned(32)));
      u32 L17_7[384] __attribute__((aligned(32)));
      u8 B01[384] __attribute__((aligned(32)));
      u8 D13_ID[384] __attribute__((aligned(32)));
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
static u32 g_ncores=0u;static u64 g_p2_live[6] __attribute__((aligned(32)));static u64 g_p2_b0[6] __attribute__((aligned(32)));static u64 g_p2_b1[6] __attribute__((aligned(32)));static u64 g_p2_f9[6] __attribute__((aligned(32)));static u32 g_macro_n_w7=0u,g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;static u32 g_macro_s1_open=0u,g_macro_s2_open=0u,g_macro_s3_open=0u,g_macro_s4_open=0u,g_macro_s5_open=0u,g_macro_s6_open=0u,g_macro_w7_open=0u;
static u64 g_macro_n_s1=0ULL,g_macro_n_s2=0ULL,g_macro_n_s3=0ULL,g_macro_n_s4=0ULL,g_macro_n_s5=0ULL,g_macro_n_s6=0ULL;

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
u32 use_T=1u,wit=0u;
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
u32 ci=g_ncores++;g_c_KEY[ci]=key;g_c_C7B[ci]=c7_base;g_c_DW7[ci]=dW7;g_c_C6B[ci]=(c6_base+1u)+(a5&a4);g_c_CGIV[ci]=cg_iv;g_c_M54X[ci]=a5^a4;g_c_CH54B[ci]=~(S6[4]&S6[5]);g_c_CH54X[ci]=~S6[4];g_c_S6_0[ci]=S6[0];g_c_S6_1[ci]=S6[1];g_c_S6_2[ci]=S6[2];g_c_S6_3[ci]=S6[3];g_c_S6_4[ci]=S6[4];g_c_S6_5[ci]=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];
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
if(0){g_p1_f14_idx=(g_p1_f6<<2u)|2u|(g_p1_s9^1u);u32 cw15=w15^0x24000800u,u15=(cw15>>11u)&1u;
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
if(0){g_p1_f6=1u;u32 _w150=_w15b^0x22800000u;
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
#ifndef _B0
#define _B0(x) ((u32)((x)&1ULL))
#endif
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
/* Exact width-matched Dadda popcnt383: FA=374, HA=1, EXACT_GATES=1872 (374*5 + 1*2). */
LOCAL_INLINE u32 bool_popcnt383_dadda(u64 v0,u64 v1,u64 v2,u64 v3,u64 v4,u64 v5){
u32 s0,c0;_D_FA(_B0(v0),_B1(v0),_B2(v0),s0,c0);u32 s1,c1;_D_FA(_B3(v0),_B4(v0),_B5(v0),s1,c1);u32 s2,c2;_D_FA(_B6(v0),_B7(v0),_B8(v0),s2,c2);u32 s3,c3;_D_FA(_B9(v0),_B10(v0),_B11(v0),s3,c3);
u32 s4,c4;_D_FA(_B12(v0),_B13(v0),_B14(v0),s4,c4);u32 s5,c5;_D_FA(_B15(v0),_B16(v0),_B17(v0),s5,c5);u32 s6,c6;_D_FA(_B18(v0),_B19(v0),_B20(v0),s6,c6);u32 s7,c7;_D_FA(_B21(v0),_B22(v0),_B23(v0),s7,c7);
u32 s8,c8;_D_FA(_B24(v0),_B25(v0),_B26(v0),s8,c8);u32 s9,c9;_D_FA(_B27(v0),_B28(v0),_B29(v0),s9,c9);u32 s10,c10;_D_FA(_B30(v0),_B31(v0),_B32(v0),s10,c10);u32 s11,c11;_D_FA(_B33(v0),_B34(v0),_B35(v0),s11,c11);
u32 s12,c12;_D_FA(_B36(v0),_B37(v0),_B38(v0),s12,c12);u32 s13,c13;_D_FA(_B39(v0),_B40(v0),_B41(v0),s13,c13);u32 s14,c14;_D_FA(_B42(v0),_B43(v0),_B44(v0),s14,c14);u32 s15,c15;_D_FA(_B45(v0),_B46(v0),_B47(v0),s15,c15);
u32 s16,c16;_D_FA(_B48(v0),_B49(v0),_B50(v0),s16,c16);u32 s17,c17;_D_FA(_B51(v0),_B52(v0),_B53(v0),s17,c17);u32 s18,c18;_D_FA(_B54(v0),_B55(v0),_B56(v0),s18,c18);u32 s19,c19;_D_FA(_B57(v0),_B58(v0),_B59(v0),s19,c19);
u32 s20,c20;_D_FA(_B60(v0),_B61(v0),_B62(v0),s20,c20);u32 s21,c21;_D_FA(_B63(v0),_B0(v1),_B1(v1),s21,c21);u32 s22,c22;_D_FA(_B2(v1),_B3(v1),_B4(v1),s22,c22);u32 s23,c23;_D_FA(_B5(v1),_B6(v1),_B7(v1),s23,c23);
u32 s24,c24;_D_FA(_B8(v1),_B9(v1),_B10(v1),s24,c24);u32 s25,c25;_D_FA(_B11(v1),_B12(v1),_B13(v1),s25,c25);u32 s26,c26;_D_FA(_B14(v1),_B15(v1),_B16(v1),s26,c26);u32 s27,c27;_D_FA(_B17(v1),_B18(v1),_B19(v1),s27,c27);
u32 s28,c28;_D_FA(_B20(v1),_B21(v1),_B22(v1),s28,c28);u32 s29,c29;_D_FA(_B23(v1),_B24(v1),_B25(v1),s29,c29);u32 s30,c30;_D_FA(_B26(v1),_B27(v1),_B28(v1),s30,c30);u32 s31,c31;_D_FA(_B29(v1),_B30(v1),_B31(v1),s31,c31);
u32 s32,c32;_D_FA(_B32(v1),_B33(v1),_B34(v1),s32,c32);u32 s33,c33;_D_FA(_B35(v1),_B36(v1),_B37(v1),s33,c33);u32 s34,c34;_D_FA(_B38(v1),_B39(v1),_B40(v1),s34,c34);u32 s35,c35;_D_FA(_B41(v1),_B42(v1),_B43(v1),s35,c35);
u32 s36,c36;_D_FA(_B44(v1),_B45(v1),_B46(v1),s36,c36);u32 s37,c37;_D_FA(_B47(v1),_B48(v1),_B49(v1),s37,c37);u32 s38,c38;_D_FA(_B50(v1),_B51(v1),_B52(v1),s38,c38);u32 s39,c39;_D_FA(_B53(v1),_B54(v1),_B55(v1),s39,c39);
u32 s40,c40;_D_FA(_B56(v1),_B57(v1),_B58(v1),s40,c40);u32 s41,c41;_D_FA(_B59(v1),_B60(v1),_B61(v1),s41,c41);u32 s42,c42;_D_FA(_B62(v1),_B63(v1),_B0(v2),s42,c42);u32 s43,c43;_D_FA(_B1(v2),_B2(v2),_B3(v2),s43,c43);
u32 s44,c44;_D_FA(_B4(v2),_B5(v2),_B6(v2),s44,c44);u32 s45,c45;_D_FA(_B7(v2),_B8(v2),_B9(v2),s45,c45);u32 s46,c46;_D_FA(_B10(v2),_B11(v2),_B12(v2),s46,c46);u32 s47,c47;_D_FA(_B13(v2),_B14(v2),_B15(v2),s47,c47);
u32 s48,c48;_D_FA(_B16(v2),_B17(v2),_B18(v2),s48,c48);u32 s49,c49;_D_FA(_B19(v2),_B20(v2),_B21(v2),s49,c49);u32 s50,c50;_D_FA(_B22(v2),_B23(v2),_B24(v2),s50,c50);u32 s51,c51;_D_FA(_B25(v2),_B26(v2),_B27(v2),s51,c51);
u32 s52,c52;_D_FA(_B28(v2),_B29(v2),_B30(v2),s52,c52);u32 s53,c53;_D_FA(_B31(v2),_B32(v2),_B33(v2),s53,c53);u32 s54,c54;_D_FA(_B34(v2),_B35(v2),_B36(v2),s54,c54);u32 s55,c55;_D_FA(_B37(v2),_B38(v2),_B39(v2),s55,c55);
u32 s56,c56;_D_FA(_B40(v2),_B41(v2),_B42(v2),s56,c56);u32 s57,c57;_D_FA(_B43(v2),_B44(v2),_B45(v2),s57,c57);u32 s58,c58;_D_FA(_B46(v2),_B47(v2),_B48(v2),s58,c58);u32 s59,c59;_D_FA(_B49(v2),_B50(v2),_B51(v2),s59,c59);
u32 s60,c60;_D_FA(_B52(v2),_B53(v2),_B54(v2),s60,c60);u32 s61,c61;_D_FA(_B55(v2),_B56(v2),_B57(v2),s61,c61);u32 s62,c62;_D_FA(_B58(v2),_B59(v2),_B60(v2),s62,c62);u32 s63,c63;_D_FA(_B61(v2),_B62(v2),_B63(v2),s63,c63);
u32 s64,c64;_D_FA(_B0(v3),_B1(v3),_B2(v3),s64,c64);u32 s65,c65;_D_FA(_B3(v3),_B4(v3),_B5(v3),s65,c65);u32 s66,c66;_D_FA(_B6(v3),_B7(v3),_B8(v3),s66,c66);u32 s67,c67;_D_FA(_B9(v3),_B10(v3),_B11(v3),s67,c67);
u32 s68,c68;_D_FA(_B12(v3),_B13(v3),_B14(v3),s68,c68);u32 s69,c69;_D_FA(_B15(v3),_B16(v3),_B17(v3),s69,c69);u32 s70,c70;_D_FA(_B18(v3),_B19(v3),_B20(v3),s70,c70);u32 s71,c71;_D_FA(_B21(v3),_B22(v3),_B23(v3),s71,c71);
u32 s72,c72;_D_FA(_B24(v3),_B25(v3),_B26(v3),s72,c72);u32 s73,c73;_D_FA(_B27(v3),_B28(v3),_B29(v3),s73,c73);u32 s74,c74;_D_FA(_B30(v3),_B31(v3),_B32(v3),s74,c74);u32 s75,c75;_D_FA(_B33(v3),_B34(v3),_B35(v3),s75,c75);
u32 s76,c76;_D_FA(_B36(v3),_B37(v3),_B38(v3),s76,c76);u32 s77,c77;_D_FA(_B39(v3),_B40(v3),_B41(v3),s77,c77);u32 s78,c78;_D_FA(_B42(v3),_B43(v3),_B44(v3),s78,c78);u32 s79,c79;_D_FA(_B45(v3),_B46(v3),_B47(v3),s79,c79);
u32 s80,c80;_D_FA(_B48(v3),_B49(v3),_B50(v3),s80,c80);u32 s81,c81;_D_FA(_B51(v3),_B52(v3),_B53(v3),s81,c81);u32 s82,c82;_D_FA(_B54(v3),_B55(v3),_B56(v3),s82,c82);u32 s83,c83;_D_FA(_B57(v3),_B58(v3),_B59(v3),s83,c83);
u32 s84,c84;_D_FA(_B60(v3),_B61(v3),_B62(v3),s84,c84);u32 s85,c85;_D_FA(_B63(v3),_B0(v4),_B1(v4),s85,c85);u32 s86,c86;_D_FA(_B2(v4),_B3(v4),_B4(v4),s86,c86);u32 s87,c87;_D_FA(_B5(v4),_B6(v4),_B7(v4),s87,c87);
u32 s88,c88;_D_FA(_B8(v4),_B9(v4),_B10(v4),s88,c88);u32 s89,c89;_D_FA(_B11(v4),_B12(v4),_B13(v4),s89,c89);u32 s90,c90;_D_FA(_B14(v4),_B15(v4),_B16(v4),s90,c90);u32 s91,c91;_D_FA(_B17(v4),_B18(v4),_B19(v4),s91,c91);
u32 s92,c92;_D_FA(_B20(v4),_B21(v4),_B22(v4),s92,c92);u32 s93,c93;_D_FA(_B23(v4),_B24(v4),_B25(v4),s93,c93);u32 s94,c94;_D_FA(_B26(v4),_B27(v4),_B28(v4),s94,c94);u32 s95,c95;_D_FA(_B29(v4),_B30(v4),_B31(v4),s95,c95);
u32 s96,c96;_D_FA(_B32(v4),_B33(v4),_B34(v4),s96,c96);u32 s97,c97;_D_FA(_B35(v4),_B36(v4),_B37(v4),s97,c97);u32 s98,c98;_D_FA(_B38(v4),_B39(v4),_B40(v4),s98,c98);u32 s99,c99;_D_FA(_B41(v4),_B42(v4),_B43(v4),s99,c99);
u32 s100,c100;_D_FA(_B44(v4),_B45(v4),_B46(v4),s100,c100);u32 s101,c101;_D_FA(_B47(v4),_B48(v4),_B49(v4),s101,c101);u32 s102,c102;_D_FA(_B50(v4),_B51(v4),_B52(v4),s102,c102);u32 s103,c103;_D_FA(_B53(v4),_B54(v4),_B55(v4),s103,c103);
u32 s104,c104;_D_FA(_B56(v4),_B57(v4),_B58(v4),s104,c104);u32 s105,c105;_D_FA(_B59(v4),_B60(v4),_B61(v4),s105,c105);u32 s106,c106;_D_FA(_B62(v4),_B63(v4),_B0(v5),s106,c106);u32 s107,c107;_D_FA(_B1(v5),_B2(v5),_B3(v5),s107,c107);
u32 s108,c108;_D_FA(_B4(v5),_B5(v5),_B6(v5),s108,c108);u32 s109,c109;_D_FA(_B7(v5),_B8(v5),_B9(v5),s109,c109);u32 s110,c110;_D_FA(_B10(v5),_B11(v5),_B12(v5),s110,c110);u32 s111,c111;_D_FA(_B13(v5),_B14(v5),_B15(v5),s111,c111);
u32 s112,c112;_D_FA(_B16(v5),_B17(v5),_B18(v5),s112,c112);u32 s113,c113;_D_FA(_B19(v5),_B20(v5),_B21(v5),s113,c113);u32 s114,c114;_D_FA(_B22(v5),_B23(v5),_B24(v5),s114,c114);u32 s115,c115;_D_FA(_B25(v5),_B26(v5),_B27(v5),s115,c115);
u32 s116,c116;_D_FA(_B28(v5),_B29(v5),_B30(v5),s116,c116);u32 s117,c117;_D_FA(_B31(v5),_B32(v5),_B33(v5),s117,c117);u32 s118,c118;_D_FA(_B34(v5),_B35(v5),_B36(v5),s118,c118);u32 s119,c119;_D_FA(_B37(v5),_B38(v5),_B39(v5),s119,c119);
u32 s120,c120;_D_FA(_B40(v5),_B41(v5),_B42(v5),s120,c120);u32 s121,c121;_D_FA(_B43(v5),_B44(v5),_B45(v5),s121,c121);u32 s122,c122;_D_FA(_B46(v5),_B47(v5),_B48(v5),s122,c122);u32 s123,c123;_D_FA(_B49(v5),_B50(v5),_B51(v5),s123,c123);
u32 s124,c124;_D_FA(_B52(v5),_B53(v5),_B54(v5),s124,c124);u32 s125,c125;_D_FA(_B55(v5),_B56(v5),_B57(v5),s125,c125);u32 s126,c126;_D_FA(_B58(v5),_B59(v5),_B60(v5),s126,c126);u32 s127,c127;_D_FA(_B61(v5),_B62(v5),s0,s127,c127);
u32 s128,c128;_D_FA(s1,s2,s3,s128,c128);u32 s129,c129;_D_FA(s4,s5,s6,s129,c129);u32 s130,c130;_D_FA(s7,s8,s9,s130,c130);u32 s131,c131;_D_FA(s10,s11,s12,s131,c131);
u32 s132,c132;_D_FA(s13,s14,s15,s132,c132);u32 s133,c133;_D_FA(s16,s17,s18,s133,c133);u32 s134,c134;_D_FA(s19,s20,s21,s134,c134);u32 s135,c135;_D_FA(s22,s23,s24,s135,c135);
u32 s136,c136;_D_FA(s25,s26,s27,s136,c136);u32 s137,c137;_D_FA(s28,s29,s30,s137,c137);u32 s138,c138;_D_FA(s31,s32,s33,s138,c138);u32 s139,c139;_D_FA(s34,s35,s36,s139,c139);
u32 s140,c140;_D_FA(s37,s38,s39,s140,c140);u32 s141,c141;_D_FA(s40,s41,s42,s141,c141);u32 s142,c142;_D_FA(s43,s44,s45,s142,c142);u32 s143,c143;_D_FA(s46,s47,s48,s143,c143);
u32 s144,c144;_D_FA(s49,s50,s51,s144,c144);u32 s145,c145;_D_FA(s52,s53,s54,s145,c145);u32 s146,c146;_D_FA(s55,s56,s57,s146,c146);u32 s147,c147;_D_FA(s58,s59,s60,s147,c147);
u32 s148,c148;_D_FA(s61,s62,s63,s148,c148);u32 s149,c149;_D_FA(s64,s65,s66,s149,c149);u32 s150,c150;_D_FA(s67,s68,s69,s150,c150);u32 s151,c151;_D_FA(s70,s71,s72,s151,c151);
u32 s152,c152;_D_FA(s73,s74,s75,s152,c152);u32 s153,c153;_D_FA(s76,s77,s78,s153,c153);u32 s154,c154;_D_FA(s79,s80,s81,s154,c154);u32 s155,c155;_D_FA(s82,s83,s84,s155,c155);
u32 s156,c156;_D_FA(s85,s86,s87,s156,c156);u32 s157,c157;_D_FA(s88,s89,s90,s157,c157);u32 s158,c158;_D_FA(s91,s92,s93,s158,c158);u32 s159,c159;_D_FA(s94,s95,s96,s159,c159);
u32 s160,c160;_D_FA(s97,s98,s99,s160,c160);u32 s161,c161;_D_FA(s100,s101,s102,s161,c161);u32 s162,c162;_D_FA(s103,s104,s105,s162,c162);u32 s163,c163;_D_FA(s106,s107,s108,s163,c163);
u32 s164,c164;_D_FA(s109,s110,s111,s164,c164);u32 s165,c165;_D_FA(s112,s113,s114,s165,c165);u32 s166,c166;_D_FA(s115,s116,s117,s166,c166);u32 s167,c167;_D_FA(s118,s119,s120,s167,c167);
u32 s168,c168;_D_FA(s121,s122,s123,s168,c168);u32 s169,c169;_D_FA(s124,s125,s126,s169,c169);u32 s170,c170;_D_FA(s127,s128,s129,s170,c170);u32 s171,c171;_D_FA(s130,s131,s132,s171,c171);
u32 s172,c172;_D_FA(s133,s134,s135,s172,c172);u32 s173,c173;_D_FA(s136,s137,s138,s173,c173);u32 s174,c174;_D_FA(s139,s140,s141,s174,c174);u32 s175,c175;_D_FA(s142,s143,s144,s175,c175);
u32 s176,c176;_D_FA(s145,s146,s147,s176,c176);u32 s177,c177;_D_FA(s148,s149,s150,s177,c177);u32 s178,c178;_D_FA(s151,s152,s153,s178,c178);u32 s179,c179;_D_FA(s154,s155,s156,s179,c179);
u32 s180,c180;_D_FA(s157,s158,s159,s180,c180);u32 s181,c181;_D_FA(s160,s161,s162,s181,c181);u32 s182,c182;_D_FA(s163,s164,s165,s182,c182);u32 s183,c183;_D_FA(s166,s167,s168,s183,c183);
u32 s184,c184;_D_FA(s169,s170,s171,s184,c184);u32 s185,c185;_D_FA(s172,s173,s174,s185,c185);u32 s186,c186;_D_FA(s175,s176,s177,s186,c186);u32 s187,c187;_D_FA(s178,s179,s180,s187,c187);
u32 s188,c188;_D_FA(s181,s182,s183,s188,c188);u32 s189,c189;_D_FA(s184,s185,s186,s189,c189);u32 s190,c190;_D_FA(s187,s188,s189,s190,c190);u32 s191,c191;_D_FA(c0,c1,c2,s191,c191);
u32 s192,c192;_D_FA(c3,c4,c5,s192,c192);u32 s193,c193;_D_FA(c6,c7,c8,s193,c193);u32 s194,c194;_D_FA(c9,c10,c11,s194,c194);u32 s195,c195;_D_FA(c12,c13,c14,s195,c195);
u32 s196,c196;_D_FA(c15,c16,c17,s196,c196);u32 s197,c197;_D_FA(c18,c19,c20,s197,c197);u32 s198,c198;_D_FA(c21,c22,c23,s198,c198);u32 s199,c199;_D_FA(c24,c25,c26,s199,c199);
u32 s200,c200;_D_FA(c27,c28,c29,s200,c200);u32 s201,c201;_D_FA(c30,c31,c32,s201,c201);u32 s202,c202;_D_FA(c33,c34,c35,s202,c202);u32 s203,c203;_D_FA(c36,c37,c38,s203,c203);
u32 s204,c204;_D_FA(c39,c40,c41,s204,c204);u32 s205,c205;_D_FA(c42,c43,c44,s205,c205);u32 s206,c206;_D_FA(c45,c46,c47,s206,c206);u32 s207,c207;_D_FA(c48,c49,c50,s207,c207);
u32 s208,c208;_D_FA(c51,c52,c53,s208,c208);u32 s209,c209;_D_FA(c54,c55,c56,s209,c209);u32 s210,c210;_D_FA(c57,c58,c59,s210,c210);u32 s211,c211;_D_FA(c60,c61,c62,s211,c211);
u32 s212,c212;_D_FA(c63,c64,c65,s212,c212);u32 s213,c213;_D_FA(c66,c67,c68,s213,c213);u32 s214,c214;_D_FA(c69,c70,c71,s214,c214);u32 s215,c215;_D_FA(c72,c73,c74,s215,c215);
u32 s216,c216;_D_FA(c75,c76,c77,s216,c216);u32 s217,c217;_D_FA(c78,c79,c80,s217,c217);u32 s218,c218;_D_FA(c81,c82,c83,s218,c218);u32 s219,c219;_D_FA(c84,c85,c86,s219,c219);
u32 s220,c220;_D_FA(c87,c88,c89,s220,c220);u32 s221,c221;_D_FA(c90,c91,c92,s221,c221);u32 s222,c222;_D_FA(c93,c94,c95,s222,c222);u32 s223,c223;_D_FA(c96,c97,c98,s223,c223);
u32 s224,c224;_D_FA(c99,c100,c101,s224,c224);u32 s225,c225;_D_FA(c102,c103,c104,s225,c225);u32 s226,c226;_D_FA(c105,c106,c107,s226,c226);u32 s227,c227;_D_FA(c108,c109,c110,s227,c227);
u32 s228,c228;_D_FA(c111,c112,c113,s228,c228);u32 s229,c229;_D_FA(c114,c115,c116,s229,c229);u32 s230,c230;_D_FA(c117,c118,c119,s230,c230);u32 s231,c231;_D_FA(c120,c121,c122,s231,c231);
u32 s232,c232;_D_FA(c123,c124,c125,s232,c232);u32 s233,c233;_D_FA(c126,c127,c128,s233,c233);u32 s234,c234;_D_FA(c129,c130,c131,s234,c234);u32 s235,c235;_D_FA(c132,c133,c134,s235,c235);
u32 s236,c236;_D_FA(c135,c136,c137,s236,c236);u32 s237,c237;_D_FA(c138,c139,c140,s237,c237);u32 s238,c238;_D_FA(c141,c142,c143,s238,c238);u32 s239,c239;_D_FA(c144,c145,c146,s239,c239);
u32 s240,c240;_D_FA(c147,c148,c149,s240,c240);u32 s241,c241;_D_FA(c150,c151,c152,s241,c241);u32 s242,c242;_D_FA(c153,c154,c155,s242,c242);u32 s243,c243;_D_FA(c156,c157,c158,s243,c243);
u32 s244,c244;_D_FA(c159,c160,c161,s244,c244);u32 s245,c245;_D_FA(c162,c163,c164,s245,c245);u32 s246,c246;_D_FA(c165,c166,c167,s246,c246);u32 s247,c247;_D_FA(c168,c169,c170,s247,c247);
u32 s248,c248;_D_FA(c171,c172,c173,s248,c248);u32 s249,c249;_D_FA(c174,c175,c176,s249,c249);u32 s250,c250;_D_FA(c177,c178,c179,s250,c250);u32 s251,c251;_D_FA(c180,c181,c182,s251,c251);
u32 s252,c252;_D_FA(c183,c184,c185,s252,c252);u32 s253,c253;_D_FA(c186,c187,c188,s253,c253);u32 s254,c254;_D_FA(c189,c190,s191,s254,c254);u32 s255,c255;_D_FA(s192,s193,s194,s255,c255);
u32 s256,c256;_D_FA(s195,s196,s197,s256,c256);u32 s257,c257;_D_FA(s198,s199,s200,s257,c257);u32 s258,c258;_D_FA(s201,s202,s203,s258,c258);u32 s259,c259;_D_FA(s204,s205,s206,s259,c259);
u32 s260,c260;_D_FA(s207,s208,s209,s260,c260);u32 s261,c261;_D_FA(s210,s211,s212,s261,c261);u32 s262,c262;_D_FA(s213,s214,s215,s262,c262);u32 s263,c263;_D_FA(s216,s217,s218,s263,c263);
u32 s264,c264;_D_FA(s219,s220,s221,s264,c264);u32 s265,c265;_D_FA(s222,s223,s224,s265,c265);u32 s266,c266;_D_FA(s225,s226,s227,s266,c266);u32 s267,c267;_D_FA(s228,s229,s230,s267,c267);
u32 s268,c268;_D_FA(s231,s232,s233,s268,c268);u32 s269,c269;_D_FA(s234,s235,s236,s269,c269);u32 s270,c270;_D_FA(s237,s238,s239,s270,c270);u32 s271,c271;_D_FA(s240,s241,s242,s271,c271);
u32 s272,c272;_D_FA(s243,s244,s245,s272,c272);u32 s273,c273;_D_FA(s246,s247,s248,s273,c273);u32 s274,c274;_D_FA(s249,s250,s251,s274,c274);u32 s275,c275;_D_FA(s252,s253,s254,s275,c275);
u32 s276,c276;_D_FA(s255,s256,s257,s276,c276);u32 s277,c277;_D_FA(s258,s259,s260,s277,c277);u32 s278,c278;_D_FA(s261,s262,s263,s278,c278);u32 s279,c279;_D_FA(s264,s265,s266,s279,c279);
u32 s280,c280;_D_FA(s267,s268,s269,s280,c280);u32 s281,c281;_D_FA(s270,s271,s272,s281,c281);u32 s282,c282;_D_FA(s273,s274,s275,s282,c282);u32 s283,c283;_D_FA(s276,s277,s278,s283,c283);
u32 s284,c284;_D_FA(s279,s280,s281,s284,c284);u32 s285,c285;_D_FA(s282,s283,s284,s285,c285);u32 s286,c286;_D_FA(c191,c192,c193,s286,c286);u32 s287,c287;_D_FA(c194,c195,c196,s287,c287);
u32 s288,c288;_D_FA(c197,c198,c199,s288,c288);u32 s289,c289;_D_FA(c200,c201,c202,s289,c289);u32 s290,c290;_D_FA(c203,c204,c205,s290,c290);u32 s291,c291;_D_FA(c206,c207,c208,s291,c291);
u32 s292,c292;_D_FA(c209,c210,c211,s292,c292);u32 s293,c293;_D_FA(c212,c213,c214,s293,c293);u32 s294,c294;_D_FA(c215,c216,c217,s294,c294);u32 s295,c295;_D_FA(c218,c219,c220,s295,c295);
u32 s296,c296;_D_FA(c221,c222,c223,s296,c296);u32 s297,c297;_D_FA(c224,c225,c226,s297,c297);u32 s298,c298;_D_FA(c227,c228,c229,s298,c298);u32 s299,c299;_D_FA(c230,c231,c232,s299,c299);
u32 s300,c300;_D_FA(c233,c234,c235,s300,c300);u32 s301,c301;_D_FA(c236,c237,c238,s301,c301);u32 s302,c302;_D_FA(c239,c240,c241,s302,c302);u32 s303,c303;_D_FA(c242,c243,c244,s303,c303);
u32 s304,c304;_D_FA(c245,c246,c247,s304,c304);u32 s305,c305;_D_FA(c248,c249,c250,s305,c305);u32 s306,c306;_D_FA(c251,c252,c253,s306,c306);u32 s307,c307;_D_FA(c254,c255,c256,s307,c307);
u32 s308,c308;_D_FA(c257,c258,c259,s308,c308);u32 s309,c309;_D_FA(c260,c261,c262,s309,c309);u32 s310,c310;_D_FA(c263,c264,c265,s310,c310);u32 s311,c311;_D_FA(c266,c267,c268,s311,c311);
u32 s312,c312;_D_FA(c269,c270,c271,s312,c312);u32 s313,c313;_D_FA(c272,c273,c274,s313,c313);u32 s314,c314;_D_FA(c275,c276,c277,s314,c314);u32 s315,c315;_D_FA(c278,c279,c280,s315,c315);
u32 s316,c316;_D_FA(c281,c282,c283,s316,c316);u32 s317,c317;_D_FA(c284,c285,s286,s317,c317);u32 s318,c318;_D_FA(s287,s288,s289,s318,c318);u32 s319,c319;_D_FA(s290,s291,s292,s319,c319);
u32 s320,c320;_D_FA(s293,s294,s295,s320,c320);u32 s321,c321;_D_FA(s296,s297,s298,s321,c321);u32 s322,c322;_D_FA(s299,s300,s301,s322,c322);u32 s323,c323;_D_FA(s302,s303,s304,s323,c323);
u32 s324,c324;_D_FA(s305,s306,s307,s324,c324);u32 s325,c325;_D_FA(s308,s309,s310,s325,c325);u32 s326,c326;_D_FA(s311,s312,s313,s326,c326);u32 s327,c327;_D_FA(s314,s315,s316,s327,c327);
u32 s328,c328;_D_FA(s317,s318,s319,s328,c328);u32 s329,c329;_D_FA(s320,s321,s322,s329,c329);u32 s330,c330;_D_FA(s323,s324,s325,s330,c330);u32 s331,c331;_D_FA(s326,s327,s328,s331,c331);
u32 s332,c332;_D_FA(s329,s330,s331,s332,c332);u32 s333,c333;_D_FA(c286,c287,c288,s333,c333);u32 s334,c334;_D_FA(c289,c290,c291,s334,c334);u32 s335,c335;_D_FA(c292,c293,c294,s335,c335);
u32 s336,c336;_D_FA(c295,c296,c297,s336,c336);u32 s337,c337;_D_FA(c298,c299,c300,s337,c337);u32 s338,c338;_D_FA(c301,c302,c303,s338,c338);u32 s339,c339;_D_FA(c304,c305,c306,s339,c339);
u32 s340,c340;_D_FA(c307,c308,c309,s340,c340);u32 s341,c341;_D_FA(c310,c311,c312,s341,c341);u32 s342,c342;_D_FA(c313,c314,c315,s342,c342);u32 s343,c343;_D_FA(c316,c317,c318,s343,c343);
u32 s344,c344;_D_FA(c319,c320,c321,s344,c344);u32 s345,c345;_D_FA(c322,c323,c324,s345,c345);u32 s346,c346;_D_FA(c325,c326,c327,s346,c346);u32 s347,c347;_D_FA(c328,c329,c330,s347,c347);
u32 s348,c348;_D_FA(c331,c332,s333,s348,c348);u32 s349,c349;_D_FA(s334,s335,s336,s349,c349);u32 s350,c350;_D_FA(s337,s338,s339,s350,c350);u32 s351,c351;_D_FA(s340,s341,s342,s351,c351);
u32 s352,c352;_D_FA(s343,s344,s345,s352,c352);u32 s353,c353;_D_FA(s346,s347,s348,s353,c353);u32 s354,c354;_D_FA(s349,s350,s351,s354,c354);u32 s355,c355;_D_FA(s352,s353,s354,s355,c355);
u32 s356,c356;_D_FA(c333,c334,c335,s356,c356);u32 s357,c357;_D_FA(c336,c337,c338,s357,c357);u32 s358,c358;_D_FA(c339,c340,c341,s358,c358);u32 s359,c359;_D_FA(c342,c343,c344,s359,c359);
u32 s360,c360;_D_FA(c345,c346,c347,s360,c360);u32 s361,c361;_D_FA(c348,c349,c350,s361,c361);u32 s362,c362;_D_FA(c351,c352,c353,s362,c362);u32 s363,c363;_D_FA(c354,c355,s356,s363,c363);
u32 s364,c364;_D_FA(s357,s358,s359,s364,c364);u32 s365,c365;_D_FA(s360,s361,s362,s365,c365);u32 s366,c366;_D_FA(s363,s364,s365,s366,c366);u32 s367,c367;_D_FA(c356,c357,c358,s367,c367);
u32 s368,c368;_D_FA(c359,c360,c361,s368,c368);u32 s369,c369;_D_FA(c362,c363,c364,s369,c369);u32 s370,c370;_D_FA(c365,c366,s367,s370,c370);u32 s371,c371;_D_FA(s368,s369,s370,s371,c371);
u32 s372,c372;_D_FA(c367,c368,c369,s372,c372);u32 s373,c373;_D_FA(c370,c371,s372,s373,c373);u32 hs0,hc0;_D_HA(c372,c373,hs0,hc0);
return (s190<<0u)|(s285<<1u)|(s332<<2u)|(s355<<3u)|(s366<<4u)|(s371<<5u)|(s373<<6u)|(hs0<<7u)|(hc0<<8u);}
#undef _D_HA


LOCAL_INLINE u32 bool_add_u9_cmp_s1(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x3ffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S1_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s2(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x1ffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S2_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s3(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0xffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S3_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x7fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s5(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x3fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S5_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s6(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x1fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S6_MACRO);}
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

/* bool_f6_7ee0_fi01_w5_exact.h — Exact 6-stage carry-deferred freestanding C99 filter
 * for b4_18k_Q + dW_6 = 0x00007ee0u + TRUE fi in {0, 1} (d14={0x1f380f62, 0x20c81162})
 * with exact w5==1 slice (|F6|=327,680 EXACT for BOTH fi=0 and fi=1; w5==1 implies w16==0!).
 *
 * Exact stage predicates (100% fi-independent AND b01-independent for b=0..19!):
 *   S0 (b=0..4,  p=1/2):  w[4]  == 0
 *   S1 (b=5,     p=1/4):  w[5]  == 1
 *   S2 (b=6..8,  p=1/8):  w[8]  == 0
 *   S3 (b=9,     p=1/16): w[9]  == 1
 *   S4 (b=10..11,p=1/32): w[11] == 1
 *   S5 (b=12..16,p=1/64): w[16] == 0
 *   S6 (b=17..31, full):  exact ds0_add(w6p, 0x00007ee0u) == (0u - d14[fi])
 *
 * Every op inside f6w_* is an explicit 1-bit Boolean gate (^, &, |, ~).
 */
#ifndef BOOL_F6_7EE0_FI01_W5_EXACT_H
#define BOOL_F6_7EE0_FI01_W5_EXACT_H

static inline u32 f6w_bit_nw(u32 b, u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
                             u32 *sgc, u32 *k1, u32 *k2, u32 *rc) {
    u32 ab=(a42>>b)&1u, cb=(cg>>b)&1u, sg, nsgc;
    if (b==0u) { sg=ab^cb; nsgc=ab&cb; }
    else { u32 t=ab^cb; sg=t^*sgc; nsgc=(ab&cb)|(t&*sgc); }
    u32 mj=((mx>>b)&1u)&((a3>>b)&1u);
    u32 nc=((ncb>>b)&1u)^(((cx>>b)&1u)&sg);
    u32 c6=(c6e>>b)&1u, n4=(nb42>>b)&1u;
    u32 nk1, nk2, nrc;
    if (b==0u) {
        u32 t1=c6^n4, s1=t1^mj; nk1=(c6&n4)|(t1&mj); nk2=s1&nc; nrc=0u;
    } else if (b==1u) {
        u32 t1=c6^n4, s1=t1^mj; nk1=(c6&n4)|(t1&mj);
        u32 t2=s1^nc, s2=t2^*k1; nk2=(s1&nc)|(t2&*k1); nrc=s2&*k2;
    } else {
        u32 t1=c6^n4, s1=t1^mj; nk1=(c6&n4)|(t1&mj);
        u32 t2=s1^nc, s2=t2^*k1; nk2=(s1&nc)|(t2&*k1);
        nrc=(s2&*k2)|((s2^*k2)&*rc);
    }
    *sgc=nsgc; *k1=nk1; *k2=nk2; *rc=nrc;
    return 0u;
}

static inline u32 f6w_bit_w(u32 b, u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
                            u32 *sgc, u32 *k1, u32 *k2, u32 *rc) {
    u32 ab=(a42>>b)&1u, cb=(cg>>b)&1u, t=ab^cb, sg=t^*sgc, nsgc=(ab&cb)|(t&*sgc);
    u32 mj=((mx>>b)&1u)&((a3>>b)&1u);
    u32 nc=((ncb>>b)&1u)^(((cx>>b)&1u)&sg);
    u32 c6=(c6e>>b)&1u, n4=(nb42>>b)&1u;
    u32 t1=c6^n4, s1=t1^mj, nk1=(c6&n4)|(t1&mj);
    u32 t2=s1^nc, s2=t2^*k1, nk2=(s1&nc)|(t2&*k1);
    u32 t3=s2^*k2, wb=t3^*rc, nrc=(s2&*k2)|(t3&*rc);
    *sgc=nsgc; *k1=nk1; *k2=nk2; *rc=nrc;
    return wb;
}

static inline u32 bool_f6_7ee0_w5_s0(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 *cs_o) {
    u32 sgc=0u, k1=0u, k2=0u, rc=0u;
    (void)f6w_bit_nw(0u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(1u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(2u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(3u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w4=f6w_bit_w(4u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return (w4^1u)&1u;
}
static inline u32 bool_f6_7ee0_w5_s1(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    u32 w5=f6w_bit_w(5u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return w5&1u;
}
static inline u32 bool_f6_7ee0_w5_s2(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(6u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(7u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w8=f6w_bit_w(8u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return (w8^1u)&1u;
}
static inline u32 bool_f6_7ee0_w5_s3(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    u32 w9=f6w_bit_w(9u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return w9&1u;
}
static inline u32 bool_f6_7ee0_w5_s4(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(10u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w11=f6w_bit_w(11u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return w11&1u;
}
static inline u32 bool_f6_7ee0_w5_s5(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(12u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(13u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(14u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(15u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w16=f6w_bit_w(16u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return (w16^1u)&1u;
}
#endif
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
  if(((w6p>>5u)&1u)!=1u||ds0_add(w6p,d6_c)!=(0u-d14_c)||ds0_add(w7p,dw7_c)!=t7_c)return 0u;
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
    (void)b0_w;(void)b1_w;
    u32 w6p=(g_c_C6B[ci]-1u)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_c_C7B[ci]-a42,dw7_w=g_c_DW7[ci],t7_w=R42_T7_WT1(bf_w&3u);
    if(((w6p>>5u)&1u)==1u&&ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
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
#define _STG(i,s) {if(_B##s(_lv)&&wo){u32 _b0=_B##s(_b0m),_b1=_B##s(_b1m),_f9=_B##s(_f9m);u32 _d14=g_pp_d14_t8[_f9];u32 _cg=g_c_CGIV[i],_mx=g_c_M54X[i],_ncb=~g_c_CH54B[i],_cx=g_c_CH54X[i];u32 _c6e=g_c_C6B[i],_cs=0u,_cs1=0u;if(bool_f6_7ee0_w5_s0(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,&_cs)){_p0|=_M##s;if(g_macro_s2_open&&bool_f6_7ee0_w5_s1(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs,&_cs1)){_p1|=_M##s;if(g_macro_s3_open&&bool_f6_7ee0_w5_s2(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs1,&_cs)){_p2|=_M##s;if(g_macro_s4_open&&bool_f6_7ee0_w5_s3(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs,&_cs1)){_p3|=_M##s;if(g_macro_s5_open&&bool_f6_7ee0_w5_s4(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs1,&_cs)){_p4|=_M##s;if(g_macro_s6_open&&bool_f6_7ee0_w5_s5(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs,&_cs1)){_p5|=_M##s;u32 _sg=a42+_cg,_mj=_mx&a3,_ch=_ncb^(_cx&_sg);u32 _w6p=_c6e+nb42+_mj-_ch,_w7p=g_c_C7B[i]-a42,_t7=R42_T7_WT1(_b0|(_b1<<1u));if(ds0_add(_w6p,R42_DW6)==(0u-_d14)&&ds0_add(_w7p,g_c_DW7[i])==_t7){_ht|=_M##s;}}}}}}}}}
    if(g_macro_s1_open){
      u64 p0[6]={0},p1[6]={0},p2[6]={0},p3[6]={0},p4[6]={0},p5[6]={0},hit[6]={0};
      u32 wo=g_macro_w7_open;
      {const u64 _lv=g_p2_live[0],_b0m=g_p2_b0[0],_b1m=g_p2_b1[0],_f9m=g_p2_f9[0];u64 _p0=0ULL,_p1=0ULL,_p2=0ULL,_p3=0ULL,_p4=0ULL,_p5=0ULL,_ht=0ULL;_STG(0u,0)_STG(1u,1)_STG(2u,2)_STG(3u,3)_STG(4u,4)_STG(5u,5)_STG(6u,6)_STG(7u,7)_STG(8u,8)_STG(9u,9)_STG(10u,10)_STG(11u,11)_STG(12u,12)_STG(13u,13)_STG(14u,14)_STG(15u,15)_STG(16u,16)_STG(17u,17)_STG(18u,18)_STG(19u,19)_STG(20u,20)_STG(21u,21)_STG(22u,22)_STG(23u,23)_STG(24u,24)_STG(25u,25)_STG(26u,26)_STG(27u,27)_STG(28u,28)_STG(29u,29)_STG(30u,30)_STG(31u,31)_STG(32u,32)_STG(33u,33)_STG(34u,34)_STG(35u,35)_STG(36u,36)_STG(37u,37)_STG(38u,38)_STG(39u,39)_STG(40u,40)_STG(41u,41)_STG(42u,42)_STG(43u,43)_STG(44u,44)_STG(45u,45)_STG(46u,46)_STG(47u,47)_STG(48u,48)_STG(49u,49)_STG(50u,50)_STG(51u,51)_STG(52u,52)_STG(53u,53)_STG(54u,54)_STG(55u,55)_STG(56u,56)_STG(57u,57)_STG(58u,58)_STG(59u,59)_STG(60u,60)_STG(61u,61)_STG(62u,62)_STG(63u,63)p0[0]=_p0;p1[0]=_p1;p2[0]=_p2;p3[0]=_p3;p4[0]=_p4;p5[0]=_p5;hit[0]=_ht;}
      {const u64 _lv=g_p2_live[1],_b0m=g_p2_b0[1],_b1m=g_p2_b1[1],_f9m=g_p2_f9[1];u64 _p0=0ULL,_p1=0ULL,_p2=0ULL,_p3=0ULL,_p4=0ULL,_p5=0ULL,_ht=0ULL;_STG(64u,0)_STG(65u,1)_STG(66u,2)_STG(67u,3)_STG(68u,4)_STG(69u,5)_STG(70u,6)_STG(71u,7)_STG(72u,8)_STG(73u,9)_STG(74u,10)_STG(75u,11)_STG(76u,12)_STG(77u,13)_STG(78u,14)_STG(79u,15)_STG(80u,16)_STG(81u,17)_STG(82u,18)_STG(83u,19)_STG(84u,20)_STG(85u,21)_STG(86u,22)_STG(87u,23)_STG(88u,24)_STG(89u,25)_STG(90u,26)_STG(91u,27)_STG(92u,28)_STG(93u,29)_STG(94u,30)_STG(95u,31)_STG(96u,32)_STG(97u,33)_STG(98u,34)_STG(99u,35)_STG(100u,36)_STG(101u,37)_STG(102u,38)_STG(103u,39)_STG(104u,40)_STG(105u,41)_STG(106u,42)_STG(107u,43)_STG(108u,44)_STG(109u,45)_STG(110u,46)_STG(111u,47)_STG(112u,48)_STG(113u,49)_STG(114u,50)_STG(115u,51)_STG(116u,52)_STG(117u,53)_STG(118u,54)_STG(119u,55)_STG(120u,56)_STG(121u,57)_STG(122u,58)_STG(123u,59)_STG(124u,60)_STG(125u,61)_STG(126u,62)_STG(127u,63)p0[1]=_p0;p1[1]=_p1;p2[1]=_p2;p3[1]=_p3;p4[1]=_p4;p5[1]=_p5;hit[1]=_ht;}
      {const u64 _lv=g_p2_live[2],_b0m=g_p2_b0[2],_b1m=g_p2_b1[2],_f9m=g_p2_f9[2];u64 _p0=0ULL,_p1=0ULL,_p2=0ULL,_p3=0ULL,_p4=0ULL,_p5=0ULL,_ht=0ULL;_STG(128u,0)_STG(129u,1)_STG(130u,2)_STG(131u,3)_STG(132u,4)_STG(133u,5)_STG(134u,6)_STG(135u,7)_STG(136u,8)_STG(137u,9)_STG(138u,10)_STG(139u,11)_STG(140u,12)_STG(141u,13)_STG(142u,14)_STG(143u,15)_STG(144u,16)_STG(145u,17)_STG(146u,18)_STG(147u,19)_STG(148u,20)_STG(149u,21)_STG(150u,22)_STG(151u,23)_STG(152u,24)_STG(153u,25)_STG(154u,26)_STG(155u,27)_STG(156u,28)_STG(157u,29)_STG(158u,30)_STG(159u,31)_STG(160u,32)_STG(161u,33)_STG(162u,34)_STG(163u,35)_STG(164u,36)_STG(165u,37)_STG(166u,38)_STG(167u,39)_STG(168u,40)_STG(169u,41)_STG(170u,42)_STG(171u,43)_STG(172u,44)_STG(173u,45)_STG(174u,46)_STG(175u,47)_STG(176u,48)_STG(177u,49)_STG(178u,50)_STG(179u,51)_STG(180u,52)_STG(181u,53)_STG(182u,54)_STG(183u,55)_STG(184u,56)_STG(185u,57)_STG(186u,58)_STG(187u,59)_STG(188u,60)_STG(189u,61)_STG(190u,62)_STG(191u,63)p0[2]=_p0;p1[2]=_p1;p2[2]=_p2;p3[2]=_p3;p4[2]=_p4;p5[2]=_p5;hit[2]=_ht;}
      {const u64 _lv=g_p2_live[3],_b0m=g_p2_b0[3],_b1m=g_p2_b1[3],_f9m=g_p2_f9[3];u64 _p0=0ULL,_p1=0ULL,_p2=0ULL,_p3=0ULL,_p4=0ULL,_p5=0ULL,_ht=0ULL;_STG(192u,0)_STG(193u,1)_STG(194u,2)_STG(195u,3)_STG(196u,4)_STG(197u,5)_STG(198u,6)_STG(199u,7)_STG(200u,8)_STG(201u,9)_STG(202u,10)_STG(203u,11)_STG(204u,12)_STG(205u,13)_STG(206u,14)_STG(207u,15)_STG(208u,16)_STG(209u,17)_STG(210u,18)_STG(211u,19)_STG(212u,20)_STG(213u,21)_STG(214u,22)_STG(215u,23)_STG(216u,24)_STG(217u,25)_STG(218u,26)_STG(219u,27)_STG(220u,28)_STG(221u,29)_STG(222u,30)_STG(223u,31)_STG(224u,32)_STG(225u,33)_STG(226u,34)_STG(227u,35)_STG(228u,36)_STG(229u,37)_STG(230u,38)_STG(231u,39)_STG(232u,40)_STG(233u,41)_STG(234u,42)_STG(235u,43)_STG(236u,44)_STG(237u,45)_STG(238u,46)_STG(239u,47)_STG(240u,48)_STG(241u,49)_STG(242u,50)_STG(243u,51)_STG(244u,52)_STG(245u,53)_STG(246u,54)_STG(247u,55)_STG(248u,56)_STG(249u,57)_STG(250u,58)_STG(251u,59)_STG(252u,60)_STG(253u,61)_STG(254u,62)_STG(255u,63)p0[3]=_p0;p1[3]=_p1;p2[3]=_p2;p3[3]=_p3;p4[3]=_p4;p5[3]=_p5;hit[3]=_ht;}
      {const u64 _lv=g_p2_live[4],_b0m=g_p2_b0[4],_b1m=g_p2_b1[4],_f9m=g_p2_f9[4];u64 _p0=0ULL,_p1=0ULL,_p2=0ULL,_p3=0ULL,_p4=0ULL,_p5=0ULL,_ht=0ULL;_STG(256u,0)_STG(257u,1)_STG(258u,2)_STG(259u,3)_STG(260u,4)_STG(261u,5)_STG(262u,6)_STG(263u,7)_STG(264u,8)_STG(265u,9)_STG(266u,10)_STG(267u,11)_STG(268u,12)_STG(269u,13)_STG(270u,14)_STG(271u,15)_STG(272u,16)_STG(273u,17)_STG(274u,18)_STG(275u,19)_STG(276u,20)_STG(277u,21)_STG(278u,22)_STG(279u,23)_STG(280u,24)_STG(281u,25)_STG(282u,26)_STG(283u,27)_STG(284u,28)_STG(285u,29)_STG(286u,30)_STG(287u,31)_STG(288u,32)_STG(289u,33)_STG(290u,34)_STG(291u,35)_STG(292u,36)_STG(293u,37)_STG(294u,38)_STG(295u,39)_STG(296u,40)_STG(297u,41)_STG(298u,42)_STG(299u,43)_STG(300u,44)_STG(301u,45)_STG(302u,46)_STG(303u,47)_STG(304u,48)_STG(305u,49)_STG(306u,50)_STG(307u,51)_STG(308u,52)_STG(309u,53)_STG(310u,54)_STG(311u,55)_STG(312u,56)_STG(313u,57)_STG(314u,58)_STG(315u,59)_STG(316u,60)_STG(317u,61)_STG(318u,62)_STG(319u,63)p0[4]=_p0;p1[4]=_p1;p2[4]=_p2;p3[4]=_p3;p4[4]=_p4;p5[4]=_p5;hit[4]=_ht;}
      {const u64 _lv=g_p2_live[5],_b0m=g_p2_b0[5],_b1m=g_p2_b1[5],_f9m=g_p2_f9[5];u64 _p0=0ULL,_p1=0ULL,_p2=0ULL,_p3=0ULL,_p4=0ULL,_p5=0ULL,_ht=0ULL;_STG(320u,0)_STG(321u,1)_STG(322u,2)_STG(323u,3)_STG(324u,4)_STG(325u,5)_STG(326u,6)_STG(327u,7)_STG(328u,8)_STG(329u,9)_STG(330u,10)_STG(331u,11)_STG(332u,12)_STG(333u,13)_STG(334u,14)_STG(335u,15)_STG(336u,16)_STG(337u,17)_STG(338u,18)_STG(339u,19)_STG(340u,20)_STG(341u,21)_STG(342u,22)_STG(343u,23)_STG(344u,24)_STG(345u,25)_STG(346u,26)_STG(347u,27)_STG(348u,28)_STG(349u,29)_STG(350u,30)_STG(351u,31)_STG(352u,32)_STG(353u,33)_STG(354u,34)_STG(355u,35)_STG(356u,36)_STG(357u,37)_STG(358u,38)_STG(359u,39)_STG(360u,40)_STG(361u,41)_STG(362u,42)_STG(363u,43)_STG(364u,44)_STG(365u,45)_STG(366u,46)_STG(367u,47)_STG(368u,48)_STG(369u,49)_STG(370u,50)_STG(371u,51)_STG(372u,52)_STG(373u,53)_STG(374u,54)_STG(375u,55)_STG(376u,56)_STG(377u,57)_STG(378u,58)_STG(379u,59)_STG(380u,60)_STG(381u,61)_STG(382u,62)p0[5]=_p0;p1[5]=_p1;p2[5]=_p2;p3[5]=_p3;p4[5]=_p4;p5[5]=_p5;hit[5]=_ht;}
      g_macro_s1_open&=bool_add_u9_cmp_s1(&g_macro_n_s1,bool_popcnt383_dadda(p0[0],p0[1],p0[2],p0[3],p0[4],p0[5]));
      g_macro_s2_open&=bool_add_u9_cmp_s2(&g_macro_n_s2,bool_popcnt383_dadda(p1[0],p1[1],p1[2],p1[3],p1[4],p1[5]));
      g_macro_s3_open&=bool_add_u9_cmp_s3(&g_macro_n_s3,bool_popcnt383_dadda(p2[0],p2[1],p2[2],p2[3],p2[4],p2[5]));
      g_macro_s4_open&=bool_add_u9_cmp_s4(&g_macro_n_s4,bool_popcnt383_dadda(p3[0],p3[1],p3[2],p3[3],p3[4],p3[5]));
      g_macro_s5_open&=bool_add_u9_cmp_s5(&g_macro_n_s5,bool_popcnt383_dadda(p4[0],p4[1],p4[2],p4[3],p4[4],p4[5]));
      g_macro_s6_open&=bool_add_u9_cmp_s6(&g_macro_n_s6,bool_popcnt383_dadda(p5[0],p5[1],p5[2],p5[3],p5[4],p5[5]));
      if((hit[0]|hit[1]|hit[2]|hit[3]|hit[4]|hit[5])!=0ULL&&g_macro_w7_open){
        u32 e42=d+t1_41;
        for(u32 kw=0u;kw<6u&&g_macro_w7_open;kw++){u64 m=hit[kw];while(m&&g_macro_w7_open){u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,(kw<<6u)+sh))return 1u;}}
      }
    }
#undef _STG
    w15_cur=bool_inc32(w15_cur);a16_cur=bool_inc32(a16_cur);e16_cur=bool_inc32(e16_cur);cvi=bool_inc16(cvi);
  }while(!bool_eq16_0(cvi));
  return 0u;}
LOCAL_NOINLINE u32 phase2_online_r42(void){
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
turboshake128_block_1344();g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;
for(u32 kw=0u;kw<6u;kw++){g_p2_live[kw]=0ULL;g_p2_b0[kw]=0ULL;g_p2_b1[kw]=0ULL;g_p2_f9[kw]=0ULL;}
for(u32 ci=0u;ci<g_ncores;ci++){u32 bf=(u32)g_c_B01[ci],kw=ci>>6u,sh=ci&63u;u64 m=onehot_u64_6b(sh);g_p2_live[kw]|=m;if(bf&1u)g_p2_b0[kw]|=m;if(bf&2u)g_p2_b1[kw]|=m;if(bf&4u)g_p2_f9[kw]|=m;}
g_macro_n_w7=0u;g_macro_n_f67=0u;g_macro_n_w16=0u;g_macro_n_g1=0u;
g_macro_s1_open=1u;g_macro_s2_open=1u;g_macro_s3_open=1u;g_macro_s4_open=1u;g_macro_s5_open=1u;g_macro_s6_open=1u;g_macro_w7_open=1u;
g_macro_n_s1=0ULL;g_macro_n_s2=0ULL;g_macro_n_s3=0ULL;g_macro_n_s4=0ULL;g_macro_n_s5=0ULL;g_macro_n_s6=0ULL;
for(u32 kw=0u;kw<R42_K_MACRO;kw++){if(!g_macro_s1_open)break;if(run_window_r42())return 1u;}
lo++;if(lo==0ULL)hi++;}return 0u;}
LOCAL_NOINLINE u32 p0_design_cal_census_r42(void){
  u32 acc=g_pp_A_top^g_pp_E_top,st=g_pp_dk^0x9e3779b9u,br=0u;
  do{u32 u=0u,b0=br&1u,b1=(br>>1u)&1u,f9=(br>>2u)&1u,f11=(br>>3u)&1u,f6=(br>>4u)&1u;
    do{st^=st<<13u;st^=st>>17u;st^=st<<5u;u32 su=st+u,au=acc^u,sa=st^acc;
      u32 cs0=0u,cs1=0u;(void)b0;(void)b1;(void)f9;(void)f11;(void)f6;
      u32 p0=bool_f6_7ee0_w5_s0(st,acc,su,au,st,acc,u,sa,&cs0);
      u32 p1=bool_f6_7ee0_w5_s1(st,acc,su,au,st,acc,u,sa,cs0,&cs1);
      u32 p2=bool_f6_7ee0_w5_s2(st,acc,su,au,st,acc,u,sa,cs1,&cs0);
      u32 p3=bool_f6_7ee0_w5_s3(st,acc,su,au,st,acc,u,sa,cs0,&cs1);
      u32 p4=bool_f6_7ee0_w5_s4(st,acc,su,au,st,acc,u,sa,cs1,&cs0);
      u32 p5=bool_f6_7ee0_w5_s5(st,acc,su,au,st,acc,u,sa,cs0,&cs1);
      acc+=(p0&p1&p2&p3&p4&p5);u++;}while(u<33024u);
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
u32 r42_b4_7ee0_v3_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();if(!p0_design_cal_census_r42())return 0u;turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);g_ncores=0u;g_r42_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();}
```

## Appendix: Embedded H4 8,192-Block Census (`h4_v3_big_8192_blocks.csv.xz`, base85)
H4Z:{Wp48S^xk9=GL@E0stWa8~^|S5YJf5<O&P#{#^hunhO!17*)^&1zD>P=}%~XhOpd>7}vehW;E+ddO|}8W&m`5$}zO@^qD2$F=OuW0LB?Q!n2{u^K{t&D-?V?F)=@|GIOh6H-W`Wgspxnb(C(pY{&4m8hWYZ;%kx&x%n3{I_<QGrM2|~MSA3U*Y;MCgI5_j4WRPt+KY7P?@+}fF+Av#usHgnkKm1i#2j6>Mm1A9TC8!lrI3*V2zwfq4#Ngj^I>(xLCd?Ukpx1>+d63y!XuIFfS8K@y^F#H@x)o5!t_ocFC3iFEiE3~F*z|S>Yb^p(v7<1yt~4TCo`uGIMVVNM8>k)KWF(UF+;dV{+if;jnt2#lP2tNE;~tzFck>d5x%vwZVymmsA?iY(6~y4^-LJ)^KGH)1<>O&!jEQ$3^{c5fOU3W3G?V^C<Sq028RkLZ=<f!9&5TrK%M|X!?A>rf!q(j#5&JC7q!PvhbBx~0!ukr*G)pEnE>*sh+wJx$=J2zN(%_3@48;+3vgHax1QXHSB%59{DZS2gBgFrBH7AN{y2_PzPsz=P4v37n4Xu$vHwnfQ}*1kkBy6V9C*eN)@@vbgG3)DrPEYY(VKXF86p1HDk?6BPFQ$TrHc);;*(6gH00+Be7?LF5jpR0-Oxm|HF@f_wqx9#6FERkDAnRA2?GM9+zJ38m{-5_w!3gOkZ)g7$&4FK-dIv6YNZ`=DRj)C93%{mRlCe}4BF`$9go4am8j5Nd@XcBWb|w$sb5rYDaA&_qg>xmv{`r4ymMX7k5wr*9UYD?v{PJNJ!13$J~AkO>XKMT@$N0$qbHN2qg%R&+lsR^LOq6aDZ<^~_clrdOf0Qyg)Q{yow8RwmYwLw?e4zKClLzBW38bM4wch?VN|PICq(+%Al8(a7^eR9f8`BN_htadYO*Kk+7W<bXe)xq6)yKQkDJvpf7uM-O+6WD{W}EY?_ezrj7|9ZPnNrl2XzEu;yLS8|6WIwed=*p{{4M{dXr?9Wl0kp3a+PN(zSs5z69qoY(MEh%*Hu>57Hld!WA-iQ0R0@J2VD>FO3!tX&LD+chTpLF`pG+c&^-fw+N!H$FEeXE-^8{2kr|>i$$!gPVhtw<q%0IVV_Cw>+QDqte}H{ON-we66<@d7_$4Q&|u@{jEpc{%AK>zFv(@48qM19y71rB;xrTE-E-!i$@KMl<nlL;#sing=rtvvvWqL-G3OE&E`BXfe?daB;anJT_g9SKq&qm(rP|~KzL`X&O%kC;kyn}hNMyWRwgOhGk-c2jZIUp_oIYk|T@?MBU{?Nz-($VHhs+fv!tW;^5gh|zch(jAt#VK<vosPQWlyUb7;KT|T@91@f9~x&q!z*9htM7J)8kg_tn9b%#^7=h4S;P$G=)UVmkj^toF4ssi}!l#d404LENv3re;;N>L&mHUnk+xR;Z-Zy<)0rnNp1qG-bTTF8kjv_<$fe7fO_~=?YDF#V&H$3abqB8lPAjS%qau|vjcFfeL*~;oE67s-E?cy=v_*k$>uB=2)H1tzEh{(j%RxMvE@gR<VG}hVMj$!+n78RE?GT_z*j7%!1|vF3{_CW;X!Fnuvt9!sa(K(A0cYel-6FeDO?6sTdw8-waMF)0oVX!r)Y=-nN}ReieS~BP~DedItag;7%6!xjA;5cffW-NPZy^-z|T&(jniF%+r$WxB@;+Rx_br%eI8)E_Ruc5=~;n-*SjO}CMpcok~G-1m_+Wlbmn<p_h|4@+<+n1{&szF>C)M08Mep3{dJ)FVLyHcO!bRG%u495VDAK+@lXUESJyECho;0-mR(~u%nUkkb@SVgjWtiEu4710aA+k9gvIJqaK;(^)_+n(&j1qDZ}hMyn`v<v#YI|!g5E{#lT?}HPXwsIsob!07G}uvx^x`#x0HR5>i!}W>8Z67YwAJVEG`yUd&!`r@C2<S=;ig#9GjY!imHQD_9@GA%R&kS1`3H4EA(#ypU+!RlxP+i)H;4`C(zjk*pAQ;8}xg(Qx~8lqPkcaPuR3#av{+U)n!t)_AL7O!BsBQp7<&Pf_@Ou(V^?VVw|Fck!2=jkQ#KU&BPQ1p(nTF@#Zl~Oom7a#6o@SszouIUbjmyerl%uqaz9gBza*nJ^iS*Ewc_v<Xwi5jzwfG@`#599wLuz=l27X=P|+a=s?j8j3zkeDM!iBi&dRvU?@>kRq>cz6_9q+{2&?0IhL|K0LX7_9WO9y`?Lt8Zm7y#p=6id8!%f#J1pYKNT8wz3)k5_agL~Fx1d`9q*T=ag{ul_x>V-`WBu2^G2mB(3wf)zX1^eqOK`E3!S$Kh{zIF>ejsW!o_}Q%W=sHjA0Nz#YZYON%Lf?k`V>OXo^qEL7<}2N)*+>OqSs#ZO(2$pj+KaZAS2Aa({*eY*L0vpa0M`QEYK6SWZ+ZJsd00z1mS$YK6bhmkcw6qc>6ngiZ}h$mJECchIG9;8(y@Bx~L+=AY6lp@ODsCXs1y!!GDFwTY8&h=1L0jkw-~~aE*r-vdW=X_=dGvGTO{n4Hmj`qr=T5lFbc?nOenYH~}6NJt<!gC{|JV+c50;deAfTX_OPPfQ^=!|LWX=1M*{l=2RcZpd7ANZ~9%#`<xO5n&l9KwT=%ZGr%WbvzfOti>$Au!CbJfve%ap@5>DB-%*YTTGSUSgUX!UzNV3OR`ukc^pZ@-FdiSb)GeEI<1lTqbg^Ecq1T(P!SuCCmTV=gFS1$yD`zIoOd1=_R1DsoWk7H^uvV59E;~b+M&9fK8OUcVRU+wYqA}`8aHN5Lx2{0F<CpsJfFzBCjEhx|c-9**V)Y5)VnG-X(%1Cc=2{kHM?0bI1Wue?h_0;Wh?LuN=lIEc;uAWwXm}i8C4D+4QmFkSb8S^F5^fv3&ze>xFs)KR3jhA!JINsB*jdgv#uXWO7kZ%*>fq(@FyRHv50CZ5EyAgF?BkrK<X-H7FHZUw>SajiGv)9BVOn##GXX<ji4(Bp%SGsNU=hr}0{#D2L-;J?rji3m5EhUuQJ;<Q+lk@wl^ZPWo^fSe0e~5Q$0;aB=S2O1(%ppQUKBc$1-Y%it{r1NZ5vYJ6?P=Jq?Ly+)PiMyy$Si4Ing?za~%e9s$L$rALJ2w&cH!%G6!I6J3|!UMKUF%8N~m^9a1~3bzpl#b3s(56*@K?l4Me^7d*&psMCS+tL;4Hzuuj_dPPkg8!nYE6GhOtg*`qjDmFa(<3a>r?a~qh<uLWjL~L{=8-I(Qgar%{G<^knWDZ4FMwkFOZ3QJ4f5N_lMu<~`G|a*xDIny$!WK!nUsI}WjL7e@r0IQ6<ryI1PJ?t%f>JIpYF(<)et(F7zDpA__5%3tz^(cen_>zY<FMlFRdH@dJYHV>Q{a`CPjHT~P8G_YXaS1FQVSZvxTTeiX=-VhCx$aU7Ll6Nbk%vZA=q~4^?zd+s(X(IMO4ltY#M8j{-g=p3{^OC@nFyh6tHr_={@lLYiXBWgKf3Jkrwnie+hA|0^@_Na2)hB|B(>ls4OZUw^%!F1U9&m$Nof24Fw|Uh7>9*s8X63&^F`I!A#GNcjf)7&^fG;$M-hP<*8g08dha$T1A8!h;buTbIjPn&#bHpx*kBd0uVkdjJv3Vl`_^dN;8QBNT%{&dm|>`qtTdgLH86brdf&1_P_l<J5{8byh-57KFT<40%IqfhpD7nsheD~Rkz=LY4ChQuJ|`B<0YC7Y(Wj&uk_tSiuSnR;^1A%D&zRy8tzVGceji`IWC}QDqFU8;mNUY<p+RtXR46aUioUAi_GzhO$GKaX>c||+M?$l_>26G>bg^}HPv96E0-<|S<FzQSb!rj{-elgN!&y4M$yq8rj9+EHp{G{2?4_hhUP0CCI}1sOg=PF-W#lI@8kQmLJI`K`MAR}U}I>8PoBtdTutFm`yMZ$gQ`tqb_8|X?y6T<<@@1n0j2z?@rKNpqMZ1W-l470#U0qG?T+I9>N++bZ@4->+=+c2l{ILF6|aJQn~W56*YFVaA{*fym}2gGO=lwR;6*XKB}P*}nZRJLCy=gf^iWu$A#Hj|&}tPI91atSvV&xn%!;EhxeaPmcLt#?VK&`A^LNBbSQ!pE)^P2JfbE@_feT3Q>~1e@gm_3g0O#rP9)qT|+9JaBcf^^7Cvb7&|8yK|hHXg!TqPnb+LgOlqul2;3(6Gzj7y6_?OcgAX_rFAA-3I<3L`EHI143b6+jzQVIu0=Dh13WG~T$XL$D&tsWf@1ka<=Aa}frPCm9b2&T&WJx<1#7wKB6h@~i8P!R9ZmKZDu)Xm)dxs4+S0#%JD-dZ&h~ZGKrNIsi+qV9d1yO)K=~-r@|faVJ($Ob|k)K@9#9JoCuD3T_IOhHR2&QfQMsA0OwIR@mus3z(~6kIgU|Dr^C!D=yK4u{l(WV$2&JHW|^N!_&qvR>67xh+Wdu)v`D^%h=(>Sy{fQxXp<~d=WxcB!II_(2x}a+BT6QW9%zJAC8a{VqqDS0#DwZRm;Q7yiun~xv^B8q>1y)gf`g%*&VYUuh?hVoUSlIMwYPsB(>3YqM(P}sh`fHA`Sm$xCU{b#lR&JklD#_y_}inUfZ4n=Fj!G#zz%f#12yF-r|<u;D$L&t6xO$CXu)&_5a?P&L4)#S_D_k<ty)Fw)yWc?#7;9svIH$9?wrDU44F${qNn_rUAr|zVEa-`JyBg1Hvo44v^K;|CZg4fMU8l%wWu$KN5IOkBV;xf$FzG$&rZm@c)jx_<hz(tO5iZWnaORXKwqQr{-RD{QZ)66<PUaikFcuh4F=FD4elETRFNd9+iUt|F6~dFutE$pxzJ7(Ed+lKKu8?D8PVT_kee~<DxSXa50*f$$litMd}=iZ|WWvi?3Ukqf+iB8~;yCk?#XU3=|!pj$s#<!oNOK)#*q>uLskP+#2aWl!0QY`bt@RrkQt<0Uw!0H6lgcPrH@WwZ~;(2Q@ocyXC3RGylkp9Q5O`Z5yLvBGMXrkzKUX1zkNM@##h0&a&5Qr|$>-$l}iFYx73ucUkOlQ`p&csgM1gXpqGlhUV(Vh$zGdz<^Q&*WJXqZ;s&DV3>R#$f~j+jn_^2H2d1EPlc#VUm?!73Igt4!1E&SbSb_h?96L>kFUFa{{IQcx#{b8f7oE4Su?9VO4S99IP;~xkXx{7rdLFaf~B`@88>v<Ryn`_NNgX>@4~teSjP6LT2j?1V%=W^ufE8vPknx)ZmrU;$%9Nm-U2f@wpUEm^|SR|81P%uz~$iu43A<$-^zN-X@Myq5K5bR+%LCg@p_!j7#NkRLmcZRSw=k!_k;?QF*ofy)1Df%t9F#u1oqllQ^-(xWwf`t1jZi$p({(L_{XlC3GCOTOM;PChO*wysoTZu7(8P%rWFc0AaGS&uKH<dUz}}S;T2mB*=BgX1`ZEq5?~fgl>Z1d1MLlTn1V)}Zkh;ymwP1V20Zz?S`pd0`5zrmI&(nn3jf1F@EXV&aA_x{4QiLS-p;R4$!!X*$@E>5d5)~ACJrObPrb~Z^kV;ORFJ4)z@(2~9c2ZCE^w3;ykf|S4^3S^#RD)d;ZXIiijHCx>t?7%!paKpL=3rI$!ry>kC=JKdw#cKdevsWM8NBLnILJr)rAzZT7bZofzf^~;CbavnU|u$z2!UC5*J06k3%IXA*l}hQglGvhAT2b$oX5v!<OBSqE+R|jO<30n}wrs!R0&|y7P<qUTzxhKV2gC*o+uRW`5@Juy@~f%oQ1atQ&uI>bhPg{#G^g3z3Q|my^YK^)SmRBuS`B7_?PN<Gfu48Dl9+d)=%9_Be`s>qlk39;+(fMZ6vk-@f&!3;#2%BuFQ&_woJXs0FX<@_XzYusq)VCv{BFpGoG-daSby#PTvyzbjZ+{LwcOh&@(GQ4)}O6bW;QDC89ScRPmGxep2u8X8sJEx-_hBf@UDe@+B~U=GnJJ~Y@I9p3U6OVa?q{XWsd)T$T*?{=3Kx@y2cGdl*KhMKu`(VOj2^ni(zE!wQ9`COOM$ReZ16l0<Pe&GVZE-itlA?#RY^^G$g6`xeCgZU)zAQDO`-9iwlneG_MjIIvF98}-eQ!gOtLi)w$1;!5&b+T?7xJNuP!zeSX&+6338ZXn$B>v@ayGhPCwazi;`S}yAlKxEgQs|oe(789|SY+O(_*Wi~$<}F5#e^7Ok=%vXLIuI6i3cAxO&5b?$Qq1()`*CIKw1=5Td2})S0JPr-}fs|Lot6{-0328-ydkGPY<*ad`)9&GeU<61BN}t*Teyv-w6>~^mUmOs=bQK6s6RQa`mIHn!jcFy~6`x0@Dm~%@O$7<^^~|7Bpx78L}%IKF#CQv=&ppW>&`FGl576qF@EqY`BgTU&a4Mt4iV)zbVzuPdSnj9GV8tacG`uY1S1_z&=jDAGKDHAG(_P?-r6M8R(4N{fq5C(XwK6wNK+E9YYh|+%sY~e*0o;3B|#?qIc|rNT~lR?uOdjV#4@>W~9>^WtxqEwD&sO_EW2PvK)qz3S`<CX%&SnT;^nY+?k5kv{R!SC)W;2c*P`Em1e||>6HFAF<<Nk116WbBA4e;>Yu%KOj1k>d6iE0mRSQ=3YC&aTz8QcMB*VvCn&F+H-27jyJR!~@mQhsqSKdn?D@&&LQWMbnoawZ%`jfyY*f_bmrHse3EZ-Q{W2MjKfmD%PlE?4^?lvQ%yJD7Z6hnUj?!0Dk^+VbZi$4^*ZlY5v&g6W_n6^t#^Y|grz{Sy?bwAZQc}&kS27dW)vHex@rF*viym!3?q=xtFt@o2f6(TWuMeX2y8qk~QE*#R(-;@R#Pi0v#pVaZ_zAUBUOaXhfpmT?J2)9;uX=6GF9D%j50;r?N`$7VUZQm>Z^Z6qGWV)X+0Ni}R8RKM(7!8Dq$7ArO&&+sLY|PlUX(l;5txA)a5hBeY@Fg7ty3|c`w7(hp9g_dH#wj#j;brris%O<aR2%u&%?=T87;||GFOBm-P8Q1Sgy=bOW}Jws(Xpr(Jz7ZRpieKpp~O|#R6{KE;`uEZjf~dQBF`Y9*+DyO$Eqqs2kVq-TO52Io8cAQ^x|*l=isZ%ml3M&SpUAku5_7+5jV?t|*V@dv;X`NM^(%ftKXbIaA@(51vEdIpCJvPh))PMkXSGK0x*kALw;I8V_#5Il1e76m^&On7?0<yr|L$4zz+C=CLB)M}ScnkFflxHCTFK`{wud|1=Qk^e1l7n~Ig0Ibes3<f=!TyqS{?7#=?ECTC8re}qwWvZ$H!&xY45EzB2Z@Zqv(L%i#6dHMoL#{lxR`wn1`*|@VX8-OPy)NtVr@)8tyYt|v9!Q4AAgeCpL(+Nd8`&gGXgv`%2`c(fXm<2v(ckN=6JnFasJ$F-z&UgXcSu;N8(Bsj~IJ&yWu}r^qt&$MdweSI3QtIU;nZ_>g!!H-)Xyh2$XCK$Kv7t>@P<{ti_pwr27Yt@rS?g+|+5k_$!Rr|_+(~-C*i}Y>I`b8<TrY50^>vwN#FX+RR2dr)d+Dfw2`vrhZWpAD9e(rWN-EVP^S5vbFYGbibi!J%u=BH+Houv@i1W_{=cLioS~2%Nmsl(@Jf=7B$VcUrUgx5-6tbd?X}&0(dk#<K{U)-fFU}zba?d(rZe;@6NRnJ4vTYWnS9`(#{7<Je!K5La|3pb$u<eqBM^oauk6X`ZExM{O#teSKAm1zum9^YPyq_jgJF0Xk+Y%dcmPL#r-VI7F=NTsv?$o{7z_|3+#7RVg{qM7Jt@a8cMVH-Rj*Mit8=@2xiHUlrb2B#UyT~rmavT-kkaN6Y>Son`FhW2@a%RDvf{-79<qon8_7b)zGD-~lpS8<_FvO?JaVC|C97&T4JRlj7fWWv)7t%W4z@pZ%wlNP=hZ5YI=F2)nkfqU9TrBq@Xb*mMXAy?xmHaNZu{S<FBB^Pa@l$w4B^319OXHok78GwKWYe2kMU7)j*MHH~$b{qC$UP7II<FQVryXK*6^2$s*cFPNIPfTB=!ZzNHbe1=TYUsf0CgyhT0!z~Ja9X|{wn2P=qXBODZO#Wtmi;2CqbX1tD@Hk5SRW=1HKl%8b`xtHie$Q(_dGH@(OdCTLN%}KS~WMycCPZ&+zZ$AI=aXJ7B797C@TR$y?JCFfvQ;A^5PIL-Fk&t6w7iE8h<);x2O5Rhjy)7^NiezNRu(lp26aoNY2ND9T}EYWBMYV6na6!<|c~bCp*j5bQGaDas?IJUaz+s)LQ9tDC|OLWk|grr?C$tI2g%K%6^r-^v1)_f3J=6+0OkW%zQufBLktN8kJbuQ73VePRlT-*dWMMYyJr9#}r~ZBKYFHhqYOEy?}X;tL=-`CjeP?(r0u1+DrHSISQZaNKeLr``lN+Ik}JGB=q;%KlG9(6`IfrDYSAu`iz|tzH}YY1VrE+DtF6@XcKk0|Q6`y_h($BTaRU`ij63uIN!UMK-CoYvOJwP{K~Axp%H93kScfjY_KDlzw^~AqiNZVd&}5g<q%l%9miZ&4KPa8XyY7L0ywuD@Cx`{S)RyUwcw;p^m}r!6OaH{<eEsz*t7^;#=aBSZzxhX`a}bZ-&=9X;A+nmtoDkV9Z@sc&B;spI}9c%sQ*jPw<00UbaZsKcDw2k>)^qzD!>#sA{d!qwzsQlDqs8S^)>wm&Ala&~V`BNZ(OW8iGzDml<&_!g%D9^3gnzSk${~J4BA@Am5C$T1-_mtpU_%hQw~~1~{L`4sWhgeADRHdJwr>1VFJ$8AFL1j(C}`GK43M@nqY=iUqdOId{94dQBO*qvf?`8cF}FYmV<Yb23BS6);%oGmq*ipA>zd?U0kxH)skZWMCC?S!ltA4!9UCF#A^=F<aQdD=RJ+dtQN0MNwdNULgSRxASr|1+U(8N~VwKy+^YfXxx7U7OIHoU&dWoMQ0}Gc0>Ijn-y-aBz=BfNlKIS&QXA?9MvbY7AB6jh-V#(%%;`Z@Oatl`h8=kAoDSTsAdvNd=xkhWZ1;rUc1UG*F#a!?$ofVL~(T%hlF+3m-m6n!T5KIsP16zcS-}in8L)+KC$3oN$!X^1gpH-w~G~XMwSf5R#~|QHQ!fc4@jW)-d#;+XXeVn)V?8Ybx=I1K4(mpX0Mj$H7#=KP1iS|>X1iaH&+_#xmElS=yz^zmXfjE8PGrt$zIz;Sc*f|i57DQu*hvV65^=_xpy9>{urA%SFHwK;*t?wyE<sqyQf-;v!Bs?-q9XK7Z`11By}I(oH`<4J3-H`dCdZWv%2g}Tw(y5qFT#q5Z}^ef|w16S^RDJ|G}b+pfeIYqhnWJkQ!~{g_=ZUc9p(F+ST5lba$r}FJq)AuMT_Pm?&-B%POO$QturNf-t&;z^Sj=`iKz70XaAQT0vjG87S8SNG?SX7FMA$sy3IeaymHoN^(eqh`Eqn+mC2`N}eFCwOxwb;)@YsO<LK!E*w0qYN*9?s2i_;qg9{wqQ?56B~&K@{(BSv6dd2who2oe{STIa)H=lH_z@AlvR>)IN-YdJFk#SIGyP_2q5X6=01oS}3dYA)E&4oB?>BI6is4W3tP^5?b&Xg*a|*qq&haq0>bKiep(gSA$}P6z23jb^%`qU`7lupOjJmy07WahK#MD{W^mLaeYc%`4BRgn>yWMJI;@_Ff{8nuApntpbbz~hX?R}OU(l;4^><KY0sU=J;>WNcJ@5Y?P?z9(IzGL&YH0!t#Bq)=s5qQp9=gB`-7j6{K|L%*eSTmiep+wOoJG790)mekG=G=JUXwzFWeat^hC908gd?9*zGlg=H@Q@XGW}zs6dKP!Hg9&l*V0=|j?HCDI52+$;1_cnBAZHHZDMTgy-pjMu+w>74n#TtcNvR1S?*(bZd>1g{l2-XjEN2>wiAM7p)}pW>gX+WJ%MPg#=j3LCCF2=-BZsu}ZYwsA4vk_8b`Z$A!d;_qrL*WhB1BK=fzd}XCHD6vzCxNkYkk?gmKU5?5PnUF`dRSRL#W5VEun_K8W?Vl5gc~+;(cP}XpmPlHuJ9Is&3xTe0eGSXv%Me_@ZT~ZbN6u+T9p!T#S1F+_udzlRtimRryk*F1DI6H&8y6t1U8pbsEW7&O-(Ou$?TIl;y|1D9DE*uIN0!IYv{_SMcgRZVdf=8BMzKwA+?p+I1tSKR5jAqsdufeOZB4Dk8!JLD=c@LOU8v)9=VAafTbk9Erk8NKo^zLhb&1GH1t>U&;EG%NioqNCxQGUV!r|(PC820;t>vhrnNJZJ2b6K&*WYejeHicX>!VNU7HU9nJ2FtSBM68>wL$TJ0uVnsmF1HL%WJ*dDN$sB&4FtZyOb(K41QNuRrh<laS(730U<^5L0hWRoF|mhk@%$WO;1SkE3eLzI4yvfx)DHb@<cYQyzcpgOo(pe~~=IR^3CzBB{tEceeVCv9I+oQ@}R73HH*L5_>xDck<}UL;gHt?10~lbeCJ^%?U??MFDlj7mtmS@QdrF46e9Qgo$c_1@^?N{|tex%w}k&kf{D*mw(eQS-JLQC}ov<LtbeB?&1zFph^AsMDY3M*P~Z?5+sLXd1TGi!kC_tseJ)uBM@<V}JZ;&pBUZ1iqJhFXN=dAg8yb=9x6jg8R3|1n@v_rE%Gk@eiB^nMqM8sJ#Lif=BOn3_G^`b5K2U13_s75k140oB{#-m>byr2dkPRM`oBrOSfUfN)cyw)Avr7IlOiJXy8K^D2-;Z3ziRITZ}*Bv;R~&TK()A(KT@-hm!<(`Q*(I?UT%A+HTwnhO$9pMF`wn?Ik(}uZ}gA@67_B4+-jp0vsb`9(|9W^c78DSCxQEf%C?&gq2-*YIzgze8q@U+(xhf+&J230|cCeejQBO6l^rPkOya?hEuIrOf&W0RH(Z=gWi2H=xv(S+H!F~Gx2FX(l3UfGtIn;+&h}-uB@u?-=jR=VH)4fBmpSOi$lErKrH6l>tlm#{Y5t(TgKI3QuV)_ReNr9g~@_B0_t_+Gd5}+QGy$QaJ8U^iJ*EE3Hs{{?5*ve{m;gu^Uq!svddcL^G4r=+z4ghIJr05c%G6d(hU{BDqrd{L;T{9@FJso`9EF6zuw}_X*_T56c@8Je%;>8)^lP$Zv`Y~2JN2j=+JE?Trm}Y;-<w~{kXuy<Zfj*CMgVhl#qb8`BM4$VBzmY_s>1@8uClWR2El%M5^U;Xv|<XmDniARaPECmcs60O&{VoX!My1w5o73bJo~tCeVU@Zash96|yuym+46bY(nwL4%<o72{ES3HC=^(cG<2@Z7A##+dCcA@cOpXgZAeu*Dkko3nm+vLr>E<y0QQj90IufDk!8)eWcXHafE0&1-s0-69Fcad8TN*A>O8p_U8hQKsZX>7v<JWT+htDd}y%*W~ZawfJG_;#t(ETQ4N;3U+?)&+$S9UQ20=gyEC-jA%n2?w^@e!{XB#2A>kcz@Hn4G#PDk!-|AyUplN~+<$8ZksRCxs?q(Bt!*k}XLSv9<B4{dmQ6(v1l`zC~ho<f!jPW#&NPxLrbNMn~*oKt*#-NW7g<aA}ej?_d9G*9*vPL>19eqAwj|lPRzdUtjyFMa%{5(J9;UUaMtMZ0cgEH02<X3Q^%Kq3U%*5%q19vV8w-9e-De?6SVWUW>7nCqm{*DJ3X2m$Qj{t$u$s(qgwCB@cGrY0;z0|61NxhHJEgQ;EXYr+Q_*RrVs^ZKll?{3$$Gl=nI4OOV&~Tj0sd!zt*6D0y$TD{R+<++pia0t`_6_b>`0oEOt|yA^dv3}n6$I8RftQ@rPzEN8m#6(bYoR-dTbiq1nlEXLy8T>bVtfoXKB)5l^?Vlo;Ox2NoIP~aKoQZHpeu}E79%)mFG}3{k_{J|cUf+;Zx0aGoX8u0zs`!Tv>}C;BOY-#W}K}2i{L_~**lcdcoOVbAqz$1y)yW`FE2~c65n7qE1%M%H$rzjU+0gC@2}{dxol0XdDwID62cAX)vd3g?p%#oo%6!L*WhMKb+vA_A;CFkQ8CnLKDxg~u)HqPxd;L7OEKo6nU+D+fl!IgrZ!171#fDtbXT+QichlB+|nmBg}I7hGDAXRi-G+h`<ppemDY2DNjWw0311v*4CJACHI!1;^w^729m~sp_(LFTm-3*kVAaUP5?tPBOcGW7p7)7%|B0tr2eq=pi#V-^5YxGZuySx#*L^$N5DbDS-!|;9CnU&KcZCqcSE7jlZ|tOn0H<($^B7T})IK|S{q_bh84J5=J5Y)F=KD!apW9E~@?+to3wP>K-#~y@P9n<@nH?G>n5mV)04om)x}t#oc3g}SDL)Q{ido#Ewquw9H&XtNhI5$Li0%?Rp6k=sysHKfbTI1^><Ktg5MbCxLHD$2-XF6N2y<-s{>q5_zIfX`Nd?oOf{eBwr&$h1U-MQuShDIeMSs61&JX}0QxdUk<ARcyvxQ0Xn+B(Z1VU(5o-I9sKc}WxAJlZ}Id`}ug<pPGYj{<56D*!DF$w`Xa05#2+({a|jsQJLU?w=&f3*XS{%U3#5l3_D-P8Wm9Z_L(J8-+$Ial3q>|Yt6FOZC+1GU)9&{ODgTu5I8YD=jO!mhELK+3G%W<I}js_Cdr9^!*h&e5H7%_;^bNuR62AOKPbxmXqb(>7-EJK&&;1a-!!tpGn|<ArOFUPLKgimJz;my<D_{Zn}iU~c-;bfk<2-$9M^pQ9WL)bbp<NSG2^m#fz2BDxq|#+`q@#g)Xv(xY-t^1+)LCwpJ&Dy5|NcuZkh-}rC_?hS}Y988abuTcNF41-Sb1H}bofz!E=+I_2FQ!`5?3$|(~+qTSlEv#lHBr5^M$3<@OD;8Oh+tJrFJZ<6C!#jAI#ot&fC!uN7`PyuG!{mWhLy5g74m^-8;Scx&9|AIGF*wFTXR`%;JHwvHdylXB+AWvma9PfOc?FK2?{)a;eg^@GjjTK;=U+3JZ`Bh_u%1}6mFD7I5xmBuys!>E5suR<Y;}U6vqG+x6-<K2C}S7HwOG2a2X0+V^6N)33tL1`gkcx~%&?%O-JZXS1Kv-L0~+WFMBv0OX<=n5&&bO;T^<FIYzE#d{0WhgMOeu*<w)3lz5`5eS?CpnpXLY->`F%8^+-%-qJ-1qRN1PSiB?o;qE}R64h@!BNBA6jwVX1oN0nsP^Yy1RmrwSebpxm{gw9PbO25bNjh2Mfo=Fe<MHo9SoC?D+(7lANnNl)Er(X>bXd$%^681{_#l(v^>!pVFAYcl!H29Aj8AoBluNU8}fKOh2V-tg;WQdS`oN;rhhU+Nwac3(XnGspMm!kYZtxD6q%GZa$tJc~nusMY+Jc|EOA|PS!^nv{&DwaNbLbQ(pE(F4eUI<RcMMSQ|CBOoZoIfd=HD$MNL7HL!CFOnL0!}7S4VG0vt)&L(pAua`P2r^;{00mp*_KIRVfC+QkfztVvGyttreccz*6QyJo@$L)rfpyF`d0twBBmp6l%_<<U71<N{k@(bei2n5>>|uo%W6K+Kh;$0dQx&n7)kT_lFB}y{tmz9Y1<ooMWse%lX?Zo<1UntQAFn~<)2OBJwF<k!iZE{fHh@dzZZ#%S6}JI8B}B(#S0M-;FK84xATo<0;Yu@cEqC{*&&2d_8GQ49xx`ka=U2U9c!xbs{Q@@2k3DLkGnKFEmHUF7@v7&!<l5pRF2$~_j|bCBsAk<4pU(u?w|VADDX08F+kwI5*h1UpVBiwbz?nM){-nRQIn*HfEiv<yiawxB&=fP%&sxZ)CMcRC@STV01|!}Lpr&xSB5lpfo`KY#Kc-k2|cOPt^}SquA_jL7*F1)tbH2y6gK;?38Mlj3>GhI-}tHQIvhMC*<O_NXhx7B=A(j*CM$WT(o-JdLF(<!ga0Bwk0H=V5lazN(K62q!BE>sq&O9M&{XPhHwrGKntyQSLo|-3*FUE|79y(j&!nh%#(G7#yefvq6-&Z2J=ty%aN%bOs>nAbQAPnil9zx`?Rd!=@9e=B0PdW9p%3Rfe_nztzTIv86S8lla@I3YLZ0xc6E&01TA2Fc>6aZmQ{w!blP(9zD<ZdwcGU?!v)e^%H>1mCRs$SN_Y;7I;-Y3;Sl78kE}pd~556gX7XOq@&E!7aK{Aw7jwKTXxLnzdev~DhMkv&A6aaKn+`eR)f=nsA{!e*`#V8~=%kvJFF`t3?$0%4c^JgK{Fg!8dJ^t+k)o}ANFZHuKsPwdUP{uio^4hsMm3A)vB?9#2PLamDJfIC<CnHmxo0l9gty>TFa12%6UQxPR7^Z86@NBe>fpJ}ax-@RsSGM{8sr1$3CedOh8eM+-mlH$Td?qaBbNq|Q;yyw8zsIT%6L4ai(>u8-ATr4TLqy~u1pl84^`#kj?f3QfULl`osu6Y9GRxObOirmovKFz3Fo+D5A8M9V&kAkgOlvCChDgB{gnbj-v~0p}8-V8p_A_vg{AjTJGV`36_G3PBOLFR9mPDZ`R`YEMn47U`=s<$_2Hp=;I;q2u&MeEoBS>mq7tr)6yMk<TPl}ShrLM)XcEaou3%vlelFtuYh@TMC$vi<&ETv5~7;MI7vyJ`8EBd83iug__`)_!+HG~O2dxroIrGGfN0}X41Y=YFcrGc?^B5tDCMpT0DDhrTcRad*&&Wk|+a;EcFyvkEU$J8Ww-ttpz_1@nSd?c9fb^?H*uv?qUp|W6WM?AOe@`iX0p<7061)Tusg8(kWps8>7524+HVcY%oWDMINgi7i?3*C>>oC6WqwO?y^4j&qcWF)@kwIu8IIV>LW_GZL=kwwZ{uC%pC*=`Wj#5jx^5}^ecC^}r)ZeIZg3bdUqp7W!LH|yL}yDUDD01`JY_Zc5J2_0{YqtU8OTYAY#gAC{eH(;(-{cv5G-0xkhnG=lvtr24jsL~cTolhX;dHn)uEMWHrFP(qow=&eZS0HPr`6;s96VD^%u=@Eh@8QAi_z+9|T*kppM5ZVJC0}}XDnhJb8;{w5)Z($Av+eU`3=NW7)Q{}f9fc*L#rj;0oYB4yL8dAEcG}5Yo5XGz02fWctUhTR*#IKbeaJhirQ^S)Rt1XYdtyYU=rnUgJ=Gd*wS~X%+GJ&IOI`lje}S*~y$z(BW)U^Wnk2Vo`qLVWg1b?$Rn5RHic@TaqO<U01S+joL19HhxPehmL051G)z=Gt2Aui()2T3}{1qZyo)jTFIRcBr=7XS{0n8fByxXG}DUGhTxDf(=fr<*m6G+jEq;KGeQn%$S?Z?LSZ0h219rVRY7Ny?!Kym?dsO`~w*;HR1gmZ>XVN4BMXP+h3ggJ_4nACN^F(L#Eho{Nur0gd%Z^XTKK8&!YuKdT%L$96ZP~Y92V`O(Z!HtmJj0dX)HWHaU4Pxj>(4e46W>fT!H(u5-8_^7E3x{m5jLfx{MPA_kRRzL!73PwLHTN2mY69Fcl+L$j-<l!;m%EQ_SNeh{KH95TqhKxzz;i^O-d_51%HrR#Zu&nMa`gJ^dxv~(cPGn%Jf2SrgwcX4R7OH+>S@o}oaS0x+Rb}RnCz@Wd0o|i(eDtAgi!a-ZHn)3-rp<=Kyt>=`(RSNX!0FYwxHaE5;bIRc)a*dnQ5R1!uNYbST*QW^QXROx{djpxDfH}j~!B84X*a7zBC3biJpb(5tZM#;cv+ky+>}NJE)H7<N6zwjg<%MwP8Wo^zQID&4{Kz;71wy*LfrJE+BI&;jXQyf6rMNVxEPeL7Wk7CyKx_xMPij8Cyxol>jDN(CIg40JM)1$8W(zr)*ecj!fzjQQSt?D%5n+ErRR6Y8CY-_A#a#N(Y^Q7N_|9(5M3Zt4KJal$w?~vW4I`>TnGDi8a(XzxhyJqrBH=WxSEj4Gs*n`f9EFmIlnnj$3)ITPzH_dq}pcQ-cE>nEzapZ1_Ek-Qpo&Z#!{+ttp)>B<Umw+XGg4CDVU>D;lY+hHI@SvPa$G=w_{xX~ZRoYh<S%O4GAChC8Mf>A)9>yESjU*GA|kbt42KoD4X>_d+jmYxh;i^uk#LnSgT@t16ftlAobZ*XL|CO1Z#6Z@P-^EvYc1(WBS%=&(7Dh*@&H)dwu=LBW3jg83O)%&Q=>x5F0qDp!B?NO4_OPTI^Ykz!88Y{9!Vqe)Ys%nx;C5>yMTG5q~uY};FBqo(NT`D{h%>Bcs=v^dk9_Jm0O)<l1%ZI;kogDWh8m05XX!4SF(ybAomgtO5nC0&fh%m9*!t~0_p@3_DGJwiWY2R$|y@3~YdrQxJE9`hnSo|KkMD`%4kei0qL!3SKll444@o1IeW3A9~sgm5y@Y6LP>Ro)@BMUC{&j?V#s*9J%6{o(EfsuNg&+@8geaj>uAt8IIMFMjNU{7#B4Ezn;{z;kiR6>VqRKI=kj#mW6Gh64q3H9oN(YS%mkD%0&GDwLu)bFEjp@)tmciqGR|-H+laJG3&1TV(V{<M)A`(!iAB$FFXB*Yv`b=p}E`(aS%gKe?%K{g#p<Z+6Ck!;YLV(|X{clVa}+5b=frUtx<wb0L+QR!_iHIdsEaQj0mPgvgxBwL2ymZtV(_F{NZa@LF7~_cxVE!SJUoD^U{2taKaX)JGh&wqef|IR6`F8Mi{}E(fdy-Eg4(q?}lL>6nD(r#8&y;5MYM65<(h69;bbjR+W(n&D$?D*p)s1l&wTQ-!e)*i`q@a%?OjyQC6f6$h9!>9(`8R~xL6#3!?#q%T;fYi?d(KVoj4W&;-V1kexQaG>pii*J|rKXHM{$3|Y2KAo_2VfrM-b&!A#jtt|WYa0@H>NnOwRHRNX5>dBd94!%pA@cWQcX$gnb=9HP#7hdatDqJ23}&<YPDR2m3k4zAHb>B<=?ew2v3dee?DpBGLj(X(RR50zBKWajB=M90MMWj^QrtnczE6W+Y8smLFUcbTWB5VsVX}Mo#>-kV#QQTBfURJg!(8A0+t|(kQ1r{Wd3nEkO0hR>QYj_Kxe^Oph6c#BQS-1*x0ken&#bM^v5P%Ttp&Phu~ux4y{`Yua~Gd1zBI<%XqNlE!C+~MUZLtxh~!AEb!5f9#&l(>;9drgi(K$5O^n?f`Rp?@U>z3;sW)q(iB@p4hnM(Q`sN&Rb0l7hFeMoAQ+Kw9K+B8dYy5Oi%E}stC~YT=kH|5#F)$daQJ{%uH-6#B?m3iA*7F_8m?HGMPj85{;hnG^T6AiZ>+&rHp<c+OelaK8l7z7llCYM?Kr(paeIg}v?pM)?xCGq?V?RPKd@3B(1}mkXqYEK?l)CXbR%1h{u&%)xF?rK@S>3w~A637$J$D0&?@0kMEJKy7*eFPTwuSX9`QWX;XJLR4AbIE}^2=^R;zoL2bMZ0dp`<xj^EsGi{@qPcQTj0hS0p{~?GeR~{su-^&+f|hyNwH1+G|3f-0kd78kW1ndKu@-5{mb*BeLl16lWpYuU*Zb!2@$}nwq9o-3MBiTy%1zvqP^FFkTP$!No=T8`JM|of{NP4V6~2H@H=^Y0I9jLxe{dW@6qHv<vpj#_7v*#NrH?Q_<j3V+Il5l7z$wsGA*Ju3M%X?HpdW>90<Cws@q>OtFy;u9$eB4XaT8`NGy^{Swx;bsa*sD(isYDJjLE(zrMWjR-U3XQ=-Yfiw=(9f#DO!x^`D<2yE!$*~uiUu62ND8beSTRLsIT(6Nd+X?jHn@omJyG;Mi@m*V30uyHOTZAVMm#0s5qX^jKD1E(VOdTk16JyxE{`1=CkK3?a%0Ytv4J>ChsvVF;I~TxKW?`2z@f!nAuX2uMM?n1H;-^CUmHHD~Y+hSsa~~0df-KZNv(*IoWY`9nY;Aq*V*+otb08E4<Y$*w0?cuAzP{Zk!zl`9i1lNYN#U^Ih)9h@Muv4un)_|ZY4L!mxagb3)+UDfIs1^?Bw&teEVBL+0N`i*uwOoFhL>Lqco{J10$fnM-iOM`>=Y}}3uZY~ZbH`*Ml@1?WsKMjl6~3Y)Sld-R7V|GOgtukb_=x7NMl1&cU}FjBk9PZtq=V!H#DV^K&sQRE<9YpJWy4wV_4k=vCVS;KP=aLss=R|`p+%lm#BjHLOep2fDYD!dNX*{r4(DF$>S&}v%mfd|9=%F09Wi?S0xXVkSoEGIT1jEIca7Lv>w!PEH^W&8;<L&lj;D_n)h8~=#^|3c&LuR>}C(oS}_lyhfVQ<zS#;e``Nr6DF+GlQn56O)ovqXL#G#HodnO{4_-T2g7Q{YA}Jb*Mh*<}1uQ$p+Aq`jjV$rkE-QfdD=a_mZ&x~l2LBZG*?s~@maBCVtg2_q&Vjes3k$wa^<#|sWFMy5$=FI!`BU$x>?F@b0$kqd9OKe8%!p=!o2K_}R+>$mX<xc5o;L1;&nw*iLcE=2i#^B_za?*W`rQ-{;|w>_&#7muk0y{o2LfK>pBYF>a?03Bbm_a;v<cR|!NUl6shXu4hi|dX%&o}@q&F!LWN4In{*x!=<>QdzQR)&fBE4J#kp#ti&B4E0#+x>0p}YMil%2M&PRK{YRsqASIMSymcFm#*0IFA^>YU3U4k;Q!bA-f~ZbB%*W``l3c?i*5qx{wTs&<H+heBSJncRm~N|1vHKCiX5ZDlO~80F?mMe{QSB~5>iH1(C$)~G+fdQWJ$-A?+=6Zz>ml>w;~GP+1LfmJpHcoeB^*?e)awdoKI>j=tlUY14!9&)w#SKu7cY<_BYlM9A&s}?8P{Y;o3d-A!+83)6%nGlj%fGoP2KxK~DLafChH-T@eei+Afih@K;=!qs~Ro`e*mD9ee(=atEz=7Y~0Z<(<FYpu9r3sZet3WuskkjXJ8qyp4*v}JeC6+ZzOgo|2$0S`w`Hd{3vdx83C=D2pg>47|6x8L$V<P08(MszQiZ=S29|8^r5la`-eE!UK=e2i>TP*>vE~F3?;YUtx__caAVnHJF+eB5cxQVh|O7vJEor_*UVl=d8FBOw8C#-&BRbfLC2TeRJupMBZk9m)!ZuLb2S>n%G0dIFlQxjX@tVlTB>%{WHxq1boeO)LJ$N1fO9JZqM9ipg|aIHP(7W%Z1Xsxjyey_X*QS<_4+gO>B0E2uj??^WWv=_4GyQ3zg*(MgX(Ve}~GGa@Ly<=92FJiclgC;m+B&r5zj3wb!`k2!B+M8w=35a4>KIs^FRI`(VwBnX(@OgC-2bZ_}2pF^i1ih2sSmFQRgI?Kg$4_bNI2wy2M@a(N5GVA{ReR7=Z!z^GD;*?|wE9qDFas$=Ud8fb8r6mxFsL}-9stBMz1<IBZ=!sWAzBRFA$i)suCGIWh6|LV?>(+19{%eZwM`{zq4cU%?ltFQEF<l7v>E>JDWqo50-HseK>ptQx$X(EnwU+34mE>@Pt%bzi>5DLjbe0GLxK3_wMSEr=3>kaCU|b%5ap#FXEgtVXEEam;1v`~g31MOl`RPygvr2mVtVwKBrX`22^Uy#EdF8kw8Iop{HFp&WNy+&L(#ySvwLFD*GG~pul=lR*VA1W4%&&a=s~8Ml{aY@Z|2YP#2IV+L&=Y1lQqAjZZ!V**4i??2L+j`7PSn#G=z_p8X`Np)Op80JLsR_OstPkAL9WLZW;0A>CZk%DZA#UTyq?c_-)w{O~L}gld+cJG#Sa-eY3hsU7TnvS(xv(k<aE@LAnW{1t?{$myXKeR2h9QLWKi4oIMt2gv)-%#Zy?KKn2&;laFovBr5HhB^LzQ$imm2JUSodu=25WN1vrj(V>-CsrRCS4n=tz=$_UMTY%DK@o>QdDP3rfK^{x#D&#$uH0>;c?5Nz}s<}5j`b6H3s1bZbPuqh}OmTp{xiLBGA<))rlR)%U$3@7`PXhVc`Y|wxq~xz$^1)@hLpOH@xkDJmL59CJ37rb~;U;E{&ROArY4H8&j=A``HQWJwQ&HcUx%X*Q-Q)fJT%6os4kmIH{w;WG5>m7Ds~@Edy>H`P)Z4JbZ$3QH)t+fKAHzAvUB9E22*)~;5}HBOotuePOVREX>Lwwd%7BKXOSjfGAmk3zWsZ-+-!RQyuy%=#*6Zizo%wM>1h1y@IqxG@XeZL5Em;$hYCW||7Hw!4jZj%c%v9VfY8tg9g$7kDT)*m~Y;I6^aPMxX3|>B5qh!_|we<@i2?SRJ>zz<F`Yf!RL}}mBoTlx96P+s@-9t|q${}=8VYRy$_$_@3cV?;TCb1<nis@mY4I$BgP7s9JX<&FlYq|Ax`y5%MzVH%o+PPm&xckz;%)-h{jVEqGgjZd7`gNEd`H%s}$tW&cga4c>C$}IjZA$?>2L6F~G;=)kte}|{chl0F%GaI$cU2*`1%bL_)uzjJE2c!6KdUD^0rg-r2Q;h!b@*pkOEz8PgS$VVitCAT;#t8Y#Zen(y{@!6r5!hxDJz^+Dg!WVwQv-SM(kH!g8b~cTbf~s4YI75PXKKfd_ni?9^UzmoH@LzR@E5!A*%}GXFX_grRJ-(TB?JF4_sRE)vq;aQ^W_e^IVKf4MG6jRgD8dgYZ5PZYg61*!YXWS<6OkR78We=gN=C6S(|z=C_e(51HMBG{X{y<#^DQY+8G>%&h7Qi@SB;<D+?DLUN=N0`@TMJn!Uea*M@yf<>3E-R@hK$;}><f&+67N`oDEMHW?syRcF+U`3`7`8Aex90ZMXpCqyAOYXpn)$xt?Q<!Ra|Bwa;qI4zKjRjn+x~s6WMm?<2FS(YoOgK@JC2OQQAnj}9H$=nY?jIC@-=%~;8L*$yvYgYzNGD&ce3%R-GRq4;9;{Z&<B&<w@XdJI;VVC!?%djoKLffq?_~|xe$iE4>RP>1H-r~QXF!+X9JxgM1Y*mh=%~fXe91jduGG$*`c4fVVYFWE<OA`J2tc)M+TsVLEe#3=B5Frwe*w>~we0fkxJEdjQw;3buAcQkGYBD%cEGvGMoBsfzg{$Z0r26;K}po#DokFg7Y3mpD<$@Bix^y4!uGy%`MzJSSb%;F_;zu_n0{JxDO5JsTZ}T@6Hhs1gecJOFu;o9BKH(@-W3k)R?RRMlGkqYY<UOdodwl|+-J|M*AZ6EI`hE7^Y^RU1348);&8(5Tg&?TZm#*y_jg#p7m-POYe7raoi1f+R^qr)<7_2$J{$|4^=yI!1+RIL92(;bGgIA4Ak}z1&RVI@`UMN_h|YJ<l_cswrG5*91B@=v!Lu;$5l4L34!t<&>6S@xG%TY$g|04xu+{d^rMfZFl%4ZP()p#|#(CiPjP9%FwG5~04S=zB`+@jk>A^_~agZ(?9f3>*%t83XxU`n7p7D^^sl%i1JTAI3N%+%{+;v{+WdwUn5_C4_v7Nbhutk#v_!fvCC4;8a5u5E@O~HarA@V8FKqyLI6|iq3^4g`f;C0VHd@8U9myd1Uc3ID<I>_)FJS=hO6t@;kd(pni75f7wQD!L{5MSuNU!wuin6Nm!X=Uw@c+(SoR!6v^oRQIR1jPCX-8i09g;~Jqync$Jz8Zp2wWWSL&1CYC0kNte1RV!Ns@mrPW4}4k%Vd<j2cwR_m4ekC`UVO4KRFSD9m;hR#L(sJ!^dMk!96rE0Cw!5Kg_6g?WObAsTf}xlrSk|To}z<Z;Kz+FQe`zOw571&t>b8w}&63bDF6jyVe(I+yD^Z;F;&|(xYzes0oLh7sAkKsgDjWX0Eh*dSYlfq7+dAeL~Ma&QxMioLtm2dj$C$T}|ipF_x8PD(iH$zs|tTc`#?)+@kA&0{KTaVfIJ_1uy&^d>8z2M5DOJ&4@bMWpIQ;yo8Goz6D8^-r#J$$^&yyP}mg|DpT~nj!#1H3<8b-Yi3id3aSRRxW%-HiaX!35kYq`ibUSl@;@m_tcF?J%(kcPk}_@NSL@~G-fOyVp1lKKmh3Xe>g_H`LC5sLkHKUNwURD6)Msb<aE_>eD~T09=5L!jLR`Agzx{M=>Q`Cm>E<yva9+BmzArJ(xSYhJC>2an+meSUDimaff97L8L%r+Ch)HHZNomj}w5bF$vxeBreY9c9QA8Q=b=J*bmlDU7le6dQwgTNf2-E$frBdgRM#i1T;#yDfWd?foGsO`ck_5*AFQ$P%j`C$;g5{a`x9+)LSnYwrU3ew%h@4X4VD{?d4t3865DC77$=|N{lQml6(;|Tj_5gelxSL-<siZ(cKSQ-=i}lWGDS3*iZnTbnk$0J7A@7BSxQ3vo<K%xA=+-%dE^yFFHSY-YR12qyc1^2(f8ARUm&spFrkDHFA|+TIL_q$TY^Ze`Uk(=50bv`&?BaDQif1V6MJ8@nZ7ID~2K7DaWC!EXe?YZO5QWHmv3H9EYh6Hz7_G+kRf5GcaSeU^JTt%RL7rkbZ6XQ@0YO5Y>PNcHG`57o&8%aWWu^10ALm02J56XQ+I6K^*C5k%&kPu&mX)$>29AjnwB5}m9th4zfo}@pXXXyYrO<thlYlfsEZjx@PyRL^*2TGVhgVEDaW^*(etTd~t_@k{%Cr(FnYLz59oxV!pL@oshTZYYl7OSGEjBOb6d~e&iHm)w=*d(7mv3e{(<S)Q5eF6hvb?N<F?~+%sAJpp%AM&|jyKi1!4Z-LtaX_J{Q&|VR<}>e^rc^O6fL<Nfp|N5I3_drS^CsAbxpalL5XgE49;&apH-FSx3B9Mzqy4IPlZr?-?k+-C4CBUAS;#tc1^1i46L-9bvi<82Nkt}D!bADkuW#fvAWE((3BX1a#y966Yw?Rbw|_H?h+YXJ1_(52F3|Tp5VFXXOL+0tvO#r_~VcYX8O3JZP0P)G}3n}bG74zuIL~S{lFl&12!{$m#GcpSOXJ1Y6y7I`ZZjCYsX`k{zJ_zP%2095-4q$nFkCI$HL71vdcd;sSI=?V(GLRTp~{*l~YZK=R{e^em+)+m^FCTIH@-LNy|>c7~4SaKd@=xR5;CIrS0pzI-sTcgddG0G>rW+^HgfuG#Im<yNvn(aU)<rjsj}<g9*gniUa8xOv;EqGHDN;*J97rbl)}ca)Rd{$(^ck`Kj-IYDFe|eDUdo2YFGv`MdjyGVrAh$l6`bY2m4Ffr+PQb#E=`SLgQ+P=yhA)nzRF6)27jBde?nIy2byG}HocdI7E!=x7)ysftw5FQOVsX;p@2iw{PmqWXzK!?!h_ni~@VXMXP*=_EWA;Z8T>4Pf82()d?ozM1*XH@Lr|4ZYa-4{#5yb~xkHRC6yFJkR4&C~tcFB+2wb1x@qz#fB><U@erVV(6_Ape<>uDFw|*#FlE#s3MsW<20?kLz_%B&TR2~9bT3a?@Z4U@sz(oS2T@w6nk+_6G#%$fcLCc*(F>)D?&%|mAmRg*1pC&hXX<`za^h@R-?!nu1LI4%S0{)v2V8n!B3lVtS2SfzD1u#gEAD6OLN*Wcc)z$nQ+T}C@xqr%)OP`=_9Bs(}Njv6f$$TG9Gmpa^y>Pw1jS$SMHy1HFKw9MjYZ%ciX5Y4snAgm&4B&(?}>FJU<yBgfmO(#W*#Z6CSLU4*F*hqZVa$r4qd|W*)&5p&?pt#x%A67^}m8ea#F?B^Y1qy{&vk!%r|*jLv*_*B2oEyKc>%v_O26RLR{YJu{>SnGnba;Tn3<#Oo{27?du`!yDTx9u{zU5~I}ZYi-slZ)9Nqa0#OS&S$@|`Gl+=BuldGL?gw;6G}eH2f`(*y)Ns!Vq)pMbH@H*qk*<TN4+EX9r2)z-D458Q)^Ax_}gV<Ylb^t_0&TjOW+>KZfBdg)0PoBNw^tR$#q2V_GBT>76%0Mx1AP40=1Xe>fq1rh6$wYXE~4kXM{k5EzOW7a<+e2OuD`K(yKYJ1(79D7=Khg=fzCYrNTB*<z|k%KvNId-T{dFQ-*J(6uSCX1i1P)C^O?1!{G%SmTHPdIS)y51+h9)9Um7RZZ+Mqf=iimO_TN#$KQa2gmXFn7))CN4+W>Z#bCzJ%O2_%cF!;Bndg<V!TZM>T_yX+-dXoO;c#(37+jM-sriRdL~v_Y?MM=$C5|hG*3A<GZa^8Rli_8b9%YRuWH4UWTTx)7DTpo`Cuxn&>PlRD769e@!&7PHs{w^d9Kie%ImhF|O)W6llTb_aD@z>nrSM6rdNZ8wvK0GK3ek_7B=}ONd|asZ7>r5b=Pd_axtiY>2pS~^D{?XvJw72pUMDw1ke38knKW-5sFdEd^$R2_?3m^Ox%b_uo#xvd?Y`uJlO2{du8Q+vJp)>D69M4_lY)=(bKX0)!X#fjkPH_3N<?%*LWO+Eu+#pWb<sC&c#zpwD;n#sbjh^;!rCq5pcDz3F@4$2)&5XM1SMZtmO@&S&Liz{w<DO8TS$!9G(+`Tu=lqgAW)8LtsaZTk3V3DwbXu)Te3Qv40syJ6#wSR=q^blG7Q@&Sn(Xo9B@@3n?T9E@-cg)jci5~ro!{mc$B&ynYFMwpc`iG;Mwt|pmPJ~fzhQqhLu|s6saz~UahKb1y8#ae0q4&6>;*tEhj1mt(uQtv=&S<A;9Z*Lg!B?6S&-NKc-E{ep7(}<Uxep?)=i=e8l@eo7-uJN-Sb>0O*$O0$7Uxi9X}RdAVb?w_d{>Ubbo}R6vU2g+#o+6snl5K}xU>%V6LR5E4?UnlN&Fz0RJOfg%>lfe3lrlZMyyw9FDdn4+?sg8w$nz>7daSr-4dTk2VkWbS+yF)}qGl{z7vTBS!JRmQSkt*MPa9dJzz^Kca37Eu3W9-89wlc*ByOUuxbLIGh2?sc$SZW0eFw*KoxRZ^yeGrm%iPEC6!MoMRh`{0cODG){E5)pnE<ng}>NTBpe+d5>V+4e>F{1kN90d>jDJn+w(G*Uy1jkcsmMQB0ftT>YSz}1n}3J1Jyx|he=qTo~Q&)Yjf;d<pdkW!Q4^z%GJflo=BSF_|8&zdhn3ZzZ+Cyh4gkSh_{KS$rLWy|BD?ibg$sAS-kbmbbZ_D4Jc=5v#<bq=7nYJ+wj7Fln2eL5Anp2?_R(YTp)&eij-LC@DZ%TD^{JufSsNNy>g{bP^aP&8g|xl;Ht{>`&npkjDWh(Tzwe^3Wi>EOS&_|NUmBP;Zo6}o+VAZ-285EXqLC(zTUDsrNLMDO`<9HAVy#<<sixX)D$Tu_N{r&ihWj)DTM>p`R>?q!8=Q`F{Cg<BdEfSS0QDFGE7q4SA;Z}g(ZdF@@wE#l^Tj!&DQ`T%VyYz!NGraeprj=HJZdM}&VasnE36+_`-Qqof&)tdN_ci^#d$REtW0$1-8?gK~hgGSLWLM!fe*IP$@mY^76pp9X^CR+ZOV-6h~a&($ejk*~e`t<f<5*P@R@TjA@TqC(dP+r6qX*3G9z2^F}33@!I%lj$fiBLf)e}Xp*k0^bkm^;;YcDJOhjbLe)Q<k7=K($N;a*6@iuO*|w(KDEF!}$_fc7a#nfujkE$t>&$8mWi41{UV(A39B((2er~G&}R6sVSf?(61g$o@?8}%rK*9DPvH&b$MJT@UF$&0}eS^zwKsq)by+Uuzn=_5YuvO5bhoVVJ47}N9fQJ{{NKgzjsd6d#l})4eANVtWo`_HKd_^q3{kNr$H&nIO<UQD5Dnb^n&zul9DNNFrO%Qs#TXz4G&*#Cdac6GkP=1#)Eb+PGr%SD5eA0tB602FAX;a#Bb5NoE78p<Ch=C5r{b;FPaB6-{Qzg-nhTwHJ`vWnE8Y0{Zc#$&&Ye~V}KABWn;pV@nK3zqzZ#R#drHC-6<r34-dVy?b6+$<9e1e?64oz(k{Gc90GEMV`S-IVX`#pMin`Aoc)>gPNwRT?*`t*zRclG`LlaB;S|KCdlhwMWqoGM<)6xts{e4C^S_fSQy{t^88fWoN40RgHbO0!X+fEb!uicUC7tXjrv28l_=vI*Y$*aUFG}VpX%R$weM>%8vd~Dcsx@s8UW7H-*3uysMar?2Z~SF@WE2RI{4z_|+s}01k<#)`kn}c(N7lSf|CE1Uj3USjDkf8Xd3bF3@c1vj!c#bHpgkZx%Qyp&k!;**c;lS10bNPFd5fh)ITplQOZH)sLVI~FC*6nyV|WWpCnE?O5(wCQqw`$w6>gfzc!^=AOr0*U4>*Ja+MD8DS_RmD3c1kq(D)u$tL21fS;B6%x~8#j8lX|ieQBQOlZsxlU~@ISz!yI<<K5K6KYQ)e%U5|ezUMw%lPF_9`v+><?nx+7b$bF-r?9%CQK9;;2z`gpGvn=7Vi0*mL)#q%i+tw(D$a!hZxkP)VLe`YAtm8EQhc+HM5!W7m-yXEviyQ#^$kVl4V`r)cO2eRwjLWhyz-!({i8YVs~By!0CL?=FIHvxV(+m^&j@aSFTz829sz4P$}`6{!w>1TeM)>!-?vP41jG>Pg?PS4hw$PVVO1(t^<%}>HZ-Zq%oyD<T++$QA~;z~=d&k2MeWKgx#QyPGJeW}z_~5O{rS=rzzF<|OGHagd&jlObtKKtX{oU|MLzA~!?;$M;wA*XXOiw2)`9c+uuBR#6X3oBiXYUY_AzPS=$7JDD6V2Kv1w3+a?!-9C3xrAVC5hJB%gLnUj&=4b{!suqwPzUnyBGtY@l`%r6njSjKqQVUAzProGFn~o1Bk<%px=6?99DVxSkykKn0cdvcI?IJRb^49fGW_^J@O{uA@=H5=9J1ks9;zm@7{vPOGwR`*OC4jUQTD5%4aGD~gNls6w(UKQMcu>&FFbrcPu3pv~q}i_Oknb>uFPDhfQ&Olxbm<2ghmsUJK-Y_aZZyMs(kKqSee%SM)_m7#Q$*yIn9aZnv9^#}KFr?hP83Py)n1Kv`wxE}W(F?zx5l8yK=FtHG_g#$W|1DI<Qlol3z{K`cyQ57%Nc3CVM$*n8`()Pz{WIP+c7vZ^?w;LFXDhTCFn9xavtEKjSCXkngJjds|qgFHjd_`BMsW*urDN=}1sEI6ZKY6j+v#R0SxR*pP@}k{4z_fYH>eSAKq)gn-lu#b`Xc_QOHZ>s#AuX=kvhE3l?ya$i0`Rec8cP(hRA_(BpDh}4uv6V(<YFk*IkCc!P0{Llac$e;$=(MA2I<?~lwstBScUxOOTfwwh9pH>iZ0A$!zEpH!N-0|bGN<g(H@@os7}OpzZ>7V7IiF5sZuQP+i&X=7JNZ-EH^K6VnzXMINNrRu^mkzF`pZxB#A8sTPK3aY$M3Q<{@gc>T9OB$mN8%aN2z}??8;aLAz(Ky}%$n0NtyaTP+<X{q)Wi{CezlX&z4=dvO-rOs{FxS_?FCKC3EyP=!3F)%i`%S}Yn=XF;a0AJMc{XGU`;GB(Za=wjC85R4qBI>DbwDt<0$6Mg!zLUTZrd1KxbWlB*N5$C5<Hjo6!88J_!H<rJg$m6ewQt-G*(?;(D`#s0b%z$V)-5j@cmQ7Bm$3?9#x=0J+Ib=ytTY-0Ur5&rm^G!YDHVhN92mt3lt__;+6dq#S%Iuo1j5&3nW-fd+MCMo%AU93|7?2^HwR=lix)iD;#XSQh1HVd1aMM2k+f(r>!08{$6=<p7WE2H_Gb|cDwWrS|>%exIN_W*$5y8Rh@*oGF5+?i~QS~_GNj~(TT_geF)0atfCD49e@6lq9xjMIFSBexolJAEf=IU7N`&_>JpWZbMJ352Ne&sj)@A<C^D=^?<7FhX!mjZV6wES$*-H)o98d-O5pY5L7mvvQ1^vA%bRNbB^c-?&O&R!6Pv?E7IWR&LJWwrLKR(}*&k_yA|#An*jwslzeFh$uCkCD`#4Lpm&DWF-hnuV{c_LmtJq%!RbGCDRUF-k&qruuc}@IKcULEl@koTgrbjtnH;#7R&y!y{|o73Vk%u*+2Xz1nN_u!nR+=Bak$dk>$$Sc$cdJK$>jS&9R|x><+%7FrsJ(w`AB<89s@r+%sA#QutbhN{NF(XyC$%e>AuqT5U9<*kVt^F$WiUeGa!hGm{^ti=X?S9KnB{M-ds#;x<2bwz}E)oXp!NNZ!>3*ItlF5<Gy%x+?LpvNsg2rAh)n>MVV|Nq;rGivh?dc~i;Scp%r9TvJJs|fTyPGIT)oLxWc;p<r<sWHqd!<cx<?;UijaW>O)ipU|(RQ48_X>EVH_o<IeCa!I{rUw)M23Z$$uCXS1mJR3>@Jo0oQNPODoFOb&d!7!v`O%`N@9q;jL}<ElW8S4{?7X5pQrDRvRfo~W-K1Fbs<N4|pGxS(0cz?FixX?<pR}};HwWkZlfT+wkEp-BLPbd7)HcYn*Fg?0DiyiM)OxND<VPHBPbd}N=L1QYmipThk%Qf#?|QX8YtaUnv>5NPlMGyb6x%rjTdbOFIK53=s|y(^3@L7D$?oIZd?#OxR_7NGm0hhPbn!^!gLKUz7$J-IC}3*VrjQWupm|cjjsH0?(=Lz!|E+nw#~;vJk3YQ*JsSuFio9u&w~wzY#aS3#@}yBzmxD%r9w?QS%`>^P`U5DlhMqp#a1`~jq~reAc|z&cRztO9yB+zs7WQG{PR@wb$(%U+>#d6Tsu-M|nvJ=?nJ&K(X$zgBrPchkc2!pswAE_@1Kc%(LHSC87qV4$J0F70QZY)rrb{V)MS1W;4DSeYVC>C#agtHWJfC*pYlTQ%Sl<*wcyYOJcKDs4JWiy`ulI8s!XL7+LyyRjF|#~5Z@@M6l_dHX8IlUHRS53;()yst2q+(XX@I{HEn()HhrWhPE38bCPCK^N?XB@5oeeAoqM47?-v9tP5E4BvYZRxf-|-drTxfNw4Ndhc4Fs#-eG#~X`WC18?cRHu@W06Cn7a_x!&Uss-{Y)Ri4AFv{qtmtBLCA9qzAZc{3E@_jf=2<bPfm9)2Dt0AT|pTk9Zg1OEl$tZ6zrcTEO-(vz0(OCBJJ^-54SZN$>QcDz=fMV^ZOA794@Ku<YQXIi{Ei@j#(`+0>;e{$PaDk#kM_AF@g=;~c*z?UP|(Adrw4MgB2W8;r_{wprb<MihLfF}=h%k5QH9jinmm7e#m@7cVXXTd1`|5^rYC4YO>x0;Lk?smg1zF3Tc8xn6qBuA!W#Y~4e}Iysk2T*JI=jetCacVf-?zSY&v=okcewD}Y#K;{a;Z_r!w4FV0v%Xw@$`|P}CC-sce9^`ZsF00slcAQEke$bRft37pgY*Udn(5~-}v_TTZUvlAN<|a&zT<qr$v}ICH5bdSt9u1D8tcPBRupnxMa?$<@loqw`#9qcbHz<MTG1+DiJ44>w86m(AYN&7g5bhvuS_uc>#=@ywL|fcDrNz@#`qaaJusqn6DJPup*lPZ7q)**UhNp?^W9_xrqac|*lMIiyd34vLzS5y;U<~>^<dKSO@hA|%vsCG-T{^~K>^%W!s-8wBAHi@18F;a%yq=gSIT|(#x}CO;oR4pw7h{t@``d{UV6Y?WH-e|Ul8Hak&FY6UwWH_bRFYrhLGJr|t~&=?wgedPcG~+hXCTcMZ5Fo+6rZDp`0!B7tt(=bL-Tb|V99U$IJ39fyXBQ!gY0QvVpp_LQtQ8Tpe+Cgg?w#r^qd5n4<1>q!SX0UNA*RGGWyz{@By9@s&RgasIvFct?K$u-gfB;bhrI~yU*cGSXp<}tZe`VCxRQsX~Kjkok0TMd&=|DWy%mpFJ|jx5qECJCYt#$LO6|1-vH<(m9IS#NO~M)G<Z+2LzQ!rocTht`-54we_??k2LjjR=ULN|oE*S`BZgbGMM$Vo#T6^*ZwMl|PN_y-pG!KF7<N<1{W``9=G>U)IMz8Fi-^MzD}&AUgtOtE)@d942|}P?12nd_Gvx)C+_GCZa~`8V1F|o_ykfT*#SKLQKSoq^64$+*l4ULWB-Y$f<zzDNjG&w{(&Y-FZJNtHin-*~Kg-Snz3kiF;a$!mLwknD1UNwcCO}3Om@nnaGGd(JW0<?`cF2Ry_2{?TsP{pG3hQ)|yb}V>46OXuYK=uTzU&R}&w=U2$<^4A8Bkzl<?2m0p>=^FvDX<`oAf;^RsO`=vB%&-tP9dH=KW;l7Q9vH$f>D6Eizc0<;j(hkXiXBxt64;fwI1FZB0v=^rW)8R>@sVhz>IH+#q%6L<-DnJqx)z=1&C6NWLVgnO;)@BI^VkHNY}Epx+Cv&gW4^=ue(@%<jt9hcE>Rkd{aG2Dqa|$mI7B4&Y8qcwpRfd$EtCrhmVcdV&_aIEvcsNCJ{joX{=j$eymsnQhCC-<`}deW8XCEWBUm{7_5s&e2zX#RkhU{PWu9ECRgQm~48~5_BylYzFyyPlA1f@8H=XrzYZL?t|X{g@(0JJo>$iz5^yf>D+mIRX@}1R9eLZ8EGqP8Cu}NR_sj*W+eH4MX15qErqZDtxDz;z-`{xmAQfVt5Au+H!Bet(kE3-9|F8?V7C$NlSoskk6(xFYF={CV-`4#7i+-4M(EE_VqK-WX>jEdYP}e!<~(^s$K}fT#ON^ciy3Pc(H;5dRTJd>?guGj)0FUebZg2#pnA3-IAFJh>CPmUQ~}p;?o$J!C3~1@!NrkKtzGl#rGR9AV=ybJxE{F^jearSs}+=hP!_wbvXqjfA}>PRTUBOoovpOizXXmKJLs{bjJP$JFs5wX=~%pJ(7f^U$j1nMO-|Oc6652BJO#0Frlf5+7}k%w7hy|JU&lLw)iKsfXE}T(N(Sn}?4`A6O7_MkUx8k(O~MtB{$l7C{n7Xsxm+AyHt{WgT8tDW54PDgNB9_Sf7Gl)r@<~i;IGQCcz46ruP)4V=H77vXfzn&dE>erY|ZvCCP4M_p84nR9EuM!O*XL@GE+{aFVb;i{6!Wk(>fI9Bw0qP3EK5leW<L5+EhpXqnzxE?Sx(qp12bga>ZvEkn_PfgH(d;ZYQ0g42$x?1Ld(FZ_^)Jz75+Ev0jN;1Acfad#Qa)U(GM`g=JDi%>vv&QbflTazHe#J+VhuRaWx8#A*^;Z8h}=pQef0d)LsV=TgJvJy#a)ayxA|%Sw%@Qks?YOgGE9{>2-Xm}L`YUrv*0*957>g2cRd%s0h}Z_ZCvKt7bX#L;$|*ZnSjkXvZ~HnkM>4D%Q3FYt?vKyi*`OX)EtPh#WxcC`TR`YT4>4xCS0I$L8@*}w)ZkP!z~i+Kmz!q3|myqIFkF)W=Jgd~#FGWXv8lXJg$6NmWf0B)c4e)EpADWT5)6B1XvT(ql}pBG}qoXV)=-k_H{f|{kP!UQ71%Yvd@qpvy2PT0z8AIWlhpNY};p$rBlI-?o~o6YZ;x-CuaT+j<Lax693q;CkC2N3BpV%9BT<k%A)shXGIq~+Y`;bAeS*R)mZmT16RGPIKduFK@n=hQ{i!d~5!Jj1ff1P>x26j=~O)OL;BtMll&*KjeO0RLY{@{zyL3qCXVygN~hWo$d9*%#qD2^>^P(T`F0c<8RDi9TW@QEaf%87A-S#-tK|(TGAl*ep{Jp4v=5COy_(YetUro<;F$tZHjnbt8Y7HvPFSAcsXB&R{Bm%I)`N$5v%|WbcP)ie+jThvt5j@;f)?&o%QvH;k^O+kjOgnSZk)l#>p6S87Qo6@(LCZ+`oGPf70l+W`e1KupC1dl0p(MnGZKT?tCZ%LL$J8Z=jT7enS^ZRSir3xLRZp;xWQLkp^p#nBzR?{_{V-2gZI<aMeaN+7Ac`5CZS!9Dj%2Ghj(rIAJI<I>M$sfxf12iC@Mrkr{xM}>lyOB5>2tCf~(mO~6IvKWgjjgB}g*QUZuo0fFC+o?QsMXRxbP4ABGM)^qplb|~)YLkH*SL9|MHM4ZG*>W6SvuT4IkZbN#SoNI@g#(ZnPdUCWY51yvFl}a&oVwsX^r&WV)B**x4Yoq3RHXF!KJF-;S)Q)ajHlr1UB<s{)%M`<wvS|rz%{ZS2gr*f&vMut^Mb%_Bu}aL(f{JDRW(RGIa~^BR_qLCp|-m>YXiLwGZon>ir3N7mY{JC4nNj%zrYh`f!*hTA#L;>7NGBrS~7+ggM|2;Ri9eUcR+N&rW_Qvy13Ngptc}uN1z0!&zu)-`kYF^+_Oo-q0kWz>yOYCEroBwbNQ&)=$rh*Qk7v`y6tbpWQ;k0UN#qB)Zs|W?Bu-DLZC9mZ^ZR(s$vqY<qGm!7&#o&^BaOblXcUo6-p0V(<}XrHMrh5;Dx#z0|%G6pY>60rvzaY@u$VA9=Tqqzly>&fTh8|3)mcKfYqQUEwS%3p8Kf@<qX+Igg=qJ^JJr#o@`X9v2U+Nu)p7ebHRTn8i%)7X;JcGma!Hf28);Cj<AfoMY8wEb`i0G4N)!|Mj6SK9NP9bd$xf3e)8N0^NFt%YGOg`D|i1p@-?v9UJG!$Cwui*U1KL2cW)>gJWt!Ux{{447K=NyaAAJ^B0%e0fp9{O7N+A$&mCIPo)%ZdJdqeAi7nsogm7c`Yd1fv6?yE)SQ~!)@!t8;Wg6(RJPE>vLxJg?LKw{})RL%}%6o;v4Y5?IYanA-mqNNzZGJ@Fqp*h6LYc51DK)5JkRJ7vo^jsDZ6mO3r}=WlfFDei?#?BCNu~nDi#`HKr0goc!5(kqb)QZl126`6uXijaa`>q00~vN&(7FUFT2=3qb6W57`yBj@#K~gyOQ|3=Pk!;8Kj*a5Jsz^vHJBTCCDyeF7f9y%Y6@*dW%I12r}$_5s4ND0%6E;%3K};Xl^Tk;5RYye!cIT&nViJCLB-e^(ct<xn&aPr?8Sk8qD;4CUXLw$KYR)DLA?bL(H^vx?wfS$ub?lGK`LC3V@Bm7J%25cJ4?aIrRBLsl_K+(Jvnq`-Y@pJ$CywbLNN7?i0Mo4)pt<MChJcIvuuVMBhn`~V4QXC{<xhuyzwdu_bpCP!5Z&jnPHJiU@(<K+g;(oC<og=iJzK|)Ljnv--;~imE?eZKbf%+H*r#Do>*WlJOzWT_;%qeU-uV=3iJH&;@eXD;UxC1$PtfQuIzxhj*MYGp}17%#b=#CplbI{Je@>84nR|x`^C7ucq@=HO)?0AF52d+eUTrhKbmJSFpD@vk#IP$JMv{-Xj2ubDsy!_^}Mr_99;SMf)2sT&3FkrWU#Yg>7}*dU_eKn?X^7P)?X;2cJZQ$&Q(}3&%z1r5wCs^cwSG70s{b=FiM$Zb)YMgs{5?Qf!0VbW16``zy%m%JRQ_87)Wn(1S<e-ov&v?wRJ=yBHXWjC1S?&zm8IxB*m1>MRG#%GU4x;Bx~%394>AxcC2!LHVJ*x&bm8LP*%94IywTnO!D{MSoY$cF>H=YOf$nqLgkH6SLczPdp|7#8pA$mp=oF!u5{TN3-pvx5aE?KZi7K^9QVimE-#3pLEP)|EA8ncpO{>_xdNY~o+CNi=P!qGs<QzzSLNO-heZaczVvYm=#s~r;g=lE);3DccdDNY_aj}<i5i&))EY8vVAg=E&i@9|CgA+m^kp11DJ3fvF9ZmTW}Zpkx}~;^55m#EkXZ<7bKE1K3~0+am8I7F{u|gwOph;M<3mF_&56PgB2&Dex<R<H^11NZ;$a%wsLA}9x)A9=MfQ>BnoBkm@`bYf2+ug*)XfPdR&o%$I;t%L%qrU!$cMH~v_V%0v$_GXE<HdP+5&t)d7(Wwf6p6mH=b?Cso4h`+?$;d{rHVTEXi@a$KY0a6JO5tN;kbQQ0kNGU|;(#SPi-x##)(C<y!r!?lAzbb=NBsR)f*@*=W!AFieiw*9PTt?_C);RmvK7ea#7!t^f=cbCfcH#78bNaeXUpK*P{|#$tLL^Rj=$hQH!_t$YeuCtvxQv2howSz$1c8g>??1%J;0?@Bimm)<)pZFDExwNPRmuq|>5SsH-=U3tvoWQ3EOy3C}uk_Z6FI+QO*Ns}8|4m`k84=xG#C47kY^$JnN*REYiM~*`mpU-e9DppN;FsIyZ_XZLVaD3gf(UkOCyngYssG!8--B;%orc6UpkPI%-Rc9L$;6iD=v0JX^-%YW&-&F3`m!7{phUcbA?lLzOktLF}YPhne`|4yi&Z@f`Pb8k#`U}T`|44CImm@1N?3?l7z6Yk_mDT^P`V($9gG3P@IMi9X49?k?iYj^*7fi0_f}tv<NAXr_Ty9*?n1SKS*W>@KDQb;d4&s{cY|b>{>;<k>wr^;4IC2=KbofvnO8a~A_B}icPGco@bGrItB-L!yw8Zqy7MxHM$oVU!m3T8kO7v7{r2?AX-@hiS&|XpeRuh#=cvH4t*{`Ax>9n41&Hngu$M|L&y3qQgP_kyp{Jn0%I!rA~<)93pg>rs*F>xjSLRBIwd=nwP76A!L-b=J!v{Z%u<*50mL;RC~!FUcc%e~JnRE0+iB*|oV4JokL>wnWKC{`ZPay_Xga*Uc%7j-?ywVWD%)Z7@x)F36(4O*<sghp$z{T5bhW9i@6VSr>cYaBlbcI({!U~NRES&(R?7?pY;3|3ic7B7RC_Qe%s?#g=2>y{P;SGOaC*+u-<aKhGbkI~9?gXIR6_S9*-F|&7e(6TaUq{ao98Myy(6aesfBY=h~qlz*HfH4}&E!YDL-mxCGpTe2R=<ubt%})fVCHzv~CT%3KpU_(WQ$i#W%L7DYlK!gc@8FyS`~G;$Q)QdFa0;e}M-n?5uF1l!T$+R7qwS@eNB)Xfe@3@#^@nLA)=`IC<U=GcNIWf=z4l2R;WTOr06c=V?^axLevsJR&`GmaX&t(}*osvv=@dPF|2mXu)NmgWIO4Y!Eug|CfHZ$j&R;WaK|G8icu2LDw%ZuLQzke9c(&;q8MBjleJ#NRLjWsT1O?m|oY02@b}*?j_D-#hGug2P<|el#Ycb~gG2F^pzR-O}Zx5=%KU?Ub0YlRF*E0UDCRN#8zV(n@tm|})?y;Xh6LE-^OBt?a7U(*8#iEG7>QwgmW{0H7ijGi^+P<JW+jK2=G#@I;=%Pwfal5@9ilOboE{|-F>_=+{iW_##E)2?@Tn76R+0}EaID9ysDbbn5TGdARePG+hDnsju@Q769s!wt$PY2<Kg|%b|DRK-u_}tS8*WOK1!PFT)>=^tN%PuU3>WNV%HX+29L%{wLlSF|>h@teW`w{8@GGcXz_a)T`OGT)~-PNpoY%Ae&gb8CJ{Ii2el|1_Pz2Ghbhg5WmktA8fTXX3Osd58!^w?{Th|-w`{4Jk&VQdAaJ0LKGk(m2@>472Y#Yg@+{wB>z-4+y@!fgE3LZ=J12FpqZv+JvUwbN}XiaH&<0a8r-6{d98nW!IZk%tX8!V=7NKDX5o1<JkMCq);kj$(sk(}Ne4(?)o8bsk4wbz^f38sv_0S)+@X$8^bz5YVpi4qbTT<n2+5)@Ix;(Ue(5o6mf{nwlh3^EQF9dy#CgQ)?5s4=bg_I?r;VT5I&M!ttas`scfcUdRaQZo;^vt)Caup$8*J-~;X93r4QxI2ljWiww(tv>770hqC?)uigBA=)RCx-p-=#a+rp6((2z*ph)#Nns1sq>v+d~C2+h7tPTRBbMc+a6=dGh5N~TC34^B(!*OUP83jOFqUe{4mrQ!i9*LYWmf32T!{*cQmD)?*tSa>d8T9w}l5n0O;aAX#$r=R#64*t#Ri!8tWGej}JXr(^W&h`m!>@+_4)gNq#=`6kf(%u8f}5`ZE|Q&?9_2oWw)4I={rSHN{OI-es*iSD_Pr$s0C2i?7a02!cCM&b(l|6if6J!hZce=dqWrrHw3QWyd)v>$j9RKsz&#B9LxVQM==t#H2hb7zHrU81fUFXKxpvx$qbOc27oe(~|I|bZB*9(W7=gyl5~vObnluaXa>czmt4-3Tl=8E_-ihbrg+wg-fuvH2FIFO;ccAxQOP0F1ndg-^NHbD}h(z-m<2&e$MmK)XXtUv}30o13M}k6B(Uv?yA0(-0m>o`c7IA|hE8;*d;wb`hUdPam=N2Q&w7bzA)*v96Avm0*%j(cqzwf1lhuS-vK{V8k{{AkS(?@gYq+!X&T>Ia9_V9s?aIOY^wz<f)G+}@f?7cKvlcgH20Q9^N4H$&Kxz>Ort#{{Mv4Nk}^(~T^j0TwN_)T|dN9fNX+JR>UJU^<PNX=?TourF?o*vLo%ei@aDt=0>YxkO8EZZ;HmtKy8!=37(H)~Ob>xAH-S}_86qY3{by#1FFl755Ih7er*S+o372-<dsVI-2{Ip%QWI^y?dW04TdxT6dL42^{1vMNv{Lo>h$cZQ-^m5*aYSEH{#=Luz#PQMq{^O6Admn6(oJ@g;)Y}e&m6VX)j!w^;DNHRwChy1hUha^Ccs9W_D=VH^>$@{3R6Pu0RsY?F1z_A`OVCI&zUL%o?=P)>5HU6T-(39)f;p!{8-*&!kn&1rHs{}Icew%r95Z2q`N!jF%(UM(o5vNSols5mo>9UwGS<L^|W{YJ{c9!my!y1HiV#5r2S>3cqi1$+Ancu7sEB2mWT)u_&4T0#@D$K)oz4sm3q?(K88YVgCYT+)10d7(OK~gQz8fYuw8lmh2L&*bmSU1a$G{y^`x*ne-K<O)MG;U0(GOj3mx)4;8(a?<YwHVHamYu9RDhf<*^00HNe_pQ6-J~|s?SQSJ(G+4|GOs@D))Vyj7*r9=Vq@wXtoa9QKqDhRS1?b6t<m2_Kv!Sg+3bw6w3Y)aSL*SqVdmC1OGaKP$@#ahw~ww?%*^(6$bU{<ll>O+GpwAgun0U(d$e08nC|tlc~(@tU$q&D?@HF{%lAFV+x4ym1MuIo6-@aTeI~7$BOO$lz{k<yTkic9h3SamvqN_a8>%`hjN*hSHaBG86^jOiM~aT__OlZcDxq@-r$I`*C*BA05?0uiG~DJkWEYKEp>)Ba*6-b8NeVA8kl%S1o~JSrC1y705j)JV^RKcecIjMm<rrQR)htJ_?kUQ_1NibF=~E3%urrNyEjaUl=XP}rPOhAYyXzVB*B6Ic(W-z2GE0L6oj*$>ePU4mFMEwlLVu{)!+_;G5bRE`W+E+$?9wY2$0Ln4*z(lxG=^mwnJ#p*#7)8OmqSHdt(=ySlPwgon?dYr)_0I{2qWTOtMH#fmai}8YuI3wx4nA@c>%-59&npA{LJr`->aua#QY1f^$9HRuQ&Yg@(;VNTH)4`SjIl$Z$@f`MF*foJQLJj)ep*W4q8~PT8Y$>x-v^sWn(~Km%Fx3%2usnGgFWpVd0t$*TKiv)?IKF$7@dF7R|GKX9W@zE|a)sM6F%E{}+-qw+eqXj;u1k-fpa&Dn2?)!b*T{_=-U5)Abk5L~F9gNRT9z8IQSa5Z1<TQF$4PHsPy&2LSgK*Dq}gn+KLTkuRgzkB{VriB3Asf6P|HDsE8nv2a#5Y4xKzV|Noes%+;Pq>Q`E0rhQ%!}fJ=&<!LV>3Qa4$R;r{L*;#q!A7#^Ag`e5(q@S)S%H4pd;uHlz5MwdU?gzk53cIMs=dY}z^&eF03iZw%Qcu`?EKV1Ur_yA!dqMCYTQ+LfDPvVSNh+v{d}I7M#uez!<2YlSQ2w*IVFqR`EiySF>uVM!$8n=s)$>CqK_(7s|p-3pw-I)qNT2Z9+SUZO=5SS!vE=K-IBRsWHPaQ5)2@%Jjq&MWx_|Hecs6(JlL}r#$w^9XwDz3Rtv9n5N=Gbx)6{&e&$dY+g{gXyK}q`Q<VkW(ibBn9aHi;Hdw)jh%bSxQ0Cxh7EPG=ZJ*hJX4?j)>tv#a<kx2GZ2WsSXw%;^OB=;d7>r=N{-LGy^x5euO1@A7m3y_(fl3Rlbms(S6Yt4Z6@)g7ug4$E67P00*w4AcOd;>BwO&Vm=#aF>0c-EX=w8p%V^Eb&Wq^Db1<xh&L1G2uoPnQI(Hf&swM9yPWYyH66*^Udr-0xHb&UPZDHM(BLPmnf=>OQ3*hROl5Y20tRA!8@GMxJ}>K&C^?M49@^S%t?3S$ua72K}2cqK%S$a!{Xcs(__PINmkuf1F7@_d<a#9h~XUW(4Ka8_x)RTcP{0zTM)oDJJp?I`OR7$^*+pH5|-)qFs5E#<KfGT90dcjlj*7X}e1kzQ@xc)TL;P}Yzu9YbRW3(UlA#C3t`&b7La^PnR4TY$nYAg;31rXen2A67;rjc>X(b%Bo49aVa+JvPS!)&Jv%fiho9deqjpBo*(pS6!xz3#$AGoRKGuCNhaW{}io-hbJf?T7}hIhNdbCE_efoE{z(4H=CZF5XX4Thlf^gf#{&U(hR}Z^<~vVI_%=#HT~J^megpG|03FGn`)`<)I8y-!NdgE2Q_A{0nsqYlqj>UG<l9z4|Zz306k5`m&Q=BW8V8x`>O5N`3h&Exe%rODnz^S`8+7KZ-7U%m@uzrScxqzcmYx=(j9o@5ihCD9_0#3!L4MfzaVb<j?7ss-8{LKUN<)eK4iWCh9!K_1cw7}eh(8+JghuWRK-D<;bJIt88GL`*VH)El+VlqafzLESNLkiakk`lw#<=*a>9`f4Jqls6-9*Ajs-5z>$uV>KD}tmX3>cb63Uk`?;9vYZ$@&`uztcgagEXYA+^3@c8wT(NyfXg`l1V$#pmDGw8HUMa3_%t6n-C*FefL^?~F&m;NOq2*3?$-oe7G)ajd>-jTrje#Xeo^^UDcF2uJyySC9a>sz4XJ7gG&xFKRc6(Ajmkm-4ZB+9M7T`GVf~BwBK}G**vrO+CWdO~)j&56zl~yNmjiH#dkDGy*$&)kh#j53)b8lVMg#vybzkwPr%=2PrV2xp4V+N0#hX`)JVoDJt{KjV&j~6FmAjd%hwLc+2$$rctnwdG8CuAtf)<;NH?spg!;`NV=?hBHL1lMYKv)hmNb&+rILz`hMHu*Y`X9Zefn9Su1VY!iYo*Q5vF;j=OKE^VjDbwV2K>)hH?9oHe^46Mo${r);9B)8aJHO&$fOJI>kXOBh)*8rDDZm`-EP|Eu*DLW`c^?^MsC-w3PF&>u<wa|6`dOrQ?Th6<09$^=0`J<!pG6A}J`jz9%qo_4sjv;+S`=*VP!zW+B7$G$$H;azZE61UEmiMKUkG1@FB^z0~I73Xi`3Z4iphPK)OWn98ct>8`!mwC0{xx!uu52=yPoe-$9@zyK;#53qiXR+!F!i#1K`v|YpKwpklH_FS=>2AmIX|KI^ri*yBg@WR7#?uXq;_kD_9+$LIccszK^Rj{$l3aAYxbcbb&QMaa7J?H+Z><s90ksbqcQ3lz^Dy<4S$2Ww4rt7bhQ-qfAq-pE7)lEej*;`ekFbL|eqvMreGIqy1ZZo0EqL#(h$BbR<<|cpD&zwvx?(S5Ue#?mxWU_M8%DDLN&e#Z)$W6FR{(;2^Pr8Q4l`+Mvd%k!k}w>$YRNmq{QB`9hw_~b9<OlJ^!7RfQ!@CaJ#PGFS6vI78B>Zya8_>azm^B*lEG-6&*0VM)#(7l8+HuC?dR##B1^x7)XKUcwXq@P(U0J#$y4WyW#Y~U=NqCrYk66Vu3D$^B<^I^Ma($F8H}O0?s;?}>}sBQsN~vkG&hZSSQd(Mj+)fMeYQvz$Co6!vw964C1Yaz(yG4P0SL+gp>IA~W($sTN>@FS!?OK8ZwfKUkCCap*ogE>M>gh|F%ZF3Wc|2tw#G{<BhszT411seU4sQkPR7CKHy3acLgVBLeGcog{!BZ1*P{1rGF6>JNeuaihK;t_aNLe<Wgo8CdQ;|<zK3Pjt>-eBH)bjYBZfN7^=1WMXA#Luf)8Pgp+;3?g5e5aR{CG)+-wojU}tQJ^v?oHJA|jJ%Y7kN*Q<^8$Bq>!HbUvDn-*pIZITnXm#aMV!#=_i!<e_LOq9SDLe=Gnreo5*s0-R2SH~Gm1NLer&02vguJ(W$nNp;D0!^0cvWYbSpk>T!WyA4ECs=Udrw<<;bd^=U`mP)A{5wttMqroP0WhWIo=G=bZYrQ<Ampq(H~DwQ_J80hUBV%=#l|Snw@g@EceDQC&xd@z4cjZN!38-yOR!@e;!4MwZ(F0dDT$bXvMW>xgNr9=b=zUn)L;)?%^(*=S*thDFC<G>ifzDOBAjEg#>;sLcB<Ef$d1GcmpPxB6pPM940<!5$kY=qbBq^(&10DtSbRbtJIm;ZoTfyK|M+7s6mOS&41>=XL=Fh4OQeo1FlljR>|dqh<I1*f3&SsJ`5B`;cI$U}4LTKV!VCu0c%?WY_%f`l)4Zy5(2ZTR!ln+|3zgW)Gmv~M9HVu~KHn2i*?JPADXq(;jQd;wPDiY?_(e?K_9PB0G$1Dm;qmWW=u&@<AKl*R6fvptbkr!^jpCn0y_yPS)@S7pU+NO(<PFI*cr3E~a&7okSuj%r98rviGiH+j#(GC_=qSrGQ4u1Yqzetxg2+$UCc1_iWk(DJq~QGlI>0Wj!W&Ju;<f&5S5o)#(+1T!FhT*fXuY}h_{?_5ac!oBFetYRQ|gD#0~eIL-nn-&fR1TnABp0FGku-FH@t`uv@l+M$Za4x7)UY!8>->Bry!ucK%Cb3P<l20DvSGX2F467PD9oV=13D+?;4g^wd;(5Y<LUl_!T{L6bdFBVCNsV<5xX;g!1wHq>>2Cz$+DUVUyFdbjb7|y*YLZ(<CK#mEV%-C_2Hy__Z0GATBnQ(&(CD9GKnUcCCy0@=6MK^@$=GI?wu;>_C!@gQYHSt2V!PzW~B6)2PjWEbOZ?4hGk!L0QR^7$ChoQJ4Kn@phPRg>j*3AEPXQ1BOEqN(B<ZDYqoeo$h6uA_9j#FY8Z?YVJCx<Ev~FEYqG-J6|=%Uw$b~S3vzfOApe}O(iASVg;613?Y5!={f-<?K$z$QO*{Kzk|uWeDfE1l)!QL64veg<>%4?*_X{3!;Y+bV{nn4&dG?gr_{OL3WMTY(MC-Mx;ID^&0i|YcDN{B9Phx(VARIyp^Ilh`c|#wDfja7yQrEe@_~hDqlRm3rvG)19L<g&OW>@xjFC#~Q2gC!)hDCcO|N3@8@j2I%?cZiYBP(g%06(6mZx@(n%<jL+Hu%9SVNy-zoLE@&cZC7Z5GcNA*Z#ggwmBo#+Z6E527pT3w;!5XNS>O;cs;~Lf5NK$kSPXE5_+FzSDtnWS?iObbhSF1?N$pqR`PLTJ2rBqk(BT>zM*0Nj{?3$Cp+Wx%%1E7<u5#EDi<-``yz#Vx)IKajrz_g$qKsF#@FyPG?V-SqVmY8%0$|wekY<Waj;rok^4BAjSbztiBWr&=R4!3Ow*P_#Bf9PXvV$!<^f0*Z6^0a|x3cMAc*Cjr>*C>WDvZkhU?%0w3f6FVJ?~j6_MCquZ=mItqyw{1Z4F-=(oA`Ci}~x2f8N>Q?c}TNER7>ID7=#d45RI+I*QnWpOfGuHlfawV^Itm>UAB9uZsz=@+)v#&u+yI-hdAJ-AXokSF-2txZ6dU7E<)b%dU0D9jss$WY(n5T{x`ZjdBfax|;H|Sph>d}C_gv`oTQcmR*TMx3`_wk=EMI5Pq9H!456bp!t50yMo89!snCb-tsRwMpa4`p1EC;vVYCZ*cBTZgm%SLY-$Nxzq5J6y}f-+PvS3}?z^DW6`}qrIpIl^mJG9ZLbI-w6M4(6$v9uJ!qE(Jx!Htp;q^2t#4GUzvO(i8plhlfs-lw=|SX?y+Ryco-p1$>?VW@q}*^vmso^rsVWQRG8Fv;2jgxgSHSKrbO~Ge^aaDCtV9nwLq1h6nSA1VL=y?V~ZEQ*3S;DF_>W5#8UJaLNHJt%g*D+*w|2k|GDw&HF>+$$oaH7%c=Dp<+!oMaOVF`YtQ!7nAGDydk!|80U!GU7M(hzhBq(xr>1koOXC%n*?!llGbCwaVKXW(Yw~HYwET0l?dd}5hyH0#p~+L`A(Xi8BU~P%R-ZH^&9cBB?%o{=r@>!$X?wk85^pxg1(_>cKbZB3D0NFV0i3XbUEHM)bqJ0q5oJJ$f@@VN!H&B6CAk{o=R)4TV{Em;1@yI2j&_Ubk&eVjKi1l|`X9A0U&WpmC}zXc55A1a*x~teSZc<f`6uf9y=4Fv?<Nxg#-<{<rpP{#Pzb-`gQWQT@bQzVwKQxK3r?>ZR88vDxOC)-UEzN-@hpYKpr6Klka=SXGSI6))C;5|JOgL395$5O+Y%WHRTJPjXgZJlZav!a&W7HEbq!#*5K%sUG-O62ZR}GJO;Ff%!(K8IbCJFL>BLNC3z+jOg$|<yHwK}ffbVP$I2vlac8XvNuKE+uGukLH2+W-V)AysO88{lG+UIUz#$oyb=J9O=&yWfBYrW0acB7W%mk&MdnMx)6pNO?MRT*15h|?SlqeQh@5St9;xFt;i+tgql(%&5kKBaM%8HXr0Fv<Ao(1kk02<STq;)vGH%w=^ru6_HJw$`t#-diB(_MmtzhEMs$+JpsK_YSR{9FX6r?gNvu_RY$Gy-eF$cq#-p48h^eY%B^>MDYt&3g1I(bLgTM6!txTeZGk$GczS66T<650_8)Jprn+wNG*?bndP#I*0R}QBt8TN@UvGIv#%GlIA+<XiIZm-Y=<M6Szlppfh?dbJ>}W@$1@xWds`+F0o%MzFc`P@ZUdPOJlSfPB3EDgccSGWT8j$RT7y}gM*JkmI6HaRyB)-6H(Xef1BI<i{REUR*}n$Laa%F7j!K!>jpa_P2L3NqED5fLt3b3}w{ySpSvU6M9ldlQqbZBgl<5g(Jc4M@rw0Mu3^E6uu^klw#V1)BrdSZ?ooI=XW}CfDXzsva)MfK_(SY&}nlY|zE-qHYtQ)HRoEkz`3C#?vh|O4g5E%Cj8o-MSf9ga`;l;DUpQ4tpL99}l4q52Fly++oI-6e>o(h<8hG5h+ibF^q7*l%NBX)WW@6Kz_2MJSESzpZdg;@4nA9yP;$afmftjH<B{?caynpAamH<wkx9+XeiI92m}vvDV<osDDEe+EU1hnIit;O#4X=M9%sr3mD`koKQ@2EvcU_+ox4)FENAdEW1Ca!kPvF^rg+DF$w^tpoL%+jGyp8l~oFI%CJEC2syrnZrPd<<h0fq2~yODTYMpmxyhZBUjmWw-A^gpVq&pe7g8>FK^}(W@@&wXN_AuzW~1>^c3?yb)unB=-``m2fqww)`Aovm;OCGq715UxdD|LMcMr7#yBM{lzBu`QS&90-GKhZ81I%>m<8<txv3?s1ooPdrSVCiT4LINuaSA0$JdgzdX?k!Cz+bE6A#6=w_cTT9T`NIZ$8TB_Ko8jgJF~br|Q}v!4dM}cxvTJ-l!TLUzzYR8kZnTME0!zcZ?+ybTWr816mdUL<(Gjy2|sE^7AcO!lTAuA+g>d#YxoRA1T__<)8rlNufb=tL!>1sb`noMaaU0;KDMdkRwj|VN9KQn6I2&amb<l`t|K58_FcgLw@FWl5%T`Nq{kYkaB5%<<gFq1E{v}$HK~8$t*bO)g!n;KBr!|`i`ScXjHj5Y*%$}+KeUgUkVZzb=f?x2;a*QyiParZfN*Kx5*%6TRw^X!Nt?%QpoZlFv21qJT=Wai-0J1ItsAF;KV9~U7cUVUZ5Ddr7p~44U39nF;i}-LU^0R!4-u{2-6pxSTyU~ZsiZd%^I~a;Q9%Fcarb60}3f>4Lv|kPx5ULHmkti-g?z3U-J)mjRTv9kMd+wObDg*3`T{z-z8hQ<PCihprp_XSU+~-7gJJkIw1u5b8bmE;tUT6ZdWN;gP_eAvaQuyfjEmzF^oS*I=ayBtsS2WIJ@XlkV+98&{<vHxZ#m_tnAU<Os7xX*jn6szc&?$l8ij1n#CknY3m&3Dw?sAk)tZ`EcIPfAed9+isV*Fc5q)eWV7)v7o)LiP4jm-MW_>M2h{Viq@$*V;^Jk-B3do!A&Nu%HPxlk3YuHsJTL<-`Q0OO!o6lkBa0l5@4x_e677Ud&<6-;aVQ>qz$+;PWh_*jxORzlh#Y88s|-qI0YPPa^J#A9u2MjrVVpZ47YDcKinI&f@yiW1Ic*jKh%hT}K{9Kmd88ovk2Y;CDRW+RaPSP$KL3IwF0Fu6M{?Wh)9YhRv3mmDmoG<1UHG+97)f?PS<WK@&|hS&h%0(&O4v7M{+hS_V@~KGk}98xJ=$mSXlQi=Wc#sSgD)pd?(f4zr{9Zc(v%Y0B^XejS|*jWgQbDvZOPQGxKSctRlfzAkQ-943fKaw5Dpfr-q-qRmfcYDziQILh7(5Xi>3C;{uMkJBK+sU)~4e<aiyr7{9kdz|1ogauxpPa9wF#pjoUBwkW;ZCx9!||&Rob$XZZOtNQ^~o$+iIuvKWA)=;JB*z|ViNgq%R%ga9j}AV;ri{7WuEe1zvi3#3y8g;wikmSKNr3>x-yWImvYFl9L(c8D(DWeS8FeGX=m@@+JLIr{X)*h#(<DiEd;HQI{ygZ4{#<&!hWOZ+rcCm`0uDQ3#=c{0gtVsv~1-pk?JSLSH{x>Bufpt!?sYUF*6k*^UpTBPBCJp6NaKER)KU2?BUMtov!?*40`qx!EVLN02qmYBT1V#K|}Y|fl)%87w%2@_8T0&$H%cM>7oUCor6FC%lPzBv6<cG?kxmes@4(R2=*UE81h53MUI%Sy2EL_QP-nn@d_Swj~OaLk2jCnAEHU{fk12u9)q%5(jP0O6X<ynj?g;N(9dC8Q$Iad?IHYarWDJPBE_%vk!j*9FK6kNK{g`MBl_UZ;PU0{`J<!nA%Mnam`1tSpQ1AyO-Zwc_ubXkeq^Btd`mC|gs$z1qVNbSBC^<`y?!II_1?=Ufl4(n%}{(-|VEkb%P@zd~yZ_1h0cgR|lYq2<uNF|@atV+Mr`4=wKeVud$oakSunE`Bub#~!$q)PC2AXj*M47u8rp+bxxCW*mrOHO?f_-j)qo40{lKRcz<bVpGUi4W5q57cUchJQ_B0s&tr4V=9<S`yR#_TntxK?JnnBv{j?6%px*8^@X3E{9b~z2RIA4Q~D??Oa!)v$N_O}{cK+k?4d-jw$^V~+c#H@d<B0xOk>3@>!RRPBvM=*<y(d7m(wIQ`}@78;D}EsDoN^mRdKLM1ySaJISU%554`4w-9m_KQB?}s#x!k}my~jbqT|uCp#gT<c<wRMsd>QT!cGKfHu|#6%}BlqG!DthSm&h0_m?#UolZnOKFk6jU1`kKtMG-Icml83&Htq5`L!$Ic61gnpvP3ze%|L{jSiR+5Z3hJov0Ex@s9FqCR50)5)wYVT(&<TH!#I?pjm%1f82UaC7wC&HyIgz%dl<UO(m34BbGN48rW7^$~i1VwlPa<eivTUeY<L~1?f&W(qlm;+(#VsDdvrAuRY1GhBl7wtB2AIQx2B}&!;Jf-$uUpU1?8NFT-jYyp0+vvxAN`qPk<bkgRPksnl8IgB03R*Yb5JqK6I71SyZvgH8J`f?cM!Tr*oI3MK^UNA>3zx7BTw9>xvv6};%u8PL^a_2=Nz7;ig8cjaE%zQ1g&7{a_6wS>kHX>L=?2Y>n+k*)s4y#Kg<Vm=#d>tQAARreUiP*jp3M5lxedP_?Z<sL_9HriUIy}<R`Yi))nReZqY*L&(6Ix<xC&h$^Kr-*Su1C&M$5oOc=dnaqmIxYhGIDRS<_&zW;py6Jboje$aeck(<n%Mqv7o9O<2dL`K;56ri`DqZZ9R@ntGYbD)=sU%O?eB}@?GJ@uYB^u6>Q4`ioZ4of&LHZQ!*+)<(EQL$0;%81%8%FqPHjK*33AreUeH^~=}vKAU5&ILp_y^emvd#xP3|;eD`~yu9EtYff~a%+wF?gO*7^6YZZK{m#7;^#ECj?^x^~c2G~lbX>e9m_H$|P+8J~1%(bfukrv3%L0Jsro)cTznMns9NNt@JchV{%hcUQqYi34%0Z!vnW+Xh6A3uRPR=XN~r_yVcZyman|-TTj;6yxo)<4jD*-ftsTqI<XAptGnR_~z|_deXxu!6K_K<X$-XIMUbXDF^SEine&!itMt(3MHjB{j<V)_p1DD4p^vWY{^^aG)6{hADT2SSUVH#BMhRR7e~WLTPpq0Csi^Z_m{2DpP?r)vqEAQh`dAENuRuvdO}`g41B@Ju`Xcz1=?o;8<6oYhgv9J0wD$FX)Fy33WNvjgxL*r`f9iSQJFYaohl1*R3aQ<Ue27%C<xB)4T~YS?E|)-WjB09$2{?>(Pkpc`JncGT$qy^HTlaH2#2|LM4^}M3ZFClbQ^=*j>#YD8KbwNrjeO~rPmt%-n>Bc#2IaZabC#DF(Vmd#bQV8{h5EtvRrShP{MTs)G)ae^!&Z-1Ox=ZEILlyZCq`+g#D_zRzTCrILwv(Y*za<9g{PQLumqa?4Wz{8J7V_B1_ya^AcqX*%_~{gD`iRbQ54B9p~Z63>wA{XSdn*0vygcCMEmNs5$aIF>HuAwE@YpZDuhOtW2qXRY4|eOVfZAG=(eU|J*r0N<*A1D5UQ&!ck`?rd7`EQK&<!a)fiJBe)~9%7|eumh|?kElzQ>u{FKaf>_n@bPlo+<!dmrWEZsKFRir(l6X3}l2sWohLuyj$k3dJm($s*>X<$0mc0bR+Gt)AjXPqscS`%k)8!?yqUVpSs06!Il#qYBUX96J*{6~$4gD?8JCLxt`8BrKm%X=G(sfM492j-y@>njYkz6||CxdEr2CoT2#X{IJ>I>*I{Df_EcM$<kC8n|1r_I1m`y35cB<sn2=lu!p0r;tgZ5x(NNP}`>q0y^NU#b2kbm5fMO@T&NX@x#meg}B&p$<nwVlhLXBx=WCA#mLk4rY6&xO@XSX&FsI^cR~kood@~b19XaQ4yHx%7C`O!+4&f0F9bhtf(d7`k#=D&Z@kY5h~3A4*z?A#M9+$eiP|$E?j&<MZlo|c5qJR1G7f7I<^A;nFO@00@-h2Qq&3$0uq`H)k6odY?7giCsFvlLBc)aUfhfX$MlU@>3p5GL!b_@sJE$<Ypf!p>yqqv{Yi_(W`zC`C?RjXzaHtJXwb_@;DdM5zo^lp5MdHLN^beI!R(G=!baKJCz4_b90TBT2a&9^{cZLBQq@p#o>=UE06}zbaAoD8sZB!%_nF8eML-s|eQ~okIjJ3`^rH>_{f0MrN}(>pLfJ$-Y$)VyhHkxiMWd98Iflao_dDY@tF-Zy>_$zvqmUdaGy0hZ6f~Od;uAL_pztY2^nHLfd`^M!UI2OCPdN#GGd!AA@bN!dtrfCH&LiDGvi~L_`|XT+oxXv#N4Thz*J-U!#y@3iRF;SH@Nr{-_NgJzKb!t^4xpV>OC8G1^OC9l#%a&->ejx!5<q3_9L1Whokb%o<8Lu-`V?C2K-W1B?4G|7uVOPL)AP#RQX$9ah%v%HIliIN)Y{$v_^>s5L7OC0$Hz;(ZlYmbqX&!1Q?ZaGkX%vj5xL;p=<VN;h9vJ`YhoI>>0k09yo(f3y5of;4L)`G=vw*`W+TWupLkkFXS69Qa5%yp(Rw&9#^i2ENHVVI>agOc15eo@I={3pT}I)kE^4x+T$NYS9OJ1GPQn;YiNEqpnI-c7N)`CLHA0+xoWHi{<({TTYYRaauxY_9pLbWE>GHVY8IvhoL6Cp3?APBH9G?hnkx(H}N~2d9hSUGO%qVQU$Pf}ri3?43R{@FhlW8`aMQQe-=xD#9xd@M$X()H94Pnv6QCi|aMGSb@ib4CLVa%01PD~z91Yq*oZ!wArX#2gOdW6`DG9dcM|CjvUq1s;vfr}DP%~0WijXE$Z4DM|5bH&*KYl~>@jk1uTpkgIEaQcGP8Mj^nVXV@7-@Y(n_@a(}igN9*!?Gm5^i$OL<<h<nnP`By&UgE+pDY$(6~#nB+6x4e*a3(R{>N}S-8wKVDi6Hf-;$XHM)DN-!3c!cTK~6KD;<*jo*Z_KxhY+pBEavE?PRxNQt-l0RmgjT8HQJGm9f5*E5hqJ#p5}TX0YXmXF^L9Cdu>R5iBMxjrQ+k%DzJ$m|hIAd!>CcPL8vhjlXklHFY$BM<>@{b?vbD4$1tDl9TRvWgYG<&tL_P&k^f*A!lg-K)(y0%jSK6Lmy;9Kg*Dq&bkPBY4eK&mu=>rA3hQ4Zi09yznXP9+-%d)7dhbSa(-!M#7Uw6VYGF%=S0dHB+Oh%h~9HwUMTyL!to;oz%Azy|5Oz-)Lwx4!qfOj2rRgeD9xQ83z2-dDj^zl7`8vxJVPRtwT=e+lAGWflk%+!4p*3z<M5$JT+DdFJ>Aaw2$@Jyzkptt=_REh<LhfKXsOb@wIiG0GZhQaRWZdY)_<w}n?|ZpCGj0jovJy^<1^Zo{%{Scf#S+O)2i90abBriOigziY7tv~R%v@igSK>SIRDf!fk#}%2kH&u#y4AVR-p{_PCps8c&*b@07-k2NVY+>M&`Tfdz(-YN|@nDuJr8Pjp?ZuO^yKbh_%ZBSe?!FZz!331V@^OJ-*B2F`!#j`M~+nO_zm^V^MhtGVM?#SVT^+Ng^B>{bWjN!?sc?fZGRIqw`x~NHLsXQAHWW|8R9XQ#em{pIn~?Mv%pa`$Y9xQy7<HgkEInT^#;1PlX1h(lUY~{x|tFHirUiyYgz2VQJgs_B{xk2F>BE!5w*)3qU$!J?GLmLfXerh47smFiJU(j>)P>CG%DAvt&1fG*22likV`y2N&?HnmJc_z2o2-ZeE}r<*wmVXC}5+(0GH#r*gT@@l*Q_RK=v)=pn$h+TnuUZ}D}OKvp&}zv-7CBb2)Kr_@s1St{83l|dTG(^VC?clcbPg0(mRd2}$YFm9gg`Jl#rC?#r@kJ2k69unyz>uSTa<)er{36;N8NSc8a)|K|g6Rba}CjJrrClS4iHJ<L-RDx$kHq;Uo)o9a?F49y`J6D8GY^$z!;T<{_qUMZcT~)oylVi<53G}<Bl8i5Te>W$CD}2S;(Kx1aY=yIO+FP?PsM4vUr*5XNlgx^fu$CrmiaXl)!jl$9LdJABLIgCv@;l6>-Vz<mRrNWV4Qmd{`e@6YF0bSa<UC>sf<>ywCy1c}@=1?6$M6b?=r)7{&-PmaDQ0%34e=zH=|_%463os0D2UoY0#ssV5*>^{!>2n59#&sba|zxrq{3p53@z__NLq0(BIJvaRE~W(Ue^#KZu$N2Xm$t|^a}D}I*5rW7i5^p7@uVJ(0`QRZb)J=F{mU*jehz&3mav8D-N%L_@t487@tLvC_9AP!CV8TCIl;trO^Gh2g=zjCLz|YSpuoS7#?VZ_-oj5B>>!e)3K?bS1?LlQh?#-mP_dpEDKebyw{r0ERJ{#&_!<f$h;@hskiY22IEyLmF%4dzz7WZ*$!jxS(<Q$k?C4#|H2}CJ4=OLiR3%e)#XdXahV3X1XHq`IKS6*ajg2WWSV~3<8dH)aMinwL9LXf7iu)qEd?!P+XJhR-dhXkw(U!?j1l!!dh-MyfVWAIcz;+49U~A2=+l7zddmf`yB7ba(p1y|y!X#21|1y{0SwK$Z3H^l;@d-s+2s8@E2eeC@qtKTEY~waL3y_1J@*xzXa2lHAV`Bm?sZ)q;5Y8h2z*7+79Y*@6wovr$uIP|rQ9~sh=aNps5Vx>A0&1A{7$^3GDy?kR4~KqO^<uMaC^o~kx|hsS?0pKm2uaCzb8nw?G>sYc9<m9Tu^}~*pH~9JTB(WFlYAT50AD(F|i9a<DgBT`ds0rc5EP(aqm-ByFfay2nTo5MG262($*og&vBK=T?{?+ZeL8)0mC8{6(nGw=nv9xxnzvVe0RctrG%l{7+`SLzy5b~CM5(va^`&%CB)yNJV?Lxeb>_mt6J~^$5;G+4E+y7iO-R&;uEJ_NeIO{0$(6S(zOKE39LH+g)jL3e<^hO9h{RHom(rxp$R!tY+z%}GrR9MEd)F2`>n`cph}s6ru~ADc?BPM$*uQ}9Pbu_phOywr2C^4NSKs%j2ZB)kn<`9y6RORT--}*hm!oUcZ;ifKrztmo#%xBX$*4IKeE@An6GW}#dJAKRjyq6Fpy&aC7oWvazGx3*?GCMD#5|<g%g*3nP^k;P*`mdV0vcc%Q8<W5y{#D<6qY~A47Xn1GpVKUD=hd&qH3sj&0LG*Z+ruNOk(2g`!Ll?ZMYBDV?SIgs9JD^YI_cELw;};Sb`3zY^N{`c}u}P`Ip8*aZ1{t7HWkW*&fDxSo;!R7Pd@5K>VvcqmBx&N6f+-;~u?kk}34yeZYI!En-KZ3I7Jgnp=5-AiERP;xjqH$*CL_&a68lBfMdqnml=M$xvO>*=UN8mFT-1YX@;bt5Lsa_;O_P39EybaIc*6pr0NZY3}bDPYcmk~$bM<!cK*4zz$^0URwA9T>AjV>GPoy4ExbY6}_n&}X`+B<#Tdt<!RT3wuQxxZ~beV-?zI^J;|65CO~tN!BMcM#clt&U3iFRIG?fGpkty;C$etQ9QB+`YdVlSXL{^Av_S0J7l4BWx=R8CVO#HlYTjRwvEMb{}RAZL>`pxP=*6L2WYQZf64)xTVUx)qKFh71Rrzsc5WCJK<fA_6&eslw!)7+_lO8e*MAE=+Si&jkS;xA<PTl8sq+-F=)-zVDg{)qF3_fP?XP%%>i!lj<l1BDAu<_0e^h!2W4O+sw8Wje{vsz*1`0DX$$bVFK~#|2M;-koZ#N$2+8&N9LpPv`@!Cp$AvL8723QZ}Npa?=)ZO*+bW$Tp{%_zGc6y&#b%nR7tX5QEC6ikEv~bA%wtgA)S-hNC-r?iA6mzVnMe35w(y+*n=&_ONZYcFAEJY*xH6Htq?Yx^kFaB=EzQ7vne7}F_y%<P&7U0`iy|(QXovs$y5cg(M3O?A^G}`%NlZ=MP=PZ;jV}&hUvY+NBhtjouRON=3GAEJ{p(E-^KWCw<!PromIrCL=Og||wSoV)W6VU_zPl`NYNK7s~`pAP~C*^XwE_Ok~5-_b>Er+{A{k#Hh`Z*iHUpkb@iik0teVE7onFoHDnYE$E7i&rgl=(pdx7JZMfZ*O1-iBLLjBs{4^+Aq%cO=$Ny%hjCAqmauzY(Det1*UNU@0dtf07P>Na5Q;w;4bJ#ZG3{iw>KFd}g#eHN%%CFeS4o1H+TIl$sd#g~Cq+2$qJWq20aZcyo6Afivtm?=N{mY2){-9sirjtb_beLJy^X9oHtN;O0ag@}G^=KldiHo1IfK8kV?Q$NtSR#8iSASdw~6d^dP%H-wJA0sZHrfp$i<jl#NNw04XNQGy3yRDx)`H=<1Ehvi8SdLMsqo;7wz3y3!ifPIw-AZWuXa^VMB5{Rwf81`cdEOchi+Oi|615GIQ;ToY=h+hC`rmFb3$yk~H4=zjLTtc{4R7=*Epd)Y|#%m7v2xqFdD&mmFoDXI-nP>i7^fj?q2vQ;dO$tagsLfK0m!4?ljO3gHdA6sHQG}9pQ`FUhZ}1^Lh0>qvj9E51E33R?#ieK4+^2z}#;FIg9~~N;A&fjij3{L3*7RG{%iQ6Dxyx~f7>Uxp3BH-(all6{EcMQ#c6E1R-g?}ouL`z<4P2Rb6!Re@z;YCP+S0Hd2~~oBc;XdJ%=d@xw6}4PD(m$8vk)`4t7Q7dh7C$TGbnNnX%}^13{itl&I#x7G}@JP_=LH1xMI@DW(nNDu<A;8n;=8IJsc5k5e06Tw|ekiG1vXL0Tc;2V!KzF)roQ)Na7Ga@7RoihQ+d*aO&0SsPD+DeGF99%rmtV$d4ucK{Ts}1GTp@ezNr;SFCm(v=?e22@J2BDEJCsPDj%Rbkm(Rr`}jg`hXuvDhspld2ou_R_TTFUbnO%or4;h?<MdQ*XF;2-m#Y}EX@cQ-VC;OMvdmkaBE@m<xHOecW+d;g-s4|4>B8cDFRF3{i1n-cDEhy0P3otF}4Ox@sLx0=Ju|DUg)Vcl2F}H!F5{NSa&lnK3J`BdTAF8D!C7&UBsFTck&*nM*=>qA`QSu5vf?&$x+(<l5a}o2s8MS4TPC2sS0ni8kBPlK9;ekM0D?^P)-yydvl2H6e*wo9qp0#JCIY05;1Vzq`p-zMP2Fzc$0Mv(>r7!txzQ%>N3@vXEqXny$PA5t%6iur^>IZL{mRPDk6ESTC7>{wKnFPZE+z%=ZLjI>bnxv4~J+5?K!D7?s)GR_w%+eCBi9JF&K0RCoh=A`T=6k!QTX|Dk1e(w+5|x8t{~$sIB`}UcIQddf?R|C7%03wH)|6AwA82(*c-i4K$cwiH<2Uqi<P{gT|Punh1J==pGLGe;RF~70|Y4d|6|^_()y>2^+7iRBbZ+o{M=+5!AczBXW&aaz5hC`zn;e-_GwXZGOeY37uW8M{X?8E+WPw6)QykxqF=wT(qvtn!2)?<ZxfAMTZIZaHLPukpf%(mF|yUpryvD$Dde4zuu4){g(b;I>M*`k6gB!UbPGnUrm;UaV(;axQh((0tl=*)}g!MCGd{tC6TEm78}7{#|mTywqPiljXyFhuo<xCoJOt63p7k-Y40$^TiCRz@OTByFz1lu(0zC$&pJsDib2sUm2+#Y9jO=@Z%T|_L`J;NBaKhpUK^KSpQjOUuO2?+QMa9^fCKNzFaYcW8lQv{;|orl*fv$2x8@Xq)pFFpDbnVR)=+u^-02mdKu=#yJ)p;M>cq;yYhQ|5O;w~!dLByQ3DY8H1q6DoPFvSJ-hfHf5GzvO1AaUA=3~VJK%Mwtg9i5LuS@)ixIPj+VyP%Wjffq3dV18TrRdYVWaYp(Hu_^E#|FM`pPpHzW(?EyldLb>$~zi%Cr9O{2Mq_!8I@86<{+)bRV2Z6gMCvJk}71^Z~@PfI*4I4R?>G6&?>ohbBVF43}3Cb7%8^Bt!_<otQ{2vVAe@)%tHMUv6w|-A55m&_b7lvEHM#4Ryi+6h5gjcC)>|Na>-3&aTX~8K<(U~zc7ZA&cn+jJvvLxQOST;j-#&9(vNJ-<>yFiA7*})Mo=j)6}ZPyjG?I*MpX^#i?ss?X8mnt&=t2a(KbYpn>tHS5&JwPzdnTZFkE1T8p%o;d}$;E%ub|0>xC}cuUaO+TWulEpu!?|K#n$0;jc93nRt92Byq)W);r>Qf4SE%3eL_*Ak}sNxOK=FTaULqT*;BJeRAfQo?{~xif-98F0x%LrFRNV3?|;Gx&#KIiuWXy`u_EVe&1_0)PV9_P*H*kk2qC-0Uy@%LU>dNSx{<VUB>Lw9pHZ^8N}BSX{5WPPm(}wC`S6*Gz)rjAPNJdb5vHQMyoGjQUWV;uDSsHH4P+O*1xLN-<`6we!Ecbnm+CKx!IFgPcG?p4&M-rEcR8P=8YfAaPaJzIVN5E*vIjiL>N!lM^|9;8m*3{p*k>Cc04PD(-o(tO@Jf2lzvR_mdZtJqV4zy*c=~hmN?hfzH*c1FqzQM;I@MCbx2l)=D21Rop5<8KnOAoC)N(pOwK-`&uk~;iNKcwky2GVeh)KfqS3D`o$P&FZ6Wu>!=qkn{oYFOCUTEZ>%Vdg{HXbS4_<eGm3(h_X3#Y@TqHyjwxZl&`-uA*0)iaClQvtV@jcPV;gySgf2&Qnx0lu1I|<r)(L)EaVkMr@fQ->G%LFU=j7_IqnX52GE6{cA2^@S-OSy4>ldbVID_Z)>CI~)~)jT_KI9m7<wAaMJHyq9F)ghp5uD1Ss=<%*-h{6e&?0btRSP{<CKF@@+xKJ)ut#<I)CqQntl;-6M#eL9<yF54zsN&dzc=|1!5Ao~U;Mj;{GC5xYhFl+18^)2I0K++cJTo>*sg8S7HqGrMzpQ=1q1Z+!7}dszt&%Ig(-uQh^wD4py%jTuEbB*N94eBrp~PYI)2_E7<Qb34Z&*`mp6wmM%ClA+2PL`7_kdOfkd~&t@Gin0{MGES)i@!_ie#Gd@asAwb~w!=37`>ve}^QGjF~qQ3tG)-?K%6(_L|C=!_51&#}x%b>C+6h(2~j8K-j~96r(=77U2DvHqB3uu${#wKR_haEixT&>9mx$ZhRFqj=Q<c*Hf9`p)2y@MO!w7JI@Ya;%qP(52Q5rbwHt;H`)+Dr1o#>iv5k2*&jKGP(q;DonPWS4#oZ!jbX8&PczeAE1p(1RzdmnCk!CVl!tLTGs*s|(HN^zR2zV^hX7zxsxnV0_ZaWgaFT?AF@>BAaU2!sC?7UcVB#?r^Wxc!#$Bt>>p*LG)6)=3{R8)pKM8787n;1}O~$n!9CS&Yg&uHv^@OB{ARhfAao)Zf3h1GxDc1dVSy0zg5C&L?k3DMTd#Cabw-;uRrmm%>m$u3(CX03mkod6rzcT$&>GYpO#yF;V0}$({C+su(2?!aV{wwe@|9S?+1@;{!mto9Ed4%7-$RR0C5R1ivf~WrR5T%>0nuMJ%w}`m5Qj7}ll@bH#!#lGIUS_V`QljoZZkEt(0@HTAy!mz@rM#YH<w8W#d*=cdkjkwIL@GyPleaR#wi-po$9}s>+#^}jhNK34kJAa2_TH*Tw}`pG4wblPNIgL7XJ3ppqYVh*&{Hw(RJd10u)07Q-L*US)f87DS?KEPx-5DO<8tk#W<Te+ci$RSqetvRoM4L`c8Cfw$+2zYx8#W72<w%bG7p5glz?oc%i8I5Jf~1MUcJMxpl)pV>c4yca;dG=Y1Z1<p!(?6Nh~3xjn!lScK0FeZmB(;2k96pn`;a~rWgSC{~?;Ue;S`y1TNk&5z5HQn*#av<m3kuJ3Ozpc5<&VWz)TW2i^WX)HmhK?RRR!kW(U#@`P0@6X#sk!LG#@QAP^oyT=P_ECBk|AslQ)eVzGv?xN7jHhTn3B|#tN6zAh3vHZc#Q4elk*4Uzazv_%<uDONi&cSXepW&f-h%E(B>V<L+%wa@%EmpESSv78qj9tVk#Fti4;{w?a7K7=8@gMWFwa>ixEk;Y!XrEb1nEL1T{^0SrrI-+iLYMLpc4WTEYyrI(R7(fALhJ=A=P}Lf!wo+*x!0+Z33j?J63LZIb37h%foj`EmlX~;&86POu{I-}2eal)caI_1MaNdD(XxZw`_2qwM%6o<u<)sWUNtGau+V2jeEaO82rHpZTWY^WQY~so4^5(r@MQr%)W2IY+wlUJp>`R=OAYq0Gia`N`>PU@*+YV`nqZd&bGNW?pn4a$mTQUYF~-UuG~R+pH+oxh{;jzR!EmQibC1`kjG)r)rQRv^3N<E1ZOw-`HEC5n0L9R<cylhSmGN41t$D7ip8ZlS&@9*wrptqEB08@3%V!Mld>j>p;hPgRi76H?Bxj?Y6*Bc?pf4DW1`wRUWYvow6Pu`f%Zmb0!hz2GX4A3ScojGHJ>fw6lp#%{@nT=bo>oCc)Cq;&hPGoVrlyek&iG8|-Op~wsSJ(&v=!=S^=-{wIr1kg-4zgeXO~cJL9j8S7itj}C!cuoT)$_J=FDHX*cT$AWL6Ks*Yv?frG`nF{$UT|hSMkLRK*p7FZPANKo3A+^i0UK6QTX3rP^XRlOG#3!sj?@%5z!GKl0badd$@b(~4v+z~!4s<wQNeWa>Q3R5yA}566APB2ct#2X7Z9DH1`_KU-Zj40F-c4h~2IiTgU*2|C#5yOaA?!xEqpC2x|ea=;dDDnwZ&qusI7=nW}oS$!X}QQV~>VvlLbF|b#Qmgk&IfN=GkwW{BSqh`F@<HRudqNQV2aAV`X66JaVjBCGl`(fJw@Bo_d%dMDO+R1qRI(0|#*mAU20d<)3Nf3A?njr-zHFwJ_xKlgA-L#LMI$v`adRwe$eO9(t0c-fZ>tB^EQ|L-?vbXSp+0f4fv63fhYz0rHWe71=5`ghAMSPEGin(~-zE0xi&O%CA4zf-1v1N*!HLq~z{}@%R$6DlGenFJhBYBK1PqL}z%-Q3?=cQ)`BoR1)e}XZEo=pi!IG@@|?4)8J_TuY*wwS9d+jI;Gsh>#X;I{Tv+Q0J~r;cks!!R)?5AdZlc1iY|2hU}U(cs6U8g*`4g;*-%rrjM5fi%#_WNd%W^~R+5pA+R`6iIhY8^eAzz?%EMI5AWY5=V82_Eq_&lh$b4hrcBx=q74%jY7DY<rwe0&YdX%&GQBwZfGm#0?voJ)QzQU8vK=jMAsq@9ARElL46c{x8>BI`$=a_CmDJDOx0uc8!z|bO|_TGD?u{R#-@hJk!19&;wYt2KC(up+dhX)o!%fZ9On2btb|l?oPi`7bw9*XJqz<=)2d_QB&grkxBa&#|EMIi;<6O?2}UgUQ^hWW-$hT5i9m;eQjXYUKd)x`QZEz6HNQ&96Bc{#dw^3DTzOvqg0g=&bE5DFwo8?}d?#kzZ06r5`@Y4PY30_QsJ*M}T*%yX!$GKzDWBwA371>jlsI43T6+}4rVLZIp&Zud%|OYpHwy&IDaPbGa?UJgGPL1dtg%@c#w@0oYjzP5nSrDqVGw7Xq~WukL>B5OnmGM$mhN;;qrlVr7i&(8p2T6jD4eb~LahF}SjU<OOBhy&a=)l7*Lr&-M<lom%viB4aKb`_cQles`a?cO9L@pvAYTX7DNmqC?2#^&$t>B~_nYeZIb+)Yy8oq;rwi4f&xhE3lCZ!+Q^X%Z9Oe^#gR;v6(;k#RiUaKcDXoa@#;rK78CZ--jq9&V@QsS27t+L7B%g=tt<GjtkrKfkU0EKuE_mmw+eP<T@tGGv;K7Jmuv-egCoXB9WuYY2ubO4#KbpBSH!N9`y2^M-4yJ-8R&|!dsMo?Uwg1~^<>3`l6nZ=t`JODj1n{dov&-QIfK_`)S@9+}DOG0Fzf~TvYw3nYe$lPe6(s0q8z8W68j_jASwY+MkfMw0!oyrdC<uif6sIqbMHeX|ma32GigwYJ3|Bk>)@4cMXxagiqh|=%Jg*qtH!xq7MtgTcn#Pm+fcVv^s)bSIWrS;Zi(-T2{Cu68qqQuDPxdq^jK%cn>2j5J&1$nXh&j`(&I;>Lc+P96JamH2@Lg_M6`v?h-$F>D=8<?HhO59Mjqy4pNEvdaZO%r*AnSd1^~}XHM}Bg#{TT2WbT8XKkE$8NgUo1j*0#KqfQxW_L+I$;gGo@=Qj%DV-V1_E8)x$C2igaIG4L*~3y-Jp)A7TlSZQKZxWLjL!|l*)%^P{<axY#!r3cG^4PgVOSlPPaRowO8<s52#Clkyr`BAw1k*6}U)qVj8UStJ=ikE33R$2vq?+U&Y!2y4FnljDNl^NKEpA~`Qq?R3{^DNA=Jisl&VdeUDg3u2zbaYH9_G)X^D(TQ*udW!-L)7EL6UB|bh8a4q2AV$t=n$w%J}1n+8a!G!@DQCR1Q^&Dp-d$3ug~<$`mkmyJbQ_oyIUOelMsfxh##%Ij1skx)mt2tB}wxD9!}Udb852LTB~uitYv|lAEa=A;u3;J)%Y+rYFrs{8~UZ2j!U{Y3{50-<4zBfR+<9|H()7cIx|ytKPzQ1_beKnoJGkoh?94;#TXQ;E7qBySc?IIBWgSO1lJ7_g(YCu)7uwM=c5lnyIUk|rmjbtViF!1+2f7U^G;dNkgV;nP5k$Tzkla{vgn$fp0fG#e@WYIG&K=3N+I>#f~TX!p>yAbx%9YgmyeTg6%lbRjSX&+P)tjqtxqVQCsxvf=c2g43@N^BgQA7tEbBJ(=G}5RTj=NGaDqxCfW?MjmegH}+0on2rrDSoNhs`x)Y?{~cU*Ab9Z2Adc=sHe2)m~PXqzgdgT;qeh%1hwOqatk)!$`xX)Nn~h}jgY>%Ax&8emKP5>^)^hXycfpS)h)HsP{s(YR+PT{V3APg-=A-8xYIc$F}UuD{geK^O0(%Hs16*3m2f+x%e`mH1aM+c8qPYKhkmU5>jxusrKM+?Rq`&d!SC&gP^LURQ{0zDFPCY0rN(6ia~z*HScTH+L{qe9)5Jx?uldrGb%DMi2;A$m@p~y?a}7KvZZfI+XF`D|81rLjqYHQoBo88sOJS6>oM0l-`KXb0t&{@Rw}iP<j%5?+^Obi$?tFT`l$~s5_{_$E}z5!pvQ2av+^&-Er1)jD=>7A%KWcHnADj5<PvR_@S@q-oU%gk%^I74J&0dBhij@c#yh9d#>2{L6A+Y68$aB2Nd7)cpU#J7KrKj6k89pKkpp8K&mJ?E4<qm>YyE~CU|k*!=UEnZDe>MeOz<)Y0&S1uvym@j}BW3#=(4>H53Y!0`mO)U6FB(Kz9f^^VN9=(;XP4o>|m83=ar=^~(b+rSkla7eeML##p5%PB^~#SxH?4E!>lO_JuC@;%Rz)Em<pHA^?Dpr}@tx5(9MLw(z&<o1&{=hNq%bE!9-9dbMZdb~&J^IF&Ik-%o?ql?Hx-8KqKsF<wkGh7GsNbJWDUO^QX61TqpTl`%10dgH1G9ILi|TJ)zb{9sdwM#MYK@pb4v?1{>I<vN!7K$-c|#XiR<>;*O@wZ}_**s-gu^agm<iKhCBMw5ZhBHEOg!FV34E*O(hRqAE3@x;AJ8xcwlUs4+TCwIBN5`G9x>7B3{LY8@Muhpp7HwFS@HQ)}_MSSb2!-chrr5t@RLLL$xTzb!smCc<o_!q8YuH)VfnOg~2kbbyi=M;OfB@rP}EazFgXj{S}^0bsWcncC#FFz(OwujUEtV1NkT{%u*Up$A3QZmC@BobAfNhziZ{AWFv0FuTuQ&)jkX@wSe4LrD(C@f}27|}U<Yjt&UxF-d|eJ@T0y5zro-JZ@2QiI3)b<R6HsHOblJ8kQCjk3w~G&7NGh`~Dw+0K~pk#w6vD>VQKr(PA1q^22A_NcH5CTizZM_ubvSz!tT=Y|imrqeBwSbJ6!lHUVd?5vJP68L;F=}vWLhf%+7Ow=vi)pC>-YFpouP)~=6|C5=&xEcwpx|P$LXmZD3W&(c`lLN82tF;Hn)rIcKdpkF{avFV8+E@0ustwhkuTq<?{#0SjqM7mMvuCp^y3IUb_NSuR>9<Ua*CMi)d5vNJrME0?oug#8X2Bw1LV#$|a|w+v+l5Nl@mxp_HD^=Tpoa$M=N?6Zl`q=4xx*N)GS!6qjA-(&+ywMTn+NRZ%2UUAC|7xqW`jMol~SXBmFf)KL8Py{3K-Lq*?#{#yk-TtT@K5Kr^-BmZE*%$>Q0iFB;d5xFFwo=RqGR0eX*^x4ekgB;7L?;hmmcj3@np`0jV&dpPK60dzGng&wmZo5#D}zc239h;nUx<neYpKu-HO;%MkXO_zsZhS+)9TIw+an=E$LitK*4<7EP20u_RL3TNhDdp(};E8`YX6&6qN4Yvz8*{hmB0-Kud^=~!L{-b9NKUA7*g`H+EJQ$j<|7wr}l0s^~iTw9lSqq+{6+8&~&@P^;_)R~=-VVei#@F`xcVcWFn=4nGCt-q;PuGYl20q_EGR(UWx=evR$$|`@><TJm1XFuKO8C1Vqq98Lq>NxNwTzsq>ti%OJB@_{1ED>Tz(u#Zmwgm{Fx89t=;Nhmm^wSB_7N3(CKpPBGS8cM_54z;PJ_hb6FB^r*W`b~TFSrYzS38u)`^OK&T@|WVVY~=TW7=3&l7|rd6I&}i61&4}L3Hs!n9tmK2PWZ5xYTtRWu)aD<4k*&T`>L$x|H)|WP~C2y9rN4u4f(p90aP#@A{D=xK1I&0n>A`9r28SH67M=K==Av|16ZEg;RI0R*C@`Q%+YzbNXh$K5HEq$Z!bxQfP0URe|4WzvM&47|k!Mdk~4BmXGD1X@>P@JkJrrbCW`6UsJJdeUB&FUO?=zzSpR1{1mCtccJfwER<L`fFBT{`>Yg^O$_hWUkIIzS#^*$;J~(qVxVgRFJGq8h;!ZdbT2o-n9p3m>bY^RuNAvtMJ~iSmxW?;UMq+-qUShYpa0cuV<)ds5?^7^xMZE`TZK!*3}u>B<QoqtO%@f5Y6EqB_W%18L^TN_?<6wQhbWF;*#ifx|NrJ4*=9;RQ>^3d+LbO+BOHQ{@6SG{|KzX>5yqMD^gO-MWoDCIa{3JzLED}^)Cgi*FL3*nSr5cZd+uFTr`}7${D_^NjkBijTcr9&EqX4ujS&RE(w(A=62fH`m{6nxm+K8kK;_d&05X)b`y(Uk2F`KT0*^|}7B0gs|LjIl;_5WB+@T8p6{mNzOnt(fzPi5(M@-R7)CjR|K`oZM(4K}9-&-dfxpV(1xfAX%Am3PFs0dxsE@CQZwWH27k;uO($vVzlaZhU<s<e9?nl}=;s3FPgZ=ymrKK`?H{M>S6-=+)>?v_71$~^A3d$#Ju0`@x!#zIemr-eo=Y=TDH%0l~;SizK{QFLU&l&~sJLSZl+iL&$=ktSB!eQ+`n{J`<U9P&{oMbw8fiVygAolO2E2M`?bV&ERD?@c>25SpUewj$biLSD9=%P*t2pF@s_@?IusGt{8hK@X3rfigGMThOb72;7462Wyyks2hGXK9CB?<^5guyG78$VePvAwWx)csBFDfk<<-QuTU{Q1TUQPxv3gTYVP#YTJF0r^En@Y-CWpSq&B@g`elxT0=%&rXCI80g;^QCSc5~vlOJ81k_kfF;+IfWHquxt+lAXBpcu%Kx*TK&&$%JLio_HE!!34fpn=OG%H09fI&dD~jSTW_WlHL+ml7`|jf1u+@SwSO%livVXho10?s<&Hpeg3#q%i*bh01q)TSU!j|I}kEKrI$j+Lk?Dv^!)3oV8H#$2b~r-Omo9+9FTUNK-Pw|H3Riw|8%EirO_T8CFPt7+4=^OF0Qz4hhGckgd+C_3Y>_sGE&WbL(PMSX4?28h6Lm`sx(RLjYc1`BIMmu$3?()8lU}$a4v0DCpT8+(Ti*Z7v+K12l#RH;#|nJ8os=;elXprwZoRV@235ZD!61E(5jB+l$d>OPk*}?zJXnUm(173A7LOFGN9FmTp1W1FmR2Gcm;W=1_Oi=P%U-Eg2V!y#m}#0Y1@ob!|D8-XB5ILz?RiUtT)EjauM@XRjfo(YBfZA-9`X3er$F6f9rYXhb)Jyt23$+e*y1I25>(!e=Q6gNT$1thR$f)=ca!#f&X=g|RY;6th|6n>b!JrOx;Ayt4X^mAltaMSRy8Ycy?zWhAj1uW?V;)hdgke6ObV0M|#BPX=Rt{bY5RYJU#HIS3$c!;Y0_n&xG3ijmB)+4nzXONIxHc%uLn!Pn;yaW?sn_hZTB;uT+DxZr_xLzLTrUR5`jd(*<aZ>`sxxI8HOXI~{thWh9NOS7z&gMM4N4zl<idD%_c&Ogsa_LgxYTo2@_N&6CcU%W7xktQ1Qe(b0(aJj~MR9$IxW<y>#M*ojHXWNYBrkKGJNd-fJ22C1RRsFGX8c#_nEUfu`|1g&G7rF|y)bXY;(3i#m4t2p&S${SmH0blLAm<|okq=Q&fz1~_5r^C!5!Bo-Huy$2>#>qaaz2GkABU*rj^k0$+jSy(cHssck)7N@o0*P3iA<iCHo|^i)Un4pKbdD8gYt9;F}lTZQ~;sytDVWAibh$!c0DRQdE&rLo#4)H)RmI0qLw(PNBWa}2=eYP)&gx=D1VRAU65I_9P`3w>zTdJ4su@scx!pNl{!P8(e_&h$k(tghoo!7#~$a1#Yw|vzN|fRxUJ(eQpqZUuTkxB@W!v&V}JTJ5iyw7QlKCo!brF80yaJ14Z4pE`Fza)^$JAgfjtpcM6;cXthyZCI-at(ZyW!n>*`bPM-#sef-;o95Ww>}BQ%0Bxeu-G6@^dIfi|QiPD~5(iVM;eQ1vu^OPIlW@j(yULFUkcdDe0y#1WUxW05eFDy)4k-yAVl8rK{gVMRxC8HHUz#-cEgRMdxJlvs$Ry%@O&v(9@2a`S|_x3GOLX>eDppz78dn`WnMCO-%n#0v#QP3S8U+(wcNsED;q7f_hntEbL*$lp}2VI2jT@xHXcnHRxg*1G`;BqAxP1hex4<9gxIg#D&dNk7P|gxk^W*$VO-&1IMaL}}wm&1r5B`Gv@hqnt55>2OhM<h&e5g|vIC0Vj8)A`NcmPjep1yH{H^D-!i*?XP^%?uYb@Sg(p8P@o3ZzHC~~jpLAyNh=%AD4*be%+DJ4IaZ-)*LoD*#6nSv)qG)KeX7JFCSxdCmIcA1;R?Fn!0WClSt~k_h<h`hGC%`O;x^oAujvc(B&{3(Cm6{63)1Cq+cl)_p`AAUe2p-<4<3wr`s(PEUivY&&y!$2o>%s{A{(+H==&s_aUpNc-c44rRBGpdgXBEE69MPad%f&1pS;Z<%9BcfBlVBK59xA{6mlQ2Qg!|JSm*`l5_F<uX86PZx|__XI`pM9PbYUu>>Euz0mp<OD+*`0nTa9tr~?+5g5W6r7}c4W9GktbjOSH=Lvb*e+hn(XlrGmG6bAGHqajLg>l|Spa$>Mt@!=!&bCzyz;T_>@YbtL!g*sNd;`{_O4ua;ek-|=enz>5k6kg+st}3euxW#hFL{k7x%wF$sqe;k(b$Fmmuf>yCi8onrB0r;yiFJ*cFalER^2OIBnglYV9$(dBs@YKPbdIskdN$KW<7jvRDuWmy$uGbdL!z3w&LH2k9z1hNqgzvdYOB#%8Z2aa%?*!<gbQBTz%Fy3Z6P4>VdX5BzQM}#)j!YA6To3S0NsVw)BQqp&XEgE=K0;Jx>#}zC74skP2f%8H;MwcIKsgc5WsHYvNPL$f83w>EcMx5;ie)_Hr820tzhAS-GybBINc^#Mf4xFck^o-jA<#SDxLKjQtVO~4O`i7zuLAfP&UdFNz!&DC4Kb7@XvgcOf&$n#jaCmUv^7fFNf#3{yiupCC<*c@_<qw-QM_InYe%Lt}POv(*+OLcsxNvus}BgZ)f7WemI1&@quhFxSN3;rBJ%#5C2*MDXd&5FFHI7Wcu6XWOVGC?E<jSvbbEs)5DdNUYU9?fezmWQb&InEYU^j3386>7ex!6UxXWiQ@p(Y{Sb7v7Pw`OqWG_8u9HJw{7rYgZiv&y@3YOcE%wsF?@4FpX5RV2H<~I_7)CJ67Kdwcz4O2QkcQ>Y8TGEMi#B+}oSOvcet7-Jv*NI$_;Ok0gQ(qz06B}@TK5;;7d=OAsoFwSvXdxy32g0lH5`jGs{WmFbi@42sOfcq#v?UE0G%r`P781#j1bCZ%xW&`lX11XesQyh2tP04d6f9nRuN|O@>VtYV+0*em_zi@H6)c1T`Uuw`n%I@ZAqjO5zl3J3CO%5i+$kveWDU=^LkrBro}gDSI8%|npCutHwycnjy_irZI3STV=atHwBLFe;o9Gs%bolR>nY0CMc&@ftRzvoS{&!PTme+&Y4QN4Z=ut}2!o;3ziY<lktq=3*|Fi!S2yC*xJ!;YN>sjZH^k31OJv+i)Cp|srE;t;lxRTWxkvLtym?4ANsfRzWE)DIVgc~a^3PJ85-klP80;8vNj1sXn{H{`IF~9MxDxYgRtarjKYCx+H0PCLi;L)%<Bj)KFn&>(e`Ymsm8D@t`mDI+9|Ud~WG{gUx&=~*uWDM}GkoMiegX5+wP8`<2htl!`*1($AI@cC>jAm;gt;6W7W}{}7y7T%?Ar0uz7uzRB2Yqz!?bY^RbAtP3-*GXAla{mF5{%L@3P3sFe-;Wy&m@^0><L{U)>Q!gwH^nS!PeoLycc2Qegv(ee{V224==0f}@g(mn2?F*KbQ;@MEc$owpnrB)OJM@K8aMc=wl(xxV062!{YSfUL2~>BO2XHq0mHygEFv-mOn1+#Bwt=D%38a6J<lM1@OJC5PdY^tEvGXUI16{i!JRTVH`;+hC^|zzxL*iRdw5O!`vZ&Fz9E{LQ@90}vb$nvlN=5yMK_dQ#J76J+XmZQCX}YPv6y$;$$cpUgLp%S9`k*`<m&W><Nwd<}5aH;5x=fDNN{o>pe%K0r<TGBEec#s0yZA}vk0Bj8h!Y}~ZHkff#OC}sWsrVF0}&rq2VuB@*~Ttsi&6_rKMzj%rFLktEjlCbCU!Z;BgLunh;*_P?3ySU9avP@5M6CW`H+l;rGhxQf=4+iaeASlv@OF4jufLxGi<tW+6lbKDOG8M^Lx98A|Mg|^0|5GxhOG2btk&<+)&@?2y2xUw+kwXl95_+-r-7rsw!PnIT0@^pOjWL1Tnn{<=D{>%^dR$ZhMOtcH`K~GIB6a`gGa)$TPiyq2UW$+5_n~oYoR;^I!va8GUxbay=}0n3{<zA1$R4?@^mjvXzB|=T;I}5jO1ps!UuQMcyEMWhwS~=C<`f~^o}eZP&GPr|CyZz`tfA2Y64t9f*$ImfOuomy_?T{N>vYrw#H%-Ly{&B2jIKM?6U>!nv5O!A;taq7o8SrBBsf35l6pIXNJ^DmtMV)Zg;y67LE@j#o3X`NQwyx}aJAB(3`%KT;V3taAPi1?FwauMK*_>KXeM%9FAbemqqzt&K$R>R7p0gtFv}SvuZVaI0Q9$MiN}c!B4YJgcE5wx(Q+;Q)CCwdh0Ov|AiN|vF@p$eP6lWkQ%{vsXtg84INg=g*g`3%SH_@sZdIqZWA{IU$;25S^kMn0&|lSo!#5l_Q&_f97%_H&wDWOus>ucfNAE!KvvXJBipz!w3>fxv97Sr833sRbqSt%U(fl9br??CW+-D7y(=lMC2(da*D?3_z>XCC3N$+e|5zYY$bpN(zLV{CIzOlN-^uevWsLh%HCCQ$~EywuHs>=uxcz?>>V52{Xn*czhvt)&2jb>9CTbxT*eB9tX4Ba>}rS@PR@%CfHf-PYmAqq-cjlBt2EPJIXJqcWrZo|M7?CakAwKZ0V-Juf=&Uc{i9V8+97`mS|^;?p&k}B7$!Pf8GLwn3Zkt+a48Poa7BD}G1<T9IHrS%zyHi(hXe#o2XphWT1zb{?;A_gqUX+yMv2k(<Am6vhijszZPOG3{92e`pc+i*NR%z{y{&jR{l-*86hF4nQcU0XK75D>MyhZ!+(is-6yTHy;*ll>nnSMsvWNVL*b*1j=Ni2%!!CqNQvC<U<JOpyaXP2{@xUd`(@5qNYqt3CzxM^Gx7a3*9)<*vbusdF(WLz*b<&YNs}qvY@ulR#ByFIpTaio~d$R>Usx#+QV1lF2Bu^eTVNE(MTEKG_{lIPAq&NO8*d__&hv1xoqPKS%3j_6ltU^<bUesjZOOYKsBQ2TuH=cqLdix{hH#Y`tTa{3=290pV)_{~(6V$5FE>6(Iv{`D$-OQq)j86n=a_#$QH_D^`&`PRjk;pj`oV5-Jd3<oUQfAB4Eetg^27=)JBHryBi`T{c_uPW1}yqI3aXCW?;Ju%7R~iXenY-E>S3X^><yPuS>5^pBwgbTj}dt-PZ{&=@-Slx+i4dt0eFm=g$uJ_SAQB6^24E(%YdNP~*h*uelQriyTH<N7|bEEe*<D+v;&;2aH?J_xD<KP_K1oX;8}=vUWQXlV-{qDa;tStR3!75~RBg>vPbQQOyvb3&~1HaeA(&k(v2Tl$u8Y-NYKki!mEw*~&Mat<tj%T9FTkzux>C^8}gKRe}*+$hDv;u+jiXAAk8r9lCGxjJ<q`|>Ru(<MFhTX8PpUCB|fme<_8f3=2Eo{V6S>NgBdXLZCNO<Ygnq&#@rm_G%6mHGq;*mutdN;N%JoRUq00oE4@FX{!6uG|L!iPJCnRbH+Qh<bP71hBMGu0v|36nZfw`c?Hdj-&@@1UXbTLoehCbL?-PP9h9WJQ#Wf7`&{SwO`Bl>As+@WOL&9q_*{->@PF4uuII7s^Mh@=e_N>qJ7G#Yo~fdDq)Z43aF)CV2}Xa<calM9WJ-}&DOUjFnBvxZ)m;9Ty24wWDy?Wdy>G-fm^-+B78sB-`5DZ2u@CvfE7Ygz8pDX3a~FZvD&V>24#z8!1_dY#uyL2A}}hYOVog(@;2vcB5<EZ_YVWqn?%RWz)hYajhmE0uIlesS-C=}PADrD0QQm(n9@V!lK%#I%;XtZ=3u}MU0Ey-UUskAWHUeFgyo6?Y>Ul$*k0xEHQ{Xqt)uZO{#pDlpv7(0It4xY(963ITcb4XB5p9&#B&@N@u}E29lnqeFg|PJ?%(+^=mvJ#N)-CiBr8X1z4Eg83cg!*@?cS88B7mpz!RUN<n6<w&}m*eFg)qBCEf7-nP;sho4XB@L%#%bmQi2=4B{w(&||ic-C+#d!URnB=YW4-Px2lP$Lkm<@b+>bGR0*3ofN38Qwhz|P{7xTlf`*euv}Jz4eW58v|HRtF%9Wii=t2Q@?MdBWUtQLXl&cYoH{T)s%L%5r;oS{Xl3|Y7kGEE$J+$3)?uMYR@_YvjW<%U2A&P1$69*?NJBIh%zf+J_Ur}e8ANUrtt2o+ob1O~ln%B>cKZ@A7aSGxY6p+LbF)tDn?I_FF{&H%EttfM-k(Lew;G;t&Q-W$YZ_f^lk7e~e=<MIBr+05n@U#hEX(K+;1Zy0Fg~(IupCeK0t`3D97nUhM-_{8-Y)yVjjcHLcUT|g3dp;}7?=OK3}q0xP>Sb_RC{nD87xVU1(u=Oks+b^5Ae+)wq$-%jOSKhX91?V7gR-R!+#~Cj}vcqQ+u3$)gJ3f-YlHrkMx)>3r;F$K^G}BHi6w=l>cL;zEIL65q97yyH)_gs{1`XJ$u$2=;JS0vGCk!Jcp?cCdnoVigDPj`OUm`V@E8n{$VC7jA;>@iQ)Jg#kGVv8AdHS18G?#ZwvwGR!FaKEh?g0OBfEXywkuoR!Ij>j#l6J9*;H5TN#2ugkG3@HsoY}$#AByD?_{JiDny`$9wDj^9`7k>;d$u;O)02W8FDtdaUCqQ=1;aKAY4YkgQB%KIcg)90PS*U?feMXHF;C@Oq|YdKG6`jLCkrzY+^|WB@hFGoC(>#Ze@8NPaHU*E;kU{SeQyucf(`Glg}!hjp<jdg9ZtZ|m%RHe>VpLr-@RZyjWc))6|}fiscc^1~~65_KoqWY=NWuUuom5AWlQbc~?6(M|fZ&?Zv%Nf2gHLh9%TQ}>F8<ez){BdCh*E8?z^$|O;lxXZP?u<itE|7cMl3D{OrCp;CJD^F|nYgC1$j{1K046f?`k8^~U6IM$7!Ehs6v~e22Iz8H`=#=4YTw6*N1fR%(6DA1C&TaSX608-M<EH~QvTYlh2}{~PL{=2p=ipA7eUM*8aAa;ji2kQO@t1I-E9uKPoqPK?F45R>C(nLp2gddoQO{vWi19{L!s2rF`3*|u97HO%dJ<otynL{s#jdXv#l|SqC3XGXoOh8wWgFTzUY$x65Bu!5Bt3eDhH^Elmzd9hi?CbeVY~2V<Zp!47o1Nrux-v%?Z<d|&6#z5lU*^ZaL~Rd**q^_Q7AF-fn7(vB=Ysm<<)4BjF*aWjL9fm(9L8M9agkrU`Fme^D62q2uZ-N2TxQ>M9G=Hc6Vr1hLT`4+r(NYL39X|(0%F?4Sj}z=;MBOADgcHN(4A`9hRO;<`u&>nBd}@Yxjq&sb)A%C4*rs0>gb%$;;CD{fDh5epJYR6cQl(tZFzO#V8zQ5jY1%0X@RPAzhHVae7HZP<;-GxA`61a3FGGN!ZN(BsBNt`rRLK`(%>VYeId#RhKp6+mXG5?F^CgloRMX0FgW64V_=vVuzqaL_jK<WhsrHsi3hd)d`i3<+Oc3%`zaCq%1)xr35|Y$OPquQpGRljd}_#^Pf>Ke$3d(Nf>*aQh6~CnY+RRr3}I3+q*Xtx`KuOQbcF6kbA`CTZ9B;%LVF8aEbplZ)&V@55v9|G01j<%ur~arf}Pd;3cXxkWIuhnp^KF<f~Kq*qJ4st*h&b8B!lTyhe*|j7`PC_T#_wozDy7bPnDjEJ2-v8@r7<H7m2w+wD*Ks$9?eY<{GRFLJ!)D>izCOn{us%!{S3nw;PkXTe9NlN$|T1|t+Glo`24Zi5>jD0p~wz!B}YPMu7iM7<N!>fd6^B;Hf70{~_=e&ulnXhz`q?e+VJK9xyC=+(p7e=ucTUxv2Q!B44^>n7(f!6lpRWEcEcQeG!hsWK1s0~~DZItwfBWIaD^1j3QZmo|~OlT32wU26T?jeu(6alSAYvV~8r)2OA&U@|9GQ0=dc^lG*NWOnu#+9{FaUfVK$=;{gK9dQ-;&&a`d$#p@u7Q`zgaD7RJ2U5hareBmT-lU#SiW@7OC*KE7uclzTepN|GZ#gHL3ua!lu-ad}zXV%)nr|@U{+d!D#u+Ql4C1L|3p2$z*q!?WBXnZdqU!6)p~N#QAS{>Yt4hdXfbFt;T38=W=r)`@L10<}GJ_1CJ4PW$S2J2GBcDf$aW7riWpK0C5W3;W-LD$U5;)lgKG11IQpt+pa|`5;g3Hvb1_=h-XOw56xkf9*+BWcRrIOiT&f*R&1@+Okx?%Fwj(|$*$o3$LmSf>xUDc6~S=S?K=CcbSVX;Er6SXvY0}Q!>ogsY4xlWV*z~{(A7`k@MNuDF>_sldZgO&tq8fi~KuZTn%xgBdrPprIZLwhTeorEIdxzQI{MX-z7++Gz%{n7)xzemuKYG>3)R$^i=A(4LVGA@lj`^;bR)DarMzwaaI)#HLryffhm+oaL`bhze<C3B1~H}!BBJPbM*R`8$)PZz0b6to^5YoZzJL$Xe=$56Q2Xc*I-h|93g-!!qQbsJrRu`=Dv_q!B2%-)%!1|$6gbNb7Y9H_b%Iu|R)3YpK5&XbsBxrwnpBu^p)a++)kJ0!t&w6^~`JX!-Vwty7-L8z-K16^NCDPd*Ds@es)&S*o6O-yd$D<mLg?o9yfk*|+E6Mc{{5W?!V3+1hO90R7RkGS<p8r$u}J(&w#Xc2C-l?A)f*CH?&27ZL8vk1gu6N;G-N|R3CXdBaSQ4Q;kIw_VT#fTRQ($0^v8yT&7j2;YSi7tCOVZL_wK8f73WM8W@W$KW)M0_Em<b502FT1o4y+#P16nY$gJ-)&7W(dLmafXMbW<%1oH%f$j7b+cHibK#}PdKfQcn00}Huh~q-3ODntYb&(SiVqI(_>wxk{kdF%n@17w_l@q@AgIObNR?NbJL9b*L);cOczZ%)vOz?g}W{5#RUiWR@L(UmSE>+LIRskOJ_fNf9p5W<;RkfAi9*dt7dg7Mg5c4KBXC%%uSOKz;2Jfb|wn$kfCxrQVwIOC`Nuw^wl6ni9N)z;d4>M?9@Ul$aMO@`4TuQ^^qrZVma&+6{=&NSN9joew4t#1D}{t?jFY4&>dN{CaafC_5TQW)pTNJ(XKO|1Q|rKOk^VLkVK6UaA-a2ms^o&EQIK%y31Jpu4`}gzNsrzd*J>h5ZMZYHrQ>KYuwe<A&}eoUnyr$xVs}G$;8kM3={j0{P*$H{n#N<CsYm^o7SR=inz7+1*XOvfMvZliy>~q?H+@etmBY3Aek9LG#7wsUR`GfU3Y68VNi4sHE`-SXC;(0-?9>E3FYJuP~)hz@wS2*FZUx){AuW`#S0eEke)s0x|y&vW99of-!kexL!DgyM11L#C=ZJ3tdp&3IrrLsZXM4(!+;W|ydpngw_D%lQ4la+eP_dtpRz-TJ9T*DpA$m5x-fBxQf<%l7JO&Ovlgs%-ewFp#*ZOaN-(BPl^F;*m!y4x$K@^_1~b4>u{_x6OuC{_<J_7ja%s|gIE5yVQmo0UaW^iVYDHLy7TOg9yoG-K;+uE=WAL)}htH=i+>;~=hU5GIIBq<~jyCvfXF-YS+{UnIOgjs!K)IKNF8;*4d|$el$nx+z4d6aM_~Oa_({~uo!P92*7d^J+NZqKX{8%_pA*}hE9a_4BGAN<L9=2+!^B%n$9ZX_`%4L)d(Z7TcFA!kP1ueilNf9uhZMAT`Vf-93Z>vd85~UH|`}e3Al{JInEq@qkyKw_ek1=Q)Tc_`>I0!(Dl2|Xsm{OWtDFf4bzT@3afM*J%EGnK1&_Wi=_mGNFV1y!!?+>bo+UOjAGf2e1taw^ki6{V!d<OBa^3{&hx4uyY{}P)NG-|aQZg710hpcF8vx>=eLfCf-MH|m|Lhc`Xhu}a=98SEcY9;2yRmh{U)(zS`7aopL%`9AA>}W!zew@7&@s75Z$YalGQwxQIv_t2+mG<>Hq1CbJG`^7)+$x#*-4<pl;tJ}sFIOT-YCBO*Xp7qS=To$0(~ij~5zLiaYWf)ykk%btVeX`3-%$IV%7S19rcmo1(X}#if;+S6zYJS7RtYKaq-NwK)+XBQsE5IbKtm-JcNf6k-*?qHdKFu6GS3od(ZT*uy-&|NkxS}zpw0c~NML}LEt;!Ui8cV@pd$(ziS>1ixuCzda7|MC3=tx4!e2m0H}+zPszUnY8=?8=W96n8JJfZ6f1h$V#lG4KX2DL%pTz>*x)3f}XFlPem^!^d09$czb%q_ZBbb+!-X@o`VQ%#({oDeXpZ`Xv9QG*eL}QO&Fl{xQ@cagR=_*&05=+Pu>(BA9lc2M%a7o~<1!*?a0No{q#%ur#;*gQ&+q>9VGEVm1)Yk)UxxY#n+SvBTdVw{I&61XHfJ*K|^i+6ZD$CJ+L{ICZrEh+MCt7N{AH0*O$5RcF{JQj+jnb%h9THNm=1|EI$VA;RAb~PjU5NZ7cQd0wYB5O6c~le8{7I~OA5Yk3mZJbnAWoK<S@TGofRN9DyvC*gj{QZlsI#Q#Q3&3gD1tR@#j2Yc$~qBB1Op-5%E3K-qT~T%p_L6PDnn&L*{aHVF|s}TvznuS@Tp2y5sg%t7VBxbl;5_Dyq8?yMU@V`r0OQ&z*TM9G=%|o;H#SK`_GbUL+dk1?aJ+JQ8{G&0=OgSw+xtGns@JMRo2{1nOuZ|)KCjjNE7ofV#+Qz{hiBP0vu;q|JdGiES^F3w$ZM9`X!lv7}FNR2&G2SXH;vgUYJ5E1oWy4fk1}{vCC?dIjFq6Gt4pjRU0TVZSQyFcwdlzAgSq_5v2S<d2Su*V?M$#IsRb_`JT{#ta)!LZ1KfvQ2NEp!;s0D0LguOp|vl;jr1}D!a%erZ0*GaQS{`@PG^0&uouK+!5M$E2NsOHC(U=2VW!HeL162tPBK8BgRMbCW*z;F0<B35+(RCVrfOwq!^GF6^Nbgb;6ffG+jeQIgX*;?cY~Oni9U_-w8;{6Cg8U28%gDCpC3Asl;^Z|q6J23vf-&EN@Q^LgO&|HQGee|G3hW0f^fu>(E+Le8vw*{xpWU6j6O8$-XFTk!6}>|yRUKqFso{kn2&2qM$jbwwix7ugAJCuO>xDbxf%VZ5oQU~5l%o!mwR1vA|$k-G*u56`0t95-L)H3qX%F{4Hjz@q=pc{Q~iP|xGKgT%6xR{wCS|aqyu`>yV-nicSnc2{5cFsC*6}>N0rMFA(W39CoV)>UzZ6BFiat04@d(s2vgeZ1@9rcZSw7u>EACIkQK5w_~?p~?q=ThZnEx<I!nrk#DPh@CmDD#Psf{*|NGFZ+;AG>-McsmgCW?y%a2<b76o~zBij}`H2$H_qgjT8B>zRs>SgL3uMQi>wst4skbGY3Ee~{J+^>3QH`EsH85;{Z>D$Kwe@#pWNllbx71wbqto_?QC5Z(slXPXHL!kGYEBHfmop=``_|&7GZ7mionLD*(R+$zc5w)XdS32gm#YPutL8DkgtbUW=TPAaX3mk$x)sSq+?@bXb0Ds7%=bTppiN`O{;3uG`Z?&G_!|ISfL=Ya$xK7ZvBOL0}nOj;)Y41`c+|(Bw;S&<5AaK6kss@Z55MlWRxYuiOKm*wp*9F8GQwIfImoC}d_t6XA_4Kvf$AabhI=1jIbg7$8iZ0n@AR9GusG@2sAG6qE+Yilo7r<;k_?12Vqke5F4SPjxd(<2kJO-Od)1~c7RO68p50n*igzgyXGk;v*b8$SoGS@Ym<5{P%GD3jzhm#Gn&;+^M|4>v$d{-tcz?wxx0$)Fe`uk7=<Ohk4b13k33`r!Osk9Z4c6&PjP1?=+!L4u_epRG|X=&xqtKFwq8=c){jknLv{0t${PE>(=7IwkF$jK)Rmis+>6jsc+-CTuf#`MhZN2!s9Rs=;z;lwLIO~R=E$>GZs*|hj^S@R2S(H2vS^Y+%ew`vCE<l6>k7$)Wf=p4WPVKYIQ-z3E)u+Deq1~GY7*46EgiQBRx`E4FO%-<ZW<XO+04*%i7x@F<8<}k@>Z>`Ojk9ne&JJSQql!)*+sQF<L-ZYcGG7G-`X^x8Qn3zx4x3y!<)IVg8jjF;Kp3@JL9*$vpu!q&uR3`2$WD1^JSu%f`uh8gozri@3mwM)`Ai#Pn1Fu%VvSu_L*_L!;3SfI~L9WMTNZJfU%1D#HM^mI(h$7H~iNd~&#J^m75Uy?Qq~@|eW;egei4?g?b`BvGRA5<v^EbDOB~|z3Zf<Jdyc?-WS|L2X8hI5WE(s}gr));0dqs+Y*~xBcus`W=VavyqbROM$tR`Ojnu1y#dEr9V&!NqHHA(It#i7TET-~qen6jAEAQu)u#e?J?RTrj2qK{DWROLw=p3c?LA@pfuo7DEX7yAOfIt#<kBmAw!ogS!4v*WVxfRM^uyG2%IeoeJ;{JDt)P#cHpOMU@!Rg_3d*<7UQLaj>3KFle2?8o3ys^k%FCng%=s=eRh9*GBl`%gtVo6Zclp}M(~5393h)&76vkV}S#PWmh|6jLw+Y3r#(S%TN$;>`iuuoLhnol;6HREM-*vjqZbk#@MwQAoigm_d?w`?*T}kt<IyFS+?PmF9PDfj7#J7a}<&im2MmTPTz`Cr3CbyF#7>O=}zXwPVVuP?HYv^ePDcQWI<HU;Wqa)QPK$T+DPE5&#-_c%t&RWRDel@$@ASprgedDucls8#R}M?$4Z<fHq_*&o0u0{n3*U4NgVnqeQf0VJ^fi*eM{k|G~l{M?QS5ZFb2eI?XH`HCn~v;c)d?>u0Uj3xo4W@HZ}{fZ#?@jnS5N@hx1^i8kRm5^a3Mns#W*hXhT$%0dm6rMD*`TJo>!em_qcB@V5lS{;l_zlAt?OL7waFA!bXJFMSagwc8X>5AwT1h(%~pi7(BZ995B582?WNMXnURoH3_Bbqg8<0Pw<<dx_%u>l6?n^xLV*%D(iVl1Mq2RDgTsj;=c?~sjGFEy@Lbtq22dvJVfug^@Cs-v){=j_Pjh!6Hs-D|G7kYI2)UkLH$XcFD9j1b{l(frA$4@kHoC`Qs7o?2tM2`-83+6BT}6J(hBlIv}+Sjo*-Suo2ML-WV;ybYC7O8=7iZPDFG<$qd}$sVkb@h<Y(MwY3MUXny*6IOc(oRc@7b#Y|vSLfGV7jLYYfRe`(bohQsY>XFNxCmq0l0=RbsU1?qww8XtXEsmXY@8(t`hSjVfKZ53Z2<D;CaNBYr`H8#7V0TM>9R$jRn7`F=H^{l+5QW^0ISSMs3A4!gpr^oOH^@gw=4)M9CWy_1mY>cEU|66!?5VjjAy-^CmMQt5MdOeA{soVY{FjRP7U+M%I_0~OEsY~mzGn>0*MU@bucL#hR<~;g)~(W$V|x6A01?O7uW3)>Vq3?0VfOji8AO(G^Y)eWi6Vv_<9dxI*=S~t7hn#M2IivBX;;B=&FQhZQH<j1MvzULu#3Pf^cx6fL?_mQSVtZ>W#vVP<^X(P_`g>D$?kTC!O<fQ<4y;8`gouT}qql#dRax!;ucEA#8i+UyO#c$ePlb+xDimX_%xNs+?3kS-Vf4;KZpJ$QcLN{)k-KT^wmuyxkh1EH`^+3D@=dsNCpEdqPI;M`KXJ3MAQuFDiS%{ue%GXU7PLWI6__kklHvKv*SfwRr&+AD2D#Z})PrEhKL@P-iA_+t|5CLMt)nd~V!L;soWl5#e`R{xn&^Oy(j}VGM&KV8q{15_37^v9H6CGR(H-eNYuug!7XZ&eSF2RsESkF0E*zPN=@UJ%4=t0Clb}a|#>e5qA7LJeb6lcp;0*=Ovuy*G<mszw{e5do`(sd5P4e*GV)~O#e*-FA5CYle0~9`o{IQS`!Ccmu1EM4=J8rdslmZTYJS~lN^TfvCNY84@mGFvH4N&x-zx)d{o`Jd3HNf7&=sEaI$j^bOc*Ey;Vh`+N#EhC>v>En}0|(R9QF!&1%01bX0Q75Vg#l$56zPv@+N<8@Kp{V~KG`8&btQ6!Z>rb;{!k5wJ=fR{aXSq$dzaw4xD}y~+!h97uf&DspCN*Wb#cT|Y;~zX=Djnpv$S5IjqG&Q2TBH_UA~&=atfEU5G=Ism<8Py9rE3Wr%A(Ll}UV8*AD;x(=}C<u@#bVylg?;#z&AcO3(_Thi^j%OR=eeEK3Co9|2S(`?i*+K_*z&m3?_6Phc9JZsr5KfWUwRw`=?S^XQ=I$mk<_9`7BX4PtsD$`!3JMv|cg&Gr=V<)2N~#c0yy03ivhl!R%$<EMx(e(BDMzUyG&n-u&RY2>7S1>qK~jJWLc<cv5b+AMX^l+i4s7SD<-%h3B<a<HLmKM1^^}Op3*g(j?+oo2DGV`22-fRnz=_s6tW;`X>k^SS;n~ZZFfNiNdRKP3%m%%jF{ihD!<Um64O&J^tI15OgGsnY_{|T0d;gveES{rq`aEQ&QBd9RAK!%(1xX@Pm?!ak<Qp#ds<2x6MQacBkor#6Y34W|86lG&x9H+boP(4ceE_8gv#P+^+amqq&FbJ&fyg{oJI8-WatbVv6qV*(?f{w9mnuJNGhk9QQt>v=>rU$I%16Yv-Rue1alVLI&f#dEJ=j}k220_%f^~8kzUb$t0wY87{2O3z^;NbeIAM38!|&JN13+{Y@Zo%pd<gZ`KVUTxCY`jHIdr{o9m4qSwo;AHi_{je!6Ej)`2R3l@zF`ni^m8!5uRy|D$}myH3`1ss(`C<F}{ROgE;}2@lBm3L8&_eQ`M_Js!iD9$s#t|-Oz?U3mkA1^h-RvaG%5h<ap!Qv6a`5Gw}U1{&ylZZeZhatLQwC%T^pW6)Y1JG-9B52MT!8^+?*IEh4#v6ZXVOxn#*)NeDcD1K8v~?3oD(HlFX%3o3=!&%=XvKQvJ`2&9UL?ln)BYvsmw;HIS&H?Pae@lS3zQb)|P@J_jZc+|`Wl}s3}jdSyLlum~B{bG{OyX+4mvmQx<hvdlhfn&c>{1y53Gb$%TJ1P2~rnDoU69}q-W*+1(#t|dRf^_GVffh30pPOHO65{KH=McTvZUhnynLbVib3YFbby@$i^Eto*-h~1FT@0liYL+CEfOz3_O{-U4vDl#3Toz+L?@6aBjTbQsQ6mB5dt|2X`t%k!tb*{F8M2hz2cW<ZNdbl5J`K~9m`=*ME15gd&`T?#$BK82sHO^%>6C-x9cDW4qWt?8q+xY%n{$2Vl$q+Y?x!2A`YXg8^h^UHf>tDPxn{M~OIqNP$1{gj<MUzVV|nH|?+9I`&di(9Pca{a`?bu_upZZPJNE&@pWz2z2d1v(@i5_oArW_C=E6LMb~&3q9^OQCTwr_KGBcUZ@$)wxji~8P0_c+zp%K<hETL_DnM`C$lG^c*gXRcXSqVmG%t1R1hc6%0T~u?I;T~uz>Oy<g>^J0p;OrJhT%F$R#j;?sz=n`MzZ~%Szm1ryn;jzJnZL#5I|3y5>RnAc9hRt?-)5gv?Xh}vzBP<V5RKP9C`RQbmS=L&82<U>%?Zxxu!#_=VoHuL`5D*%#SM)yb9GBK?Pc|L0?SaExB##?r^<-)(Xbt0I8rZ~D~;8FD6_8d_QwYbp5F3B8d)bS)kKuT8iAIx2OflWB!Po%v4@$sU=pE1rkG08eW5Kd1PhsIa&`FvYTE&G7~krzDBK@ZbZvk{+ui{MB?Iqr6A<OyP6Pw>7uqr@a_t>i!Wx-N(p_x4*p<QB1yw0+q%C@h1oXt7-JY}8yRJ=)c)x($zMMUoh@jHs8LS`EAhKc)n9<1svOs|uC67fi!PBQd>P9V`oVt`!`f|0!h+{e~NnBJTF2chzsDa8Px3h;T1a#*S;!hvJ;Ip%*<{L((f<Z4AM&P4&LsNGEm(raEM*=6_S{|>f=TAlALiBgnoEZBmX7jg=#m1}@_#s84hYOQ|W386#co|co-+)=G^c;oM+NFaV(U&p<Y2XyQFfZ*6WMi|Kw;Lbz_JJ49{hdJcSVf8<wwpR-hKflGXNGQVx`l?ZROgi%Uh~i$1Y;ltj12&GeDXN{nPQsYh;SQc=e=pP!(AnF&f$`^TqTugr{K{DCKfo{%~ME~W>o~v)Z+ENeiJ3wRfxrmq9G80ye35BlfR5Xx_X{M?J{ezuHwW4EB0-Yr%|eL*$KmJ@82rmMjfC@Ys)N5?=m%8h%->by4{Qn<+j*6AOSh@O$1=-4W%(Y?j%xHO}klts}RSgcxAhE4)|W4&^TYJBI&fkyEMYx9mLi%%>F80{fQTEQE2jWB?ZPJfwKL~(V+Jh=@JrnrMyp;xEk>caQwo^Pc9#)$*iY0$chcI2+giF84%64>15E@sOgiwr7}eR`_d4MZ}gLRu^!<Mu;7P9m1&kDd+SFxt!WY)lWZ4Q-C)k(lb9ji(Tgr0W(h@2@$r8lE%Se<s&kftO~UR6kYW<T?jO~+??o3cQ~s`_krn7JWc_js!b%e)2hrE{Eg*Q)Ki0zWgqXvwMOFby&NmnaLDVIdNTh92K*5!!eGq#UcidaUiV@$KJgYft9$16V`6V1i3(#@N$oH#+s{Elr1~$=e7^r!1^+yQBjDRy&|1QZ*kl)B>wzl)`({DJLwzceZ+}jh$U+7lK=3#p|;XmQBUWdN|MnNhiy<Lq~6Qy7kG-tlJg~N^*>gAcSKqvE!LtQ*w45D*bA@B+}6<x1`rBgcqJ@2S44HsUFzT5ozKt;obo09HbDyo$Yiz?G_D68Siz_s!p?8_@G_#{H%jlBZfhM9PGfhjLep$QSMp)2puM;8o0sK{FxC_$N%wHN0+l@T9n;Y3`Du=Q0Yn#nD54b)x0ZG;qkr<8&ACulPu+ra}iIEOA)zChy<<=ek>GD-uNxl#~;ha+q1f?6C_|L~OtBnMI+04%|@?IDpTJk)wHQ3g{Wu<8on#=`!6%FXw!Z!Jb+A{AIkl*MN{gsulf#%Ww1r9DWk08XykR?4&y3Oe#U{z<oM{Vr?~&e23UrI{D2Vjd*+0yN3!2>DyUxV><N6HpjBX=v;^lO-;rX}=N$bzv^QuTDUXYO4;G14icHR!lzQ%hw?k;im#4v6dY<4Z*%ZE|pUfr3QR!JS}7_ocRZ+j*Y4Z8nSTxQ446lXyKrnNw41LS$cXtXO62T5cAJ9p?L%XYM?+Tt9S)VBz4}%1@A+jImhGWJ06>z>XkFXyc?#(*zxJY1V1wgAxQ6v54oQcxn-3z`2!Y~toZ3TtgU*MNmJtPVWjJq(1@;Ly=kwGo`@;W__qT>dm=S83n`aajG^bzP9imsTN0BGk4{18+%6%dED2WSfMq}`K6<s#rD%f5`E0N<gBg?>QdjI&e(Vx8^Y6!sMi)M>T$7-TzE?Y?Pb3l}0%hJf85=4k3LhKrH)q*{ng-(1?4O$aEzD2|7KvoWjwL>#-{%{SZ(hlZ5JINRV)bAXiE97ko=K3>NY4DfU-kA8{U}<^oyo*L78jN<+;AN}%Kj^&C_=vagd@;oK4WhI%KS0(W)CBOcKUvZWPK!v_quX3T2Y2xfas*ah_e4o>*U~umeBAfbC5*pvo(5T`!qv<gN$PGGZl#qjD$iZ73Lc@5E#W&Hwb)jKOxpv<*_{f1p0`^2WdsPAk<fx5pk5m%@F6W2EPdh#{NYz69c(}`ip>}l9_4qyFVp)sk|4kVBI?3M&+jq9rxV1<+_h;6WPzwpm{T51=pm|aJ}tNP9n<*bM#%8KM*?Sc=1Q;EJFwmOqs2Mh6vW%a`tOKhj?62?aP#1e{9Y|Oiz{BM%XJ{QMUh4;+MSa__!Eo%R!7U{rhYL37_p&*1~PBhRj7%v&{y0c#bTw<8$b*ZtSOvzkI2h0}gJT74$JVwK6(`cQ@xrmXrVSxI{9gn~8-z3l@Billzz*7Wji1frBZ>6*9;7&$XME%}N}_k2E5E5l=Grzwd{_7DM2i=&<OOSUE0xkc%I_{F(n)v0Y(+5y`zFH#%AI(c@xITsEVK>A%uo;t0#9Hs&W4Pp(o-P?=rSJPox>$^pv$Hm6tRK+Qya10#+gM@Jz~7dJBQoAo#@StXT8SEWgU?P@<Y)f)M5IsMy#_7&Gf=m3QX^~$L-xp=mJ=trl-3P}$9+L2x?F6AlC!j$Q|Z;ZQfJKis}o=y)p9nyqMAm6U0%W{(^jlM!-zlx0TV>y{=cI$yl&gstB@o~g#co9BW9z=EPs1cQ6qU87V9DOJ4Ap<MOS>~tGi7p4EfN*zY!&8|dx?p%M+~f)=NEXBHK2nmePI-S$_Ge5%TX&l=8Eo{OYkHC8+}sGStpJiJ%bG{|?@DnzXXbEMVhmIMZ|-LjDIOi8Kw|Fe8;OKPEY2~dZodUGI_3iyS1flZgBWvZNo@^@!hhX({U$CkQe`G*;7e<}a6UI#&@~@{Y5kaY&sDgS4eeSGk(M5Ia7>>1mXvVFfCj2AMcuKcBe76^wX3RE1!=Qsl}Q!-e&uQJh{x1}9Be#;vM-H&YMYMjp0!Lf9<)#oNq&Udy7X11%B%io?!6Yote@ub)pUy3gDhW{!izJx=Pm)`?@jFGW5@*PXWcys{q}*X#>Sse>`c&cO|)UsTv$!4L@Q=0j?45%l@P}3zIbe8{@I)-YIQUko#`9yC(&z9D=_AZyqGcwE^P!^bJ~>8>P~V>-X}J|#%)<6%hB!k1)TI3xtTRwV(o7EKOZzz(a5>woXKt?JUgZKoTZ87S|+l9j#%-4c>FrPuez6zVexDp_3#&zOJrufM#~-<_Zp&D1$>H@lDo`sD9pp2LJu|I>(XN8+?pT-)k8=G(*u0C5SK&~jB&bQ1+j6~EK^yNzvnXTM~EU*HVo9edj3E<Qpu%B1s&p9pCouUH$Tzr8D5S(YondtsOsE~2&T`^LYIzUfWJxj{w*5G0{@5!-Q03^D7o-4Z)?ms>%h-mwT!gy`B+LLF?{G}<;8eQd-XWwd5H!OeYW>Capm*qnk@934XC#z7=6VBdU;!}0AS{jT<av+ViuQ*ym^X-e3dR!zw-g6vAO(^55gpl<Kp*54@QDNLm(kc0eMVBz~rYgyur!Tyq!l|-=)Qu(C@)GYS@?>L3lin6@Fi<8Wlg)N4knGU5;_*T*T`s8MDdilB(h3LPIQ?xj)j1+$C-6lUnAa&GQvNFBpRwuls`+0hb=(l|g&9SP3J0dL-K>t>Ch3rH^OMZv?-I-Yt6UmQJc2-K(f=&R`z6cPLLOmF$T5$d<J+5&@<cq+%=8j5av5@DzOuc$y&j(XUB<r2R|8=y{VE<?m}$Qe1osrK{nN3Oo>RM2Yv9Qi^SrY~{hs=I4((d!GSJ;st)Nx5T(N7VeSm&6yZVoh7ipx~Rb67@48f9>YJ}6Ww|sTge7Gk#D}Z2pZ-gFq)_?QQCk8lY%Bj6z4hj?-k|V{vck7U7OG@9c~9xxyI7}?@t8~sXlVul6iT(R+Lm!w?saS?%q{Gp77D-rON|%?x3s$3r?R}0|D@sIi|Hzz3Sd-(_P}x#K<RIZ?1pmF%*ADmsbn*j}vMo1NCKMezW0kzO>hsOvreDAxvT*N=gfLoI>D#pa<PUDaG(xZv67mBQC%oC!Vi^4F)!m*`5PVO}5GpNjcoz!3Rs-vH3M|kO*c~#4Hn<13YTL>jYXIu-u$6s%l-kw=p9KEDfk@1-3le2D>C-nS2x4@UcUh2g}2u3=1+SjGg#`9+w$DuYthEW5EC>@+}5$r_tF`z94-@Aj<Jsse#|4j$#J_eWgFE4T?H7REts<+$Ut2r4n<6_Ul%?I5i%O`2Mn@xxL2nKO}InqM=8hVdwzM41~}d0(SvB?ua(&T1f2LEdY9QXHIe=_xI@cD&R<wcnETQNIjr}1<`_9WGFHI_m8LHgisdg=M%mGn=;4172{EEx!?rtSGhSuHI$Yufv;)?8=B2XvF=>S`2U_qWXX{~mtRI=#?992V9^LeAt!^7Xaq(P4H@)TA=NBe>$82h3(<`}9>%{N>gJW2QMi8`lss^i8eUJ4o}5gGg7smG^_92dp`%-SiZNK0vlw$o`^}nlxgBq7IEoDxh$5Fk`1O6qT(V78B^5#t3QZVir8|dO^_#Put>=@L6TB!T3S;F##Qs9QFz^3L_|*k=`yug6CkE$Ktct<+B0gPL93D?gXj$cfSFFs0TB`A|{)%ADeDj}mi<J)(DU!^#V|=1De9FLNONOT%V;yupkJX3mt@L2XIql1WqeZQ~AKL#e{jk4Wz^HV&&vE&Zz3QbWVtEx8vZikyXw4q>?;4?Ttpdc&m*d>+m~d?1#y-2+y;WN$Ho)LDICG0+u#Z6P^e^b^<joE}#GHa~v`(z-W5c7`02n5UMgxc3wktmX5fN=<j82%+QKL`2k;amlPB!;tXG&gemcjr!1#^BJsnwR1VLCk0WE85aG80TfbB|}EhDw2l4)jS#q$*m#qBf>{72G#D)4T4w7%Uk*66xsm>10&Npy(a{kMd0O4rQs5_1WUOSuQ9JZlktKuMZje^noNf>P9DX`mKQa>1ys=Kk&|DTaLW#eV7&wg{2`rntYv6_`+Tb$kXi{ILGRqr#=gt1c?O@>Ax9oMz@PcsW|iB*siok7y}d>i=u1RaW=5W0<@~hIaQ~{0uyZMN;Ho60_gtV;oGd=R|uudtQJva)Pz%UgLA8vF0H~ao%R_fGnEfs`{SL&x^DEM>%{GJ`x{i=@3n5p6fdgHfL>7V+kABbbLrT;-e00NJ{lQa^iouh_9VEo&VR6>OD14A*&Mf6lqah~zyvAP5iI04$Z22@&|l#95b8k2h5|4E%77M<Ba;u=)UeO?-iOL>Y%0SyH;cM5<l-2zgko?#+)a+ox%I>h$H@1?n;p|U2pQLmL61}>dfVn9R?oYm$_d&1ML*Bb-WG_-I;z$DnVf^!cDW7wykvoK1Q2a8zk|tP7I!j%%OV-V@Hu|HI)p;Dlk9bW;J9r5RmbNrk#(L$D>1EHyZPB@n=jYv+7tt+%KEvldQe+(CE9muB-$>S8q&9)QvaVcr?JfLTG5m2TeAea??p+mcj%^|Y{YWi8h<h7<&N)IT!ta?o+NSTMCO4qdCY+qHr;h=i_d(BrTzRy0-u$L^~3Kl+~$v>XUyP)m`@kh3Wh*v1cvZ}y<Sli{ZiC33_`TmnV)JDF$`<Jdy%wJ`;tJdBsd%BfY5p(%E?Kq!``RmkWqouMel{8>WIfwakO0YA<pz;z{K1B$6l5x5p?~M5jnVDTgbbB=K?8)ULdU}Lvm^})<8o1`v_yz;%RRTT>0#QgMcD$hJApu)8|x<$7?z|0NHxsiblWL=PQT4@hWqU7;gRoK7A#lK$F5{$D+Y?m&(^X^LSj<aI|*yK5#$(_Ee!ZVCMQmNScO)+f|V2Q1<im<D~``zN?gmg=~XEtsEVFM=`g4*ha~+24C8P3R5MxMNiQnc2?k)EUnP(1%^RnycXf==;msiH0p@lNydGtLN69^!zK%SX#FxWS(xqX#%GBl`kp{x^y4V{;b52mkPn;1Fmc1<?+xl->AvQZQ&E0*|KOnIRVYC%htG8P%TijGus`pDTojbh;Ge|mKL@#=-jR?5C>1xidu=}E^4cx9AVwB`W6xB@^7^?D9fItdsPz{~+6aH%pvPRh4a4VRiS^oujO5XT7=Sw<Fzw}$r$ljfxLA2Uw)Nl7bu`?`cVAD9GMCYq&cL2`n?SMC^sS@SS#-Ego|#uaZ)Y`yiohIczU!C+>w+wyjJ*j;Lr~-90!4A{iW0949xzQu9Y$CZb=9%XgM=ucq9PS1R%ezHHCy21vXrCwTy$J0g%hINQQ6XdOY1^>R7D*JE&_CstSnnTP3TlOB@OrTHdS5VJ5IaT7Z0)=3Ti9uRe^2NjEI)5x>M}=sat$>f}=9`<tlX+7fSmLwQX^Vf=CGrb}(Ir@t5K+)=2e`;QY(_=aqimiwq2|bO~nXew;fyC5moIBB`8&=%f7Ctv6zOQN+KgQa*)&eP_mTCd8urZ%nE&Z2MEyPPplT(<DxLMi$~ppeV3_-p`KYt?c&*S1tc-h$PPCKslqAFOqf{;u)}SD-BKrwt8|0qdu!YJ+&vie}qI1`6upzHYVN=$-I<89fs`o+aqg8J-;f+UY8G|OW=*^C__)2)JrW~+(ori?*srqWhNQPMYIA<>cS$zjNm2n@@sSx@TrfaUj*;DjEHYNl}THzJ%tF#=(Ig0fltgA^nB$B3)3gF^S-2|K8?SgmGTZwp4pbH1}IMj9@C*A)~P#IG@FKTOW++@6~;BCAA2^a$bVRmu$S>n|JW=UePyO>^N?ACSAlG!8opTqPN>5xQU{3!qQMSTS25R-n2y`~B~?Q6E}#_ZJvElW)ve{Bv#Qmh9f8EKLad;ea~htiu!tT?A)}&bc4G{Gpe_&D7vYDzP)fg(;s+LsvcSjLlRCd&L}Avy$Gfz)GDPbbAf?|!YW0;gWJNRxa^lMz?jwRwD%E2|d5ngTlDhTe8L4FoW=8Af6X0||Uy03sA3$iEqH_HZrh2O7!B*E7ibvKhPu-f$J9zkQ#Vy6@_lk<(z9uCX@XF{OU%rfV<9t|9je2&$UW|(?N(<-pE1>qm2(yKeCa-Ju)Gv1T2C?RIetm?&Q4nI%gbcsZR+H}RxWM=zm^n4v5HSd*-4sF+zQG;^EAImah{iWsEnGOXh6NY_I$xu4ZLm!?$gQk(pkW~&#PsgwA%f{{3#|z_p$4(SZXN?TC!gOc*DDHLRW#S8Sv&KGbWZ%lx!FHksP#&VhRrHSxL0HyCtXhPx5USqKc&jF=NbdrfeqCfhqX4#O|i)0Kc%$oajr8uapTET_HdY5u05qy{ud<4mNfp=K&mnz*(wUXnB6F?4=b6SXS10CXq*uH`x{gT2=oIt1unzB5Liv3Jny2F<(_<+XE(!Gep9?+ju~^EGi&USyyyLcQe#oWntP>>!eIi48HN2_I3a&W3qhF4XU#wGMR{{zDBv!nTj}}HU^k(3sLX&P2s0p`?0I$b>+etP+lR8${_l9wnsvg%YOh10O1hV8<l1;>H+QbIm}Z{cwqY3k37ZdFbJomFv)CjS33)AR*PkL*fun5XIl(#)ahb|iIrFy8xRj5+K!D!r@v#%?<jFrcYq@!0cehK>lHeosOL03bwI6j~(a7PA|MK62OAYg2yc#raf4sEmL1JJy1&B=*K;mI7$jpu#4=mU}$5?e<#QHn3feoPFS`8&rfOoth5#&Op9U(Oi@5HA*fE3}RT0Fn|iMfJb^S0!LH-{>BBM_|I*YY;6rTX`Mf`XUOryYfWN&g{-#J(%379Exat7)pDd{JagI>)~L_xEdpL@r-JYt#4(xFK2q@9>lrY(4!^8bE-??2wA0s^xwth{ZQE{3sW8Wu3=3Kj*QYm+P^_NhbR0;*}2e0mO2*7QZ$%S&G#U(_BxH<)RW|u^>gP7+8`sPa+etL-gfAqzi}lZ(it*C5xA+-$bZ<G6-I&L2Zd+01F|A=f7-cT35VC>GzHChw!GS0t?sFWUygd_`?^W`Z3Qm9BhUH)@S9y<+6_PX3|#5^z^ixR9;+#oJ~_sKt`hRzTW<u!<4AjL|^IGva%VwQE&pG7=+Z-@WQ3x+MVm`jOTcM@u~>w7LUR-og-6h950jDx|R!;7ocQ{E*I_zsfJ`co(i|@o;pnAH~O3)3@$CxHsqb2&Bp{3UouH+9K@W%oK{$LMN#eJ`GwO#&~t1aJt;*dlJ>kn=dB}ZHLN7!i(Ht&J}90`u87caEk<hD@rB+3po^&$YNw@d6<nulP$+9lO7y1&YGKCiV)hm5vpi3juyp;FGGr5)VAWttP;9+tFYMh<*gs<H)*A8V$9{rVF7kC5Bonnv)7P){24p?;Ae#0zcJ=pLW*Iq;v#dxIKv_ppBavjTtwZJCTb`;Gh9q0$Az0gv@rKg=uGW%S2RB_?Bfl%Xr%})BWmNn;XFwTJbR=OjR129=0wCD=5KSkH+9nN&S!q}ublWCGI<Py)aqp%vBW;5#uS6`(`9WAMQEfcYhKG6xi(MnEE^_7Qff0xCP-rmHF3^YUKli0BtO-&GWH&}72coM*)knDo-ORa4u5X*?n(RDR(?F2HZK;p9@64$sEhi7$d!7R`mep!V?e{wJYjVRxKfRiVyuAhpw=(-v{5Jq-Z;p-wlABRzN~BLhhTuTMLojONZ8UdtpmuXby-4_J-!T}}oEej^;Tz$&-V(I#xjODu5@+7;ZjTJfRmEcbC}F+H5k6KSO`6j<V~M1I-^<*t2r#Es|5)H~ocslk*!h<0zSfSc*<kY8h$@+By6n9TY{7@aT}My$mxk;%Sah>c5sj2H_C`&(>$Roxf!3rc?eqe@>0D_`Wmg0KNtCnt^0im)^T*7NFAmZEyuXAxM6bdCra0h_3y!ns3(CU{YDRxO*C&g*jR2`~6N#N^jCTywh@NXB?Q9VVa#w5M^<97j#vt6WzEte@(7pT!A8!a$#67Oe38N^aA+~4n1~&kpU)mJ5!YWOtAI4D~EIw@`K6VgBxB^Eb_DCndZ5`7ZxWf^|W&4wv=T#IpOe_wK)Pf&ye`Q5^$e$EtQ+0srqS+mjX#Bu#haDF@9DBzpTYRavEdvcj#ksLheO)>8?zKT&k^P4LtRUas)P>ycG?}(5<fU!Sw)a@8*c&mhNet2z{3yC?<h}Mr8L8u_wzlIVbuq+wM)^RedKJ*_EX~Cq5^`UZ4sNLg*O5o7#!;{PMj=-#;<CCuwO7pMmDFzgM0^1P_08#WO&Zodez=yq{%bYFSZRJ*6?eNop?z4D-S=*c9mjUGRbOIB&(x-^k8^(|a3gUBL$C1JZv9<R&gA7$saLe~gYB|A)9<>tS&bvWW1TY`t%wC^I<b?C6QDf$t~Q{_HMtS2Xg(Opviak81}|lQej?&^6)))6FrVV$Enzl0P!=uaYmZ$Trt`#R9)3p&czHFd;ZB&o%<#9i#jY?e^+#-0H3GlXMU0VtjUk-!r`vU4Pxqr8iCQrEv9p6eP<cF!^<SIW0Z%N3-CBjj=1Y4Q&;JmSfn-)@7k5^MVp%iGIsYPhP=DDh=*gvxEXpA-9m*^Wok4N7Cm;#Mo41(`gs2+}tj*2~iIS|5r0%lqVNk@aPqm;Z8K1Daz)a}6gA>5KB)9$krbm~bXrdg2*&<5=ntIvGe^sW?(fYcYKgmBtO7eA26*t|6teB=q0I`Wpk|}vKlAyLZamtGn>$f8RqxE67Cj|mdXL1)yc!&>0R0KO|`G%U1B=oKj#0a&oJ;;dsJtEMKDV<4>mM*CdMk6tbH0nJdl3<7?fy2FOuvUZUf6H|b|3vFr7ELK6*9H5}pMmo1g4SMjVTG==710I`gZYsrs;@GRpk3F`%xI1TRwfVSu;=K76NB}oU`BHrtCDxCUo-Qq-l+a2+BE&#+N+X-WgP_T1YMF}r|yW$@m7)yCu_%w&8P##0gZ$#7Kq{8LlgEv$+(H3?qh9=4*HS@lz!q=N1x|ew)52p8_ML${bD`RG4<QrwznJ93ibts!FZwUd+!J&SRXl1Iv~?*Mg(r}gJhiAV>z)b(ra$CuTSoye;yp%-i@6TK*gpqTH24V<O6<QI%qsOjAEN@RN!^7&Xb8HX}DXtTtOla3i77W7oS0xj}x(|qo5!Y*aQqk;xUG@hog>uV<#c`WNxp&K(|`4?9mCo2&Y9M%Ylqg?E@8Xi0e<UuYHjdC;`rU_XRMMo+3?uN$7(p!#XC*79kE%<0lUafBTQ|CaVv{2u(#V>Sq=$Dl7(at8<}$+d8?53=beRpxZy-GBpazyxZ+mvrY^^;{4Zsh><te%(Gjw{?v(|u`rthxRu#{njFF$2f`aP1$-fD5;wuRn?cD<90J;9$F%q!afR2=Z!NW-iG4xg|FNBBygp#*?r%QEQ^+^~y6jgqJcp{@WW44SgcF58>DH5QarZd1Qp^xqaPOI7Q5`{9lLhw6lK(=+n(Jf`pt(kN<lXaTkm&J;dn-UPV8}|sXr<lC7E)8nqh!)s1Wi`&d;+f$n+sRTKc!KCcM==0u0ktd^=ZBY-DPy=jO)@0q<Uvf@^ZMGEE=3iojaKJX)l>P+LUa$j#s2J?6m(KdClsD)T5C6m+P#|-`Qf{5{^C6-DU+&TEdytXJM#4vu|jVE#)7iaCsqjJ7P^(nRIP@UGSXvYxkrOou|l7qC1FMaq?<h;YdKlg=auj32;D?>nS}x`v2^Ku29nSRRU`_vii>J<CUPgt=FfsjBrS|R6b<T*Ck(Q^-(&$I~~H00mU|gx`?<)QV8u4-vrt+$YQp4Pv3CT+eq?3wsGeiFRK=Io!!M_d<r;0KHt8C6_!v+NVj3nMv`iGp4dbB@HOUp=E$9@R{8oprD?eaAR;zwa?;0tY(s)$4QUMRya-$IuW_Q@^-s+v)`rT><pr)0d|uZY40Mv}(ox~B3C6XI6Tw#^Qb0%HdCcVyKAMr_NMr3Qw12L2vbl$p=!|Iiwc1Xys2U;-Dq(_2um=byAxgwQN}(oINyRkd#_DSY-2!*&)&{Dd++T0n>UI?_4KjT6wX5?(n};%9akIltkkt(@;e4)Ii4L(+Wu&U9GXJ<XU&Ei;avaFyGrv?dFNR0GhFcgYFJ*eS=~Hk(QN{*Nc`Kd@{z!(FW`BerpQ!y72>YW|Yz=UteC%rclxyyjhaqX1VQP&jf6#Hm>R+JxE2l&HMf$h6=$nhzMP3=vxL@L{Iv}KjNkyv@(4G&9@ZO0P3unU{=9|At;lG5tENS+MY;g0g_uijNLY<8U@8fg02178YXN(mDf}wwL!<KhnfJU{uhd1KLJ-e8LGHOBhC{GhSb3gv<i?~xRy#W`9TpkL?85X2Q`b0W=Zm)cimbC+*Ch_fK)RC79NDBk+8thnkXnYkw*XM;(eNd~~!erVw2p><b5^4zWXw(4x<gH8uq8=AWW93N)59W9g7md&gEx^PnqHlRO+hI<Dys~LK2`Gbn5t+1dFtdt!nF_sJ1UY8Y7Qc=&7LWk5-!F2p_|nxqcI=8-H20pndB-Np=XUPy>vYV|pWX!V1D*BHP(WIhe*^v(ou7A#n)z$x*B%z`9B^2}@H4|v&_qt?F=H#gYVy&5Au9aZT93W4j*$bRFS_RkClJitpRSQ!Txva`yTbz_VG`eTWX}}vOjVsS1afgE^Pb{NHNtK&ea5y!c3PaTL!2s7$U1ib9JtF2z7?0h{Yig4xy#c+p2zSeR7^fpmLhpRh&Bql6|9q*8<6zaA<^^nQEA5MA1^K(-(F+mUtS`<*V&V$-f3lj82^-gbrOvq7UIzi;^@E;dr5Up0m+PSa}*ZnnZnjVs?ls;5?2pj(WSI#>Lsbq{`GP?>W4kVP2@}LGo*jViJPZl#Fu;ht|1Tq{q0|qT+FdmqV6j-=T1pPz5r8rV+ebT@L8=@HhZU#s$y^+P1BNw9lf2Eflo62?f-Qy`lr*om@%jv6%Y#uCnRgFiN+tnm_tA5&Q*#en=ellC$c4%847EL5b9uohm?m}K?2Y08K4an?&>0vl|mB?M@-k0b9cJG{JKI!5>_6$B!Q0yxmyO@#8-aVgZWKTB#o|jzqi_Mha;Tsd}5t+p7v+|A8dQ;`tWu7i2ax6#F%qBgztnS25)s>VP=s#99p#1-n%Eo?-gSN<Um_vF7N?=;HBH?d5W}K3X%6ZQe<|7d0w|5(QV&&$__iGpV>9?O&je3{$?{?k_^A*o}GP5MhEGV&}u}-cZ}uq@(hdIzO@k)mq%DEatpHw^;y0X<Nce+{D>`8q7HBO0F+4IBaR&Pv+^Y03<|Zry8oegi+%led3x7d)y<Nvn?uM*#!6@!q5F{(Qd(!Qzm2Y!W9X~8s}!+S^&E!Xbw&bc)z63;iAU#bA}R#vQ}3lD;LgT=W4Uiwk(rb8w~!U3i&Wvd{pbgQw#3qU)sv#v>kS;wG->D)6TZFwIr~pwt#gLz&vH?8ZItQKM*&##V5s5WbhioB$pbp*UB?!2rww2OGnh55MIgN{x{=>?w-i6Poui2mFCm3N%-loHVo>0zkd`d`{TA_G%v&FUtgaqb<E|~t=W=N8BbYWz0j87!J%goWIEwzKtTAu78my{quunt1LyCVU7LF>12QMIP&8I(3jV>gtRF!fRUGv#3W6P{*ZF2vBvb4cWII+5+h~YH)Eg>D!AL$L0hXomrC((|Z%8-(bBdF7_IRO6V`Eata3JLZZp998#y{ZyuWFMA=E-h2|y3^Q{z{_U^xj^+GqtxuMa&2fI2=MgPthizcx(gi{P%JTuP7~utfUy>65AvtxD#6z+_FhF*h6IXC5``k~YW-%EM@xD`iHJpb_9~s|<JuOXp^Zs%m6t6*P&UAv-M4TwCm*}{3Mi2I`HRe<9AN+Qlrj$7v&j95$kbBS#=V#$Eu(|1Qy<shj{A?qsA-~kP7C>DA}fR`9$}6KRyBZZh9Ws)&JNAhj8}*>U$>P}1Oia^!r;cKH()SCnBq&`!qN9@S|jIddC`HfXR9y-QWn7<IdNMIRt^qWgX+T5Pq>k~b82hJ$qVIo>2-VL8%)>)-F|3(p5ND7#tk~l6ysCz6{4t%Cs#4H*{x>Rs4wtz5wBVXh$oN*JMIPta+{PHWF(gO-32^!Gz@GD|A0KB-*7d@2`#Fp*k*_EMcXt5s_RRz%QUaDmuBws;6ap8#>&eOdsiqdh1*T(-KoGhA>M!sL7$chco-ohBOf=NXO!--|0?M?%0+kStiqrAXZx8BoJXa+SWFQp&+T^3@am>#&*p<6LYb7)P~;k>w8~ks?&%}W#@=&_hn1)W@pSbM*pO5*#9e&f@geW7TN;|JIuH9rUB`!M|1et%{wGqC8!OGUEGkh4If|=JQe*`1-4?M02eU$1o^0M9?#yf9i{Hc<CZ`io)1J?UA}ZrOmfx*fu%$3FFFNOE1J;y@<Fz=icO!~Y_=0j1py1aQC}b!t@t%w7@vU-=ZYz0}Q(q!{bIsa1hXBtCYQtIiNO5&`PT65oqy7Qt{6TXlWDO_Un4Pq_0>3*}%nVaA(L570VAEmjehxiIWZOyz()5h#v+d<S91B_l?5X))-j`*{TgiAwe0lE1abdOR4Pc9bd^JUJ?Fuqf4Gn8QxFBg)`>{u%X-vH_p7<PsV8Ol0CAk_$%8KH|?I(7hyI&tzMbJpJ41YWTbw!ZC>Ia0g$Ey|Ct*5G)AEE|dA6T{5?6rWPz+PrrpONas56i|P9NQS<DexRNEefQam6E@$#}N9I{OS-ivlV)qF{oT5UU8^Qn;sb0SVLQ>a!)U;rg5Wdw>zHsYzkVdosA<G-L$7kRn>`1a#AkHkY$E<vAz%6zZhI?i;Hx4ZwSZ%TnYBpv3?EDGIW?!8^JmJIRs|QNT?b)-<-IfVO0J&HeWiipzn>YyPuz=cPscA7wJ8NfID)L1iMljN4yPM(30B)l|jY4I{!lqF%Cw+G0{xKzJkR^V~hM(ijbE38zNZwc~F+gHclk=%yJ1%ezI7%a$L~K_HAvcTtZ8PM$Vb&d?^`;24Ulhkf*9Immrelv3MM%a!R}RGW>;S`ug*}a22|2eiTVLTE32^MgRA~<r|?-zaqNFFI}qjj01hlVDtXf-@z#fJ)p^Y0W0(PFc5j_{iZERhslTuBg}0l{u{a5x+llD07FsoD-y$Z6DWiPjjYgF0~Y_Gjuf`ez^DkB@3EX;*bO45Xg6+<nnj`E!Z)2QSF>vZV%`)Z2nLjFGx2KHIv6*QDBG7p^kQNk%C0OJIKk2!zA`-IiAa1F9lFE|xj*-%e4W`lxvP_r^hxu-o^ky5LX9SoSdbb>y2sTb0X>T+nclQhjwK?c9ONd(<-z^5%Ea+Wk=Q(Rbl~~e4zXe+m^fakLJ>pGU-Q?10_ZyT2O~;WTEUqGk7ydzN9i})z=!f)Y7aGuWaO;rCau&qA&~a?=z6d+-u?R+Z9R!ya-gf@*|qfbjnGM!-~8HlsplwwfQ2~$=E)*R8COynL=%Fdst0zuv~X~4(U%6>SyJpHq@X~BB>)>`qIPu87ouC{9g`=JWHI9F<~Yv}qiMx3{NtWOA|89vhiTtz{ixJH%+Q)fmOQE$AMEku4eMGGLXD<M=o_U@%-w1K`K?Z_&meY&@bzK`+MH?g+#{OdK)EJ5uvVuhVXyJlI4d@UwsW)@6V!kPPQqbbNzic>Z<``&K60+h^)L*qB<4VCLt4!5@y!41{rHkzu^&Sf<6>pdRCmH7sE%qH{hcl~W?%Z0JGO|U(F*_6;lVv@xr?)JN%Q3RnMDW@f6a|+=E+XwQBI3$Ib}9yI3<v&T-cTm1(S}yPH%%Z=``n^3{XTCG$zL}cfl}#tMT3|8Xwqo;%zbJ@e%9a-8InQxqYQtqX`Ru*IY0*IKw6%2J|1~X(t%u^K}Y9>D2^YMhvLVG#RUF9Ri@NE)g9{<x(PJ8myaNQ11k;o$*Dj73Y_Cp?I*iBX#%OV3m2fsBxRPx>dxSaA(xORaJuUz~G7&a=!4^->q!yqPl!#opl3jW(%&XL<L}K&n5afO2Rb7e(iwTTTrepEds(lU?GfaXX$}8jGAHk2+ea!sOV3?uX~()0I+ec!AA+0m;0BhuA*wk#$hwQ#03!}WZdCR$A4E`#U!j3eD2@{_bU-x&GJ3EG-in84;7;+Ka&CUnYTWTh^~e+6E<Y}n+FuOI0P9&Cv(E3vkNyOtj_6h%#>C8Be!&Qwym715X`6l$s$K)_vxae@bI=4=xT-UWGz2_Z*})lcUI7DBe;fl5tBX9vvLK3K9Xcvsf9JG$WQMOrg@8~Y=IW!vb#Vir6>AIPkH>Y`C5u-8FYe8U0~P$50f>>ol*Bwco}3jzy8I~&wPRqjT5f^4OWS$pW|j~sM?1E^nmr2VZa*W!~WZO)_Zv@fx2>P%Qj1EV@NkX?DSW7C?x+aJPBeAp@n}c!`_nl;8DZL);Yh>5L|O>;Rr2FS`p#}3HoItc6dN>?=><!KX75#=3u8iydnuB&Q-mZ>>23cF~DduIA`7|uiX9%e3vcY4R?qtzP?QUrT+BV*-KMGmz7y7h|&ogTtJnC>c#7!(S_@8g5~$cBq!(nX+<6bE^Y0IaDXDnTWyy3@GyCC;IA^mT!44Skt>b++R9(z48`%5teA6BrWE#kb0SI@VDyQp{4UW(Y+F~1L>{-OVti598?V9MCQ&DMa$9=(#am4yteVcoaTK2M_}>K4rV`xqLcFq=Xl@(yz_J19$?U-IS={0z2!CIeRWbke0pu1^>;T^sDy}oqUjoA|S8A1GDyQ%LOW9f&<xul4ybJ-;qlr5M?Iofp1iuIG-x_s#_xv@y_v=i`>ut&~G^a_Q6e1P3KH9;=iC+kkX}~-=Ye_nnPQmHAtpy5<g^U?MVudiDbY_LNzS>zD4P@tQj>?<@2ltei>O8jM|NkO9MyLB1{a4A-n3m2s`Es;(Enp!rym+`t2S5R#Vn}*xcW$jk7?xR?M9Q^3nN5v1rirk0sm-H?GcCrZN!m#I?|&Z)c14<FJIY6lGuQ&kq*SAT=?JcY8&E5B?7v1mP_kJ_+iJqn^1FWr9bU8#Y03@p56yQHg)hETW^8eN7q}JPRmCyGx<aAwM)@F(X@iCb!&;30uYP)4OvS(HrNbyeyyA>13XRF>1w@XXzW(B<Cu5=Q)`3XUmoA^(m8maRy*MW}!G4A1tucF%XcK1X3&Rv$10vKwQi*v7&E~<iD{7Y{oN82SE>g#(V_(7&la!Ep=3&L)^a<(W>w-TI125I!){x*8YD$BM=x1ZWahk=CYg*KjSrk>;M_%JATi1UFul>`mkZ^V2Fp<wG5(yP@T^q9#*1@?{FE4fL!gQjdZfH{wnh~}1>r*K5;$|#fp=cPh(&eWR1IF1^*`x&7fb$zx`>pJ<oo4d~<$}@{_wqbGg)MJXbl?2v=TUFHcO0`}({M8FdkW5zw02afnlHh8q4EkV4@qSxLhG_H=;0)dwO)77g;!FP999{6pUf)21Q|%#&pW`?faUMP=7$=4YOiUrt`(_uR8&oA<P7ZipGb6jgxL%w1+2ibMZin~{}+ep5U(Hw8dACr=5CoG2bSG`OKpqTas4jf4fNWKldMDPeS_&4cw*$V0i#0D<^!3-MJuFXG#QIpD;T7*#)`GV77O|0=LbIqwZuV=AG})tIqXM6NK8^#14DD03kU8l+u(!f96Z!Vc*QjihUF;~=eg_;lE7Sg_)hPaG%V~s6_qi$zwSKvIef<i(qSVG{B*OSbWQKlj^d$77hbs%HASgrP8Tj$rBPKQN447Web*z*x+y8^$njg}8g*$By05l6>L@7v6jk7D<o8lRe#1SBlmE%prhD(yiB~Le^re`*Skrl<Elr!O7B8-@)ek=*Fo^8?(@3hW+Q3K5I`)m!CZham*T<XFVNzI`KS~;b#|B^6;IcOAXZa@g%qH=PuV+BoF#89kLUJN_nXMXJH=G}cx!K)l+H2lPVf()7rg2o4E{C=R3QrrUroJlmlu0FcDdYsp^HthMOG&Q!?sAQ0dM3dS#`1aMnl3ZK+=9*>MA@V`kwff}hX~69>k1&Y!pEH~dX`%(-O-y<XMb3vU{S1!hS1RBSV)zfm|u^?W*Y?`vld(UG-v>I=YiKFL`ED)f6*n3z&LLRL^JL}icQ_~C<d3up@}xn<5B0GWi(ckG_icutafX6&vs|=nT0P0KW8HOz+!aWqY2MQ54ul?I=4={^%`iOyvfsB&r}lE1tfwqp}4acjj|J?++?HIHfBfd7V~FsbE-K{gesf;W>2He)6j$U2I!w5!6<C2y*V<+HEf-(-s`gX85;w{j<p;da-qzb?EXplp<u=K7q4gMTPIOgL%T>gT2Ql#LqlX6la+bL*;1yGcnhcsHiyWDB_l}#^R9lgHUp)yi_4r$@(bf+!c&V1>!ZEXtv}Mo$;S56GW)#|smXpX?_Fj>dYEHx`MwN`e$!PHy?^g}T=M5ADB={}_+%+%C#*xx4%wV?XlSOYE+ni^Fw*Cn7a+fSRp);Egeus3z(|f6cZSXGZC(T0mJp9EABRkup1?juLQAfqF>rUAIu<J~@pF}q(rh%6Sb+-Jznq2{$=~>>Z4+A0g#1PP-l7|>9u%>Sz-~fUld^R~m_aJ4_?x}7IsC*fj=Gh;u?~}^;ps4o42_Y1acvpM_ZF*bfv>Yj53Gi_11jDV#M*;bcQM{N8EOfJ7rq!Oc*_itz_tfDzN26%Qrz`~JUA<ll?$a}jSAW>{8c4FW#MvwvSBH5y?<A_7w=g!6>Y9~h&Ep_s8#CK65X(SBwx`yeb$r`E*yjC`|qTu5)vavcgpj+h3hM?(EE@^sR}&H>^tzm(JiR1b(2}PUpfB}J9`9$IyTjKFgNRe@@YNd1&X}$&L4x}sljl9(=JkL6oyb}OcK(;FXe+xw@%#M3+$EtNzzY;#qJEDuxASv6_xjQD{sGPk)vUhqCxB7|4E*<J;c>c|HSpAgpFPiq13{Ak}>=$^5u$R(Ud*=Qt5T9O>qy<&9%JA6CHmqH-SevOVfnyuz>+6o>uyygoNgGB<@702Fg8kV#TzT>w|ACx=%y7dI4#4Nv64C+x_6l>G8lVHTB?jD}TzXs-&hCFv-b<gZlb(nxoB6rev%wXt*_8lX<l{?>VTW{nKhBn2K}-Rqg`=yjHQqGn_1xL<-EhID^_2F5*epv62eU=uum!by%KinNeIfkOW5_t5cBe*LhvGmS6JwBhUL9F%Y|PY6b*a+7Y^%*Wg#Y3ueMEj)6oOzI#ko^3XiDF(#6NV6%u5$eFiP%2TF5oUDB{RaS0O4!oL)>7td^<|9X6ac->eKCIe=UB#!^GQV=?y$W)k%<pfZIsNCIlQo)F$`ot${zcyi@99cu3B<Zys4kZZ71BF;!nc6@`A7R=;H2LBYk%cq@HuZ{^#Q>z*~R}sq)W&Un>b~#(&cn<{>}zeJ}s#teuQ_tE~dOfP|0sVmJ&?brUe@x_XAugz2V!Y4JjV@&bD{81u%rCJl@HS_^0|SrlWlv3}LPz&{+Tej76L;kxz&K>Pmf<GOcfq@X=!sVID8NBdNO7TIj>7-`_)}k|JPl8Zb}VsEZWvE~z_*FiTKrag)p--+K~DUy5#*=!|gtVPKOy)%xzzD&b=*X#(LO!BE<gM)PcJ{CRxs6*QyNdho8pe{CWnnmJKF(+&L_u}A8ca6`EtW)*{Esk1xVxRw?u;kT#Y(h<5*RDeSDDjM&(t=@fY1?Ib(bLY2m+XL`$U`8Z`v_m}760PN^2gl)M5<k{!3!fS9<E?{A`DQzYKN+<AhxX3Q!hIM#{44PhwAM~CzFKNm-h#1@zZ}tokvJTS^LmNHSz1!mr&!KI1Pb&gLr-gthYJq`Gk|%4TAF)YDuqT>pm_gF%cXi@IWQ)7v9}cz()@iCCme#NkjG%qK*dG0m+ki_EJ<qq+(%}uq~~6i7@Hkqh_Rkse6aH`>EQ+iKxx8ZTMKz%5*&RK&pS9mE0rpJRrnR1W}*`)Y1b>He!WiQa0=kQ!;wt+OjNv)P5bMh^3j;^Eu5{1%32aso=F7D2;RzkN!9fDwlorVZSL&pu=!{(ck66A&B%X#4QUU=|3_LQ$a-QZBSsh2F5@qb3VvA2Rtd)!_WC$CdB@1Eun??MfqD%iSxbrZnm$nGLt^6#ekw9BA7TAM*a$`8^!k&hZBhD?*Cik?KJcIeO`lLhbqCfTyX<WvwS?bD<j!r@NKP8wXYTAvbFz^Mv3oj;p?r`Q2StAJM;B?1W!tcx$a-p7;nzAI7q2<=X1`<F22#@uqB4#3olHXJ1;PgYZ#5F=!x~bEL|wc4Mk?h9JYb75(_+7GkN2;PaHDX><7J3QI1NF!ZHeG&|2VAfoJ2Bb5<^4984Y4Ul?UA-dC1Ye*GAm33A<XjcJvYxn&i&<oVFJVn16pW!lRo^w$Sr}k-|xS(|Lj>H^mlkrIy6KvH&t2B#H)d4u`%TG33}fE+=7X_Bzjm1|5QODILb&-k*E%x4zXP#6Z%C=CA?iLL>anv~$I<Z(yC6PDF#9vjmV4q<61)jgzZ}a$3yMgy&M?)us+gl9Y0(tCXUA4wq`o!rN2&HM73+3&)+Qr8|t!x-uGs`|IyqO1(TqKdka6u`Qd8aRA)Hr}iTSD@GzU6))Cup<25OYt^%3BBu3m7r0W=;0eX$e)pIwXczHtD$S!5;ZKWwUuh0d#^}s>Q!2!vGDQ~WejkNH;#}1P@V>ITlFhN#RwFxKM+dyntrr4@B4NxwRM^KZC+ETV0=Jc)>)RK*Su?}ts-+pE5`-X#DN$zqT~M9W>%47g`s5^#+?9Q_FEU;3JIxJ4&1^oy=A_qHyy$R!5H2h;y+oxF+vsCYzuBb*0ev7tQR)^H@tR6olLSz;^ZMGyW@r9tOFWi{q$Mx`u=OvxOWu*WBhcJdW<MRX6$g^8tzf;EPti4Fu(ubyKLCg@P-a6MS5sm^4trE=EkKO&0JNzPMiucrDR9Cy@q*7e*J|!LH?>auLbt$Dliyy@xlQ*%1QujDgJ%Krp`|RI({)7~9db2uSD(s3%eA^eqf+I~Ib$69&z?EQXLV5}!NKlLd87~q^x2?Q?R8V~kt<~Hc&Fq464O-0)xt6|;<6aulP0e@c(&{#=!9zp8Zufg8VBow*277QFuNrbwy3``u*IDC+lG-J6zms|Bm4>g(ZK~O4UHS*`=5jLA=~fz;gLKO+b<-GVFjR6Y78<THm+|Naf+!x;6SkDl_&F4#TmDRY8ZG9O6;3B@axj&Q`<eC-JP33Ibnv_322LS)p-}{Y_?0qVJ>-|pbhAhLQ0QToFxqTF<PF)&L55ygqoP-)X2B6@r#iD2N4vxz&gEs;9>(~p77~pE3&JNcQ_7HLWdGoh`d+xfkDv9;y-Q5tUKzkszthv4TBSK&>HNGK<4L>3yL@x=Ig&tId(P7#GoYl@_G1~jXWcCQs17c$>5W;sK!N!t<0mE({8#22}Ji|dxaP^++OlGEP{VZjgiw?ORpqdE~%z~Y8*uei+dx47s!Tmc$uYv9l{%_h||#YBEW!3X$<xo)6&FHdM9+ye<rfIX$-Ruc$HoN$(Q)=?Gq6TCKi=sliy?&PmOc8IZUn~BFH>5N#VpO51n&$cK<<l@TI>FAcuC*4N%RAhZa~QDK}ZK!vtJ7Px8LJsy!1Atfi&dx5h2Du-RQL{chP~K@O@O_8vR1>IbbTfK#PYwU~|{pExP?3jmhL2J(O+uxp6HOtNm!Y8VA=vPS&Ov!OHGUqAu!m!KcJ@)1&SCp9sr(8*^qC(oiQ$l6QJHqOoN`Y=J>!OhW$cYy`YT2AoiM*ipvsMxL21xg^Y>VBnmwCHXyM~p=lc#dcQ9ECkR(eVoCQKzpW{4E_Q?e=0M^8bD;L<A1fU^A*ll|o6VA|)=oBzpmTZ|Ch7G&#6>zN8!g1y4;&H~$k=Y~1AOFQOhF76FhOyiRO{B0ZD*09tu9&1z!5Lhdh33PNlGmDEk<_{zb?LCIp+MVU_s1dFF&6>#z-1$A3lbA+;W!(1N4A~fun2|+*{6c+`r;)ZZq<9;>E<|hfH^gwiQ!+=1%@iD*0Tdf(IGK7)C*CUJ50#43wRxtFH)VB%C*Sp|T+ajL&IN`S*FA;d7drZn-1!&BMnRh8I0isOH3<D)INHCG+>dL4s5pcL!6US`tTD$*~wzgED*ZFYv^K7$rHiEMaSNy+TM&`S=5D+Z$p7N2~7H%!bWlLQ^?1qT)^=%S>{2-M9c^?3)*smJE6H~c~HlWJrn6qR)z02cO7Xy2H9G3Xc|JI#$s4C$m{{8FYKMOaiD=La8$^|Xw7xY_9^3JPlhB=;A4%cQ4i?LuS$%{7)$sMqC?aUohb4OK0IJ7X+y$Vjq@%&_6fSP<2P^BC$5YO@;*U@7|2(&ydDM*6V$jW;@MAR}11yh|rA*XsdFhs^TJ5&ONLXy?KbeD6NfI^4)TizMaDMv{`bCa~F?k$9(O%Y4h58jJh;)-8@$zuFIuw#lR;jvwf^@Y+fM(c`((;eEAmEq-nyilG$>i(I>B{!SKLj8Pj2*=tKwfCN5T*BF0EApIiSkyJpnBU;zOa|Cc)L0QaCAA|2Ab5`FMKi3ycG8EK_u5rxG$Eb>RuRg)h1>d*^1!)ZNUD!5l(ry5^+7{`S3pX}tIfEu&>MBu<rAOv)3yRM4)DoJoXawLBq)%0QEOPfFUv~9_!XW?x(_g83u~?CR`vvi4U%UM@w*e+frA}~I{bfpipqTvll|PK`qo#`p>_ir?eDAuYZC0H3lz_nnSe@Rh`~js&Bp3MsAlh6#}ID3m-*J4`AxgJ6x9mIDgKk~wd8K%KeU~oY@<;b+if0vRinF0(&EU{4Tw4OyeeRo14+w<u~pjr`}1c5aBEZMlbl;#fP_M%%aieWR^tuR(^~b_HeF#NL%!UF06~9lg9j9w`dMOeTk~r<2%v!`@vLu*{Pl(agu=1km#y)(gVjr66EY*z!fzN7wvTXESz;xev~>iI>M#^wiwstH&{s1^<Ov$i;LP@Lp~52Q%YZ(<NVitmN-rA#R6})c-zZ9D_yiS^1c7j|t!z{9q$-^ah%%6sNFODfM8!*wjBO7XU$`&@TY5%<UeQ>R$2%K6#8`&QG0z_CPnb6}<1jdH53a$ThkVrcm|jNasb^Q*hJqa>2zeA&V}^LvA&^#73=9(iJ~h57{yDy34a)fig)^UuaGFCu)Ys6*@6~3q1?B!qId#L1g7X6V<-~Q!b@{wCOeR?k{RF+Pv79S;;scq*fr4+%+(r=hmEby|EEcaA17mwp6A^q}`QhiSF>ooFhKg%~&tqZO`KS^u*1l3fHL$8FWL(|Z>FKZ!Grefu!pOp@%_*+9l3kn9*xSlU+QFd(Gq^(syOeI1@#Vd-5nOu%E4k?mU%$hJ?|U*FC{NA;mUW4*Tab<mi?b=Zee3T*1n?)vcc*RAv^sGXz1~hrz=b{ZkAK~C(``T-G2yhhnq6%P5TLNpy4$syEqu|mA-V6ANQiSx<#*S&9Cu{6Sc4v=m^o<oqg5qLTYsIN;pO-7>0w=e0pQT3P-t1bbN!B!K)V9rSm+zinj7b}LYBi8S(u0aH7?*g5Brg2436!URvtje&H7c|u2}*JnsUt$1_s6v{t@v7Q-WUjq5(;w!u0|7XCm{~W$;%bCF}2guSslC;Ns1&W}r^LX-Tt;Y{dECR_iD_wPuCC<jFNAyVWk%Y6POrHAJ+ei8>Mg_DHyUADnsX2)Bj;8?w)+@Ues3^Pc%^B6z$3@<8+T_Uo*5P|tUqf*)Zh0V+lv&!K=hWxhGb8K^{{C%TMReDg1wUevCTxN}J=@{vM#w?@5TxF}aI>kX_TN$VfX4Wcc8Ph~0FL2}Dw7`mWl5uhze!WPo^p4Ae4K(nN46ICupPq4blCl19xI>$@ZS5A!C?=dvz0I$r;?mb;bF0apUQ@M}>_kzq<rCuxz{vV}}4#>m&uSb8=BXsgz7@N+SVA3^p$Ge*d6F5xw>}EG#UP%y*yI3B9v)e1hkA|8|$X&RYkpwdTEi9k=e*xq1mS?gJs=Yu$vF}vAhayY~{-NL`?-}CF^T2^Zh#nwNa?(L_i%hU~GYdFankp21%PdMCbLq1%W02<V%(4vbd;^mrjOeU)$xw1sFS8ik%XFWMMr>X#@ki1hkUG<#VoSriMg#Nzw`Vb*3VQIktrTXs0%rZJ{g55{!p@HGkl3Gvq`f=$q#x${JKe9B>CrJfX;TO76->OJ%|zXm?nedk)(H?7eei`}A8Xr`Q&CKk9r(%1koCY+bOnn&BJrQfHO5ohP-+AX!(F9FYLAabe``)mMKBQypAHzp4VU}ZCX`-2ZA(Oj7M4>7fQ(vU3QFAni=g6wSInmqP>BRm>AX#vC30JHcnH`L<7c8qf2dAccY<XDkLD}hwK^1wbj-Pjx&e?<_5K7hTeQN?gH<@OfQte0XmVw7RfVabvdqT2+P?qd$@94?pXQ&4c}YUbytxQYQxn+L+kXp3o>B)1Oc^HL1wsXRv53qhiQ|wF)k_ULrMQ7zf=V=4P_mUx>uJEjZxCp6uVj>Gc*sKIkA~f6qI-d+jK8VCAyG*fc&TkniZbq#t4V}pQ6I^E@a&26#VS7m;wBkAh}I8wWen|GyRN5IyLl_DP9TU(RtipWA0OW;;I$J)V%|-A-3!=&=|K{^)1RG}=A~B=c;`}E3SHgV(DeLP5YSW<a($I-)OpUdg&X><dtjR!cQzmW*n9ekz#BU9pD>lTT>uiOhGYSWD|d{8PqxE^7LRu3?1OKIB@g0h+T#rnbV9cSphP5WnI%=2dc;BsKV)=;JBlM(etdDwTcK_zIG%uDuwG=}9^5v?SRRnLfB#ug{ew&@j?&LVXrxiKj|@wF$B%Z-b^m-Pbk2W3>c&FV1b$bYasKJS5uDx4BE(R;m_nTZMH7avSEWX#pEzqe>Ju^w<=}N<;u3(K^nDI0j^5!GEN>QDg+c<j;j!=bWNzTGn7kzXo@nW4d{~{8U;M|5be^v;*cRb`%}(=7XkJ<{A>&A0F<SBk6)UPTohAc1?C;4s&gowR3PKZ3$B41K#pE*SKzJo2M^_s$2V^2()XkHcv(R_`P=YCOpA89@zPo4cl7D8id8vx@>Zfaf>AW!lr|Zh0f6im;Se!L|Lq1Ul`yFm`6$6<o$f0@=Dd|!z`jbRSG@es`YgY$wFT;GjBvjYQ2x3SU1M;Wdcy9=mdf+rgS~b4YbiFj2{pmAcBZr8niF6nOb{fpz*vTgTCY^Iw)P77gM=kg?LUFGRqtTb%s+FpSP9Q|*sT^`u5A?ZOn|hJZ1UO~uYkkoiZOYAct-H#Uu=y^s)&|R`ShZOk$uL@Y&4wLS(wSOY#5dg-(kKre55)Z9;*)|$jQ(+L;M()c0R|toUqowSWlrIgKB?St_eo<6&&A{d`JJSxK2WdMMX>pHFX4AT?2%fi88XGQ&K<G@mM+Sd3<`*BAE9g{!XLqC1&@-<!LX03*B3ornCM^TX`?HMLJrfqGhG><`)Kr>=YzOCHFv-cnj$*;`v>!bXn*~5Y04PF0!X#|Y{a+Mje`E<$z{|@C}^Q2c|5lYgSC~W98eyf{k*p8+e$uhwDqKPsf4aUJ9SHjzcrIGn&HdAH=+)4sMz|4XO&oORXQdW?r*M7Jh{?E4#*0>6mgct@)mvNjqp%l)4FUAVRe<Gf4Xs8W(6j823Pj!1+bDT2{BqE4BQg$nkX9?f7#alEN>3lkD!QvtaQ(p!3zgJ-<Z~lvt_#w=YNVY@J)|su6FMsI<mlJn*|rMPiDtJarNoeVso0;j#8~6ETFwjqt=OQD^%ruIhNKfKE-+0S5gB4kFiwufP<7|Dx?cZ+%K<WlC_;yNOeY6;V;v<+oLpl3+ro50z>$r@{8E6;3i7r_={RIhwH!X=8t7}k6MB*#d7r7(44tNwTlrM7&j39+`V)Tq4z?AbKD^oxKFF08{blpq3^`hicbq%3jDV0^RHiGwXULDa%gVsWv_MUaXC8=z2%1s-A@EkO1=35(QHTt_~6^OL-v8XGtY$Mk?5;aJuAHQyK#S7#WBCz&=T@(op$!XSbes4HASJa4IWFaSs~Aoouja2HhM=zl*n*WfedfK={;(4;f0MlTot+mHw%<!aWi*x<Lror{PAQRmSS6Rv7i>=d4E17q_6Ecb)z;0CpId_QE|?vvv5YX&UW@FXQdQtyE6kP{XOW@Mt0nihCfY_D49z)bo?GYr$z5;X@4y8>G=C~)HL3lk0pUn0^L5vVC92VMZ^-_5m0vkcu4gRg)PMp40Ia>TRhxLV>NBo^dA$1{nU>Bh~`o=`z>H;#DiQ01E}&<wo4(?tfe~Ds&I~)DF4KjJnJq;MQL6)>AM;F(h$V1f;LLN&JJhgLpjC>kgT>radx}?Uzij%gXkXFV;-#p$7*-;zX1%ToK+`Dqg+NChSrS39imfdyu*BM;ualA$0?rRk?;|iQ**H}d<tWiA(<$2<NV1+6^smH{A!do{uLv$b@Vs<TD`v-T=ON)#T)AEI0YjB4z%PlK~jx{MI>W;DnLxO`MT^t|DG=hyv<bmF8pzCB1R%tS599mn`cuH9dhu;_sMe*pv$x$J<Bb_ZOGrjtLb8OOUS0AH5Vd!<BG~^n7_9G6#IVMOo|IOXkBYj4fFI7)(AA1Q2He}eD7}#OB;umLGWzwPdp255BKR>LdKRXR3@*Mxn$-e-CK-5P2oSZcR%pVR5vxi3(E0(77>k<b-;(riY)bj_BaQ3H0^2tZS|$fb;;Af{Yxfmvl%i#EJJ7<%n#@HzAf-?!pvHSWQP&M<%L_5oJYVBR0!c3r!|BPcz^?Q(g&3*z?oFX;b2X}D988g`1WTEgK~AD5^7>|Z{qMb2#hNle)2&_$^6XG=A0}id~hHr3-s?Euyb8PBqO~!vU+SyDGY#{y2l$ic=~HnOVYvM)KH^{Z%*lU`OQ7>47P*3*-fUwS|ERzdUov?i_1)!&g#I=+s2T4$*^|lDbaOJ8kdb{V>d@D&K=eVzBq+*N%9-gqqxrCsAI4^{KRXE=N~T&K-R=AblzBfbj$Nb4zZ$KVMWBqwsa|3NHUp8t{!2o8ut8*l)TIFnth&1K3klFEz0x#$}y+CaZ)Yf4GU)^=7p3CHrKBGEEEW&VINu+edv3ptF+ie20_S(egI8SHhFg%paUjeKBJFB=c%zDO1dxi((}Y2?4A0N%CdeNZklwip}&gU)G6caB+R2|-obY;#Jn>PdE-O8i!%_qRFe!F1)P@-8Jf$fI*Z_6#6n+1ZaxfL$D16_IFEb0C(|v>zT+G)zE6P%(DLT~n0|U&$3}Z!@qIu7i`$xelgriB5ayegD>hSj63RN6Ege7?2Z#nKM^UPES2A0n!RlF6yNMpRc6bGO*&hCSn+8gw>{pL87v7vKYF4*rqOB*))(Qmbrc40vVA}>dU7bCe0&HF*wl8d-Apg95Ehd$twPR(F4*xl0)N39dWmP2Aqzg{>ndXeZ>UDAdv#~nJ{MCCu(A1qkQ2V*Nnl<E@;m(*;shS&oaR9(~<AFk0tJc2eEF~|hgV;S~ULUmUM$csqT;mgY=f74T;t0#_Ic)C*9;BSY_)`yrDQlcz{FNC*`rkh`sMh5khPBzV&0iG>U2v}J$85(|!04;CW?2wy5<EG7j!yi}IomcI40(IEr8R0ytJ`2G>Nizo>xE13rTkv*18~WQPHNTa-gQsT(itBsz?P(G<oB%kxy{U*7cX<I`$By@yF_vavhb(}*pe*@TADgnVGE`uA65ArHozT+#T7PFZ!maW?^d@oDm7Jp)+rZ+0d{P)5OWE`q^Wgg4Re>|8hh8)og0*J&MNWTwxYbN6$*<ToA&e^8zkCXYM80<Q+ngAesSfuvf_AeC5r5za}sbZ$*Z6C5ewsdKIo?Pm)20K?Z+Alte37tp0qFZ=W2(%?c-@c<{PER`g!Hun!&gd3kbZD%-(Z2Q5=)l;B#b_0at~4ds6<@s@@44>8h<5CK-@#Jl78PgTV9z3ZuqCUD?)1r7mg9$2L^5<k+dKmtB_E8F`0|X_cv?RE<)Bo{>j9_lQ%>D;q0EHIamHjc;x`llgJlK~bffJ%g5rL321c24oj=$2XgEQ%u-8hXzb{^%fI8_Ql*e^cvazFBQYh-W&s1ojM*F-s2&{Bcv>d;P%u>aX;I%o}A^P*bo1&6=&tlT{Fz7LvEfZKf{x5NtY(dUnJtCuP6#@Q<$g)5C-TWHJz@})mgvANm>bn4NdZ<t*9u%ly1lDJ}$wmE&Fl3k96E`p16QYvmq0ABTO8Pkl-MHT`b5lw0JwkxyZku=ydP;h4eCbjxY@(A{~+t@w5LTl*&-?oJdSnZ&0t{KWGVHS_VckZYwZ1B(XJT#Q4)@7SR*J%2*D{Jp?Y&Ed_uV>c@oo>MhFcp_bZFT0QW<PUokT%@SnUX6S_o*M+lVa2XsJ=s4NDmPRt$&Aw&nTJ36Z6~fwXCp%)<@Y8Z+pF)AJC+#~fGUB!eV4u~~out)TsPI4PTY^#tdYS1pwvZQaLNs1V>!ZUX#pOjF$Lm|_La(C_lI|M|9`zQa7t}ohN?t)>hIxmoHEFh-?;d;kzNJ2YJu5VO>OrGJvs#QUMJc#J>6qOY%mK{R4OyghZcpW&Gx_otO+khmFH%e-7_bcCfhm9)a42C28Z_GTne*eok1~wo2%M;PoxIs+%&c|a8UHTLY9z>kw}cjr@i>UyN+&-6fmf0rSzH^KOc(e2@KgK-iNg~^{yfw^&c<#t3f8S`SB%wRErPc}_W!yOGFy))$8<S?)~&On9%z2R%AiThydOeJ9sI(_+`X)y#Z{*qLYClwBw;tyVwT8H3LN1PtNHTnGP44yQ&G15g+4)`>o;WDecNbW)uK5Q`e>QLBAUddnBAHUJ|EM{eCQl@d<J1|vNXt5o1?g+pfYVVrGhDLiioIuWocsfhRWA*;f~q>Z``1woxa$p`c^T=kuBhLnI^K#R#uKVP>5P0o^sp($c1H0bmCNZY5rQ42Mv#hGJH7g=&m=$iV4Y&SQIy4ZP~wRb9eyTU_p%E2AAF7tV>nNl08FO4;sR&%8@68ax{PZmt$emu@ljP`D@6G5Wo%Qu`v)Sm8>h7DcNS4=7popu%stIsT)!iaFf8(-SuND`QNgo)|rXP#{$W8qpFDOl-OG8w>e+4TEBF}Wo`wVh4-Uzr5l^%X*_XcU=%INotTAm?3=t&@C!npUL7X6#_Y@?iuc)s7mwn$T8j#^?>y!^%AZaFrYy}1Q%Rbr!v~fYZzlGW_+)4&LD|ou)mw9nSPm4JOp~+DIEtvH0w^?u<<WBYWS>-dJb28;W|ZeSe2Fw@M*L`cuHY(d%LFC$t3)OJNzN#J<6pYdEwaLcc5-MG0_jKK2=9L50mc&i?tLM6ctw}dH8X{>>vnirAh#rlHeJox1fm|DRx6Kl($!;Ly`KUk%pSecOR&U5^25a9doa%d6nV<8m-Wp|0c^0;a7tfz{m#hGN9LAk<fjV)O7i=mvc|5&&!=98R&!JT1}v$|SV%fo`y;rOQ`B9Z?s3n&rXx`!b!-F@9{p<!y09V+1@QQ|y2K7jANlR>vi8p}sh~~5_k(->H3)xxh9K6S4BFBm#3{;806hr=4qgYF-#xcoDyGd8jH-Mz)d%i80IxePx%Jsu+Z;2hoLV{N`ql@qMmaw{%Z^DZ{@03{VK!??09cRNbl{RHU&-M{4rczrb$(waXUqNPf=`%-H=Ih<0q4X-L9J+^{J4-=USl#RuIl*(ZYq4@&)V>mW8@m+23gyd(R-Ym;&B>U%sJ+I{)pCyaw2>0Jn?svwIP~_Q0IWd`>#q!v|!fbPv;_m3~dX{L-_HUxTajNaSo&i$cR@pPV%*ySbx#dB4ZP@9+m|w2FE(yd^#z-QnpfgT~4y5bh)my!g>E*3jb^zJYeR_TR*x<>v`aQ(D`X4z-(Hj9vut*Y!+IsMu`R|!BWwdu)EDOsiF~8I(cdWzA$H3vj3q6V2E(QXJ<2>43pwR-21BHNht_sLU?krRi69553>(NJMeYzA^vC`d*dLJNb*^JX9OT-$e%Sr`+SEIw95|I3ohA7wv$taMSt9^W+!m$Am19HCkUSaa!P@-^g2ss>IR>+#tub40{KWo)fcGM-T9g7^2_0Z^|Zd<ywAtE0WzXv&!6JBWEvy18&p$0Jwiemxn?8MeCZ*SienI5c@BwN3jfTY76X&h+`WJDLOX>B9-V_dr&&d~T!T_AlN^j+vU9=Q8lbwJp}K@(3MHMWljJrX{TQfx$4QJqE*p;Y|FxssH;cifVWO@BgB*rMJ>?sAL#QnlU>+?uUj2>6F@hjZ2~Z_}K3n-g4-JipfOlr#Y_9vhJQ40**Zo6XVjsulOKP(#MrGBp*m1}UeI4xV6QB1wuog3$q>K58QsYATyK}jQh9<~SGwY#2rTMF*d&Q@ave)gpXqFUhegQsbroCl?l(37C^amHo4Ns9LQ}W4Lgv`K7$OWGEDDn?+iDt1eAjZ=zu7e@o*0?S$Mo{hxPeH-!8Pow(kKkQs3w`!Vs1Sr4enBpXrBV|o7F&OSE^q<1wYmB(X3Pu693o|mIL&vj|6aI1iNue^gAd|tsHmpu)@rINsoo3)CQcI&XH8^huu5&+i(C?wyw^bxa-HUOexh5}fcoiwq&y?4Cq>ldV1hsRj~B^G^Ev=->f=JbkS{m!QP<OuBcu{suK(wddEeIfaomcF<2`lmL99~{Vc;lc9Dre@!G?I7>~QdL*h1@dV9)%SPJiP-CVV76bwJr1D=Zy>=-8Y_KC(D2Bk)fDIwbhuNR-V{V|HeS1k3yfn?8$#X~AM~*sA|ax(3MC5jCfvXCdmwrmB()nnj7WuhQO@7eTeBl}RKYOx?>g{WnAW#y)HR2fkvWsu=7|tB(#A>hu?3C6dCh;r&+S=P-JM&EfQ^WLDu=&gH9F1MNVWC4$7NXEV^t3NXy4SdVl`Y*G>u5$s=kNce1$J~TIIh8G3$qCtK~t057&ZCKx{egz2!(ixvOARaiAw~#+frvoNgOkGkYE;5Awl4<{T%oQVmGJTO@r#1O6<en@}e$KN`p<rZz0u*z(yyappQW4-A@^u>zk7VM=fc2?ALX2YI60|$a-|u%rt7#iKN7l|rs=Amwo!ZDU<I7bNJr^V&KWY%aNlRln2Uun^5aCoSvzvgE5(-6r-ZF+%G~qRrv4|s|t%kh-sCaIdmlwu!MWQ(czSRL>%8=L2*OMG*dCX6O%!ca_d~)A`g?r_K=T?<gPMP@6O1FTM2i8GX4rAK!X~4Jd2*(%Z208~lJ77C|ni^c<m@wHqy&pj=Aw;f3a0r}psatw|EGwhyF795nNMk{I7akjGyv{?)2Le*mV0r;&#^3TzNXjMhIx<G1SF@DZ7>n_WXz2#~1f+_Tg_JP4k{oa&peK=QP0J<VmA}W%tla&QG7{033oAMT&t4li0^99F_{%&uoQC)GnX+IU0@|S@rFM#(b{V5oF?~{PSl%6nXzzxBaQ+PEUhkGo@?yQjf=rigi#ajqi+45smV0;**uM2MNRLlrmgd4J&7d$WDSKpY{8n|N%X5n0(Ka~@$OtbjQ)|FwTCV00QT1B!WoT(A&2zSAkh;Da6ZC-C3~<Of@(nmJRVlZF8xiS6!xxcl#6w6NPPget^nt<nlm^E)e#<6%m_HELQ|L0&9Th0+REyt2>&DOQ%M;bw<5iR_s<%9iE<>e0fEC0B`G!mR)@t_hCv~N`+@e?q)ZvW9mW#JTB#d7m@S@qU851(4myl7G9nV%XitLCWT)G2MJ_ySlh@zFg&2gN74Tf#hTobN<_rUhf93XyLUt~y?SToQ^wZz!ms#9s(3yhIuV0pz15-iF6MwKI!Qqr<7VeAFGX4AH6N|TMV0m)d}!6+%zRIYjozGws$;u~9UVyRacP>A`IrsB@_$IiX9@^SKg1n6Z;D4bIPB=snHmL22Nq25d}wLCt!6{OM2C1PmL9#<yRNN1e?0H|j~eCzb%2_d%ObBuhjZmflmj|Pl#a~ftCEDNF<x*_l7sDy<u>(?@7h7gnejSvrsS<FeRle<12Q-vay1M!{86F|s!STZf*{uSyi^4@2Qx<sZuL_=4Y2nft{zqP%m`0;_zY<8*|p?l=q>n;c@MkenvvMrMM%d!4e(bh;90;jZOk-N%QZ_r6SBf0|I@a^-XyB`|CLHMQm=?u-_h_ZbHJZ5n-J=wvG@SGPCb+AHD0E)O-R-L@diyW5=ehPFjlT#+A{r^PyX;ah8sGm%X=Gi0^yTOG*H>~;uHusRKv6~boFQ>ue4y6to2}AW&Sg+^d<G-j^J@u;v#MNULJvTq&rZ&wMx?-BcTQHd)XP5fM=3|4!7Mm?O5(<Ul2RROMY(0UdbSO4nk{OW+&9%SRKCZNVlgK=?dsWYAl29fxeW5NJgo;xngyVUTca@s4R^TBZ&!fsD_4Wfh#h%-sU_&C;3)J^z4TrT0wjM9?JM-~)&6~Q10+WKN*qX5<!lEV$++0(0uM%z;h#seag|@4RL>I+CQ*Wu5duR<uM;0_R{xuH;;;$$xx~yG)l_oLphfF>+2B<v+1gF$kQS*P__{+$e1!-zL(@8W(R!N(lYKfdgM;DL`Xd7Q~4{KQ6nJFZqRp&f|PEZ9f^COufwK5ZJt9?3*^3DnH68VokOXP@Rkn?J9bN&=L+BSKP{JRk&<9`3A!6Z>0m-_P<|EC<C509XId-5PTEf%QQHK<5INrom#dUlyF3eN$@(ge{qoP?*3pQ@Fb0*3}OZ9)jw-PKC&$UiVeJzEQ>+Oo-z>rbANRgJ@@$>t|P(0p|n;~P@W6H|k9{YjPgMC2-_aj;63u)CTuxYQFRr{nZ@3jpedf<99?Mn)UpFPV>7K|7J+EPc%fyayJY*4K||hW|mz#w%9>zMKV9tKC-HLCM7Cc>MjA&hdi;{bK{De?gicUj-5s*mI%_n#uMVdQsmvy3HS|ovbRt%D7+m!B6Ds6r*<gE)?;rc9$9P?uk-_p*umULlJ@OfEZo~aZC5>T6~s~!0w6@H`u3IDIa3%`&pi_n;=A#LHnYcQhZ+<Hm1@?rq-zBQt==H$uNR}@^}WemiQxF(td<)r9p8Cb~0~G;J~r}jMtjH(b3JN^3Vzbpug+<aLwi6TGE-jRs>M^d*UfV>)_p7q%hz+Xq$q0RMY^TWho7vVBwr}d%r<oHchnOY>=D*cRETm&lqwxA>+-wIf8GK^A42p9Bl{?P=-VNtf?dG({eF&GT++E@uHFV<ws%}z7CFA!)ELXOQZuxIY1SD3#Ydz%?IjUf?oZHl%|Ill}L{H;xtv|b3+(*XlKTjk0lCVqj_liz$3ySC!*&#i}mSy%@Lih6)*{N<IsLf^Z$z+@!^XJO>D9TW_atIvfBdG;Qz7l9V$$Yx04lGnEmpBbS=U&o#A?gD!jMwbqLErdPh?=s6u?_PufXW<JN<tGPc|64v^UzTBK5YevTF9y?A$){(GLS+CnJR&sVx_&O132bk(iF`twmNN1TF&EJ|+9Qji@ue9<>^CG%|~+S$}h-he&e$kk<0Y0{ebF~tR<7r#Jhc0fReCVfY&!R2r#P%?&OVF^6S<H~?9W&^e1^JjrpB~?2T_uQ5(0!7_(Hh5!@dj>$u3NZlWl8_xe8*$j;2gle5%EGTW9-JFKx4wV@^pp%;4&Ed}BBaa=>Y#B`KOQLMre)bFlDW;oml~`ni~yddbcjUd`@N1cjt*{<bF*g!Sgx9Zv2Xk4inp$$Kc+SYMeZRPx)yEIWF5riM=&mdbA>Y29I_J_O<&9fjb>1<RAm}b{&DOz&q*B2wC!Ic*BEjvZDEZ74PpAo+Pdmq#4JzTyV`k9js&|N0$E)+1(VI#&(J<kQv{H8ORA?Z%*p$8l22RG6%u3f7vQNG+|i&`v~>Gue{?NsXw<PVd>g}}I4k`1$O?**$)~VpSQH_kL7_vmTdT!xH_32Gzrwe`)t}$Z)fGt&A<{Ev${x*Sg*?V8ZCDM(f*1;omT%<N)+MKFxUq#i%kjo7Dc#=ff^~|NruwdGNd3DYZ$io{zFuO<Fn(*4JhknK(ep^kgkJ|pp}#c9_}qe<)}vI4q;$dZ4_tYDx&dnIB)~F@)tSNUhPm}nTolB2f27)i?}(;w&V3GxJ6U_H4DK+*#^bXulumBB`XCqi)?@bpBZLXX!4Q1(_xW_8Fh1Kep7=jN8Bv{(y7f=i@*V*<%4{xzVqdyegxAd<o<W?0=vl9iu+HV3uk4>}Sh%1GwPn83(L=wuX2!X_!`3}-4|3b^@SR0f29WxO1()M%Qo2^|5uGJ@ihuydsUo6<jYZ}GzhAE%eTkp6rZcLdTH2C3S(z(*IWhxJb~gvCM=G$}i(pGWXo{?;UWwH2U<CO89pkVehjZbBx>U*OR4jt_SzfD*y#f*Pb~>-2TJR43;N*tjTe$XmbVA#d!<DUY`f7<vSo04IPKZx|arM|&8bRdUhloZ@QUPB!;y8y|KxId_rG`Hr7~xZ!?xYiF3{gU2BB)E|t*F24;!hEdj2bw$Ve_k6;C`mRB>6B9K{Y*r>Mm~4955q=PQ5@<f8E&mix;jwfv(?Grn^7<qdrlucgDUEUkR_-IFpdeG4@jzTzMM|knZs6=DrjQFe@-{54AgpBF+NH`VL-e61{z1MrA)iR=LJdV(f=oh1vB<y&%bh^Q~i=!4)QMjSH?i{-A~REq=oSvdeM&RD9l8Z&l1Wm#8co08uATg+F8gEwjWanzVyc29qf4%_-SUAFgLdo1X+m8~p+<i;ogGG0O3oTPBed>?wiFV+Bw<ypBQ$AZhjOQMt)fM22sGECAPO#g=KjQgy|SuiDmg?E4>|B^Zqv`Rw_E?29zgOQc%@cm4>V&pU!qSk`mlg>-MGm(5l3##tnCe{|eh>KdTE9h@Qr`9QjlmdQ(feERpyQsNYM#4IOWrdAAZ=p-R3D>>Ms4{S3r9iQF9^wJCUh3)(~7im<vNZUPbWCo&RTf5CFE?74JNNuc<mMFy0D`5i9St8b!nQ{m`E5x(U*t-Q)&UI=+hFo8%7B~TGsoyhKHiDI@o_fK>E?U`uDBgRkCe3tgrdsqiLLK^ekhosZ6I)o2!H)z3<cxl{Nu!hNEdHvicX2~MJW!qOK8)_2A%hroo{*O`m)V}tdNS8yHYZPSoj%Lo$U#38L*Lmaf#zgyvY7dBl0GsN8>D2@VUF@{ch{a@qS8!zR1lGg{oj}d_UaQ-dIyY)jAdzH$-e_dS@*`7c_~H5Mr>Gc{%C|B3{n2OMwJG9tulp`-bQY<KX5$g;BletvJgtxR?A&Dv5Inz@-FiA{s^DT?+?z^2VEC8XN@RL6w0Rb1qvjQyx<*Q#8&>b_jk$Wi{CCkd<Sk1R0O2O@M@GENdFikhL<R)c5as8N8lp75HL>Xs4YWW7x#+W=pMWDeCLQXwZ#)>1ClQa_>zt%+7Sc5f7#Ch<Os>INsPg0Es7Kb$N5U)>mmsUP0U@N+jgURmC8B81Z*1MI_YRyNl(C`Fa=KXR%)tR>p$AVXNVs8wRds74;^@sXe#$8L~(XRLd*w=5IAxhKV$grtx5$IPuIS#3&VjS>8H*nemVz@odf%9*9VQZp#~w2d7GtWxB~JE@Ge7=+p@Y{`TMO(0tJ6?b3xBOn^#Y+6u^f*XeXbQz!x#LPJm*vjIig>`FUjgN>J4^o$y`iGZRzUrtJ@TU;Wuv%m#wovG|m`*P)M(XTkTqzH2tb7C@gp@dRce8z^XzSS0p3V%l|6#1$yGI<wg`2|LrTYZ4u&-=lbePNs%0Ow_3Y<(;L;FR3}`wz(9BSEKiA8&|5TBpiZCE@|S8PrX{mB%n~r>E}Ov(iDO3>WPivi1`|Laze#HFfy+}mEX-HE0}Yn1>>(cf$T<F&pd9`E>&FNLIvf#F_tab#9Bj+Mfgk9e2$IOQvHlS<KbR?MB)hC)MpWOnbGUt#M62&;;SYNDihvkaMovV$RB5`vjqfs^&+HC<=WYl3C9no2`t<t=GTSLwM;)8u!kgP4s6_T0KI_3U{QC~D}=6-0=f>92tG}EGi$n9cH0k|t$gRJVLsRxjX@hkf`M51KAVhhzxJ$^;-mNz2*sr`d(b7OwzBzJ`Nc&;yP7oe*DBu1yjW}=0;$)WTEVW0!SEAOnsMJjU&<`%k3Sc#G;st0^0LD|S#x3D6Z3p66c>eqrZ62_P;=$d<M!2CnYBd4S|Ro?3^$ZI<|(U7@De{(ob{B9mC4h9-x7MHpWo35n@x(sr~p@~NM%%fJ6&0U7L!`Dg~0i~wHnpyLsb3;`D2uGCX+cu1msi@RJqs9S`~>ej~H>MUq^OUNJE5+PMLNtjLGD-pfo(7Uh}wAvNmOA?9&<2lYuJhUGZt@H8oFWhGveo)(qJpZh7IjY~Xu?VZ-Vy`ln{O#X;7U-dQ(&&9HkOP-4#lFzA*J2EtC(IL%2!c9e3P<G-(W3P21qRkYjaHxRWc8qCE?q0uS>0|aRdSPC=52K9Ba5LNjaSDtm8C0_D#-*_iJC^g-om%H@I8%Z=VXpCDS8{N%>v3Id^n8UXkDk!~@8a!qGU)J7+9qmstV=eWp3MGdYNU_80+bbRthmAZS7p};+z*8oDW8wLp7+QtZItItpHIN23ot~10kCrD6Br0iKs}9J+cKot<GAPz5jGJ@w`0A7AA~@9#7CwcLk+$|!vLf$NTAT!b-;c<S8B#$x)mYOGar@C+^MzCijKvGK2_`&D9l8LhBr=N-wKCDmhH43Fw@*OahZ{de*ARUH%YV;CusFtA%%5d7&MT44hC`P7L=PY{xwJbhER8l!oY(x`Rf^_5>0$TJ2>6v{3)&KJ6YdMOkAvO2okrZA1}mUs@MjA-^63P1U3adD%P*m9_C-zP`Xqi1l=}*>r{ehEg$BFIeMx9h#oGS$vM3o6#yX@?f~+x4YjZ?}F`cF}0&XyLYp!qaJ#iC+8M!&Anu2RUR%BZzZ^{o?RD9#Pme*IusV;l~?;sN>>d%1JUZP_!;1x+%4!IW}e0?|Ebo}?>g@N2h2>Fh~vdj{O@Gf~_6~nTB!PiCU&1pjzke4@+e&VS*+B@Ldm3&^u`VeShme^STq6=cu+lS$CBeQ7hVJloJL-r1=i|f;f#ZKVoU5Uedm3mm!WH9#@QvrZ02^;n068_QcG5=GCDJD~xq2THl$M;wS)nu=_I9z>FAqT`aY82<-@*qZYC(rlp6QTSRYU$H?7Que6T;-xVglpR@NUoq6JKiULzh`#kAjU;@?Fq=luz#&c-&<Vdjz4HbWuJq?%%=2!%h#fbCk5tpNP`41bCK(1zq1rhWP-*hQplIFH|e%a@Z4q<W4W+V^nBc6++VX4p4gEFZac3ku&B{-X#2D$6*q9s8e;NTKff(mY$>`Shezhr?uS+LQ$jU+`-0w}U^u8oYGmbb3x-;mc<NPDDU{466)??8R6Ub?*s{d2vAXx}w2*hq($dBUkK?t0=VKxNnsq>%UkTZPhehK~h^i?Cg>Otc6k}Ke_<0D~+!326`n&wS0G-gR5cb7{{RbLPudr=_?Cm{>`w*X;x@%<vaw-#CH6nyU(0v)3rNAacU}Fz~(lsAw&*`G|+BK9>!IW&Y6sUd^m_QZhfwd2z3!3c<w30o6@x~V1Ja5@(XJZV+v%rRLF^FGCvxWpBGQ)^P9>}^*E6FRCpnEGf{v9PYa>v&=blC!R4g906WdX>)OGCj&Nrh|1U%I9tD*0s6J|(bn)->50Tr@}d()2yWcO|=Q#!e#$no@{R02pu<Eiy~}ANGQf<L_lj3D_7QFJ*0x$wjKI8dku0qSpS7@aWK0(_%8-Cm)X#tlt^Icz8)$vwGt7&5VGnqkUjumWb6uZf1R2jqC-cl&Nc`qPLSBwM6iAOcde8*`qo7M+dBXd?M15^Pg-cB$VkGp)6R9#X3cF4KS|2fs0bA29{#NV`n(OTrpebMsS5ZMdix*5k+P7W~jN|09Yn_M7Vn$m`Mn-agRCcdn~4d(|S4*%shMi)viV3qK6!~ljo=M00000QgxUe3xZ+`00H5r1=E!mzu&&=vBYQl0ssI200dcD
