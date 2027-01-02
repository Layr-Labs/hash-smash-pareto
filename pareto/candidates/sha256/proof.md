# SHA-256 r=41 Prefix Collision Attack: `sha256_r41_v37` (Scenario B: Real `pp_search_b5_k20` `LIFT=1`, `524k` `AS_GBL`, Honest `f14_lcb`)

## 1. Executive Summary & Claim
- Target profile: `sha256-r41-prefix-v1` (`D_41 = 62,927`, `N_41 = 70,987`), `ordinary-collision`, `rounds = 41`, `lane = exploratory`.
- Claimed metrics: `memory_log2_bytes = 20` (`<= 1,048,576 B` across all 6 clang + 2 gcc diagnostic freestanding builds; **`+11,445 B` spare on Linux `x86_64 clang 21.1.8 -O2`**, `+50,350 B` on macOS `x86_64 clang 21.0.0 -O2`), `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39` (`p_4k2d_as = 0.390106` rounded & floored, `p_32w = 0.390828`, `p_pool = 0.394798` rounded / `0.394797` floored, `ep1_as = 0.8858`, holdout Bonferroni `M_sel = 2^24 = 16,777,216` inside `H3`, `H5_W7 = 0.875`, conditional on `7/7` disclosed heuristics `H1`, `H2`, `H3`, `H4`, `H5`, `H10`, and `H_PANJER_AGGREGATION`; `dd = 3.2e-4`, `2*dd = 6.4e-4 >= cap_ub (3.35000e-06) + d_H6 (6.25e-4) + d_H3_32 (8e-6) = 6.36350e-04`; `pz_min = 0.331053`).
- Headline score: `B_total = 163616575751557044971800197154601529142`, **`time_log2 = 111.002194974051`** (`preprocessing_log2 = 110.114263556416` worst-case `k = 40`; `-0.000620 b` vs its direct parent `sha256_r41_v39` `dd4e52f9-d26c-47c6-8a46-102244027c4f` `111.002817924853`, `-0.008473 b` vs `sha256_r41_v38` `a747e0a9-78f9-46d6-8134-d77b7be3a0fa` `111.010670892879`; two `LN` -> `AI` changes, Sections 10 and 11; the earlier parents' deltas are in their proofs, not repeated here).
- Freestanding C99 source: `r41_v40.c` (`276994` bytes, `3399` lines, SHA-256 `96c33e6baa9f4128983392d361b006238ffa117e4cff2cb7e682c64ae2f3f536`; differs from `r41_v39.c` (SHA-256 `634c281563fed8ab1b10300a1bd92b32809fd388ea541b1cfa41372b632a9dcd`) only in the attribute of one function, `LN void v26_adv_km(` -> `AI void v26_adv_km(`, and from `r41_v38.c` (SHA-256 `3a571378f6dc1a60784815c5856e93cb62ec8e15ab6684560f41bc593c5d0d02`) in two attributes, `u4_rebuild_full_eq14` and `v26_adv_km`), embedded byte-identically in Section 9. The two gcc 15.2.0 memory rows below were re-measured for v40; the 6 clang rows are inherited from v38 and were NOT re-measured (Sections 10 and 11).
- **Per-Row Worst-Case Rule (zero cross-phase slack borrowing):** Every single ledger category and direct component upper-bounds its own worst-case execution independently (`max` per row). Preserves all `v35` upward per-row audit fixes (`EQ14_R = 5448`, `F14_R = 532 (1617 - the 1085 g frame of `u4_rebuild_full_eq14`, now `AI`)`, `W14J = 48`, `W14L = 78`, `K2_HOT = 164`, `K2_COLD = 1247`, `PK6 = 4366 (5451 - the 1085 g frame of `v26_adv_km`, now `AI`)`, `MRG_FAST = 60`).
- **Validated `v37d -> v38` `5x` Chan-Pooled `H3` Upgrade (zero C logic change vs `r41_v38.c`; 39 constant-only lines updated: `g_gbl` `u_max`/`step` constants for `dW_hi = 335500000000`, `R41_AS_STEP_HI`, `THR[22..39]`, `rhi`/`rlo`):**
  - **Disjoint `4x` fresh `H3` cohort (`cal32f_ho_4x.log`, `131,072/cell`, `4,194,304` draws, `SHA-256 = 1d2aa2f3445ff3d814266b030a774f7c26dd6631c976ba2e20407d01b00980cd`, `SEED_COMMIT = 0721a86e...`)** Chan-pooled identically with `v37d` (`cal32f_ho.log`, `32,768/cell`, `1,048,576` draws, `SHA-256 = a7909a3d...`, `0a7b5519...`) -> **`163,840/cell` (`5,242,880` draws)** on identical frozen `FAM#0 B5_K20` constants and identical `calib_ho_v24_32b_fast.c` (`07a7b16f...`). Consistency: 32-cell Welch `z in [-2.921, +2.103]`, `chi2_32 = 44.266` (`p = 0.0730`), variance ratio `[0.9791, 1.0206]` (mean `0.9986`), global `z = +0.5039`. `q_4k2d` (`M_sel = 2^24`) lifts `2^-123.42548 -> 2^-123.38132` (`+0.04416 b`); standalone `4x` sensitivity gives `2^-123.38492` (`time_log2 = 111.012516 (v38 parent value, not recomputed) b`).
- **Inherited `v36d -> v37` Scenario-B Calibration (preserved verbatim):**
  - **Real `pp_search_b5_k20()` exactness (`LIFT = 1.000000`):** Verbatim `r41_v36.c` `pp_search_b5_k20()` deterministic parallel replay (`total_evals = 376,408 << 4,000,000`, `0` RNG calls) reproduced all 21 words (672 bits) of `STUB_M3..STUB_M2` bit-for-bit (`meta/real_b5_params.json`), eliminating the legacy `1.019056x` stub penalty.
  - **4x larger disjoint `AS_GBL` calibration (`N_CAL = 524,288` + `ho = 524,288`, `1,048,576` total oi):** Passed disjoint holdout check with `ovf_vs_cap16m = 0/26`, `ovf_vs_urate = 0/26`, `max_ratio_vs_cap16m = 0.99336`, `max_ratio_vs_urate = 0.99503`, `eq14_cap_hit = 0` (`cal` and `ho`).
  - **Honest `f14_lcb` fix (`1554.536 -> 1531.2212`):** `v24_K20_8` (`1559.258 +/- 1.574`) sits `18.3 sigma` (`F14_R`) and `21.8 sigma` (`EQ14_R`) above fresh `1,048,576`-oi `cal + ho` (`F14_R = 1535.6120 +/- 1.2901`, `EQ14_R = 840.8071 +/- 0.6546`); Scenario B uses `cal_524k` `-3*se = 1531.2212` (`1536.7051 +/- 1.8280`), closing that superseded-constant defect permanently.
- **Inherited `v35 -> v36` Engineering Cuts (preserved verbatim in `r41_v38.c`):**
  1. **`v26_car_wb` 0-byte drop-in fix:** for `wb_eff = wb0 ^ f_wi == 1`, `el11 = (!z->ab0) ^ c.c0`, so `(!z->ab0) | (el11 & c.c0) === (!z->ab0) | c.c0` (same for `nc.c1`; verified exhaustively on all 8 combos). Drops `CAR0: 57->55 g`, `CAR1: 79->77 g` (`<= 0 B` extra `.text`/`.bss`).
  2. **`v10_eval_lo23` K-folded `CSA3` + `RNDS` `CSA3`:** added `AI` `bool_csa3` and `bool_csak3` (`0/8` in `nm`; removed unused `bool_csak32`), keeping `r30` & `w39` explicit and fixing `r38` carry order. Verified `0` mismatches vs `r41_v34.c` across `200,000` direct compiled C99 random draws; exact gate delta `-124 g/draw` (`34,175 -> 34,051 g/draw`, `-249 g/draw` vs `v35` billed `34,300`).
  3. **`dd: 2e-3 -> 3.2e-4` & `target_p: 0.391176 -> 0.3901`:** reserves `6.25e-4` for `AS_GBL` (`d_H6`) plus `8e-6` for `d_H3_32` and `3.35000e-06` for `cap_ub` inside `2*dd = 6.4e-4`.
  4. **`AS_GBL` 26-ring `u128` cumulative remaining-budget counters (zero arrays/subscripts):** named struct fields `g_gbl.r0..r25` (`r41_u128_t { u64 hi, lo; }`, `416 B` `.bss`), initialized once in `r41_v28_attack()` to `U_max_r = 40 * dW * u_rate_r + bk_rng_r`, decremented via `gbl_sub128` in `gbl_charge_win()` at every window end (`_xi ? bk_rng : ((u64)hvar+1)<<12`), and verified at every checkpoint `k = 22..39` via `gbl_check_step(40 - k)` (aborting with `return 0` on deficit). Union-bounded at `d_H6 = 6.25e-4` (`0.99 * d_H6` cost-weighted Maurer-Pontil + `0.01 * d_H6 / 494` Hoeffding at `T_min = 22 * dW`), `bk_slack_1win_g = 1539911439352534` explicitly charged in `as_kbw_ctrl_bool`, `p1_as_gbl_26 = 100000 g/win` in `P1_PURE_W`. Verified `0` mismatches in direct C99 `__uint128_t` tests (`20,000` random `gbl_ge_mul`, `HF14`/`PRE` boundary pass/fail, `_xi = 0/1`).
  5. **Inherited fixed parameters (disclosed cleanly):** `t10L/t10R` `PRE->CAR` hoist is not used (`e10L` stays live in `zB0 = (el11 ^ pk.ce2) ^ f->e10L`). `W7_CAP = 2,048` and `F_N_tot = 197.92` (`fn_w9 = 7.311 + fn_w8 = 8.597 + fn_w7 = 182.01`, tightening `v35`'s `194.51`) are fixed constants inherited unchanged from `v35` (`564eb5a6`) / `v36d` (`658a5873`); no runtime or attack-preprocessing `W7_CAP` sweep executes (design-time checks of fixed constants are not charged attack preprocessing or advice construction; `adv = 0`).
  6. **Inherited `r41_v38.c`/`r41_v38.c` AST call-graph acyclicity (v38: zero C logic or call-edge change vs `r41_v36.c`, 39 constant-only lines; v39 then turns the one call edge `_1F` -> `u4_rebuild_full_eq14` into an inline expansion, Section 10):** `244` defined functions (`81` `plain_static`, `162` `static_inline`, `1` `extern` `r41_v28_attack`), `self_calls = []`, `cycles = []`.

## 2. Freestanding `mem = 20` Build Matrix & Hygiene Audit
All 6 clang builds use `-std=c99 -Wall -Wextra -Werror -fno-common -fno-builtin -fno-stack-protector -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fstack-usage` (`0` warnings, `0` `-Wno-*`), sole undefined symbol `independent_uniform_random256`, `fp_arith = 0` (`switch = 0`, `goto = 0`, `non_ascii = 0`). GCC 15.2.0 diagnostic rows use `-Wno-maybe-uninitialized` solely because GCC emits the same false-positive on uninitialized `v26_fc_t f` under `st.k1` as on `v32` (not shipped in package flags):
| Toolchain | Opt | `.text` | `.rodata`/lit+note | `.data` | `.bss` | `dec` | `sum_frames` | `PEAK = dec+sf+1024` | Spare vs `1,048,576` |
| `arm64 clang 21.0.0` | `-Os` | `444,592` | `3,120` | `424` | `342,608` | `790,744` | `35,184` | `826,952` | `+221,624` |
| `arm64 clang 21.0.0` | `-O2` | `465,724` | `4,608` | `424` | `342,588` | `813,344` | `35,824` | `850,192` | `+198,384` |
| `x86_64 macOS clang 21.0.0` | `-Os` | `581,711` | `5,508` | `424` | `342,652` | `930,295` | `31,184` | `962,503` | `+86,073` |
| `x86_64 macOS clang 21.0.0` | `-O2` | `616,586` | `6,188` | `424` | `342,556` | `965,754` | `31,448` | `998,226` | `+50,350` |
| `x86_64 Linux clang 21.1.8` | `-Os` | `618,214` | `4,232` | `424` | `342,620` | `965,490` | `33,480` | `999,994` | `+48,582` |
| `x86_64 Linux clang 21.1.8` | `-O2` | `654,187` | `5,324` | `424` | `342,588` | `1,002,523` | `33,584` | `1,037,131` | `+11,445` |
| `x86_64 Linux gcc 15.2.0 (diag)` | `-Os` | `554,386` | `756` | `424` | `342,804` | `898,370` | `24,552` | `923,946` | `+124,630` |
| `x86_64 Linux gcc 15.2.0 (diag)` | `-O2` | `635,252` | `2,144` | `424` | `342,804` | `980,624` | `25,584` | `1,007,232` | `+41,344` |
- Max single-function frame: `3,744..4,032 B`; RNG call sites in `r41_v39.c`: strictly `2` (`phase1_run_window` and `phase2_online_r41`), both billed `CALL_RET = 1,085 g`; `r9k_hit_chk` and all `13` named `AI` helpers (`gbl_init_all`, `gbl_sub128`, `gbl_charge_win`, `gbl_ge_mul`, `bool_csa3`, `bool_csak3`, etc.) are `0/8` in `nm`.

## 3. Verbatim `pp_search_b5_k20()` Exactness, `524k+524k` `f14`/`ring127` Census & `H5_W7` Multi-Hit Retention
- **Real `pp_search_b5_k20()` exactness (`meta/real_b5_params.json`):** Verbatim `r41_v36.c` `pp_search_b5_k20()` (`total_evals = 376408 << 4,000,000`, `0` RNG calls, `best_pe = 1583440196089995`) reproduced all 21 words (672 bits) of `STUB_M3..STUB_M2` bit-for-bit (`PM = bcm | km`, `122 + 5 = 127` free bits, `EL16[15] = 0`). Hence `LIFT = 1.000000` is exact.
- **Fresh `1,048,576`-oi `cal + ho` census (`cal_524k`: `524,288` oi, `ho_524k`: `524,288` disjoint oi; RFC 8439 ChaCha20-CTR OS seeds):** Combined `F14_R = 1535.6120 +/- 1.2901` (`-3*se = 1531.7418`; `cal_524k` alone: `1536.7051 +/- 1.8280`, `-3*se = 1531.2212`) and `EQ14_R = 840.8071 +/- 0.6546` (`-3*se = 838.8433`). This sits `18.3 sigma` (`F14_R`) and `21.8 sigma` (`EQ14_R`) below legacy `v24_K20_8` (`1,559.258 +/- 1.574` / `855.105 +/- 0.879`). Scenario B adopts honest `cal_524k` **`f14_lcb = 1,531.2212`**, giving worst-case `k = 40` expected retained cores `lam_cores_40 = 4008.78` (`lam_cp_40 = 294.31` compound-Poisson arrivals at `EB = 13.6209`). `eq14_cap_hit = 0` (`cal`) and `0` (`ho`); `f14_cap_hit` (`_K6 >= 4096`) fired on `23,495` (`cal`) / `23,496` (`ho`) oi (`4.48%`) and is already baked verbatim into measured `F14_R`.
- `H5_W7` offline heuristic-validation logs (inherited unchanged from `v35` / `v36d`, NOT online or preprocessing work used to execute the attack or construct advice): `OS_SEED = 7172a6e65e26aeef14df1ea94dddaa8cd1b72658790ca42ddbbc85e7b2f808b1`, `N = 131,072/mode`, `miss0 = 0`, `cap_hit = 0`, `meta/h5ex.log` for `W6_B`/`W2_B`; `W9_B`/`W8_B` Option-B bins (`ke=16 sb=2`, `cap=64`) originate from a separate pooled `n = 65,536` ChaCha20-RFC8439-CTR validation run (`calib_h5_w98_simd.c` SHA-256 `a4d60403aa6a2a9876180fcb619196d19fda45ddad2b1ed326c7a45fdc8e826b`, `meta/w98_bins_provenance.txt`). With fixed inherited `W7_CAP = 2,048`, joint `H5_lcb = 0.876814` (unadjusted `d/4`) and `0.875810` (Bonferroni `M_sel_H5 = 16`, `d/64`, purely analytical union-bound penalty with no search executed) -> reserved `H5_W7 = 0.875`, `EB = 13.6209`, **`F_N_tot = 197.92`** (`fn_w9 = 7.311 + fn_w8 = 8.597 + fn_w7 = 182.01`).

## 4. `5x` Chan-Pooled Committed-Holdout 32-Cell RFC 8439 ChaCha20-CTR `M6+M2` Calibration (`NC = 163,840/cell`, `5,242,880` draws)
- **Cohort 1 (inherited live `v37d` `cal32f_ho.log`, `NC = 32,768/cell`, `1,048,576` draws, `NT = 72`, `SHA-256 = a7909a3d3f4877086c891a3786e861351fc9cee7be9398d3446d5305910edc69`):** pre-committed `2026-12-31T20:47:25Z` (`holdout_commit_sha256 = 9c3145c7d1c5a99c89dffc0fe5414368508a644fbb1434042728cdac67baaa9c`, `seed_sha256 = 0a7b55190425aca7c2271dd7eda31d7f17952e6a49b75fa3e732b4f387a26f5a`, `holdout_nonce = e20456a14b9d38670aa7a5bb1f4967af4fce0389b932cce2d730441433adddeb`, `cl_121 = 169/1048576`, `AVG_32 raw = 2^-123.35553`, `c121 = 2^-123.35561`). Initial `threads=32` launch of `calib_ho_v24_32b.c` (`f2208dc8...`) aborted with `0` bytes and substituted with bit-exact AVX2 `calib_ho_v24_32b_fast.c` (`07a7b16f...`; `meta/cal_equiv_nc64.log` empty diff).
- **Cohort 2 (new disjoint `cal32f_ho_4x.log`, `NC = 131,072/cell`, `4,194,304` draws, `NT = 56`, `RC = 0`, `ELAPSED = 7655.86 s`, `SHA-256 = 1d2aa2f3445ff3d814266b030a774f7c26dd6631c976ba2e20407d01b00980cd`):** pre-committed `2027-01-02T02:02:05Z` (`meta/holdout_commit_4x.json`, `seed_sha256 = 0721a86e52ae44abeb50dd8b91197c8bc041b670abc10f812e426790d77fd123`, `disjoint_from_prior_seed = true`, `draws_inspected_at_commit = 0`, `cl_121 = 722/4194304`, `AVG_32 raw = 2^-123.35486`, `c121 = 2^-123.35497`). Identical frozen `FAM#0 B5_K20` constants, identical `calib_ho_v24_32b_fast.c` (`07a7b16f...`), identical pre-committed `Y_clip = 2^-121`, zero retuning after draw. Organizer runner executes with `holdout_nonce = null`.
- **Cohort Consistency & Exact Chan Pooling (`meta/cal32f_ho_5x_summary.txt`):** Across all 32 cells, Welch `z in [-2.921, +2.103]` (mean `+0.093`, `chi2_32 = 44.266`, Wilson-Hilferty `p = 0.0730`), variance ratio `v38/v37d in [0.9791, 1.0206]` (mean `0.9986`), global pooled `z = +0.5039`. Pooled `5x` (`163,840/cell`, `5,242,880` draws, `cl_121 = 891/5242880 = 0.017%`, `cl_122 = 237254/5242880 = 4.525%`, `cl_120 = 0/5242880`): `AVG_32 raw = 2^-123.35500`, `c121 = 2^-123.35509` (`cv_mix = 0.808900`), `p0 = 0.00079340`, `g0 = 0.741219`, `f0 = 0.250017`. Standalone `4x` sensitivity (`M_sel = 2^24`, `q_4k2d = 2^-123.38492`) gives `time_log2 = 111.012516 (v38 parent value, not recomputed) b` (`+0.001845 b` vs `5x` headline, `-0.021056 b` vs `v37d`).
- Worst-case multiple-testing & union-bound budget (`H3`, analytical Bonferroni penalty `M_sel = 2^24 = 16,777,216` [conservative union-bound safety factor folded into `H3`; zero `2^24`-candidate adaptive search executes], `H5_W7 = 0.875` from `d/64 = 0.875810`) + `H_PANJER_AGGREGATION` (`P_fp_ovf <= exp(-2631)`, `P_match_ovf <= exp(-846)`, `P_f5_ovf <= 1e-6`, `P_p1_ovf <= 1e-9`, total `cap_ub = 3.35000e-06 <= dd = 3.2e-4`, `AS_GBL` `d_H6 = 6.25e-4`, `d_H3_32 = 8e-6`, total `6.36350e-04 <= 2*dd = 6.4e-4` for `4k2d`; De Caen/Paley-Zygmund unconditional second-moment floor `pz_min = 0.331053` vs `H_PANJER_AGGREGATION`-conditional `0.39`; `lam_cores_40 = 4008.78`, `lam_cp_40 = 294.31`):
  - `q_4k2d = 2^-123.38132`, `p_4k2d = 0.390106` (floored & rounded), `p_192k = 0.390405`, `p_400w = 0.390564`, `p_192w = 0.390640`, `p_32w = p_pf32 = 0.390828`, `p_pool = 0.394798` (`0.394797` floored; all `7/7 >= 0.390106 > 0.39`, `mono_6 = 1`).
  - Alternative clip / simultaneous-union disclosure (at `B_PURE_CAP = 162560153666e27`, `M_sel = 2^24`): `c120` (0 clipped) gives `p_4k2d = 0.391197` (`M=16`) / `0.389409` (`M=2^24`); `c122` gives `0.384959` (`M=16`) / `0.383705` (`M=2^24`); simultaneous `H5_W7 = d/(4*2^24) = 0.871903` + holdout `M_sel = 2^24` gives `0.389104` (headline uses `H5_W7 = 0.875` from `M_sel_H5 = 16`).
| Mode | Tw | d12 | w16 | d11 | d12h | N | NZ | G1 | G0 | H26 | Fhit | `sy_raw` | `sy_121` | `vy_121` | `cl_121` |
|---|---:|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `M6` | 0 | 0 | `91582821` | `0bfbc668` | `ffdfd000` | 163840 | 131941 | 25541692 | 8845246 | 18251566 | 4562493 | `1.21511063425070905e-32` | `1.21504681872067493e-32` | `3.57576015508657123e-75` | 26 |
| `M6` | 0 | 1 | `91582821` | `0bfbc668` | `ffe05000` | 163840 | 131985 | 25544957 | 8846265 | 18279395 | 4566102 | `1.21754539890954106e-32` | `1.21746796588725292e-32` | `3.62172095984411604e-75` | 26 |
| `M6` | 0 | 2 | `91582821` | `0bfbc668` | `ffe03000` | 163840 | 131568 | 25526811 | 8851257 | 18256575 | 4564910 | `1.21515863096967387e-32` | `1.21508929569247866e-32` | `3.60169439247630074e-75` | 31 |
| `M6` | 0 | 3 | `91582821` | `0bfbc668` | `ffdfb000` | 163840 | 132086 | 25520588 | 8846307 | 18306992 | 4579272 | `1.21861673067613934e-32` | `1.21849855656574353e-32` | `3.59552122389991809e-75` | 25 |
| `M6` | 1 | 0 | `91782821` | `0bfbb668` | `ffdfd000` | 163840 | 132092 | 25398370 | 8572616 | 18354555 | 4586810 | `1.20710409004061850e-32` | `1.20702509609627640e-32` | `3.53376133476456775e-75` | 27 |
| `M6` | 1 | 1 | `91782821` | `0bfbb668` | `ffe05000` | 163840 | 132069 | 25377643 | 8568318 | 18339672 | 4583220 | `1.20579247392243034e-32` | `1.20571848941831123e-32` | `3.53575786417491784e-75` | 27 |
| `M6` | 1 | 2 | `91782821` | `0bfbb668` | `ffe03000` | 163840 | 132119 | 25389612 | 8558543 | 18299818 | 4573246 | `1.20274502268167638e-32` | `1.20267815596548708e-32` | `3.50252399717643055e-75` | 21 |
| `M6` | 1 | 3 | `91782821` | `0bfbb668` | `ffdfb000` | 163840 | 132051 | 25388492 | 8562087 | 18312789 | 4581829 | `1.20355219197645789e-32` | `1.20346311034006796e-32` | `3.50680383206016334e-75` | 26 |
| `M6` | 2 | 0 | `9158a821` | `ebfbc6a8` | `ffdfd000` | 163840 | 131369 | 24905813 | 9356856 | 18117001 | 4529350 | `1.20171759251976817e-32` | `1.20163567254203934e-32` | `3.55312655175254185e-75` | 27 |
| `M6` | 2 | 1 | `9158a821` | `ebfbc6a8` | `ffe05000` | 163840 | 131427 | 24902903 | 9356130 | 18152564 | 4538559 | `1.20429242417287291e-32` | `1.20415152197220532e-32` | `3.56663931915491696e-75` | 45 |
| `M6` | 2 | 2 | `9158a821` | `ebfbc6a8` | `ffe03000` | 163840 | 131022 | 24834236 | 9354219 | 18052502 | 4514803 | `1.19511389873895661e-32` | `1.19498630814054076e-32` | `3.54515737475801173e-75` | 37 |
| `M6` | 2 | 3 | `9158a821` | `ebfbc6a8` | `ffdfb000` | 163840 | 131091 | 24833937 | 9353185 | 18023023 | 4506640 | `1.19309932840060935e-32` | `1.19301445519533526e-32` | `3.51322813858013280e-75` | 34 |
| `M6` | 3 | 0 | `9178a821` | `ebfbb6a8` | `ffdfd000` | 163840 | 131414 | 24746685 | 8976235 | 18141836 | 4534004 | `1.18453880164912758e-32` | `1.18448202950704313e-32` | `3.45414056050931574e-75` | 25 |
| `M6` | 3 | 1 | `9178a821` | `ebfbb6a8` | `ffe05000` | 163840 | 131642 | 24751129 | 8972233 | 18213252 | 4553904 | `1.18903205189291774e-32` | `1.18896806650981520e-32` | `3.46555655942264839e-75` | 20 |
| `M6` | 3 | 2 | `9178a821` | `ebfbb6a8` | `ffe03000` | 163840 | 131605 | 24720889 | 8975476 | 18177899 | 4545672 | `1.18601468521185124e-32` | `1.18595171183641029e-32` | `3.43394702680683755e-75` | 21 |
| `M6` | 3 | 3 | `9178a821` | `ebfbb6a8` | `ffdfb000` | 163840 | 131265 | 24732267 | 8968360 | 18156176 | 4537336 | `1.18468314744772502e-32` | `1.18459934847224849e-32` | `3.46336486704594688e-75` | 24 |
| `M2` | 0 | 0 | `d1782821` | `0bfbc668` | `ffdfd000` | 163840 | 132159 | 25541506 | 8456104 | 18368261 | 4595193 | `1.20903679203964586e-32` | `1.20895261619896034e-32` | `3.52023020709123302e-75` | 23 |
| `M2` | 0 | 1 | `d1782821` | `0bfbc668` | `ffe05000` | 163840 | 132178 | 25535017 | 8453790 | 18361541 | 4588923 | `1.20850374286711044e-32` | `1.20841961394750270e-32` | `3.53608754682042146e-75` | 24 |
| `M2` | 0 | 2 | `d1782821` | `0bfbc668` | `ffe03000` | 163840 | 132133 | 25555208 | 8439042 | 18359861 | 4592906 | `1.20858820317138423e-32` | `1.20851077576213721e-32` | `3.55516295109055131e-75` | 29 |
| `M2` | 0 | 3 | `d1782821` | `0bfbc668` | `ffdfb000` | 163840 | 132404 | 25567534 | 8442428 | 18444436 | 4614475 | `1.21503497044732587e-32` | `1.21497796772662380e-32` | `3.55474148086916087e-75` | 23 |
| `M2` | 1 | 0 | `d1582821` | `0bfbb668` | `ffdfd000` | 163840 | 132275 | 25897942 | 8489896 | 18418416 | 4603882 | `1.22622066278089130e-32` | `1.22612258758853656e-32` | `3.62886186526582984e-75` | 37 |
| `M2` | 1 | 1 | `d1582821` | `0bfbb668` | `ffe05000` | 163840 | 132626 | 25893274 | 8490701 | 18474835 | 4618496 | `1.22992322190122242e-32` | `1.22982339175742316e-32` | `3.61875929442767945e-75` | 34 |
| `M2` | 1 | 2 | `d1582821` | `0bfbb668` | `ffe03000` | 163840 | 132425 | 25869276 | 8507010 | 18372368 | 4595422 | `1.22273104040248183e-32` | `1.22261398104967724e-32` | `3.59847940127107490e-75` | 37 |
| `M2` | 1 | 3 | `d1582821` | `0bfbb668` | `ffdfb000` | 163840 | 132084 | 25863093 | 8502836 | 18341123 | 4587016 | `1.22099266978616923e-32` | `1.22087415061779748e-32` | `3.59964335740724266e-75` | 41 |
| `M2` | 2 | 0 | `d178a821` | `ebfbc6a8` | `ffdfd000` | 163840 | 131462 | 24871485 | 8935693 | 18208551 | 4548799 | `1.19174877760592180e-32` | `1.19169803887768977e-32` | `3.48946643438181134e-75` | 19 |
| `M2` | 2 | 1 | `d178a821` | `ebfbc6a8` | `ffe05000` | 163840 | 131463 | 24870544 | 8931057 | 18181488 | 4545099 | `1.18976177822403928e-32` | `1.18971700897906060e-32` | `3.48983307045769249e-75` | 18 |
| `M2` | 2 | 2 | `d178a821` | `ebfbc6a8` | `ffe03000` | 163840 | 131499 | 24810362 | 8930674 | 18161402 | 4540834 | `1.18651142435000031e-32` | `1.18644504439108765e-32` | `3.45060868256274842e-75` | 28 |
| `M2` | 2 | 3 | `d178a821` | `ebfbc6a8` | `ffdfb000` | 163840 | 131797 | 24807611 | 8939425 | 18235763 | 4559804 | `1.19149533324230599e-32` | `1.19141363255209228e-32` | `3.46981214809689994e-75` | 25 |
| `M2` | 3 | 0 | `d158a821` | `ebfbb6a8` | `ffdfd000` | 163840 | 131801 | 25228465 | 8915328 | 18253750 | 4563830 | `1.20681537401486774e-32` | `1.20673740397913483e-32` | `3.53974035946336183e-75` | 23 |
| `M2` | 3 | 1 | `d158a821` | `ebfbb6a8` | `ffe05000` | 163840 | 131731 | 25232865 | 8919738 | 18235201 | 4558276 | `1.20573442691487629e-32` | `1.20563872186977580e-32` | `3.55036041718897793e-75` | 29 |
| `M2` | 3 | 2 | `d158a821` | `ebfbb6a8` | `ffe03000` | 163840 | 131619 | 25304299 | 8934431 | 18223084 | 4558269 | `1.20810868140631314e-32` | `1.20804423624933719e-32` | `3.57925582807032355e-75` | 32 |
| `M2` | 3 | 3 | `d158a821` | `ebfbb6a8` | `ffdfb000` | 163840 | 131534 | 25289611 | 8933387 | 18167065 | 4541115 | `1.20392206537537657e-32` | `1.20385496242717112e-32` | `3.55534895778413598e-75` | 27 |

## 5. Gate-Ledger Specification, Exact `AS-KBW` Coupling, `AS_GBL` & Disjoint Decomposition (`hashsmash-gate-ledger-v3`)
- Locked parameters: `K_STEPS = 40`, `K_MIN = 22`, `dW = 1440961527808000000000` (`335500000000 * 2^32`), `P1_WIN_MAX = 57638461112320000000000`, `P2_MAC_MAX = 624115463999075749595391`, `P1_PURE_W = 1529060839106025`, `P1_MEM_W = 4923519826432`, `P2_PURE_M = 182798164289532`, `P2_MEM_M = 1237972817606`, `G_P1_STEP = 2203317842829600256897843200000000000`, `B_PURE_CAP = 162560153666000000000000000000000000000` (`162560153666e27`), `AS_CTRL = 27090076728544191457322940`, `DC4 = 5684708029079382906313`, `P1_MEM_TOT = 283784106051537348056842240000000000`, `P2_MEM_TOT = 772637979478411862306432710741253946`, `B_total = 163616575751557044971800197154601529142`, `time_log2 = log2(B_total / 62927) = 111.002194974051`, `preprocessing_log2 = 110.114263556416` (worst-case `k = 40`, incl. one-time P1 terms).
- **`AS_GBL` 26-Ring Cumulative `u128` Rate Caps (`d_H6 = 6.25e-4`, `0.99 * d_H6` Maurer-Pontil + `0.01 * d_H6 / (26 * 19)` Hoeffding at `T_min = 22 * dW`):** `cal_seed = 87d916830bb7e6916061d1a5d24bc5cf7023e3dbb5c572a21d1ff364031fa5c8` (`N_CAL = 524,288`, `M_BLK = 16,777,216`, `LIFT = 1.000000` verified bit-for-bit via verbatim `pp_search_b5_k20()` replay, `B_oi = max(2.0*max, mu+15*sd)` empirical, `sd_raw` padded `*(1+1e-12)`). Because `ring64x64` aborts with `_xi = 1` at `cap4096`, `0 <= W_j <= bk_rng = bk + 4,096` deterministically, so `E[W_j] <= M_BLK * (mu_raw + eps_MP)` with zero `+ p_ovf * bk` term. Each window decrements `g_gbl.r_i` by `_xi ? bk_rng : ((u64)hvar+1)<<12`; each checkpoint `k = 22..39` enforces `g_gbl.r_i >= (40 - k) * dW * u_rate_i` (proving `sum_{w=1}^{k*dW} used_{w,r} <= k*dW*u_rate_r + bk_rng_r`). One-window slack `bk_slack_1win_g = 1539911439352534` is added to `as_kbw_ctrl_bool`; per-window overhead `p1_as_gbl_26 = 100000 g/win` is added to `P1_PURE_W` (exact `ICAP[64]` `49,322 g/win`). Disjoint `ho_seed = 0aa874c70d799f671b812cddca53d4825bb183712079cd902e5970874553b482` (`524,288` oi) verification passed `ovf_vs_cap16m = 0/26`, `ovf_vs_urate = 0/26`, `max_ratio_vs_cap16m = 0.99336`, `max_ratio_vs_urate = 0.99503`.
| Counter | `mu/oi` | `sd/oi` | `B_oi/mu` | `d1` | `u_rate` (`u64`) | `u_max` (`u128` init) | `u_rate/bk` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `PRE` | `567565.47` | `404852.29` | `20.1x` | `1.93e-04` | `9570375050491` | `551621690178043060022158725202116608` | `0.99637` |
| `CAR0` | `326439.35` | `235200.72` | `20.7x` | `1.29e-04` | `5505553628046` | `317331638691921660708132245188276224` | `0.99645` |
| `CAR1` | `145271.81` | `103400.86` | `20.1x` | `7.89e-05` | `2450258186243` | `141229111182910891501816218481848320` | `0.99665` |
| `V26_BL` | `87117.08` | `62725.01` | `19.1x` | `1.96e-05` | `1469995183804` | `84728260236984544688866754293030912` | `0.99708` |
| `PAIR1` | `149681.09` | `107007.20` | `20.4x` | `1.13e-05` | `2526170557284` | `145604583429101576918141413238177792` | `0.99721` |
| `K1_2S` | `126693.48` | `89815.52` | `19.4x` | `1.56e-05` | `2137815021825` | `123220368000793794576386143878078464` | `0.99717` |
| `VR8` | `19868.55` | `13840.05` | `15.3x` | `3.85e-06` | `335282687204` | `19325178128041904470753616046206976` | `0.99773` |
| `K2_HOT` | `3815.59` | `2564.07` | `12.7x` | `4.37e-06` | `64365381057` | `3709921513033552877322304504475648` | `0.99784` |
| `K2_COLD` | `397.43` | `307.08` | `64.5x` | `3.44e-06` | `6729745513` | `387892175046860509020166756646912` | `0.99602` |
| `PK6` | `121.29` | `137.76` | `27.8x` | `4.58e-06` | `2054449500` | `118415307612975267840002062401536` | `0.99615` |
| `MRG_FAST` | `1808.86` | `1235.92` | `15.9x` | `8.34e-07` | `30534471011` | `1759959919952785854955550592012288` | `0.99812` |
| `MRG_U64` | `3.81` | `10.03` | `117.4x` | `6.58e-08` | `65943148` | `3800861571621962383360066318336` | `0.99440` |
| `WX25` | `5720.24` | `3573.55` | `10.4x` | `1.15e-06` | `96477319068` | `5560804203321806825717856639602688` | `0.99832` |
| `WX20` | `28933.35` | `19557.15` | `13.1x` | `4.59e-06` | `488096579029` | `28133135689419442125537769168084992` | `0.99781` |
| `WX16` | `38587.55` | `27962.77` | `19.9x` | `5.06e-06` | `651420881637` | `37546897153987434082468493099307008` | `0.99743` |
| `WX11` | `53050.87` | `40614.91` | `23.7x` | `5.15e-06` | `896030188540` | `51645801177627547716813698552856576` | `0.99719` |
| `S15` | `38587.55` | `27962.77` | `19.9x` | `2.10e-05` | `651152121162` | `37531406213800617930916493099307008` | `0.99702` |
| `SUF` | `57255.67` | `41337.80` | `20.2x` | `2.84e-05` | `966081838578` | `55683470484196660567081929062170624` | `0.99692` |
| `W14J` | `40370.89` | `34846.36` | `33.9x` | `1.41e-05` | `682455864311` | `39335705795964308050412205051957248` | `0.99621` |
| `W14L` | `8414.44` | `7381.89` | `32.1x` | `4.72e-06` | `142303064713` | `8202129661624206921564302780383232` | `0.99666` |
| `HF14` | `840.69` | `670.27` | `25.8x` | `6.95e-06` | `14202728683` | `818623424883927348674574246297600` | `0.99694` |
| `LO11_B2` | `495.64` | `430.42` | `27.4x` | `4.27e-06` | `8379660691` | `482990746872640039813128405970944` | `0.99687` |
| `LO11_B6` | `79.68` | `70.72` | `29.0x` | `6.53e-07` | `1348363370` | `77717589667021743718401351831552` | `0.99744` |
| `LO11` | `9.39` | `9.34` | `31.9x` | `1.01e-05` | `158956932` | `9162032943615694602240159592448` | `0.99604` |
| `EQ14_R` | `840.79` | `670.82` | `26.1x` | `3.12e-05` | `14197438940` | `818318532237727681740814248448000` | `0.99642` |
| `F14_R` | `1536.71` | `1323.58` | `33.6x` | `1.70e-05` | `25974777577` | `1497146207273076014448666075025408` | `0.99616` |

### 5.1 Category & Direct-Component Citation Lines
CITE rand_uniform256_draws: P1_WIN_MAX (57638461112320000000000) * 8388608 + P2_MAC_MAX (624115463999075749595391) = 483507080109960449635749595391 direct independent_uniform_random256 draws (0 g cap; CALL_RET=1085 billed inline in p1_rng_call_ret + p2_ctrl_we_batch inside as_kbw_pure_gate_budget_bool; 2 call sites total).
CITE p1_sort_mem_r32_ab12: phase1_sort_cores g_c_A40[i] reads (<=4096, i<_yf & _yf>=1) + batcher_sort_4096_c25 2*139263 g_c_sorted reads = 282622 read(w=32,ab=12) ops (caller+callee mem total; Sec 5.4.2; CALL_RET=2*1085 in p1_sort_cores_batcher_bool).
CITE p1_sort_mem_w32_ab12: phase1_sort_cores g_c_orig[4096]+g_c_sorted[4096] writes (8192) + batcher_sort_4096_c25 2*139263 g_c_sorted writes = 286718 write(w=32,ab=12) ops (caller+callee mem total; _yf>=1 exit; Sec 5.4.2).
CITE p1_sort_mem_dc13_bool: additive DC-13 surcharge for p1_sort_mem (282622*672 + 286718*768 = 410121408 g; Sec 5.4.2).
CITE p1_ins_a40_r32_ab12: one-time non-dup g_c_A40[m] scans across 0..4095 inserted cores (4096*4095/2 = 8386560 read(w=32,ab=12) ops; Sec 5.4.5).
CITE p1_ins_a40_w32_ab12: one-time g_c_A40[idx] writes across 0..4095 inserted cores (4096 write(w=32,ab=12) ops; Sec 5.4.5).
CITE p1_ins_pay_r256_ab13: one-time pay_wr_w256 RMW reads across 0..4095 inserted cores (4096*3 = 12288 read(w=256,ab=13) ops; Sec 5.4.5).
CITE p1_ins_pay_w256_ab13: one-time pay_wr_w256 RMW writes across 0..4095 inserted cores (4096*3 = 12288 write(w=256,ab=13) ops; Sec 5.4.5).
CITE p1_ins_dc13_bool: additive DC-13 surcharge for one-time core-insert arrays (8386560*672 + 4096*768 + 12288*23808 + 12288*24576 = 6233456640 g; Sec 5.4.5).
CITE top_level_call_ctrl_bool: itemized r41_v28_attack() 4*CALL_RET(4340) + phase1_sort_cores frame(1085) + 6 init(576) + 3 abort eq32(189) + 4 FSM sel32(384) = 6574 g (0 mem ops; Sec 5.4.3).
CITE p1_sort_cores_batcher_bool: itemized phase1_sort_cores + batcher_sort_4096_c25 (139263 CEs * xor_cas_mrg_k25=139 g + loop ctrl + 2*CALL_RET=2170; mem R=282622 W=286718 in p1_sort_mem_*32_ab12) = 151328454 g (Sec 5.4.2).
CITE p1_dc4_preproc_bool: complete collision-gates-v3 addressed-memory lowering of all 38 pp_* functions (ab_256=10, 32768 B >= 15808 B aligned across G00..G45 + spare S00..S10/FREE, store=3176587 g/32b-word, all pointer derefs + struct copies + inline helpers + loop-expanded bounds) = 5684708029079382906313 g (Sec 5.4.1 Tables 5.4.1a-d).
CITE p1_mem_zt_zu_r32_ab3: P1_WIN_MAX (57638461112320000000000) * 267264 = 15404685670723092480000000000 ops (read w=32 ab=3 cap=672; hoisted local _zt=_Zt[_di] once per _12<=5120 + _zu=_Zu[_di] once per eq11 pass (<=64/win across 8 slots x P1_CAP_EQ11) = 5184 <= 267264 conservative upper bound; k=40).
CITE p1_mem_zt_zu_w32_ab3: P1_WIN_MAX (57638461112320000000000) * 128 = 7377723022376960000000000 ops (write w=32 ab=3 cap=782; _Zt/_Zu init+inc gated by P1_CAP_EQ11/R10; k=40).
CITE p1_mem_y9_r32_ab13: P1_WIN_MAX (57638461112320000000000) * 3000000 = 172915383336960000000000000000 ops (read w=32 ab=13 cap=786336; _Y9 reads in _12 <= _0A/2; k=40).
CITE p1_mem_y9_w32_ab13: P1_WIN_MAX (57638461112320000000000) * 3000000 = 172915383336960000000000000000 ops (write w=32 ab=13 cap=802814; _Y9 writes in _y5 <= _0A/2; k=40).
CITE p1_mem_2u_2v_r64_ab6: P1_WIN_MAX (57638461112320000000000) * 6176256 = 355989891275733073920000000000 ops (read w=64 ab=6 cap=12096; _2u rev(33)+_2v[0]+_2v DFS; k=40).
CITE p1_mem_2u_2v_w64_ab6: P1_WIN_MAX (57638461112320000000000) * 342144 = 19720653638813614080000000000 ops (write w=64 ab=6 cap=12414; _2u(33)+_2v(33) per _y5 <=5184*66; k=40).
CITE p1_mem_2r_r8_ab6: P1_WIN_MAX (57638461112320000000000) * 6000000 = 345830766673920000000000000000 ops (read w=8 ab=6 cap=1512; _2r[sp] per _y5 DFS iter; k=40).
CITE p1_mem_2r_w8_ab6: P1_WIN_MAX (57638461112320000000000) * 12005184 = 691960331130246266880000000000 ops (write w=8 ab=6 cap=1662; _2r init+<=2 writes per _y5 DFS iter; k=40).
CITE p1_mem_ya_za_r32_ab6: P1_WIN_MAX (57638461112320000000000) * 7168 = 413152489253109760000000000 ops (read w=32 ab=6 cap=6048; _Ya<=4096 + _ZA<=3072 reads in _12; k=40).
CITE p1_mem_ya_za_w32_ab6: P1_WIN_MAX (57638461112320000000000) * 7168 = 413152489253109760000000000 ops (write w=32 ab=6 cap=6270; _Ya in _07 + _ZA in _17; k=40).
CITE p1_mem_a40_dup_r32_ab12: P1_WIN_MAX (57638461112320000000000) * 65536 = 3777394187457003520000000000 ops (read w=32 ab=12 cap=393120; dup-hit g_c_A40[m] scans <=16*4096/win; k=40).
CITE p1_dc13_surcharge_bool: additive P1 DC-13 surcharge across all 11 real P1 mem_* rows = P1_WIN_MAX (57638461112320000000000) * 22058333184 g = 1271408379428581807226880000000000 g (k=40).
CITE p2_match_b0_w32_ab4: P2_MAC_MAX (624115463999075749595391) * 2204867 = 1376091590761250150783140967997 ops (write w=32 ab=4 cap=1566; g_b0_w[15] once/FP; k=22).
CITE p2_match_blk_r32_ab4: P2_MAC_MAX (624115463999075749595391) * 35279424 = 22018434079380128978093627534784 ops (read w=32 ab=4 cap=1440; 16*(FP+4*F5+33); k=22).
CITE p2_match_cv_rw32_ab3: P2_MAC_MAX (624115463999075749595391) * 35279424 = 22018434079380128978093627534784 ops (write w=32 ab=3 cap=782; 16*(FP+4*F5+33); k=22).
CITE p2_match_f5_m1_w32_ab4: P2_MAC_MAX (624115463999075749595391) * 1024 = 639094235135053567585680384 ops (write w=32 ab=4 cap=1566; 64*F5; k=22).
CITE p2_match_f5_out_w8_ab7: P2_MAC_MAX (624115463999075749595391) * 4096 = 2556376940540214270342721536 ops (write w=8 ab=7 cap=3326; 256*F5; k=22).
CITE p2_fp_a40_r32_ab12: P2_MAC_MAX (624115463999075749595391) * 2204867 = 1376091590761250150783140967997 ops (read w=32 ab=12 cap=393120; 1*g_c_A40[core_idx]/FP; k=22).
CITE p2_match_pay_r256_ab13: P2_MAC_MAX (624115463999075749595391) * 21033 = 13127020554292560241239858903 ops (read w=256 ab=13 cap=6290688; 3*MATCH pay_rd_w256; k=22).
CITE p2_match_pay_dc13_bool: P2_MAC_MAX (624115463999075749595391) * 21033 * 23808 = 312528105356597274223438560762624 g (additive DC-13 for pay_rd_w256; k=22).
CITE p2_mac_loop_fixed_int64: outer mh counter <= 2^40 + 1 increments * 314 = 345246651121978 g (per-macro ml in P2_PURE_M).
CITE p2_ctrl_fixed_bool: itemized phase2_online_r41() fixed setup (19*eq32(1197)+38*sel64(7296)+4*init(768)+fail(96)+exit(635)+CALL_RET(1085); 0 mem ops) = 11077 g (Sec 5.4.4).
CITE as_kbw_ctrl_bool: P1 outer u32 lo/u64 hi loop (57638461112320000000000*470 + 40*(335500000000*314+532)) + AS_GBL 1-win slack (1539911439352534) + margin (17949126, incl 18*THR bcmp_lt_u13 + 19*rem_mac + gbl_init_all + 19*gbl_check_step(incl.rs=0)<=12.71M) = 27090076728544191457322940 g (0 mem ops).
CITE as_kbw_pure_gate_budget_bool: independent DP-locked coupled pure-gate budget B_PURE_CAP = 162560153666000000000000000000000000000 g (162560153666e27); AS_GBL 26-ring u128 cumulative rate caps (N_CAL=524288, LIFT=1.0, d_H6=6.25e-4, p1_as_gbl_26=100000 g/win); honest f14_lcb=1531.2212; 5x Chan-pooled H3 (163840/cell, 5242880 draws, M_sel=2^24); v26_car_wb wb_eff=1 (CAR0=55,CAR1=77); v10_eval_lo23 K-folded CSA3+RNDS (34051 g/draw exact, +1085 alt@32->111.031000 (v38 parent value, not recomputed) b, Sec 5.3); AI fns (incl r9k_hit_chk, gbl_*, bool_csa3, bool_csak3) 0/8 in nm; P1_PURE_W=1529060839106025, P2_PURE_M=182798164289532, min_slack=8251102705832006023252988 at k=22.
CITE target_compressions: P2_MAC_MAX (624115463999075749595391) * 2204964 = 1376152129961258061130851720924 compress41_reg calls (N_41 = 70987 g; caller+callee mem in p2_match_blk/cv/f5_*; k=22).

### 5.2 Exact C-Enforced Derivation Table for ALL Phase-2 `program_enforced_limit` Rows
- **`FP = 0x21a4c3 = 2,204,867`** (`bcmp_lt_fp_mac`), **`MATCH = 0x1b63 = 7,011`** (`bcmp_lt_match_mac` + `R41_CAP_REPLAY_MACRO`), **`F5 = 0x10 = 16`** (`bcmp_lt_f5_mac`). Unchanged from `v35` (`p2_fp_a40_r32_ab12 = FP`, `p2_key23_recover_bool = FP*580,864`, `p2_match_b0_w32_ab4 = FP`, `p2_match_blk_r32_ab4 = 16*(FP+4*F5+33) = 35,279,424`, `p2_match_cv_rw32_ab3 = 35,279,424`, `p2_match_f5_m1_w32_ab4 = 64*F5 = 1,024`, `p2_match_f5_out_w8_ab7 = 256*F5 = 4,096`, `p2_match_pay_r256_ab13 = 3*MATCH = 21,033`, `p2_match_pay_dc13_bool = 21,033*23,808 = 500,753,664`, `p2_replay_outer_bool = MATCH*497,209 <= MATCH*1,000,000`, `target_compressions = FP+4*F5+33 = 2,204,964`).

### 5.3 Table AS-BUDGET: Complete Static Worst-Case Itemization (ZERO Sample Scaling, ZERO Residuals, Per-Row Worst-Case)
> Note on `lowering_principle` (`hashsmash-operation-gate-caps-v7.json`, `function_calls`: "Charge an exhibited body"; "not emitted-code cost or a minimum"): acyclic, non-recursive exhibited-body helpers have `0 g` semantic call overhead across three C qualifier classes -- `LN` (`p1_w15_s4..s29`, `p1_w15_flat`, `fam0_hoist_eo_base`, `pp_*` inside `DC-4`), plain `static` (`v10_hoist_batch`, `r9k_blk64`, `r9k_recover_d_2slot`, `phase2_run_batch`), and `static inline` (`v10_eval_lo23`, billed at exact K-folded body `34,051 g/draw`, `-124 g/draw` vs `v35` `34,175 g`, `-249 g/draw` vs `v35` billed `34,300 g`). Alternative-convention sensitivity at binding `k = 32` (`P2_REM_MAC[32] = 501,185,348,280,754,630,598,035`): un-netted `+1,085 g/draw` -> `time_log2 = 111.031000 (v38 parent value, not recomputed)` (`+0.028182 b` above the v39 headline (the v38 parent figure was `+0.020329 b` above its own headline) `111.002194974051`, `-0.236656 b` vs `f034ddd1`). Other `LN` entrypoints explicitly bill `CALL_RET = 1,085 g`. All `AI` functions (incl. `r9k_hit_chk`, `gbl_init_all`, `gbl_sub128`, `gbl_charge_win`, `gbl_ge_mul`, `bool_csa3`, `bool_csak3`) are absent from `nm` across all 8 native builds.

#### P1 Non-Memory Per-Window Pure Gates (`sum = P1_PURE_W = 1529060839106025 g/win`, `G_P1_STEP = dW * P1_PURE_W = 2203317842829600256897843200000000000 g/step`)
| Component | Rate / Cap (`events/win`) | Static Body (`g/event`) | `_Yb` Overhead (`g/win`) | Total (`g/win`) | Source Basis |
|---|---:|---:|---:|---:|---|
| `p1_ring_pre` | `9570375050491` | `47` | `29818634373625` | `479626261746702` | v26_pre_core(45)+_xi(1)+bok^nr(1)=47 |
| `p1_ring_car0` | `5505553628046` | `55` | `17153778174103` | `319959227716633` | car_wb(wb_eff=1 fix:30)+finish_pk_w0(25)=55 |
| `p1_ring_car1` | `2450258186243` | `77` | `7634324944540` | `196304205285251` | car_wb(wb_eff=1 fix:36)+vr_comp_4(15)+finish_pk_w1(26)=77 |
| `p1_ring_v26_bl` | `1469995183804` | `30` | `4580097298757` | `48679952812877` | finish_pk_bl(have_abcd=1,wi=1,u1_xor=1,u1_out=1)=30 |
| `p1_ring_pair1` | `2526170557284` | `8` | `7870846838882` | `28080211297154` | v26_step_pair_k1_1 own ops (6X+2A)=8 |
| `p1_ring_k1_2s` | `2137815021825` | `15` | `6660838698372` | `38728064025747` | max(s12_k1_2=5,pair_k1_2=14,vr_s12_4=11)=14<=15 |
| `p1_ring_vr8` | `335282687204` | `25` | `1044647864770` | `9426715044870` | v26_step_vr_comp_8 own (17X+6A=23)<=25 |
| `p1_ring_k2_hot` | `64365381057` | `164` | `200544676038` | `10756467169386` | AI v26_adv_k2_2: fill(6)+2*_y8(128)+2*_K5(28)+loop(2)=164 |
| `p1_ring_k2_cold` | `6729745513` | `1247` | `20968020566` | `8412960675277` | LN v26_adv_slow k2: fill(6)+2*_y8(128)+2*_K5(28)+CALL_RET(1085)=1247 |
| `p1_ring_pk6` | `2054449500` | `4366` | `6401094854` | `8976127611854` | v26_adv_km is `AI` in v40 (1085 g CALL_RET frame not billed): fill(6)+2*_K0(2250)+2*_K2(2110)=4366 |
| `p1_ring_mrg_fast` | `30534471011` | `60` | `95136943126` | `1927205203786` | V26_MRG fast _L3 worst-case k2&k2 (4*pk6_eq=44+16)=60 |
| `p1_ring_mrg_u64` | `65943148` | `144` | `205460561` | `9701273873` | V26_MRG u64 path (_L3+2*_1k+or64)=144 |
| `p1_ring_wx25` | `96477319068` | `25` | `300596568835` | `2712529545535` | v33_wx25 max [31:7] (25b XOR)=25 |
| `p1_ring_wx20` | `488096579029` | `20` | `1520773569719` | `11282705150299` | v33_wx20 max [31:12] (20b XOR)=20 |
| `p1_ring_wx16` | `651420881637` | `16` | `2029646799671` | `12452380905863` | v33_wx16 [31:16] (16b XOR)=16 |
| `p1_ring_wx11` | `896030188540` | `11` | `2791781559119` | `12648113633059` | v33_wx11 max [31:21] (11b XOR)=11 |
| `p1_ring_s15` | `651152121162` | `77` | `2028809416570` | `52167522746044` | p1_w15_s15 own ops (acyclic LN)=77 |
| `p1_ring_suf` | `966081838578` | `70` | `3010043072250` | `70635771772710` | max(s4,s8,s11,s19,s23,s26,s29) own ops (acyclic LN)=70 |
| `p1_ring_w14j` | `682455864311` | `48` | `2126343198325` | `34884224685253` | _Zj/_w31 max wb_expr(4X)+_qf_step1(44)=48 |
| `p1_ring_w14l` | `142303064713` | `78` | `443376882781` | `11543015930395` | _Zl: hdr(21)+ok0(20)+ok1(14)+loop/mux/w(19)=74<=78 |
| `p1_ring_hf14` | `14202728683` | `1202` | `44251763539` | `17115931640505` | _1F lazy_ok==0 block=1202 |
| `p1_ring_lo11_b2` | `8379660691` | `1242` | `26108698667` | `10433647276889` | _14 b3..6 both loops 2*(16*38+12)=1240<=1242 |
| `p1_ring_lo11_b6` | `1348363370` | `1084` | `4201126301` | `1465827019381` | _14 b7..10 one loop 3*(8*38+7)+(8*18+7)=1084 |
| `p1_ring_lo11` | `158956932` | `155432` | `495265715` | `24707489120339` | _1F post-LO11 tail (lazy_ok<2 + 2*16*3 Gray)=155432 |
| `p1_ring_eq14_r` | `14197438940` | `5448` | `44235282167` | `77391882627287` | emit(393)+y7(3404)+ext_f14(512)+qft_hdr(5)+LN(1085)+cnt(49)=5448 |
| `p1_ring_f14_r` | `25974777577` | `532` | `80930202988` | `13899511873952` | _1F pre-LO11(0: `u4_rebuild_full_eq14` is `AI` in v39, the 1085 g frame is not billed)+guard(89)+lazy+inc+pre_b2+ok+cnt=532 |
| `p1_oi_outer` | `16777216` | `224469` | `0` | `3765964898304` | phase1_run_window+p1_unpack_outer_kz(122*288 mux)+u4_eval_full_0+p1_run_u4_tree(3*CALL_RET) |
| `p1_u4_hi6` | `251658240` | `4241` | `0` | `1067282595840` | u4_eval_hi6 (15/oi) |
| `p1_u4_u31` | `268435456` | `1771` | `0` | `475399192576` | u4_eval_u31(686)+w15_b1_load(0) (16/oi) |
| `p1_w15_flat_hdr` | `536870912` | `21063` | `0` | `11308112019456` | v32 hdr(3859)+v33_hoist_r14_all(17172)+w0_xor(32) (32/oi) |
| `p1_rng_call_ret` | `8388608` | `1085` | `0` | `9101639680` | independent_uniform_random256 CALL_RET (8388608/win) |
| `p1_f13_close_12` | `5120` | `56524` | `0` | `289402880` | Table 5.4.6b itemized (incl _Yg=288,_2i=96,32*_yG,CALL_RET) |
| `p1_y5_fwd_rev` | `331776` | `16085` | `0` | `5336616960` | extract_lsbeq_fiber fwd+rev 32+32 steps (<=5184*64/win) |
| `p1_y5_dfs_iters` | `6000000` | `14463` | `0` | `86778000000` | extract_lsbeq_fiber DFS (incl _Yg=288; <=6000000/win) |
| `p1_r10_17_iters` | `201326592` | `1800` | `0` | `362387865600` | solve_r10_cheq_f10_all DFS (<=48*4194304/win) |
| `p1_s3_07_lo18` | `33554432` | `44740` | `0` | `1501225287680` | scan_ch_s0_all outer lo18 (<=128*262144/win) |
| `p1_s3_07_dfs_iters` | `4294967296` | `1000` | `0` | `4294967296000` | scan_ch_s0_all DFS (<=128*33554432/win) |
| `p1_w7_dfs_iters` | `1626484736` | `1200` | `0` | `1951781683200` | solve_cheq2_f7_all_emit DFS (<=16*101655296/win) |
| `p1_1x_verify` | `32768` | `138437` | `0` | `4536303616` | Table 5.4.6a itemized (incl _Yh=672,_2i=96,2*CALL_RET) |
| `p1_1x_dup_loop` | `65536` | `342` | `0` | `22413312` | dup-hit g_c_A40 scan loop (<=16*4096/win) |
| `p1_as_gbl_26` | `26` | `3846` | `0` | `100000` | 26x (_xi?bk_rng:(h+1)<<12)+gbl_sub128 (est 49,322<=100,000 g/win) |

#### P1 Real Addressed Memory + DC-13 (`sum = P1_MEM_W = 4923519826432 g/win`; ZERO phantom `ab=3` rows)
| Category | Op | `w` | `ab` | Cap (`ops/win`) | Mem Cap (`g/op`) | DC-13 (`g/op`) | Total (`g/win`) |
|---|---|---:|---:|---:|---:|---:|---:|
| `p1_mem_zt_zu_r32_ab3` | `read` | `32` | `3` | `267264` | `672` | `672` | `359202816` |
| `p1_mem_zt_zu_w32_ab3` | `write` | `32` | `3` | `128` | `782` | `768` | `198400` |
| `p1_mem_y9_r32_ab13` | `read` | `32` | `13` | `3000000` | `786336` | `672` | `2361024000000` |
| `p1_mem_y9_w32_ab13` | `write` | `32` | `13` | `3000000` | `802814` | `768` | `2410746000000` |
| `p1_mem_2u_2v_r64_ab6` | `read` | `64` | `6` | `6176256` | `12096` | `576` | `78265516032` |
| `p1_mem_2u_2v_w64_ab6` | `write` | `64` | `6` | `342144` | `12414` | `768` | `4510142208` |
| `p1_mem_2r_r8_ab6` | `read` | `8` | `6` | `6000000` | `1512` | `744` | `13536000000` |
| `p1_mem_2r_w8_ab6` | `write` | `8` | `6` | `12005184` | `1662` | `768` | `29172597120` |
| `p1_mem_ya_za_r32_ab6` | `read` | `32` | `6` | `7168` | `6048` | `672` | `48168960` |
| `p1_mem_ya_za_w32_ab6` | `write` | `32` | `6` | `7168` | `6270` | `768` | `50448384` |
| `p1_mem_a40_dup_r32_ab12` | `read` | `32` | `12` | `65536` | `393120` | `672` | `25807552512` |

#### P2 Non-Memory Per-Macro Pure Gates (`sum = P2_PURE_M = 182798164289532 g/mac`)
> `v10_eval_lo23 = 34,051 g/draw` (exact K-folded `CSA3` + `RNDS` `CSA3`, `-124 g/draw` vs `v35` `34,175`, `-249 g/draw` vs `v35` billed `34,300`; `0` mismatches on `200,000` compiled C99 vectors), `bool_r40_a0_lo23_folded = 1,128 g/draw`. L8 `xor_cas_*`: `sort_k23 = 128 g`, `mrg_k25 = 139 g`, `mrg_st0 = 134 g`; `batcher_sort_4096_d23 = 18506106 g/bat`, `batcher_merge_4096_4096_k25 = 7045611 g/bat`. `CALL_RET = 1,085 g`.
| Component | Count/mac | Cap (`g`) | Total (`g/mac`) |
|---|---:|---:|---:|
| `p2_mac_loop_int64` | `1` | `314` | `314` |
| `p2_mac_setup_mem` | `16` | `1566` | `25056` |
| `p2_mac_setup_alu` | `2000` | `154` | `308000` |
| `p2_match_alu_add32` | `2432675` | `154` | `374631950` |
| `p2_match_alu_bit32` | `393448` | `32` | `12590336` |
| `p2_match_alu_eq32` | `2218905` | `63` | `139791015` |
| `p2_v10_draw_bool` | `146247931396096` | `1` | `146247931396096` |
| `p2_r40_a0_lo23_bool` | `4844723109888` | `1` | `4844723109888` |
| `p2_batcher_sort_bool` | `19405058605056` | `1` | `19405058605056` |
| `p2_batcher_mrg_bool` | `7387858599936` | `1` | `7387858599936` |
| `p2_bi_oe_bool` | `21743271936` | `1` | `21743271936` |
| `p2_adj_peel4_bool` | `1949915152384` | `1` | `1949915152384` |
| `p2_ctrl_we_batch` | `1656193010178` | `1` | `1656193010178` |
| `p2_key23_recover_bool` | `1280727865088` | `1` | `1280727865088` |
| `p2_replay_outer_bool` | `3485932299` | `1` | `3485932299` |

#### Exact `AS-KBW` Stopping Schedule & Coupling Check (`k * G_P1_STEP + P2_REM_MAC[k] * P2_PURE_M <= B_PURE_CAP`)
| `k` | `THR[k]` | `P2_REM_MAC[k]` | `rhi` (`>>40`) | `rlo` (`& (2^40-1)`) | Slack (`g`) |
|---:|---:|---:|---:|---:|---:|
| `22` | `3949` | `624115463999075749595391` | `567629707801` | `782994114815` | `8251102705832006023252988` |
| `23` | `3939` | `611822452427243637695655` | `556449278908` | `327133947047` | `43822106099535243737976713281616540` |
| `24` | `3928` | `599529440855411525795920` | `545268850014` | `970785407056` | `87644212190819384769938622375690560` |
| `25` | `3914` | `587236429283579413896184` | `534088421121` | `514925239288` | `131466318282103525802083329634054112` |
| `26` | `3898` | `574943417711747301996448` | `522907992228` | `59065071520` | `175288424373387666834228036892417664` |
| `27` | `3878` | `562650406139915190096713` | `511727563334` | `702716531529` | `219110530464671807866189945986491684` |
| `28` | `3855` | `550357394568083078196977` | `500547134441` | `246856363761` | `262932636555955948898334653244855236` |
| `29` | `3826` | `538064382996250966297241` | `489366705547` | `890507823769` | `306754742647240089930479360503218788` |
| `30` | `3792` | `525771371424418854397506` | `478186276654` | `434647656002` | `350576848738524230962441269597292808` |
| `31` | `3750` | `513478359852586742497770` | `467005847760` | `1078299116010` | `394398954829808371994585976855656360` |
| `32` | `3700` | `501185348280754630598035` | `455825418867` | `622438948243` | `438221060921092513026547885949730380` |
| `33` | `3644` | `488892336708922518698299` | `444644989974` | `166578780475` | `482043167012376654058692593208093932` |
| `34` | `3582` | `476599325137090406798563` | `433464561080` | `810230240483` | `525865273103660795090837300466457484` |
| `35` | `3515` | `464306313565258294898828` | `422284132187` | `354370072716` | `569687379194944936122799209560531504` |
| `36` | `3440` | `452013301993426182999092` | `411103703293` | `998021532724` | `613509485286229077154943916818895056` |
| `37` | `3361` | `439720290421594071099356` | `399923274400` | `542161364956` | `657331591377513218187088624077258608` |
| `38` | `3280` | `427427278849761959199621` | `388742845507` | `86301197189` | `701153697468797359219050533171332628` |
| `39` | `3195` | `415134267277929847299885` | `377562416613` | `729952657197` | `744975803560081500251195240429696180` |
| `40` | `0` | `402841255706097735400149` | `366381987720` | `274092489429` | `788797909651365641283339947688059732` |

### 5.4 Complete Checkable Derivations for Direct Components (Findings #2-#5)

#### 5.4.1 Finding #2: `p1_dc4_preproc_bool` (`preprocess_select_path_and_witness()`, total = `5684708029079382906313` g; Complete `collision-gates-v3` Lowering)
> **Complete addressed-memory lowering (zero `1 write per '['` shortcut):** Every preprocessing global and local array/struct sits in a single `ab_256 = 10` region (`1,024` aligned 256-bit words = `32,768 B`). Summing all 28 globals (`7,836 B`) and all 18 local groups (`7,816 B`) with **every group individually padded to a 32-byte boundary** totals `494` 256-bit words = `15,808 B`, leaving `530` words (`16,960 B`) spare for scalar locals and concurrent stack frames.
> Under `collision-gates-v3` (`hashsmash-operation-gate-caps-v7.json`, `pointer_dereference_caps_by_width` identical for `w = 8, 16, 32, 64`): `read(1024, 256) = 3 * 256 * 1023 = 785,664`, `write(1024, 256) = 2 * 1023 + 3 * 256 * 1024 = 788,478`, `load_unsigned(ab=10) = 14,010 + 2 * 785,664 = 1,585,338 g`, **`store(ab=10) = 28,303 + 2 * 785,664 + 2 * 788,478 = 3,176,587 g`** (`ST10`). Every constituent 32-bit word access (read OR write, aligned OR unaligned, crossing a 256-bit word boundary OR not) is conservatively charged **`ST10 = 3,176,587 g`** (strictly dominating `LD10`). Every `u64` field/array access counts as **2** aligned 32-bit words (`ceil(8/4) = 2`); every whole-struct copy counts `ceil(sizeof(T)/4)` read words + `ceil(sizeof(T)/4)` write words (including ABI padding); every 2D array subscript counts its flat word ops plus address arithmetic (`ICAP[64]`); every scalar/struct pointer dereference and inline SHA helper (`s0/s1/S0/S1 = 128 g`, `ds0_add/ds1_add = 884 g`, `CH = 192 g`, `MAJ = 320 g` at `ICAP[64]`) is counted explicitly. `v26_load_wvecs()` is verified empty `{}`. Remaining preprocessing scalars (`_Zx`, `_L7`, `_K4.._K9`, `_J0.._J8`, `_L1.._L9`, `_M0.._M9`, `_N0.._N9`, `_P0.._P9`, `_R0`, `g_pre_*`) are non-indexed scalars (`local_global_access = 0`).

**Table 5.4.1a -- Complete Preprocessing Struct ABI Layout & Explicit Static Address Map (`494 / 1,024` 256-bit words; `530` spare `[494, 1024)` = `[15808, 32768)` B)**
| Struct | Size (B) | Align (B) | `ceil(size/4)` (`u32` words) | Clang-Verified Field Byte Offsets (`arm64` & `x86_64` LP64) |
|---|---:|---:|---:|---|
| `pp_gf_t` | `136` | `4` | `34` | `r[32]` (`+0..128`), `pv` (`+128`), `rhs` (`+132`) |
| `pp_lin_t` | `1408` | `4` | `352` | `row[32]` (`+0..128`), `u2z[32][4]` (`+128..640`), `nu2z[32]` (`+640..768`), `z2u[32][4]` (`+768..1280`), `nz2u[32]` (`+1280..1408`) |
| `pp_zu_t` | `16` | `4` | `4` | `zv` (`+0`), `zm` (`+4`), `uv` (`+8`), `um` (`+12`) |
| `pp_sol_t` | `56` | `8` | `14` | `u[6]` (`+0..24`), `ae0` (`+24`), `ae1` (`+28`), `g1` (`+32`), `g0` (`+36`), `nz` (`+40`), `[4B pad]` (`+44..48`), `u64 eff` (`+48..56`) |
| `pp_f_gf_t` | `136` | `4` | `34` | `r[32]` (`+0..128`), `pv` (`+128`), `rhs` (`+132`) |

> **Disjointness & In-Range Proof:** Every slot `G00..G45` is assigned a unique, non-overlapping, 32-byte-aligned byte range `[base_byte, end_byte)` and 256-bit word-index range `[base_w256, end_w256) = [base_byte/32, end_byte/32)` strictly inside `[0, 32768)` / `[0, 1024)` (`G00..G45` end at byte `15,808` / word `494`; `end_byte[i] == base_byte[i+1]`; `data_bytes <= end_byte - base_byte`). All 8-byte-aligned `u64` / `pp_sol_t` bases (`G08 = 5664`, `G43 = 14112`, `G44 = 15648`) are multiples of `32` (hence `8`-byte aligned).

| Slot | Scope | Symbol / Group | Type | Elems | Data B | `u32` w | `[base_byte, end_byte)` | `[base_w256, end_w256)` | `w256` |
|---|---|---|---|---:|---:|---:|---|---|---:|
| `G00` | Global | `g_pp_gf` | `pp_gf_t` | `1` | `136` | `34` | `[0, 160)` | `[0, 5)` | `5` |
| `G01` | Global | `_Zz` | `pp_lin_t` | `1` | `1408` | `352` | `[160, 1568)` | `[5, 49)` | `44` |
| `G02` | Global | `g_pp_lo_vals` | `u32` | `256` | `1024` | `256` | `[1568, 2592)` | `[49, 81)` | `32` |
| `G03` | Global | `g_pp_lo_cnt` | `u32` | `256` | `1024` | `256` | `[2592, 3616)` | `[81, 113)` | `32` |
| `G04` | Global | `g_pp_d13_neg` | `u32` | `64` | `256` | `64` | `[3616, 3872)` | `[113, 121)` | `8` |
| `G05` | Global | `g_pp_d13_pos` | `u32` | `64` | `256` | `64` | `[3872, 4128)` | `[121, 129)` | `8` |
| `G06` | Global | `g_pp_du` | `u32` | `192` | `768` | `192` | `[4128, 4896)` | `[129, 153)` | `24` |
| `G07` | Global | `g_pp_db` | `u32` | `192` | `768` | `192` | `[4896, 5664)` | `[153, 177)` | `24` |
| `G08` | Global | `g_pp_top` | `pp_sol_t` | `12` | `672` | `168` | `[5664, 6336)` | `[177, 198)` | `21` |
| `G09` | Global | `g_pp_dp` | `u32` | `64` | `256` | `64` | `[6336, 6592)` | `[198, 206)` | `8` |
| `G10` | Global | `g_pp_nxt` | `u32` | `64` | `256` | `64` | `[6592, 6848)` | `[206, 214)` | `8` |
| `G11` | Global | `_Zy` | `u32` | `32` | `128` | `32` | `[6848, 6976)` | `[214, 218)` | `4` |
| `G12` | Global | `g_pp_h_k6` | `u32` | `6` | `24` | `6` | `[6976, 7008)` | `[218, 219)` | `1` |
| `G13` | Global | `pp_f_inv_s0` | `u32` | `32` | `128` | `32` | `[7008, 7136)` | `[219, 223)` | `4` |
| `G14` | Global | `_Z6` | `u32` | `32` | `128` | `32` | `[7136, 7264)` | `[223, 227)` | `4` |
| `G15` | Global | `_Za` | `u32` | `32` | `128` | `32` | `[7264, 7392)` | `[227, 231)` | `4` |
| `G16` | Global | `_Z7` | `u32` | `8` | `32` | `8` | `[7392, 7424)` | `[231, 232)` | `1` |
| `G17` | Global | `_Z9` | `u32` | `8` | `32` | `8` | `[7424, 7456)` | `[232, 233)` | `1` |
| `G18` | Global | `_Z8` | `u32` | `8` | `32` | `8` | `[7456, 7488)` | `[233, 234)` | `1` |
| `G19` | Global | `_Zb` | `u32` | `8` | `32` | `8` | `[7488, 7520)` | `[234, 235)` | `1` |
| `G20` | Global | `_Yg` | `u32` | `4` | `16` | `4` | `[7520, 7552)` | `[235, 236)` | `1` |
| `G21` | Global | `_Yh` | `u32` | `8` | `32` | `8` | `[7552, 7584)` | `[236, 237)` | `1` |
| `G22` | Global | `g_pre_dw5_tbl` | `u32` | `8` | `32` | `8` | `[7584, 7616)` | `[237, 238)` | `1` |
| `G23` | Global | `g_pre_dw15_tbl` | `u32` | `2` | `8` | `2` | `[7616, 7648)` | `[238, 239)` | `1` |
| `G24` | Global | `g_pre_w0x_tbl` | `u32` | `8` | `32` | `8` | `[7648, 7680)` | `[239, 240)` | `1` |
| `G25` | Global | `g_pre_d14_off_hi` | `u32` | `8` | `32` | `8` | `[7680, 7712)` | `[240, 241)` | `1` |
| `G26` | Global | `SHA256_K41` | `const u32` | `41` | `164` | `41` | `[7712, 7904)` | `[241, 247)` | `6` |
| `G27` | Global | `SHA256_IV` | `const u32` | `8` | `32` | `8` | `[7904, 7936)` | `[247, 248)` | `1` |
| `G28` | Local | `s0_b (pp_f_init_inv_s0)` | `const u32` | `32` | `128` | `32` | `[7936, 8064)` | `[248, 252)` | `4` |
| `G29` | Local | `r, iv (pp_f_init_inv_s0)` | `u32` | `64` | `256` | `64` | `[8064, 8320)` | `[252, 260)` | `8` |
| `G30` | Local | `g (pp_f_gf_count_s0)` | `pp_f_gf_t` | `1` | `136` | `34` | `[8320, 8480)` | `[260, 265)` | `5` |
| `G31` | Local | `mat (pp_init_s0_lin_and_inv)` | `u32` | `32` | `128` | `32` | `[8480, 8608)` | `[265, 269)` | `4` |
| `G32` | Local | `b_arr, imgs (pp_derive_f13_cube)` | `u32` | `13` | `52` | `13` | `[8608, 8672)` | `[269, 271)` | `2` |
| `G33` | Local | `gb_r (pp_derive_f13_cube)` | `u32` | `32` | `128` | `32` | `[8672, 8800)` | `[271, 275)` | `4` |
| `G34` | Local | `d10_u, bad_v, q_xor, w16_q2 (d15_d11_w16)` | `u32` | `48` | `192` | `48` | `[8800, 8992)` | `[275, 281)` | `6` |
| `G35` | Local | `ts_n, ts_p, dms, pos, uvv_all, all_cd, h0, raw_d13 (fam0)` (`296` exact + `32` pad) | `u32` | `328` | `1312` | `328` | `[8992, 10304)` | `[281, 322)` | `41` |
| `G36` | Local | `zq, uq (fam0)` | `u32` | `128` | `512` | `128` | `[10304, 10816)` | `[322, 338)` | `16` |
| `G37` | Local | `init, cur, r0, r1 (fam0)` | `pp_zu_t` | `4` | `64` | `16` | `[10816, 10880)` | `[338, 340)` | `2` |
| `G38` | Local | `stk (fam0)` | `pp_zu_t` | `64` | `1024` | `256` | `[10880, 11904)` | `[340, 372)` | `32` |
| `G39` | Local | `d_want, offs (fam0)` | `u32` | `7` | `28` | `7` | `[11904, 11936)` | `[372, 373)` | `1` |
| `G40` | Local | `cm,cv,cur_u,best_u,nu,best_pm,best_pv,cur_pm,cur_pv,tmp,tm,tv,su,bcm,km,kv (b5_k20)` | `u32` | `96` | `384` | `96` | `[11936, 12320)` | `[373, 385)` | `12` |
| `G41` | Local | `used (b5_k20)` | `u32` | `64` | `256` | `64` | `[12320, 12576)` | `[385, 393)` | `8` |
| `G42` | Local | `cu, cb (b5_k20)` | `u32` | `384` | `1536` | `384` | `[12576, 14112)` | `[393, 441)` | `48` |
| `G43` | Local | `cs (b5_k20)` | `u64` | `192` | `1536` | `384` | `[14112, 15648)` | `[441, 489)` | `48` |
| `G44` | Local | `rec, t (b5_k20)` | `pp_sol_t` | `2` | `112` | `28` | `[15648, 15776)` | `[489, 493)` | `4` |
| `G45` | Local | `imgs (wrapper)` | `u32` | `8` | `32` | `8` | `[15776, 15808)` | `[493, 494)` | `1` |
| `S00..S10` | Spare | Pointer-target scalars (`rng`, `crng`, `ntop`, `fx0/uvv0/fx/uvv`, `fb0/g0..g4`, `g1/g0`, `bg1/bg0/bnz`, `cur_eff`, `ng1..tnz`, `neff`, `ev`) | `u32`/`u64` | `24` | `84` | `29` | `[15808, 16160)` | `[494, 505)` | `11` |
| `FREE` | Spare | Non-pointer scalar locals & concurrent stack frames (reserved inside `ab_256 = 10`) | mixed | `--` | `<=16608` | `--` | `[16160, 32768)` | `[505, 1024)` | `519` |

**Table 5.4.1d -- Complete C Pointer-Dereference Alias & Index-Bounds-Proof Table (ALL 38 `pp_*` Functions)**
> Zero heap allocations, zero function pointers, zero escaping pointers, and zero dynamic pointer arithmetic exist in any `pp_*` function. Only the 10 pointer-taking functions and 1 local pointer (`pk`) below dereference pointers; every remaining `pp_*` function (28/38) accepts pure scalar arguments only and accesses only the fixed global slots `G00..G27` or its own local slots `G28..G45` directly.

| Function | Pointer Param / Local | Exact Target Slot(s) `[base_w256, end_w256)` | Call-Site Binding(s) | Word-Index Formula & C Loop-Bound Proof |
|---|---|---|---|---|
| `pp_sm64` | `u64 *s` | `S00 [494,495)`, `S01 [495,496)` | `&rng` (15x), `&crng` (2x) in `b5_k20` | `base_w256 + 0`; scalar `u64` strictly inside `[494,496) subset [0,1024)` |
| `pp_extract_fx_uvv` | `u32 *out_fx, *out_uvv` | `S03 [497,498)` | `&fx0,&uvv0`, `&fx,&uvv` in `fam0` | `497 + 0`; scalar `u32` strictly inside `[497,498) subset [0,1024)` |
| `pp_zu_prop` | `pp_zu_t *st, u32 *zq, *uq` | `G37 [338,340)`, `G36 [322,338)` | `&init,&r0,&r1`, `zq`, `uq` in `fam0` | `st`: `338 + (k*16 + off)/32 in [338,340)` (`k in {0,2,3}`); `zq[0..63]`: `322 + (idx*4)/32 in [322,330)`; `uq[0..63]`: `330 + (idx*4)/32 in [330,338)` (`zl,ul<64`) |
| `pp_derive_f13_cube` | `u32 *out_base, *g0..*g4` | `S04 [498,499)` | `&fb0,&g0..&g4` in `fam0` | `498 + 0`; 6 scalar `u32` strictly inside `[498,499) subset [0,1024)` |
| `pp_cnt_both` | `u32 *og1, *og0` | `S05 [499,500)` | `&g1,&g0` in `pp_eval_core` | `499 + 0`; 2 scalar `u32` strictly inside `[499,500) subset [0,1024)` |
| `pp_derive_d16_d12_w17` | `u32 imgs[8]` | `G45 [493,494)` | `imgs` in `wrapper` | `493 + (i*4)/32 = 493` (`0<=i<8`, max off `32 B`) |
| `pp_f_gf_add` | `pp_f_gf_t *g` | `G30 [260,265)` | `&g` (2x) in `pp_f_gf_count_s0` | `260 + (off)/32 in [260,265)` (`r[0..31]: +0..124, pv:+128, rhs:+132 < 160 B`) |
| `pp_search_fam0_and_k32_fb32` | `u32 imgs[8]` | `G45 [493,494)` | `imgs` in `wrapper` | `493 + (i*4)/32 = 493` (`0<=i<8`) |
| `pp_eval_core` | `const u32 u[6]`, `u32 *og1,*og0,*onz`, `u64 *oeff` | `G40 [373,385)`, `S06..S10 [500,505)` | `cur_u,nu,tmp,su`; `&bg1..&ev` in `b5_k20` | `u[k]`: `base_w256(arr) + (k*4)/32 in [373,385)` (`0<=k<6`); scalars strictly in `[500,505)` |
| `pp_top_insert` | `const pp_sol_t *s`, `u32 *ntop` | `G44 [489,493)`, `S02 [496,497)` | `&rec,&ntop` in `b5_k20` | `s`: `489 + (off)/32 in [489,491)` (`off<=48, sz=56 B`); `*ntop`: `496` |
| `pp_search_b5_k20` (local) | `pp_sol_t *pk` | `G08 [177,198)` | `pk = &g_pp_top[pi]` (`0<=pi<4<12`) | `177 + (pi*56 + field_off)/32 in [177,184) subset [177,198)` (full array `0<=i<12`: `max_byte=5664+11*56+48+8=6336`, `w256=197<198`) |

> **Multi-Word & 2D Indexed Proof Summary (all strictly inside `[base_w256, end_w256) subset [0, 1024)`):** `_Zz.row[0..31]` (`[160,288)` -> `w256 [5,9)`), `_Zz.u2z[0..31][0..3]` (`byte 160+128+(r*4+c)*4 in [288,800)` -> `w256 [9,25)`), `_Zz.nu2z[0..31]` (`[800,928)` -> `[25,29)`), `_Zz.z2u[0..31][0..3]` (`byte 160+768+(c*4+r)*4 in [928,1440)` -> `[29,45)`), `_Zz.nz2u[0..31]` (`[1440,1568)` -> `[45,49)`), `g_pp_top[0..11].eff` (`byte 5664+i*56+48 in [5712,6336)` -> `[178,198)`), `stk[0..63]` (`byte 10880+sp*16 in [10880,11904)` -> `[340,372)`), `cu[0..191]`/`cb[0..191]` (`[12576,14112)` -> `[393,441)`), `cs[0..191]` (`u64`, `byte 14112+i*8 in [14112,15648)` -> `[441,489)`), `rec,t` (`[15648,15776)` -> `[489,493)`). All byte-to-`ab_256=10` word mappings satisfy `0 <= base_byte <= byte_addr < end_byte <= 32768`, i.e., `0 <= w256 < 1024`.

**Table 5.4.1b -- Complete 38-Function Static Syntax Body Census (`tot_words = 2*n_brk + u32_flds + u64_flds + cs_extra + sol_words + zu_words + ptr_w`, priced at `ST10 = 3,176,587 g/word`)**
> Explicit `pp_sol_t` / `pp_top_insert` expansion (worst case `*ntop = 12`, `pp_sol_t = 56 B / 14w`, `u64 eff` = 2 words): (a) loop `i = 0..11`: `12 * (*ntop[1R] + g_pp_top[i].ae0[1R] + s->ae0[1R] + g_pp_top[i].ae1[1R] + s->ae1[1R] + s->eff[2R] + g_pp_top[i].eff[2R] + (g_pp_top[i]=*s)[14R+14W]) = 12 * 37 = 444` words; (b) `if (*ntop < 12)`: `*ntop[1R] + (*ntop)++[1R+1W] + (g_pp_top[k]=*s)[14R+14W] = 31` words; (c) `else`: `11 * (g_pp_top[i].eff[2R] + g_pp_top[wi].eff[2R]) + s->eff[2R] + g_pp_top[wi].eff[2R] + (g_pp_top[wi]=*s)[14R+14W] = 76` words; **sum of ALL branches = `444 + 31 + 76 = 551` words (`g_top_insert_full = (122 syntax + 551 loop-expanded) * 3,176,587 + (2790 ops_g64 + 1,085 CALL_RET + 39,384 loop_arith) = 2,137,886,310 g/call`)**. Note on `pp_search_core`: re-derived from `v28`'s `256 * 10,419 = 2,667,264 g` (which conflated outer x inner) to the exact program bound `8` outer trips (`sm1 < 8 && sm1 < PP_CAP_CORE_SCAN`) x `(body + 32 inner bit-shifts) = 1,410,328 g` (while total `DC-4` rose `37.6x`). Note on `CALL_RET = 1,085 g`: conservative participant-chosen per-call frame bound (`5.65x` published `wasm.control.call_overhead = 192 g`). In `pp_search_b5_k20`, all `128` `rec` builds (`20w`), `128` `pp_top_insert` calls, `66` `pp_sol_t` sort swaps (`(4 + 3*14 + 3*14) = 88w/pair`), `4` peak loops (`pk->u[6]`, `pk->ae0/ae1/eff` incl. double-read of `eff`, `cs[192]` `u64` sort = `18,336 * 28w`, greedy `122 * 64` + `24`-eval, pop `1,024`), and `946,560` early-reject `_0H` calls (`if (_Zx >= 4,000,000)`) are billed explicitly. In `pp_search_fam0_and_k32_fb32`, all `65,536` `pp_zu_t stk[64]` DFS iterations (`cur/r0/r1/push/pop = 40w` + `2 * pp_zu_prop` with 2D `_Zz.u2z`/`_Zz.z2u` accesses + `_xc` + `_xk`) are billed explicitly. Note `g_pp_top` is indexed in `pp_top_insert` and `pp_search_b5_k20` inside the same `ab_256 = 10` region.
| Function | `ops_g64` | `n_brk` | `u32_flds` | `u64_flds` | `cs_extra` | `sol_cp` (`w`) | `zu_cp` (`w`) | `ptr_w` | `tot_words` | `helpers_g` | `fn_total_g` (incl `CALL_RET`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `pp_parity32` | `384` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `1469` |
| `pp_popcnt32` | `1890` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `2975` |
| `pp_ctz32` | `9092` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `10177` |
| `pp_sm64` | `48262` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `4` | `4` | `0` | `12755695` |
| `pp_s0T` | `256` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `1341` |
| `pp_s1T` | `256` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `1341` |
| `pp_carry_ok` | `830` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `1915` |
| `pp_signed_from_mask` | `4545` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `5630` |
| `pp_gf_init` | `569` | `1` | `3` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `5` | `0` | `15884589` |
| `pp_gf_add` | `3644` | `2` | `6` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `10` | `0` | `31770599` |
| `pp_gf_solve_rhs` | `4237` | `1` | `3` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `5` | `0` | `15888257` |
| `pp_gf_solve` | `0` | `0` | `1` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `1` | `0` | `3177672` |
| `pp_gf_solve_zero` | `0` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `1085` |
| `pp_build_sheet` | `6295` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `256` | `7636` |
| `pp_build_joint_w_sheet` | `7841` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `256` | `9182` |
| `pp_extract_fx_uvv` | `6514` | `0` | `2` | `0` | `0` | `0 (0)` | `0 (0)` | `8` | `10` | `0` | `31773469` |
| `pp_init_s0_lin_and_inv` | `15564` | `28` | `8` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `64` | `128` | `203318345` |
| `pp_s0_inv` | `2116` | `1` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `2` | `0` | `6356375` |
| `pp_zu_prop` | `44286` | `18` | `14` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `50` | `0` | `158874721` |
| `pp_derive_f13_cube` | `9795` | `21` | `2` | `0` | `0` | `0 (0)` | `0 (0)` | `12` | `56` | `0` | `177899752` |
| `pp_cnt_both` | `22470` | `9` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `2` | `20` | `0` | `63555295` |
| `pp_accept_int` | `123255` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `124340` |
| `pp_search_dk` | `3003` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `256` | `4344` |
| `pp_search_core` | `7334` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `640` | `9059` |
| `pp_derive_d16_d12_w17` | `5671` | `27` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `54` | `2024` | `171544478` |
| `pp_hk_apm_ok` | `6818` | `2` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `4` | `2560` | `12716811` |
| `pp_f_init_inv_s0` | `8369` | `17` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `34` | `0` | `108013412` |
| `pp_f_s0T` | `256` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `0` | `1341` |
| `pp_f_gf_add` | `4046` | `2` | `6` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `10` | `0` | `31771001` |
| `pp_f_gf_count_s0` | `6943` | `0` | `3` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `3` | `0` | `9537789` |
| `pp_f_f12_exact` | `10319` | `0` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `0` | `128` | `11532` |
| `pp_f_f11_exact` | `10383` | `1` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `2` | `0` | `6364642` |
| `pp_search_d15_d11_w16` | `114081` | `39` | `3` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `81` | `9224` | `257427937` |
| `pp_search_fam0_and_k32_fb32` | `111748` | `210` | `22` | `0` | `0` | `0 (0)` | `7 (56)` | `0` | `498` | `5060` | `1582058219` |
| `pp_eval_core` | `41405` | `10` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `14` | `34` | `2944` | `108049392` |
| `pp_top_insert` | `2790` | `9` | `4` | `12` | `0` | `3 (84)` | `0 (0)` | `4` | `122` | `0` | `387547489` |
| `pp_search_b5_k20` | `244015` | `149` | `18` | `10` | `8` | `3 (84)` | `0 (0)` | `0` | `418` | `0` | `1328058466` |
| `preprocess_select_path_and_witness` | `0` | `9` | `0` | `0` | `0` | `0 (0)` | `0 (0)` | `0` | `18` | `0` | `57179651` |

**Table 5.4.1c -- Exact Loop-Expanded `DC-4` Total (`sum = 5684708029079382906313` g; zero placeholder constants)**
| Step / Function | Program-Enforced Bound | Count | Per-Step (`g`) | Subtotal (`g`) |
|---|---|---:|---:|---:|
| `pp_search_dk` | PP_CAP_DK=32 iters | `32` | `10550` | `337600` |
| `pp_search_core` | 8 early-exit * 32 inner bits (<=PP_CAP_CORE_SCAN=1680) | `8` | `176291` | `1410328` |
| `pp_derive_d16_d12_w17` | PP_CAP_W17=8 * (_xG+_xk+_xQ+_x5+_xg) | `8` | `60323910784` | `482591286272` |
| `pp_search_d15_d11_w16_d15` | 16 d15 passes + pp_f_init_inv_s0 + d10_u dedup | `1` | `689835838549` | `689835838549` |
| `pp_search_d15_d11_w16_d11` | PP_CAP_D11=512 * (_xg+_xG+5*_xk+24*(_09+_08)) | `1` | `40164950058873997824` | `40164950058873997824` |
| `pp_search_d15_d11_w16_m2` | bad_v/q_xor/PP_CAP_D15=8 pass-2 + _yU loops | `1` | `4638685810077` | `4638685810077` |
| `pp_fam0_lo_coset` | PP_CAP_FAM0_MASK=256^2 + 256*255/2 sort + _19 + 32^2 ts | `1` | `1115490382601` | `1115490382601` |
| `pp_fam0_x14_x13_xc` | 32*496*(1024*8*_xc+_1B+512*(s0_inv+64*ts+1024*16*_xc)) | `1` | `5321230749529471948160` | `5321230749529471948160` |
| `pp_fam0_d13_cube_fb32` | _Z6/_Za/_Zb + _1Z + 65,536 pp_zu_t stk[64] DFS + c_ok | `1` | `257027872695499683` | `257027872695499683` |
| `pp_eval_core_self` | PP_CAP_K20_EVAL_TOT=4,000,000 (excl pp_cnt_both) | `4000000` | `19688961184` | `78755844736000000` |
| `pp_cnt_both` | 4,000,000 * 8 * 64 = 2,048,000,000 (full loop+ST10) | `2048000000` | `157703311711` | `322976382384128000000` |
| `pp_search_b5_k20_full` | 128 SA + 128 rec+pp_top_insert(551w) + 66 sol_t sort + 4*(grad+cs[192]+greedy+pop) + reject _0H | `1` | `156462815204718` | `156462815204718` |
| `pp_wrapper` | preprocess_select_path_and_witness + v26_load_wvecs(empty) + 10 CALL_RET | `1` | `57190501` | `57190501` |

#### 5.4.2 Finding #3: `p1_sort_cores_batcher_bool` (`phase1_sort_cores()` + `batcher_sort_4096_c25()`, pure = `151328454` g)
> Exact trip counts: `p = 12`, `k = 78`, `b = 8,178`, `j = 40,974`, `i = 139,263` CEs (`xor_cas_mrg_k25 = 24 (x) + 37 (13b borrow) + 4 (sw) + 24 (m) + 50 (25b out) = 139 g/CE`, `-12 g/CE` vs `v32` `151`). Addressed memory (`ab=12, w=32`): `R = 4,096 + 2*139,263 = 282,622`, `W = 8,192 + 2*139,263 = 286,718` billed in `p1_sort_mem_{r,w}32_ab12` + `p1_sort_mem_dc13_bool` (`410121408` g).
| Item | Description | Count | Cap (`g`) | Subtotal (`g`) |
|---|---|---:|---:|---:|
| `phase1_sort_cores_loop` | 4096 iters: ucmp32+and32+2*sel32+add32+ucmp32 | `4096` | `628` | `2572288` |
| `phase1_sort_cores_exit_ucmp` | 1 final ucmp32 | `1` | `125` | `125` |
| `c25_p_loop_ucmp` | 12 body + 1 exit ucmp32 | `13` | `125` | `1625` |
| `c25_k_loop_ctrl` | 78 body: eq32 + sel32 + ucmp32 | `78` | `284` | `22152` |
| `c25_k_loop_exit` | 12 exit ucmp32 | `12` | `125` | `1500` |
| `c25_b_loop_ctrl` | 8178 body: add32 + ucmp32 | `8178` | `279` | `2281662` |
| `c25_b_loop_exit` | 78 exit ucmp32 | `78` | `125` | `9750` |
| `c25_j_loop_ctrl` | 40974 body: 2*add32 + ucmp32 | `40974` | `433` | `17741742` |
| `c25_j_loop_exit` | 8178 exit ucmp32 | `8178` | `125` | `1022250` |
| `c25_i_loop_ctrl` | 139263 body: add32 + ucmp32 | `139263` | `279` | `38854377` |
| `c25_i_loop_exit` | 40974 exit ucmp32 | `40974` | `125` | `5121750` |
| `c25_ce_body_xor_cas` | 139263 xor_cas_mrg_k25 (L8 x=a^b borrow: 24+37+4+24+50=139) | `139263` | `139` | `19357557` |
| `c25_ce_addr_arith` | 139263 * 3 add32 (b+j+i, +k) | `139263` | `462` | `64339506` |
| `c25_call_ret_2x` | phase1_sort_cores + batcher_sort_4096_c25 | `2` | `1085` | `2170` |

#### 5.4.3 Finding #4: `top_level_call_ctrl_bool` (`r41_v28_attack()`, total = `6574` g)
| Item | Description | Count | Cap (`g`) | Subtotal (`g`) |
|---|---|---:|---:|---:|
| `call_ret_4x` | r41_v28_attack + preprocess + _2c + phase2_online_r41 | `4` | `1085` | `4340` |
| `call_ret_2c_sort` | phase1_sort_cores frame inside _2c (1x CALL_RET) | `1` | `1085` | `1085` |
| `init_zero_scalars` | 6 zero-init scalar resets (sel32 margin each) | `6` | `96` | `576` |
| `abort_eq32_checks` | if(!preprocess), if(!_2c), if(_yf==0u) | `3` | `63` | `189` |
| `fsm_mux_select` | 3 phase transitions + 1 return mux (sel32) | `4` | `96` | `384` |

#### 5.4.4 Finding #5: `p2_ctrl_fixed_bool` (`phase2_online_r41()` one-time setup, total = `11077` g)
> Per-macro ops (`while` check, `ml++`, `ml==2^40`, `rng`, `init_b0`, inner `do..while`) are billed per macro inside `P2_PURE_M`; outer `mh <= 2^40 + 1` increments (`345246651121978` g) are billed in `p2_mac_loop_fixed_int64`.
| Item | Description | Count | Cap (`g`) | Subtotal (`g`) |
|---|---|---:|---:|---:|
| `k_stop_eq32_19` | 19 checks k_stop == 22u..40u | `19` | `63` | `1197` |
| `rhi_rlo_sel64_38` | 19 pairs (rhi, rlo) sel64 muxes | `38` | `192` | `7296` |
| `scalar_init_4x_sel64` | rhi, rlo, mh, ml zero-init margin | `4` | `192` | `768` |
| `fail_closed_ret_sel32` | else { return 0u; } mux | `1` | `96` | `96` |
| `final_while_exit_chk` | 2*ucmp64 + eq64 + and1 + or1 | `1` | `635` | `635` |
| `phase2_entry_call_ret` | phase2_online_r41 entry/exit frame | `1` | `1085` | `1085` |

#### 5.4.5 One-Time Non-Dup Core-Insert Memory (`total = 3459612770304` g incl DC-13)
- Hoisting `g_p1_dup_win >= 16u || _yf >= 4096u` and `pay_pack_52b()` before the `g_c_A40` loop in `_1X()` guarantees non-dup reads `<= 4096*4095/2 = 8386560` (`ab=12, w=32`), writes `<= 4096`, and `pay_wr_w256` `<= 12288` R + `12288` W (`ab=13, w=256`) one-time across the entire attack (dup scans `<= 16*4096/win` remain per-window in `p1_mem_a40_dup_r32_ab12`).

#### 5.4.6 Exhaustive Phase-1 & Phase-2 Data-Dependent Lookup Audit & Full Itemized Body Decompositions (Findings #3 & #4)
> **Exhaustive Preprocessed Scan (`clang -std=c99 -ffreestanding -E -P`):** Across ALL `207` non-`pp_*` functions in `r41_v39.c`, exactly **`45`** functions contain any `[` array subscript (the `26` `AS_GBL` `u128` counters in `g_gbl` are named struct fields with zero arrays or subscripts) (and `0` contain nested brackets `[...[`). Every single subscript across all `45` functions falls into one of three disjoint, completely accounted classes:
> 1. **Addressed-memory ledger rows** (already billed in `addressed_memory_caps` + `DC-13`): `g_c_A40` (`p1_ins_a40_*`, `p1_mem_a40_dup_r32_ab12`, `p1_sort_mem_r32_ab12`, `p2_fp_a40_r32_ab12`), Phase-1 `g_c_orig`/`g_c_sorted` writes and `batcher_sort_4096_c25` R/W (`p1_sort_mem_{r,w}32_ab12`; Phase-2 reads of `g_c_orig` in `r9k_recover_c_2slot` and `g_c_sorted` in `CPY8` are oblivious fixed-wire Class 2, Section 5.4.7), `g_c_pay` (`p1_ins_pay_*`, `p2_match_pay_r256_ab13`), `_Zt`/`_Zu` (`p1_mem_zt_zu_*`), `g_shared_8k.y9` (`p1_mem_y9_*`), `g_ext_reach`/`g_ext_valid` (`p1_mem_2u_2v_*`), `g_ext_stk_su` (`p1_mem_2r_*`), `_Ya`/`_ZA`/`out_buf` (`p1_mem_ya_za_*`), `g_b0_w` (`p2_match_b0_w32_ab4`, `p2_match_blk_r32_ab4`), `cv1.w`/`hl.w`/`hr.w` (`p2_match_cv_rw32_ab3`), `ml.w`/`mr.w`/`pad.w` (`p2_match_f5_m1_w32_ab4`, `p2_match_blk_r32_ab4`), `g_r41_out_m0`/`g_r41_out_m1` (`p2_match_f5_out_w8_ab7`).
> 2. **Compile-time constant / oblivious fixed-wire subscripts** (`0` runtime address decoders, `0` mux trees, `0` `addressed_memory_caps` rows; fixed-wire wiring per `ADDRESSED_MEMORY.md:L27-L30`): `SHA256_K41` (all `13` callers incl. unrolled `rk=5..15` in `phase2_verify_match`, `SHA256_K41[22]` in `v10_hoist_sub3_init0`, `SHA256_K41[19]` in `v10_hoist_sub3_fill`), `SHA256_IV` (`4` callers), `g_pre_w0x_tbl` (`p1_w15_s19`/`p1_w15_s23`/`p1_emit_eq14_leaf`, constant `[1]`,`[2]`,`[4]`), `g_rk_w` (`r9k_blk64` and `r9k_recover_{c,d}_2slot`, literal `0..63`), `gv[b]` (`p1_check_w14_f13`, fixed `b=0..3`), `g_p1_nf13[0]/[1]`, `_Y4`/`_Y5`/`_Y6` (constant `[0]`,`[4]`), `g_rnd` (`0..7`, `phase2_online_r41` uses only `0..4`), `g_rep_s5`/`g_rep_wl`/`wl` (fixed `0..8`), `b0`/`out_w`/`pw`/`d`/`q`/`wl9`/`dst`/`fm`/`out`/`x`/`y`/`m`/`v`/`a.w`/`b.w`/`c.w` (fixed-trip unrolled copies), and **all Phase-2 oblivious fixed-wire arrays** `g_d_orig`, `g_d_buf`, `g_shared_8k.mrg` (`g_mrg_buf`), plus Phase-2 reads of `g_c_orig` (`r9k_recover_c_2slot`) and `g_c_sorted` (`CPY8`) -- formally proved zero-data-taint in **Section 5.4.7** (zero addressed-memory cost is folded into `p2_*`; `p2_batcher_sort_bool`, `p2_batcher_mrg_bool`, `p2_bi_oe_bool`, `p2_adj_peel4_bool`, and `p2_key23_recover_bool` bill strictly the Boolean comparator, narrow-loop-counter, copy/pack, peel, and recovery gates; data-gated `r9k_hit_chk -> phase2_verify_match` accesses to `g_c_A40[core_idx]` and `g_c_pay[core_idx]` are billed separately in `p2_fp_a40_r32_ab12` and `p2_match_pay_r256_ab13`).
> 3. **ALL 4 runtime data-dependent pure-gate lookups (explicitly exhibited as complete `select(32) = 96 g` binary mux trees per `hashsmash-operation-gate-caps-v7.json`, `integer_caps_by_width[32].select = 96`):**
>    - **`r41_w16_by_id(id)` -> `_Yh[id & 7u]`**: 7-node 8:1 32-bit mux tree = **`7 * 96 = 672 g`** (equals `read(ab=3, w=32)` identically). Sole caller: `verify_phase1_core_r41` (billed in `p1_1x_verify` Table 5.4.6a AND `p2_replay_outer_bool` Table 5.4.6b!).
>    - **`r41_dw11_by_id(id)` -> `_Yg[id & 3u]`**: 3-node 4:1 32-bit mux tree = **`3 * 96 = 288 g`** (equals `read(ab=2, w=32)` identically). All 4 callers: `extract_lsbeq_fiber` (`p1_y5_dfs_iters` `+288 g/iter`), `phase1_close_f13_survivor` (`p1_f13_close_12`), `p1_setup_replay_outer` & `phase2_verify_match` (`p2_replay_outer_bool` Table 5.4.6b!).
>    - **`r41_dw15_by_id(id)` -> `g_pre_dw15_tbl[id & 1]`**: 2:1 32-bit mux = **`1 * 96 = 96 g`** (equals `read(ab=1, w=32)` identically). All 4 callers: `verify_phase1_core_r41` (Table 5.4.6a + 5.4.6b), `phase1_close_f13_survivor` (`p1_f13_close_12`), `p1_setup_replay_outer` & `phase2_verify_match` (Table 5.4.6b!).
>    - **`p1_unpack_outer_kz` -> `kz[src >> 5]` (`0 <= src < 122`)**: up to `122` 4:1 32-bit muxes (`122 * 288 = 35,136 g`) + full `ICAP[32]` loop/shift ops = **`200,997 g/call`**. Both callers: `phase1_run_window` (`p1_oi_outer`, `16,777,216/win`) and `p1_setup_replay_outer` (`p2_replay_outer_bool`, Table 5.4.6b!).
>
> *(Note: `alg_fam0_off_hi`, `alg_fam0_d14`, `alg_fam0_dw5`, `alg_dw13_k`, `alg_f13_base_k`, `alg_f14_uvv`, `alg_dw12`, and `alg_w17` perform zero array subscripts; `alg_w17` uses `mux4_u32` = `3 * 96 = 288 g` plus branch `select(32) = 96 g`. All `p1_process_eq14_hit` / `extract_f14_b1_7s` / `p1_check_w14_f13` lookups are strictly constant-indexed.)*

**Table 5.4.6a -- Full Itemized Decomposition of `p1_1x_verify` (`phase1_insert_core` + `verify_phase1_core_r41` + `pay_pack_52b` + `pay_wr_w256` pure ops + `2*CALL_RET` = `138437` g/call; replaces `v30` lump `42,797`)**
> *(Convention: in Table 5.4.6a, `N*op(X)` gives `X` as the sub-total for all `N` ops, except `26 * sha256_round(1462 = 7*154 + 64 + 64 + 96 + 160)` which shows the per-round unit cost. In this 2-input Boolean pure-gate model, `s0 = s1 = S0 = S1 = 64 g`, `CH = 96 g`, and `MAJ = 160 g`, distinct from the 64-bit `DC-4` `inline_helpers_g64` doubles `s0/s1/S0/S1 = 128 g` and `MAJ = 320 g` used in Section 5.4.1.)*
| Sub-Component | Exact Itemized `ICAP[32]` / Mux Breakdown | Gates (`g/call`) |
|---|---|---:|
| `phase1_insert_core` (own, excl. dup loop) | `3*ucmp32(375) + 2*sub32(308) + 2*add32(308) + and32(32) + or32(32) + lor(32) + 4*sel32(384)` | `1471` |
| `verify_phase1_core_r41`: `hdr` + `alg_dw12` + `alg_w17` | `2*and32(64)` + `alg_dw12(846)` + `alg_w17(416 + mux4_u32[288] + sel32[96] = 800)` | `1710` |
| `verify_phase1_core_r41`: rounds `5..17` (L+R) | `2*add32(308)` + `26 * sha256_round(1462 = 7*154 + 64 + 64 + 96 + 160)` | `38320` |
| `verify_phase1_core_r41`: `bad` check + `a4`/`cv1_0` | `22*xor32 + 8*and32 + 27*or32 + 4*add32 + 5*sub32 + ne32(3273)` + `2*S0(128) + 2*MAJ(320)` | `3721` |
| `verify_phase1_core_r41`: `ML/MR[0..15]` + `_Yh`/`_2i` muxes | `2*and32 + 6*sub32(988)` + **`r41_w16_by_id(_Yh[id&7u])` = `7*sel32(672)`** + **`r41_dw15_by_id(_2i[id&1])` = `1*sel32(96)`** | `1756` |
| `verify_phase1_core_r41`: `ML/MR[16..27]` schedule | `72*add32(11088)` + `26*s0(1664)` + `26*s1(1664)` | `14416` |
| `verify_phase1_core_r41`: `sbad` + `f13_ok` + `alg_*` | `own(6246)` + `cur_dw13_k(800)` + `alg_fam0_d14(846)` + `5*ds0_add(2180)` + `2*sel32(192)` | `10264` |
| `pay_pack_52b` | `own(383)` + `w14_pack_17(704)` + `w14_unpack_17(1984)` + `sel32(96)` | `3167` |
| `pay_wr_w256` (pure shift/mux ops, excl. `g_c_pay` mem) | `mul32(5798)` + copy/init/barrel-shifts `s1/s2/s4`/merge/guards (`55644`) | `61442` |
| `2 * CALL_RET` | `phase1_insert_core` (`LN`) + `verify_phase1_core_r41` (`LN`) | `2170` |
| **Total `p1_1x_verify`** | **(`<= 32,768` calls/win; dup loop in `p1_1x_dup_loop`; non-dup mem in `p1_ins_*`)** | **`138437`** |

**Table 5.4.6b -- Itemized Sibling Lookup Callers (`p1_f13_close_12`, `p1_y5_dfs_iters`, `p1_oi_outer`, `p2_replay_outer_bool`)**
| Ledger Sub-Item | Exact Itemized Breakdown (All Data-Dependent Lookups Included) | Old (`v30`) | New (`v31`) |
|---|---|---:|---:|
| `p1_f13_close_12` (`<=5,120/win`) | `phase1_close_f13_survivor(37455; incl. _Yg=288, _2i=96, alg_*)` + `p1_push_f13_surv(9056)` + `32*_yG(8928)` + `CALL_RET(1085)` | `43382` | `56524` |
| `p1_y5_dfs_iters` (`<=6,000,000/win`) | `v30` body (`14175`) + `r41_dw11_by_id(_Yg[id&3u])` 4:1 mux (`288`) | `14175` | `14463` |
| `p1_oi_outer` (`16,777,216/win`) | `v30` body excl. `p1_unpack_outer_kz` (`23472`) + full `p1_unpack_outer_kz`: `122*(288 mux + 1051 ops) + 128*280 cond + 1799 outer` (`200997`) | `24679` | `224469` |
| `p2_replay_outer_bool` (`<=7,011/mac`) | `pay_rd_w256` pure (`40267`) + `pay_unpack_52b` (`2208`) + `p1_unpack_outer_kz` (`200997`) + `p1_setup_replay_outer` (`49418`; incl. `_Yg=288,_2i=96`) + `verify_phase1_core_r41` (`70187`; incl. `_Yh=672,_2i=96`) + `phase2_verify_match` (`66153`; incl. `_Yg=288,_2i=96`) + `10*2*sha256_round` (`29240`) + `bcmp_lt_match_mac` (`18112`) + `bcmp_lt_f5_mac` (`15452`) + `3*CALL_RET` (`3255`) + `20*sel32` (`1920`) | `34328` | `497209` |


#### 5.4.7 Formal Oblivious Fixed-Wire Lowering Proof for Phase-2 Arrays (`ADDRESSED_MEMORY.md:L27-L30`)
> Every Phase-2 access to `g_d_orig`, `g_d_buf`, `g_shared_8k.mrg` (`g_mrg_buf`), `g_rk_w`, and every Phase-2 read of `g_c_sorted` (`CPY8`) and `g_c_orig` (`r9k_recover_c_2slot`) is 100% data-independent fixed-wire scheduling (`0` data taint, `0` decoders/muxes, `0` `addressed_memory_caps` rows). Unfolding fixed-trip loops replaces every subscript with a literal wire; all narrow-bit loop-counter gates remain conservatively billed inside `p2_*`.
- **Verified Counts per Macro Batch (`807,936` records/run):** `Q_STEP` `4,096 W g_d_orig + 4,096 W g_d_buf`; `batcher_sort_4096_d23` `138,495` CAS (`15,360` `green16` + `123,135` outer = `276,990 R + 276,990 W g_d_buf`); `CPY8` `4,096 R g_c_sorted + 4,096 W g_mrg_buf[0..4095]`; `PCK8` `4,096 R g_d_buf + 4,096 W g_mrg_buf[4096..8191]`; `batcher_merge_4096_4096_k25` `49,153` CAS (`4,096 st0 + 45,057 main = 98,306 R + 98,306 W g_mrg_buf`); `PEEL_1` `8,192 R g_mrg_buf[0..8191]`; `r9k_recover_{c,d}_2slot` `4,096 R g_{c,d}_orig + 4,096 W + 4,096 R g_rk_w[0..63]` each (`0` loops, literal indices).
- **Control & Addressed-Memory Boundary:** `PEEL_1` `if (hit)` only triggers `r9k_hit_chk` (early exit reduces reads `< 8,192`; `r9k_hit_chk` capped at `bcmp_lt_fp_mac = 2,204,867/mac` and billed separately). Data-dependent `g_c_A40[core_idx]` and `pay_rd_w256(core_idx, pw)` remain billed in `p2_fp_a40_r32_ab12` and `p2_match_pay_r256_ab13` (+ `DC-13`). Phase-1 `batcher_sort_4096_c25` remains billed in `p1_sort_mem_{r,w}32_ab12`. `phase2_online_r41` accesses only `g_rnd[0..4]`. All `16` Phase-2 helpers contain `0` non-constant subscripts under `clang -E -P` (only `SHA256_K41[22]`, `SHA256_K41[19]`).
- **3-Mode C Trace SHA-256 Equality (`meta/v33_oblivious_trace.json`, extracted verbatim from `r41_v33.c` `9ff1803e...`, `clang -std=c99 -O0`; `r41_v34.c` `01f09c41...` removes 9 blank lines and marks `r9k_hit_chk` `AI` with zero array/control/call-graph change; Phase-2 array access order unchanged in `r41_v39.c` (only `AS_GBL`/DP constants moved vs `r41_v36.c`; artifact not re-executed for `v37`)):**
  - `mode=0` (`all_zeros`, `hit_triggers = 1`): `807936` records, SHA-256 = **`3f54bafd32b4e3542d44463e6ab86a8c57f7ce44dcb7838decaac98cdad3fb10`**.
  - `mode=1` (`random_splitmix64_distinct`, `hit_triggers = 1298`): `807936` records, SHA-256 = **`3f54bafd32b4e3542d44463e6ab86a8c57f7ce44dcb7838decaac98cdad3fb10`**.
  - `mode=2` (`random_collision_rich`, `hit_triggers = 1998`): `807936` records, SHA-256 = **`3f54bafd32b4e3542d44463e6ab86a8c57f7ce44dcb7838decaac98cdad3fb10`**.


## 6. Exact Table DC-13 Reference & P1 Non-Overlapping Partition
Every `mem_*` row in Phase-1 pays its full `collision-gates-v3` `addressed_memory_caps` cost in `p1_mem_*` plus its additive `DC-13` lane-select/merge/flatten surcharge in `p1_dc13_surcharge_bool`.
- `mem_read_w256_ab13`: additive `DC-13` surcharge = `23808` g/op.
- `mem_read_w32_ab1`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w32_ab12`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w32_ab13`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w32_ab2`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w32_ab3`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w32_ab4`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w32_ab5`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w32_ab6`: additive `DC-13` surcharge = `672` g/op.
- `mem_read_w64_ab6`: additive `DC-13` surcharge = `576` g/op.
- `mem_read_w8_ab6`: additive `DC-13` surcharge = `744` g/op.
- `mem_write_w256_ab13`: additive `DC-13` surcharge = `24576` g/op.
- `mem_write_w32_ab12`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w32_ab13`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w32_ab3`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w32_ab4`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w32_ab6`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w64_ab6`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w8_ab6`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w8_ab7`: additive `DC-13` surcharge = `768` g/op.
- `mem_write_w32_ab8`: additive `DC-13` surcharge = `768` g/op (`v28` legacy entry; in `v29`, `DC-4` instead uses the full unaligned `collision-gates-v3` `store(ab_256=10, w=8/16/32/64) = 3,176,587` g lowering directly, so zero `DC-13` approximation is used in `DC-4`).

## 7. Narrow-Bit Batcher/PEEL Loop Census, Disjoint-Bit OR Proof & `g_shared_8k` Disjointness
- `batcher_sort_4096_d23`: `138,495` CEs (`138,495 * 128 = 17,727,360` g; L8 `xor_cas_sort_k23`: `22 (x) + 34 (12b borrow) + 4 (sw) + 22 (m) + 23 + 23 = 128` g exact), `256` `AI` `green16` calls (`0` `CALL_RET`), outer `CALL_RET = 1,085` g, `OR32 = 0` g (disjoint `+`), narrow loops = `777,661` g -> **`18506106` g/batch** (`20,307,311 - 1,523,445 - 277,760`).
- `batcher_merge_4096_4096_k25`: `49,153` CEs (`4,096*134 + 45,057*139 = 6,811,787` g; L8 `st0 = 24+37+1+72 = 134`, `mrg = 24+37+4+74 = 139`), outer `CALL_RET = 1,085` g, `OR32 = 0` g, narrow loops = `232,739` g -> **`7045611` g/batch** (`7,635,447 - 589,836`).
- `CPY8 + PCK8`: **`20,736` g/batch**. `PEEL_4`: **`1,859,584` g/batch** (`1,843,328` exact incl. `+128` exit, `+16,256` net margin). `g_shared_8k` (`32,768 B`): `_Y9` (P1) and `g_mrg_buf` (P2) disjoint.


## 8. Verbatim Python Verification Summary & Honest Limitations
- All 6 `experiments/*.py` scripts + `manifest.json` fit inside `65474 / 65,536 B` (`+62 B` spare), deterministic `PYTHONHASHSEED=0==1`, `0 B` stderr, `<= 16` obs/trial: `verify_r41_stats_bounds.py` (`r41-v38-stats-bounds`, `13` obs) verifies RFC 8439 ChaCha20 KAT + live regen, `cap_ub = 3.35000e-06 <= dd = 3.2e-4`, union `cap_ub + d_H6 (6.25e-4) + d_H3_32 (8e-6) = 6.36350e-04 <= 2*dd = 6.4e-4`, and exact `B = 1` forward `v38` `AS-KBW` (`K_STEPS = 40`, `K_MIN = 22`, `dW = 1440961527808000000000`, `THR[22..39] = 3949..3195`, `f14_lcb = 1531.2212`, `P2_REM_MAC[k] <= (162560153666e27 - k*G_P1_STEP) // 182798164289532` for every `k in [22..40]`; `p_4k2d_as = 0.390106` floored & rounded `> 0.3901`, monotone 6/6, `ep1_as = 0.8858`, `pz_min = 0.331053`).
- Honest limitations: `cal_seed`/`ho_seed` are participant-produced OS-seeded cohorts (`524,288` cal + `524,288` disjoint ho oi; `pp_search_b5_k20()` verified bit-for-bit on all 21 words / 672 bits in deterministic replay, `LIFT = 1.0`; `B_oi = max(2.0*max_obs, mu+15*sd)` empirical over `524,288` oi; `f14_cap_hit = 23,495/23,496` `4.48%` baked into measured `F14_R`); `H3` uses exact Chan pooling of two disjoint pre-committed participant-produced OS-seeded cohorts (`cal32f_ho.log` `32,768/cell` + `cal32f_ho_4x.log` `131,072/cell` = `163,840/cell`, `5,242,880` draws; organizer runs with `holdout_nonce = null`, bounded 1b/8b masked events only, `0` full 41R collisions end-to-end; standalone `4x` sensitivity gives `111.012516 (v38 parent value, not recomputed) b`); `0.39` is conditional on `7/7` heuristics `H1..H5`, `H10`, and `H_PANJER_AGGREGATION` (`M_sel = 2^24` folded into `H3`; `d_H6 = 6.25e-4` for `AS_GBL`; `pz_min = 0.331053`). `live_zp`/`live_zov` are trial-seed-dependent. Phase-2 oblivious fixed-wire lowering verified in `meta/v33_oblivious_trace.json` (SHA-256 `3f54bafd32b4e3542d44463e6ab86a8c57f7ce44dcb7838decaac98cdad3fb10`). All `cal`/`ho`/`H3`/`H5` cohorts are offline empirical heuristic-validation logs supporting disclosed assumptions (not instance-specific advice construction; `adv = 0`, `M_sel = 2^24` is a conservative analytical Bonferroni factor with no adaptive search executed).



## 9. Verbatim Freestanding C99 Source (`r41_v40.c`, SHA-256 `96c33e6baa9f4128983392d361b006238ffa117e4cff2cb7e682c64ae2f3f536`)
```c
#define _2g _Static_assert
#define _2h g_pre_w0x_tbl
#define _2i g_pre_dw15_tbl
#define _2j g_p1_nf13
#define _2l set_r14_bits_6_31
#define _2m bw_stream_t
#define _2n u4_ctx_t
#define _2o g_s12_k1_1s_live
#define _2p store_u32_be
#define _2q chosen_fx
#define _2r g_ext_stk_su
#define _2s _pk_init
#define _2t e16_0_k19_base
#define _2u g_ext_reach
#define _2v g_ext_valid
#define _2w ctz64_const
#ifndef R41_D10_4X
#define R41_D10_4X 1
#endif
#ifndef R41_FAM0_4X
#define R41_FAM0_4X 1
#endif
#ifndef R41_USE_D11_OPT
#define R41_USE_D11_OPT 1
#endif
#ifndef R41_D12_4X
#define R41_D12_4X 1
#endif
#ifndef R41_USE_B21_16_PLUG
#define R41_USE_B21_16_PLUG 0
#endif
#include <stdint.h>
#include <stddef.h>
#define _B(x,k) (b1)((x>>_U(k))&1u)
#define _U2(x) x##u
#define _U(x) _U2(x)
#define _LB(F,E,B) _Z0.F##B=(b1)((E>>B##u)&1u)
#define _L6H(F,E,D,S) _Z0.F##D=(b1)((E>>S##u)&1u)
#define _LB6(F,E) _L6H(F,E,26,0);_L6H(F,E,27,1);_L6H(F,E,28,2);_L6H(F,E,29,3);_L6H(F,E,30,4);_L6H(F,E,31,5);
#define _LB20(F,E) _LB(F,E,6);_LB(F,E,7);_LB(F,E,8);_LB(F,E,9);_LB(F,E,10);_LB(F,E,11);_LB(F,E,12);_LB(F,E,13);_LB(F,E,14);_LB(F,E,15);_LB(F,E,16);_LB(F,E,17);_LB(F,E,18);_LB(F,E,19);_LB(F,E,20);_LB(F,E,21);_LB(F,E,22);_LB(F,E,23);_LB(F,E,24);_LB(F,E,25);
#define _LB26(F,E) _LB20(F,E) _LB(F,E,26);_LB(F,E,27);_LB(F,E,28);_LB(F,E,29);_LB(F,E,30);_LB(F,E,31);
#define _P26(F) &_Z0.F##6,&_Z0.F##7,&_Z0.F##8,&_Z0.F##9,&_Z0.F##10,&_Z0.F##11,&_Z0.F##12,&_Z0.F##13,&_Z0.F##14,&_Z0.F##15,&_Z0.F##16,&_Z0.F##17,&_Z0.F##18,&_Z0.F##19,&_Z0.F##20,&_Z0.F##21,&_Z0.F##22,&_Z0.F##23,&_Z0.F##24,&_Z0.F##25,&_Z0.F##26,&_Z0.F##27,&_Z0.F##28,&_Z0.F##29,&_Z0.F##30,&_Z0.F##31
#define _K26(F,b) ((u32)_Z0.F##b<<b##u)
#define _PK26(F) _K26(F,6)|_K26(F,7)|_K26(F,8)|_K26(F,9)|_K26(F,10)|_K26(F,11)|_K26(F,12)|_K26(F,13)|_K26(F,14)|_K26(F,15)|_K26(F,16)|_K26(F,17)|_K26(F,18)|_K26(F,19)|_K26(F,20)|_K26(F,21)|_K26(F,22)|_K26(F,23)|_K26(F,24)|_K26(F,25)|_K26(F,26)|_K26(F,27)|_K26(F,28)|_K26(F,29)|_K26(F,30)|_K26(F,31)
#define _Y26D b1*y6,b1*y7,b1*y8,b1*y9,b1*y10,b1*y11,b1*y12,b1*y13,b1*y14,b1*y15,b1*y16,b1*y17,b1*y18,b1*y19,b1*y20,b1*y21,b1*y22,b1*y23,b1*y24,b1*y25,b1*y26,b1*y27,b1*y28,b1*y29,b1*y30,b1*y31
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef _Bool b1;
#define _L5(F,E) _Z0.F##26=(b1)((E>>0u)&1u);_Z0.F##27=(b1)((E>>1u)&1u);_Z0.F##28=(b1)((E>>2u)&1u);_Z0.F##29=(b1)((E>>3u)&1u);_Z0.F##30=(b1)((E>>4u)&1u)
#define _D6(p) b1 p##6,p##7,p##8,p##9,p##10,p##11,p##12,p##13,p##14,p##15,p##16,p##17,p##18,p##19,p##20,p##21,p##22,p##23,p##24,p##25,p##26,p##27,p##28,p##29,p##30,p##31
#define _F(i,n) for(u32 i=0;i<(n);i++)
#define U u32
#define Y return
#define V uint32_t
#define _a0 SHA256_K41
#define _a1 static
#define _a2 continue
#define _a3 0xFFFFu
#define _a4 void
#define _a5 P1_FIBER_MASK
#define _a6 R41_V10_RND_K
#define _a7 const
#define _a8 typedef
#define _a9 0x1FFFFFFFu
#define _bC bit_mask_u64_const
#define _bD struct
#define _bE R41_P2_IS_REAL
#define _bF 0xFFFFFFFFu
#define _bG(b) _Q1(a17_0,b)
#define _bH(b) _Q1(e17_0,b)
#define _bI(b) _Q1(bS1,b)
#define _bJ(b) _Q1(bCH,b)
#define _bK(b) _Q1(bMJ,b)
#define _bL(b) _Q1(bS0,b)
#define _bM(b) _Q1(a16_0,b)
#define _bN(b) _Q1(e16_0,b)
#define _bO(b) _Q1(k19_0,b)
#define _bP if(!(p0_ok|p1_ok|p2_ok|p3_ok|p4_ok|p5_ok|p6_ok|p7_ok))break;
#define _bQ if(!(p0_ok|p1_ok|p2_ok|p3_ok))break;
#define _bR U ns=((se1>>1)<<3)|((se2>>1)<<2)|(rmb?(((su>>1)-2u)&3u):2u);
#define _bS U u4_bits=((uw&1)<<26)|(((uw>>1)&1)<<27)|(((uw>>2)&1)<<28)|(((uw>>3)&1)<<29)|(((uw>>4)&1)<<31);
#define _bT U e1_ce=(e1_ce_w&1)?_a3:0u,D0=(~((e1_cb_w&1)?_a3:(e1_ce&(be1_?0x3333u:0xCCCCu))))&_a3;
#define _bU U a2_mx=(a2_mx_w&1)?_a3:0u,C0=(~((a2_mb_w&1)?_a3:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&_a3;
#define _bV rhs_w=rl32(rhs_w,1u);
#define _bW ce2_w=rl32(ce2_w,1u);
#define _bX ce1_w=rl32(ce1_w,1u);
#define _bY U e2_ce=(e2_ce_w&1)?_a3:0u,B0=(e2_cb_w&1)?_a3:(e2_ce&(be2_?0x5555u:0xAAAAu));
#define _bZ U a1_mx=(a1_mx_w&1)?_a3:0u,A0=(a1_mb_w&1)?_a3:(a1_mx&(ba1_?0x00FFu:0xFF00u));
#define _b4 cur=_X7(cur,ce1_w&1,ce2_w&1,rhs_w&1,msk_w&1,ec1&1,ee1&1,ec2&1,ee2&1);
#define _b5 U AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;
#define _b6 U AL8=EL12-T1_12_L,AR8=ER12-T1_12_R;
#define _b7 U ba1_=ca1_w&1,ba2_=ca2_w&1,be1_=ce1_w&1,be2_=ce2_w&1,br_=rhs_w&1;
#define _b8 U T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R;
#define _b9 o->rhs14=(RING_DW5+RING_DW13)-(CE9_Rb-CE9_Lb)+(T1_9_Rb-T1_9_Lb);
#define _ca U s0_=p1^p2,c_ab=p1&p2,k1=g1^g2^c_ab,k2=(g1&g2)|(c_ab&(g1^g2));
#define _cb U ns=(ncw<<2)|(((su>>1)-2u)&3u);
#define _cc b1 _u31=(b1)(g_fp_u27^g_fp_u10^g_cur_u4^g_cur_sg^g_cur_c9);
#define _cd U su=6u+(s&3u)+(c2b^(c2e&(se2&1)))-(c1b^(c1e&(se1&1)))-br;
#define _ce g_p2_n_nh_macro++;
#define _cf b1 el11,er11,al7,ar7,chL,chR,e10L,e10R,mL,mR,t10L,t10R;
#define _cg rhs_w=rr32(rhs_w,1u);
#define _ch ce2_w=rr32(ce2_w,1u);
#define _ci ce1_w=rr32(ce1_w,1u);
#define _cj U AL10=EL14-ctx->T1_14_L,AR10=ER14-ctx->T1_14_R;
#define _ck b1 chL=(b1)(p->chL^mchL),chR=(b1)(p->chR^mchR);
#define _cl w1_push_fast_nosm(out1,ov1,np,&h11,&h12,&oc1);
#define _cm w1_push_fast_nosm(out0,ov0,np,&h01,&h02,&oc0);
#define _co U CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-_a0[9];
#define _cq U CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-_a0[9];
#define _cr U CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,ER5)-_a0[8];
#define _cs U CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,EL5)-_a0[8];
#define _ct e2_ce_w=rl32(e2_ce_w,1u);
#define _cu e2_cb_w=rl32(e2_cb_w,1u);
#define _cv e1_ce_w=rl32(e1_ce_w,1u);
#define _cw e1_cb_w=rl32(e1_cb_w,1u);
#define _cx a2_mx_w=rl32(a2_mx_w,1u);
#define _cy a2_mb_w=rl32(a2_mb_w,1u);
#define _cz a1_mx_w=rl32(a1_mx_w,1u);
#define _cA a1_mb_w=rl32(a1_mb_w,1u);
#define _cB _qbx _qca _qa7 _qck _aO _qco _qbi U B2=AB&AX;
#define _cC _be _bf _bg _bh _bi _bj _bk _bl _bm p->mL=mL;
#define _cD U CE3_R=T1_7_R-S1(ER6)-CH(ER6,ER5,E4)-_a0[7];
#define _cE U CE3_L=T1_7_L-S1(EL6)-CH(EL6,EL5,E4)-_a0[7];
#define _cF _qbs _qbc _aM _qb2 _aN _qcl _qa9 U yq=yj&yn;
#define _cG U E2=T1_6_L-S1(EL5)-CH(EL5,E4,E3)-_a0[6]-w6;
#define _cH nc.c1=(b1)((((b1)!ab1)&wb)|(p->er11&c.c1));
#define _cI nc.c0=(b1)((((b1)!ab0)&wb)|(p->el11&c.c0));
#define _cJ Y((m<<7)|(m>>25))^((m<<18)|(m>>14))^(m<<3);
#define _cK U E1=T1_5_L-S1(E4)-CH(E4,E3,E2)-_a0[5]-w5;
#define _cM b1 nq1,nq0;
#define _cN b1 mL=(b1)(p->mL^xmL),mR=(b1)(p->mR^xmR);
#define _cO U rhs7=(T1_6_R-T1_6_L)-(S1(ER5)-S1(EL5));
#define _cP b1 e2c=p->el12&p->el11,e2e=(b1)!p->el12;
#define _cQ b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12;
#define _cS _qb9 _qbn _qbo _qbp _qbq U wD=wA^(wB^1);
#define _cT ovf_or_sm(ovf,_bC((U)pk6_to_u8(p)),sm);
#define _cU b1 a2m=p->al8&p->al7,a2x=p->al8^p->al7;
#define _cV b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7;
#define _cW U t2=r41_v10_S0(a)+((a&b)^(a&c)^(b&c));
#define _cY msk_w=rl32(msk_w,1u);
#define _cZ ca2_w=rl32(ca2_w,1u);
#define _da ca1_w=rl32(ca1_w,1u);
#define _db U dch_u=6u+(cr_t&1)-(cl_t&1)-(k_w&1);
#define _dc U c9=(((w>>29)^(w>>10))^id0^sg^1)&1;
#define _dd _bX _bW _bV _cY ec1=rl32(ec1,1u);
#define _de _dd ee1=rl32(ee1,1u);
#define _df (a16_0&_a9)
#define _dg (e16_0&_a9)
#define _dh (k19_0&_a9)
#define _dj (g_p1_ovf_flag)
#define _dk (p0_ok|p1_ok)
#define _dl (g_cur_d11_id&7u)
#define _xa pp_gf_solve_zero
#define _xb r41_p2_mask_store
#define _xc pp_build_sheet
#define _xd sha256_round
#define _xe LO11_S1
#define _xf r41_v10_csa3
#define _xg pp_signed_from_mask
#define _xh r41_v10_s1
#define _xi g_p1_ovf_flag
#define _xj pp_popcnt32
#define _xk pp_gf_solve
#define _xl pay_store_u32
#define _xm pp_carry_ok
#define _xo r41_v10_key
#define _xp LO11_S0
#define _xq r41_v10_add3v
#define _xr PP_CAP_K20_EVAL_TOT
#define _xt g_p2_n_nh_macro
#define _xu R41_CAP_KEY_HIT
#define _xv T1_11_L
#define _xw T1_11_R
#define _xx r41_p2_fwd_cnt_capped
#define _xy g_pp_gf
#define _xz r41_v10_s0
#define _xA SHA256_IV
#define _xB r41_v10_rotr
#define _xC g_pre_m2_en
#define _xD r41_v10_hoist_t
#define _xE g_pp_lo_vals
#define _xF g_pp_top
#define _xG pp_build_joint_w_sheet
#define _xH R41_V3_K2
#define _xI RING_DW16
#define _xJ alg_fam0_off_hi
#define _xK r41_v10_S1
#define _xL best_d15
#define _xM g_rep_s5
#define _xN R41_CE_MRG_P
#define _xO r41_p2_probe_slot_p3
#define _xP R41_OUTERS_PER_BATCH
#define _xQ ds0_add
#define _xR g_pp_h_k6
#define _xS g_rep_wl
#define _xU g_p2_n_ovf_probe
#define _xV R41_CAP_NH_MACRO
#define _xW p1_push_f13_surv
#define _xX g_cur_d15_id
#define _xY alg_dw12
#define _xZ g_p1_win_hit
#define _x2 RING_W17_REF
#define _x3 R41_CHUNK_CORES
#define _x4 g_cur_id0
#define _x5 ds1_add
#define _x6 r41_v10_ch
#define _x7 R41_P2_INLINE
#define _x8 pp_sm64
#define _x9 lo_mask
#define _ya g_pre_dw15_xor
#define _yb r41_dw15_by_id
#define _yc R41_V10_K_SORT
#define _yd have_last
#define _ye g_pp_lo_cnt
#define _yf g_ncores
#define _yg R41_V10_LANE
#define _yh g_p2_hit_cnt
#define _yi R41_CAP_T0_BATCH
#define _yj V41_STEP
#define _yk f14_stream_ctx_t
#define _yl bool_S0_top6
#define _ym bool_S1_top6
#define _yn alg_r14_k
#define _yp LO11_E1
#define _yq r41_p2_wave32_tail_inline
#define _yr CORE_M_E20
#define _ys r41_dw11_by_id
#define _yt alg_fam0_d14
#define _yu r41_v10_r17_40_from_base
#define _yv pay_load_u32
#define _yw w15_hi6_t
#define _yx g_cur_b2
#define _yy g_cur_u4
#define _yz g_cur_m1
#define _yA pk6_to_u8
#define _yB T1_10_L
#define _yC T1_10_R
#define _yD T1_13_L
#define _yE T1_13_R
#define _yF R41_V10_DRAWS_PER_OUTER
#define _yG bitwave_lsb_exists_full
#define _yH cur_dw13_k
#define _yJ r41_v10_add4v
#define _yL g_p2_hit_k
#define _yM verify_phase1_core_r41
#define _yN g_cur_c9
#define _yP out_cap
#define _yQ T1_12_L
#define _yR T1_12_R
#define _yS g_cur_d14_id
#define _yT g_cur_d11_id
#define _yU pp_hk_apm_ok
#define _yV best_dual_sc
#define _yW g_p2_n_match
#define _yX g_cur_sg
#define _yY fam0_apply_m
#define _yZ g_pre_w15_v24b
#define _y0 g_pre_er11_hi4
#define _y1 best_single_sc
#define _y2 r41_v10_S0
#define _y3 r41_v10_hoist_r4_15
#define _y4 R41_V3_K4
#define _y5 extract_lsbeq_fiber
#define _y6 RING_W16_L
#define _y7 p1_process_eq14_hit
#define _y8 w15_step_1_pk6
#define _y9 SHA256_K41
#define _1D p1_unpack_outer_kz
#define _D best_x13
#define _C g_cur_u5
#define _A g_fp_u12
#define _z g_fp_u13
#define _1C fam0_hoist_eo_base
#define _0E g_pre_w15_v10
#define _0D g_pre_w15_v12
#define _0C g_pre_w15_v13
#define _0B g_p2_nc_exact
#define _0A g_win_dfs_rem
#define _0y CORE_DE18_XOR
#define _1B pp_extract_fx_uvv
#define _0a pp_gf_add
#define __ g_p2_ctr0
#define _2b r41_p2_find_cores32_seq_exact
#define _9 sm7_or_eq
#define _1A g_pre_k32_d13_x0
#define _1z g_pre_k32_d13_x1
#define _1y g_pre_k32_d13_x2
#define _1x g_pre_k32_d13_x3
#define _1w g_pre_k32_d13_x4
#define _0x g_pre_w15_v0
#define _0N g_pre_w15_v6
#define _0M g_pre_w15_v8
#define _0L g_pre_f13_b0
#define _0K g_pre_er11_d
#define _0J alg_fam0_dw5
#define _0I g_pp_d13_pos
#define _1H pp_f_gf_count_s0
#define _V best_w16
#define _0H pp_eval_core
#define _T best_ae0
#define _S best_ae1
#define _0F r41_v10_r4_t
#define _1G solve_cheq2_core
#define _0n CORE_M_A19
#define _0m CORE_M_E19
#define _R g_cur_m0
#define _Q g_cur_m2
#define _P g_fp_u10
#define _1F p1_check_w14_f13
#define _2f confirm_candidate_r41_packed
#define _2e r41_p2_oddeven_sort_B_at_mc
#define _2d r41_p2_oddeven_merge_wave32
#define _2c phase1_collect_routeB_cores
#define _1E g_pre_k32_fb_x0
#define _1R g_pre_k32_fb_x1
#define _1Q g_pre_k32_fb_x2
#define _1P g_pre_k32_fb_x3
#define _1O g_pre_k32_fb_x4
#define _1N g_pre_w17_hi_x0
#define _1M g_pre_w17_hi_x1
#define _1K pp_gf_solve_rhs
#define _1J PP_CAP_D13_MASK
#define _1I r41_v10_add_k4v
#define _14 bool_chk_f13_lo11_8pfx_ab2
#define _s best_w0
#define _r cur_eff
#define _13 r41_p2_scan_hits_obliv_p3
#define _o g_cur_k
#define _12 phase1_close_f13_survivor
#define _1c g_pre_k32_fb_0
#define _1b g_pre_d12_mag0
#define _8 pp_sol_t
#define _1a PP_CAP_K20_TOP
#define _09 pp_f_f12_exact
#define _08 pp_f_f11_exact
#define _7 best_d11
#define _6 best_eff
#define _0i g_p2_ctr1
#define _0h g_p2_ctr2
#define _07 scan_ch_s0_all
#define _5 g_fp_u16
#define _11 r41_v10_r39_40_fuse_w39
#define _10 R41_CAP_OVF_PROBE_MACRO
#define _06 g_pre_w17_lo0
#define _05 g_pre_w17_lo1
#define _04 g_pre_w17_lo2
#define _03 g_pre_w17_lo3
#define _02 g_pre_dw5_tbl
#define _0w g_pre_dw16
#define _L pp_zu_t
#define _H g_pp_dp
#define _19 pp_init_s0_lin_and_inv
#define _0v pp_zu_prop
#define _18 r41_v10_match_sub64_t3
#define _17 solve_r10_cheq_f10_all
#define _0u CORE_E1_20
#define _0t CORE_E2_20
#define _0s w15_st_two
#define _1k w15_st_to_u64
#define _G T1_14_L
#define _E T1_14_R
#define _16 pp_derive_d16_d12_w17
#define _15 r41_v10_fill_buf64_t3
#define _1j g_pre_d14_s0
#define _1i g_pre_d14_s1
#define _1h g_pre_d14_s2
#define _1g g_pre_uvv_x0
#define _1f g_pre_uvv_x1
#define _1e g_pre_uvv_x2
#define _1d g_pre_d12_b0
#define _1v g_pre_d12_b1
#define _1u g_pre_f15_w0
#define _1t g_rep_d15_id
#define _1s g_rep_d11_id
#define _1o g_pp_d13_neg
#define _0l cand_w16
#define _0k match_qi
#define _0g match_u4
#define _0V best_pop_eff
#define _0R g_rep_d13_id
#define _0Q g_r41_out_m0
#define _0P g_r41_out_m1
#define _0O g_cur_is_u31
#define _0f g_fp_u21
#define _0e g_fp_u27
#define _0d g_fp_u17
#define _1U u4_rebuild_full_eq14
#define _3 cur_ae0
#define _2 cur_ae1
#define _0r g_p2_ctr3
#define _1T r41_v10_w15_from_bi
#define _1S r41_p2_copy_cores_0
#define _0q CG_VAL_U1
#define _0p CG_VAL_U2
#define _0o CG_VAL_U3
#define _1 T1_17_L
#define _0 T1_17_R
#define _Z T1_16_L
#define _Y T1_16_R
#define _X T1_15_L
#define _4 T1_15_R
#define _01 g_pre_d14_0
#define _0Z pp_parity32
#define _1Z pp_derive_f13_cube
#define _0Y pp_f_inv_s0
#define _0X pp_f_gf_add
#define _1Y r41_v10_hoist_r0_3
#define _0W g_r41_found
#define _1X phase1_insert_core
#define _1W w15_b1_get_ce0r_hi
#define _1V w15_b1_set_ce0r_hi
#ifndef LN
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
#ifndef AI
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define A32 __attribute__((aligned(32)))
#define AI ALWAYS_INLINE
#define LN LOCAL_NOINLINE
#endif
_a1 U _K4,g_pre_s0_dk,g_pre_s1_dk;_a1 U _M3,_M4,_L6;_a1 U _J4,_L4,_L5;_a1 U _J0,_K7,g_pre_core_a2_19;_a1 U _J1,_J2,g_pre_core_e2_20;_a1 U _J6,_K8,g_pre_core_e2_19;_a1 U g_pre_core_de18,_J5;_a1 U _M5,_M6,_M7,_M8,_M9,_N0;_a1 U _N1,_N2,_N3,_N4,_N5,_N6;_a1 U _N7,_N8,_N9,_P0,_P1,_P2;_a1 U _M2;_a1 U _01,_1j,_1i,_1h;_a1 U _L2,_1A,_1z,_1y,_1x,_1w;_a1 U _1c,_1E,_1R,_1Q,_1P,_1O;_a1 U g_pre_uvv0,_1g,_1f,_1e;_a1 U _1b,_1d,_1v;_a1 U _L9,_1N,_1M;_a1 U _06,_05,_04,_03;_a1 U g_pre_x14_c1,g_pre_x13_f;_a1 U _Y2,_J3,_K1,_J8;_a1 U _0x,_0N,_0M,_0E,_0D,_0C,_yZ;_a1 U _Z8[8],_02[8],_Zb[8];_a1 U _Z7[8],_Z9[8];_a1 U _Z6[32],_Za[32];_a1 U g_pre_d14_off_hi[8];
#define B31_DK        _K4
#define RING_CA       _M3
#define RING_CE       _M4
#define RING_APM      _L6
#define CORE_XA       _J4
#define CORE_ME4      _L4
#define CORE_VE4      _L5
#define CORE_M_A19    _J0
#define CORE_A1_19    _K7
#define CORE_A2_19    g_pre_core_a2_19
#define CORE_M_E20    _J1
#define CORE_E1_20    _J2
#define CORE_E2_20    g_pre_core_e2_20
#define CORE_M_E19    _J6
#define CORE_E1_19    _K8
#define CORE_E2_19    g_pre_core_e2_19
#define CORE_DE18     g_pre_core_de18
#define CORE_DE18_XOR _J5
#define CG_MASK_U0    _M5
#define CG_VAL_U0     _N1
#define CG_MASK_U1    _M6
#define CG_VAL_U1     _N2
#define CG_MASK_U2    _M7
#define CG_VAL_U2     _N3
#define CG_MASK_U3    _M8
#define CG_VAL_U3     _N4
#define CG_MASK_U4    _M9
#define CG_VAL_U4     _N5
#define CG_MASK_U5    _N0
#define CG_VAL_U5     _N6
_a1 U _0w,_L1,g_pre_dw14,g_pre_dw12,g_pre_dw11,g_pre_dw10,g_pre_dw5;_a1 U _K9,_M0,g_pre_w15_l;_a1 U g_pre_dw13_0,g_pre_dw13_1,g_pre_dw13_2,g_pre_dw13_3;_a1 U g_pre_f14_c1_fx,g_pre_f14_c1_uvv;_a1 U _0L,g_pre_f13_b1,g_pre_f13_b2,g_pre_f13_b3;_a1 U g_pre_f13_g0,g_pre_f13_g1,g_pre_f13_g2,g_pre_f13_g3,g_pre_f13_g4;_a1 U _P3,_P4,_P5,_P6,_P7,_P8,_P9,_R0;_a1 U _1u;_a1 U _2h[8];_a1 u8 _yS=0;
#define RING_DW16 g_pre_dw16
#define RING_DW15 _L1
#define RING_DW14 g_pre_dw14
#define RING_DW10 g_pre_dw10
#define RING_DW5 g_pre_dw5
#define RING_W17_REF _K9
#define RING_W16_L _M0
_a1 U _Yg[4]={0u,0u,0u,0u},_Yh[8]={0u,0u,0u,0u,0u,0u,0u,0u};_a1 U _2i[2]={0u,0u};_a1 U _ya=0,_0K=0,_y0=0;_a1 u8 _xC=0,_xX=0,_1t=0;_a1 u8 _yT=0,_1s=0;AI U _ys(U id){Y _Yg[id&3u];}AI U r41_w16_by_id(U id){Y _Yh[id&7u];}AI U _yb(U id){Y _2i[id&1];}
#define RING_DW13 g_pre_dw13_0
#define F14_C0_FX g_pre_f14_c1_fx
#define F13_GRAY_G0 g_pre_f13_g0
#define F13_GRAY_G1 g_pre_f13_g1
#define F13_GRAY_G2 g_pre_f13_g2
#define F13_GRAY_G3 g_pre_f13_g3
#define R41_F15_W0 g_pre_f15_w0
AI U mux4_u32(b1 id_b0,b1 id_b1,U v0,U v1,U v2,U v3){U lo=id_b0?v1:v0;U hi=id_b0?v3:v2;Y id_b1?hi:lo;}AI U _xJ(U m){Y((m&1)?_1j:0u)+((m&2u)?_1i:0u)+((m&4u)?_1h:0u);}AI U _yt(U m){Y _01+(_xJ(m)<<21);}AI U _0J(U m){Y 0u-_yt(m);}AI U alg_dw13_k(U k){U r=_L2;r^=(k&1)?_1A:0u;r^=(k&2u)?_1z:0u;r^=(k&4u)?_1y:0u;r^=(k&8u)?_1x:0u;r^=(k&16u)?_1w:0u;Y r;}AI U alg_f13_base_k(U k){U r=_1c;r^=(k&1)?_1E:0u;r^=(k&2u)?_1R:0u;r^=(k&4u)?_1Q:0u;r^=(k&8u)?_1P:0u;r^=(k&16u)?_1O:0u;Y r;}AI U alg_f14_uvv(U m){U r=g_pre_uvv0;r^=(m&1)?_1g:0u;r^=(m&2u)?_1f:0u;r^=(m&4u)?_1e:0u;Y r;}AI U _xY(U i){U mag=_1b+((i&1)?_1d:0u)+((i&2u)?_1v:0u);Y(i&4u)?mag:(0u-mag);}AI U alg_w17(U i){if(i&4u){Y _L9^((i&1)?_1N:0u)^((i&2u)?_1M:0u);}Y mux4_u32((b1)(i&1),(b1)((i>>1)&1),_06,_05,_04,_03);}_a1 U g_r14_0=0;_a1 U g_r14_base=0;_a1 U g_ce0r_hi_base=0;_a1 U g_s15_ab1_orig=0,g_s15_khdr_orig=0,g_s15_ab1_new=0,g_s15_khdr_new=0;_a1 b1 g_s15_can_fuse16=0;AI U _yH(U k){Y alg_dw13_k(k);}AI U cur_f13_base_k(U k){Y alg_f13_base_k(k);}
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS 1u
#endif
#ifndef P1_OI_PER_BLK
#define P1_OI_PER_BLK 16777216u
#endif
#ifndef P1_CAP_EQ14_OUTER
#define P1_CAP_EQ14_OUTER 4096u
#endif
#ifndef P1_CAP_F14_OUTER
#define P1_CAP_F14_OUTER 4096u
#endif
#ifndef P1_CAP_DFS_BLK
#define P1_CAP_DFS_BLK 6000000u
#endif
#define P1_CAP_EQ14_R_16M 14248438386ULL
#define P1_CAP_F14_R_16M 26075017091ULL
#define P1_CAP_S12_K2_COLD_16M 6756634978ULL
#define P1_CAP_LO11_B2_16M 8405959519ULL
#define P1_CAP_LO11_B6_16M 1351821951ULL
#define P1_CAP_W14J_16M 685051946203ULL
#define P1_CAP_W14L_16M 142780371358ULL
#define P1_CAP_S12_PRE_ALL_16M 9605202104921ULL
#define P1_CAP_S12_CAR_ALL_16M 5525188264603ULL
#define P1_CAP_S12_K1_2S_16M 2143878068758ULL
#define P1_CAP_S12_K2_2S_16M 64504466595ULL
#define P1_CAP_S12_PK6_16M 2062390917ULL
#define P1_CAP_S12_MRG_FAST_16M 30592002672ULL
#define P1_CAP_S12_MRG_U64_16M 66308967ULL
#define P1_CAP_S15_BLK_16M 653099296350ULL
#define P1_CAP_S_UF_BLK_16M 969062158459ULL
#define P1_CAP_V28_PAIR1_16M 2533238165980ULL
#define P1_CAP_V28_CAR1_16M 2458481837399ULL
#define P1_CAP_V28_VR8_16M 336046198477ULL
#define P1_CAP_V33_WX25_16M 96639594430ULL
#define P1_CAP_V33_WX20_16M 489168076673ULL
#define P1_CAP_V33_WX16_16M 653099296350ULL
#define P1_CAP_V33_WX11_16M 898552846716ULL
#define P1_CAP_V26_BL_16M 1474293021277ULL
#define P1_CAP_HF14_BLK_16M 14246287317ULL
#define P1_CAP_LO11_BLK_16M 159583164ULL
#ifndef P1_CAP_F13
#define P1_CAP_F13 640u
#endif
#ifndef P1_CAP_EQ11
#define P1_CAP_EQ11 8u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 6u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 64u
#endif
#ifndef P1_CAP_R10_SOL
#define P1_CAP_R10_SOL 64u
#endif
#ifndef P1_CAP_R6
#define P1_CAP_R6 16u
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
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14 128u
#endif
#ifndef P1_R10_DFS_CAP
#define P1_R10_DFS_CAP 1048576u
#define P1_R10_DFS_ITERS 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_R6_MASK
#define P1_R6_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 32u
#endif
#ifndef P1_W7_DFS_CAP
#define P1_W7_DFS_CAP 16777216u
#define P1_W7_DFS_ITERS 101655296u
#endif
#ifndef R41_FAM0_8X
#define R41_FAM0_8X 1
#endif
#ifndef R41_USE_BATCHER
#define R41_USE_BATCHER 1
#endif
#ifndef R41_USE_QFT_AB
#define R41_USE_QFT_AB 1
#endif
#ifndef R41_FOLD_KM_GE4
#define R41_FOLD_KM_GE4 1
#endif
#ifndef R41_BATCH_B
#define R41_BATCH_B 2048u
#endif
#ifndef R41_CHUNKS_C
#define R41_CHUNKS_C 1u
#endif
#ifndef R41_K_SORT
#define R41_K_SORT 24u
#endif
#ifndef R41_CAP_KEY_HIT
#define R41_CAP_KEY_HIT 5u
#endif
#ifndef R41_P1_W15_EQ14_HOOK
#define R41_P1_W15_EQ14_HOOK(w15_v, sh_v) do { (void)(w15_v); (void)(sh_v); } while (0)
#endif
#ifndef R41_D10_8X
#define R41_D10_8X 1
#endif
#ifndef R41_V10_Z15
#define R41_V10_Z15 23u
#endif
#ifndef R41_V10_K_SORT
#define R41_V10_K_SORT 32u
#endif
#ifndef R41_V10_USE_LOOP
#define R41_V10_USE_LOOP 0u
#endif
#ifndef R41_CE_K_SORT
#define R41_CE_K_SORT 15u
#endif
#ifndef R41_CE_ADJ_M
#define R41_CE_ADJ_M 6u
#endif
#ifndef R41_CE_K_STORE
#define R41_CE_K_STORE 31u
#endif
#ifndef R41_P2_PEEL
#define R41_P2_PEEL 3u
#endif
#ifndef R41_CE_ADJ_EARLY
#define R41_CE_ADJ_EARLY 0u
#endif
#ifndef R41_CE_SORT_COMPACT
#define R41_CE_SORT_COMPACT 1u
#endif
#ifndef R41_SEED_PACK_18B
#define R41_SEED_PACK_18B 1
#endif
#ifndef R41_F14_CLOSE_HOOK
#define R41_F14_CLOSE_HOOK(sv_v) do { (void)(sv_v); } while (0)
#endif
#define R41_MAX_CORES 4096u
#ifndef R41_CORE_BANK
#define R41_CORE_BANK 256u
#endif
#ifndef R41_BL_BITS
#define R41_BL_BITS 512u
#endif
#ifndef R41_BL_MASK
#define R41_BL_MASK 511u
#endif
#ifndef R41_BL_STAGES
#define R41_BL_STAGES 20u
#endif
#ifndef R41_HT_BITS
#define R41_HT_BITS 512u
#endif
#ifndef R41_HT_MASK
#define R41_HT_MASK 511u
#endif
#define R41_CAP_A40 4u
#ifndef R41_K_MACRO
#define R41_K_MACRO 4294967296ULL
#endif
#define R41_CAP_REPLAY_MACRO 7011u
#define R41_CAP_MATCH_MACRO 987758u
#define R41_CAP_EVAL_MACRO 987758u
#define R41_CAP_NH_MACRO 2173208u
#define R41_CAP_OVF_PROBE_MACRO 26u
#define R41_CAP_T0_BATCH 606u
#ifndef R41_CAP_F5_F16
#define R41_CAP_F5_F16 2u
#endif
#ifndef R41_CAP_G1
#define R41_CAP_G1 2u
#endif
_2g(R41_BL_STAGES==20u,"Expected 20-stage Bloom");
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000949ULL
#define P1_G_WIN_LO 0x4c67dc4b00000000ULL
#endif
#ifndef R41_G_WIN_HI
#define R41_G_WIN_HI 0x0000000d7297be56ULL
#define R41_G_WIN_LO 0x6667000000000000ULL
#endif
_a1 _a7 U _xA[8]={0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u};_a1 _a7 U _a0[41]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,0xa2bfe8a1u};AI U rr32(U x,U n){Y(x>>n)|(x<<(32u-n));}AI U rl32(U x,U n){Y(x<<n)|(x>>(32u-n));}AI U S0(U x){Y rr32(x,2u)^rr32(x,13u)^rr32(x,22u);}AI U S1(U x){Y rr32(x,6u)^rr32(x,11u)^rr32(x,25u);}AI U s0(U x){Y rr32(x,7u)^rr32(x,18u)^(x>>3);}AI U s1(U x){Y rr32(x,17u)^rr32(x,19u)^(x>>10);}AI U CH(U x,U y,U z){Y z^(x&(y^z));}AI U MAJ(U x,U y,U z){Y(x&y)^(x&z)^(y&z);}AI U _xQ(U x,U d){Y s0(x+d)-s0(x);}AI U _x5(U x,U d){Y s1(x+d)-s1(x);}AI _a4 _xd(U*a,U*b,U*c,U*d,U*e,U*f,U*g,U*h,U w,U k){U t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;U t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}_a8 _bD{U w[8];}state8_t;_a8 _bD{U w[16];}blk16_t;LN state8_t compress41_reg(state8_t cv,blk16_t m){U w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3];U w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];U w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11];U w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];U a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3],e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];_xd(&a,&b,&c,&d,&e,&f,&g,&h,w0,_a0[0]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w1,_a0[1]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w2,_a0[2]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w3,_a0[3]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w4,_a0[4]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w5,_a0[5]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w6,_a0[6]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w7,_a0[7]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w8,_a0[8]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w9,_a0[9]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w10,_a0[10]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w11,_a0[11]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w12,_a0[12]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w13,_a0[13]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w14,_a0[14]);_xd(&a,&b,&c,&d,&e,&f,&g,&h,w15,_a0[15]);
#define R41_CS(rk, wt, wm2, wm7, wm15, wm16) do { \
wt=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
_xd(&a,&b,&c,&d,&e,&f,&g,&h,wt,_a0[(rk)]);\
}while(0)
U w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40;R41_CS(16,w16,w14,w9,w1,w0);R41_CS(17,w17,w15,w10,w2,w1);R41_CS(18,w18,w16,w11,w3,w2);R41_CS(19,w19,w17,w12,w4,w3);R41_CS(20,w20,w18,w13,w5,w4);R41_CS(21,w21,w19,w14,w6,w5);R41_CS(22,w22,w20,w15,w7,w6);R41_CS(23,w23,w21,w16,w8,w7);R41_CS(24,w24,w22,w17,w9,w8);R41_CS(25,w25,w23,w18,w10,w9);R41_CS(26,w26,w24,w19,w11,w10);R41_CS(27,w27,w25,w20,w12,w11);R41_CS(28,w28,w26,w21,w13,w12);R41_CS(29,w29,w27,w22,w14,w13);R41_CS(30,w30,w28,w23,w15,w14);R41_CS(31,w31,w29,w24,w16,w15);R41_CS(32,w32,w30,w25,w17,w16);R41_CS(33,w33,w31,w26,w18,w17);R41_CS(34,w34,w32,w27,w19,w18);R41_CS(35,w35,w33,w28,w20,w19);R41_CS(36,w36,w34,w29,w21,w20);R41_CS(37,w37,w35,w30,w22,w21);R41_CS(38,w38,w36,w31,w23,w22);R41_CS(39,w39,w37,w32,w24,w23);R41_CS(40,w40,w38,w33,w25,w24);
#undef R41_CS
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;Y out;}AI _a4 _2p(u8*dst,U v){dst[0]=(u8)(v>>24);dst[1]=(u8)(v>>16);dst[2]=(u8)(v>>8);dst[3]=(u8)(v);}_a1 U g_kz0,g_kz1,g_kz2,g_kz3;AI _a4 _1D(U kz0,U kz1,U kz2,U kz3,U*o_u0,U*o_u1,U*o_u2,U*o_u3,U*o_u4b,U*o_u5){U kz[4]={kz0,kz1,kz2,kz3};U fm[6]={_N7,_N8,_N9,_P0,_P1,_P2};U out[6]={0u,0u,0u,0u,0u,0u};U src=0;_F(i,6){U m=fm[i];for(U _it=0;_it<32&&m;_it++){U lsb=m&(0u-m);if(src<122&&((kz[src>>5]>>(src&31u))&1))out[i]|=lsb;src++;m^=lsb;}}*o_u0=out[0];*o_u1=out[1];*o_u2=out[2];*o_u3=out[3];*o_u4b=out[4];*o_u5=out[5];}
#define _aa u32 a16_0,u32 e16_0,u32 k19_0,u32 bS1,u32 bS0,u32 bCH,u32 bMJ,
#define _ab u32 f15,u32 exf,u32 axb,u32 e17_0,u32 a17_0,
#define _ac u32*oa16,u32*oe16,u32*ok19,u32*oe17,u32*oa17){
#define _ad _Yb(&_rQ,&_rR,&_hQ,_hR);if(g_p1_ovf_flag){_Zh=1;return;}
#define _ae u32 _xn,_mj=r41_v10_maj_x(a,b,xab,&_xn);xab=_xn;
#define _af u32 _na=r41_v10_add3v(_t1,r41_v10_S0(a),_mj);
#define _ag h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_na;}
#define _ah u32 vY=vW|vX;u32 vZ=vO^vT;u32 wa=vV^vZ;u32 wc=vO&vT;
#define _ai u32 ye=y4^yd;u32 yf=xV&y2;u32 yg=y4&yd;u32 yh=yf|yg;
#define _aj u32 yy=yw|yx;u32 yz=yr^yt;u32 yA=yv^yz;u32 yB=yr&yt;
#define _ak u32 yK=yF^yJ;u32 yL=yy&yD;u32 yM=yF&yJ;u32 yN=yL|yM;
#define _al u32 z9=z4^z8;u32 za=yW&z2;u32 zc=z4&z8;u32 zd=za|zc;
#define _am u32 zF=zt^zz;u32 zG=zB^zF;u32 zH=zt&zz;u32 zI=zB&zF;
#define _an u32 AG=Aw^Ay;u32 AH=(Az^1u)^AG;u32 AJ=Aw&Ay;u32 AK=(Az^1u)&AG;
#define _ao u32 AT=AF&AQ;u32 AU=AS|AT;u32 AV=AL^AN;u32 AW=(AO^1u)^AV;
#define _ap u32 AX=AL&AN;u32 AY=(AO^1u)&AV;u32 AZ=AX|AY;u32 B2=AR^AW;
#define _aq u32 g469=AU&B4;u32 B7=B6|g469;u32 B8=AZ^B3;u32 B9=B5^B8;
#define _ar u32 BC=Bx^BB;u32 g502=Bq&Bv;u32 g503=Bx&BB;u32 BD=g502|g503;
#define _as u32 g537=BW&D8;u32 g538=Da|g537;u32 Db=BY^D4;u32 Dc=D9^Db;
#define _at u32 Dp=Dn|Do;u32 g554=D7^g538;u32 Dq=Df^g554;u32 g556=D7&g538;
#define _au u32 g557=Df&g554;u32 Dr=g556|g557;u32 Ds=Dh^Dm;u32 Dt=Dq^Ds;
#define _av u32 g569=Dw^DB;u32 g570=Dy^DA;u32 DC=g569^g570;
#define _aw b1 t1=A0^B0,s1=t1^nC0,t2=s1^nD0,p00=t2^r_q;
#define _ax for(u32 i=0u;i<n_all;i++){
#define _ay for(u32 i=0u;i<ps->cnt;i++){
#define _az b1 r_q=pk.q0^p->nr,q0_nr=pk.q0&p->nr;
#define _aA b1 s_a1=pk.ca1^p->ba1,s_a2=pk.ca2^p->ba2,s_e1=pk.ce1^p->be1,s_e2=pk.ce2^p->be2;
#define _aB b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2),nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));
#define _aC b1 A0=(b1)(p->a1m^(p->a1x&(pk.ca1^p->ba1)));
#define _aD b1 B0=(b1)(p->e2c^(p->e2e&(pk.ce2^p->be2)));
#define _aE b1 nC0=(b1)!(p->a2m^(p->a2x&(pk.ca2^p->ba2)));
#define _aF b1 nD0=(b1)!(p->e1c^(p->e1e&(pk.ce1^p->be1)));
#define _aG else if(cnt==1u){u32 zb=1u<<unk;zm|=zb;if(acc)zv|=zb;if(zl<64u)zq[zl++]=unk;}
#define _aH for(int b=31;b>=0;b--){u32 bit=1u<<(u32)b;if(avail&bit){hi=bit;break;}}
#define _aI u32 u4=(((w>>31u)^(w>>27u)^(w>>10u))^sg^c9^1u)&1u;
#define _aJ if(!pp_build_sheet(0u,_Z8[0],chosen_x14,0u-_Z6[0]))return 0u;
#define _aK u32 dx=((m&1u)?_J3:0u)^((m&2u)?xh0:0u)^((m&4u)?_Y2:0u);
#define _aL u64 ev=0ULL;(void)pp_eval_core(su,pk->ae0,pk->ae1,&tg1,&tg0,&ev,&tnz);
#define _aM u32 xR=xP|xQ;u32 xS=xK^xM;u32 xT=xO^xS;u32 xU=xK&xM;
#define _aN u32 y5=xY^y4;u32 ya=xR&xW;u32 yc=xY&y4;u32 yd=ya|yc;
#define _aO u32 AL=Aw&AH;u32 AM=AK|AL;u32 AN=Ay^AD;u32 AO=AJ^AN;
#define _aP u32 B3=AZ|B2;u32 B4=AG^AM;u32 B5=AR^B4;u32 B6=AG&AM;
#define _aQ u32 g469=AR&B4;u32 B7=B6|g469;u32 B8=AT^AY;u32 B9=B5^B8;
#define _aR u32 Bi=Bc^Bh;u32 Bj=Be^Bg;u32 Bk=Bi^Bj;
#define _aS uint32_t lim=(q+R41_P2_CNT_CAP<n)?(q+R41_P2_CNT_CAP):n;
#define _aT r41_v10_eval_8lanes_loop(ho,w15_lo,a16_0,e16_0,k19_0,out8);
#define _aU r41_v10_eval_8lanes_t3(ho,w15_lo,a16_0,e16_0,k19_0,out8);
#define _aV const pre15_t*p,const pk_set_t*ps,pk_set_t*out,u64 ov[1],b1 has_u0,b1 has_u1){
#define _aW b1 a1m=p->ar8&p->ar7,a1x=p->ar8^p->ar7,a2m=p->al8&p->al7,a2x=p->al8^p->al7;
#define _aX b1 e1c=p->er12&p->er11,e1e=(b1)!p->er12,e2c=p->el12&p->el11,e2e=(b1)!p->el12;
#define _aY if(has_u0&p00){pk6_t np;b1 nq1,nq0;w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1&p->ba1;np.ca2=pk.ca2&p->ba2;np.ce1=pk.ce1&p->be1;np.ce2=pk.ce2&p->be2;w1_push_fast_nosm(out,ov,np,&h1,&h2,&oc);}
#define _aZ if(has_u1&(p00^du)){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1,nq1,nq0;pk6_t np;w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);np.q1=nq1;np.q0=nq0;np.ca1=pk.ca1|p->ba1;np.ca2=pk.ca2|p->ba2;np.ce1=pk.ce1|p->be1;np.ce2=pk.ce2|p->be2;w1_push_fast_nosm(out,ov,np,&h1,&h2,&oc);}
#define _ba w1_next_q(pk.q1,q0_nr,A0,B0,nC0,nD0,t1,s1,&nq1,&nq0);
#define _bb w1_next_q(pk.q1,q0_nr,A1,B1,nC1,nD1,u1,v1,&nq1,&nq0);
#define _bc b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 cchL,b1 mchL,b1 cchR,b1 mchR,
#define _bd b1 ce0l,b1 ce0r,b1 cmL,b1 xmL,b1 cmR,b1 xmR,b1 ct0l,b1 ct0r,
#define _be b1 al7=(b1)((el11^t11l)^c.c2),ar7=(b1)((er11^t11r)^c.c3);
#define _bf b1 chL=(b1)(cchL^(mchL&el11)),chR=(b1)(cchR^(mchR&er11));
#define _bg b1 e10L=(b1)((ce0l^chL)^c.c4),e10R=(b1)((ce0r^chR)^c.c5);
#define _bh b1 mL=(b1)(cmL^(xmL&al7)),mR=(b1)(cmR^(xmR&ar7));
#define _bi b1 t10L=(b1)((ct0l^mL)^c.c6),t10R=(b1)((ct0r^mR)^c.c7);
#define _bj b1 da1=(b1)((e10R^t10R)^c.c8),ba1=(b1)(da1^c.c10);
#define _bk b1 da2=(b1)((e10L^t10L)^c.c9),ba2=(b1)(da2^c.c11);
#define _bl p->el11=el11;p->er11=er11;p->al7=al7;p->ar7=ar7;
#define _bm p->chL=chL;p->chR=chR;p->e10L=e10L;p->e10R=e10R;
#define _bn p->be1=(b1)(e10R^c.c12);p->be2=(b1)(e10L^c.c13);
#define _bo b1 ab0,b1 ab1,b1 t11l,b1 t11r,b1 mchL,b1 mchR,b1 xmL,b1 xmR,
#define _bp b1 A1=(b1)(p->a1m^(p->a1x&(b1)!(pk.ca1^p->ba1)));
#define _bq b1 B1=(b1)(p->e2c^(p->e2e&(b1)!(pk.ce2^p->be2)));
#define _br b1 nC1=(b1)!(p->a2m^(p->a2x&(b1)!(pk.ca2^p->ba2)));
#define _bs b1 nD1=(b1)!(p->e1c^(p->e1e&(b1)!(pk.ce1^p->be1)));
#define _bt np0->ca1=(b1)(pk.ca1&p->ba1);np0->ca2=(b1)(pk.ca2&p->ba2);
#define _bu np0->ce1=(b1)(pk.ce1&p->be1);np0->ce2=(b1)(pk.ce2&p->be2);
#define _bv np1->ca1=(b1)(pk.ca1|p->ba1);np1->ca2=(b1)(pk.ca2|p->ba2);
#define _bw np1->ce1=(b1)(pk.ce1|p->be1);np1->ce2=(b1)(pk.ce2|p->be2);
#define _bx _Yb(&_rG,&_rH,&_hG,_hH);S12_INC(g_s12_k2_2s);
#define _by _Yb(&_rI,&_rJ,&_hI,_hJ);S12_INC(g_s12_pk6);
#define _bz pr.ba1=p->ba1;pr.ba2=p->ba2;pr.be1=p->be1;pr.be2=p->be2;
#define _bA pr.ar8=ar8;pr.ar7=p->ar7;pr.al8=al8;pr.al7=p->al7;
#define _bB pr.er12=er12;pr.er11=p->er11;pr.el12=el12;pr.el11=p->el11;
#define PP_CAP_DK              32u
#define PP_CAP_CORE_SCAN     1680u
#define PP_CAP_W17              8u
#define PP_CAP_D15              8u
#define PP_CAP_D11            512u
#define PP_CAP_FAM0_MASK      256u
#define PP_CAP_FAM0_COSET      32u
#define PP_CAP_X14_POS         32u
#define PP_CAP_D13_MASK      1024u
#define PP_CAP_X13_SCAN       512u
#define PP_CAP_FB32_DFS     65536u
#define PP_CAP_K20_RESTARTS   128u
#define PP_CAP_K20_STEPS     1500u
#define PP_CAP_K20_TOP         12u
#define PP_CAP_K20_GNC         24u
#define PP_CAP_K20_POP       1024u
#define PP_CAP_K20_EVAL_TOT 4000000u
#define PP_U4_OUTER_BITS    0xbc000000u
_a8 _bD{U r[32],pv,rhs;}pp_gf_t;_a8 _bD{U row[32],u2z[32][4],nu2z[32],z2u[32][4],nz2u[32];}pp_lin_t;_a8 _bD{U zv,zm,uv,um;}_L;_a8 _bD{U u[6],ae0,ae1,g1,g0,nz;u64 eff;}_8;_a1 pp_gf_t _xy;_a1 pp_lin_t _Zz;_a1 U _Zx=0;_a1 U _L7=0;_a1 U _xE[256],_ye[256];_a1 U _1o[64],_0I[64];_a1 U g_pp_du[192],g_pp_db[192];_a1 _8 _xF[_1a];_a1 U _H[64],g_pp_nxt[64];_a1 U _Zy[32];_a1 U _xR[6];LN U _0Z(U x){x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1;Y x&1;}LN U _xj(U x){x=x-((x>>1)&0x55555555u);x=(x&0x33333333u)+((x>>2)&0x33333333u);x=(x+(x>>4))&0x0F0F0F0Fu;x=x+(x>>8);x=x+(x>>16);Y x&63u;}LN U pp_ctz32(U x){U n=0;if(x==0)Y 32u;if((x&0x0000FFFFu)==0){n+=16;x>>=16;}if((x&0x000000FFu)==0){n+=8;x>>=8;}if((x&0x0000000Fu)==0){n+=4;x>>=4;}if((x&0x00000003u)==0){n+=2;x>>=2;}if((x&0x00000001u)==0){n+=1;}Y n;}LN u64 _x8(u64*s){u64 z=(*s+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;Y z^(z>>31);}LN U pp_s0T(U m){_cJ}LN U pp_s1T(U m){Y((m<<17)|(m>>15))^((m<<19)|(m>>13))^(m<<10);}LN U _xm(U d,U x){U c=d^x;Y(((c&1)==0)&&((((c>>1)^d)&((~x)&0x7FFFFFFFu))==0))?1u:0u;}LN U _xg(U x,U m){U v=0,sh=m,bm=1;for(U b=0;b<32;b++,bm<<=1){if(x&bm){if(sh&1)v+=bm;else v-=bm;sh>>=1;}}Y v;}LN _a4 pp_gf_init(_a4){_F(i,32)_xy.r[i]=0;_xy.pv=0;_xy.rhs=0;}LN U _0a(U m,U v){U vm=v&1,bm=1u<<31;for(U st=0;st<32;st++,bm>>=1){U i=31u-st;if(m&bm){if(_xy.pv&bm){m^=_xy.r[i];vm^=(_xy.rhs&bm)?1u:0u;}else{_xy.r[i]=m;_xy.pv|=bm;if(vm)_xy.rhs|=bm;Y 1u;}}}Y(vm==0)?1u:0u;}LN U _1K(U fb,U rhs){U x=fb&(~_xy.pv),bm=1,rr=rhs;for(U i=0;i<32;i++,bm<<=1,rr>>=1){if(_xy.pv&bm){if((rr&1)^_0Z(_xy.r[i]&x))x|=bm;}}Y x;}LN U _xk(U fb){Y _1K(fb,_xy.rhs);}LN U _xa(U fb){Y _1K(fb,0u);}LN U _xc(U is_s1,U d,U x,U tgt){U y=is_s1?s1(x):s0(x);if(!_xm(d,x)||!_xm(tgt,y))Y 0u;pp_gf_init();U cx=(d^x)>>1,cy=(tgt^y)>>1,bm=1;for(U b=0;b<31;b++,bm<<=1,cx>>=1,cy>>=1){if(x&bm){if(!_0a(bm,cx&1))Y 0u;}if(y&bm){if(!_0a(is_s1?pp_s1T(bm):pp_s0T(bm),cy&1))Y 0u;}}Y 1u;}LN U _xG(U d,U x,U t0,U t1){U y0=s0(x),y1=s1(x);if(!_xm(d,x)||!_xm(t0,y0)||!_xm(t1,y1))Y 0u;pp_gf_init();U cx=(d^x)>>1,cy0=(t0^y0)>>1,cy1=(t1^y1)>>1,bm=1;for(U b=0;b<31;b++,bm<<=1,cx>>=1,cy0>>=1,cy1>>=1){if(x&bm){if(!_0a(bm,cx&1))Y 0u;}if(y0&bm){if(!_0a(pp_s0T(bm),cy0&1))Y 0u;}if(y1&bm){if(!_0a(pp_s1T(bm),cy1&1))Y 0u;}}Y 1u;}LN _a4 _1B(U*out_fx,U*out_uvv){U fm=~_xy.pv,rem=32u-_xj(_xy.pv),sz=1;if(rem>13){*out_fx=0;*out_uvv=0;Y;}_F(k,rem)sz<<=1;U a=_bF,o=0;_F(idx,sz){U fb=0,f=fm,m=idx;for(U st=0;st<32&&f;st++){U lsb=f&(0u-f);if(m&1)fb|=lsb;m>>=1;f^=lsb;}U w=_xk(fb);a&=w;o|=w;}U fx=~(a^o);*out_fx=fx;*out_uvv=(~a)&fx;}LN _a4 _19(_a4){U mat[32];_F(i,32){_Zz.nu2z[i]=0;_Zz.nz2u[i]=0;_Zz.row[i]=0;mat[i]=0;_Zy[i]=1u<<i;}_F(r,32){_F(c,32){if((s0(1u<<c)>>r)&1){_Zz.row[r]|=1u<<c;mat[r]|=1u<<c;_Zz.u2z[r][_Zz.nu2z[r]++]=c;_Zz.z2u[c][_Zz.nz2u[c]++]=r;}}}_F(col,32){U piv=col;for(U _it=0;_it<32&&piv<32&&((mat[piv]>>col)&1)==0;_it++)piv++;if(piv<32&&piv!=col){U t=mat[col];mat[col]=mat[piv];mat[piv]=t;t=_Zy[col];_Zy[col]=_Zy[piv];_Zy[piv]=t;}_F(r,32){if(r!=col&&((mat[r]>>col)&1)){mat[r]^=mat[col];_Zy[r]^=_Zy[col];}}}}LN U pp_s0_inv(U y){U x=0;_F(r,32)if(_0Z(_Zy[r]&y))x|=1u<<r;Y x;}LN U _0v(U dd,U dt,_L*st,U*zq,U zl,U*uq,U ul){U zv=st->zv,zm=st->zm,uv=st->uv,um=st->um;for(U _io=0;_io<64&&(zl>0||ul>0);_io++){for(U _iz=0;_iz<64&&zl>0;_iz++){U i=zq[--zl],vi=(zv>>i)&1;if(i<31&&!vi){U j=i+1u,b=1u<<j,req=(dd>>j)&1;if(zm&b){if(((zv>>j)&1)!=req)Y 0u;}else{zm|=b;if(req)zv|=b;if(zl<64)zq[zl++]=j;}}if(i>0&&vi!=((dd>>i)&1)){U j=i-1u,b=1u<<j;if(zm&b){if((zv&b)==0)Y 0u;}else{zm|=b;zv|=b;if(zl<64)zq[zl++]=j;}}for(U qi=0;qi<_Zz.nz2u[i];qi++){U ui=_Zz.z2u[i][qi],ub=1u<<ui,acc=0,cnt=0,unk=0;for(U qj=0;qj<_Zz.nu2z[ui];qj++){U zj=_Zz.u2z[ui][qj],zb=1u<<zj;if(zm&zb)acc^=(zv>>zj)&1;else{unk=zj;cnt++;}}if(um&ub){acc^=(uv>>ui)&1;if(cnt==0){if(acc)Y 0u;}_aG}else if(cnt==0){um|=ub;if(acc)uv|=ub;if(ul<64)uq[ul++]=ui;}}}for(U _iu=0;_iu<64&&ul>0;_iu++){U i=uq[--ul],vi=(uv>>i)&1;if(i<31&&!vi){U j=i+1u,b=1u<<j,req=(dt>>j)&1;if(um&b){if(((uv>>j)&1)!=req)Y 0u;}else{um|=b;if(req)uv|=b;if(ul<64)uq[ul++]=j;}}if(i>0&&vi!=((dt>>i)&1)){U j=i-1u,b=1u<<j;if(um&b){if((uv&b)==0)Y 0u;}else{um|=b;uv|=b;if(ul<64)uq[ul++]=j;}}U acc=vi,cnt=0,unk=0;for(U qj=0;qj<_Zz.nu2z[i];qj++){U zj=_Zz.u2z[i][qj],zb=1u<<zj;if(zm&zb)acc^=(zv>>zj)&1;else{unk=zj;cnt++;}}if(cnt==0){if(acc)Y 0u;}_aG}}st->zv=zv;st->zm=zm;st->uv=uv;st->um=um;Y 1u;}LN U _1Z(U d13,U dw12,U x_f13,U*out_base,U*g0,U*g1,U*g2,U*g3,U*g4){U imgs[8];imgs[0]=_P3;imgs[1]=_P4;imgs[2]=_P5;imgs[3]=_P6;imgs[4]=_P7;imgs[5]=_P8;imgs[6]=_P9;imgs[7]=_R0;U first=1,base=0,n_found=0,nb=0,b_arr[5]={0u,0u,0u,0u,0u};U gb_pv=0,gb_r[32];_F(i,32)gb_r[i]=0;_F(ti,8){U tgt=0u-imgs[ti]-dw12;if(!_xc(0u,d13,x_f13,tgt))_a2;U fm=~_xy.pv;if((32u-_xj(_xy.pv))!=4)_a2;_F(idx,16){U fb=0,f=fm,m=idx;for(U st=0;st<32&&f;st++){U lsb=f&(0u-f);if(m&1)fb|=lsb;m>>=1;f^=lsb;}U w=_xk(fb);if(first){base=w;first=0;}else{U d=w^base,orig=d,bm=1u<<31;for(U st=0;st<32;st++,bm>>=1){U k=31u-st;if(d&bm){if(gb_pv&bm)d^=gb_r[k];else{gb_r[k]=d;gb_pv|=bm;if(nb<5)b_arr[nb++]=orig;break;}}}}n_found++;}}if(n_found!=32||nb!=5)Y 0u;*out_base=base;*g0=b_arr[0];*g1=b_arr[1];*g2=b_arr[2];*g3=b_arr[3];*g4=b_arr[4];Y 1u;}LN _a4 pp_cnt_both(U caL,U ceL,U val_a,U c_xa,U c_me,U c_ve,U*og1,U*og0){U g1=0,g0=0;_F(w31,2){_F(i,64)_H[i]=0;_H[0]=1;_F(b,32){U nl=(b<=20)?32u:64u,ml=(b<20)?32u:64u;_F(i,ml)g_pp_nxt[i]=0;U cab=(caL>>b)&1,ceb=(ceL>>b)&1,cx=(c_xa>>b)&1,rx=(val_a>>b)&1,cm=(c_me>>b)&1,rm=(c_ve>>b)&1;_F(st,nl){U c=_H[st];if(!c)_a2;U ca_c=st&1,ce_c=(st>>1)&1,s0v=(st>>2)&1,s1v=(st>>3)&1,s2v=(st>>4)&1,qb=st&32u;U f=2;if(b==31)f=w31;else if(b==24)f=s0v^w31;else if(b==14||b==20)f=s1v^w31;else if(b==29)f=s1v^w31^1;else if(b==8||b==27)f=s2v^w31;U lo=(f<2)?f:0u,hi=(f<2)?f:1u;for(U wb=lo;wb<=hi;wb++){U sa=cab+wb+ca_c;if(cx&&(sa&1)!=rx)_a2;U se=ceb+wb+ce_c;if(cm&&(se&1)!=rm)_a2;U ns0=s0v,ns1=s1v,ns2=s2v;if(b==1){ns0=wb;}if(b==24){ns0=0;}if(b==3||b==16||b==22){ns1=wb;}if(b==14||b==20||b==29){ns1=0;}if(b==6||b==10){ns2=wb;}if(b==8||b==27){ns2=0;}U nq=(b==20)?((se&1)<<5):qb;g_pp_nxt[(sa>>1)|((se>>1)<<1)|(ns0<<2)|(ns1<<3)|(ns2<<4)|nq]+=c;}}_F(i,ml)_H[i]=g_pp_nxt[i];}_F(st,32){g0+=_H[st];g1+=_H[st|32u];}}*og1=g1;*og0=g0;}LN U pp_accept_int(u64 d_neg,u64 T_q,u64 ur32){u64 q=d_neg/(T_q?T_q:1ULL);if(q>=16ULL)Y 0u;u64 den=2ULL+2ULL*q+q*q;Y(ur32*den<(2ULL<<32))?1u:0u;}LN U pp_search_dk(_a4){U best_d=0,best_sc=_bF;_F(b,PP_CAP_DK){U d=1u<<b;if((d&0x7FFFFFFFu)!=0)_a2;U sc=_xj(s0(d))+_xj(s1(d));if(sc<best_sc){best_sc=sc;best_d=d;}}_K4=best_d;Y(best_d!=0)?1u:0u;}LN U pp_search_core(_a4){U dk=_K4;U s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),lsb_s0=s0_dk&(0u-s0_dk);U e2_20=s1s1_dk&(~lsb_s0);U dE16=lsb_s0-e2_20;g_pre_s0_dk=s0_dk;g_pre_s1_dk=s1_dk;_J0=s0_dk|s1_dk;_J4=dk|_J0;_L6=_J4;_J6=s0_dk;_K8=s0_dk;g_pre_core_e2_19=0;g_pre_core_de18=dk-lsb_s0;_J5=dk|lsb_s0;U ve4=s0_dk&(~lsb_s0);U me4=ve4|e2_20;U best_a1=0,best_a2=0,found=0;for(U sm1=0;sm1<8&&sm1<PP_CAP_CORE_SCAN;sm1++){U a1=0,a2s=0,sh=sm1,bm=1;for(U b=0;b<32;b++,bm<<=1){if(s1_dk&bm){if(sh&1)a2s|=bm;else a1|=bm;sh>>=1;}}if(((S1(a1)-S1(a2s))+dE16)==0){best_a1=a1;best_a2=s0_dk|a2s;found=1;break;}}if(!found)Y 0u;_K7=best_a1;g_pre_core_a2_19=best_a2;_J2=lsb_s0;g_pre_core_e2_20=e2_20;_J1=lsb_s0|e2_20;_L4=me4;_L5=ve4;Y 1u;}LN U _16(U imgs[8]){U dk=_K4,x16=s0(dk),d16=0u-x16,y17=s1(dk);_F(m,8)imgs[m]=_xg(y17,m);_F(i,4){_Z7[i]=0u-imgs[4u+i];_Z7[4u+i]=imgs[4u+i];}_F(i,PP_CAP_W17){if(!_xG(dk,dk,0u-d16,0u-_Z7[i]))Y 0u;_Z9[i]=_xk(0u);if(_xQ(_Z9[i],dk)!=(0u-d16)||_x5(_Z9[i],dk)!=(0u-_Z7[i]))Y 0u;}_0w=d16;g_pre_dw12=_Z7[2];_K9=_Z9[2];_1b=_Z7[4];_1d=_Z7[5]-_Z7[4];_1v=_Z7[6]-_Z7[4];_L9=_Z9[4];_1N=_Z9[5]^_Z9[4];_1M=_Z9[6]^_Z9[4];_06=_Z9[0];_05=_Z9[1];_04=_Z9[2];_03=_Z9[3];Y 1u;}LN U _yU(U w16,U h){U dk=_K4,m_a19=_J0,m_e20=_J1;U m_e19=_J6,e1_20=_J2,de18_x=_J5;U dd=(w16^h)-w16;u64 rng=((u64)_xA[4]<<32)|(u64)_xA[5];_F(t,64){U A16=((U)_x8(&rng)&~h)|(w16&h);U EL16=((U)_x8(&rng)&~(h|m_e20))|(w16&h)|e1_20;U AL15=(U)_x8(&rng),AR15=AL15^m_a19;U AL14=(U)_x8(&rng),AR14=AL14^dk;U EL15=(U)_x8(&rng),ER15=EL15^m_e19;U ER14=(U)_x8(&rng)|e1_20,EL14=ER14^de18_x;U ER16=EL16^m_e20;U aL=A16+dd,eL=EL16+dd,eR=ER16+dd;if((eL^eR)!=m_e20)Y 0u;if((MAJ(aL,AR15,AR14)-MAJ(aL,AL15,AL14))!=(MAJ(A16,AR15,AR14)-MAJ(A16,AL15,AL14)))Y 0u;U t1_0=(S1(ER16)+CH(ER16,ER15,ER14)+dk)-(S1(EL16)+CH(EL16,EL15,EL14));U t1_d=(S1(eR)+CH(eR,ER15,ER14)+dk)-(S1(eL)+CH(eL,EL15,EL14));if(t1_d!=t1_0)Y 0u;}Y 1u;}_a1 U _0Y[32];_a1 _a4 pp_f_init_inv_s0(_a4){_a1 _a7 U s0_b[32]={0x02004000u,0x04008000u,0x08010000u,0x10020001u,0x20040002u,0x40080004u,0x80100008u,0x00200011u,0x00400022u,0x00800044u,0x01000088u,0x02000110u,0x04000220u,0x08000440u,0x10000880u,0x20001100u,0x40002200u,0x80004400u,0x00008801u,0x00011002u,0x00022004u,0x00044008u,0x00088010u,0x00110020u,0x00220040u,0x00440080u,0x00880100u,0x01100200u,0x02200400u,0x04400800u,0x08801000u,0x11002000u};U r[32],pv=0,iv[32];for(int i=0;i<32;i++){r[i]=0;iv[i]=0;}for(int i=0;i<32;i++){U v=s0_b[i],m=1u<<(U)i;for(int b=31;b>=0;b--){U bm=1u<<(U)b;if(v&bm){if(pv&bm){v^=r[b];m^=iv[b];}else{r[b]=v;iv[b]=m;pv|=bm;break;}}}}for(int i=31;i>=0;i--){for(int j=i+1;j<32;j++){if(r[j]&(1u<<(U)i)){r[j]^=r[i];iv[j]^=iv[i];}}}for(int i=0;i<32;i++)_0Y[i]=iv[i];}_a1 U pp_f_s0T(U m){_cJ}_a8 _bD{U r[32],pv,rhs;}pp_f_gf_t;_a1 U _0X(pp_f_gf_t*g,U m,U v){v&=1;for(int i=31;i>=0;i--){U bm=1u<<(U)i;if(m&bm){if(g->pv&bm){m^=g->r[i];v^=(g->rhs>>(U)i)&1;}else{g->r[i]=m;g->pv|=bm;if(v)g->rhs|=bm;Y 1u;}}}Y v==0;}_a1 u64 _1H(U d,U x,U tgt,U y){if(!_xm(d,x)||!_xm(tgt,y))Y 0ULL;pp_f_gf_t g;g.pv=0;g.rhs=0;U cx=(d^x)>>1,cy=(tgt^y)>>1;for(int b=0;b<31;b++){U bm=1u<<(U)b;if(x&bm)if(!_0X(&g,bm,(cx>>(U)b)&1))Y 0ULL;if(y&bm)if(!_0X(&g,pp_f_s0T(bm),(cy>>(U)b)&1))Y 0ULL;}Y 1ULL<<(32u-_xj(g.pv));}_a1 u64 _09(U d12,U d11){U tgt=0u-d11,cnt=0,bv=0;u64 sum=0ULL;while(cnt<16384){U cin=0,cur_x=0,nbm=0;for(int b=0;b<32;b++){U db=(d12>>(U)b)&1,xb=db^cin,bit=1u<<(U)b;cur_x|=xb<<(U)b;if(xb==0)cin=db&cin;else{nbm|=bit;cin=(bv>>(U)b)&1;}}cnt++;U y=s0(cur_x);if(_xm(tgt,y))sum+=_1H(d12,cur_x,tgt,y);U avail=nbm&~bv;if(!avail)break;U hi=0;_aH bv=(bv&(hi-1u))|hi;}Y sum;}_a1 u64 _08(U d11,U d10){U tgt=0u-d10,cnt=0,bv=0;u64 sum=0ULL;while(cnt<65536){U cin=0,cur_y=0,cur_x=0,nbm=0;for(int b=0;b<32;b++){U db=(tgt>>(U)b)&1,yb=db^cin,bit=1u<<(U)b;cur_y|=yb<<(U)b;if(yb)cur_x^=_0Y[b];if(yb==0)cin=db&cin;else{nbm|=bit;cin=(bv>>(U)b)&1;}}cnt++;if(_xm(d11,cur_x))sum+=_1H(d11,cur_x,tgt,cur_y);U avail=nbm&~bv;if(!avail)break;U hi=0;_aH bv=(bv&(hi-1u))|hi;}Y sum;}LN U pp_search_d15_d11_w16(U d14_ref){U d16=_0w,x16=0u-d16,x15=s0(x16),sx16=s1(x16);U _xL=0,_s=_bF,found15=0;_F(m15,PP_CAP_D15){U cd15=_xg(x15,m15);if(!_xc(0u,cd15,x15,0u-d14_ref))_a2;U w0=_xk(0u);if(!found15||w0<_s){_s=w0;_xL=cd15;found15=1;}}if(!found15)Y 0u;pp_f_init_inv_s0();U d10_u[8];U n_d10=0;if(!_xc(0u,_xL,x15,0u-d14_ref))Y 0u;U f_nv26=_xa(1u<<26);_F(m,8){if(!_xc(0u,_xL,x15,0u-_Z8[m]))Y 0u;U wm=_xk(0u),d10m=_K4-_x5(wm,_xL);if(((d10m>>8)^(d10m>>7))&1)d10m=_K4-_x5(wm^f_nv26,_xL);U dup=0;_F(q,n_d10)if(d10_u[q]==d10m){dup=1;break;}if(!dup&&n_d10<8)d10_u[n_d10++]=d10m;}U _7=0,_V=0,best_ps=99,found11=0;u64 _yV=0ULL,_y1=0ULL;_F(m11,PP_CAP_D11){U cd11=0u-_xg(sx16,m11);if(!_xG(d16,x16,0u-_xL,0u-cd11))_a2;U cw16=_xk(0u);u64 sf12=0ULL,sf11=0ULL;_F(j,8)sf12+=_09(_Z7[j],cd11);_F(k,n_d10)sf11+=_08(cd11,d10_u[k]);u64 sc0=sf12*sf11;u64 dsc=sc0;_F(sgn,2){U pd11=sgn?(cd11-0x00001000u):(cd11+0x00001000u);U pw16=cw16^0x00200000u;if(_xQ(pw16,d16)!=(0u-_xL)||_x5(pw16,d16)!=(0u-pd11))_a2;u64 pf12=0ULL,pf11=0ULL;_F(j,8)pf12+=_09(_Z7[j],pd11);_F(k,n_d10)pf11+=_08(pd11,d10_u[k]);if(sc0+pf12*pf11>dsc)dsc=sc0+pf12*pf11;}U ps=_xj(s0(0u-cd11));if(!found11||dsc>_yV||(dsc==_yV&&sc0>_y1)||(dsc==_yV&&sc0==_y1&&ps<best_ps)){_yV=dsc;_y1=sc0;best_ps=ps;_7=cd11;_V=cw16;found11=1;}}if(!found11)Y 0u;(_a4)_xG(d16,x16,0u-_xL,0u-_7);U avoid=_J4|_J1;U bad_v[32],nb=0,nh=0;_F(b,32){if((_xy.pv&(1u<<b))!=0)_a2;U v=_xa(1u<<b);if((v&avoid)!=0)_a2;if(_yU(_V,v)){if(nh<6)_xR[nh++]=v;}else if(nb<32){bad_v[nb++]=v;}}for(U i=0;i<nb&&nh<6;i++){for(U j=i+1u;j<nb&&nh<6;j++){U v=bad_v[i]^bad_v[j];if(_yU(_V,v))_xR[nh++]=v;}}if(nh<6)Y 0u;_F(i,6)for(U j=i+1u;j<6;j++){if(_xR[j]<_xR[i]){U t=_xR[i];_xR[i]=_xR[j];_xR[j]=t;}}_L1=_xL;g_pre_dw11=_7;_M0=_V;g_pre_w15_l=_s;_1u=_s;_a7 U q_xor[4]={0u,0x00200000u,0x00008000u,0x00208000u};_F(qi,4){U _0l=_V^q_xor[qi],cand_d11=0u-_x5(_0l,d16);U okq=(_xQ(_0l,d16)==(0u-_xL))?1u:0u;for(U k=0;k<6&&okq;k++)if(!_yU(_0l,_xR[k]))okq=0;_Yg[qi]=okq?cand_d11:_7;_Yh[qi]=okq?_0l:_V;}_2i[0]=_xL;_2i[1]=_xL;_xC=0;_ya=0;_0K=0;_y0=0;_F(qi,4)_Yh[4u+qi]=_Yh[qi];if(_xc(0u,_xL,x15,0u-d14_ref)){U pv15=_xy.pv,v1_10=_xa(1u<<10),v1_19=_xa(1u<<19);U v1_12=_xa(1u<<12),v1_26=_xa(1u<<26);U v1_6=_xa(1u<<6),v1_13=_xa(1u<<13);U v1_0=_xa(1u<<0),v1_2=_xa(1u<<2);U v1_8=_xa(1u<<8),v1_20=_xa(1u<<20);U v1_24=_xa(1u<<24);U d10_ref=_K4-_x5(_s,_xL);for(U m15=0;m15<PP_CAP_D15&&!_xC;m15++){U d2=_xg(x15,m15);if(d2==_xL)_a2;U er11_d=(0u-d2)-(0u-_xL);if((er11_d&0x0FFFFFFFu)!=0)_a2;if(!_xc(0u,d2,x15,0u-d14_ref))_a2;if(_xy.pv!=pv15)_a2;U w2=_xk(0u);if(((w2^_s)&0x0000FFFFu)!=0)_a2;if(((_K4-_x5(w2,d2))^d10_ref)&0x000007FFu)_a2;if(_xa(1u<<10)!=v1_10||_xa(1u<<19)!=v1_19||_xa(1u<<12)!=v1_12||_xa(1u<<26)!=v1_26||_xa(1u<<6)!=v1_6||_xa(1u<<13)!=v1_13||_xa(1u<<0)!=v1_0||_xa(1u<<2)!=v1_2||_xa(1u<<8)!=v1_8||_xa(1u<<20)!=v1_20||_xa(1u<<24)!=v1_24)_a2;if(!_xG(d16,x16,0u-d2,0u-_7))_a2;U cw16_2=_xk(0u),w16_q2[4];U ok_all=1;for(U qi=0;qi<4&&ok_all;qi++){U tw=cw16_2^q_xor[qi];if(_xQ(tw,d16)!=(0u-d2))ok_all=0;U td11=0u-_x5(tw,d16),_0k=4;_F(qj,4)if(_Yg[qj]==td11){_0k=qj;break;}if(_0k==4){ok_all=0;break;}for(U k=0;k<6&&ok_all;k++)if(!_yU(tw,_xR[k]))ok_all=0;for(U hm=0;hm<64&&ok_all;hm++){U hv=0;_F(hb,6)if((hm>>hb)&1)hv^=_xR[hb];if((tw^hv)==_Yh[_0k])ok_all=0;}if(ok_all)w16_q2[_0k]=tw;}if(!ok_all)_a2;_2i[1]=d2;_ya=w2^_s;_0K=er11_d;_y0=er11_d>>28;_F(qi,4)_Yh[4u+qi]=w16_q2[qi];_xC=1;}}Y 1u;}LN U pp_search_fam0_and_k32_fb32(U imgs[8]){U dk=_K4,x16=0u-_0w,x15=s0(x16),sx15=s0(x15);U n_lo=0;_F(m,PP_CAP_FAM0_MASK){U dm=0u-_xg(sx15,m),lo=dm&0x001FFFFFu,fi=n_lo;_F(j,n_lo)if(_xE[j]==lo){fi=j;break;}if(fi==n_lo){_xE[n_lo]=lo;_ye[n_lo]=1;n_lo++;}else _ye[fi]++;}_F(i,n_lo)for(U j=i+1u;j<n_lo;j++){if(_xE[j]<_xE[i]){U tv=_xE[i];_xE[i]=_xE[j];_xE[j]=tv;U tc=_ye[i];_ye[i]=_ye[j];_ye[j]=tc;}}_19();U ts_n[32],ts_p[32],nt_n=0,nt_p=0;_F(i,4)_F(j,8){U tn=0u-_Z7[i]-imgs[j],tp=0u-_Z7[4u+i]-imgs[j];U dup=0;_F(k,nt_n)if(ts_n[k]==tn)dup=1;if(!dup&&nt_n<32)ts_n[nt_n++]=tn;dup=0;_F(k,nt_p)if(ts_p[k]==tp)dup=1;if(!dup&&nt_p<32)ts_p[nt_p++]=tp;}U found_f=0,chosen_x14=0,_2q=0,_D=0;for(U li=0;li<n_lo&&li<PP_CAP_FAM0_COSET&&!found_f;li++){if(_ye[li]!=8)_a2;U lo=_xE[li],nc=0,dms[8];for(U m=0;m<PP_CAP_FAM0_MASK&&nc<8;m++){U dm=0u-_xg(sx15,m);if((dm&0x001FFFFFu)==lo)dms[nc++]=dm;}if(nc!=8)_a2;_F(i,8)for(U j=i+1u;j<8;j++){if(dms[j]<dms[i]){U t=dms[i];dms[i]=dms[j];dms[j]=t;}}U d5r=dms[7],pos[PP_CAP_X14_POS],np=0,bm=1,ds=d5r;for(U b=0;b<30&&np<PP_CAP_X14_POS;b++,bm<<=1,ds>>=1){if((ds&3u)==1)pos[np++]=bm<<1;}for(U pi=0;pi<np&&!found_f;pi++)for(U pj=pi+1u;pj<np&&!found_f;pj++){U cx14=d5r+pos[pi]+pos[pj];if(_xj(cx14)!=10)_a2;U cok=1;_F(m,8)if(!_xm(dms[m],cx14)){cok=0;break;}if(!cok)_a2;U sx14=s0(cx14);if(_xj(sx14)!=10)_a2;U all_ok=1,pv0=0,fx0=0;for(U md=0;md<_1J&&all_ok;md++){U cd13=_xg(sx14,md);for(U m=0;m<8&&all_ok;m++){if(!_xc(0u,dms[m],cx14,0u-cd13)){all_ok=0;break;}if((32u-_xj(_xy.pv))!=13){all_ok=0;break;}if(md==0&&m==0){pv0=_xy.pv;U uvv0=0;_1B(&fx0,&uvv0);}else if(_xy.pv!=pv0){all_ok=0;break;}}}if(!all_ok)_a2;U cand_x13=0,best_nd=0,best_px=99;_F(mid,PP_CAP_X13_SCAN){U y=0xFFC00000u|(mid<<13),cn=0,cp=0;_F(k,nt_n)if(_xm(ts_n[k],y))cn++;_F(k,nt_p)if(_xm(ts_p[k],y))cp++;if(cn<2||cp<2)_a2;U cx=pp_s0_inv(y),nd=0,px=_xj(cx);_F(md,_1J){U cd=_xg(sx14,md);if(!_xm(cd,cx))_a2;U ok_n=0,ok_p=0;for(U j=0;j<8&&!(ok_n&ok_p);j++){if(!ok_n&&_xc(0u,cd,cx,0u-_Z7[2]-imgs[j])&&(32u-_xj(_xy.pv))==4)ok_n=1;if(!ok_p&&_xc(0u,cd,cx,0u-_Z7[6]-imgs[j])&&(32u-_xj(_xy.pv))==4)ok_p=1;}if(ok_n||ok_p)nd++;}if(nd>best_nd||(nd==best_nd&&px<best_px)){best_nd=nd;best_px=px;cand_x13=cx;}}if(cand_x13!=0&&best_nd>=32){_F(m,8){_Z8[m]=dms[m];_02[m]=0u-dms[m];}chosen_x14=cx14;_2q=fx0;_D=cand_x13;found_f=1;}}}if(!found_f)Y 0u;g_pre_dw14=_Z8[0];g_pre_dw5=_02[0];_01=_Z8[0];_1j=(_Z8[1]-_Z8[0])>>21;_1i=(_Z8[2]-_Z8[0])>>21;_1h=(_Z8[4]-_Z8[0])>>21;g_pre_x14_c1=chosen_x14;g_pre_f14_c1_fx=_2q;g_pre_x13_f=_D;_F(m,8)g_pre_d14_off_hi[m]=(_Z8[0]-_Z8[m])>>21;if(!pp_search_d15_d11_w16(_Z8[0]))Y 0u;if(!_xc(0u,_L1,x15,0u-_Z8[0]))Y 0u;U nv0=_xa(1u<<0),nv2=_xa(1u<<2);U nv6=_xa(1u<<6),nv8=_xa(1u<<8);U nv10=_xa(1u<<10),nv12=_xa(1u<<12);U nv13=_xa(1u<<13),nv19=_xa(1u<<19);U nv20=_xa(1u<<20),nv24=_xa(1u<<24);U nv26=_xa(1u<<26);_0x=nv0^nv2;_0N=nv6^nv12;_0M=nv8^nv20;_0E=nv10^nv19;_0D=nv12^nv26;_0C=nv13;_yZ=nv24^nv26;U f15_w0=_1u;_F(m,8){if(!_xc(0u,_L1,x15,0u-_Z8[m]))Y 0u;U wm=_xk(0u),d10m=dk-_x5(wm,_L1);_2h[m]=(wm^f15_w0)^((((d10m>>8)^(d10m>>7))&1)?nv26:0u);}if(_xC){U f15_w2=f15_w0^_ya;for(U m=0;m<8&&_xC;m++){if(!_xc(0u,_2i[1],x15,0u-_Z8[m])){_xC=0;break;}U wm2=_xk(0u),d10m2=dk-_x5(wm2,_2i[1]);U w0x2=(wm2^f15_w2)^((((d10m2>>8)^(d10m2>>7))&1)?nv26:0u);if(w0x2!=_2h[m])_xC=0;}}if(_y0!=1)_xC=0;{U _m_wb=f15_w0|_0x;if((_m_wb&0x00000002u)!=0)Y 0u;if((_m_wb&0x00000008u)!=0)Y 0u;if((_m_wb&0x00000020u)!=0)Y 0u;if((_m_wb&0x00000040u)!=0)Y 0u;_m_wb|=_0N;if((_m_wb&0x00000080u)!=0)Y 0u;if((_m_wb&0x00000100u)!=0)Y 0u;_m_wb|=_0M;if((_m_wb&0x00000200u)!=0)Y 0u;if((_m_wb&0x00000400u)!=0)Y 0u;_m_wb|=_0E;if((_m_wb&0x00000800u)!=0)Y 0u;_m_wb|=_0D;if((_m_wb&0x00002000u)!=0)Y 0u;_m_wb|=_0C;if((_m_wb&0x00008000u)!=0)Y 0u;if(_xC)_m_wb|=_ya;if((_m_wb&0x00040000u)!=0)Y 0u;_m_wb|=_2h[1];if((_m_wb&0x00400000u)!=0)Y 0u;_m_wb|=_2h[2];if((_m_wb&0x01000000u)!=0)Y 0u;_m_wb|=_yZ|_2h[4];if((_m_wb&0x40000000u)!=0)Y 0u;}g_pre_dw10=dk-_x5(f15_w0^_2h[0],_L1);U sx14=s0(chosen_x14),nn=0,np_d=0;_F(md,_1J){U cd=_xg(sx14,md);if(!_xm(cd,_D))_a2;U cn4=0,cp4=0;_F(i,4)_F(j,8){if(_xc(0u,cd,_D,0u-_Z7[i]-imgs[j])&&(32u-_xj(_xy.pv))==4)cn4++;if(_xc(0u,cd,_D,0u-_Z7[4u+i]-imgs[j])&&(32u-_xj(_xy.pv))==4)cp4++;}if(cn4==8&&nn<64)_1o[nn++]=cd;if(cp4==8&&np_d<64)_0I[np_d++]=cd;}if(nn<16||np_d<16)Y 0u;U uvv_all[64],all_cd[64],n_all=0,u_or=0,u_and=_bF;for(U i=0;i<nn&&n_all<32;i++)all_cd[n_all++]=_1o[i];for(U i=0;i<np_d&&n_all<64;i++)all_cd[n_all++]=_0I[i];_ax if(!_xc(0u,_Z8[0],chosen_x14,0u-all_cd[i]))Y 0u;uvv_all[i]=(~_xk(0u))&_2q;u_or|=uvv_all[i];u_and&=uvv_all[i];}U u_var=u_or^u_and,split_mask=0,d5r=_Z8[7];for(U b=0;b<32&&!split_mask;b++){U bm=1u<<b;if((u_var&bm)==0)_a2;U c1=0;_F(i,n_all)if(uvv_all[i]&bm)c1++;if(c1!=32)_a2;U c1n=0,c0n=0,h0[32],nh0=0;_ax if(uvv_all[i]&bm){if(i<32)c1n++;}else{if(i<32)c0n++;if(nh0<32)h0[nh0++]=d5r+all_cd[i];}}if(c1n!=16||c0n!=16||nh0!=32)_a2;U hor=0,hand=_bF;_ax if((uvv_all[i]&bm)==0){hor|=uvv_all[i];hand&=uvv_all[i];}}U hvar=hor^hand;if(_xj(hvar)!=5)_a2;U all_ok_uv=1;_F(tb,32){if((hvar&(1u<<tb))==0)_a2;U tc=0;_F(i,n_all)if((uvv_all[i]&bm)==0&&(uvv_all[i]&(1u<<tb)))tc++;if(tc!=16){all_ok_uv=0;break;}}U closed=all_ok_uv;if(closed){U _0g=1;for(U i=0;i<n_all&&_0g;i++){if((uvv_all[i]&bm)!=0)_a2;U sg=(i>=32)?1u:0u;if(!_xc(0u,_Z8[0],chosen_x14,0u-all_cd[i])){_0g=0;break;}U w=_xk(0u);U id0=((w>>23)^(w>>12))&1;_dc _aI if(((uvv_all[i]>>4)&1)!=u4)_0g=0;}if(_0g){for(U i=0;i<32&&closed;i++){for(U j=i+1u;j<32&&closed;j++){U v=h0[0]^h0[i]^h0[j],hit=0;_F(q,32)if(h0[q]==v){hit=1;break;}if(!hit)closed=0;}}if(closed)split_mask=bm;}}}if(!split_mask)Y 0u;U raw_d13[32],n_raw=0;for(U i=0;i<n_all&&n_raw<32;i++){if((uvv_all[i]&split_mask)==0)raw_d13[n_raw++]=all_cd[i];}if(n_raw!=32)Y 0u;U placed=0;_F(i,32){U cd=raw_d13[i],sg=0;_F(q,np_d)if(_0I[q]==cd){sg=1;break;}if(!_xc(0u,_Z8[0],chosen_x14,0u-cd))Y 0u;U w=_xk(0u);U id0=((w>>23)^(w>>12))&1;_dc _aI U b2=((((~w)&_2q)>>19)^u4)&1;U k=id0|(u4<<1)|(sg<<2)|(c9<<3)|(b2<<4);_Z6[k]=cd;placed|=(1u<<k);}if(placed!=_bF)Y 0u;_aJ U uvv00=(~_xk(0u))&_2q;if((uvv00>>4)&1){_F(k,32)if(k<(k^2u)){U t=_Z6[k];_Z6[k]=_Z6[k^2u];_Z6[k^2u]=t;}}_aJ uvv00=(~_xk(0u))&_2q;if((uvv00>>19)&1){_F(k,16){U t=_Z6[k];_Z6[k]=_Z6[k^16u];_Z6[k^16u]=t;}}_L2=_Z6[0];_1A=_Z6[1]^_Z6[0];_1z=_Z6[2]^_Z6[0];_1y=_Z6[4]^_Z6[0];_1x=_Z6[8]^_Z6[0];_1w=_Z6[16]^_Z6[0];g_pre_dw13_0=_Z6[0];g_pre_dw13_1=_Z6[1];g_pre_dw13_2=_Z6[2];g_pre_dw13_3=_Z6[3];_F(m,8){if(!_xc(0u,_Z8[m],chosen_x14,0u-_Z6[0]))Y 0u;U fx=0,uvv=0;_1B(&fx,&uvv);_Zb[m]=uvv;}g_pre_f14_c1_uvv=_Zb[0];g_pre_uvv0=_Zb[0];_1g=_Zb[1]^_Zb[0];_1f=_Zb[2]^_Zb[0];_1e=_Zb[4]^_Zb[0];U fb0=0,g0=0,g1=0,g2=0,g3=0,g4=0;if(!_1Z(_Z6[0],_Z7[2],_D,&fb0,&g0,&g1,&g2,&g3,&g4))Y 0u;g_pre_f13_g0=g0;g_pre_f13_g1=g1;g_pre_f13_g2=g2;g_pre_f13_g3=g3;g_pre_f13_g4=g4;U f13_n0=0,f13_n1=0,f13_n2=0,f13_n3=0;_F(di,4){_F(j,8){U tgt=0u-imgs[j]-_Z7[di];if(_xc(0u,_Z6[0],_D,tgt)&&(32u-_xj(_xy.pv))==4){U w=_xk(0u);if(di==0)f13_n0=w;else if(di==1)f13_n1=w;else if(di==2)f13_n2=w;else f13_n3=w;break;}}}_J3=f13_n0^f13_n2;_Y2=f13_n1^f13_n2;_J8=(f13_n1^f13_n3)^_J3;_K1=_J3^_J8;_L7=0;_F(k,32){U is_p=(k>>2)&1,d13=_Z6[k],d12_ref=_Z7[is_p?6u:2u];U base=0,found=0;for(U j=0;j<8&&!found;j++){U T=0u-imgs[j]-d12_ref,dd=d13^(d13<<1),dt=T^(T<<1);U zq[64],uq[64];zq[0]=0;uq[0]=0;_L init={d13&1,1u,T&1,1u};if(!_0v(dd,dt,&init,zq,1u,uq,1u))_a2;_L stk[64];U sp=0;stk[sp++]=init;for(U _dfs=0;_dfs<PP_CAP_FB32_DFS&&sp>0&&!found&&_L7<PP_CAP_FB32_DFS;_dfs++){_L7++;_L cur=stk[--sp];if(cur.zm==_bF){if(cur.um==_bF&&_xm(d13,cur.zv)&&_xm(T,s0(cur.zv))&&_xc(0u,d13,cur.zv,T)){base=_xk(0u);found=1;}_a2;}U p=pp_ctz32(~cur.zm),b=1u<<p;_L r0={cur.zv,cur.zm|b,cur.uv,cur.um};zq[0]=p;if(_0v(dd,dt,&r0,zq,1u,uq,0u)&&sp<64)stk[sp++]=r0;_L r1={cur.zv|b,cur.zm|b,cur.uv,cur.um};zq[0]=p;if(_0v(dd,dt,&r1,zq,1u,uq,0u)&&sp<64)stk[sp++]=r1;}}if(!found)Y 0u;U d_off=is_p?4u:0u,xh0=is_p?_J8:_K1,xh1=is_p?_K1:_J8;U d_want[4]={_Z7[d_off+2u],_Z7[d_off+0u],_Z7[d_off+1u],_Z7[d_off+3u]};U c_base=base,c_ok=0;for(U m=0;m<8&&!c_ok;m++){_aK U cand=base^dx,cnt=0;_F(grp,2){U wb=cand^(grp?_Y2:0u);U offs[3]={0u,_J3,grp?xh1:xh0};U dia=is_p?(grp?5u:6u):(grp?1u:2u);U dib=is_p?(grp?7u:4u):(grp?3u:0u);_F(s,3){U y=_xQ(wb^offs[s],d13);_F(j,8){if((y+_Z7[dia]+imgs[j])==0)cnt++;if((y+_Z7[dib]+imgs[j])==0)cnt++;}}}if(cnt==8){c_base=cand;c_ok=1;}}if(!c_ok){for(U m=0;m<8&&!c_ok;m++){_aK U cand=base^dx,hit=0;_F(grp,2){U wb=cand^(grp?_Y2:0u);U offs[3]={0u,_J3,grp?xh1:xh0};U dia=is_p?(grp?5u:6u):(grp?1u:2u);U dib=is_p?(grp?7u:4u):(grp?3u:0u);_F(s,3){U y=_xQ(wb^offs[s],d13);_F(j,8){if((y+_Z7[dia]+imgs[j])==0)hit++;if((y+_Z7[dib]+imgs[j])==0)hit++;}}}if(hit>=6){c_base=cand;c_ok=1;}}}(_a4)d_want;U cb=c_ok?c_base:base;if(cb&1)cb^=g0;U want_b2=((k>>3)^(k>>4))&1;if(((cb>>2)&1)!=want_b2)cb^=g1;_Za[k]=cb;}_0L=_Za[0];g_pre_f13_b1=_Za[1];g_pre_f13_b2=_Za[2];g_pre_f13_b3=_Za[3];_1c=_Za[0];_1E=_Za[1]^_Za[0];_1R=_Za[2]^_Za[0];_1Q=_Za[4]^_Za[0];_1P=_Za[8]^_Za[0];_1O=_Za[16]^_Za[0];Y 1u;}LN U _0H(_a7 U u[6],U ae0,U ae1,U*og1,U*og0,u64*oeff,U*onz){
    if(_Zx>=_xr){*og1=0;*og0=0;*oeff=0ULL;*onz=0;Y 0u;}
    _Zx++;
    U dk=_K4,w17=_K9,w16_ref=_M0,k17=_a0[17];
    U A16=u[0],AL15=u[1],EL16=u[2],EL15=u[3],ER14=u[4],AL14=u[5];
    U AR15=AL15^_J0,AR14=AL14^dk,ER16=EL16^_J1,ER15=EL15^_J6,EL14=ER14^_J5;
    U A17_0=ae0+w17,E17_0=ae1+w17,a17s=A17_0-S0(A16);
    U T1L=a17s-MAJ(A16,AL15,AL14),T1R=a17s-MAJ(A16,AR15,AR14);
    U AL13=E17_0-T1L,AR13=E17_0-T1R;
    U EL13=T1L-S1(EL16)-CH(EL16,EL15,EL14)-(k17+w17);
    U ER13=T1R-S1(ER16)-CH(ER16,ER15,ER14)-(k17+w17+dk);
    u64 tot=0ULL; U sg1=0u,sg0=0u,nz=0u;
    _F(ti,8u){
        U wb=_Yh[ti],s1v=0u,s0v=0u;
        _F(m,64u){
            U w=wb; _F(b,6u)if((m>>b)&1u)w^=_xR[b];
            U dd=w-w16_ref,aL=A16+dd,eL=EL16+dd,eR=ER16+dd;
            U t1L=EL13+S1(eL)+CH(eL,EL15,EL14)+k17;
            U t1R=ER13+S1(eR)+CH(eR,ER15,ER14)+k17+dk;
            U caL=t1L+S0(aL)+MAJ(aL,AL15,AL14),caR=t1R+S0(aL)+MAJ(aL,AR15,AR14);
            U ceL=AL13+t1L,ceR=AR13+t1R;
            if(caL!=caR||ceL!=ceR)_a2;
            U g1=0u,g0=0u;
            pp_cnt_both(caL,ceL,aL&_J4,_J4,_L4,_L5,&g1,&g0);
            if(g1+g0)nz++;
            s1v+=g1; s0v+=g0;
        }
        sg1+=s1v; sg0+=s0v;
        tot+=((u64)s1v<<16)+31457ULL*(u64)s0v;
    }
    *og1=sg1;*og0=sg0;*onz=nz;*oeff=tot;
    Y 1u;
}
LN _a4 pp_top_insert(_a7 _8*s,U*ntop){
    for(U i=0;i<*ntop;i++){if(_xF[i].ae0==s->ae0&&_xF[i].ae1==s->ae1){if(s->eff>_xF[i].eff)_xF[i]=*s;Y;}}
    if(*ntop<_1a){_xF[(*ntop)++]=*s;}
    else{U wi=0;for(U i=1;i<_1a;i++)if(_xF[i].eff<_xF[wi].eff)wi=i;if(s->eff>_xF[wi].eff)_xF[wi]=*s;}
}
LN U pp_search_b5_k20(_a4){
    /* Lock EL16[15]=0 (cm[2]|=0x8000u) and keep all 5 outer u4 bits free -> free_tot=127 exact */
    U cm[6]={_J4,_J0,_J1|0x00008000u,_J6,_J2,0u};
    U cv[6]={_L6,_K7,_J2&~0x00008000u,_K8,_J2,0u};
    U nf=0u;
    _F(i,6u){_F(b,32u){U bit=1u<<b;if((cm[i]&bit)==0u&&!(i==4u&&(bit&PP_U4_OUTER_BITS))){g_pp_du[nf]=i;g_pp_db[nf]=b;nf++;}}}
    if(nf<=122u)Y 0u;
    U k_need=nf-122u;
    u64 seed_iv=((u64)_xA[2]<<32)|(u64)_xA[3];
    seed_iv^=((u64)_K4<<32)^(u64)_K9^((u64)_M0<<16);
    U ntop=0u;
    for(U rid=0u;rid<PP_CAP_K20_RESTARTS&&_Zx<_xr;rid++){
        u64 rng=seed_iv^((u64)(rid+1u)*0x9e3779b97f4a7c15ULL);
        U cur_u[6],best_u[6];
        _F(i,6u){cur_u[i]=((U)_x8(&rng)&~cm[i])|cv[i];best_u[i]=cur_u[i];}
        U _3=(U)_x8(&rng),_2=(U)_x8(&rng),_T=_3,_S=_2,bg1=0u,bg0=0u,bnz=0u;
        u64 _r=0ULL,_6=0ULL;
        (_a4)_0H(cur_u,_3,_2,&bg1,&bg0,&_r,&bnz);_6=_r;
        u64 T_q=(7200000ULL<<16)>>(rid&3u);
        for(U step=0u;step<PP_CAP_K20_STEPS&&_Zx<_xr;step++){
            if(step==1000u){_F(i,6u)cur_u[i]=best_u[i];_3=_T;_2=_S;_r=_6;T_q=640000ULL<<16;}
            U nu[6];_F(i,6u)nu[i]=cur_u[i];
            U na0=_3,na1=_2,mv=(U)(_x8(&rng)%100u);
            if(mv<55u){U j=(U)(_x8(&rng)%nf);nu[g_pp_du[j]]^=1u<<g_pp_db[j];}
            else if(mv<73u)na0^=1u<<(_x8(&rng)&31u);
            else if(mv<91u)na1^=1u<<(_x8(&rng)&31u);
            else{U b=(U)(_x8(&rng)&31u);na0^=1u<<b;na1^=1u<<b;}
            U ng1=0u,ng0=0u,nnz=0u;u64 neff=0ULL;
            (_a4)_0H(nu,na0,na1,&ng1,&ng0,&neff,&nnz);
            u64 ur=_x8(&rng)>>32;
            if(neff>=_r||(_r>0ULL&&pp_accept_int(_r-neff,T_q,ur))){
                {_F(i,6u)cur_u[i]=nu[i];} _3=na0;_2=na1;_r=neff;
                if(neff>_6){_6=neff;bg1=ng1;bg0=ng0;bnz=nnz;_F(i,6u)best_u[i]=nu[i];_T=na0;_S=na1;}
            }
            T_q=(T_q*64800ULL)>>16;
        }
        _8 rec;_F(i,6u)rec.u[i]=best_u[i];
        rec.ae0=_T;rec.ae1=_S;rec.g1=bg1;rec.g0=bg0;rec.nz=bnz;rec.eff=_6;
        pp_top_insert(&rec,&ntop);
    }
    if(ntop==0u)Y 0u;
    _F(i,ntop)for(U j=i+1u;j<ntop;j++){if(_xF[j].eff>_xF[i].eff){_8 t=_xF[i];_xF[i]=_xF[j];_xF[j]=t;}}
    u64 _0V=0ULL;U _T=_xF[0].ae0,_S=_xF[0].ae1;
    U best_pm[6],best_pv[6],tg1=0u,tg0=0u,tnz=0u;
    _F(i,6u){best_pm[i]=cm[i];best_pv[i]=cv[i];}
    U n_pk=(ntop<4u)?ntop:4u;
    for(U pi=0u;pi<n_pk&&_Zx<_xr;pi++){
        _8*pk=&_xF[pi];U cu[192],cb[192];u64 cs[192];
        _F(j,nf){cu[j]=g_pp_du[j];cb[j]=g_pp_db[j];U tmp[6];_F(i,6u)tmp[i]=pk->u[i];tmp[cu[j]]^=1u<<cb[j];u64 ev=0ULL;(_a4)_0H(tmp,pk->ae0,pk->ae1,&tg1,&tg0,&ev,&tnz);cs[j]=(pk->eff>ev)?(pk->eff-ev):0ULL;}
        _F(i,nf)for(U j=i+1u;j<nf;j++){if(cs[j]>cs[i]){u64 tv=cs[i];cs[i]=cs[j];cs[j]=tv;U ti=cu[i];cu[i]=cu[j];cu[j]=ti;U tb=cb[i];cb[i]=cb[j];cb[j]=tb;}}
        U pool_n=(nf<64u)?nf:64u,cur_pm[6],cur_pv[6],used[64];
        _F(i,6u){cur_pm[i]=cm[i];cur_pv[i]=cv[i];}
        _F(j,64u)used[j]=0u;
        for(U st=0u;st<k_need&&_Zx<_xr;st++){
            U bj=pool_n,bpol=0u;u64 best_sum=0ULL;
            for(U j=0u;j<pool_n&&_Zx<_xr;j++){
                if(used[j])_a2;
                U bit=1u<<cb[j],pol=(pk->u[cu[j]]&bit)?1u:0u;
                U tm[6],tv[6];_F(i,6u){tm[i]=cur_pm[i];tv[i]=cur_pv[i];}
                tm[cu[j]]|=bit;if(pol)tv[cu[j]]|=bit;
                u64 sum_e=0ULL;
                for(U ci=0u;ci<PP_CAP_K20_GNC&&_Zx<_xr;ci++){
                    u64 crng=seed_iv^((u64)(ci+1u)*0x94d049bb133111ebULL)^(u64)st;
                    U su[6];_F(i,6u)su[i]=((U)_x8(&crng)&~tm[i])|tv[i];
                    _aL sum_e+=ev;
                }
                if(bj==pool_n||sum_e>best_sum){best_sum=sum_e;bj=j;bpol=pol;}
            }
            if(bj==pool_n)break;
            used[bj]=1u;U bit=1u<<cb[bj];cur_pm[cu[bj]]|=bit;if(bpol)cur_pv[cu[bj]]|=bit;
        }
        u64 pe=0ULL;
        for(U ci=0u;ci<PP_CAP_K20_POP&&_Zx<_xr;ci++){
            u64 crng=seed_iv^((u64)(ci+1u)*0xbf58476d1ce4e5b9ULL);
            U su[6];_F(i,6u)su[i]=((U)_x8(&crng)&~cur_pm[i])|cur_pv[i];
            _aL pe+=ev;
        }
        if(pe>=_0V){_0V=pe;_T=pk->ae0;_S=pk->ae1;_F(i,6u){best_pm[i]=cur_pm[i];best_pv[i]=cur_pv[i];}}
    }
    U bcm[6]={_J4,_J0,_J1,_J6,_J2,0u};
    U km[6],kv[6],free_tot=0u;
    _F(i,6u){km[i]=best_pm[i]&~bcm[i];kv[i]=best_pv[i]&km[i];}
    km[2]|=0x00008000u;kv[2]&=~0x00008000u;
    _F(i,6u)free_tot+=32u-_xj(bcm[i]|km[i]);
    if((km[4]&PP_U4_OUTER_BITS)!=0u||free_tot!=127u)Y 0u;
    _M3=_T;_M4=_S;_M5=km[0];_M6=km[1];_M7=km[2];_M8=km[3];_M9=km[4];_N0=km[5];
    _N1=kv[0];_N2=kv[1];_N3=kv[2];_N4=kv[3];_N5=kv[4];_N6=kv[5];
    _N7=~(bcm[0]|km[0]);_N8=~(bcm[1]|km[1]);_N9=~(bcm[2]|km[2]);
    _P0=~(bcm[3]|km[3]);_P1=~(bcm[4]|km[4]|PP_U4_OUTER_BITS);_P2=~(bcm[5]|km[5]);
    _M2=free_tot;Y 1u;
}
static void v26_load_wvecs(void);
LN U preprocess_select_path_and_witness(_a4){U imgs[8];_Zx=0;if(!pp_search_dk())Y 0u;if(!pp_search_core())Y 0u;if(!_16(imgs))Y 0u;_P3=imgs[0];_P4=imgs[1];_P5=imgs[2];_P6=imgs[3];_P7=imgs[4];_P8=imgs[5];_P9=imgs[6];_R0=imgs[7];if(!pp_search_fam0_and_k32_fb32(imgs))Y 0u;if(!pp_search_b5_k20())Y 0u;v26_load_wvecs();Y 1u;}
_2g(R41_CORE_BANK>=64u,"R41_CORE_BANK min");
_2g((R41_BL_BITS==512u&&R41_BL_MASK==511u)||(R41_BL_BITS==1024u&&R41_BL_MASK==1023u)||(R41_BL_BITS==2048u&&R41_BL_MASK==2047u),"Bloom ab=9/10/11");
_2g((R41_HT_BITS&(R41_HT_BITS-1u))==0u,"HT power of two");
_2g(R41_BL_STAGES==20u,"Expected 20-stage Bloom");
_a8 _bD{u8 v;}w_u1_t;_a8 _bD{u8 v;}w_u8_t;_a8 _bD{U v;}w_u32_t;_a8 _bD{u64 v;}w_u64_t;_a8 _bD{U AL9,AR9,AL8,AR8,AL7,AR7;U EL12,ER12,EL11,ER11;_b8 U T1_9_Lb,T1_9_Rb,CE9_Lb,CE9_Rb;U EL10_b,ER10_b;U w15,w14,w13;U t4;U kz0,kz1,kz2,kz3;u16 d13_id;u8 uw,d15_id;}f13_surv_t;_a1 f13_surv_t _Zs;_a1 U _Zt[8]={0u},_Zu[8]={0u},_Zv=0,_ZB=0,_Zw=0;
static union { U mrg[8192]; w_u32_t y9[8192]; } g_shared_8k A32;
#define _Y9 g_shared_8k.y9
#define g_mrg_buf g_shared_8k.mrg
_a1 w_u32_t _Ya[2u*P1_S3_ROOT_CAP]A32;_a1 w_u32_t _ZA[P1_CAP_R10_SOL]A32;_a1 w_u64_t _2u[64]A32;_a1 w_u64_t _2v[64]A32;_a1 w_u8_t _2r[64]A32;_a1 U _yf=0;
#ifndef P1_CAP_W7_SOLS
#define P1_CAP_W7_SOLS 2048u
#endif
#define R41_M_MAX          4096u
#define R41_N_DRAWS        4096u
#define R41_MRG_SIZE       8192u
#define R41_K_BITS         23u
#define R41_K_MASK         ((1u << R41_K_BITS) - 1u)
#define R41_LO_BITS        10u
#define R41_LO_MASK        ((1u << R41_LO_BITS) - 1u)
#define R41_KEY23_SENT_MRG  0x01fffffeu
#define R41_KEY23_SENT_ORIG 0x00800000u
#define M3_QHI             0xe0000000u
#define M3_S1M             0x039c0070u
#define M3_S0M             0x38070380u
#define M3_OV0             0x20000000u
#define M3_W17             0x00387c00u
#define M3_W19             0x3b800e00u
#define M3_W21             0x07cefff3u
#define M3_W23             0xfe0e5000u
#define M3_S1W24           0x77001c00u
#define M3_S0W15           0x1dc03800u
#define M3_W24             (M3_W17 << 1u)
#define W15Z_M_W15         0xfff00000u
#define W15Z_M_W17         0x003ffffeu
#define W15Z_M_W19         0xffffcfffu
#define W15Z_M_W21         0xffcfffffu
#define W15Z_M_W23         0xffffff00u
#define W15Z_M_W24         0x007ffffcu
#define W15Z_M_S0W15       0x1ffffffcu
#ifndef R41_P2_G_MAC_HI
#define R41_P2_G_MAC_HI    (1ULL << 40u)
#endif
#ifndef R41_P2_G_MAC_LO
#define R41_P2_G_MAC_LO    512428528976ULL
#endif

_a1 U g_c_A40[R41_MAX_CORES]A32;
#define R41_PAY_BYTES 52u
#define R41_PAY_W256 6656u
_2g(R41_MAX_CORES*R41_PAY_BYTES==R41_PAY_W256*32u,"pay w256");_a8 _bD{U w[8];}pw256_t;_2g(sizeof(pw256_t)==32u,"w256 sz");_a1 pw256_t g_c_pay[R41_PAY_W256]A32;_a1 U _xM[8],_xS[16],g_rep_wr7,g_rep_wr8,g_rep_wr9;_a1 u16 _0R=0;AI _a4 pay_rd_w256(U idx,U v[13]){if(idx>=R41_MAX_CORES){_F(i,13)v[i]=0u;Y;}U wi=idx*13u,w0=wi>>3u,s=wi&7u;pw256_t a=g_c_pay[w0],b=g_c_pay[w0+1u],c={{0}};if(s>=4u&&w0+2u<R41_PAY_W256)c=g_c_pay[w0+2u];U x[24];_F(i,8){x[i]=a.w[i];x[i+8]=b.w[i];x[i+16]=c.w[i];}U s4=s&4u,s2=s&2u,s1=s&1u;_F(i,20)x[i]=s4?x[i+4]:x[i];_F(i,14)x[i]=s2?x[i+2]:x[i];_F(i,13)v[i]=s1?x[i+1]:x[i];}AI _a4 pay_wr_w256(U idx,_a7 U v[13]){if(idx>=R41_MAX_CORES)Y;U wi=idx*13u,w0=wi>>3u,s=wi&7u;pw256_t a=g_c_pay[w0],b=g_c_pay[w0+1u],c={{0}};if(s>=4u&&w0+2u<R41_PAY_W256)c=g_c_pay[w0+2u];U x[24],y[24];b1 m[24];_F(i,8){x[i]=a.w[i];x[i+8]=b.w[i];x[i+16]=c.w[i];}_F(i,24){y[i]=(i<13u)?v[i]:0u;m[i]=(i<13u);}U s1=s&1u,s2=s&2u,s4=s&4u;for(U i=13u;i>0u;i--){y[i]=s1?y[i-1]:y[i];m[i]=s1?m[i-1]:m[i];}y[0]=s1?0u:y[0];m[0]=s1?0:m[0];for(U i=15u;i>1u;i--){y[i]=s2?y[i-2]:y[i];m[i]=s2?m[i-2]:m[i];}y[0]=s2?0u:y[0];m[0]=s2?0:m[0];y[1]=s2?0u:y[1];m[1]=s2?0:m[1];for(U i=19u;i>3u;i--){y[i]=s4?y[i-4]:y[i];m[i]=s4?m[i-4]:m[i];}_F(i,4){y[i]=s4?0u:y[i];m[i]=s4?0:m[i];}_F(i,20)x[i]=m[i]?y[i]:x[i];_F(i,8){a.w[i]=x[i];b.w[i]=x[i+8];c.w[i]=x[i+16];}g_c_pay[w0]=a;g_c_pay[w0+1u]=b;if(s>=4u&&w0+2u<R41_PAY_W256)g_c_pay[w0+2u]=c;}AI U w14_pack_17(U w14){U id0=((w14>>12)^(w14>>23))&1u;Y (w14&0x7Fu)|(((w14>>10)&1u)<<7)|(((w14>>12)&1u)<<8)|(((w14>>13)&1u)<<9)|(((w14>>16)&1u)<<10)|(((w14>>19)&1u)<<11)|(((w14>>26)&1u)<<12)|(((w14>>27)&1u)<<13)|(((w14>>28)&1u)<<14)|(((w14>>30)&1u)<<15)|(id0<<16);}AI U w14_unpack_17(U p17,u16 d13_id){U b4=(p17>>4)&1u,b10=(p17>>7)&1u,b12=(p17>>8)&1u,b13=(p17>>9)&1u,b16=(p17>>10)&1u;U b26=(p17>>12)&1u,b27=(p17>>13)&1u,b30=(p17>>15)&1u,id0=(p17>>16)&1u;U fm0=((U)d13_id>>5)&1u,fm1=((U)d13_id>>6)&1u,fm2=((U)d13_id>>7)&1u;U w=(p17&0x7Fu)|(b10<<10)|(b12<<12)|(b13<<13)|(b16<<16)|(((p17>>11)&1u)<<19)|(b26<<26)|(b27<<27)|(((p17>>14)&1u)<<28)|(b30<<30);w|=(1u<<8)|(1u<<11)|(1u<<14)|(((b12&(b13^1u))?0u:(b16^1u))<<17)|((fm0^1u)<<20)|((b12^fm1^fm2^id0)<<21)|((fm1^1u)<<22)|((b12^id0)<<23)|((fm2^1u)<<24)|((b10^id0^1u)<<25)|((b10^id0^b30^b26^1u)<<29)|((b27^b10^(b4^1u)^b30^b26^1u)<<31);Y w;}AI U pay_pack_52b(U*d,U kz0,U kz1,U kz2,U kz3,u8 wid,u16 d13_id,u8 uw,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15){U p17=w14_pack_17(wl14);if(w14_unpack_17(p17,d13_id)!=wl14)Y 0u;d[0]=kz0;d[1]=kz1;d[2]=kz2;d[3]=(kz3&0x03FFFFFFu)|(((U)wid&7u)<<26)|((p17&7u)<<29);d[4]=((U)d13_id&0x7FFu)|(((U)uw&0x1Fu)<<11)|(((p17>>3)&0x3FFFu)<<16);d[5]=wl7;d[6]=wl8;d[7]=wl9;d[8]=wl10;d[9]=wl11;d[10]=wl12;d[11]=wl13;d[12]=wl15;Y 1u;}AI _a4 pay_unpack_52b(_a7 U*q,U*kz0,U*kz1,U*kz2,U*kz3,u8*wid,u16*d13_id,u8*uw,U wl[9]){*kz0=q[0];*kz1=q[1];*kz2=q[2];*kz3=q[3]&0x03FFFFFFu;*wid=(u8)((q[3]>>26)&7u);*d13_id=(u16)(q[4]&0x7FFu);*uw=(u8)((q[4]>>11)&0x1Fu);U p17=((q[3]>>29)&7u)|(((q[4]>>16)&0x3FFFu)<<3);wl[0]=q[5];wl[1]=q[6];wl[2]=q[7];wl[3]=q[8];wl[4]=q[9];wl[5]=q[10];wl[6]=q[11];wl[7]=w14_unpack_17(p17,*d13_id);wl[8]=q[12];}

extern void independent_uniform_random256(U out[8]);
static U g_c_orig[R41_M_MAX]A32;
static U g_c_sorted[R41_M_MAX]A32;
static U g_d_orig[R41_N_DRAWS]A32;
static U g_d_buf[R41_N_DRAWS]A32;
static U g_b0_w[16];
static U g_rnd[8];
static U g_p2_n_replay_m;
static U g_p1_dup_win=0u;
static U g_p1_1x_win=0u;
typedef struct { U w17, w19, w21, w23, w25, s1w24, s1w25, s1w27, s0w15, s0w17, s0w19, s0w21, s0w23, s0w24, s0w25; } lin15_t;
typedef struct { U a15, b15, c15, e15, f15, g15, a16_b0, e16_b0, c26, c28, c29, w14, c_r16, c_r17, c_r18, ef15_x, ab15_x; lin15_t lin_batch; } v10_bh_t;
typedef struct { U w15_0, a16_0, e16_0, xab16_lo, xef16_lo, s1_lo, s0_lo, e17_base, a17_base, e17_q0, a17_q0, c_r17_h, c_r18_h, c_r19_h, c_r22_h, c26_h, c28_h, c29_h, c30_h, c31_h; lin15_t lin0; } v10_sh_t;

static inline U bool_pm_pow2(uint32_t x, uint32_t tz, uint32_t is_sub) {
    uint32_t xb = (x >> tz) & 1u;
    uint32_t out = x ^ (1u << tz);
    uint32_t c = xb ^ (is_sub & 1u);
    for (uint32_t i = tz + 1u; i < 31u; i++) {
        uint32_t xi = (x >> i) & 1u;
        out ^= c << i;
        c = (xi ^ (is_sub & 1u)) & c;
    }
    if (tz < 31u) {
        out ^= c << 31u;
    }
    return out;
}

/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x21a4c3 (2,204,867) (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 31 (NOT/const/shift free). */
static inline U bcmp_lt_fp_mac(uint32_t v) {
    uint32_t b = (~(v >> 0u)) & 1u;
    b = (~(((v >> 1u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 2u)) & 1u) & b; b = ((~(v >> 3u)) & 1u) & b; b = ((~(v >> 4u)) & 1u) & b;
    b = ((~(v >> 5u)) & 1u) & b; b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u; b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 8u)) & 1u) & b;
    b = ((~(v >> 9u)) & 1u) & b; b = (~(((v >> 10u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 11u)) & 1u) & b; b = ((~(v >> 12u)) & 1u) & b;
    b = (~(((v >> 13u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 14u)) & 1u) & b; b = (~(((v >> 15u) & 1u) & ((~b) & 1u))) & 1u; b = (~(((v >> 16u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 17u)) & 1u) & b; b = ((~(v >> 18u)) & 1u) & b; b = ((~(v >> 19u)) & 1u) & b; b = ((~(v >> 20u)) & 1u) & b;
    b = (~(((v >> 21u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 22u)) & 1u) & b; b = ((~(v >> 23u)) & 1u) & b; b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b; b = ((~(v >> 26u)) & 1u) & b; b = ((~(v >> 27u)) & 1u) & b; b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b; b = ((~(v >> 30u)) & 1u) & b; b = ((~(v >> 31u)) & 1u) & b;
    return (uint32_t)b;
}

/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x1b63 (7,011) (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 31 (NOT/const/shift free). */
static inline U bcmp_lt_match_mac(uint32_t v) {
    uint32_t b = (~(v >> 0u)) & 1u;
    b = (~(((v >> 1u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 2u)) & 1u) & b; b = ((~(v >> 3u)) & 1u) & b; b = ((~(v >> 4u)) & 1u) & b;
    b = (~(((v >> 5u) & 1u) & ((~b) & 1u))) & 1u; b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 7u)) & 1u) & b; b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 9u) & 1u) & ((~b) & 1u))) & 1u; b = ((~(v >> 10u)) & 1u) & b; b = (~(((v >> 11u) & 1u) & ((~b) & 1u))) & 1u; b = (~(((v >> 12u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 13u)) & 1u) & b; b = ((~(v >> 14u)) & 1u) & b; b = ((~(v >> 15u)) & 1u) & b; b = ((~(v >> 16u)) & 1u) & b;
    b = ((~(v >> 17u)) & 1u) & b; b = ((~(v >> 18u)) & 1u) & b; b = ((~(v >> 19u)) & 1u) & b; b = ((~(v >> 20u)) & 1u) & b;
    b = ((~(v >> 21u)) & 1u) & b; b = ((~(v >> 22u)) & 1u) & b; b = ((~(v >> 23u)) & 1u) & b; b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b; b = ((~(v >> 26u)) & 1u) & b; b = ((~(v >> 27u)) & 1u) & b; b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b; b = ((~(v >> 30u)) & 1u) & b; b = ((~(v >> 31u)) & 1u) & b;
    return (uint32_t)b;
}

/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x10 (16) (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 27 (NOT/const/shift free). */
static inline U bcmp_lt_f5_mac(uint32_t v) {
    uint32_t b = (~(v >> 4u)) & 1u;
    b = ((~(v >> 5u)) & 1u) & b; b = ((~(v >> 6u)) & 1u) & b; b = ((~(v >> 7u)) & 1u) & b; b = ((~(v >> 8u)) & 1u) & b;
    b = ((~(v >> 9u)) & 1u) & b; b = ((~(v >> 10u)) & 1u) & b; b = ((~(v >> 11u)) & 1u) & b; b = ((~(v >> 12u)) & 1u) & b;
    b = ((~(v >> 13u)) & 1u) & b; b = ((~(v >> 14u)) & 1u) & b; b = ((~(v >> 15u)) & 1u) & b; b = ((~(v >> 16u)) & 1u) & b;
    b = ((~(v >> 17u)) & 1u) & b; b = ((~(v >> 18u)) & 1u) & b; b = ((~(v >> 19u)) & 1u) & b; b = ((~(v >> 20u)) & 1u) & b;
    b = ((~(v >> 21u)) & 1u) & b; b = ((~(v >> 22u)) & 1u) & b; b = ((~(v >> 23u)) & 1u) & b; b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b; b = ((~(v >> 26u)) & 1u) & b; b = ((~(v >> 27u)) & 1u) & b; b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b; b = ((~(v >> 30u)) & 1u) & b; b = ((~(v >> 31u)) & 1u) & b;
    return (uint32_t)b;
}

static inline U bool_add32_const(uint32_t x, uint32_t k, uint32_t tz) {
    uint32_t lo = x & ((1u << tz) - 1u);
    uint32_t out = lo | ((((x >> tz) & 1u) ^ 1u) << tz);
    uint32_t c = (x >> tz) & 1u;
    for (uint32_t i = tz + 1u; i < 31u; i++) {
        uint32_t xi = (x >> i) & 1u;
        uint32_t ki = (k >> i) & 1u;
        out |= (xi ^ ki ^ c) << i;
        c = ki ? (xi | c) : (xi & c);
    }
    if (tz < 31u) {
        out |= (((x >> 31u) ^ (k >> 31u) ^ c) & 1u) << 31u;
    }
    return out;
}

static inline U bool_addW(uint32_t x, uint32_t y, uint32_t W) {
    uint32_t s = 0u, c = 0u;
    for (uint32_t i = 0u; i < W; i++) {
        uint32_t xi = (x >> i) & 1u, yi = (y >> i) & 1u;
        s |= (xi ^ yi ^ c) << i;
        c = (xi & yi) | ((xi ^ yi) & c);
    }
    return s;
}

AI _a4 bool_csa3(U x, U y, U z, U *so, U *co) {
    U t = x ^ y; *so = t ^ z; *co = (((x & y) | (t & z)) & 0x7fffffffu) << 1u;
}
AI _a4 bool_csak3(U h, U w, U kv, U *so, U *co) {
    *so = h ^ w ^ kv; *co = (((kv & (h | w)) | ((~kv) & (h & w))) & 0x7fffffffu) << 1u;
}
/* Exact x + y where y is statically zero outside compile-time constant mask (0 g for skipped low/zero bits). */
static inline U bool_add_y_masked_const(uint32_t x, uint32_t y, uint32_t mask) {
    uint32_t sum = 0u, c = 0u, started = 0u;
    for (uint32_t i = 0u; i < 32u; i++) {
        uint32_t xi = (x >> i) & 1u, yi = (y >> i) & 1u, mi = (mask >> i) & 1u;
        if (!started) {
            if (!mi) { sum |= xi << i; continue; }
            started = 1u;
            sum |= (xi ^ yi) << i;
            if (i < 31u) { c = xi & yi; }
        } else if (i == 31u) {
            sum |= (mi ? (xi ^ yi ^ c) : (xi ^ c)) << i;
        } else if (mi) {
            uint32_t t = xi ^ yi;
            sum |= (t ^ c) << i;
            c = (xi & yi) | (t & c);
        } else {
            sum |= (xi ^ c) << i;
            c = xi & c;
        }
    }
    return sum;
}
/* CSA-K specialized for w24 (W15Z_M_W24=0x007ffffcu, K24=0x983e5152u): FA=42 g + CPA=128 g = 170 g exact (-34 g/dr vs v22b). */
static inline U bool_csak32_w24_masked(uint32_t h, uint32_t w, uint32_t kv) {
    uint32_t s = 0u, c = 0u;
    for (uint32_t i = 0u; i < 32u; i++) {
        uint32_t hi = (h >> i) & 1u, wi = (w >> i) & 1u, ki = (kv >> i) & 1u, mi = (W15Z_M_W24 >> i) & 1u;
        if (!mi) {
            s |= (hi ^ ki) << i;
            if (i < 31u) { c |= (ki ? hi : 0u) << (i + 1u); }
        } else {
            s |= (hi ^ wi ^ ki) << i;
            if (i < 31u) { c |= (ki ? (hi | wi) : (hi & wi)) << (i + 1u); }
        }
    }
    return bool_add_y_masked_const(s, c, (0x983e5152u | W15Z_M_W24) << 1u);
}

/* Folded r=40 low-23-bit a0 with Wallace9 CSA tree on W=23 (758 CSA + 94 CPA = 852 g; +276 = 1,128 g/dr exact, 2 HAs on w24[1:0]==0) */
static inline U bool_r40_a0_lo23_folded(uint32_t a, uint32_t b, uint32_t xbc,
                                                uint32_t e, uint32_t f, uint32_t g, uint32_t h,
                                                uint32_t w38, uint32_t w33, uint32_t s0w25, uint32_t w24) {
    uint32_t mask = R41_K_MASK;
    uint32_t x0 = s1(w38) & mask, x1 = w33 & mask, x2 = s0w25 & mask;
    uint32_t x3 = w24 & mask,     x4 = h & mask,   x5 = S1(e) & mask;
    uint32_t x6 = CH(e, f, g) & mask, x7 = S0(a) & mask;
    uint32_t x8 = (b ^ ((a ^ b) & xbc)) & mask; /* reuses r39 xab = b^c (69 g exact!) */
    uint32_t _x, _t, s0a, c0a, s1a, c1a, s2a, c2a, s3a, c3a, s4a, c4a, s5a, c5a, s6a, c6a;
    #define W9_FA(A, B, C, S, CO) do { _x=(A)^(B); _t=(A)&(B); (S)=_x^(C); (CO)=((_t|(_x&(C)))<<1u)&mask; } while (0)
    /* Level 1 (67 FAs + 2 HAs since x3=w24 has bits 0 and 1 == 0: 330 g exact, -6 g vs 764, -3 g/dr vs v22b): 9 -> 6 */
    W9_FA(x0, x1, x2, s0a, c0a);
    {
        uint32_t s1_h = (x4 ^ x5) & 3u, c1_h = ((x4 & x5) & 3u) << 1u;
        W9_FA(x3 & ~3u, x4 & ~3u, x5 & ~3u, s1a, c1a);
        s1a |= s1_h; c1a |= c1_h;
    }
    W9_FA(x6, x7, x8, s2a, c2a);
    /* Level 2 (45 FAs, 219 g): 6 -> 4 */
    W9_FA(s0a, s1a, s2a, s3a, c3a);
    W9_FA(c0a, c1a, c2a, s4a, c4a);
    /* Level 3 (22 FAs, 107 g): 4 -> 3 */
    W9_FA(s3a, s4a, c3a, s5a, c5a);
    /* Level 4 (21 FAs, 102 g): 3 -> 2 (c6a bits 0..2 are 0) */
    W9_FA(s5a, c5a, c4a, s6a, c6a);
    #undef W9_FA
    /* Final 20-bit CPA starting at bit 3 (HA + 18*FA + XOR3 = 94 g) */
    return (s6a & 7u) | ((bool_addW(s6a >> 3u, c6a >> 3u, 20u)) << 3u);
}

static inline void xor_cas_sort_k23(U *pa, U *pb) {
    U a = *pa, b = *pb;
    U a22 = (a >> 22u) & 1u, b22 = (b >> 22u) & 1u;
    U x = (a ^ b) & 0x003fffffu;
    U cl = (((a >> 10u) & 0xfffu) > ((b >> 10u) & 0xfffu)) ? 1u : 0u; /* lowered reusing x: 34g borrow */
    U sw = a22 ^ ((b22 ^ cl) & (a22 ^ cl));
    U m = x & (0u - sw);
    *pa = ((a & 0x003fffffu) | ((a22 & b22) << 22u)) ^ m;
    *pb = ((b & 0x003fffffu) | ((a22 | b22) << 22u)) ^ m;
}
static inline void xor_cas_mrg_k25(U *pa, U *pb) {
    U a = *pa, b = *pb;
    U a24 = (a >> 24u) & 1u, b24 = (b >> 24u) & 1u;
    U x = (a ^ b) & 0x00ffffffu;
    U cl = (((a >> 11u) & 0x1fffu) > ((b >> 11u) & 0x1fffu)) ? 1u : 0u; /* lowered reusing x: 37g borrow */
    U sw = a24 ^ ((b24 ^ cl) & (a24 ^ cl));
    U m = x & (0u - sw);
    *pa = ((a & 0x00ffffffu) | ((a24 & b24) << 24u)) ^ m;
    *pb = ((b & 0x00ffffffu) | ((a24 | b24) << 24u)) ^ m;
}
static inline void xor_cas_mrg_k25_st0(U *pa, U *pb) {
    U a = *pa, b = *pb; /* b has is_invalid=0 identically in Stage-0 */
    U a24 = (a >> 24u) & 1u;
    U x = (a ^ b) & 0x00ffffffu;
    U cl = (((a >> 11u) & 0x1fffu) > ((b >> 11u) & 0x1fffu)) ? 1u : 0u; /* lowered reusing x: 37g borrow */
    U sw = a24 | cl;
    U m = x & (0u - sw);
    *pa = (a & 0x00ffffffu) ^ m;
    *pb = ((b & 0x00ffffffu) | (a24 << 24u)) ^ m;
}
AI void batcher_green16_sort_k23(U g) {
    #define OP(i, j) xor_cas_sort_k23(&g_d_buf[g + (i)], &g_d_buf[g + (j)])
    OP(0,1);OP(2,3);OP(4,5);OP(6,7);OP(8,9);OP(10,11);OP(12,13);OP(14,15);
    OP(0,2);OP(1,3);OP(4,6);OP(5,7);OP(8,10);OP(9,11);OP(12,14);OP(13,15);
    OP(0,4);OP(1,5);OP(2,6);OP(3,7);OP(8,12);OP(9,13);OP(10,14);OP(11,15);
    OP(0,8);OP(1,9);OP(2,10);OP(3,11);OP(4,12);OP(5,13);OP(6,14);OP(7,15);
    OP(5,10);OP(6,9);OP(3,12);OP(13,14);OP(7,11);OP(1,2);OP(4,8);OP(1,4);
    OP(7,13);OP(2,8);OP(11,14);OP(2,4);OP(5,6);OP(9,10);OP(11,13);OP(3,8);
    OP(7,12);OP(6,8);OP(10,12);OP(3,5);OP(7,9);OP(3,4);OP(5,6);OP(7,8);
    OP(9,10);OP(11,12);OP(6,7);OP(8,9);
    #undef OP
}
/* Compact tiled-16 U=16/8 Batcher sort/merge: exact 138,495 sort / 49,153 merge CEs, minimal .text, zero ptr params. */
#define BCAS_SRT(idx, K) xor_cas_sort_k23(&g_d_buf[(idx)], &g_d_buf[(idx) + (K)])
#define BCAS_MRG(idx, K) xor_cas_mrg_k25(&g_mrg_buf[(idx)], &g_mrg_buf[(idx) + (K)])
#define BCAS_ST0(idx, K) xor_cas_mrg_k25_st0(&g_mrg_buf[(idx)], &g_mrg_buf[(idx) + (K)])
#define CU1(M, B, K) M((B), (K))
#define CU2(M, B, K) do { CU1(M,(B),(K)); CU1(M,(B)+1u,(K)); } while (0)
#define CU4(M, B, K) do { CU2(M,(B),(K)); CU2(M,(B)+2u,(K)); } while (0)
#define CU8(M, B, K) do { CU4(M,(B),(K)); CU4(M,(B)+4u,(K)); } while (0)
#define T16_K4_I(M,B) CU4(M,(B)+4u,4u)
#define T16_K4_B(M,B) CU4(M,(B)+12u,4u)
#define T16_K2_I(M,B) do { CU2(M,(B)+2u,2u); CU2(M,(B)+6u,2u); CU2(M,(B)+10u,2u); } while (0)
#define T16_K2_B(M,B) CU2(M,(B)+14u,2u)
#define T16_K1_I(M,B) do { CU1(M,(B)+1u,1u); CU1(M,(B)+3u,1u); CU1(M,(B)+5u,1u); CU1(M,(B)+7u,1u); CU1(M,(B)+9u,1u); CU1(M,(B)+11u,1u); CU1(M,(B)+13u,1u); } while (0)
#define T16_K1_B(M,B) CU1(M,(B)+15u,1u)
/* Exact narrow-width Boolean loop-counter primitives (collision-gates-v3: AND/OR/XOR=1, NOT/const/shift=0). */
static inline U bool_inc_n(U x, U w) {
    U out = x ^ 1u, c = x & 1u;
    for (U i = 1u; i < w - 1u; i++) { U xi = (x >> i) & 1u; out ^= c << i; c &= xi; }
    out ^= c << (w - 1u);
    return out & ((1u << w) - 1u);
}
static inline U bool_dec_n(U x, U w) {
    U out = x ^ 1u, br = (~x) & 1u;
    for (U i = 1u; i < w - 1u; i++) { U xi = (x >> i) & 1u; out ^= br << i; br &= (~xi) & 1u; }
    out ^= br << (w - 1u);
    return out & ((1u << w) - 1u);
}
static inline U bool_add_n(U a, U b, U w) {
    U s = ((a ^ b) & 1u), c = (a & b) & 1u;
    for (U i = 1u; i < w - 1u; i++) {
        U ai = (a >> i) & 1u, bi = (b >> i) & 1u, t = ai ^ bi;
        s |= (t ^ c) << i;
        c = (ai & bi) | (t & c);
    }
    s |= (((a >> (w - 1u)) ^ (b >> (w - 1u)) ^ c) & 1u) << (w - 1u);
    return s;
}
static inline U bool_sub_n(U a, U b, U w) {
    U s = ((a ^ b) & 1u), br = ((~a) & b) & 1u;
    for (U i = 1u; i < w - 1u; i++) {
        U ai = (a >> i) & 1u, bi = (b >> i) & 1u, d = ai ^ bi;
        s |= (d ^ br) << i;
        br = br ^ (d & (bi ^ br));
    }
    s |= (((a >> (w - 1u)) ^ (b >> (w - 1u)) ^ br) & 1u) << (w - 1u);
    return s;
}
static inline U bool_lt_n(U a, U b, U w) {
    U br = ((~a) & b) & 1u;
    for (U i = 1u; i < w; i++) {
        U ai = (a >> i) & 1u, bi = (b >> i) & 1u, d = ai ^ bi;
        br = br ^ (d & (bi ^ br));
    }
    return br;
}
static inline U bool_eq_n(U a, U b, U w) {
    U df = (a ^ b) & ((1u << w) - 1u), z = 0u;
    for (U i = 0u; i < w; i++) { z |= (df >> i) & 1u; }
    return z ^ 1u;
}
static inline U bool_nz_n(U a, U w) {
    U z = 0u;
    for (U i = 0u; i < w; i++) { z |= (a >> i) & 1u; }
    return z;
}
static inline U bool_sel_n(U cond, U a, U b, U w) {
    U m = (0u - (cond & 1u)) & ((1u << w) - 1u);
    return b ^ ((a ^ b) & m);
}
static void batcher_sort_4096_d23(void) {
    /* Narrow loop counters scaled by >>4 (shift<<4 is 0 g wiring) + disjoint-bit addition (0 g OR32):
     * g4:8b (0..255), pi:4b (0..7), gh:9b (0..256), kh:9b (0..128), sh/limh:9b, th/bh:8b. */
    U g4 = 0u, pi = 0u, p_hi = 1u;
    for (;;) {
        batcher_green16_sort_k23(g4 << 4u);
        if (g4 == 255u) { break; }
        g4 = bool_inc_n(g4, 8u);
    }
    for (pi = 0u; pi < 8u; pi = bool_inc_n(pi, 4u), p_hi <<= 1u) {
        U blk_hi = p_hi << 1u;
        U blim_hi = bool_dec_n(blk_hi, 9u);
        U gh;
        for (gh = 0u; gh < 256u; gh = bool_add_n(gh, blk_hi, 9u)) {
            U g = gh << 4u, kh = p_hi;
            while (bool_nz_n(kh, 8u)) {
                U k = kh << 4u, lim_hi = bool_sub_n(blk_hi, kh, 9u), step_hi = kh << 1u;
                U sh = bool_sel_n(bool_eq_n(kh, p_hi, 9u), 0u, kh, 9u);
                while (bool_lt_n(sh, lim_hi, 9u)) {
                    U gs = g + (sh << 4u), th = 0u; /* disjoint: g is mult of 2p, sh<<4 < 2p */
                    while (bool_lt_n(th, kh, 8u)) {
                        U gst = gs + (th << 4u); /* disjoint: s is mult of 2k, t < k */
                        CU8(BCAS_SRT, gst, k); CU8(BCAS_SRT, gst + 8u, k); /* disjoint bit 3 */
                        th = bool_inc_n(th, 8u);
                    }
                    sh = bool_add_n(sh, step_hi, 9u);
                }
                kh >>= 1u;
            }
            U bh;
            for (bh = 0u; bool_lt_n(bh, blim_hi, 8u); bh = bool_inc_n(bh, 8u)) { CU8(BCAS_SRT, (g + (bh << 4u)) + 8u, 8u); }
            for (bh = 0u; bool_lt_n(bh, blim_hi, 8u); bh = bool_inc_n(bh, 8u)) { U gb = g + (bh << 4u); T16_K4_I(BCAS_SRT, gb); T16_K4_B(BCAS_SRT, gb); } T16_K4_I(BCAS_SRT, g + (blim_hi << 4u));
            for (bh = 0u; bool_lt_n(bh, blim_hi, 8u); bh = bool_inc_n(bh, 8u)) { U gb = g + (bh << 4u); T16_K2_I(BCAS_SRT, gb); T16_K2_B(BCAS_SRT, gb); } T16_K2_I(BCAS_SRT, g + (blim_hi << 4u));
            for (bh = 0u; bool_lt_n(bh, blim_hi, 8u); bh = bool_inc_n(bh, 8u)) { U gb = g + (bh << 4u); T16_K1_I(BCAS_SRT, gb); T16_K1_B(BCAS_SRT, gb); } T16_K1_I(BCAS_SRT, g + (blim_hi << 4u));
        }
    }
}
static void batcher_sort_4096_c25(void) {
    U p, k, b, j, i;
    for (p = 1u; p < 4096u; p <<= 1u) {
        U pm = p << 1u;
        for (k = p; k > 0u; k >>= 1u) {
            U j0 = (k == p) ? 0u : k, st = k << 1u;
            for (b = 0u; b < 4096u; b += pm) for (j = j0; j + k < pm; j += st) for (i = 0u; i < k; i++) xor_cas_mrg_k25(&g_c_sorted[b+j+i], &g_c_sorted[b+j+i+k]);
        }
    }
}
static void batcher_merge_4096_4096_k25(void) {
    /* Narrow 10-bit loop counters scaled by >>3 (st0) or >>4 (k/s/i/b) + disjoint-bit addition (0 g OR32). */
    U i3, kh = 128u, bh;
    for (i3 = 0u; i3 < 512u; i3 = bool_inc_n(i3, 10u)) { CU8(BCAS_ST0, i3 << 3u, 4096u); }
    while (bool_nz_n(kh, 8u)) {
        U k = kh << 4u, lim_hi = bool_sub_n(512u, kh, 10u), step_hi = kh << 1u, sh = kh;
        while (bool_lt_n(sh, lim_hi, 10u)) {
            U s = sh << 4u, ih = 0u;
            while (bool_lt_n(ih, kh, 10u)) {
                U si = s + (ih << 4u); /* disjoint: s is mult of 2k, ih<<4 < k */
                CU8(BCAS_MRG, si, k); CU8(BCAS_MRG, si + 8u, k); /* disjoint bit 3 */
                ih = bool_inc_n(ih, 10u);
            }
            sh = bool_add_n(sh, step_hi, 10u);
        }
        kh >>= 1u;
    }
    for (bh = 0u; bh < 511u; bh = bool_inc_n(bh, 10u)) { CU8(BCAS_MRG, (bh << 4u) + 8u, 8u); }
    for (bh = 0u; bh < 511u; bh = bool_inc_n(bh, 10u)) { U b = bh << 4u; T16_K4_I(BCAS_MRG, b); T16_K4_B(BCAS_MRG, b); } T16_K4_I(BCAS_MRG, 8176u);
    for (bh = 0u; bh < 511u; bh = bool_inc_n(bh, 10u)) { U b = bh << 4u; T16_K2_I(BCAS_MRG, b); T16_K2_B(BCAS_MRG, b); } T16_K2_I(BCAS_MRG, 8176u);
    for (bh = 0u; bh < 511u; bh = bool_inc_n(bh, 10u)) { U b = bh << 4u; T16_K1_I(BCAS_MRG, b); T16_K1_B(BCAS_MRG, b); } T16_K1_I(BCAS_MRG, 8176u);
}
#undef T16_K4_I
#undef T16_K4_B
#undef T16_K2_I
#undef T16_K2_B
#undef T16_K1_I
#undef T16_K1_B

static void phase1_sort_cores(void);
_a1 U _K3=0,_K6=0,_2j[2]={0u,0u};_a1 U _0A=0,_xi=0,_xZ=0;_a1 U _hS=0,_hT=0,_hU=0,_hV=0,_hW=0,_hX=0,_hA=0,_hB=0,_hC=0,_hD=0,_hE=0,_hF=0,_hG=0,_hH=0,_hI=0,_hJ=0,_hK=0,_hL=0,_hM=0,_hN=0,_hO=0,_hP=0,_hQ=0,_hR=0,_hY=0,_hZ=0,_h0a=0,_h0b=0,_h1a=0,_h1b=0,_h2a=0,_h2b=0,_h3a=0,_h3b=0,_h4a=0,_h4b=0,_h5a=0,_h5b=0,_h6a=0,_h6b=0,_h7a=0,_h7b=0,_h8a=0,_h8b=0,_h9a=0,_h9b=0,_h10a=0,_h10b=0,_h11a=0,_h11b=0,_h12a=0,_h12b=0;_a1 u64 _rS=1ULL,_rT=1ULL,_rU=1ULL,_rV=1ULL,_rW=1ULL,_rX=1ULL,_rA=1ULL,_rB=1ULL,_rC=1ULL,_rD=1ULL,_rE=1ULL,_rF=1ULL,_rG=1ULL,_rH=1ULL,_rI=1ULL,_rJ=1ULL,_rK=1ULL,_rL=1ULL,_rM=1ULL,_rN=1ULL,_rO=1ULL,_rP=1ULL,_rQ=1ULL,_rR=1ULL,_rY=1ULL,_rZ=1ULL,_r0a=1ULL,_r0b=1ULL,_r1a=1ULL,_r1b=1ULL,_r2a=1ULL,_r2b=1ULL,_r3a=1ULL,_r3b=1ULL,_r4a=1ULL,_r4b=1ULL,_r5a=1ULL,_r5b=1ULL,_r6a=1ULL,_r6b=1ULL,_r7a=1ULL,_r7b=1ULL,_r8a=1ULL,_r8b=1ULL,_r9a=1ULL,_r9b=1ULL,_r10a=1ULL,_r10b=1ULL,_r11a=1ULL,_r11b=1ULL,_r12a=1ULL,_r12b=1ULL;
#define _R4(c) ((U)((((u64)(c)) + 4095ULL) >> 12u))
AI _a4 _Yb(u64*lo,u64*hi,U*cnt,U cap4096){u64 x=*lo;x=(x>>1)|(x<<63);*lo=x;if(x&1ULL){u64 y=*hi;y=(y>>1)|(y<<63);*hi=y;if(y&1ULL){U h=*cnt+1u;*cnt=h;if(h>=cap4096)_xi=1;}}}AI _a4 r41_ring64x64_init_blk(_a4){_xi=0;_xX=0;_rS=1ULL;_rT=1ULL;_hS=0;_hT=_R4(P1_CAP_HF14_BLK_16M);_rU=1ULL;_rV=1ULL;_hU=0;_hV=_R4(P1_CAP_LO11_BLK_16M);_rW=1ULL;_rX=1ULL;_hW=0;_hX=_R4(P1_CAP_W14J_16M);_rA=1ULL;_rB=1ULL;_hA=0;_hB=_R4(P1_CAP_S12_PRE_ALL_16M);_rC=1ULL;_rD=1ULL;_hC=0;_hD=_R4(P1_CAP_S12_CAR_ALL_16M);_rE=1ULL;_rF=1ULL;_hE=0;_hF=_R4(P1_CAP_S12_K1_2S_16M);_rG=1ULL;_rH=1ULL;_hG=0;_hH=_R4(P1_CAP_S12_K2_2S_16M);_rI=1ULL;_rJ=1ULL;_hI=0;_hJ=_R4(P1_CAP_S12_PK6_16M);_rK=1ULL;_rL=1ULL;_hK=0;_hL=_R4(P1_CAP_S12_MRG_FAST_16M);_rM=1ULL;_rN=1ULL;_hM=0;_hN=_R4(P1_CAP_S12_MRG_U64_16M);_rO=1ULL;_rP=1ULL;_hO=0;_hP=_R4(P1_CAP_S15_BLK_16M);_rQ=1ULL;_rR=1ULL;_hQ=0;_hR=_R4(P1_CAP_S_UF_BLK_16M);_rY=1ULL;_rZ=1ULL;_hY=0;_hZ=_R4(P1_CAP_V26_BL_16M);_r0a=1ULL;_r0b=1ULL;_h0a=0;_h0b=_R4(P1_CAP_V28_PAIR1_16M);_r1a=1ULL;_r1b=1ULL;_h1a=0;_h1b=_R4(P1_CAP_V28_CAR1_16M);_r2a=1ULL;_r2b=1ULL;_h2a=0;_h2b=_R4(P1_CAP_V28_VR8_16M);_r3a=1ULL;_r3b=1ULL;_h3a=0;_h3b=_R4(P1_CAP_V33_WX25_16M);_r4a=1ULL;_r4b=1ULL;_h4a=0;_h4b=_R4(P1_CAP_V33_WX20_16M);_r5a=1ULL;_r5b=1ULL;_h5a=0;_h5b=_R4(P1_CAP_V33_WX16_16M);_r6a=1ULL;_r6b=1ULL;_h6a=0;_h6b=_R4(P1_CAP_V33_WX11_16M);_r7a=1ULL;_r7b=1ULL;_h7a=0;_h7b=_R4(P1_CAP_LO11_B2_16M);_r8a=1ULL;_r8b=1ULL;_h8a=0;_h8b=_R4(P1_CAP_LO11_B6_16M);_r9a=1ULL;_r9b=1ULL;_h9a=0;_h9b=_R4(P1_CAP_W14L_16M);_r10a=1ULL;_r10b=1ULL;_h10a=0;_h10b=_R4(P1_CAP_EQ14_R_16M);_r11a=1ULL;_r11b=1ULL;_h11a=0;_h11b=_R4(P1_CAP_F14_R_16M);_r12a=1ULL;_r12b=1ULL;_h12a=0;_h12b=_R4(P1_CAP_S12_K2_COLD_16M);}
typedef struct{u64 hi,lo;}r41_u128_t;static struct{r41_u128_t r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25;}g_gbl;static b1 g_gbl_ovf=0;AI _a4 gbl_init_all(_a4){g_gbl_ovf=0;g_gbl.r0.hi=44377664785333ULL;g_gbl.r0.lo=16769830525923049472ULL;g_gbl.r1.hi=496674801092ULL;g_gbl.r1.lo=10973266782852427776ULL;g_gbl.r2.hi=2132392884011757ULL;g_gbl.r2.lo=10331548501309607936ULL;g_gbl.r3.hi=29903471744058006ULL;g_gbl.r3.lo=8173453590647078912ULL;g_gbl.r4.hi=17202582603408331ULL;g_gbl.r4.lo=949438213819363328ULL;g_gbl.r5.hi=6679789534046198ULL;g_gbl.r5.lo=4453279323068522496ULL;g_gbl.r6.hi=201115248209084ULL;g_gbl.r6.lo=7086194175846395904ULL;g_gbl.r7.hi=6419306688476ULL;g_gbl.r7.lo=6528002846308024320ULL;g_gbl.r8.hi=95407618435011ULL;g_gbl.r8.lo=4525176474145984512ULL;g_gbl.r9.hi=206045118663ULL;g_gbl.r9.lo=8485802044822908928ULL;g_gbl.r10.hi=2034581607671929ULL;g_gbl.r10.lo=9654082180879519744ULL;g_gbl.r11.hi=3018606983524924ULL;g_gbl.r11.lo=2659077481861693440ULL;g_gbl.r12.hi=4593128190992791ULL;g_gbl.r12.lo=3793474919794630656ULL;g_gbl.r13.hi=7893240283883940ULL;g_gbl.r13.lo=7904347644854730752ULL;g_gbl.r14.hi=7656045458135441ULL;g_gbl.r14.lo=16176835562973425664ULL;g_gbl.r15.hi=1047620005504619ULL;g_gbl.r15.lo=6090520697739292672ULL;g_gbl.r16.hi=301451799900401ULL;g_gbl.r16.lo=7076879145471004672ULL;g_gbl.r17.hi=1525100341664901ULL;g_gbl.r17.lo=17239665513533054976ULL;g_gbl.r18.hi=2035421373222148ULL;g_gbl.r18.lo=18026528974858915840ULL;g_gbl.r19.hi=2799724491826910ULL;g_gbl.r19.lo=9694878705770070016ULL;g_gbl.r20.hi=26182980852485ULL;g_gbl.r20.lo=11702366145616605184ULL;g_gbl.r21.hi=4213078977866ULL;g_gbl.r21.lo=1813033102903300096ULL;g_gbl.r22.hi=444638339907038ULL;g_gbl.r22.lo=471461932677709824ULL;g_gbl.r23.hi=44361136521864ULL;g_gbl.r23.lo=12588722057027915776ULL;g_gbl.r24.hi=81160458522695ULL;g_gbl.r24.lo=2152711851865100288ULL;g_gbl.r25.hi=21027676943796ULL;g_gbl.r25.lo=12669742862363672576ULL;}AI _a4 gbl_sub128(r41_u128_t*r,u64 u){if(r->lo<u){if(!r->hi){g_gbl_ovf=1;r->lo=0ULL;Y;}r->hi--;}r->lo-=u;}AI _a4 gbl_charge_win(_a4){gbl_sub128(&g_gbl.r0,_xi?14246297600ULL:((((u64)_hS)+1ULL)<<12u));gbl_sub128(&g_gbl.r1,_xi?159592448ULL:((((u64)_hU)+1ULL)<<12u));gbl_sub128(&g_gbl.r2,_xi?685051957248ULL:((((u64)_hW)+1ULL)<<12u));gbl_sub128(&g_gbl.r3,_xi?9605202116608ULL:((((u64)_hA)+1ULL)<<12u));gbl_sub128(&g_gbl.r4,_xi?5525188276224ULL:((((u64)_hC)+1ULL)<<12u));gbl_sub128(&g_gbl.r5,_xi?2143878078464ULL:((((u64)_hE)+1ULL)<<12u));gbl_sub128(&g_gbl.r6,_xi?64504475648ULL:((((u64)_hG)+1ULL)<<12u));gbl_sub128(&g_gbl.r7,_xi?2062401536ULL:((((u64)_hI)+1ULL)<<12u));gbl_sub128(&g_gbl.r8,_xi?30592012288ULL:((((u64)_hK)+1ULL)<<12u));gbl_sub128(&g_gbl.r9,_xi?66318336ULL:((((u64)_hM)+1ULL)<<12u));gbl_sub128(&g_gbl.r10,_xi?653099307008ULL:((((u64)_hO)+1ULL)<<12u));gbl_sub128(&g_gbl.r11,_xi?969062170624ULL:((((u64)_hQ)+1ULL)<<12u));gbl_sub128(&g_gbl.r12,_xi?1474293030912ULL:((((u64)_hY)+1ULL)<<12u));gbl_sub128(&g_gbl.r13,_xi?2533238177792ULL:((((u64)_h0a)+1ULL)<<12u));gbl_sub128(&g_gbl.r14,_xi?2458481848320ULL:((((u64)_h1a)+1ULL)<<12u));gbl_sub128(&g_gbl.r15,_xi?336046206976ULL:((((u64)_h2a)+1ULL)<<12u));gbl_sub128(&g_gbl.r16,_xi?96639602688ULL:((((u64)_h3a)+1ULL)<<12u));gbl_sub128(&g_gbl.r17,_xi?489168084992ULL:((((u64)_h4a)+1ULL)<<12u));gbl_sub128(&g_gbl.r18,_xi?653099307008ULL:((((u64)_h5a)+1ULL)<<12u));gbl_sub128(&g_gbl.r19,_xi?898552856576ULL:((((u64)_h6a)+1ULL)<<12u));gbl_sub128(&g_gbl.r20,_xi?8405970944ULL:((((u64)_h7a)+1ULL)<<12u));gbl_sub128(&g_gbl.r21,_xi?1351831552ULL:((((u64)_h8a)+1ULL)<<12u));gbl_sub128(&g_gbl.r22,_xi?142780383232ULL:((((u64)_h9a)+1ULL)<<12u));gbl_sub128(&g_gbl.r23,_xi?14248448000ULL:((((u64)_h10a)+1ULL)<<12u));gbl_sub128(&g_gbl.r24,_xi?26075025408ULL:((((u64)_h11a)+1ULL)<<12u));gbl_sub128(&g_gbl.r25,_xi?6756646912ULL:((((u64)_h12a)+1ULL)<<12u));}AI b1 gbl_ge_mul(r41_u128_t r,u64 slo,u64 shi,U m){u64 nh=0ULL,nl=0ULL;_F(i,m){u64 t=nl+slo;nh+=shi+((t<nl)?1ULL:0ULL);nl=t;}Y(b1)(r.hi>nh||(r.hi==nh&&r.lo>=nl));}LN b1 gbl_check_step(U rs){if(!gbl_ge_mul(g_gbl.r0,6414437586747523072ULL,1109441619633ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r1,5808354891680186368ULL,12416870027ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r2,17321526963587776512ULL,53309822100293ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r3,2971347710692556800ULL,747586793601450ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r4,5096590437485903872ULL,430064565085208ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r5,17635738799503835136ULL,166994738351154ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r6,2021829260154503168ULL,5027881205227ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r7,16765269737444737024ULL,160482667211ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r8,5185984031358976000ULL,2385190460875ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r9,10819022893501906944ULL,5151127966ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r10,4391869454779154432ULL,50864540191798ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r11,1911151320190943232ULL,75465174588123ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r12,14391063493262442496ULL,114828204774819ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r13,9420980664645189632ULL,197331007097098ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r14,865589429455028224ULL,191401136453386ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r15,8914466444054364160ULL,26190500137615ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r16,638090578063523840ULL,7536294997510ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r17,10115532264306638848ULL,38127508541622ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r18,13363384059640676352ULL,50885534330553ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r19,14077430000462594048ULL,69993112295672ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r20,2598402162643959808ULL,654574521312ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r21,12035709475449995264ULL,105326974446ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r22,17536193414771507200ULL,11115958497675ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r23,11382764495295217664ULL,1109028413046ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r24,6971346823285833728ULL,2029011463067ULL,rs))Y 0u;if(!gbl_ge_mul(g_gbl.r25,16918813237728772096ULL,525691923594ULL,rs))Y 0u;Y(b1)!g_gbl_ovf;}
u8 _0Q[128]A32;u8 _0P[128]A32;U _0W=0;_a8 _bD{U a1p,a1q,a2p,a2q;U e1p,e1q,e2p,e2q;U CA1,CA2,CE1,CE2;U rhs;}lsbeq_t;_a8 _bD{U a1_mb,a1_mx,a2_mb,a2_mx;U e1_cb,e1_ce,e2_cb,e2_ce;U ca1,ca2,ce1,ce2,rhs;u64 cur;}_2m;_a8 _bD{U ok,w,cap_hit;}root1_t;_a8 _bD{U _i,_h,_xv,_xw,_O,_I;U _e,_b,_d,_a,_N,_M;U _k,_g,_j,_f,AR8,AL8,ER12,EL12,rhs14;U dba1,dba2,_m,_l;}_c;_a1 _c _Z2;AI u64 _J9(U E_lanes,U O_lanes,U A,U B,U C,U D,U br_m,U ba1,U ba2,U be1,U be2,U u){U p1=A^B,g1=A&B,p2=C^D,g2=C&D;_ca U p_odd=(s0_^br_m)&_a3;U g_sub=((~s0_)&br_m)&_a3;U t1=(k1^g_sub)&_a3;U t2=(k2^((~k1)&g_sub))&_a3;U p_odd32=p_odd|(p_odd<<16);U t1_32=t1|(t1<<16),t2_32=t2|(t2<<16);U is_O=O_lanes&p_odd32;U act=(E_lanes&~p_odd32)|is_O;U u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);U an2=act&~u2,ay2=act&u2;U m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;U nxt_lo=(m00&_a3)|(m11>>16)|((m01<<16)|(m00&0xFFFF0000u));U nxt_hi=(m10&_a3)|(m01>>16)|((m11<<16)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32);if(u==0){nxt=ba1?nxt:((nxt|(nxt>>8))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1))&0xAAAAAAAAAAAAAAAAULL):nxt;}Y nxt;}AI u64 _R3(u64 v_nxt,U A,U B,U C,U D,U br_m,U ba1,U ba2,U be1,U be2,U u){u64 v=v_nxt;if(u==0){{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8)):v;}}U p1=A^B,g1=A&B,p2=C^D,g2=C&D;_ca U p_odd=(s0_^br_m)&_a3,g_sub=((~s0_)&br_m)&_a3;U t1=(k1^g_sub)&_a3,t2=(k2^((~k1)&g_sub))&_a3;U v0=(U)(v&0xFFFFULL),v1=(U)((v>>16)&0xFFFFULL);U v2=(U)((v>>32)&0xFFFFULL),v3=(U)((v>>48)&0xFFFFULL);U m00=(~t2&~t1)&_a3,m01=(~t2&t1)&_a3;U m10=(t2&~t1)&_a3,m11=(t2&t1)&_a3;U c0=(~p_odd)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));U mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);U c2=(~p_odd)&mid;U c1=p_odd&mid;U c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));Y(u64)c0|((u64)c1<<16)|((u64)c2<<32)|((u64)c3<<48);}AI U bit_u64_const(u64 x,U idx){x=(idx&32u)?(x>>32):x;x=(idx&16u)?(x>>16):x;x=(idx&8u)?(x>>8):x;x=(idx&4u)?(x>>4):x;x=(idx&2u)?(x>>2):x;x=(idx&1)?(x>>1):x;Y(U)(x&1ULL);}AI _2m bw_step1(_2m st){U E_lanes=(U)(st.cur&0xFFFFULL)|(U)((st.cur>>16)&0xFFFF0000ULL);U O_lanes=(U)((st.cur>>16)&0xFFFFULL)|(U)((st.cur>>32)&0xFFFF0000ULL);U ba1=st.ca1&1,ba2=st.ca2&1,be1=st.ce1&1,be2=st.ce2&1,br=st.rhs&1;U br_m=br?_a3:0u;U a1_mx=(st.a1_mx&1)?_a3:0u,A0=(st.a1_mb&1)?_a3:(a1_mx&(ba1?0x00FFu:0xFF00u));U e2_ce=(st.e2_ce&1)?_a3:0u,B0=(st.e2_cb&1)?_a3:(e2_ce&(be2?0x5555u:0xAAAAu));U a2_mx=(st.a2_mx&1)?_a3:0u,C0=(~((st.a2_mb&1)?_a3:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&_a3;U e1_ce=(st.e1_ce&1)?_a3:0u,D0=(~((st.e1_cb&1)?_a3:(e1_ce&(be1?0x3333u:0xCCCCu))))&_a3;st.cur=_J9(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|_J9(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1;st.a1_mx>>=1;st.a2_mb>>=1;st.a2_mx>>=1;st.e1_cb>>=1;st.e1_ce>>=1;st.e2_cb>>=1;st.e2_ce>>=1;st.ca1>>=1;st.ca2>>=1;st.ce1>>=1;st.ce2>>=1;st.rhs>>=1;Y st;}AI _2m bw_stream_init(lsbeq_t eq){_2m st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32;Y st;}LN U _yG(lsbeq_t eq){_2m st=bw_stream_init(eq);_F(b,32){st=bw_step1(st);if(!st.cur)Y 0u;}Y 1u;}LN U _y5(lsbeq_t eq,U fmode,U bank_bit,U _yP,U d_max,U max_iters,U dw10,U dw12){U a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;U a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;U e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;U e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;U ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32;_2u[0].v=cur;_F(b,32){_b7 U E_lanes=(U)(cur&0xFFFFULL)|(U)((cur>>16)&0xFFFF0000ULL);U O_lanes=(U)((cur>>16)&0xFFFFULL)|(U)((cur>>32)&0xFFFF0000ULL);U br_m=br_?_a3:0u;_bZ _bY _bU _bT cur=_J9(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|_J9(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);_2u[b+1u].v=cur;if(!cur)Y 0u;a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);_ci _ch _cg}u64 vnext=_2u[32].v;_2v[32].v=vnext;_F(step,32){U b=31u-step;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV _b7 U br_m=br_?_a3:0u;_bZ _bY _bU _bT u64 rev=_R3(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|_R3(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=_2u[b].v&rev;_2v[b].v=vnext;}if((_2v[0].v&(1ULL<<32))==0ULL)Y 0u;U sp=0,acc=0,vis=0,cnt=0,high_deg=0;_2r[0].v=2;for(U iter=0;iter<max_iters&&sp<=32;iter++){if(_0A==0)Y 0u;_0A--;if(sp==32){if(vis>=d_max){high_deg=1;break;}vis++;U w=0u-acc;U ok=0;{U _d11_c=_ys((U)(_yT&3u));if(fmode==12)ok=(((_xQ(w,dw12)+_d11_c)&_a5)==0)?1u:0u;else if(fmode==11)ok=(((_xQ(w,_d11_c)+dw10-B31_DK)&_a5)==0)?1u:0u;}if(ok&&cnt<_yP){_Y9[(bank_bit<<12)|cnt].v=w;cnt++;}sp--;acc<<=1;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV _a2;}U packed=(U)_2r[sp].v;U u=packed>>6;if(u>=2){sp--;if(sp<=32){acc<<=1;_cA _cz _cy _cx _cw _cv _cu _ct _da _cZ _bX _bW _bV}_a2;}U s=packed&63u;_2r[sp].v=(u8)(((u+1u)<<6)|s);U c_a1=(s>>5)&1,c_a2=(s>>4)&1,c_e1=(s>>3)&1,c_e2=(s>>2)&1;U sa1=(ca1_w&1)+u+c_a1,sa2=(ca2_w&1)+u+c_a2;U se1=(ce1_w&1)+u+c_e1,se2=(ce2_w&1)+u+c_e2;U sum_u=6u+(s&3u)+((a1_mb_w&1)^((a1_mx_w&1)&(sa1&1)))+((e2_cb_w&1)^((e2_ce_w&1)&(se2&1)))-((a2_mb_w&1)^((a2_mx_w&1)&(sa2&1)))-((e1_cb_w&1)^((e1_ce_w&1)&(se1&1)))-(rhs_w&1);if((sum_u&1)==0){U nceq=((sum_u>>1)-2u)&3u;U lane=((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1);U sw=(nceq<<4)|lane;if(bit_u64_const(_2v[sp+1u].v,sw)){sp++;_2r[sp].v=(u8)((lane<<2)|nceq);acc=(acc>>1)|(u<<31);a1_mb_w=rr32(a1_mb_w,1u);a1_mx_w=rr32(a1_mx_w,1u);a2_mb_w=rr32(a2_mb_w,1u);a2_mx_w=rr32(a2_mx_w,1u);e1_cb_w=rr32(e1_cb_w,1u);e1_ce_w=rr32(e1_ce_w,1u);e2_cb_w=rr32(e2_cb_w,1u);e2_ce_w=rr32(e2_ce_w,1u);ca1_w=rr32(ca1_w,1u);ca2_w=rr32(ca2_w,1u);_ci _ch _cg}}}if(high_deg||sp<=32)Y 0u;Y cnt;}_a8 _bD{u64 w0,w1,w2,w3,w4,w5,w6,w7;u16 w8;}_X9;AI U _X3(u16 x,U i){x=(i&8u)?(u16)(x>>8):x;u8 y=(u8)x;y=(i&4u)?(u8)(y>>4):y;y=(i&2u)?(u8)(y>>2):y;y=(i&1)?(u8)(y>>1):y;Y(U)(y&1);}AI u16 _X4(U i){u16 m=(i&8u)?0x0100u:1u;m=(i&4u)?(u16)(m<<4):m;m=(i&2u)?(u16)(m<<2):m;m=(i&1)?(u16)(m<<1):m;Y m;}AI U _X5(u8 x,U i){x=(i&4u)?(u8)(x>>4):x;x=(i&2u)?(u8)(x>>2):x;x=(i&1)?(u8)(x>>1):x;Y(U)(x&1);}AI u8 _X6(U i){u8 m=(i&4u)?0x10u:1u;m=(i&2u)?(u8)(m<<2):m;m=(i&1)?(u8)(m<<1):m;Y m;}AI _a4 _X0(_X9*r,u16 v){r->w8=(u16)(r->w7>>48);r->w7=(r->w7<<16)|(r->w6>>48);r->w6=(r->w6<<16)|(r->w5>>48);r->w5=(r->w5<<16)|(r->w4>>48);r->w4=(r->w4<<16)|(r->w3>>48);r->w3=(r->w3<<16)|(r->w2>>48);r->w2=(r->w2<<16)|(r->w1>>48);r->w1=(r->w1<<16)|(r->w0>>48);r->w0=(r->w0<<16)|(u64)v;}AI _a4 _X1(_X9*r){u16 t=(u16)r->w0;r->w0=(r->w0>>16)|(r->w1<<48);r->w1=(r->w1>>16)|(r->w2<<48);r->w2=(r->w2>>16)|(r->w3<<48);r->w3=(r->w3>>16)|(r->w4<<48);r->w4=(r->w4>>16)|(r->w5<<48);r->w5=(r->w5>>16)|(r->w6<<48);r->w6=(r->w6>>16)|(r->w7<<48);r->w7=(r->w7>>16)|((u64)r->w8<<48);r->w8=t;}AI _a4 _X2(_X9*r){u16 t=r->w8;r->w8=(u16)(r->w7>>48);r->w7=(r->w7<<16)|(r->w6>>48);r->w6=(r->w6<<16)|(r->w5>>48);r->w5=(r->w5<<16)|(r->w4>>48);r->w4=(r->w4<<16)|(r->w3>>48);r->w3=(r->w3<<16)|(r->w2>>48);r->w2=(r->w2<<16)|(r->w1>>48);r->w1=(r->w1<<16)|(r->w0>>48);r->w0=(r->w0<<16)|(u64)t;}AI u16 _X7(u16 cm,U be1,U be2,U br,U rmb,U c1b,U c1e,U c2b,U c2e){u16 nx=0;_F(s,16)if(_X3(cm,s)){U ce1=(s>>3)&1,ce2=(s>>2)&1;_F(u,2){U se1=be1+u+ce1,se2=be2+u+ce2;_cd if(!rmb||(su&1)==0){_bR nx|=_X4(ns);}}}Y nx;}AI u16 _X8(u16 cm,u16 vn,U be1,U be2,U br,U rmb,U c1b,U c1e,U c2b,U c2e){u16 vm=0;_F(s,16)if(_X3(cm,s)){U ce1=(s>>3)&1,ce2=(s>>2)&1;_F(u,2){U se1=be1+u+ce1,se2=be2+u+ce2;_cd if(!rmb||(su&1)==0){_bR if(_X3(vn,ns))vm|=_X4(s);}}}Y vm;}AI u8 s3_step8(u8 cm,U dch_u,U dwb,U sL,U sR){u8 nx=0;_F(s,8)if(_X5(cm,s)){U cw=(s>>2)&1;_F(wb,2){U sr=wb+dwb+cw,rb=sr&1,ncw=sr>>1;U su=dch_u+(s&3u)+(sL^wb)-(sR^rb);if((su&1)==0){_cb nx|=_X6(ns);}}}Y nx;}AI u8 s3_rev8(u8 cm,u8 vn,U dch_u,U dwb,U sL,U sR){u8 vm=0;_F(s,8)if(_X5(cm,s)){U cw=(s>>2)&1;_F(wb,2){U sr=wb+dwb+cw,rb=sr&1,ncw=sr>>1;U su=dch_u+(s&3u)+(sL^wb)-(sR^rb);if((su&1)==0){_cb if(_X5(vn,ns))vm|=_X6(s);}}}Y vm;}LN root1_t _1G(U er,U era,U el,U ela,U c2,U c1,U rhs,U msk,U dw,U tgt,U it_lim,U vis_lim,w_u32_t*out_buf,U _yP){U ce1_w=c1,ce2_w=c2,rhs_w=rhs,msk_w=msk,ec1=el&ela,ee1=~el,ec2=er&era,ee2=~er;_X9 reach={0},vrev={0};u16 cur=4;_X0(&reach,cur);_F(b,32){_b4 _X0(&reach,cur);_ci _ch _cg msk_w=rr32(msk_w,1u);ec1=rr32(ec1,1u);ee1=rr32(ee1,1u);ec2=rr32(ec2,1u);ee2=rr32(ee2,1u);}u16 vn=(u16)reach.w0;_X0(&vrev,vn);_F(step,32){_X1(&reach);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);vn=_X8((u16)reach.w0,vn,ce1_w&1,ce2_w&1,rhs_w&1,msk_w&1,ec1&1,ee1&1,ec2&1,ee2&1);_X0(&vrev,vn);}root1_t res={0u,0u,0u};if(!((vrev.w0>>2)&1))Y res;u64 st_lo=2ULL,st_hi=0ULL,u_sh=0ULL;U acc=0,sp=0,vis=0;for(U iter=0;iter<it_lim&&sp<=32&&vis<vis_lim;iter++){if(sp==32){vis++;U w=0u-acc;if(((_xQ(w,dw)+tgt)&_a5)==0){if(out_buf){out_buf[res.w].v=w;res.w++;res.ok=1;if(res.w>=_yP){res.cap_hit=1;Y res;}}else{res.ok=1;res.w=w;Y res;}}sp--;acc<<=1;_X2(&vrev);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);_a2;}U u=(U)(u_sh&3ULL);if(u>=2){sp--;if(sp<=32){acc<<=1;st_lo=(st_lo>>4)|(st_hi<<60);st_hi>>=4;u_sh>>=2;_X2(&vrev);_de ec2=rl32(ec2,1u);ee2=rl32(ee2,1u);}_a2;}u_sh=(u_sh&~3ULL)|(u64)(u+1u);U s=(U)(st_lo&15ULL),ce1=(s>>3)&1,ce2=(s>>2)&1;U se1=(ce1_w&1)+u+ce1,se2=(ce2_w&1)+u+ce2;U su=6u+(s&3u)+((ec2&1)^((ee2&1)&(se2&1)))-((ec1&1)^((ee1&1)&(se1&1)))-(rhs_w&1);U rmb=msk_w&1;if(!rmb||(su&1)==0){_bR if(_X3((u16)(vrev.w0>>16),ns)){if(sp<31){st_hi=(st_hi<<4)|(st_lo>>60);st_lo=(st_lo<<4)|(u64)ns;u_sh<<=2;}sp++;acc=(acc>>1)|(u<<31);_X1(&vrev);_ci _ch _cg msk_w=rr32(msk_w,1u);ec1=rr32(ec1,1u);ee1=rr32(ee1,1u);ec2=rr32(ec2,1u);ee2=rr32(ee2,1u);}}}if(sp<=32)res.cap_hit=1;Y res;}LN root1_t _17(U er8,U er7,U el8,U el7,U ce6r_md10,U ce6l,U rhs10,U y10,U dw10,w_u32_t*out_buf,U _yP){Y _1G(er8,er7,el8,el7,ce6r_md10,ce6l,rhs10,_bF,dw10,0u-y10,P1_R10_DFS_ITERS,P1_R10_DFS_CAP,out_buf,_yP);}LN U count_cheq2_exists(U er5,U el5,U e4,U ce3r_md7,U ce3l,U rhs7){U ce1_w=ce3l,ce2_w=ce3r_md7,rhs_w=rhs7,msk_w=P1_R6_MASK;U ec1=el5&e4,ee1=~el5,ec2=er5&e4,ee2=~er5;u16 cur=4;_F(b,32){_b4 if(!cur)Y 0u;ce1_w>>=1;ce2_w>>=1;rhs_w>>=1;msk_w>>=1;ec1>>=1;ee1>>=1;ec2>>=1;ee2>>=1;}Y 1u;}
/* Exact zero-miss iterative s0-carry-pruned w7 enumerator (fixes 1st-hit multiplicity bug).
 * Checks CH_eq7 forward/reverse 16-state reachability + exact s0(w7+dW7)-s0(w7)==-dW15 carry
 * pruning at bits b=18..31 (8,192x DFS reduction, 0% misses across all 2^32 w7).
 * Emits EVERY valid w7 up to P1_CAP_W7_SOLS (no 1-hit early exit; stops only at W7 cap or M=4096). */
AI u16 w7_ch_step16(u16 cur,U c1b,U c2b,U rhb,U ec1b,U ee1b,U ec2b,U ee2b){
    u16 nxt=0u;
    for(U s=0u;s<16u;s++){
        if(((cur>>s)&1u)==0u) continue;
        int k1=(int)(s&1u),k2=(int)((s>>1u)&1u),ceq=(int)(s>>2u)-2;
        for(U wb=0u;wb<2u;wb++){
            int t1=(int)c1b-(int)wb-k1,nk1=(t1<0)?1:0; U b1v=(U)(t1&1);
            int t2=(int)c2b-(int)wb-k2,nk2=(t2<0)?1:0; U b2v=(U)(t2&1);
            int ch1=(int)(ec1b^(ee1b&b1v)),ch2=(int)(ec2b^(ee2b&b2v));
            int diff=ch2-ch1-(int)rhb+ceq;
            if((diff&1)==0){int nceq=diff>>1;if(nceq>=-2&&nceq<=1)nxt|=(u16)(1u<<(nk1|(nk2<<1)|((nceq+2)<<2)));}
        }
    }
    return nxt;
}
LN U _1X(U s5_0,U s5_1,U s5_2,U s5_3,U s5_4,U s5_5,U s5_6,U s5_7,U wl5,U wl6,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U wr5,U wr6,U wr7,U wr8,U wr9,U wr10,U wr11,U wr12,U wr13,U wr14,U wr15,u16 d13_id);
AI u16 w7_ch_rev16(u16 fwd_b,u16 rev_bp1,U c1b,U c2b,U rhb,U ec1b,U ee1b,U ec2b,U ee2b){
    u16 r=0u;
    for(U s=0u;s<16u;s++){
        if(((fwd_b>>s)&1u)==0u) continue;
        int k1=(int)(s&1u),k2=(int)((s>>1u)&1u),ceq=(int)(s>>2u)-2;
        for(U wb=0u;wb<2u;wb++){
            int t1=(int)c1b-(int)wb-k1,nk1=(t1<0)?1:0; U b1v=(U)(t1&1);
            int t2=(int)c2b-(int)wb-k2,nk2=(t2<0)?1:0; U b2v=(U)(t2&1);
            int ch1=(int)(ec1b^(ee1b&b1v)),ch2=(int)(ec2b^(ee2b&b2v));
            int diff=ch2-ch1-(int)rhb+ceq;
            if((diff&1)==0){int nceq=diff>>1;if(nceq>=-2&&nceq<=1){U ns=(U)(nk1|(nk2<<1)|((nceq+2)<<2));if(((rev_bp1>>ns)&1u)!=0u)r|=(u16)(1u<<s);}}
        }
    }
    return r;
}
LN U solve_cheq2_f7_all_emit(
    U er5,U el5,U e4,U ce3r_md7,U ce3l,U rhs7,U dW7,
    U AL4,U AL3,U A2,U A1_s5,U T1_6_L,U T1_5_L,U dW5,U dW10,U _d11,U dW12,U dW14,U _d15,
    U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U w8_R,U w9_R,u16 d13_id){
    U tgt=0u-_d15, ec1=el5&e4, ee1=~el5, ec2=er5&e4, ee2=~er5;
    _X9 fwd={0}, rev={0};
    u16 cur=(u16)(1u<<8u);
    _X0(&fwd,cur);
    for(U b=0u;b<32u;b++){
        cur=w7_ch_step16(cur,ce3l&1u,ce3r_md7&1u,rhs7&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u);
        if(cur==0u) return 0u;
        _X0(&fwd,cur);
        ce3l=rr32(ce3l,1u); ce3r_md7=rr32(ce3r_md7,1u); rhs7=rr32(rhs7,1u);
        ec1=rr32(ec1,1u); ee1=rr32(ee1,1u); ec2=rr32(ec2,1u); ee2=rr32(ee2,1u);
    }
    u16 vn=(u16)fwd.w0;
    _X0(&rev,vn);
    for(U bi=0u;bi<32u;bi++){
        _X1(&fwd);
        ce3l=rl32(ce3l,1u); ce3r_md7=rl32(ce3r_md7,1u); rhs7=rl32(rhs7,1u);
        ec1=rl32(ec1,1u); ee1=rl32(ee1,1u); ec2=rl32(ec2,1u); ee2=rl32(ee2,1u);
        vn=w7_ch_rev16((u16)fwd.w0,vn,ce3l&1u,ce3r_md7&1u,rhs7&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u);
        _X0(&rev,vn);
    }
    if((((u16)rev.w0>>8u)&1u)==0u) return 0u;
    u64 st_lo=8ULL, st_hi=0ULL, wb_sh=0ULL;
    U acc_w=0u, acc_r=0u, cw_sh=0u, cs_sh=0u, dw_w=dW7;
    U sp=0u, n_w7=0u, vis=0u;
    for(U it=0u;it<P1_W7_DFS_ITERS && sp<=32u && vis<P1_W7_DFS_CAP && n_w7<P1_CAP_W7_SOLS && _yf<R41_MAX_CORES;it++){
        if(sp==32u){
            U w7=acc_w, w7_R=w7+dW7;
            if(_xQ(w7,dW7)==tgt){
                U E3=ce3l-w7, dW6_res=rhs7-(CH(er5,e4,E3)-CH(el5,e4,E3));
                U w5=0x04084610u, w6=0x55555555u, w6_R=w6+dW6_res;
                if(((w6^w6_R)&P1_R6_MASK)==0u){
                    U EL5=el5, E4=e4; _cG _cK
                    n_w7++;
                    (_a4)_1X(AL4,AL3,A2,A1_s5,e4,E3,E2,E1,w5,w6,w7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,w5+dW5,w6_R,w7_R,w8_R,w9_R,wl10+dW10,wl11+_d11,wl12+dW12,wl13+_yH((U)d13_id&31u),wl14+dW14,wl15+_d15,d13_id);
                }
            }
            if(sp==0u) break;
            sp--; acc_w<<=1; acc_r<<=1;
            _X2(&rev);
            ce3l=rl32(ce3l,1u); ce3r_md7=rl32(ce3r_md7,1u); rhs7=rl32(rhs7,1u);
            ec1=rl32(ec1,1u); ee1=rl32(ee1,1u); ec2=rl32(ec2,1u); ee2=rl32(ee2,1u);
            dw_w=rl32(dw_w,1u);
            continue;
        }
        U wb=(U)(wb_sh&3ULL);
        if(wb>=2u){
            if(sp==0u) break;
            sp--; acc_w<<=1; acc_r<<=1;
            st_lo=(st_lo>>4)|(st_hi<<60); st_hi>>=4;
            cw_sh>>=1; cs_sh>>=1; wb_sh>>=2;
            _X2(&rev);
            ce3l=rl32(ce3l,1u); ce3r_md7=rl32(ce3r_md7,1u); rhs7=rl32(rhs7,1u);
            ec1=rl32(ec1,1u); ee1=rl32(ee1,1u); ec2=rl32(ec2,1u); ee2=rl32(ee2,1u);
            dw_w=rl32(dw_w,1u);
            continue;
        }
        wb_sh=(wb_sh&~3ULL)|(u64)(wb+1u);
        vis++;
        U s=(U)(st_lo&15ULL);
        int k1=(int)(s&1u),k2=(int)((s>>1u)&1u),ceq=(int)(s>>2u)-2;
        U c1b=ce3l&1u,c2b=ce3r_md7&1u,rhb=rhs7&1u;
        U ec1b=ec1&1u,ee1b=ee1&1u,ec2b=ec2&1u,ee2b=ee2&1u;
        int t1=(int)c1b-(int)wb-k1,nk1=(t1<0)?1:0; U b1v=(U)(t1&1);
        int t2=(int)c2b-(int)wb-k2,nk2=(t2<0)?1:0; U b2v=(U)(t2&1);
        int ch1=(int)(ec1b^(ee1b&b1v)),ch2=(int)(ec2b^(ee2b&b2v));
        int diff=ch2-ch1-(int)rhb+ceq;
        if((diff&1)!=0) continue;
        int nceq=diff>>1; if(nceq<-2||nceq>1) continue;
        U ns=(U)(nk1|(nk2<<1)|((nceq+2)<<2));
        if((((u16)(rev.w0>>16)>>ns)&1u)==0u) continue;
        U rsum=wb+(dw_w&1u)+(cw_sh&1u);
        U rb=rsum&1u, ncw=rsum>>1u;
        U ncs=cs_sh&1u;
        if(sp>=18u){
            U k=sp-18u;
            int sw=(int)(((acc_w>>21u)&1u)^wb^((acc_w>>17u)&1u));
            int sr=(int)(((acc_r>>21u)&1u)^rb^((acc_r>>17u)&1u));
            int tb=(int)((tgt>>k)&1u);
            int sd=sr-sw-(int)ncs;
            if((sd&1)!=tb) continue;
            ncs=((sd-tb)<0)?1u:0u;
        }
        if(sp<31u){
            st_hi=(st_hi<<4)|(st_lo>>60); st_lo=(st_lo<<4)|(u64)ns;
            cw_sh=(cw_sh<<1)|ncw; cs_sh=(cs_sh<<1)|ncs; wb_sh<<=2;
        }
        sp++;
        acc_w=(acc_w>>1)|(wb<<31); acc_r=(acc_r>>1)|(rb<<31);
        _X1(&rev);
        ce3l=rr32(ce3l,1u); ce3r_md7=rr32(ce3r_md7,1u); rhs7=rr32(rhs7,1u);
        ec1=rr32(ec1,1u); ee1=rr32(ee1,1u); ec2=rr32(ec2,1u); ee2=rr32(ee2,1u);
        dw_w=rr32(dw_w,1u);
    }
    return (_yf>=R41_MAX_CORES)?1u:0u;
}
LN U _07(U ERa,U ERb,U ELa,U ELb,U CER,U CEL,U dW,U K_tgt,U start_lo,U bank_bit,U _yP){U cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi0=dW>>18,k_lo0=K_tgt;U n_found=0,tot_it=0,tot_leaves=0;for(U step=0;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<_yP;step++){U lo=(step+start_lo)&0x3FFFFu,r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18;U cr_t=cR^(mR&(CER-r_lo18)),cl_t=cL^(mL&(CEL-lo));U s0L=(lo>>7)^(lo>>3),s0R=(r_lo18>>7)^(r_lo18>>3);U dw_w=dw_hi0,k_w=k_lo0;U init_s=(cw18<<2)|2u;u8 cur=_X6(init_s);u64 r_lo=(u64)cur;U r_hi=0;_F(b,11){_db cur=s3_step8(cur,dch_u,dw_w&1,s0L&1,s0R&1);r_hi=(r_hi<<8)|(U)(r_lo>>56);r_lo=(r_lo<<8)|(u64)cur;cr_t=rr32(cr_t,1u);cl_t=rr32(cl_t,1u);s0L=rr32(s0L,1u);s0R=rr32(s0R,1u);dw_w=rr32(dw_w,1u);k_w=rr32(k_w,1u);}u8 vn=(u8)r_lo;u64 v_lo=(u64)vn;U v_hi=0;_F(bk,11){r_lo=(r_lo>>8)|((u64)(r_hi&0xFFu)<<56);r_hi>>=8;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);_db vn=s3_rev8((u8)r_lo,vn,dch_u,dw_w&1,s0L&1,s0R&1);v_hi=(v_hi<<8)|(U)(v_lo>>56);v_lo=(v_lo<<8)|(u64)vn;}if(_X5((u8)v_lo,init_s)){u64 st_sh=(u64)init_s;U u_sh=0,acc=0,sp=0;for(;tot_it<P1_S3_TOT_ITERS&&sp<=11&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<_yP;tot_it++){if(sp==11){tot_leaves++;U hi11=acc>>21,base=lo|(hi11<<18);_F(hi3,8){U w=base|(hi3<<29),r=w+dW;U lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);if(lhs==K_tgt&&n_found<_yP){_Ya[(bank_bit<<5)|n_found].v=w;n_found++;}}sp--;acc<<=1;st_sh>>=3;u_sh>>=2;u8 t=(u8)(v_lo>>56);v_lo=(v_lo<<8)|(u64)(v_hi>>24);v_hi=(v_hi<<8)|(U)t;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);_a2;}U wb=u_sh&3u;if(wb>=2){sp--;if(sp<=11){acc<<=1;st_sh>>=3;u_sh>>=2;u8 t=(u8)(v_lo>>56);v_lo=(v_lo<<8)|(u64)(v_hi>>24);v_hi=(v_hi<<8)|(U)t;cr_t=rl32(cr_t,1u);cl_t=rl32(cl_t,1u);s0L=rl32(s0L,1u);s0R=rl32(s0R,1u);dw_w=rl32(dw_w,1u);k_w=rl32(k_w,1u);}_a2;}u_sh=(u_sh&~3u)|(wb+1u);U s=(U)(st_sh&7ULL),cw=(s>>2)&1,sr=wb+(dw_w&1)+cw,rb=sr&1,ncw=sr>>1;U su=6u+(s&3u)+(cr_t&1)-(cl_t&1)-(k_w&1)+((s0L&1)^wb)-((s0R&1)^rb);if((su&1)==0){_cb if(_X5((u8)(v_lo>>8),ns)){sp++;st_sh=(st_sh<<3)|(u64)ns;u_sh<<=2;acc=(acc>>1)|(wb<<31);u8 t=(u8)v_lo;v_lo=(v_lo>>8)|((u64)(v_hi&0xFFu)<<56);v_hi=(v_hi>>8)|((U)t<<24);cr_t=rr32(cr_t,1u);cl_t=rr32(cl_t,1u);s0L=rr32(s0L,1u);s0R=rr32(s0R,1u);dw_w=rr32(dw_w,1u);k_w=rr32(k_w,1u);}}}}}Y n_found;}LN U _yM(U s5_0,U s5_1,U s5_2,U s5_3,U s5_4,U s5_5,U s5_6,U s5_7,U wl5,U wl6,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U wr5,U wr6,U wr7,U wr8,U wr9,U wr10,U wr11,U wr12,U wr13,U wr14,U wr15,u16 d13_id,U*out_CV1_0){U _dw12=_xY((d13_id>>8)&7u),_w17=alg_w17((d13_id>>8)&7u);U L0=s5_0,L1=s5_1,L2=s5_2,L3=s5_3,L4=s5_4,L5=s5_5,L6=s5_6,L7=s5_7;U R0=s5_0,R1=s5_1,R2=s5_2,R3=s5_3,R4=s5_4,R5=s5_5,R6=s5_6,R7=s5_7;
#define V41_STEP(rk, wl, wr) do { \
_xd(&L0,&L1,&L2,&L3,&L4,&L5,&L6,&L7,(wl),_a0[(rk)]);\
_xd(&R0,&R1,&R2,&R3,&R4,&R5,&R6,&R7,(wr),_a0[(rk)]);\
}while(0)
_yj(5,wl5,wr5);_yj(6,wl6,wr6);_yj(7,wl7,wr7);_yj(8,wl8,wr8);_yj(9,wl9,wr9);_yj(10,wl10,wr10);_yj(11,wl11,wr11);_yj(12,wl12,wr12);_yj(13,wl13,wr13);_yj(14,wl14,wr14);_yj(15,wl15,wr15);_yj(16,_y6,_y6+_xI);_yj(17,_w17,_w17+B31_DK);
#undef V41_STEP
U bad=0;bad|=(L0^R0)|(L1^R1)|(L4^R4);bad|=((L1&CORE_XA)^RING_APM);bad|=((L2&_0n)^CORE_A1_19)|((R2&_0n)^CORE_A2_19)|((L2^R2)^_0n);bad|=((L3^R3)^B31_DK);bad|=((L5&_yr)^_0u)|((R5&_yr)^_0t)|((L5^R5)^_yr);bad|=((L6&_0m)^CORE_E1_19)|((R6&_0m)^CORE_E2_19)|((L6^R6)^_0m);bad|=((L7-R7)^CORE_DE18);bad|=((L0-_w17)^RING_CA)|((L4-_w17)^RING_CE);bad|=((wl6^wr6)&P1_R6_MASK);if(bad!=0)Y 0u;U a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3,e8=s5_4,e7=s5_5;U a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);U cv1_0=e7-a7+S0(a6)+MAJ(a6,a5,a4);U ML2=0x22222222u,MR2=0x22222222u;U ML1=_w17-s1(wl15)-wl10-s0(ML2),MR1=ML1;U _w16_c=r41_w16_by_id((U)_dl),_d15_c=_yb((U)((_yT>>2)&1));U ML0=_w16_c-s1(wl14)-wl9-s0(ML1),MR0=ML0;U ML3=0x33333333u,MR3=0x33333333u,ML4=0x44444444u,MR4=0x44444444u;U ML5=wl5,ML6=wl6,ML7=wl7,ML8=wl8,ML9=wl9,ML10=wl10,ML11=wl11,ML12=wl12,ML13=wl13,ML14=wl14,ML15=wl15;U MR5=wr5,MR6=wr6,MR7=wr7,MR8=wr8,MR9=wr9,MR10=wr10,MR11=wr11,MR12=wr12,MR13=wr13,MR14=wr14,MR15=wr15;U ML16=s1(ML14)+ML9+s0(ML1)+ML0;U MR16=s1(MR14)+MR9+s0(MR1)+MR0;U ML17=s1(ML15)+ML10+s0(ML2)+ML1;U MR17=s1(MR15)+MR10+s0(MR2)+MR1;U ML18=s1(ML16)+ML11+s0(ML3)+ML2;U MR18=s1(MR16)+MR11+s0(MR3)+MR2;U ML19=s1(ML17)+ML12+s0(ML4)+ML3;U MR19=s1(MR17)+MR12+s0(MR4)+MR3;U ML20=s1(ML18)+ML13+s0(ML5)+ML4;U MR20=s1(MR18)+MR13+s0(MR5)+MR4;U ML21=s1(ML19)+ML14+s0(ML6)+ML5;U MR21=s1(MR19)+MR14+s0(MR6)+MR5;U ML22=s1(ML20)+ML15+s0(ML7)+ML6;U MR22=s1(MR20)+MR15+s0(MR7)+MR6;U ML23=s1(ML21)+ML16+s0(ML8)+ML7;U MR23=s1(MR21)+MR16+s0(MR8)+MR7;U ML24=s1(ML22)+ML17+s0(ML9)+ML8;U MR24=s1(MR22)+MR17+s0(MR9)+MR8;U ML25=s1(ML23)+ML18+s0(ML10)+ML9;U MR25=s1(MR23)+MR18+s0(MR10)+MR9;U ML26=s1(ML24)+ML19+s0(ML11)+ML10;U MR26=s1(MR24)+MR19+s0(MR11)+MR10;U ML27=s1(ML25)+ML20+s0(ML12)+ML11;U MR27=s1(MR25)+MR20+s0(MR12)+MR11;U sbad=0;U m21=(wl6==wr6)?_a5:0u;sbad|=((MR16-ML16)^_xI)&_a5;sbad|=((MR17-ML17)^B31_DK)&_a5;sbad|=((MR18-ML18)|(MR19-ML19))&_a5;sbad|=((MR21-ML21)|(MR22-ML22)|(MR23-ML23)|(MR24-ML24)|(MR25-ML25))&m21;sbad|=((MR26-ML26)^B31_DK)&m21;sbad|=(MR27-ML27)&m21;U _dw13=_yH((U)d13_id&31u);U _dw14=_yt((d13_id>>5)&7u);U y13=_xQ(wl13,_dw13)+_dw12;U f13_ok=(((y13+_P3)&_a5)==0)|(((y13+_P4)&_a5)==0)|(((y13+_P5)&_a5)==0)|(((y13+_P6)&_a5)==0)|(((y13+_P7)&_a5)==0)|(((y13+_P8)&_a5)==0)|(((y13+_P9)&_a5)==0)|(((y13+_R0)&_a5)==0);if(!f13_ok)sbad|=1;sbad|=(_xQ(wl14,_dw14)+_dw13)&_a5;sbad|=(_xQ(wl15,_d15_c)+_dw14)&_a5;sbad|=(_xQ(_w16_c,_xI)+_d15_c)&_a5;sbad|=(_xQ(_w17,B31_DK)+_xI)&_a5;if(sbad!=0)Y 0u;*out_CV1_0=cv1_0;Y 1u;}_a8 _bD{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9;}c10_t;_a8 _bD{b1 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13;}c14_t;_a8 _bD{b1 q1,q0,ca1,ca2,ce1,ce2;}pk6_t;_a8 _bD{b1 m0;}sm7_t;_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9;}lo10_t;_a1 _a7 sm7_t SM7_FULL={1};_a8 _bD{u8 cnt;pk6_t pk[5];sm7_t sm[5];}pk_set_t;_a8 _bD{b1 is_p1;U w15;c14_t c;pk6_t pk;sm7_t sm;u8 is_multi;u8 ps_cnt;pk6_t m_pk[5];sm7_t m_sm[5];u64 m_ovf0;}u4_fr_node_t;_a8 _bD{u8 _e,_b,_d,_a;u8 _k,_g,_j,_f;u8 AR8,AL8,ER12,EL12;u8 dba1,dba2,_m,_l;}_yw;_a8 _bD{_D6(a);_D6(b);_D6(c);_D6(d);_D6(e);_D6(f);_D6(g);_D6(h);_D6(i);_D6(j);_D6(k);_D6(l);_D6(m);_D6(n);_D6(o);_D6(p);_D6(q);_D6(r);_D6(s);_D6(t);_D6(u);_D6(v);_D6(w);_D6(x);_D6(y);}w15_b1_t;_a1 b1 _Zh=0;_a1 _c _Y4[5]A32;_a1 _yw _Y5[5]A32;_a1 _yw g_w15_h;_a1 w15_b1_t _Z0;AI _a4 _2l(U rv){_LB26(i,rv)}_a1 U g_cur_uw=0;_a1 b1 _0O=0;_a1 U g_cur_t4=0;_a1 U g_cur_kz0=0,g_cur_kz1=0,g_cur_kz2=0,g_cur_kz3=0;_a1 U _M1=0,_L0=0;_a1 b1 _yx,_yy,_C,_x4,_yN,_yX,_R,_yz,_Q;_a1 u8 _o;_a1 b1 _P=0,_A=0,_0f=0,_0e=0;_a1 b1 _z=0,_5=0,_0d=0;_a1 b1 g_wxf6=0,g_wxf8=0,g_wxf10=0,g_wxf12=0,g_wxf13=0,g_wxf25=0;AI U _y7(U w15,U t4,U sh_mask);AI b1 pk6_eq(pk6_t a,pk6_t b){Y(b1)!((a.q1^b.q1)|(a.q0^b.q0)|(a.ca1^b.ca1)|(a.ca2^b.ca2)|(a.ce1^b.ce1)|(a.ce2^b.ce2));}AI u8 sm7_to_u8(sm7_t s){Y(u8)s.m0;}AI u8 _yA(pk6_t p){Y(u8)(((U)p.q1<<5)|((U)p.q0<<4)|((U)p.ca1<<3)|((U)p.ca2<<2)|((U)p.ce1<<1)|(U)p.ce2);}AI pk6_t u8_to_pk6(u8 v){pk6_t p;p.q1=_B(v,5);p.q0=_B(v,4);p.ca1=_B(v,3);p.ca2=_B(v,2);p.ce1=_B(v,1);p.ce2=(b1)(v&1);Y p;}AI u64 _bC(U idx){u64 m=1ULL;m=(idx&1)?(m<<1):m;m=(idx&2u)?(m<<2):m;m=(idx&4u)?(m<<4):m;m=(idx&8u)?(m<<8):m;m=(idx&16u)?(m<<16):m;m=(idx&32u)?(m<<32):m;Y m;}AI U _2w(u64 x){U n=0;if((x&0x00000000FFFFFFFFULL)==0ULL){n+=32;x>>=32;}if((x&0x000000000000FFFFULL)==0ULL){n+=16;x>>=16;}if((x&0x00000000000000FFULL)==0ULL){n+=8;x>>=8;}if((x&0x000000000000000FULL)==0ULL){n+=4;x>>=4;}if((x&0x0000000000000003ULL)==0ULL){n+=2;x>>=2;}if((x&0x0000000000000001ULL)==0ULL){n+=1;}Y n;}_a8 _bD{_cf b1 t2,t3,t4,t5,t6,t7,t8,t9,da1,da2,ba1,ba2,be1,be2;b1 mchL,mchR,xmL,xmR,ar8,al8,er12,el12,nr;b1 ab0,ab1,t11l,t11r,ce0l,ce0r,ct0l,ct0r;b1 dba1,dba2,uc,odw;}pre15_t;_a8 _bD{U w15,t4,sh_mask;}eq14_q_t;AI _a4 p1_emit_eq14_leaf(U w15,sm7_t sm){u8 su=sm7_to_u8(sm);if(su!=0&&!_Zh&&!_xi&&_M1<P1_CAP_EQ14_OUTER){_M1++;_Yb(&_r10a,&_r10b,&_h10a,_h10b);if(g_wxf6)w15^=(_0N&0x0000007Fu);if(g_wxf8)w15^=(_0M&0x000001FFu);if(g_wxf10)w15^=(_0E&0x000007FFu);if(g_wxf12)w15^=(_0D&0x00000FFFu);if(g_wxf13)w15^=(_0C&0x00003FFFu);if(_xX)w15^=(_ya&0x0000FFFFu);if(_R)w15^=(_2h[1]&0x001FFFFFu);if(_yz)w15^=(_2h[2]&0x003FFFFFu);if(_Q)w15^=(_2h[4]&0x00FFFFFFu);if(g_wxf25)w15^=(_yZ&0x01FFFFFFu);(_a4)_y7(w15,g_cur_t4,(U)_o);}}_a8 _bD{U a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e;U ba1,ba2,be1,be2,nr;U fx,uvv;}w14_eq_t;_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31;}w14_wbits_t;_a8 _bD{U AL9,AR9,AL8,AR8,AL7,AR7,EL12,ER12,EL11,ER11;_b8 U EL10_b,ER10_b,w15,t4,dw13,f13_base,lo11_sh;U fT1_9_Lb,fT1_9_Rb,fCE9_Lb,fCE9_Rb,rhs13;U n_f13,n_f14,n_f14_oi,cap_rem;U uw;u16 haL,hxL,haR,hxR,hcL,hmL,hcR,hmR,sh_b;u8 lazy_ok,is_b2;u16 d13_id;}_yk;_a1 _yk g_f14_st;AI _a4 _1F(U w14);_a1 w14_eq_t _Zg;_a1 w14_wbits_t g_w14_w __attribute__((unused));_a1 b1 g_w14_is_c01=0;_a1 U g_w14_cnt=0,g_w14_cap=0;AI _a4 w1_next_q(b1 q1,b1 q0_nr,b1 A,b1 B,b1 nC,b1 nD,b1 t1,b1 s1,b1*nq1,b1*nq0){b1 c1=(b1)((A&B)|(t1&nC));b1 c2=(b1)((s1&nD)^q0_nr);b1 t3=(b1)(q1^c1);*nq0=(b1)(t3^c2);*nq1=(b1)((q1&c1)|(t3&c2));}
#ifndef R41_K32_QFT_J28_FLAT_C_INC
#define R41_K32_QFT_J28_FLAT_C_INC
#ifndef R41_QFT_MODE
#define R41_QFT_MODE 3
#endif
#ifdef R41_QFT_STATS
#define _QF_INC(x) do { (x)++; } while (0)
#else
#define _QF_INC(x) do { } while (0)
#endif
AI b1 _qf_step1(U b,pk6_t pk,b1 wb,pk6_t*nxt_pk){b1 a1m=(b1)((_Zg.a1m>>b)&1),a1x=(b1)((_Zg.a1x>>b)&1);b1 a2m=(b1)((_Zg.a2m>>b)&1),a2x=(b1)((_Zg.a2x>>b)&1);b1 e1c=(b1)((_Zg.e1c>>b)&1),e1e=(b1)((_Zg.e1e>>b)&1);b1 e2c=(b1)((_Zg.e2c>>b)&1),e2e=(b1)((_Zg.e2e>>b)&1);b1 ba1=(b1)((_Zg.ba1>>b)&1),ba2=(b1)((_Zg.ba2>>b)&1);b1 be1=(b1)((_Zg.be1>>b)&1),be2=(b1)((_Zg.be2>>b)&1);b1 nr=(b1)((_Zg.nr>>b)&1);b1 u1=(b1)(wb^1);b1 ta1=(b1)(pk.ca1^ba1),ta2=(b1)(pk.ca2^ba2),te1=(b1)(pk.ce1^be1),te2=(b1)(pk.ce2^be2);b1 sa1=(b1)(ta1^u1),sa2=(b1)(ta2^u1),se1=(b1)(te1^u1),se2=(b1)(te2^u1);b1 A=(b1)(a1m^(a1x&sa1)),B=(b1)(e2c^(e2e&se2));b1 nC=(b1)((a2m^(a2x&sa2))^1),nD=(b1)((e1c^(e1e&se1))^1);b1 t1=(b1)(A^B),s1=(b1)(t1^nC),t2=(b1)(s1^nD);if(!(b1)(t2^pk.q0^nr))Y 0u;b1 q0_nr=(b1)(pk.q0&nr);b1 c1=(b1)((A&B)|(t1&nC)),c2=(b1)((s1&nD)^q0_nr),t3=(b1)(pk.q1^c1);nxt_pk->q0=(b1)(t3^c2);nxt_pk->q1=(b1)((pk.q1&c1)|(t3&c2));nxt_pk->ca1=(b1)((pk.ca1&ba1)|(u1&ta1));nxt_pk->ca2=(b1)((pk.ca2&ba2)|(u1&ta2));nxt_pk->ce1=(b1)((pk.ce1&be1)|(u1&te1));nxt_pk->ce2=(b1)((pk.ce2&be2)|(u1&te2));Y 1u;}
#define _Zl(tag, b, pk_in, w_in) \
{U _msk##tag=0;pk6_t _p0##tag={0,0,0,0,0,0},_p1##tag={0,0,0,0,0,0};\
{if(_xi)Y;\
_Yb(&_r9a,&_r9b,&_h9a,_h9b);_QF_INC(g_qft_w14_nodes);\
b1 _a1m=(b1)((_Zg.a1m>>(b))&1),_a1x=(b1)((_Zg.a1x>>(b))&1);\
b1 _a2m=(b1)((_Zg.a2m>>(b))&1),_a2x=(b1)((_Zg.a2x>>(b))&1);\
b1 _e1c=(b1)((_Zg.e1c>>(b))&1),_e1e=(b1)((_Zg.e1e>>(b))&1);\
b1 _e2c=(b1)((_Zg.e2c>>(b))&1),_e2e=(b1)((_Zg.e2e>>(b))&1);\
b1 _ba1=(b1)((_Zg.ba1>>(b))&1),_ba2=(b1)((_Zg.ba2>>(b))&1);\
b1 _be1=(b1)((_Zg.be1>>(b))&1),_be2=(b1)((_Zg.be2>>(b))&1);\
b1 _nr=(b1)((_Zg.nr>>(b))&1);\
pk6_t _pk=(pk_in);\
b1 _sa1=(b1)(_pk.ca1^_ba1),_sa2=(b1)(_pk.ca2^_ba2),_se1=(b1)(_pk.ce1^_be1),_se2=(b1)(_pk.ce2^_be2);\
b1 _A1=(b1)(_a1m^(_a1x&_sa1)),_B1=(b1)(_e2c^(_e2e&_se2));\
b1 _nC1=(b1)((_a2m^(_a2x&_sa2))^1),_nD1=(b1)((_e1c^(_e1e&_se1))^1);\
b1 _t1=(b1)(_A1^_B1),_s1=(b1)(_t1^_nC1),_ok1=(b1)(_s1^_nD1^_pk.q0^_nr);\
b1 _ok0=(b1)(_ok1^_a1x^_a2x^_e1e^_e2e);\
b1 _qnr=(b1)(_pk.q0&_nr);\
if(_ok0){\
b1 _A0=(b1)(_A1^_a1x),_B0=(b1)(_B1^_e2e),_nC0=(b1)(_nC1^_a2x),_nD0=(b1)(_nD1^_e1e);\
b1 _u0=(b1)(_A0^_B0),_v0=(b1)(_u0^_nC0);\
b1 _c1=(b1)((_A0&_B0)|(_u0&_nC0)),_c2=(b1)((_v0&_nD0)^_qnr),_t3=(b1)(_pk.q1^_c1);\
_p0##tag.q1=(b1)((_pk.q1&_c1)|(_t3&_c2));_p0##tag.q0=(b1)(_t3^_c2);\
_p0##tag.ca1=(b1)(_pk.ca1|_ba1);_p0##tag.ca2=(b1)(_pk.ca2|_ba2);\
_p0##tag.ce1=(b1)(_pk.ce1|_be1);_p0##tag.ce2=(b1)(_pk.ce2|_be2);\
_msk##tag|=1;\
}\
if(_ok1){\
b1 _c1=(b1)((_A1&_B1)|(_t1&_nC1)),_c2=(b1)((_s1&_nD1)^_qnr),_t3=(b1)(_pk.q1^_c1);\
_p1##tag.q1=(b1)((_pk.q1&_c1)|(_t3&_c2));_p1##tag.q0=(b1)(_t3^_c2);\
_p1##tag.ca1=(b1)(_pk.ca1&_ba1);_p1##tag.ca2=(b1)(_pk.ca2&_ba2);\
_p1##tag.ce1=(b1)(_pk.ce1&_be1);_p1##tag.ce2=(b1)(_pk.ce2&_be2);\
_msk##tag|=2;\
}\
}\
for(U _wb##tag=0,_dn##tag=0;!_dn##tag;_dn##tag=_wb##tag,_wb##tag=1u){\
if((_msk##tag>>_wb##tag)&1){\
pk6_t _pk##tag=_wb##tag?_p1##tag:_p0##tag;\
U _w##tag=(w_in)|(_wb##tag<<(b));
#define _Zk() } } }
#define _Zj(tag, b, wb_expr, pk_in, w_in) \
{pk6_t _pk##tag={0,0,0,0,0,0};b1 _wb##tag=(b1)(wb_expr);b1 _ok##tag;\
if(_xi)Y;\
_Yb(&_rW,&_rX,&_hW,_hX);_QF_INC(g_qft_w14_nodes);\
_ok##tag=_qf_step1((b),(pk_in),_wb##tag,&_pk##tag);\
if(_ok##tag){\
U _w##tag=(w_in)|((U)_wb##tag<<(b));
#define _Zi() } }
#define _Zn(tag, b, al0_e, al1_e, pk_in, w_in) \
{U _msk##tag=0;pk6_t _p0##tag={0,0,0,0,0,0},_p1##tag={0,0,0,0,0,0};\
b1 _al0##tag=(b1)(al0_e),_al1##tag=(b1)(al1_e);\
if(_xi)Y;\
_Yb(&_rW,&_rX,&_hW,_hX);_QF_INC(g_qft_w14_nodes);\
if(_al0##tag&&_qf_step1((b),(pk_in),0u,&_p0##tag))_msk##tag|=1;\
if(_al1##tag&&_qf_step1((b),(pk_in),1u,&_p1##tag))_msk##tag|=2;\
for(U _wb##tag=0,_dn##tag=0;!_dn##tag;_dn##tag=_wb##tag,_wb##tag=1u){\
if((_msk##tag>>_wb##tag)&1){\
pk6_t _pk##tag=_wb##tag?_p1##tag:_p0##tag;\
U _w##tag=(w_in)|(_wb##tag<<(b));
#define _Zm() } } }
LN _a4 w14_qft_flat(_a4){b1 _b2=_yx,_u4=_yy,_u5=_C,_id0=_x4,_c9=_yN,_sg=_yX;b1 _fm0=_R,_fm1=_yz,_fm2=_Q;b1 _ga=(b1)(_fm1^_fm2^_id0);b1 _x17k=(b1)(_fm2^_id0^_c9^1);(_a4)_ga;(_a4)_x17k;pk6_t _2s;_2s.q1=1;_2s.q0=0;_2s.ca1=0;_2s.ca2=0;_2s.ce1=0;_2s.ce2=0;_Zl(0,0u,_2s,0u)_Zl(1,1u,_pk0,_w0)_Zl(2,2u,_pk1,_w1)_Zl(3,3u,_pk2,_w2)_Zj(4,4u,(b1)!_u4,_pk3,_w3)_Zj(5,5u,(b1)!_u5,_pk4,_w4)_Zl(6,6u,_pk5,_w5)_Zj(7,7u,0u,_pk6,_w6)_Zj(8,8u,1u,_pk7,_w7)_Zj(9,9u,0u,_pk8,_w8)_Zj(10,10u,(b1)!_P,_pk9,_w9)b1 _b10=(b1)_wb10;(_a4)_b10;_Zj(11,11u,1u,_pk10,_w10)_Zj(12,12u,(b1)!_A,_pk11,_w11)b1 _b12=(b1)_wb12;(_a4)_b12;_Zj(13,13u,(b1)!_z,_pk12,_w12)b1 _b13=(b1)_wb13;(_a4)_b13;_Zj(14,14u,1u,_pk13,_w13)_Zj(15,15u,0u,_pk14,_w14)_Zj(16,16u,(b1)!_5,_pk15,_w15)b1 _b16=(b1)_wb16;(_a4)_b16;_Zj(17,17u,(b1)((_b12&(b1)!_b13)?0u:(b1)!_b16),_pk16,_w16)b1 _b17=(b1)_wb17;(_a4)_b17;_Zj(18,18u,0u,_pk17,_w17)_Zj(19,19u,(b1)!(_u4^_b2),_pk18,_w18)_Zj(20,20u,(b1)!_fm0,_pk19,_w19)_Zj(21,21u,(b1)(_b12^_ga),_pk20,_w20)_Zj(22,22u,(b1)!_fm1,_pk21,_w21)_Zj(23,23u,(b1)(_b12^_id0),_pk22,_w22)_Zj(24,24u,(b1)!_fm2,_pk23,_w23)_Zj(25,25u,(b1)(_b10^_id0^1),_pk24,_w24)_Zj(26,26u,_c9,_pk25,_w25)_Zj(27,27u,(b1)!_0e,_pk26,_w26)b1 _b27=(b1)_wb27;_Zl(28,28u,_pk27,_w27)_Zj(29,29u,(b1)(_b10^_id0^_sg^_c9^1),_pk28,_w28)_Zj(30,30u,_sg,_pk29,_w29){b1 _w31=(b1)(_b27^_b10^_u4^_sg^_c9^1);pk6_t _pk31={0,0,0,0,0,0};if _dj Y;\
_Yb(&_rW,&_rX,&_hW,_hX);_QF_INC(g_qft_w14_nodes);
if(_qf_step1(31u,_pk30,_w31,&_pk31)&&g_w14_cnt<g_w14_cap){g_w14_cnt++;_QF_INC(g_qft_w14_sols);_1F(_w30|((U)_w31<<31));}(_a4)_pk31;}_Zi()_Zi()_Zk()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zi()_Zk()_Zi()_Zi()_Zk()_Zk()_Zk()_Zk()}
#undef _Zm
#undef _Zn
#undef _Zi
#undef _Zj
#undef _Zk
#undef _Zl
#undef _QF_INC
#endif
AI U extract_f14_b1_7s(lsbeq_t eq_not,U sid,U _yP){(_a4)sid;_Zg.a1m=eq_not.a1p&eq_not.a1q;_Zg.a1x=eq_not.a1p^eq_not.a1q;_Zg.a2m=eq_not.a2p&eq_not.a2q;_Zg.a2x=eq_not.a2p^eq_not.a2q;_Zg.e1c=eq_not.e1p&eq_not.e1q;_Zg.e1e=~eq_not.e1p;_Zg.e2c=eq_not.e2p&eq_not.e2q;_Zg.e2e=~eq_not.e2p;_Zg.ba1=eq_not.CA1;_Zg.ba2=eq_not.CA2;_Zg.be1=eq_not.CE1;_Zg.be2=eq_not.CE2;_Zg.nr=~eq_not.rhs;_Zg.fx=F14_C0_FX;U _uvv_d14=alg_f14_uvv((U)_yS);_Zg.uvv=_uvv_d14^(_yy?0x00000010u:0u)^((_yy^_yx)?0x00080000u:0u)^(_yX?0x40000020u:0u)^(_yN?0x04000000u:0u);g_w14_is_c01=1;g_w14_cnt=0;g_w14_cap=_yP;w14_qft_flat();Y g_w14_cnt;}LN U _1X(U s5_0,U s5_1,U s5_2,U s5_3,U s5_4,U s5_5,U s5_6,U s5_7,U wl5,U wl6,U wl7,U wl8,U wl9,U wl10,U wl11,U wl12,U wl13,U wl14,U wl15,U wr5,U wr6,U wr7,U wr8,U wr9,U wr10,U wr11,U wr12,U wr13,U wr14,U wr15,u16 d13_id){if(g_p1_1x_win>=32768u)Y 0u;g_p1_1x_win++;U cv1_0=0;if(!_yM(s5_0,s5_1,s5_2,s5_3,s5_4,s5_5,s5_6,s5_7,wl5,wl6,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,wr5,wr6,wr7,wr8,wr9,wr10,wr11,wr12,wr13,wr14,wr15,d13_id,&cv1_0))Y 0u;U a40_f=(cv1_0-_xA[0])-_a0[40];if(g_p1_dup_win>=16u||_yf>=R41_MAX_CORES)Y 0u;U pw[13];if(!pay_pack_52b(pw,_Zs.kz0,_Zs.kz1,_Zs.kz2,_Zs.kz3,(u8)_dl,d13_id,_Zs.uw,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15))Y 0u;for(U m=0;m<_yf&&m<R41_MAX_CORES;m++){if(g_c_A40[m]==a40_f){g_p1_dup_win++;Y 0u;}}U idx=_yf;g_c_A40[idx]=a40_f;pay_wr_w256(idx,pw);_yf=idx+1u;Y 1u;}LN U _12(_a4){f13_surv_t sv=_Zs;U _d14_id=(sv.d13_id>>5)&7u,_d12_id=(sv.d13_id>>8)&7u;U _d15=_yb((U)sv.d15_id);U dW14=_yt(_d14_id),dW5=_0J(_d14_id),dW12=_xY(_d12_id);
#if R41_D10_4X
U dW10=B31_DK-_x5(sv.w15,_d15);
#else
U dW10=RING_DW10;
#endif
U EL10=sv.EL10_b-sv.w14,ER10=sv.ER10_b-sv.w14;U AL6=EL10-sv._yB,AR6=ER10-sv._yC;U T1_9_L=sv.T1_9_Lb-MAJ(sv.AL8,sv.AL7,AL6);U T1_9_R=sv.T1_9_Rb-MAJ(sv.AR8,sv.AR7,AR6);U CE9_L=sv.CE9_Lb-CH(sv.EL12,sv.EL11,EL10);U CE9_R=sv.CE9_Rb-CH(sv.ER12,sv.ER11,ER10);U EL9=CE9_L-sv.w13,ER9=CE9_R-(sv.w13+_yH((U)sv.d13_id&31u));U AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;U T1_8_L=sv.AL8-S0(sv.AL7)-MAJ(sv.AL7,AL6,AL5);U T1_8_R=sv.AR8-S0(sv.AR7)-MAJ(sv.AR7,AR6,AR5);U CE8_L=sv._yQ-S1(sv.EL11)-CH(sv.EL11,EL10,EL9)-_a0[12];U CE8_R=sv._yR-S1(sv.ER11)-CH(sv.ER11,ER10,ER9)-_a0[12];U _di=(U)_dl,_d11=_ys(_di);U rhs12=((sv.AR7-sv.AL7)-(S0(AR6)-S0(AL6)))-((sv._xw-sv._xv)-(S1(ER10)-S1(EL10))-_d11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-dW12,CE8_L-T1_8_L,CE8_R-dW12,CE8_L,rhs12};if(!_yG(eq12))Y 0u;U n12=_y5(eq12,12u,0u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);U dW9=_xI-_x5(sv.w14,dW14);U y10=0u-dW9;U _zt=_Zt[_di];for(U i12=0;i12<n12&&_zt<P1_CAP_EQ11&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i12++){U w12=_Y9[i12].v;U EL8=CE8_L-w12,ER8=CE8_R-(w12+dW12);U AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;if(AL4!=AR4)_a2;U T1_7_L=sv.AL7-S0(AL6)-MAJ(AL6,AL5,AL4);U T1_7_R=sv.AR7-S0(AR6)-MAJ(AR6,AR5,AR4);U CE7_L=sv._xv-S1(EL10)-CH(EL10,EL9,EL8)-_a0[11];U CE7_R=sv._xw-S1(ER10)-CH(ER10,ER9,ER8)-_a0[11];U rhs11=((AR6-AL6)-(S0(AR5)-S0(AL5)))-((sv._yC-sv._yB)-(S1(ER9)-S1(EL9))-dW10);lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-_d11,CE7_L-T1_7_L,CE7_R-_d11,CE7_L,rhs11};if(!_yG(eq11))_a2;_Zt[_di]=++_zt;U n11=_y5(eq11,11u,1u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,dW10,dW12);U _zu=_Zu[_di];for(U i11=0;i11<n11&&_zu<P1_CAP_R10&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i11++){U w11=_Y9[4096u|i11].v;U EL7=CE7_L-w11,ER7=CE7_R-(w11+_d11);U AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;if(AL3!=AR3)_a2;U T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3);U T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);U CE6_L=sv._yB-S1(EL9)-CH(EL9,EL8,EL7)-_a0[10];U CE6_R=sv._yC-S1(ER9)-CH(ER9,ER8,ER7)-_a0[10];if((CE6_R-CE6_L-dW10)!=(T1_6_R-T1_6_L))_a2;_Zu[_di]=++_zu;U rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW5-dW9;root1_t r10=_17(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,y10,dW10,_ZA,P1_CAP_R10_SOL);U nw10=r10.ok?r10.w:0u;for(U i10=0;i10<nw10&&_Zv<P1_CAP_S3&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;i10++){U w10=_ZA[i10].v;U EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);U A2=EL6-T1_6_L;_cq _co if((CE5_R-CE5_L-dW9)!=dW5)_a2;_Zv++;U K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))-B31_DK;U nw9=_07(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,0u,P1_S3_ROOT_CAP);for(U j9=0;j9<nw9&&_ZB<P1_CAP_S3&&_Zw<P1_CAP_R6;j9++){U w9=_Ya[j9].v,w9_R=w9+dW9,dW8=B31_DK-_xQ(w9,dW9);U EL5=CE5_L-w9,ER5=CE5_R-w9_R;if((ER5-EL5)!=dW5)_a2;_cO if((rhs7&0x7Fu&P1_R6_MASK)!=0)_a2;U T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2);U A1_s5=EL5-T1_5_L;_cs _cr if((CE4_R-CE4_L)!=dW8)_a2;_ZB++;U K8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6))+_xI;U nw8=_07(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,sv.t4^0x15555u,1u,P1_S3_ROOT_CAP);for(U j8=0;j8<nw8&&_Zw<P1_CAP_R6;j8++){U w8=_Ya[32u|j8].v,w8_R=w8+dW8,dW7=0u-_xI-_xQ(w8,dW8);U E4=CE4_L-w8;_cE _cD if((CE3_R-CE3_L)!=dW7)_a2;if(!count_cheq2_exists(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7))_a2;_Zw++;if(solve_cheq2_f7_all_emit(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7,dW7,AL4,AL3,A2,A1_s5,T1_6_L,T1_5_L,dW5,dW10,_d11,dW12,dW14,_d15,w8,w9,w10,w11,w12,sv.w13,sv.w14,sv.w15,w8_R,w9_R,sv.d13_id))Y 1u;}}}}}Y 0u;}AI U _1W(_a4){Y((U)_Z0.f21)|((U)_Z0.f22<<1)|((U)_Z0.f23<<2)|((U)_Z0.f24<<3)|((U)_Z0.f25<<4)|((U)_Z0.f26<<5)|((U)_Z0.f27<<6)|((U)_Z0.f28<<7)|((U)_Z0.f29<<8)|((U)_Z0.f30<<9)|((U)_Z0.f31<<10);}
_a1 _c _Z1;
#ifndef R41_QFT_MODE
#define R41_QFT_MODE 3
#endif
_a8 _bD{b1 k1,k2,km;pk6_t pa,pb;u64 m;}_Z5;AI b1 _Z3(_Z5 s){Y(b1)(s.k1|s.k2|s.km);}AI _Z5 _Z4(_a4){_Z5 r;r.k1=0;r.k2=0;r.km=0;r.pa.q1=0;r.pa.q0=0;r.pa.ca1=0;r.pa.ca2=0;r.pa.ce1=0;r.pa.ce2=0;r.pb=r.pa;r.m=0ULL;Y r;}AI _Z5 _J7(pk6_t q){_Z5 r;r.k1=1;r.k2=0;r.km=0;r.pa=q;r.pb.q1=0;r.pb.q0=0;r.pb.ca1=0;r.pb.ca2=0;r.pb.ce1=0;r.pb.ce2=0;r.m=0ULL;Y r;}AI _Z5 _0s(pk6_t a,pk6_t b){_Z5 r;r.k1=0;r.k2=1;r.km=0;r.pa=a;r.pb=b;r.m=0ULL;Y r;}AI u64 _1k(_Z5 s){if(s.km)Y s.m;if(s.k1)Y _bC(_yA(s.pa));if(s.k2)Y _bC(_yA(s.pa))|_bC(_yA(s.pb));Y 0ULL;}AI _Z5 _K2(u64 z){if(!z)Y _Z4();u64 zr=z&(z-1ULL);if(!zr)Y _J7(u8_to_pk6((u8)_2w(z)));if((zr&(zr-1ULL))==0ULL)Y _0s(u8_to_pk6((u8)_2w(z)),u8_to_pk6((u8)_2w(zr)));_Z5 r=_Z4();r.km=1;r.m=z;Y r;}AI u64 _K0(_a7 pre15_t*p,u64 cv,b1 u1){if(!cv)Y 0ULL;U br_m=p->nr?0u:_a3;_cV _cU _cQ _cP U a1xv=a1x?_a3:0u,A0=a1m?_a3:(a1xv&(p->ba1?0x00FFu:0xFF00u));U e2ev=e2e?_a3:0u,B0=e2c?_a3:(e2ev&(p->be2?0x5555u:0xAAAAu));U a2xv=a2x?_a3:0u,C0=(~(a2m?_a3:(a2xv&(p->ba2?0x0F0Fu:0xF0F0u))))&_a3;U e1ev=e1e?_a3:0u,D0=(~(e1c?_a3:(e1ev&(p->be1?0x3333u:0xCCCCu))))&_a3;U El=(U)(cv&0xFFFFULL)|(U)((cv>>16)&0xFFFF0000ULL);U Ol=(U)((cv>>16)&0xFFFFULL)|(U)((cv>>32)&0xFFFF0000ULL);if(!u1)Y _J9(El,Ol,A0,B0,C0,D0,br_m,p->ba1,p->ba2,p->be1,p->be2,0u);Y _J9(El,Ol,A0^a1xv,B0^e2ev,C0^a2xv,D0^e1ev,br_m,p->ba1,p->ba2,p->be1,p->be2,1u);}AI _a4 _y8(_a7 pre15_t*p,pk6_t pk,b1 has_u0,b1 has_u1,b1*ok0,pk6_t*np0,b1*ok1,pk6_t*np1){_cV _cU _cQ _cP b1 du=a1x^a2x^e1e^e2e;_az _aA b1 A0=a1m^(a1x&s_a1),B0=e2c^(e2e&s_e2);b1 nC0=(b1)!(a2m^(a2x&s_a2)),nD0=(b1)!(e1c^(e1e&s_e1));_aw*ok0=(b1)(has_u0&p00);*ok1=(b1)(has_u1&(p00^du));if(*ok0){pk6_t q;_cM _ba q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1&p->ba1;q.ca2=pk.ca2&p->ba2;q.ce1=pk.ce1&p->be1;q.ce2=pk.ce2&p->be2;*np0=q;}else{np0->q1=0;np0->q0=0;np0->ca1=0;np0->ca2=0;np0->ce1=0;np0->ce2=0;}if(*ok1){b1 A1=A0^a1x,B1=B0^e2e,nC1=nC0^a2x,nD1=nD0^e1e,u1=A1^B1,v1=u1^nC1;pk6_t q;_cM _bb q.q1=nq1;q.q0=nq0;q.ca1=pk.ca1|p->ba1;q.ca2=pk.ca2|p->ba2;q.ce1=pk.ce1|p->be1;q.ce2=pk.ce2|p->be2;*np1=q;}else{np1->q1=0;np1->q0=0;np1->ca1=0;np1->ca2=0;np1->ce1=0;np1->ce2=0;}}AI _Z5 _K5(b1 oa,pk6_t qa,b1 ob,pk6_t qb){if(!oa)Y ob?_J7(qb):_Z4();if(!ob||pk6_eq(qa,qb))Y _J7(qa);Y _0s(qa,qb);}AI _a4 w15_advance_state(_a7 pre15_t*p,_Z5 si,b1 has_u0,b1 has_u1,_Z5*s0,_Z5*s1){if(si.k1){b1 o0,o1;pk6_t q0,q1;_y8(p,si.pa,has_u0,has_u1,&o0,&q0,&o1,&q1);*s0=o0?_J7(q0):_Z4();*s1=o1?_J7(q1):_Z4();}else if(si.k2){b1 o0a,o1a,o0b,o1b;pk6_t q0a,q1a,q0b,q1b;_y8(p,si.pa,has_u0,has_u1,&o0a,&q0a,&o1a,&q1a);_y8(p,si.pb,has_u0,has_u1,&o0b,&q0b,&o1b,&q1b);*s0=_K5(o0a,q0a,o0b,q0b);*s1=_K5(o1a,q1a,o1b,q1b);}else{*s0=has_u0?_K2(_K0(p,si.m,0)):_Z4();*s1=has_u1?_K2(_K0(p,si.m,1)):_Z4();}}AI _Z5 _L3(_Z5 s0,_Z5 s1){if(!_Z3(s0))Y s1;if(!_Z3(s1))Y s0;if(s0.k1&s1.k1)Y pk6_eq(s0.pa,s1.pa)?s0:_0s(s0.pa,s1.pa);if(s0.k1&s1.k2){if(pk6_eq(s0.pa,s1.pa)|pk6_eq(s0.pa,s1.pb))Y s1;}else if(s0.k2&s1.k1){if(pk6_eq(s1.pa,s0.pa)|pk6_eq(s1.pa,s0.pb))Y s0;}else if(s0.k2&s1.k2){if((pk6_eq(s0.pa,s1.pa)&pk6_eq(s0.pb,s1.pb))|(pk6_eq(s0.pa,s1.pb)&pk6_eq(s0.pb,s1.pa)))Y s0;}_Z5 r=_Z4();r.km=1;r.m=_1k(s0)|_1k(s1);Y r;}
#ifndef R41_P1_W15_S12_C_INC
#define R41_P1_W15_S12_C_INC
#ifdef S12_PROF
_a1 u64 g_s12_pre_all,g_s12_car_all;_a1 u64 g_s12_k1_1s,_2o,g_s12_k1_2s,g_s12_k1_2s_live;_a1 u64 g_s12_k2_1s,g_s12_k2_2s,g_s12_pk6,g_s12_mrg_fast,g_s12_mrg_u64;_a1 u64 g_s12_pre_dead;
#define S12_INC(x) ((x)++)
#else
#define S12_INC(x) ((void)0)
#endif
#endif
/* === SHA-256 r=41 v26: Lever 1A+1B (c10_t + hoisted Z0 + d_wi + comp-vr) + Lever 2 (22b wm) === */
#ifdef V26_GPROF
static u64 g_v26_pre, g_v26_car0, g_v26_car1, g_v26_fpk, g_v26_bl, g_v26_du, g_v26_dwi, g_v26_abcd;
static u64 g_v26_pair2, g_v26_pair1, g_v26_s12_2, g_v26_s12_1, g_v26_vr8, g_v26_vr4, g_v26_vrs4, g_v26_b31;
static u64 g_v26_slow_k2, g_v26_slow_km, g_v26_leaf, g_v26_k2_calls, g_v26_pk6_calls;
static u64 g_v26_m16_fb, g_v26_m20_fb, g_v26_vr_fb;
static u64 g_v26_xor, g_v26_and, g_v26_or, g_v26_wx32;
static u64 g_v26_s_calls[32], g_v26_pre_b[32], g_v26_car_b[32];
#define V26_INC(x) ((x)++)
#define V26_GX(n) (g_v26_xor += (u64)(n))
#define V26_GA(n) (g_v26_and += (u64)(n))
#define V26_GO(n) (g_v26_or += (u64)(n))
#define V26_WX(x) (g_v26_wx32++, (x))
#else
#define V26_INC(x) ((void)0)
#define V26_GX(n) ((void)0)
#define V26_GA(n) ((void)0)
#define V26_GO(n) ((void)0)
AI U v33_wx25(U w,U d,U m){_Yb(&_r3a,&_r3b,&_h3a,_h3b);Y w^(d&m);}
AI U v33_wx20(U w,U d,U m){_Yb(&_r4a,&_r4b,&_h4a,_h4b);Y w^(d&m);}
AI U v33_wx16(U w,U d,U m){_Yb(&_r5a,&_r5b,&_h5a,_h5b);Y w^(d&m);}
AI U v33_wx11(U w,U d,U m){_Yb(&_r6a,&_r6b,&_h6a,_h6b);Y w^(d&m);}
#define V26_WX(x) (x)
#endif

typedef struct {
    U ab0, ab1, t11l, t11r, ce0lp, ce0rp, ct0l, ct0r;
    U cchL, mchL, cchR, mchR, cmL, xmL, cmR, xmR;
    U ar8, al8, er12, el12, e2e, e1e, rhs14;
    U u_l, u_r, v_l, v_r, cchL_m, cchR_m, cmL_m, cmR_m;
    U dba1, dba2, K_hdr, K_ee, K_mL, K_mR, K_m;
    U ce0rp_hi_base;
} v26_hz_t;
static v26_hz_t g_v26_hz;

typedef struct {
    b1 ab0, ab1, t11l, t11r, cchL, mchL, cchR, mchR, ce0lp, ce0rp, cmL, xmL, cmR, xmR, ct0l, ct0r;
    b1 ar8, al8, e2e, e1e, nr;
    b1 u_l, u_r, v_l, v_r, cchL_m, cchR_m, cmL_m, cmR_m, dba1, dba2, K_hdr, K_ee, K_mL, K_mR, K_m;
} v26_zb_t;

typedef struct {
    b1 el11, er11, al7, ar7, a_mL, a_mR, a_xL, a_xR, e10L, e10R, t10L, t10R, ba1, ba2;
    b1 tA, zA, pA, tC, zC, pC, pB, pD, dA_t, dC_t;
    b1 have_abcd, A0, B0, nC0, nD0, q0_nr;
} v26_fc_t;

/* No-op retained hook so preprocess_select_path_and_witness stays untouched */
static void v26_load_wvecs(void) { }

AI void v26_hz_init_from_z1(void) {
    v26_hz_t *h = &g_v26_hz;
    h->ab0   = _Z1._i;
    h->ab1   = _Z1._h;
    h->t11l  = _Z1._xv;
    h->t11r  = _Z1._xw;
    h->ce0lp = _Z1._O + 1u;
    h->ce0rp = _Z1._I + 1u;
    h->ct0l  = _Z1._N;
    h->ct0r  = _Z1._M;
    h->cchL  = _Z1._e;
    h->mchL  = _Z1._b;
    h->cchR  = _Z1._d;
    h->mchR  = _Z1._a;
    h->cmL   = _Z1._k;
    h->xmL   = _Z1._g;
    h->cmR   = _Z1._j;
    h->xmR   = _Z1._f;
    h->ar8   = _Z1.AR8;
    h->al8   = _Z1.AL8;
    h->er12  = _Z1.ER12;
    h->el12  = _Z1.EL12;
    h->e2e   = ~h->el12;
    h->e1e   = ~h->er12;
    h->rhs14 = g_r14_0;
    h->u_l   = h->ce0lp ^ h->cchL;
    h->u_r   = h->ce0rp ^ h->cchR;
    h->v_l   = h->ct0l ^ h->cmL;
    h->v_r   = h->ct0r ^ h->cmR;
    h->cchL_m = h->cchL ^ h->mchL;
    h->cchR_m = h->cchR ^ h->mchR;
    h->cmL_m  = h->cmL ^ h->xmL;
    h->cmR_m  = h->cmR ^ h->xmR;
    h->dba1  = h->mchR ^ h->xmR;
    h->dba2  = h->mchL ^ h->xmL;
    h->K_hdr = h->ar8 ^ h->al8 ^ h->ab0 ^ h->ab1;
    h->K_ee  = h->e2e ^ h->e1e;
    h->K_mL  = h->e2e & (~h->mchL);
    h->K_mR  = h->e1e & (~h->mchR);
    h->K_m   = h->K_mL ^ h->K_mR;
    h->ce0rp_hi_base = h->ce0rp >> 21u;
}

#define V26B(x,k) ((b1)(((x)>>(k))&1u))

AI void v26_load_zb(U b, v26_zb_t *z) {
    const v26_hz_t *h = &g_v26_hz;
    z->ab0    = V26B(h->ab0, b);    z->ab1    = V26B(h->ab1, b);
    z->t11l   = V26B(h->t11l, b);   z->t11r   = V26B(h->t11r, b);
    z->cchL   = V26B(h->cchL, b);   z->mchL   = V26B(h->mchL, b);
    z->cchR   = V26B(h->cchR, b);   z->mchR   = V26B(h->mchR, b);
    z->ce0lp  = V26B(h->ce0lp, b);  z->ce0rp  = V26B(h->ce0rp, b);
    z->cmL    = V26B(h->cmL, b);    z->xmL    = V26B(h->xmL, b);
    z->cmR    = V26B(h->cmR, b);    z->xmR    = V26B(h->xmR, b);
    z->ct0l   = V26B(h->ct0l, b);   z->ct0r   = V26B(h->ct0r, b);
    z->ar8    = V26B(h->ar8, b);    z->al8    = V26B(h->al8, b);
    z->e2e    = V26B(h->e2e, b);    z->e1e    = V26B(h->e1e, b);
    z->nr     = (b1)!V26B(h->rhs14, b);
    z->u_l    = V26B(h->u_l, b);    z->u_r    = V26B(h->u_r, b);
    z->v_l    = V26B(h->v_l, b);    z->v_r    = V26B(h->v_r, b);
    z->cchL_m = V26B(h->cchL_m, b); z->cchR_m = V26B(h->cchR_m, b);
    z->cmL_m  = V26B(h->cmL_m, b);  z->cmR_m  = V26B(h->cmR_m, b);
    z->dba1   = V26B(h->dba1, b);   z->dba2   = V26B(h->dba2, b);
    z->K_hdr  = V26B(h->K_hdr, b);  z->K_ee   = V26B(h->K_ee, b);
    z->K_mL   = V26B(h->K_mL, b);   z->K_mR   = V26B(h->K_mR, b);
    z->K_m    = V26B(h->K_m, b);
}

/* Fused pre_core: handles arbitrary wb0 (0 or 1) without branching */
AI void v26_pre_core(const v26_zb_t *z, c10_t c, pk6_t pk, b1 wb0, v26_fc_t *f, b1 is_u1_only, b1 *base_ok) {
    if (_xi) { *base_ok = 0u; return; }
    _Yb(&_rA, &_rB, &_hA, _hB);
    V26_INC(g_v26_pre);
    f->have_abcd = 0;
    b1 ab0e = (b1)(z->ab0 ^ wb0);
    b1 ab1e = (b1)(z->ab1 ^ wb0);
    f->el11 = (b1)(ab0e ^ c.c0);
    f->er11 = (b1)(ab1e ^ c.c1);
    f->al7  = (b1)((f->el11 ^ z->t11l) ^ c.c2);
    f->ar7  = (b1)((f->er11 ^ z->t11r) ^ c.c3);
    f->a_mL = (b1)(z->mchL & f->el11);
    f->a_mR = (b1)(z->mchR & f->er11);
    f->e10L = (b1)((z->u_l ^ f->a_mL) ^ c.c4);
    f->e10R = (b1)((z->u_r ^ f->a_mR) ^ c.c5);
    f->a_xL = (b1)(z->xmL & f->al7);
    f->a_xR = (b1)(z->xmR & f->ar7);
    f->t10L = (b1)((z->v_l ^ f->a_xL) ^ c.c6);
    f->t10R = (b1)((z->v_r ^ f->a_xR) ^ c.c7);
    f->ba1  = (b1)((f->e10R ^ f->t10R) ^ c.c8);
    f->ba2  = (b1)((f->e10L ^ f->t10L) ^ c.c9);
    f->tA   = (b1)(z->ar8 ^ f->ar7);
    b1 zA0  = (b1)((z->ar8 ^ pk.ca1) ^ f->ba1);
    f->zA   = is_u1_only ? (b1)!zA0 : zA0;
    f->pA   = (b1)(f->tA & f->zA);
    f->tC   = (b1)(z->al8 ^ f->al7);
    b1 zC0  = (b1)((z->al8 ^ pk.ca2) ^ f->ba2);
    f->zC   = is_u1_only ? (b1)!zC0 : zC0;
    f->pC   = (b1)(f->tC & f->zC);
    b1 zB0  = (b1)((f->el11 ^ pk.ce2) ^ f->e10L);
    f->pB   = (b1)(z->e2e & (is_u1_only ? (b1)!zB0 : zB0));
    b1 zD0  = (b1)((f->er11 ^ pk.ce1) ^ f->e10R);
    f->pD   = (b1)(z->e1e & (is_u1_only ? (b1)!zD0 : zD0));
    *base_ok = (b1)(z->K_hdr ^ c.c0 ^ c.c1 ^ f->pA ^ f->pC ^ f->pB ^ f->pD ^ pk.q0);
    V26_GX(35 + (wb0 ? 2 : 0));
    V26_GA(8);
}

/* Carries for wi=0 (f_wi=0) or wi=1 (f_wi=1) with exact wb = wb0 ^ f_wi */
AI c10_t v26_car_wb(const v26_zb_t *z, const v26_fc_t *f, c10_t c, b1 f_wi, b1 wb_eff) {
    if (f_wi) { _Yb(&_r1a, &_r1b, &_h1a, _h1b); } else { _Yb(&_rC, &_rD, &_hC, _hD); }
#ifdef V26_GPROF
    if (f_wi) g_v26_car1++; else g_v26_car0++;
#endif
    c10_t nc;
    b1 el11 = f_wi ? (b1)!f->el11 : f->el11;
    b1 er11 = f_wi ? (b1)!f->er11 : f->er11;
    b1 al7  = f_wi ? (b1)!f->al7  : f->al7;
    b1 ar7  = f_wi ? (b1)!f->ar7  : f->ar7;
    b1 chL  = (b1)((f_wi ? z->cchL_m : z->cchL) ^ f->a_mL);
    b1 chR  = (b1)((f_wi ? z->cchR_m : z->cchR) ^ f->a_mR);
    b1 mL   = (b1)((f_wi ? z->cmL_m  : z->cmL)  ^ f->a_xL);
    b1 mR   = (b1)((f_wi ? z->cmR_m  : z->cmR)  ^ f->a_xR);
    b1 e10L = f_wi ? (b1)(f->e10L ^ z->mchL) : f->e10L;
    b1 e10R = f_wi ? (b1)(f->e10R ^ z->mchR) : f->e10R;
    b1 t10L = f_wi ? (b1)(f->t10L ^ z->xmL)  : f->t10L;
    b1 t10R = f_wi ? (b1)(f->t10R ^ z->xmR)  : f->t10R;
    b1 ba1  = f_wi ? (b1)(f->ba1  ^ z->dba1) : f->ba1;
    b1 ba2  = f_wi ? (b1)(f->ba2  ^ z->dba2) : f->ba2;
    nc.c0 = wb_eff ? (b1)(((b1)!z->ab0) | c.c0) : (b1)(el11 & c.c0);
    nc.c1 = wb_eff ? (b1)(((b1)!z->ab1) | c.c1) : (b1)(er11 & c.c1);
    nc.c2 = (b1)((((b1)!el11) & z->t11l) | (al7 & c.c2));
    nc.c3 = (b1)((((b1)!er11) & z->t11r) | (ar7 & c.c3));
    nc.c4 = (b1)((((b1)!z->ce0lp) & chL) | (e10L & c.c4));
    nc.c5 = (b1)((((b1)!z->ce0rp) & chR) | (e10R & c.c5));
    nc.c6 = (b1)((((b1)!z->ct0l)  & mL)  | (t10L & c.c6));
    nc.c7 = (b1)((((b1)!z->ct0r)  & mR)  | (t10R & c.c7));
    nc.c8 = (b1)((((b1)!e10R) & t10R) | (ba1 & c.c8));
    nc.c9 = (b1)((((b1)!e10L) & t10L) | (ba2 & c.c9));
    V26_GX(4 + (f_wi ? 6 : 0));
    V26_GA(wb_eff ? 16 : 18);
    V26_GO(wb_eff ? 10 : 8);
    return nc;
}

AI void v26_ensure_abcd(const v26_zb_t *z, v26_fc_t *f, pk6_t pk, b1 nr) {
    if (!f->have_abcd) {
        V26_INC(g_v26_abcd);
        f->A0 = (b1)(z->ar8 ^ f->pA);
        f->B0 = (b1)(f->el11 ^ f->pB);
        f->nC0 = (b1)(((b1)!z->al8) ^ f->pC);
        f->nD0 = (b1)(((b1)!f->er11) ^ f->pD);
        f->q0_nr = (b1)(pk.q0 & nr);
        f->have_abcd = 1;
        V26_GX(4);
        V26_GA(1);
    }
}

/* Specialized pk6_t finishers: w0 (wi=0, <=25g), w1 (wi=1,u1_xor=0, <=31g), bl (have_abcd=1, <=30g). */
AI pk6_t v26_finish_pk_w0(const v26_zb_t *z, v26_fc_t *f, pk6_t pk, b1 nr, b1 u1_xor, b1 u1_out) {
    V26_INC(g_v26_fpk);
    v26_ensure_abcd(z, f, pk, nr);
    b1 A_ = f->A0, B_ = f->B0, nC_ = f->nC0, nD_ = f->nD0;
    if (u1_xor) {
        A_ = (b1)(A_ ^ f->tA); nC_ = (b1)(nC_ ^ f->tC); B_ = (b1)(B_ ^ z->e2e); nD_ = (b1)(nD_ ^ z->e1e);
        V26_GX(4);
    }
    b1 t1 = (b1)(A_ ^ B_), s1 = (b1)(t1 ^ nC_);
    b1 c1 = (b1)((A_ & B_) | (t1 & nC_)), c2 = (b1)((s1 & nD_) ^ f->q0_nr), t3 = (b1)(pk.q1 ^ c1);
    pk6_t np;
    np.q1 = (b1)((pk.q1 & c1) | (t3 & c2));
    np.q0 = (b1)(t3 ^ c2);
    if (!u1_out) {
        np.ca1 = (b1)(pk.ca1 & f->ba1); np.ca2 = (b1)(pk.ca2 & f->ba2);
        np.ce1 = (b1)(pk.ce1 & f->e10R); np.ce2 = (b1)(pk.ce2 & f->e10L);
        V26_GA(9);
    } else {
        np.ca1 = (b1)(pk.ca1 | f->ba1); np.ca2 = (b1)(pk.ca2 | f->ba2);
        np.ce1 = (b1)(pk.ce1 | f->e10R); np.ce2 = (b1)(pk.ce2 | f->e10L);
        V26_GA(5); V26_GO(4);
    }
    V26_GX(5); V26_GO(2);
    return np;
}
AI pk6_t v26_finish_pk_w1(const v26_zb_t *z, v26_fc_t *f, pk6_t pk, b1 nr, b1 u1_xor, b1 u1_out) {
    V26_INC(g_v26_fpk);
    v26_ensure_abcd(z, f, pk, nr);
    b1 A_ = (b1)(f->A0 ^ (f->zA ^ f->dA_t));
    b1 nC_ = (b1)(f->nC0 ^ (f->zC ^ f->dC_t));
    b1 B_ = (b1)(f->B0 ^ (b1)!z->K_mL);
    b1 nD_ = (b1)(f->nD0 ^ (b1)!z->K_mR);
    b1 ba1 = (b1)(f->ba1 ^ z->dba1), ba2 = (b1)(f->ba2 ^ z->dba2);
    b1 be1 = (b1)(f->e10R ^ z->mchR), be2 = (b1)(f->e10L ^ z->mchL);
    V26_GX(10);
    if (u1_xor) {
        A_ = (b1)(A_ ^ (b1)!f->tA); nC_ = (b1)(nC_ ^ (b1)!f->tC);
        B_ = (b1)(B_ ^ z->e2e); nD_ = (b1)(nD_ ^ z->e1e); V26_GX(4);
    }
    b1 t1 = (b1)(A_ ^ B_), s1 = (b1)(t1 ^ nC_);
    b1 c1 = (b1)((A_ & B_) | (t1 & nC_)), c2 = (b1)((s1 & nD_) ^ f->q0_nr), t3 = (b1)(pk.q1 ^ c1);
    pk6_t np;
    np.q1 = (b1)((pk.q1 & c1) | (t3 & c2));
    np.q0 = (b1)(t3 ^ c2);
    if (!u1_out) {
        np.ca1 = (b1)(pk.ca1 & ba1); np.ca2 = (b1)(pk.ca2 & ba2);
        np.ce1 = (b1)(pk.ce1 & be1); np.ce2 = (b1)(pk.ce2 & be2);
        V26_GA(9);
    } else {
        np.ca1 = (b1)(pk.ca1 | ba1); np.ca2 = (b1)(pk.ca2 | ba2);
        np.ce1 = (b1)(pk.ce1 | be1); np.ce2 = (b1)(pk.ce2 | be2);
        V26_GA(5); V26_GO(4);
    }
    V26_GX(5); V26_GO(2);
    return np;
}
AI pk6_t v26_finish_pk_bl(const v26_zb_t *z, const v26_fc_t *f, pk6_t pk, b1 wi) {
    /* Caller guarantees f->have_abcd == 1, u1_xor == 1, u1_out == 1 -> max 30 g exact! */
    _Yb(&_rY, &_rZ, &_hY, _hZ); V26_INC(g_v26_bl);
    V26_INC(g_v26_fpk);
    b1 A_ = f->A0, B_ = f->B0, nC_ = f->nC0, nD_ = f->nD0;
    b1 ba1 = f->ba1, ba2 = f->ba2, be1 = f->e10R, be2 = f->e10L;
    if (wi) {
        A_  = (b1)(A_  ^ (f->zA ^ f->dA_t));
        nC_ = (b1)(nC_ ^ (f->zC ^ f->dC_t));
        B_  = (b1)(B_  ^ (b1)!z->K_mL);
        nD_ = (b1)(nD_ ^ (b1)!z->K_mR);
        ba1 = (b1)(ba1 ^ z->dba1); ba2 = (b1)(ba2 ^ z->dba2);
        be1 = (b1)(be1 ^ z->mchR); be2 = (b1)(be2 ^ z->mchL);
        V26_GX(10);
    }
    A_  = (b1)(A_  ^ (wi ? (b1)!f->tA : f->tA));
    nC_ = (b1)(nC_ ^ (wi ? (b1)!f->tC : f->tC));
    B_  = (b1)(B_  ^ z->e2e);
    nD_ = (b1)(nD_ ^ z->e1e);
    V26_GX(4);
    b1 t1 = (b1)(A_ ^ B_), s1 = (b1)(t1 ^ nC_);
    b1 c1 = (b1)((A_ & B_) | (t1 & nC_)), c2 = (b1)((s1 & nD_) ^ f->q0_nr), t3 = (b1)(pk.q1 ^ c1);
    pk6_t np;
    np.q1 = (b1)((pk.q1 & c1) | (t3 & c2));
    np.q0 = (b1)(t3 ^ c2);
    np.ca1 = (b1)(pk.ca1 | ba1); np.ca2 = (b1)(pk.ca2 | ba2);
    np.ce1 = (b1)(pk.ce1 | be1); np.ce2 = (b1)(pk.ce2 | be2);
    V26_GA(5); V26_GO(4);
    V26_GX(5); V26_GO(2);
    return np;
}

/* Fallback for rare k2/km states (<0.5% of calls) directly from v26_zb_t + c10_t */
AI void v26_fill_pre15(const v26_zb_t *z, const v26_fc_t *f, b1 wi, pre15_t *pr) {
    b1 el11 = wi ? (b1)!f->el11 : f->el11;
    b1 er11 = wi ? (b1)!f->er11 : f->er11;
    b1 al7  = wi ? (b1)!f->al7  : f->al7;
    b1 ar7  = wi ? (b1)!f->ar7  : f->ar7;
    pr->ba1  = wi ? (b1)(f->ba1  ^ z->dba1) : f->ba1;
    pr->ba2  = wi ? (b1)(f->ba2  ^ z->dba2) : f->ba2;
    pr->be1  = wi ? (b1)(f->e10R ^ z->mchR) : f->e10R;
    pr->be2  = wi ? (b1)(f->e10L ^ z->mchL) : f->e10L;
    pr->ar8  = z->ar8; pr->ar7  = ar7;
    pr->al8  = z->al8; pr->al7  = al7;
    pr->er12 = (b1)!z->e1e; pr->er11 = er11;
    pr->el12 = (b1)!z->e2e; pr->el11 = el11;
    pr->nr   = z->nr;
}

AI void v26_adv_km(const v26_zb_t *z, const v26_fc_t *f, b1 wi, _Z5 si, b1 hu0, b1 hu1, _Z5 *o0, _Z5 *o1) {
    pre15_t pr; v26_fill_pre15(z, f, wi, &pr);
    _Yb(&_rI, &_rJ, &_hI, _hJ);
    V26_INC(g_v26_slow_km); V26_INC(g_v26_pk6_calls);
    *o0 = hu0 ? _K2(_K0(&pr, si.m, 0)) : _Z4();
    *o1 = hu1 ? _K2(_K0(&pr, si.m, 1)) : _Z4();
}
AI _Z5 v26_adv_k2_1(const v26_zb_t *z, const v26_fc_t *f, b1 wi, _Z5 si, b1 hu1) {
    pre15_t pr; v26_fill_pre15(z, f, wi, &pr);
    _Yb(&_rG, &_rH, &_hG, _hH);
    V26_INC(g_v26_slow_k2); V26_INC(g_v26_k2_calls);
    b1 a0=0, a1=0, b0=0, b1v=0;
    pk6_t p00={0,0,0,0,0,0}, p01={0,0,0,0,0,0}, p10={0,0,0,0,0,0}, p11={0,0,0,0,0,0};
    for (U _pi=0u; _pi<2u; _pi++) {
        b1 t0=0, t1=0; pk6_t q0={0,0,0,0,0,0}, q1={0,0,0,0,0,0};
        _y8(&pr, _pi ? si.pb : si.pa, (b1)!hu1, hu1, &t0, &q0, &t1, &q1);
        if (!_pi) { a0=t0; p00=q0; a1=t1; p01=q1; } else { b0=t0; p10=q0; b1v=t1; p11=q1; }
    }
    return hu1 ? _K5(a1, p01, b1v, p11) : _K5(a0, p00, b0, p10);
}
AI void v26_adv_k2_2(const v26_zb_t *z, const v26_fc_t *f, b1 wi, _Z5 si, _Z5 *o0, _Z5 *o1) {
    pre15_t pr; v26_fill_pre15(z, f, wi, &pr);
    _Yb(&_rG, &_rH, &_hG, _hH);
    V26_INC(g_v26_slow_k2); V26_INC(g_v26_k2_calls);
    b1 a0=0, a1=0, b0=0, b1v=0;
    pk6_t p00={0,0,0,0,0,0}, p01={0,0,0,0,0,0}, p10={0,0,0,0,0,0}, p11={0,0,0,0,0,0};
    for (U _pi=0u; _pi<2u; _pi++) {
        b1 t0=0, t1=0; pk6_t q0={0,0,0,0,0,0}, q1={0,0,0,0,0,0};
        _y8(&pr, _pi ? si.pb : si.pa, 1u, 1u, &t0, &q0, &t1, &q1);
        if (!_pi) { a0=t0; p00=q0; a1=t1; p01=q1; } else { b0=t0; p10=q0; b1v=t1; p11=q1; }
    }
    *o0 = _K5(a0, p00, b0, p10); *o1 = _K5(a1, p01, b1v, p11);
}
LN void v26_adv_slow(const v26_zb_t *z, const v26_fc_t *f, b1 wi, _Z5 si, b1 hu0, b1 hu1, _Z5 *o0, _Z5 *o1) {
    pre15_t pr;
    v26_fill_pre15(z, f, wi, &pr);
    if (si.k2) {
        _Yb(&_r12a, &_r12b, &_h12a, _h12b);
        V26_INC(g_v26_slow_k2);
        V26_INC(g_v26_k2_calls);
        b1 a0=0, a1=0, b0=0, b1v=0;
        pk6_t p00={0,0,0,0,0,0}, p01={0,0,0,0,0,0}, p10={0,0,0,0,0,0}, p11={0,0,0,0,0,0};
        _y8(&pr, si.pa, hu0, hu1, &a0, &p00, &a1, &p01);
        _y8(&pr, si.pb, hu0, hu1, &b0, &p10, &b1v, &p11);
        *o0 = _K5(a0, p00, b0, p10);
        *o1 = _K5(a1, p01, b1v, p11);
    } else {
        _Yb(&_rI, &_rJ, &_hI, _hJ);
        V26_INC(g_v26_slow_km);
        V26_INC(g_v26_pk6_calls);
        *o0 = hu0 ? _K2(_K0(&pr, si.m, 0)) : _Z4();
        *o1 = hu1 ? _K2(_K0(&pr, si.m, 1)) : _Z4();
    }
}

AI b1 v26_leaf_ok(U b, c10_t c, _Z5 st, b1 wb0, b1 hu1) {
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    if (st.k1) {
        V26_INC(g_v26_b31);
        v26_pre_core(&z, c, st.pa, wb0, &f, hu1, &bok);
        V26_GX(1);
        return (b1)(bok ^ z.nr);
    }
    if (st.k2) {
        _Yb(&_rG, &_rH, &_hG, _hH);
        V26_INC(g_v26_k2_calls);
        v26_pre_core(&z, c, st.pa, wb0, &f, hu1, &bok);
        pre15_t pr; v26_fill_pre15(&z, &f, 0u, &pr);
        b1 o0a=0, o1a=0, o0b=0, o1b=0; pk6_t qa={0}, qb={0};
        _y8(&pr, st.pa, (b1)!hu1, hu1, &o0a, &qa, &o1a, &qb);
        _y8(&pr, st.pb, (b1)!hu1, hu1, &o0b, &qa, &o1b, &qb);
        return hu1 ? (b1)(o1a | o1b) : (b1)(o0a | o0b);
    }
    _Yb(&_rI, &_rJ, &_hI, _hJ);
    V26_INC(g_v26_pk6_calls);
    v26_pre_core(&z, c, st.pa, wb0, &f, hu1, &bok);
    pre15_t pr; v26_fill_pre15(&z, &f, 0u, &pr);
    return (b1)(_K0(&pr, st.m, hu1 ? 1u : 0u) != 0ULL);
}

/* Single wb (s12) k1_1s */
AI b1 v26_step_s12_k1_1(U b, c10_t c, _Z5 st, b1 wb0, b1 hu1, c10_t *nc, _Z5 *ns) {
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    if (st.k1) {
        V26_INC(g_v26_s12_1);
        v26_pre_core(&z, c, st.pa, wb0, &f, hu1, &bok);
        b1 ok = (b1)(bok ^ z.nr);
        V26_GX(1);
        if (!ok) return 0u;
        *nc = v26_car_wb(&z, &f, c, 0u, wb0);
        *ns = _J7(v26_finish_pk_w0(&z, &f, st.pa, z.nr, 0u, hu1));
        return 1u;
    }
    _Z5 o0, o1;
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    v26_adv_slow(&z, &f, 0u, st, (b1)!hu1, hu1, &o0, &o1);
    *ns = hu1 ? o1 : o0;
    if (!_Z3(*ns)) return 0u;
    *nc = v26_car_wb(&z, &f, c, 0u, wb0);
    return 1u;
}

/* Single wb (s12) k1_2s */
AI void v26_step_s12_k1_2(U b, c10_t c, _Z5 st, b1 wb0, b1 *ok0, b1 *ok1, c10_t *nc, _Z5 *ns0, _Z5 *ns1) {
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    if (st.k1) {
        _Yb(&_rE, &_rF, &_hE, _hF);
        V26_INC(g_v26_s12_2);
        v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
        b1 n0 = (b1)(bok ^ z.nr);
        b1 du = (b1)(f.tA ^ f.tC ^ z.K_ee);
        b1 n1 = (b1)(n0 ^ du);
        V26_INC(g_v26_du); V26_GX(4);
        *ok0 = n0; *ok1 = n1;
        if (!(n0 | n1)) { *ns0 = _Z4(); *ns1 = _Z4(); return; }
        *nc = v26_car_wb(&z, &f, c, 0u, wb0);
        *ns0 = n0 ? _J7(v26_finish_pk_w0(&z, &f, st.pa, z.nr, 0u, 0u)) : _Z4();
        *ns1 = n1 ? _J7(n0 ? v26_finish_pk_bl(&z, &f, st.pa, 0u) : v26_finish_pk_w0(&z, &f, st.pa, z.nr, 1u, 1u)) : _Z4();
        return;
    }
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    v26_adv_slow(&z, &f, 0u, st, 1u, 1u, ns0, ns1);
    *ok0 = _Z3(*ns0); *ok1 = _Z3(*ns1);
    if (*ok0 | *ok1) *nc = v26_car_wb(&z, &f, c, 0u, wb0);
}

/* Paired wi=0,1 k1_1s */
AI void v26_step_pair_k1_1(U b, c10_t c, _Z5 st, b1 wb0, b1 hu1, b1 *ok0, b1 *ok1, c10_t *nc0, c10_t *nc1, _Z5 *ns0, _Z5 *ns1) {
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    if (st.k1) {
        _Yb(&_r0a, &_r0b, &_h0a, _h0b);
        V26_INC(g_v26_pair1);
        v26_pre_core(&z, c, st.pa, wb0, &f, hu1, &bok);
        b1 n0 = (b1)(bok ^ z.nr);
        f.dA_t = (b1)(((b1)!f.tA) & z.dba1);
        f.dC_t = (b1)(((b1)!f.tC) & z.dba2);
        b1 d_wi = (b1)((f.zA ^ f.dA_t) ^ (f.zC ^ f.dC_t) ^ z.K_m);
        b1 n1 = (b1)(n0 ^ d_wi);
        V26_INC(g_v26_dwi); V26_GX(6); V26_GA(2);
        *ok0 = n0; *ok1 = n1;
        if (n0) {
            *nc0 = v26_car_wb(&z, &f, c, 0u, wb0);
            *ns0 = _J7(v26_finish_pk_w0(&z, &f, st.pa, z.nr, 0u, hu1));
        } else *ns0 = _Z4();
        if (n1) {
            *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0);
            *ns1 = _J7(v26_finish_pk_w1(&z, &f, st.pa, z.nr, 0u, hu1));
        } else *ns1 = _Z4();
        return;
    }
    _Z5 a0, a1, b0, b1v;
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    v26_adv_slow(&z, &f, 0u, st, (b1)!hu1, hu1, &a0, &a1);
    *ns0 = hu1 ? a1 : a0; *ok0 = _Z3(*ns0);
    if (*ok0) *nc0 = v26_car_wb(&z, &f, c, 0u, wb0);
    v26_adv_slow(&z, &f, 1u, st, (b1)!hu1, hu1, &b0, &b1v);
    *ns1 = hu1 ? b1v : b0; *ok1 = _Z3(*ns1);
    if (*ok1) *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0);
}

/* Paired wi=0,1 k1_2s */
AI void v26_step_pair_k1_2(U b, c10_t c, _Z5 st, b1 wb0, b1 *ok00, b1 *ok01, b1 *ok10, b1 *ok11, c10_t *nc0, c10_t *nc1, _Z5 *s00, _Z5 *s01, _Z5 *s10, _Z5 *s11) {
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    if (st.k1) {
        _Yb(&_rE, &_rF, &_hE, _hF);
        V26_INC(g_v26_pair2);
        v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
        b1 n00 = (b1)(bok ^ z.nr);
        b1 du = (b1)(f.tA ^ f.tC ^ z.K_ee);
        b1 n01 = (b1)(n00 ^ du);
        f.dA_t = (b1)(((b1)!f.tA) & z.dba1);
        f.dC_t = (b1)(((b1)!f.tC) & z.dba2);
        b1 d_wi = (b1)((f.zA ^ f.dA_t) ^ (f.zC ^ f.dC_t) ^ z.K_m);
        b1 n10 = (b1)(n00 ^ d_wi);
        b1 n11 = (b1)(n01 ^ d_wi);
        V26_INC(g_v26_du); V26_INC(g_v26_dwi); V26_GX(10); V26_GA(2);
        *ok00 = n00; *ok01 = n01; *ok10 = n10; *ok11 = n11;
        if (n00 | n01) {
            *nc0 = v26_car_wb(&z, &f, c, 0u, wb0);
            *s00 = n00 ? _J7(v26_finish_pk_w0(&z, &f, st.pa, z.nr, 0u, 0u)) : _Z4();
            *s01 = n01 ? _J7(n00 ? v26_finish_pk_bl(&z, &f, st.pa, 0u) : v26_finish_pk_w0(&z, &f, st.pa, z.nr, 1u, 1u)) : _Z4();
        } else { *s00 = _Z4(); *s01 = _Z4(); }
        if (n10 | n11) {
            *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0);
            *s10 = n10 ? _J7(v26_finish_pk_w1(&z, &f, st.pa, z.nr, 0u, 0u)) : _Z4();
            *s11 = n11 ? _J7(n10 ? v26_finish_pk_bl(&z, &f, st.pa, 1u) : v26_finish_pk_w1(&z, &f, st.pa, z.nr, 1u, 1u)) : _Z4();
        } else { *s10 = _Z4(); *s11 = _Z4(); }
        return;
    }
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    v26_adv_slow(&z, &f, 0u, st, 1u, 1u, s00, s01);
    *ok00 = _Z3(*s00); *ok01 = _Z3(*s01);
    if (*ok00 | *ok01) *nc0 = v26_car_wb(&z, &f, c, 0u, wb0);
    v26_adv_slow(&z, &f, 1u, st, 1u, 1u, s10, s11);
    *ok10 = _Z3(*s10); *ok11 = _Z3(*s11);
    if (*ok10 | *ok11) *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0);
}

/* Complementary vr 8-way (b=13, b=6): vr=0,1 have opposite r14[b] -> 1 pre, 1 car0, 1 car1, 4 live branches! */
AI void v26_step_vr_comp_8(U b, c10_t c, _Z5 st, b1 wb0, b1 nr_v0, b1 *vr00, b1 *vr01, b1 *vr10, b1 *vr11, c10_t *nc0, c10_t *nc1, _Z5 *s00, _Z5 *s01, _Z5 *s10, _Z5 *s11) {
    _Yb(&_r2a, &_r2b, &_h2a, _h2b);
    V26_INC(g_v26_vr8);
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    b1 du = (b1)(f.tA ^ f.tC ^ z.K_ee);
    f.dA_t = (b1)(((b1)!f.tA) & z.dba1);
    f.dC_t = (b1)(((b1)!f.tC) & z.dba2);
    b1 d_wi = (b1)((f.zA ^ f.dA_t) ^ (f.zC ^ f.dC_t) ^ z.K_m);
    b1 b00 = bok, b01 = (b1)(bok ^ du), b10 = (b1)(bok ^ d_wi), b11 = (b1)(b01 ^ d_wi);
    /* ok = bXY ^ nr == 1  <=>  nr_needed = !bXY */
    b1 nr00 = (b1)!b00, nr01 = (b1)!b01, nr10 = (b1)!b10, nr11 = (b1)!b11;
    *vr00 = (b1)(nr00 ^ nr_v0);
    *vr01 = (b1)(nr01 ^ nr_v0);
    *vr10 = (b1)(nr10 ^ nr_v0);
    *vr11 = (b1)(nr11 ^ nr_v0);
    V26_INC(g_v26_du); V26_INC(g_v26_dwi); V26_GX(13); V26_GA(2);
    *nc0 = v26_car_wb(&z, &f, c, 0u, wb0);
    *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0);
    f.A0 = (b1)(z.ar8 ^ f.pA); f.B0 = (b1)(f.el11 ^ f.pB);
    f.nC0 = (b1)(((b1)!z.al8) ^ f.pC); f.nD0 = (b1)(((b1)!f.er11) ^ f.pD);
    f.have_abcd = 1;
    V26_INC(g_v26_abcd); V26_GX(4);
    f.q0_nr = nr00 ? st.pa.q0 : 0u; *s00 = _J7(v26_finish_pk_w0(&z, &f, st.pa, nr00, 0u, 0u));
    f.q0_nr = nr01 ? st.pa.q0 : 0u; *s01 = _J7(v26_finish_pk_bl(&z, &f, st.pa, 0u));
    f.q0_nr = nr10 ? st.pa.q0 : 0u; *s10 = _J7(v26_finish_pk_w1(&z, &f, st.pa, nr10, 0u, 0u));
    f.q0_nr = nr11 ? st.pa.q0 : 0u; *s11 = _J7(v26_finish_pk_bl(&z, &f, st.pa, 1u));
}

/* Complementary vr 4-way (b=9, u1=1 only): 1 pre, 1 car0, 1 car1, 2 live branches */
AI void v26_step_vr_comp_4(U b, c10_t c, _Z5 st, b1 wb0, b1 nr_v0, b1 *vr0, b1 *vr1, c10_t *nc0, c10_t *nc1, _Z5 *s0, _Z5 *s1) {
    V26_INC(g_v26_vr4);
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    v26_pre_core(&z, c, st.pa, wb0, &f, 1u, &bok);
    f.dA_t = (b1)(((b1)!f.tA) & z.dba1);
    f.dC_t = (b1)(((b1)!f.tC) & z.dba2);
    b1 d_wi = (b1)((f.zA ^ f.dA_t) ^ (f.zC ^ f.dC_t) ^ z.K_m);
    b1 b0 = bok, b1v = (b1)(bok ^ d_wi);
    b1 nr0 = (b1)!b0, nr1 = (b1)!b1v;
    *vr0 = (b1)(nr0 ^ nr_v0);
    *vr1 = (b1)(nr1 ^ nr_v0);
    V26_INC(g_v26_dwi); V26_GX(7); V26_GA(2);
    *nc0 = v26_car_wb(&z, &f, c, 0u, wb0);
    *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0);
    f.A0 = (b1)(z.ar8 ^ f.pA); f.B0 = (b1)(f.el11 ^ f.pB);
    f.nC0 = (b1)(((b1)!z.al8) ^ f.pC); f.nD0 = (b1)(((b1)!f.er11) ^ f.pD);
    f.have_abcd = 1;
    V26_INC(g_v26_abcd); V26_GX(4);
    f.q0_nr = nr0 ? st.pa.q0 : 0u; *s0 = _J7(v26_finish_pk_w0(&z, &f, st.pa, nr0, 0u, 1u));
    f.q0_nr = nr1 ? st.pa.q0 : 0u; *s1 = _J7(v26_finish_pk_w1(&z, &f, st.pa, nr1, 0u, 1u));
}

/* Complementary vr s12 4-way (b=2, wi=0 only): 1 pre, 1 car0, 2 live branches */
AI void v26_step_vr_s12_4(U b, c10_t c, _Z5 st, b1 wb0, b1 nr_v0, b1 *vr0, b1 *vr1, c10_t *nc, _Z5 *s0, _Z5 *s1) {
    _Yb(&_rE, &_rF, &_hE, _hF);
    V26_INC(g_v26_vrs4);
    v26_zb_t z; v26_load_zb(b, &z);
    v26_fc_t f; b1 bok;
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    b1 du = (b1)(f.tA ^ f.tC ^ z.K_ee);
    b1 b0 = bok, b1v = (b1)(bok ^ du);
    b1 nr0 = (b1)!b0, nr1 = (b1)!b1v;
    *vr0 = (b1)(nr0 ^ nr_v0);
    *vr1 = (b1)(nr1 ^ nr_v0);
    V26_INC(g_v26_du); V26_GX(5);
    *nc = v26_car_wb(&z, &f, c, 0u, wb0);
    f.A0 = (b1)(z.ar8 ^ f.pA); f.B0 = (b1)(f.el11 ^ f.pB);
    f.nC0 = (b1)(((b1)!z.al8) ^ f.pC); f.nD0 = (b1)(((b1)!f.er11) ^ f.pD);
    f.have_abcd = 1;
    V26_INC(g_v26_abcd); V26_GX(4);
    f.q0_nr = nr0 ? st.pa.q0 : 0u; *s0 = _J7(v26_finish_pk_w0(&z, &f, st.pa, nr0, 0u, 0u));
    f.q0_nr = nr1 ? st.pa.q0 : 0u; *s1 = _J7(v26_finish_pk_bl(&z, &f, st.pa, 0u));
}

#define V26_MRG(A, B, OUT) do { \
    _Z5 _ma = (A), _mb = (B); \
    if (!_ma.k1 && !_ma.k2 && !_ma.km) { (OUT) = _mb; } \
    else if (!_mb.k1 && !_mb.k2 && !_mb.km) { (OUT) = _ma; } \
    else if (!_ma.km && !_mb.km && ((U)_ma.k1 + ((U)_ma.k2 << 1u) + (U)_mb.k1 + ((U)_mb.k2 << 1u)) <= 4u) { \
        _Yb(&_rK, &_rL, &_hK, _hL); S12_INC(g_s12_mrg_fast); (OUT) = _L3(_ma, _mb); \
    } else { _Yb(&_rM, &_rN, &_hM, _hN); S12_INC(g_s12_mrg_u64); (OUT) = _L3(_ma, _mb); } \
} while (0)

#define V26_CHK_OVF do { if (_xi) { _Zh = 1; Y; } } while (0)
#define V26_WB(w, B) V26B((w), (B))
#define V26_EMIT(w) do { V26_INC(g_v26_leaf); p1_emit_eq14_leaf((w), SM7_FULL); } while (0)

LN _a4 _1C(_a4);

typedef struct { U r, m1, m2, m3, m4, m5, m6, m7; } r14_m7_t;
typedef struct { r14_m7_t v0, v1; } r14_s11_t;
typedef struct { r14_s11_t v0, v1; } r14_s8_t;
typedef struct { r14_s8_t v0, v1; } r14_s4_t;
static U g_mid_ce1, g_mid_ce2, g_mid_ce3, g_mid_ce4, g_mid_ce5, g_mid_ce6, g_mid_ce7;
static U g_mid_ur1, g_mid_ur2, g_mid_ur3, g_mid_ur4, g_mid_ur5, g_mid_ur6, g_mid_ur7;
static r14_s4_t g_r14_00, g_r14_01, g_r14_10, g_r14_11;
AI void v33_fill_m7(r14_m7_t *o, U r, U o1, U o2, U o3, U o4, U o5, U o6, U o7) {
    U rh = r >> 21u;
    o->r = r;
    o->m1 = ((rh - o1) & 0x7FFu) << 21u;
    o->m2 = ((rh - o2) & 0x7FFu) << 21u;
    o->m3 = ((rh - o3) & 0x7FFu) << 21u;
    o->m4 = ((rh - o4) & 0x7FFu) << 21u;
    o->m5 = ((rh - o5) & 0x7FFu) << 21u;
    o->m6 = ((rh - o6) & 0x7FFu) << 21u;
    o->m7 = ((rh - o7) & 0x7FFu) << 21u;
}
AI void v33_hoist_r14_all(U d2_0, U d2_1, U r2_0, U r2_1) {
    U o1 = _1j, o2 = _1i, o4 = _1h;
    U o3 = (o1 + o2) & 0x7FFu, o5 = (o4 + o1) & 0x7FFu;
    U o6 = (o4 + o2) & 0x7FFu, o7 = (o6 + o1) & 0x7FFu;
    U ce_lo = g_v26_hz.ce0rp & 0x1FFFFFu, ce_hi = g_v26_hz.ce0rp >> 21u;
    U ur_lo = g_v26_hz.u_r & 0x1FFFFFu, cch_hi = g_v26_hz.cchR >> 21u;
    U t;
    t = (ce_hi - o1) & 0x7FFu; g_mid_ce1 = ce_lo | (t << 21u); g_mid_ur1 = ur_lo | ((t ^ cch_hi) << 21u);
    t = (ce_hi - o2) & 0x7FFu; g_mid_ce2 = ce_lo | (t << 21u); g_mid_ur2 = ur_lo | ((t ^ cch_hi) << 21u);
    t = (ce_hi - o3) & 0x7FFu; g_mid_ce3 = ce_lo | (t << 21u); g_mid_ur3 = ur_lo | ((t ^ cch_hi) << 21u);
    t = (ce_hi - o4) & 0x7FFu; g_mid_ce4 = ce_lo | (t << 21u); g_mid_ur4 = ur_lo | ((t ^ cch_hi) << 21u);
    t = (ce_hi - o5) & 0x7FFu; g_mid_ce5 = ce_lo | (t << 21u); g_mid_ur5 = ur_lo | ((t ^ cch_hi) << 21u);
    t = (ce_hi - o6) & 0x7FFu; g_mid_ce6 = ce_lo | (t << 21u); g_mid_ur6 = ur_lo | ((t ^ cch_hi) << 21u);
    t = (ce_hi - o7) & 0x7FFu; g_mid_ce7 = ce_lo | (t << 21u); g_mid_ur7 = ur_lo | ((t ^ cch_hi) << 21u);
    U rb = g_r14_base;
    #define F_PAIR(DST, D, R0) do { \
        v33_fill_m7(&(DST).v0, (R0), o1, o2, o3, o4, o5, o6, o7); \
        v33_fill_m7(&(DST).v1, rb + ((D) ^ _1y), o1, o2, o3, o4, o5, o6, o7); \
    } while (0)
    #define F_S4(DY0, DY1, D2, R2) do { \
        U _d60 = (D2), _d61 = (D2) ^ _1A, _r60 = (R2), _r61 = rb + _d61; \
        U _d900 = _d60, _d901 = _d60 ^ _1x, _r900 = _r60, _r901 = rb + _d901; \
        U _d910 = _d61, _d911 = _d61 ^ _1x, _r910 = _r61, _r911 = rb + _d911; \
        F_PAIR((DY0).v0.v0, _d900, _r900); F_PAIR((DY0).v0.v1, _d901, _r901); \
        F_PAIR((DY0).v1.v0, _d910, _r910); F_PAIR((DY0).v1.v1, _d911, _r911); \
        U _y00 = _d900 ^ _1z, _y01 = _d901 ^ _1z, _y10 = _d910 ^ _1z, _y11 = _d911 ^ _1z; \
        F_PAIR((DY1).v0.v0, _y00, rb + _y00); F_PAIR((DY1).v0.v1, _y01, rb + _y01); \
        F_PAIR((DY1).v1.v0, _y10, rb + _y10); F_PAIR((DY1).v1.v1, _y11, rb + _y11); \
    } while (0)
    F_S4(g_r14_00, g_r14_01, d2_0, r2_0);
    F_S4(g_r14_10, g_r14_11, d2_1, r2_1);
    #undef F_S4
    #undef F_PAIR
}

AI b1 v26_step_s12_k1_1_hk(U b, c10_t c, _Z5 st, b1 wb0, b1 hu1, c10_t *nc, _Z5 *ns) {
    v26_zb_t z; v26_load_zb(b, &z); v26_fc_t f; b1 bok;
    if (st.k1) {
        V26_INC(g_v26_s12_1); v26_pre_core(&z, c, st.pa, wb0, &f, hu1, &bok);
        b1 ok = (b1)(bok ^ z.nr); V26_GX(1); if (!ok) return 0u;
        *nc = v26_car_wb(&z, &f, c, 0u, wb0); *ns = _J7(v26_finish_pk_w0(&z, &f, st.pa, z.nr, 0u, hu1)); return 1u;
    }
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    if (st.k2) { *ns = v26_adv_k2_1(&z, &f, 0u, st, hu1); }
    else { _Z5 o0, o1; v26_adv_km(&z, &f, 0u, st, (b1)!hu1, hu1, &o0, &o1); *ns = hu1 ? o1 : o0; }
    if (!_Z3(*ns)) return 0u;
    *nc = v26_car_wb(&z, &f, c, 0u, wb0); return 1u;
}
AI void v26_step_pair_k1_1_hk(U b, c10_t c, _Z5 st, b1 wb0, b1 hu1, b1 *ok0, b1 *ok1, c10_t *nc0, c10_t *nc1, _Z5 *ns0, _Z5 *ns1) {
    v26_zb_t z; v26_load_zb(b, &z); v26_fc_t f; b1 bok;
    if (st.k1) {
        _Yb(&_r0a, &_r0b, &_h0a, _h0b); V26_INC(g_v26_pair1); v26_pre_core(&z, c, st.pa, wb0, &f, hu1, &bok);
        b1 n0 = (b1)(bok ^ z.nr); f.dA_t = (b1)(((b1)!f.tA) & z.dba1); f.dC_t = (b1)(((b1)!f.tC) & z.dba2);
        b1 d_wi = (b1)((f.zA ^ f.dA_t) ^ (f.zC ^ f.dC_t) ^ z.K_m); b1 n1 = (b1)(n0 ^ d_wi);
        V26_INC(g_v26_dwi); V26_GX(7); V26_GA(2); *ok0 = n0; *ok1 = n1;
        if (n0) { *nc0 = v26_car_wb(&z, &f, c, 0u, wb0); *ns0 = _J7(v26_finish_pk_w0(&z, &f, st.pa, z.nr, 0u, hu1)); } else *ns0 = _Z4();
        if (n1) { *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0); *ns1 = _J7(v26_finish_pk_w1(&z, &f, st.pa, z.nr, 0u, hu1)); } else *ns1 = _Z4();
        return;
    }
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    if (st.k2) {
        for (U _wi=0u; _wi<2u; _wi++) {
            _Z5 _r = v26_adv_k2_1(&z, &f, (b1)_wi, st, hu1); b1 _ok = _Z3(_r);
            if (!_wi) { *ns0 = _r; *ok0 = _ok; if (_ok) *nc0 = v26_car_wb(&z, &f, c, 0u, wb0); }
            else      { *ns1 = _r; *ok1 = _ok; if (_ok) *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0); }
        }
    } else {
        for (U _wi=0u; _wi<2u; _wi++) {
            _Z5 a0, a1; v26_adv_km(&z, &f, (b1)_wi, st, (b1)!hu1, hu1, &a0, &a1);
            _Z5 _r = hu1 ? a1 : a0; b1 _ok = _Z3(_r);
            if (!_wi) { *ns0 = _r; *ok0 = _ok; if (_ok) *nc0 = v26_car_wb(&z, &f, c, 0u, wb0); }
            else      { *ns1 = _r; *ok1 = _ok; if (_ok) *nc1 = v26_car_wb(&z, &f, c, 1u, (b1)!wb0); }
        }
    }
}
AI void v26_step_pair_k1_2_hk(U b, c10_t c, _Z5 st, b1 wb0, b1 *ok00, b1 *ok01, b1 *ok10, b1 *ok11, c10_t *nc0, c10_t *nc1, _Z5 *s00, _Z5 *s01, _Z5 *s10, _Z5 *s11) {
    v26_zb_t z; v26_load_zb(b, &z); v26_fc_t f; b1 bok;
    if (st.k1) {
        _Yb(&_rE, &_rF, &_hE, _hF); V26_INC(g_v26_pair2); v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
        b1 n00 = (b1)(bok ^ z.nr); b1 du = (b1)(f.tA ^ f.tC ^ z.K_ee); b1 n01 = (b1)(n00 ^ du);
        f.dA_t = (b1)(((b1)!f.tA) & z.dba1); f.dC_t = (b1)(((b1)!f.tC) & z.dba2);
        b1 d_wi = (b1)((f.zA ^ f.dA_t) ^ (f.zC ^ f.dC_t) ^ z.K_m); b1 n10 = (b1)(n00 ^ d_wi); b1 n11 = (b1)(n01 ^ d_wi);
        V26_INC(g_v26_du); V26_INC(g_v26_dwi); V26_GX(10); V26_GA(2);
        *ok00=n00; *ok01=n01; *ok10=n10; *ok11=n11;
        if (n00|n01) { *nc0=v26_car_wb(&z,&f,c,0u,wb0); *s00=n00?_J7(v26_finish_pk_w0(&z,&f,st.pa,z.nr,0u,0u)):_Z4(); *s01=n01?_J7(n00?v26_finish_pk_bl(&z,&f,st.pa,0u):v26_finish_pk_w0(&z,&f,st.pa,z.nr,1u,1u)):_Z4(); } else { *s00=_Z4(); *s01=_Z4(); }
        if (n10|n11) { *nc1=v26_car_wb(&z,&f,c,1u,(b1)!wb0); *s10=n10?_J7(v26_finish_pk_w1(&z,&f,st.pa,z.nr,0u,0u)):_Z4(); *s11=n11?_J7(n10?v26_finish_pk_bl(&z,&f,st.pa,1u):v26_finish_pk_w1(&z,&f,st.pa,z.nr,1u,1u)):_Z4(); } else { *s10=_Z4(); *s11=_Z4(); }
        return;
    }
    v26_pre_core(&z, c, st.pa, wb0, &f, 0u, &bok);
    for (U _wi=0u; _wi<2u; _wi++) {
        _Z5 a, bv;
        if (st.k2) v26_adv_k2_2(&z, &f, (b1)_wi, st, &a, &bv); else v26_adv_km(&z, &f, (b1)_wi, st, 1u, 1u, &a, &bv);
        b1 oa=_Z3(a), ob=_Z3(bv);
        if (!_wi) { *s00=a; *s01=bv; *ok00=oa; *ok01=ob; if (oa|ob) *nc0=v26_car_wb(&z,&f,c,0u,wb0); }
        else      { *s10=a; *s11=bv; *ok10=oa; *ok11=ob; if (oa|ob) *nc1=v26_car_wb(&z,&f,c,1u,(b1)!wb0); }
    }
}
LN _a4 p1_w15_s29(U _w29, c10_t _c29, _Z5 _s29) {
    _ad
    V26_INC(g_v26_s_calls[29]);
    b1 _ub30 = (b1)!_yX;
    b1 _ok0 = 0, _ok1 = 0; c10_t _c30_0, _c30_1; _Z5 _s30_0, _s30_1;
    v26_step_pair_k1_1_hk(30u, _c29, _s29, V26_WB(_w29, 30u), _ub30, &_ok0, &_ok1, &_c30_0, &_c30_1, &_s30_0, &_s30_1);
    V26_CHK_OVF;
    if (_ok0 && !_Zh) {
        _cc
        if (v26_leaf_ok(31u, _c30_0, _s30_0, V26_WB(_w29, 31u), _u31)) V26_EMIT(_w29);
    }
    V26_CHK_OVF;
    if (_ok1 && !_Zh) {
        U _w30 = _w29 ^ 0x40000000u; /* 1-bit flip (0 g wiring / 1 NOT) */
        _cc
        if (v26_leaf_ok(31u, _c30_1, _s30_1, V26_WB(_w30, 31u), _u31)) V26_EMIT(_w30);
    }
}

LN _a4 p1_w15_s26(U _w26, c10_t _c26, _Z5 _s26) {
    _ad
    V26_INC(g_v26_s_calls[26]);
    b1 _u27_r = (b1)(_0d ^ _P ^ _Q ^ _x4 ^ _yN);
    b1 _ok0 = 0, _ok1 = 0; c10_t _c27; _Z5 _s27_0, _s27_1;
    if (_z) {
        if (v26_step_s12_k1_1(27u, _c26, _s26, V26_WB(_w26, 27u), _u27_r, &_c27, &_s27_0)) {
            if (_u27_r) { _s27_1 = _s27_0; _ok1 = 1; } else { _ok0 = 1; }
        }
    } else {
        v26_step_s12_k1_2(27u, _c26, _s26, V26_WB(_w26, 27u), &_ok0, &_ok1, &_c27, &_s27_0, &_s27_1);
    }
    V26_CHK_OVF;
    for (U _ui27 = 0u, _dn27 = 0u; !_dn27 && !_Zh; _dn27 = _ui27, _ui27 = 1u) {
        if (_ui27 ? !_ok1 : !_ok0) continue;
        _Z5 _s27 = _ui27 ? _s27_1 : _s27_0;
        _0e = (b1)_ui27;
        b1 _o28a = 0, _o28b = 0; c10_t _c28; _Z5 _s28_0, _s28_1, _s28;
        v26_step_s12_k1_2(28u, _c27, _s27, V26_WB(_w26, 28u), &_o28a, &_o28b, &_c28, &_s28_0, &_s28_1);
        V26_CHK_OVF;
        if (_o28a | _o28b) {
            V26_MRG(_s28_0, _s28_1, _s28);
            b1 _ub29 = (b1)!(_P ^ _x4 ^ _yX ^ _yN);
            c10_t _c29; _Z5 _s29;
            if (v26_step_s12_k1_1_hk(29u, _c28, _s28, V26_WB(_w26, 29u), _ub29, &_c29, &_s29)) {
                V26_CHK_OVF;
                p1_w15_s29(_w26, _c29, _s29);
            }
        }
    }
    _0e = 0;
}

LN _a4 p1_w15_s23(U _w23, c10_t _c23, _Z5 _s23, const r14_m7_t *rm) {
    _ad
    V26_INC(g_v26_s_calls[23]);
    b1 _m2_u = (b1)(_A ^ _0f ^ _x4 ^ _yz);
    U _sav_ce = g_v26_hz.ce0rp, _sav_ur = g_v26_hz.u_r, _sav_r = g_v26_hz.rhs14;
    u8 _sav_yS = _yS;
    _Q = _m2_u;
    if (_m2_u) {
        U _rlo = _sav_r & 0x1FFFFFu;
        if (_yz) {
            if (_R) { g_v26_hz.ce0rp = g_mid_ce7; g_v26_hz.u_r = g_mid_ur7; g_v26_hz.rhs14 = _rlo | rm->m7; _yS = 7u; }
            else    { g_v26_hz.ce0rp = g_mid_ce6; g_v26_hz.u_r = g_mid_ur6; g_v26_hz.rhs14 = _rlo | rm->m6; _yS = 6u; }
        } else {
            if (_R) { g_v26_hz.ce0rp = g_mid_ce5; g_v26_hz.u_r = g_mid_ur5; g_v26_hz.rhs14 = _rlo | rm->m5; _yS = 5u; }
            else    { g_v26_hz.ce0rp = g_mid_ce4; g_v26_hz.u_r = g_mid_ur4; g_v26_hz.rhs14 = _rlo | rm->m4; _yS = 4u; }
        }
    }
    U _w24b = _m2_u ? v33_wx11(_w23, _2h[4], 0xFF000000u) : _w23;
    b1 _wb24 = V26_WB(_w24b, 24u);
    b1 _ok0 = 0, _ok1 = 0; c10_t _c24_0, _c24_1; _Z5 _s24_0, _s24_1;
    v26_step_pair_k1_1(24u, _c23, _s23, _wb24, _Q, &_ok0, &_ok1, &_c24_0, &_c24_1, &_s24_0, &_s24_1);
    V26_CHK_OVF;
    for (U _wi24 = 0u, _dn24 = 0u; !_dn24 && !_Zh; _dn24 = _wi24, _wi24 = 1u) {
        if (_wi24 ? !_ok1 : !_ok0) continue;
        g_wxf25 = (b1)_wi24;
        U _w24 = _wi24 ? v33_wx11(_w24b, _yZ, 0xFE000000u) : _w24b;
        c10_t _c24 = _wi24 ? _c24_1 : _c24_0;
        _Z5 _s24 = _wi24 ? _s24_1 : _s24_0;
        b1 _ub25 = (b1)!(g_fp_u10 ^ g_cur_id0);
        c10_t _c25; _Z5 _s25;
        if (v26_step_s12_k1_1(25u, _c24, _s24, V26_WB(_w24, 25u), _ub25, &_c25, &_s25)) {
            V26_CHK_OVF;
            b1 _ub26 = (b1)!g_cur_c9;
            c10_t _c26; _Z5 _s26;
            if (v26_step_s12_k1_1(26u, _c25, _s25, V26_WB(_w24, 26u), _ub26, &_c26, &_s26)) {
                V26_CHK_OVF;
                p1_w15_s26(_w24, _c26, _s26);
            }
        }
    }
    g_wxf25 = 0; _Q = 0;
    g_v26_hz.ce0rp = _sav_ce; g_v26_hz.u_r = _sav_ur; g_v26_hz.rhs14 = _sav_r; _yS = _sav_yS;
}

LN _a4 p1_w15_s19(U _w19, c10_t _c19, _Z5 _s19, const r14_m7_t *rm) {
    _ad
    V26_INC(g_v26_s_calls[19]);
    b1 _m1_20 = _yz;
    b1 _flip20 = (b1)((_2h[1] >> 20u) & 1u);
    b1 _wb20_base = V26_WB(_w19, 20u);
    b1 _ok00 = 0, _ok01 = 0, _ok10 = 0, _ok11 = 0;
    c10_t _c20_0, _c20_1; _Z5 _s20_00, _s20_01, _s20_10, _s20_11;
    v26_step_pair_k1_2(20u, _c19, _s19, _wb20_base, &_ok00, &_ok01, &_ok10, &_ok11, &_c20_0, &_c20_1, &_s20_00, &_s20_01, &_s20_10, &_s20_11);
    V26_CHK_OVF;
    U _sav_ce = g_v26_hz.ce0rp, _sav_ur = g_v26_hz.u_r, _sav_r = g_v26_hz.rhs14;
    U _rlo = _sav_r & 0x1FFFFFu;
    u8 _sav_yS = _yS;
    for (U _vr20 = 0u, _dn20 = 0u; !_dn20 && !_Zh; _dn20 = _vr20, _vr20 = 1u) {
        if (_vr20 ? !(_ok01 | _ok11) : !(_ok00 | _ok10)) continue;
        _R = (b1)_vr20;
        if (_m1_20) {
            if (_vr20) { g_v26_hz.ce0rp = g_mid_ce3; g_v26_hz.u_r = g_mid_ur3; g_v26_hz.rhs14 = _rlo | rm->m3; _yS = 3u; }
            else       { g_v26_hz.ce0rp = g_mid_ce2; g_v26_hz.u_r = g_mid_ur2; g_v26_hz.rhs14 = _rlo | rm->m2; _yS = 2u; }
        } else {
            if (_vr20) { g_v26_hz.ce0rp = g_mid_ce1; g_v26_hz.u_r = g_mid_ur1; g_v26_hz.rhs14 = _rlo | rm->m1; _yS = 1u; }
            else       { g_v26_hz.ce0rp = _sav_ce;   g_v26_hz.u_r = _sav_ur;   g_v26_hz.rhs14 = _sav_r;         _yS = 0u; }
        }
        U _w20b = _vr20 ? v33_wx11(_w19, _2h[1], 0xFFE00000u) : _w19;
        for (U _ws = 0u, _dnws = 0u; !_dnws && !_Zh; _dnws = _ws, _ws = 1u) {
            b1 _ok = _ws ? (_vr20 ? _ok11 : _ok10) : (_vr20 ? _ok01 : _ok00);
            if (!_ok) continue;
            U _wi_eff = (_flip20 && _vr20) ? (_ws ^ 1u) : _ws;
            U _w20 = _wi_eff ? (_w20b ^ 0x00100000u) : _w20b; /* 1-bit flip */
            c10_t _c20 = _ws ? _c20_1 : _c20_0;
            _Z5 _s20 = _ws ? (_vr20 ? _s20_11 : _s20_10) : (_vr20 ? _s20_01 : _s20_00);
            b1 _o21_0 = 0, _o21_1 = 0; c10_t _c21; _Z5 _s21_0, _s21_1;
            v26_step_s12_k1_2(21u, _c20, _s20, V26_WB(_w20, 21u), &_o21_0, &_o21_1, &_c21, &_s21_0, &_s21_1);
            V26_CHK_OVF;
            for (U _ui21 = 0u, _dn21 = 0u; !_dn21 && !_Zh; _dn21 = _ui21, _ui21 = 1u) {
                if (_ui21 ? !_o21_1 : !_o21_0) continue;
                _Z5 _s21 = _ui21 ? _s21_1 : _s21_0;
                _0f = (b1)_ui21;
                U _w22b = _yz ? v33_wx11(_w20, _2h[2], 0xFFC00000u) : _w20;
                b1 _ub22 = _yz;
                b1 _o22_0 = 0, _o22_1 = 0; c10_t _c22_0, _c22_1; _Z5 _s22_0, _s22_1;
                v26_step_pair_k1_1(22u, _c21, _s21, V26_WB(_w22b, 22u), _ub22, &_o22_0, &_o22_1, &_c22_0, &_c22_1, &_s22_0, &_s22_1);
                V26_CHK_OVF;
                for (U _wi22 = 0u, _dn22 = 0u; !_dn22 && !_Zh; _dn22 = _wi22, _wi22 = 1u) {
                    if (_wi22 ? !_o22_1 : !_o22_0) continue;
                    U _w22 = _wi22 ? (_w22b ^ 0x00400000u) : _w22b; /* 1-bit flip */
                    c10_t _c22 = _wi22 ? _c22_1 : _c22_0;
                    _Z5 _s22 = _wi22 ? _s22_1 : _s22_0;
                    b1 _ub23 = (b1)(_A ^ _x4);
                    c10_t _c23; _Z5 _s23;
                    if (v26_step_s12_k1_1(23u, _c22, _s22, V26_WB(_w22, 23u), _ub23, &_c23, &_s23)) {
                        V26_CHK_OVF;
                        p1_w15_s23(_w22, _c23, _s23, rm);
                    }
                }
            }
            _0f = 0;
        }
    }
    _R = 0;
    g_v26_hz.ce0rp = _sav_ce; g_v26_hz.u_r = _sav_ur; g_v26_hz.rhs14 = _sav_r; _yS = _sav_yS;
}

LN _a4 p1_w15_s15(U _w15, c10_t _c15, _Z5 _s15, const r14_m7_t *rm) {
    _Yb(&_rO, &_rP, &_hO, _hP);
    if (_dj) { _Zh = 1; Y; }
    V26_INC(g_v26_s_calls[15]);
    b1 _can_fuse16 = g_s15_can_fuse16;
    b1 _ok00 = 0, _ok01 = 0, _ok10 = 0, _ok11 = 0;
    c10_t _c16_0, _c16_1; _Z5 _s16_00, _s16_01, _s16_10, _s16_11;
    if (_can_fuse16) {
        v26_step_pair_k1_2(16u, _c15, _s15, V26_WB(_w15, 16u), &_ok00, &_ok01, &_ok10, &_ok11, &_c16_0, &_c16_1, &_s16_00, &_s16_01, &_s16_10, &_s16_11);
        V26_CHK_OVF;
    } else if (_xC) {
        V26_INC(g_v26_m16_fb);
    }
    for (U _m2 = 0u, _dn15 = 0u; !_dn15 && !_Zh && (!_m2 || _xC); _dn15 = _m2, _m2 = 1u) {
        _xX = (u8)_m2;
        U _w16 = _m2 ? v33_wx16(_w15, _ya, 0xFFFF0000u) : _w15;
        if (_m2) { g_v26_hz.ab1 = g_s15_ab1_new; g_v26_hz.K_hdr = g_s15_khdr_new; }
        b1 _o0, _o1; c10_t _c16; _Z5 _s16_0, _s16_1;
        if (_can_fuse16) {
            _o0 = _m2 ? _ok10 : _ok00; _o1 = _m2 ? _ok11 : _ok01;
            _c16 = _m2 ? _c16_1 : _c16_0;
            _s16_0 = _m2 ? _s16_10 : _s16_00; _s16_1 = _m2 ? _s16_11 : _s16_01;
        } else {
            v26_step_s12_k1_2(16u, _c15, _s15, V26_WB(_w16, 16u), &_o0, &_o1, &_c16, &_s16_0, &_s16_1);
            V26_CHK_OVF;
        }
        if (_o0 | _o1) {
            for (U _ui16 = 0u, _dn16 = 0u; !_dn16 && !_Zh; _dn16 = _ui16, _ui16 = 1u) {
                if (_ui16 ? !_o1 : !_o0) continue;
                _Z5 _s16 = _ui16 ? _s16_1 : _s16_0;
                _5 = (b1)_ui16;
                b1 _u17 = (b1)(((!_A) & _z) ? 1u : (b1)!_5);
                _0d = _u17;
                c10_t _c17; _Z5 _s17;
                if (v26_step_s12_k1_1(17u, _c16, _s16, V26_WB(_w16, 17u), _u17, &_c17, &_s17)) {
                    V26_CHK_OVF;
                    b1 _o18_0 = 0, _o18_1 = 0; c10_t _c18_0, _c18_1; _Z5 _s18_0, _s18_1;
                    v26_step_pair_k1_1(18u, _c17, _s17, V26_WB(_w16, 18u), 1u, &_o18_0, &_o18_1, &_c18_0, &_c18_1, &_s18_0, &_s18_1);
                    V26_CHK_OVF;
                    for (U _wi18 = 0u, _dn18 = 0u; !_dn18 && !_Zh; _dn18 = _wi18, _wi18 = 1u) {
                        if (_wi18 ? !_o18_1 : !_o18_0) continue;
                        U _w18 = _wi18 ? (_w16 ^ 0x00040000u) : _w16; /* 1-bit flip */
                        c10_t _c18 = _wi18 ? _c18_1 : _c18_0;
                        _Z5 _s18 = _wi18 ? _s18_1 : _s18_0;
                        b1 _ub19 = (b1)(_yy ^ _yx);
                        c10_t _c19; _Z5 _s19;
                        if (v26_step_s12_k1_1(19u, _c18, _s18, V26_WB(_w18, 19u), _ub19, &_c19, &_s19)) {
                            V26_CHK_OVF;
                            p1_w15_s19(_w18, _c19, _s19, rm);
                        }
                    }
                }
                _0d = 0;
            }
            _5 = 0;
        }
    }
    _xX = 0;
    g_v26_hz.ab1 = g_s15_ab1_orig;
    g_v26_hz.K_hdr = g_s15_khdr_orig;
}

LN _a4 p1_w15_s11(U _w11, c10_t _c11, _Z5 _s11, const r14_s11_t *r11) {
    _ad
    V26_INC(g_v26_s_calls[11]);
    U _bk13 = ((U)_yx << 4u) | ((U)_yN << 3u) | ((U)_yy << 1u) | (U)_x4;
    b1 _u5_13 = _C;
    U _r0 = r11->v0.r, _r1 = r11->v1.r;
    b1 _nr_v0 = (b1)!V26B(_r0, 13u), _nr_v1 = (b1)!V26B(_r1, 13u);
    for (U _d12 = 0u, _dnd12 = 0u; !_dnd12 && !_Zh && (!_d12 || R41_D10_8X); _dnd12 = _d12, _d12 = 1u) {
        g_wxf12 = (b1)_d12; U _w12 = _d12 ? v33_wx20(_w11, _0D, 0xFFFFF000u) : _w11;
        b1 _o12_0 = 0, _o12_1 = 0; c10_t _c12; _Z5 _s12_0, _s12_1;
        v26_step_s12_k1_2(12u, _c11, _s11, V26_WB(_w12, 12u), &_o12_0, &_o12_1, &_c12, &_s12_0, &_s12_1);
        V26_CHK_OVF;
        if (_o12_0 | _o12_1) {
            for (U _ui12 = 0u, _dn12 = 0u; !_dn12 && !_Zh; _dn12 = _ui12, _ui12 = 1u) {
                if (_ui12 ? !_o12_1 : !_o12_0) continue;
                _Z5 _s12 = _ui12 ? _s12_1 : _s12_0;
                _A = (b1)_ui12;
                b1 _wb13 = V26_WB(_w12, 13u);
                b1 _use_vr8 = (b1)(_s12.k1 && (_nr_v0 != _nr_v1));
                b1 _vr00=0,_vr01=0,_vr10=0,_vr11=0;
                b1 _ok00=0,_ok01=0,_ok10=0,_ok11=0;
                c10_t _c13_0={0},_c13_1={0}; _Z5 _s13_00=_Z4(),_s13_01=_Z4(),_s13_10=_Z4(),_s13_11=_Z4();
                if (_use_vr8) {
                    g_v26_hz.rhs14 = _r0;
                    v26_step_vr_comp_8(13u, _c12, _s12, _wb13, _nr_v0, &_vr00, &_vr01, &_vr10, &_vr11, &_c13_0, &_c13_1, &_s13_00, &_s13_01, &_s13_10, &_s13_11);
                    V26_CHK_OVF;
                } else {
                    V26_INC(g_v26_vr_fb);
                }
                for (U _vr13 = 0u, _dnvr13 = 0u; !_dnvr13 && !_Zh && (_use_vr8 ? !_vr13 : 1u); _dnvr13 = _vr13, _vr13 = 1u) {
                    if (!_use_vr8) {
                        _yX = (b1)_vr13; _yz = _vr13 ? _u5_13 : (b1)!_u5_13;
                        _o = (u8)(_bk13 | (_vr13 << 2u));
                        g_v26_hz.rhs14 = _vr13 ? _r1 : _r0;
                        v26_step_pair_k1_2(13u, _c12, _s12, _wb13, &_ok00, &_ok01, &_ok10, &_ok11, &_c13_0, &_c13_1, &_s13_00, &_s13_01, &_s13_10, &_s13_11);
                        V26_CHK_OVF;
                    }
                    for (U _wi13 = 0u, _dnwi13 = 0u; !_dnwi13 && !_Zh; _dnwi13 = _wi13, _wi13 = 1u) {
                        if (!_use_vr8 && (_wi13 ? !(_ok10 | _ok11) : !(_ok00 | _ok01))) continue;
                        g_wxf13 = (b1)_wi13; U _w13 = _wi13 ? v33_wx20(_w12, _0C, 0xFFFFC000u) : _w12;
                        c10_t _c13 = _wi13 ? _c13_1 : _c13_0;
                        for (U _ui13 = 0u, _dnui13 = 0u; !_dnui13 && !_Zh; _dnui13 = _ui13, _ui13 = 1u) {
                            if (!_use_vr8 && !(_wi13 ? (_ui13 ? _ok11 : _ok10) : (_ui13 ? _ok01 : _ok00))) continue;
                            if (_use_vr8) {
                                b1 _vr = _wi13 ? (_ui13 ? _vr11 : _vr10) : (_ui13 ? _vr01 : _vr00);
                                _yX = _vr; _yz = _vr ? _u5_13 : (b1)!_u5_13;
                                _o = (u8)(_bk13 | ((U)_vr << 2u));
                                g_v26_hz.rhs14 = _vr ? _r1 : _r0;
                            }
                            _Z5 _s13 = _wi13 ? (_ui13 ? _s13_11 : _s13_10) : (_ui13 ? _s13_01 : _s13_00);
                            _z = (b1)_ui13;
                            c10_t _c14; _Z5 _s14;
                            if (v26_step_s12_k1_1(14u, _c13, _s13, V26_WB(_w13, 14u), 0u, &_c14, &_s14)) {
                                V26_CHK_OVF;
                                b1 _o15_0 = 0, _o15_1 = 0; c10_t _c15_0, _c15_1; _Z5 _s15_0, _s15_1;
                                v26_step_pair_k1_1(15u, _c14, _s14, V26_WB(_w13, 15u), 1u, &_o15_0, &_o15_1, &_c15_0, &_c15_1, &_s15_0, &_s15_1);
                                V26_CHK_OVF;
                                for (U _wi15 = 0u, _dn15s = 0u; !_dn15s && !_Zh; _dn15s = _wi15, _wi15 = 1u) {
                                    if (_wi15 ? !_o15_1 : !_o15_0) continue;
                                    p1_w15_s15(_wi15 ? (_w13 ^ 0x00008000u) : _w13, _wi15 ? _c15_1 : _c15_0, _wi15 ? _s15_1 : _s15_0, _yX ? &r11->v1 : &r11->v0);
                                }
                            }
                        }
                    }
                    g_wxf13 = 0; _z = 0;
                }
                _yX = 0; _yz = (b1)!_u5_13; _o = (u8)_bk13; g_v26_hz.rhs14 = _r0;
            }
            _A = 0;
        }
    }
    g_wxf12 = 0;
}

AI void v26_after_s9(U _w9, c10_t _c9, _Z5 _s9, const r14_s11_t *r11) {
    b1 _ok00 = 0, _ok01 = 0, _ok10 = 0, _ok11 = 0;
    c10_t _c10_0, _c10_1; _Z5 _s10_00, _s10_01, _s10_10, _s10_11;
    v26_step_pair_k1_2_hk(10u, _c9, _s9, V26_WB(_w9, 10u), &_ok00, &_ok01, &_ok10, &_ok11, &_c10_0, &_c10_1, &_s10_00, &_s10_01, &_s10_10, &_s10_11);
    V26_CHK_OVF;
    for (U _wi10 = 0u, _dn10 = 0u; !_dn10 && !_Zh; _dn10 = _wi10, _wi10 = 1u) {
        if (_wi10 ? !(_ok10 | _ok11) : !(_ok00 | _ok01)) continue;
        g_wxf10 = (b1)_wi10; U _w10 = _wi10 ? v33_wx25(_w9, _0E, 0xFFFFF800u) : _w9;
        c10_t _c10 = _wi10 ? _c10_1 : _c10_0;
        for (U _ui10 = 0u, _dnui10 = 0u; !_dnui10 && !_Zh; _dnui10 = _ui10, _ui10 = 1u) {
            b1 _ok = _wi10 ? (_ui10 ? _ok11 : _ok10) : (_ui10 ? _ok01 : _ok00);
            if (!_ok) continue;
            _Z5 _s10 = _wi10 ? (_ui10 ? _s10_11 : _s10_10) : (_ui10 ? _s10_01 : _s10_00);
            _P = (b1)_ui10;
            b1 _o11_0 = 0, _o11_1 = 0; c10_t _c11_0, _c11_1; _Z5 _s11_0, _s11_1;
            v26_step_pair_k1_1(11u, _c10, _s10, V26_WB(_w10, 11u), 0u, &_o11_0, &_o11_1, &_c11_0, &_c11_1, &_s11_0, &_s11_1);
            V26_CHK_OVF;
            for (U _wi11 = 0u, _dn11 = 0u; !_dn11 && !_Zh; _dn11 = _wi11, _wi11 = 1u) {
                if (_wi11 ? !_o11_1 : !_o11_0) continue;
                p1_w15_s11(_wi11 ? (_w10 ^ 0x00000800u) : _w10, _wi11 ? _c11_1 : _c11_0, _wi11 ? _s11_1 : _s11_0, r11);
            }
        }
        _P = 0;
    }
    g_wxf10 = 0;
}

LN _a4 p1_w15_s8(U _w8, c10_t _c8, _Z5 _s8, const r14_s8_t *r8, const r14_s8_t *r8_y0) {
    _ad
    V26_INC(g_v26_s_calls[8]);
    U _r0 = r8_y0->v0.v0.r, _r1 = r8_y0->v1.v0.r;
    b1 _nr_v0 = (b1)!V26B(_r0, 9u), _nr_v1 = (b1)!V26B(_r1, 9u);
    b1 _wb9 = V26_WB(_w8, 9u);
    b1 _use_vr4 = (b1)(_s8.k1 && (_nr_v0 != _nr_v1));
    b1 _vr0 = 0, _vr1 = 0; c10_t _c9_0={0}, _c9_1={0}; _Z5 _s9_0=_Z4(), _s9_1=_Z4();
    if (_use_vr4) {
        g_v26_hz.rhs14 = _r0;
        v26_step_vr_comp_4(9u, _c8, _s8, _wb9, _nr_v0, &_vr0, &_vr1, &_c9_0, &_c9_1, &_s9_0, &_s9_1);
        V26_CHK_OVF;
    } else {
        V26_INC(g_v26_vr_fb);
    }
    for (U _vr9 = 0u, _dnvr9 = 0u; !_dnvr9 && !_Zh && (_use_vr4 ? !_vr9 : 1u); _dnvr9 = _vr9, _vr9 = 1u) {
        b1 _o9_0 = 1, _o9_1 = 1;
        if (!_use_vr4) {
            _yN = (b1)_vr9; g_v26_hz.rhs14 = _vr9 ? _r1 : _r0;
            _o9_0 = 0; _o9_1 = 0;
            v26_step_pair_k1_1_hk(9u, _c8, _s8, _wb9, 1u, &_o9_0, &_o9_1, &_c9_0, &_c9_1, &_s9_0, &_s9_1);
            V26_CHK_OVF;
        }
        for (U _wi9 = 0u, _dn9 = 0u; !_dn9 && !_Zh; _dn9 = _wi9, _wi9 = 1u) {
            if (_wi9 ? !_o9_1 : !_o9_0) continue;
            b1 _vr = _use_vr4 ? (_wi9 ? _vr1 : _vr0) : (b1)_vr9;
            if (_use_vr4) { _yN = _vr; g_v26_hz.rhs14 = _vr ? _r1 : _r0; }
            v26_after_s9(_wi9 ? (_w8 ^ 0x00000200u) : _w8, _wi9 ? _c9_1 : _c9_0, _wi9 ? _s9_1 : _s9_0, _vr ? &r8->v1 : &r8->v0);
        }
    }
    _yN = 0; g_v26_hz.rhs14 = _r0;
}

AI void v26_after_s6(U _w6, c10_t _c6, _Z5 _s6, const r14_s8_t *r8, const r14_s8_t *r8_y0) {
    b1 _o7_0 = 0, _o7_1 = 0; c10_t _c7_0, _c7_1; _Z5 _s7_0, _s7_1;
    v26_step_pair_k1_1_hk(7u, _c6, _s6, V26_WB(_w6, 7u), 1u, &_o7_0, &_o7_1, &_c7_0, &_c7_1, &_s7_0, &_s7_1);
    V26_CHK_OVF;
    for (U _wi7 = 0u, _dn7 = 0u; !_dn7 && !_Zh; _dn7 = _wi7, _wi7 = 1u) {
        if (_wi7 ? !_o7_1 : !_o7_0) continue;
        U _w7 = _wi7 ? (_w6 ^ 0x00000080u) : _w6; /* 1-bit flip */
        c10_t _c7 = _wi7 ? _c7_1 : _c7_0;
        _Z5 _s7 = _wi7 ? _s7_1 : _s7_0;
        b1 _o8_0 = 0, _o8_1 = 0; c10_t _c8_0, _c8_1; _Z5 _s8_0, _s8_1;
        v26_step_pair_k1_1_hk(8u, _c7, _s7, V26_WB(_w7, 8u), 0u, &_o8_0, &_o8_1, &_c8_0, &_c8_1, &_s8_0, &_s8_1);
        V26_CHK_OVF;
        for (U _wi8 = 0u, _dn8 = 0u; !_dn8 && !_Zh; _dn8 = _wi8, _wi8 = 1u) {
            if (_wi8 ? !_o8_1 : !_o8_0) continue;
            g_wxf8 = (b1)_wi8; p1_w15_s8(_wi8 ? v33_wx25(_w7, _0M, 0xFFFFFE00u) : _w7, _wi8 ? _c8_1 : _c8_0, _wi8 ? _s8_1 : _s8_0, r8, r8_y0);
        }
        g_wxf8 = 0;
    }
}

LN _a4 p1_w15_s4(U _w4, c10_t _c4, _Z5 _s4, const r14_s4_t *r4, const r14_s4_t *r4_y0) {
    _ad
    V26_INC(g_v26_s_calls[4]);
    U _r0 = r4_y0->v0.v0.v0.r, _r1 = r4_y0->v1.v0.v0.r;
    b1 _nr_v0 = (b1)!V26B(_r0, 6u), _nr_v1 = (b1)!V26B(_r1, 6u);
    b1 _wb5 = V26_WB(_w4, 5u);
    for (U _vr5 = 0u, _dn5 = 0u; !_dn5 && !_Zh; _dn5 = _vr5, _vr5 = 1u) {
        _C = (b1)_vr5;
        b1 _o5_0 = 0, _o5_1 = 0; c10_t _c5_0, _c5_1; _Z5 _s5_0, _s5_1;
        v26_step_pair_k1_1_hk(5u, _c4, _s4, _wb5, (b1)_vr5, &_o5_0, &_o5_1, &_c5_0, &_c5_1, &_s5_0, &_s5_1);
        V26_CHK_OVF;
        for (U _wi5 = 0u, _dnwi5 = 0u; !_dnwi5 && !_Zh; _dnwi5 = _wi5, _wi5 = 1u) {
            if (_wi5 ? !_o5_1 : !_o5_0) continue;
            U _w5 = _wi5 ? (_w4 ^ 0x00000020u) : _w4; /* 1-bit flip */
            c10_t _c5 = _wi5 ? _c5_1 : _c5_0;
            _Z5 _s5 = _wi5 ? _s5_1 : _s5_0;
            b1 _wb6 = V26_WB(_w5, 6u);
            b1 _use_vr8 = (b1)(_s5.k1 && (_nr_v0 != _nr_v1));
            b1 _vr00=0,_vr01=0,_vr10=0,_vr11=0;
            c10_t _c6_0={0},_c6_1={0}; _Z5 _s6_00=_Z4(),_s6_01=_Z4(),_s6_10=_Z4(),_s6_11=_Z4();
            if (_use_vr8) {
                g_v26_hz.rhs14 = _r0;
                v26_step_vr_comp_8(6u, _c5, _s5, _wb6, _nr_v0, &_vr00, &_vr01, &_vr10, &_vr11, &_c6_0, &_c6_1, &_s6_00, &_s6_01, &_s6_10, &_s6_11);
                V26_CHK_OVF;
            } else {
                V26_INC(g_v26_vr_fb);
            }
            for (U _vr6 = 0u, _dn6 = 0u; !_dn6 && !_Zh; _dn6 = _vr6, _vr6 = 1u) {
                _x4 = (b1)_vr6; g_v26_hz.rhs14 = _vr6 ? _r1 : _r0;
                b1 _ok00=0,_ok01=0,_ok10=0,_ok11=0;
                if (!_use_vr8) {
                    v26_step_pair_k1_2_hk(6u, _c5, _s5, _wb6, &_ok00, &_ok01, &_ok10, &_ok11, &_c6_0, &_c6_1, &_s6_00, &_s6_01, &_s6_10, &_s6_11);
                    V26_CHK_OVF;
                }
                for (U _wi6 = 0u, _dnwi6 = 0u; !_dnwi6 && !_Zh; _dnwi6 = _wi6, _wi6 = 1u) {
                    _Z5 _s6;
                    if (_use_vr8) {
                        _Z5 _sa = (_vr6 ? (_wi6 ? (_vr10 == 1u) : (_vr00 == 1u)) : (_wi6 ? (_vr10 == 0u) : (_vr00 == 0u))) ? (_wi6 ? _s6_10 : _s6_00) : _Z4();
                        _Z5 _sb = (_vr6 ? (_wi6 ? (_vr11 == 1u) : (_vr01 == 1u)) : (_wi6 ? (_vr11 == 0u) : (_vr01 == 0u))) ? (_wi6 ? _s6_11 : _s6_01) : _Z4();
                        V26_MRG(_sa, _sb, _s6);
                    } else {
                        if (_wi6 ? !(_ok10 | _ok11) : !(_ok00 | _ok01)) continue;
                        V26_MRG(_wi6 ? _s6_10 : _s6_00, _wi6 ? _s6_11 : _s6_01, _s6);
                    }
                    if (_Z3(_s6)) {
                        g_wxf6 = (b1)_wi6; v26_after_s6(_wi6 ? v33_wx25(_w5, _0N, 0xFFFFFF80u) : _w5, _wi6 ? _c6_1 : _c6_0, _s6, _vr6 ? &r4->v1 : &r4->v0, _vr6 ? &r4_y0->v1 : &r4_y0->v0);
                    }
                }
                g_wxf6 = 0;
            }
            _x4 = 0; g_v26_hz.rhs14 = _r0;
        }
    }
    _C = 0;
}

LN _a4 p1_w15_flat(_a4) {
    _yx = 0; _yy = 0; _C = 0; _x4 = 0; _yN = 0; _yX = 0; _R = 0; _yz = 0; _Q = 0; _o = 0; _yS = 0;
    _P = 0; _A = 0; _z = 0; _5 = 0; _0d = 0; _0f = 0; _0e = 0;
    g_wxf6 = 0; g_wxf8 = 0; g_wxf10 = 0; g_wxf12 = 0; g_wxf13 = 0; g_wxf25 = 0;
    g_ce0r_hi_base = _1W();
    _1C();
    v26_hz_init_from_z1();
    g_r14_base = g_r14_0 - _L2;
    g_s15_ab1_orig = g_v26_hz.ab1;
    g_s15_khdr_orig = g_v26_hz.K_hdr;
    g_s15_can_fuse16 = (b1)(_xC && ((_0K & 0x0FFFFFFFu) == 0u) && (((_ya >> 16u) & 1u) == 1u));
    if ((_0K & 0x0FFFFFFFu) == 0u) {
        U _hi4 = (g_s15_ab1_orig >> 28u) + _y0;
        U _dhi = ((g_s15_ab1_orig >> 28u) ^ _hi4) & 0xFu;
        g_s15_ab1_new = (g_s15_ab1_orig & 0x0FFFFFFFu) | ((_hi4 & 0xFu) << 28u);
        g_s15_khdr_new = g_s15_khdr_orig ^ (_dhi << 28u);
    } else {
        g_s15_ab1_new = g_s15_ab1_orig + _0K;
        g_s15_khdr_new = g_s15_khdr_orig ^ g_s15_ab1_orig ^ g_s15_ab1_new;
    }
    const U _w_base = R41_F15_W0;
    b1 ab0 = (b1)(g_v26_hz.ab0 & 1u), ab1 = (b1)(g_v26_hz.ab1 & 1u);
    b1 t11l = (b1)(g_v26_hz.t11l & 1u), t11r = (b1)(g_v26_hz.t11r & 1u);
    b1 cchL = (b1)(g_v26_hz.cchL & 1u), mchL = (b1)(g_v26_hz.mchL & 1u);
    b1 cchR = (b1)(g_v26_hz.cchR & 1u), mchR = (b1)(g_v26_hz.mchR & 1u);
    b1 ce0lp = (b1)(g_v26_hz.ce0lp & 1u), ce0rp = (b1)(g_v26_hz.ce0rp & 1u);
    b1 cmL = (b1)(g_v26_hz.cmL & 1u), xmL = (b1)(g_v26_hz.xmL & 1u);
    b1 cmR = (b1)(g_v26_hz.cmR & 1u), xmR = (b1)(g_v26_hz.xmR & 1u);
    b1 ct0l = (b1)(g_v26_hz.ct0l & 1u), ct0r = (b1)(g_v26_hz.ct0r & 1u);
    b1 ar8 = (b1)(g_v26_hz.ar8 & 1u), al8 = (b1)(g_v26_hz.al8 & 1u);
    b1 er12 = (b1)(g_v26_hz.er12 & 1u), el12 = (b1)(g_v26_hz.el12 & 1u);
    b1 nr = (b1)!(g_v26_hz.rhs14 & 1u);
    U _d2_1 = _L2 ^ _1w;
    U _r2_0 = g_r14_0, _r2_1 = g_r14_base + _d2_1;
    v33_hoist_r14_all(_L2, _d2_1, _r2_0, _r2_1);
    b1 _nr2_0 = (b1)!V26B(_r2_0, 2u), _nr2_1 = (b1)!V26B(_r2_1, 2u);
    for (U _wi0 = 0u, _dn0 = 0u; !_dn0 && !_Zh; _dn0 = _wi0, _wi0 = 1u) {
        U _w0 = _wi0 ? V26_WX(_w_base ^ _0x) : _w_base;
        b1 _wb0 = V26_WB(_w0, 0u);
        b1 el11 = (b1)(ab0 ^ _wb0), nb0 = (b1)(((b1)!ab0) & _wb0);
        b1 er11 = (b1)(ab1 ^ _wb0), nb1 = (b1)(((b1)!ab1) & _wb0);
        b1 al7 = (b1)(el11 ^ t11l), nb2 = (b1)(((b1)!el11) & t11l);
        b1 ar7 = (b1)(er11 ^ t11r), nb3 = (b1)(((b1)!er11) & t11r);
        b1 chL = (b1)(cchL ^ (mchL & el11)), chR = (b1)(cchR ^ (mchR & er11));
        b1 e10Lp = (b1)(ce0lp ^ chL), nb4 = (b1)(((b1)!ce0lp) & chL);
        b1 e10Rp = (b1)(ce0rp ^ chR), nb5 = (b1)(((b1)!ce0rp) & chR);
        b1 mL = (b1)(cmL ^ (xmL & al7)), mR = (b1)(cmR ^ (xmR & ar7));
        b1 t10L = (b1)(ct0l ^ mL), nb6 = (b1)(((b1)!ct0l) & mL);
        b1 t10R = (b1)(ct0r ^ mR), nb7 = (b1)(((b1)!ct0r) & mR);
        b1 ba1 = (b1)(e10Rp ^ t10R), nb8 = (b1)(((b1)!e10Rp) & t10R);
        b1 ba2 = (b1)(e10Lp ^ t10L), nb9 = (b1)(((b1)!e10Lp) & t10L);
        c10_t _c0 = {nb0, nb1, nb2, nb3, nb4, nb5, nb6, nb7, nb8, nb9};
        pre15_t _p0s;
        _p0s.ba1 = ba1; _p0s.ba2 = ba2; _p0s.be1 = e10Rp; _p0s.be2 = e10Lp;
        _p0s.ar8 = ar8; _p0s.ar7 = ar7; _p0s.al8 = al8; _p0s.al7 = al7;
        _p0s.er12 = er12; _p0s.er11 = er11; _p0s.el12 = el12; _p0s.el11 = el11; _p0s.nr = nr;
        pk6_t _pi0 = {1, 0, 0, 0, 0, 0};
        _Z5 _s0_0, _s0_1, _s0;
        w15_advance_state(&_p0s, _J7(_pi0), 1, 1, &_s0_0, &_s0_1);
        _s0 = _L3(_s0_0, _s0_1);
        if (!_Z3(_s0)) continue;
        b1 _ok00 = 0, _ok01 = 0, _ok10 = 0, _ok11 = 0;
        c10_t _c1_0, _c1_1; _Z5 _s1_00, _s1_01, _s1_10, _s1_11;
        v26_step_pair_k1_2(1u, _c0, _s0, V26_WB(_w0, 1u), &_ok00, &_ok01, &_ok10, &_ok11, &_c1_0, &_c1_1, &_s1_00, &_s1_01, &_s1_10, &_s1_11);
        V26_CHK_OVF;
        U _or2 = g_v26_hz.rhs14;
        for (U _wi1 = 0u, _dn1 = 0u; !_dn1 && !_Zh; _dn1 = _wi1, _wi1 = 1u) {
            if (_wi1 ? !(_ok10 | _ok11) : !(_ok00 | _ok01)) continue;
            U _w1 = _wi1 ? (_w0 ^ 0x00000002u) : _w0; /* 1-bit flip */
            c10_t _c1 = _wi1 ? _c1_1 : _c1_0;
            _Z5 _s1; V26_MRG(_wi1 ? _s1_10 : _s1_00, _wi1 ? _s1_11 : _s1_01, _s1);
            if (!_Z3(_s1)) continue;
            b1 _wb2 = V26_WB(_w1, 2u);
            b1 _use_vr2 = (b1)(_s1.k1 && (_nr2_0 != _nr2_1));
            b1 _vr0 = 0, _vr1 = 0; c10_t _c2 = {0}; _Z5 _s2_0 = _Z4(), _s2_1 = _Z4();
            if (_use_vr2) {
                g_v26_hz.rhs14 = _r2_0;
                v26_step_vr_s12_4(2u, _c1, _s1, _wb2, _nr2_0, &_vr0, &_vr1, &_c2, &_s2_0, &_s2_1);
                V26_CHK_OVF;
            } else {
                V26_INC(g_v26_vr_fb);
            }
            for (U _vr2 = 0u, _dn2 = 0u; !_dn2 && !_Zh; _dn2 = _vr2, _vr2 = 1u) {
                _yx = (b1)_vr2; g_v26_hz.rhs14 = _vr2 ? _r2_1 : _r2_0;
                _Z5 _s2;
                if (_use_vr2) {
                    _Z5 _sa = (_vr0 == (b1)_vr2) ? _s2_0 : _Z4();
                    _Z5 _sb = (_vr1 == (b1)_vr2) ? _s2_1 : _Z4();
                    V26_MRG(_sa, _sb, _s2);
                } else {
                    b1 _o2_0 = 0, _o2_1 = 0;
                    v26_step_s12_k1_2(2u, _c1, _s1, _wb2, &_o2_0, &_o2_1, &_c2, &_s2_0, &_s2_1);
                    V26_CHK_OVF;
                    if (!(_o2_0 | _o2_1)) continue;
                    V26_MRG(_s2_0, _s2_1, _s2);
                }
                if (!_Z3(_s2)) continue;
                b1 _k00 = 0, _k01 = 0, _k10 = 0, _k11 = 0;
                c10_t _c3_0, _c3_1; _Z5 _s3_00, _s3_01, _s3_10, _s3_11;
                v26_step_pair_k1_2(3u, _c2, _s2, V26_WB(_w1, 3u), &_k00, &_k01, &_k10, &_k11, &_c3_0, &_c3_1, &_s3_00, &_s3_01, &_s3_10, &_s3_11);
                V26_CHK_OVF;
                for (U _wi3 = 0u, _dn3 = 0u; !_dn3 && !_Zh; _dn3 = _wi3, _wi3 = 1u) {
                    if (_wi3 ? !(_k10 | _k11) : !(_k00 | _k01)) continue;
                    U _w3 = _wi3 ? (_w1 ^ 0x00000008u) : _w1; /* 1-bit flip */
                    c10_t _c3 = _wi3 ? _c3_1 : _c3_0;
                    _Z5 _s3; V26_MRG(_wi3 ? _s3_10 : _s3_00, _wi3 ? _s3_11 : _s3_01, _s3);
                    if (!_Z3(_s3)) continue;
                    b1 _o4_0 = 0, _o4_1 = 0; c10_t _c4; _Z5 _s4_0, _s4_1;
                    v26_step_s12_k1_2(4u, _c3, _s3, V26_WB(_w3, 4u), &_o4_0, &_o4_1, &_c4, &_s4_0, &_s4_1);
                    V26_CHK_OVF;
                    for (U _ui4 = 0u, _dn4 = 0u; !_dn4 && !_Zh; _dn4 = _ui4, _ui4 = 1u) {
                        if (_ui4 ? !_o4_1 : !_o4_0) continue;
                        _yy = (b1)_ui4;
                        p1_w15_s4(_w3, _c4, _ui4 ? _s4_1 : _s4_0, _vr2 ? (_ui4 ? &g_r14_11 : &g_r14_10) : (_ui4 ? &g_r14_01 : &g_r14_00), _vr2 ? &g_r14_10 : &g_r14_00);
                    }
                    _yy = 0;
                }
            }
            _yx = 0; g_v26_hz.rhs14 = _or2;
        }
    }
}
#define _PF(F,k) ((u32)_Z0.F##k<<k##u)
#define _PKW(F) _PF(F,6)|_PF(F,7)|_PF(F,8)|_PF(F,9)|_PF(F,10)|_PF(F,11)|_PF(F,12)|_PF(F,13)|_PF(F,14)|_PF(F,15)|_PF(F,16)|_PF(F,17)|_PF(F,18)|_PF(F,19)|_PF(F,20)|_PF(F,21)|_PF(F,22)|_PF(F,23)|_PF(F,24)|_PF(F,25)|_PF(F,26)|_PF(F,27)|_PF(F,28)|_PF(F,29)|_PF(F,30)|_PF(F,31)
#define _PKFN(N,F) AI u32 pack_w15_u31_##N(u32 lo){return(lo&0x3Fu)|_PKW(F);}
_PKFN(ab0,a)_PKFN(ab1,b)_PKFN(t11l,c)_PKFN(t11r,d)_PKFN(ce0l,e)_PKFN(ce0r,f)_PKFN(ct0l,g)_PKFN(ct0r,h)
#define LO11_NEG0(e) (e)
#define LO11_NEG1(e) ((b1)!(e))
#define LO11_S(b,pid,qid,neg,op) do { \
b1 _d0=neg(c0_##b^p##qid##_b0),_d1=neg(c1_##b^p##qid##_b1),_d2=neg(c2_##b^p##qid##_b2),_d3=neg(c3_##b^p##qid##_b3);\
b1 _mR=(b1)(mb##b^(mx##b&_d0)),_mL=(b1)(lb##b^(lx##b&_d1)),_cR=(b1)(rb##b^(re##b&_d2)),_cL=(b1)(cb##b^(le##b&_d3));\
b1 _x0=(b1)(_mR^_cL),_s0=(b1)(_x0^((b1)!_mL)),_t=(b1)(_s0^((b1)!_cR)),_u=(b1)(_t^((b1)!rh##b));\
b1 _ok=(b1)(p##qid##_ok&((b1)!(p##qid##_c0^_u)));\
b1 _b0=(b1)(((b1)!c0_##b)op p##qid##_b0),_b1=(b1)(((b1)!c1_##b)op p##qid##_b1),_b2=(b1)(((b1)!c2_##b)op p##qid##_b2),_b3=(b1)(((b1)!c3_##b)op p##qid##_b3);\
b1 _g0=(b1)((_mR&_cL)|(_x0&((b1)!_mL))),_g1=(b1)((_s0&((b1)!_cR))|(_t&((b1)!rh##b)));\
b1 _x1=(b1)(_g0^_g1),_sc=(b1)(_x1^p##qid##_c0),_cc2=(b1)((_g0&_g1)|(_x1&p##qid##_c0));\
b1 _c0=(b1)(p##qid##_c1^_sc),_h1=(b1)(p##qid##_c1&_sc),_u2=(b1)(p##qid##_c2|_h1),_c1=(b1)(_u2^_cc2),_c2=(b1)(_u2&_cc2);\
p##pid##_ok=_ok;p##pid##_b0=_b0;p##pid##_b1=_b1;p##pid##_b2=_b2;p##pid##_b3=_b3;p##pid##_c0=_c0;p##pid##_c1=_c1;p##pid##_c2=_c2;\
}while(0)
#define LO11_E(pid,neg) do { \
b1 _d0=neg(c0_10^p##pid##_b0),_d1=neg(c1_10^p##pid##_b1),_d2=neg(c2_10^p##pid##_b2),_d3=neg(c3_10^p##pid##_b3);\
b1 _mR=(b1)(mb10^(mx10&_d0)),_mL=(b1)(lb10^(lx10&_d1)),_cR=(b1)(rb10^(re10&_d2)),_cL=(b1)(cb10^(le10&_d3));\
b1 _u=(b1)((((_mR^_cL)^((b1)!_mL))^((b1)!_cR))^((b1)!rh10));\
p##pid##_ok=(b1)(p##pid##_ok&((b1)!(p##pid##_c0^_u)));\
}while(0)
#define LO11_S0(b,pid,qid) LO11_S(b,pid,qid,LO11_NEG0,&)
#define LO11_S1(b,pid,qid) LO11_S(b,pid,qid,LO11_NEG1,|)
#define LO11_E0(pid) LO11_E(pid,LO11_NEG0)
#define LO11_E1(pid) LO11_E(pid,LO11_NEG1)
AI U _14(U ca1,U ca2,U ce1,U ce2,U ca1b,U ca2b,U ce1b,U ce2b,U mar_b,U mar_x,U mal_b,U mal_x,U cer_b,U cer_e,U cel_b,U cel_e,U rhs13,b1 is_b2){b1 c0_0=_B(ca1,0),c1_0=_B(ca2,0),c2_0=_B(ce1,0),c3_0=_B(ce2,0),mb0=_B(mar_b,0),mx0=_B(mar_x,0),lb0=_B(mal_b,0),lx0=_B(mal_x,0),rb0=_B(cer_b,0),re0=_B(cer_e,0),cb0=_B(cel_b,0),le0=_B(cel_e,0),rh0=_B(rhs13,0);b1 c0_1=_B(ca1,1),c1_1=_B(ca2,1),c2_1=_B(ce1,1),c3_1=_B(ce2,1),mb1=_B(mar_b,1),mx1=_B(mar_x,1),lb1=_B(mal_b,1),lx1=_B(mal_x,1),rb1=_B(cer_b,1),re1=_B(cer_e,1),cb1=_B(cel_b,1),le1=_B(cel_e,1),rh1=_B(rhs13,1);b1 c0_2=_B(ca1,2),c1_2=_B(ca2,2),c2_2=_B(ce1,2),c3_2=_B(ce2,2),mb2=_B(mar_b,2),mx2=_B(mar_x,2),lb2=_B(mal_b,2),lx2=_B(mal_x,2),rb2=_B(cer_b,2),re2=_B(cer_e,2),cb2=_B(cel_b,2),le2=_B(cel_e,2),rh2=_B(rhs13,2);b1 c0_3=_B(ca1,3),c1_3=_B(ca2,3),c2_3=_B(ce1,3),c3_3=_B(ce2,3),mb3=_B(mar_b,3),mx3=_B(mar_x,3),lb3=_B(mal_b,3),lx3=_B(mal_x,3),rb3=_B(cer_b,3),re3=_B(cer_e,3),cb3=_B(cel_b,3),le3=_B(cel_e,3),rh3=_B(rhs13,3);b1 c0_4=_B(ca1,4),c1_4=_B(ca2,4),c2_4=_B(ce1,4),c3_4=_B(ce2,4),mb4=_B(mar_b,4),mx4=_B(mar_x,4),lb4=_B(mal_b,4),lx4=_B(mal_x,4),rb4=_B(cer_b,4),re4=_B(cer_e,4),cb4=_B(cel_b,4),le4=_B(cel_e,4),rh4=_B(rhs13,4);b1 c0_5=_B(ca1,5),c1_5=_B(ca2,5),c2_5=_B(ce1,5),c3_5=_B(ce2,5),mb5=_B(mar_b,5),mx5=_B(mar_x,5),lb5=_B(mal_b,5),lx5=_B(mal_x,5),rb5=_B(cer_b,5),re5=_B(cer_e,5),cb5=_B(cel_b,5),le5=_B(cel_e,5),rh5=_B(rhs13,5);b1 c0_6=_B(ca1,6),c1_6=_B(ca2,6),c2_6=_B(ce1,6),c3_6=_B(ce2,6),mb6=_B(mar_b,6),mx6=_B(mar_x,6),lb6=_B(mal_b,6),lx6=_B(mal_x,6),rb6=_B(cer_b,6),re6=_B(cer_e,6),cb6=_B(cel_b,6),le6=_B(cel_e,6),rh6=_B(rhs13,6);b1 c0_7=_B(ca1,7),c1_7=_B(ca2,7),c2_7=_B(ce1,7),c3_7=_B(ce2,7),mb7=_B(mar_b,7),mx7=_B(mar_x,7),lb7=_B(mal_b,7),lx7=_B(mal_x,7),rb7=_B(cer_b,7),re7=_B(cer_e,7),cb7=_B(cel_b,7),le7=_B(cel_e,7),rh7=_B(rhs13,7);b1 c0_8=_B(ca1,8),c1_8=_B(ca2,8),c2_8=_B(ce1,8),c3_8=_B(ce2,8),mb8=_B(mar_b,8),mx8=_B(mar_x,8),lb8=_B(mal_b,8),lx8=_B(mal_x,8),rb8=_B(cer_b,8),re8=_B(cer_e,8),cb8=_B(cel_b,8),le8=_B(cel_e,8),rh8=_B(rhs13,8);b1 c0_9=_B(ca1,9),c1_9=_B(ca2,9),c2_9=_B(ce1,9),c3_9=_B(ce2,9),mb9=_B(mar_b,9),mx9=_B(mar_x,9),lb9=_B(mal_b,9),lx9=_B(mal_x,9),rb9=_B(cer_b,9),re9=_B(cer_e,9),cb9=_B(cel_b,9),le9=_B(cel_e,9),rh9=_B(rhs13,9);b1 c0_10=_B(ca1,10),c1_10=_B(ca2,10),c2_10=_B(ce1,10),c3_10=_B(ce2,10),mb10=_B(mar_b,10),mx10=_B(mar_x,10),lb10=_B(mal_b,10),lx10=_B(mal_x,10),rb10=_B(cer_b,10),re10=_B(cer_e,10),cb10=_B(cel_b,10),le10=_B(cel_e,10),rh10=_B(rhs13,10);b1 p0_mR=(b1)(mb0^(mx0&((b1)!c0_0))),p0_mL=(b1)(lb0^(lx0&((b1)!c1_0))),p0_cR=(b1)(rb0^(re0&((b1)!c2_0))),p0_cL=(b1)(cb0^(le0&((b1)!c3_0)));b1 p0_x0=(b1)(p0_mR^p0_cL),p0_s0=(b1)(p0_x0^((b1)!p0_mL)),p0_t=(b1)(p0_s0^((b1)!p0_cR)),p0_ok=(b1)(p0_t^((b1)!rh0));b1 p0_g0=(b1)((p0_mR&p0_cL)|(p0_x0&((b1)!p0_mL))),p0_g1=(b1)((p0_s0&((b1)!p0_cR))|(p0_t&((b1)!rh0)));b1 p0_sc=(b1)!(p0_g0^p0_g1),p0_cc2=(b1)(p0_g0|p0_g1);b1 p0_c0=(b1)!p0_sc,p0_c1=(b1)(p0_sc^p0_cc2),p0_c2=(b1)(p0_sc&p0_cc2),p0_b0=((b1)!c0_0),p0_b1=((b1)!c1_0),p0_b2=((b1)!c2_0),p0_b3=((b1)!c3_0);b1 p1_mR=(b1)(mb0^(mx0&c0_0)),p1_mL=(b1)(lb0^(lx0&c1_0)),p1_cR=(b1)(rb0^(re0&c2_0)),p1_cL=(b1)(cb0^(le0&c3_0));b1 p1_x0=(b1)(p1_mR^p1_cL),p1_s0=(b1)(p1_x0^((b1)!p1_mL)),p1_t=(b1)(p1_s0^((b1)!p1_cR)),p1_ok=(b1)(p1_t^((b1)!rh0));b1 p1_g0=(b1)((p1_mR&p1_cL)|(p1_x0&((b1)!p1_mL))),p1_g1=(b1)((p1_s0&((b1)!p1_cR))|(p1_t&((b1)!rh0)));b1 p1_sc=(b1)!(p1_g0^p1_g1),p1_cc2=(b1)(p1_g0|p1_g1);b1 p1_c0=(b1)!p1_sc,p1_c1=(b1)(p1_sc^p1_cc2),p1_c2=(b1)(p1_sc&p1_cc2),p1_b0=0,p1_b1=0,p1_b2=0,p1_b3=0;if(!_dk)Y 0u;b1 p2_ok=0,p2_b0=0,p2_b1=0,p2_b2=0,p2_b3=0,p2_c0=0,p2_c1=0,p2_c2=0;b1 p3_ok=0,p3_b0=0,p3_b1=0,p3_b2=0,p3_b3=0,p3_c0=0,p3_c1=0,p3_c2=0;b1 p4_ok=0,p4_b0=0,p4_b1=0,p4_b2=0,p4_b3=0,p4_c0=0,p4_c1=0,p4_c2=0;b1 p5_ok=0,p5_b0=0,p5_b1=0,p5_b2=0,p5_b3=0,p5_c0=0,p5_c1=0,p5_c2=0;b1 p6_ok=0,p6_b0=0,p6_b1=0,p6_b2=0,p6_b3=0,p6_c0=0,p6_c1=0,p6_c2=0;b1 p7_ok=0,p7_b0=0,p7_b1=0,p7_b2=0,p7_b3=0,p7_c0=0,p7_c1=0,p7_c2=0;_xp(1,0,0);_xp(1,1,1);if(!_dk)Y 0u;if(is_b2){_xp(2,2,0);_xp(2,3,1);_xe(2,0,0);_xe(2,1,1);}else{_xe(2,2,0);_xe(2,3,1);_xp(2,0,0);_xp(2,1,1);}if(!(p0_ok|p1_ok|p2_ok|p3_ok))Y 0u;if(_xi)Y 0u;_Yb(&_r7a,&_r7b,&_h7a,_h7b);b1 sa_c0_3=_B(ca1b,3),sa_c1_3=_B(ca2b,3),sa_c2_3=_B(ce1b,3),sa_c3_3=_B(ce2b,3);b1 sa_c0_4=_B(ca1b,4),sa_c1_4=_B(ca2b,4),sa_c2_4=_B(ce1b,4),sa_c3_4=_B(ce2b,4);b1 sa_c0_5=_B(ca1b,5),sa_c1_5=_B(ca2b,5),sa_c2_5=_B(ce1b,5),sa_c3_5=_B(ce2b,5);b1 sa_c0_6=_B(ca1b,6),sa_c1_6=_B(ca2b,6),sa_c2_6=_B(ce1b,6),sa_c3_6=_B(ce2b,6);b1 sa_c0_7=_B(ca1b,7),sa_c1_7=_B(ca2b,7),sa_c2_7=_B(ce1b,7),sa_c3_7=_B(ce2b,7);b1 sa_c0_8=_B(ca1b,8),sa_c1_8=_B(ca2b,8),sa_c2_8=_B(ce1b,8),sa_c3_8=_B(ce2b,8);b1 sa_c0_9=_B(ca1b,9),sa_c1_9=_B(ca2b,9),sa_c2_9=_B(ce1b,9),sa_c3_9=_B(ce2b,9);b1 sa_c0_10=_B(ca1b,10),sa_c1_10=_B(ca2b,10),sa_c2_10=_B(ce1b,10),sa_c3_10=_B(ce2b,10);b1 sv0_ok=p0_ok,sv0_b0=p0_b0,sv0_b1=p0_b1,sv0_b2=p0_b2,sv0_b3=p0_b3,sv0_c0=p0_c0,sv0_c1=p0_c1,sv0_c2=p0_c2;b1 sv1_ok=p1_ok,sv1_b0=p1_b0,sv1_b1=p1_b1,sv1_b2=p1_b2,sv1_b3=p1_b3,sv1_c0=p1_c0,sv1_c1=p1_c1,sv1_c2=p1_c2;b1 sv2_ok=p2_ok,sv2_b0=p2_b0,sv2_b1=p2_b1,sv2_b2=p2_b2,sv2_b3=p2_b3,sv2_c0=p2_c0,sv2_c1=p2_c1,sv2_c2=p2_c2;b1 sv3_ok=p3_ok,sv3_b0=p3_b0,sv3_b1=p3_b1,sv3_b2=p3_b2,sv3_b3=p3_b3,sv3_c0=p3_c0,sv3_c1=p3_c1,sv3_c2=p3_c2;U _res=0;do{_xe(3,0,0);_xe(3,1,1);_xe(3,2,2);_xe(3,3,3);_bQ _xe(4,0,0);_xe(4,1,1);_xe(4,2,2);_xe(4,3,3);_bQ _xe(5,0,0);_xe(5,1,1);_xe(5,2,2);_xe(5,3,3);_bQ _xe(6,0,0);_xe(6,1,1);_xe(6,2,2);_xe(6,3,3);_bQ if(_xi)break;_Yb(&_r8a,&_r8b,&_h8a,_h8b);_xe(7,4,0);_xe(7,5,1);_xe(7,6,2);_xe(7,7,3);_xp(7,0,0);_xp(7,1,1);_xp(7,2,2);_xp(7,3,3);_bP _xp(8,0,0);_xp(8,1,1);_xp(8,2,2);_xp(8,3,3);_xp(8,4,4);_xp(8,5,5);_xp(8,6,6);_xp(8,7,7);_bP _xp(9,0,0);_xp(9,1,1);_xe(9,2,2);_xe(9,3,3);_xp(9,4,4);_xp(9,5,5);_xe(9,6,6);_xe(9,7,7);_bP _yp(0);_yp(1);_yp(2);_yp(3);_yp(4);_yp(5);_yp(6);_yp(7);if(_dk|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok))_res|=1;}while(0);c0_3=sa_c0_3;c1_3=sa_c1_3;c2_3=sa_c2_3;c3_3=sa_c3_3;c0_4=sa_c0_4;c1_4=sa_c1_4;c2_4=sa_c2_4;c3_4=sa_c3_4;c0_5=sa_c0_5;c1_5=sa_c1_5;c2_5=sa_c2_5;c3_5=sa_c3_5;c0_6=sa_c0_6;c1_6=sa_c1_6;c2_6=sa_c2_6;c3_6=sa_c3_6;c0_7=sa_c0_7;c1_7=sa_c1_7;c2_7=sa_c2_7;c3_7=sa_c3_7;c0_8=sa_c0_8;c1_8=sa_c1_8;c2_8=sa_c2_8;c3_8=sa_c3_8;c0_9=sa_c0_9;c1_9=sa_c1_9;c2_9=sa_c2_9;c3_9=sa_c3_9;c0_10=sa_c0_10;c1_10=sa_c1_10;c2_10=sa_c2_10;c3_10=sa_c3_10;p0_ok=sv0_ok;p0_b0=sv0_b0;p0_b1=sv0_b1;p0_b2=sv0_b2;p0_b3=sv0_b3;p0_c0=sv0_c0;p0_c1=sv0_c1;p0_c2=sv0_c2;p1_ok=sv1_ok;p1_b0=sv1_b0;p1_b1=sv1_b1;p1_b2=sv1_b2;p1_b3=sv1_b3;p1_c0=sv1_c0;p1_c1=sv1_c1;p1_c2=sv1_c2;p2_ok=sv2_ok;p2_b0=sv2_b0;p2_b1=sv2_b1;p2_b2=sv2_b2;p2_b3=sv2_b3;p2_c0=sv2_c0;p2_c1=sv2_c1;p2_c2=sv2_c2;p3_ok=sv3_ok;p3_b0=sv3_b0;p3_b1=sv3_b1;p3_b2=sv3_b2;p3_b3=sv3_b3;p3_c0=sv3_c0;p3_c1=sv3_c1;p3_c2=sv3_c2;if(_xi)Y 0u;p4_ok=0;p5_ok=0;p6_ok=0;p7_ok=0;do{_xe(3,0,0);_xe(3,1,1);_xe(3,2,2);_xe(3,3,3);_bQ _xe(4,0,0);_xe(4,1,1);_xe(4,2,2);_xe(4,3,3);_bQ _xe(5,0,0);_xe(5,1,1);_xe(5,2,2);_xe(5,3,3);_bQ _xe(6,0,0);_xe(6,1,1);_xe(6,2,2);_xe(6,3,3);_bQ if(_xi)break;_Yb(&_r8a,&_r8b,&_h8a,_h8b);_xe(7,4,0);_xe(7,5,1);_xe(7,6,2);_xe(7,7,3);_xp(7,0,0);_xp(7,1,1);_xp(7,2,2);_xp(7,3,3);_bP _xp(8,0,0);_xp(8,1,1);_xp(8,2,2);_xp(8,3,3);_xp(8,4,4);_xp(8,5,5);_xp(8,6,6);_xp(8,7,7);_bP _xp(9,0,0);_xp(9,1,1);_xe(9,2,2);_xe(9,3,3);_xp(9,4,4);_xp(9,5,5);_xe(9,6,6);_xe(9,7,7);_bP _yp(0);_yp(1);_yp(2);_yp(3);_yp(4);_yp(5);_yp(6);_yp(7);if(_dk|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok))_res|=2;}while(0);Y _res;}
#undef LO11_NEG0
#undef LO11_NEG1
#undef LO11_S
#undef LO11_E
#undef LO11_S0
#undef LO11_S1
#undef LO11_E0
#undef LO11_E1
_a8 _bD{U s1_el14,s1_er14,s1_el13,s1_er13,_y,_v;U s0_al10,s0_ar10,s0_al9,s0_ar9,_K,_J;b1 al10_31,ar10_31;}u4_s_t;_a1 u4_s_t _Y6[5]A32;_a1 u16 g_u31_hbits=0;_a8 _bD{U c_el13,c_er13,c_el12,c_er12,_G,_E,c_el11b,c_er11b;U EL16,ER16,EL15,ER15,AL13,AR13,AL12,AR12,AL11,AR11,AL14,AR14;U u4_clr;U el14_0,er14_0,el13_0,er13_0,el12_0,er12_0,al10_0,ar10_0,al9_0,ar9_0,al8_0,ar8_0;u4_s_t s0;U base_el11,base_er11,base_t11L,base_t11R,base_ce10L,base_ce10R;U base_ct10L,base_ct10R,base_t9L,base_t9R,base_ce9L,base_ce9R,base_rhs;u8 el16_h,er16_h,el15_h,er15_h,al12_h,ar12_h,al11_h,ar11_h;u8 cel13_h,cer13_h,cel12_h,cer12_h,ct14L_hb,ct14R_hb,ct13L_h,ct13R_h,ct12L_h,ct12R_h;u8 b25_al9L,b25_al9R,b25_al8L,b25_al8R;U t4;_c o0;_yw h0;}_2n;AI _a4 u4_fill_hoisted(_c*o,_yw*h){U dba1=o->_a^o->_f;U dba2=o->_b^o->_g;U dbe1=o->_a,dbe2=o->_b;o->dba1=dba1;o->dba2=dba2;o->_m=o->AR8^o->AL8^o->ER12^o->EL12;o->_l=o->_m^dba1^dba2^(o->AR8&dba1)^(o->AL8&dba2)^((~o->ER12)&dbe1)^((~o->EL12)&dbe2);h->_e=(u8)(o->_e>>26);h->_b=(u8)(o->_b>>26);h->_d=(u8)(o->_d>>26);h->_a=(u8)(o->_a>>26);h->_k=(u8)(o->_k>>26);h->_g=(u8)(o->_g>>26);h->_j=(u8)(o->_j>>26);h->_f=(u8)(o->_f>>26);h->AR8=(u8)(o->AR8>>26);h->AL8=(u8)(o->AL8>>26);h->ER12=(u8)(o->ER12>>26);h->EL12=(u8)(o->EL12>>26);h->dba1=(u8)(o->dba1>>26);h->dba2=(u8)(o->dba2>>26);h->_m=(u8)(o->_m>>26);h->_l=(u8)(o->_l>>26);}AI _a4 u4_eval_full_0(_2n*ctx){_a7 U KW14R=_a0[14]+RING_DW14;U ER14=ctx->u4_clr|CG_VAL_U4;U EL14=ER14^_0y;U ch16L_=CH(ctx->EL16,ctx->EL15,EL14),ch16R_=CH(ctx->ER16,ctx->ER15,ER14);U EL13=ctx->c_el13-ch16L_,ER13=ctx->c_er13-ch16R_;U ch15L_=CH(ctx->EL15,EL14,EL13),ch15R_=CH(ctx->ER15,ER14,ER13);U EL12=ctx->c_el12-ch15L_,ER12=ctx->c_er12-ch15R_;_cj U m12L_=MAJ(ctx->AL12,ctx->AL11,AL10),m12R_=MAJ(ctx->AR12,ctx->AR11,AR10);U _yD=ctx->AL13-(S0(ctx->AL12)+m12L_);U _yE=ctx->AR13-(S0(ctx->AR12)+m12R_);_b5 U m11L_=MAJ(ctx->AL11,AL10,AL9),m11R_=MAJ(ctx->AR11,AR10,AR9);U _yQ=ctx->AL12-(S0(ctx->AL11)+m11L_);U _yR=ctx->AR12-(S0(ctx->AR11)+m11R_);_b6 U s1_el14=S1(EL14),s1_er14=S1(ER14);U s1_el13=S1(EL13),s1_er13=S1(ER13);U _y=S1(EL12),_v=S1(ER12);U s0_al10=S0(AL10),s0_ar10=S0(AR10);U s0_al9=S0(AL9),s0_ar9=S0(AR9);U _K=S0(AL8),_J=S0(AR8);U ch14L=CH(EL14,EL13,EL12),ch14R=CH(ER14,ER13,ER12);U maj10L=MAJ(AL10,AL9,AL8),maj10R=MAJ(AR10,AR9,AR8);U _xv=ctx->AL11-s0_al10-maj10L,_xw=ctx->AR11-s0_ar10-maj10R;U T1_9_Lb=AL9-_K,T1_9_Rb=AR9-_J;U CE9_Lb=_yD-_y-_a0[13];U CE9_Rb=_yE-_v-_a0[13];ctx->el14_0=EL14;ctx->er14_0=ER14;ctx->el13_0=EL13;ctx->er13_0=ER13;ctx->el12_0=EL12;ctx->er12_0=ER12;ctx->al10_0=AL10;ctx->ar10_0=AR10;ctx->al9_0=AL9;ctx->ar9_0=AR9;ctx->al8_0=AL8;ctx->ar8_0=AR8;ctx->s0.s1_el14=s1_el14;ctx->s0.s1_er14=s1_er14;ctx->s0.s1_el13=s1_el13;ctx->s0.s1_er13=s1_er13;ctx->s0._y=_y;ctx->s0._v=_v;ctx->s0.s0_al10=s0_al10;ctx->s0.s0_ar10=s0_ar10;ctx->s0.s0_al9=s0_al9;ctx->s0.s0_ar9=s0_ar9;ctx->s0._K=_K;ctx->s0._J=_J;ctx->s0.al10_31=(b1)(AL10>>31);ctx->s0.ar10_31=(b1)(AR10>>31);_a7 U M26=0x03FFFFFFu;ctx->el16_h=(u8)(ctx->EL16>>26);ctx->er16_h=(u8)(ctx->ER16>>26);ctx->el15_h=(u8)(ctx->EL15>>26);ctx->er15_h=(u8)(ctx->ER15>>26);ctx->al12_h=(u8)(ctx->AL12>>26);ctx->ar12_h=(u8)(ctx->AR12>>26);ctx->al11_h=(u8)(ctx->AL11>>26);ctx->ar11_h=(u8)(ctx->AR11>>26);ctx->cel13_h=(u8)(((u8)(EL13>>26)+(u8)(ch16L_>>26))&63u);ctx->cer13_h=(u8)(((u8)(ER13>>26)+(u8)(ch16R_>>26))&63u);ctx->cel12_h=(u8)(((u8)(EL12>>26)+(u8)(ch15L_>>26))&63u);ctx->cer12_h=(u8)(((u8)(ER12>>26)+(u8)(ch15R_>>26))&63u);ctx->ct14L_hb=(u8)(((u8)(EL14>>26)-(u8)(AL10>>26))&63u);ctx->ct14R_hb=(u8)(((u8)(ER14>>26)-(u8)(AR10>>26))&63u);ctx->ct13L_h=(u8)(((u8)(_yD>>26)+(u8)(m12L_>>26))&63u);ctx->ct13R_h=(u8)(((u8)(_yE>>26)+(u8)(m12R_>>26))&63u);ctx->b25_al9L=(u8)((((EL13&M26)-(_yD&M26))>>26)&1);ctx->b25_al9R=(u8)((((ER13&M26)-(_yE&M26))>>26)&1);ctx->ct12L_h=(u8)(((u8)(_yQ>>26)+(u8)(m11L_>>26))&63u);ctx->ct12R_h=(u8)(((u8)(_yR>>26)+(u8)(m11R_>>26))&63u);ctx->b25_al8L=(u8)((((EL12&M26)-(_yQ&M26))>>26)&1);ctx->b25_al8R=(u8)((((ER12&M26)-(_yR&M26))>>26)&1);ctx->base_el11=ctx->c_el11b-(ch14L&M26);ctx->base_er11=ctx->c_er11b-(ch14R&M26);ctx->base_t11L=ctx->AL11-(maj10L&M26);ctx->base_t11R=ctx->AR11-(maj10R&M26);ctx->base_ce10L=ctx->_G-_a0[14];ctx->base_ce10R=ctx->_E-KW14R;ctx->base_ct10L=AL10&M26;ctx->base_ct10R=AR10&M26;ctx->base_t9L=AL9&M26;ctx->base_t9R=AR9&M26;ctx->base_ce9L=(_yD&M26)-_a0[13];ctx->base_ce9R=(_yE&M26)-_a0[13];ctx->base_rhs=(RING_DW5+RING_DW13)-(ctx->base_ce9R-ctx->base_ce9L)+(ctx->base_t9R-ctx->base_t9L);_c*o=&ctx->o0;o->_i=ctx->c_el11b-s1_el14-ch14L;o->_h=ctx->c_er11b-s1_er14-ch14R;o->_xv=_xv;o->_xw=_xw;o->_O=ctx->base_ce10L-s1_el13;o->_I=ctx->base_ce10R-s1_er13;o->_e=EL13&EL12;o->_b=~EL13;o->_d=ER13&ER12;o->_a=~ER13;o->_N=AL10-s0_al9;o->_M=AR10-s0_ar9;o->_k=AL9&AL8;o->_g=AL9^AL8;o->_j=AR9&AR8;o->_f=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;_b9 u4_fill_hoisted(o,&ctx->h0);}AI U _yl(u8 d){U x=(U)(d&63u);Y(x<<24)|(x<<13)|(x<<4);}AI U _ym(u8 d){U x=(U)(d&63u);b1 b20=(b1)(x&1)^_B(x,5);Y((x&0x3Eu)<<20)|((U)b20<<20)|((x&0x1Fu)<<15)|(x<<1);}LN _a4 u4_eval_hi6(_2n*ctx,U uw,_c*o,_yw*h,u4_s_t*sout){_bS U er14=ctx->er14_0|u4_bits;U el14=er14^_0y;u8 er14_h=(u8)(er14>>26),el14_h=(u8)(el14>>26);u8 el13_h=(u8)((ctx->cel13_h-(u8)(el14_h^(ctx->el16_h&(ctx->el15_h^el14_h))))&63u);u8 er13_h=(u8)((ctx->cer13_h-(u8)(er14_h^(ctx->er16_h&(ctx->er15_h^er14_h))))&63u);u8 el12_h=(u8)((ctx->cel12_h-(u8)(el13_h^(ctx->el15_h&(el14_h^el13_h))))&63u);u8 er12_h=(u8)((ctx->cer12_h-(u8)(er13_h^(ctx->er15_h&(er14_h^er13_h))))&63u);u8 al10_h=(u8)((el14_h-ctx->ct14L_hb)&63u);u8 ar10_h=(u8)((er14_h-ctx->ct14R_hb)&63u);u8 m12L_h=(u8)((ctx->al12_h&ctx->al11_h)^((ctx->al12_h^ctx->al11_h)&al10_h));u8 m12R_h=(u8)((ctx->ar12_h&ctx->ar11_h)^((ctx->ar12_h^ctx->ar11_h)&ar10_h));u8 t13L_h=(u8)((ctx->ct13L_h-m12L_h)&63u);u8 t13R_h=(u8)((ctx->ct13R_h-m12R_h)&63u);u8 al9_h=(u8)((el13_h-t13L_h-ctx->b25_al9L)&63u);u8 ar9_h=(u8)((er13_h-t13R_h-ctx->b25_al9R)&63u);u8 m11L_h=(u8)((ctx->al11_h&al10_h)^((ctx->al11_h^al10_h)&al9_h));u8 m11R_h=(u8)((ctx->ar11_h&ar10_h)^((ctx->ar11_h^ar10_h)&ar9_h));u8 t12L_h=(u8)((ctx->ct12L_h-m11L_h)&63u);u8 t12R_h=(u8)((ctx->ct12R_h-m11R_h)&63u);u8 al8_h=(u8)((el12_h-t12L_h-ctx->b25_al8L)&63u);u8 ar8_h=(u8)((er12_h-t12R_h-ctx->b25_al8R)&63u);u8 d_el14=(u8)(el14_h^(u8)(ctx->el14_0>>26));u8 d_er14=(u8)(er14_h^(u8)(ctx->er14_0>>26));u8 d_el13=(u8)(el13_h^(u8)(ctx->el13_0>>26));u8 d_er13=(u8)(er13_h^(u8)(ctx->er13_0>>26));u8 d_el12=(u8)(el12_h^(u8)(ctx->el12_0>>26));u8 d_er12=(u8)(er12_h^(u8)(ctx->er12_0>>26));u8 d_al10=(u8)(al10_h^(u8)(ctx->al10_0>>26));u8 d_ar10=(u8)(ar10_h^(u8)(ctx->ar10_0>>26));u8 d_al9=(u8)(al9_h^(u8)(ctx->al9_0>>26));u8 d_ar9=(u8)(ar9_h^(u8)(ctx->ar9_0>>26));u8 d_al8=(u8)(al8_h^(u8)(ctx->al8_0>>26));u8 d_ar8=(u8)(ar8_h^(u8)(ctx->ar8_0>>26));U s1_el14=ctx->s0.s1_el14^_ym(d_el14);U s1_er14=ctx->s0.s1_er14^_ym(d_er14);U s1_el13=ctx->s0.s1_el13^_ym(d_el13);U s1_er13=ctx->s0.s1_er13^_ym(d_er13);U _y=ctx->s0._y^_ym(d_el12);U _v=ctx->s0._v^_ym(d_er12);U s0_al10=ctx->s0.s0_al10^_yl(d_al10);U s0_ar10=ctx->s0.s0_ar10^_yl(d_ar10);U s0_al9=ctx->s0.s0_al9^_yl(d_al9);U s0_ar9=ctx->s0.s0_ar9^_yl(d_ar9);U _K=ctx->s0._K^_yl(d_al8);U _J=ctx->s0._J^_yl(d_ar8);sout->s1_el14=s1_el14;sout->s1_er14=s1_er14;sout->s1_el13=s1_el13;sout->s1_er13=s1_er13;sout->_y=_y;sout->_v=_v;sout->s0_al10=s0_al10;sout->s0_ar10=s0_ar10;sout->s0_al9=s0_al9;sout->s0_ar9=s0_ar9;sout->_K=_K;sout->_J=_J;sout->al10_31=_B(al10_h,5);sout->ar10_31=_B(ar10_h,5);u8 ch14L_h=(u8)(el12_h^(el14_h&(el13_h^el12_h)));u8 ch14R_h=(u8)(er12_h^(er14_h&(er13_h^er12_h)));u8 mj10L_h=(u8)((al10_h&al9_h)^((al10_h^al9_h)&al8_h));u8 mj10R_h=(u8)((ar10_h&ar9_h)^((ar10_h^ar9_h)&ar8_h));U AL10=ctx->base_ct10L|((U)al10_h<<26);U AR10=ctx->base_ct10R|((U)ar10_h<<26);u8 d_rhs_hi=(u8)((u8)(ar9_h-al9_h-t13R_h+t13L_h)&63u);U r_tmp=ctx->base_rhs+(_v-_y)-(_J-_K);U e11l_t=ctx->base_el11-s1_el14,e11r_t=ctx->base_er11-s1_er14;U t11l_t=ctx->base_t11L-s0_al10,t11r_t=ctx->base_t11R-s0_ar10;o->_i=(e11l_t&0x03FFFFFFu)|((U)((u8)((e11l_t>>26)-ch14L_h)&63u)<<26);o->_h=(e11r_t&0x03FFFFFFu)|((U)((u8)((e11r_t>>26)-ch14R_h)&63u)<<26);o->_xv=(t11l_t&0x03FFFFFFu)|((U)((u8)((t11l_t>>26)-mj10L_h)&63u)<<26);o->_xw=(t11r_t&0x03FFFFFFu)|((U)((u8)((t11r_t>>26)-mj10R_h)&63u)<<26);o->_O=ctx->base_ce10L-s1_el13;o->_I=ctx->base_ce10R-s1_er13;o->_N=AL10-s0_al9;o->_M=AR10-s0_ar9;o->rhs14=(r_tmp&0x03FFFFFFu)|((U)((u8)((r_tmp>>26)+d_rhs_hi)&63u)<<26);h->_e=(u8)(el13_h&el12_h);h->_b=(u8)((u8)(~el13_h)&63u);h->_d=(u8)(er13_h&er12_h);h->_a=(u8)((u8)(~er13_h)&63u);h->_k=(u8)(al9_h&al8_h);h->_g=(u8)(al9_h^al8_h);h->_j=(u8)(ar9_h&ar8_h);h->_f=(u8)(ar9_h^ar8_h);h->AR8=ar8_h;h->AL8=al8_h;h->ER12=er12_h;h->EL12=el12_h;h->dba1=(u8)(h->_a^h->_f);h->dba2=(u8)(h->_b^h->_g);h->_m=(u8)(ar8_h^al8_h^er12_h^el12_h);h->_l=(u8)((h->_m^h->dba1^h->dba2^(ar8_h&h->dba1)^(al8_h&h->dba2)^((u8)(~er12_h)&h->_a)^((u8)(~el12_h)&h->_b))&63u);}AI _a4 _1U(_a7 _2n*ctx,U uw,_c*o,U*out_AL9,U*out_AR9,U*out_T13L,U*out_T13R,U*out_T12L,U*out_T12R){_a7 U KW14R=_a0[14]+RING_DW14;_bS U ER14=ctx->u4_clr|CG_VAL_U4|u4_bits;U EL14=ER14^_0y;U EL13=ctx->c_el13-CH(ctx->EL16,ctx->EL15,EL14);U ER13=ctx->c_er13-CH(ctx->ER16,ctx->ER15,ER14);U EL12=ctx->c_el12-CH(ctx->EL15,EL14,EL13);U ER12=ctx->c_er12-CH(ctx->ER15,ER14,ER13);_cj U _yD=ctx->AL13-(S0(ctx->AL12)+MAJ(ctx->AL12,ctx->AL11,AL10));U _yE=ctx->AR13-(S0(ctx->AR12)+MAJ(ctx->AR12,ctx->AR11,AR10));_b5 U _yQ=ctx->AL12-(S0(ctx->AL11)+MAJ(ctx->AL11,AL10,AL9));U _yR=ctx->AR12-(S0(ctx->AR11)+MAJ(ctx->AR11,AR10,AR9));_b6 U _xv=ctx->AL11-(S0(AL10)+MAJ(AL10,AL9,AL8));U _xw=ctx->AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));U T1_9_Lb=AL9-S0(AL8),T1_9_Rb=AR9-S0(AR8);U CE9_Lb=_yD-S1(EL12)-_a0[13];U CE9_Rb=_yE-S1(ER12)-_a0[13];o->_i=ctx->c_el11b-S1(EL14)-CH(EL14,EL13,EL12);o->_h=ctx->c_er11b-S1(ER14)-CH(ER14,ER13,ER12);o->_xv=_xv;o->_xw=_xw;o->_O=ctx->_G-S1(EL13)-_a0[14];o->_I=ctx->_E-S1(ER13)-KW14R;o->_e=EL13&EL12;o->_b=~EL13;o->_d=ER13&ER12;o->_a=~ER13;o->_N=AL10-S0(AL9);o->_M=AR10-S0(AR9);o->_k=AL9&AL8;o->_g=AL9^AL8;o->_j=AR9&AR8;o->_f=AR9^AR8;o->AR8=AR8;o->AL8=AL8;o->ER12=ER12;o->EL12=EL12;_b9*out_AL9=AL9;*out_AR9=AR9;*out_T13L=_yD;*out_T13R=_yE;*out_T12L=_yQ;*out_T12R=_yR;}AI _a4 w15_b1_load(_a7 _c*o,_a7 _yw*h){_LB26(a,o->_i)_LB26(b,o->_h)_LB26(c,o->_xv)_LB26(d,o->_xw)_LB26(e,o->_O)_LB26(f,o->_I)_LB26(g,o->_N)_LB26(h,o->_M)_LB26(i,o->rhs14)_LB20(j,o->_e)_LB6(j,h->_e)_LB20(k,o->_b)_LB6(k,h->_b)_LB20(l,o->_d)_LB6(l,h->_d)_LB20(m,o->_a)_LB6(m,h->_a)_LB20(n,o->_k)_LB6(n,h->_k)_LB20(o,o->_g)_LB6(o,h->_g)_LB20(p,o->_j)_LB6(p,h->_j)_LB20(q,o->_f)_LB6(q,h->_f)_LB20(r,o->AR8)_LB6(r,h->AR8)_LB20(s,o->AL8)_LB6(s,h->AL8)_LB20(t,o->ER12)_LB6(t,h->ER12)_LB20(u,o->EL12)_LB6(u,h->EL12)_LB20(v,o->dba1)_LB6(v,h->dba1)_LB20(w,o->dba2)_LB6(w,h->dba2)_LB20(x,o->_m)_LB6(x,h->_m)_LB20(y,o->_l)_LB6(y,h->_l){U _r0=o->rhs14;g_r14_0=_r0;}}AI _a4 sub_s1_u31(U w,b1 d_x,U s_old,b1 flip31,_Y26D){b1 x6=_B(w,6),sp=_B(s_old,6);b1 act=d_x&(b1)!(sp^x6);*y6=x6^d_x;b1 x7=_B(w,7);*y7=x7^act;act=act&(b1)!(x7^sp);b1 x8=_B(w,8);*y8=x8^act;act=act&(b1)!(x8^sp);b1 x9=_B(w,9);*y9=x9^act;act=act&(b1)!(x9^sp);b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 x18=_B(w,18);*y18=x18^act;act=act&(b1)!(x18^sp);b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 cp20=act&sp,cn20=act&(b1)!sp;b1 sp20=_B(s_old,20),x20=_B(w,20);b1 cip20=d_x&sp20,cin20=d_x&(b1)!sp20;b1 p1_20=(cp20^cip20)&(b1)!(cn20|cin20);b1 n1_20=(cn20^cin20)&(b1)!(cp20|cip20);*y20=x20^p1_20^n1_20;b1 ncp20=(cp20&cip20)|(p1_20&x20);b1 ncn20=(cn20&cin20)|(n1_20&(b1)!x20);act=ncp20|ncn20;sp=ncp20;b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 cp25=act&sp,cn25=act&(b1)!sp;b1 sp25=_B(s_old,25),x25=_B(w,25);b1 cip25=d_x&sp25,cin25=d_x&(b1)!sp25;b1 p1_25=(cp25^cip25)&(b1)!(cn25|cin25);b1 n1_25=(cn25^cin25)&(b1)!(cp25|cip25);*y25=x25^p1_25^n1_25;b1 ncp25=(cp25&cip25)|(p1_25&x25);b1 ncn25=(cn25&cin25)|(n1_25&(b1)!x25);act=ncp25|ncn25;sp=ncp25;b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 x29=_B(w,29);*y29=x29^act;act=act&(b1)!(x29^sp);b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}AI _a4 sub_s0_u31(U w,b1 d_x,U s_old,b1 flip31,_Y26D){*y6=_B(w,6);*y7=_B(w,7);*y8=_B(w,8);b1 x9=_B(w,9),sp=_B(s_old,9);b1 act=d_x&(b1)!(sp^x9);*y9=x9^d_x;b1 x10=_B(w,10);*y10=x10^act;act=act&(b1)!(x10^sp);b1 x11=_B(w,11);*y11=x11^act;act=act&(b1)!(x11^sp);b1 x12=_B(w,12);*y12=x12^act;act=act&(b1)!(x12^sp);b1 x13=_B(w,13);*y13=x13^act;act=act&(b1)!(x13^sp);b1 x14=_B(w,14);*y14=x14^act;act=act&(b1)!(x14^sp);b1 x15=_B(w,15);*y15=x15^act;act=act&(b1)!(x15^sp);b1 x16=_B(w,16);*y16=x16^act;act=act&(b1)!(x16^sp);b1 x17=_B(w,17);*y17=x17^act;act=act&(b1)!(x17^sp);b1 cp18=act&sp,cn18=act&(b1)!sp;b1 sp18=_B(s_old,18),x18=_B(w,18);b1 cip18=d_x&sp18,cin18=d_x&(b1)!sp18;b1 p1_18=(cp18^cip18)&(b1)!(cn18|cin18);b1 n1_18=(cn18^cin18)&(b1)!(cp18|cip18);*y18=x18^p1_18^n1_18;b1 ncp18=(cp18&cip18)|(p1_18&x18);b1 ncn18=(cn18&cin18)|(n1_18&(b1)!x18);act=ncp18|ncn18;sp=ncp18;b1 x19=_B(w,19);*y19=x19^act;act=act&(b1)!(x19^sp);b1 x20=_B(w,20);*y20=x20^act;act=act&(b1)!(x20^sp);b1 x21=_B(w,21);*y21=x21^act;act=act&(b1)!(x21^sp);b1 x22=_B(w,22);*y22=x22^act;act=act&(b1)!(x22^sp);b1 x23=_B(w,23);*y23=x23^act;act=act&(b1)!(x23^sp);b1 x24=_B(w,24);*y24=x24^act;act=act&(b1)!(x24^sp);b1 x25=_B(w,25);*y25=x25^act;act=act&(b1)!(x25^sp);b1 x26=_B(w,26);*y26=x26^act;act=act&(b1)!(x26^sp);b1 x27=_B(w,27);*y27=x27^act;act=act&(b1)!(x27^sp);b1 x28=_B(w,28);*y28=x28^act;act=act&(b1)!(x28^sp);b1 cp29=act&sp,cn29=act&(b1)!sp;b1 sp29=_B(s_old,29),x29=_B(w,29);b1 cip29=d_x&sp29,cin29=d_x&(b1)!sp29;b1 p1_29=(cp29^cip29)&(b1)!(cn29|cin29);b1 n1_29=(cn29^cin29)&(b1)!(cp29|cip29);*y29=x29^p1_29^n1_29;b1 ncp29=(cp29&cip29)|(p1_29&x29);b1 ncn29=(cn29&cin29)|(n1_29&(b1)!x29);act=ncp29|ncn29;sp=ncp29;b1 x30=_B(w,30);*y30=x30^act;act=act&(b1)!(x30^sp);*y31=_B(w,31)^act^flip31;}
#define _RS(C,X,CP,CN,O) {b1 _x=X,_cp=(CP),_cn=(CN);b1 _p=(C##p^_cp)&(b1)!(C##n|_cn);b1 _n=(C##n^_cn)&(b1)!(C##p|_cp);O=_x^_p^_n;b1 _np=(C##p&_cp)|(_p&_x);b1 _nn=(C##n&_cn)|(_n&(b1)!_x);C##p=_np;C##n=_nn;}
#define _RC(C,X,O) {b1 _x=X;O=_x^(C##p|C##n);C##p=C##p&_x;C##n=C##n&(b1)!_x;}
LN _a4 u4_eval_u31(_a7 _2n*ctx,_a7 _c*op,_a7 _yw*hp,_a7 u4_s_t*sp){b1 el14_p=(b1)((ctx->el14_0>>31)&1);b1 el16=(b1)((ctx->el16_h>>5)&1),er16=(b1)((ctx->er16_h>>5)&1);b1 el15=(b1)((ctx->el15_h>>5)&1),er15=(b1)((ctx->er15_h>>5)&1);b1 al12=(b1)((ctx->al12_h>>5)&1),ar12=(b1)((ctx->ar12_h>>5)&1);b1 al11=(b1)((ctx->al11_h>>5)&1),ar11=(b1)((ctx->ar11_h>>5)&1);b1 d_el13=(b1)!el16,d_er13=(b1)!er16;b1 d_el12=el15^(((b1)!el15)&d_el13);b1 d_er12=er15^(((b1)!er15)&d_er13);b1 d_t13L=al12^al11,d_t13R=ar12^ar11;b1 d_al9=d_el13^d_t13L,d_ar9=d_er13^d_t13R;b1 er12_p=(b1)((hp->ER12>>5)&1),el12_p=(b1)((hp->EL12>>5)&1);b1 el13_p=(b1)!((hp->_b>>5)&1),er13_p=(b1)!((hp->_a>>5)&1);b1 al8_p=(b1)((hp->AL8>>5)&1),ar8_p=(b1)((hp->AR8>>5)&1);b1 al9_p=((b1)((hp->_g>>5)&1))^al8_p;b1 ar9_p=((b1)((hp->_f>>5)&1))^ar8_p;b1 al10_p=sp->al10_31,ar10_p=sp->ar10_31;b1 m11L_p=(al11&al10_p)^((al11^al10_p)&al9_p);b1 m11R_p=(ar11&ar10_p)^((ar11^ar10_p)&ar9_p);b1 al10_n=(b1)!al10_p,ar10_n=(b1)!ar10_p;b1 al9_n=al9_p^d_al9,ar9_n=ar9_p^d_ar9;b1 m11L_n=(al11&al10_n)^((al11^al10_n)&al9_n);b1 m11R_n=(ar11&ar10_n)^((ar11^ar10_n)&ar9_n);b1 d_t12L=m11L_p^m11L_n,d_t12R=m11R_p^m11R_n;b1 d_al8=d_el12^d_t12L,d_ar8=d_er12^d_t12R;b1 el13_n=el13_p^d_el13,er13_n=er13_p^d_er13;b1 el12_n=el12_p^d_el12,er12_n=er12_p^d_er12;b1 al8_n=al8_p^d_al8,ar8_n=ar8_p^d_ar8;b1 ch14L_p=el12_p^(el14_p&(el13_p^el12_p));b1 ch14L_n=el12_n^(((b1)!el14_p)&(el13_n^el12_n));b1 ch14R_p=er12_p;b1 ch14R_n=er13_n;b1 mj10L_p=(al10_p&al9_p)^((al10_p^al9_p)&al8_p);b1 mj10L_n=(al10_n&al9_n)^((al10_n^al9_n)&al8_n);b1 mj10R_p=(ar10_p&ar9_p)^((ar10_p^ar9_p)&ar8_p);b1 mj10R_n=(ar10_n&ar9_n)^((ar10_n^ar9_n)&ar8_n);sub_s1_u31(op->_i,1,sp->s1_el14,ch14L_p^ch14L_n,_P26(a));sub_s1_u31(op->_h,1,sp->s1_er14,ch14R_p^ch14R_n,_P26(b));sub_s0_u31(op->_xv,1,sp->s0_al10,mj10L_p^mj10L_n,_P26(c));sub_s0_u31(op->_xw,1,sp->s0_ar10,mj10R_p^mj10R_n,_P26(d));sub_s1_u31(op->_O,d_el13,sp->s1_el13,0,_P26(e));sub_s1_u31(op->_I,d_er13,sp->s1_er13,0,_P26(f));sub_s0_u31(op->_N,d_al9,sp->s0_al9,1,_P26(g));sub_s0_u31(op->_M,d_ar9,sp->s0_ar9,1,_P26(h));{b1 r_flip31=d_ar9^d_al9^d_t13R^d_t13L;b1 tr_6,tr_7,tr_8,tr_9,tr_10,tr_11,tr_12,tr_13,tr_14,tr_15,tr_16,tr_17,tr_18,tr_19,tr_20,tr_21,tr_22,tr_23,tr_24,tr_25,tr_26,tr_27,tr_28,tr_29,tr_30,tr_31;b1 c1p=0,c1n=0;_RS(c1,((b1)((op->rhs14>>6)&1)),d_er12&(b1)!((b1)((sp->_v>>6)&1)),d_er12&((b1)((sp->_v>>6)&1)),tr_6)_RC(c1,((b1)((op->rhs14>>7)&1)),tr_7)_RC(c1,((b1)((op->rhs14>>8)&1)),tr_8)_RS(c1,((b1)((op->rhs14>>9)&1)),d_al8&(b1)!((b1)((sp->_K>>9)&1)),d_al8&((b1)((sp->_K>>9)&1)),tr_9)_RC(c1,((b1)((op->rhs14>>10)&1)),tr_10)_RC(c1,((b1)((op->rhs14>>11)&1)),tr_11)_RC(c1,((b1)((op->rhs14>>12)&1)),tr_12)_RC(c1,((b1)((op->rhs14>>13)&1)),tr_13)_RC(c1,((b1)((op->rhs14>>14)&1)),tr_14)_RC(c1,((b1)((op->rhs14>>15)&1)),tr_15)_RC(c1,((b1)((op->rhs14>>16)&1)),tr_16)_RC(c1,((b1)((op->rhs14>>17)&1)),tr_17)_RS(c1,((b1)((op->rhs14>>18)&1)),d_al8&(b1)!((b1)((sp->_K>>18)&1)),d_al8&((b1)((sp->_K>>18)&1)),tr_18)_RC(c1,((b1)((op->rhs14>>19)&1)),tr_19)_RS(c1,((b1)((op->rhs14>>20)&1)),d_er12&(b1)!((b1)((sp->_v>>20)&1)),d_er12&((b1)((sp->_v>>20)&1)),tr_20)_RC(c1,((b1)((op->rhs14>>21)&1)),tr_21)_RC(c1,((b1)((op->rhs14>>22)&1)),tr_22)_RC(c1,((b1)((op->rhs14>>23)&1)),tr_23)_RC(c1,((b1)((op->rhs14>>24)&1)),tr_24)_RS(c1,((b1)((op->rhs14>>25)&1)),d_er12&(b1)!((b1)((sp->_v>>25)&1)),d_er12&((b1)((sp->_v>>25)&1)),tr_25)_RC(c1,((b1)((op->rhs14>>26)&1)),tr_26)_RC(c1,((b1)((op->rhs14>>27)&1)),tr_27)_RC(c1,((b1)((op->rhs14>>28)&1)),tr_28)_RS(c1,((b1)((op->rhs14>>29)&1)),d_al8&(b1)!((b1)((sp->_K>>29)&1)),d_al8&((b1)((sp->_K>>29)&1)),tr_29)_RC(c1,((b1)((op->rhs14>>30)&1)),tr_30)tr_31=((b1)((op->rhs14>>31)&1))^c1p^c1n;b1 c2p=0,c2n=0;_RS(c2,tr_6,d_el12&((b1)((sp->_y>>6)&1)),d_el12&(b1)!((b1)((sp->_y>>6)&1)),_Z0.i6)_RC(c2,tr_7,_Z0.i7)_RC(c2,tr_8,_Z0.i8)_RS(c2,tr_9,d_ar8&((b1)((sp->_J>>9)&1)),d_ar8&(b1)!((b1)((sp->_J>>9)&1)),_Z0.i9)_RC(c2,tr_10,_Z0.i10)_RC(c2,tr_11,_Z0.i11)_RC(c2,tr_12,_Z0.i12)_RC(c2,tr_13,_Z0.i13)_RC(c2,tr_14,_Z0.i14)_RC(c2,tr_15,_Z0.i15)_RC(c2,tr_16,_Z0.i16)_RC(c2,tr_17,_Z0.i17)_RS(c2,tr_18,d_ar8&((b1)((sp->_J>>18)&1)),d_ar8&(b1)!((b1)((sp->_J>>18)&1)),_Z0.i18)_RC(c2,tr_19,_Z0.i19)_RS(c2,tr_20,d_el12&((b1)((sp->_y>>20)&1)),d_el12&(b1)!((b1)((sp->_y>>20)&1)),_Z0.i20)_RC(c2,tr_21,_Z0.i21)_RC(c2,tr_22,_Z0.i22)_RC(c2,tr_23,_Z0.i23)_RC(c2,tr_24,_Z0.i24)_RS(c2,tr_25,d_el12&((b1)((sp->_y>>25)&1)),d_el12&(b1)!((b1)((sp->_y>>25)&1)),_Z0.i25)_RC(c2,tr_26,_Z0.i26)_RC(c2,tr_27,_Z0.i27)_RC(c2,tr_28,_Z0.i28)_RS(c2,tr_29,d_ar8&((b1)((sp->_J>>29)&1)),d_ar8&(b1)!((b1)((sp->_J>>29)&1)),_Z0.i29)_RC(c2,tr_30,_Z0.i30)_Z0.i31=tr_31^c2p^c2n^r_flip31;}_LB20(j,op->_e)_L5(j,hp->_e);_LB20(k,op->_b)_L5(k,hp->_b);_LB20(l,op->_d)_L5(l,hp->_d);_LB20(m,op->_a)_L5(m,hp->_a);_LB20(n,op->_k)_L5(n,hp->_k);_LB20(o,op->_g)_L5(o,hp->_g);_LB20(p,op->_j)_L5(p,hp->_j);_LB20(q,op->_f)_L5(q,hp->_f);_LB20(r,op->AR8)_Z0.r26=(b1)((hp->AR8>>0)&1);_Z0.r27=(b1)((hp->AR8>>1)&1);_Z0.r28=(b1)((hp->AR8>>2)&1);_Z0.r29=(b1)((hp->AR8>>3)&1);_Z0.r30=(b1)((hp->AR8>>4)&1);_LB20(s,op->AL8)_Z0.s26=(b1)((hp->AL8>>0)&1);_Z0.s27=(b1)((hp->AL8>>1)&1);_Z0.s28=(b1)((hp->AL8>>2)&1);_Z0.s29=(b1)((hp->AL8>>3)&1);_Z0.s30=(b1)((hp->AL8>>4)&1);_LB20(t,op->ER12)_Z0.t26=(b1)((hp->ER12>>0)&1);_Z0.t27=(b1)((hp->ER12>>1)&1);_Z0.t28=(b1)((hp->ER12>>2)&1);_Z0.t29=(b1)((hp->ER12>>3)&1);_Z0.t30=(b1)((hp->ER12>>4)&1);_LB20(u,op->EL12)_Z0.u26=(b1)((hp->EL12>>0)&1);_Z0.u27=(b1)((hp->EL12>>1)&1);_Z0.u28=(b1)((hp->EL12>>2)&1);_Z0.u29=(b1)((hp->EL12>>3)&1);_Z0.u30=(b1)((hp->EL12>>4)&1);_LB20(v,op->dba1)_Z0.v26=(b1)((hp->dba1>>0)&1);_Z0.v27=(b1)((hp->dba1>>1)&1);_Z0.v28=(b1)((hp->dba1>>2)&1);_Z0.v29=(b1)((hp->dba1>>3)&1);_Z0.v30=(b1)((hp->dba1>>4)&1);_LB20(w,op->dba2)_Z0.w26=(b1)((hp->dba2>>0)&1);_Z0.w27=(b1)((hp->dba2>>1)&1);_Z0.w28=(b1)((hp->dba2>>2)&1);_Z0.w29=(b1)((hp->dba2>>3)&1);_Z0.w30=(b1)((hp->dba2>>4)&1);_LB20(x,op->_m)_L5(x,hp->_m);_LB20(y,op->_l)_L5(y,hp->_l);_Z0.j31=el13_n&el12_n;_Z0.k31=(b1)!el13_n;_Z0.l31=er13_n&er12_n;_Z0.m31=(b1)!er13_n;_Z0.n31=al9_n&al8_n;_Z0.o31=al9_n^al8_n;_Z0.p31=ar9_n&ar8_n;_Z0.q31=ar9_n^ar8_n;_Z0.r31=ar8_n;_Z0.s31=al8_n;_Z0.t31=er12_n;_Z0.u31=el12_n;b1 v31=_Z0.m31^_Z0.q31;b1 w31=_Z0.k31^_Z0.o31;b1 x31=ar8_n^al8_n^er12_n^el12_n;_Z0.v31=v31;_Z0.w31=w31;_Z0.x31=x31;_Z0.y31=x31^v31^w31^(ar8_n&v31)^(al8_n&w31)^(((b1)!er12_n)&_Z0.m31)^(((b1)!el12_n)&_Z0.k31);g_u31_hbits=(u16)((U)_Z0.j31|((U)_Z0.k31<<1)|((U)_Z0.l31<<2)|((U)_Z0.m31<<3)|((U)_Z0.n31<<4)|((U)_Z0.o31<<5)|((U)_Z0.p31<<6)|((U)_Z0.q31<<7)|((U)ar8_n<<8)|((U)al8_n<<9)|((U)er12_n<<10)|((U)el12_n<<11)|((U)d_el12<<12)|((U)d_er12<<13)|((U)d_al8<<14)|((U)d_ar8<<15));{U _r0=(op->rhs14&0x3Fu)|_PK26(i);g_r14_0=_r0;}}_a1 _2n _Y3;LN _a4 _1C(_a4){_a7 U M26=0x03FFFFFFu;_a7 _c*ol=&_Y4[4];_a7 _yw*hl=&_Y5[4];_a7 _c*o0=&_Y3.o0;if(!_0O){_Z1._i=ol->_i;_Z1._h=ol->_h;_Z1._xv=ol->_xv;_Z1._xw=ol->_xw;_Z1._O=ol->_O;_Z1._I=ol->_I;_Z1._N=ol->_N;_Z1._M=ol->_M;_Z1._e=(o0->_e&M26)|((U)hl->_e<<26);_Z1._b=(o0->_b&M26)|((U)hl->_b<<26);_Z1._d=(o0->_d&M26)|((U)hl->_d<<26);_Z1._a=(o0->_a&M26)|((U)hl->_a<<26);_Z1._k=(o0->_k&M26)|((U)hl->_k<<26);_Z1._g=(o0->_g&M26)|((U)hl->_g<<26);_Z1._j=(o0->_j&M26)|((U)hl->_j<<26);_Z1._f=(o0->_f&M26)|((U)hl->_f<<26);_Z1.AR8=(o0->AR8&M26)|((U)hl->AR8<<26);_Z1.AL8=(o0->AL8&M26)|((U)hl->AL8<<26);_Z1.ER12=(o0->ER12&M26)|((U)hl->ER12<<26);_Z1.EL12=(o0->EL12&M26)|((U)hl->EL12<<26);}else{_a7 U M5=0x1Fu;U hb=(U)g_u31_hbits;_Z1._i=pack_w15_u31_ab0(ol->_i);_Z1._h=pack_w15_u31_ab1(ol->_h);_Z1._xv=pack_w15_u31_t11l(ol->_xv);_Z1._xw=pack_w15_u31_t11r(ol->_xw);_Z1._O=pack_w15_u31_ce0l(ol->_O);_Z1._I=pack_w15_u31_ce0r(ol->_I);_Z1._N=pack_w15_u31_ct0l(ol->_N);_Z1._M=pack_w15_u31_ct0r(ol->_M);_Z1._e=(o0->_e&M26)|(((U)hl->_e&M5)<<26)|(((hb>>0)&1)<<31);_Z1._b=(o0->_b&M26)|(((U)hl->_b&M5)<<26)|(((hb>>1)&1)<<31);_Z1._d=(o0->_d&M26)|(((U)hl->_d&M5)<<26)|(((hb>>2)&1)<<31);_Z1._a=(o0->_a&M26)|(((U)hl->_a&M5)<<26)|(((hb>>3)&1)<<31);_Z1._k=(o0->_k&M26)|(((U)hl->_k&M5)<<26)|(((hb>>4)&1)<<31);_Z1._g=(o0->_g&M26)|(((U)hl->_g&M5)<<26)|(((hb>>5)&1)<<31);_Z1._j=(o0->_j&M26)|(((U)hl->_j&M5)<<26)|(((hb>>6)&1)<<31);_Z1._f=(o0->_f&M26)|(((U)hl->_f&M5)<<26)|(((hb>>7)&1)<<31);_Z1.AR8=(o0->AR8&M26)|(((U)hl->AR8&M5)<<26)|(((hb>>8)&1)<<31);_Z1.AL8=(o0->AL8&M26)|(((U)hl->AL8&M5)<<26)|(((hb>>9)&1)<<31);_Z1.ER12=(o0->ER12&M26)|(((U)hl->ER12&M5)<<26)|(((hb>>10)&1)<<31);_Z1.EL12=(o0->EL12&M26)|(((U)hl->EL12&M5)<<26)|(((hb>>11)&1)<<31);}_Z1.dba1=0;_Z1.dba2=0;_Z1._m=0;_Z1._l=0;}
LN void p1_run_u4_tree(_2n*ctx,u32*blk_eq14){_Y4[0]=ctx->o0;_Y5[0]=ctx->h0;_Y6[0]=ctx->s0;g_cur_t4=ctx->t4;_L0=*blk_eq14;_K3=0u;for(u32 uw=0u;uw<16u&&!_Zh&&!_xi;uw++){if(uw==0u){_Y4[4]=ctx->o0;_Y5[4]=ctx->h0;_Y6[4]=ctx->s0;}else u4_eval_hi6(ctx,uw,&_Y4[4],&_Y5[4],&_Y6[4]);_Z2=_Y4[4];g_w15_h=_Y5[4];for(u32 u4=0u;u4<2u&&!_Zh&&!_xi;u4++){_M1=0u;_K3=0u;g_cur_uw=uw|(u4<<4u);_0O=(b1)u4;if(u4==0u)w15_b1_load(&_Y4[4],&_Y5[4]);else u4_eval_u31(ctx,&_Y4[4],&_Y5[4],&_Y6[4]);_yx=0;_yy=0;_C=0;_x4=0;_yN=0;_yX=0;_yz=0;_o=0;_2l(g_r14_0);p1_w15_flat();}}*blk_eq14=_L0;}
LN u32 phase1_run_window(void){g_p1_dup_win=0u;g_p1_1x_win=0u;const u32 A17=RING_CA+_x2,E17=RING_CE+_x2;const u32 KW17L=_y9[17]+_x2,KW17R=_y9[17]+(_x2+B31_DK);const u32 KW16L=_y9[16]+_y6,KW16R=_y9[16]+(_y6+_xI);_2j[0]=0u;_2j[1]=0u;_xX=0u;_Zh=0;_xZ=0u;_0A=P1_CAP_DFS_BLK;_Zv=0u;_ZB=0u;_Zw=0u;for(u32 _q=0u;_q<8u;_q++){_Zt[_q]=0u;_Zu[_q]=0u;}for(u32 blk=0u;blk<P1_WIN_BLOCKS&&!_Zh;blk++){u32 blk_eq14=0u;_K6=0u;r41_ring64x64_init_blk();for(u32 oi=0u;oi<P1_OI_PER_BLK&&!_Zh&&!_xi;oi++){u32 t4=0u;if((oi&1u)==0u){independent_uniform_random256(g_rnd);g_kz0=g_rnd[0];g_kz1=g_rnd[1];g_kz2=g_rnd[2];g_kz3=g_rnd[3];}else{g_kz0=g_rnd[4];g_kz1=g_rnd[5];g_kz2=g_rnd[6];g_kz3=g_rnd[7];}g_cur_kz0=g_kz0;g_cur_kz1=g_kz1;g_cur_kz2=g_kz2;g_cur_kz3=g_kz3;u32 u0,u1,u2,u3,u4_base,u5;_1D(g_kz0,g_kz1,g_kz2,g_kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);u32 A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);u32 d_base=u1&~(_0n|CG_MASK_U1);u32 AL15=d_base|CORE_A1_19|_0q,AR15=d_base|CORE_A2_19|_0q;u32 g_base=u2&~(_yr|CG_MASK_U2);u32 EL16=g_base|_0u|_0p,ER16=g_base|_0t|_0p;u32 h_base=u3&~(_0m|CG_MASK_U3);u32 EL15=h_base|CORE_E1_19|_0o,ER15=h_base|CORE_E2_19|_0o;u32 AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;u32 a17s=A17-S0(A16);u32 _1=a17s-MAJ(A16,AL15,AL14),_0=a17s-MAJ(A16,AR15,AR14);u32 AL13=E17-_1,AR13=E17-_0;u32 _Z=A16-(S0(AL15)+MAJ(AL15,AL14,AL13));u32 _Y=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));u32 AL12=EL16-_Z,AR12=ER16-_Y;u32 _X=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12));u32 _4=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-_X,AR11=ER15-_4;_2n*ctx_p=&_Y3;ctx_p->c_el13=_1-S1(EL16)-KW17L;ctx_p->c_er13=_0-S1(ER16)-KW17R;ctx_p->c_el12=_Z-S1(EL15)-KW16L;ctx_p->c_er12=_Y-S1(ER15)-KW16R;ctx_p->_G=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11));ctx_p->_E=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));ctx_p->c_el11b=_X-_y9[15];ctx_p->c_er11b=_4-(_y9[15]+RING_DW15);ctx_p->EL16=EL16;ctx_p->ER16=ER16;ctx_p->EL15=EL15;ctx_p->ER15=ER15;ctx_p->AL13=AL13;ctx_p->AR13=AR13;ctx_p->AL12=AL12;ctx_p->AR12=AR12;ctx_p->AL11=AL11;ctx_p->AR11=AR11;ctx_p->AL14=AL14;ctx_p->AR14=AR14;ctx_p->u4_clr=u4_base&~(CG_MASK_U4|0xbc000000u);ctx_p->t4=t4;u4_eval_full_0(ctx_p);p1_run_u4_tree(ctx_p,&blk_eq14);}}gbl_charge_win();return _xZ;}LN void _xW(_yk*st,u32 w14,u32 w13,u8 d12_id){if(_xZ||st->n_f13>=P1_CAP_F13)return;u16 _full_id=(u16)(((u32)d12_id<<8u)|(u32)st->d13_id);f13_surv_t sv;sv.AL9=st->AL9;sv.AR9=st->AR9;sv.AL8=st->AL8;sv.AR8=st->AR8;sv.AL7=st->AL7;sv.AR7=st->AR7;sv.EL12=st->EL12;sv.ER12=st->ER12;sv.EL11=st->EL11;sv.ER11=st->ER11;sv._yD=st->_yD;sv._yE=st->_yE;sv._yQ=st->_yQ;sv._yR=st->_yR;sv._xv=st->_xv;sv._xw=st->_xw;sv._yB=st->_yB;sv._yC=st->_yC;sv.T1_9_Lb=st->fT1_9_Lb;sv.T1_9_Rb=st->fT1_9_Rb;sv.CE9_Lb=st->fCE9_Lb;sv.CE9_Rb=st->fCE9_Rb;sv.EL10_b=st->EL10_b;sv.ER10_b=st->ER10_b;sv.w15=st->w15;sv.w14=w14;sv.w13=w13;sv.t4=st->t4;sv.kz0=g_cur_kz0;sv.kz1=g_cur_kz1;sv.kz2=g_cur_kz2;sv.kz3=g_cur_kz3;sv.uw=(u8)st->uw;sv.d13_id=_full_id;sv.d15_id=_xX;st->n_f13++;_Zs=sv;_Zs.t4=g_cur_kz0;R41_F14_CLOSE_HOOK(_Zs);for(u32 _di=0u;_di<4u;_di++){_yT=(u8)(((u32)sv.d15_id<<2u)|_di);if(_12()){_xZ=1u;_Zh=1;return;}}}
#if R41_D12_4X
AI _a4 _1F(U w14){_yk*st=&g_f14_st;if(_xZ||_xi||st->n_f13>=P1_CAP_F13||st->n_f14_oi>=P1_CAP_F14_OUTER)Y;_Yb(&_r11a,&_r11b,&_h11a,_h11b);U is_p=(st->d13_id>>2)&1;if(!st->lazy_ok){{if _dj Y;}_Yb(&_rS,&_rT,&_hS,_hT);_a7 _2n*ctx=&_Y3;_a7 u4_s_t*slv=&_Y6[4];u16 _s1l=(u16)slv->_y,_s1r=(u16)slv->_v,_s0l=(u16)slv->_K,_s0r=(u16)slv->_J;if(st->uw>=16){U _hb=(U)g_u31_hbits;_s1l^=(u16)(((_hb>>12)&1)<<6);_s1r^=(u16)(((_hb>>13)&1)<<6);_s0l^=(u16)(((_hb>>14)&1)<<9);_s0r^=(u16)(((_hb>>15)&1)<<9);}u16 _t13L=(u16)((u16)ctx->el13_0-(u16)ctx->al9_0),_t13R=(u16)((u16)ctx->er13_0-(u16)ctx->ar9_0);u16 _t12L=(u16)((u16)ctx->el12_0-(u16)ctx->al8_0),_t12R=(u16)((u16)ctx->er12_0-(u16)ctx->ar8_0);st->fT1_9_Lb=(U)(u16)((u16)ctx->al9_0-_s0l);st->fT1_9_Rb=(U)(u16)((u16)ctx->ar9_0-_s0r);st->fCE9_Lb=(U)(u16)(_t13L-_s1l-(u16)_a0[13]);st->fCE9_Rb=(U)(u16)(_t13R-_s1r-(u16)_a0[13]);st->rhs13=(U)(u16)((((u16)ctx->ar8_0-(u16)ctx->al8_0)-(u16)(S0(st->AR7)-S0(st->AL7)))-((_t12R-_t12L)-(u16)(S1(st->ER11)-S1(st->EL11))-(u16)(is_p?_xY(6u):_xY(2u))));st->haL=(u16)(st->AL8&st->AL7);st->hxL=(u16)(st->AL8^st->AL7);st->haR=(u16)(st->AR8&st->AR7);st->hxR=(u16)(st->AR8^st->AR7);st->hcL=(u16)(st->EL12&st->EL11);st->hmL=(u16)(~st->EL12);st->hcR=(u16)(st->ER12&st->ER11);st->hmR=(u16)(~st->ER12);st->lazy_ok=1;}st->n_f14++;st->n_f14_oi++;u16 _el10_16=(u16)(((u16)st->EL10_b-(u16)w14)&0x7FFu),_er10_16=(u16)(((u16)st->ER10_b-(u16)w14)&0x7FFu);u16 _al6_16=(u16)((_el10_16-(u16)st->_yB)&0x7FFu),_ar6_16=(u16)((_er10_16-(u16)st->_yC)&0x7FFu);u16 _mL16=(u16)((st->haL^(st->hxL&_al6_16))&0x7FFu),_mR16=(u16)((st->haR^(st->hxR&_ar6_16))&0x7FFu);u16 _cL16=(u16)((st->hcL^(st->hmL&_el10_16))&0x7FFu),_cR16=(u16)((st->hcR^(st->hmR&_er10_16))&0x7FFu);u16 _t9L_16=(u16)(((u16)st->fT1_9_Lb-_mL16)&0x7FFu),_t9R_16=(u16)(((u16)st->fT1_9_Rb-_mR16)&0x7FFu);u16 _c9L_16=(u16)(((u16)st->fCE9_Lb-_cL16)&0x7FFu),_c9R_16=(u16)(((u16)st->fCE9_Rb-_cR16)&0x7FFu);u16 _fce1_16=(u16)((_c9R_16-(u16)st->dw13)&0x7FFu),_fce2_16=_c9L_16;u16 _fca1_16=(u16)((_fce1_16-_t9R_16)&0x7FFu),_fca2_16=(u16)((_fce2_16-_t9L_16)&0x7FFu);u16 _mar_b16=(u16)(((u16)st->AR7&_ar6_16)&0x7FFu),_mar_x16=(u16)(((u16)st->AR7^_ar6_16)&0x7FFu);u16 _mal_b16=(u16)(((u16)st->AL7&_al6_16)&0x7FFu),_mal_x16=(u16)(((u16)st->AL7^_al6_16)&0x7FFu);u16 _cer_b16=(u16)(((u16)st->ER11&_er10_16)&0x7FFu),_cel_b16=(u16)(((u16)st->EL11&_el10_16)&0x7FFu);u16 sh_a=(u16)st->lo11_sh,sh_b=st->sh_b;U _lo_ab=_14((U)((_fca1_16-sh_a)&0x7FFu),(U)((_fca2_16-sh_a)&0x7FFu),(U)((_fce1_16-sh_a)&0x7FFu),(U)((_fce2_16-sh_a)&0x7FFu),(U)((_fca1_16-sh_b)&0x7FFu),(U)((_fca2_16-sh_b)&0x7FFu),(U)((_fce1_16-sh_b)&0x7FFu),(U)((_fce2_16-sh_b)&0x7FFu),(U)_mar_b16,(U)_mar_x16,(U)_mal_b16,(U)_mal_x16,(U)_cer_b16,(U)((~(u16)st->ER11)&0x7FFu),(U)_cel_b16,(U)((~(u16)st->EL11)&0x7FFu),st->rhs13,(b1)st->is_b2);b1 ok_a=(b1)(_lo_ab&1),ok_b=(b1)((_lo_ab>>1)&1);if(!(ok_a|ok_b))Y;{if _dj Y;}_Yb(&_rU,&_rV,&_hU,_hV);if(st->lazy_ok<2){_c eo_tmp;_1U(&_Y3,st->uw,&eo_tmp,&st->AL9,&st->AR9,&st->_yD,&st->_yE,&st->_yQ,&st->_yR);st->fT1_9_Lb=st->AL9-S0(st->AL8);st->fT1_9_Rb=st->AR9-S0(st->AR8);st->fCE9_Lb=st->_yD-S1(st->EL12)-_a0[13];st->fCE9_Rb=st->_yE-S1(st->ER12)-_a0[13];st->rhs13=((st->AR8-st->AL8)-(S0(st->AR7)-S0(st->AL7)))-((st->_yR-st->_yQ)-(S1(st->ER11)-S1(st->EL11))-(is_p?_xY(6u):_xY(2u)));st->lazy_ok=2;}U EL10=st->EL10_b-w14,ER10=st->ER10_b-w14;U AL6=EL10-st->_yB,AR6=ER10-st->_yC;U T1_9_L=st->fT1_9_Lb-MAJ(st->AL8,st->AL7,AL6),T1_9_R=st->fT1_9_Rb-MAJ(st->AR8,st->AR7,AR6);U CE9_L=st->fCE9_Lb-CH(st->EL12,st->EL11,EL10),CE9_R=st->fCE9_Rb-CH(st->ER12,st->ER11,ER10);U fce1=CE9_R-st->dw13,fce2=CE9_L;U fca1=fce1-T1_9_R,fca2=fce2-T1_9_L;U mar_b=st->AR7&AR6,mar_x=st->AR7^AR6;U mal_b=st->AL7&AL6,mal_x=st->AL7^AL6;U cer_b=st->ER11&ER10,cer_e=~st->ER11;U cel_b=st->EL11&EL10,cel_e=~st->EL11;U r2=st->rhs13;U r_a0=r2,r_b0=r2+(_xY(is_p?6u:2u)-_xY(is_p?4u:0u));U r_a1=r2+(_xY(is_p?6u:2u)-_xY(is_p?5u:1u)),r_b1=r2+(_xY(is_p?6u:2u)-_xY(is_p?7u:3u));_a7 U gv[4]={F13_GRAY_G0,F13_GRAY_G1,F13_GRAY_G2,F13_GRAY_G3};_F(grp,2){if(grp==0?!ok_a:!ok_b)_a2;U wb=grp?(st->f13_base^_Y2):st->f13_base;U ra=grp?r_a1:r_a0,rb=grp?r_b1:r_b0;u8 ida=(u8)(is_p?(grp?5u:6u):(grp?1u:2u)),idb=(u8)(is_p?(grp?7u:4u):(grp?3u:0u));U xmid=_J3,xhi=(is_p^grp)?_J8:_K1;for(U idx=0;idx<16&&!_xZ;idx++){U w0=wb;_F(b,4)if((idx>>b)&1)w0^=gv[b];U w1=w0^xmid,w2=w0^xhi;U mR,mL,cR,cL,lhs;mR=mar_b^(mar_x&(fca1-w0));mL=mal_b^(mal_x&(fca2-w0));cR=cer_b^(cer_e&(fce1-w0));cL=cel_b^(cel_e&(fce2-w0));lhs=(mR+cL)-(mL+cR);if(lhs==ra)_xW(st,w14,w0,ida);if(lhs==rb)_xW(st,w14,w0,idb);mR=mar_b^(mar_x&(fca1-w1));mL=mal_b^(mal_x&(fca2-w1));cR=cer_b^(cer_e&(fce1-w1));cL=cel_b^(cel_e&(fce2-w1));lhs=(mR+cL)-(mL+cR);if(lhs==ra)_xW(st,w14,w1,ida);if(lhs==rb)_xW(st,w14,w1,idb);mR=mar_b^(mar_x&(fca1-w2));mL=mal_b^(mal_x&(fca2-w2));cR=cer_b^(cer_e&(fce1-w2));cL=cel_b^(cel_e&(fce2-w2));lhs=(mR+cL)-(mL+cR);if(lhs==rb)_xW(st,w14,w2,idb);}}}
#endif
AI U _y7(U w15,U t4,U sh_mask){R41_P1_W15_EQ14_HOOK(w15,sh_mask);U _id=sh_mask&31u,_mid=(U)_yS&7u;U _dw13=_yH(_id);U _f13_base=cur_f13_base_k(_id);U _is_b2=((_id>>3)^(_id>>4))&1;U _lo11_sh=((_f13_base^(_is_b2<<2))-_0L)&0x7FFu;u16 _sh_b=(u16)((((_f13_base^_Y2)^(_is_b2<<2))-_0L)&0x7FFu);U _off_hi=_xJ(_mid);_a7 _c*eo=&_Z1;U _I=(eo->_I&0x1FFFFFu)|(((eo->_I>>21u)-_off_hi)<<21u);U _r_tmp=g_r14_base+_dw13;U rhs14=(_r_tmp&0x1FFFFFu)|(((_r_tmp>>21u)-_off_hi)<<21u);U EL11=eo->_i-w15,ER11=(eo->_h+(_xX?_0K:0u))-w15;U EL10_b=eo->_O-(eo->_e^(eo->_b&EL11));U ER10_b=_I-(eo->_d^(eo->_a&ER11));U AL7=EL11-eo->_xv,AR7=ER11-eo->_xw;U _yB=eo->_N-(eo->_k^(eo->_g&AL7));U _yC=eo->_M-(eo->_j^(eo->_f&AR7));U EL10_bm=EL10_b+1u,ER10_bm=ER10_b+1u;U oi_rem=(_K3<P1_CAP_F14_OUTER)?(P1_CAP_F14_OUTER-_K3):0u;U r14_cap=oi_rem;if(P1_OUT_CAP_R14<r14_cap)r14_cap=P1_OUT_CAP_R14;U _d15i=(U)(_xX&1);U _nf13_cur=_d15i?_2j[1]:_2j[0];if(r14_cap!=0&&_nf13_cur<P1_CAP_F13){_yk*st=&g_f14_st;st->AL8=eo->AL8;st->AR8=eo->AR8;st->AL7=AL7;st->AR7=AR7;st->EL12=eo->EL12;st->ER12=eo->ER12;st->EL11=EL11;st->ER11=ER11;st->_xv=eo->_xv;st->_xw=eo->_xw;st->_yB=_yB;st->_yC=_yC;st->EL10_b=EL10_b;st->ER10_b=ER10_b;st->w15=w15;st->t4=t4;st->dw13=_dw13;st->f13_base=_f13_base;st->lo11_sh=_lo11_sh;st->sh_b=_sh_b;st->is_b2=(u8)_is_b2;st->n_f13=_nf13_cur;st->n_f14=_K6;st->n_f14_oi=_K3;st->cap_rem=r14_cap;st->uw=g_cur_uw;st->lazy_ok=0;st->d13_id=(u16)((_mid<<5)|_id);lsbeq_t eq14_not={eo->AR8,AR7,eo->AL8,AL7,eo->ER12,ER11,eo->EL12,EL11,ER10_bm-_yC,EL10_bm-_yB,ER10_bm,EL10_bm,rhs14};(_a4)extract_f14_b1_7s(eq14_not,0u,r14_cap);_K3=st->n_f14_oi;_K6=st->n_f14;if(_d15i)_2j[1]=st->n_f13;else _2j[0]=st->n_f13;_Zh=(b1)(_xZ||(_2j[0]>=P1_CAP_F13&&(!_xC||_2j[1]>=P1_CAP_F13)));}Y _2j[0]+_2j[1];}_a8 _bD{b1 b0,b1,b2,b3,b4,b5,b6,b7,b8;}lo9_t;
#define R41_AS_K_STEPS 40u
#define R41_AS_K_MIN   22u
#define R41_AS_STEP_HI 335500000000ULL
static U g_as_k_stop = R41_AS_K_STEPS;
LN U _2c(_a4){
    U k;
    for (k = 1u; k <= R41_AS_K_STEPS; k++) {
        u64 hi = 0ULL;
        u32 lo = 0u;
        for (; hi < R41_AS_STEP_HI; ) {
            (void)phase1_run_window();
            if (g_gbl_ovf) Y 0u;
            lo++;
            if (lo == 0u) hi++;
        }
        g_as_k_stop = k;
        if (k >= R41_AS_K_MIN && !gbl_check_step(R41_AS_K_STEPS - k)) Y 0u;
        if (k == 22u && _yf >= 3949u) break;
        if (k == 23u && _yf >= 3939u) break;
        if (k == 24u && _yf >= 3928u) break;
        if (k == 25u && _yf >= 3914u) break;
        if (k == 26u && _yf >= 3898u) break;
        if (k == 27u && _yf >= 3878u) break;
        if (k == 28u && _yf >= 3855u) break;
        if (k == 29u && _yf >= 3826u) break;
        if (k == 30u && _yf >= 3792u) break;
        if (k == 31u && _yf >= 3750u) break;
        if (k == 32u && _yf >= 3700u) break;
        if (k == 33u && _yf >= 3644u) break;
        if (k == 34u && _yf >= 3582u) break;
        if (k == 35u && _yf >= 3515u) break;
        if (k == 36u && _yf >= 3440u) break;
        if (k == 37u && _yf >= 3361u) break;
        if (k == 38u && _yf >= 3280u) break;
        if (k == 39u && _yf >= 3195u) break;
    }
    if (_yf == 0u) Y 0u;
    phase1_sort_cores();
    Y 1u;
}
#if 1
LN U p1_setup_replay_outer(U kz0,U kz1,U kz2,U kz3,u8 wid,u16 d13_id,u8 uw,_a7 U wl[9],U target_a40){U u0,u1,u2,u3,u4_base,u5;_1D(kz0,kz1,kz2,kz3,&u0,&u1,&u2,&u3,&u4_base,&u5);U _id=(U)d13_id&31u,_mid=((U)d13_id>>5)&7u,_d12_id=((U)d13_id>>8)&7u;U dW14=_yt(_mid),dW5=_0J(_mid),dW12=_xY(_d12_id);U dW13=_yH(_id),_d15=_yb((U)((wid>>2)&1)),dW11=_ys((U)wid&3u);U wl7=wl[0],wl8=wl[1],wl9=wl[2],wl10=wl[3],wl11=wl[4],wl12=wl[5],wl13=wl[6],wl14=wl[7],wl15=wl[8];U dW10=B31_DK-_x5(wl15,_d15);U dW9=_xI-_x5(wl14,dW14);U dW8=B31_DK-_xQ(wl9,dW9);U dW7=(0u-_xI)-_xQ(wl8,dW8);U A17=RING_CA+_x2,E17=RING_CE+_x2;U KW17L=_a0[17]+_x2,KW17R=_a0[17]+(_x2+B31_DK);U KW16L=_a0[16]+_y6,KW16R=_a0[16]+(_y6+_xI);U A16=(u0&~(CORE_XA|CG_MASK_U0))|(RING_APM|CG_VAL_U0);U d_base=u1&~(_0n|CG_MASK_U1);U AL15=d_base|CORE_A1_19|_0q,AR15=d_base|CORE_A2_19|_0q;U g_base=u2&~(_yr|CG_MASK_U2);U EL16=g_base|_0u|_0p,ER16=g_base|_0t|_0p;U h_base=u3&~(_0m|CG_MASK_U3);U EL15=h_base|CORE_E1_19|_0o,ER15=h_base|CORE_E2_19|_0o;U AL14=(u5&~CG_MASK_U5)|CG_VAL_U5,AR14=AL14^B31_DK;U a17s=A17-S0(A16);U _1=a17s-MAJ(A16,AL15,AL14),_0=a17s-MAJ(A16,AR15,AR14);U AL13=E17-_1,AR13=E17-_0;U _Z=A16-(S0(AL15)+MAJ(AL15,AL14,AL13)),_Y=A16-(S0(AR15)+MAJ(AR15,AR14,AR13));U AL12=EL16-_Z,AR12=ER16-_Y;U _X=AL15-(S0(AL14)+MAJ(AL14,AL13,AL12)),_4=AR15-(S0(AR14)+MAJ(AR14,AR13,AR12));U AL11=EL15-_X,AR11=ER15-_4;U c_el13=_1-S1(EL16)-KW17L,c_er13=_0-S1(ER16)-KW17R;U c_el12=_Z-S1(EL15)-KW16L,c_er12=_Y-S1(ER15)-KW16R;U _G=AL14-(S0(AL13)+MAJ(AL13,AL12,AL11)),_E=AR14-(S0(AR13)+MAJ(AR13,AR12,AR11));U c_el11b=_X-_a0[15],c_er11b=_4-(_a0[15]+_d15);U u4_clr=u4_base&~(CG_MASK_U4|0xbc000000u);U u4_bits=(((U)uw&1)<<26)|((((U)uw>>1)&1)<<27)|((((U)uw>>2)&1)<<28)|((((U)uw>>3)&1)<<29)|((((U)uw>>4)&1)<<31);U ER14=u4_clr|CG_VAL_U4|u4_bits,EL14=ER14^_0y;U EL13=c_el13-CH(EL16,EL15,EL14),ER13=c_er13-CH(ER16,ER15,ER14);U EL12=c_el12-CH(EL15,EL14,EL13),ER12=c_er12-CH(ER15,ER14,ER13);U AL10=EL14-_G,AR10=ER14-_E;U _yD=AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)),_yE=AR13-(S0(AR12)+MAJ(AR12,AR11,AR10));_b5 U _yQ=AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)),_yR=AR12-(S0(AR11)+MAJ(AR11,AR10,AR9));_b6 U EL11=c_el11b-S1(EL14)-CH(EL14,EL13,EL12)-wl15;U ER11=c_er11b-S1(ER14)-CH(ER14,ER13,ER12)-wl15;U _xv=AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)),_xw=AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));U EL10=_G-S1(EL13)-CH(EL13,EL12,EL11)-_a0[14]-wl14;U ER10=_E-S1(ER13)-CH(ER13,ER12,ER11)-(_a0[14]+dW14)-wl14;U AL7=EL11-_xv,AR7=ER11-_xw;U _yB=AL10-S0(AL9)-MAJ(AL9,AL8,AL7),_yC=AR10-S0(AR9)-MAJ(AR9,AR8,AR7);U AL6=EL10-_yB,AR6=ER10-_yC;U T1_9_L=AL9-S0(AL8)-MAJ(AL8,AL7,AL6),T1_9_R=AR9-S0(AR8)-MAJ(AR8,AR7,AR6);U CE9_L=_yD-S1(EL12)-CH(EL12,EL11,EL10)-_a0[13];U CE9_R=_yE-S1(ER12)-CH(ER12,ER11,ER10)-_a0[13];U EL9=CE9_L-wl13,ER9=CE9_R-(wl13+dW13);U AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;U T1_8_L=AL8-S0(AL7)-MAJ(AL7,AL6,AL5),T1_8_R=AR8-S0(AR7)-MAJ(AR7,AR6,AR5);U CE8_L=_yQ-S1(EL11)-CH(EL11,EL10,EL9)-_a0[12];U CE8_R=_yR-S1(ER11)-CH(ER11,ER10,ER9)-_a0[12];U EL8=CE8_L-wl12,ER8=CE8_R-(wl12+dW12);U AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;if(AL4!=AR4)Y 0u;U T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4),T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AR4);U CE7_L=_xv-S1(EL10)-CH(EL10,EL9,EL8)-_a0[11];U CE7_R=_xw-S1(ER10)-CH(ER10,ER9,ER8)-_a0[11];U EL7=CE7_L-wl11,ER7=CE7_R-(wl11+dW11);U AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;if(AL3!=AR3)Y 0u;U T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3),T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);U CE6_L=_yB-S1(EL9)-CH(EL9,EL8,EL7)-_a0[10];U CE6_R=_yC-S1(ER9)-CH(ER9,ER8,ER7)-_a0[10];U EL6=CE6_L-wl10,ER6=CE6_R-(wl10+dW10);if((CE6_R-CE6_L-dW10)!=(T1_6_R-T1_6_L))Y 0u;U A2=EL6-T1_6_L;_cq _co U wr9=wl9+dW9,EL5=CE5_L-wl9,ER5=CE5_R-wr9;if((ER5-EL5)!=dW5)Y 0u;U T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2),A1_s5=EL5-T1_5_L;_cs _cr U wr8=wl8+dW8;if((CE4_R-CE4_L)!=dW8)Y 0u;U E4=CE4_L-wl8;_cE _cD U wr7=wl7+dW7;if((CE3_R-CE3_L)!=dW7)Y 0u;U E3=CE3_L-wl7;_cO U w5=0x04084610u,w6=0x55555555u;U dW6_res=rhs7-(CH(ER5,E4,E3)-CH(EL5,E4,E3)),w6_R=w6+dW6_res;_cG _cK U cv1_0=0;_yT=(u8)(wid&7u);if(!_yM(AL4,AL3,A2,A1_s5,E4,E3,E2,E1,w5,w6,wl7,wl8,wl9,wl10,wl11,wl12,wl13,wl14,wl15,w5+dW5,w6_R,wr7,wr8,wr9,wl10+dW10,wl11+dW11,wl12+dW12,wl13+dW13,wl14+dW14,wl15+_d15,d13_id,&cv1_0))Y 0u;if(((cv1_0-_xA[0])-_a0[40])!=target_a40)Y 0u;_xM[0]=AL4;_xM[1]=AL3;_xM[2]=A2;_xM[3]=A1_s5;_xM[4]=E4;_xM[5]=E3;_xM[6]=E2;_xM[7]=E1;_xS[5]=w5;_xS[6]=w6;_F(i,9)_xS[7u+i]=wl[i];g_rep_wr7=wr7;g_rep_wr8=wr8;g_rep_wr9=wr9;_0R=d13_id;_1s=(u8)(wid&7u);_1t=(u8)((wid>>2)&1);Y 1u;}

static void phase1_sort_cores(void){
    for(U i=0u;i<R41_M_MAX;i++){
        if(i<_yf){ U k23=g_c_A40[i]&R41_K_MASK; g_c_orig[i]=k23; g_c_sorted[i]=k23<<1u; }
        else{ g_c_orig[i]=R41_KEY23_SENT_ORIG; g_c_sorted[i]=R41_KEY23_SENT_MRG; }
    }
    batcher_sort_4096_c25();
}
static inline U v10_s0_inv(U y){
    uint32_t x = 0u, b, m;
    b = y & 1u; m = 0u - b; x ^= m & 0x185744e9u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x30ae89d2u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x615d13a4u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xdaed63a1u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x9cd03a8eu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x08fdcc39u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x11fb9872u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x23f730e4u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x5fb92521u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xbf724a42u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x57ee6948u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xafdcd290u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x76b358ecu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xf531f531u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xc36917aeu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xb78f9679u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4615d13eu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x947ce695u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x19a4740fu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x2b1facf7u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4e681d07u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x84877ee7u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x385344ebu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x70a689d6u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xf91a5745u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xc36917afu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xb78f967bu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4615d13au; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x8c2ba274u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x290afdcdu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4a42bf73u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x94857ee6u;
    return x;
}

static inline void v10_init_b0_c1z(U c0, U c2, U c3_lo, U out_w[16]) {
    out_w[10] = c3_lo; out_w[11] = c0; out_w[12] = v10_s0_inv(0u - c0);
    out_w[13] = c2; out_w[14] = 0u; out_w[15] = 0u;
    out_w[9] = 0u - s0(out_w[10]); out_w[8] = 0u - s0(out_w[9]);
    out_w[7] = 0u - s0(out_w[8]);  out_w[6] = 0u - s0(out_w[7]);
}
static inline void v10_update_b0_w14(U out_w[16], U w14) {
    out_w[14] = w14;
    out_w[5] = 0u - w14 - s0(out_w[6]);
    out_w[4] = 0u - out_w[13] - s0(out_w[5]);
    out_w[3] = 0u - out_w[12] - s0(out_w[4]);
    out_w[2] = 0u - out_w[11] - s0(out_w[3]);
    out_w[1] = 0u - out_w[10] - s0(out_w[2]);
    out_w[0] = 0u - s1(w14) - out_w[9] - s0(out_w[1]);
}
static inline void v10_lin_of(U x, lin15_t *o) {
    U w17 = s1(x), w19 = s1(w17), w21 = s1(w19), w23 = s1(w21);
    U w24 = w17 << 1u, w25 = s1(w23), w27 = s1(w25);
    o->w17 = w17; o->w19 = w19; o->w21 = w21; o->w23 = w23; o->w25 = w25;
    o->s1w24 = s1(w24); o->s1w25 = s1(w25); o->s1w27 = s1(w27);
    o->s0w15 = s0(x); o->s0w17 = s0(w17); o->s0w19 = s0(w19);
    o->s0w21 = s0(w21); o->s0w23 = s0(w23); o->s0w24 = s0(w24); o->s0w25 = s0(w25);
}
static void v10_hoist_batch(const U b0[16], U batch_off, v10_bh_t *bh) {
    U a=_xA[0], b=_xA[1], c=_xA[2], d=_xA[3];
    U e=_xA[4], f=_xA[5], g=_xA[6], h=_xA[7];
    #define R41_HR(R) do { U _t1 = h + S1(e) + CH(e, f, g) + _a0[(R)] + b0[(R)]; U _t2 = S0(a) + MAJ(a, b, c); h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; } while (0)
    R41_HR(0u); R41_HR(1u); R41_HR(2u); R41_HR(3u); R41_HR(4u); R41_HR(5u); R41_HR(6u); R41_HR(7u);
    R41_HR(8u); R41_HR(9u); R41_HR(10u); R41_HR(11u); R41_HR(12u); R41_HR(13u); R41_HR(14u);
    #undef R41_HR
    bh->a15=a; bh->b15=b; bh->c15=c; bh->e15=e; bh->f15=f; bh->g15=g;
    bh->ef15_x = e ^ f;
    bh->ab15_x = a ^ b;
    U t1_15 = h + S1(e) + CH(e, f, g) + _a0[15];
    U t2_15 = S0(a) + MAJ(a, b, c);
    bh->e16_b0 = d + t1_15 + batch_off;
    bh->a16_b0 = t1_15 + t2_15 + batch_off;
    bh->c_r16 = g + _a0[16];
    bh->c_r17 = f + _a0[17];
    bh->c_r18 = e + _a0[18];
    bh->c26 = s0(b0[11]) + b0[10];
    bh->c28 = s0(b0[13]) + b0[12];
    bh->c29 = s0(b0[14]) + b0[13];
    bh->w14 = b0[14];
    v10_lin_of(batch_off, &bh->lin_batch);
}
static inline void v10_hoist_sub3_fill(const v10_bh_t *bh, v10_sh_t *sh) {
    sh->xab16_lo = (sh->a16_0 ^ bh->a15) & ~M3_QHI;
    sh->xef16_lo = (sh->e16_0 ^ bh->e15) & ~M3_QHI;
    U s1_lo = S1(sh->e16_0), ch_lo = bh->f15 ^ (sh->e16_0 & bh->ef15_x);
    U s0_lo = S0(sh->a16_0), mj_lo = bh->a15 ^ ((sh->a16_0 ^ bh->a15) & bh->ab15_x);
    U t1_base = bh->c_r16 + (s1_lo & ~M3_S1M) + (ch_lo & ~M3_QHI);
    U t2_base = (s0_lo & ~M3_S0M) + (mj_lo & ~M3_QHI);
    sh->s1_lo = s1_lo; sh->s0_lo = s0_lo;
    sh->e17_base = bh->c15 + t1_base;
    sh->a17_base = t1_base + t2_base;
    U d1_0  = (s1_lo & M3_S1M) | (ch_lo & M3_QHI);
    U mj_h0 = mj_lo & M3_QHI;
    U d2_0  = (s0_lo & M3_S0M) | (mj_h0 & ~M3_OV0), d2_ov0 = mj_h0 & M3_OV0;
    sh->e17_q0     = sh->e17_base + d1_0;
    sh->a17_q0     = sh->a17_base + (d1_0 + d2_0) + d2_ov0;
    sh->c_r17_h  = bh->c_r17 + (sh->lin0.w17 & ~M3_W17);
    sh->c_r18_h  = bh->c_r18;
    sh->c_r19_h  = sh->e16_0 + _a0[19] + (sh->lin0.w19 & ~M3_W19);
    sh->c26_h    = bh->c26 + (sh->lin0.s1w24 & ~M3_S1W24) + (sh->lin0.w19 & ~M3_W19);
    sh->c28_h    = bh->c28 + (sh->lin0.w21 & ~M3_W21);
    sh->c30_h    = bh->w14 + (sh->lin0.w23 & ~M3_W23) + (sh->lin0.s0w15 & ~M3_S0W15);
    sh->c31_h    = sh->w15_0 + ((sh->lin0.w17 << 1u) & ~M3_W24);
}
static inline void v10_hoist_sub3_init0(const v10_bh_t *bh, U batch_off, v10_sh_t *sh) {
    sh->w15_0 = batch_off;
    sh->a16_0 = bh->a16_b0;
    sh->e16_0 = bh->e16_b0;
    sh->lin0  = bh->lin_batch;
    sh->c_r22_h = _a0[22] + batch_off;
    sh->c29_h   = bh->c29 + batch_off;
    v10_hoist_sub3_fill(bh, sh);
}
/* Two-level Gray(bl) incremental sub-batch update: balanced 1-hot bit-test tree + exact bool_pm_pow2(tz=20+b). */
static inline void v10_hoist_sub3_inc(const v10_bh_t *bh, U diff_bl, U bl_g, v10_sh_t *sh) {
    #define SD_UPD(B) do { U _neg = (((bl_g >> (B)) & 1u) ^ 1u); sh->a16_0 = bool_pm_pow2(sh->a16_0, 20u + (B), _neg); sh->e16_0 = bool_pm_pow2(sh->e16_0, 20u + (B), _neg); sh->c_r22_h = bool_pm_pow2(sh->c_r22_h, 20u + (B), _neg); sh->c29_h = bool_pm_pow2(sh->c29_h, 20u + (B), _neg); } while (0)
    sh->w15_0 ^= diff_bl << 20u;
    if (diff_bl & 0x00fu) {
        if (diff_bl & 0x003u) {
            if (diff_bl & 0x001u) { SD_UPD(0u); sh->lin0.w17 ^= 0x0000040au; sh->lin0.w19 ^= 0x02844001u; sh->lin0.w21 ^= 0xa8000002u; sh->lin0.w23 ^= 0x002b0100u; sh->lin0.w25 ^= 0xe0a00ad0u; sh->lin0.s1w24 ^= 0x05088002u; sh->lin0.s1w25 ^= 0x040a4446u; sh->lin0.s1w27 ^= 0x6aaac015u; sh->lin0.s0w15 ^= 0x00022004u; sh->lin0.s0w17 ^= 0x15028089u; sh->lin0.s0w19 ^= 0x1255c021u; sh->lin0.s0w21 ^= 0x1050aa00u; sh->lin0.s0w23 ^= 0xc0453628u; sh->lin0.s0w24 ^= 0x2a050112u; sh->lin0.s0w25 ^= 0xbf617967u; }
            else                  { SD_UPD(1u); sh->lin0.w17 ^= 0x00000814u; sh->lin0.w19 ^= 0x05088002u; sh->lin0.w21 ^= 0x50000005u; sh->lin0.w23 ^= 0x00160200u; sh->lin0.w25 ^= 0xc1400589u; sh->lin0.s1w24 ^= 0x0a110004u; sh->lin0.s1w25 ^= 0x02458889u; sh->lin0.s1w27 ^= 0x75553008u; sh->lin0.s0w15 ^= 0x00044008u; sh->lin0.s0w17 ^= 0x2a050112u; sh->lin0.s0w19 ^= 0x24ab8042u; sh->lin0.s0w21 ^= 0x00a15400u; sh->lin0.s0w23 ^= 0x8082ec41u; sh->lin0.s0w24 ^= 0x540a0225u; sh->lin0.s0w25 ^= 0x0ac8f0eau; }
        } else {
            if (diff_bl & 0x004u) { SD_UPD(2u); sh->lin0.w17 ^= 0x00001028u; sh->lin0.w19 ^= 0x0a110004u; sh->lin0.w21 ^= 0xa000000au; sh->lin0.w23 ^= 0x002c0400u; sh->lin0.w25 ^= 0x82800b12u; sh->lin0.s1w24 ^= 0x14220008u; sh->lin0.s1w25 ^= 0x04cbb112u; sh->lin0.s1w27 ^= 0xaeaa7010u; sh->lin0.s0w15 ^= 0x00088010u; sh->lin0.s0w17 ^= 0x540a0225u; sh->lin0.s0w19 ^= 0x49570084u; sh->lin0.s0w21 ^= 0x0142a801u; sh->lin0.s0w23 ^= 0x0105d883u; sh->lin0.s0w24 ^= 0xa814044au; sh->lin0.s0w25 ^= 0x3791a1d4u; }
            else                  { SD_UPD(3u); sh->lin0.w17 ^= 0x00002050u; sh->lin0.w19 ^= 0x14220008u; sh->lin0.w21 ^= 0x40000015u; sh->lin0.w23 ^= 0x00180800u; sh->lin0.w25 ^= 0x0500060du; sh->lin0.s1w24 ^= 0x28440010u; sh->lin0.s1w25 ^= 0x03c66221u; sh->lin0.s1w27 ^= 0xfd545003u; sh->lin0.s0w15 ^= 0x00110020u; sh->lin0.s0w17 ^= 0xa814044au; sh->lin0.s0w19 ^= 0x92ae0109u; sh->lin0.s0w21 ^= 0x22855002u; sh->lin0.s0w23 ^= 0x02033116u; sh->lin0.s0w24 ^= 0x50280895u; sh->lin0.s0w25 ^= 0x1b29418du; }
        }
    } else {
        if (diff_bl & 0x030u) {
            if (diff_bl & 0x010u) { SD_UPD(4u); sh->lin0.w17 ^= 0x000040a0u; sh->lin0.w19 ^= 0x28440010u; sh->lin0.w21 ^= 0x8000002au; sh->lin0.w23 ^= 0x00301000u; sh->lin0.w25 ^= 0x0a000c1au; sh->lin0.s1w24 ^= 0x50880020u; sh->lin0.s1w25 ^= 0x078cc443u; sh->lin0.s1w27 ^= 0xfaa80006u; sh->lin0.s0w15 ^= 0x00220040u; sh->lin0.s0w17 ^= 0x50280895u; sh->lin0.s0w19 ^= 0x255c0213u; sh->lin0.s0w21 ^= 0x450aa005u; sh->lin0.s0w23 ^= 0x0406622cu; sh->lin0.s0w24 ^= 0xa050112au; sh->lin0.s0w25 ^= 0x3652831bu; }
            else                  { SD_UPD(5u); sh->lin0.w17 ^= 0x00008140u; sh->lin0.w19 ^= 0x50880020u; sh->lin0.w21 ^= 0x00000055u; sh->lin0.w23 ^= 0x00202000u; sh->lin0.w25 ^= 0x1400081cu; sh->lin0.s1w24 ^= 0xa1100040u; sh->lin0.s1w25 ^= 0x05088882u; sh->lin0.s1w27 ^= 0x55500007u; sh->lin0.s0w15 ^= 0x00440080u; sh->lin0.s0w17 ^= 0xa050112au; sh->lin0.s0w19 ^= 0x4ab80426u; sh->lin0.s0w21 ^= 0xaa15400au; sh->lin0.s0w23 ^= 0x08044448u; sh->lin0.s0w24 ^= 0x40a02255u; sh->lin0.s0w25 ^= 0x38af0413u; }
        } else if (diff_bl & 0x040u) {
            SD_UPD(6u); sh->lin0.w17 ^= 0x00010280u; sh->lin0.w19 ^= 0xa1100040u; sh->lin0.w21 ^= 0x000000aau; sh->lin0.w23 ^= 0x00404000u; sh->lin0.w25 ^= 0x28001038u; sh->lin0.s1w24 ^= 0x42200080u; sh->lin0.s1w25 ^= 0x0a111104u; sh->lin0.s1w27 ^= 0xaaa0000eu; sh->lin0.s0w15 ^= 0x00880100u; sh->lin0.s0w17 ^= 0x40a02255u; sh->lin0.s0w19 ^= 0x9570084cu; sh->lin0.s0w21 ^= 0x542a8014u; sh->lin0.s0w23 ^= 0x10088890u; sh->lin0.s0w24 ^= 0x814044aau; sh->lin0.s0w25 ^= 0x715e0827u;
        } else if (diff_bl & 0x080u) {
            SD_UPD(7u); sh->lin0.w17 ^= 0x00020500u; sh->lin0.w19 ^= 0x42200080u; sh->lin0.w21 ^= 0x0040a154u; sh->lin0.w23 ^= 0x44809000u; sh->lin0.w25 ^= 0x5a110af4u; sh->lin0.s1w24 ^= 0x84400100u; sh->lin0.s1w25 ^= 0xa4322208u; sh->lin0.s1w27 ^= 0x556c4a17u; sh->lin0.s0w15 ^= 0x01100200u; sh->lin0.s0w17 ^= 0x814044aau; sh->lin0.s0w19 ^= 0x08e05099u; sh->lin0.s0w21 ^= 0x805d9578u; sh->lin0.s0w23 ^= 0x2c190200u; sh->lin0.s0w24 ^= 0x02808955u; sh->lin0.s0w25 ^= 0xa14b15cfu;
        } else {
            SD_UPD(8u); sh->lin0.w17 ^= 0x00040a00u; sh->lin0.w19 ^= 0x84400100u; sh->lin0.w21 ^= 0x008142a8u; sh->lin0.w23 ^= 0x89012000u; sh->lin0.w25 ^= 0xb42215e8u; sh->lin0.s1w24 ^= 0x08800200u; sh->lin0.s1w25 ^= 0x48644410u; sh->lin0.s1w27 ^= 0xaa98342fu; sh->lin0.s0w15 ^= 0x02200400u; sh->lin0.s0w17 ^= 0x02808955u; sh->lin0.s0w19 ^= 0x11c0a132u; sh->lin0.s0w21 ^= 0x00bb2af0u; sh->lin0.s0w23 ^= 0x58320400u; sh->lin0.s0w24 ^= 0x050112aau; sh->lin0.s0w25 ^= 0x42962b9eu;
        }
    }
    #undef SD_UPD
    v10_hoist_sub3_fill(bh, sh);
}
static inline U v10_eval_lo23(const v10_bh_t *bh, const v10_sh_t *sh, const lin15_t *lq, U qhi) {
    U a16 = sh->a16_0 + qhi, e16 = sh->e16_0 + qhi;
    U xab = sh->xab16_lo | ((a16 ^ bh->a15) & M3_QHI);
    U xef = sh->xef16_lo | ((e16 ^ bh->e15) & M3_QHI);
    U a, e;
    if (qhi == 0u) {
        a = sh->a17_q0; e = sh->e17_q0; /* q==0 exact skip (0 g in r16) */
    } else {
        /* Fused r16 (OV1=0 so dt1=d1; free de/da from FA; zero t1_16/t2_16 materialized) */
        U de = (e16 ^ sh->e16_0) & M3_QHI, da = (a16 ^ sh->a16_0) & M3_QHI;
        U s1_hi = (sh->s1_lo ^ S1(de)) & M3_S1M;
        U ch_hi = (bh->f15 ^ (e16 & bh->ef15_x)) & M3_QHI;
        U d1 = s1_hi | ch_hi; /* M3_S1M & M3_QHI == 0 */
        U s0_hi = (sh->s0_lo ^ S0(da)) & M3_S0M;
        U mj_hi = (bh->a15 ^ (xab & bh->ab15_x)) & M3_QHI;
        U d2 = s0_hi | (mj_hi & ~M3_OV0), d2_ov = mj_hi & M3_OV0;
        e = sh->e17_base + d1;
        a = sh->a17_base + (d1 + d2) + d2_ov;
    }
    U b = a16, c = bh->a15, d = bh->b15, f = e16, g = bh->e15, h = bh->f15;
    U w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
    U _xn, _t1, _u1, _v1, _u2, _v2, _u3, _v3, _cs_s, _cs_c;
    #define RNDS(T1V) do { _xn = a^b; bool_csa3((T1V),S0(a),(_xn&xab)^b,&_cs_s,&_cs_c); xab=_xn; h=g;g=f;f=e;e=d+(T1V);d=c;c=b;b=a;a=_cs_s+_cs_c; } while (0)
    #define RNDK(WX, KV) do { bool_csak3(h,(WX),(KV),&_u1,&_v1); bool_csa3(S1(e),CH(e,f,g),_u1,&_u2,&_v2); bool_csa3(_u2,_v2,_v1,&_u3,&_v3); _t1=_u3+_v3; RNDS(_t1); } while (0)
    /* r17: union-mask lo_t1=lo_a17=4 invariant low bits across all q=0..7 */
    _t1 = sh->c_r17_h + (w17 & M3_W17) + S1(e) + (g ^ (e & xef)); RNDS(_t1);
    bool_csa3(sh->c_r18_h, S1(e), CH(e,f,g), &_u1, &_v1); _t1 = _u1 + _v1; RNDS(_t1);
    _t1 = sh->c_r19_h + qhi + (w19 & M3_W19) + S1(e) + CH(e,f,g); RNDS(_t1);
    bool_csak3(h, S1(e), 0x2de92c6fu, &_u1, &_v1); bool_csa3(_u1, _v1, CH(e,f,g), &_u2, &_v2); _t1 = _u2 + _v2; RNDS(_t1);
    bool_csak3(h, w21 & W15Z_M_W21, 0x4a7484aau, &_u1, &_v1); bool_csa3(S1(e), CH(e,f,g), _u1, &_u2, &_v2); bool_csa3(_u2, _v2, _v1, &_u3, &_v3); _t1 = _u3 + _v3; RNDS(_t1);
    bool_csa3(h, sh->c_r22_h + qhi, S1(e), &_u1, &_v1); bool_csa3(_u1, _v1, CH(e,f,g), &_u2, &_v2); _t1 = _u2 + _v2; RNDS(_t1);
    _t1 = bool_add_y_masked_const(bool_add32_const(h, 0x76f988dau, 1u), w23, W15Z_M_W23) + S1(e) + CH(e,f,g); RNDS(_t1);
    _t1 = bool_csak32_w24_masked(h, w24, 0x983e5152u) + S1(e) + CH(e,f,g); RNDS(_t1);
    RNDK(w25, 0xa831c66du);
    U w26 = ((lq->s1w24 & M3_S1W24) + (w19 & M3_W19)) + sh->c26_h; RNDK(w26, 0xb00327c8u);
    U w27 = lq->s1w25; RNDK(w27, 0xbf597fc7u);
    bool_csa3(s1(w26), sh->c28_h, w21 & M3_W21, &_u1, &_v1); U w28 = _u1 + _v1; RNDK(w28, 0xc6e00bf3u);
    U w29 = sh->c29_h + qhi + lq->s1w27; RNDK(w29, 0xd5a79147u);
    U w30 = s1(w28) + (((w23 & M3_W23) + (lq->s0w15 & M3_S0W15)) + sh->c30_h); RNDK(w30, 0x06ca6351u);
    U w31 = s1(w29) + sh->c31_h + ((w24 & M3_W24) | qhi); RNDK(w31, 0x14292967u);
    bool_csa3(s1(w30), w25, lq->s0w17, &_u1, &_v1); U w32 = _u1 + _v1; RNDK(w32, 0x27b70a85u);
    bool_csa3(s1(w31), w26, w17 & W15Z_M_W17, &_u1, &_v1); U w33 = _u1 + _v1; RNDK(w33, 0x2e1b2138u);
    bool_csa3(s1(w32), w27, lq->s0w19, &_u1, &_v1); U w34 = _u1 + _v1; RNDK(w34, 0x4d2c6dfcu);
    bool_csa3(s1(w33), w28, w19 & W15Z_M_W19, &_u1, &_v1); U w35 = _u1 + _v1; RNDK(w35, 0x53380d13u);
    bool_csa3(s1(w34), w29, lq->s0w21, &_u1, &_v1); U w36 = _u1 + _v1; RNDK(w36, 0x650a7354u);
    bool_csa3(s1(w35), w30, w21 & W15Z_M_W21, &_u1, &_v1); bool_csa3(_u1, _v1, lq->s0w15 & W15Z_M_S0W15, &_u2, &_v2); U w37 = _u2 + _v2; RNDK(w37, 0x766a0abbu);
    bool_csa3(s1(w36), w31, lq->s0w23, &_u1, &_v1); U w38 = bool_add_y_masked_const(_u1 + _v1, sh->w15_0 | qhi, W15Z_M_W15); RNDK(w38, 0x81c2c92eu);
    U w39 = bool_add_y_masked_const(s1(w37) + w32, w23, W15Z_M_W23);
    bool_csak3(h, lq->s0w24, 0x92722c85u, &_u1, &_v1); bool_csa3(S1(e), CH(e,f,g), _u1, &_u2, &_v2); bool_csa3(_u2, _v2, _v1, &_u3, &_v3); { U _u4, _v4; bool_csa3(_u3, _v3, w39, &_u4, &_v4); _t1 = _u4 + _v4; }
    RNDS(_t1); /* reuses xab into r40! */
    #undef RNDK
    #undef RNDS
    return bool_r40_a0_lo23_folded(a, b, xab, e, f, g, h, w38, w33, lq->s0w25, w24);
}
static U g_rk_a0l, g_rk_a1l, g_rk_a0h, g_rk_a1h, g_rk_seen, g_rk_has2;
static U g_rk_w[64];
#define R9K_L1(K) do { \
    U _e=((((g_rk_w[(K)])^hit)&0x00ffffffu)==0u)?1u:0u; \
    U _h1=_e&(seen^1u), _h2=_e&seen&(has2^1u); \
    has2|=_h2; seen|=_e; b_h1|=_h1; b_h2|=_h2; \
    bl0|=(0u-_h1)&(K); bl1|=(0u-_h2)&(K); \
} while (0)
#define R9K_L8(OFF) do { \
    R9K_L1((OFF)+0u); R9K_L1((OFF)+1u); R9K_L1((OFF)+2u); R9K_L1((OFF)+3u); \
    R9K_L1((OFF)+4u); R9K_L1((OFF)+5u); R9K_L1((OFF)+6u); R9K_L1((OFF)+7u); \
} while (0)
static void r9k_blk64(U jh, U hit) {
    U seen=g_rk_seen, has2=g_rk_has2, b_h1=0u, b_h2=0u, bl0=0u, bl1=0u;
    R9K_L8(0u);  R9K_L8(8u);  R9K_L8(16u); R9K_L8(24u);
    R9K_L8(32u); R9K_L8(40u); R9K_L8(48u); R9K_L8(56u);
    g_rk_a0l |= bl0; g_rk_a1l |= bl1;
    g_rk_a0h |= (0u - b_h1) & jh; g_rk_a1h |= (0u - b_h2) & jh;
    g_rk_seen = seen; g_rk_has2 = has2;
}
#undef R9K_L1
#undef R9K_L8
#define R9K_W8(ARR, B, O) do { \
    g_rk_w[(O)+0u]=(ARR)[(B)+0u]; g_rk_w[(O)+1u]=(ARR)[(B)+1u]; \
    g_rk_w[(O)+2u]=(ARR)[(B)+2u]; g_rk_w[(O)+3u]=(ARR)[(B)+3u]; \
    g_rk_w[(O)+4u]=(ARR)[(B)+4u]; g_rk_w[(O)+5u]=(ARR)[(B)+5u]; \
    g_rk_w[(O)+6u]=(ARR)[(B)+6u]; g_rk_w[(O)+7u]=(ARR)[(B)+7u]; \
} while (0)
#define R9K_C1(ARR, J) do { \
    R9K_W8(ARR,(J)*64u+0u,0u);  R9K_W8(ARR,(J)*64u+8u,8u);  \
    R9K_W8(ARR,(J)*64u+16u,16u); R9K_W8(ARR,(J)*64u+24u,24u); \
    R9K_W8(ARR,(J)*64u+32u,32u); R9K_W8(ARR,(J)*64u+40u,40u); \
    R9K_W8(ARR,(J)*64u+48u,48u); R9K_W8(ARR,(J)*64u+56u,56u); \
    r9k_blk64((J), hit); \
} while (0)
#define R9K_C4(ARR, J) do { R9K_C1(ARR,(J)+0u); R9K_C1(ARR,(J)+1u); R9K_C1(ARR,(J)+2u); R9K_C1(ARR,(J)+3u); } while (0)
#define R9K_C16(ARR, J) do { R9K_C4(ARR,(J)+0u); R9K_C4(ARR,(J)+4u); R9K_C4(ARR,(J)+8u); R9K_C4(ARR,(J)+12u); } while (0)
#define R9K_C64(ARR) do { R9K_C16(ARR,0u); R9K_C16(ARR,16u); R9K_C16(ARR,32u); R9K_C16(ARR,48u); } while (0)
static void r9k_recover_c_2slot(U hit, U *i0_out, U *i1_out, U *has2_out) {
    g_rk_a0l=0u; g_rk_a1l=0u; g_rk_a0h=0u; g_rk_a1h=0u; g_rk_seen=0u; g_rk_has2=0u;
    R9K_C64(g_c_orig);
    *i0_out = g_rk_a0l | (g_rk_a0h << 6u); *i1_out = g_rk_a1l | (g_rk_a1h << 6u); *has2_out = g_rk_has2;
}
static void r9k_recover_d_2slot(U hit, U *i0_out, U *i1_out, U *has2_out) {
    g_rk_a0l=0u; g_rk_a1l=0u; g_rk_a0h=0u; g_rk_a1h=0u; g_rk_seen=0u; g_rk_has2=0u;
    R9K_C64(g_d_orig);
    *i0_out = g_rk_a0l | (g_rk_a0h << 6u); *i1_out = g_rk_a1l | (g_rk_a1h << 6u); *has2_out = g_rk_has2;
}
#undef R9K_W8
#undef R9K_C1
#undef R9K_C4
#undef R9K_C16
#undef R9K_C64

static U phase2_verify_match(U core_idx, U w15_b0, U *cmatch_io, U *cf5_io){
    if(core_idx>=_yf||core_idx>=R41_MAX_CORES) Y 0u;
    g_b0_w[15]=w15_b0;
    state8_t iv={{_xA[0],_xA[1],_xA[2],_xA[3],_xA[4],_xA[5],_xA[6],_xA[7]}};
    blk16_t b0; _F(i,16) b0.w[i]=g_b0_w[i];
    state8_t cv1=compress41_reg(iv,b0);
    U a40_f=(cv1.w[0]-_xA[0])-_a0[40];
    if(a40_f!=g_c_A40[core_idx]) Y 0u;
    if(!bcmp_lt_match_mac(*cmatch_io)) Y 0u;
    (*cmatch_io)++;
    if(g_p2_n_replay_m>=R41_CAP_REPLAY_MACRO) Y 0u;
    g_p2_n_replay_m++;
    U kz0,kz1,kz2,kz3,wl9[9]; u16 d13_rep; u8 d11_id,uw_rep; U pw[13];
    pay_rd_w256(core_idx,pw);
    pay_unpack_52b(pw,&kz0,&kz1,&kz2,&kz3,&d11_id,&d13_rep,&uw_rep,wl9);
    if(!p1_setup_replay_outer(kz0,kz1,kz2,kz3,d11_id,d13_rep,uw_rep,wl9,a40_f)) Y 0u;
    if(_1s!=d11_id||_1t!=(u8)((d11_id>>2)&1)) Y 0u;
    U _d15_c=_yb((U)((d11_id>>2)&1)), dW11_c=_ys((U)d11_id);
    u16 d13_id=_0R; U dw13=_yH((U)d13_id&31u), dW14=_yt((d13_id>>5)&7u), dW5=_0J((d13_id>>5)&7u), dW12=_xY((d13_id>>8)&7u);
    U dW10=B31_DK-_x5(_xS[15],_d15_c);
    U s5_0=_xM[0],s5_1=_xM[1],s5_2=_xM[2],s5_3=_xM[3],s5_4=_xM[4],s5_5=_xM[5],s5_6=_xM[6],s5_7=_xM[7];
    U wl5=_xS[5],wl6=_xS[6];
    U a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3,a4=s5_4-a8+S0(a7)+MAJ(a7,a6,a5);
    U a3=cv1.w[0],a2=cv1.w[1],a1=cv1.w[2];
    U e5=a1+a5-S0(a4)-MAJ(a4,a3,a2), e6=a2+a6-S0(a5)-MAJ(a5,a4,a3);
    U d_w5=s5_7+CH(s5_4,s5_5,s5_6)-e5-CH(s5_4,s5_5,e6), d_w6=s5_6-e6;
    U w5p=wl5+d_w5, w6p=wl6+d_w6;
    if(_xQ(w5p,dW5)!=(0u-dw13)) Y 0u;
    if(!bcmp_lt_f5_mac(*cf5_io)) Y 0u;
    (*cf5_io)++;
    U sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
    blk16_t ml,mr;
    U t2,t1,wr;
    #define V24_BSP(rk,tgt) do { t2=S0(sa)+MAJ(sa,sb,sc); t1=(tgt)-t2; wr=t1-sh-S1(se)-CH(se,sf,sg)-_a0[(rk)]; ml.w[(rk)]=wr; mr.w[(rk)]=wr; _xd(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,_a0[(rk)]); } while(0)
    V24_BSP(0,a4); V24_BSP(1,a5); V24_BSP(2,a6); V24_BSP(3,a7); V24_BSP(4,a8);
    #undef V24_BSP
    ml.w[5]=w5p; mr.w[5]=w5p+dW5; ml.w[6]=w6p; mr.w[6]=w6p;
    ml.w[7]=_xS[7]; mr.w[7]=g_rep_wr7; ml.w[8]=_xS[8]; mr.w[8]=g_rep_wr8; ml.w[9]=_xS[9]; mr.w[9]=g_rep_wr9;
    ml.w[10]=_xS[10]; mr.w[10]=ml.w[10]+dW10; ml.w[11]=_xS[11]; mr.w[11]=ml.w[11]+dW11_c;
    ml.w[12]=_xS[12]; mr.w[12]=ml.w[12]+dW12; ml.w[13]=_xS[13]; mr.w[13]=ml.w[13]+dw13;
    ml.w[14]=_xS[14]; mr.w[14]=ml.w[14]+dW14; ml.w[15]=_xS[15]; mr.w[15]=ml.w[15]+_d15_c;
    U w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];
    if(_xQ(w16,_xI)!=(0u-_d15_c)||_x5(w16,_xI)!=(0u-dW11_c)) Y 0u;
    U aL=sa,bL=sb,cL=sc,dL=sd,eL=se,fL=sf,gL=sg,hL=sh,aR=sa,bR=sb,cR=sc,dR=sd,eR=se,fR=sf,gR=sg,hR=sh;
    for(U rk=5;rk<16;rk++){ _xd(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL,ml.w[rk],_a0[rk]); _xd(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR,mr.w[rk],_a0[rk]); }
    _xd(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL,w16,_a0[16]); _xd(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR,w16+_xI,_a0[16]);
    if(aL!=aR||(eL&_yr)!=_0u||(eR&_yr)!=_0t||(eL^eR)!=_yr) Y 0u;
    U t1_17L=hL+S1(eL)+CH(eL,fL,gL)+_a0[17], t1_17R=hR+S1(eR)+CH(eR,fR,gR)+_a0[17]+B31_DK;
    U caL=t1_17L+S0(aL)+MAJ(aL,bL,cL), caR=t1_17R+S0(aR)+MAJ(aR,bR,cR);
    U ceL=dL+t1_17L, ceR=dR+t1_17R;
    if(caL!=caR||ceL!=ceR) Y 0u;
    U w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];
    if(_xQ(w17,B31_DK)!=(0u-_xI)||_x5(w17,B31_DK)!=(0u-dW12)) Y 0u;
    if(((caL+w17)&CORE_XA)!=(aL&CORE_XA)||((ceL+w17)&CORE_ME4)!=CORE_VE4) Y 0u;
    blk16_t pad; pad.w[0]=0x80000000u; for(U i=1u;i<15u;i++) pad.w[i]=0u; pad.w[15]=1024u;
    state8_t hl=compress41_reg(compress41_reg(cv1,ml),pad), hr=compress41_reg(compress41_reg(cv1,mr),pad);
    U diff=0u; _F(i,8) diff|=(hl.w[i]^hr.w[i]);
    if(diff!=0u) Y 0u;
    _F(i,16){ _2p(&_0Q[4u*i],b0.w[i]); _2p(&_0P[4u*i],b0.w[i]); _2p(&_0Q[64u+4u*i],ml.w[i]); _2p(&_0P[64u+4u*i],mr.w[i]); }
    _0W=1u; Y 1u;
}

AI U r9k_hit_chk(U ki, U *cfp_io, U *cmatch_io, U *cf5_io) {
    if (!bcmp_lt_fp_mac(*cfp_io)) { return 2u; }
    (*cfp_io)++;
    U ci0, ci1, ch2, bi0, bi1, bh2;
    r9k_recover_c_2slot(ki, &ci0, &ci1, &ch2);
    r9k_recover_d_2slot(ki, &bi0, &bi1, &bh2);
    if (ci0 < _yf && phase2_verify_match(ci0, bi0 << 20u, cmatch_io, cf5_io)) { return 1u; }
    if (ch2) {
        if (!bcmp_lt_fp_mac(*cfp_io)) { return 2u; }
        (*cfp_io)++;
        if (ci1 < _yf && phase2_verify_match(ci1, bi0 << 20u, cmatch_io, cf5_io)) { return 1u; }
    }
    if (bh2) {
        if (!bcmp_lt_fp_mac(*cfp_io)) { return 2u; }
        (*cfp_io)++;
        if (ci0 < _yf && phase2_verify_match(ci0, bi1 << 20u, cmatch_io, cf5_io)) { return 1u; }
    }
    if (ch2 && bh2) {
        if (!bcmp_lt_fp_mac(*cfp_io)) { return 2u; }
        (*cfp_io)++;
        if (ci1 < _yf && phase2_verify_match(ci1, bi1 << 20u, cmatch_io, cf5_io)) { return 1u; }
    }
    return 0u;
}

static U phase2_run_batch(const v10_bh_t *bh,
                                 U *cfp_io, U *cmatch_io, U *cf5_io) {
    v10_sh_t sh;
    U bli, prev_bl = 0u, i;
    #define Q_XOR1(L) do { (L).w17^=0x00081400u;(L).w19^=0x08800200u;(L).w21^=0x01422550u;(L).w23^=0x56025000u;(L).w25^=0x6215a155u;(L).s1w24^=0x11000400u;(L).s1w25^=0x64989820u;(L).s1w27^=0x5f0d18f9u;(L).s0w15^=0x04400800u;(L).s0w17^=0x050112aau;(L).s0w19^=0x01810264u;(L).s0w21^=0x297ec0b0u;(L).s0w23^=0x9e6c5b20u;(L).s0w24^=0x0a022554u;(L).s0w25^=0xced3c7edu; } while (0)
    #define Q_XOR2(L) do { (L).w17^=0x00102800u;(L).w19^=0x11000400u;(L).w21^=0x02844aa1u;(L).w23^=0xac040000u;(L).w25^=0x802b4282u;(L).s1w24^=0x22000800u;(L).s1w25^=0xc9311ac0u;(L).s1w27^=0xae0a31f8u;(L).s0w15^=0x08801000u;(L).s0w17^=0x0a022554u;(L).s0w19^=0x030204c8u;(L).s0w21^=0x50fdc160u;(L).s0w23^=0x14d8a301u;(L).s0w24^=0x14044aa8u;(L).s0w25^=0xc5a59edfu; } while (0)
    #define Q_XOR4(L) do { (L).w17^=0x00205000u;(L).w19^=0x22000800u;(L).w21^=0x05089542u;(L).w23^=0x58080000u;(L).w25^=0x00162505u;(L).s1w24^=0x44001000u;(L).s1w25^=0xd6222580u;(L).s1w27^=0x5645f95cu;(L).s0w15^=0x11002000u;(L).s0w17^=0x14044aa8u;(L).s0w19^=0x06040990u;(L).s0w21^=0xa1fb82c0u;(L).s0w23^=0x0bb10602u;(L).s0w24^=0x28089550u;(L).s0w25^=0x8343a8efu; } while (0)
    #define Q_STEP(QV, BLG) do { U _lo = v10_eval_lo23(bh, &sh, &lq, ((U)(QV)) << 29u); U _bix = (((U)(QV)) << 9u) | (BLG); g_d_orig[_bix] = _lo; g_d_buf[_bix] = _lo; } while (0)
    /* Peeled bli=0 + unrolled Gray(q) = 0,1,3,2,6,7,5,4 (0 qi loops, 0 diff/bli==0 branches!) */
    v10_hoist_sub3_init0(bh, 0u, &sh);
    {
        lin15_t lq = sh.lin0;
        Q_STEP(0u, 0u); Q_XOR1(lq); Q_STEP(1u, 0u); Q_XOR2(lq); Q_STEP(3u, 0u); Q_XOR1(lq); Q_STEP(2u, 0u);
        Q_XOR4(lq); Q_STEP(6u, 0u); Q_XOR1(lq); Q_STEP(7u, 0u); Q_XOR2(lq); Q_STEP(5u, 0u); Q_XOR1(lq); Q_STEP(4u, 0u);
    }
    for (bli = 1u; bli < 512u; bli++) {
        U bl_g = bli ^ (bli >> 1u);
        v10_hoist_sub3_inc(bh, bl_g ^ prev_bl, bl_g, &sh);
        prev_bl = bl_g;
        lin15_t lq = sh.lin0;
        Q_STEP(0u, bl_g); Q_XOR1(lq); Q_STEP(1u, bl_g); Q_XOR2(lq); Q_STEP(3u, bl_g); Q_XOR1(lq); Q_STEP(2u, bl_g);
        Q_XOR4(lq); Q_STEP(6u, bl_g); Q_XOR1(lq); Q_STEP(7u, bl_g); Q_XOR2(lq); Q_STEP(5u, bl_g); Q_XOR1(lq); Q_STEP(4u, bl_g);
    }
    #undef Q_XOR1
    #undef Q_XOR2
    #undef Q_XOR4
    #undef Q_STEP
    batcher_sort_4096_d23();
    #define CPY1(K) g_mrg_buf[(i << 3u) + (K)] = g_c_sorted[(i << 3u) + (K)]
    #define CPY8(B) do { CPY1((B)+0u);CPY1((B)+1u);CPY1((B)+2u);CPY1((B)+3u);CPY1((B)+4u);CPY1((B)+5u);CPY1((B)+6u);CPY1((B)+7u); } while (0)
    for (i = 0u; i < 512u; i = bool_inc_n(i, 10u)) { CPY8(0u); }
    #undef CPY1
    #undef CPY8
    #define PCK1(K) g_mrg_buf[R41_M_MAX + (i << 3u) + (K)] = (g_d_buf[(i << 3u) + (K)] << 1u) | 1u
    #define PCK8(B) do { PCK1((B)+0u);PCK1((B)+1u);PCK1((B)+2u);PCK1((B)+3u);PCK1((B)+4u);PCK1((B)+5u);PCK1((B)+6u);PCK1((B)+7u); } while (0)
    for (i = 0u; i < 512u; i = bool_inc_n(i, 10u)) { PCK8(0u); }
    #undef PCK1
    #undef PCK8
    batcher_merge_4096_4096_k25();

    /* Monotone transitive peel window (k_drop=0, kc_s=13, m=8 predecessors, i+=4, P=1.12e-6):
     *   Per slot: eq13(25) + (!invi&tn)(1) + 8*(eq10(19)+tag_ne(1)+and(1)+and(1)) + 7(sb) + 7(hit_or) + 3(dc) = 219 g. */
    U w0 = R41_KEY23_SENT_MRG, w1 = R41_KEY23_SENT_MRG, w2 = R41_KEY23_SENT_MRG, w3 = R41_KEY23_SENT_MRG;
    U w4 = R41_KEY23_SENT_MRG, w5 = R41_KEY23_SENT_MRG, w6 = R41_KEY23_SENT_MRG, w7 = R41_KEY23_SENT_MRG;
    U t0 = 0u, t1 = 0u, t2 = 0u, t3 = 0u, t4 = 0u, t5 = 0u, t6 = 0u, prev_top = 0xffffffffu;
    #define PEEL_CHK(WV) ((U)(loi == (((WV) >> 1u) & R41_LO_MASK)) & (ti ^ ((WV) & 1u)))
    #define PEEL_1(OFF) do { \
        U vi = g_mrg_buf[(i << 2u) + (OFF)]; \
        U topi = vi >> 11u, invi = vi >> 24u, loi = (vi >> 1u) & R41_LO_MASK, ti = vi & 1u; \
        U tn = (U)(topi == prev_top); \
        U sb = (invi ^ 1u) & tn; \
        U hit = sb & PEEL_CHK(w0); \
        sb &= t0; hit |= sb & PEEL_CHK(w1); \
        sb &= t1; hit |= sb & PEEL_CHK(w2); \
        sb &= t2; hit |= sb & PEEL_CHK(w3); \
        sb &= t3; hit |= sb & PEEL_CHK(w4); \
        sb &= t4; hit |= sb & PEEL_CHK(w5); \
        sb &= t5; hit |= sb & PEEL_CHK(w6); \
        sb &= t6; hit |= sb & PEEL_CHK(w7); \
        if (hit) { \
            U _rc = r9k_hit_chk((vi >> 1u) & R41_K_MASK, cfp_io, cmatch_io, cf5_io); \
            if (_rc != 0u) { return _rc; } \
        } \
        w7=w6; w6=w5; w5=w4; w4=w3; w3=w2; w2=w1; w1=w0; w0=vi; \
        t6=t5; t5=t4; t4=t3; t3=t2; t2=t1; t1=t0; t0=tn; prev_top=topi; \
    } while (0)
    #define PEEL_8(B)  do { PEEL_1((B)+0u);PEEL_1((B)+1u);PEEL_1((B)+2u);PEEL_1((B)+3u);PEEL_1((B)+4u);PEEL_1((B)+5u);PEEL_1((B)+6u);PEEL_1((B)+7u); } while (0)
    for (i = 0u; i < 2048u; i = bool_inc_n(i, 12u)) { PEEL_1(0u);PEEL_1(1u);PEEL_1(2u);PEEL_1(3u); }
    #undef PEEL_CHK
    #undef PEEL_1
    return 0u;
}

static U phase2_online_r41(U k_stop) {
    u64 rhi = 0ULL, rlo = 0ULL, mh = 0ULL, ml = 0ULL;
    if (k_stop == 22u) { rhi = 567629707801ULL; rlo = 782994114815ULL; }
    else if (k_stop == 23u) { rhi = 556449278908ULL; rlo = 327133947047ULL; }
    else if (k_stop == 24u) { rhi = 545268850014ULL; rlo = 970785407056ULL; }
    else if (k_stop == 25u) { rhi = 534088421121ULL; rlo = 514925239288ULL; }
    else if (k_stop == 26u) { rhi = 522907992228ULL; rlo = 59065071520ULL; }
    else if (k_stop == 27u) { rhi = 511727563334ULL; rlo = 702716531529ULL; }
    else if (k_stop == 28u) { rhi = 500547134441ULL; rlo = 246856363761ULL; }
    else if (k_stop == 29u) { rhi = 489366705547ULL; rlo = 890507823769ULL; }
    else if (k_stop == 30u) { rhi = 478186276654ULL; rlo = 434647656002ULL; }
    else if (k_stop == 31u) { rhi = 467005847760ULL; rlo = 1078299116010ULL; }
    else if (k_stop == 32u) { rhi = 455825418867ULL; rlo = 622438948243ULL; }
    else if (k_stop == 33u) { rhi = 444644989974ULL; rlo = 166578780475ULL; }
    else if (k_stop == 34u) { rhi = 433464561080ULL; rlo = 810230240483ULL; }
    else if (k_stop == 35u) { rhi = 422284132187ULL; rlo = 354370072716ULL; }
    else if (k_stop == 36u) { rhi = 411103703293ULL; rlo = 998021532724ULL; }
    else if (k_stop == 37u) { rhi = 399923274400ULL; rlo = 542161364956ULL; }
    else if (k_stop == 38u) { rhi = 388742845507ULL; rlo = 86301197189ULL; }
    else if (k_stop == 39u) { rhi = 377562416613ULL; rlo = 729952657197ULL; }
    else if (k_stop == 40u) { rhi = 366381987720ULL; rlo = 274092489429ULL; }
    else { return 0u; }
    while (mh < rhi || (mh == rhi && ml < rlo)) {
        independent_uniform_random256(g_rnd);
        U c0 = g_rnd[0], c2 = g_rnd[1], c3 = g_rnd[2];
        U boff_mask = g_rnd[3] & 0x000fffffu, w14_hi = g_rnd[4] & 0xfff00000u;
        v10_init_b0_c1z(c0, c2, c3, g_b0_w);
        U cfp = 0u, cmatch = 0u, cf5 = 0u, batch_idx = 0u; g_p2_n_replay_m = 0u;
        do {
            U w14_b = w14_hi | (boff_mask ^ batch_idx);
            v10_update_b0_w14(g_b0_w, w14_b);
            v10_bh_t bh;
            v10_hoist_batch(g_b0_w, 0u, &bh);
            U _brc = phase2_run_batch(&bh, &cfp, &cmatch, &cf5);
            if (_brc == 1u) { return 1u; }
            if (_brc == 2u) { break; }
            batch_idx++;
        } while (batch_idx < (1u << 20u));
        ml++;
        if (ml == (1ULL << 40u)) { ml = 0ULL; mh++; }
    }
    return 0u;
}

#endif
U r41_v28_attack(void){
    _yf=0u; _0W=0u; g_p2_n_replay_m=0u; g_p1_dup_win=0u; g_p1_1x_win=0u; g_as_k_stop=R41_AS_K_STEPS; gbl_init_all();
    if(!preprocess_select_path_and_witness()) Y 0u;
    if(!_2c()) Y 0u;
    Y phase2_online_r41(g_as_k_stop);
}
```

## 10. (v38 -> v39 step, as filed in dd4e52f9; the figures below are that packages, Section 11 gives v40) Derivative note: `sha256_r41_v38` (`a747e0a9`) -> this package (v39), one counted change
- **Parent and credit:** `a747e0a9-78f9-46d6-8134-d77b7be3a0fa` (odinfree, `sha256_r41_v38`, `time_log2 = 111.010670892879`); lineage `7a39d4bd` (v37d), `658a5873` (v36d), `564eb5a6` (v35). All premises, heuristics, experiments, calibrations, panels and the stopping schedule (`THR[k]`, `P2_REM_MAC[k]`) are the parent's, unchanged. The parent's package was read as data and this package is the parent's own files with the edits below.
- **The change:** in `r41_v38.c` the function `u4_rebuild_full_eq14` (macro `_1U`, defined once, called once, inside the always-inline `_1F`, only on the `lazy_ok < 2` path) is declared `LN` (`noinline`) and the parent bills `CALL_RET = 1085 g` for its frame in row `p1_ring_f14_r` (cap `1617`). v39 declares it `AI` (`always_inline`), like its caller: one keyword, same 276,994 bytes and 3,399 lines. Its body gates are unchanged and still billed where they were; only the frame is gone, so `p1_ring_f14_r` cap `1617 -> 532` (`n = 25974777577` events, overshoot `80930202988` g unchanged, row total `42082145544997` -> `13899511873952`).
- **Consequences, recomputed with the parent's own relations:** `P1_PURE_W = 1559472550484570 -> 1531289916813525` (`-28182633671045` g/window); `G_P1_STEP = dW * P1_PURE_W = 2206529858048602211038003200000000000`; the schedule is held fixed, so `k * G_P1_STEP + P2_REM_MAC[k] * P2_PURE_M <= B_PURE_CAP` still holds at all 19 `k` with the new `B_PURE_CAP = 162630818001000000000000000000000000000` (`162630818001e27`, the smallest multiple of `1e27` that holds; binding `k = 22`, slack `190208111622312006023252988`); success probability is unchanged (same schedule, same enforced caps). `B_total = 163687240086557044971800197154601529142` (= parent `B_total - (B_PURE_CAP_parent - B_PURE_CAP)`; P1/P2 memory rows, `AS_CTRL` and `DC4` unchanged), `time_log2 = ceil12 log2(B_total / 62927) = 111.002817924853` (`-0.007853 b`), `preprocessing_log2 = 110.116358457222` (`40 * (G_P1_STEP + P1_MEM_W * dW)`).
- **Measured for this change (gcc 15.2.0, parent's flags plus `-Wno-maybe-uninitialized`, `x86_64` Linux):** `-O2` `.text` `633,332 -> 632,564 B`, summed stack usage `26,496 -> 26,360 B`; `-Os` `542,479` vs `543,205` B, stack `24,944` vs `25,080` B; the v38 rows reproduce the parent's gcc rows exactly. The other change is a function no longer emitted as a symbol (`u4_rebuild_full_eq14.constprop`).
- **NOT re-measured (stated, not assumed):** the 6 clang 21 rows (`arm64`, `x86_64` macOS, `x86_64` Linux; `-Os` and `-O2`) are the parent's values; the `+11,445 B` spare on Linux clang `-O2` is the parent's figure. The known-answer tests (`verify_r41_*.py`) do not involve this function and were not re-run. The `meta/*` logs named in the parent's text are the parent's.

## 11. Derivative note: `sha256_r41_v39` (`dd4e52f9-d26c-47c6-8a46-102244027c4f`, `time_log2 = 111.002817924853`) -> this package (v40), one more counted change
- **Parent and credit:** `dd4e52f9` (`sha256_r41_v39`, our `u4_rebuild_full_eq14` `LN -> AI` derivative of `a747e0a9`), and through it `a747e0a9` (odinfree `sha256_r41_v38`, `111.010670892879`), `7a39d4bd`, `658a5873`, `564eb5a6`. All premises, heuristics, experiments, calibrations, panels and the stopping schedule (`THR[k]`, `P2_REM_MAC[k]`) are unchanged.
- **The change:** `v26_adv_km` (3 call sites) is declared `LN` (`noinline`) in v39 and its `CALL_RET = 1085 g` frame is billed in row `p1_ring_pk6` (cap `5451 = fill(6) + 2*_K0(2250) + 2*_K2(2110) + CALL_RET(1085)`). v40 declares it `AI` (`always_inline`) like its callers: one keyword, same `276994` bytes and `3399` lines. Its body gates are unchanged; only the frame is removed: `p1_ring_pk6` cap `5451 -> 4366` (`n = 2054449500` events, overshoot `6401094854` g unchanged, row total `11205205319354` -> `8976127611854`).
- **Re-derived with the parent's relations, schedule fixed:** `P1_PURE_W = 1531289916813525 -> 1529060839106025` (`-2229077707500`); `G_P1_STEP = 2203317842829600256897843200000000000`; `B_PURE_CAP = 162560153666000000000000000000000000000` (`162560153666e27`, binding `k = 22`, slack `8251102705832006023252988`); `B_total = 163616575751557044971800197154601529142`; `time_log2 = 111.002194974051` (`-0.000620 b` vs v39); `preprocessing_log2 = 110.114263556416`. Success probability unchanged.
- **Measured (gcc 15.2.0, parent flags plus `-Wno-maybe-uninitialized`):** `-O2` `.text` `632,564 -> 635,252 B` (`+2,688`), summed stack `26,360 -> 25,584 B`; `-Os` `.text` `542,479 -> 554,386 B` (`+11,907`), stack `24,944 -> 24,552 B`. Also tried and rejected: `v26_adv_slow` `LN -> AI` (`.text` `+195,200 B` at `-O2`) and `w14_qft_flat` (`+81,152 B`).
- **NOT re-measured:** the 6 clang 21 memory rows (parent's values; Linux clang `-O2` spare `+11,445 B`), the known-answer tests, the parent's `meta/*` logs. Inlining `v26_adv_km` at 3 sites grows gcc `.text` by `2,688 B` at `-O2`; clang may differ, so the clang rows are the first check.
