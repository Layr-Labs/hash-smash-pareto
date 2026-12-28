# Self-Contained Two-Phase `R45-P9` `CHAMP #04` (`p = 9` Zero-Bit `CV_1` Pin + Fresh 256-Bit Coins Input + Exhibited 64-Round SHA-256 CTR PRNG + `PIN_B16_2B` + Zero-RAM `32 x 8 x 4` Lazy Coset Tree & 1-Bit Boolean Wallace/CSA DFS + 64-State Bit-Parallel BitWave + Contiguous `L = 64` `j`-Hoisted `K = 6, lo13 -> lo16` Zero-RAM Phase-2 Engine) on 45-Round SHA-256 (`R45 v8`, `time_log2 = 186.714588821225`, `memory_log2_bytes = 20`)

- **Target Profile:** `sha256-r45-prefix-v1` (unmodified 45-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages, `target_config_sha256 = d0dea9371a49454daf6a5ad8b7d0361bd9164b8cbeafe4fac387720f0d556319`).
- **Attack Class & Baseline Reference:** Exploratory differential `ordinary-collision` construction (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`). Its evaluated work **`time_log2 = board_score = 186.714588821225`** (`memory_log2_bytes = 20`, `preprocessing_log2 = 183.674919500846`, `online_log2 = 186.527522784549`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`) references `baseline_improved = sha256-r45-nominal-v2` (nominal-reference-only `128 b`) per profile schema, improving on `R45 v7b` (`188.744192 b`) by **`-2.0296 b`** and on `R45 v6` (`191.756983 b`) by **`-5.0424 b`**, sitting `-69.2854 b` below `2^256` (while remaining above the `2^128` generic birthday collision security bound).
- **Probability Space (Fresh Independent Algorithmic Coins Input, 256-Bit & 224-Bit Non-Wrapping Counters, Declared `H-PRG` Expansion, ZERO Weyl/LFSR):** For the fixed selected target `sha256-r45-prefix-v1`, the claimed `success_probability = 0.39` is over the uniform choice of the 256-bit fresh independent algorithmic coins passed as input parameters `(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` to the exhibited entry point `r45_p9_cg25_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` (`g_coin0..g_coin7`, `32 B` `.bss`, `3 * 256 = 768 g` write-enable mux billed in `top_level_dispatcher`, `5,009` gates total, Table 4.4) under declared heuristics `H1..H8, H10..H12`. Every pseudorandom word in both phases is derived inside the exhibited C99 program from `(coins, counter)` through its already-billed generators with strictly non-wrapping counters:
  - Phase 1 expands the **256-bit monotonic CTR counter** `(g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3)` together with `(g_coin0..g_coin7)` through the exhibited, fully gate-counted unmodified 64-round FIPS-180-4 SHA-256 CTR PRNG `sha256_ctr_rng_256()` (1 generated 256-bit output per `S_22` outer, whose counted event indicators are modeled as independent and uniform under the declared `H1`/`H-PRG` PRF heuristic; ZERO Weyl progression, ZERO LFSR outer expansion; total generator calls over the full run `<= P1_G_WIN * 2^84 = 2^177.9641`, strictly below the 256-bit counter wrap period `2^(256)`, so every generator input is distinct and the 256-bit counter never wraps!).
  - Phase 2 places `(g_coin0..g_coin7)` directly in `B_0[0..7]` alongside the unique **224-bit Phase-2 Block-0 counter** `(p2_win_lo, p2_win_hi, st, so, sim, sih, sil)` and domain tag `0x52343558u` in `B_0[8..15]` hashed through the already-billed 45-round `compress45(IV, B_0)` (total Phase-2 `B_0` generator calls `<= R45_G_WIN * 2^60 = 2^181.0604 << 2^224`, so every generator input is distinct and the 224-bit counter never wraps!).
  - Treating these keyed generator streams as independent and uniform for the counted events is the declared pseudorandomness heuristic **`H-PRG`** (formalized in `H1-b0-uniform-cv1`). The organizer-run public-seed Python experiments and participant-run compiled C99 KAT are **reproducibility evidence** only, entering no bound.
- **Zero Advice, Zero External Symbols (`nm -u` EMPTY), Zero Phase-2 RAM, Zero Per-Outer / Per-`CV_1` Caps, Transfer-Free Whole-Unit `B_det` Cap Bounds, Strict Class-77/78 Disjoint Partition:** `r45_p9_cg25_v8.c` (`183,591 bytes`, SHA-256 `e15107fa5520c81de9e90fa119fbf784502a661f1ab66935c35f238f31bd18a4`) compiles cleanly under `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c` with **EMPTY `nm -u` (`0` external symbols)**, `0` variable shifts, `0` signed integers, `0` `uint16_t` types, `0` function-local automatic arrays, `0` nested bank reads (`LOOPREAD = 0`), `0` bank-selection overhead (`BANKSELECT = 0`), `0 B` `.rodata*`, `0 B` `.data`, `0 B` `.eh_frame`, and `0 B` Phase-2 RAM (`PEAK_RAM = 493,329 B <= 1,048,576 B`, `memory_log2_bytes = 20`, `555,247 B` headroom). Under `H1`'s declared PRF event model, every cap across both phases reserves the exact deterministic uncapped-outer / uncapped-`CV_1` ceiling `B_det` (`C_rem = C - B_det`) via the Transfer-Free Whole-Unit `B_det` Dependence Lemma (Appendix G), giving a grand cap-loss upper-bound budget **`5.166e-07 << EPS_CAP_TOTAL = 5.000e-5`** (`2x` stress **`1.033e-06 << 5.000e-5`**).

### Setup and Advice Accounting

The generation and selection of the path and witness constants is **charged in full within `preprocessing_log2` and `B_TOTAL`** (total Phase-0 resource bound `B_P0_TOT = 954,649,577,159,588,156,957,712` gates `= 2^63.551426 D_45`): specifically, the `CHAMP #04 PIN_B16_2B` differential path (`dW[9..20]`, `F_19_joint`, `W[20]` / `k6` subspaces) and fixed schedule/fiber witness constants `W14_CONST = 0xCF898B53` and `W9_WIT = 0xB09AC4D6` are executed by the exhibited freestanding C99 generator `preprocess_select_path_and_witness_r45()` (Appendix A & D; explicit `< CONST` enforced loop bounds using ONE single fixed union bank `g_r_union[4096]` (`ab = 12`, ZERO pointer-valued bank accesses)) and billed via categories `p0_preprocess_select_*` (Section 3.1) and direct component `preprocessing_path_witness_generation` (Section 4.3 & Section 7 `PREPROC_PATH_SETUP`). All structural parameters verified and selected by this target-independent generator depend solely on the public FIPS-180-4 SHA-256 specification (uniform algorithm design fully charged inside Phase-0 preprocessing). Phase 1 (`phase1_collect_routeB_cores()`) generates the single runtime core `C_1` (`M_max = 1`) completely online from the fresh uniform 256-bit input coins with every gate counted within `preprocessing_log2`. The archival 288-core 45-round panel (`r45_v8_pure_panel_288.jsonl`) and censuses are strictly offline statistical evidence for `H3/H5/H6/H8`; zero archival panel data, zero precomputed cores, and no target-specific advice are retained at runtime, so **`nonuniform_advice_log2_bytes = 0`**.

---

## 1. Unified Three-Stage Architecture (`Phase 0` Charged Path & Witness Selection + `CHAMP #04 PIN_B16_2B` `32 x 8 x 4` Lazy Coset Tree & 64-State BitWave Phase 1 + Contiguous `L = 64` `j`-Hoisted `K = 6, lo13 -> lo16` Zero-RAM Phase 2)

This submission specifies one unified freestanding C99 procedure `r45_p9_cg25_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` (complete verbatim source in Appendix A & D, `r45_p9_cg25_v8.c`, SHA-256 `e15107fa5520c81de9e90fa119fbf784502a661f1ab66935c35f238f31bd18a4`, `183,591 bytes`) on the public `b = 31` (`DK = 2^31`) `R45-P9 CHAMP #04 (C04_br0)` + `PIN_B16_2B` (`AL18[16] == AL19[16]` and `EL19[16] == EL18[16]`) differential skeleton (`p = 9`, `K = 30`, `Q = 14`, `dW[0..8] = 0`, `dW[9] = 0x8FC54466`, `W[9]^L = 0xB09AC4D6`, unique fixed `W[14]^L = 0xCF898B53`, `W[21]^L_ref = 0x97CF146F`, `1,024` `w20_base` cosets around `0x1108A00A` via `WLOW_B x WHI_B` each carrying a `64`-word `k6` subspace `R45_K6_SUP = 0x40A11494`, dynamic `2q-SG(W[21])` mask `CORE_ME4_2Q = 0x200C2000` / value `CORE_VE4_2Q = 0x20040000`, `32,768` `F_19_joint` x `2` `Br18` = `65,536` leaves per `w20_base` = `67,108,864` leaves per `S_22` outer):

1. **Phase 0 — Exhibited Charged Path, Subspace, `W14_CONST`, & `W[9]^L` Witness Selection (`preprocess_select_path_and_witness_r45()`, Charged Once via `B_P0_TOT = 954,649,577,159,588,156,957,712` g = `2^63.551426 D_45`, `0` Callees):** Pure-FIPS zero-hardcode constructive generator deriving all `CORE_b31` masks, `k6` subspace, `W[20]` basis, schedule differentials `dW[9..20]`, unique `W14_CONST = 0xCF898B53`, `W9_WIT = 0xB09AC4D6`, ring anchor `CA = CE = 0x0A44EDD1`, and `W21_REF = 0x97CF146F` into scalar `g_p0_*` globals consumed live by Phase 1 & 2, using ONE single fixed union bank `g_r_union[4096]` (`ab = 12`, ZERO pointer-valued bank accesses).
2. **Phase 1 — Exhibited 64-Round SHA-256 CTR PRNG + `32 x 8 x 4` Lazy Coset Tree + Shared 1-Bit Boolean Wallace/CSA DFS + 64-State Bit-Parallel BitWave + Zero-RAM Complete `2^32` `find_rch_multi16` (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^183.674920 D_45`):** Executes up to `P1_G_WIN = 19319696124459836016324115709` generated `2^84`-outer (`2^94`-`w20_base`) windows (`2^22` mid-windows x `4,096` sub-windows x `2^50` generated outers/sub-window, whose counted event indicators are modeled as independent under `H1`), stopping immediately (`return 1u`) on the first valid core `C_1` (`M_max = 1`):
   - **Per-Outer 64-Round SHA-256 CTR PRNG (`sha256_ctr_rng_256`):** One distinct keyed 256-bit CTR output per `S_22` outer (amortized across all `1,024` `w20_base` cosets of the `32 x 8 x 4` tree; modeled as independent and uniform for counted events under `H1`/`H-PRG`), ZERO Weyl/LFSR.
   - **Zero-RAM `32 x 8 x 4` Lazy Coset Tree + Acyclic `K_f = 1` 1-Bit Boolean Wallace/CSA DFS (`48g/79g/12g` split, `LFSR5` + `inc9..27` counters, Lazy Bit-17 Patch) + 64-State Bit-Parallel BitWave:** Because `WHI_B[3] = 0x08000000` leaves `bd[0..1]` invariant and `WHI_B[4] = 0x20000000` leaves `bd[0..3]` invariant, `phase1_run_4coset` evaluates `b = 0, 1` ONCE per 4-coset, `phase1_run_2coset` evaluates `b = 2, 3` (`bool_b3_pre19 = 20g`, `bool_b3_post18 = 59g`) ONCE per 2-coset across both `br18 in {0, 1}`, and `phase1_patch_hi17_and_b18` patches bits `17..31` lazily only on the `1.52%` of `w20_base` surviving bit `16`! The 64-state bit-parallel `bitwave_lsb_exists_full` (`~125K g`, `820x` faster than scalar) gates `extract_lsbeq_fiber` onto `~0.45%` of `eq18/r17/r16` calls, driving total Phase-1 cost down to **`3,612.4 g/w20_base = 0.05115 D_45/w20_base`** (`14.98x` faster than `R45 v7b`!).
   - **Zero Per-Outer Caps + Single `ab = 12` Union Bank `g_r_union[4096]` (`128 KiB`) + Single-Word `eq14` + Uncapped `r = 12, 11, 10`:** Exact uncapped per-outer ceilings `B_det` are proven in Appendix F; `r = 14` checks unique `W14_CONST`, `r = 13, 12` run zero-RAM complete `2^32` `find_rch_multi16`, and `r = 12, 11, 10` are **UNCAPPED** (`0.00e+00` cap loss!).
3. **Phase 2 — Single-Core `M_max = 1` Exact Contiguous `L = 64` `[j_lo, j_hi)` Zero-Carry Interval + `j`-Outer / Unrolled `DO_UH(u0..u15)`-Inner Hoisted `K = 6, lo13 -> lo16` Zero-RAM Boolean Engine (`phase2_online_r45()`, Appendix A — Charged in Full via `B_online = 2^186.527523 D_45`):** Executes up to `R45_G_WIN = 2772031561847655747338462790666081238` generated windows (`2^24` so-blocks x `2^36` keyed standard-IV `B_0 -> CV_1` compressions, whose counted event indicators are modeled as independent and uniform under `H1` -> exact `E[j_hi - j_lo] = 16.0` `j`-steps/raw `CV_1` x `65,536` `W[0]` draws/`j` = **`2^80` exact expected draws/window**), with **ZERO Phase-2 RAM** and **ZERO per-`CV_1` caps** (`B_det_j = 65,536`, `B_det_lo13 = B_det_lo16 = B_det_w16 = 2^26`!). Hoisting `bool_jo_prep_13b` (`407 g`) + `bool_j_hoist_lo13` (`2176 g`) + `g_p2_jo = J` ONCE per `j` across all 16 unrolled `uh` values (`u0..u15` scalar structs, `0` arrays), running `151`-op `bool_r45_v8_k6_lo13_step` (`9,667 g / 4,096 = 2.3601 g/draw`), calling `W_a = W_r = 0` (`48 g` frame!) `check_p2_k6_lo13_hits(void)` with `bool_rec_m_and_lo16` (`628 g`, killing `7/8` of `lo13` hits before full-32b `W[16]`), delivers **`2.9795 g/draw`** (`0.000042 D_45/draw`, `1.99x` faster than `R45 v7b`!). Confirmation calls `compress45_reg` (`<= 6` calls/win) are charged **exclusively** via `target_compressions = 6 * R45_G_WIN` at `N_45 = 78,685` g/call, strictly disjoint from all `p2_*` rows!

---

## 2. Exact Round-by-Round Differential Mechanism (`S_30 -> Round 30 -> S_31 -> S_45`) & `CHAMP #04 PIN_B16_2B` Identities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 9..21`, `CHAMP #04 PIN_B16_2B`, `q21 = 1`, `IMG21 = 0x001FD000`, `IMG30 = 0xFFE03000`):** Drives `S_9^L == S_9^R` into `S_22 in 25b-CG PIN_B16_2B CORE_b31` (`AL18[16] == AL19[16]` and `EL19[16] == EL18[16]`, aligning bit-16 carry cancellation on `B6[3] = 0x10000` for `+0.354 b` higher minimum `prod_i` across the 288-core panel!) with Floating-`W[20]` in the `64`-word `k6` subspace around `g_c_W20_BASE` (`R45_K6_SUP = 0x40A11494`, `3` parity checks) and `W[21]` in dynamic `2q-SG(ca_v, ce_v)`. By direct substitution into the SHA-256 recurrence, `dW[22..29] = 0`, `dW[30] = 2^31`, and `dW[31..44] = 0` (`Q = 14`) hold identically!
2. **Round 22 (`dW[22] = 0`, deterministic `P = 1`), 7-Step Convergence (`r = 23..29`, `dW[23..29] = 0`), Round 30 Exact Cancellation (`dW[30] = 2^31`), & 14 Quiet Final Rounds (`r = 31..44`):** Arrives at `dS_30 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`, cancels `dh_30` identically in `T1_30`, yielding `S_31^L == S_31^R` and `S_45^L == S_45^R` -> equal 45-round Davies-Meyer digests `H_45(B_0 || M_L) == H_45(B_0 || M_R)` with identical Block-3 `PAD3` (`len = 1024`).
3. **Exhibited Unmodified 45-Round FIPS-180-4 `S_21 -> S_45` Witness (`verify_r45_v8_fips_s31_witness.py`):**
   - `ML[0..15] = 134f5e8d ea7f3c65 6b89b8b4 de7cb66e b53d3866 01f836f2 d1e64ec8 b78032ab 8b43f0cd b09ac4d6 28442ee6 2424cfcd 2c065324 1b816548 cf898b53 ba8f5777`
   - `MR[0..15] = 134f5e8d ea7f3c65 6b89b8b4 de7cb66e b53d3866 01f836f2 d1e64ec8 b78032ab 8b43f0cd 4060093c 13c4285e 84f8715d c02d32ee 0c5149f3 0f870814 ae8b1ddf` (differs in `W[9..15]`, satisfies `rch4_exact_wit_ok = 1`, `S_22 -> S_30 -> S_31 == -> S_45 ==`, `6/6` witness equations verified!).

---

## 3. Exact `collision-gates-v3` / `hashsmash-gate-ledger-v3` Category Accounting (`D_45 = 70,625`, `N_45 = 78,685`)

### 3.1 Phase 0 (`preprocess_select_path_and_witness_r45()`, One-Time Execution, `0` Callees)
| Ledger Category ID | Count | Unit Cap (g) | Gates |
|---|---:|---:|---:|
| `p0_preprocess_select_int32_add` | `1,810,305,183,589,826,228` | `154` | `278,786,998,272,833,239,112` |
| `p0_preprocess_select_int32_and` | `1,464,555,172,458,360,897` | `32` | `46,865,765,518,667,548,704` |
| `p0_preprocess_select_int32_equal` | `79,178,007,661,297,935` | `63` | `4,988,214,482,661,769,905` |
| `p0_preprocess_select_int32_not_equal` | `358,284,480,966,996,678` | `63` | `22,571,922,300,920,790,714` |
| `p0_preprocess_select_int32_or` | `353,841,588,334,040,661` | `32` | `11,322,930,826,689,301,152` |
| `p0_preprocess_select_int32_select` | `102,026,968,545,386,688` | `96` | `9,794,588,980,357,122,048` |
| `p0_preprocess_select_int32_subtract` | `1,110,767,378,292,239` | `154` | `171,058,176,257,004,806` |
| `p0_preprocess_select_int32_ucompare` | `2,058,787,001,665,300,243` | `125` | `257,348,375,208,162,530,375` |
| `p0_preprocess_select_int32_xor` | `934,268,734,589,935,974` | `32` | `29,896,599,506,877,951,168` |
| `p0_preprocess_select_mem_r32_ab12` (`g_r_union[4096]`) | `1,684,952,418,847,436,106` | `393,120` | `662,388,494,897,304,081,990,720` |
| `p0_preprocess_select_mem_w32_ab12` (`g_r_union[4096]`) | `726,089,901,431,419,524` | `401,406` | `291,456,842,973,980,385,450,744` |

### 3.2 Phase 1 (Per `2^84`-Outer = `2^94`-`w20_base` Window x `P1_G_WIN = 19,319,696,124,459,836,016,324,115,709` Windows; Includes `sha256_ctr_rng_256()` Explicitly!)
| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p1_sha256_ctr_int32_add` (`sha256_ctr_rng_256`) | `11,605,687,868,300,440,077,179,289,600` | `154` | `1,787,275,931,718,267,771,885,610,598,400` |
| `p1_sha256_ctr_int32_and` (`sha256_ctr_rng_256`) | `3,713,820,117,856,140,824,697,372,672` | `32` | `118,842,243,771,396,506,390,315,925,504` |
| `p1_sha256_ctr_int32_xor` (`sha256_ctr_rng_256`) | `13,617,340,432,139,183,023,890,366,464` | `32` | `435,754,893,828,453,856,764,491,726,848` |
| `p1_sha256_ctr_int64_add` (`sha256_ctr_rng_256`: `g_rng_ctr_0..3`; `bitwave_lsb_exists_full`: `t2`; `extract_lsbeq_fiber`: `cur, nxt, vnext, val, g_mid_ext17_iters`; `phase1_eval_outer`/`phase1_run_4coset`: `b18, b27, u1, u2, u4`; `phase1_run_subwindow`/`phase1_run_midwindow`/`phase1_run_window`/`eq18_leaf_r45v8`/`phase1_scan_r17_roots`/`phase1_scan_r16_roots`/`phase1_scan_r15_roots`/`phase1_try_w13`: `g_sub_b1, g_sub_b3, g_sub_b17, g_sub_quad, g_sub_pair_hi, g_sub_ex1_hi, g_sub_eq18, g_mid_bw17_pass, g_mid_n_r17, g_mid_bw16_pass, g_win_n_r16, g_win_bw15_pass, g_win_n_r15, g_win_n_r14, g_win_n_r13`; `phase1_collect_routeB_cores`: `p1_hi, p1_lo, p1_lim_hi, p1_lim_lo`; helpers: `x, a, c, r, p0..p5, e`) | `77,371,252,455,336,267,181,195,264` | `314` | `24,294,573,270,975,587,894,895,312,896` |
| `p1_sha256_ctr_int64_equal` (`sha256_ctr_rng_256`) | `58,028,439,341,502,200,385,896,448` | `127` | `7,369,611,796,370,779,449,008,848,896` |
| `p1_sha256_ctr_int64_or` (`sha256_ctr_rng_256`) | `77,371,252,455,336,267,181,195,264` | `64` | `4,951,760,157,141,521,099,596,496,896` |
| `p1_int32_add`  | `8,908,334,381,456,579,598,077,702,432` | `154` | `1,371,883,494,744,313,258,103,966,174,528` |
| `p1_int32_and`  | `24,088,944,945,121,263,671,437,729,648` | `32` | `770,846,238,243,880,437,486,007,348,736` |
| `p1_int32_equal`  | `9,843,032,706,846,742,969,973,180,480` | `63` | `620,111,060,531,344,807,108,310,370,240` |
| `p1_int32_not_equal`  | `56,385,331,741,143,896,023,959,040` | `63` | `3,552,275,899,692,065,449,509,419,520` |
| `p1_int32_or`  | `3,377,299,760,833,050,250,869,703,696` | `32` | `108,073,592,346,657,608,027,830,518,272` |
| `p1_int32_select`  | `8,137,948,124,483,973,930,679,697,408` | `96` | `781,243,019,950,461,497,345,250,951,168` |
| `p1_int32_subtract`  | `25,880,788,157,716,924,838,545,096,208` | `154` | `3,985,641,376,288,406,425,135,944,816,032` |
| `p1_int32_ucompare`  | `3,455,465,034,979,011,595,490,925,890` | `125` | `431,933,129,372,376,449,436,365,736,250` |
| `p1_int32_xor`  | `126,000,506,895,150,322,408,955,413,472` | `32` | `4,032,016,220,644,810,317,086,573,231,104` |
| `p1_int64_add` (`sha256_ctr_rng_256`: `g_rng_ctr_0..3`; `bitwave_lsb_exists_full`: `t2`; `extract_lsbeq_fiber`: `cur, nxt, vnext, val, g_mid_ext17_iters`; `phase1_eval_outer`/`phase1_run_4coset`: `b18, b27, u1, u2, u4`; `phase1_run_subwindow`/`phase1_run_midwindow`/`phase1_run_window`/`eq18_leaf_r45v8`/`phase1_scan_r17_roots`/`phase1_scan_r16_roots`/`phase1_scan_r15_roots`/`phase1_try_w13`: `g_sub_b1, g_sub_b3, g_sub_b17, g_sub_quad, g_sub_pair_hi, g_sub_ex1_hi, g_sub_eq18, g_mid_bw17_pass, g_mid_n_r17, g_mid_bw16_pass, g_win_n_r16, g_win_bw15_pass, g_win_n_r15, g_win_n_r14, g_win_n_r13`; `phase1_collect_routeB_cores`: `p1_hi, p1_lo, p1_lim_hi, p1_lim_lo`; helpers: `x, a, c, r, p0..p5, e`) | `195,655,740,428,816,499,406,407,714` | `314` | `61,435,902,494,648,380,813,612,022,196` |
| `p1_int64_and`  | `55,753,083,568,591,184,372,695,040` | `64` | `3,568,197,348,389,835,799,852,482,560` |
| `p1_int64_equal`  | `17,249,811,653,508,598,169,862,146` | `127` | `2,190,726,079,995,591,967,572,492,542` |
| `p1_int64_or`  | `25,874,717,480,262,897,254,793,216` | `64` | `1,655,981,918,736,825,424,306,765,824` |
| `p1_int64_select`  | `489,766,806,293,124,489,764,929,536` | `192` | `94,035,226,808,279,902,034,866,470,912` |
| `p1_int64_ucompare`  | `158,868,463,148,191,010,636,764,210` | `253` | `40,193,721,176,492,325,691,101,345,130` |
| `p1_mem_r32_ab12`  (`g_r_union[4096]`) | `425,680,400,004,294,968,336` | `393,120` | `167,343,478,849,688,437,952,248,320` |
| `p1_mem_r64_ab6`  (`g_ext_reach[64]`, `g_ext_valid[64]`) | `21,666,175,481,799,535,547,777,024` | `12,096` | `262,074,058,627,847,181,985,910,882,304` |
| `p1_mem_r8_ab6`  (`g_ext_stk_su[64]`) | `21,253,460,261,573,988,032,970,752` | `1,512` | `32,135,231,915,499,869,905,851,777,024` |
| `p1_mem_w32_ab12`  (`g_r_union[4096]`) | `425,680,400,004,294,968,336` | `401,406` | `170,870,666,644,124,026,059,880,416` |
| `p1_mem_w64_ab6`  (`g_ext_reach[64]`, `g_ext_valid[64]`) | `277,951,066,682,511,591,604,224` | `12,414` | `3,450,484,541,796,698,898,174,836,736` |
| `p1_mem_w8_ab6`  (`g_ext_stk_su[64]`) | `21,253,460,261,573,988,032,970,752` | `1,662` | `35,323,250,954,735,968,110,797,389,824` |

### 3.3 Phase 2 (Per `2^24`-`so`-Block = `2^80`-Draw Window x `R45_G_WIN = 2,772,031,561,847,655,747,338,462,790,666,081,238` Windows; Strictly Excludes `compress45_reg`!)
| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add`  | `827,268,851,291,259,932,867` | `154` | `127,399,403,098,854,029,661,518` |
| `p2_int32_and`  | `426,331,826,517,180,416,000` | `32` | `13,642,618,448,549,773,312,000` |
| `p2_int32_equal`  | `25,584,331,918,334,230,528` | `63` | `1,611,812,910,855,056,523,264` |
| `p2_int32_not_equal`  | `160,428,243,610,102,661,123` | `63` | `10,106,979,347,436,467,650,749` |
| `p2_int32_or`  | `156,657,356,109,120,536,597` | `32` | `5,013,035,395,491,857,171,104` |
| `p2_int32_select`  | `8,070,450,532,247,928,832` | `96` | `774,763,251,095,801,167,872` |
| `p2_int32_subtract`  | `89,256,993,943,608,885,248` | `154` | `13,745,577,067,315,768,328,192` |
| `p2_int32_ucompare`  | `334,358,461,908,967,759,873` | `125` | `41,794,807,738,620,969,984,125` |
| `p2_int32_xor`  | `648,374,790,981,861,507,096` | `32` | `20,747,993,311,419,568,227,072` |
| `p2_int64_add` (`phase2_online_r45`: `p2_hi, p2_lo, p2_lim_hi, p2_lim_lo`; `run_window_r45`/`run_so_block_r45`: `p2_win_hi, p2_win_lo, g_so_j, g_so_lo13, g_so_lo16`; `prep_p2_k6_cv1`: `a0..a5, e0..e5, ce28, bl28, cc2`; `run_p2_cv1_k6_lo13`/`check_p2_k6_lo13_hits`: `g_hit_eq64, eq64, m_al`) | `2,541,748,224,000,002` | `314` | `798,108,942,336,000,628` |
| `p2_int64_and`  | `216,895,848,448,000,000` | `64` | `13,881,334,300,672,000,000` |
| `p2_int64_equal`  | `2` | `127` | `254` |
| `p2_int64_or`  | `759,135,469,568,000,000` | `64` | `48,584,670,052,352,000,000` |
| `p2_int64_select`  | `569,351,602,176,000,000` | `192` | `109,315,507,617,792,000,000` |
| `p2_int64_ucompare`  | `3,458,764,513,820,540,930` | `253` | `875,067,421,996,596,855,290` |
| `p2_int64_xor`  | `423,624,704,000,000,000` | `64` | `27,111,981,056,000,000,000` |

---

## 4. Exact AST Region Breakdown, Gate-by-Gate Direct Lowerings (`8` Direct Components), & Memory Accounting (`PEAK_RAM = 493,329 B <= 1,048,576 B`)

### 4.1 Phase-1 Per-Window Region Breakdown (`B_WIN_P1 = 71,551,441,980,222,211,168,320,742,658,070` g/win = `3,612.4` g/`w20_base`)
| Region ID | Per-Win Mult | `dec` / Call | `wb` (b) / Call | Direct Bool (g) / Call | Total Per-Win Gates |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `221,365,432,724,702,109,704` | `4,722,438,550,360,630,100,352` | `0` | `44,641,805,242,875,358,939,777` |
| `D0a_sha256_ctr_rng` | `19,342,813,113,834,066,795,298,816` | `8` | `16,640` | `0` | `3,344,546,472,699,934,655,508,322,975,744` |
| `D1_sub_outer_body` | `19,342,813,113,834,066,795,298,816` | `10` | `512` | `0` | `124,606,402,079,319,058,295,314,972,672` |
| `D1a_outer_hoist` | `19,342,813,113,834,066,795,298,816` | `66` | `2,176` | `1,600` | `628,447,998,068,468,830,179,258,531,840` |
| `D1b_w_low_prep` | `618,970,019,642,690,137,449,562,112` | `24` | `640` | `4,848` | `6,908,943,359,251,707,314,212,012,294,144` |
| `D1b_tree_root4` | `4,951,760,157,141,521,099,596,496,896` | `8` | `64` | `106` | `1,594,466,770,599,569,794,070,072,000,512` |
| `D1b_b27_lazy` | `3,332,894,621,696,004,398,046,511,104` | `6` | `96` | `447` | `2,616,322,278,031,363,452,466,511,216,640` |
| `D1b_b29_lazy` | `3,813,930,958,848,008,796,093,022,208` | `18` | `128` | `356` | `3,150,306,972,008,455,265,572,836,343,808` |
| `D1b_b17_patch` | `357,341,279,027,217,592,186,044,416` | `4` | `672` | `275` | `2,060,787,156,149,963,854,136,918,147,072` |
| `D1c_dfs_quad` | `5,566,277,615,616,035,184,372,088,832` | `6` | `32` | `297` | `2,287,740,100,018,190,460,776,928,509,952` |
| `D1c_dfs_pair` | `90,537,910,600,832,649,323,939,364,864` | `5` | `15` | `163` | `23,087,167,203,212,325,577,604,538,040,320` |
| `D1d_dfs_ex1` | `56,453,050,143,704,377,210,821,410,816` | `2` | `5` | `84` | `5,927,570,265,088,959,607,136,248,135,680` |
| `D1e_dfs_surv_upd` | `194,629,705,561,929,193,959,614,054,400` | `0` | `13` | `12` | `9,926,114,983,658,388,891,940,316,774,400` |
| `D1f_inc_pair_hi` | `2,920,577,761,317,182,236,256,108,544` | `0` | `22` | `41` | `312,501,820,460,938,499,279,403,614,208` |
| `D1f_inc_ex1_hi` | `1,821,066,133,667,883,135,832,948,736` | `0` | `24` | `45` | `213,064,737,639,142,326,892,455,002,112` |
| `D3_eq18_leaf` | `316,110,745,907,104,606,846,976` | `12` | `1,120` | `563` | `3,955,177,652,789,692,840,869,363,712` |
| `D3b_bitwave` | `316,530,426,307,108,901,815,296` | `801` | `32,768` | `0` | `110,152,588,354,873,897,831,723,008,000` |
| `D3c_extract_setup` | `4,211,379,798,219,872,600,064` | `1,286,285` | `788,992` | `63` | `796,449,232,353,713,629,093,294,374,912` |
| `D3c_extract_iter` | `21,253,460,261,573,988,032,970,752` | `167` | `256` | `0` | `844,484,990,033,380,840,502,059,859,968` |
| `D3c_union_write` | `425,680,400,004,294,968,336` | `2` | `64` | `0` | `171,218,447,530,927,535,049,010,928` |
| `D4_r17_root_step` | `419,430,400,004,294,967,296` | `13` | `640` | `0` | `169,236,810,958,532,984,944,197,632` |
| `D5_r16_root_step` | `250,000,000,000,001,024` | `14` | `640` | `0` | `100,903,250,000,000,413,299,712` |
| `D6_r15_root_step` | `6,000,000,000,000,000,016` | `43` | `640` | `0` | `2,442,708,000,000,000,006,513,888` |
| `D7_find_rch_multi16` | `20,266,198,323,167,233` | `85,899,476,997` | `412,318,957,824` | `0` | `275,229,559,866,926,751,474,846,925,708` |
| `D7c_try_w13` | `36,028,797,018,963,968` | `35` | `1,024` | `0` | `321,953,330,161,462,018,048` |
| `D7d_try_w12` | `288,230,376,151,711,760` | `6` | `1,056` | `0` | `3,620,749,985,217,803,129,120` |
| `D7b_find_rch_exact` | `288,230,376,151,711,760` | `21,474,967,557` | `412,318,957,824` | `0` | `2,421,420,275,173,678,461,826,180,856,000` |
| `D8_find_f10_wit` | `288,230,376,151,711,760` | `12,885,032,965` | `412,318,957,824` | `0` | `1,448,399,404,295,369,511,741,960,501,440` |
| `D8b_verify_core` | `288,230,376,151,711,760` | `27` | `6,912` | `0` | `19,043,957,413,095,899,406,720` |

### 4.2 Phase-2 Per-Window Region Breakdown (`B_WIN_P2_TOT = 3,601,966,464,753,383,458,659,200` g/win = `2.9795` g/draw)
| Region ID | Per-Win Mult | `dec` / Call | `wb` (b) / Call | Direct Bool (g) / Call | Total Per-Win Gates |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `52,777,799,663,622` | `1,125,922,455,683,328` | `0` | `10,643,459,155,560,699` |
| `A2a_b0_raw` | `1,152,921,504,606,846,976` | `21` | `11,552` | `0` | `141,328,576,799,221,122,859,008` |
| `A2b_cv1_prep` | `847,249,408,000,000` | `870` | `65,024` | `0` | `435,431,971,749,888,000,000` |
| `A3_j_step` | `18,538,824,779,511,627,776` | `18` | `384` | `158,263` | `2,961,540,180,877,423,513,960,448` |
| `A3b_lo13_hit` | `154,351,513,099,906,842,624` | `8` | `320` | `1,221` | `422,305,739,841,345,121,419,264` |
| `A3c_lo16_full32` | `20,972,645,899,906,842,624` | `3` | `256` | `240` | `67,448,029,214,100,405,878,784` |
| `A4a_confirm_w16_to_sg` | `34,680,331,906,842,624` | `16` | `3,840` | `0` | `1,492,849,567,261,947,592,704` |
| `A4b_confirm_out` | `3` | `1` | `8,256` | `0` | `105,972` |
| `A5_compress45_wc` (`compress45_reg`) | `6` | `0` | `0` | `0` | `Charged once as a target compression at N_45 = 78,685 g/call (472,110 g/win; strictly excluded from all p2_* rows)` |

### 4.3 Explicit Gate-by-Gate Lowering of All `8` Direct Gate Components (`0` Unlowered Direct Components!)

Explicit gate-by-gate lowering of `preprocessing_path_witness_generation` (`142,492,835,030,262,258,264` gates, `count = 1`; exhibited `preprocess_select_path_and_witness_r45()`, `0` callees inside Phase 0):

| Lowered Operation (`preprocessing_path_witness_generation`) | Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `preprocess_select_path_and_witness_r45()` AST control-decode across all pure-FIPS bounded loops (incl. +1 terminating compares, `dc = 4,460,308,390,398,179,496`) | `3 * 4,460,308,390,398,179,496` control-decode gates | `13,380,925,171,194,538,488` |
| `preprocess_select_path_and_witness_r45()` AST scalar write-enable mux across all derived `g_p0_*` & single fixed bank `g_r_union[4096]` (`wb = 43,037,303,286,355,906,592` b) | `3 * 43,037,303,286,355,906,592` write-enable mux gates | `129,111,909,859,067,719,776` |
| **Total `preprocessing_path_witness_generation`** | `3*4,460,308,390,398,179,496 + 3*43,037,303,286,355,906,592 = 142,492,835,030,262,258,264` (`0` internal callees; entry call-frame billed exclusively in `top_level_dispatcher`) | **`142,492,835,030,262,258,264`** |

Explicit gate-by-gate lowering of `p1_ctrl_wb_frame_direct` (`26,338,471,201,314,423,918,259,148,297,280` g/win x `P1_G_WIN = 19,319,696,124,459,836,016,324,115,709` = `508,851,259,992,231,277,152,164,031,111,799,118,391,487,540,732,589,049,971,520` total evaluated gates; strictly disjoint from `top_level_dispatcher`):

| Lowered Event (`p1_ctrl_wb_frame_direct`) | `K_f` | `W_a` (b) | `W_r` (b) | Calls / Win | Gates / Call | Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| Phase-1 control-decode sum (`dc = 766,033,122,358,095,704,481,010,084,237`) | — | — | — | `1` | `3 * dc` | `2,298,099,367,074,287,113,443,030,252,711` |
| Phase-1 write-enable mux sum (`wb = 6,857,316,889,071,197,147,249,461,117,056`) | — | — | — | `1` | `3 * wb` | `20,571,950,667,213,591,441,748,383,351,168` |
| `sha256_ctr_rng_256` call-frame mux | `1` | `0` | `256` | `19,342,813,113,834,066,795,298,816` | `771` | `14,913,308,910,766,065,499,175,387,136` |
| `phase1_eval_outer` call-frame mux | `1` | `256` | `32` | `19,342,813,113,834,066,795,298,816` | `99` | `1,914,938,498,269,572,612,734,582,784` |
| `phase1_run_4coset` call-frame mux | `1` | `384` | `0` | `4,951,760,157,141,521,099,596,496,896` | `3` | `14,855,280,471,424,563,298,789,490,688` |
| `phase1_run_2coset` call-frame mux | `1` | `512` | `0` | `6,665,789,243,392,008,796,093,022,208` | `3` | `19,997,367,730,176,026,388,279,066,624` |
| `phase1_run_b4_half` call-frame mux | `1` | `288` | `0` | `15,255,723,835,392,035,184,372,088,832` | `3` | `45,767,171,506,176,105,553,116,266,496` |
| `dfs19_b5` call-frame mux | `8` | `0` | `0` | `122,045,790,683,136,281,474,976,710,656` | `24` | `2,929,098,976,395,270,755,399,441,055,744` |
| `dfs19_b6, dfs19_b7, dfs19_b8, dfs19_b9, dfs19_b10, dfs19_b11, dfs19_b13, phase1_patch_hi17_and_b18, dfs19_b18, dfs19_b22, dfs19_b24, dfs19_b30` call-frame mux | `1` | `64` | `0` | `146,990,960,744,537,026,534,760,775,680` | `3` | `440,972,882,233,611,079,604,282,327,040` |
| `eq18_leaf_r45v8` call-frame mux | `1` | `32` | `0` | `316,110,745,907,104,606,846,976` | `3` | `948,332,237,721,313,820,540,928` |
| `bitwave_lsb_exists_full` call-frame mux | `3` | `416` | `32` | `316,530,426,307,108,901,815,296` | `2,793` | `884,069,480,675,755,162,770,121,728` |
| `extract_lsbeq_fiber` call-frame mux | `3` | `576` | `32` | `4,211,379,798,219,872,600,064` | `3,753` | `15,805,308,382,719,181,868,040,192` |
| `phase1_scan_r17_roots` call-frame mux | `1` | `32` | `32` | `4,194,304,281,474,976,710,656` | `99` | `415,236,123,866,022,694,354,944` |
| `phase1_scan_r16_roots` call-frame mux | `1` | `32` | `32` | `17,065,446,376,151,711,744` | `99` | `1,689,479,191,239,019,462,656` |
| `phase1_scan_r15_roots` call-frame mux | `1` | `32` | `32` | `10,070,368,744,177,664` | `99` | `996,966,505,673,588,736` |
| `find_rch_multi16` call-frame mux | `2` | `288` | `544` | `20,266,198,323,167,233` | `4,134` | `83,780,463,867,973,341,222` |
| `phase1_try_w13` call-frame mux | `16` | `32` | `32` | `36,028,797,018,963,968` | `3,024` | `108,951,082,185,347,039,232` |
| `phase1_try_w12` call-frame mux | `16` | `32` | `32` | `288,230,376,151,711,760` | `3,024` | `871,608,657,482,776,362,240` |
| `find_rch_exact` call-frame mux | `1` | `288` | `96` | `288,230,376,151,711,760` | `291` | `83,875,039,460,148,122,160` |
| `find_f10_wit` call-frame mux | `1` | `64` | `64` | `288,230,376,151,711,760` | `195` | `56,204,923,349,583,793,200` |
| `verify_phase1_core_r45` call-frame mux | `1` | `1440` | `32` | `288,230,376,151,711,760` | `99` | `28,534,807,239,019,464,240` |
| `phase1_run_subwindow` call-frame mux | `1` | `0` | `32` | `17,179,869,184` | `99` | `1,700,807,049,216` |
| `phase1_run_midwindow` call-frame mux | `1` | `0` | `32` | `4,194,304` | `99` | `415,236,096` |
| `phase1_run_window` call-frame mux | `1` | `0` | `32` | `1` | `99` | `99` |
| **Total `p1_ctrl_wb_frame_direct`** | — | — | — | `19,319,696,124,459,836,016,324,115,709` win | `3*dc + 3*wb + frames = 26,338,471,201,314,423,918,259,148,297,280` (total `508,851,259,992,231,277,152,164,031,111,799,118,391,487,540,732,589,049,971,520`) | **`26,338,471,201,314,423,918,259,148,297,280`** |

Explicit gate-by-gate lowering of `p1_bool_tree_hoist` (`6,502,612,137,514,260,452,717,881,131,008` g/win x `P1_G_WIN = 19,319,696,124,459,836,016,324,115,709` = `125,628,490,511,999,747,924,115,533,765,294,580,668,479,609,803,882,379,804,672` total evaluated gates):

| Lowered Operation (`p1_bool_tree_hoist`) | Exact 2-Input Gates / Call | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `D1a_outer_hoist`: `15 * bool_S0_64 (64g) + 10 * bool_S1_64 (64g)` | `1,600` | `19,342,813,113,834,066,795,298,816` | `30,948,500,982,134,506,872,478,105,600` |
| `D1b_w_low_prep`: `2*S0_64+2*S1_64 + 8*bd_add5_0_16(313g) + 4*sub_top15(74g) + 8*sub_top14(69g) + 16*sub_top7(34g) + 12*S0/S1_lo17(34g) + 8*s1_upd7(17g) + 8*s0_upd7(19g)` | `4,848` | `618,970,019,642,690,137,449,562,112` | `3,000,766,655,227,761,786,355,477,118,976` |
| `D1b_tree_root4`: `2 * bool_slice1_b0 (52g worst-case) + bool_any4 (2g)` | `106` | `4,951,760,157,141,521,099,596,496,896` | `524,886,576,657,001,236,557,228,670,976` |
| `D1b_b27_lazy`: `bool_inc9 (15g) + 4*sub_top5 (24g) + 2*s1_upd5 (11g) + 2*s0_upd5 (13g) + bd_add5_2_16 (288g)` | `447` | `3,332,894,621,696,004,398,046,511,104` | `1,489,803,895,898,113,965,926,790,463,488` |
| `D1b_b29_lazy`: `bool_inc10 (17g) + 4*sub_top3 (14g) + 2*s1_upd3 (6g) + 2*s0_upd3 (7g) + bd_add5_4_16 (248g) + 3*any8 (3g)` | `356` | `3,813,930,958,848,008,796,093,022,208` | `1,357,759,421,349,891,131,409,115,906,048` |
| `D1b_b17_patch`: `bool_inc11 (19g) + 2 * bool_S0_64 (64g) + 2 * bool_S1_64 (64g)` | `275` | `357,341,279,027,217,592,186,044,416` | `98,268,851,732,484,837,851,162,214,400` |
| `D3_eq18_leaf`: `bool_inc27 (51g) + 4 * bool_S0_64 (64g) + 4 * bool_S1_64 (64g)` | `563` | `316,110,745,907,104,606,846,976` | `177,970,349,945,699,893,654,847,488` |
| `D3c_extract_setup`: `bool_ne64_0 (63g)` zero-reach check | `63` | `4,211,379,798,219,872,600,064` | `265,316,927,287,851,973,804,032` |
| **Total `p1_bool_tree_hoist`** | Sum of exact 2-input tree & setup Boolean primitives | `19,319,696,124,459,836,016,324,115,709 * 6,502,612,137,514,260,452,717,881,131,008 = 125,628,490,511,999,747,924,115,533,765,294,580,668,479,609,803,882,379,804,672` | **`6,502,612,137,514,260,452,717,881,131,008`** |

Explicit gate-by-gate lowering of `p1_bool_dfs_steps` (`23,690,168,222,817,061,515,583,977,160,704` g/win x `P1_G_WIN = 19,319,696,124,459,836,016,324,115,709` = `457,686,851,202,160,344,305,325,682,682,178,273,752,729,234,421,745,383,899,136` total evaluated gates):

| Lowered Operation (`p1_bool_dfs_steps`) | Exact 2-Input Gates / Call | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `D1c_dfs_quad`: `bool_inc12 (21g)` counter | `21` | `5,566,277,615,616,035,184,372,088,832` | `116,891,829,927,936,738,871,813,865,472` |
| `D1c_dfs_quad`: `2 * bool_b3_pre19 (20g)` shared `w19[3]` subtractors (`4 * SUB1_B`) | `40` | `5,566,277,615,616,035,184,372,088,832` | `222,651,104,624,641,407,374,883,553,280` |
| `D1c_dfs_quad`: `4 * bool_b3_post18 (59g)` shared `br18 in {0,1}` Wallace/CSA checks | `236` | `5,566,277,615,616,035,184,372,088,832` | `1,313,641,517,285,384,303,511,812,964,352` |
| `D1c_dfs_pair`: `bool_lfsr5 (1g) + bool_eq5_1 (4g)` 5-bit LFSR tick | `5` | `90,537,910,600,832,649,323,939,364,864` | `452,689,553,004,163,246,619,696,824,320` |
| `D1c_dfs_pair`: `2 * bool_slice1_chk (79g)` pivot branch early-exit checks | `158` | `90,537,910,600,832,649,323,939,364,864` | `14,304,989,874,931,558,593,182,419,648,512` |
| `D1d_dfs_ex1`: `bool_lfsr5 (1g) + bool_eq5_1 (4g) + bool_slice1_chk (79g)` non-pivot check | `84` | `56,453,050,143,704,377,210,821,410,816` | `4,742,056,212,071,167,685,708,998,508,544` |
| `D1e_dfs_surv_upd`: `bool_slice1_upd (12g)` survival 3-bit carry ripple (`2*FA + 1*HA`) | `12` | `194,629,705,561,929,193,959,614,054,400` | `2,335,556,466,743,150,327,515,368,652,800` |
| `D1f_inc_pair_hi`: `bool_inc22 (41g)` 22-bit HA ripple counter (`2*22-3`) | `41` | `2,920,577,761,317,182,236,256,108,544` | `119,743,688,214,004,471,686,500,450,304` |
| `D1f_inc_ex1_hi`: `bool_inc24 (45g)` 24-bit HA ripple counter (`2*24-3`) | `45` | `1,821,066,133,667,883,135,832,948,736` | `81,947,976,015,054,741,112,482,693,120` |
| **Total `p1_bool_dfs_steps`** | Sum of exact 2-input DFS Boolean primitives | `19,319,696,124,459,836,016,324,115,709 * 23,690,168,222,817,061,515,583,977,160,704 = 457,686,851,202,160,344,305,325,682,682,178,273,752,729,234,421,745,383,899,136` | **`23,690,168,222,817,061,515,583,977,160,704`** |

Explicit gate-by-gate lowering of `p2_ctrl_wb_frame_direct` (`238,548,056,568,965,773,518,270` g/win x `R45_G_WIN = 2,772,031,561,847,655,747,338,462,790,666,081,238` = `661,262,741,826,593,128,488,527,030,822,834,342,959,142,534,977,976,897,218,260` total evaluated gates; strictly excludes `compress45_reg`):

| Lowered Event (`p2_ctrl_wb_frame_direct`) | `K_f` | `W_a` (b) | `W_r` (b) | Calls / Win | Gates / Call | Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| Phase-2 control-decode sum (`dc = 1,656,932,285,200,197,500,937`) | — | — | — | `1` | `3 * dc` | `4,970,796,855,600,592,502,811` |
| Phase-2 write-enable mux sum (`wb = 75,387,204,624,847,626,068,416`) | — | — | — | `1` | `3 * wb` | `226,161,613,874,542,878,205,248` |
| `prep_p2_k6_cv1` call-frame mux | `1` | `64` | `1280` | `847,249,408,000,000` | `3,843` | `3,255,979,474,944,000,000` |
| `run_p2_cv1_k6_lo13` call-frame mux | `1` | `1344` | `32` | `847,249,408,000,000` | `99` | `83,877,691,392,000,000` |
| `check_p2_k6_lo13_hits` call-frame mux | `16` | `0` | `0` | `154,351,513,099,906,842,624` | `48` | `7,408,872,628,795,528,445,952` |
| `confirm_candidate_r45` call-frame mux | `1` | `800` | `32` | `34,680,331,906,842,624` | `99` | `3,433,352,858,777,419,776` |
| `run_so_block_r45` call-frame mux | `1` | `192` | `32` | `16,777,216` | `99` | `1,660,944,384` |
| `run_window_r45` call-frame mux | `1` | `128` | `32` | `1` | `99` | `99` |
| **Total `p2_ctrl_wb_frame_direct`** | — | — | — | `2,772,031,561,847,655,747,338,462,790,666,081,238` win | `3*dc + 3*wb + frames = 238,548,056,568,965,773,518,270` (total `661,262,741,826,593,128,488,527,030,822,834,342,959,142,534,977,976,897,218,260`) | **`238,548,056,568,965,773,518,270`** |

Explicit gate-by-gate lowering of `p2_bool_j_step` (`2,934,010,026,079,848,746,713,088` g/win x `R45_G_WIN = 2,772,031,561,847,655,747,338,462,790,666,081,238` = `8,133,168,395,070,804,293,350,231,840,081,711,803,382,929,034,058,922,085,842,944` total evaluated gates; per `j`-step = `158,263` g / `65,536` draws = `2.4149 g/draw`):

| Lowered Operation (`p2_bool_j_step`: `bool_jo_prep_13b + bool_j_hoist_lo13 + 16*bool_r45_v8_k6_lo13_step + 16*bool_ne64_0`) | Exact 2-Input Gates / `j` | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `bool_jo_prep_13b`: 16-bit `e0, d` add/sub + `S0, S1, MAJ, CH, K` + Paar `inv_s0` SLP (`407 g`) | `407` | `18,538,824,779,511,627,776` | `7,545,301,685,261,232,504,832` |
| `bool_j_hoist_lo13`: `34` `u64` ops hoisted ONCE per `j` (`34 * 64 = 2176 g`) | `2176` | `18,538,824,779,511,627,776` | `40,340,482,720,217,302,040,576` |
| `16 * bool_r45_v8_k6_lo13_step`: `16 * 3` scalar `W64` XORs (`48 g`) | `48` | `18,538,824,779,511,627,776` | `889,863,589,416,558,133,248` |
| `16 * bool_r45_v8_k6_lo13_step`: Bits `0..2` + `vp0..vp1` (`16 * 5 * 64 = 5,120 g`) | `5,120` | `18,538,824,779,511,627,776` | `94,918,782,871,099,534,213,120` |
| `16 * bool_r45_v8_k6_lo13_step`: Bits `3..5` + `vp2..vp5, r6..r9` (`16 * 44 * 64 = 45,056 g`) | `45,056` | `18,538,824,779,511,627,776` | `835,285,289,265,675,901,075,456` |
| `16 * bool_r45_v8_k6_lo13_step`: Bits `6..9` (`16 * 60 * 64 = 61,440 g`) | `61,440` | `18,538,824,779,511,627,776` | `1,139,025,394,453,194,410,557,440` |
| `16 * bool_r45_v8_k6_lo13_step`: Bits `10..12` (`16 * 42 * 64 = 43,008 g`) | `43,008` | `18,538,824,779,511,627,776` | `797,317,776,117,236,087,390,208` |
| `16 * bool_ne64_0(eq64)`: 64-bit OR-reduction non-zero test (`16 * 63 = 1,008 g`) | `1,008` | `18,538,824,779,511,627,776` | `18,687,135,377,747,720,798,208` |
| **Total `p2_bool_j_step`** | `407+2176+16*9667+1008 = 158,263` | `2,772,031,561,847,655,747,338,462,790,666,081,238 * 2,934,010,026,079,848,746,713,088 = 8,133,168,395,070,804,293,350,231,840,081,711,803,382,929,034,058,922,085,842,944` | **`2,934,010,026,079,848,746,713,088`** |

Explicit gate-by-gate lowering of `p2_bool_hit_check` (`193,496,632,510,963,897,073,664` g/win x `R45_G_WIN = 2,772,031,561,847,655,747,338,462,790,666,081,238` = `536,378,772,431,629,133,858,309,147,997,661,794,671,567,034,098,690,694,316,032` total evaluated gates):

| Lowered Operation (`p2_bool_hit_check`: `A3b_lo13_hit` + `A3c_lo16_full32`) | Exact 2-Input Gates / Hit | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `A3b`: `2 * bool_ne64_0` loop-guard narrowed OR-reduction (`2 * (32+16+8+4+2+1) = 126` OR gates) | `126` | `154,351,513,099,906,842,624` | `19,448,290,650,588,262,170,624` |
| `A3b`: `bool_ctz64` 64-bit 1-bit binary-tree priority encoder (`57 OR + 57 AND + 114 XOR = 228 g`) | `228` | `154,351,513,099,906,842,624` | `35,192,144,986,778,760,118,272` |
| `A3b`: `bool_blsr64` 64-bit clear-lowest-set-bit (`63 XOR + 125 AND = 188 g`) | `188` | `154,351,513,099,906,842,624` | `29,018,084,462,782,486,413,312` |
| `A3b`: `bool_inc27` 27-bit HA ripple counter (`26 XOR + 25 AND = 51 g`) | `51` | `154,351,513,099,906,842,624` | `7,871,927,168,095,248,973,824` |
| `A3b`: `bool_rec_m_and_lo16` lane recovery `(l, m)` + 3-bit `[13..15]` `W[16]` early kill (`628 g` literal 1-bit AND/OR/XOR) | `628` | `154,351,513,099,906,842,624` | `96,932,750,226,741,497,167,872` |
| `A3c`: `bool_inc27` 27-bit HA ripple counter (`26 XOR + 25 AND = 51 g`) | `51` | `20,972,645,899,906,842,624` | `1,069,604,940,895,248,973,824` |
| `A3c`: `bool_S0_64(a0) + bool_S1_64(e0v)` (`64 XOR + 64 XOR = 128 g`) | `128` | `20,972,645,899,906,842,624` | `2,684,498,675,188,075,855,872` |
| `A3c`: `bool_s0_61(w1)` wire-rotated 32-bit `s0` (`61 XOR = 61 g`) | `61` | `20,972,645,899,906,842,624` | `1,279,331,399,894,317,400,064` |
| **Total `p2_bool_hit_check`** | `A3b=1221` g/hit, `A3c=240` g/hit | `2,772,031,561,847,655,747,338,462,790,666,081,238 * 193,496,632,510,963,897,073,664 = 536,378,772,431,629,133,858,309,147,997,661,794,671,567,034,098,690,694,316,032` | **`193,496,632,510,963,897,073,664`** |

Explicit gate-by-gate lowering of `top_level_dispatcher` (`Table 4.4`, `5,009` gates, `count = 1`; owns the `K_f = 1` entry/exit call-frame mux for `preprocess_select_path_and_witness_r45`, `phase1_collect_routeB_cores`, and `phase2_online_r45` exclusively):

| Lowered Operation (`top_level_dispatcher`) | Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin0` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin1` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin2` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin3` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin4` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin5` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin6` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_coin7` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_ncores, g_p1_found_core, g_r45_found` (`3 * 32` b) | `3 * 96` write-enable mux | `288` |
| `r45_p9_cg25_v8_attack`: write-enable mux for `g_rng_ctr_0..3` (`4 * 64` b) | `3 * 256` write-enable mux | `768` |
| `r45_p9_cg25_v8_attack`: call `preprocess_select_path_and_witness_r45()` call-frame mux (`K_f = 1`, zero arg bits, `W_r = 32`) | `3 * 32 + 3` call-frame mux | `99` |
| `r45_p9_cg25_v8_attack`: Phase-0 failure branch decode & zero test | `63 + 96 + 3` gates | `162` |
| `r45_p9_cg25_v8_attack`: call `phase1_collect_routeB_cores()` call-frame mux (`K_f = 1`, zero arg bits, `W_r = 32`) | `3 * 32 + 3` call-frame mux | `99` |
| `r45_p9_cg25_v8_attack`: Phase-1 failure branch decode & zero test | `63 + 96 + 3` gates | `162` |
| `r45_p9_cg25_v8_attack`: return `phase2_online_r45()` call-frame mux & exit (`K_f = 1`, zero arg bits, `W_r = 32`) | `2 * 99` entry/exit mux | `198` |
| `phase1_collect_routeB_cores` & `phase2_online_r45` outer `while` terminating-exit boundary (`1,343 + 1,122`) | init `hi,lo` + final exit compare/return | `2,465` |
| **Total `top_level_dispatcher`** | `8*96 + 288 + 768 + 99 + 162 + 99 + 162 + 198 + 2465 = 5,009` | **`5,009`** |

### 4.4 Exact Memory Accounting (`PEAK_RAM = 493,329 B <= 1,048,576 B`, `memory_log2_bytes = 20`)

Freestanding `gcc -Os -std=c99 -ffreestanding -Werror` ELF section sizes (`size -A r45_p9_cg25_v8.o`, `nm -u` EMPTY, `0` variable shifts): `.text = 338,041 B`, `.rodata* = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, `.bss = 138,904 B`, maximum static call-chain stack (`-fstack-usage`) `= 7,568 B` (`<= STACK_BOUND = 16,384 B`), which counts the live scalar register working state in the bytes alongside all static buffers (`PEAK_RAM = 338,041 + 0 + 138,904 + 16,384 = 493,329 B <= 1,048,576 B`, `555,247 B` headroom -> **`memory_log2_bytes = 20`**, `0` memory surcharge!).

Complete `.bss` symbol map (`0 B` unitemized; ALL 4 variable-addressed arrays `g_r_union`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su` are billed under `addressed_memory_caps` in Table 3.2):

| `.bss` Symbol | Size |
|---|---:|
| `g_ext_reach` (addressed global array) | `2,048` B |
| `g_ext_stk_su` (addressed global array) | `2,048` B |
| `g_ext_valid` (addressed global array) | `2,048` B |
| `g_r_union` (addressed global array) | `131,072` B |
| `g_coin0..g_coin7` (`8` `u32` input coins) | `32` B |
| Scalar `.bss` state (`248` symbols: `g_b5_cs`, `g_b5_w19`, `g_bd_lo`, `g_c_A1`, `g_c_A2`, `g_c_A3`, `g_c_A4`, `g_c_A5`, `g_c_A6`, `g_c_A7`, `g_c_A8`, `g_c_C16`, `g_c_DW10`, `g_c_DW11`, `g_c_DW12`, `g_c_DW13`, `g_c_L20_0`, `g_c_L20_1`, `g_c_L20_2`, `g_c_L20_3`, `g_c_L20_4`, `g_c_L20_5`, `g_c_L20_6`, `g_c_L20_7`, `g_c_W16`, `g_c_W17`, `g_c_W18`, `g_c_W19`, `g_c_W20_BASE`, `g_c_WL_10`, `g_c_WL_11`, `g_c_WL_12`, `g_c_WL_13`, `g_c_WL_14`, `g_c_WL_15`, `g_cur_br18`, `g_cv_lo13`, `g_cv_lo16`, `g_h_a12L`, `g_h_a12R`, `g_h_axL`, `g_h_axR`, `g_h_bA10L`, `g_h_bA10R`, `g_h_bd`, `g_h_c11L`, `g_h_c11R`, `g_h_c14L`, `g_h_c14L0`, `g_h_c14L1`, `g_h_c14R`, `g_h_c14R0`, `g_h_c14R1`, `g_h_c15L`, `g_h_c15R`, `g_h_e16L`, `g_h_e16R`, `g_hi17_valid`, `g_hit_j_uh`, `g_lo_a12L`, `g_lo_a12R`, `g_lo_axL`, `g_lo_axR`, `g_lo_bA10L`, `g_lo_bA10R`, `g_lo_c11L`, `g_lo_c11R`, `g_lo_c14L`, `g_lo_c14L0`, `g_lo_c14L1`, `g_lo_c14R`, `g_lo_c14R0`, `g_lo_c14R1`, `g_lo_c15L`, `g_lo_c15R`, `g_lo_e16L`, `g_lo_e16R`, `g_ncores`, `g_o_w20_base`, `g_out_b1`, `g_out_b17`, `g_out_b3`, `g_out_eq18`, `g_out_ex1_hi`, `g_out_ex1_lo`, `g_out_pair_hi`, `g_out_pair_lo`, `g_out_quad`, `g_p0_a1_20`, `g_p0_a21`, `g_p0_a2_20`, `g_p0_b15_10`, `g_p0_b15_11`, `g_p0_b15_12`, `g_p0_b15_13`, `g_p0_b15_14`, `g_p0_b15_3`, `g_p0_b15_4`, `g_p0_b15_5`, `g_p0_b15_6`, `g_p0_b15_7`, `g_p0_b15_8`, `g_p0_b15_9`, `g_p0_cg0m`, `g_p0_cg2m`, `g_p0_cg4m`, `g_p0_core_xa`, `g_p0_de19`, `g_p0_dw13`, `g_p0_dw14`, `g_p0_dw15`, `g_p0_dw16`, `g_p0_dw17`, `g_p0_dw17p9`, `g_p0_dw18`, `g_p0_dw19`, `g_p0_dw20`, `g_p0_dw9`, `g_p0_e1_20`, `g_p0_e1_21`, `g_p0_e21`, `g_p0_e2_21`, `g_p0_img21`, `g_p0_k19R`, `g_p0_k20R`, `g_p0_k6_0`, `g_p0_k6_1`, `g_p0_k6_2`, `g_p0_k6_3`, `g_p0_k6_4`, `g_p0_k6_5`, `g_p0_k6_m0`, `g_p0_k6_m1`, `g_p0_k6_m2`, `g_p0_k6_m3`, `g_p0_k6_m4`, `g_p0_k6_m5`, `g_p0_kw18L0`, `g_p0_kw18L1`, `g_p0_kw18R0`, `g_p0_kw18R1`, `g_p0_kw21L`, `g_p0_kw21R`, `g_p0_m_a20`, `g_p0_m_e20`, `g_p0_m_e21`, `g_p0_me4_2q`, `g_p0_pin_b16`, `g_p0_ring_apm`, `g_p0_t10`, `g_p0_u0_clr`, `g_p0_u2_clr`, `g_p0_ve4_2q`, `g_p0_w14_const`, `g_p0_w18_0`, `g_p0_w18_1`, `g_p0_w19_base`, `g_p0_w19_v0`, `g_p0_w19_v1`, `g_p0_w19_v2`, `g_p0_w19_v3`, `g_p0_w19_v4`, `g_p0_w19_v5`, `g_p0_w19_v6`, `g_p0_w19_v7`, `g_p0_w20_l`, `g_p0_w21_ref`, `g_p0_w9_wit`, `g_p0_whi0`, `g_p0_whi1`, `g_p0_whi2`, `g_p0_whi3`, `g_p0_whi4`, `g_p0_wlow0`, `g_p0_wlow1`, `g_p0_wlow2`, `g_p0_wlow3`, `g_p0_wlow4`, `g_p1_AL13`, `g_p1_AL14`, `g_p1_AR13`, `g_p1_AR14`, `g_p1_CE16L_o`, `g_p1_CE16R_o`, `g_p1_EL17`, `g_p1_ER17`, `g_p1_L20_0`, `g_p1_L20_1`, `g_p1_L20_2`, `g_p1_L20_3`, `g_p1_L20_4`, `g_p1_L20_5`, `g_p1_L20_6`, `g_p1_L20_7`, `g_p1_T15sL`, `g_p1_T15sR`, `g_p1_T1_16_L`, `g_p1_T1_16_R`, `g_p1_T1_17_L`, `g_p1_T1_17_R`, `g_p1_bA10sL`, `g_p1_bA10sR`, `g_p1_bd_o`, `g_p1_c14sL0`, `g_p1_c14sL1`, `g_p1_c14sR0`, `g_p1_c14sR1`, `g_p1_c15sL`, `g_p1_c15sR`, `g_p1_found_core`, `g_p1_ne17L`, `g_p1_ne17R`, `g_p1_ne18L`, `g_p1_ne18R`, `g_r45_found`, `g_so_w16`, `g_win_n_g1`, `g_hit_eq64`, `g_mid_bw16_pass`, `g_mid_bw17_pass`, `g_mid_ext17_iters`, `g_mid_n_r17`, `g_rng_ctr_0`, `g_rng_ctr_1`, `g_rng_ctr_2`, `g_rng_ctr_3`, `g_so_j`, `g_so_lo13`, `g_so_lo16`, `g_sub_b1`, `g_sub_b17`, `g_sub_b3`, `g_sub_eq18`, `g_sub_ex1_hi`, `g_sub_pair_hi`, `g_sub_quad`, `g_win_bw15_pass`, `g_win_n_r13`, `g_win_n_r14`, `g_win_n_r15`, `g_win_n_r16`, `g_r12_ctx`, `g_r15_ctx`, `g_p2_jo`, `g_r16_ctx`, `g_r13_ctx`, `g_r17_ctx`, `g_p2_cv`) | `1,540` B |
| ELF 32-byte section-alignment padding | `116` B |
| **Total `.bss` (`0 B` unitemized)** | **`138,904` B** |

---

## 5. Statistical Foundations (`H4`, `H3/H5/H6`, `H11`, Sensitivity Tables, & Public-Seed Experiments)

### 5.1 Phase-1 `H4` Composition, Explicit `F-CRYPTO-02` `p_win` Derivation, & Route-Own `CHAMP #04 PIN_B16_2B` Confirmatory Assay (`H4_charged = 184.937259 b/w20_base`)
- **Exact `H4` Build-Up:** Exact 10-word `CHAMP #04` `J_7 = 182.546104 b` (`|F_17| = 2,097,152`, `|F_16| = 2,503,232`, `|F_15| = 136,705`, `W14_CONST = 0xCF898B53` unique) + 200M `F_15|F_16` (`P1_OUT_CAP_R15 = 16`, `f15_bf_kat_bad = 0`, `f_bad = 0`) EB99 excess **`+0.347729 b`** (`15.422593 b` vs `14.939293 b`) + `L7 eq11` clustering **`+1.043426 b`** (`mult11 = 4.452749`) = baseline **`H4_BASE = 183.937259 b/w20_base`** + explicit conservative collective effective floor **`rho_chain_eff = 0.500000` (`+1.000000 b`)** -> **`H4_CHARGED = 184.937259 b/w20_base`**.
- **Explicit `F-CRYPTO-02` `p_win` Derivation Before `Bin(P1_G_WIN, p_win)` (`H11`):** Within each `P1_WIN_OUTERS = 2^84`-outer (`2^94`-`w20_base`) window, each `S_22` outer evaluates one keyed 256-bit block from 64-round `sha256_ctr_rng_256()` (generated outers whose counted event indicators are modeled as independent and uniform under the declared `H1`/`H-PRG` PRF heuristic), sweeping all `1,024` `w20_base` cosets. Under `H1`'s declared PRF event model and declared per-`w20_base` core density `q_w20 = 2^-184.937259 = 2.129795e-56` (per-outer mean `q_outer = 1,024 * q_w20 = 2.180910e-53`), the modeled per-window nonempty emission probability satisfies the exact algebraic bound `p_win = 1 - (1 - q_outer)^(2^84) >= 1 - exp(-2^94 * q_w20) = 4.218493e-28` (`mu_win = 4.218493e-28`). Across `P1_G_WIN = 19319696124459836016324115709` generated windows modeled as independent under `H1`, `N ~ Bin(P1_G_WIN, p_win)` has `E[N] = P1_G_WIN * p_win >= lam_LCB = 8.150000` (`lam_base = 16.300000`), yielding `P(N >= 1) = 1 - (1 - p_win)^P1_G_WIN >= 1 - exp(-8.150000) = 0.99971126` (`P(N = 0) <= 2.887354e-04`)!
- **Route-Own `CHAMP #04 PIN_B16_2B + 1,024 w20_base` 32-Window Production-vs-Constructed `Q` Assay (`r45_v8_h4_prod_vs_q.json`, SHA-256 `dffecbdeb1ab4bbe0b853a547eca72747e1890ecadd3ebc21c344225419bd457`, `verify_bad = 0`, `8,388,608` contexts/arm on reduced widths & `131,072` contexts/arm full-32b `eq17+F_17`):**

| `CHAMP #04 PIN_B16_2B` Link & Width | `n_arm` | `prod` | `Q` | `rho = prod/Q` | `LCB99_delta` | `LCB99_t31` |
|---|---:|---:|---:|---:|---:|---:|
| `eq17_F17_lo8` | `8,388,608` | `33,617` | `32,559` | `1.03249` | `1.01382` | `0.98625` |
| `eq17_F17_lo12` | `8,388,608` | `2,127` | `2,057` | `1.03403` | `0.95964` | `0.91946` |
| `eq17_F17_lo16` | `8,388,608` | `139` | `125` | `1.11200` | `0.79313` | `0.61625` |
| `eq17_F17_full32` | `131,072` | `13` | `10` | `1.30000` | `0.02793` | `1.01728` |
| `eq16_F16_lo8` | `8,388,608` | `32,963` | `33,483` | `0.98447` | `0.96670` | `0.94474` |
| `eq16_F16_lo12` | `8,388,608` | `1,952` | `2,126` | `0.91816` | `0.85120` | `0.84184` |
| `eq16_F16_lo16` | `8,388,608` | `123` | `131` | `0.93893` | `0.66469` | `0.53047` |
| `eq15_F15_lo8` | `8,388,608` | `32,402` | `33,062` | `0.98004` | `0.96222` | `0.93383` |
| `eq15_F15_lo12` | `8,388,608` | `2,036` | `2,054` | `0.99124` | `0.91912` | `0.86232` |
| `eq15_F15_lo16` | `8,388,608` | `129` | `121` | `1.06612` | `0.75224` | `0.39345` |

### Table 5.1A: Phase-1 (`H4`) Fixed-Bound & Re-Pricing Sensitivity (FIXED `P1_G_WIN` & `R45_G_WIN` — FORTRESS Cushion `+3.0605 b` `p_os99_strat` / `+3.2051 b` `p_os99_288` Above `H4_BASE`!)
| `H4` Scenario | Effective `H4` | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Status | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`183.7021 b`, `0.2352 b` faster than baseline) | `183.7021 b` | `0.4703` | `0.4544` | `0.4679` | `PASS >= 0.39` | `186.6100 b` |
| Exact `H4_BASE` (unit transfer `1.0000`, `0.0000 b` shift) | `183.9373 b` | `0.4703` | `0.4544` | `0.4679` | `PASS >= 0.39` | `186.6241 b` |
| Benchmark `0.90x` floor (effective factor `0.9000`, `+0.1520 b`) | `184.0893 b` | `0.4703` | `0.4544` | `0.4679` | `PASS >= 0.39` | `186.6344 b` |
| Assumed 3-deep-link `0.90^3 = 0.7290` (`+0.4560 b`) | `184.3933 b` | `0.4703` | `0.4544` | `0.4679` | `PASS >= 0.39` | `186.6584 b` |
| **SUBMITTED FLOOR (`rho_chain_eff = 0.500000`, `+1.0000 b`, `H4 = 184.9373 b`, `lam_LCB = 8.1500`)** | `184.9373 b` | `0.4702` | `0.4543` | `0.4678` | `PASS >= 0.39` | `186.7146 b` |
| **Transfer stress `0.2500x` (`+2.0000 b` above baseline, `+1.00 b` beyond paid floor)** | `185.9373 b` | `0.4623` | `0.4467` | `0.4600` | `PASS >= 0.39` | `186.8802 b` |
| **FORTRESS stress `0.1250x` (`+3.0000 b` above baseline, `+2.00 b` beyond paid floor)** | `186.9373 b` | `0.4090` | `0.3952` | `0.4069` | `PASS >= 0.39` | `187.1633 b` |
| **Fixed-bound cushion (`+3.0605 b` `p_os99_strat` boundary; crossing `+3.0610 b`)** | `186.9983 b` | `0.4036` | `0.3900` | `0.4016` | `BELOW-0.39 (p_st)` | `187.1853 b` |
| **Fixed-bound cushion (`+3.2051 b` `p_os99_288` boundary; crossing `+3.2056 b`)** | `187.1429 b` | `0.3900` | `0.3768` | `0.3880` | `BELOW-0.39 (RE-PRICE)` | `187.2400 b` |
| Severe transfer stress `0.0625x` (`+4.0000 b`) | `187.9373 b` | `0.3005` | `0.2903` | `0.2990` | `BELOW-0.39 (RE-PRICE)` | `187.6031 b` |

### Table 5.1B: Online (`H1/H2/H3/H5/H6/H12`) Fixed-Bound & Re-Pricing Sensitivity
| Online Rate Scenario | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Min Cohort LCB | Status | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b` shift, `1.000x`)** | `0.4702` | `0.4543` | `0.4678` | `0.4554` | `PASS >= 0.39` | `186.7146 b` |
| Online `0.1000 b` slower (`0.933x` rate) | `0.4473` | `0.4323` | `0.4438` | `0.4333` | `PASS >= 0.39` | `186.8028 b` |
| Online `0.2500 b` slower (`0.841x` rate) | `0.4142` | `0.4004` | `0.4089` | `0.4012` | `PASS >= 0.39` | `186.9364 b` |
| **Just past `p_os99_strat < 0.39` (`0.3011 b` slower, crossing `0.3006 b`)** | `0.4033` | `0.3899` | `0.3973` | `0.3906` | `BELOW-0.39 (p_st)` | `186.9823 b` |
| **Just past `p_os99_288 < 0.39` (`0.3649 b` slower, crossing `0.3644 b`)** | `0.3899` | `0.3770` | `0.3831` | `0.3776` | `BELOW-0.39 (RE-PRICE)` | `187.0397 b` |
| Online `0.5000 b` slower (`0.707x` rate) | `0.3625` | `0.3506` | `0.3539` | `0.3511` | `BELOW-0.39 (RE-PRICE)` | `187.1623 b` |
| Online `1.0000 b` slower (`0.500x` rate) | `0.2729` | `0.2642` | `0.2576` | `0.2643` | `BELOW-0.39 (RE-PRICE)` | `187.6241 b` |
| Drop all 7 public-seed experiments from bounds (`H12`, `0.0000 b` shift) | `0.4702` | `0.4543` | `0.4678` | `0.4554` | `PASS >= 0.39` | `186.7146 b` |

### 5.2 Participant-Run Archival `288`-Core (`3 x 96`, `DEN = 2^39`) `CHAMP #04 PIN_B16_2B` `25b-CG` Floating-`W[20]` + Dynamic `2q-SG(W[21])` Unmodified 45-Round FIPS-180-4 Panel (`H3`, `H5`, `H6`, `H11`)
Using a pre-declared deterministic consecutive index schedule (`cid = 0..287` across `3` disjoint cohorts of `96`, `COH_SEEDS = (0x202612274580C001, 0x202612274580C102, 0x202612274580C203)`, `src_seed = COH_SEEDS[cid // 96] ^ ((cid + 1) * 0x9E3779B97F4A7C15ULL)`), **`288` candidate `CHAMP #04 PIN_B16_2B` `25b-CG` cores were generated and `288` retained (`100%`, `0` dropped)** prior to Phase-2 45R FIPS SMC evaluation (`18,432/18,432` valid `k6` `W[20]` words, dynamic `2q-SG(W[21])`, `DEN = 2^39 = 549,755,813,888`, `bad0 = 0`, `biject_err = 0`; raw JSONL SHA-256 `10d958a25cd0ed69956ee7442c67564d85ed4163e53c91852b5ca7edd670f435`, canonical 288-row panel SHA-256 **`c0bdb3c04a8eec451dde537d5385a2d9558498e3e9fea6d164f2729aa01d2dcc`**). **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness`:**
- **Panel Summary & 3-Cohort Stationarity:** `R_2q(c)` mean **`17.198488` (`+4.1042 b`)** (`min = 15.7567`, `max = 18.0139`); floating 45R FIPS tail hits = **`522,605`** (`fl_p_mean = 2^-28.174564`); joint `P(F_30 | 45R) = 65,350/522,605 = 0.125047` (vs exact `0.125`); same-core product `prod_i = R_2q(c_i) * p_fl(c_i)` mean **`2^-24.070659`**, min **`2^-24.221002`** (`+0.354 b` higher worst-core tail than unpinned `v7b`!); Cohort 0/1/2 means `24.0699 / 24.0747 / 24.0707 b` (`sd_b = 0.0606 / 0.0531 / 0.0578 b`), one-way ANOVA `F(2, 285) = 0.1923`, 90% TOST **`0.018382 b < 0.080 b`**.
- **Exact LTV, Jensen Inequality, & Distribution-Free `99.0%` LCBs Under Declared `H6` (`EPS_CAP_TOTAL = 5e-5`):**
  - **Pooled `B_g = 1.0` Maurer-Pontil `EB99`:** **`p_eb99_bg1 = 0.467811 >> 0.39`**.
  - **Distribution-Free `n = 288` Order-Stat `99.0%` LCB:** **`p_os99_288 = 0.470187 >> 0.39`**.
  - **Stratified `96/96/96` Order-Stat `99.0%` LCB:** **`p_os99_strat = 0.454284 >> 0.39`**.
  - **Individual `96`-Core Cohort LCBs (`alpha = 0.01`):** `[`0.455386`, `0.459210`, `0.463944`]` (minimum `0.455386 > 0.39`).
- **Archival Provenance Replay & Two-Arm Reduced-Scale Core-Selection Observation (`verify_r45_v8_h6_panel.py`, `F-CRYPTO-04` — Enters No Bound):** Checks `288/288` canonical digests (`prov_ok = 288, panel_digest_ok = 1`), replays 6 archival cores (`live_biject_err = 0`), and runs 255 two-arm trials (`510` slots/arm: Arm A `2,040` draws, `arch_col = 2`; Arm R `2,020` draws, explicit `rt_no_core = 5`, `biject_err = 0`). `E8` observes `8/2040` (`0.00392`) vs `11/2020` (`0.00545`), diff `-0.00152` (99% CI **`[-0.00705, +0.00400]`**); `tail8` observes `2040/2040` (`1.00000`) vs `2020/2020` (`1.00000`), diff `+0.00000` (99% CI **`[+0.00000, +0.00000]`**). On the fixed submitted program, `H6` tolerates up to a **`0.3006 b`** (`18.8%` relative rate reduction) adverse transfer shift before `p_os99_strat < 0.39`. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Raw verbatim `288`-core `CHAMP #04 PIN_B16_2B` 45-round FIPS-180-4 receipt table (`core,cohort,sum_sg_64,fl_r45,fl_f30,R_core,prod_i,g1_i`; canonical SHA-256 `c0bdb3c04a8eec451dde537d5385a2d9558498e3e9fea6d164f2729aa01d2dcc`):
```csv
0,0,3244512,1896,235,17.03477823,0.0000000587496097,0.5260886897
1,0,3403424,1838,234,17.86911962,0.0000000597418727,0.5320281862
2,0,3300772,1848,237,17.33016213,0.0000000582552086,0.5231012208
3,0,3155060,1842,213,16.56512517,0.0000000555027519,0.5061216261
4,0,3171456,1905,245,16.65120968,0.0000000576993524,0.5197199082
5,0,3417312,1776,223,17.94203629,0.0000000579622000,0.5213218066
6,0,3256776,1831,231,17.09916835,0.0000000569499702,0.5151233849
7,0,3405420,1831,253,17.87959929,0.0000000595492498,0.5308810343
8,0,3406736,1777,220,17.88650874,0.0000000578153522,0.5204275173
9,0,3377302,1790,246,17.73197035,0.0000000577351364,0.5199383052
10,0,3358918,1666,200,17.63544817,0.0000000534431031,0.4930216086
11,0,3240980,1809,240,17.01623404,0.0000000559928001,0.5091883063
12,0,3083728,1833,212,16.19060820,0.0000000539828485,0.4964877886
13,0,3377128,1730,216,17.73105679,0.0000000557970056,0.5079653319
14,0,3045192,1807,200,15.98828125,0.0000000525521031,0.4872474296
15,0,3350336,1795,223,17.59038978,0.0000000574341351,0.5180981344
16,0,3331992,1774,203,17.49407762,0.0000000564514152,0.5120410296
17,0,3410438,1763,202,17.90594548,0.0000000574221883,0.5180249528
18,0,3394504,1741,229,17.82228663,0.0000000564406965,0.5119745455
19,0,3392780,1786,207,17.81323505,0.0000000578701252,0.5207612749
20,0,3166080,1851,232,16.62298387,0.0000000559687453,0.5090382191
21,0,3384380,1809,246,17.76913222,0.0000000584702506,0.5244029410
22,0,3286196,1857,223,17.25363323,0.0000000582804149,0.5232539869
23,0,3337224,1854,225,17.52154738,0.0000000590897777,0.5281333141
24,0,3366992,1683,203,17.67783938,0.0000000541182156,0.4973533764
25,0,3355345,1797,221,17.61668872,0.0000000575840925,0.5190157786
26,0,3418436,1771,213,17.94793767,0.0000000578180290,0.5204438337
27,0,3405176,1738,203,17.87831821,0.0000000565205793,0.5124698096
28,0,3388448,1728,218,17.79049059,0.0000000559193136,0.5087296504
29,0,3387880,1843,251,17.78750840,0.0000000596307982,0.5313670324
30,0,3252592,1792,235,17.07720094,0.0000000556653396,0.5071412044
31,0,3356244,1827,236,17.62140877,0.0000000585611157,0.5249519092
32,0,3373376,1784,241,17.71135753,0.0000000574747206,0.5183466651
33,0,3203712,1781,211,16.82056452,0.0000000544922394,0.4997372960
34,0,3048344,1822,230,16.00483031,0.0000000530431877,0.4904380196
35,0,3244984,1855,237,17.03725638,0.0000000574875423,0.5184251532
36,0,3038100,1799,227,15.95104587,0.0000000521975953,0.4849317739
37,0,3148132,1799,209,16.52875084,0.0000000540880551,0.4971606477
38,0,3041592,1819,216,15.96938004,0.0000000528385541,0.4891109292
39,0,3391000,1832,246,17.80388945,0.0000000593294780,0.5295687640
40,0,3140864,1859,215,16.49059140,0.0000000557629563,0.5077523414
41,0,3364716,1759,206,17.66588962,0.0000000565238221,0.5124899044
42,0,3346144,1852,220,17.56838038,0.0000000591838042,0.5286969150
43,0,3368631,1817,225,17.68644468,0.0000000584555346,0.5243139736
44,0,3237336,1789,253,16.99710181,0.0000000553114935,0.5049195553
45,0,3278288,1834,233,17.21211358,0.0000000574200681,0.5180119640
46,0,3238672,1809,238,17.00411626,0.0000000559529259,0.5089394903
47,0,3347824,1900,264,17.57720094,0.0000000607482103,0.5379759042
48,0,3323024,1900,239,17.44699261,0.0000000602981999,0.5353256265
49,0,3032404,1829,240,15.92113995,0.0000000529685439,0.4899543395
50,0,3250536,1833,218,17.06640625,0.0000000569029410,0.5148334567
51,0,3416320,1856,242,17.93682796,0.0000000605555264,0.5368429729
52,0,3388586,1771,204,17.79121514,0.0000000573131583,0.5173565579
53,0,3430920,1830,220,18.01348286,0.0000000599623920,0.5333380296
54,0,3360589,1790,222,17.64422148,0.0000000574494269,0.5181917909
55,0,3132928,1777,225,16.44892473,0.0000000531685860,0.4912495487
56,0,3153536,1844,230,16.55712366,0.0000000555361767,0.5063314031
57,0,3337808,1814,215,17.52461358,0.0000000578250347,0.5204865341
58,0,3383776,1771,221,17.76596102,0.0000000572318040,0.5168572213
59,0,3374218,1796,243,17.71577831,0.0000000578757642,0.5207956225
60,0,3105970,1724,209,16.30738617,0.0000000511389476,0.4779542232
61,0,3397484,1770,243,17.83793263,0.0000000574312085,0.5180802081
62,0,3257600,1867,250,17.10349462,0.0000000580843779,0.5220645874
63,0,3388520,1857,243,17.79086862,0.0000000600951226,0.5341246560
64,0,3168128,1805,214,16.63373656,0.0000000546131459,0.5005054988
65,0,3398904,1813,226,17.84538810,0.0000000588510168,0.5266991353
66,0,3348156,1842,229,17.57894405,0.0000000588996317,0.5269915060
67,0,3257932,1793,224,17.10523774,0.0000000557878434,0.5079080281
68,0,3169332,1812,217,16.64005796,0.0000000548457775,0.5019802507
69,0,3380720,1745,216,17.74991599,0.0000000563406564,0.5113535990
70,0,3273088,1906,222,17.18481183,0.0000000595796361,0.5310621842
71,0,3359618,1794,224,17.63912340,0.0000000575611691,0.5188756155
72,0,3368860,1831,220,17.68764701,0.0000000589099394,0.5270534736
73,0,3382492,1840,244,17.75921959,0.0000000594390513,0.5302234909
74,0,3155536,1835,222,16.56762433,0.0000000553001712,0.5048483022
75,0,3368722,1823,230,17.68692246,0.0000000586501476,0.5254891875
76,0,3384160,1866,235,17.76797715,0.0000000603086762,0.5353874978
77,0,3168896,1766,205,16.63776882,0.0000000534460919,0.4930408675
78,0,3366914,1885,238,17.67742986,0.0000000606122836,0.5371769787
79,0,3236316,1815,222,16.99174647,0.0000000560976693,0.5098420916
80,0,3381220,1893,242,17.75254116,0.0000000611281583,0.5402017862
81,0,3125508,1842,261,16.40996724,0.0000000549828831,0.5028473824
82,0,3402876,1788,207,17.86624244,0.0000000581073282,0.5222039847
83,0,3358930,1814,215,17.63551117,0.0000000581909576,0.5227115976
84,0,3015916,1854,219,15.83457241,0.0000000534006126,0.4927477287
85,0,3022980,1838,208,15.87166079,0.0000000530637636,0.4905712674
86,0,3148648,1915,283,16.53146001,0.0000000575851044,0.5190219648
87,0,3395402,1895,236,17.82700143,0.0000000614494051,0.5420754052
88,0,3028870,1832,230,15.90258527,0.0000000529935936,0.4901167091
89,0,3288120,1872,219,17.26373488,0.0000000587855751,0.5263052825
90,0,3243200,1773,219,17.02788978,0.0000000549161061,0.5024252364
91,0,3074570,1795,227,16.14252562,0.0000000527067341,0.4882542202
92,0,3267424,1863,264,17.15507392,0.0000000581347244,0.5223703334
93,0,3157312,1782,246,16.57694892,0.0000000537331707,0.4948873431
94,0,3042520,1859,207,15.97425235,0.0000000540169551,0.4967060192
95,0,3351212,1705,227,17.59498908,0.0000000545686933,0.5002231976
96,1,3043968,1780,221,15.98185484,0.0000000517460678,0.4819672331
97,1,3368960,1813,178,17.68817204,0.0000000583325453,0.5235697752
98,1,3346996,1796,206,17.57285366,0.0000000574088429,0.5179431903
99,1,3138096,1910,235,16.47605847,0.0000000572422717,0.5169214991
100,1,3335060,1780,220,17.51018565,0.0000000566944990,0.5135463544
101,1,3267456,1864,223,17.15524194,0.0000000581664989,0.5225631945
102,1,3358944,1743,224,17.63558468,0.0000000559135953,0.5086939427
103,1,3334140,1777,222,17.50535534,0.0000000565833333,0.5128585248
104,1,3181108,1851,254,16.70188592,0.0000000562344045,0.5106932310
105,1,3395600,1796,228,17.82804099,0.0000000582425157,0.5230242753
106,1,3159296,1864,251,16.58736559,0.0000000562410595,0.5107346188
107,1,3153128,1779,246,16.55498152,0.0000000535716247,0.4938491168
108,1,3118560,1822,238,16.37348790,0.0000000542649922,0.4982902394
109,1,3228004,1891,220,16.94810568,0.0000000582965510,0.5233517564
110,1,3196940,1786,211,16.78500924,0.0000000545297125,0.4999755152
111,1,3258168,1840,185,17.10647681,0.0000000572543601,0.5169957180
112,1,3372576,1831,236,17.70715726,0.0000000589749196,0.5274439327
113,1,3366100,1838,235,17.67315608,0.0000000590867073,0.5281148986
114,1,3116945,1870,247,16.36500861,0.0000000556657435,0.5071437343
115,1,3385283,1774,223,17.77387328,0.0000000573542842,0.5176087838
116,1,3370140,1780,224,17.69436744,0.0000000572908430,0.5172196425
117,1,3169540,1835,224,16.64115003,0.0000000555455887,0.5063904575
118,1,3378452,1775,215,17.73800823,0.0000000572708170,0.5170967398
119,1,3394524,1829,246,17.82239163,0.0000000592938783,0.5293558506
120,1,3157248,1756,251,16.57661290,0.0000000529481117,0.4898218621
121,1,3152384,1877,244,16.55107527,0.0000000565093947,0.5124004969
122,1,3371704,1819,229,17.70257897,0.0000000585732617,0.5250252419
123,1,3380468,1816,217,17.74859291,0.0000000586286564,0.5253595507
124,1,3380594,1762,222,17.74925445,0.0000000568874136,0.5147376942
125,1,3150092,1841,239,16.53904150,0.0000000553852722,0.5053836050
126,1,3404056,1842,214,17.87243784,0.0000000598830056,0.5328669120
127,1,3348940,1778,223,17.58306032,0.0000000568664859,0.5146085970
128,1,3339988,1908,244,17.53605931,0.0000000608612048,0.5386389928
129,1,3357748,1742,228,17.62930528,0.0000000558616189,0.5083692572
130,1,3268832,1691,213,17.16246640,0.0000000527902206,0.4887969725
131,1,3162920,1833,227,16.60639281,0.0000000553691607,0.5052823049
132,1,3327096,1783,262,17.46837198,0.0000000566544390,0.5132985981
133,1,3192960,1813,217,16.76411290,0.0000000552851574,0.5047538019
134,1,3398208,1833,236,17.84173387,0.0000000594880443,0.5305159404
135,1,3278440,1799,219,17.21291163,0.0000000563268768,0.5112680077
136,1,3356000,1843,224,17.62012769,0.0000000590696715,0.5280127087
137,1,3274168,1820,229,17.19048219,0.0000000569101350,0.5148778177
138,1,3323708,1808,232,17.45058384,0.0000000573903082,0.5178296112
139,1,3174339,1799,216,16.66634640,0.0000000545383176,0.5000302019
140,1,3353468,1768,213,17.60683384,0.0000000566231069,0.5131047327
141,1,3250304,1849,238,17.06518817,0.0000000573955420,0.5178616865
142,1,3156632,1790,209,16.57337870,0.0000000539627724,0.4963592875
143,1,3207240,1853,229,16.83908770,0.0000000567576162,0.5139364550
144,1,3242800,1767,218,17.02578965,0.0000000547235146,0.5012057172
145,1,3325840,1742,224,17.46177755,0.0000000553307773,0.5050408873
146,1,3414402,1815,235,17.92675781,0.0000000591845772,0.5287015457
147,1,3264116,1844,214,17.13770581,0.0000000574835749,0.5184008683
148,1,3386832,1827,234,17.78200605,0.0000000590948276,0.5281636006
149,1,3223128,1828,226,16.92250504,0.0000000562692352,0.5109098062
150,1,3123100,1870,227,16.39732443,0.0000000557756660,0.5078318562
151,1,3359042,1796,233,17.63609921,0.0000000576154601,0.5192075076
152,1,3145991,1791,236,16.51750987,0.0000000538109092,0.4953861948
153,1,3376434,1784,236,17.72741305,0.0000000575268221,0.5186655265
154,1,3365512,1863,231,17.67006888,0.0000000598799276,0.5328486360
155,1,3232784,1820,221,16.97320228,0.0000000561908167,0.5104220691
156,1,3271632,1837,236,17.17716734,0.0000000573972218,0.5178719805
157,1,3233120,1760,210,16.97496640,0.0000000543440198,0.4987939429
158,1,3165412,1790,228,16.61947665,0.0000000541128669,0.4973192030
159,1,3161932,1819,237,16.60120548,0.0000000549291012,0.5025074164
160,1,3394860,1805,218,17.82415575,0.0000000585216205,0.5247133742
161,1,3348108,1775,204,17.57869204,0.0000000567564318,0.5139291374
162,1,3142196,1802,209,16.49758485,0.0000000540760955,0.4970842041
163,1,3154920,1783,241,16.56439012,0.0000000537225925,0.4948194245
164,1,3109660,1763,215,16.32675991,0.0000000523579324,0.4859803928
165,1,3179488,1790,201,16.69338038,0.0000000543534968,0.4988543128
166,1,3287936,1775,209,17.26276882,0.0000000557364086,0.5075862124
167,1,3246392,1862,236,17.04464886,0.0000000577295144,0.5199039994
168,1,3030096,1826,215,15.90902218,0.0000000528414139,0.4891294995
169,1,3379504,1844,230,17.74353159,0.0000000595156457,0.5306806194
170,1,3333114,1866,232,17.49996850,0.0000000593989920,0.5299842328
171,1,3242152,1935,241,17.02238743,0.0000000599144545,0.5330536017
172,1,3410424,1808,210,17.90587198,0.0000000588876292,0.5269193399
173,1,3365680,1780,212,17.67095094,0.0000000572150251,0.5167541716
174,1,3420710,1859,215,17.95987693,0.0000000607313472,0.5378768645
175,1,3355328,1792,212,17.61659946,0.0000000574235787,0.5180334702
176,1,3248432,1822,229,17.05535954,0.0000000565248503,0.5124962755
177,1,3365354,1740,220,17.66923933,0.0000000559238769,0.5087581440
178,1,3160770,1849,226,16.59510459,0.0000000558145046,0.5080747579
179,1,3162984,1856,233,16.60672883,0.0000000560650528,0.5096388439
180,1,3190476,1797,208,16.75107107,0.0000000547546273,0.5014029300
181,1,3416242,1798,223,17.93641843,0.0000000586618268,0.5255596223
182,1,3243408,1792,212,17.02898185,0.0000000555081633,0.5061555944
183,1,3247264,1888,248,17.04922715,0.0000000585513423,0.5248928931
184,1,3210866,1804,205,16.85812542,0.0000000553192117,0.5049681211
185,1,3149556,1736,216,16.53622732,0.0000000522175299,0.4850622637
186,1,3065008,1807,229,16.09232191,0.0000000528940758,0.4894713401
187,1,3166728,1864,244,16.62638609,0.0000000563733623,0.5115566907
188,1,3431004,1818,236,18.01392389,0.0000000595706545,0.5310086468
189,1,3376948,1849,232,17.73011173,0.0000000596318870,0.5313735182
190,1,3395056,1791,198,17.82518481,0.0000000580710657,0.5219837118
191,1,3128844,1875,220,16.42748236,0.0000000560276556,0.5094057027
192,2,3201008,1790,225,16.80636761,0.0000000547213822,0.5011921979
193,2,3367208,1745,219,17.67897345,0.0000000561154751,0.5099530115
194,2,3237304,1946,267,16.99693380,0.0000000601649539,0.5345379782
195,2,3426171,1858,229,17.98854902,0.0000000607955809,0.5382540066
196,2,3181528,1814,222,16.70409106,0.0000000551176003,0.5036979374
197,2,3223412,1799,237,16.92399614,0.0000000553814408,0.5053595170
198,2,3340360,1820,203,17.53801243,0.0000000580606550,0.5219204538
199,2,3399681,1815,239,17.84946762,0.0000000589294063,0.5271704820
200,2,3178892,1791,215,16.69025118,0.0000000543736675,0.4989827799
201,2,3402452,1739,240,17.86401630,0.0000000565078596,0.5123909828
202,2,3124256,1837,218,16.40339382,0.0000000548116703,0.5017643036
203,2,3378104,1685,221,17.73618112,0.0000000543613445,0.4989042985
204,2,3092044,1778,213,16.23426999,0.0000000525042779,0.4869356426
205,2,3248384,1750,239,17.05510753,0.0000000542903548,0.4984519495
206,2,3399113,1759,239,17.84648543,0.0000000571016569,0.5160573305
207,2,3402000,1879,238,17.86164315,0.0000000610489723,0.5397387705
208,2,3404536,1776,185,17.87495800,0.0000000577455019,0.5200015492
209,2,3415664,1796,218,17.93338374,0.0000000585866604,0.5251061254
210,2,3200960,1794,231,16.80611559,0.0000000548428422,0.5019616701
211,2,3382176,1794,229,17.75756048,0.0000000579476609,0.5212333394
212,2,3333648,1822,216,17.50277218,0.0000000580076647,0.5215983438
213,2,3425092,1801,252,17.98288390,0.0000000589119262,0.5270654167
214,2,3371344,1786,227,17.70068884,0.0000000575044947,0.5185289084
215,2,3343412,1829,225,17.55403646,0.0000000584010789,0.5239846103
216,2,3379892,1742,225,17.74556872,0.0000000562300205,0.5106659646
217,2,3137056,1955,256,16.47059812,0.0000000585714939,0.5250145698
218,2,3070760,1855,209,16.12252184,0.0000000544010218,0.4991569460
219,2,3105792,1813,212,16.30645161,0.0000000537758693,0.4951614029
220,2,3348018,1737,239,17.57821951,0.0000000555398715,0.5063545868
221,2,3088512,1820,225,16.21572581,0.0000000536831448,0.4945660639
222,2,3271560,1771,219,17.17678931,0.0000000553338284,0.5050600821
223,2,3256416,1794,238,17.09727823,0.0000000557929837,0.5079401779
224,2,3287640,1849,212,17.26121472,0.0000000580548404,0.5218851194
225,2,3174328,1872,245,16.66628864,0.0000000567511822,0.5138967030
226,2,3105152,1845,205,16.30309140,0.0000000547137527,0.5011438236
227,2,3395904,1819,204,17.82963710,0.0000000589936642,0.5275565069
228,2,3401272,1905,230,17.85782090,0.0000000618804712,0.5445775372
229,2,3357560,1834,246,17.62831821,0.0000000588085379,0.5264435184
230,2,3402936,1783,225,17.86655746,0.0000000579458573,0.5212223635
231,2,3359534,1852,242,17.63868238,0.0000000594206354,0.5301135148
232,2,3372372,1784,228,17.70608619,0.0000000574576148,0.5182419307
233,2,3389708,1781,260,17.79710601,0.0000000576558629,0.5194543492
234,2,3390064,1748,200,17.79897513,0.0000000565935052,0.5129215034
235,2,3201600,1859,241,16.80947581,0.0000000568412643,0.5144529662
236,2,3152832,1809,234,16.55342742,0.0000000544699109,0.4995952986
237,2,3424032,1858,246,17.97731855,0.0000000607576255,0.5380311922
238,2,3342848,1825,241,17.55107527,0.0000000582635264,0.5231516373
239,2,3281768,1772,207,17.23038474,0.0000000555378242,0.5063417409
240,2,3405342,1801,242,17.87918977,0.0000000585722242,0.5250189784
241,2,3164744,1806,253,16.61596942,0.0000000545850358,0.5003270010
242,2,3001076,1902,209,15.75665743,0.0000000545135889,0.4998730300
243,2,3271348,1733,213,17.17567624,0.0000000541430326,0.4975119036
244,2,3370286,1885,233,17.69513399,0.0000000606729874,0.5375339433
245,2,3155008,1869,212,16.56485215,0.0000000563153820,0.5111965965
246,2,3362648,1844,234,17.65503192,0.0000000592187987,0.5289065021
247,2,3389284,1806,209,17.79487987,0.0000000584578685,0.5243280844
248,2,3060752,1878,258,16.06997648,0.0000000548960376,0.5022982989
249,2,3390112,1728,200,17.79922715,0.0000000559467744,0.5089010938
250,2,3040150,1857,239,15.96180906,0.0000000539168094,0.4960649687
251,2,3028096,1822,207,15.89852151,0.0000000526908592,0.4881509512
252,2,3414084,1914,237,17.92508821,0.0000000624070141,0.5476153240
253,2,3081744,1854,233,16.18019153,0.0000000545661807,0.5002072367
254,2,3090958,1859,248,16.22856813,0.0000000548769242,0.5021773727
255,2,3420904,1752,227,17.96089550,0.0000000572390289,0.5169015873
256,2,3286486,1782,216,17.25515583,0.0000000559315371,0.5088059715
257,2,3168824,1844,248,16.63739079,0.0000000558054101,0.5080178903
258,2,3057104,1822,231,16.05082325,0.0000000531956174,0.4914243166
259,2,3377690,1854,240,17.73400748,0.0000000598062795,0.5324111300
260,2,3241256,1864,229,17.01768313,0.0000000577000926,0.5197244267
261,2,3376440,1724,217,17.72744456,0.0000000555921623,0.5066825741
262,2,3423766,1808,209,17.97592196,0.0000000591180049,0.5283025804
263,2,3169644,1817,251,16.64169607,0.0000000550025320,0.5029715293
264,2,3137088,1790,236,16.47076613,0.0000000536286668,0.4942159596
265,2,3012972,1835,232,15.81911542,0.0000000528017641,0.4888719726
266,2,3277728,1805,237,17.20917339,0.0000000565024638,0.5123575398
267,2,3386510,1761,219,17.78031544,0.0000000569546237,0.5151520631
268,2,3346160,1805,244,17.56846438,0.0000000576821152,0.5196146710
269,2,3286498,1826,236,17.25521883,0.0000000573127720,0.5173541876
270,2,3412060,1761,211,17.91446153,0.0000000573843258,0.5177929463
271,2,3394240,1807,212,17.82090054,0.0000000585757648,0.5250403537
272,2,3345650,1837,229,17.56578671,0.0000000586957871,0.5257643706
273,2,3078504,1811,214,16.16318044,0.0000000532445843,0.4917407514
274,2,3374400,1781,242,17.71673387,0.0000000573954876,0.5178613532
275,2,3041700,1890,243,15.96994708,0.0000000549029209,0.5023418411
276,2,3388176,1786,206,17.78906250,0.0000000577915955,0.5202826842
277,2,3273864,1859,246,17.18888609,0.0000000581242407,0.5223066836
278,2,3379700,1799,224,17.74456065,0.0000000580666249,0.5219567292
279,2,3358312,1836,233,17.63226647,0.0000000588858552,0.5269086722
280,2,3265504,1815,234,17.14499328,0.0000000566036084,0.5129840480
281,2,3378604,1816,220,17.73880628,0.0000000585963284,0.5251644789
282,2,3425088,1903,241,17.98286290,0.0000000622483423,0.5467020374
283,2,3208154,1819,210,16.84388651,0.0000000557320701,0.5075590581
284,2,3105008,1848,230,16.30233535,0.0000000548001767,0.5016915110
285,2,3380538,1803,256,17.74896043,0.0000000582101632,0.5228280953
286,2,3124512,1761,221,16.40473790,0.0000000525483182,0.4872227616
287,2,3369218,1772,223,17.68952663,0.0000000570177530,0.5155409505
```

### 5.3 Methodology Calibration on `sha256-r31` (Contextual Methodology Evidence Only — `0` Direct Credit on `R45`)
## End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`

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
- **Archived Standalone `sha256-r31` Calibration Probe (omitted from this 45-round experiment manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).

### 5.4 Verbatim Trial-0 Observations of All 7 Organizer-Run Pure-Python Experiments (`hashsmash-public-seed-v1`, 2x Byte-Identical, `<= 4.0 s`, Enters No Bound)
1. `experiments/verify_r45_v8_consistency.py` (`0.072 s`, `h11_m1_hit = 165/256`): `{"c45_ok":1,"core22_ok":1,"h11_m1_hit":0,"complete":1,"sched7_ok":7,"f19_32768_ok":1,"br18_2_ok":1,"w20_1024_ok":1,"k6_64_ok":64,"w14_const_ok":1,"w9_c17_ok":1,"min_bdet_chernoff":97.73,"h11_p1_miss":0.00028874,"all_kat_ok":1}`
2. `experiments/verify_r45_v8_fips_s31_witness.py` (`1.051 s`): `{"fips_sched_dw_ok":1,"s22_core_ok":1,"s23_r22_det_ok":1,"s30_only_h_msb":1,"s31_r30_cancel_eq":1,"s45_quiet_tail_eq":1,"r31_cal_wit_ok":1,"rch4_exact_wit_ok":1,"reduced_mask_bits":8,"p2_draws":194,"p2_prefix_hits":46,"backsolve_s9_ok":1,"mask_hit_ok":1,"complete":1}`
3. `experiments/verify_r45_v8_h3_smc_tail.py` (`1.418 s`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r45_eq":2,"smc_f30_45r":1,"smc_pool_b":28.0,"h1_col24":33,"h1_hit16":0,"h1_hit12":8,"h2_w1617_cnt":1044,"h2_f30_cnt":4113,"h2_joint_cnt":123,"h2_exp_prod":131.04,"h2_cp99_rat_lo":0.7712,"complete":1}`
4. `experiments/verify_r45_v8_h4_f15_live.py` (`2.151 s`, pooled `lo8 rho=0.99956` `lcb99=0.97478`, `lo12 rho=1.00858` `lcb99=0.97069` across `69,376` contexts/arm): `{"n_arm":4096,"prod_lo8":815,"q_lo8":830,"rho_lo8":0.98193,"lcb99_lo8":0.88621,"prod_lo12":395,"q_lo12":458,"rho_lo12":0.86245,"lcb99_lo12":0.74139,"rch_exact_ok":1,"n_bridge_fail":0,"complete":1,"f16_card_exact":2503232}`
5. `experiments/verify_r45_v8_binding_path.py` (`0.629 s`, `8,192/8,192` standard-IV binding runs): `{"messages":32,"back_solve_s9_ok":32,"w9_w10_zero_eq_ok":32,"w0_filter2_ok":32,"pin_w16_hit_ok":32,"tail45_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. `experiments/verify_r45_v8_h6_panel.py` (`1.570 s`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.470187,"p_os99_strat":0.454284,"p_eb99_bg1":0.467811,"coh_min_p_os99":0.455386,"anova_F":0.192275,"tost90_b":0.018382,"f30_given_45r":0.125047,"R_mean":17.198488,"live_cores":6,"live_r45_hits":1,"live_biject_err":0,"live_p_mean_e9":1.241763,"complete":1}`
7. `experiments/verify_r45_v8_h8_h10_census.py` (`0.238 s`, `10,208` `w20_base` cosets, `q=2,384`, `pair=38,684`, `ex1=23,664`, `eq18=0`, Phase-2 `65,536` raw `CV_1` -> `acc=53`, `j=1,113,540`, `lo13=0`, `lo16=0`): `{"n_w20":2048,"sum_q":512,"sum_pair":9743,"sum_ex1":5487,"sum_eq18":0,"p2_acc":1,"p2_j":17663,"p2_lo13":0,"p2_lo16":0,"kat_bad":0,"dfs_equiv_ok":1,"trips_bdet":0,"g_b0":48,"g_s1_chk":79,"g_s1_upd":12}`

---

## 6. Participant-Run Compilation, ELF Inspection & Live C99 KAT Receipts
- **Compiler & Flags:** `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r45_p9_cg25_v8.c -o r45_p9_cg25_v8.o` -> exit `0` (`0` warnings), `nm -u` EMPTY (`0` external symbols), `objdump -d` `0` variable shifts.
- **ELF `size -A`:** `.text = 338,041 B`, `.data = 0 B`, `.rodata* = 0 B`, `.eh_frame = 0 B`, `.bss = 138,904 B`, `max_chain_su = 7,568 B <= STACK_BOUND = 16,384 B` -> `PEAK_RAM = 493,329 B <= 1,048,576 B` (`memory_log2_bytes = 20`).
- **Live Compiled C99 Production KAT (`kat_r45_v8_prod.c`, directly `#include "r45_p9_cg25_v8.c"`):** `1. P0_PURE_FIPS PASS: 45/45 derived globals bit-exact (W14=0xcf898b53 W9=0xb09ac4d6 CA=CE=0x0a44edd1 W21=0x97cf146f) | 2. SHA256_CTR_RNG_256 PASS: ctr256_wrap=OK coin_sens=OK | 3. BOOL_PRIMS PASS: lfsr5/inc/64b/sub_top/upd_top/bd_add5 4096/4096 exact! | 3B. BITWAVE_64STATE PASS: 4096/4096 exact (pass=32, mismatch=0)! | 4. TREE_32X8X4_DFS PASS: 2x67,108,864=134,217,728 leaves exact_hits=0 (bf=0) dfs_bad=0! | 5. P1_TREE_CENSUS (4096 outers = 4.19M w20): b1=155.20 b3=176.80 b17=15.67 quad=257.53 pair_hi=133.52 ex1_hi=83.48 eq18=0.01025 | 6. P2_V8_K6_LO13 KAT PASS: 12582912 draws lo13=1519 lo16=220 bad=0! | 7. P2_CONT_CENSUS (4194304 raw CV1): acc=3145 (0.000750 vs 0.000732) mean_j/raw=16.3613 (exact 16.0) | live=363229609984 draws lo13_rat=1.00011 lo16_rat=0.99978 w16=75 | LIVE_R45_V8_C_KAT_PASS`.

---

## 7. Exact Machine-Checkable Ledger Citation Anchors
[LEDGER-CITE:GLOBAL] P0_PURE_FIPS=1 | P0_BANK=g_r_union[4096] (ab=12, 0 pointer-valued banks) | R45_MAX_CORES=1 | P1_WIN_MIDS=4194304 | P1_MID_SUBS=4096 | P1_SUB_OUTERS=1125899906842624 | P1_WIN_OUTERS=19342813113834066795298816 | P1_WIN_W20=19807040628566084398385987584 | P1_SUB_CAP_B1=194000000000000000 | P1_SUB_CAP_B3=222000000000000000 | P1_SUB_CAP_B17=20800000000000000 | P1_SUB_CAP_QUAD=324000000000000000 | P1_SUB_CAP_PAIR_HI=170000000000000000 | P1_SUB_CAP_EX1_HI=106000000000000000 | P1_SUB_CAP_EQ18=18400000000000 | P1_MID_CAP_BW17=1000000000000000 | P1_MID_CAP_EXT17=4000000000000000000 | P1_MID_CAP_R17=100000000000000 | P1_MID_CAP_BW16=4000000000000 | P1_CAP_R16=250000000000000000 | P1_CAP_BW15=10000000000000000 | P1_CAP_R15=6000000000000000000 | P1_CAP_R14=2251799813685248 | P1_CAP_R13=18014398509481985 | P1_OUT_CAP_R17=1024 | P1_OUT_CAP_R16=1024 | P1_OUT_CAP_R15=16 | P1_D_MAX_HOST=4096 | P1_DFS_ITERS_HOST=262144 | R45_SO_BLOCKS=16777216 | R45_RAW_PER_SO=68719476736 | R45_SO_CAP_ACC=50500000 | R45_SO_CAP_J=1105000000000 | R45_SO_CAP_LO13=9200000000000 | R45_SO_CAP_LO16=1250000000000 | R45_SO_CAP_W16=2000000000 | R45_CAP_G1=3 | P1_G_WIN=19319696124459836016324115709 (0x000000003E6CE0C9_7EB57C06D65DFCFD) | R45_G_WIN=2772031561847655747338462790666081238 (0x0215DFB53C21784B_7162D4F14A82D3D6) | N_45=78685 | D_45=70625 | TOP_DISP_G=5009 | memory_log2_bytes=20 (peak=493329 B <= 1048576 B)
[LEDGER-CITE:TARGET_COMP_A5] Target compressions (compress45_reg, Site A5_compress45_wc): at most 2 * 3 = 6 calls/window (R45_CAP_G1 = 3) across R45_G_WIN = 2772031561847655747338462790666081238 windows -> target_compressions.count = 6 * 2772031561847655747338462790666081238 = 16632189371085934484030776743996487428 target compressions billed exclusively at N_45 = 78685 gates/compression (472,110 gates/win; strictly excluded from all p2_* rows).
[LEDGER-CITE:P0_int32_add] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_add count = 1810305183589826228 (unit_cap = 154 g, gates = 278786998272833239112).
[LEDGER-CITE:P0_int32_and] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_and count = 1464555172458360897 (unit_cap = 32 g, gates = 46865765518667548704).
[LEDGER-CITE:P0_int32_equal] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_equal count = 79178007661297935 (unit_cap = 63 g, gates = 4988214482661769905).
[LEDGER-CITE:P0_int32_not_equal] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_not_equal count = 358284480966996678 (unit_cap = 63 g, gates = 22571922300920790714).
[LEDGER-CITE:P0_int32_or] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_or count = 353841588334040661 (unit_cap = 32 g, gates = 11322930826689301152).
[LEDGER-CITE:P0_int32_select] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_select count = 102026968545386688 (unit_cap = 96 g, gates = 9794588980357122048).
[LEDGER-CITE:P0_int32_subtract] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_subtract count = 1110767378292239 (unit_cap = 154 g, gates = 171058176257004806).
[LEDGER-CITE:P0_int32_ucompare] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_ucompare count = 2058787001665300243 (unit_cap = 125 g, gates = 257348375208162530375).
[LEDGER-CITE:P0_int32_xor] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time int32_xor count = 934268734589935974 (unit_cap = 32 g, gates = 29896599506877951168).
[LEDGER-CITE:P0_mem_r32_ab12] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time mem_r32_ab12 (`g_r_union[4096]`) count = 1684952418847436106 (unit_cap = 393120 g, gates = 662388494897304081990720).
[LEDGER-CITE:P0_mem_w32_ab12] Phase-0 pure-FIPS zero-hardcode preprocess_select_path_and_witness_r45 one-time mem_w32_ab12 (`g_r_union[4096]`) count = 726089901431419524 (unit_cap = 401406 g, gates = 291456842973980385450744).
[LEDGER-CITE:PREPROC_PATH_SETUP] Exact gate-by-gate lowering of preprocessing_path_witness_generation (count = 1; exhibited preprocess_select_path_and_witness_r45() pure-FIPS zero-hardcode constructive generator using single fixed union bank g_r_union[4096] (ab=12, 0 pointer-valued bank accesses) with explicit < CONST enforced loop bounds and +1 terminating checks): control_decode (3*4460308390398179496 = 13380925171194538488) + write_enable_mux (3*43037303286355906592 = 129111909859067719776) + 0 internal call-frame gates = 142492835030262258264 gates (entry call-frame billed exclusively in top_level_dispatcher).
[LEDGER-CITE:P1_RNG_int32_add] Phase-1 exhibited 64-round FIPS-180-4 SHA-256 CTR PRNG sha256_ctr_rng_256 (19342813113834066795298816 calls/win) per-window int32_add count = 11605687868300440077179289600 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_RNG_int32_and] Phase-1 exhibited 64-round FIPS-180-4 SHA-256 CTR PRNG sha256_ctr_rng_256 (19342813113834066795298816 calls/win) per-window int32_and count = 3713820117856140824697372672 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_RNG_int32_xor] Phase-1 exhibited 64-round FIPS-180-4 SHA-256 CTR PRNG sha256_ctr_rng_256 (19342813113834066795298816 calls/win) per-window int32_xor count = 13617340432139183023890366464 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_RNG_int64_add] Phase-1 exhibited 64-round FIPS-180-4 SHA-256 CTR PRNG sha256_ctr_rng_256 (19342813113834066795298816 calls/win) per-window int64_add count = 77371252455336267181195264 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_RNG_int64_equal] Phase-1 exhibited 64-round FIPS-180-4 SHA-256 CTR PRNG sha256_ctr_rng_256 (19342813113834066795298816 calls/win) per-window int64_equal count = 58028439341502200385896448 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_RNG_int64_or] Phase-1 exhibited 64-round FIPS-180-4 SHA-256 CTR PRNG sha256_ctr_rng_256 (19342813113834066795298816 calls/win) per-window int64_or count = 77371252455336267181195264 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D non-RNG per-window int32_add count = 8908334381456579598077702432 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D non-RNG per-window int32_and count = 24088944945121263671437729648 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D non-RNG per-window int32_equal count = 9843032706846742969973180480 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_not_equal] Phase-1 Appendix-D non-RNG per-window int32_not_equal count = 56385331741143896023959040 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D non-RNG per-window int32_or count = 3377299760833050250869703696 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D non-RNG per-window int32_select count = 8137948124483973930679697408 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D non-RNG per-window int32_subtract count = 25880788157716924838545096208 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D non-RNG per-window int32_ucompare count = 3455465034979011595490925890 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D non-RNG per-window int32_xor count = 126000506895150322408955413472 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D non-RNG per-window int64_add count = 195655740428816499406407714 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D non-RNG per-window int64_and count = 55753083568591184372695040 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D non-RNG per-window int64_equal count = 17249811653508598169862146 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D non-RNG per-window int64_or count = 25874717480262897254793216 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_select] Phase-1 Appendix-D non-RNG per-window int64_select count = 489766806293124489764929536 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 192 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D non-RNG per-window int64_ucompare count = 158868463148191010636764210 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_mem_r32_ab12] Phase-1 Appendix-D non-RNG per-window mem_r32_ab12 (`g_r_union[4096]`) count = 425680400004294968336 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 393120 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D non-RNG per-window mem_r64_ab6 (`g_ext_reach[64]`, `g_ext_valid[64]`) count = 21666175481799535547777024 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D non-RNG per-window mem_r8_ab6 (`g_ext_stk_su[64]`) count = 21253460261573988032970752 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w32_ab12] Phase-1 Appendix-D non-RNG per-window mem_w32_ab12 (`g_r_union[4096]`) count = 425680400004294968336 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 401406 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D non-RNG per-window mem_w64_ab6 (`g_ext_reach[64]`, `g_ext_valid[64]`) count = 277951066682511591604224 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D non-RNG per-window mem_w8_ab6 (`g_ext_stk_su[64]`) count = 21253460261573988032970752 across P1_G_WIN = 19319696124459836016324115709 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_DIRECT] Exact gate-by-gate lowering of p1_ctrl_wb_frame_direct per window: control_decode (3*766033122358095704481010084237 = 2298099367074287113443030252711) + write_enable_mux (3*6857316889071197147249461117056 = 20571950667213591441748383351168) + call-frame mux (3468421167026545363067734693401) = 26338471201314423918259148297280 g/win across P1_G_WIN = 19319696124459836016324115709 windows.
[LEDGER-CITE:P1_BOOL_TREE_HOIST] Exact gate-by-gate lowering of p1_bool_tree_hoist per window: D1a_outer_hoist (19342813113834066795298816*1600) + D1b_w_low_prep (618970019642690137449562112*4848) + D1b_tree_root4 (4951760157141521099596496896*106) + D1b_b27_lazy (3332894621696004398046511104*447) + D1b_b29_lazy (3813930958848008796093022208*356) + D1b_b17_patch (357341279027217592186044416*275) + D3_eq18_leaf (316110745907104606846976*563) + D3c_extract_setup (4211379798219872600064*63) = 6502612137514260452717881131008 g/win across P1_G_WIN = 19319696124459836016324115709 windows.
[LEDGER-CITE:P1_BOOL_DFS_STEPS] Exact gate-by-gate lowering of p1_bool_dfs_steps per window: D1c_dfs_quad (5566277615616035184372088832*297) + D1c_dfs_pair (90537910600832649323939364864*163) + D1d_dfs_ex1 (56453050143704377210821410816*84) + D1e_dfs_surv_upd (194629705561929193959614054400*12) + D1f_inc_pair_hi (2920577761317182236256108544*41) + D1f_inc_ex1_hi (1821066133667883135832948736*45) = 23690168222817061515583977160704 g/win across P1_G_WIN = 19319696124459836016324115709 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A inline-capped worst-case per-window int32_add count = 827268851291259932867 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 154 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A inline-capped worst-case per-window int32_and count = 426331826517180416000 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 32 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A inline-capped worst-case per-window int32_equal count = 25584331918334230528 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 63 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window int32_not_equal count = 160428243610102661123 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 63 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A inline-capped worst-case per-window int32_or count = 156657356109120536597 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 32 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_select] Phase-2 Appendix-A inline-capped worst-case per-window int32_select count = 8070450532247928832 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 96 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A inline-capped worst-case per-window int32_subtract count = 89256993943608885248 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 154 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window int32_ucompare count = 334358461908967759873 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 125 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A inline-capped worst-case per-window int32_xor count = 648374790981861507096 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 32 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A inline-capped worst-case per-window int64_add count = 2541748224000002 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 314 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_and] Phase-2 Appendix-A inline-capped worst-case per-window int64_and count = 216895848448000000 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 64 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A inline-capped worst-case per-window int64_equal count = 2 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 127 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_or] Phase-2 Appendix-A inline-capped worst-case per-window int64_or count = 759135469568000000 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 64 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_select] Phase-2 Appendix-A inline-capped worst-case per-window int64_select count = 569351602176000000 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 192 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window int64_ucompare count = 3458764513820540930 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 253 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_xor] Phase-2 Appendix-A inline-capped worst-case per-window int64_xor count = 423624704000000000 across R45_G_WIN = 2772031561847655747338462790666081238 windows (unit_cap = 64 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_DIRECT] Exact gate-by-gate lowering of p2_ctrl_wb_frame_direct per window: control_decode (3*1656932285200197500937 = 4970796855600592502811) + write_enable_mux (3*75387204624847626068416 = 226161613874542878205248) + call-frame mux (7415645838822302810211) = 238548056568965773518270 g/win across R45_G_WIN = 2772031561847655747338462790666081238 windows (strictly excludes compress45_reg, charged exclusively in target_compressions).
[LEDGER-CITE:P2_BOOL_J_STEP] Exact gate-by-gate lowering of p2_bool_j_step per window: 18538824779511627776 * (407 + 2176 + 16*9667 + 16*63) = 18538824779511627776 * 158263 = 2934010026079848746713088 g/win across R45_G_WIN = 2772031561847655747338462790666081238 windows.
[LEDGER-CITE:P2_BOOL_HIT_CHECK] Exact gate-by-gate lowering of p2_bool_hit_check per window: 154351513099906842624 * 1221 + 20972645899906842624 * 240 = 193496632510963897073664 g/win across R45_G_WIN = 2772031561847655747338462790666081238 windows.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] Exact gate-by-gate lowering of top_level_dispatcher (count = 1, once per attack): 768 + 288 + 768 + 99 + 162 + 99 + 162 + 198 + 1343 + 1122 = 5009 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r45_p9_cg25_v8.c`, `183,591 bytes`, SHA-256 `e15107fa5520c81de9e90fa119fbf784502a661f1ab66935c35f238f31bd18a4`)
```c
/* r45_p9_cg25_v8.c: freestanding pure-FIPS R=45 v8 attack */
#include <stdint.h>
typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;
#define ALWAYS_INLINE  static __inline__ __attribute__((always_inline))
#define NOINL_ATTR     __attribute__((noinline))
#define LOCAL_NOINLINE static NOINL_ATTR
#define ALIGN32        __attribute__((aligned(32)))
typedef struct { u32 w[8];  } state8_t;
typedef struct { u32 w[16]; } blk16_t;
typedef struct { u32 n, r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15; } root16_t;
typedef struct { u32 n, r0, r1; } root2_t;
typedef struct { u32 found, w10; } f10_res_t;
typedef struct { u8  v; u8  pad[31]; } ALIGN32 w256_u8_t;
typedef struct { u32 v; u32 pad[7];  } ALIGN32 w256_u32_t;
typedef struct { u64 v; u64 pad[3];  } ALIGN32 w256_u64_t;
_Static_assert(sizeof(w256_u8_t)  == 32u, "256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "256-bit word");
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K_0  0x428a2f98u
#define SHA256_K_1  0x71374491u
#define SHA256_K_2  0xb5c0fbcfu
#define SHA256_K_3  0xe9b5dba5u
#define SHA256_K_4  0x3956c25bu
#define SHA256_K_5  0x59f111f1u
#define SHA256_K_6  0x923f82a4u
#define SHA256_K_7  0xab1c5ed5u
#define SHA256_K_8  0xd807aa98u
#define SHA256_K_9  0x12835b01u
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
#define SHA256_K_42 0xc24b8b70u
#define SHA256_K_43 0xc76c51a3u
#define SHA256_K_44 0xd192e819u
#define B31_DK           0x80000000u
#define R45_MAX_CORES       1u
#define P1_WIN_MID_HI       2048u
#define P1_WIN_MID_LO       2048u
#define P1_MID_SUBS         4096u
#define P1_SUB_OUT_A        65536u
#define P1_SUB_OUT_B        65536u
#define P1_SUB_OUT_C        262144u
#define P1_SUB_CAP_B1       194000000000000000ULL
#define P1_SUB_CAP_B3       222000000000000000ULL
#define P1_SUB_CAP_B17      20800000000000000ULL
#define P1_SUB_CAP_QUAD     324000000000000000ULL
#define P1_SUB_CAP_PAIR_HI  170000000000000000ULL
#define P1_SUB_CAP_EX1_HI   106000000000000000ULL
#define P1_SUB_CAP_EQ18     18400000000000ULL
#define P1_MID_CAP_BW17     1000000000000000ULL
#define P1_MID_CAP_EXT17    4000000000000000000ULL
#define P1_MID_CAP_R17      100000000000000ULL
#define P1_MID_CAP_BW16     4000000000000ULL
#define P1_CAP_R16          250000000000000000ULL
#define P1_CAP_BW15         10000000000000000ULL
#define P1_CAP_R15          6000000000000000000ULL
#define P1_CAP_R14          2251799813685248ULL
#define P1_CAP_R13          18014398509481985ULL
#define P1_OUT_CAP_R17      1024u
#define P1_OUT_CAP_R16      1024u
#define P1_OUT_CAP_R15      16u
#define P1_D_MAX_HOST       4096u
#define P1_DFS_ITERS_HOST   262144u
#define R45_SUB_TOP         4096u
#define R45_SUB_OUT         4096u
#define R45_SUB_MID         16u
#define R45_SUB_IN_HI       65536u
#define R45_SUB_IN_LO       65536u
#define R45_SO_CAP_ACC      50500000u
#define R45_SO_CAP_J        1105000000000ULL
#define R45_SO_CAP_LO13     9200000000000ULL
#define R45_SO_CAP_LO16     1250000000000ULL
#define R45_SO_CAP_W16      2000000000u
#define R45_CAP_G1          3u
#define P1_G_WIN_HI         0x000000003e6ce0c9ULL
#define P1_G_WIN_LO         0x7eb57c06d65dfcfdULL
#define R45_G_WIN_HI        0x0215dfb53c21784bULL
#define R45_G_WIN_LO        0x7162d4f14a82d3d6ULL
static u32 g_coin0=0u,g_coin1=0u,g_coin2=0u,g_coin3=0u,g_coin4=0u,g_coin5=0u,g_coin6=0u,g_coin7=0u;
static u32 g_p0_m_e20,g_p0_e1_20,g_p0_m_a20,g_p0_core_xa,g_p0_ring_apm,g_p0_a1_20,g_p0_a2_20;
static u32 g_p0_m_e21,g_p0_e1_21,g_p0_e2_21,g_p0_de19,g_p0_me4_2q,g_p0_ve4_2q;
static u32 g_p0_k6_sup,g_p0_pin_b16,g_p0_cg0m,g_p0_cg2m,g_p0_cg4m,g_p0_u0_clr,g_p0_u2_clr;
static u32 g_p0_dw20,g_p0_img21,g_p0_dw16,g_p0_dw15,g_p0_dw19,g_p0_w20_l;
static u32 g_p0_dw17,g_p0_dw18,g_p0_w18_0,g_p0_w18_1,g_p0_dw13,g_p0_dw14,g_p0_w19_base;
static u32 g_p0_w14_const,g_p0_dw9,g_p0_t10,g_p0_w9_wit,g_p0_ring_ca,g_p0_ring_ce,g_p0_w21_ref;
static u32 g_p0_a21,g_p0_e21,g_p0_kw21L,g_p0_kw21R,g_p0_k20R,g_p0_k19R,g_p0_kw18L0,g_p0_kw18R0,g_p0_kw18L1,g_p0_kw18R1,g_p0_dw17p9;
static u32 g_p0_wlow0,g_p0_wlow1,g_p0_wlow2,g_p0_wlow3,g_p0_wlow4,g_p0_whi0,g_p0_whi1,g_p0_whi2,g_p0_whi3,g_p0_whi4;
static u32 g_p0_b15_0,g_p0_b15_1,g_p0_b15_2,g_p0_b15_3,g_p0_b15_4,g_p0_b15_5,g_p0_b15_6,g_p0_b15_7;
static u32 g_p0_b15_8,g_p0_b15_9,g_p0_b15_10,g_p0_b15_11,g_p0_b15_12,g_p0_b15_13,g_p0_b15_14;
static u32 g_p0_w19_v0,g_p0_w19_v1,g_p0_w19_v2,g_p0_w19_v3,g_p0_w19_v4,g_p0_w19_v5,g_p0_w19_v6,g_p0_w19_v7;
static u32 g_p0_k6_0,g_p0_k6_1,g_p0_k6_2,g_p0_k6_3,g_p0_k6_4,g_p0_k6_5;
static u32 g_p0_k6_m0,g_p0_k6_m1,g_p0_k6_m2,g_p0_k6_m3,g_p0_k6_m4,g_p0_k6_m5;
static u32 g_ncores=0u, g_p1_found_core=0u, g_r45_found=0u, g_win_n_g1=0u;
static u64 g_sub_b1=0ULL, g_sub_b3=0ULL, g_sub_b17=0ULL, g_sub_quad=0ULL, g_sub_pair_hi=0ULL, g_sub_ex1_hi=0ULL, g_sub_eq18=0ULL;
static u64 g_mid_bw17_pass=0ULL, g_mid_ext17_iters=0ULL, g_mid_n_r17=0ULL, g_mid_bw16_pass=0ULL;
static u64 g_win_n_r16=0ULL, g_win_bw15_pass=0ULL, g_win_n_r15=0ULL, g_win_n_r14=0ULL, g_win_n_r13=0ULL;
static w256_u32_t g_r_union[4096];
static w256_u64_t g_ext_reach[64];
static w256_u64_t g_ext_valid[64];
static w256_u8_t  g_ext_stk_su[64];
static u8 g_r45_out_m0[128], g_r45_out_m1[128];
static u32 g_c_A1,g_c_A2,g_c_A3,g_c_A4,g_c_A5,g_c_A6,g_c_A7,g_c_A8;
static u32 g_c_WL_10,g_c_WL_11,g_c_WL_12,g_c_WL_13,g_c_WL_14,g_c_WL_15;
static u32 g_c_W16,g_c_W17,g_c_W18,g_c_W19,g_c_W20_BASE;
static u32 g_c_DW10,g_c_DW11,g_c_DW12,g_c_DW13,g_c_C16;
static u32 g_c_L20_0,g_c_L20_1,g_c_L20_2,g_c_L20_3,g_c_L20_4,g_c_L20_5,g_c_L20_6,g_c_L20_7;
static u32 g_p1_L20_0,g_p1_L20_1,g_p1_L20_2,g_p1_L20_3,g_p1_L20_4,g_p1_L20_5,g_p1_L20_6,g_p1_L20_7;
#define ROR2(x)  (((x)>>2u)|((x)<<30u))
#define ROR6(x)  (((x)>>6u)|((x)<<26u))
#define ROR7(x)  (((x)>>7u)|((x)<<25u))
#define ROR11(x) (((x)>>11u)|((x)<<21u))
#define ROR13(x) (((x)>>13u)|((x)<<19u))
#define ROR17(x) (((x)>>17u)|((x)<<15u))
#define ROR18(x) (((x)>>18u)|((x)<<14u))
#define ROR19(x) (((x)>>19u)|((x)<<13u))
#define ROR22(x) (((x)>>22u)|((x)<<10u))
#define ROR25(x) (((x)>>25u)|((x)<<7u))
ALWAYS_INLINE u32 S0(u32 x) { return ROR2(x) ^ ROR13(x) ^ ROR22(x); }
ALWAYS_INLINE u32 S1(u32 x) { return ROR6(x) ^ ROR11(x) ^ ROR25(x); }
ALWAYS_INLINE u32 s0(u32 x) { return ROR7(x) ^ ROR18(x) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ROR17(x) ^ ROR19(x) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ ((a ^ b) & c); }
ALWAYS_INLINE u32 ds0_add(u32 x, u32 dx) { return s0(x + dx) - s0(x); }
ALWAYS_INLINE u32 ds1_add(u32 x, u32 dx) { return s1(x + dx) - s1(x); }
ALWAYS_INLINE void store_u32_be(u8 *p, u32 v) { p[0]=(u8)(v>>24u);p[1]=(u8)(v>>16u);p[2]=(u8)(v>>8u);p[3]=(u8)v; }
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k) {
u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
u32 t2 = S0(*a) + MAJ(*a, *b, *c);
*h=*g; *g=*f; *f=*e; *e=*d + t1; *d=*c; *c=*b; *b=*a; *a=t1 + t2;
}
ALWAYS_INLINE u32 bool_S0_64(u32 x) { return ((((x>>2u)^(x>>13u)^(x>>22u))&1u)<<0u)|((((x>>3u)^(x>>14u)^(x>>23u))&1u)<<1u)|((((x>>4u)^(x>>15u)^(x>>24u))&1u)<<2u)|((((x>>5u)^(x>>16u)^(x>>25u))&1u)<<3u)|((((x>>6u)^(x>>17u)^(x>>26u))&1u)<<4u)|((((x>>7u)^(x>>18u)^(x>>27u))&1u)<<5u)|((((x>>8u)^(x>>19u)^(x>>28u))&1u)<<6u)|((((x>>9u)^(x>>20u)^(x>>29u))&1u)<<7u)|((((x>>10u)^(x>>21u)^(x>>30u))&1u)<<8u)|((((x>>11u)^(x>>22u)^(x>>31u))&1u)<<9u)|((((x>>12u)^(x>>23u)^(x>>0u))&1u)<<10u)|((((x>>13u)^(x>>24u)^(x>>1u))&1u)<<11u)|((((x>>14u)^(x>>25u)^(x>>2u))&1u)<<12u)|((((x>>15u)^(x>>26u)^(x>>3u))&1u)<<13u)|((((x>>16u)^(x>>27u)^(x>>4u))&1u)<<14u)|((((x>>17u)^(x>>28u)^(x>>5u))&1u)<<15u)|((((x>>18u)^(x>>29u)^(x>>6u))&1u)<<16u)|((((x>>19u)^(x>>30u)^(x>>7u))&1u)<<17u)|((((x>>20u)^(x>>31u)^(x>>8u))&1u)<<18u)|((((x>>21u)^(x>>0u)^(x>>9u))&1u)<<19u)|((((x>>22u)^(x>>1u)^(x>>10u))&1u)<<20u)|((((x>>23u)^(x>>2u)^(x>>11u))&1u)<<21u)|((((x>>24u)^(x>>3u)^(x>>12u))&1u)<<22u)|((((x>>25u)^(x>>4u)^(x>>13u))&1u)<<23u)|((((x>>26u)^(x>>5u)^(x>>14u))&1u)<<24u)|((((x>>27u)^(x>>6u)^(x>>15u))&1u)<<25u)|((((x>>28u)^(x>>7u)^(x>>16u))&1u)<<26u)|((((x>>29u)^(x>>8u)^(x>>17u))&1u)<<27u)|((((x>>30u)^(x>>9u)^(x>>18u))&1u)<<28u)|((((x>>31u)^(x>>10u)^(x>>19u))&1u)<<29u)|((((x>>0u)^(x>>11u)^(x>>20u))&1u)<<30u)|((((x>>1u)^(x>>12u)^(x>>21u))&1u)<<31u); }
ALWAYS_INLINE u32 bool_S1_64(u32 x) { return ((((x>>6u)^(x>>11u)^(x>>25u))&1u)<<0u)|((((x>>7u)^(x>>12u)^(x>>26u))&1u)<<1u)|((((x>>8u)^(x>>13u)^(x>>27u))&1u)<<2u)|((((x>>9u)^(x>>14u)^(x>>28u))&1u)<<3u)|((((x>>10u)^(x>>15u)^(x>>29u))&1u)<<4u)|((((x>>11u)^(x>>16u)^(x>>30u))&1u)<<5u)|((((x>>12u)^(x>>17u)^(x>>31u))&1u)<<6u)|((((x>>13u)^(x>>18u)^(x>>0u))&1u)<<7u)|((((x>>14u)^(x>>19u)^(x>>1u))&1u)<<8u)|((((x>>15u)^(x>>20u)^(x>>2u))&1u)<<9u)|((((x>>16u)^(x>>21u)^(x>>3u))&1u)<<10u)|((((x>>17u)^(x>>22u)^(x>>4u))&1u)<<11u)|((((x>>18u)^(x>>23u)^(x>>5u))&1u)<<12u)|((((x>>19u)^(x>>24u)^(x>>6u))&1u)<<13u)|((((x>>20u)^(x>>25u)^(x>>7u))&1u)<<14u)|((((x>>21u)^(x>>26u)^(x>>8u))&1u)<<15u)|((((x>>22u)^(x>>27u)^(x>>9u))&1u)<<16u)|((((x>>23u)^(x>>28u)^(x>>10u))&1u)<<17u)|((((x>>24u)^(x>>29u)^(x>>11u))&1u)<<18u)|((((x>>25u)^(x>>30u)^(x>>12u))&1u)<<19u)|((((x>>26u)^(x>>31u)^(x>>13u))&1u)<<20u)|((((x>>27u)^(x>>0u)^(x>>14u))&1u)<<21u)|((((x>>28u)^(x>>1u)^(x>>15u))&1u)<<22u)|((((x>>29u)^(x>>2u)^(x>>16u))&1u)<<23u)|((((x>>30u)^(x>>3u)^(x>>17u))&1u)<<24u)|((((x>>31u)^(x>>4u)^(x>>18u))&1u)<<25u)|((((x>>0u)^(x>>5u)^(x>>19u))&1u)<<26u)|((((x>>1u)^(x>>6u)^(x>>20u))&1u)<<27u)|((((x>>2u)^(x>>7u)^(x>>21u))&1u)<<28u)|((((x>>3u)^(x>>8u)^(x>>22u))&1u)<<29u)|((((x>>4u)^(x>>9u)^(x>>23u))&1u)<<30u)|((((x>>5u)^(x>>10u)^(x>>24u))&1u)<<31u); }
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return ((((x>>7u)^(x>>18u)^(x>>3u))&1u)<<0u)|((((x>>8u)^(x>>19u)^(x>>4u))&1u)<<1u)|((((x>>9u)^(x>>20u)^(x>>5u))&1u)<<2u)|((((x>>10u)^(x>>21u)^(x>>6u))&1u)<<3u)|((((x>>11u)^(x>>22u)^(x>>7u))&1u)<<4u)|((((x>>12u)^(x>>23u)^(x>>8u))&1u)<<5u)|((((x>>13u)^(x>>24u)^(x>>9u))&1u)<<6u)|((((x>>14u)^(x>>25u)^(x>>10u))&1u)<<7u)|((((x>>15u)^(x>>26u)^(x>>11u))&1u)<<8u)|((((x>>16u)^(x>>27u)^(x>>12u))&1u)<<9u)|((((x>>17u)^(x>>28u)^(x>>13u))&1u)<<10u)|((((x>>18u)^(x>>29u)^(x>>14u))&1u)<<11u)|((((x>>19u)^(x>>30u)^(x>>15u))&1u)<<12u)|((((x>>20u)^(x>>31u)^(x>>16u))&1u)<<13u)|((((x>>21u)^(x>>0u)^(x>>17u))&1u)<<14u)|((((x>>22u)^(x>>1u)^(x>>18u))&1u)<<15u)|((((x>>23u)^(x>>2u)^(x>>19u))&1u)<<16u)|((((x>>24u)^(x>>3u)^(x>>20u))&1u)<<17u)|((((x>>25u)^(x>>4u)^(x>>21u))&1u)<<18u)|((((x>>26u)^(x>>5u)^(x>>22u))&1u)<<19u)|((((x>>27u)^(x>>6u)^(x>>23u))&1u)<<20u)|((((x>>28u)^(x>>7u)^(x>>24u))&1u)<<21u)|((((x>>29u)^(x>>8u)^(x>>25u))&1u)<<22u)|((((x>>30u)^(x>>9u)^(x>>26u))&1u)<<23u)|((((x>>31u)^(x>>10u)^(x>>27u))&1u)<<24u)|((((x>>0u)^(x>>11u)^(x>>28u))&1u)<<25u)|((((x>>1u)^(x>>12u)^(x>>29u))&1u)<<26u)|((((x>>2u)^(x>>13u)^(x>>30u))&1u)<<27u)|((((x>>3u)^(x>>14u)^(x>>31u))&1u)<<28u)|((((x>>4u)^(x>>15u))&1u)<<29u)|((((x>>5u)^(x>>16u))&1u)<<30u)|((((x>>6u)^(x>>17u))&1u)<<31u); }
ALWAYS_INLINE u32 bool_ne64_0(u64 x) { u32 a=(u32)(x&0xffffffffULL)|(u32)(x>>32u); u32 b=(a&0xffffu)|(a>>16u); u32 c=(b&0xffu)|(b>>8u); u32 d=(c&0xfu)|(c>>4u); u32 e=(d&3u)|(d>>2u); return (e&1u)|((e>>1u)&1u); }
ALWAYS_INLINE u64 bool_blsr64(u64 x) {
u64 c=(x&1ULL)^1ULL,r=0ULL;
u64 b1=(x>>1u)&1ULL;r|=(b1&(b1^c))<<1u;c=c&(b1^1ULL); u64 b2=(x>>2u)&1ULL;r|=(b2&(b2^c))<<2u;c=c&(b2^1ULL); u64 b3=(x>>3u)&1ULL;r|=(b3&(b3^c))<<3u;c=c&(b3^1ULL);
u64 b4=(x>>4u)&1ULL;r|=(b4&(b4^c))<<4u;c=c&(b4^1ULL); u64 b5=(x>>5u)&1ULL;r|=(b5&(b5^c))<<5u;c=c&(b5^1ULL); u64 b6=(x>>6u)&1ULL;r|=(b6&(b6^c))<<6u;c=c&(b6^1ULL);
u64 b7=(x>>7u)&1ULL;r|=(b7&(b7^c))<<7u;c=c&(b7^1ULL); u64 b8=(x>>8u)&1ULL;r|=(b8&(b8^c))<<8u;c=c&(b8^1ULL); u64 b9=(x>>9u)&1ULL;r|=(b9&(b9^c))<<9u;c=c&(b9^1ULL);
u64 b10=(x>>10u)&1ULL;r|=(b10&(b10^c))<<10u;c=c&(b10^1ULL); u64 b11=(x>>11u)&1ULL;r|=(b11&(b11^c))<<11u;c=c&(b11^1ULL); u64 b12=(x>>12u)&1ULL;r|=(b12&(b12^c))<<12u;c=c&(b12^1ULL);
u64 b13=(x>>13u)&1ULL;r|=(b13&(b13^c))<<13u;c=c&(b13^1ULL); u64 b14=(x>>14u)&1ULL;r|=(b14&(b14^c))<<14u;c=c&(b14^1ULL); u64 b15=(x>>15u)&1ULL;r|=(b15&(b15^c))<<15u;c=c&(b15^1ULL);
u64 b16=(x>>16u)&1ULL;r|=(b16&(b16^c))<<16u;c=c&(b16^1ULL); u64 b17=(x>>17u)&1ULL;r|=(b17&(b17^c))<<17u;c=c&(b17^1ULL); u64 b18=(x>>18u)&1ULL;r|=(b18&(b18^c))<<18u;c=c&(b18^1ULL);
u64 b19=(x>>19u)&1ULL;r|=(b19&(b19^c))<<19u;c=c&(b19^1ULL); u64 b20=(x>>20u)&1ULL;r|=(b20&(b20^c))<<20u;c=c&(b20^1ULL); u64 b21=(x>>21u)&1ULL;r|=(b21&(b21^c))<<21u;c=c&(b21^1ULL);
u64 b22=(x>>22u)&1ULL;r|=(b22&(b22^c))<<22u;c=c&(b22^1ULL); u64 b23=(x>>23u)&1ULL;r|=(b23&(b23^c))<<23u;c=c&(b23^1ULL); u64 b24=(x>>24u)&1ULL;r|=(b24&(b24^c))<<24u;c=c&(b24^1ULL);
u64 b25=(x>>25u)&1ULL;r|=(b25&(b25^c))<<25u;c=c&(b25^1ULL); u64 b26=(x>>26u)&1ULL;r|=(b26&(b26^c))<<26u;c=c&(b26^1ULL); u64 b27=(x>>27u)&1ULL;r|=(b27&(b27^c))<<27u;c=c&(b27^1ULL);
u64 b28=(x>>28u)&1ULL;r|=(b28&(b28^c))<<28u;c=c&(b28^1ULL); u64 b29=(x>>29u)&1ULL;r|=(b29&(b29^c))<<29u;c=c&(b29^1ULL); u64 b30=(x>>30u)&1ULL;r|=(b30&(b30^c))<<30u;c=c&(b30^1ULL);
u64 b31=(x>>31u)&1ULL;r|=(b31&(b31^c))<<31u;c=c&(b31^1ULL); u64 b32=(x>>32u)&1ULL;r|=(b32&(b32^c))<<32u;c=c&(b32^1ULL); u64 b33=(x>>33u)&1ULL;r|=(b33&(b33^c))<<33u;c=c&(b33^1ULL);
u64 b34=(x>>34u)&1ULL;r|=(b34&(b34^c))<<34u;c=c&(b34^1ULL); u64 b35=(x>>35u)&1ULL;r|=(b35&(b35^c))<<35u;c=c&(b35^1ULL); u64 b36=(x>>36u)&1ULL;r|=(b36&(b36^c))<<36u;c=c&(b36^1ULL);
u64 b37=(x>>37u)&1ULL;r|=(b37&(b37^c))<<37u;c=c&(b37^1ULL); u64 b38=(x>>38u)&1ULL;r|=(b38&(b38^c))<<38u;c=c&(b38^1ULL); u64 b39=(x>>39u)&1ULL;r|=(b39&(b39^c))<<39u;c=c&(b39^1ULL);
u64 b40=(x>>40u)&1ULL;r|=(b40&(b40^c))<<40u;c=c&(b40^1ULL); u64 b41=(x>>41u)&1ULL;r|=(b41&(b41^c))<<41u;c=c&(b41^1ULL); u64 b42=(x>>42u)&1ULL;r|=(b42&(b42^c))<<42u;c=c&(b42^1ULL);
u64 b43=(x>>43u)&1ULL;r|=(b43&(b43^c))<<43u;c=c&(b43^1ULL); u64 b44=(x>>44u)&1ULL;r|=(b44&(b44^c))<<44u;c=c&(b44^1ULL); u64 b45=(x>>45u)&1ULL;r|=(b45&(b45^c))<<45u;c=c&(b45^1ULL);
u64 b46=(x>>46u)&1ULL;r|=(b46&(b46^c))<<46u;c=c&(b46^1ULL); u64 b47=(x>>47u)&1ULL;r|=(b47&(b47^c))<<47u;c=c&(b47^1ULL); u64 b48=(x>>48u)&1ULL;r|=(b48&(b48^c))<<48u;c=c&(b48^1ULL);
u64 b49=(x>>49u)&1ULL;r|=(b49&(b49^c))<<49u;c=c&(b49^1ULL); u64 b50=(x>>50u)&1ULL;r|=(b50&(b50^c))<<50u;c=c&(b50^1ULL); u64 b51=(x>>51u)&1ULL;r|=(b51&(b51^c))<<51u;c=c&(b51^1ULL);
u64 b52=(x>>52u)&1ULL;r|=(b52&(b52^c))<<52u;c=c&(b52^1ULL); u64 b53=(x>>53u)&1ULL;r|=(b53&(b53^c))<<53u;c=c&(b53^1ULL); u64 b54=(x>>54u)&1ULL;r|=(b54&(b54^c))<<54u;c=c&(b54^1ULL);
u64 b55=(x>>55u)&1ULL;r|=(b55&(b55^c))<<55u;c=c&(b55^1ULL); u64 b56=(x>>56u)&1ULL;r|=(b56&(b56^c))<<56u;c=c&(b56^1ULL); u64 b57=(x>>57u)&1ULL;r|=(b57&(b57^c))<<57u;c=c&(b57^1ULL);
u64 b58=(x>>58u)&1ULL;r|=(b58&(b58^c))<<58u;c=c&(b58^1ULL); u64 b59=(x>>59u)&1ULL;r|=(b59&(b59^c))<<59u;c=c&(b59^1ULL); u64 b60=(x>>60u)&1ULL;r|=(b60&(b60^c))<<60u;c=c&(b60^1ULL);
u64 b61=(x>>61u)&1ULL;r|=(b61&(b61^c))<<61u;c=c&(b61^1ULL); u64 b62=(x>>62u)&1ULL;r|=(b62&(b62^c))<<62u;c=c&(b62^1ULL); u64 b63=(x>>63u)&1ULL;r|=(b63&(b63^c))<<63u;
return r;
}
ALWAYS_INLINE u32 bool_ctz64(u64 x) {
u32 x0=(u32)((x>>0u)&1ULL),x1=(u32)((x>>1u)&1ULL),x2=(u32)((x>>2u)&1ULL),x3=(u32)((x>>3u)&1ULL),x4=(u32)((x>>4u)&1ULL),x5=(u32)((x>>5u)&1ULL),x6=(u32)((x>>6u)&1ULL);
u32 x7=(u32)((x>>7u)&1ULL),x8=(u32)((x>>8u)&1ULL),x9=(u32)((x>>9u)&1ULL),x10=(u32)((x>>10u)&1ULL),x11=(u32)((x>>11u)&1ULL),x12=(u32)((x>>12u)&1ULL),x13=(u32)((x>>13u)&1ULL);
u32 x14=(u32)((x>>14u)&1ULL),x15=(u32)((x>>15u)&1ULL),x16=(u32)((x>>16u)&1ULL),x17=(u32)((x>>17u)&1ULL),x18=(u32)((x>>18u)&1ULL),x19=(u32)((x>>19u)&1ULL),x20=(u32)((x>>20u)&1ULL);
u32 x21=(u32)((x>>21u)&1ULL),x22=(u32)((x>>22u)&1ULL),x23=(u32)((x>>23u)&1ULL),x24=(u32)((x>>24u)&1ULL),x25=(u32)((x>>25u)&1ULL),x26=(u32)((x>>26u)&1ULL),x27=(u32)((x>>27u)&1ULL);
u32 x28=(u32)((x>>28u)&1ULL),x29=(u32)((x>>29u)&1ULL),x30=(u32)((x>>30u)&1ULL),x31=(u32)((x>>31u)&1ULL),x32=(u32)((x>>32u)&1ULL),x33=(u32)((x>>33u)&1ULL),x34=(u32)((x>>34u)&1ULL);
u32 x35=(u32)((x>>35u)&1ULL),x36=(u32)((x>>36u)&1ULL),x37=(u32)((x>>37u)&1ULL),x38=(u32)((x>>38u)&1ULL),x39=(u32)((x>>39u)&1ULL),x40=(u32)((x>>40u)&1ULL),x41=(u32)((x>>41u)&1ULL);
u32 x42=(u32)((x>>42u)&1ULL),x43=(u32)((x>>43u)&1ULL),x44=(u32)((x>>44u)&1ULL),x45=(u32)((x>>45u)&1ULL),x46=(u32)((x>>46u)&1ULL),x47=(u32)((x>>47u)&1ULL),x48=(u32)((x>>48u)&1ULL);
u32 x49=(u32)((x>>49u)&1ULL),x50=(u32)((x>>50u)&1ULL),x51=(u32)((x>>51u)&1ULL),x52=(u32)((x>>52u)&1ULL),x53=(u32)((x>>53u)&1ULL),x54=(u32)((x>>54u)&1ULL),x55=(u32)((x>>55u)&1ULL);
u32 x56=(u32)((x>>56u)&1ULL),x57=(u32)((x>>57u)&1ULL),x58=(u32)((x>>58u)&1ULL),x59=(u32)((x>>59u)&1ULL),x60=(u32)((x>>60u)&1ULL),x61=(u32)((x>>61u)&1ULL),x62=(u32)((x>>62u)&1ULL);
u32 q5_0=x0|x1,q5_1=x2|x3,q5_2=x4|x5,q5_3=x6|x7,q5_4=x8|x9,q5_5=x10|x11,q5_6=x12|x13,q5_7=x14|x15,q5_8=x16|x17,q5_9=x18|x19,q5_10=x20|x21,q5_11=x22|x23,q5_12=x24|x25,q5_13=x26|x27,q5_14=x28|x29,q5_15=x30|x31;
u32 r5_0=q5_0|q5_1,r5_1=q5_2|q5_3,r5_2=q5_4|q5_5,r5_3=q5_6|q5_7,r5_4=q5_8|q5_9,r5_5=q5_10|q5_11,r5_6=q5_12|q5_13,r5_7=q5_14|q5_15;
u32 s5_0=r5_0|r5_1,s5_1=r5_2|r5_3,s5_2=r5_4|r5_5,s5_3=r5_6|r5_7,b5=((s5_0|s5_1)|(s5_2|s5_3))^1u;
u32 w32_0=x0^(b5&(x0^x32)),w32_1=x1^(b5&(x1^x33)),w32_2=x2^(b5&(x2^x34)),w32_3=x3^(b5&(x3^x35));
u32 w32_4=x4^(b5&(x4^x36)),w32_5=x5^(b5&(x5^x37)),w32_6=x6^(b5&(x6^x38)),w32_7=x7^(b5&(x7^x39));
u32 w32_8=x8^(b5&(x8^x40)),w32_9=x9^(b5&(x9^x41)),w32_10=x10^(b5&(x10^x42)),w32_11=x11^(b5&(x11^x43));
u32 w32_12=x12^(b5&(x12^x44)),w32_13=x13^(b5&(x13^x45)),w32_14=x14^(b5&(x14^x46)),w32_15=x15^(b5&(x15^x47));
u32 w32_16=x16^(b5&(x16^x48)),w32_17=x17^(b5&(x17^x49)),w32_18=x18^(b5&(x18^x50)),w32_19=x19^(b5&(x19^x51));
u32 w32_20=x20^(b5&(x20^x52)),w32_21=x21^(b5&(x21^x53)),w32_22=x22^(b5&(x22^x54)),w32_23=x23^(b5&(x23^x55));
u32 w32_24=x24^(b5&(x24^x56)),w32_25=x25^(b5&(x25^x57)),w32_26=x26^(b5&(x26^x58)),w32_27=x27^(b5&(x27^x59));
u32 w32_28=x28^(b5&(x28^x60)),w32_29=x29^(b5&(x29^x61)),w32_30=x30^(b5&(x30^x62));
u32 q4_0=w32_0|w32_1,q4_1=w32_2|w32_3,q4_2=w32_4|w32_5,q4_3=w32_6|w32_7,q4_4=w32_8|w32_9,q4_5=w32_10|w32_11,q4_6=w32_12|w32_13,q4_7=w32_14|w32_15;
u32 r4_0=q4_0|q4_1,r4_1=q4_2|q4_3,r4_2=q4_4|q4_5,r4_3=q4_6|q4_7,b4=((r4_0|r4_1)|(r4_2|r4_3))^1u;
u32 w16_0=w32_0^(b4&(w32_0^w32_16)),w16_1=w32_1^(b4&(w32_1^w32_17)),w16_2=w32_2^(b4&(w32_2^w32_18)),w16_3=w32_3^(b4&(w32_3^w32_19));
u32 w16_4=w32_4^(b4&(w32_4^w32_20)),w16_5=w32_5^(b4&(w32_5^w32_21)),w16_6=w32_6^(b4&(w32_6^w32_22)),w16_7=w32_7^(b4&(w32_7^w32_23));
u32 w16_8=w32_8^(b4&(w32_8^w32_24)),w16_9=w32_9^(b4&(w32_9^w32_25)),w16_10=w32_10^(b4&(w32_10^w32_26)),w16_11=w32_11^(b4&(w32_11^w32_27));
u32 w16_12=w32_12^(b4&(w32_12^w32_28)),w16_13=w32_13^(b4&(w32_13^w32_29)),w16_14=w32_14^(b4&(w32_14^w32_30));
u32 q3_0=w16_0|w16_1,q3_1=w16_2|w16_3,q3_2=w16_4|w16_5,q3_3=w16_6|w16_7,b3=((q3_0|q3_1)|(q3_2|q3_3))^1u;
u32 w8_0=w16_0^(b3&(w16_0^w16_8)),w8_1=w16_1^(b3&(w16_1^w16_9)),w8_2=w16_2^(b3&(w16_2^w16_10)),w8_3=w16_3^(b3&(w16_3^w16_11));
u32 w8_4=w16_4^(b3&(w16_4^w16_12)),w8_5=w16_5^(b3&(w16_5^w16_13)),w8_6=w16_6^(b3&(w16_6^w16_14));
u32 b2=((w8_0|w8_1)|(w8_2|w8_3))^1u;
u32 w4_0=w8_0^(b2&(w8_0^w8_4)),w4_1=w8_1^(b2&(w8_1^w8_5)),w4_2=w8_2^(b2&(w8_2^w8_6));
u32 b1=(w4_0|w4_1)^1u,w2_0=w4_0^(b1&(w4_0^w4_2)),b0=w2_0^1u;
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u);
}
ALWAYS_INLINE u32 bit_u32_const(u32 x, u32 bit) {
u32 b0=(bit&1u)?1u:0u,b1=(bit&2u)?1u:0u,b2=(bit&4u)?1u:0u,b3=(bit&8u)?1u:0u,b4=(bit&16u)?1u:0u;
u32 v=b4?(x>>16u):x; v=b3?(v>>8u):v; v=b2?(v>>4u):v; v=b1?(v>>2u):v; v=b0?(v>>1u):v; return v&1u;
}
ALWAYS_INLINE u32 mask1_u32_const(u32 bit) {
u32 b0=(bit&1u)?1u:0u,b1=(bit&2u)?1u:0u,b2=(bit&4u)?1u:0u,b3=(bit&8u)?1u:0u,b4=(bit&16u)?1u:0u;
u32 m=1u; m=b0?(m<<1u):m; m=b1?(m<<2u):m; m=b2?(m<<4u):m; m=b3?(m<<8u):m; m=b4?(m<<16u):m; return m;
}
ALWAYS_INLINE u64 bit_u64_const(u64 x, u32 bit) {
u32 b0=(bit&1u)?1u:0u,b1=(bit&2u)?1u:0u,b2=(bit&4u)?1u:0u,b3=(bit&8u)?1u:0u,b4=(bit&16u)?1u:0u,b5=(bit&32u)?1u:0u;
u64 v=b5?(x>>32u):x; v=b4?(v>>16u):v; v=b3?(v>>8u):v; v=b2?(v>>4u):v; v=b1?(v>>2u):v; v=b0?(v>>1u):v; return v&1ULL;
}
ALWAYS_INLINE u64 mask1_u64_const(u32 bit) {
u32 b0=(bit&1u)?1u:0u,b1=(bit&2u)?1u:0u,b2=(bit&4u)?1u:0u,b3=(bit&8u)?1u:0u,b4=(bit&16u)?1u:0u,b5=(bit&32u)?1u:0u;
u64 m=1ULL; m=b0?(m<<1u):m; m=b1?(m<<2u):m; m=b2?(m<<4u):m; m=b3?(m<<8u):m; m=b4?(m<<16u):m; m=b5?(m<<32u):m; return m;
}
LOCAL_NOINLINE state8_t compress45_reg(state8_t iv, blk16_t m) {
u32 a=iv.w[0],b=iv.w[1],c=iv.w[2],d=iv.w[3],e=iv.w[4],f=iv.w[5],g=iv.w[6],h=iv.w[7];
u32 w0=m.w[0];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0); u32 w1=m.w[1];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
u32 w2=m.w[2];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2); u32 w3=m.w[3];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
u32 w4=m.w[4];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4); u32 w5=m.w[5];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);
u32 w6=m.w[6];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6); u32 w7=m.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
u32 w8=m.w[8];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8); u32 w9=m.w[9];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);
u32 w10=m.w[10];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10); u32 w11=m.w[11];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
u32 w12=m.w[12];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12); u32 w13=m.w[13];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);
u32 w14=m.w[14];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14); u32 w15=m.w[15];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
u32 w16=s1(w14)+w9+s0(w1)+w0;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w16,SHA256_K_16); u32 w17=s1(w15)+w10+s0(w2)+w1;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w17,SHA256_K_17);
u32 w18=s1(w16)+w11+s0(w3)+w2;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w18,SHA256_K_18); u32 w19=s1(w17)+w12+s0(w4)+w3;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w19,SHA256_K_19);
u32 w20=s1(w18)+w13+s0(w5)+w4;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w20,SHA256_K_20); u32 w21=s1(w19)+w14+s0(w6)+w5;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w21,SHA256_K_21);
u32 w22=s1(w20)+w15+s0(w7)+w6;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w22,SHA256_K_22); u32 w23=s1(w21)+w16+s0(w8)+w7;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w23,SHA256_K_23);
u32 w24=s1(w22)+w17+s0(w9)+w8;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w24,SHA256_K_24); u32 w25=s1(w23)+w18+s0(w10)+w9;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w25,SHA256_K_25);
u32 w26=s1(w24)+w19+s0(w11)+w10;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w26,SHA256_K_26); u32 w27=s1(w25)+w20+s0(w12)+w11;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w27,SHA256_K_27);
u32 w28=s1(w26)+w21+s0(w13)+w12;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w28,SHA256_K_28); u32 w29=s1(w27)+w22+s0(w14)+w13;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w29,SHA256_K_29);
u32 w30=s1(w28)+w23+s0(w15)+w14;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w30,SHA256_K_30); u32 w31=s1(w29)+w24+s0(w16)+w15;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w31,SHA256_K_31);
u32 w32=s1(w30)+w25+s0(w17)+w16;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w32,SHA256_K_32); u32 w33=s1(w31)+w26+s0(w18)+w17;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w33,SHA256_K_33);
u32 w34=s1(w32)+w27+s0(w19)+w18;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w34,SHA256_K_34); u32 w35=s1(w33)+w28+s0(w20)+w19;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w35,SHA256_K_35);
u32 w36=s1(w34)+w29+s0(w21)+w20;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w36,SHA256_K_36); u32 w37=s1(w35)+w30+s0(w22)+w21;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w37,SHA256_K_37);
u32 w38=s1(w36)+w31+s0(w23)+w22;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w38,SHA256_K_38); u32 w39=s1(w37)+w32+s0(w24)+w23;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w39,SHA256_K_39);
u32 w40=s1(w38)+w33+s0(w25)+w24;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w40,SHA256_K_40); u32 w41=s1(w39)+w34+s0(w26)+w25;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w41,SHA256_K_41);
u32 w42=s1(w40)+w35+s0(w27)+w26;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w42,SHA256_K_42); u32 w43=s1(w41)+w36+s0(w28)+w27;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w43,SHA256_K_43);
u32 w44=s1(w42)+w37+s0(w29)+w28;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w44,SHA256_K_44);
state8_t out;
out.w[0]=iv.w[0]+a; out.w[1]=iv.w[1]+b; out.w[2]=iv.w[2]+c; out.w[3]=iv.w[3]+d;
out.w[4]=iv.w[4]+e; out.w[5]=iv.w[5]+f; out.w[6]=iv.w[6]+g; out.w[7]=iv.w[7]+h;
return out;
}
typedef struct { u64 w0, w1, w2, w3; } u256_t;
static u64 g_rng_ctr_0 = 0ULL, g_rng_ctr_1 = 0ULL, g_rng_ctr_2 = 0ULL, g_rng_ctr_3 = 0ULL;
LOCAL_NOINLINE u256_t sha256_ctr_rng_256(void) {
g_rng_ctr_0 = g_rng_ctr_0 + 1ULL;
if (g_rng_ctr_0 == 0ULL) {
g_rng_ctr_1 = g_rng_ctr_1 + 1ULL;
if (g_rng_ctr_1 == 0ULL) {
g_rng_ctr_2 = g_rng_ctr_2 + 1ULL;
if (g_rng_ctr_2 == 0ULL) g_rng_ctr_3 = g_rng_ctr_3 + 1ULL;
}
}
u32 w0=g_coin0,w1=g_coin1,w2=g_coin2,w3=g_coin3,w4=g_coin4,w5=g_coin5,w6=g_coin6,w7=g_coin7;
u32 w8=(u32)g_rng_ctr_0,w9=(u32)(g_rng_ctr_0>>32u),w10=(u32)g_rng_ctr_1,w11=(u32)(g_rng_ctr_1>>32u);
u32 w12=(u32)g_rng_ctr_2,w13=(u32)(g_rng_ctr_2>>32u),w14=(u32)g_rng_ctr_3,w15=(u32)(g_rng_ctr_3>>32u);
u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
#define R64_R(w,kv) sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(w),(kv))
#define R64_X(wi,wa,wb,wc,kv) do{(wi)=s1(wa)+(wb)+s0(wc)+(wi);R64_R((wi),(kv));}while(0)
R64_R(w0,0x428a2f98u); R64_R(w1,0x71374491u); R64_R(w2,0xb5c0fbcfu); R64_R(w3,0xe9b5dba5u);
R64_R(w4,0x3956c25bu); R64_R(w5,0x59f111f1u); R64_R(w6,0x923f82a4u); R64_R(w7,0xab1c5ed5u);
R64_R(w8,0xd807aa98u); R64_R(w9,0x12835b01u); R64_R(w10,0x243185beu); R64_R(w11,0x550c7dc3u);
R64_R(w12,0x72be5d74u); R64_R(w13,0x80deb1feu); R64_R(w14,0x9bdc06a7u); R64_R(w15,0xc19bf174u);
R64_X(w0,w14,w9,w1,0xe49b69c1u); R64_X(w1,w15,w10,w2,0xefbe4786u); R64_X(w2,w0,w11,w3,0x0fc19dc6u); R64_X(w3,w1,w12,w4,0x240ca1ccu);
R64_X(w4,w2,w13,w5,0x2de92c6fu); R64_X(w5,w3,w14,w6,0x4a7484aau); R64_X(w6,w4,w15,w7,0x5cb0a9dcu); R64_X(w7,w5,w0,w8,0x76f988dau);
R64_X(w8,w6,w1,w9,0x983e5152u); R64_X(w9,w7,w2,w10,0xa831c66du); R64_X(w10,w8,w3,w11,0xb00327c8u); R64_X(w11,w9,w4,w12,0xbf597fc7u);
R64_X(w12,w10,w5,w13,0xc6e00bf3u); R64_X(w13,w11,w6,w14,0xd5a79147u); R64_X(w14,w12,w7,w15,0x06ca6351u); R64_X(w15,w13,w8,w0,0x14292967u);
R64_X(w0,w14,w9,w1,0x27b70a85u); R64_X(w1,w15,w10,w2,0x2e1b2138u); R64_X(w2,w0,w11,w3,0x4d2c6dfcu); R64_X(w3,w1,w12,w4,0x53380d13u);
R64_X(w4,w2,w13,w5,0x650a7354u); R64_X(w5,w3,w14,w6,0x766a0abbu); R64_X(w6,w4,w15,w7,0x81c2c92eu); R64_X(w7,w5,w0,w8,0x92722c85u);
R64_X(w8,w6,w1,w9,0xa2bfe8a1u); R64_X(w9,w7,w2,w10,0xa81a664bu); R64_X(w10,w8,w3,w11,0xc24b8b70u); R64_X(w11,w9,w4,w12,0xc76c51a3u);
R64_X(w12,w10,w5,w13,0xd192e819u); R64_X(w13,w11,w6,w14,0xd6990624u); R64_X(w14,w12,w7,w15,0xf40e3585u); R64_X(w15,w13,w8,w0,0x106aa070u);
R64_X(w0,w14,w9,w1,0x19a4c116u); R64_X(w1,w15,w10,w2,0x1e376c08u); R64_X(w2,w0,w11,w3,0x2748774cu); R64_X(w3,w1,w12,w4,0x34b0bcb5u);
R64_X(w4,w2,w13,w5,0x391c0cb3u); R64_X(w5,w3,w14,w6,0x4ed8aa4au); R64_X(w6,w4,w15,w7,0x5b9cca4fu); R64_X(w7,w5,w0,w8,0x682e6ff3u);
R64_X(w8,w6,w1,w9,0x748f82eeu); R64_X(w9,w7,w2,w10,0x78a5636fu); R64_X(w10,w8,w3,w11,0x84c87814u); R64_X(w11,w9,w4,w12,0x8cc70208u);
R64_X(w12,w10,w5,w13,0x90befffau); R64_X(w13,w11,w6,w14,0xa4506cebu); R64_X(w14,w12,w7,w15,0xbef9a3f7u); R64_X(w15,w13,w8,w0,0xc67178f2u);
#undef R64_X
#undef R64_R
u32 o0=SHA256_IV_0+a,o1=SHA256_IV_1+b,o2=SHA256_IV_2+c,o3=SHA256_IV_3+d;
u32 o4=SHA256_IV_4+e,o5=SHA256_IV_5+f,o6=SHA256_IV_6+g,o7=SHA256_IV_7+h;
u256_t out;
out.w0 = (u64)o0 | ((u64)o1 << 32u); out.w1 = (u64)o2 | ((u64)o3 << 32u);
out.w2 = (u64)o4 | ((u64)o5 << 32u); out.w3 = (u64)o6 | ((u64)o7 << 32u);
return out;
}
typedef struct { u32 AR_a,AR_b,AL_a,AL_b,ER_a,ER_b,EL_a,EL_b,aR_c,aL_c,eR_c,eL_c,rhs; } lsbeq_t;
typedef struct { u32 AL13,AR13,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,T1_17_L,T1_17_R,T1_16_L,T1_16_R,T1_15_L,T1_15_R,T1_14_L,T1_14_R,T1_13_L,T1_13_R,CE13_L,CE13_R,w18,w19; } r17_ctx_t;
typedef struct { u32 w17,AL9,AR9,EL13,ER13,T1_12_L,T1_12_R,CE12_L,CE12_R,dW12,y13; } r16_ctx_t;
typedef struct { u32 w16,AL8,EL12,ER12,T1_11_L,T1_11_R,CE11_L,CE11_R,dW11,y12; } r15_ctx_t;
typedef struct { u32 w15,w14,AL7,A6,EL11,ER11,EL10,ER10,T1_10_L,T1_10_R,T1_9_L,CE9_L,CE9_R,dW10,y11; } r13_ctx_t;
typedef struct { u32 w13,A5,EL9,ER9,CE8_L,CE8_R; } r12_ctx_t;
static r17_ctx_t g_r17_ctx; static r16_ctx_t g_r16_ctx; static r15_ctx_t g_r15_ctx;
static r13_ctx_t g_r13_ctx; static r12_ctx_t g_r12_ctx;
static u32 g_p1_AL14,g_p1_AR14,g_p1_AL13,g_p1_AR13,g_p1_EL17,g_p1_ER17;
static u32 g_p1_T1_17_L,g_p1_T1_17_R,g_p1_T1_16_L,g_p1_T1_16_R;
static u32 g_p1_CE16L_o,g_p1_CE16R_o,g_p1_T15sL,g_p1_T15sR,g_p1_c15sL,g_p1_c15sR;
static u32 g_p1_ne18L,g_p1_ne18R,g_p1_ne17L,g_p1_ne17R;
static u32 g_p1_c14sL0,g_p1_c14sR0,g_p1_c14sL1,g_p1_c14sR1,g_p1_bA10sL,g_p1_bA10sR,g_p1_bd_o;
static u32 g_lo_c15L,g_lo_c15R,g_lo_c11L,g_lo_c11R,g_lo_c14L0,g_lo_c14R0,g_lo_c14L1,g_lo_c14R1,g_lo_c14L,g_lo_c14R;
static u32 g_lo_bA10L,g_lo_bA10R,g_lo_axL,g_lo_axR,g_lo_e16L,g_lo_e16R,g_lo_a12L,g_lo_a12R;
static u32 g_bd_lo, g_o_w20_base, g_hi17_valid, g_cur_br18, g_b5_w19, g_b5_cs;
static u32 g_h_c15L,g_h_c15R,g_h_c11L,g_h_c11R,g_h_c14L0,g_h_c14R0,g_h_c14L1,g_h_c14R1,g_h_c14L,g_h_c14R;
static u32 g_h_bA10L,g_h_bA10R,g_h_axL,g_h_axR,g_h_e16L,g_h_e16R,g_h_a12L,g_h_a12R,g_h_bd;
static u32 g_out_b1=0u, g_out_b3=0u, g_out_b17=0u, g_out_quad=0u;
static u32 g_out_pair_lo=0u, g_out_pair_hi=0u, g_out_ex1_lo=0u, g_out_ex1_hi=0u, g_out_eq18=0u;
#define SUB1_B(A,B,BI,D,BO) do{u32 _a=(A),_b=(B),_bi=(BI),_t=_a^_bi;(D)=_t^_b;(BO)=_bi^(((_t^1u)&(_b^_bi)));}while(0)
#define FA_B(A,B,C,S,CO)    do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
ALWAYS_INLINE u32 bool_inc9(u32 x) {
u32 b0=(x&1u)^1u,c=x&1u,r=b0;
u32 x1=(x>>1u)&1u;r|=((x1^c)<<1u);c=c&x1; u32 x2=(x>>2u)&1u;r|=((x2^c)<<2u);c=c&x2; u32 x3=(x>>3u)&1u;r|=((x3^c)<<3u);c=c&x3;
u32 x4=(x>>4u)&1u;r|=((x4^c)<<4u);c=c&x4; u32 x5=(x>>5u)&1u;r|=((x5^c)<<5u);c=c&x5; u32 x6=(x>>6u)&1u;r|=((x6^c)<<6u);c=c&x6;
u32 x7=(x>>7u)&1u;r|=((x7^c)<<7u);c=c&x7;
r|=((((x>>8u)&1u)^c)<<8u);return r;}
ALWAYS_INLINE u32 bool_inc10(u32 x) {
u32 b0=(x&1u)^1u,c=x&1u,r=b0;
u32 x1=(x>>1u)&1u;r|=((x1^c)<<1u);c=c&x1; u32 x2=(x>>2u)&1u;r|=((x2^c)<<2u);c=c&x2; u32 x3=(x>>3u)&1u;r|=((x3^c)<<3u);c=c&x3;
u32 x4=(x>>4u)&1u;r|=((x4^c)<<4u);c=c&x4; u32 x5=(x>>5u)&1u;r|=((x5^c)<<5u);c=c&x5; u32 x6=(x>>6u)&1u;r|=((x6^c)<<6u);c=c&x6;
u32 x7=(x>>7u)&1u;r|=((x7^c)<<7u);c=c&x7; u32 x8=(x>>8u)&1u;r|=((x8^c)<<8u);c=c&x8;
r|=((((x>>9u)&1u)^c)<<9u);return r;}
ALWAYS_INLINE u32 bool_inc11(u32 x) {
u32 b0=(x&1u)^1u,c=x&1u,r=b0;
u32 x1=(x>>1u)&1u;r|=((x1^c)<<1u);c=c&x1; u32 x2=(x>>2u)&1u;r|=((x2^c)<<2u);c=c&x2; u32 x3=(x>>3u)&1u;r|=((x3^c)<<3u);c=c&x3;
u32 x4=(x>>4u)&1u;r|=((x4^c)<<4u);c=c&x4; u32 x5=(x>>5u)&1u;r|=((x5^c)<<5u);c=c&x5; u32 x6=(x>>6u)&1u;r|=((x6^c)<<6u);c=c&x6;
u32 x7=(x>>7u)&1u;r|=((x7^c)<<7u);c=c&x7; u32 x8=(x>>8u)&1u;r|=((x8^c)<<8u);c=c&x8; u32 x9=(x>>9u)&1u;r|=((x9^c)<<9u);c=c&x9;
r|=((((x>>10u)&1u)^c)<<10u);return r;}
ALWAYS_INLINE u32 bool_inc12(u32 x) {
u32 b0=(x&1u)^1u,c=x&1u,r=b0;
u32 x1=(x>>1u)&1u;r|=((x1^c)<<1u);c=c&x1; u32 x2=(x>>2u)&1u;r|=((x2^c)<<2u);c=c&x2; u32 x3=(x>>3u)&1u;r|=((x3^c)<<3u);c=c&x3;
u32 x4=(x>>4u)&1u;r|=((x4^c)<<4u);c=c&x4; u32 x5=(x>>5u)&1u;r|=((x5^c)<<5u);c=c&x5; u32 x6=(x>>6u)&1u;r|=((x6^c)<<6u);c=c&x6;
u32 x7=(x>>7u)&1u;r|=((x7^c)<<7u);c=c&x7; u32 x8=(x>>8u)&1u;r|=((x8^c)<<8u);c=c&x8; u32 x9=(x>>9u)&1u;r|=((x9^c)<<9u);c=c&x9;
u32 x10=(x>>10u)&1u;r|=((x10^c)<<10u);c=c&x10;
r|=((((x>>11u)&1u)^c)<<11u);return r;}
ALWAYS_INLINE u32 bool_inc22(u32 x) {
u32 b0=(x&1u)^1u,c=x&1u,r=b0;
u32 x1=(x>>1u)&1u;r|=((x1^c)<<1u);c=c&x1; u32 x2=(x>>2u)&1u;r|=((x2^c)<<2u);c=c&x2; u32 x3=(x>>3u)&1u;r|=((x3^c)<<3u);c=c&x3;
u32 x4=(x>>4u)&1u;r|=((x4^c)<<4u);c=c&x4; u32 x5=(x>>5u)&1u;r|=((x5^c)<<5u);c=c&x5; u32 x6=(x>>6u)&1u;r|=((x6^c)<<6u);c=c&x6;
u32 x7=(x>>7u)&1u;r|=((x7^c)<<7u);c=c&x7; u32 x8=(x>>8u)&1u;r|=((x8^c)<<8u);c=c&x8; u32 x9=(x>>9u)&1u;r|=((x9^c)<<9u);c=c&x9;
u32 x10=(x>>10u)&1u;r|=((x10^c)<<10u);c=c&x10; u32 x11=(x>>11u)&1u;r|=((x11^c)<<11u);c=c&x11; u32 x12=(x>>12u)&1u;r|=((x12^c)<<12u);c=c&x12;
u32 x13=(x>>13u)&1u;r|=((x13^c)<<13u);c=c&x13; u32 x14=(x>>14u)&1u;r|=((x14^c)<<14u);c=c&x14; u32 x15=(x>>15u)&1u;r|=((x15^c)<<15u);c=c&x15;
u32 x16=(x>>16u)&1u;r|=((x16^c)<<16u);c=c&x16; u32 x17=(x>>17u)&1u;r|=((x17^c)<<17u);c=c&x17; u32 x18=(x>>18u)&1u;r|=((x18^c)<<18u);c=c&x18;
u32 x19=(x>>19u)&1u;r|=((x19^c)<<19u);c=c&x19; u32 x20=(x>>20u)&1u;r|=((x20^c)<<20u);c=c&x20;
r|=((((x>>21u)&1u)^c)<<21u);return r;}
ALWAYS_INLINE u32 bool_inc24(u32 x) {
u32 b0=(x&1u)^1u,c=x&1u,r=b0;
u32 x1=(x>>1u)&1u;r|=((x1^c)<<1u);c=c&x1; u32 x2=(x>>2u)&1u;r|=((x2^c)<<2u);c=c&x2; u32 x3=(x>>3u)&1u;r|=((x3^c)<<3u);c=c&x3;
u32 x4=(x>>4u)&1u;r|=((x4^c)<<4u);c=c&x4; u32 x5=(x>>5u)&1u;r|=((x5^c)<<5u);c=c&x5; u32 x6=(x>>6u)&1u;r|=((x6^c)<<6u);c=c&x6;
u32 x7=(x>>7u)&1u;r|=((x7^c)<<7u);c=c&x7; u32 x8=(x>>8u)&1u;r|=((x8^c)<<8u);c=c&x8; u32 x9=(x>>9u)&1u;r|=((x9^c)<<9u);c=c&x9;
u32 x10=(x>>10u)&1u;r|=((x10^c)<<10u);c=c&x10; u32 x11=(x>>11u)&1u;r|=((x11^c)<<11u);c=c&x11; u32 x12=(x>>12u)&1u;r|=((x12^c)<<12u);c=c&x12;
u32 x13=(x>>13u)&1u;r|=((x13^c)<<13u);c=c&x13; u32 x14=(x>>14u)&1u;r|=((x14^c)<<14u);c=c&x14; u32 x15=(x>>15u)&1u;r|=((x15^c)<<15u);c=c&x15;
u32 x16=(x>>16u)&1u;r|=((x16^c)<<16u);c=c&x16; u32 x17=(x>>17u)&1u;r|=((x17^c)<<17u);c=c&x17; u32 x18=(x>>18u)&1u;r|=((x18^c)<<18u);c=c&x18;
u32 x19=(x>>19u)&1u;r|=((x19^c)<<19u);c=c&x19; u32 x20=(x>>20u)&1u;r|=((x20^c)<<20u);c=c&x20; u32 x21=(x>>21u)&1u;r|=((x21^c)<<21u);c=c&x21;
u32 x22=(x>>22u)&1u;r|=((x22^c)<<22u);c=c&x22;
r|=((((x>>23u)&1u)^c)<<23u);return r;}
ALWAYS_INLINE u32 bool_inc27(u32 x) {
u32 b0=(x&1u)^1u,c=x&1u,r=b0;
u32 x1=(x>>1u)&1u;r|=((x1^c)<<1u);c=c&x1; u32 x2=(x>>2u)&1u;r|=((x2^c)<<2u);c=c&x2; u32 x3=(x>>3u)&1u;r|=((x3^c)<<3u);c=c&x3;
u32 x4=(x>>4u)&1u;r|=((x4^c)<<4u);c=c&x4; u32 x5=(x>>5u)&1u;r|=((x5^c)<<5u);c=c&x5; u32 x6=(x>>6u)&1u;r|=((x6^c)<<6u);c=c&x6;
u32 x7=(x>>7u)&1u;r|=((x7^c)<<7u);c=c&x7; u32 x8=(x>>8u)&1u;r|=((x8^c)<<8u);c=c&x8; u32 x9=(x>>9u)&1u;r|=((x9^c)<<9u);c=c&x9;
u32 x10=(x>>10u)&1u;r|=((x10^c)<<10u);c=c&x10; u32 x11=(x>>11u)&1u;r|=((x11^c)<<11u);c=c&x11; u32 x12=(x>>12u)&1u;r|=((x12^c)<<12u);c=c&x12;
u32 x13=(x>>13u)&1u;r|=((x13^c)<<13u);c=c&x13; u32 x14=(x>>14u)&1u;r|=((x14^c)<<14u);c=c&x14; u32 x15=(x>>15u)&1u;r|=((x15^c)<<15u);c=c&x15;
u32 x16=(x>>16u)&1u;r|=((x16^c)<<16u);c=c&x16; u32 x17=(x>>17u)&1u;r|=((x17^c)<<17u);c=c&x17; u32 x18=(x>>18u)&1u;r|=((x18^c)<<18u);c=c&x18;
u32 x19=(x>>19u)&1u;r|=((x19^c)<<19u);c=c&x19; u32 x20=(x>>20u)&1u;r|=((x20^c)<<20u);c=c&x20; u32 x21=(x>>21u)&1u;r|=((x21^c)<<21u);c=c&x21;
u32 x22=(x>>22u)&1u;r|=((x22^c)<<22u);c=c&x22; u32 x23=(x>>23u)&1u;r|=((x23^c)<<23u);c=c&x23; u32 x24=(x>>24u)&1u;r|=((x24^c)<<24u);c=c&x24;
u32 x25=(x>>25u)&1u;r|=((x25^c)<<25u);c=c&x25;
r|=((((x>>26u)&1u)^c)<<26u);return r;}
ALWAYS_INLINE u32 bool_not1(u32 x) { return (x ^ 1u) & 1u; }
ALWAYS_INLINE u32 bool_lfsr5(u32 s) { u32 fb=((s>>4u)&1u)^((s>>2u)&1u); return ((s<<1u)&31u)|fb; }
ALWAYS_INLINE u32 bool_eq5_1(u32 s) { u32 hi=((s>>1u)|(s>>2u))|((s>>3u)|(s>>4u)); return (s&1u)&((~hi)&1u); }
ALWAYS_INLINE u32 bool_any4(u32 m) { u32 a=(m|(m>>2u)); return (a|(a>>1u))&1u; }
ALWAYS_INLINE u32 bool_any8(u32 m) { u32 a=(m|(m>>4u)), b=(a|(a>>2u)); return (b|(b>>1u))&1u; }
ALWAYS_INLINE u32 bool_S0_lo17(u32 x) { u32 r=0u; r|=((((x>>2u)^(x>>13u)^(x>>22u))&1u)<<0u);r|=((((x>>3u)^(x>>14u)^(x>>23u))&1u)<<1u);r|=((((x>>4u)^(x>>15u)^(x>>24u))&1u)<<2u);r|=((((x>>5u)^(x>>16u)^(x>>25u))&1u)<<3u);r|=((((x>>6u)^(x>>17u)^(x>>26u))&1u)<<4u);r|=((((x>>7u)^(x>>18u)^(x>>27u))&1u)<<5u);r|=((((x>>8u)^(x>>19u)^(x>>28u))&1u)<<6u);r|=((((x>>9u)^(x>>20u)^(x>>29u))&1u)<<7u);r|=((((x>>10u)^(x>>21u)^(x>>30u))&1u)<<8u);r|=((((x>>11u)^(x>>22u)^(x>>31u))&1u)<<9u);r|=((((x>>12u)^(x>>23u)^(x>>0u))&1u)<<10u);r|=((((x>>13u)^(x>>24u)^(x>>1u))&1u)<<11u);r|=((((x>>14u)^(x>>25u)^(x>>2u))&1u)<<12u);r|=((((x>>15u)^(x>>26u)^(x>>3u))&1u)<<13u);r|=((((x>>16u)^(x>>27u)^(x>>4u))&1u)<<14u);r|=((((x>>17u)^(x>>28u)^(x>>5u))&1u)<<15u);r|=((((x>>18u)^(x>>29u)^(x>>6u))&1u)<<16u); return r; }
ALWAYS_INLINE u32 bool_S1_lo17(u32 x) { u32 r=0u; r|=((((x>>6u)^(x>>11u)^(x>>25u))&1u)<<0u);r|=((((x>>7u)^(x>>12u)^(x>>26u))&1u)<<1u);r|=((((x>>8u)^(x>>13u)^(x>>27u))&1u)<<2u);r|=((((x>>9u)^(x>>14u)^(x>>28u))&1u)<<3u);r|=((((x>>10u)^(x>>15u)^(x>>29u))&1u)<<4u);r|=((((x>>11u)^(x>>16u)^(x>>30u))&1u)<<5u);r|=((((x>>12u)^(x>>17u)^(x>>31u))&1u)<<6u);r|=((((x>>13u)^(x>>18u)^(x>>0u))&1u)<<7u);r|=((((x>>14u)^(x>>19u)^(x>>1u))&1u)<<8u);r|=((((x>>15u)^(x>>20u)^(x>>2u))&1u)<<9u);r|=((((x>>16u)^(x>>21u)^(x>>3u))&1u)<<10u);r|=((((x>>17u)^(x>>22u)^(x>>4u))&1u)<<11u);r|=((((x>>18u)^(x>>23u)^(x>>5u))&1u)<<12u);r|=((((x>>19u)^(x>>24u)^(x>>6u))&1u)<<13u);r|=((((x>>20u)^(x>>25u)^(x>>7u))&1u)<<14u);r|=((((x>>21u)^(x>>26u)^(x>>8u))&1u)<<15u);r|=((((x>>22u)^(x>>27u)^(x>>9u))&1u)<<16u); return r; }
ALWAYS_INLINE u32 bool_sub_top15(u32 a, u32 b, u32 old_d, u32 old_b) {
u32 bi = ((a >> 17u) ^ (old_b >> 17u) ^ (old_d >> 17u)) & 1u, d, r = old_d & 0x0001ffffu;
SUB1_B((a>>17u)&1u,(b>>17u)&1u,bi,d,bi); r|=(d<<17u); SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u);
SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u); SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u);
SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u); SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u);
SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u); SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u);
SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top15(u32 a, u32 b, u32 old_d, u32 old_a) {
u32 bi = ((old_a >> 17u) ^ (b >> 17u) ^ (old_d >> 17u)) & 1u, d, r = old_d & 0x0001ffffu;
SUB1_B((a>>17u)&1u,(b>>17u)&1u,bi,d,bi); r|=(d<<17u); SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u);
SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u); SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u);
SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u); SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u);
SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u); SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u);
SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_top14(u32 a, u32 b, u32 old_d, u32 old_b) {
u32 bi = ((a >> 18u) ^ (old_b >> 18u) ^ (old_d >> 18u)) & 1u, d, r = old_d & 0x0003ffffu;
SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u); SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u);
SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u); SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u);
SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u); SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u);
SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u); SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u);
SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u); SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u);
SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u); SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u);
SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top14(u32 a, u32 b, u32 old_d, u32 old_a) {
u32 bi = ((old_a >> 18u) ^ (b >> 18u) ^ (old_d >> 18u)) & 1u, d, r = old_d & 0x0003ffffu;
SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u); SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u);
SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u); SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u);
SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u); SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u);
SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u); SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u);
SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u); SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u);
SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u); SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u);
SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_top7(u32 a, u32 b, u32 old_d, u32 old_b) {
u32 bi = ((a >> 25u) ^ (old_b >> 25u) ^ (old_d >> 25u)) & 1u, d, r = old_d & 0x01ffffffu;
SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top7(u32 a, u32 b, u32 old_d, u32 old_a) {
u32 bi = ((old_a >> 25u) ^ (b >> 25u) ^ (old_d >> 25u)) & 1u, d, r = old_d & 0x01ffffffu;
SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_top5(u32 a, u32 b, u32 old_d, u32 old_b) {
u32 bi = ((a >> 27u) ^ (old_b >> 27u) ^ (old_d >> 27u)) & 1u, d, r = old_d & 0x07ffffffu;
SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top5(u32 a, u32 b, u32 old_d, u32 old_a) {
u32 bi = ((old_a >> 27u) ^ (b >> 27u) ^ (old_d >> 27u)) & 1u, d, r = old_d & 0x07ffffffu;
SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_top3(u32 a, u32 b, u32 old_d, u32 old_b) {
u32 bi = ((a >> 29u) ^ (old_b >> 29u) ^ (old_d >> 29u)) & 1u, d, r = old_d & 0x1fffffffu;
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top3(u32 a, u32 b, u32 old_d, u32 old_a) {
u32 bi = ((old_a >> 29u) ^ (b >> 29u) ^ (old_d >> 29u)) & 1u, d, r = old_d & 0x1fffffffu;
SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u); return r;
}
ALWAYS_INLINE u32 bool_s1_upd_top7(u32 old_s, u32 nw, u32 ow) {
u32 d25=((nw>>25u)^(ow>>25u))&1u; u32 d26=((nw>>26u)^(ow>>26u))&1u; u32 d27=((nw>>27u)^(ow>>27u))&1u; u32 d28=((nw>>28u)^(ow>>28u))&1u; u32 d29=((nw>>29u)^(ow>>29u))&1u; u32 d30=((nw>>30u)^(ow>>30u))&1u; u32 d31=((nw>>31u)^(ow>>31u))&1u;
u32 m = ((d25)<<0u) | ((d26)<<1u) | ((d27)<<2u) | ((d28)<<3u) | ((d29)<<4u) | ((d30)<<5u) | ((d31)<<6u) | ((d25)<<14u) | ((d26)<<15u) | ((d27)<<16u);
return old_s ^ m;
}
ALWAYS_INLINE u32 bool_s0_upd_top7(u32 old_s, u32 nw, u32 ow) {
u32 d25=((nw>>25u)^(ow>>25u))&1u; u32 d26=((nw>>26u)^(ow>>26u))&1u; u32 d27=((nw>>27u)^(ow>>27u))&1u; u32 d28=((nw>>28u)^(ow>>28u))&1u; u32 d29=((nw>>29u)^(ow>>29u))&1u; u32 d30=((nw>>30u)^(ow>>30u))&1u; u32 d31=((nw>>31u)^(ow>>31u))&1u;
u32 m = ((d25)<<3u) | ((d26)<<4u) | ((d27)<<5u) | ((d28)<<6u) | ((d29)<<7u) | ((d30)<<8u) | ((d31)<<9u) | ((d25)<<12u) | ((d26)<<13u) | ((d27)<<14u) | ((d28)<<15u) | ((d29)<<16u);
return old_s ^ m;
}
ALWAYS_INLINE u32 bool_s1_upd_top5(u32 old_s, u32 nw, u32 ow) {
u32 d27=((nw>>27u)^(ow>>27u))&1u; u32 d28=((nw>>28u)^(ow>>28u))&1u; u32 d29=((nw>>29u)^(ow>>29u))&1u; u32 d30=((nw>>30u)^(ow>>30u))&1u; u32 d31=((nw>>31u)^(ow>>31u))&1u;
u32 m = ((d27)<<2u) | ((d28)<<3u) | ((d29)<<4u) | ((d30)<<5u) | ((d31)<<6u) | ((d27)<<16u);
return old_s ^ m;
}
ALWAYS_INLINE u32 bool_s0_upd_top5(u32 old_s, u32 nw, u32 ow) {
u32 d27=((nw>>27u)^(ow>>27u))&1u; u32 d28=((nw>>28u)^(ow>>28u))&1u; u32 d29=((nw>>29u)^(ow>>29u))&1u; u32 d30=((nw>>30u)^(ow>>30u))&1u; u32 d31=((nw>>31u)^(ow>>31u))&1u;
u32 m = ((d27)<<5u) | ((d28)<<6u) | ((d29)<<7u) | ((d30)<<8u) | ((d31)<<9u) | ((d27)<<14u) | ((d28)<<15u) | ((d29)<<16u);
return old_s ^ m;
}
ALWAYS_INLINE u32 bool_s1_upd_top3(u32 old_s, u32 nw, u32 ow) {
u32 d29=((nw>>29u)^(ow>>29u))&1u; u32 d30=((nw>>30u)^(ow>>30u))&1u; u32 d31=((nw>>31u)^(ow>>31u))&1u;
u32 m = ((d29)<<4u) | ((d30)<<5u) | ((d31)<<6u);
return old_s ^ m;
}
ALWAYS_INLINE u32 bool_s0_upd_top3(u32 old_s, u32 nw, u32 ow) {
u32 d29=((nw>>29u)^(ow>>29u))&1u; u32 d30=((nw>>30u)^(ow>>30u))&1u; u32 d31=((nw>>31u)^(ow>>31u))&1u;
u32 m = ((d29)<<7u) | ((d30)<<8u) | ((d31)<<9u) | ((d29)<<16u);
return old_s ^ m;
}
typedef struct { u32 bd, cy2, cy4; } bd17_t;
ALWAYS_INLINE bd17_t bool_bd_add5_0_16(u32 bd_o, u32 s1L, u32 s1R, u32 s0R, u32 s0L) {
u32 ns1R=~s1R, ns0L=~s0L, out=0u, cy2, cy4=0u, s1, c1, s2, c2, s3, c3, oi, r;
FA_B(bd_o&1u, s1L&1u, ns1R&1u, s1, c1); FA_B(s1, s0R&1u, ns0L&1u, s2, c2); out=s2;
{ u32 nc1,nc2,nc3; FA_B((bd_o>>1u)&1u,(s1L>>1u)&1u,(ns1R>>1u)&1u,s1,nc1); FA_B(s1,(s0R>>1u)&1u,(ns0L>>1u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); out|=(((~s3)&1u)<<1u); c1=nc1; c2=nc2; c3=nc3; r=s3; cy2=c1|(c2<<1u)|(c3<<2u)|(r<<3u); }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>2u)&1u,(s1L>>2u)&1u,(ns1R>>2u)&1u,s1,nc1); FA_B(s1,(s0R>>2u)&1u,(ns0L>>2u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<2u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>3u)&1u,(s1L>>3u)&1u,(ns1R>>3u)&1u,s1,nc1); FA_B(s1,(s0R>>3u)&1u,(ns0L>>3u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<3u); c1=nc1; c2=nc2; c3=nc3; r=nr; cy4=c1|(c2<<1u)|(c3<<2u)|(r<<3u); }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>4u)&1u,(s1L>>4u)&1u,(ns1R>>4u)&1u,s1,nc1); FA_B(s1,(s0R>>4u)&1u,(ns0L>>4u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<4u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>5u)&1u,(s1L>>5u)&1u,(ns1R>>5u)&1u,s1,nc1); FA_B(s1,(s0R>>5u)&1u,(ns0L>>5u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<5u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>6u)&1u,(s1L>>6u)&1u,(ns1R>>6u)&1u,s1,nc1); FA_B(s1,(s0R>>6u)&1u,(ns0L>>6u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<6u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>7u)&1u,(s1L>>7u)&1u,(ns1R>>7u)&1u,s1,nc1); FA_B(s1,(s0R>>7u)&1u,(ns0L>>7u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<7u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>8u)&1u,(s1L>>8u)&1u,(ns1R>>8u)&1u,s1,nc1); FA_B(s1,(s0R>>8u)&1u,(ns0L>>8u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<8u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>9u)&1u,(s1L>>9u)&1u,(ns1R>>9u)&1u,s1,nc1); FA_B(s1,(s0R>>9u)&1u,(ns0L>>9u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<9u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>10u)&1u,(s1L>>10u)&1u,(ns1R>>10u)&1u,s1,nc1); FA_B(s1,(s0R>>10u)&1u,(ns0L>>10u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<10u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>11u)&1u,(s1L>>11u)&1u,(ns1R>>11u)&1u,s1,nc1); FA_B(s1,(s0R>>11u)&1u,(ns0L>>11u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<11u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>12u)&1u,(s1L>>12u)&1u,(ns1R>>12u)&1u,s1,nc1); FA_B(s1,(s0R>>12u)&1u,(ns0L>>12u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<12u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>13u)&1u,(s1L>>13u)&1u,(ns1R>>13u)&1u,s1,nc1); FA_B(s1,(s0R>>13u)&1u,(ns0L>>13u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<13u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>14u)&1u,(s1L>>14u)&1u,(ns1R>>14u)&1u,s1,nc1); FA_B(s1,(s0R>>14u)&1u,(ns0L>>14u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<14u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>15u)&1u,(s1L>>15u)&1u,(ns1R>>15u)&1u,s1,nc1); FA_B(s1,(s0R>>15u)&1u,(ns0L>>15u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<15u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
out|=((((bd_o>>16u)^(s1L>>16u)^(ns1R>>16u)^(s0R>>16u)^(ns0L>>16u)^c1^c2^c3^r)&1u)<<16u);
bd17_t res={out,cy2,cy4}; return res;
}
ALWAYS_INLINE bd17_t bool_bd_add5_2_16(u32 bd_o, u32 s1L, u32 s1R, u32 s0R, u32 s0L, u32 cy2, u32 bd_keep) {
u32 ns1R=~s1R, ns0L=~s0L, out=bd_keep&3u, cy4=0u, c1=cy2&1u, c2=(cy2>>1u)&1u, c3=(cy2>>2u)&1u, r=(cy2>>3u)&1u, s1, s2, s3, oi;
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>2u)&1u,(s1L>>2u)&1u,(ns1R>>2u)&1u,s1,nc1); FA_B(s1,(s0R>>2u)&1u,(ns0L>>2u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<2u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>3u)&1u,(s1L>>3u)&1u,(ns1R>>3u)&1u,s1,nc1); FA_B(s1,(s0R>>3u)&1u,(ns0L>>3u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<3u); c1=nc1; c2=nc2; c3=nc3; r=nr; cy4=c1|(c2<<1u)|(c3<<2u)|(r<<3u); }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>4u)&1u,(s1L>>4u)&1u,(ns1R>>4u)&1u,s1,nc1); FA_B(s1,(s0R>>4u)&1u,(ns0L>>4u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<4u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>5u)&1u,(s1L>>5u)&1u,(ns1R>>5u)&1u,s1,nc1); FA_B(s1,(s0R>>5u)&1u,(ns0L>>5u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<5u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>6u)&1u,(s1L>>6u)&1u,(ns1R>>6u)&1u,s1,nc1); FA_B(s1,(s0R>>6u)&1u,(ns0L>>6u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<6u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>7u)&1u,(s1L>>7u)&1u,(ns1R>>7u)&1u,s1,nc1); FA_B(s1,(s0R>>7u)&1u,(ns0L>>7u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<7u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>8u)&1u,(s1L>>8u)&1u,(ns1R>>8u)&1u,s1,nc1); FA_B(s1,(s0R>>8u)&1u,(ns0L>>8u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<8u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>9u)&1u,(s1L>>9u)&1u,(ns1R>>9u)&1u,s1,nc1); FA_B(s1,(s0R>>9u)&1u,(ns0L>>9u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<9u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>10u)&1u,(s1L>>10u)&1u,(ns1R>>10u)&1u,s1,nc1); FA_B(s1,(s0R>>10u)&1u,(ns0L>>10u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<10u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>11u)&1u,(s1L>>11u)&1u,(ns1R>>11u)&1u,s1,nc1); FA_B(s1,(s0R>>11u)&1u,(ns0L>>11u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<11u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>12u)&1u,(s1L>>12u)&1u,(ns1R>>12u)&1u,s1,nc1); FA_B(s1,(s0R>>12u)&1u,(ns0L>>12u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<12u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>13u)&1u,(s1L>>13u)&1u,(ns1R>>13u)&1u,s1,nc1); FA_B(s1,(s0R>>13u)&1u,(ns0L>>13u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<13u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>14u)&1u,(s1L>>14u)&1u,(ns1R>>14u)&1u,s1,nc1); FA_B(s1,(s0R>>14u)&1u,(ns0L>>14u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<14u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>15u)&1u,(s1L>>15u)&1u,(ns1R>>15u)&1u,s1,nc1); FA_B(s1,(s0R>>15u)&1u,(ns0L>>15u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<15u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
out|=((((bd_o>>16u)^(s1L>>16u)^(ns1R>>16u)^(s0R>>16u)^(ns0L>>16u)^c1^c2^c3^r)&1u)<<16u);
bd17_t res={out,0u,cy4}; return res;
}
ALWAYS_INLINE u32 bool_bd_add5_4_16(u32 bd_o, u32 s1L, u32 s1R, u32 s0R, u32 s0L, u32 cy4, u32 bd_keep) {
u32 ns1R=~s1R, ns0L=~s0L, out=bd_keep&15u, c1=cy4&1u, c2=(cy4>>1u)&1u, c3=(cy4>>2u)&1u, r=(cy4>>3u)&1u, s1, s2, s3, oi;
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>4u)&1u,(s1L>>4u)&1u,(ns1R>>4u)&1u,s1,nc1); FA_B(s1,(s0R>>4u)&1u,(ns0L>>4u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<4u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>5u)&1u,(s1L>>5u)&1u,(ns1R>>5u)&1u,s1,nc1); FA_B(s1,(s0R>>5u)&1u,(ns0L>>5u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<5u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>6u)&1u,(s1L>>6u)&1u,(ns1R>>6u)&1u,s1,nc1); FA_B(s1,(s0R>>6u)&1u,(ns0L>>6u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<6u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>7u)&1u,(s1L>>7u)&1u,(ns1R>>7u)&1u,s1,nc1); FA_B(s1,(s0R>>7u)&1u,(ns0L>>7u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<7u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>8u)&1u,(s1L>>8u)&1u,(ns1R>>8u)&1u,s1,nc1); FA_B(s1,(s0R>>8u)&1u,(ns0L>>8u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<8u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>9u)&1u,(s1L>>9u)&1u,(ns1R>>9u)&1u,s1,nc1); FA_B(s1,(s0R>>9u)&1u,(ns0L>>9u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<9u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>10u)&1u,(s1L>>10u)&1u,(ns1R>>10u)&1u,s1,nc1); FA_B(s1,(s0R>>10u)&1u,(ns0L>>10u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<10u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>11u)&1u,(s1L>>11u)&1u,(ns1R>>11u)&1u,s1,nc1); FA_B(s1,(s0R>>11u)&1u,(ns0L>>11u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<11u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>12u)&1u,(s1L>>12u)&1u,(ns1R>>12u)&1u,s1,nc1); FA_B(s1,(s0R>>12u)&1u,(ns0L>>12u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<12u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>13u)&1u,(s1L>>13u)&1u,(ns1R>>13u)&1u,s1,nc1); FA_B(s1,(s0R>>13u)&1u,(ns0L>>13u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<13u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>14u)&1u,(s1L>>14u)&1u,(ns1R>>14u)&1u,s1,nc1); FA_B(s1,(s0R>>14u)&1u,(ns0L>>14u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<14u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
{ u32 nc1,nc2,nc3,nr; FA_B((bd_o>>15u)&1u,(s1L>>15u)&1u,(ns1R>>15u)&1u,s1,nc1); FA_B(s1,(s0R>>15u)&1u,(ns0L>>15u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<15u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
out|=((((bd_o>>16u)^(s1L>>16u)^(ns1R>>16u)^(s0R>>16u)^(ns0L>>16u)^c1^c2^c3^r)&1u)<<16u);
return out;
}
ALWAYS_INLINE u32 bool_slice1_b0(u32 w19, u32 *out_cs) {
u32 u19 = w19 & 1u;
u32 e15L = (g_lo_c15L & 1u) ^ u19, b15L = ((~g_lo_c15L) & 1u) & u19;
u32 e15R = (g_lo_c15R & 1u) ^ u19, b15R = ((~g_lo_c15R) & 1u) & u19;
u32 a11L = (g_lo_c11L & 1u) ^ u19, b11L = ((~g_lo_c11L) & 1u) & u19;
u32 a11R = (g_lo_c11R & 1u) ^ u19, b11R = ((~g_lo_c11R) & 1u) & u19;
u32 mL = (g_p1_ne17L & 1u) & e15L, e14L = (g_lo_c14L0 & 1u) ^ mL, b14L = ((~g_lo_c14L0) & 1u) & mL;
u32 mR = (g_p1_ne17R & 1u) & e15R, e14R = (g_lo_c14R0 & 1u) ^ mR, b14R = ((~g_lo_c14R0) & 1u) & mR;
u32 tL = e14L ^ (g_lo_bA10L & 1u), cAL0 = e14L & (g_lo_bA10L & 1u);
u32 xaL = (g_lo_axL & 1u) & a11L, a10L = tL ^ xaL, cAL1 = tL & xaL;
u32 tR = e14R ^ (g_lo_bA10R & 1u), cAR0 = e14R & (g_lo_bA10R & 1u);
u32 xaR = (g_lo_axR & 1u) & a11R, a10R = tR ^ xaR, cAR1 = tR & xaR;
u32 chL = e14L ^ ((g_lo_e16L & 1u) & (e15L ^ e14L)), chR = e14R ^ ((g_lo_e16R & 1u) & (e15R ^ e14R));
u32 a12L = g_lo_a12L & 1u, a12R = g_lo_a12R & 1u;
u32 mjL = (a12L & a11L) ^ ((a12L ^ a11L) & a10L), mjR = (a12R & a11R) ^ ((a12R ^ a11R) & a10R);
u32 b_s0, b_c0, b_s1, b_c1;
FA_B(mjR, chL, (~mjL) & 1u, b_s0, b_c0); FA_B(b_s0, (~chR) & 1u, g_bd_lo & 1u, b_s1, b_c1);
if (b_s1) return 0u;
u32 sc = b_c0 ^ b_c1, cc2 = b_c0 & b_c1, nc0 = (~sc) & 1u, nc1 = cc2 ^ sc, nc2 = cc2 & sc;
*out_cs = (b15L<<0u)|(b15R<<1u)|(b11L<<2u)|(b11R<<3u)|(b14L<<4u)|(b14R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(nc0<<10u)|(nc1<<11u)|(nc2<<12u);
return 1u;
}
ALWAYS_INLINE u32 bool_b3_pre19(u32 cs, u32 u19) {
u32 b15L=(cs>>0u)&1u,b15R=(cs>>1u)&1u,b11L=(cs>>2u)&1u,b11R=(cs>>3u)&1u,e15L,e15R,a11L,a11R;
SUB1_B((g_lo_c15L>>3u)&1u,u19,b15L,e15L,b15L); SUB1_B((g_lo_c15R>>3u)&1u,u19,b15R,e15R,b15R);
SUB1_B((g_lo_c11L>>3u)&1u,u19,b11L,a11L,b11L); SUB1_B((g_lo_c11R>>3u)&1u,u19,b11R,a11R,b11R);
return (b15L<<0u)|(b15R<<1u)|(b11L<<2u)|(b11R<<3u)|(e15L<<4u)|(e15R<<5u)|(a11L<<6u)|(a11R<<7u);
}
ALWAYS_INLINE u32 bool_b3_post18(u32 cs, u32 pre, u32 c14Lb, u32 c14Rb, u32 *out_cs) {
u32 e15L=(pre>>4u)&1u,e15R=(pre>>5u)&1u,a11L=(pre>>6u)&1u,a11R=(pre>>7u)&1u;
u32 b14L=(cs>>4u)&1u,b14R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u;
u32 c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u,e14L,e14R,tL,a10L,tR,a10R;
SUB1_B(c14Lb,((g_p1_ne17L>>3u)&1u)&e15L,b14L,e14L,b14L);
SUB1_B(c14Rb,((g_p1_ne17R>>3u)&1u)&e15R,b14R,e14R,b14R);
FA_B(e14L,(g_lo_bA10L>>3u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_lo_axL>>3u)&1u)&a11L,cAL1,a10L,cAL1);
FA_B(e14R,(g_lo_bA10R>>3u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_lo_axR>>3u)&1u)&a11R,cAR1,a10R,cAR1);
u32 chL=e14L^(((g_lo_e16L>>3u)&1u)&(e15L^e14L)), chR=e14R^(((g_lo_e16R>>3u)&1u)&(e15R^e14R));
u32 a12L=(g_lo_a12L>>3u)&1u, a12R=(g_lo_a12R>>3u)&1u;
u32 mjL=(a12L&a11L)^((a12L^a11L)&a10L), mjR=(a12R&a11R)^((a12R^a11R)&a10R);
u32 b_s0,b_c0,b_s1,b_c1;
FA_B(mjR,chL,(~mjL)&1u,b_s0,b_c0); FA_B(b_s0,(~chR)&1u,(g_bd_lo>>3u)&1u,b_s1,b_c1);
if ((c0 ^ b_s1) & 1u) return 0u;
u32 sc,cc2; FA_B(b_c0,b_c1,c0,sc,cc2); u32 nc0=c1^sc, h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0;
*out_cs=(pre&15u)|(b14L<<4u)|(b14R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u);
return 1u;
}
ALWAYS_INLINE u32 bool_slice1_step(u32 u19, u32 cs, u32 c15Lb, u32 c15Rb, u32 c11Lb, u32 c11Rb,
u32 c14Lb, u32 c14Rb, u32 ne17Lb, u32 ne17Rb, u32 bA10Lb, u32 bA10Rb,
u32 axLb, u32 axRb, u32 e16Lb, u32 e16Rb, u32 a12Lb, u32 a12Rb, u32 bdb, u32 *out_cs) {
u32 b15L=(cs>>0u)&1u,b15R=(cs>>1u)&1u,b11L=(cs>>2u)&1u,b11R=(cs>>3u)&1u,b14L=(cs>>4u)&1u,b14R=(cs>>5u)&1u;
u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u;
u32 e15L,e15R,a11L,a11R,e14L,e14R,tL,a10L,tR,a10R;
SUB1_B(c15Lb,u19,b15L,e15L,b15L); SUB1_B(c15Rb,u19,b15R,e15R,b15R);
SUB1_B(c11Lb,u19,b11L,a11L,b11L); SUB1_B(c11Rb,u19,b11R,a11R,b11R);
SUB1_B(c14Lb,ne17Lb&e15L,b14L,e14L,b14L); SUB1_B(c14Rb,ne17Rb&e15R,b14R,e14R,b14R);
FA_B(e14L,bA10Lb,cAL0,tL,cAL0); FA_B(tL,axLb&a11L,cAL1,a10L,cAL1);
FA_B(e14R,bA10Rb,cAR0,tR,cAR0); FA_B(tR,axRb&a11R,cAR1,a10R,cAR1);
u32 chL=e14L^(e16Lb&(e15L^e14L)), chR=e14R^(e16Rb&(e15R^e14R));
u32 mjL=(a12Lb&a11L)^((a12Lb^a11L)&a10L), mjR=(a12Rb&a11R)^((a12Rb^a11R)&a10R);
u32 b_s0,b_c0,b_s1,b_c1;
FA_B(mjR,chL,(~mjL)&1u,b_s0,b_c0); FA_B(b_s0,(~chR)&1u,bdb,b_s1,b_c1);
if ((c0 ^ b_s1) & 1u) return 0u;
u32 sc,cc2; FA_B(b_c0,b_c1,c0,sc,cc2); u32 nc0=c1^sc, h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0;
*out_cs=(b15L<<0u)|(b15R<<1u)|(b11L<<2u)|(b11R<<3u)|(b14L<<4u)|(b14R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u);
return 1u;
}
ALWAYS_INLINE u32 sl_lo_1(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>1u)&1u,cs,(g_lo_c15L>>1u)&1u,(g_lo_c15R>>1u)&1u,(g_lo_c11L>>1u)&1u,(g_lo_c11R>>1u)&1u,(g_lo_c14L0>>1u)&1u,(g_lo_c14R0>>1u)&1u,(g_p1_ne17L>>1u)&1u,(g_p1_ne17R>>1u)&1u,(g_lo_bA10L>>1u)&1u,(g_lo_bA10R>>1u)&1u,(g_lo_axL>>1u)&1u,(g_lo_axR>>1u)&1u,(g_lo_e16L>>1u)&1u,(g_lo_e16R>>1u)&1u,(g_lo_a12L>>1u)&1u,(g_lo_a12R>>1u)&1u,(g_bd_lo>>1u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_2(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>2u)&1u,cs,(g_lo_c15L>>2u)&1u,(g_lo_c15R>>2u)&1u,(g_lo_c11L>>2u)&1u,(g_lo_c11R>>2u)&1u,(g_lo_c14L0>>2u)&1u,(g_lo_c14R0>>2u)&1u,(g_p1_ne17L>>2u)&1u,(g_p1_ne17R>>2u)&1u,(g_lo_bA10L>>2u)&1u,(g_lo_bA10R>>2u)&1u,(g_lo_axL>>2u)&1u,(g_lo_axR>>2u)&1u,(g_lo_e16L>>2u)&1u,(g_lo_e16R>>2u)&1u,(g_lo_a12L>>2u)&1u,(g_lo_a12R>>2u)&1u,(g_bd_lo>>2u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_3(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>3u)&1u,cs,(g_lo_c15L>>3u)&1u,(g_lo_c15R>>3u)&1u,(g_lo_c11L>>3u)&1u,(g_lo_c11R>>3u)&1u,(g_lo_c14L>>3u)&1u,(g_lo_c14R>>3u)&1u,(g_p1_ne17L>>3u)&1u,(g_p1_ne17R>>3u)&1u,(g_lo_bA10L>>3u)&1u,(g_lo_bA10R>>3u)&1u,(g_lo_axL>>3u)&1u,(g_lo_axR>>3u)&1u,(g_lo_e16L>>3u)&1u,(g_lo_e16R>>3u)&1u,(g_lo_a12L>>3u)&1u,(g_lo_a12R>>3u)&1u,(g_bd_lo>>3u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_4(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>4u)&1u,cs,(g_lo_c15L>>4u)&1u,(g_lo_c15R>>4u)&1u,(g_lo_c11L>>4u)&1u,(g_lo_c11R>>4u)&1u,(g_lo_c14L>>4u)&1u,(g_lo_c14R>>4u)&1u,(g_p1_ne17L>>4u)&1u,(g_p1_ne17R>>4u)&1u,(g_lo_bA10L>>4u)&1u,(g_lo_bA10R>>4u)&1u,(g_lo_axL>>4u)&1u,(g_lo_axR>>4u)&1u,(g_lo_e16L>>4u)&1u,(g_lo_e16R>>4u)&1u,(g_lo_a12L>>4u)&1u,(g_lo_a12R>>4u)&1u,(g_bd_lo>>4u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_5(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>5u)&1u,cs,(g_lo_c15L>>5u)&1u,(g_lo_c15R>>5u)&1u,(g_lo_c11L>>5u)&1u,(g_lo_c11R>>5u)&1u,(g_lo_c14L>>5u)&1u,(g_lo_c14R>>5u)&1u,(g_p1_ne17L>>5u)&1u,(g_p1_ne17R>>5u)&1u,(g_lo_bA10L>>5u)&1u,(g_lo_bA10R>>5u)&1u,(g_lo_axL>>5u)&1u,(g_lo_axR>>5u)&1u,(g_lo_e16L>>5u)&1u,(g_lo_e16R>>5u)&1u,(g_lo_a12L>>5u)&1u,(g_lo_a12R>>5u)&1u,(g_bd_lo>>5u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_6(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>6u)&1u,cs,(g_lo_c15L>>6u)&1u,(g_lo_c15R>>6u)&1u,(g_lo_c11L>>6u)&1u,(g_lo_c11R>>6u)&1u,(g_lo_c14L>>6u)&1u,(g_lo_c14R>>6u)&1u,(g_p1_ne17L>>6u)&1u,(g_p1_ne17R>>6u)&1u,(g_lo_bA10L>>6u)&1u,(g_lo_bA10R>>6u)&1u,(g_lo_axL>>6u)&1u,(g_lo_axR>>6u)&1u,(g_lo_e16L>>6u)&1u,(g_lo_e16R>>6u)&1u,(g_lo_a12L>>6u)&1u,(g_lo_a12R>>6u)&1u,(g_bd_lo>>6u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_7(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>7u)&1u,cs,(g_lo_c15L>>7u)&1u,(g_lo_c15R>>7u)&1u,(g_lo_c11L>>7u)&1u,(g_lo_c11R>>7u)&1u,(g_lo_c14L>>7u)&1u,(g_lo_c14R>>7u)&1u,(g_p1_ne17L>>7u)&1u,(g_p1_ne17R>>7u)&1u,(g_lo_bA10L>>7u)&1u,(g_lo_bA10R>>7u)&1u,(g_lo_axL>>7u)&1u,(g_lo_axR>>7u)&1u,(g_lo_e16L>>7u)&1u,(g_lo_e16R>>7u)&1u,(g_lo_a12L>>7u)&1u,(g_lo_a12R>>7u)&1u,(g_bd_lo>>7u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_8(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>8u)&1u,cs,(g_lo_c15L>>8u)&1u,(g_lo_c15R>>8u)&1u,(g_lo_c11L>>8u)&1u,(g_lo_c11R>>8u)&1u,(g_lo_c14L>>8u)&1u,(g_lo_c14R>>8u)&1u,(g_p1_ne17L>>8u)&1u,(g_p1_ne17R>>8u)&1u,(g_lo_bA10L>>8u)&1u,(g_lo_bA10R>>8u)&1u,(g_lo_axL>>8u)&1u,(g_lo_axR>>8u)&1u,(g_lo_e16L>>8u)&1u,(g_lo_e16R>>8u)&1u,(g_lo_a12L>>8u)&1u,(g_lo_a12R>>8u)&1u,(g_bd_lo>>8u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_9(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>9u)&1u,cs,(g_lo_c15L>>9u)&1u,(g_lo_c15R>>9u)&1u,(g_lo_c11L>>9u)&1u,(g_lo_c11R>>9u)&1u,(g_lo_c14L>>9u)&1u,(g_lo_c14R>>9u)&1u,(g_p1_ne17L>>9u)&1u,(g_p1_ne17R>>9u)&1u,(g_lo_bA10L>>9u)&1u,(g_lo_bA10R>>9u)&1u,(g_lo_axL>>9u)&1u,(g_lo_axR>>9u)&1u,(g_lo_e16L>>9u)&1u,(g_lo_e16R>>9u)&1u,(g_lo_a12L>>9u)&1u,(g_lo_a12R>>9u)&1u,(g_bd_lo>>9u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_10(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>10u)&1u,cs,(g_lo_c15L>>10u)&1u,(g_lo_c15R>>10u)&1u,(g_lo_c11L>>10u)&1u,(g_lo_c11R>>10u)&1u,(g_lo_c14L>>10u)&1u,(g_lo_c14R>>10u)&1u,(g_p1_ne17L>>10u)&1u,(g_p1_ne17R>>10u)&1u,(g_lo_bA10L>>10u)&1u,(g_lo_bA10R>>10u)&1u,(g_lo_axL>>10u)&1u,(g_lo_axR>>10u)&1u,(g_lo_e16L>>10u)&1u,(g_lo_e16R>>10u)&1u,(g_lo_a12L>>10u)&1u,(g_lo_a12R>>10u)&1u,(g_bd_lo>>10u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_11(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>11u)&1u,cs,(g_lo_c15L>>11u)&1u,(g_lo_c15R>>11u)&1u,(g_lo_c11L>>11u)&1u,(g_lo_c11R>>11u)&1u,(g_lo_c14L>>11u)&1u,(g_lo_c14R>>11u)&1u,(g_p1_ne17L>>11u)&1u,(g_p1_ne17R>>11u)&1u,(g_lo_bA10L>>11u)&1u,(g_lo_bA10R>>11u)&1u,(g_lo_axL>>11u)&1u,(g_lo_axR>>11u)&1u,(g_lo_e16L>>11u)&1u,(g_lo_e16R>>11u)&1u,(g_lo_a12L>>11u)&1u,(g_lo_a12R>>11u)&1u,(g_bd_lo>>11u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_12(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>12u)&1u,cs,(g_lo_c15L>>12u)&1u,(g_lo_c15R>>12u)&1u,(g_lo_c11L>>12u)&1u,(g_lo_c11R>>12u)&1u,(g_lo_c14L>>12u)&1u,(g_lo_c14R>>12u)&1u,(g_p1_ne17L>>12u)&1u,(g_p1_ne17R>>12u)&1u,(g_lo_bA10L>>12u)&1u,(g_lo_bA10R>>12u)&1u,(g_lo_axL>>12u)&1u,(g_lo_axR>>12u)&1u,(g_lo_e16L>>12u)&1u,(g_lo_e16R>>12u)&1u,(g_lo_a12L>>12u)&1u,(g_lo_a12R>>12u)&1u,(g_bd_lo>>12u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_13(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>13u)&1u,cs,(g_lo_c15L>>13u)&1u,(g_lo_c15R>>13u)&1u,(g_lo_c11L>>13u)&1u,(g_lo_c11R>>13u)&1u,(g_lo_c14L>>13u)&1u,(g_lo_c14R>>13u)&1u,(g_p1_ne17L>>13u)&1u,(g_p1_ne17R>>13u)&1u,(g_lo_bA10L>>13u)&1u,(g_lo_bA10R>>13u)&1u,(g_lo_axL>>13u)&1u,(g_lo_axR>>13u)&1u,(g_lo_e16L>>13u)&1u,(g_lo_e16R>>13u)&1u,(g_lo_a12L>>13u)&1u,(g_lo_a12R>>13u)&1u,(g_bd_lo>>13u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_14(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>14u)&1u,cs,(g_lo_c15L>>14u)&1u,(g_lo_c15R>>14u)&1u,(g_lo_c11L>>14u)&1u,(g_lo_c11R>>14u)&1u,(g_lo_c14L>>14u)&1u,(g_lo_c14R>>14u)&1u,(g_p1_ne17L>>14u)&1u,(g_p1_ne17R>>14u)&1u,(g_lo_bA10L>>14u)&1u,(g_lo_bA10R>>14u)&1u,(g_lo_axL>>14u)&1u,(g_lo_axR>>14u)&1u,(g_lo_e16L>>14u)&1u,(g_lo_e16R>>14u)&1u,(g_lo_a12L>>14u)&1u,(g_lo_a12R>>14u)&1u,(g_bd_lo>>14u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_15(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>15u)&1u,cs,(g_lo_c15L>>15u)&1u,(g_lo_c15R>>15u)&1u,(g_lo_c11L>>15u)&1u,(g_lo_c11R>>15u)&1u,(g_lo_c14L>>15u)&1u,(g_lo_c14R>>15u)&1u,(g_p1_ne17L>>15u)&1u,(g_p1_ne17R>>15u)&1u,(g_lo_bA10L>>15u)&1u,(g_lo_bA10R>>15u)&1u,(g_lo_axL>>15u)&1u,(g_lo_axR>>15u)&1u,(g_lo_e16L>>15u)&1u,(g_lo_e16R>>15u)&1u,(g_lo_a12L>>15u)&1u,(g_lo_a12R>>15u)&1u,(g_bd_lo>>15u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_16(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>16u)&1u,cs,(g_lo_c15L>>16u)&1u,(g_lo_c15R>>16u)&1u,(g_lo_c11L>>16u)&1u,(g_lo_c11R>>16u)&1u,(g_lo_c14L>>16u)&1u,(g_lo_c14R>>16u)&1u,(g_p1_ne17L>>16u)&1u,(g_p1_ne17R>>16u)&1u,(g_lo_bA10L>>16u)&1u,(g_lo_bA10R>>16u)&1u,(g_lo_axL>>16u)&1u,(g_lo_axR>>16u)&1u,(g_lo_e16L>>16u)&1u,(g_lo_e16R>>16u)&1u,(g_lo_a12L>>16u)&1u,(g_lo_a12R>>16u)&1u,(g_bd_lo>>16u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_17(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>17u)&1u,cs,(g_h_c15L>>17u)&1u,(g_h_c15R>>17u)&1u,(g_h_c11L>>17u)&1u,(g_h_c11R>>17u)&1u,(g_h_c14L>>17u)&1u,(g_h_c14R>>17u)&1u,(g_p1_ne17L>>17u)&1u,(g_p1_ne17R>>17u)&1u,(g_h_bA10L>>17u)&1u,(g_h_bA10R>>17u)&1u,(g_h_axL>>17u)&1u,(g_h_axR>>17u)&1u,(g_h_e16L>>17u)&1u,(g_h_e16R>>17u)&1u,(g_h_a12L>>17u)&1u,(g_h_a12R>>17u)&1u,(g_h_bd>>17u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_18(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>18u)&1u,cs,(g_h_c15L>>18u)&1u,(g_h_c15R>>18u)&1u,(g_h_c11L>>18u)&1u,(g_h_c11R>>18u)&1u,(g_h_c14L>>18u)&1u,(g_h_c14R>>18u)&1u,(g_p1_ne17L>>18u)&1u,(g_p1_ne17R>>18u)&1u,(g_h_bA10L>>18u)&1u,(g_h_bA10R>>18u)&1u,(g_h_axL>>18u)&1u,(g_h_axR>>18u)&1u,(g_h_e16L>>18u)&1u,(g_h_e16R>>18u)&1u,(g_h_a12L>>18u)&1u,(g_h_a12R>>18u)&1u,(g_h_bd>>18u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_19(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>19u)&1u,cs,(g_h_c15L>>19u)&1u,(g_h_c15R>>19u)&1u,(g_h_c11L>>19u)&1u,(g_h_c11R>>19u)&1u,(g_h_c14L>>19u)&1u,(g_h_c14R>>19u)&1u,(g_p1_ne17L>>19u)&1u,(g_p1_ne17R>>19u)&1u,(g_h_bA10L>>19u)&1u,(g_h_bA10R>>19u)&1u,(g_h_axL>>19u)&1u,(g_h_axR>>19u)&1u,(g_h_e16L>>19u)&1u,(g_h_e16R>>19u)&1u,(g_h_a12L>>19u)&1u,(g_h_a12R>>19u)&1u,(g_h_bd>>19u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_20(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>20u)&1u,cs,(g_h_c15L>>20u)&1u,(g_h_c15R>>20u)&1u,(g_h_c11L>>20u)&1u,(g_h_c11R>>20u)&1u,(g_h_c14L>>20u)&1u,(g_h_c14R>>20u)&1u,(g_p1_ne17L>>20u)&1u,(g_p1_ne17R>>20u)&1u,(g_h_bA10L>>20u)&1u,(g_h_bA10R>>20u)&1u,(g_h_axL>>20u)&1u,(g_h_axR>>20u)&1u,(g_h_e16L>>20u)&1u,(g_h_e16R>>20u)&1u,(g_h_a12L>>20u)&1u,(g_h_a12R>>20u)&1u,(g_h_bd>>20u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_21(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>21u)&1u,cs,(g_h_c15L>>21u)&1u,(g_h_c15R>>21u)&1u,(g_h_c11L>>21u)&1u,(g_h_c11R>>21u)&1u,(g_h_c14L>>21u)&1u,(g_h_c14R>>21u)&1u,(g_p1_ne17L>>21u)&1u,(g_p1_ne17R>>21u)&1u,(g_h_bA10L>>21u)&1u,(g_h_bA10R>>21u)&1u,(g_h_axL>>21u)&1u,(g_h_axR>>21u)&1u,(g_h_e16L>>21u)&1u,(g_h_e16R>>21u)&1u,(g_h_a12L>>21u)&1u,(g_h_a12R>>21u)&1u,(g_h_bd>>21u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_22(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>22u)&1u,cs,(g_h_c15L>>22u)&1u,(g_h_c15R>>22u)&1u,(g_h_c11L>>22u)&1u,(g_h_c11R>>22u)&1u,(g_h_c14L>>22u)&1u,(g_h_c14R>>22u)&1u,(g_p1_ne17L>>22u)&1u,(g_p1_ne17R>>22u)&1u,(g_h_bA10L>>22u)&1u,(g_h_bA10R>>22u)&1u,(g_h_axL>>22u)&1u,(g_h_axR>>22u)&1u,(g_h_e16L>>22u)&1u,(g_h_e16R>>22u)&1u,(g_h_a12L>>22u)&1u,(g_h_a12R>>22u)&1u,(g_h_bd>>22u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_23(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>23u)&1u,cs,(g_h_c15L>>23u)&1u,(g_h_c15R>>23u)&1u,(g_h_c11L>>23u)&1u,(g_h_c11R>>23u)&1u,(g_h_c14L>>23u)&1u,(g_h_c14R>>23u)&1u,(g_p1_ne17L>>23u)&1u,(g_p1_ne17R>>23u)&1u,(g_h_bA10L>>23u)&1u,(g_h_bA10R>>23u)&1u,(g_h_axL>>23u)&1u,(g_h_axR>>23u)&1u,(g_h_e16L>>23u)&1u,(g_h_e16R>>23u)&1u,(g_h_a12L>>23u)&1u,(g_h_a12R>>23u)&1u,(g_h_bd>>23u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_24(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>24u)&1u,cs,(g_h_c15L>>24u)&1u,(g_h_c15R>>24u)&1u,(g_h_c11L>>24u)&1u,(g_h_c11R>>24u)&1u,(g_h_c14L>>24u)&1u,(g_h_c14R>>24u)&1u,(g_p1_ne17L>>24u)&1u,(g_p1_ne17R>>24u)&1u,(g_h_bA10L>>24u)&1u,(g_h_bA10R>>24u)&1u,(g_h_axL>>24u)&1u,(g_h_axR>>24u)&1u,(g_h_e16L>>24u)&1u,(g_h_e16R>>24u)&1u,(g_h_a12L>>24u)&1u,(g_h_a12R>>24u)&1u,(g_h_bd>>24u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_25(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>25u)&1u,cs,(g_h_c15L>>25u)&1u,(g_h_c15R>>25u)&1u,(g_h_c11L>>25u)&1u,(g_h_c11R>>25u)&1u,(g_h_c14L>>25u)&1u,(g_h_c14R>>25u)&1u,(g_p1_ne17L>>25u)&1u,(g_p1_ne17R>>25u)&1u,(g_h_bA10L>>25u)&1u,(g_h_bA10R>>25u)&1u,(g_h_axL>>25u)&1u,(g_h_axR>>25u)&1u,(g_h_e16L>>25u)&1u,(g_h_e16R>>25u)&1u,(g_h_a12L>>25u)&1u,(g_h_a12R>>25u)&1u,(g_h_bd>>25u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_26(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>26u)&1u,cs,(g_h_c15L>>26u)&1u,(g_h_c15R>>26u)&1u,(g_h_c11L>>26u)&1u,(g_h_c11R>>26u)&1u,(g_h_c14L>>26u)&1u,(g_h_c14R>>26u)&1u,(g_p1_ne17L>>26u)&1u,(g_p1_ne17R>>26u)&1u,(g_h_bA10L>>26u)&1u,(g_h_bA10R>>26u)&1u,(g_h_axL>>26u)&1u,(g_h_axR>>26u)&1u,(g_h_e16L>>26u)&1u,(g_h_e16R>>26u)&1u,(g_h_a12L>>26u)&1u,(g_h_a12R>>26u)&1u,(g_h_bd>>26u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_27(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>27u)&1u,cs,(g_h_c15L>>27u)&1u,(g_h_c15R>>27u)&1u,(g_h_c11L>>27u)&1u,(g_h_c11R>>27u)&1u,(g_h_c14L>>27u)&1u,(g_h_c14R>>27u)&1u,(g_p1_ne17L>>27u)&1u,(g_p1_ne17R>>27u)&1u,(g_h_bA10L>>27u)&1u,(g_h_bA10R>>27u)&1u,(g_h_axL>>27u)&1u,(g_h_axR>>27u)&1u,(g_h_e16L>>27u)&1u,(g_h_e16R>>27u)&1u,(g_h_a12L>>27u)&1u,(g_h_a12R>>27u)&1u,(g_h_bd>>27u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_28(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>28u)&1u,cs,(g_h_c15L>>28u)&1u,(g_h_c15R>>28u)&1u,(g_h_c11L>>28u)&1u,(g_h_c11R>>28u)&1u,(g_h_c14L>>28u)&1u,(g_h_c14R>>28u)&1u,(g_p1_ne17L>>28u)&1u,(g_p1_ne17R>>28u)&1u,(g_h_bA10L>>28u)&1u,(g_h_bA10R>>28u)&1u,(g_h_axL>>28u)&1u,(g_h_axR>>28u)&1u,(g_h_e16L>>28u)&1u,(g_h_e16R>>28u)&1u,(g_h_a12L>>28u)&1u,(g_h_a12R>>28u)&1u,(g_h_bd>>28u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_29(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>29u)&1u,cs,(g_h_c15L>>29u)&1u,(g_h_c15R>>29u)&1u,(g_h_c11L>>29u)&1u,(g_h_c11R>>29u)&1u,(g_h_c14L>>29u)&1u,(g_h_c14R>>29u)&1u,(g_p1_ne17L>>29u)&1u,(g_p1_ne17R>>29u)&1u,(g_h_bA10L>>29u)&1u,(g_h_bA10R>>29u)&1u,(g_h_axL>>29u)&1u,(g_h_axR>>29u)&1u,(g_h_e16L>>29u)&1u,(g_h_e16R>>29u)&1u,(g_h_a12L>>29u)&1u,(g_h_a12R>>29u)&1u,(g_h_bd>>29u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_30(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>30u)&1u,cs,(g_h_c15L>>30u)&1u,(g_h_c15R>>30u)&1u,(g_h_c11L>>30u)&1u,(g_h_c11R>>30u)&1u,(g_h_c14L>>30u)&1u,(g_h_c14R>>30u)&1u,(g_p1_ne17L>>30u)&1u,(g_p1_ne17R>>30u)&1u,(g_h_bA10L>>30u)&1u,(g_h_bA10R>>30u)&1u,(g_h_axL>>30u)&1u,(g_h_axR>>30u)&1u,(g_h_e16L>>30u)&1u,(g_h_e16R>>30u)&1u,(g_h_a12L>>30u)&1u,(g_h_a12R>>30u)&1u,(g_h_bd>>30u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_31(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>31u)&1u,cs,(g_h_c15L>>31u)&1u,(g_h_c15R>>31u)&1u,(g_h_c11L>>31u)&1u,(g_h_c11R>>31u)&1u,(g_h_c14L>>31u)&1u,(g_h_c14R>>31u)&1u,(g_p1_ne17L>>31u)&1u,(g_p1_ne17R>>31u)&1u,(g_h_bA10L>>31u)&1u,(g_h_bA10R>>31u)&1u,(g_h_axL>>31u)&1u,(g_h_axR>>31u)&1u,(g_h_e16L>>31u)&1u,(g_h_e16R>>31u)&1u,(g_h_a12L>>31u)&1u,(g_h_a12R>>31u)&1u,(g_h_bd>>31u)&1u,o);}
#define TICK_PAIR() do { g_out_pair_lo = bool_lfsr5(g_out_pair_lo); if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc22(g_out_pair_hi); } while (0)
#define TICK_EX1()  do { g_out_ex1_lo  = bool_lfsr5(g_out_ex1_lo);  if (bool_eq5_1(g_out_ex1_lo))  g_out_ex1_hi  = bool_inc24(g_out_ex1_hi);  } while (0)
ALWAYS_INLINE u32 lsbeq_eval_bit(lsbeq_t eq, u32 k, u32 st, u32 wb, u32 *out_st) {
u32 baR=(st>>0u)&1u, baL=(st>>1u)&1u, beR=(st>>2u)&1u, beL=(st>>3u)&1u, cr=(st>>4u)&3u;
u32 dAR = bit_u32_const(eq.aR_c,k) - wb - baR, aRb = dAR & 1u, nbaR = (dAR >> 31u) & 1u;
u32 dAL = bit_u32_const(eq.aL_c,k) - wb - baL, aLb = dAL & 1u, nbaL = (dAL >> 31u) & 1u;
u32 dER = bit_u32_const(eq.eR_c,k) - wb - beR, eRb = dER & 1u, nbeR = (dER >> 31u) & 1u;
u32 dEL = bit_u32_const(eq.eL_c,k) - wb - beL, eLb = dEL & 1u, nbeL = (dEL >> 31u) & 1u;
u32 mR = MAJ(bit_u32_const(eq.AR_a,k), bit_u32_const(eq.AR_b,k), aRb);
u32 mL = MAJ(bit_u32_const(eq.AL_a,k), bit_u32_const(eq.AL_b,k), aLb);
u32 cR = CH(bit_u32_const(eq.ER_a,k), bit_u32_const(eq.ER_b,k), eRb);
u32 cL = CH(bit_u32_const(eq.EL_a,k), bit_u32_const(eq.EL_b,k), eLb);
u32 s  = mR + cL + (1u - mL) + (1u - cR) + cr + ((k == 0u) ? 2u : 0u);
if ((s & 1u) != bit_u32_const(eq.rhs, k)) return 0u;
u32 ncr = s >> 1u;
if (ncr > 3u) return 0u;
*out_st = nbaR | (nbaL << 1u) | (nbeR << 2u) | (nbeL << 3u) | (ncr << 4u);
return 1u;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
u32 E = 0x00010000u, O = 0u;
u32 sARa=eq.AR_a, sARb=eq.AR_b, sALa=eq.AL_a, sALb=eq.AL_b;
u32 sERa=eq.ER_a, sERb=eq.ER_b, sELa=eq.EL_a, sELb=eq.EL_b;
u32 saRc=eq.aR_c, saLc=eq.aL_c, seRc=eq.eR_c, seLc=eq.eL_c, srhs=eq.rhs;
#define BW_STEP(WB, AA, BB, CC, DD, OE, OO) do { \
u32 p1=(AA)^(BB), g1=(AA)&(BB), p2=(CC)^(DD), g2=(CC)&(DD); \
u32 s0_=p1^p2, zz=p1&p2, k1=g1^g2^zz, k2=(g1&g2)|(zz&(g1^g2)); \
u32 po=(s0_^bm)&0xFFFFu, gs=s0_&po, t1=(k1^gs)&0xFFFFu, t2=(k2^(k1&gs))&0xFFFFu; \
u32 p3=po|(po<<16u), t13=t1|(t1<<16u), t23=t2|(t2<<16u); \
u32 ac=(E&~p3)|(O&p3); \
u32 m0=ac&~t23&~t13, m1=ac&~t23&t13, m2=ac&t23&~t13; \
u32 ne=(m0&0xFFFFu)|(m1&0xFFFF0000u)|((m2&0xFFFFu)<<16u); \
u32 no=(m1&0xFFFFu)|((m0>>16u)&0xFFFFu)|(m2&0xFFFF0000u); \
if (!(WB)) { \
if (c_aR) { ne=(ne&0x55555555u)|((ne>>1u)&0x55555555u); no=(no&0x55555555u)|((no>>1u)&0x55555555u); } \
if (c_aL) { ne=(ne&0x33333333u)|((ne>>2u)&0x33333333u); no=(no&0x33333333u)|((no>>2u)&0x33333333u); } \
if (c_eR) { ne=(ne&0x0F0F0F0Fu)|((ne>>4u)&0x0F0F0F0Fu); no=(no&0x0F0F0F0Fu)|((no>>4u)&0x0F0F0F0Fu); } \
if (c_eL) { ne=(ne&0x00FF00FFu)|((ne>>8u)&0x00FF00FFu); no=(no&0x00FF00FFu)|((no>>8u)&0x00FF00FFu); } \
} else { \
if (!c_aR) { ne=(ne&0xAAAAAAAAu)|((ne&0x55555555u)<<1u); no=(no&0xAAAAAAAAu)|((no&0x55555555u)<<1u); } \
if (!c_aL) { ne=(ne&0xCCCCCCCCu)|((ne&0x33333333u)<<2u); no=(no&0xCCCCCCCCu)|((no&0x33333333u)<<2u); } \
if (!c_eR) { ne=(ne&0xF0F0F0F0u)|((ne&0x0F0F0F0Fu)<<4u); no=(no&0xF0F0F0F0u)|((no&0x0F0F0F0Fu)<<4u); } \
if (!c_eL) { ne=(ne&0xFF00FF00u)|((ne&0x00FF00FFu)<<8u); no=(no&0xFF00FF00u)|((no&0x00FF00FFu)<<8u); } \
} \
(OE)=ne; (OO)=no; \
} while (0)
for (u32 k = 0u; k < 32u; k++) {
u32 c_aR=saRc&1u, c_aL=saLc&1u, c_eR=seRc&1u, c_eL=seLc&1u;
u32 bm=(srhs&1u)?0xFFFFu:0u;
u32 aRb0=(c_aR?0x5555u:0xAAAAu), aLb0=(c_aL?0x3333u:0xCCCCu);
u32 eRb0=(c_eR?0x0F0Fu:0xF0F0u), eLb0=(c_eL?0x00FFu:0xFF00u);
u32 mR_aa=((sARa&sARb)&1u)?0xFFFFu:0u, mR_ax=((sARa^sARb)&1u)?0xFFFFu:0u;
u32 mL_aa=((sALa&sALb)&1u)?0xFFFFu:0u, mL_ax=((sALa^sALb)&1u)?0xFFFFu:0u;
u32 cL_ab=((sELa&sELb)&1u)?0xFFFFu:0u, cL_na=((~sELa)&1u)?0xFFFFu:0u;
u32 cR_ab=((sERa&sERb)&1u)?0xFFFFu:0u, cR_na=((~sERa)&1u)?0xFFFFu:0u;
u32 A0=mR_aa^(mR_ax&aRb0), B0=cL_ab^(cL_na&eLb0);
u32 C0=(mL_aa^(mL_ax&aLb0))^0xFFFFu, D0=(cR_ab^(cR_na&eRb0))^0xFFFFu;
u32 e0_, o0_, e1_, o1_;
BW_STEP(0u, A0, B0, C0, D0, e0_, o0_);
BW_STEP(1u, A0^mR_ax, B0^cL_na, C0^mL_ax, D0^cR_na, e1_, o1_);
E = e0_ | e1_; O = o0_ | o1_;
if ((E | O) == 0u) return 0u;
sARa>>=1u;sARb>>=1u;sALa>>=1u;sALb>>=1u;sERa>>=1u;sERb>>=1u;sELa>>=1u;sELb>>=1u;
saRc>>=1u;saLc>>=1u;seRc>>=1u;seLc>>=1u;srhs>>=1u;
}
#undef BW_STEP
return 1u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 r_idx, u32 base_off, u32 max_roots, u32 d_max, u32 max_iters) {
g_ext_reach[0].v = 1ULL;
for (u32 k = 0u; k < 32u; k++) {
u64 cur = g_ext_reach[k].v, nxt = 0ULL;
for (u32 st = 0u; st < 64u; st++) {
if (!bit_u64_const(cur, st)) continue;
u32 ns0, ns1;
if (lsbeq_eval_bit(eq, k, st, 0u, &ns0)) nxt |= mask1_u64_const(ns0);
if (lsbeq_eval_bit(eq, k, st, 1u, &ns1)) nxt |= mask1_u64_const(ns1);
}
g_ext_reach[k + 1u].v = nxt;
}
g_ext_valid[32].v = g_ext_reach[32].v;
for (u32 rev = 0u; rev < 32u; rev++) {
u32 k = 31u - rev;
u64 cur = g_ext_reach[k].v, vnext = g_ext_valid[k + 1u].v, val = 0ULL;
for (u32 st = 0u; st < 64u; st++) {
if (!bit_u64_const(cur, st)) continue;
u32 ns0, ns1;
u32 ok0 = lsbeq_eval_bit(eq, k, st, 0u, &ns0) && bit_u64_const(vnext, ns0);
u32 ok1 = lsbeq_eval_bit(eq, k, st, 1u, &ns1) && bit_u64_const(vnext, ns1);
if (ok0 || ok1) val |= mask1_u64_const(st);
}
g_ext_valid[k].v = val;
}
if (!bool_ne64_0(g_ext_valid[0].v)) return 0u;
u32 n_out = 0u, depth = 0u, w_acc = 0u, st_cur = 0u, phase = 0u;
for (u32 it = 0u; it < max_iters && n_out < max_roots; it++) {
if (r_idx == 17u) {
if (g_mid_ext17_iters >= P1_MID_CAP_EXT17) break;
g_mid_ext17_iters = g_mid_ext17_iters + 1ULL;
}
if (phase < 2u) {
u32 wb = phase, ns = 0u;
u32 ok = lsbeq_eval_bit(eq, depth, st_cur, wb, &ns) && bit_u64_const(g_ext_valid[depth + 1u].v, ns);
if (ok && depth == 31u) {
u32 w_cand = w_acc | (wb << 31u);
if (n_out < d_max) { g_r_union[base_off + n_out].v = w_cand; n_out = n_out + 1u; }
phase = phase + 1u;
} else if (ok) {
g_ext_stk_su[depth].v = (u8)((st_cur & 63u) | ((wb & 1u) << 6u));
if (wb) w_acc |= mask1_u32_const(depth); else w_acc &= ~mask1_u32_const(depth);
st_cur = ns; depth = depth + 1u; phase = 0u;
} else {
phase = phase + 1u;
}
} else {
if (depth == 0u) break;
depth = depth - 1u;
u32 rec = (u32)g_ext_stk_su[depth].v;
st_cur = rec & 63u;
u32 prev_wb = (rec >> 6u) & 1u;
w_acc &= ~mask1_u32_const(depth);
phase = prev_wb + 1u;
}
}
return n_out;
}
LOCAL_NOINLINE root16_t find_rch_multi16(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 ceR_m_dw,u32 ceL,u32 rhs,u32 dw,u32 y_s0) {
root16_t out = {0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u};
for (u32 hi = 0u; hi < 65536u; hi++) {
for (u32 lo = 0u; lo < 65536u; lo++) {
u32 w = (hi << 16u) | lo;
if (ds0_add(w, dw) == y_s0) {
u32 cR = CH(er_a, er_b, ceR_m_dw - w);
u32 cL = CH(el_a, el_b, ceL - w);
if ((cR - cL) == rhs) {
u32 k = out.n;
if (k == 0u) out.r0 = w; else if (k == 1u) out.r1 = w; else if (k == 2u) out.r2 = w;
else if (k == 3u) out.r3 = w; else if (k == 4u) out.r4 = w; else if (k == 5u) out.r5 = w;
else if (k == 6u) out.r6 = w; else if (k == 7u) out.r7 = w; else if (k == 8u) out.r8 = w;
else if (k == 9u) out.r9 = w; else if (k == 10u) out.r10 = w; else if (k == 11u) out.r11 = w;
else if (k == 12u) out.r12 = w; else if (k == 13u) out.r13 = w; else if (k == 14u) out.r14 = w;
else if (k == 15u) out.r15 = w;
if (k < 16u) out.n = k + 1u;
}
}
}
}
return out;
}
LOCAL_NOINLINE root2_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 ceR_m_dw,u32 ceL,u32 rhs,u32 dw,u32 y_s0) {
root2_t out = {0u, 0u, 0u};
for (u32 hi = 0u; hi < 65536u; hi++) {
for (u32 lo = 0u; lo < 65536u; lo++) {
u32 w = (hi << 16u) | lo;
if (ds0_add(w, dw) == y_s0) {
u32 cR = CH(er_a, er_b, ceR_m_dw - w);
u32 cL = CH(el_a, el_b, ceL - w);
if ((cR - cL) == rhs) {
if (out.n == 0u) { out.r0 = w; out.n = 1u; }
else if (out.n == 1u) { out.r1 = w; out.n = 2u; }
}
}
}
}
return out;
}
LOCAL_NOINLINE f10_res_t find_f10_wit(u32 dw10, u32 t10) {
f10_res_t out = {0u, 0u};
for (u32 hi = 0u; hi < 65536u; hi++) {
for (u32 lo = 0u; lo < 65536u; lo++) {
u32 w = (hi << 16u) | lo;
if (ds0_add(w, dw10) == t10 && out.found == 0u) { out.found = 1u; out.w10 = w; }
}
}
return out;
}
LOCAL_NOINLINE u32 verify_phase1_core_r45(state8_t S9, blk16_t WL, blk16_t WR, u32 w16, u32 w17, u32 w18, u32 w19, u32 w20_base) {
u32 aL=S9.w[0],bL=S9.w[1],cL=S9.w[2],dL=S9.w[3],eL=S9.w[4],fL=S9.w[5],gL=S9.w[6],hL=S9.w[7];
u32 aR=S9.w[0],bR=S9.w[1],cR=S9.w[2],dR=S9.w[3],eR=S9.w[4],fR=S9.w[5],gR=S9.w[6],hR=S9.w[7];
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, WL.w[9],  SHA256_K_9);  sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, WR.w[9],  SHA256_K_9);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, WL.w[10], SHA256_K_10); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, WR.w[10], SHA256_K_10);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, WL.w[11], SHA256_K_11); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, WR.w[11], SHA256_K_11);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, WL.w[12], SHA256_K_12); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, WR.w[12], SHA256_K_12);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, WL.w[13], SHA256_K_13); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, WR.w[13], SHA256_K_13);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, WL.w[14], SHA256_K_14); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, WR.w[14], SHA256_K_14);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, WL.w[15], SHA256_K_15); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, WR.w[15], SHA256_K_15);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, w16, SHA256_K_16);      sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, w16+g_p0_dw16, SHA256_K_16);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, w17, SHA256_K_17);      sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, w17+g_p0_dw17, SHA256_K_17);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, w18, SHA256_K_18);      sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, w18+g_p0_dw18, SHA256_K_18);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, w19, SHA256_K_19);      sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, w19+g_p0_dw19, SHA256_K_19);
g_p1_L20_0=aL;g_p1_L20_1=bL;g_p1_L20_2=cL;g_p1_L20_3=dL;g_p1_L20_4=eL;g_p1_L20_5=fL;g_p1_L20_6=gL;g_p1_L20_7=hL;
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, w20_base, SHA256_K_20); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, w20_base+g_p0_dw20, SHA256_K_20);
sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, g_p0_w21_ref, SHA256_K_21); sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, g_p0_w21_ref+B31_DK, SHA256_K_21);
if (aL != aR || (bL ^ bR) != 0u || (bL & g_p0_core_xa) != g_p0_ring_apm) return 0u;
if ((cL & g_p0_m_a20) != g_p0_a1_20 || (cR & g_p0_m_a20) != g_p0_a2_20 || (cL & ~g_p0_m_a20) != (cR & ~g_p0_m_a20)) return 0u;
if ((dL ^ dR) != B31_DK || eL != eR) return 0u;
if ((fL & g_p0_m_e21) != g_p0_e1_21 || (fR & g_p0_m_e21) != g_p0_e2_21 || (fL & ~g_p0_m_e21) != (fR & ~g_p0_m_e21)) return 0u;
if ((gL & g_p0_m_e20) != g_p0_e1_20 || (gR & g_p0_m_e20) != 0u || (gL & ~g_p0_m_e20) != (gR & ~g_p0_m_e20)) return 0u;
if ((hL - hR) != g_p0_de19) return 0u;
if ((bL & g_p0_cg0m) != 0u || (fL & g_p0_cg2m) != 0u || (hR & g_p0_cg4m) != g_p0_cg4m) return 0u;
if (((dL ^ cL) & g_p0_pin_b16) != 0u || ((gL ^ hL) & g_p0_pin_b16) != 0u) return 0u;
if (ds1_add(WL.w[14], g_p0_dw14) != (g_p0_dw16 - g_p0_dw9)) return 0u;
if (ds1_add(WL.w[15], g_p0_dw15) != (g_p0_dw17 - (WR.w[10] - WL.w[10]))) return 0u;
if (ds1_add(w16, g_p0_dw16) != (g_p0_dw18 - (WR.w[11] - WL.w[11]))) return 0u;
if (ds1_add(w17, g_p0_dw17) != (g_p0_dw19 - (WR.w[12] - WL.w[12]))) return 0u;
if (ds1_add(w18, g_p0_dw18) != (g_p0_dw20 - g_p0_dw13)) return 0u;
if (ds1_add(w19, g_p0_dw19) != (B31_DK - g_p0_dw14)) return 0u;
if (ds1_add(w20_base, g_p0_dw20) != (0u - g_p0_dw15)) return 0u;
return 1u;
}
LOCAL_NOINLINE u32 phase1_try_w12(u32 w12) {
r17_ctx_t c17 = g_r17_ctx; r16_ctx_t c16 = g_r16_ctx; r15_ctx_t c15 = g_r15_ctx; r13_ctx_t c13 = g_r13_ctx; r12_ctx_t c12 = g_r12_ctx;
u32 E8 = c12.CE8_L - w12;
u32 CE7_L = c15.T1_11_L - S1(c13.EL10) - CH(c13.EL10, c12.EL9, E8) - SHA256_K_11;
u32 CE7_R = c15.T1_11_R - S1(c13.ER10) - CH(c13.ER10, c12.ER9, E8) - SHA256_K_11;
if ((CE7_R - CE7_L) != c15.dW11) return 0u;
u32 rhs11 = (c13.T1_10_R - c13.T1_10_L) - (S1(c12.ER9) - S1(c12.EL9)) - c13.dW10;
root2_t r11 = find_rch_exact(c12.ER9, E8, c12.EL9, E8, CE7_R - c15.dW11, CE7_L, rhs11, c15.dW11, c13.y11);
if (r11.n == 0u) return 0u;
u32 w11 = r11.r0, E7 = CE7_L - w11;
u32 CE6_L = c13.T1_10_L - S1(c12.EL9) - CH(c12.EL9, E8, E7) - SHA256_K_10;
u32 CE6_R = c13.T1_10_R - S1(c12.ER9) - CH(c12.ER9, E8, E7) - SHA256_K_10;
if ((CE6_R - CE6_L) != c13.dW10) return 0u;
f10_res_t f10 = find_f10_wit(c13.dW10, g_p0_t10);
if (!f10.found) return 0u;
u32 w10 = f10.w10, E6 = CE6_L - w10;
u32 E5 = c13.T1_9_L - S1(E8) - CH(E8, E7, E6) - SHA256_K_9 - g_p0_w9_wit;
state8_t S9;
S9.w[0]=c15.AL8; S9.w[1]=c13.AL7; S9.w[2]=c13.A6; S9.w[3]=c12.A5;
S9.w[4]=E8; S9.w[5]=E7; S9.w[6]=E6; S9.w[7]=E5;
blk16_t WL = {{0u,0u,0u,0u,0u,0u,0u,0u,0u, g_p0_w9_wit, w10, w11, w12, c12.w13, c13.w14, c13.w15}};
blk16_t WR = {{0u,0u,0u,0u,0u,0u,0u,0u,0u, g_p0_w9_wit + g_p0_dw9, w10 + c13.dW10,
w11 + c15.dW11, w12 + c16.dW12, c12.w13 + g_p0_dw13, c13.w14 + g_p0_dw14, c13.w15 + g_p0_dw15}};
if (!verify_phase1_core_r45(S9, WL, WR, c15.w16, c16.w17, c17.w18, c17.w19, g_o_w20_base)) return 0u;
if (g_ncores == 0u) {
u32 A4 = E8 - (c15.AL8 - S0(c13.AL7) - MAJ(c13.AL7, c13.A6, c12.A5));
u32 A3 = E7 - (c13.AL7 - S0(c13.A6)  - MAJ(c13.A6,  c12.A5, A4));
u32 A2 = E6 - (c13.A6  - S0(c12.A5)  - MAJ(c12.A5,  A4,     A3));
u32 A1 = E5 - (c12.A5  - S0(A4)      - MAJ(A4,      A3,     A2));
g_c_A1=A1;g_c_A2=A2;g_c_A3=A3;g_c_A4=A4;g_c_A5=c12.A5;g_c_A6=c13.A6;g_c_A7=c13.AL7;g_c_A8=c15.AL8;
g_c_WL_10=w10;g_c_WL_11=w11;g_c_WL_12=w12;g_c_WL_13=c12.w13;g_c_WL_14=c13.w14;g_c_WL_15=c13.w15;
g_c_W16=c15.w16;g_c_W17=c16.w17;g_c_W18=c17.w18;g_c_W19=c17.w19;g_c_W20_BASE=g_o_w20_base;
g_c_DW10=c13.dW10;g_c_DW11=c15.dW11;g_c_DW12=c16.dW12;g_c_DW13=g_p0_dw13;
g_c_C16=c15.w16 - s1(c13.w14) - g_p0_w9_wit;
g_c_L20_0=g_p1_L20_0;g_c_L20_1=g_p1_L20_1;g_c_L20_2=g_p1_L20_2;g_c_L20_3=g_p1_L20_3;
g_c_L20_4=g_p1_L20_4;g_c_L20_5=g_p1_L20_5;g_c_L20_6=g_p1_L20_6;g_c_L20_7=g_p1_L20_7;
g_ncores = 1u;
return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 phase1_try_w13(u32 w13) {
r16_ctx_t c16 = g_r16_ctx; r15_ctx_t c15 = g_r15_ctx; r13_ctx_t c13 = g_r13_ctx;
u32 EL9 = c13.CE9_L - w13, ER9 = c13.CE9_R - (w13 + g_p0_dw13);
if ((ER9 - EL9) != g_p0_dw9) return 0u;
u32 A5 = EL9 - c13.T1_9_L;
u32 CE8_L = c16.T1_12_L - S1(c13.EL11) - CH(c13.EL11, c13.EL10, EL9) - SHA256_K_12;
u32 CE8_R = c16.T1_12_R - S1(c13.ER11) - CH(c13.ER11, c13.ER10, ER9) - SHA256_K_12;
if ((CE8_R - CE8_L) != c16.dW12) return 0u;
if (g_win_n_r13 >= P1_CAP_R13) return 0u;
g_win_n_r13 = g_win_n_r13 + 1ULL;
u32 rhs12 = (c15.T1_11_R - c15.T1_11_L) - (S1(c13.ER10) - S1(c13.EL10)) - c15.dW11;
root16_t r12 = find_rch_multi16(c13.ER10, ER9, c13.EL10, EL9, CE8_R - c16.dW12, CE8_L, rhs12, c16.dW12, c15.y12);
g_r12_ctx.w13=w13;g_r12_ctx.A5=A5;g_r12_ctx.EL9=EL9;g_r12_ctx.ER9=ER9;g_r12_ctx.CE8_L=CE8_L;g_r12_ctx.CE8_R=CE8_R;
if(r12.n>0u){if(phase1_try_w12(r12.r0))return 1u;} if(r12.n>1u){if(phase1_try_w12(r12.r1))return 1u;}
if(r12.n>2u){if(phase1_try_w12(r12.r2))return 1u;} if(r12.n>3u){if(phase1_try_w12(r12.r3))return 1u;}
if(r12.n>4u){if(phase1_try_w12(r12.r4))return 1u;} if(r12.n>5u){if(phase1_try_w12(r12.r5))return 1u;}
if(r12.n>6u){if(phase1_try_w12(r12.r6))return 1u;} if(r12.n>7u){if(phase1_try_w12(r12.r7))return 1u;}
if(r12.n>8u){if(phase1_try_w12(r12.r8))return 1u;} if(r12.n>9u){if(phase1_try_w12(r12.r9))return 1u;}
if(r12.n>10u){if(phase1_try_w12(r12.r10))return 1u;} if(r12.n>11u){if(phase1_try_w12(r12.r11))return 1u;}
if(r12.n>12u){if(phase1_try_w12(r12.r12))return 1u;} if(r12.n>13u){if(phase1_try_w12(r12.r13))return 1u;}
if(r12.n>14u){if(phase1_try_w12(r12.r14))return 1u;} if(r12.n>15u){if(phase1_try_w12(r12.r15))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 phase1_scan_r15_roots(u32 n15) {
r17_ctx_t c17 = g_r17_ctx; r16_ctx_t c16 = g_r16_ctx; r15_ctx_t c15 = g_r15_ctx;
u32 w14 = g_p0_w14_const;
for (u32 i15 = 0u; i15 < n15 && g_win_n_r15 < P1_CAP_R15 && g_win_n_r14 < P1_CAP_R14 && g_win_n_r13 < P1_CAP_R13; i15++) {
u32 w15 = g_r_union[2048u + i15].v;
g_win_n_r15 = g_win_n_r15 + 1ULL;
u32 EL11 = c15.CE11_L - w15, ER11 = c15.CE11_R - (w15 + g_p0_dw15);
u32 AL7 = EL11 - c15.T1_11_L, AR7 = ER11 - c15.T1_11_R;
if (AL7 != AR7) continue;
u32 T1_10_L = c17.AL10 - S0(c16.AL9) - MAJ(c16.AL9, c15.AL8, AL7);
u32 T1_10_R = c17.AR10 - S0(c16.AR9) - MAJ(c16.AR9, c15.AL8, AL7);
u32 CE10_L  = c17.T1_14_L - S1(c16.EL13) - CH(c16.EL13, c15.EL12, EL11) - SHA256_K_14;
u32 CE10_R  = c17.T1_14_R - S1(c16.ER13) - CH(c16.ER13, c15.ER12, ER11) - SHA256_K_14;
if ((CE10_R - CE10_L - g_p0_dw14) != (T1_10_R - T1_10_L)) continue;
u32 EL10 = CE10_L - w14, ER10 = CE10_R - (w14 + g_p0_dw14);
u32 CE9_L = c17.T1_13_L - S1(c15.EL12) - CH(c15.EL12, EL11, EL10) - SHA256_K_13;
u32 CE9_R = c17.T1_13_R - S1(c15.ER12) - CH(c15.ER12, ER11, ER10) - SHA256_K_13;
if ((CE9_R - CE9_L - g_p0_dw13) != g_p0_dw9) continue;
g_win_n_r14 = g_win_n_r14 + 1ULL;
u32 A6 = EL10 - T1_10_L;
u32 T1_9_L = c16.AL9 - S0(c15.AL8) - MAJ(c15.AL8, AL7, A6);
u32 dW10 = g_p0_dw17 - ds1_add(w15, g_p0_dw15);
u32 y11  = 0u - g_p0_dw19 - dW10;
u32 rhs13 = (c16.T1_12_R - c16.T1_12_L) - (S1(ER11) - S1(EL11)) - c16.dW12;
root16_t r13 = find_rch_multi16(ER11, ER10, EL11, EL10, CE9_R - g_p0_dw13, CE9_L, rhs13, g_p0_dw13, c16.y13);
g_r13_ctx.w15=w15;g_r13_ctx.w14=w14;g_r13_ctx.AL7=AL7;g_r13_ctx.A6=A6;g_r13_ctx.EL11=EL11;g_r13_ctx.ER11=ER11;
g_r13_ctx.EL10=EL10;g_r13_ctx.ER10=ER10;g_r13_ctx.T1_10_L=T1_10_L;g_r13_ctx.T1_10_R=T1_10_R;g_r13_ctx.T1_9_L=T1_9_L;
g_r13_ctx.CE9_L=CE9_L;g_r13_ctx.CE9_R=CE9_R;g_r13_ctx.dW10=dW10;g_r13_ctx.y11=y11;
if(r13.n>0u){if(phase1_try_w13(r13.r0))return 1u;} if(r13.n>1u){if(phase1_try_w13(r13.r1))return 1u;}
if(r13.n>2u){if(phase1_try_w13(r13.r2))return 1u;} if(r13.n>3u){if(phase1_try_w13(r13.r3))return 1u;}
if(r13.n>4u){if(phase1_try_w13(r13.r4))return 1u;} if(r13.n>5u){if(phase1_try_w13(r13.r5))return 1u;}
if(r13.n>6u){if(phase1_try_w13(r13.r6))return 1u;} if(r13.n>7u){if(phase1_try_w13(r13.r7))return 1u;}
if(r13.n>8u){if(phase1_try_w13(r13.r8))return 1u;} if(r13.n>9u){if(phase1_try_w13(r13.r9))return 1u;}
if(r13.n>10u){if(phase1_try_w13(r13.r10))return 1u;} if(r13.n>11u){if(phase1_try_w13(r13.r11))return 1u;}
if(r13.n>12u){if(phase1_try_w13(r13.r12))return 1u;} if(r13.n>13u){if(phase1_try_w13(r13.r13))return 1u;}
if(r13.n>14u){if(phase1_try_w13(r13.r14))return 1u;} if(r13.n>15u){if(phase1_try_w13(r13.r15))return 1u;}
}
return 0u;
}
LOCAL_NOINLINE u32 phase1_scan_r16_roots(u32 n16) {
r17_ctx_t c17 = g_r17_ctx; r16_ctx_t c16 = g_r16_ctx;
for (u32 i16 = 0u; i16 < n16 && g_win_n_r16 < P1_CAP_R16 && g_win_n_r15 < P1_CAP_R15 && g_win_n_r14 < P1_CAP_R14 && g_win_n_r13 < P1_CAP_R13; i16++) {
u32 w16 = g_r_union[1024u + i16].v;
g_win_n_r16 = g_win_n_r16 + 1ULL;
u32 EL12 = c16.CE12_L - w16, ER12 = c16.CE12_R - (w16 + g_p0_dw16);
u32 AL8 = EL12 - c16.T1_12_L, AR8 = ER12 - c16.T1_12_R;
if (AL8 != AR8) continue;
u32 T1_11_L = c17.AL11 - S0(c17.AL10) - MAJ(c17.AL10, c16.AL9, AL8);
u32 T1_11_R = c17.AR11 - S0(c17.AR10) - MAJ(c17.AR10, c16.AR9, AL8);
u32 CE11_L  = c17.T1_15_L - S1(c17.EL14) - CH(c17.EL14, c16.EL13, EL12) - SHA256_K_15;
u32 CE11_R  = c17.T1_15_R - S1(c17.ER14) - CH(c17.ER14, c16.ER13, ER12) - SHA256_K_15;
u32 rhs15   = ((c17.AR10 - c17.AL10) - (S0(c16.AR9) - S0(c16.AL9))) - ((c17.T1_14_R - c17.T1_14_L) - (S1(c16.ER13) - S1(c16.EL13)) - g_p0_dw14);
lsbeq_t eq15 = {c16.AR9, AL8, c16.AL9, AL8, c16.ER13, ER12, c16.EL13, EL12, CE11_R - T1_11_R - g_p0_dw15, CE11_L - T1_11_L, CE11_R - g_p0_dw15, CE11_L, rhs15};
if (!bitwave_lsb_exists_full(eq15)) continue;
if (g_win_bw15_pass >= P1_CAP_BW15) return 0u;
g_win_bw15_pass = g_win_bw15_pass + 1ULL;
u32 n15 = extract_lsbeq_fiber(eq15, 15u, 2048u, P1_OUT_CAP_R15, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
if (n15 == 0u) continue;
u32 dW11 = g_p0_dw18 - ds1_add(w16, g_p0_dw16), y12 = 0u - g_p0_dw20 - dW11;
g_r15_ctx.w16=w16;g_r15_ctx.AL8=AL8;g_r15_ctx.EL12=EL12;g_r15_ctx.ER12=ER12;g_r15_ctx.T1_11_L=T1_11_L;
g_r15_ctx.T1_11_R=T1_11_R;g_r15_ctx.CE11_L=CE11_L;g_r15_ctx.CE11_R=CE11_R;g_r15_ctx.dW11=dW11;g_r15_ctx.y12=y12;
if (phase1_scan_r15_roots(n15)) return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 phase1_scan_r17_roots(u32 n17) {
r17_ctx_t c17 = g_r17_ctx;
for (u32 i17 = 0u; i17 < n17 && g_mid_n_r17 < P1_MID_CAP_R17 && g_win_n_r16 < P1_CAP_R16 && g_win_n_r15 < P1_CAP_R15 && g_win_n_r14 < P1_CAP_R14 && g_win_n_r13 < P1_CAP_R13; i17++) {
u32 w17 = g_r_union[i17].v;
g_mid_n_r17 = g_mid_n_r17 + 1ULL;
u32 EL13 = c17.CE13_L - w17, ER13 = c17.CE13_R - (w17 + g_p0_dw17);
u32 AL9  = EL13 - c17.T1_13_L, AR9 = ER13 - c17.T1_13_R;
u32 T1_12_L = c17.AL12 - S0(c17.AL11) - MAJ(c17.AL11, c17.AL10, AL9);
u32 T1_12_R = c17.AR12 - S0(c17.AR11) - MAJ(c17.AR11, c17.AR10, AR9);
u32 CE12_L  = c17.T1_16_L - S1(c17.EL15) - CH(c17.EL15, c17.EL14, EL13) - SHA256_K_16;
u32 CE12_R  = c17.T1_16_R - S1(c17.ER15) - CH(c17.ER15, c17.ER14, ER13) - SHA256_K_16;
u32 rhs16   = ((c17.AR11 - c17.AL11) - (S0(c17.AR10) - S0(c17.AL10))) - ((c17.T1_15_R - c17.T1_15_L) - (S1(c17.ER14) - S1(c17.EL14)) - g_p0_dw15);
lsbeq_t eq16 = {c17.AR10, AR9, c17.AL10, AL9, c17.ER14, ER13, c17.EL14, EL13, CE12_R - T1_12_R - g_p0_dw16, CE12_L - T1_12_L, CE12_R - g_p0_dw16, CE12_L, rhs16};
if (!bitwave_lsb_exists_full(eq16)) continue;
if (g_mid_bw16_pass >= P1_MID_CAP_BW16) return 0u;
g_mid_bw16_pass = g_mid_bw16_pass + 1ULL;
u32 n16 = extract_lsbeq_fiber(eq16, 16u, 1024u, P1_OUT_CAP_R16, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
if (n16 == 0u) continue;
u32 dW12 = g_p0_dw19 - ds1_add(w17, g_p0_dw17), y13 = B31_DK - dW12;
g_r16_ctx.w17=w17;g_r16_ctx.AL9=AL9;g_r16_ctx.AR9=AR9;g_r16_ctx.EL13=EL13;g_r16_ctx.ER13=ER13;
g_r16_ctx.T1_12_L=T1_12_L;g_r16_ctx.T1_12_R=T1_12_R;g_r16_ctx.CE12_L=CE12_L;g_r16_ctx.CE12_R=CE12_R;g_r16_ctx.dW12=dW12;g_r16_ctx.y13=y13;
if (phase1_scan_r16_roots(n16)) return 1u;
}
return 0u;
}
LOCAL_NOINLINE void eq18_leaf_r45v8(u32 cw19) {
if (g_p1_found_core != 0u) return;
g_out_eq18 = bool_inc27(g_out_eq18);
if (g_mid_ext17_iters >= P1_MID_CAP_EXT17 || g_mid_n_r17 >= P1_MID_CAP_R17 || g_win_n_r16 >= P1_CAP_R16 || g_win_n_r15 >= P1_CAP_R15 || g_win_n_r14 >= P1_CAP_R14 || g_win_n_r13 >= P1_CAP_R13) return;
u32 T1_15_L = g_h_c15L - g_h_c11L, T1_15_R = g_h_c15R - g_h_c11R;
u32 h_EL15 = g_h_c15L - cw19, h_ER15 = g_h_c15R - cw19;
u32 h_AL11 = g_h_c11L - cw19, h_AR11 = g_h_c11R - cw19;
u32 EL14 = g_h_c14L - (g_p1_ne17L & h_EL15), ER14 = g_h_c14R - (g_p1_ne17R & h_ER15);
u32 h_T1_14_L = (0u - g_h_bA10L) - (g_h_axL & h_AL11), h_T1_14_R = (0u - g_h_bA10R) - (g_h_axR & h_AR11);
u32 AL10 = EL14 - h_T1_14_L, AR10 = ER14 - h_T1_14_R;
u32 T1_13_L = g_p1_AL13 - bool_S0_64(g_h_a12L) - MAJ(g_h_a12L, h_AL11, AL10);
u32 T1_13_R = g_p1_AR13 - bool_S0_64(g_h_a12R) - MAJ(g_h_a12R, h_AR11, AR10);
u32 CE13_L  = g_p1_T1_17_L - bool_S1_64(g_h_e16L) - CH(g_h_e16L, h_EL15, EL14) - SHA256_K_17;
u32 CE13_R  = g_p1_T1_17_R - bool_S1_64(g_h_e16R) - CH(g_h_e16R, h_ER15, ER14) - SHA256_K_17;
u32 rhs17   = ((g_h_a12R - g_h_a12L) - (bool_S0_64(h_AR11) - bool_S0_64(h_AL11)))
- ((g_p1_T1_16_R - g_p1_T1_16_L) - (bool_S1_64(h_ER15) - bool_S1_64(h_EL15)) - g_p0_dw16);
lsbeq_t eq17 = {h_AR11, AR10, h_AL11, AL10, h_ER15, ER14, h_EL15, EL14,
CE13_R - T1_13_R - g_p0_dw17, CE13_L - T1_13_L, CE13_R - g_p0_dw17, CE13_L, rhs17};
if (!bitwave_lsb_exists_full(eq17)) return;
if (g_mid_bw17_pass >= P1_MID_CAP_BW17) return;
g_mid_bw17_pass = g_mid_bw17_pass + 1ULL;
u32 n17 = extract_lsbeq_fiber(eq17, 17u, 0u, P1_OUT_CAP_R17, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
if (n17 == 0u) return;
g_r17_ctx.AL13=g_p1_AL13;g_r17_ctx.AR13=g_p1_AR13;g_r17_ctx.AL12=g_h_a12L;g_r17_ctx.AR12=g_h_a12R;
g_r17_ctx.AL11=h_AL11;g_r17_ctx.AR11=h_AR11;g_r17_ctx.AL10=AL10;g_r17_ctx.AR10=AR10;
g_r17_ctx.EL16=g_h_e16L;g_r17_ctx.ER16=g_h_e16R;g_r17_ctx.EL15=h_EL15;g_r17_ctx.ER15=h_ER15;g_r17_ctx.EL14=EL14;g_r17_ctx.ER14=ER14;
g_r17_ctx.T1_17_L=g_p1_T1_17_L;g_r17_ctx.T1_17_R=g_p1_T1_17_R;g_r17_ctx.T1_16_L=g_p1_T1_16_L;g_r17_ctx.T1_16_R=g_p1_T1_16_R;
g_r17_ctx.T1_15_L=T1_15_L;g_r17_ctx.T1_15_R=T1_15_R;g_r17_ctx.T1_14_L=h_T1_14_L;g_r17_ctx.T1_14_R=h_T1_14_R;
g_r17_ctx.T1_13_L=T1_13_L;g_r17_ctx.T1_13_R=T1_13_R;g_r17_ctx.CE13_L=CE13_L;g_r17_ctx.CE13_R=CE13_R;
g_r17_ctx.w18=(g_cur_br18 != 0u) ? g_p0_w18_1 : g_p0_w18_0; g_r17_ctx.w19=cw19;
if (phase1_scan_r17_roots(n17)) g_p1_found_core = 1u;
}
LOCAL_NOINLINE void dfs19_b30(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_hi_30(nw, cs, &cur)) {
u32 ok = 1u;
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_31(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) eq18_leaf_r45v8(nw);
}
nw = nw ^ g_p0_b15_14; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b24(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_hi_24(nw, cs, &cur)) {
u32 ok = 1u;
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_25(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_26(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_27(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_28(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_29(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) dfs19_b30(nw, cur);
}
nw = nw ^ g_p0_b15_13; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b22(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_hi_22(nw, cs, &cur)) {
u32 ok = 1u;
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_23(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) dfs19_b24(nw, cur);
}
nw = nw ^ g_p0_b15_12; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b18(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_hi_18(nw, cs, &cur)) {
u32 ok = 1u;
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_19(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_20(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_hi_21(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) dfs19_b22(nw, cur);
}
nw = nw ^ g_p0_b15_11; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void phase1_patch_hi17_and_b18(u32 w19, u32 cs) {
if (!g_hi17_valid) {
g_hi17_valid = 1u;
g_out_b17 = bool_inc11(g_out_b17);
u32 wb = g_o_w20_base;
u32 EL16 = g_p1_CE16L_o - wb, ER16 = g_p1_CE16R_o - wb;
u32 AL12 = EL16 - g_p1_T1_16_L, AR12 = ER16 - g_p1_T1_16_R;
u32 aaL = g_p1_AL13 & AL12, axL = g_p1_AL13 ^ AL12, aaR = g_p1_AR13 & AR12, axR = g_p1_AR13 ^ AR12;
u32 T15L = g_p1_T15sL - (aaL ^ (axL & g_p1_AL14)), T15R = g_p1_T15sR - (aaR ^ (axR & g_p1_AR14));
u32 c15L = g_p1_c15sL - (g_p1_ne18L & EL16), c15R = g_p1_c15sR - (g_p1_ne18R & ER16);
u32 e17L = g_p1_EL17 & EL16, e17R = g_p1_ER17 & ER16;
g_h_c15L = c15L; g_h_c15R = c15R; g_h_c11L = c15L - T15L; g_h_c11R = c15R - T15R;
g_h_c14L0 = g_p1_c14sL0 - e17L; g_h_c14R0 = g_p1_c14sR0 - e17R;
g_h_c14L1 = g_p1_c14sL1 - e17L; g_h_c14R1 = g_p1_c14sR1 - e17R;
g_h_bA10L = g_p1_bA10sL + aaL; g_h_bA10R = g_p1_bA10sR + aaR;
g_h_axL = axL; g_h_axR = axR; g_h_e16L = EL16; g_h_e16R = ER16; g_h_a12L = AL12; g_h_a12R = AR12;
g_h_bd = g_p1_bd_o + (bool_S1_64(EL16) - bool_S1_64(ER16)) + (bool_S0_64(AR12) - bool_S0_64(AL12));
}
g_h_c14L = (g_cur_br18 != 0u) ? g_h_c14L1 : g_h_c14L0;
g_h_c14R = (g_cur_br18 != 0u) ? g_h_c14R1 : g_h_c14R0;
TICK_EX1();
u32 nx; if (sl_hi_17(w19, cs, &nx)) dfs19_b18(w19, nx);
}
LOCAL_NOINLINE void dfs19_b13(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_lo_13(nw, cs, &cur)) {
u32 ok = 1u;
if (ok) { TICK_EX1(); u32 nx; if (sl_lo_14(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_lo_15(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) { TICK_EX1(); u32 nx; if (sl_lo_16(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) phase1_patch_hi17_and_b18(nw, cur);
}
nw = nw ^ g_p0_b15_10; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b11(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_lo_11(nw, cs, &cur)) {
u32 ok = 1u;
if (ok) { TICK_EX1(); u32 nx; if (sl_lo_12(nw, cur, &nx)) cur = nx; else ok = 0u; }
if (ok) dfs19_b13(nw, cur);
}
nw = nw ^ g_p0_b15_9; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b10(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_lo_10(nw, cs, &cur)) {
dfs19_b11(nw, cur);
}
nw = nw ^ g_p0_b15_8; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b9(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_lo_9(nw, cs, &cur)) {
dfs19_b10(nw, cur);
}
nw = nw ^ g_p0_b15_7; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b8(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_lo_8(nw, cs, &cur)) {
dfs19_b9(nw, cur);
}
nw = nw ^ g_p0_b15_6; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b7(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_lo_7(nw, cs, &cur)) {
dfs19_b8(nw, cur);
}
nw = nw ^ g_p0_b15_5; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b6(u32 w19, u32 cs) {
TICK_PAIR();
u32 br = 0u, nw = w19;
do {
u32 cur; if (sl_lo_6(nw, cs, &cur)) {
dfs19_b7(nw, cur);
}
nw = nw ^ g_p0_b15_4; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void dfs19_b5(void) {
u32 cs = g_b5_cs, nw = g_b5_w19, br = 0u;
TICK_PAIR();
do {
u32 cur; if (sl_lo_5(nw, cs, &cur)) dfs19_b6(nw, cur);
nw = nw ^ g_p0_b15_3; br = bool_not1(br);
} while (br);
}
LOCAL_NOINLINE void phase1_run_b4_half(u32 ok3_m, u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
if ((ok3_m >> 0u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v0, c0, &nx)) { g_b5_w19 = g_p0_w19_v0; g_b5_cs = nx; dfs19_b5(); } }
if ((ok3_m >> 1u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v1, c1, &nx)) { g_b5_w19 = g_p0_w19_v1; g_b5_cs = nx; dfs19_b5(); } }
if ((ok3_m >> 2u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v2, c2, &nx)) { g_b5_w19 = g_p0_w19_v2; g_b5_cs = nx; dfs19_b5(); } }
if ((ok3_m >> 3u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v3, c3, &nx)) { g_b5_w19 = g_p0_w19_v3; g_b5_cs = nx; dfs19_b5(); } }
if ((ok3_m >> 4u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v4, c4, &nx)) { g_b5_w19 = g_p0_w19_v4; g_b5_cs = nx; dfs19_b5(); } }
if ((ok3_m >> 5u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v5, c5, &nx)) { g_b5_w19 = g_p0_w19_v5; g_b5_cs = nx; dfs19_b5(); } }
if ((ok3_m >> 6u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v6, c6, &nx)) { g_b5_w19 = g_p0_w19_v6; g_b5_cs = nx; dfs19_b5(); } }
if ((ok3_m >> 7u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_p0_w19_v7, c7, &nx)) { g_b5_w19 = g_p0_w19_v7; g_b5_cs = nx; dfs19_b5(); } }
}
LOCAL_NOINLINE void phase1_run_2coset(u32 wb27, u32 bd27, u32 cy4_27,
u32 eL, u32 eR, u32 aL, u32 aR, u32 s1L, u32 s1R, u32 s0L, u32 s0R,
u32 ok1_m, u32 k0, u32 k1, u32 k2, u32 k3) {
u32 ok3_0 = 0u, ok3_1 = 0u;
u32 c0=0u,c1=0u,c2=0u,c3=0u,c4=0u,c5=0u,c6=0u,c7=0u, d0=0u,d1=0u,d2=0u,d3=0u,d4=0u,d5=0u,d6=0u,d7=0u;
u32 c14L0_3=(g_lo_c14L0>>3u)&1u, c14R0_3=(g_lo_c14R0>>3u)&1u, c14L1_3=(g_lo_c14L1>>3u)&1u, c14R1_3=(g_lo_c14R1>>3u)&1u;
g_bd_lo = bd27;
#define Q_B3(KM, W0, C0, C1, D0, D1, B0, B1) do { \
TICK_EX1(); u32 x2; \
if (sl_lo_2((W0), (KM), &x2)) { \
g_out_quad = bool_inc12(g_out_quad); \
u32 p0 = bool_b3_pre19(x2, 0u); \
if (bool_b3_post18(x2, p0, c14L0_3, c14R0_3, &(C0))) ok3_0 |= (B0); \
if (bool_b3_post18(x2, p0, c14L1_3, c14R1_3, &(D0))) ok3_1 |= (B0); \
u32 p1 = bool_b3_pre19(x2, 1u); \
if (bool_b3_post18(x2, p1, c14L0_3, c14R0_3, &(C1))) ok3_0 |= (B1); \
if (bool_b3_post18(x2, p1, c14L1_3, c14R1_3, &(D1))) ok3_1 |= (B1); \
} \
} while (0)
if ((ok1_m >> 0u) & 1u) Q_B3(k0, g_p0_w19_v0, c0, c1, d0, d1, 1u,   2u);
if ((ok1_m >> 1u) & 1u) Q_B3(k1, g_p0_w19_v2, c2, c3, d2, d3, 4u,   8u);
if ((ok1_m >> 2u) & 1u) Q_B3(k2, g_p0_w19_v4, c4, c5, d4, d5, 16u,  32u);
if ((ok1_m >> 3u) & 1u) Q_B3(k3, g_p0_w19_v6, c6, c7, d6, d7, 64u, 128u);
#undef Q_B3
if (!bool_any8(ok3_0 | ok3_1)) return;
g_out_b3 = bool_inc10(g_out_b3);
u32 f29 = 0u, cur_wb = wb27, cur_bd = bd27;
do {
if (f29) {
u32 nwb = wb27 ^ g_p0_whi4;
u32 neL = bool_sub_top3(g_p1_CE16L_o, nwb, eL, wb27), neR = bool_sub_top3(g_p1_CE16R_o, nwb, eR, wb27);
u32 naL = bool_sub_lhs_top3(neL, g_p1_T1_16_L, aL, eL), naR = bool_sub_lhs_top3(neR, g_p1_T1_16_R, aR, eR);
u32 ns1L = bool_s1_upd_top3(s1L, neL, eL), ns1R = bool_s1_upd_top3(s1R, neR, eR);
u32 ns0L = bool_s0_upd_top3(s0L, naL, aL), ns0R = bool_s0_upd_top3(s0R, naR, aR);
cur_wb = nwb; cur_bd = bool_bd_add5_4_16(g_p1_bd_o, ns1L, ns1R, ns0R, ns0L, cy4_27, bd27);
}
g_o_w20_base = cur_wb; g_hi17_valid = 0u; g_bd_lo = cur_bd;
u32 bh = 0u;
do {
u32 m_cur = bh ? ok3_1 : ok3_0;
if (bool_any8(m_cur)) {
g_cur_br18 = bh;
g_lo_c14L = bh ? g_lo_c14L1 : g_lo_c14L0;
g_lo_c14R = bh ? g_lo_c14R1 : g_lo_c14R0;
phase1_run_b4_half(m_cur, bh?d0:c0, bh?d1:c1, bh?d2:c2, bh?d3:c3, bh?d4:c4, bh?d5:c5, bh?d6:c6, bh?d7:c7);
}
bh = bool_not1(bh);
} while (bh);
f29 = bool_not1(f29);
} while (f29);
}
LOCAL_NOINLINE void phase1_run_4coset(u32 wb0, u32 bd0, u32 cy2_0, u32 cy4_0,
u32 eL, u32 eR, u32 aL, u32 aR, u32 s1L, u32 s1R, u32 s0L, u32 s0R) {
u32 ok1_m = 0u, k0=0u, k1=0u, k2=0u, k3=0u, x0;
g_bd_lo = bd0;
if (bool_slice1_b0(g_p0_w19_v0, &x0)) { TICK_PAIR(); if (sl_lo_1(g_p0_w19_v0, x0, &k0)) ok1_m |= 1u; if (sl_lo_1(g_p0_w19_v2, x0, &k1)) ok1_m |= 2u; }
if (bool_slice1_b0(g_p0_w19_v4, &x0)) { TICK_PAIR(); if (sl_lo_1(g_p0_w19_v4, x0, &k2)) ok1_m |= 4u; if (sl_lo_1(g_p0_w19_v6, x0, &k3)) ok1_m |= 8u; }
if (!bool_any4(ok1_m)) return;
g_out_b1 = bool_inc9(g_out_b1);
u32 f27 = 0u, c_wb = wb0, c_bd = bd0, c_cy4 = cy4_0;
u32 c_eL = eL, c_eR = eR, c_aL = aL, c_aR = aR, c_s1L = s1L, c_s1R = s1R, c_s0L = s0L, c_s0R = s0R;
do {
if (f27) {
u32 nwb = wb0 ^ g_p0_whi3;
u32 neL = bool_sub_top5(g_p1_CE16L_o, nwb, eL, wb0), neR = bool_sub_top5(g_p1_CE16R_o, nwb, eR, wb0);
u32 naL = bool_sub_lhs_top5(neL, g_p1_T1_16_L, aL, eL), naR = bool_sub_lhs_top5(neR, g_p1_T1_16_R, aR, eR);
u32 ns1L = bool_s1_upd_top5(s1L, neL, eL), ns1R = bool_s1_upd_top5(s1R, neR, eR);
u32 ns0L = bool_s0_upd_top5(s0L, naL, aL), ns0R = bool_s0_upd_top5(s0R, naR, aR);
bd17_t b27 = bool_bd_add5_2_16(g_p1_bd_o, ns1L, ns1R, ns0R, ns0L, cy2_0, bd0);
c_wb = nwb; c_bd = b27.bd; c_cy4 = b27.cy4; c_eL = neL; c_eR = neR; c_aL = naL; c_aR = naR;
c_s1L = ns1L; c_s1R = ns1R; c_s0L = ns0L; c_s0R = ns0R;
}
phase1_run_2coset(c_wb, c_bd, c_cy4, c_eL, c_eR, c_aL, c_aR, c_s1L, c_s1R, c_s0L, c_s0R, ok1_m, k0, k1, k2, k3);
f27 = bool_not1(f27);
} while (f27);
}
#undef TICK_PAIR
#undef TICK_EX1
LOCAL_NOINLINE u32 phase1_eval_outer(u256_t r) {
u32 u0=(u32)r.w0, u1=(u32)(r.w0>>32u), u2=(u32)r.w1, u3=(u32)(r.w1>>32u), u4=(u32)r.w2, u5=(u32)(r.w2>>32u);
u32 A20  = (u0 & g_p0_u0_clr) | g_p0_ring_apm;
u32 db   = u1 & ~g_p0_m_a20; u32 AL19 = db | g_p0_a1_20, AR19 = db | g_p0_a2_20;
u32 gb   = u2 & g_p0_u2_clr; u32 EL20 = gb | g_p0_e1_21, ER20 = gb | g_p0_e2_21;
u32 ER18 = u4 | g_p0_cg4m, EL18 = ER18 + g_p0_de19;
u32 hb   = ((u3 & ~g_p0_pin_b16) | (EL18 & g_p0_pin_b16)) & ~g_p0_m_e20; u32 EL19 = hb | g_p0_e1_20, ER19 = hb;
u32 AL18 = (u5 & ~g_p0_pin_b16) | (AL19 & g_p0_pin_b16), AR18 = AL18 ^ B31_DK;
u32 A21=g_p0_a21, E21=g_p0_e21, KW21L=g_p0_kw21L, KW21R=g_p0_kw21R;
u32 K20R=g_p0_k20R, K19R=g_p0_k19R, KW18L0=g_p0_kw18L0, KW18R0=g_p0_kw18R0, KW18L1=g_p0_kw18L1, KW18R1=g_p0_kw18R1;
u32 a21s = A21 - bool_S0_64(A20);
u32 T21L = a21s - MAJ(A20, AL19, AL18), T21R = a21s - MAJ(A20, AR19, AR18);
u32 AL17 = E21 - T21L, AR17 = E21 - T21R;
u32 T20L = A20 - bool_S0_64(AL19) - MAJ(AL19, AL18, AL17), T20R = A20 - bool_S0_64(AR19) - MAJ(AR19, AR18, AR17);
u32 AL16 = EL20 - T20L, AR16 = ER20 - T20R;
u32 T19L = AL19 - bool_S0_64(AL18) - MAJ(AL18, AL17, AL16), T19R = AR19 - bool_S0_64(AR18) - MAJ(AR18, AR17, AR16);
u32 AL15 = EL19 - T19L, AR15 = ER19 - T19R;
u32 T18L = AL18 - bool_S0_64(AL17) - MAJ(AL17, AL16, AL15), T18R = AR18 - bool_S0_64(AR17) - MAJ(AR17, AR16, AR15);
u32 EL17 = T21L - bool_S1_64(EL20) - CH(EL20, EL19, EL18) - KW21L;
u32 ER17 = T21R - bool_S1_64(ER20) - CH(ER20, ER19, ER18) - KW21R;
u32 AL14 = EL18 - T18L, AR14 = ER18 - T18R;
u32 T17L = AL17 - bool_S0_64(AL16) - MAJ(AL16, AL15, AL14), T17R = AR17 - bool_S0_64(AR16) - MAJ(AR16, AR15, AR14);
u32 AL13 = EL17 - T17L, AR13 = ER17 - T17R;
u32 T16L = AL16 - bool_S0_64(AL15) - MAJ(AL15, AL14, AL13), T16R = AR16 - bool_S0_64(AR15) - MAJ(AR15, AR14, AR13);
u32 CE16L_o = T20L - bool_S1_64(EL19) - CH(EL19, EL18, EL17) - SHA256_K_20;
u32 CE16R_o = T20R - bool_S1_64(ER19) - CH(ER19, ER18, ER17) - K20R;
u32 T15sL = AL15 - bool_S0_64(AL14), T15sR = AR15 - bool_S0_64(AR14);
u32 c15sL = T19L - SHA256_K_19 - bool_S1_64(EL18) - (EL18 & EL17);
u32 c15sR = T19R - K19R - bool_S1_64(ER18) - (ER18 & ER17);
u32 ne18L = ~EL18, ne18R = ~ER18;
u32 c14sL0 = T18L - KW18L0 - bool_S1_64(EL17), c14sR0 = T18R - KW18R0 - bool_S1_64(ER17);
u32 c14sL1 = T18L - KW18L1 - bool_S1_64(EL17), c14sR1 = T18R - KW18R1 - bool_S1_64(ER17);
u32 bA10sL = bool_S0_64(AL13) - AL14, bA10sR = bool_S0_64(AR13) - AR14;
u32 bd_o   = (T17R - T17L) - g_p0_dw17p9 - (AR13 - AL13);
g_p1_AL14=AL14;g_p1_AR14=AR14;g_p1_AL13=AL13;g_p1_AR13=AR13;g_p1_EL17=EL17;g_p1_ER17=ER17;
g_p1_T1_17_L=T17L;g_p1_T1_17_R=T17R;g_p1_T1_16_L=T16L;g_p1_T1_16_R=T16R;
g_p1_CE16L_o=CE16L_o;g_p1_CE16R_o=CE16R_o;g_p1_T15sL=T15sL;g_p1_T15sR=T15sR;
g_p1_c15sL=c15sL;g_p1_c15sR=c15sR;g_p1_ne18L=ne18L;g_p1_ne18R=ne18R;g_p1_ne17L=~EL17;g_p1_ne17R=~ER17;
g_p1_c14sL0=c14sL0;g_p1_c14sR0=c14sR0;g_p1_c14sL1=c14sL1;g_p1_c14sR1=c14sR1;
g_p1_bA10sL=bA10sL;g_p1_bA10sR=bA10sR;g_p1_bd_o=bd_o;
g_out_b1=0u;g_out_b3=0u;g_out_b17=0u;g_out_quad=0u;g_out_pair_lo=1u;g_out_pair_hi=0u;g_out_ex1_lo=1u;g_out_ex1_hi=0u;g_out_eq18=0u;
for (u32 il = 0u; il < 32u && g_p1_found_core == 0u; il++) {
u32 w_low = g_p0_w20_l
^ ((0u - (il & 1u)) & g_p0_wlow0)
^ ((0u - ((il >> 1u) & 1u)) & g_p0_wlow1)
^ ((0u - ((il >> 2u) & 1u)) & g_p0_wlow2)
^ ((0u - ((il >> 3u) & 1u)) & g_p0_wlow3)
^ ((0u - ((il >> 4u) & 1u)) & g_p0_wlow4);
u32 eL0 = CE16L_o - w_low, eR0 = CE16R_o - w_low;
u32 aL0 = eL0 - T16L,      aR0 = eR0 - T16R;
u32 aaL = AL13 & aL0,      axL = AL13 ^ aL0, aaR = AR13 & aR0, axR = AR13 ^ aR0;
u32 T15L = T15sL - (aaL ^ (axL & AL14)), T15R = T15sR - (aaR ^ (axR & AR14));
u32 c15L = c15sL - (ne18L & eL0), c15R = c15sR - (ne18R & eR0);
u32 e17L = EL17 & eL0, e17R = ER17 & eR0;
g_lo_c15L=c15L;g_lo_c15R=c15R;g_lo_c11L=c15L-T15L;g_lo_c11R=c15R-T15R;
g_lo_c14L0=c14sL0-e17L;g_lo_c14R0=c14sR0-e17R;g_lo_c14L1=c14sL1-e17L;g_lo_c14R1=c14sR1-e17R;
g_lo_bA10L=bA10sL+aaL;g_lo_bA10R=bA10sR+aaR;g_lo_axL=axL;g_lo_axR=axR;
g_lo_e16L=eL0;g_lo_e16R=eR0;g_lo_a12L=aL0;g_lo_a12R=aR0;
u32 s1L0 = bool_S1_64(eL0) & 0x1FFFFu, s1R0 = bool_S1_64(eR0) & 0x1FFFFu;
u32 s0L0 = bool_S0_64(aL0) & 0x1FFFFu, s0R0 = bool_S0_64(aR0) & 0x1FFFFu;
bd17_t b0 = bool_bd_add5_0_16(bd_o, s1L0, s1R0, s0R0, s0L0);
u32 f17 = 0u, w17 = w_low, eL17 = eL0, eR17 = eR0, aL17 = aL0, aR17 = aR0;
u32 s1L17 = s1L0, s1R17 = s1R0, s0L17 = s0L0, s0R17 = s0R0; bd17_t b17 = b0;
do {
if (f17) {
w17 = w_low ^ g_p0_whi0;
eL17 = bool_sub_top15(CE16L_o, w17, eL0, w_low); eR17 = bool_sub_top15(CE16R_o, w17, eR0, w_low);
aL17 = bool_sub_lhs_top15(eL17, T16L, aL0, eL0); aR17 = bool_sub_lhs_top15(eR17, T16R, aR0, eR0);
s1L17 = bool_S1_lo17(eL17); s1R17 = bool_S1_lo17(eR17); s0L17 = bool_S0_lo17(aL17); s0R17 = bool_S0_lo17(aR17);
b17 = bool_bd_add5_0_16(bd_o, s1L17, s1R17, s0R17, s0L17);
}
u32 f18 = 0u, w18 = w17, eL18 = eL17, eR18 = eR17, aL18 = aL17, aR18 = aR17;
u32 s1L18 = s1L17, s1R18 = s1R17, s0L18 = s0L17, s0R18 = s0R17; bd17_t b18 = b17;
do {
if (f18) {
w18 = w17 ^ g_p0_whi1;
eL18 = bool_sub_top14(CE16L_o, w18, eL17, w17); eR18 = bool_sub_top14(CE16R_o, w18, eR17, w17);
aL18 = bool_sub_lhs_top14(eL18, T16L, aL17, eL17); aR18 = bool_sub_lhs_top14(eR18, T16R, aR17, eR17);
s1L18 = bool_S1_lo17(eL18); s1R18 = bool_S1_lo17(eR18); s0L18 = bool_S0_lo17(aL18); s0R18 = bool_S0_lo17(aR18);
b18 = bool_bd_add5_0_16(bd_o, s1L18, s1R18, s0R18, s0L18);
}
u32 f25 = 0u, w25 = w18, eL25 = eL18, eR25 = eR18, aL25 = aL18, aR25 = aR18;
u32 s1L25 = s1L18, s1R25 = s1R18, s0L25 = s0L18, s0R25 = s0R18; bd17_t b25 = b18;
do {
if (f25) {
w25 = w18 ^ g_p0_whi2;
eL25 = bool_sub_top7(CE16L_o, w25, eL18, w18); eR25 = bool_sub_top7(CE16R_o, w25, eR18, w18);
aL25 = bool_sub_lhs_top7(eL25, T16L, aL18, eL18); aR25 = bool_sub_lhs_top7(eR25, T16R, aR18, eR18);
s1L25 = bool_s1_upd_top7(s1L18, eL25, eL18);   s1R25 = bool_s1_upd_top7(s1R18, eR25, eR18);
s0L25 = bool_s0_upd_top7(s0L18, aL25, aL18);   s0R25 = bool_s0_upd_top7(s0R18, aR25, aR18);
b25 = bool_bd_add5_0_16(bd_o, s1L25, s1R25, s0R25, s0L25);
}
phase1_run_4coset(w25, b25.bd, b25.cy2, b25.cy4, eL25, eR25, aL25, aR25, s1L25, s1R25, s0L25, s0R25);
f25 = bool_not1(f25);
} while (f25);
f18 = bool_not1(f18);
} while (f18);
f17 = bool_not1(f17);
} while (f17);
}
return g_p1_found_core;
}
LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
g_sub_b1=0ULL;g_sub_b3=0ULL;g_sub_b17=0ULL;g_sub_quad=0ULL;g_sub_pair_hi=0ULL;g_sub_ex1_hi=0ULL;g_sub_eq18=0ULL;
for (u32 oa = 0u; oa < P1_SUB_OUT_A; oa++) {
for (u32 ob = 0u; ob < P1_SUB_OUT_B; ob++) {
for (u32 oc = 0u; oc < P1_SUB_OUT_C; oc++) {
u256_t r = sha256_ctr_rng_256();
if (phase1_eval_outer(r)) return 1u;
g_sub_b1      = g_sub_b1      + (u64)g_out_b1;
g_sub_b3      = g_sub_b3      + (u64)g_out_b3;
g_sub_b17     = g_sub_b17     + (u64)g_out_b17;
g_sub_quad    = g_sub_quad    + (u64)g_out_quad;
g_sub_pair_hi = g_sub_pair_hi + (u64)g_out_pair_hi + 1ULL;
g_sub_ex1_hi  = g_sub_ex1_hi  + (u64)g_out_ex1_hi  + 1ULL;
g_sub_eq18    = g_sub_eq18    + (u64)g_out_eq18;
if (g_sub_b1 >= P1_SUB_CAP_B1 || g_sub_b3 >= P1_SUB_CAP_B3 || g_sub_b17 >= P1_SUB_CAP_B17 || g_sub_quad >= P1_SUB_CAP_QUAD || g_sub_pair_hi >= P1_SUB_CAP_PAIR_HI || g_sub_ex1_hi >= P1_SUB_CAP_EX1_HI || g_sub_eq18 >= P1_SUB_CAP_EQ18) return 0u;
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 phase1_run_midwindow(void) {
g_mid_bw17_pass = 0ULL; g_mid_ext17_iters = 0ULL; g_mid_n_r17 = 0ULL; g_mid_bw16_pass = 0ULL;
for (u32 ms = 0u; ms < P1_MID_SUBS; ms++) {
if (phase1_run_subwindow()) return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 phase1_run_window(void) {
g_p1_found_core = 0u;
g_win_n_r16 = 0ULL; g_win_bw15_pass = 0ULL; g_win_n_r15 = 0ULL; g_win_n_r14 = 0ULL; g_win_n_r13 = 0ULL;
for (u32 mh = 0u; mh < P1_WIN_MID_HI; mh++) {
for (u32 ml = 0u; ml < P1_WIN_MID_LO; ml++) {
if (phase1_run_midwindow()) return 1u;
}
}
return 0u;
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
const u64 p1_lim_hi = P1_G_WIN_HI, p1_lim_lo = P1_G_WIN_LO;
u64 p1_hi = 0ULL, p1_lo = 0ULL;
while (p1_hi < p1_lim_hi || (p1_hi == p1_lim_hi && p1_lo < p1_lim_lo)) {
if (phase1_run_window()) return 1u;
p1_lo = p1_lo + 1ULL;
if (p1_lo == 0ULL) p1_hi = p1_hi + 1ULL;
}
return (g_ncores > 0u) ? 1u : 0u;
}
typedef struct {
u64 a_l0,a_l1,a_l2,a_l3,a_l4,a_l5,e_l0,e_l1,e_l2,e_l3,e_l4,e_l5,ae_z0,ae_z1,ae_z2,a3e1,ce28,bl28;
u32 e_hi_top4,d_hi_top4,d_hi_lo6,e_hi_lo6;
} r45v8_p2k6_t;
typedef struct {
u64 MR0,MR1,MR2,MR3,MR4,MR5,MR6,MR7,MR8,MR9,MR10,MR11,MR12,e28,e29,e30,e31,al0_uh3;
u32 uh;
} r45v8_p2uh_t;
typedef struct {
u32 p0K,p1K,K_sc,R_c,pk,pkr,sc12,p0_c,p1_c,e0_lo16,d_lo16;
} r45v8_p2jo_t;
typedef struct {
u64 h_z0j,h_z1j,h_z2j,cc3,c3,cc3_c3_kr3,a3_j,a4_j,a5_j,u10_j,a11_j,e11_j,a3e1_12;
} r45v8_p2jh_t;
LOCAL_NOINLINE r45v8_p2k6_t prep_p2_k6_cv1(u32 d_hi_seg, u32 e_hi_seg) {
r45v8_p2k6_t P;
u64 a0=0ULL,a1=0ULL,a2=0ULL,a3=0ULL,a4=0ULL,a5=0ULL,e0=0ULL,e1=0ULL,e2=0ULL,e3=0ULL,e4=0ULL,e5=0ULL,ce28=0ULL,bl28=0ULL;
u32 d_hi_lo6 = d_hi_seg & 63u, e_hi_lo6 = e_hi_seg & 63u;
for (u32 step = 0u; step < 64u; step++) {
u32 lp = 63u - step, l = (d_hi_lo6 - lp) & 63u, el = e_hi_lo6 + l;
a0=(a0<<1u)|(u64)((l>>0u)&1u); a1=(a1<<1u)|(u64)((l>>1u)&1u); a2=(a2<<1u)|(u64)((l>>2u)&1u);
a3=(a3<<1u)|(u64)((l>>3u)&1u); a4=(a4<<1u)|(u64)((l>>4u)&1u); a5=(a5<<1u)|(u64)((l>>5u)&1u);
e0=(e0<<1u)|(u64)((el>>0u)&1u); e1=(e1<<1u)|(u64)((el>>1u)&1u); e2=(e2<<1u)|(u64)((el>>2u)&1u);
e3=(e3<<1u)|(u64)((el>>3u)&1u); e4=(e4<<1u)|(u64)((el>>4u)&1u); e5=(e5<<1u)|(u64)((el>>5u)&1u);
ce28=(ce28<<1u)|((el>=64u)?1ULL:0ULL); bl28=(bl28<<1u)|((lp>d_hi_lo6)?1ULL:0ULL);
}
P.a_l0=a0; P.a_l1=a1; P.a_l2=a2; P.a_l3=a3; P.a_l4=a4; P.a_l5=a5;
P.e_l0=e0; P.e_l1=e1; P.e_l2=e2; P.e_l3=e3; P.e_l4=e4; P.e_l5=e5;
P.ae_z0=a0^e3; P.ae_z1=a1^e4; P.ae_z2=a2^e5; P.a3e1=a3^e1; P.ce28=ce28; P.bl28=bl28;
P.e_hi_top4=e_hi_seg>>6u; P.d_hi_top4=d_hi_seg>>6u; P.d_hi_lo6=d_hi_lo6; P.e_hi_lo6=e_hi_lo6;
return P;
}
ALWAYS_INLINE u32 inv_s0_top4_lo13(u32 d4) {
u32 r = 0u;
if ((d4 >> 0u) & 1u) r ^= 0x0274u;
if ((d4 >> 1u) & 1u) r ^= 0x1dcdu;
if ((d4 >> 2u) & 1u) r ^= 0x1f73u;
if ((d4 >> 3u) & 1u) r ^= 0x1ee6u;
return r;
}
ALWAYS_INLINE r45v8_p2uh_t prep_p2_uh(r45v8_p2k6_t P, u32 uh) {
#define W64(b) (((b)&1u)?~0ULL:0ULL)
r45v8_p2uh_t U; U.uh = uh;
u32 d28_0 = (P.d_hi_top4 - uh) & 15u, d28_1 = (d28_0 - 1u) & 15u;
u32 r_u0 = inv_s0_top4_lo13(d28_0), r_diff = r_u0 ^ inv_s0_top4_lo13(d28_1);
U.MR0 = (0x5AA5A55A5AA5A55AULL ^ W64(r_u0 >> 0u)) ^ (P.bl28 & W64(r_diff >> 0u));
U.MR1 = (0x9966669966999966ULL ^ W64(r_u0 >> 1u)) ^ (P.bl28 & W64(r_diff >> 1u));
U.MR2 = (0xC33CC33CC33CC33CULL ^ W64(r_u0 >> 2u)) ^ (P.bl28 & W64(r_diff >> 2u));
U.MR3 = (0x55AAAA55AA5555AAULL ^ W64(r_u0 >> 3u)) ^ (P.bl28 & W64(r_diff >> 3u));
U.MR4 = (0xCCCC33333333CCCCULL ^ W64(r_u0 >> 4u)) ^ (P.bl28 & W64(r_diff >> 4u));
U.MR5 = (0x55AAAA55AA5555AAULL ^ W64(r_u0 >> 5u)) ^ (P.bl28 & W64(r_diff >> 5u));
U.MR6 = (0x6969969669699696ULL ^ W64(r_u0 >> 6u)) ^ (P.bl28 & W64(r_diff >> 6u));
U.MR7 = (0x9966996699669966ULL ^ W64(r_u0 >> 7u)) ^ (P.bl28 & W64(r_diff >> 7u));
U.MR8 = (0x3CC33CC3C33CC33CULL ^ W64(r_u0 >> 8u)) ^ (P.bl28 & W64(r_diff >> 8u));
U.MR9 = (0xF00F0FF0F00F0FF0ULL ^ W64(r_u0 >> 9u)) ^ (P.bl28 & W64(r_diff >> 9u));
U.MR10 = (0x5AA5A55A5AA5A55AULL ^ W64(r_u0 >> 10u)) ^ (P.bl28 & W64(r_diff >> 10u));
U.MR11 = (0xCCCCCCCCCCCCCCCCULL ^ W64(r_u0 >> 11u)) ^ (P.bl28 & W64(r_diff >> 11u));
U.MR12 = (0x0FF0F00FF00F0FF0ULL ^ W64(r_u0 >> 12u)) ^ (P.bl28 & W64(r_diff >> 12u));
u32 eu = (P.e_hi_top4 + uh) & 15u;
u64 e28 = P.ce28 ^ W64(eu>>0u), c29 = P.ce28 & W64(eu>>0u);
u64 e29 = c29 ^ W64(eu>>1u), c30 = c29 & W64(eu>>1u);
u64 e30 = c30 ^ W64(eu>>2u), c31 = c30 & W64(eu>>2u);
u64 e31 = c31 ^ W64(eu>>3u);
U.e28=e28; U.e29=e29; U.e30=e30; U.e31=e31; U.al0_uh3 = P.a_l0 ^ W64(uh>>3u);
#undef W64
return U;
}
ALWAYS_INLINE r45v8_p2jo_t bool_jo_prep_13b(u32 j,u32 E_z,u32 D_z,u32 ab,u32 axb,u32 cv5,u32 exf,u32 c_w1_p4) {
u32 e0=(E_z&1u)^(j&1u), ec1=(E_z&1u)&(j&1u); u32 ex1=((E_z>>1u)&1u)^((j>>1u)&1u),e1=ex1^ec1,ec2=(((E_z>>1u)&1u)&((j>>1u)&1u))|(ex1&ec1); u32 ex2=((E_z>>2u)&1u)^((j>>2u)&1u),e2=ex2^ec2,ec3=(((E_z>>2u)&1u)&((j>>2u)&1u))|(ex2&ec2);
u32 ex3=((E_z>>3u)&1u)^((j>>3u)&1u),e3=ex3^ec3,ec4=(((E_z>>3u)&1u)&((j>>3u)&1u))|(ex3&ec3); u32 ex4=((E_z>>4u)&1u)^((j>>4u)&1u),e4=ex4^ec4,ec5=(((E_z>>4u)&1u)&((j>>4u)&1u))|(ex4&ec4);
u32 ex5=((E_z>>5u)&1u)^((j>>5u)&1u),e5=ex5^ec5,ec6=(((E_z>>5u)&1u)&((j>>5u)&1u))|(ex5&ec5); u32 ex6=((E_z>>6u)&1u)^((j>>6u)&1u),e6=ex6^ec6,ec7=(((E_z>>6u)&1u)&((j>>6u)&1u))|(ex6&ec6);
u32 ex7=((E_z>>7u)&1u)^((j>>7u)&1u),e7=ex7^ec7,ec8=(((E_z>>7u)&1u)&((j>>7u)&1u))|(ex7&ec7); u32 ex8=((E_z>>8u)&1u)^((j>>8u)&1u),e8=ex8^ec8,ec9=(((E_z>>8u)&1u)&((j>>8u)&1u))|(ex8&ec8);
u32 ex9=((E_z>>9u)&1u)^((j>>9u)&1u),e9=ex9^ec9,ec10=(((E_z>>9u)&1u)&((j>>9u)&1u))|(ex9&ec9); u32 ex10=((E_z>>10u)&1u)^((j>>10u)&1u),e10=ex10^ec10,ec11=(((E_z>>10u)&1u)&((j>>10u)&1u))|(ex10&ec10);
u32 ex11=((E_z>>11u)&1u)^((j>>11u)&1u),e11=ex11^ec11,ec12=(((E_z>>11u)&1u)&((j>>11u)&1u))|(ex11&ec11); u32 ex12=((E_z>>12u)&1u)^((j>>12u)&1u),e12=ex12^ec12,ec13=(((E_z>>12u)&1u)&((j>>12u)&1u))|(ex12&ec12);
u32 ex13=((E_z>>13u)&1u)^((j>>13u)&1u),e13=ex13^ec13,ec14=(((E_z>>13u)&1u)&((j>>13u)&1u))|(ex13&ec13); u32 ex14=((E_z>>14u)&1u)^((j>>14u)&1u),e14=ex14^ec14,ec15=(((E_z>>14u)&1u)&((j>>14u)&1u))|(ex14&ec14);
u32 e15=(((E_z>>15u)&1u)^((j>>15u)&1u))^ec15; u32 d0=(D_z&1u)^(j&1u), db1=((D_z&1u)^1u)&(j&1u); u32 dx1=((D_z>>1u)&1u)^db1,d1=dx1^((j>>1u)&1u),db2=db1^((dx1^1u)&(((j>>1u)&1u)^db1));
u32 dx2=((D_z>>2u)&1u)^db2,d2=dx2^((j>>2u)&1u),db3=db2^((dx2^1u)&(((j>>2u)&1u)^db2)); u32 dx3=((D_z>>3u)&1u)^db3,d3=dx3^((j>>3u)&1u),db4=db3^((dx3^1u)&(((j>>3u)&1u)^db3));
u32 dx4=((D_z>>4u)&1u)^db4,d4=dx4^((j>>4u)&1u),db5=db4^((dx4^1u)&(((j>>4u)&1u)^db4)); u32 dx5=((D_z>>5u)&1u)^db5,d5=dx5^((j>>5u)&1u),db6=db5^((dx5^1u)&(((j>>5u)&1u)^db5));
u32 dx6=((D_z>>6u)&1u)^db6,d6=dx6^((j>>6u)&1u),db7=db6^((dx6^1u)&(((j>>6u)&1u)^db6)); u32 dx7=((D_z>>7u)&1u)^db7,d7=dx7^((j>>7u)&1u),db8=db7^((dx7^1u)&(((j>>7u)&1u)^db7));
u32 dx8=((D_z>>8u)&1u)^db8,d8=dx8^((j>>8u)&1u),db9=db8^((dx8^1u)&(((j>>8u)&1u)^db8)); u32 dx9=((D_z>>9u)&1u)^db9,d9=dx9^((j>>9u)&1u),db10=db9^((dx9^1u)&(((j>>9u)&1u)^db9));
u32 dx10=((D_z>>10u)&1u)^db10,d10=dx10^((j>>10u)&1u),db11=db10^((dx10^1u)&(((j>>10u)&1u)^db10)); u32 dx11=((D_z>>11u)&1u)^db11,d11=dx11^((j>>11u)&1u),db12=db11^((dx11^1u)&(((j>>11u)&1u)^db11));
u32 dx12=((D_z>>12u)&1u)^db12,d12=dx12^((j>>12u)&1u),db13=db12^((dx12^1u)&(((j>>12u)&1u)^db12)); u32 dx13=((D_z>>13u)&1u)^db13,d13=dx13^((j>>13u)&1u),db14=db13^((dx13^1u)&(((j>>13u)&1u)^db13));
u32 dx14=((D_z>>14u)&1u)^db14,d14=dx14^((j>>14u)&1u),db15=db14^((dx14^1u)&(((j>>14u)&1u)^db14)); u32 d15=(((D_z>>15u)&1u)^db15)^((j>>15u)&1u); u32 p0_0=(((j>>2u)&1u)^((j>>13u)&1u))^1u;
u32 p0_1=(((j>>3u)&1u)^((j>>14u)&1u))^1u; u32 p0_2=(((j>>4u)&1u)^((j>>15u)&1u))^1u; u32 p0_3=(((j>>5u)&1u))^1u;
u32 p0_4=(((j>>6u)&1u))^1u; u32 p0_5=(((j>>7u)&1u))^1u; u32 p0_6=(((j>>8u)&1u))^1u;
u32 p0_7=(((j>>9u)&1u))^1u; u32 p0_8=(((j>>10u)&1u))^1u; u32 p0_9=(((j>>11u)&1u))^1u;
u32 p0_10=(((j>>12u)&1u)^((j>>0u)&1u))^1u; u32 p0_11=(((j>>13u)&1u)^((j>>1u)&1u))^1u; u32 p0_12=(((j>>14u)&1u)^((j>>2u)&1u))^1u;
u32 p1_0=(e6^e11)^1u; u32 p1_1=(e7^e12)^1u; u32 p1_2=(e8^e13)^1u;
u32 p1_3=(e9^e14)^1u; u32 p1_4=(e10^e15)^1u; u32 p1_5=(e11)^1u;
u32 p1_6=(e12)^1u; u32 p1_7=(e13^e0)^1u; u32 p1_8=(e14^e1)^1u;
u32 p1_9=(e15^e2)^1u; u32 p1_10=(e3)^1u; u32 p1_11=(e4)^1u;
u32 p1_12=(e5)^1u; u32 nm0=(((ab>>0u)&1u)^(((axb>>0u)&1u)&((j>>0u)&1u)))^1u; u32 nc0=(((cv5>>0u)&1u)^(((exf>>0u)&1u)&e0))^1u;
u32 nm1=(((ab>>1u)&1u)^(((axb>>1u)&1u)&((j>>1u)&1u)))^1u; u32 nc1=(((cv5>>1u)&1u)^(((exf>>1u)&1u)&e1))^1u; u32 nm2=(((ab>>2u)&1u)^(((axb>>2u)&1u)&((j>>2u)&1u)))^1u;
u32 nc2=(((cv5>>2u)&1u)^(((exf>>2u)&1u)&e2))^1u; u32 nm3=(((ab>>3u)&1u)^(((axb>>3u)&1u)&((j>>3u)&1u)))^1u; u32 nc3=(((cv5>>3u)&1u)^(((exf>>3u)&1u)&e3))^1u;
u32 nm4=(((ab>>4u)&1u)^(((axb>>4u)&1u)&((j>>4u)&1u)))^1u; u32 nc4=(((cv5>>4u)&1u)^(((exf>>4u)&1u)&e4))^1u; u32 nm5=(((ab>>5u)&1u)^(((axb>>5u)&1u)&((j>>5u)&1u)))^1u;
u32 nc5=(((cv5>>5u)&1u)^(((exf>>5u)&1u)&e5))^1u; u32 nm6=(((ab>>6u)&1u)^(((axb>>6u)&1u)&((j>>6u)&1u)))^1u; u32 nc6=(((cv5>>6u)&1u)^(((exf>>6u)&1u)&e6))^1u;
u32 nm7=(((ab>>7u)&1u)^(((axb>>7u)&1u)&((j>>7u)&1u)))^1u; u32 nc7=(((cv5>>7u)&1u)^(((exf>>7u)&1u)&e7))^1u; u32 nm8=(((ab>>8u)&1u)^(((axb>>8u)&1u)&((j>>8u)&1u)))^1u;
u32 nc8=(((cv5>>8u)&1u)^(((exf>>8u)&1u)&e8))^1u; u32 nm9=(((ab>>9u)&1u)^(((axb>>9u)&1u)&((j>>9u)&1u)))^1u; u32 nc9=(((cv5>>9u)&1u)^(((exf>>9u)&1u)&e9))^1u;
u32 nm10=(((ab>>10u)&1u)^(((axb>>10u)&1u)&((j>>10u)&1u)))^1u; u32 nc10=(((cv5>>10u)&1u)^(((exf>>10u)&1u)&e10))^1u; u32 nm11=(((ab>>11u)&1u)^(((axb>>11u)&1u)&((j>>11u)&1u)))^1u;
u32 nc11=(((cv5>>11u)&1u)^(((exf>>11u)&1u)&e11))^1u; u32 nm12=(((ab>>12u)&1u)^(((axb>>12u)&1u)&((j>>12u)&1u)))^1u; u32 nc12=(((cv5>>12u)&1u)^(((exf>>12u)&1u)&e12))^1u;
u32 kt0=((c_w1_p4>>0u)&1u)^nm0,ks0=kt0^nc0,kc1=(((c_w1_p4>>0u)&1u)&nm0)|(kt0&nc0); u32 kt1=((c_w1_p4>>1u)&1u)^nm1,ks1=kt1^nc1,kc2=(((c_w1_p4>>1u)&1u)&nm1)|(kt1&nc1);
u32 kt2=((c_w1_p4>>2u)&1u)^nm2,ks2=kt2^nc2,kc3=(((c_w1_p4>>2u)&1u)&nm2)|(kt2&nc2); u32 kt3=((c_w1_p4>>3u)&1u)^nm3,ks3=kt3^nc3,kc4=(((c_w1_p4>>3u)&1u)&nm3)|(kt3&nc3);
u32 kt4=((c_w1_p4>>4u)&1u)^nm4,ks4=kt4^nc4,kc5=(((c_w1_p4>>4u)&1u)&nm4)|(kt4&nc4); u32 kt5=((c_w1_p4>>5u)&1u)^nm5,ks5=kt5^nc5,kc6=(((c_w1_p4>>5u)&1u)&nm5)|(kt5&nc5);
u32 kt6=((c_w1_p4>>6u)&1u)^nm6,ks6=kt6^nc6,kc7=(((c_w1_p4>>6u)&1u)&nm6)|(kt6&nc6); u32 kt7=((c_w1_p4>>7u)&1u)^nm7,ks7=kt7^nc7,kc8=(((c_w1_p4>>7u)&1u)&nm7)|(kt7&nc7);
u32 kt8=((c_w1_p4>>8u)&1u)^nm8,ks8=kt8^nc8,kc9=(((c_w1_p4>>8u)&1u)&nm8)|(kt8&nc8); u32 kt9=((c_w1_p4>>9u)&1u)^nm9,ks9=kt9^nc9,kc10=(((c_w1_p4>>9u)&1u)&nm9)|(kt9&nc9);
u32 kt10=((c_w1_p4>>10u)&1u)^nm10,ks10=kt10^nc10,kc11=(((c_w1_p4>>10u)&1u)&nm10)|(kt10&nc10); u32 kt11=((c_w1_p4>>11u)&1u)^nm11,ks11=kt11^nc11,kc12=(((c_w1_p4>>11u)&1u)&nm11)|(kt11&nc11);
u32 ks12=(((c_w1_p4>>12u)&1u)^nm12)^nc12; u32 K0=ks0,K1=ks1^kc1,kr2=ks1&kc1; u32 kx2=ks2^kc2,K2=kx2^kr2,kr3=(ks2&kc2)|(kx2&kr2);
u32 kx3=ks3^kc3,K3=kx3^kr3,kr4=(ks3&kc3)|(kx3&kr3); u32 kx4=ks4^kc4,K4=kx4^kr4,kr5=(ks4&kc4)|(kx4&kr4); u32 kx5=ks5^kc5,K5=kx5^kr5,kr6=(ks5&kc5)|(kx5&kr5);
u32 kx6=ks6^kc6,K6=kx6^kr6,kr7=(ks6&kc6)|(kx6&kr6); u32 kx7=ks7^kc7,K7=kx7^kr7,kr8=(ks7&kc7)|(kx7&kr7); u32 kx8=ks8^kc8,K8=kx8^kr8,kr9=(ks8&kc8)|(kx8&kr8);
u32 kx9=ks9^kc9,K9=kx9^kr9,kr10=(ks9&kc9)|(kx9&kr9); u32 kx10=ks10^kc10,K10=kx10^kr10,kr11=(ks10&kc10)|(kx10&kr10); u32 kx11=ks11^kc11,K11=kx11^kr11,kr12=(ks11&kc11)|(kx11&kr11);
u32 K12=(ks12^kc12)^kr12; u32 is_t0 = d2 ^ d14; u32 is_t1 = d0 ^ d15;
u32 is_t2 = d4 ^ d12; u32 is_t3 = d1 ^ d6; u32 is_t4 = d3 ^ is_t0;
u32 is_t5 = d5 ^ d13; u32 is_t6 = d7 ^ is_t2; u32 is_t7 = d8 ^ is_t1;
u32 is_t8 = d9 ^ is_t3; u32 is_t9 = d11 ^ d15; u32 is_t10 = is_t5 ^ is_t7;
u32 is_t11 = d1 ^ is_t4; u32 is_t12 = d5 ^ d10; u32 is_t13 = d7 ^ d12;
u32 is_t14 = is_t0 ^ is_t6; u32 is_t15 = is_t2 ^ is_t12; u32 rv0 = d3 ^ is_t10;
u32 rv1 = d4 ^ d14 ^ is_t8; u32 rv2 = is_t14; u32 rv3 = d14 ^ is_t1 ^ is_t15;
u32 rv4 = is_t3 ^ is_t5 ^ is_t9; u32 rv5 = d6 ^ is_t4 ^ is_t10 ^ is_t13; u32 rv6 = d10 ^ is_t1 ^ is_t8 ^ is_t13;
u32 rv7 = d0 ^ d11 ^ is_t6 ^ is_t11; u32 rv8 = d8 ^ d10 ^ d13 ^ is_t11; u32 rv9 = d4 ^ d9 ^ is_t4 ^ is_t9;
u32 rv10 = d14 ^ is_t10; u32 rv11 = is_t8 ^ is_t15; u32 rv12 = d6 ^ d13 ^ is_t9 ^ is_t14;
u32 R0=rv0^1u; u32 R1=rv1^1u; u32 R2=rv2;
u32 R3=rv3; u32 R4=rv4^1u; u32 R5=rv5^1u;
u32 R6=rv6; u32 R7=rv7^1u; u32 R8=rv8;
u32 R9=rv9; u32 R10=rv10^1u; u32 R11=rv11^1u;
u32 R12=rv12; u32 p0K0=p0_0^K0, p1K0=p1_0^K0; u32 p0K1=p0_1^K1, p1K1=p1_1^K1;
u32 p0K2=p0_2^K2, p1K2=p1_2^K2; u32 p0K3=p0_3^K3, p1K3=p1_3^K3; u32 p0K4=p0_4^K4, p1K4=p1_4^K4;
u32 p0K5=p0_5^K5, p1K5=p1_5^K5; u32 p0K6=p0_6^K6, p1K6=p1_6^K6; u32 p0K7=p0_7^K7, p1K7=p1_7^K7;
u32 p0K8=p0_8^K8, p1K8=p1_8^K8; u32 p0K9=p0_9^K9, p1K9=p1_9^K9; u32 p0K10=p0_10^K10, p1K10=p1_10^K10;
u32 p0K11=p0_11^K11, p1K11=p1_11^K11; u32 pk1=p0K1^p1_1, pk2=p0K2^p1_2; u32 pkr0=(p0K0^p1_0)^R0, pkr1=pk1^R1, pkr2=pk2^R2, KR3=K3^R3;
u32 sc12=((p0_12^p1_12)^K12)^R12; r45v8_p2jo_t J; J.p0K  = (p0K0<<0u)|(p0K1<<1u)|(p0K2<<2u)|(p0K3<<3u)|(p0K4<<4u)|(p0K5<<5u)|(p0K6<<6u)|(p0K7<<7u)|(p0K8<<8u)|(p0K9<<9u)|(p0K10<<10u)|(p0K11<<11u);
J.p1K  = (p1K0<<0u)|(p1K1<<1u)|(p1K2<<2u)|(p1K3<<3u)|(p1K4<<4u)|(p1K5<<5u)|(p1K6<<6u)|(p1K7<<7u)|(p1K8<<8u)|(p1K9<<9u)|(p1K10<<10u)|(p1K11<<11u); J.K_sc = (K0<<0u)|(K1<<1u)|(K2<<2u)|(K3<<3u)|(K4<<4u)|(K5<<5u)|(K6<<6u)|(K7<<7u)|(K8<<8u)|(K9<<9u)|(K10<<10u)|(K11<<11u)|(K12<<12u);
J.R_c  = (R0<<0u)|(R1<<1u)|(R2<<2u)|(R3<<3u)|(R4<<4u)|(R5<<5u)|(R6<<6u)|(R7<<7u)|(R8<<8u)|(R9<<9u)|(R10<<10u)|(R11<<11u)|(R12<<12u); J.pk   = (pk1<<1u)|(pk2<<2u)|(KR3<<3u);
J.pkr  = pkr0|(pkr1<<1u)|(pkr2<<2u); J.sc12 = sc12; J.p0_c = (p0_0<<0u)|(p0_1<<1u)|(p0_2<<2u)|(p0_3<<3u)|(p0_4<<4u)|(p0_5<<5u);
J.p1_c = (p1_0<<0u)|(p1_1<<1u)|(p1_2<<2u)|(p1_3<<3u)|(p1_4<<4u)|(p1_5<<5u); J.e0_lo16 = (e0<<0u)|(e1<<1u)|(e2<<2u)|(e3<<3u)|(e4<<4u)|(e5<<5u)|(e6<<6u)|(e7<<7u)|(e8<<8u)|(e9<<9u)|(e10<<10u)|(e11<<11u)|(e12<<12u)|(e13<<13u)|(e14<<14u)|(e15<<15u);
J.d_lo16  = (d0<<0u)|(d1<<1u)|(d2<<2u)|(d3<<3u)|(d4<<4u)|(d5<<5u)|(d6<<6u)|(d7<<7u)|(d8<<8u)|(d9<<9u)|(d10<<10u)|(d11<<11u)|(d12<<12u)|(d13<<13u)|(d14<<14u)|(d15<<15u);
return J;
}
ALWAYS_INLINE r45v8_p2jh_t bool_j_hoist_lo13(r45v8_p2k6_t P, r45v8_p2jo_t J) {
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 u0 = P.a_l0 ^ W64(J.p0K >> 0u), v0 = P.e_l3 ^ W64(J.p1K >> 0u);
u64 c1 = (u0 & v0) ^ W64(J.K_sc >> 0u);
u64 u1 = P.a_l1 ^ W64(J.p0K >> 1u), v1 = P.e_l4 ^ W64(J.p1K >> 1u);
u64 cc2 = (u1 & v1) ^ W64(J.K_sc >> 1u), cs1 = P.ae_z1 ^ W64(J.pk >> 1u), c2 = cs1 & c1;
u64 u2 = P.a_l2 ^ W64(J.p0K >> 2u), v2 = P.e_l5 ^ W64(J.p1K >> 2u);
u64 cc3 = (u2 & v2) ^ W64(J.K_sc >> 2u), cs2 = P.ae_z2 ^ W64(J.pk >> 2u);
u64 t2 = cs2 ^ cc2, c3 = (cs2 & cc2) | (t2 & c2);
r45v8_p2jh_t H;
H.h_z0j = P.ae_z0 ^ W64(J.pkr >> 0u);
H.h_z1j = (P.ae_z1 ^ c1) ^ W64(J.pkr >> 1u);
H.h_z2j = ((P.ae_z2 ^ cc2) ^ c2) ^ W64(J.pkr >> 2u);
H.cc3 = cc3; H.c3 = c3; H.cc3_c3_kr3 = (cc3 ^ c3) ^ W64(J.pk >> 3u);
H.a3_j = P.a_l3 ^ W64(J.p0K >> 3u); H.a4_j = P.a_l4 ^ W64(J.p0K >> 4u); H.a5_j = P.a_l5 ^ W64(J.p0K >> 5u);
H.u10_j = P.a_l1 ^ W64(J.p0K >> 10u);
H.a11_j = P.a_l2 ^ W64(J.p0K >> 11u); H.e11_j = P.e_l0 ^ W64(J.p1K >> 11u);
H.a3e1_12 = P.a3e1 ^ W64(J.sc12);
#undef W64
return H;
}
ALWAYS_INLINE u64 bool_r45_v8_k6_lo13_step(r45v8_p2uh_t U, r45v8_p2jo_t J, r45v8_p2jh_t H) {
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 e0 = H.h_z0j ^ U.MR0, e1 = H.h_z1j ^ U.MR1, e2 = H.h_z2j ^ U.MR2;
u64 vp0 = e0 ^ e2, vp1 = e1 ^ e2;
u64 u3 = H.a3_j ^ vp0, v3 = U.e28 ^ W64(J.p1K >> 3u);
u64 uv3 = u3 ^ v3, cc4 = (u3 & v3) ^ W64(J.K_sc >> 3u), cs3 = uv3 ^ W64(J.K_sc >> 3u);
u64 t3 = cs3 ^ H.cc3, c4 = (cs3 & H.cc3) | (t3 & H.c3), e3 = (uv3 ^ H.cc3_c3_kr3) ^ U.MR3;
u64 vp2 = vp0 ^ e3;
u64 u4 = H.a4_j ^ vp1, v4 = U.e29 ^ W64(J.p1K >> 4u);
u64 cc5 = (u4 & v4) ^ W64(J.K_sc >> 4u), cs4 = (u4 ^ v4) ^ W64(J.K_sc >> 4u);
u64 t4 = cs4 ^ cc4, c5 = (cs4 & cc4) | (t4 & c4), e4 = ((t4 ^ c4) ^ U.MR4) ^ W64(J.R_c >> 4u);
u64 vp3 = (e0 ^ e1) ^ e4;
u64 u5 = H.a5_j ^ vp2, v5 = (U.e30 ^ vp0) ^ W64(J.p1K >> 5u);
u64 cc6 = (u5 & v5) ^ W64(J.K_sc >> 5u), cs5 = (u5 ^ v5) ^ W64(J.K_sc >> 5u);
u64 t5 = cs5 ^ cc5, c6 = (cs5 & cc5) | (t5 & c5), e5 = ((t5 ^ c5) ^ U.MR5) ^ W64(J.R_c >> 5u);
u64 vp4 = (vp2 ^ e1) ^ e5, vp5 = (vp1 ^ e4) ^ e5;
u64 r6 = vp3 ^ vp5, r7 = vp1 ^ r6, r8 = vp0 ^ vp4, r9 = vp1 ^ vp5;
u64 u6 = vp3 ^ W64((J.p0K >> 6u) ^ (U.uh >> 0u)), v6 = (vp1 ^ U.e31) ^ W64(J.p1K >> 6u);
u64 cs6 = (u6 ^ v6) ^ W64(J.K_sc >> 6u), ca7 = (u6 & v6) ^ W64(J.K_sc >> 6u);
u64 tt6 = cs6 ^ cc6, sb6 = tt6 ^ c6, cb7 = (cs6 & cc6) | (tt6 & c6);
u64 eq64 = ~((sb6 ^ (r6 ^ U.MR6)) ^ W64(J.R_c >> 6u));
u64 u7 = vp4 ^ W64((J.p0K >> 7u) ^ (U.uh >> 1u)), v7 = vp2 ^ W64(J.p1K >> 7u);
u64 cs7 = (u7 ^ v7) ^ W64(J.K_sc >> 7u), ca8 = (u7 & v7) ^ W64(J.K_sc >> 7u);
u64 tt7 = cs7 ^ ca7, sb7 = tt7 ^ cb7, cb8 = (cs7 & ca7) | (tt7 & cb7);
eq64 = eq64 & ~((sb7 ^ (r7 ^ U.MR7)) ^ W64(J.R_c >> 7u));
u64 u8 = vp5 ^ W64((J.p0K >> 8u) ^ (U.uh >> 2u)), v8 = vp3 ^ W64(J.p1K >> 8u);
u64 cs8 = (u8 ^ v8) ^ W64(J.K_sc >> 8u), ca9 = (u8 & v8) ^ W64(J.K_sc >> 8u);
u64 tt8 = cs8 ^ ca8, sb8 = tt8 ^ cb8, cb9 = (cs8 & ca8) | (tt8 & cb8);
eq64 = eq64 & ~((sb8 ^ (r8 ^ U.MR8)) ^ W64(J.R_c >> 8u));
u64 u9 = U.al0_uh3 ^ W64(J.p0K >> 9u), v9 = vp4 ^ W64(J.p1K >> 9u);
u64 cs9 = (u9 ^ v9) ^ W64(J.K_sc >> 9u), ca10 = (u9 & v9) ^ W64(J.K_sc >> 9u);
u64 tt9 = cs9 ^ ca9, sb9 = tt9 ^ cb9, cb10 = (cs9 & ca9) | (tt9 & cb9);
eq64 = eq64 & ~((sb9 ^ (r9 ^ U.MR9)) ^ W64(J.R_c >> 9u));
u64 v10 = (vp0 ^ vp5) ^ W64(J.p1K >> 10u);
u64 cs10 = (H.u10_j ^ v10) ^ W64(J.K_sc >> 10u), ca11 = (H.u10_j & v10) ^ W64(J.K_sc >> 10u);
u64 tt10 = cs10 ^ ca10, sb10 = tt10 ^ cb10, cb11 = (cs10 & ca10) | (tt10 & cb10);
eq64 = eq64 & ~((sb10 ^ (e0 ^ U.MR10)) ^ W64(J.R_c >> 10u));
u64 v11 = H.e11_j ^ vp1;
u64 cs11 = (H.a11_j ^ v11) ^ W64(J.K_sc >> 11u), ca12 = (H.a11_j & v11) ^ W64(J.K_sc >> 11u);
u64 tt11 = cs11 ^ ca11, sb11 = tt11 ^ cb11, cb12 = (cs11 & ca11) | (tt11 & cb11);
eq64 = eq64 & ~((sb11 ^ ((e1 ^ e3) ^ U.MR11)) ^ W64(J.R_c >> 11u));
u64 diff12 = ((((H.a3e1_12 ^ U.MR12) ^ (vp5 ^ r8)) ^ ca12) ^ cb12);
eq64 = eq64 & ~diff12;
#undef W64
return eq64;
}
ALWAYS_INLINE u32 bool_rec_m_and_lo16(u32 lp,u32 d_hi_lo6,u32 e_hi_lo6,u32 d_hi_top4,u32 e_hi_top4,u32 uh,u32 j,u32 e0_lo16,u32 d_lo16,u32 p0_c,u32 p1_c,u32 K_sc,u32 R_c,u32 ab,u32 axb,u32 cv5,u32 exf,u32 c_w1_p4) {
u32 dl0=(d_hi_lo6>>0u)&1u,dl1=(d_hi_lo6>>1u)&1u,dl2=(d_hi_lo6>>2u)&1u,dl3=(d_hi_lo6>>3u)&1u,dl4=(d_hi_lo6>>4u)&1u,dl5=(d_hi_lo6>>5u)&1u; u32 p0=(lp>>0u)&1u,p1=(lp>>1u)&1u,p2=(lp>>2u)&1u,p3=(lp>>3u)&1u,p4=(lp>>4u)&1u,p5=(lp>>5u)&1u;
u32 l0=dl0^p0,bb1=(dl0^1u)&p0; u32 bx1=dl1^bb1,l1=bx1^p1,bb2=bb1^((bx1^1u)&(p1^bb1)); u32 bx2=dl2^bb2,l2=bx2^p2,bb3=bb2^((bx2^1u)&(p2^bb2));
u32 bx3=dl3^bb3,l3=bx3^p3,bb4=bb3^((bx3^1u)&(p3^bb3)); u32 bx4=dl4^bb4,l4=bx4^p4,bb5=bb4^((bx4^1u)&(p4^bb4)); u32 bx5=dl5^bb5,l5=bx5^p5,bl=bb5^((bx5^1u)&(p5^bb5));
u32 eh0=(e_hi_lo6>>0u)&1u,eh1=(e_hi_lo6>>1u)&1u,eh2=(e_hi_lo6>>2u)&1u,eh3=(e_hi_lo6>>3u)&1u,eh4=(e_hi_lo6>>4u)&1u,eh5=(e_hi_lo6>>5u)&1u; u32 el0=eh0^l0,ac1=eh0&l0;
u32 ax1=eh1^l1,el1=ax1^ac1,ac2=(eh1&l1)|(ax1&ac1); u32 ax2=eh2^l2,el2=ax2^ac2,ac3=(eh2&l2)|(ax2&ac2); u32 ax3=eh3^l3,el3=ax3^ac3,ac4=(eh3&l3)|(ax3&ac3);
u32 ax4=eh4^l4,el4=ax4^ac4,ac5=(eh4&l4)|(ax4&ac4); u32 ax5=eh5^l5,el5=ax5^ac5,cel=(eh5&l5)|(ax5&ac5); u32 dt0=(d_hi_top4>>0u)&1u,dt1=(d_hi_top4>>1u)&1u,dt2=(d_hi_top4>>2u)&1u,dt3=(d_hi_top4>>3u)&1u;
u32 uh0=(uh>>0u)&1u,uh1=(uh>>1u)&1u,uh2=(uh>>2u)&1u,uh3=(uh>>3u)&1u; u32 dx0=dt0^bl,d28_0=dx0^uh0,db1=bl^((dx0^1u)&(uh0^bl)); u32 dx1=dt1^db1,d28_1=dx1^uh1,db2=db1^((dx1^1u)&(uh1^db1));
u32 dx2=dt2^db2,d28_2=dx2^uh2,db3=db2^((dx2^1u)&(uh2^db2)); u32 d28_3=(dt3^db3)^uh3; u32 et0=(e_hi_top4>>0u)&1u,et1=(e_hi_top4>>1u)&1u,et2=(e_hi_top4>>2u)&1u,et3=(e_hi_top4>>3u)&1u;
u32 ux0=et0^uh0,eu0=ux0^cel,uc1=(et0&uh0)|(ux0&cel); u32 ux1=et1^uh1,eu1=ux1^uc1,uc2=(et1&uh1)|(ux1&uc1); u32 ux2=et2^uh2,eu2=ux2^uc2,uc3=(et2&uh2)|(ux2&uc2);
u32 eu3=(et3^uh3)^uc3; u32 mr_t0 = p0 ^ p3; u32 mr_t1 = p4 ^ p5;
u32 mr_t2 = d28_2 ^ mr_t0; u32 mr_t3 = p1 ^ d28_0; u32 mr_t4 = p2 ^ d28_1;
u32 mr_t5 = d28_3 ^ mr_t1; u32 mr_t6 = mr_t2 ^ mr_t5; u32 mrx0 = p4 ^ mr_t2 ^ mr_t4;
u32 mrx1 = p1 ^ mr_t6; u32 mrx2 = p3 ^ d28_3 ^ mr_t3 ^ mr_t4; u32 mrx3 = d28_1 ^ mr_t0 ^ mr_t1;
u32 mrx4 = d28_2 ^ mr_t1 ^ mr_t3; u32 mrx5 = d28_0 ^ mr_t6; u32 mr0=mrx0^((R_c>>0u)&1u);
u32 mr1=mrx1^((R_c>>1u)&1u); u32 mr2=mrx2^((R_c>>2u)&1u); u32 mr3=mrx3^((R_c>>3u)&1u);
u32 mr4=mrx4^((R_c>>4u)&1u); u32 mr5=mrx5^((R_c>>5u)&1u); u32 s0_0=l0^((p0_c>>0u)&1u),s1_0=el3^((p1_c>>0u)&1u),k0=(K_sc>>0u)&1u;
u32 x0=s0_0^s1_0,c1=(s0_0&s1_0)|(x0&k0),e0=(x0^k0)^mr0; u32 s0_1=l1^((p0_c>>1u)&1u),s1_1=el4^((p1_c>>1u)&1u),k1=(K_sc>>1u)&1u; u32 x1=s0_1^s1_1,cc2=(s0_1&s1_1)|(x1&k1),cs1=x1^k1,c2=cs1&c1,e1=(cs1^c1)^mr1;
u32 s0_2=l2^((p0_c>>2u)&1u),s1_2=el5^((p1_c>>2u)&1u),k2=(K_sc>>2u)&1u; u32 x2=s0_2^s1_2,cc3=(s0_2&s1_2)|(x2&k2),cs2=x2^k2,t2=cs2^cc2,c3=(cs2&cc2)|(t2&c2),e2=(t2^c2)^mr2;
u32 m0=e0^e2,m1=e1^e2; u32 s0_3=(l3^m0)^((p0_c>>3u)&1u),s1_3=eu0^((p1_c>>3u)&1u),k3=(K_sc>>3u)&1u; u32 x3=s0_3^s1_3,cc4=(s0_3&s1_3)|(x3&k3),cs3=x3^k3,t3=cs3^cc3,c4=(cs3&cc3)|(t3&c3),e3=(t3^c3)^mr3;
u32 m2=m0^e3; u32 s0_4=(l4^m1)^((p0_c>>4u)&1u),s1_4=eu1^((p1_c>>4u)&1u),k4=(K_sc>>4u)&1u; u32 x4=s0_4^s1_4,cc5=(s0_4&s1_4)|(x4&k4),cs4=x4^k4,t4=cs4^cc4,c5=(cs4&cc4)|(t4&c4),e4=(t4^c4)^mr4;
u32 m3=(e0^e1)^e4; u32 s0_5=(l5^m2)^((p0_c>>5u)&1u),s1_5=(eu2^m0)^((p1_c>>5u)&1u),k5=(K_sc>>5u)&1u; u32 x5=s0_5^s1_5,cs5=x5^k5,e5=((cs5^cc5)^c5)^mr5;
u32 m4=(m2^e1)^e5,m5=(m1^e4)^e5; u32 a0f=j|(m0<<16u)|(m1<<17u)|(m2<<18u)|(m3<<19u)|(m4<<20u)|(m5<<21u)|(l0<<22u)|(l1<<23u)|(l2<<24u)|(l3<<25u)|(l4<<26u)|(l5<<27u)|(uh<<28u);
u32 e0f=e0_lo16|(m0<<16u)|(m1<<17u)|(m2<<18u)|(m3<<19u)|(m4<<20u)|(m5<<21u)|(el0<<22u)|(el1<<23u)|(el2<<24u)|(el3<<25u)|(el4<<26u)|(el5<<27u)|(eu0<<28u)|(eu1<<29u)|(eu2<<30u)|(eu3<<31u);
u32 df=d_lo16|((m0^1u)<<16u)|((m1^1u)<<17u)|((m2^1u)<<18u)|((m3^1u)<<19u)|((m4^1u)<<20u)|((m5^1u)<<21u)|(lp<<22u)|(d28_0<<28u)|(d28_1<<29u)|(d28_2<<30u)|(d28_3<<31u);
u32 ns0_0=((((a0f>>2u)&1u)^((a0f>>13u)&1u))^((a0f>>22u)&1u))^1u; u32 ns1_0=((((e0f>>6u)&1u)^((e0f>>11u)&1u))^((e0f>>25u)&1u))^1u; u32 nmj_0=(((ab>>0u)&1u)^(((axb>>0u)&1u)&((a0f>>0u)&1u)))^1u;
u32 nch_0=(((cv5>>0u)&1u)^(((exf>>0u)&1u)&((e0f>>0u)&1u)))^1u; u32 ns0_1=((((a0f>>3u)&1u)^((a0f>>14u)&1u))^((a0f>>23u)&1u))^1u; u32 ns1_1=((((e0f>>7u)&1u)^((e0f>>12u)&1u))^((e0f>>26u)&1u))^1u;
u32 nmj_1=(((ab>>1u)&1u)^(((axb>>1u)&1u)&((a0f>>1u)&1u)))^1u; u32 nch_1=(((cv5>>1u)&1u)^(((exf>>1u)&1u)&((e0f>>1u)&1u)))^1u; u32 ns0_2=((((a0f>>4u)&1u)^((a0f>>15u)&1u))^((a0f>>24u)&1u))^1u;
u32 ns1_2=((((e0f>>8u)&1u)^((e0f>>13u)&1u))^((e0f>>27u)&1u))^1u; u32 nmj_2=(((ab>>2u)&1u)^(((axb>>2u)&1u)&((a0f>>2u)&1u)))^1u; u32 nch_2=(((cv5>>2u)&1u)^(((exf>>2u)&1u)&((e0f>>2u)&1u)))^1u;
u32 ns0_3=((((a0f>>5u)&1u)^((a0f>>16u)&1u))^((a0f>>25u)&1u))^1u; u32 ns1_3=((((e0f>>9u)&1u)^((e0f>>14u)&1u))^((e0f>>28u)&1u))^1u; u32 nmj_3=(((ab>>3u)&1u)^(((axb>>3u)&1u)&((a0f>>3u)&1u)))^1u;
u32 nch_3=(((cv5>>3u)&1u)^(((exf>>3u)&1u)&((e0f>>3u)&1u)))^1u; u32 ns0_4=((((a0f>>6u)&1u)^((a0f>>17u)&1u))^((a0f>>26u)&1u))^1u; u32 ns1_4=((((e0f>>10u)&1u)^((e0f>>15u)&1u))^((e0f>>29u)&1u))^1u;
u32 nmj_4=(((ab>>4u)&1u)^(((axb>>4u)&1u)&((a0f>>4u)&1u)))^1u; u32 nch_4=(((cv5>>4u)&1u)^(((exf>>4u)&1u)&((e0f>>4u)&1u)))^1u; u32 ns0_5=((((a0f>>7u)&1u)^((a0f>>18u)&1u))^((a0f>>27u)&1u))^1u;
u32 ns1_5=((((e0f>>11u)&1u)^((e0f>>16u)&1u))^((e0f>>30u)&1u))^1u; u32 nmj_5=(((ab>>5u)&1u)^(((axb>>5u)&1u)&((a0f>>5u)&1u)))^1u; u32 nch_5=(((cv5>>5u)&1u)^(((exf>>5u)&1u)&((e0f>>5u)&1u)))^1u;
u32 ns0_6=((((a0f>>8u)&1u)^((a0f>>19u)&1u))^((a0f>>28u)&1u))^1u; u32 ns1_6=((((e0f>>12u)&1u)^((e0f>>17u)&1u))^((e0f>>31u)&1u))^1u; u32 nmj_6=(((ab>>6u)&1u)^(((axb>>6u)&1u)&((a0f>>6u)&1u)))^1u;
u32 nch_6=(((cv5>>6u)&1u)^(((exf>>6u)&1u)&((e0f>>6u)&1u)))^1u; u32 ns0_7=((((a0f>>9u)&1u)^((a0f>>20u)&1u))^((a0f>>29u)&1u))^1u; u32 ns1_7=((((e0f>>13u)&1u)^((e0f>>18u)&1u))^((e0f>>0u)&1u))^1u;
u32 nmj_7=(((ab>>7u)&1u)^(((axb>>7u)&1u)&((a0f>>7u)&1u)))^1u; u32 nch_7=(((cv5>>7u)&1u)^(((exf>>7u)&1u)&((e0f>>7u)&1u)))^1u; u32 ns0_8=((((a0f>>10u)&1u)^((a0f>>21u)&1u))^((a0f>>30u)&1u))^1u;
u32 ns1_8=((((e0f>>14u)&1u)^((e0f>>19u)&1u))^((e0f>>1u)&1u))^1u; u32 nmj_8=(((ab>>8u)&1u)^(((axb>>8u)&1u)&((a0f>>8u)&1u)))^1u; u32 nch_8=(((cv5>>8u)&1u)^(((exf>>8u)&1u)&((e0f>>8u)&1u)))^1u;
u32 ns0_9=((((a0f>>11u)&1u)^((a0f>>22u)&1u))^((a0f>>31u)&1u))^1u; u32 ns1_9=((((e0f>>15u)&1u)^((e0f>>20u)&1u))^((e0f>>2u)&1u))^1u; u32 nmj_9=(((ab>>9u)&1u)^(((axb>>9u)&1u)&((a0f>>9u)&1u)))^1u;
u32 nch_9=(((cv5>>9u)&1u)^(((exf>>9u)&1u)&((e0f>>9u)&1u)))^1u; u32 ns0_10=((((a0f>>12u)&1u)^((a0f>>23u)&1u))^((a0f>>0u)&1u))^1u; u32 ns1_10=((((e0f>>16u)&1u)^((e0f>>21u)&1u))^((e0f>>3u)&1u))^1u;
u32 nmj_10=(((ab>>10u)&1u)^(((axb>>10u)&1u)&((a0f>>10u)&1u)))^1u; u32 nch_10=(((cv5>>10u)&1u)^(((exf>>10u)&1u)&((e0f>>10u)&1u)))^1u; u32 ns0_11=((((a0f>>13u)&1u)^((a0f>>24u)&1u))^((a0f>>1u)&1u))^1u;
u32 ns1_11=((((e0f>>17u)&1u)^((e0f>>22u)&1u))^((e0f>>4u)&1u))^1u; u32 nmj_11=(((ab>>11u)&1u)^(((axb>>11u)&1u)&((a0f>>11u)&1u)))^1u; u32 nch_11=(((cv5>>11u)&1u)^(((exf>>11u)&1u)&((e0f>>11u)&1u)))^1u;
u32 ns0_12=((((a0f>>14u)&1u)^((a0f>>25u)&1u))^((a0f>>2u)&1u))^1u; u32 ns1_12=((((e0f>>18u)&1u)^((e0f>>23u)&1u))^((e0f>>5u)&1u))^1u; u32 nmj_12=(((ab>>12u)&1u)^(((axb>>12u)&1u)&((a0f>>12u)&1u)))^1u;
u32 nch_12=(((cv5>>12u)&1u)^(((exf>>12u)&1u)&((e0f>>12u)&1u)))^1u; u32 ns0_13=((((a0f>>15u)&1u)^((a0f>>26u)&1u))^((a0f>>3u)&1u))^1u; u32 ns1_13=((((e0f>>19u)&1u)^((e0f>>24u)&1u))^((e0f>>6u)&1u))^1u;
u32 nmj_13=(((ab>>13u)&1u)^(((axb>>13u)&1u)&((a0f>>13u)&1u)))^1u; u32 nch_13=(((cv5>>13u)&1u)^(((exf>>13u)&1u)&((e0f>>13u)&1u)))^1u; u32 ns0_14=((((a0f>>16u)&1u)^((a0f>>27u)&1u))^((a0f>>4u)&1u))^1u;
u32 ns1_14=((((e0f>>20u)&1u)^((e0f>>25u)&1u))^((e0f>>7u)&1u))^1u; u32 nmj_14=(((ab>>14u)&1u)^(((axb>>14u)&1u)&((a0f>>14u)&1u)))^1u; u32 nch_14=(((cv5>>14u)&1u)^(((exf>>14u)&1u)&((e0f>>14u)&1u)))^1u;
u32 ns0_15=((((a0f>>17u)&1u)^((a0f>>28u)&1u))^((a0f>>5u)&1u))^1u; u32 ns1_15=((((e0f>>21u)&1u)^((e0f>>26u)&1u))^((e0f>>8u)&1u))^1u; u32 nmj_15=(((ab>>15u)&1u)^(((axb>>15u)&1u)&((a0f>>15u)&1u)))^1u;
u32 nch_15=(((cv5>>15u)&1u)^(((exf>>15u)&1u)&((e0f>>15u)&1u)))^1u; u32 f1_0=((c_w1_p4>>0u)&1u)^ns0_0,wa0=f1_0^nmj_0,wca1=(((c_w1_p4>>0u)&1u)&ns0_0)|(f1_0&nmj_0);
u32 f1_1=((c_w1_p4>>1u)&1u)^ns0_1,wa1=f1_1^nmj_1,wca2=(((c_w1_p4>>1u)&1u)&ns0_1)|(f1_1&nmj_1); u32 f1_2=((c_w1_p4>>2u)&1u)^ns0_2,wa2=f1_2^nmj_2,wca3=(((c_w1_p4>>2u)&1u)&ns0_2)|(f1_2&nmj_2);
u32 f1_3=((c_w1_p4>>3u)&1u)^ns0_3,wa3=f1_3^nmj_3,wca4=(((c_w1_p4>>3u)&1u)&ns0_3)|(f1_3&nmj_3); u32 f1_4=((c_w1_p4>>4u)&1u)^ns0_4,wa4=f1_4^nmj_4,wca5=(((c_w1_p4>>4u)&1u)&ns0_4)|(f1_4&nmj_4);
u32 f1_5=((c_w1_p4>>5u)&1u)^ns0_5,wa5=f1_5^nmj_5,wca6=(((c_w1_p4>>5u)&1u)&ns0_5)|(f1_5&nmj_5); u32 f1_6=((c_w1_p4>>6u)&1u)^ns0_6,wa6=f1_6^nmj_6,wca7=(((c_w1_p4>>6u)&1u)&ns0_6)|(f1_6&nmj_6);
u32 f1_7=((c_w1_p4>>7u)&1u)^ns0_7,wa7=f1_7^nmj_7,wca8=(((c_w1_p4>>7u)&1u)&ns0_7)|(f1_7&nmj_7); u32 f1_8=((c_w1_p4>>8u)&1u)^ns0_8,wa8=f1_8^nmj_8,wca9=(((c_w1_p4>>8u)&1u)&ns0_8)|(f1_8&nmj_8);
u32 f1_9=((c_w1_p4>>9u)&1u)^ns0_9,wa9=f1_9^nmj_9,wca10=(((c_w1_p4>>9u)&1u)&ns0_9)|(f1_9&nmj_9); u32 f1_10=((c_w1_p4>>10u)&1u)^ns0_10,wa10=f1_10^nmj_10,wca11=(((c_w1_p4>>10u)&1u)&ns0_10)|(f1_10&nmj_10);
u32 f1_11=((c_w1_p4>>11u)&1u)^ns0_11,wa11=f1_11^nmj_11,wca12=(((c_w1_p4>>11u)&1u)&ns0_11)|(f1_11&nmj_11); u32 f1_12=((c_w1_p4>>12u)&1u)^ns0_12,wa12=f1_12^nmj_12,wca13=(((c_w1_p4>>12u)&1u)&ns0_12)|(f1_12&nmj_12);
u32 f1_13=((c_w1_p4>>13u)&1u)^ns0_13,wa13=f1_13^nmj_13,wca14=(((c_w1_p4>>13u)&1u)&ns0_13)|(f1_13&nmj_13); u32 f1_14=((c_w1_p4>>14u)&1u)^ns0_14,wa14=f1_14^nmj_14,wca15=(((c_w1_p4>>14u)&1u)&ns0_14)|(f1_14&nmj_14);
u32 wa15=(((c_w1_p4>>15u)&1u)^ns0_15)^nmj_15; u32 f2_0=wa0^ns1_0,wcb1=(wa0&ns1_0)|(f2_0&nch_0); u32 f2_1=wa1^ns1_1,wb1=f2_1^nch_1,wcb2=(wa1&ns1_1)|(f2_1&nch_1);
u32 f2_2=wa2^ns1_2,wb2=f2_2^nch_2,wcb3=(wa2&ns1_2)|(f2_2&nch_2); u32 f2_3=wa3^ns1_3,wb3=f2_3^nch_3,wcb4=(wa3&ns1_3)|(f2_3&nch_3); u32 f2_4=wa4^ns1_4,wb4=f2_4^nch_4,wcb5=(wa4&ns1_4)|(f2_4&nch_4);
u32 f2_5=wa5^ns1_5,wb5=f2_5^nch_5,wcb6=(wa5&ns1_5)|(f2_5&nch_5); u32 f2_6=wa6^ns1_6,wb6=f2_6^nch_6,wcb7=(wa6&ns1_6)|(f2_6&nch_6); u32 f2_7=wa7^ns1_7,wb7=f2_7^nch_7,wcb8=(wa7&ns1_7)|(f2_7&nch_7);
u32 f2_8=wa8^ns1_8,wb8=f2_8^nch_8,wcb9=(wa8&ns1_8)|(f2_8&nch_8); u32 f2_9=wa9^ns1_9,wb9=f2_9^nch_9,wcb10=(wa9&ns1_9)|(f2_9&nch_9); u32 f2_10=wa10^ns1_10,wb10=f2_10^nch_10,wcb11=(wa10&ns1_10)|(f2_10&nch_10);
u32 f2_11=wa11^ns1_11,wb11=f2_11^nch_11,wcb12=(wa11&ns1_11)|(f2_11&nch_11); u32 f2_12=wa12^ns1_12,wb12=f2_12^nch_12,wcb13=(wa12&ns1_12)|(f2_12&nch_12);
u32 f2_13=wa13^ns1_13,wb13=f2_13^nch_13,wcb14=(wa13&ns1_13)|(f2_13&nch_13); u32 f2_14=wa14^ns1_14,wb14=f2_14^nch_14,wcb15=(wa14&ns1_14)|(f2_14&nch_14);
u32 wb15=(wa15^ns1_15)^nch_15; u32 f3_1=wb1^wca1,wcc2=(wb1&wca1)|(f3_1&wcb1); u32 f3_2=wb2^wca2,wc2=f3_2^wcb2,wcc3=(wb2&wca2)|(f3_2&wcb2);
u32 f3_3=wb3^wca3,wc3=f3_3^wcb3,wcc4=(wb3&wca3)|(f3_3&wcb3); u32 f3_4=wb4^wca4,wc4=f3_4^wcb4,wcc5=(wb4&wca4)|(f3_4&wcb4); u32 f3_5=wb5^wca5,wc5=f3_5^wcb5,wcc6=(wb5&wca5)|(f3_5&wcb5);
u32 f3_6=wb6^wca6,wc6=f3_6^wcb6,wcc7=(wb6&wca6)|(f3_6&wcb6); u32 f3_7=wb7^wca7,wc7=f3_7^wcb7,wcc8=(wb7&wca7)|(f3_7&wcb7); u32 f3_8=wb8^wca8,wc8=f3_8^wcb8,wcc9=(wb8&wca8)|(f3_8&wcb8);
u32 f3_9=wb9^wca9,wc9=f3_9^wcb9,wcc10=(wb9&wca9)|(f3_9&wcb9); u32 f3_10=wb10^wca10,wc10=f3_10^wcb10,wcc11=(wb10&wca10)|(f3_10&wcb10); u32 f3_11=wb11^wca11,wc11=f3_11^wcb11,wcc12=(wb11&wca11)|(f3_11&wcb11);
u32 f3_12=wb12^wca12,wc12=f3_12^wcb12,wcc13=(wb12&wca12)|(f3_12&wcb12); u32 f3_13=wb13^wca13,wc13=f3_13^wcb13,wcc14=(wb13&wca13)|(f3_13&wcb13); u32 f3_14=wb14^wca14,wc14=f3_14^wcb14,wcc15=(wb14&wca14)|(f3_14&wcb14);
u32 wc15=(wb15^wca15)^wcb15; u32 rc3=wc2&wcc2; u32 rx3=wc3^wcc3,rc4=(wc3&wcc3)|(rx3&rc3);
u32 rx4=wc4^wcc4,rc5=(wc4&wcc4)|(rx4&rc4); u32 rx5=wc5^wcc5,rc6=(wc5&wcc5)|(rx5&rc5); u32 rx6=wc6^wcc6,rc7=(wc6&wcc6)|(rx6&rc6);
u32 rx7=wc7^wcc7,rc8=(wc7&wcc7)|(rx7&rc7); u32 rx8=wc8^wcc8,rc9=(wc8&wcc8)|(rx8&rc8); u32 rx9=wc9^wcc9,rc10=(wc9&wcc9)|(rx9&rc9);
u32 rx10=wc10^wcc10,rc11=(wc10&wcc10)|(rx10&rc10); u32 rx11=wc11^wcc11,rc12=(wc11&wcc11)|(rx11&rc11); u32 rx12=wc12^wcc12,rc13=(wc12&wcc12)|(rx12&rc12);
u32 rx13=wc13^wcc13,w1_13=rx13^rc13,rc14=(wc13&wcc13)|(rx13&rc13); u32 rx14=wc14^wcc14,w1_14=rx14^rc14,rc15=(wc14&wcc14)|(rx14&rc14); u32 w1_15=(wc15^wcc15)^rc15;
u32 i3_t0 = ((df>>13u)&1u) ^ ((df>>17u)&1u); u32 i3_t1 = ((df>>29u)&1u) ^ i3_t0; u32 i3_t2 = ((df>>3u)&1u) ^ ((df>>10u)&1u);
u32 i3_t3 = ((df>>5u)&1u) ^ ((df>>11u)&1u); u32 i3_t4 = ((df>>16u)&1u) ^ ((df>>27u)&1u); u32 i3_t5 = ((df>>18u)&1u) ^ ((df>>21u)&1u);
u32 i3_t6 = ((df>>19u)&1u) ^ ((df>>28u)&1u); u32 i3_t7 = ((df>>30u)&1u) ^ i3_t1; u32 i3_t8 = ((df>>31u)&1u) ^ i3_t2;
u32 i3_t9 = i3_t3 ^ i3_t4; u32 i3_t10 = i3_t5 ^ i3_t8; u32 i3_t11 = i3_t6 ^ i3_t7;
u32 id13 = ((df>>4u)&1u) ^ ((df>>7u)&1u) ^ ((df>>8u)&1u) ^ i3_t10 ^ i3_t11; u32 id14 = ((df>>0u)&1u) ^ ((df>>9u)&1u) ^ ((df>>12u)&1u) ^ ((df>>22u)&1u) ^ ((df>>24u)&1u) ^ i3_t1 ^ i3_t9 ^ i3_t10;
u32 id15 = ((df>>1u)&1u) ^ ((df>>6u)&1u) ^ ((df>>15u)&1u) ^ ((df>>23u)&1u) ^ ((df>>26u)&1u) ^ i3_t9 ^ i3_t11; u32 bad16 = (w1_13^id13)|(w1_14^id14)|(w1_15^id15);
u32 ok16 = bad16 ^ 1u; u32 m = m0|(m1<<1u)|(m2<<2u)|(m3<<3u)|(m4<<4u)|(m5<<5u); u32 l = l0|(l1<<1u)|(l2<<2u)|(l3<<3u)|(l4<<4u)|(l5<<5u);
return (ok16 << 12u) | (l << 6u) | m;
}
LOCAL_NOINLINE u32 confirm_candidate_r45(blk16_t b0, state8_t cv1, u32 w0) {
u32 a=cv1.w[0],b=cv1.w[1],c=cv1.w[2],d=cv1.w[3],e=cv1.w[4],f=cv1.w[5],g=cv1.w[6],h=cv1.w[7];
u32 t1_0=h+S1(e)+CH(e,f,g)+SHA256_K_0+w0, a0=t1_0+S0(a)+MAJ(a,b,c), e0=d+t1_0;
u32 w1=g_c_A1-g-S1(e0)-CH(e0,e,f)-SHA256_K_1-S0(a0)-MAJ(a0,a,b);
u32 t1_1=g+S1(e0)+CH(e0,e,f)+SHA256_K_1+w1, a1=t1_1+S0(a0)+MAJ(a0,a,b), e1=c+t1_1;
u32 w2=g_c_A2-f-S1(e1)-CH(e1,e0,e)-SHA256_K_2-S0(a1)-MAJ(a1,a0,a);
u32 t1_2=f+S1(e1)+CH(e1,e0,e)+SHA256_K_2+w2, a2=t1_2+S0(a1)+MAJ(a1,a0,a), e2=b+t1_2;
u32 w3=g_c_A3-e-S1(e2)-CH(e2,e1,e0)-SHA256_K_3-S0(a2)-MAJ(a2,a1,a0);
u32 t1_3=e+S1(e2)+CH(e2,e1,e0)+SHA256_K_3+w3, a3=t1_3+S0(a2)+MAJ(a2,a1,a0), e3=a+t1_3;
u32 w4=g_c_A4-e0-S1(e3)-CH(e3,e2,e1)-SHA256_K_4-S0(a3)-MAJ(a3,a2,a1);
u32 t1_4=e0+S1(e3)+CH(e3,e2,e1)+SHA256_K_4+w4, a4=t1_4+S0(a3)+MAJ(a3,a2,a1), e4=a0+t1_4;
u32 w5=g_c_A5-e1-S1(e4)-CH(e4,e3,e2)-SHA256_K_5-S0(a4)-MAJ(a4,a3,a2);
u32 t1_5=e1+S1(e4)+CH(e4,e3,e2)+SHA256_K_5+w5, a5=t1_5+S0(a4)+MAJ(a4,a3,a2), e5=a1+t1_5;
u32 w6=g_c_A6-e2-S1(e5)-CH(e5,e4,e3)-SHA256_K_6-S0(a5)-MAJ(a5,a4,a3);
u32 t1_6=e2+S1(e5)+CH(e5,e4,e3)+SHA256_K_6+w6, a6=t1_6+S0(a5)+MAJ(a5,a4,a3), e6=a2+t1_6;
u32 w7=g_c_A7-e3-S1(e6)-CH(e6,e5,e4)-SHA256_K_7-S0(a6)-MAJ(a6,a5,a4);
u32 t1_7=e3+S1(e6)+CH(e6,e5,e4)+SHA256_K_7+w7, a7=t1_7+S0(a6)+MAJ(a6,a5,a4), e7=a3+t1_7;
u32 w8=g_c_A8-e4-S1(e7)-CH(e7,e6,e5)-SHA256_K_8-S0(a7)-MAJ(a7,a6,a5);
blk16_t ml, mr;
ml.w[0]=w0;mr.w[0]=w0;ml.w[1]=w1;mr.w[1]=w1;ml.w[2]=w2;mr.w[2]=w2;ml.w[3]=w3;mr.w[3]=w3;
ml.w[4]=w4;mr.w[4]=w4;ml.w[5]=w5;mr.w[5]=w5;ml.w[6]=w6;mr.w[6]=w6;ml.w[7]=w7;mr.w[7]=w7;ml.w[8]=w8;mr.w[8]=w8;
ml.w[9]=g_p0_w9_wit;mr.w[9]=g_p0_w9_wit+g_p0_dw9;
ml.w[10]=g_c_WL_10;mr.w[10]=g_c_WL_10+g_c_DW10; ml.w[11]=g_c_WL_11;mr.w[11]=g_c_WL_11+g_c_DW11;
ml.w[12]=g_c_WL_12;mr.w[12]=g_c_WL_12+g_c_DW12; ml.w[13]=g_c_WL_13;mr.w[13]=g_c_WL_13+g_c_DW13;
ml.w[14]=g_c_WL_14;mr.w[14]=g_c_WL_14+g_p0_dw14; ml.w[15]=g_c_WL_15;mr.w[15]=g_c_WL_15+g_p0_dw15;
u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0]; if (w16 != g_c_W16) return 0u;
u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1]; if (w17 != g_c_W17) return 0u;
u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2]; if (w18 != g_c_W18) return 0u;
u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3]; if (w19 != g_c_W19) return 0u;
u32 w20 = s1(w18) + ml.w[13] + s0(ml.w[5]) + ml.w[4];
u32 rem_k6 = w20 ^ g_c_W20_BASE;
if (rem_k6 & g_p0_k6_m5) rem_k6 ^= g_p0_k6_5;
if (rem_k6 & g_p0_k6_m4) rem_k6 ^= g_p0_k6_4;
if (rem_k6 & g_p0_k6_m3) rem_k6 ^= g_p0_k6_3;
if (rem_k6 & g_p0_k6_m2) rem_k6 ^= g_p0_k6_2;
if (rem_k6 & g_p0_k6_m1) rem_k6 ^= g_p0_k6_1;
if (rem_k6 & g_p0_k6_m0) rem_k6 ^= g_p0_k6_0;
if (rem_k6 != 0u) return 0u;
u32 t1_20v = g_c_L20_7 + S1(g_c_L20_4) + CH(g_c_L20_4, g_c_L20_5, g_c_L20_6) + SHA256_K_20 + w20;
u32 a20_v  = t1_20v + S0(g_c_L20_0) + MAJ(g_c_L20_0, g_c_L20_1, g_c_L20_2);
u32 e20_v  = g_c_L20_3 + t1_20v;
u32 t1_21v = g_c_L20_6 + S1(e20_v) + CH(e20_v, g_c_L20_4, g_c_L20_5) + SHA256_K_21;
u32 ca_v   = t1_21v + S0(a20_v) + MAJ(a20_v, g_c_L20_0, g_c_L20_1);
u32 ce_v   = g_c_L20_2 + t1_21v;
u32 w21 = s1(w19) + ml.w[14] + s0(ml.w[6]) + ml.w[5];
if (ds0_add(w21, B31_DK) != (0u - g_p0_dw20) || ds1_add(w21, B31_DK) != g_p0_img21) return 0u;
if (((ca_v + w21) & g_p0_core_xa) != g_p0_ring_apm || ((ce_v + w21) & g_p0_me4_2q) != g_p0_ve4_2q) return 0u;
if (g_win_n_g1 >= R45_CAP_G1) return 0u;
g_win_n_g1 = g_win_n_g1 + 1u;
state8_t dL = compress45_reg(cv1, ml);
state8_t dR = compress45_reg(cv1, mr);
u32 diff = (dL.w[0]^dR.w[0])|(dL.w[1]^dR.w[1])|(dL.w[2]^dR.w[2])|(dL.w[3]^dR.w[3])
| (dL.w[4]^dR.w[4])|(dL.w[5]^dR.w[5])|(dL.w[6]^dR.w[6])|(dL.w[7]^dR.w[7]);
if (diff != 0u) return 0u;
store_u32_be(g_r45_out_m0+0u,b0.w[0]);store_u32_be(g_r45_out_m1+0u,b0.w[0]);store_u32_be(g_r45_out_m0+64u,ml.w[0]);store_u32_be(g_r45_out_m1+64u,mr.w[0]);
store_u32_be(g_r45_out_m0+4u,b0.w[1]);store_u32_be(g_r45_out_m1+4u,b0.w[1]);store_u32_be(g_r45_out_m0+68u,ml.w[1]);store_u32_be(g_r45_out_m1+68u,mr.w[1]);
store_u32_be(g_r45_out_m0+8u,b0.w[2]);store_u32_be(g_r45_out_m1+8u,b0.w[2]);store_u32_be(g_r45_out_m0+72u,ml.w[2]);store_u32_be(g_r45_out_m1+72u,mr.w[2]);
store_u32_be(g_r45_out_m0+12u,b0.w[3]);store_u32_be(g_r45_out_m1+12u,b0.w[3]);store_u32_be(g_r45_out_m0+76u,ml.w[3]);store_u32_be(g_r45_out_m1+76u,mr.w[3]);
store_u32_be(g_r45_out_m0+16u,b0.w[4]);store_u32_be(g_r45_out_m1+16u,b0.w[4]);store_u32_be(g_r45_out_m0+80u,ml.w[4]);store_u32_be(g_r45_out_m1+80u,mr.w[4]);
store_u32_be(g_r45_out_m0+20u,b0.w[5]);store_u32_be(g_r45_out_m1+20u,b0.w[5]);store_u32_be(g_r45_out_m0+84u,ml.w[5]);store_u32_be(g_r45_out_m1+84u,mr.w[5]);
store_u32_be(g_r45_out_m0+24u,b0.w[6]);store_u32_be(g_r45_out_m1+24u,b0.w[6]);store_u32_be(g_r45_out_m0+88u,ml.w[6]);store_u32_be(g_r45_out_m1+88u,mr.w[6]);
store_u32_be(g_r45_out_m0+28u,b0.w[7]);store_u32_be(g_r45_out_m1+28u,b0.w[7]);store_u32_be(g_r45_out_m0+92u,ml.w[7]);store_u32_be(g_r45_out_m1+92u,mr.w[7]);
store_u32_be(g_r45_out_m0+32u,b0.w[8]);store_u32_be(g_r45_out_m1+32u,b0.w[8]);store_u32_be(g_r45_out_m0+96u,ml.w[8]);store_u32_be(g_r45_out_m1+96u,mr.w[8]);
store_u32_be(g_r45_out_m0+36u,b0.w[9]);store_u32_be(g_r45_out_m1+36u,b0.w[9]);store_u32_be(g_r45_out_m0+100u,ml.w[9]);store_u32_be(g_r45_out_m1+100u,mr.w[9]);
store_u32_be(g_r45_out_m0+40u,b0.w[10]);store_u32_be(g_r45_out_m1+40u,b0.w[10]);store_u32_be(g_r45_out_m0+104u,ml.w[10]);store_u32_be(g_r45_out_m1+104u,mr.w[10]);
store_u32_be(g_r45_out_m0+44u,b0.w[11]);store_u32_be(g_r45_out_m1+44u,b0.w[11]);store_u32_be(g_r45_out_m0+108u,ml.w[11]);store_u32_be(g_r45_out_m1+108u,mr.w[11]);
store_u32_be(g_r45_out_m0+48u,b0.w[12]);store_u32_be(g_r45_out_m1+48u,b0.w[12]);store_u32_be(g_r45_out_m0+112u,ml.w[12]);store_u32_be(g_r45_out_m1+112u,mr.w[12]);
store_u32_be(g_r45_out_m0+52u,b0.w[13]);store_u32_be(g_r45_out_m1+52u,b0.w[13]);store_u32_be(g_r45_out_m0+116u,ml.w[13]);store_u32_be(g_r45_out_m1+116u,mr.w[13]);
store_u32_be(g_r45_out_m0+56u,b0.w[14]);store_u32_be(g_r45_out_m1+56u,b0.w[14]);store_u32_be(g_r45_out_m0+120u,ml.w[14]);store_u32_be(g_r45_out_m1+120u,mr.w[14]);
store_u32_be(g_r45_out_m0+60u,b0.w[15]);store_u32_be(g_r45_out_m1+60u,b0.w[15]);store_u32_be(g_r45_out_m0+124u,ml.w[15]);store_u32_be(g_r45_out_m1+124u,mr.w[15]);
g_r45_found = 1u;
return 1u;
}
typedef struct {
blk16_t b0; state8_t cv1;
u32 c_a0,c_e0,c_w1,c_w1_p4,c16_core,w0_zero,E_z,D_z,ab,axb,exf;
u32 d_hi_lo6,e_hi_lo6,d_hi_top4,e_hi_top4;
} r45v8_p2cv_t;
static r45v8_p2cv_t g_p2_cv;
static r45v8_p2jo_t g_p2_jo;
static u64 g_hit_eq64 = 0ULL;
static u32 g_hit_j_uh = 0u;
static u64 g_so_j = 0ULL, g_so_lo13 = 0ULL, g_so_lo16 = 0ULL;
static u32 g_so_w16 = 0u, g_cv_lo13 = 0u, g_cv_lo16 = 0u;
LOCAL_NOINLINE void check_p2_k6_lo13_hits(void) {
r45v8_p2jo_t J = g_p2_jo;
u32 j = g_hit_j_uh >> 4u, uh = g_hit_j_uh & 15u;
u32 c_a0=g_p2_cv.c_a0, c_e0=g_p2_cv.c_e0, c_w1=g_p2_cv.c_w1, c16_core=g_p2_cv.c16_core, w0_zero=g_p2_cv.w0_zero;
u32 d_hi_lo6=g_p2_cv.d_hi_lo6, e_hi_lo6=g_p2_cv.e_hi_lo6, d_hi_top4=g_p2_cv.d_hi_top4, e_hi_top4=g_p2_cv.e_hi_top4;
u32 cv0=g_p2_cv.cv1.w[0], cv1w=g_p2_cv.cv1.w[1], cv4=g_p2_cv.cv1.w[4], cv5=g_p2_cv.cv1.w[5];
u32 ab=g_p2_cv.ab, axb=g_p2_cv.axb, exf=g_p2_cv.exf, c_w1_p4=g_p2_cv.c_w1_p4;
u64 m_al = g_hit_eq64;
for (u32 iter = 0u; iter < 64u && bool_ne64_0(m_al); iter++) {
u32 lp = bool_ctz64(m_al);
m_al = bool_blsr64(m_al);
g_cv_lo13 = bool_inc27(g_cv_lo13);
u32 res = bool_rec_m_and_lo16(lp, d_hi_lo6, e_hi_lo6, d_hi_top4, e_hi_top4, uh, j,
J.e0_lo16, J.d_lo16, J.p0_c, J.p1_c, J.K_sc, J.R_c, ab, axb, cv5, exf, c_w1_p4);
if ((res >> 12u) & 1u) {
g_cv_lo16 = bool_inc27(g_cv_lo16);
u32 m = res & 63u, l = (res >> 6u) & 63u;
u32 w0 = w0_zero + j + (m << 16u) + (l << 22u) + (uh << 28u);
u32 a0 = c_a0 + w0, e0v = c_e0 + w0;
u32 w1 = c_w1 - bool_S0_64(a0) - MAJ(a0, cv0, cv1w) - bool_S1_64(e0v) - CH(e0v, cv4, cv5);
if ((bool_s0_61(w1) + w0) == c16_core) {
g_so_w16 = g_so_w16 + 1u;
if (confirm_candidate_r45(g_p2_cv.b0, g_p2_cv.cv1, w0)) return;
}
}
}
}
LOCAL_NOINLINE u32 run_p2_cv1_k6_lo13(r45v8_p2k6_t P, u32 j_lo, u32 j_hi) {
u32 E_z=g_p2_cv.E_z, D_z=g_p2_cv.D_z, ab=g_p2_cv.ab, axb=g_p2_cv.axb, cv5=g_p2_cv.cv1.w[5], exf=g_p2_cv.exf, c_w1_p4=g_p2_cv.c_w1_p4;
r45v8_p2uh_t u0=prep_p2_uh(P,0u),  u1=prep_p2_uh(P,1u),  u2=prep_p2_uh(P,2u),  u3=prep_p2_uh(P,3u);
r45v8_p2uh_t u4=prep_p2_uh(P,4u),  u5=prep_p2_uh(P,5u),  u6=prep_p2_uh(P,6u),  u7=prep_p2_uh(P,7u);
r45v8_p2uh_t u8=prep_p2_uh(P,8u),  u9=prep_p2_uh(P,9u),  u10=prep_p2_uh(P,10u),u11=prep_p2_uh(P,11u);
r45v8_p2uh_t u12=prep_p2_uh(P,12u),u13=prep_p2_uh(P,13u),u14=prep_p2_uh(P,14u),u15=prep_p2_uh(P,15u);
for (u32 j = j_lo; j < j_hi; j++) {
r45v8_p2jo_t J = bool_jo_prep_13b(j, E_z, D_z, ab, axb, cv5, exf, c_w1_p4);
g_p2_jo = J;
r45v8_p2jh_t H = bool_j_hoist_lo13(P, J);
#define DO_UH(UV) do { \
u64 eq64 = bool_r45_v8_k6_lo13_step((UV), J, H); \
if (bool_ne64_0(eq64)) { \
g_hit_eq64 = eq64; g_hit_j_uh = (j << 4u) | (UV).uh; \
check_p2_k6_lo13_hits(); \
if (g_r45_found != 0u) return 1u; \
} \
} while (0)
DO_UH(u0); DO_UH(u1); DO_UH(u2); DO_UH(u3);
DO_UH(u4); DO_UH(u5); DO_UH(u6); DO_UH(u7);
DO_UH(u8); DO_UH(u9); DO_UH(u10); DO_UH(u11);
DO_UH(u12); DO_UH(u13); DO_UH(u14); DO_UH(u15);
#undef DO_UH
}
return 0u;
}
LOCAL_NOINLINE u32 run_so_block_r45(u64 p2_win_hi, u64 p2_win_lo, u32 st, u32 so) {
u32 a1_core = g_c_A1, c16_core = g_c_C16, so_acc = 0u;
g_so_j = 0ULL; g_so_lo13 = 0ULL; g_so_lo16 = 0ULL; g_so_w16 = 0u;
#define R45_B0_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
} while (0)
for (u32 sim = 0u; sim < R45_SUB_MID; sim++) {
for (u32 sih = 0u; sih < R45_SUB_IN_HI; sih++) {
for (u32 sil = 0u; sil < R45_SUB_IN_LO; sil++) {
if (so_acc >= R45_SO_CAP_ACC || g_so_j >= R45_SO_CAP_J || g_so_lo13 >= R45_SO_CAP_LO13 || g_so_lo16 >= R45_SO_CAP_LO16 || g_so_w16 >= R45_SO_CAP_W16) return 0u;
blk16_t b0;
u32 w0=g_coin0,w1=g_coin1,w2=g_coin2,w3=g_coin3,w4=g_coin4,w5=g_coin5,w6=g_coin6,w7=g_coin7;
u32 w8=(u32)p2_win_lo,w9=(u32)(p2_win_lo>>32u),w10=(u32)p2_win_hi,w11=(u32)(p2_win_hi>>32u);
u32 w12=(st<<16u)|so, w13=sim, w14=(sih<<16u)|sil, w15=0x52343558u;
b0.w[0]=w0;b0.w[1]=w1;b0.w[2]=w2;b0.w[3]=w3;b0.w[4]=w4;b0.w[5]=w5;b0.w[6]=w6;b0.w[7]=w7;
b0.w[8]=w8;b0.w[9]=w9;b0.w[10]=w10;b0.w[11]=w11;b0.w[12]=w12;b0.w[13]=w13;b0.w[14]=w14;b0.w[15]=w15;
u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44;
R45_B0_STEP(SHA256_K_16,w16,w14,w9,w1,w0); R45_B0_STEP(SHA256_K_17,w17,w15,w10,w2,w1);
R45_B0_STEP(SHA256_K_18,w18,w16,w11,w3,w2); R45_B0_STEP(SHA256_K_19,w19,w17,w12,w4,w3);
R45_B0_STEP(SHA256_K_20,w20,w18,w13,w5,w4); R45_B0_STEP(SHA256_K_21,w21,w19,w14,w6,w5);
R45_B0_STEP(SHA256_K_22,w22,w20,w15,w7,w6); R45_B0_STEP(SHA256_K_23,w23,w21,w16,w8,w7);
R45_B0_STEP(SHA256_K_24,w24,w22,w17,w9,w8); R45_B0_STEP(SHA256_K_25,w25,w23,w18,w10,w9);
R45_B0_STEP(SHA256_K_26,w26,w24,w19,w11,w10); R45_B0_STEP(SHA256_K_27,w27,w25,w20,w12,w11);
R45_B0_STEP(SHA256_K_28,w28,w26,w21,w13,w12); R45_B0_STEP(SHA256_K_29,w29,w27,w22,w14,w13);
R45_B0_STEP(SHA256_K_30,w30,w28,w23,w15,w14); R45_B0_STEP(SHA256_K_31,w31,w29,w24,w16,w15);
R45_B0_STEP(SHA256_K_32,w32,w30,w25,w17,w16); R45_B0_STEP(SHA256_K_33,w33,w31,w26,w18,w17);
R45_B0_STEP(SHA256_K_34,w34,w32,w27,w19,w18); R45_B0_STEP(SHA256_K_35,w35,w33,w28,w20,w19);
R45_B0_STEP(SHA256_K_36,w36,w34,w29,w21,w20); R45_B0_STEP(SHA256_K_37,w37,w35,w30,w22,w21);
R45_B0_STEP(SHA256_K_38,w38,w36,w31,w23,w22); R45_B0_STEP(SHA256_K_39,w39,w37,w32,w24,w23);
R45_B0_STEP(SHA256_K_40,w40,w38,w33,w25,w24); R45_B0_STEP(SHA256_K_41,w41,w39,w34,w26,w25);
R45_B0_STEP(SHA256_K_42,w42,w40,w35,w27,w26); R45_B0_STEP(SHA256_K_43,w43,w41,w36,w28,w27);
R45_B0_STEP(SHA256_K_44,w44,w42,w37,w29,w28);
state8_t cv1;
cv1.w[0]=a+SHA256_IV_0;cv1.w[1]=b+SHA256_IV_1;cv1.w[2]=c+SHA256_IV_2;cv1.w[3]=d+SHA256_IV_3;
cv1.w[4]=e+SHA256_IV_4;cv1.w[5]=f+SHA256_IV_5;cv1.w[6]=g+SHA256_IV_6;cv1.w[7]=h+SHA256_IV_7;
u32 c_t1_0 = cv1.w[7] + S1(cv1.w[4]) + CH(cv1.w[4], cv1.w[5], cv1.w[6]) + SHA256_K_0;
u32 c_a0   = c_t1_0 + S0(cv1.w[0]) + MAJ(cv1.w[0], cv1.w[1], cv1.w[2]);
u32 c_e0   = cv1.w[3] + c_t1_0;
u32 w0_zero = 0u - c_a0;
u32 E_z = c_e0 + w0_zero, D_z = c16_core - w0_zero;
u32 ez_m = (E_z >> 16u) & 63u, dz_m = (D_z >> 16u) & 63u;
if ((ez_m != 0u && ez_m != 63u) || (dz_m != 0u && dz_m != 63u)) continue;
u32 j_cut_e = ((E_z & 0xFFFFu) != 0u) ? (65536u - (E_z & 0xFFFFu)) : 65536u;
u32 j_cut_d = (D_z & 0xFFFFu) + 1u;
u32 je_lo = (ez_m == 0u) ? 0u : j_cut_e, je_hi = (ez_m == 0u) ? j_cut_e : 65536u;
u32 jd_lo = (dz_m == 63u) ? 0u : j_cut_d, jd_hi = (dz_m == 63u) ? j_cut_d : 65536u;
u32 j_lo = (je_lo > jd_lo) ? je_lo : jd_lo;
u32 j_hi = (je_hi < jd_hi) ? je_hi : jd_hi;
if (j_lo >= j_hi) continue;
so_acc = so_acc + 1u;
g_so_j = g_so_j + (u64)(j_hi - j_lo);
u32 E_j = E_z + j_lo, D_j = D_z - j_lo;
u32 e_hi_seg = (E_j >> 22u) & 1023u, d_hi_seg = (D_j >> 22u) & 1023u;
r45v8_p2k6_t P = prep_p2_k6_cv1(d_hi_seg, e_hi_seg);
u32 c_w1 = a1_core - cv1.w[6] - SHA256_K_1;
g_p2_cv.b0=b0;g_p2_cv.cv1=cv1;g_p2_cv.c_a0=c_a0;g_p2_cv.c_e0=c_e0;g_p2_cv.c_w1=c_w1;g_p2_cv.c_w1_p4=c_w1+4u;
g_p2_cv.c16_core=c16_core;g_p2_cv.w0_zero=w0_zero;g_p2_cv.E_z=E_z;g_p2_cv.D_z=D_z;
g_p2_cv.ab=cv1.w[0]&cv1.w[1];g_p2_cv.axb=cv1.w[0]^cv1.w[1];g_p2_cv.exf=cv1.w[4]^cv1.w[5];
g_p2_cv.d_hi_lo6=P.d_hi_lo6;g_p2_cv.e_hi_lo6=P.e_hi_lo6;g_p2_cv.d_hi_top4=P.d_hi_top4;g_p2_cv.e_hi_top4=P.e_hi_top4;
g_cv_lo13 = 0u; g_cv_lo16 = 0u;
u32 hit = run_p2_cv1_k6_lo13(P, j_lo, j_hi);
g_so_lo13 = g_so_lo13 + (u64)g_cv_lo13;
g_so_lo16 = g_so_lo16 + (u64)g_cv_lo16;
if (hit) return 1u;
}
}
}
#undef R45_B0_STEP
return 0u;
}
LOCAL_NOINLINE u32 run_window_r45(u64 p2_win_hi, u64 p2_win_lo) {
g_win_n_g1 = 0u;
for (u32 st = 0u; st < R45_SUB_TOP; st++) {
for (u32 so = 0u; so < R45_SUB_OUT; so++) {
if (run_so_block_r45(p2_win_hi, p2_win_lo, st, so)) return 1u;
}
}
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r45(void) {
const u64 p2_lim_hi = R45_G_WIN_HI, p2_lim_lo = R45_G_WIN_LO;
u64 p2_hi = 0ULL, p2_lo = 0ULL;
while (p2_hi < p2_lim_hi || (p2_hi == p2_lim_hi && p2_lo < p2_lim_lo)) {
if (run_window_r45(p2_hi, p2_lo)) return 1u;
p2_lo = p2_lo + 1ULL;
if (p2_lo == 0ULL) p2_hi = p2_hi + 1ULL;
}
return 0u;
}
ALWAYS_INLINE u32 p0_rd(u32 idx){ return g_r_union[idx].v; }
ALWAYS_INLINE void p0_wr(u32 idx,u32 val){ g_r_union[idx].v = val; }
ALWAYS_INLINE u32 p0_msb32(u32 x){ u32 m=0u,bm=1u; for(u32 b=0u;b<32u;b++){ if(x&bm){ m=bm; } bm=bm<<1u; } return m; }
ALWAYS_INLINE u32 p0_ilog2_q4(u32 x){
if(x==0u){ return 0u; }
u32 pos=0u,bm=1u;
for(u32 b=0u;b<32u;b++){ if(x&bm){ pos=b; } bm=bm<<1u; }
u32 y=x,sh=31u-pos;
if(sh&16u){ y=y<<16u; }
if(sh&8u){ y=y<<8u; }
if(sh&4u){ y=y<<4u; }
if(sh&2u){ y=y<<2u; }
if(sh&1u){ y=y<<1u; }
return ((pos+1u)<<4u)|((y>>27u)&15u);
}
ALWAYS_INLINE u32 p0_signed_pat(u32 mask,u32 pat){
u32 neg=0u,bm=1u,pm=1u;
for(u32 b=0u;b<32u;b++){ if(mask&bm){ if(pat&pm){ neg|=bm; } pm=pm<<1u; } bm=bm<<1u; }
return (mask&~neg)-(mask&neg);
}
ALWAYS_INLINE u32 p0_sha256_k0(u32 k){
u32 w0=k,w1=0u,w2=0u,w3=0u,w4=0u,w5=0u,w6=0u,w7=0u,w8=0u,w9=0u,w10=0u,w11=0u,w12=0u,w13=0u,w14=0u,w15=0u;
u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
#define PR(w,kv) sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(w),(kv))
#define PX(wi,wa,wb,wc,kv) do{(wi)=s1(wa)+(wb)+s0(wc)+(wi);PR((wi),(kv));}while(0)
PR(w0,0x428a2f98u);PR(w1,0x71374491u);PR(w2,0xb5c0fbcfu);PR(w3,0xe9b5dba5u);PR(w4,0x3956c25bu);PR(w5,0x59f111f1u);PR(w6,0x923f82a4u);PR(w7,0xab1c5ed5u);
PR(w8,0xd807aa98u);PR(w9,0x12835b01u);PR(w10,0x243185beu);PR(w11,0x550c7dc3u);PR(w12,0x72be5d74u);PR(w13,0x80deb1feu);PR(w14,0x9bdc06a7u);PR(w15,0xc19bf174u);
PX(w0,w14,w9,w1,0xe49b69c1u);PX(w1,w15,w10,w2,0xefbe4786u);PX(w2,w0,w11,w3,0x0fc19dc6u);PX(w3,w1,w12,w4,0x240ca1ccu);
PX(w4,w2,w13,w5,0x2de92c6fu);PX(w5,w3,w14,w6,0x4a7484aau);PX(w6,w4,w15,w7,0x5cb0a9dcu);PX(w7,w5,w0,w8,0x76f988dau);
PX(w8,w6,w1,w9,0x983e5152u);PX(w9,w7,w2,w10,0xa831c66du);PX(w10,w8,w3,w11,0xb00327c8u);PX(w11,w9,w4,w12,0xbf597fc7u);
PX(w12,w10,w5,w13,0xc6e00bf3u);PX(w13,w11,w6,w14,0xd5a79147u);PX(w14,w12,w7,w15,0x06ca6351u);PX(w15,w13,w8,w0,0x14292967u);
PX(w0,w14,w9,w1,0x27b70a85u);PX(w1,w15,w10,w2,0x2e1b2138u);PX(w2,w0,w11,w3,0x4d2c6dfcu);PX(w3,w1,w12,w4,0x53380d13u);
PX(w4,w2,w13,w5,0x650a7354u);PX(w5,w3,w14,w6,0x766a0abbu);PX(w6,w4,w15,w7,0x81c2c92eu);PX(w7,w5,w0,w8,0x92722c85u);
PX(w8,w6,w1,w9,0xa2bfe8a1u);PX(w9,w7,w2,w10,0xa81a664bu);PX(w10,w8,w3,w11,0xc24b8b70u);PX(w11,w9,w4,w12,0xc76c51a3u);
PX(w12,w10,w5,w13,0xd192e819u);PX(w13,w11,w6,w14,0xd6990624u);PX(w14,w12,w7,w15,0xf40e3585u);PX(w15,w13,w8,w0,0x106aa070u);
PX(w0,w14,w9,w1,0x19a4c116u);PX(w1,w15,w10,w2,0x1e376c08u);PX(w2,w0,w11,w3,0x2748774cu);PX(w3,w1,w12,w4,0x34b0bcb5u);
PX(w4,w2,w13,w5,0x391c0cb3u);PX(w5,w3,w14,w6,0x4ed8aa4au);PX(w6,w4,w15,w7,0x5b9cca4fu);PX(w7,w5,w0,w8,0x682e6ff3u);
PX(w8,w6,w1,w9,0x748f82eeu);PX(w9,w7,w2,w10,0x78a5636fu);PX(w10,w8,w3,w11,0x84c87814u);PX(w11,w9,w4,w12,0x8cc70208u);
PX(w12,w10,w5,w13,0x90befffau);PX(w13,w11,w6,w14,0xa4506cebu);PX(w14,w12,w7,w15,0xbef9a3f7u);PX(w15,w13,w8,w0,0xc67178f2u);
#undef PX
#undef PR
return SHA256_IV_0 + a;
}
ALWAYS_INLINE void p0_add_s0_col(u32 bm,u32 col){ u32 rm=1u; for(u32 r=0u;r<32u;r++){ if(col&rm){ p0_wr(800u+r,p0_rd(800u+r)|bm); } rm=rm<<1u; } }
ALWAYS_INLINE u32 p0_gf2_find_piv(u32 cm,u32 pr,u32 nr){ for(u32 r=0u;r<64u;r++){ if(r>=nr){ break; } if(r>=pr&&(p0_rd(r)&cm)){ return r; } } return 64u; }
ALWAYS_INLINE void p0_gf2_elim_col(u32 cm,u32 pr,u32 nr,u32 prow,u32 prhs){ for(u32 r=0u;r<64u;r++){ if(r>=nr){ break; } if(r!=pr&&(p0_rd(r)&cm)){ p0_wr(r,p0_rd(r)^prow); p0_wr(64u+r,p0_rd(64u+r)^prhs); } } }
ALWAYS_INLINE u32 p0_gf2_vec_for_free(u32 cm,u32 pr){ u32 v=cm; for(u32 r=0u;r<32u;r++){ if(r>=pr){ break; } if(p0_rd(r)&cm){ v|=p0_rd(128u+r); } } return v; }
ALWAYS_INLINE u32 p0_gf2_solve(u32 nr,u32 *out_x0,u32 *out_dim){
u32 pr=0u,piv_mask=0u,cm=1u;
for(u32 c=0u;c<32u;c++){
u32 p=p0_gf2_find_piv(cm,pr,nr);
if(p!=64u){ u32 tr=p0_rd(pr);p0_wr(pr,p0_rd(p));p0_wr(p,tr); u32 tb=p0_rd(64u+pr);p0_wr(64u+pr,p0_rd(64u+p));p0_wr(64u+p,tb);
p0_gf2_elim_col(cm,pr,nr,p0_rd(pr),p0_rd(64u+pr)); p0_wr(128u+pr,cm); piv_mask|=cm; pr=pr+1u; }
cm=cm<<1u;
}
for(u32 r=0u;r<64u;r++){ if(r>=nr){ break; } if(r>=pr&&p0_rd(64u+r)!=0u){ return 0u; } }
u32 x0=0u,dim=0u;
for(u32 r=0u;r<32u;r++){ if(r>=pr){ break; } if(p0_rd(64u+r)){ x0|=p0_rd(128u+r); } }
cm=1u;
for(u32 c=0u;c<32u;c++){ if((piv_mask&cm)==0u){ p0_wr(192u+dim,p0_gf2_vec_for_free(cm,pr)); dim=dim+1u; } cm=cm<<1u; }
*out_x0=x0; *out_dim=dim; return 1u;
}
ALWAYS_INLINE void p0_lsb_pass(u32 off,u32 n){
for(u32 j=0u;j<15u;j++){ if(j+1u>=n){ break; } u32 a=p0_rd(off+j),b=p0_rd(off+j+1u); if((a&(0u-a))>(b&(0u-b))){ p0_wr(off+j,b); p0_wr(off+j+1u,a); } }
}
ALWAYS_INLINE void p0_sort_lsb(u32 off,u32 n){ for(u32 i=0u;i<15u;i++){ if(i>=n){ break; } p0_lsb_pass(off,n); } }
ALWAYS_INLINE u32 p0_gf2_emit_sols(u32 x0,u32 dim,u32 out_off,u32 cur_n,u32 cap,u32 spread){
if(cap==0u||cur_n>=cap) return cur_n;
u32 cnt=(dim<32u)?mask1_u32_const(dim):0xFFFFFFFFu, rem=cap-cur_n, mlim=(cnt<rem)?cnt:rem;
if(spread){
u32 v0=(dim>0u)?p0_rd(192u):0u, v1=(dim>1u)?p0_rd(192u+(dim>>2u)):0u, v2=(dim>2u)?p0_rd(192u+(dim>>1u)):0u;
u32 v3=(dim>3u)?p0_rd(192u+dim-(dim>>2u)-1u):0u, v4=(dim>4u)?p0_rd(192u+dim-1u):0u;
u32 pl=(dim>=15u)?32u:8u, slim=(mlim<pl)?mlim:pl;
for(u32 m=0u;m<32u;m++){ if(m>=slim){ break; } p0_wr(out_off+cur_n, x0^((m&1u)?v0:0u)^((m&2u)?v1:0u)^((m&4u)?v2:0u)^((m&8u)?v3:0u)^((m&16u)?v4:0u)); cur_n=cur_n+1u; }
return cur_n;
}
u32 v0=(dim>0u)?p0_rd(192u):0u,v1=(dim>1u)?p0_rd(193u):0u,v2=(dim>2u)?p0_rd(194u):0u,v3=(dim>3u)?p0_rd(195u):0u,v4=(dim>4u)?p0_rd(196u):0u,v5=(dim>5u)?p0_rd(197u):0u;
for(u32 m=0u;m<64u;m++){ if(m>=mlim){ break; } p0_wr(out_off+cur_n, x0^((m&1u)?v0:0u)^((m&2u)?v1:0u)^((m&4u)?v2:0u)^((m&8u)?v3:0u)^((m&16u)?v4:0u)^((m&32u)?v5:0u)); cur_n=cur_n+1u; }
return cur_n;
}
typedef struct { u32 k0,k1,k2,k3,k4,k5,k6,k7,v0,v1,v2,v3,v4,v5,v6,v7; } p0_ms_t;
ALWAYS_INLINE u32 p0_sweq(u32 *kw,u32 *vw,u32 m,u32 val,u32 *chg){ if(((*kw)&m)&((*vw)^val)){ return 0u; } u32 a=m&(~(*kw)); if(a){*kw|=a;*vw|=(val&a);*chg=1u;} return 1u; }
ALWAYS_INLINE u32 p0_xor3(u32 *ka,u32 *va,u32 *kb,u32 *vb,u32 *kc,u32 *vc,u32 *chg){
if((((*va)^(*vb)^(*vc))&((*ka)&(*kb)&(*kc)))!=0u) return 0u;
u32 dc=(*ka)&(*kb)&(~(*kc)); if(dc){*kc|=dc;*vc|=(((*va)^(*vb))&dc);*chg=1u;}
u32 db=(*ka)&(*kc)&(~(*kb)); if(db){*kb|=db;*vb|=(((*va)^(*vc))&db);*chg=1u;}
u32 da=(*kb)&(*kc)&(~(*ka)); if(da){*ka|=da;*va|=(((*vb)^(*vc))&da);*chg=1u;}
return 1u;
}
ALWAYS_INLINE u32 p0_addc(u32 *kx,u32 *vx,u32 *ky,u32 *vy,u32 *kdx,u32 *vdx,u32 *kc,u32 *vc,u32 d,u32 *chg){
if(!p0_xor3(kx,vx,ky,vy,kdx,vdx,chg)) return 0u;
if((((*vdx)^(*vc)^d)&((*kdx)&(*kc)))!=0u) return 0u;
u32 dc=(*kdx)&(~(*kc)); if(dc){*kc|=dc;*vc|=(((*vdx)^d)&dc);*chg=1u;}
u32 ddx=(*kc)&(~(*kdx)); if(ddx){*kdx|=ddx;*vdx|=(((*vc)^d)&ddx);*chg=1u;}
u32 dx0=(*kdx)&(~(*vdx))&0x7FFFFFFFu, dx1=(*kdx)&(*vdx)&0x7FFFFFFFu;
if(dx0&&!p0_sweq(kc,vc,dx0<<1u,(d&dx0)<<1u,chg)) return 0u;
if(dx1){ u32 kxx=(*kx)&dx1; if(kxx&&!p0_sweq(kc,vc,kxx<<1u,((*vx)&kxx)<<1u,chg))return 0u;
u32 kcp=((*kc)>>1u)&dx1; if(kcp&&!p0_sweq(kx,vx,kcp,((*vc)>>1u)&kcp,chg))return 0u; }
u32 cd=((*kc)>>1u)&(((*vc)>>1u)^d)&0x7FFFFFFFu;
if(cd){ if(!p0_sweq(kdx,vdx,cd,cd,chg))return 0u; if(!p0_sweq(kx,vx,cd,((*vc)>>1u)&cd,chg))return 0u; }
u32 f0=(((*kc)>>1u)&(~(((*vc)>>1u)^d)))&((*kx)&((*vx)^d))&0x7FFFFFFFu;
if(f0&&!p0_sweq(kdx,vdx,f0,0u,chg)) return 0u;
return 1u;
}
ALWAYS_INLINE u32 p0_lmap(u32 *ks,u32 *vs,u32 *kd,u32 *vd,u32 *chg){
u32 k0=ROR7(*ks),v0=ROR7(*vs),k1=ROR18(*ks),v1=ROR18(*vs),k2=((*ks)>>3u)|0xE0000000u,v2=(*vs)>>3u;
if(((v0^v1^v2^(*vd))&(k0&k1&k2&(*kd)))!=0u) return 0u;
u32 dd=k0&k1&k2&(~(*kd)); if(dd){*kd|=dd;*vd|=((v0^v1^v2)&dd);*chg=1u;}
u32 d0=k1&k2&(*kd)&(~k0); if(d0){ u32 val=(v1^v2^(*vd))&d0; if(!p0_sweq(ks,vs,(d0<<7u)|(d0>>25u),(val<<7u)|(val>>25u),chg))return 0u; }
u32 d1=k0&k2&(*kd)&(~k1); if(d1){ u32 val=(v0^v2^(*vd))&d1; if(!p0_sweq(ks,vs,(d1<<18u)|(d1>>14u),(val<<18u)|(val>>14u),chg))return 0u; }
u32 d2=k0&k1&(*kd)&(~k2); if(d2){ u32 val=(v0^v1^(*vd))&d2; if(!p0_sweq(ks,vs,d2<<3u,val<<3u,chg))return 0u; }
return 1u;
}
ALWAYS_INLINE u32 p0_prop(p0_ms_t *s,u32 d,u32 c){
for(u32 it=0u;it<16u;it++){
u32 chg=0u;
if(!p0_addc(&s->k0,&s->v0,&s->k1,&s->v1,&s->k2,&s->v2,&s->k3,&s->v3,d,&chg))return 0u;
if(!p0_addc(&s->k4,&s->v4,&s->k5,&s->v5,&s->k6,&s->v6,&s->k7,&s->v7,c,&chg))return 0u;
if(!p0_lmap(&s->k0,&s->v0,&s->k4,&s->v4,&chg))return 0u;
if(!p0_lmap(&s->k1,&s->v1,&s->k5,&s->v5,&chg))return 0u;
if(!p0_lmap(&s->k2,&s->v2,&s->k6,&s->v6,&chg))return 0u;
if(chg==0u) return 1u;
} return 1u;
}
ALWAYS_INLINE void p0_stk_push(u32 sp,p0_ms_t s){
u32 o=256u+(sp<<4u);
p0_wr(o+0u,s.k0);p0_wr(o+1u,s.k1);p0_wr(o+2u,s.k2);p0_wr(o+3u,s.k3);p0_wr(o+4u,s.k4);p0_wr(o+5u,s.k5);p0_wr(o+6u,s.k6);p0_wr(o+7u,s.k7);
p0_wr(o+8u,s.v0);p0_wr(o+9u,s.v1);p0_wr(o+10u,s.v2);p0_wr(o+11u,s.v3);p0_wr(o+12u,s.v4);p0_wr(o+13u,s.v5);p0_wr(o+14u,s.v6);p0_wr(o+15u,s.v7);
}
ALWAYS_INLINE p0_ms_t p0_stk_pop(u32 sp){
u32 o=256u+(sp<<4u);
p0_ms_t s={p0_rd(o+0u),p0_rd(o+1u),p0_rd(o+2u),p0_rd(o+3u),p0_rd(o+4u),p0_rd(o+5u),p0_rd(o+6u),p0_rd(o+7u),
p0_rd(o+8u),p0_rd(o+9u),p0_rd(o+10u),p0_rd(o+11u),p0_rd(o+12u),p0_rd(o+13u),p0_rd(o+14u),p0_rd(o+15u)}; return s;
}
ALWAYS_INLINE u32 p0_load_eqs(p0_ms_t s){
u32 nr=0u,bm=1u;
for(u32 b=0u;b<32u;b++){
if(s.k0&bm){ p0_wr(nr,bm); p0_wr(64u+nr,(s.v0&bm)?1u:0u); nr=nr+1u; }
if(s.k4&bm){ p0_wr(nr,p0_rd(800u+b)); p0_wr(64u+nr,(s.v4&bm)?1u:0u); nr=nr+1u; }
bm=bm<<1u;
} return nr;
}
ALWAYS_INLINE u32 p0_ds0_cnt(u32 d,u32 c,u32 out_off,u32 *out_n,u32 cap,u32 spread,u32 max_it){
p0_ms_t s0_={0u,0u,0u,1u,0u,0u,0u,1u,0u,0u,0u,0u,0u,0u,0u,0u}; p0_stk_push(0u,s0_); u32 sp=1u,tot=0u,nout=0u;
for(u32 it=0u;it<4096u;it++){
if(sp==0u||it>=max_it){ break; }
sp=sp-1u; p0_ms_t s=p0_stk_pop(sp);
if(!p0_prop(&s,d,c)){ continue; }
u32 ux=(~s.k3)&0xFFFFFFFEu;
if(ux!=0u){ u32 m=ux&(0u-ux); if(sp+2u<=32u){ p0_ms_t s1=s;s1.k3|=m;s1.v3|=m;p0_stk_push(sp,s1);sp=sp+1u; s.k3|=m;p0_stk_push(sp,s);sp=sp+1u; } continue; }
u32 uu=(~s.k7)&0xFFFFFFFEu;
if(uu!=0u){ u32 m=uu&(0u-uu); if(sp+2u<=32u){ p0_ms_t s1=s;s1.k7|=m;s1.v7|=m;p0_stk_push(sp,s1);sp=sp+1u; s.k7|=m;p0_stk_push(sp,s);sp=sp+1u; } continue; }
u32 nr=p0_load_eqs(s),x0=0u,dim=0u;
if(p0_gf2_solve(nr,&x0,&dim)){ if(dim<32u){ tot=tot+mask1_u32_const(dim); } if(cap>0u&&nout<cap){ nout=p0_gf2_emit_sols(x0,dim,out_off,nout,cap,spread); } }
}
if(out_n!=0){ *out_n=nout; }
return tot;
}
ALWAYS_INLINE void p0_sg2q_layer(u32 ca_b,u32 ce_b,u32 xa_b,u32 ap_b,u32 me_b,u32 ve_b,u32 pc,u32 src_o,u32 dst_o){
for(u32 sp=0u;sp<256u;sp++){
u32 s=sp>>6u,p=sp&63u,sA0=ca_b+(s>>1u),sE0=ce_b+(s&1u),sA1=sA0+1u,sE1=sE0+1u;
u32 ok0=((xa_b==0u)||((sA0&1u)==ap_b))&&((me_b==0u)||((sE0&1u)==ve_b));
u32 ok1=((xa_b==0u)||((sA1&1u)==ap_b))&&((me_b==0u)||((sE1&1u)==ve_b));
u32 ns0=((sA0>>1u)<<1u)|(sE0>>1u),ns1=((sA1>>1u)<<1u)|(sE1>>1u),acc=0u;
if(ok0) acc=acc+p0_rd(src_o+(ns0<<6u)+p);
if(ok1) acc=acc+p0_rd(src_o+(ns1<<6u)+(p^pc));
p0_wr(dst_o+sp,acc);
}
}
ALWAYS_INLINE u32 p0_sg2q_dp(u32 ca,u32 ce,u32 ptgt){
u32 cur_o=1536u,nxt_o=1792u,bm=0x80000000u;
for(u32 sp=0u;sp<256u;sp++){ p0_wr(cur_o+sp,((sp&63u)==ptgt)?1u:0u); }
for(u32 rev=0u;rev<32u;rev++){
u32 b=31u-rev;
p0_sg2q_layer((ca&bm)?1u:0u,(ce&bm)?1u:0u,(g_p0_core_xa&bm)?1u:0u,(g_p0_ring_apm&bm)?1u:0u,(g_p0_me4_2q&bm)?1u:0u,(g_p0_ve4_2q&bm)?1u:0u,p0_rd(2048u+b),cur_o,nxt_o);
u32 tmp=cur_o;cur_o=nxt_o;nxt_o=tmp;bm=bm>>1u;
} return p0_rd(cur_o);
}
ALWAYS_INLINE u32 p0_s1_row(u32 bm){ u32 rw=0u,jm=1u; for(u32 j=0u;j<32u;j++){ if(s1(jm)&bm){ rw|=jm; } jm=jm<<1u; } return rw; }
ALWAYS_INLINE u32 p0_S1_row(u32 bm){ u32 rw=0u,jm=1u; for(u32 j=0u;j<32u;j++){ if(S1(jm)&bm){ rw|=jm; } jm=jm<<1u; } return rw; }
ALWAYS_INLINE u32 p0_eval_e13(u32 d13,u32 nf17){ u32 sm=0u; for(u32 q=0u;q<32u;q++){ if(q>=nf17){ break; } sm=sm+p0_ds0_cnt(d13,B31_DK-p0_rd(1280u+q),0u,0,0u,0u,512u); } return sm; }
ALWAYS_INLINE u32 p0_eval_e12(u32 d18){ u32 sm=0u; for(u32 ab=0u;ab<64u;ab++){ u32 d12=p0_rd(1280u+((ab>>3u)<<2u)),d11=d18-p0_rd(1312u+((ab&7u)<<2u)); sm=sm+p0_ds0_cnt(d12,0u-g_p0_dw20-d11,0u,0,0u,0u,512u); } return sm; }
ALWAYS_INLINE u32 p0_eval_e11(u32 d17,u32 d18,u32 f15_off){ u32 sm=0u; for(u32 ab=0u;ab<64u;ab++){ u32 d11=d18-p0_rd(1312u+((ab>>3u)<<2u)),d10=d17-p0_rd(f15_off+((ab&7u)<<1u)); sm=sm+p0_ds0_cnt(d11,0u-g_p0_dw19-d10,0u,0,0u,0u,512u); } return sm; }
ALWAYS_INLINE u32 p0_eval_p10(u32 d17,u32 t10,u32 f15_off){ u32 cnt=0u; for(u32 q=0u;q<16u;q++){ u32 d10=d17-p0_rd(f15_off+q); if(p0_ds0_cnt(d10,t10,0u,0,0u,0u,512u)>0u){ cnt=cnt+1u; } } return cnt; }
LOCAL_NOINLINE u32 preprocess_select_path_and_witness_r45(void) {
u32 DK=B31_DK,S0D=S0(DK),S1D=S1(DK),X20=s0(DK),Y21=s1(DK),Z15=s1(X20),X19=s0(X20),X18=s0(X19),Z14=s1(X19);
g_p0_m_e20=S0D; g_p0_e1_20=S0D; g_p0_m_a20=S0D|S1D; g_p0_core_xa=DK|g_p0_m_a20; g_p0_ring_apm=g_p0_core_xa;
g_p0_a1_20=S1D^ROR11(DK); g_p0_a2_20=S0D|ROR11(DK); g_p0_m_e21=S1(S1D); g_p0_e1_21=S0D&g_p0_m_e21; g_p0_e2_21=g_p0_m_e21&(~S0D);
g_p0_de19=DK-g_p0_e1_21; g_p0_me4_2q=(S0D^g_p0_e1_21)|g_p0_e2_21; g_p0_ve4_2q=S0D^g_p0_e1_21; g_p0_dw20=0u-X20;
for(u32 r=0u;r<32u;r++){ p0_wr(800u+r,0u); }
{ u32 bm=1u; for(u32 b=0u;b<32u;b++){ p0_add_s0_col(bm,s0(bm)); bm=bm<<1u; } }
u32 k6_m0=X20|g_p0_core_xa|g_p0_m_e21, k6_ms1=S1(g_p0_m_e21), nr=0u, bm=1u;
for(u32 b=0u;b<32u;b++){
if(k6_m0&bm){ p0_wr(nr,bm); p0_wr(64u+nr,0u); nr=nr+1u; }
if(X19&bm){ p0_wr(nr,p0_rd(800u+b)); p0_wr(64u+nr,0u); nr=nr+1u; }
if(Z15&bm){ p0_wr(nr,p0_s1_row(bm)); p0_wr(64u+nr,0u); nr=nr+1u; }
if(k6_ms1&bm){ p0_wr(nr,p0_S1_row(bm)); p0_wr(64u+nr,0u); nr=nr+1u; }
bm=bm<<1u;
}
u32 x0_k6=0u,dim_k6=0u;
if(!p0_gf2_solve(nr,&x0_k6,&dim_k6)||dim_k6!=6u) return 0u;
g_p0_k6_0=p0_rd(192u);g_p0_k6_1=p0_rd(193u);g_p0_k6_2=p0_rd(194u);g_p0_k6_3=p0_rd(195u);g_p0_k6_4=p0_rd(196u);g_p0_k6_5=p0_rd(197u);
g_p0_k6_m0=p0_msb32(g_p0_k6_0);g_p0_k6_m1=p0_msb32(g_p0_k6_1);g_p0_k6_m2=p0_msb32(g_p0_k6_2);
g_p0_k6_m3=p0_msb32(g_p0_k6_3);g_p0_k6_m4=p0_msb32(g_p0_k6_4);g_p0_k6_m5=p0_msb32(g_p0_k6_5);
u32 k6_sup=0u,pin_b=0u;
for(u32 j=0u;j<6u;j++){ u32 v=p0_rd(192u+j); k6_sup|=v; if((v&(v-1u))==0u&&v>pin_b) pin_b=v; }
u32 msb_e20=p0_msb32(g_p0_m_e20),msb_k6=p0_msb32(k6_sup),lsb_k6=k6_sup&(0u-k6_sup);
g_p0_k6_sup=k6_sup; g_p0_pin_b16=pin_b; g_p0_cg4m=g_p0_e1_21|msb_k6; g_p0_cg2m=k6_sup|(msb_e20>>1u);
g_p0_cg0m=g_p0_cg2m|(msb_e20>>2u)|(ROR11(DK)>>1u)|ROR2(lsb_k6);
g_p0_u0_clr=~(g_p0_core_xa|g_p0_cg0m); g_p0_u2_clr=~(g_p0_m_e21|g_p0_cg2m);
u32 best_f16=0u,b_img21=0xFFFFFFFFu,b_d15=0xFFFFFFFFu;
for(u32 pi=0u;pi<8u;pi++){
u32 img=p0_signed_pat(Y21,pi), dw16=0u-img;
for(u32 p15=0u;p15<512u;p15++){
u32 nd15=p0_signed_pat(Z15,p15), d15=0u-nd15;
u32 c16=p0_ds0_cnt(dw16,nd15,0u,0,0u,0u,256u);
if(c16>best_f16||(c16==best_f16&&(img<b_img21||(img==b_img21&&d15<b_d15)))){ best_f16=c16;b_img21=img;b_d15=d15; }
}
}
g_p0_img21=b_img21; g_p0_dw16=0u-b_img21; g_p0_dw15=b_d15;
u32 lsb_x19=X19&(0u-X19); g_p0_dw19=(X19&~lsb_x19)-lsb_x19;
u32 nr20=0u,neg_nd19=(X19-(0u-g_p0_dw19))>>1u,neg_nd15=(Z15-(0u-g_p0_dw15))>>1u;
bm=1u;
for(u32 b=0u;b<32u;b++){
if(X20&bm){ p0_wr(nr20,bm); p0_wr(64u+nr20,1u); nr20=nr20+1u; }
if(X19&bm){ p0_wr(nr20,p0_rd(800u+b)); p0_wr(64u+nr20,(neg_nd19&bm)?1u:0u); nr20=nr20+1u; }
if(Z15&bm){ p0_wr(nr20,p0_s1_row(bm)); p0_wr(64u+nr20,(neg_nd15&bm)?1u:0u); nr20=nr20+1u; }
bm=bm<<1u;
}
bm=1u;
for(u32 b=0u;b<32u;b++){ if(g_p0_k6_sup&bm){ p0_wr(nr20,bm); p0_wr(64u+nr20,0u); nr20=nr20+1u; } bm=bm<<1u; }
u32 w20_dim=0u;
if(!p0_gf2_solve(nr20,&g_p0_w20_l,&w20_dim)||w20_dim!=10u) return 0u;
p0_sort_lsb(192u,10u);
g_p0_wlow0=p0_rd(192u);g_p0_wlow1=p0_rd(193u);g_p0_wlow2=p0_rd(194u);g_p0_wlow3=p0_rd(195u);g_p0_wlow4=p0_rd(196u);
g_p0_whi0=p0_rd(197u);g_p0_whi1=p0_rd(198u);g_p0_whi2=p0_rd(199u);g_p0_whi3=p0_rd(200u);g_p0_whi4=p0_rd(201u);
u32 nf16=0u; p0_ds0_cnt(g_p0_dw16,0u-g_p0_dw15,1360u,&nf16,32u,1u,1024u);
if(nf16<32u) return 0u;
for(u32 q=0u;q<32u;q++){ p0_wr(1312u+q,ds1_add(p0_rd(1360u+q),g_p0_dw16)); }
u32 tgt_x17=(Y21<<1u)|(1u<<16u)|(1u<<17u),X17=0u,d_x17=0u;
bm=1u; for(u32 b=0u;b<32u;b++){ p0_wr(b,p0_rd(800u+b)); p0_wr(64u+b,(tgt_x17&bm)?1u:0u); bm=bm<<1u; }
if(!p0_gf2_solve(32u,&X17,&d_x17)) return 0u;
u32 best_c15=0u, n_live14=0u;
for(u32 p14=0u;p14<128u;p14++){
u32 dkm14=p0_signed_pat(Z14,p14), c15=p0_ds0_cnt(g_p0_dw15,dkm14,0u,0,0u,0u,4096u);
if(c15>best_c15){ best_c15=c15; }
}
for(u32 p14=0u;p14<128u;p14++){
u32 dkm14=p0_signed_pat(Z14,p14), nf15=0u, c15=p0_ds0_cnt(g_p0_dw15,dkm14,1360u,&nf15,16u,1u,4096u);
if(c15>=(best_c15-(best_c15>>5u))&&nf15==16u&&n_live14<64u){
p0_wr(2100u+n_live14,DK-dkm14); u32 boff=2560u+(n_live14<<4u);
for(u32 q=0u;q<16u;q++){ p0_wr(boff+q,ds1_add(p0_rd(1360u+q),g_p0_dw15)); }
n_live14=n_live14+1u;
}
}
u32 best_sc=0u,b_d17=0u,b_d18=0u,b_w18_0=0u,b_w18_1=0u,b_d13=0u,b_d14=0u,b_w14=0u,b_dw9=0u;
for(u32 p17=0u;p17<64u;p17++){
u32 d17=p0_signed_pat(X17,p17),nf17=0u; p0_ds0_cnt(d17,g_p0_img21<<1u,1216u,&nf17,32u,1u,256u);
if(nf17<32u) continue;
for(u32 q=0u;q<32u;q++){ p0_wr(1280u+q,g_p0_dw19-ds1_add(p0_rd(1216u+q),d17)); }
for(u32 p18=0u;p18<256u;p18++){
u32 nd18=p0_signed_pat(X18&0x7FFFFFFFu,p18)+DK, d18=0u-nd18, nw18=0u;
if(p0_ds0_cnt(d18,0u-d17,960u,&nw18,32u,0u,256u)==0u) continue;
u32 e12_s=0u,e12_done=0u;
for(u32 i=0u;i<32u;i++){
if(i>=nw18) break;
u32 w18_i=p0_rd(960u+i),d13=g_p0_dw20-ds1_add(w18_i,d18),w18_p=w18_i^8u;
if(w18_p<w18_i||ds0_add(w18_p,d18)!=(0u-d17)||(g_p0_dw20-ds1_add(w18_p,d18))!=d13) continue;
if(e12_done==0u){ e12_s=p0_eval_e12(d18); e12_done=1u; }
u32 e13_s=p0_eval_e13(d13,nf17); if(e13_s==0u) continue;
u32 sc1312=p0_ilog2_q4(e13_s)+p0_ilog2_q4(e12_s+1u);
for(u32 l14=0u;l14<64u;l14++){
if(l14>=n_live14) break;
u32 d14=p0_rd(2100u+l14),nw14=0u;
if(p0_ds0_cnt(d14,0u-d13,1024u,&nw14,64u,0u,512u)==0u) continue;
u32 f15_off=2560u+(l14<<4u), e11_s=p0_eval_e11(d17,d18,f15_off);
if(e11_s==0u) continue;
u32 sc_base=sc1312+p0_ilog2_q4(e11_s);
for(u32 k=0u;k<64u;k++){
if(k>=nw14) break;
u32 w14=p0_rd(1024u+k),dw9=g_p0_dw16-ds1_add(w14,d14);
if((dw9&1u)!=0u||p0_ds0_cnt(dw9,0u-d17,0u,0,0u,0u,512u)<64u) continue;
u32 p10_c=p0_eval_p10(d17,0u-(d18+dw9),f15_off);
if(p10_c<2u) continue;
u32 sc=sc_base+p0_ilog2_q4(p10_c);
if(sc>best_sc){ best_sc=sc;b_d17=d17;b_d18=d18;b_w18_0=w18_i;b_w18_1=w18_p;b_d13=d13;b_d14=d14;b_w14=w14;b_dw9=dw9; }
}
}
}
}
}
if(best_sc==0u) return 0u;
g_p0_dw17=b_d17;g_p0_dw18=b_d18;g_p0_w18_0=b_w18_0;g_p0_w18_1=b_w18_1;
g_p0_dw13=b_d13;g_p0_dw14=b_d14;g_p0_w14_const=b_w14;g_p0_dw9=b_dw9;g_p0_t10=0u-(b_d18+b_dw9);
u32 nr19=0u,neg_d19=(X19-g_p0_dw19)>>1u,neg_nd18=((X18&0x7FFFFFFFu)-((0u-b_d18)&0x7FFFFFFFu))>>1u,neg_dkm14=(Z14-(DK-b_d14))>>1u;
bm=1u;
for(u32 b=0u;b<32u;b++){
if(X19&bm){ p0_wr(nr19,bm); p0_wr(64u+nr19,(neg_d19&bm)?1u:0u); nr19=nr19+1u; }
if(b<31u&&(X18&bm)){ p0_wr(nr19,p0_rd(800u+b)); p0_wr(64u+nr19,(neg_nd18&bm)?1u:0u); nr19=nr19+1u; }
if(Z14&bm){ p0_wr(nr19,p0_s1_row(bm)); p0_wr(64u+nr19,(neg_dkm14&bm)?1u:0u); nr19=nr19+1u; }
bm=bm<<1u;
}
u32 w19_dim=0u;
if(!p0_gf2_solve(nr19,&g_p0_w19_base,&w19_dim)||w19_dim!=15u) return 0u;
p0_sort_lsb(192u,15u);
g_p0_b15_0=p0_rd(192u);g_p0_b15_1=p0_rd(193u);g_p0_b15_2=p0_rd(194u);g_p0_b15_3=p0_rd(195u);g_p0_b15_4=p0_rd(196u);
g_p0_b15_5=p0_rd(197u);g_p0_b15_6=p0_rd(198u);g_p0_b15_7=p0_rd(199u);g_p0_b15_8=p0_rd(200u);g_p0_b15_9=p0_rd(201u);
g_p0_b15_10=p0_rd(202u);g_p0_b15_11=p0_rd(203u);g_p0_b15_12=p0_rd(204u);g_p0_b15_13=p0_rd(205u);g_p0_b15_14=p0_rd(206u);
g_p0_w19_v0=g_p0_w19_base; g_p0_w19_v1=g_p0_w19_v0^g_p0_b15_2; g_p0_w19_v2=g_p0_w19_v0^g_p0_b15_1; g_p0_w19_v3=g_p0_w19_v2^g_p0_b15_2;
g_p0_w19_v4=g_p0_w19_v0^g_p0_b15_0; g_p0_w19_v5=g_p0_w19_v4^g_p0_b15_2; g_p0_w19_v6=g_p0_w19_v4^g_p0_b15_1; g_p0_w19_v7=g_p0_w19_v6^g_p0_b15_2;
u32 nw9=0u;
if(p0_ds0_cnt(b_dw9,0u-b_d17,1360u,&nw9,1u,0u,4096u)==0u||nw9==0u) return 0u;
g_p0_w9_wit=p0_rd(1360u);
if(ds0_add(g_p0_w9_wit,b_dw9)!=(0u-b_d17)) return 0u;
u32 w21_0=0u,ptgt=0u;
for(u32 w=0u;w<65536u;w++){ if(ds0_add(w,DK)==(0u-g_p0_dw20)&&ds1_add(w,DK)==g_p0_img21){ w21_0=w; break; } }
bm=1u;
for(u32 b=0u;b<32u;b++){
u32 a=s0(bm),e=s1(bm),pc=0u,k0m=1u,k1m=8u,jm=1u;
for(u32 j=0u;j<32u;j++){ if(X20&jm){if(a&jm){pc|=k0m;}k0m=k0m<<1u;} if(Y21&jm){if(e&jm){pc|=k1m;}k1m=k1m<<1u;} jm=jm<<1u; }
p0_wr(2048u+b,pc); bm=bm<<1u;
}
{ u32 a0=s0(w21_0),e0=s1(w21_0),k0m=1u,k1m=8u,jm=1u;
for(u32 j=0u;j<32u;j++){ if(X20&jm){if(a0&jm){ptgt|=k0m;}k0m=k0m<<1u;} if(Y21&jm){if(e0&jm){ptgt|=k1m;}k1m=k1m<<1u;} jm=jm<<1u; } }
u32 best_sg=0u,b_ca=0u;
for(u32 k=0u;k<4096u;k++){ u32 ca=p0_sha256_k0(k),g=p0_sg2q_dp(ca,ca,ptgt); if(g>best_sg){ best_sg=g; b_ca=ca; } }
if(best_sg==0u) return 0u;
g_p0_ring_ca=b_ca; g_p0_ring_ce=b_ca;
u32 w21_ok=0u,w21_base=g_p0_ring_apm-b_ca;
for(u32 k=0u;k<1048576u;k++){
u32 w=w21_base+k;
if(ds0_add(w,DK)==(0u-g_p0_dw20)&&ds1_add(w,DK)==g_p0_img21&&((b_ca+w)&g_p0_core_xa)==g_p0_ring_apm&&((b_ca+w)&g_p0_me4_2q)==g_p0_ve4_2q){
g_p0_w21_ref=w; w21_ok=1u; break;
}
}
if(w21_ok==0u) return 0u;
g_p0_a21=g_p0_ring_ca+g_p0_w21_ref; g_p0_e21=g_p0_ring_ce+g_p0_w21_ref;
g_p0_kw21L=SHA256_K_21+g_p0_w21_ref; g_p0_kw21R=SHA256_K_21+(g_p0_w21_ref+B31_DK);
g_p0_k20R=SHA256_K_20+g_p0_dw20; g_p0_k19R=SHA256_K_19+g_p0_dw19;
g_p0_kw18L0=SHA256_K_18+g_p0_w18_0; g_p0_kw18R0=SHA256_K_18+(g_p0_w18_0+g_p0_dw18);
g_p0_kw18L1=SHA256_K_18+g_p0_w18_1; g_p0_kw18R1=SHA256_K_18+(g_p0_w18_1+g_p0_dw18);
g_p0_dw17p9=g_p0_dw9+g_p0_dw17;
return 1u;
}
u32 r45_p9_cg25_v8_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
g_coin0=coins0;g_coin1=coins1;g_coin2=coins2;g_coin3=coins3;g_coin4=coins4;g_coin5=coins5;g_coin6=coins6;g_coin7=coins7;
g_ncores = 0u; g_p1_found_core = 0u; g_r45_found = 0u;
g_rng_ctr_0 = 0ULL; g_rng_ctr_1 = 0ULL; g_rng_ctr_2 = 0ULL; g_rng_ctr_3 = 0ULL;
if (!preprocess_select_path_and_witness_r45()) return 0u;
if (!phase1_collect_routeB_cores()) return 0u;
return phase2_online_r45();
}
```

---

## Appendix F: Uncapped Whole-Unit `B_det` Ceilings & Participant-Run / Organizer-Run Census Receipts (`H8-phase1-window-cap-census`)

- **1. Exact Deterministic Uncapped Inner-Loop Ceilings `B_det` (Derived Strictly From Uncapped Loop Geometry — ZERO Per-Outer Caps, ZERO Per-`CV_1` Caps, `0.00e+00` Per-Outer / Per-`CV_1` Truncation!):**
  - *Uncapped `32 x 8 x 4` Lazy Coset Tree & 1-Bit Boolean Wallace/CSA DFS (`1,024` `w20_base` x `65,536` leaves = `2^26` leaves/outer):* Exact branching geometry yields **`B_det_b1 = 256`** (`< 512` `bool_inc9`), **`B_det_b3 = 512`** (`< 1,024` `bool_inc10`), **`B_det_b17 = 1,024`** (`< 2,048` `bool_inc11`), **`B_det_quad = 2,048`** (`< 4,096` `bool_inc12`), **`B_det_pair = 67,092,992` -> `B_det_pair_hi = 2,164,291`** (`< 2^22` `bool_inc22`), **`B_det_ex1 = 295,716,864` -> `B_det_ex1_hi = 9,539,254`** (`< 2^24` `bool_inc24`), and **`B_det_eq18 = 67,108,864 = 2^26`** (`< 2^27` `bool_inc27`) — zero counter wraps!
  - *Downstream Whole-Outer Ceilings (`P1_D_MAX_HOST = 4,096`, `P1_DFS_ITERS_HOST = 262,144`, `P1_OUT_CAP_R17 = 1,024`, `P1_OUT_CAP_R16 = 1,024`, `P1_OUT_CAP_R15 = 16`, unique `W14_CONST`, `find_rch_multi16 <= 16`):* **`B_det_bw17 = 2^26 = 67,108,864`**, **`B_det_ext17 = 2^44 = 17,592,186,044,416`**, **`B_det_r17 = B_det_bw16 = 2^36 = 68,719,476,736`**, **`B_det_r16 = B_det_bw15 = 2^46 = 70,368,744,177,664`**, **`B_det_r15 = B_det_r14 = 2^50 = 1,125,899,906,842,624`**, and **`B_det_r13 = 2^54 = 18,014,398,509,481,984`**.
  - *Uncapped Phase-2 Per-`CV_1` Contiguous `[j_lo, j_hi)` Sweep:* Exact `1` accepted `CV_1` (`B_det_acc = 1`), at most `65,536` `j`-steps (`B_det_j = 65,536`), and at most `65,536 * 16 * 64 = 67,108,864 = 2^26` lane evaluations (`B_det_lo13 = B_det_lo16 = B_det_w16 = 2^26`, `< 2^27` `bool_inc27` — ZERO per-`CV_1` cap!).
- **2. Participant-Run Censuses (Receipts Embedded & Hashed):**
  - *Phase-1 `4,096`-Outer (`4,194,304` `w20_base` = `274.9B` Leaves!) Uncapped `32 x 8 x 4` Tree Census (`r45_v8_p1_tree_census.json`, SHA-256 `f6d9e605fd76772a291170161642994228dde078f7fc7b8fcfc4d3ef4e9a43eb`, `dfs_bad = 0`):* `b1_any` mean `155.1997` (`sd 65.1374`, max `256`; `+10 SE` `165.3774`); `b3_any` mean `176.7952` (`sd 74.9003`, max `512`; `+10 SE` `188.4983`); `b17_pat` mean `15.6733` (`sd 9.2537`, max `95`; `+10 SE` `17.1192`); `quad` mean `257.5264` (`sd 101.1841`, max `1024`; `+10 SE` `273.3364`); `pair_hi` mean `133.5220` (`sd 56.3266`, max `666`; `+10 SE` `142.3230`); `ex1_hi` mean `83.4824` (`sd 33.7544`, max `339`; `+10 SE` `88.7565`); `eq18` mean `0.010254` (exact `2^-6 = 0.015625`, max `4`).
  - *Phase-2 `4,194,304`-Raw-`CV_1` (`363,229,609,984`-Live-Draw!) Contiguous `[j_lo, j_hi)` `lo13 -> lo16 -> w16` Census (`r45_v8_p2_cont_census.json`, SHA-256 `6c82c5bc802e21930ef1bbf9fb9dfe72c73c949e19c7bb1612086077fb236cb8`, `kat_bad = 0`):* `acc = 3,145/4,194,304 = 0.000750` (exact `3/4096 = 0.000732`), `mean_j/raw = 16.3613` (exact `16.0`, `max_j = 64,075`), `lo13_rat = 1.000112` (`max_lo13 = 488,506`), `lo16_rat = 0.999778` (`max_lo16 = 61,566`), `w16 = 75` (exact expected `84.6`).
- **3. Organizer-Run Pure-Python Reduced-Scale Real-Loop Census Sample (`verify_r45_v8_h8_h10_census.py` — Enters No Bound):** Executes the REAL uncapped Phase-1 `sha256_ctr_rng_256` + `PIN_B16_2B` + `32 x 8 x 4` lazy tree DFS (`10,208` `w20_base` cosets -> `q=2,384`, `pair=38,684`, `ex1=23,664`, `eq18=0`, `trips_bdet = 0/256`, `dfs_equiv_ok = 256/256`, `kat_bad = 0/256`) AND live Phase-2 contiguous `[j_lo, j_hi)` `lo13 -> lo16` draws across `65,536` raw `CV_1` (`p2_acc = 53`, `p2_j = 1,113,540`, `p2_lo13 = 0`, `p2_lo16 = 0`).

---

## Appendix G: Complete Transfer-Free Whole-Unit `B_det` Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`)

### G.1 Transfer-Free Whole-Unit `B_det` Dependence Lemma (`<= 5.166e-07 << EPS_CAP_TOTAL = 5.000e-5`, ZERO Per-Outer / Per-`CV_1` Caps!)
Every Phase-1 window runs `2^22` mid-windows x `4,096` sub-windows x `2^50` generated outers (`2^94` `w20_base`/win) and every Phase-2 window runs `2^24` generated `2^36`-raw-`B_0` `so`-blocks (`2^80` draws/win). There are **ZERO per-outer caps and ZERO per-`CV_1` caps** anywhere in `r45_p9_cg25_v8.c` (`0.00e+00` per-unit truncation by construction!). Every generated unit (one keyed `sha256_ctr_rng_256()` Phase-1 outer or one keyed Phase-2 `B_0 -> CV_1` compression) has its counted event indicators modeled as independent and uniform under the declared `H1`/`H-PRG` PRF heuristic. **First-hit selection qualification:** conditioning on the *first* hitting unit `u*` rather than an arbitrary fixed unit multiplies the non-hitting sibling tail on earlier units by at most `1 / (1 - m)` (so `mu_cond <= mu / (1 - m)`), where `m` is the per-unit hit probability (`m <= 2^-176.14` per Phase-1 outer and `m <= 2^-157` per Phase-2 `CV_1`), an identically negligible factor `1 + O(10^-47)` absorbed trivially in our rounding and `5.000e-5` headroom; pre-increment `< cap` guards further ensure sibling suppression requires `>= 1` (or `>= 2` when `C_rem = 1`) non-hitting sibling events.
- **Lemma G.1 (Transfer-Free Whole-Unit `B_det` Compound-Poisson Chernoff MGF & Unconditional First-Moment Markov Bounds Under `H1`):** Under `H1`'s declared PRF event model, let `Y_t in [0, B_det]` be the integer count emitted by uncapped generated unit `t`, `X^{(-u*)} = sum_{t != u*} Y_t` be the sum over non-hitting sibling units modeled as independent under `H1`, and `mu = E[X^{(-u*)}]`. Reserving the entire deterministic worst-case ceiling `B_det` for `u*` leaves `C_rem = C - B_det` strictly for the non-hitting sibling units (ZERO intra-unit independence assumed!):
  1. *Bounded-Unit Compound-Poisson Chernoff MGF Bound (`0 <= Y_t <= B_det`, Applied to the `H1` Event Law):* By convexity of `y -> e^{s*y}` on `[0, B_det]`, `Pr[X^{(-u*)} >= C_rem] <= exp(-(C_rem / B_det) * ln(C_rem / mu) + (C_rem - mu) / B_det)`.
  2. *Unconditional First-Moment Markov's Inequality With Explicit Algebraic Sibling-Mean Derivation (`r15`, `r14`, `r13`):* For rare downstream window caps (`r15`, `r14`, `r13`), `Pr[X^{(-u*)} >= C_rem] <= E[X^{(-u*)}] / C_rem` (and for `C_rem = 1`, `Pr[N_p >= 1] <= E[X^{(-u*)}]`), where `E[N_stage per w20_base]` is derived explicitly in one algebraic line from our declared `H4` conditional stage factors (Section 2):
     - `E[r15 / w20_base] = 2^-16 * (2,097,152/2^32) * (2,503,232/2^32) * (136,705/2^32) = 2^-52.683933` -> `mu_r15_win = 2^94 * 2^-52.683933 = 2.7376e+12` -> with `P1_CAP_R15 = 6,000,000,000,000,000,000` (`B_det_r15 = 2^50`, `C_rem = 5,998,874,100,093,157,376`), Markov gives **`4.564e-07`**.
     - `E[r14 / w20_base] = E[r15 / w20_base] * 2^-32 = 2^-84.683933` (unique `W14_CONST`) -> `mu_r14_win = 2^94 * 2^-84.683933 = 637.4052` -> with `P1_CAP_R14 = 2,251,799,813,685,248` (`2^51`, `B_det_r14 = 2^50`, `C_rem = 1,125,899,906,842,624`), Markov gives **`5.661e-13`**.
     - `E[r13 / w20_base] = E[r14 / w20_base] * (0.320630 / 2^32) = 2^-118.324961` -> `mu_r13_win = 2^94 * 2^-118.324961 = 6.0233e-08` -> with `P1_CAP_R13 = 18,014,398,509,481,985` (`2^54 + 1`, `B_det_r13 = 2^54`, `C_rem = 1`), outer-level Markov gives **`6.023e-08`**.

### G.2 Complete Table of All Static Caps in `r45_p9_cg25_v8.c` (100% Macro-to-Number Parity, Transfer-Free Whole-Unit `B_det` Dependence Lemma)
| C99 Cap Macro | Exact Limit (`type`) | Scope | Whole-Unit `B_det`, Reserved `C_rem = C - B_det`, & Sibling Proof (`Lemma G.1`) | `1x` Upper Bound | `2x` Stress |
|---|---:|---|---|---:|---:|
| Per-Outer / Per-`CV_1` Caps | **NONE (uncapped)** | per outer / `CV_1` | Removed completely (`0.00e+00` per-unit truncation by construction!) | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_B1` | `194,000,000,000,000,000` (`u64`) | per `2^50` sub-win | `B_det = 256`, `C_rem = 193,999,999,999,999,744`, `mu <= 1.8620e+17`, Chernoff MGF `exp(-6.3e+11)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_B3` | `222,000,000,000,000,000` (`u64`) | per `2^50` sub-win | `B_det = 512`, `C_rem = 221,999,999,999,999,488`, `mu <= 2.1223e+17`, Chernoff MGF `exp(-4.3e+11)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_B17` | `20,800,000,000,000,000` (`u64`) | per `2^50` sub-win | `B_det = 1,024`, `C_rem = 20,799,999,999,998,976`, `mu <= 1.9275e+16`, Chernoff MGF `exp(-5.7e+10)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_QUAD` | `324,000,000,000,000,000` (`u64`) | per `2^50` sub-win | `B_det = 2,048`, `C_rem = 323,999,999,999,997,952`, `mu <= 3.0775e+17`, Chernoff MGF `exp(-2.1e+11)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_PAIR_HI` | `170,000,000,000,000,000` (`u64`) | per `2^50` sub-win | `B_det = 2,164,291`, `C_rem = 169,999,999,997,835,709`, `mu <= 1.6024e+17`, Chernoff MGF `exp(-1.3e+08)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_EX1_HI` | `106,000,000,000,000,000` (`u64`) | per `2^50` sub-win | `B_det = 9,539,254`, `C_rem = 105,999,999,990,460,746`, `mu <= 9.9931e+16`, Chernoff MGF `exp(-1.9e+07)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_EQ18` | `18,400,000,000,000` (`u64`) | per `2^50` sub-win | `B_det = 67,108,864` (`2^26`), `C_rem = 18,399,932,891,136`, `mu = 1.7592e+13`, Chernoff MGF `exp(-272.2)` | `0.00e+00` | `0.00e+00` |
| `P1_MID_CAP_BW17` | `1,000,000,000,000,000` (`u64`) | per `2^62` mid-win | `B_det = 67,108,864` (`2^26`), `C_rem = 999,999,932,891,136`, `mu <= 4.3235e+14`, Chernoff MGF `exp(-4.0e+06)` | `0.00e+00` | `0.00e+00` |
| `P1_MID_CAP_EXT17` | `4,000,000,000,000,000,000` (`u64`) | per `2^62` mid-win | `B_det = 17,592,186,044,416` (`2^44`), `C_rem = 3,999,982,407,813,955,584`, `mu <= 1.8014e+18`, Chernoff MGF `exp(-56403.3)` (`2x`: `exp(-1200.6)`) | `0.00e+00` | `0.00e+00` |
| `P1_MID_CAP_R17` | `100,000,000,000,000` (`u64`) | per `2^62` mid-win | `B_det = 68,719,476,736` (`2^36`), `C_rem = 99,931,280,523,264`, `mu = 3.5184e+13`, Chernoff MGF `exp(-575.8)` (`2x`: `exp(-79.8)`) | `0.00e+00` | `0.00e+00` |
| `P1_MID_CAP_BW16` | `4,000,000,000,000` (`u64`) | per `2^62` mid-win | `B_det = 68,719,476,736` (`2^36`), `C_rem = 3,931,280,523,264`, `mu <= 2.8147e+11`, Chernoff MGF `exp(-97.7)` (`2x`: `exp(-62.2)`) | `0.00e+00` | `0.00e+00` |
| `P1_CAP_R16` | `250,000,000,000,000,000` (`u64`) | per `2^84` win | `B_det = 70,368,744,177,664` (`2^46`), `C_rem = 249,929,631,255,822,336`, `mu = 8.6010e+16`, Chernoff MGF `exp(-1459.2)` (`2x`: `exp(-219.6)`) | `0.00e+00` | `0.00e+00` |
| `P1_CAP_BW15` | `10,000,000,000,000,000` (`u64`) | per `2^84` win | `B_det = 70,368,744,177,664` (`2^46`), `C_rem = 9,929,631,255,822,336`, `mu <= 6.8808e+14`, Chernoff MGF `exp(-245.3)` (`2x`: `exp(-157.3)`) | `0.00e+00` | `0.00e+00` |
| `P1_CAP_R15` | `6,000,000,000,000,000,000` (`u64`) | per `2^84` win | `B_det = 1,125,899,906,842,624` (`2^50`), `C_rem = 5,998,874,100,093,157,376`, `mu = 2.7376e+12`, Markov's inequality `mu / C_rem` | `4.564e-07` | `9.127e-07` |
| `P1_CAP_R14` | `2,251,799,813,685,248` (`2^51`, `u64`) | per `2^84` win | `B_det = 1,125,899,906,842,624` (`2^50`), `C_rem = 1,125,899,906,842,624` (`2^50`), `mu = 637.4052`, Markov's inequality `mu / C_rem` | `5.661e-13` | `1.132e-12` |
| `P1_CAP_R13` | `18,014,398,509,481,985` (`2^54 + 1`, `u64`) | per `2^84` win | `B_det = 18,014,398,509,481,984` (`2^54`), `C_rem = 1`, `mu = 6.0233e-08`, outer-level Markov's inequality `Pr[N_p >= 1] <= mu` | `6.023e-08` | `1.205e-07` |
| `r = 12, 11, 10` | **UNCAPPED** (`find_rch_multi16/exact/f10`) | per `r13` root | Complete `2^32` zero-RAM scans with zero downstream cap! | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_ACC` | `50,500,000` (`u32`) | per `2^36` `so`-block | `B_det = 1`, `C_rem = 50,499,999`, `mu = 50,331,648`, Chernoff MGF `exp(-281.2)` | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_J` | `1,105,000,000,000` (`u64`) | per `2^36` `so`-block | `B_det = 65,536`, `C_rem = 1,104,999,934,464`, `mu = 1.0995e+12`, Chernoff MGF `exp(-208.7)` | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_LO13` | `9,200,000,000,000` (`u64`) | per `2^36` `so`-block | `B_det = 67,108,864` (`2^26`), `C_rem = 9,199,932,891,136`, `mu = 8.7961e+12`, Chernoff MGF `exp(-136.1)` | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_LO16` | `1,250,000,000,000` (`u64`) | per `2^36` `so`-block | `B_det = 67,108,864` (`2^26`), `C_rem = 1,249,932,891,136`, `mu = 1.0995e+12`, Chernoff MGF `exp(-146.8)` | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_W16` | `2,000,000,000` (`u32`) | per `2^36` `so`-block | `B_det = 67,108,864` (`2^26`), `C_rem = 1,932,891,136`, `mu = 1.6777e+07`, Chernoff MGF `exp(-108.2)` (`2x`: `exp(-88.5)`) | `0.00e+00` | `0.00e+00` |
| `R45_CAP_G1` | `3` (`u32`) | per Phase-2 win | Pairwise-`H1` Markov's inequality `E[G1] / 3` | `3.057e-29` | `6.114e-29` |
| `R45_MAX_CORES` | `1` (`u32`) | per attack | Single-core `M_max = 1`: exact `P(N >= 1) >= 1 - exp(-lam_LCB)` (`0` bank-fill loss) | `0.00e+00` | `0.00e+00` |
| **Grand Upper-Bound Budget** | **All Enforced Caps** | **Full Attack** | **Conservative sum of all transfer-free whole-unit `B_det` bounds above (`EPS_CAP_TOTAL = 5.000e-5`)** | **`5.166e-07`** | **`1.033e-06`** |
