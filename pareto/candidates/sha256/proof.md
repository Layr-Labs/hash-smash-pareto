# SHA-256 `R=40` `K86_128x512` `R1d` (`B5_K20`, ZERO-PRG, 128b `b0`, Dual-PRNG `H4/H5/H6`, `M=34,816`, `mem=20`)

## Summary & Security Domain
- **Bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total = 1715118170114598839038925043964306358`, **`time_log2 = 104.471245076199`** (`-2.662903 b` vs `#1` `5086f7cf` `107.134148`, `-4.490926 b` vs `f88b8365` `108.962171`, `+0.000001 b` vs `R1c` `e6bfac48`), `preprocessing_log2 = 101.625754483076`, `online_log2 = 104.255111732959`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Ordinary collision (ZERO PRG, fresh independent coins, 128-bit `b0`):** Distinct `B_0||M_L` and `B_0||M_R` + `PAD3` (`1024b`), standard IV, Davies-Meyer feed-forward. `ChaCha20-CTR`, `Kreyvium`, and `g_coin0..7` are deleted; `r40_k86_r1d_w1.c` calls `independent_uniform_random256()` (`0` gates) freshly per Phase-1 outer (storing `128b` `c0..c3` in `g_pay_c0..c3[34816]` for 1-outer replay, `0` RNG calls on recon) AND freshly per Phase-2 `b0` block (`w10=c3` telescoping gives **128-bit `b0`** with `w14=0x80000000u`, `(w14&0x1FFu)==0x000u != 0x1EAu`; `W[16..25]` bit-for-bit invariant, `W[26]` shifted by `+c3`, occupancy loss **`2.675e-3 -> 6.24e-13`**).
- **`R1d` upgrades over `R1c` (`VIP_ADVISORY_20`):** (1) **Catch 1 (`H4`):** fresh `calib_r40_h4_r1d.c` embedded verbatim in Appendix (`1,048,576` outers each under `SplitMix64` & `ChaCha20-CTR`, `0/2048` mismatch vs `w1_run_outer_128x512`) + live `f13` leaf-counting DFS in `verify_r40_h4_cube_f12.py` (`1,084` live outers, `2,176` leaves). (2) **Catch 2 (`H11` / `H-EXP-PRNG`):** independent RFC 8439 `ChaCha20-CTR` CSPRNG cross-checks (`centurion`, key `30f47ea3ef5a1396da37a4e8c6c5ecd17c1ca1995ee6cd621648b5ed25d9ee9f`, disjoint 96b nonces) on `H4`, `H5` (all 6 stages), and `H6` (all `8,192` cores, zero Weyl overlap) + live RFC 8439 KAT diagnostic in `verify_r40_stats_bounds.py`. (3) **Catch 3 (`128b b0`):** telescoping `b0.w[10]=c3`, `swh.c26=s0(b0.w[11])+b0.w[10]`, `+8 xor + 7 sub + 1 add`/sw (`+6.32e29 g`). (4) **Weyl-gap transparency:** `calib_r40_b5k20_holdout8192.c` (`567d34f4...`) has `1,281` `SplitMix64` core pairs with Weyl gap `< 2^16` (`min=12`); **`H6` now anchors primarily on the zero-overlap `ChaCha20-CTR` 8,192-core panel (`37e291b5...`)**, agreeing with `ecabc640...` to `0.07%`.
- **Exploratory framing:** `lane: "exploratory"`; `certificates/manifest.json` empty; all 6 scripts emit `message_a_hex=null, message_b_hex=null`. `H4`, `H5`, `H6`, `H8`, and `H11` remain disclosed exploratory heuristics.

## Gate-Ledger v3 Fixes & Exact Totals
1. `citation`: all `112` categories + `12` direct rows + `target_compressions` carry exact line+SHA-256 citations.
2. `w256_ab13`: zero `ab=13, w=256` rows (`g_r11_r10_union[36]` is `ab=6, w=256`; `p2_mem_r32_ab13` is `w=32`).
3. `target_compressions`: `break;` in `check_hit_draw_core` caps `compress40_reg <= 1`/hit (`3.81e-6` dup draw inside `2.0e-3` reserve).
4. `direct_components`: `12` rows (`p1_bool_kreyvium` removed).
5. `coverage`: explicit `2^64 = 18446744073709551616`-gate `preprocessing_path_witness_generation` row.
6. `p2_mem`: split into `a39`, `c128` (`4` reads/recon), `ef_hi` (`1664 B`), `ef_base`, `ef_lo` (8-bank sequential + guarded `P2_SUP_EF_LO_HI=67000000e18`). Global `a38` dedup loss `34,816/2^33 = 4.05e-6` (`KAT5: ncores=34816 ovf=0 cc_dups=0 sort_bad=0 coin_roundtrip_bad=0`).
- **Exact totals:** `categories (112) = 77065566923282095209426919658438582` + `direct (12) = 1638000188169316743829498124305867776` + `target_compressions (759000000000000000000000000 x 69058) = 52415022000000000000000000000000` = **`1715118170114598839038925043964306358`** (`128b b0` delta vs `R1c`: `+631916952214956933120000000000` = `+0.000001 b`).
- **Geometry:** `P1_G_WIN=292733975779082240` (`16,640x2^44`), `R40_G_MACRO=12070000000000` (`N_P2_SUP=11`), `BATCHES=1698701484448808960000000000`, `M_MAX=34816` (`8x4352`), `SORT_PAD=65536`, `EF_HI_CAP=8960`, `P1_MULT=345808975779082240`.
- **Shares:** `a3a_q6` `52.7054%`, `ce_w` `19.6157%`, `eq13_bs` `6.2828%`, `p1_ctrl` `6.1096%`, `oe_ctrl15` `5.6454%`, `p2_ctrl` `3.2502%`, `adj_a32` `1.3416%`, `ef_decode` `0.5346%`, `cats` `4.4933%`, `tc` `0.0031%`.
- **128-bit `b0` occupancy:** `N_b0 = 12.07e12 * 2^45 = 4.2468e26`, `alpha = N_b0/2^128 = 1.2480e-12`, duplicate-draw loss `1-(1-e^-alpha)/alpha = 6.240e-13` (vs `2.675e-3` at 96-bit). `nonuniform_advice_log2_bytes = 0`.

## Per-Line Direct Component Circuit Census (12 Rows; `p1_bool_kreyvium` Removed)
| ID | Formula | Multiplier | Total Gates | C Anchor |
|---|---|---:|---:|---|
| `p1_bool_eq13_bs` | Winner-1 `B5_K20` (`273,170 g/o` WC) + `912`-chunk `eq12_direct` (`471,936 g`) | `P1_MULT` | `107756858575010534586239687970508800` | `w1_run_outer_128x512` |
| `p1_bool_p1_caps_inc` | Loop counters + LFSR12 `B_det` guards (`b11=36.0/o`, `b13=287.9/o`) | `P1_MULT` | `315125553455311986088309319270400` | `LFSR12_TICK` |
| `p2_bool_a3a_q6_32b` | `v10 MODE=3` (`128b b0`, `w14=0x80000000`, `2,078,700 g/64dr`) | `1698701484448808960000000000` | `903959238585277231398912000000000000` | `r40_v10_gen_batch_draws` |
| `p2_bool_ce_w_4b` | `CAS(18,32)=179 g`: `(758783 + 8*43457)*179` | `1698701484448808960000000000` | `336432213343617976903925760000000000` | `r40_ce_oddeven_merge_asc` |
| `p2_bool_oe_ctrl15` | `ADD15+UCMP15=127 g` (retained `56,999,515 g/batch`) | `1698701484448808960000000000` | `96825162442063637496463360000000000` | `r40_ce_oddeven_sort_16384_asc` |
| `p2_bool_adj_a32` | `adj_m=6` DAG (`213 g/slot`, `8*(7295*213+175)`) + `draw_t8`/`break;` | `1698701484448808960000000000`+`TC` | `23010547113786348895436800000000000` | `check_hit_draw_core` |
| `p2_bool_ef_decode` | `13312` bit-steps x `48 g` x `8` ch + `check_hit` re-scan | `1698701484448808960000000000`+`TC` | `9168418621817297232199680000000000` | `decode_ef_chunk` |
| `p1_ctrl_wb_frame_direct` | Class-77 Phase-1 `dc/wb/frame` mux | `P1_MULT` | `104787315771141669634729403306536960` | `close_f12_inner` |
| `p2_ctrl_wb_frame_direct` | Class-77/78/94 Phase-2 `dc/wb/frame` mux (`32,816,423 g/batch`) | `1698701484448808960000000000` | `55745308163101521126359040000000000` | `phase2_online_p2` |
| `top_level_dispatcher` | `r40_k86_r1d_entry` + sort + pad + EF pack | `1` | `10000000000` | `r40_k86_r1d_entry` |
| `preprocessing_path_witness_generation` | Explicit `2^64` coverage row (runtime + offline GF(2) + panels `<2^48`) | `1` | `18446744073709551616` | `preprocess_select_path_and_witness` |
| `p2_out_w_stores_direct` | Class-94 output stores (`851,552 g/call`) | `11*4825000000000000` | `45196122400000000000000` | `confirm_full_collision` |

## Category Statement & Memory-Region Mapping Census
Every category row (112 rows) cites its census row below plus exact C line(s). Zero `ab=13, w=256` rows remain.
- `C_P1_INT`: Phase-1 per-window `int32`/`int64` (`w1_run_outer_128x512`, `phase1_run_one_outer`, `phase1_run_window`); `P1_MULT=345808975779082240`.
- `C_P1S_INT`: Phase-1 super-window `int32`/`int64` (`extract_f12_bitslice_direct`, `extract_lsbeq_fiber`, `scan_ch_s0_all`, `close_f12_inner`); `N_P1_SUP=16640`.
- `C_P1S_MEM_U`: `g_r11_r10_union[36]` (`ab=6, w=256`) and `g_s3_union[32]` (`ab=5` billed at `ab=6`). Caps: `I12=32, I11=128, I10=128, W9=128, W8=64, W7=64`.
- `C_P1S_MEM`: `g_ext_reach`/`g_ext_valid` (`u64, ab=5`), `g_f6_vnext` (`u32, ab=5`), `g_ext_stk_su`/`g_f6_stk_su` (`u8, ab=5`), GF/scratch (`ab=4, ab=11`).
- `C_P1S_HAS`: `p1_has_core` scans `<= 34816` of `g_ef_lo` & `g_scr.p1_a38_hi` (`w=16, ab=16`, `69632` reads/`r5`).
- `C_P1S_STORE`: `p1_store_core` writes `g_ef_lo`/`p1_a38_hi` (`2 w16_ab16`) and `g_pay_a39`/`c0..c3` (`5 w32_ab16`).
- `C_P1_SORT`: `phase1_sort_and_pack_ef` / `ce_core_asc`: `SORT_PAD=65536`, `M=34816`, `2,082,819` CAS (`10 r32+10 w32 ab=16`) + golden-ratio pad.
- `C_P2_INT`: Phase-2 per-macro `int32`/`int64` (`R40_G_MACRO=12070000000000` x `2^45` sw), incl. `128b b0` telescoping (`+8 xor, +7 sub, +1 add`/sw = `+631916952214956933120000000000` g vs `R1c`).
- `C_P2S_INT`: Phase-2 recon super-macro `int32`/`int64` (`N_P2_SUP=11`; upper bound for 1-outer replay).
- `C_P2S_G1`: `confirm_full_collision` capped at `11*4825000000000000`.
- `C_P2_CHECK_HIT`: `check_hit_draw_core` (`break;` caps `comp40<=1`/hit; `g_pay_a39`, `ef_hi/base/lo` capped `67000000e18`/sup; `cc=0` headroom: `ef_lo 2.994x`, `a32_hit 2.509x`, `a32_pair 1.0072x`, `G1 1.0083x`).
- `C_P2_RECON`: `reconstruct_and_confirm_core` reads `g_pay_c0..c3` (`4 r32_ab16`/`G1`) + 1-outer replay (`0` RNG).
- `C_P2_RUN_CHUNK`: `run_chunk_p2` `p2_mem_r32_ab13` reads `g_scr.p2.mrg_k[7296]` (`w=32, ab=13`).
- `C_P2_EF_READ`: `decode_ef_chunk` sequential 8-bank (`ab=3`): `1664` `ef_hi`, `4352` `ef_lo`, `1` `ef_base`.

## Freestanding Builds (`ironpillar` GCC `15.2.0` + Apple clang `21.0.0`), `nm -u`, and `PEAK_RAM <= 1,048,576 B`
Flags: `-std=c99 -ffreestanding -fno-builtin -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -Wframe-larger-than=4096 -fstack-usage` (`0` warnings/errors).
- `ironpillar` Linux `x86_64` `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`nm -u`: `U independent_uniform_random256` only):
  - `-Os`: `text=93,044 B`, `data=8 B`, `bss=894,696 B`, `dec=987,748 B`, `SUM_ALL_FRAMES=12,176 B` (max `w1_run_outer_128x512=1,520 B`) -> **`<= 999,924 B`** (**`48,652 B` spare**).
  - `-O2`: `text=106,097 B`, `data=8 B`, `bss=894,696 B`, `dec=1,000,801 B`, `SUM_ALL_FRAMES=12,304 B` (max `1,536 B`) -> **`<= 1,013,105 B`** (**`35,471 B` spare**; deepest real chain `~6.1 KiB` -> `~41.6 KiB` spare).
- Apple clang `21.0.0` `arm64` (`nm -u`: `_independent_uniform_random256` only): `-Os dec=977,240 + 14,032 = 991,272 B` (`57,304 B` spare); `-O2 dec=987,768 + 14,128 = 1,001,896 B` (`46,680 B` spare).
- Host `kat_r1d.c` (`fails=0`): `KAT1 preprocess=1 bind=1`, `KAT2 p1_dom_bad=0 p2_dom_bad=0 p2_rng_calls=64`, **`KAT3 tele_128b_200_bad=0 w26_shift_bad=0 w10_eq_c3=200/200`**, `KAT4 unpack_mask_bad=0`, `KAT5 ncores=34816 ovf=0 cc_dups=0 sort_bad=0 coin_roundtrip_bad=0`, `KAT6 oe_back_4352_2944_bad=0`, `KAT7 recon_rng_calls=0`, `KAT8 v10_gen_batch_draws_128b_b0=16384/16384 bad=0`.

## Dual-PRNG Offline Cross-Checks (`centurion` 128C: `SplitMix64` vs RFC 8439 `ChaCha20-CTR`, `H11`)
OS entropy key `30f47ea3ef5a1396da37a4e8c6c5ecd17c1ca1995ee6cd621648b5ed25d9ee9f`, `chacha20_prng.h` SHA-256 `9bd76a7baf21923fb755106302f2b5d99f85ab2590403a2129262a8d1dc1d6b5` (Sec 2.3.2 KAT verified), strictly disjoint 96b nonces `(panel, hi, lo)`. Note: these offline PRNGs apply **only** to `H4/H5/H6` calibration; `r40_k86_r1d_w1.c` itself uses zero-PRG `independent_uniform_random256()`. All CIs/bootstrap bounds below are model-conditional diagnostic intervals, not unconditional guarantees on the fixed SHA-256 target.

### `H4` Yield Calibration (`calib_r40_h4_r1d.c`, SHA-256 `d05f4d237acb0b43bbd774febf296de484a423fa6acb9c7c1f953412d2d75b08`, Verbatim in Appendix)
- Verified `0/2,048` mismatches (`3,828` `f13` leaves) vs `r40_k86_r1d_w1.c` `w1_run_outer_128x512`. `eq12/f13 ~ 2^-22`, so `0..1` `eq12` hits per `1,048,576` outers matches expectation.
| PRNG | Panel | `N` outers | `f13` leaves | `f13/o` | `sd` | `99% CI` | `eq12` |
|---|---:|---:|---:|---:|---:|---|---:|
| `SplitMix64` | `11` | `1,048,576` | `2,103,325` | `2.00589` | `10.053` | `[1.98060, 2.03118]` | `1` |
| `ChaCha20-CTR` | `12` | `1,048,576` | `2,096,661` | `1.99953` | `9.572` | `[1.97545, 2.02361]` | `0` |
- Agreement: **`0.32%`** (`0.00636/o`, overlapping 99% CIs); both exceed `e7cd0b90`'s `1.9760/o` (`LCB 1.96895/o`). Charged yield after `rho_w=0.940` (`2^-82.980`) retains `+0.328 b` slack vs conservative link product (`2^-82.652`). Live `verify_r40_h4_cube_f12.py` executes the exact DFS on `1,084` outers (`2,176` `f13` leaves, `2.0074/o`).

### `H5` 6-Stage Closure Calibration (`SplitMix64` Full-`2^32` vs `ChaCha20-CTR` `panel=13`)
Refutes `Poisson(1)` at every stage (`E_SB[M]=2.36..23.61`). `xcheck_r40_h5_cc20.c` SHA-256 `fb6fc42674e15e225e86fbbdba5157fe2ee56c4826f3cc6a1b74d01c5fa0426e`. `SplitMix64` sources (`b0d0a344...`, `c6608609...`) are embedded verbatim in Appendix.
| Stage | Cap | `SM64 n / E_SB[M] / pt / b999` | `CC20 n / E_SB[M] / pt / b999` | Notes |
|---|---:|---|---|---|
| `eq12` | `32` | `4096 / 2.41 / 1.00000 / 1.00000` | `4096 / 2.36 / 1.0000 / 1.0000` | `CC20 zero=0, max=28` |
| `eq11` | `128` | `1024 / 16.86 / 0.99612 / 0.99190` | `1024 / 18.39 / 0.9955 / 0.9904` | `SM64 zero=1 (0); CC20 zero=0` |
| `eq10` | `128` | `1024 / 17.32 / 0.99740 / 0.99270` | `1024 / 16.91 / 0.9982 / 0.9956` | `CC20 zero=2, max=256` |
| `W[9]` | `128` | `1024 / >=23.61 / 0.98612 / 0.97670` | `512 / 18.70 / 0.9953 / 0.9877` | `CC20 max=512` |
| `W[8]` | `64` | `1024 / >=6.15 / 0.99854 / 0.99528` | `512 / 5.54 / 0.9996 / 0.9980` | `CC20 max=81` |
| `W[7]` | `64` | `1024 / >=5.68 / 0.99982 / 0.99939` | `512 / 5.43 / 1.0000 / 1.0000` | `CC20 max=61` |
| **Product** | -- | **`pt=0.97813 / b999=0.95659`** | **`pt=0.98864 / b999=0.97197`** | **Charged `rho_w=0.940`** |

### `H6` Holdout Panel & `H8` Arrivals (`M=34,816`, `R40_G_MACRO=12.07e12`, `RESERVE=2.0e-3`)
- **Primary `H6` panel — RFC 8439 `ChaCha20-CTR` (ZERO Weyl overlap):** `xcheck_r40_h6_cc20.c` (`78f21455443576f3a726e40461c756263b1f7bddc3cc1027b3f4598e43bab074`), CSV `holdout8192_r40_cc20.csv` (**SHA-256 `37e291b52db7bf53932c3a6be8ca5f6e3ab132a8190ddd26f551800c35f6d1d9`**), `panel=14`, `N=8,192` (`2,048`/did), `N17=2^22`, `N20=2^11`, `C=2.0e-5` (`458/8,192` clipped), `mean*2^39=2047.93`, `F_25=32,727/262,135=0.12485` (`0.12%` below `0.125`).
- **Cross-check & Weyl-gap disclosure (`SplitMix64`):** `calib_r40_b5k20_holdout8192.c` (`567d34f4...`, untouched; stale `100000` comment vs code `200000`, `MINOR-3`), CSV `ecabc640c66a876771c4c42a9da9ba8c05e9c2863173d446b76ecbc1be35c46b` (`449/8,192` clipped, `mean*2^39=2049.73`, `F_25=0.124460`, `pool99=1.169295e-5`, **`0.07%`** from `ChaCha20` `1.168467e-5`). Weyl-gap audit found `1,281/8,192` `SplitMix64` core seed pairs with Weyl-step distance `< 2^16` (`min=12`) because `TAG=0x20261229c7000000` XORs onto `(ci+1)*G`. For that reason **`H6` anchors primarily on `ChaCha20-CTR` (`37e291b5...`)**, which has strictly disjoint 96-bit nonces and zero stream overlap.
- **Scaling & reserve (`H8`):** `s=12.07/7.15=1.688112`, concave `SECANT_FAC=1.688100`. Under `g_w1_stop=1u`, `LAM_EFF=33,742.6068` (`5.843 sigma` below `34,816`, tail `4.599e-8`). `RESERVE=2.0e-3` covers `128b b0` occupancy loss (`6.240e-13`) + all caps (`< 1e-4`), leaving `> 1.9e-3` spare. `panel_288` (`1794.59`) sits `12.37%` below `ChaCha20` `2047.93` (`12.45%` below `SM64` `2049.73`).
- **Diagnostic clarity (`MAJOR-1`/`2`, `MINOR-4`/`5`):** `verify_r40_stats_bounds.py` runs separate non-composed Segment A (`n17=512`, `1<=h19<=45` on all 256 trials) and Segment B (`r=20..26` adaptive `seek()` + `1<=f25_hits<=36` on `128` draws at `ti=0`). `verify_r40_fips_chain.py` labels `dS_4/dS_40/PAD3` as prob-1 consequences of verified `dw` and tracks `w17_w21_flips==0`.

| Panel / Estimator (`ChaCha20-CTR` primary) | `n` | `clip` | `sum_Y` | `var_Y` | `g_LCB (7.15e12)` | `p_succ (12.07e12, -2.0e-3)` |
|---|---:|---:|---:|---:|---:|---:|
| `did=0` (`cBonf99`, `d=0.0025`) | `2,048` | `124` | `2.4593779049194797e-02` | `1.9219629910601171e-11` | `1.150208e-05` | **`0.478581`** |
| `did=1` (`cBonf99`, `d=0.0025`) | `2,048` | `108` | `2.4297076928407445e-02` | `1.8883405866459250e-11` | `1.136032e-05` | **`0.474395`** |
| `did=2` (`cBonf99`, `d=0.0025`, worst) | `2,048` | `110` | `2.4053756359265155e-02` | `1.8792308517399956e-11` | `1.124236e-05` | **`0.470905`** |
| `did=3` (`cBonf99`, `d=0.0025`) | `2,048` | `116` | `2.4310906657272330e-02` | `1.9474948604787756e-11` | `1.136161e-05` | **`0.474434`** |
| Pooled `CC20` (`cEB99`, `d=0.01`) | `8,192` | `458` | `9.7255518994136619e-02` | `1.9094301624807884e-11` | `1.168467e-05` | **`0.484019`** |
| Pooled `CC20` (`cEB999`, `d=0.001`) | `8,192` | `458` | `9.7255518994136619e-02` | `1.9094301624807884e-11` | `1.164047e-05` | **`0.482723`** |
| `0.875x` / `0.800x` worst `CC20` `cBonf99` | -- | -- | -- | -- | `9.837e-6` / `8.994e-6` | **`0.426978` / `0.398884`** |
| `SM64` `ecabc640` `cEB99` (`0.07%` diff) | `8,192` | `449` | `9.7333662948951377e-02` | `1.9400053273377138e-11` | `1.169295e-05` | **`0.484264`** |
| `panel_288` (`d=0.001`, CSV `9eebc5a7...`) | `288` | `0` | `3.0528180856522883e-03` | `9.3185098044244723e-13` | `9.142363e-06` | **`0.403929`** |

## Standalone Freestanding C99 Source (`r40_k86_r1d_w1.c`)
SHA-256: `f2f1bf5f535a54a9875dc8793bc5cd1db329a1afc7e70ecd4858feb60c9f52b8` (238770 bytes, 4040 lines)
```c
/*
 * Standalone freestanding C99 engine: R=40 K86_128x512 R1c (mem=20, ZERO PRG)
 * Fresh independent_uniform_random256() per P1 outer AND per P2 b0 block (0 gates).
 * Upgrades vs R1b: PRG stream ciphers removed completely; exact 16 B outer coin (c0..c3)
 * stored per retained core so Phase-2 reconstruct_and_confirm_core replays 1 outer
 * deterministically (zero RNG call during recon). H5 caps (I12=32,I11=128,I10=128,W9=128,W8=64,W7=64),
 * check_hit_draw_core break; (<=1 comp/hit), a38-unique p1_has_core + golden-ratio pad (0 cc hits).
 * Winner-1 pure-scalar 0-table 0-BSS P1 + B5_K20 (128 free bits [10,24,10,26,28,30])
 * M=34816 (8x4352, 128b outer coin c0..c3 + 32b a39 + EF a38)
 * r40_k86_p2_v10.c.inc (MODE=3, C27Z=0, W14_FIXED=1, strict b0.w[14]=0x80000000u, 96b counter space)
 * r40_k86_ce_v2.c.inc (B=16384, WD=2944, hp=448, k_sort=18, k_mrg=18, front=0, compact=0, adj_m=6 trans, t=8b)
 * A16_M=0x9e3abeccu, E16_M=0xe1796865u, ca0=0x82d6288du, ce0=0xc614d226u, fac_s=0.92
 */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define P1_SUPER_WINS 17592186044416ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
#define P1_WIN_SUBWINS 16u
#define P1_WIN_BLOCKS 16u
/* Per-block (2^32 outers, LFSR12 period 4095) deterministic Winner-1 caps (>= 1.13x on B5_K20: b11=31.85/o, b13=254.69/o!) */
#define P1_W1_CAP_B11_HI 0x02400000u
#define P1_W1_CAP_B13_HI 0x12000000u
#define P1_CAP_F13_WIN 2500000000000ULL
#define P1_CAP_F12_BW 1000000000u
#define SUP_RADIX 1000000000000000000ULL
#define P1_SUP_EQ12_HI 165ULL
#define P1_SUP_EXT11 400000000000000000ULL
#define P1_SUP_BW_EQ10 120000000000000000ULL
#define P1_SUP_EQ10 8000000000000000ULL
#define P1_SUP_S3_CALLS 300000000000000000ULL
#define P1_SUP_CHEQ2 20000000000000000ULL
#define P1_SUP_R5 20000000000000000ULL
#define P2_SUP_RADIX 1000000000000000000ULL
#define P2_SUP_RECON_E12_HI 80000ULL
#define P2_SUP_RECON_F12_HI 80000ULL
#define P2_SUP_RECON_E11_HI 800ULL
#define P2_SUP_RECON_B10_HI 400ULL
#define P2_SUP_RECON_E10_HI 80ULL
#define P2_SUP_RECON_S3C_HI 2000ULL
#define P2_SUP_RECON_CH2_HI 125ULL
#define P2_SUP_RECON_R5_HI 125ULL
#define P2_SUP_A32_HIT_HI 69000000ULL
#define P2_SUP_A32_PAIR_HI 20660000ULL
#define P2_SUP_G1_CAP 4820000000000000ULL
#define P2_SUP_EF_LO_HI 67000000ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)
#define LFSR12_TICK(lo12, hi) do { u32 _fb=((lo12)^((lo12)>>6u)^((lo12)>>8u)^((lo12)>>11u))&1u; (lo12)=((lo12)>>1u)|(_fb<<11u); if((lo12)==1u) (hi)++; } while(0)

#ifndef P1_CAP_I12
#define P1_CAP_I12 32u
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11 128u
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10 128u
#endif
#ifndef P1_S3_CAP_W9
#define P1_S3_CAP_W9 128u
#endif
#ifndef P1_S3_CAP_W8
#define P1_S3_CAP_W8 64u
#endif
#ifndef P1_S3_CAP_W7
#define P1_S3_CAP_W7 64u
#endif
#ifndef P1_S3_BTUP
#define P1_S3_BTUP 64u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 41943040u
#define P1_S3_TOT_LEAVES 6400000u
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP 33554432u
#define P1_W6_DFS_ITERS 207692544u
#endif

/* Phase-2 geometry: kp=0, 4 batches x 16384 draws/sw, 8 chunks x 4352 = 34816 cores */
#define R40_BATCH_DRAWS 16384u
#define R40_CORE_CHUNKS 8u
#define R40_CHUNK_CORES 4352u
#define R40_WIN_CHUNK_D 2944u
#define R40_MRG_ACTIVE 7296u
#define R40_MRG_VOFF 3840u
#define R40_MRG_VTOT 11136u
#define R40_MAX_CORES 34816u
#define R40_SORT_PAD 65536u
#define R40_EF_HI_CAP 8960u
#define R40_EF_HI_BYTES 1664u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x0410000000000000ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#define R40_G_MACRO_LO 0x00000AFA440FFC00ULL
#endif

extern void independent_uniform_random256(u32 out[8]);

#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K40_0 0x428a2f98u
#define SHA256_K40_1 0x71374491u
#define SHA256_K40_2 0xb5c0fbcfu
#define SHA256_K40_3 0xe9b5dba5u
#define SHA256_K40_4 0x3956c25bu
#define SHA256_K40_5 0x59f111f1u
#define SHA256_K40_6 0x923f82a4u
#define SHA256_K40_7 0xab1c5ed5u
#define SHA256_K40_8 0xd807aa98u
#define SHA256_K40_9 0x12835b01u
#define SHA256_K40_10 0x243185beu
#define SHA256_K40_11 0x550c7dc3u
#define SHA256_K40_12 0x72be5d74u
#define SHA256_K40_13 0x80deb1feu
#define SHA256_K40_14 0x9bdc06a7u
#define SHA256_K40_15 0xc19bf174u
#define SHA256_K40_16 0xe49b69c1u
#define SHA256_K40_17 0xefbe4786u
#define SHA256_K40_18 0x0fc19dc6u
#define SHA256_K40_19 0x240ca1ccu
#define SHA256_K40_20 0x2de92c6fu
#define SHA256_K40_21 0x4a7484aau
#define SHA256_K40_22 0x5cb0a9dcu
#define SHA256_K40_23 0x76f988dau
#define SHA256_K40_24 0x983e5152u
#define SHA256_K40_25 0xa831c66du
#define SHA256_K40_26 0xb00327c8u
#define SHA256_K40_27 0xbf597fc7u
#define SHA256_K40_28 0xc6e00bf3u
#define SHA256_K40_29 0xd5a79147u
#define SHA256_K40_30 0x06ca6351u
#define SHA256_K40_31 0x14292967u
#define SHA256_K40_32 0x27b70a85u
#define SHA256_K40_33 0x2e1b2138u
#define SHA256_K40_34 0x4d2c6dfcu
#define SHA256_K40_35 0x53380d13u
#define SHA256_K40_36 0x650a7354u
#define SHA256_K40_37 0x766a0abbu
#define SHA256_K40_38 0x81c2c92eu
#define SHA256_K40_39 0x92722c85u
#define B31_DK 0x80000000u

/* K86_128x512 exact constants */
#define K86_DW15  0xf0ffe000u
#define K86_DW14  0x0a020000u
#define K86_DW10  0x14044aa8u
#define K86_DW4_R 0x8013bf80u
#define K86_DW13_R 0x7fec4080u
#define K86_W15_L 0xb0577440u
#define K86_X12   0x676597b4u
#define K86_X13   0x8014c080u
#define K86_X14   0x1e020000u
#define K86_A16_M 0x9e3abeccu
#define K86_E16_M 0xe1796865u
#define K86_D11_0 0xffdfb000u
#define K86_D11_1 0x00205000u
#define K86_D11_2 0xffe05000u
#define K86_D11_3 0x001fb000u
#define K86_W16_0 0x23c28417u
#define K86_W16_1 0x23828515u
#define K86_W16_2 0x23828415u
#define K86_W16_3 0x23c28517u
#define K86_K6_0  0x00000080u
#define K86_K6_1  0x00000400u
#define K86_K6_2  0x00001000u
#define K86_K6_3  0x00010000u
#define K86_K6_4  0x00800010u
#define K86_K6_5  0x40200004u
#define K86_F14_B13 0x00002000u
#define K86_F14_B18 0x00040000u
#define K86_CORE_XA 0xa2140240u
#define K86_CORE_ME4_2Q 0x200c2000u
#define K86_CORE_VE4_2Q 0x20040000u
#define K86_CORE_M_A19 0x22140240u
#define K86_CORE_A1_19 0x02000040u
#define K86_CORE_A2_19 0x20140200u
#define K86_CORE_M_E20 0x00082200u
#define K86_CORE_E1_20 0x00000200u
#define K86_CORE_E2_20 0x00082000u
#define K86_CORE_M_E19 0x20040200u
#define K86_CORE_E1_19 0x20040200u
#define K86_CORE_DE18 0x7ffffe00u
#define K86_CORE_DE18_XOR 0x80000200u
#define K86_CG_M0 0x58a95c95u
#define K86_CG_V0 0x10095c01u
#define K86_CG_M1 0x40010000u
#define K86_CG_V1 0x00010000u
#define K86_CG_M2 0x56b59dbcu
#define K86_CG_V2 0x14111d08u
#define K86_CG_M3 0x40011000u
#define K86_CG_V3 0x40001000u
#define K86_CG_M4 0x40011200u
#define K86_CG_V4 0x40000200u
#define K86_CG_M5 0x40010000u
#define K86_CG_V5 0x00000000u
#define K86_PM0 0xfabd5ed5u
#define K86_PM1 0x62150240u
#define K86_PM2 0x56bdbfbcu
#define K86_PM3 0x60051200u
#define K86_PM4 0x40011200u
#define K86_PM5 0x40010000u
#define K86_PV0 0xb21d5e41u
#define K86_PV1 0x02010040u
#define K86_PV2 0x14111f08u
#define K86_PV3 0x60041200u
#define K86_PV4 0x40000200u
#define K86_PV5 0x00000000u
#define PREPROC_P5_RING 256u

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
typedef struct { u32 v[8];} blk8_u32_t;
_Static_assert(sizeof(blk8_u32_t)==32u,"blk8_u32_t must be 32 B");
typedef struct {
u32 AL8,AR8,AL7,AR7,AL6,AR6;u32 EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 T1_8_Lb,T1_8_Rb,CE8_Lb,CE8_Rb;u32 EL9_b,ER9_b;u32 c0,c1,c2,c3;u32 w13,w12,i12,d12,p5,t9,did,m4;
} f12_surv_t;
typedef struct { u32 ok,A0,B0;} ver_res_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
typedef struct { u32 p0,p1,p2,p3;} core128_t;
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
typedef struct { u32 ok;state8_t s4;blk16_t wl,wr;u32 A0,B0;} recon_res_t;
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;} eq_words_t;
typedef struct {
eq_words_t w;u32 i_A15,i_AL14,i_EL15,i_EL14,i_ER13,i_AL13;u32 d_st12,d_cr1,d_cr2,d_wlo12,d_t12,d_c11,d_mode,d_A0,d_B0;
u32 d_p5,d_did_flt,d_m4_flt,d_p0,d_t8,d_rd,d_dp;
u32 h_EL10_b,h_ER10_b,h_T10L_b,h_T10R_b,h_T9L_b,h_T9R_b,h_EL9_b,h_ER9_b,h_EL12,h_ER12;
u32 AL8,AR8,AL7,AR7,AL6,AR6,EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 s0_AL7,s0_AR7,s1_EL11,s1_ER11,EL9_b1,ER9_b1;u32 c0,c1,c2,c3;
} eq13_hi_ctx_t;
typedef struct { u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;u32 pv,rhs; } pp_gf32_t;

static pp_gf32_t g_pp_gf;
static u32 g_pp_vm,g_pp_vv;
static u32 g_pre_rm_ref;
static u32 g_pre_w16_0,g_pre_w16_1,g_pre_w16_2,g_pre_w16_3;
static u32 g_pre_d11_0,g_pre_d11_1,g_pre_d11_2,g_pre_d11_3;
static u32 g_pre_w15_l,g_pre_w4_ref,g_pre_w5_ref;
static u32 g_pre_dw15,g_pre_dw14,g_pre_dw10,g_pre_dw4_r;
static u32 g_pre_f12_vm,g_pre_core_xa,g_pre_core_me4_2q,g_pre_core_ve4_2q;
static u32 g_pre_core_m_a19,g_pre_core_a1_19,g_pre_core_a2_19;
static u32 g_pre_core_m_e20,g_pre_core_e1_20,g_pre_core_e2_20;
static u32 g_pre_core_m_e19,g_pre_core_e1_19,g_pre_core_de18,g_pre_core_de18_xor;
static u32 g_pre_cg25_mask_u0,g_pre_cg25_val_u0,g_pre_cg25_mask_u2,g_pre_cg25_val_u2,g_pre_cg25_mask_u4;
static u32 g_pre_k6_0,g_pre_k6_1,g_pre_k6_2,g_pre_k6_3,g_pre_k6_4,g_pre_k6_5;
static u32 g_pre_u0_keep,g_pre_u0_set,g_pre_m_a19_inv,g_pre_u2_keep,g_pre_m_e19_inv;
static u32 g_pre_kw15l,g_pre_kw15r;

static f12_surv_t g_surv_f12;
static eq_words_t g_eq12_w;
static recon_res_t g_recon_tmp;
/* Zero-copy EF core store: exact 128b outer coin (c0..c3) + 32b a39 + EF a38 (zero PRG!) */
static u32 g_pay_a39[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_c0[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_c1[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_c2[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_c3[R40_MAX_CORES] __attribute__((aligned(32)));
static u16 g_ef_lo[R40_MAX_CORES] __attribute__((aligned(32)));
static u8  g_ef_hi[R40_CORE_CHUNKS][R40_EF_HI_BYTES] __attribute__((aligned(32)));
static u16 g_ef_base[R40_CORE_CHUNKS] __attribute__((aligned(16)));
static u32 g_ncores=0u;
static u32 g_ef_hi_ovf=0u;

/* Disjoint Phase-1 / Phase-2 scratch union */
static union {
  struct {
    u32 draw_k[R40_BATCH_DRAWS];
    u8  draw_t8[R40_BATCH_DRAWS];
    u32 mrg_k[R40_MRG_ACTIVE];
  } p2;
  u16 p1_a38_hi[R40_MAX_CORES];
} g_scr __attribute__((aligned(32)));

static blk8_u32_t g_r11_r10_union[36] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[32] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL;
static u32 g_win_f12=0u;
static u32 g_w1_b11_l12=1u,g_w1_b11_hi=0u,g_w1_b13_l12=1u,g_w1_b13_hi=0u;
static u32 g_w1_stop=0u;
static u64 g_sup_eq12_lo=0ULL,g_sup_eq12_hi=0ULL,g_sup_ext11=0ULL,g_sup_bw_eq10=0ULL;
static u64 g_sup_eq10=0ULL,g_sup_s3_calls=0ULL,g_sup_cheq2=0ULL,g_sup_r5=0ULL;
static u64 g_p2s_e12_lo=0ULL,g_p2s_e12_hi=0ULL,g_p2s_f12_lo=0ULL,g_p2s_f12_hi=0ULL;
static u64 g_p2s_e11_lo=0ULL,g_p2s_e11_hi=0ULL,g_p2s_b10_lo=0ULL,g_p2s_b10_hi=0ULL;
static u64 g_p2s_e10_lo=0ULL,g_p2s_e10_hi=0ULL,g_p2s_s3c_lo=0ULL,g_p2s_s3c_hi=0ULL;
static u64 g_p2s_ch2_lo=0ULL,g_p2s_ch2_hi=0ULL,g_p2s_r5_lo=0ULL,g_p2s_r5_hi=0ULL;
static u64 g_p2s_a32_hit_lo=0ULL,g_p2s_a32_hit_hi=0ULL;
static u64 g_p2s_a32_pair_lo=0ULL,g_p2s_a32_pair_hi=0ULL;
static u64 g_p2s_ef_lo_lo=0ULL,g_p2s_ef_lo_hi=0ULL;
static u64 g_p2s_g1=0ULL;
static blk16_t g_recon_b0;
static state8_t g_recon_cv1;
u8 g_r40_out_m0[128];u8 g_r40_out_m1[128];u32 g_r40_found=0u;

ALWAYS_INLINE u32 ror1(u32 x){ return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rol1(u32 x){ return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){ return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){ return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){ return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){ return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){ return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){ return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){ return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){ return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 k86_d11_at(u32 did){ return (did&2u)?((did&1u)?g_pre_d11_3:g_pre_d11_2):((did&1u)?g_pre_d11_1:g_pre_d11_0);}
ALWAYS_INLINE u32 k86_w16_at(u32 did){ return (did&2u)?((did&1u)?g_pre_w16_3:g_pre_w16_2):((did&1u)?g_pre_w16_1:g_pre_w16_0);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x,u32 idx){
x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;
return x&1u;
}
LOCAL_NOINLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
w.v[0]=(lane==0u)?val:w.v[0];w.v[1]=(lane==1u)?val:w.v[1];w.v[2]=(lane==2u)?val:w.v[2];w.v[3]=(lane==3u)?val:w.v[3];w.v[4]=(lane==4u)?val:w.v[4];w.v[5]=(lane==5u)?val:w.v[5];w.v[6]=(lane==6u)?val:w.v[6];w.v[7]=(lane==7u)?val:w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx){ u32 w=(idx>>3u); if(w>=36u) w=35u; return sel8_u32(g_r11_r10_union[w],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u); if(w>=36u) return; g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx){ return sel8_u32(g_s3_union[(idx>>3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}

LOCAL_NOINLINE u32 p1_has_core(u32 a38, u32 a39){
  (void)a39;
  u16 lo = (u16)a38, hi = (u16)(a38 >> 16u);
  for (u32 i = 0u; i < g_ncores; i++) {
    if (g_ef_lo[i] == lo && g_scr.p1_a38_hi[i] == hi) return 1u;
  }
  return 0u;
}
LOCAL_NOINLINE void p1_store_core(u32 idx, u32 c0, u32 c1, u32 c2, u32 c3, u32 a39, u32 a38){
  g_pay_c0[idx] = c0; g_pay_c1[idx] = c1; g_pay_c2[idx] = c2; g_pay_c3[idx] = c3;
  g_pay_a39[idx] = a39;
  g_ef_lo[idx] = (u16)a38;
  g_scr.p1_a38_hi[idx] = (u16)(a38 >> 16u);
}

typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
ALWAYS_INLINE void unpack_outer_b5k20(u32 z0,u32 z1,u32 z2,u32 z3,u32 u[6]){
u[0]=((((z0>>0u)&0x1u)<<1u)|(((z0>>1u)&0x1u)<<3u)|(((z0>>2u)&0x1u)<<5u)|(((z0>>3u)&0x1u)<<8u)|(((z0>>4u)&0x1u)<<13u)|(((z0>>5u)&0x1u)<<15u)|(((z0>>6u)&0x1u)<<17u)|(((z0>>7u)&0x1u)<<22u)|(((z0>>8u)&0x1u)<<24u)|(((z0>>9u)&0x1u)<<26u))|0xb21d5e41u;
u[1]=(((z0>>10u)&0x3fu)|(((z0>>16u)&0x3u)<<7u)|(((z0>>18u)&0x3fu)<<10u)|(((z0>>24u)&0x1u)<<17u)|(((z0>>25u)&0x1u)<<19u)|(((z0>>26u)&0xfu)<<21u)|(((z0>>30u)&0x3u)<<26u)|(((z1>>0u)&0x1u)<<28u)|(((z1>>1u)&0x1u)<<31u))|0x02010040u;
u[2]=(((z1>>2u)&0x3u)|(((z1>>4u)&0x1u)<<6u)|(((z1>>5u)&0x1u)<<14u)|(((z1>>6u)&0x1u)<<17u)|(((z1>>7u)&0x1u)<<22u)|(((z1>>8u)&0x1u)<<24u)|(((z1>>9u)&0x1u)<<27u)|(((z1>>10u)&0x1u)<<29u)|(((z1>>11u)&0x1u)<<31u))|0x14111f08u;
u[3]=(((z1>>12u)&0x1ffu)|(((z1>>21u)&0x3u)<<10u)|(((z1>>23u)&0x7u)<<13u)|(((z1>>26u)&0x1u)<<17u)|(((z1>>27u)&0x1fu)<<19u)|(((z2>>0u)&0x1fu)<<24u)|(((z2>>5u)&0x1u)<<31u))|0x60041200u;
u[4]=(((z2>>6u)&0x1ffu)|(((z2>>15u)&0x3u)<<10u)|(((z2>>17u)&0x7u)<<13u)|(((z2>>20u)&0xfffu)<<17u)|(((z3>>0u)&0x1u)<<29u)|(((z3>>1u)&0x1u)<<31u))|0x40000200u;
u[5]=(((z3>>2u)&0xffffu)|(((z3>>18u)&0x1fffu)<<17u)|(((z3>>31u)&0x1u)<<31u))|0x00000000u;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
LOCAL_NOINLINE u32 cold_S0(u32 x){ return S0(x);}
LOCAL_NOINLINE u32 cold_S1(u32 x){ return S1(x);}
LOCAL_NOINLINE u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
LOCAL_NOINLINE u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
LOCAL_NOINLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
LOCAL_NOINLINE state8_t sha256_round_val(state8_t st,u32 w,u32 k){
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
ALWAYS_INLINE u32 pp_s0_T(u32 m){ return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
LOCAL_NOINLINE u32 pp_carry_compat(u32 d,u32 x){ u32 c=d^x; return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);}
ALWAYS_INLINE u32 pp_parity32(u32 x){ x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;return x&1u;}
LOCAL_NOINLINE u32 pp_gf_get(u32 i){
if(i<16u){ if(i<8u){ if(i<4u) return (i<2u)?((i==0u)?g_pp_gf.r0:g_pp_gf.r1):((i==2u)?g_pp_gf.r2:g_pp_gf.r3);return (i<6u)?((i==4u)?g_pp_gf.r4:g_pp_gf.r5):((i==6u)?g_pp_gf.r6:g_pp_gf.r7);} if(i<12u) return (i<10u)?((i==8u)?g_pp_gf.r8:g_pp_gf.r9):((i==10u)?g_pp_gf.r10:g_pp_gf.r11);return (i<14u)?((i==12u)?g_pp_gf.r12:g_pp_gf.r13):((i==14u)?g_pp_gf.r14:g_pp_gf.r15);}
if(i<24u){ if(i<20u) return (i<18u)?((i==16u)?g_pp_gf.r16:g_pp_gf.r17):((i==18u)?g_pp_gf.r18:g_pp_gf.r19);return (i<22u)?((i==20u)?g_pp_gf.r20:g_pp_gf.r21):((i==22u)?g_pp_gf.r22:g_pp_gf.r23);}
if(i<28u) return (i<26u)?((i==24u)?g_pp_gf.r24:g_pp_gf.r25):((i==26u)?g_pp_gf.r26:g_pp_gf.r27);
return (i<30u)?((i==28u)?g_pp_gf.r28:g_pp_gf.r29):((i==30u)?g_pp_gf.r30:g_pp_gf.r31);
}
LOCAL_NOINLINE void pp_gf_set(u32 i,u32 val){
if(i==0u) g_pp_gf.r0=val;else if(i==1u) g_pp_gf.r1=val;else if(i==2u) g_pp_gf.r2=val;else if(i==3u) g_pp_gf.r3=val;
else if(i==4u) g_pp_gf.r4=val;else if(i==5u) g_pp_gf.r5=val;else if(i==6u) g_pp_gf.r6=val;else if(i==7u) g_pp_gf.r7=val;
else if(i==8u) g_pp_gf.r8=val;else if(i==9u) g_pp_gf.r9=val;else if(i==10u) g_pp_gf.r10=val;else if(i==11u) g_pp_gf.r11=val;
else if(i==12u) g_pp_gf.r12=val;else if(i==13u) g_pp_gf.r13=val;else if(i==14u) g_pp_gf.r14=val;else if(i==15u) g_pp_gf.r15=val;
else if(i==16u) g_pp_gf.r16=val;else if(i==17u) g_pp_gf.r17=val;else if(i==18u) g_pp_gf.r18=val;else if(i==19u) g_pp_gf.r19=val;
else if(i==20u) g_pp_gf.r20=val;else if(i==21u) g_pp_gf.r21=val;else if(i==22u) g_pp_gf.r22=val;else if(i==23u) g_pp_gf.r23=val;
else if(i==24u) g_pp_gf.r24=val;else if(i==25u) g_pp_gf.r25=val;else if(i==26u) g_pp_gf.r26=val;else if(i==27u) g_pp_gf.r27=val;
else if(i==28u) g_pp_gf.r28=val;else if(i==29u) g_pp_gf.r29=val;else if(i==30u) g_pp_gf.r30=val;else g_pp_gf.r31=val;
}
LOCAL_NOINLINE void pp_gf_init(void){
g_pp_gf.r0=0u;g_pp_gf.r1=0u;g_pp_gf.r2=0u;g_pp_gf.r3=0u;g_pp_gf.r4=0u;g_pp_gf.r5=0u;g_pp_gf.r6=0u;g_pp_gf.r7=0u;
g_pp_gf.r8=0u;g_pp_gf.r9=0u;g_pp_gf.r10=0u;g_pp_gf.r11=0u;g_pp_gf.r12=0u;g_pp_gf.r13=0u;g_pp_gf.r14=0u;g_pp_gf.r15=0u;
g_pp_gf.r16=0u;g_pp_gf.r17=0u;g_pp_gf.r18=0u;g_pp_gf.r19=0u;g_pp_gf.r20=0u;g_pp_gf.r21=0u;g_pp_gf.r22=0u;g_pp_gf.r23=0u;
g_pp_gf.r24=0u;g_pp_gf.r25=0u;g_pp_gf.r26=0u;g_pp_gf.r27=0u;g_pp_gf.r28=0u;g_pp_gf.r29=0u;g_pp_gf.r30=0u;g_pp_gf.r31=0u;g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}
LOCAL_NOINLINE u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){ if(g_pp_gf.pv&bm){ m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));} else { pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;return 1u;} }
bm >>= 1u;
}
return (u32)(vm==0u);
}
LOCAL_NOINLINE u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){ u32 row=pp_gf_get(idx);if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;}
bm <<= 1u;
}
return x;
}
LOCAL_NOINLINE void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){ if(fm&bit) vary|=(pp_gf_solve(bit)^w0);bit <<= 1u;}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
LOCAL_NOINLINE u32 pp_build_sheet(u32 d,u32 x,u32 tgt){
u32 y=s0(x);if(!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init();u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y&bit){ if(!pp_gf_add(pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}

/* Zero-trie K86_128x512 = 65,536 algebraic decoders */
ALWAYS_INLINE u32 k86_d9_from_p(u32 p){
return 0xbffd843fu^(((p>>2u)&1u)*0x00000780u)^(((p>>3u)&1u)*0x0000f800u)^(((p>>4u)&1u)*0x80000000u);
}
ALWAYS_INLINE u32 k86_d13_from_p(u32 p){
return 0x80144080u^((p&1u)*0x001f8000u)^(((p>>1u)&1u)*0xffe07f00u)^(((p>>4u)&1u)*0x00007f00u);
}
ALWAYS_INLINE u32 k86_w14_from_pm(u32 p,u32 m4){
return 0x8b30c9eau^((p&1u)*0x40600200u)^(((p>>1u)&1u)*0xa1914a00u)^(((p>>2u)&1u)*0x00011000u)
^(((p>>3u)&1u)*0x40100200u)^(((p>>4u)&1u)*0x0000d000u)
^((m4&1u)*K86_F14_B13)^(((m4>>1u)&1u)*K86_F14_B18);
}
ALWAYS_INLINE u32 k86_rd_from_p(u32 p){
return 0x00000a00u^((p&1u)*0x0000c810u)^(((p>>1u)&1u)*0x00000280u)^(((p>>4u)&1u)*0x00000080u);
}
ALWAYS_INLINE u32 k86_did_from_t(u32 t){
u32 t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,s0v=t7^t1^t6,s1v=t8^t1^p8^t6;
return (s1v<<1u)|(s0v^s1v);
}
ALWAYS_INLINE u32 k86_rc_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,c8=p8^(t1&t2&t3);
return (1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1*0xE0u)|(t2<<8u)|(t3<<9u)|(c8*0xC00u)|((c8^1u)<<12u)
|(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)*0x60000u)|(3u<<20u)|(t6*0xC00000u)|((t6^1u)<<24u)
|(t7*0x1E000000u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
}
ALWAYS_INLINE u32 k86_vv_u_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3;
u32 vv_w=(t0<<2u)|((t1^1u)<<4u)|(t1<<5u)|((1u^t1^t2)<<7u)|((p8^1u)*0x300u)|(p8<<10u)|(t4<<12u)
|((t5^1u)*0x18000u)|(t5<<18u)|((t6^1u)<<21u)|(t6<<22u)|((t7^1u)*0x3000000u)|(t7<<26u)|((t8^1u)<<29u)|(t8<<30u);
return (~vv_w)&K86_X12;
}

LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){
g_pre_w16_0=K86_W16_0;g_pre_w16_1=K86_W16_1;g_pre_w16_2=K86_W16_2;g_pre_w16_3=K86_W16_3;
g_pre_d11_0=K86_D11_0;g_pre_d11_1=K86_D11_1;g_pre_d11_2=K86_D11_2;g_pre_d11_3=K86_D11_3;
g_pre_w15_l=K86_W15_L;g_pre_w5_ref=0x55555555u;
g_pre_dw15=K86_DW15;g_pre_dw14=K86_DW14;g_pre_dw10=K86_DW10;g_pre_dw4_r=K86_DW4_R;
g_pre_f12_vm=K86_X12;g_pre_core_xa=K86_CORE_XA;g_pre_core_me4_2q=K86_CORE_ME4_2Q;g_pre_core_ve4_2q=K86_CORE_VE4_2Q;
g_pre_core_m_a19=K86_CORE_M_A19;g_pre_core_a1_19=K86_CORE_A1_19;g_pre_core_a2_19=K86_CORE_A2_19;
g_pre_core_m_e20=K86_CORE_M_E20;g_pre_core_e1_20=K86_CORE_E1_20;g_pre_core_e2_20=K86_CORE_E2_20;
g_pre_core_m_e19=K86_CORE_M_E19;g_pre_core_e1_19=K86_CORE_E1_19;g_pre_core_de18=K86_CORE_DE18;g_pre_core_de18_xor=K86_CORE_DE18_XOR;
g_pre_cg25_mask_u0=K86_CG_M0;g_pre_cg25_val_u0=K86_CG_V0;g_pre_cg25_mask_u2=K86_CG_M2;g_pre_cg25_val_u2=K86_CG_V2;g_pre_cg25_mask_u4=K86_CG_M4;
g_pre_k6_0=K86_K6_0;g_pre_k6_1=K86_K6_1;g_pre_k6_2=K86_K6_2;g_pre_k6_3=K86_K6_3;g_pre_k6_4=K86_K6_4;g_pre_k6_5=K86_K6_5;
g_pre_u0_keep=~(K86_CORE_XA|K86_CG_M0);g_pre_u0_set=K86_CORE_XA|K86_CG_V0;g_pre_m_a19_inv=~K86_CORE_M_A19;
g_pre_u2_keep=~(K86_CORE_M_E20|K86_CG_M2);g_pre_m_e19_inv=~K86_CORE_M_E19;
g_pre_kw15l=SHA256_K40_15+K86_W15_L;g_pre_kw15r=g_pre_kw15l+K86_DW15;
if(!pp_build_sheet(K86_DW4_R,K86_X13,0u-(k86_rc_from_t(0u)-K86_DW4_R))) return 0u;
g_pre_w4_ref=pp_gf_solve(0u);
/* Verify ALL 4 W16_TAB/D11_TAB witnesses + 256-ring each! */
for (u32 did=0u;did<4u;did++){
u32 w16=k86_w16_at(did),d11=k86_d11_at(did);
u32 a17=K86_A16_M+SHA256_K40_16+w16,e17=K86_E16_M+SHA256_K40_16+w16;
if(ds0_add(w16,B31_DK)!=(0u-K86_DW15)||ds1_add(w16,B31_DK)!=(0u-d11)) return 0u;
(void)a17;(void)e17;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
u32 u0=s0(cid+SHA256_K40_1),u1=s0(cid+SHA256_K40_2),u2=s0(cid+SHA256_K40_3),u3=s0(cid+SHA256_K40_4),u4=s0(cid+SHA256_K40_5),u5=s0(cid+SHA256_K40_6);
u32 w17=u0+u1;
u32 bL=(u0&g_pre_u0_keep)|g_pre_u0_set,cL=(u1&g_pre_m_a19_inv)|K86_CORE_A1_19,cR=(u1&g_pre_m_a19_inv)|K86_CORE_A2_19;
u32 a17_t=(a17&~K86_CORE_XA)|(bL&K86_CORE_XA),e17_t=(e17&~K86_CORE_ME4_2Q)|K86_CORE_VE4_2Q;
u32 dL=u5,dR=u5^B31_DK;
u32 fB=(u2&g_pre_u2_keep)|K86_CG_V2,fL=fB|K86_CORE_E1_20,fR=fB|K86_CORE_E2_20;
u32 gB=(u3&~(K86_CORE_M_E19|K86_CG_M3))|K86_CG_V3,gL=gB|K86_CORE_E1_19,gR=gB;
u32 hR=(u4&~K86_CG_M4)|K86_CG_V4,hL=hR+K86_CORE_DE18;
bL=((bL&~K86_CG_M0)|K86_CG_V0)|K86_CORE_XA; cL=(cL&~K86_CG_M1)|K86_CG_V1; cR=(cR&~K86_CG_M1)|K86_CG_V1;
dL=(dL&~K86_CG_M5)|K86_CG_V5; dR=(dR&~K86_CG_M5)|K86_CG_V5;
u32 t2L=S0(a17_t)+MAJ(a17_t,bL,cL),t2R=S0(a17_t)+MAJ(a17_t,bL,cR);
u32 t1L=hL+S1(e17_t)+CH(e17_t,fL,gL)+SHA256_K40_17+w17;
u32 t1R=hR+S1(e17_t)+CH(e17_t,fR,gR)+SHA256_K40_17+w17;
if((t2L^t2R)!=0u||((((dL+t1L)-(t1L+t2L))^((dR+t1R)-(t1R+t2R)))^B31_DK)!=0u) return 0u;
u32 kw_g=K86_W15_L^((cid&1u)?K86_K6_0:0u)^((cid&2u)?K86_K6_1:0u)^((cid&4u)?K86_K6_2:0u)^((cid&8u)?K86_K6_3:0u)^((cid&16u)?K86_K6_4:0u)^((cid&32u)?K86_K6_5:0u);
if(ds0_add(kw_g,K86_DW15)!=(0u-K86_DW14)||ds1_add(kw_g,K86_DW15)!=(0u-K86_DW10)) return 0u;
}
}
return 1u;
}
LOCAL_NOINLINE u32 bind_preproc_sel(void){
u32 um[6],u0_[6];
unpack_outer_b5k20(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,um);
unpack_outer_b5k20(0u,0u,0u,0u,u0_);
u32 wbad=((~(um[0]^u0_[0]))^K86_PM0)|(u0_[0]^K86_PV0)|((~(um[1]^u0_[1]))^K86_PM1)|(u0_[1]^K86_PV1)|((~(um[2]^u0_[2]))^K86_PM2)|(u0_[2]^K86_PV2)|((~(um[3]^u0_[3]))^K86_PM3)|(u0_[3]^K86_PV3)|((~(um[4]^u0_[4]))^K86_PM4)|(u0_[4]^K86_PV4)|((~(um[5]^u0_[5]))^K86_PM5)|(u0_[5]^K86_PV5);
if(wbad!=0u) return 0u;
u32 d12_0=k86_rc_from_t(0u)-K86_DW4_R;
if(!pp_build_sheet(K86_DW13_R,K86_X13,0u-d12_0)) return 0u;
u32 ref_pv=g_pp_gf.pv,ref_rhs=g_pp_gf.rhs;g_pre_rm_ref=ref_rhs;
/* Verify ALL 512/512 K86 dW[12] twins across 4 did branches + constant g12 pv + g4! */
u32 dc0=0u,dc1=0u,dc2=0u,dc3=0u;
for (u32 t=0u;t<512u;t++){
u32 did=k86_did_from_t(t),d11=k86_d11_at(did),d12=k86_rc_from_t(t)-K86_DW4_R,vvu=k86_vv_u_from_t(t);
if(did==0u) dc0++;else if(did==1u) dc1++;else if(did==2u) dc2++;else dc3++;
if(!pp_build_sheet(d12,K86_X12,0u-d11-d11)) return 0u;
pp_gf_fixed_u();
if(g_pp_vm!=K86_X12||g_pp_vv!=vvu) return 0u;
if(!pp_build_sheet(K86_DW4_R,K86_X13,0u-d12)) return 0u;
}
if(dc0!=128u||dc1!=128u||dc2!=128u||dc3!=128u) return 0u;
/* Verify ALL 32 x 4 = 128 (p, m4) cube points (d9, d13, w14, rd, d4=-d13, g13, g4)! */
for (u32 p=0u;p<32u;p++){
u32 d9=k86_d9_from_p(p),d13=k86_d13_from_p(p),d4_p=0u-d13,rd_p=k86_rd_from_p(p);
if((d13&0xFFu)!=0x80u||(d4_p+d13)!=0u||((rd_p>>4u)&1u)!=(p&1u)||((rd_p>>15u)&1u)!=(p&1u)) return 0u;
if(!pp_build_sheet(d13,K86_X13,0u-d12_0)) return 0u;
if(g_pp_gf.pv!=ref_pv||(g_pp_gf.rhs^ref_rhs)!=rd_p) return 0u;
if(!pp_build_sheet(d4_p,K86_X13,0u-d12_0)) return 0u;
for (u32 m4=0u;m4<4u;m4++){
u32 w14=k86_w14_from_pm(p,m4);
if((w14&0x1FFu)!=0x1EAu||(cold_ds0(w14,K86_DW14)+d13)!=0u||(ds1_add(w14,K86_DW14)+d9)!=B31_DK) return 0u;
}
}
return 1u;
}
LOCAL_NOINLINE u32 sha256_k40_at(u32 r){
return ((r<=19u)?((r<=9u)?((r<=4u)?((r<=2u)?((r<=1u)?((r<=0u)?SHA256_K40_0:SHA256_K40_1):SHA256_K40_2):((r<=3u)?SHA256_K40_3:SHA256_K40_4)):((r<=7u)?((r<=6u)?((r<=5u)?SHA256_K40_5:SHA256_K40_6):SHA256_K40_7):((r<=8u)?SHA256_K40_8:SHA256_K40_9))):((r<=14u)?((r<=12u)?((r<=11u)?((r<=10u)?SHA256_K40_10:SHA256_K40_11):SHA256_K40_12):((r<=13u)?SHA256_K40_13:SHA256_K40_14)):((r<=17u)?((r<=16u)?((r<=15u)?SHA256_K40_15:SHA256_K40_16):SHA256_K40_17):((r<=18u)?SHA256_K40_18:SHA256_K40_19)))):((r<=29u)?((r<=24u)?((r<=22u)?((r<=21u)?((r<=20u)?SHA256_K40_20:SHA256_K40_21):SHA256_K40_22):((r<=23u)?SHA256_K40_23:SHA256_K40_24)):((r<=27u)?((r<=26u)?((r<=25u)?SHA256_K40_25:SHA256_K40_26):SHA256_K40_27):((r<=28u)?SHA256_K40_28:SHA256_K40_29))):((r<=34u)?((r<=32u)?((r<=31u)?((r<=30u)?SHA256_K40_30:SHA256_K40_31):SHA256_K40_32):((r<=33u)?SHA256_K40_33:SHA256_K40_34)):((r<=37u)?((r<=36u)?((r<=35u)?SHA256_K40_35:SHA256_K40_36):SHA256_K40_37):((r<=38u)?SHA256_K40_38:SHA256_K40_39)))));
}
LOCAL_NOINLINE state8_t compress40_reg(state8_t cv,blk16_t m){
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
for (u32 r=0u;r<40u;r++){
u32 wr=(r<16u)?w0:(s1(w14)+w9+s0(w1)+w0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,sha256_k40_at(r));w0=w1;w1=w2;w2=w3;w3=w4;w4=w5;w5=w6;w6=w7;w7=w8;w8=w9;w9=w10;w10=w11;w11=w12;w12=w13;w13=w14;w14=w15;w15=wr;
}
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off,u32 v){ g_r40_out_m0[off]=(u8)(v>>24u);g_r40_out_m0[off+1u]=(u8)(v>>16u);g_r40_out_m0[off+2u]=(u8)(v>>8u);g_r40_out_m0[off+3u]=(u8)(v);}
ALWAYS_INLINE void store_out_m1_u32(u32 off,u32 v){ g_r40_out_m1[off]=(u8)(v>>24u);g_r40_out_m1[off+1u]=(u8)(v>>16u);g_r40_out_m1[off+2u]=(u8)(v>>8u);g_r40_out_m1[off+3u]=(u8)(v);}
typedef struct { u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;} lsbeq_t;
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;} bw_stream_t;
LOCAL_NOINLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m);u16 g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub);u16 t2=(u16)(k2^((u16)(~k1)&g_sub));u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
if(u==0u){ nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}
else { nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}
return nxt;
}
LOCAL_NOINLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{ u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{ u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m),g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub),t2=(u16)(k2^((u16)(~k1)&g_sub));u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v>>16u)&0xFFFFULL),v2=(u16)((v>>32u)&0xFFFFULL),v3=(u16)((v>>48u)&0xFFFFULL);u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1),m10=(u16)(t2&~t1),m11=(u16)(t2&t1);u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));u16 c2=(u16)((u16)(~p_odd)&mid),c1=(u16)(p_odd&mid);u16 c3=(u16)(p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)|((rhs&1u)<<4u)|((a1_mb&1u)<<5u)|((a1_mx&1u)<<6u)|((a2_mb&1u)<<7u)|((a2_mx&1u)<<8u)|((e1_cb&1u)<<9u)|((e1_ce&1u)<<10u)|((e2_cb&1u)<<11u)|((e2_ce&1u)<<12u)|((vfix&1u)<<13u)|((vval&1u)<<14u);
}
LOCAL_NOINLINE u64 bw_ext_fwd1(u64 cur,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 n0=(!vf||vv==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 n1=(!vf||vv!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return n0|n1;
}
LOCAL_NOINLINE u64 bw_ext_rev1(u64 vnext,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 r0=(!vf||vv==0u)?bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 r1=(!vf||vv!=0u)?bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
LOCAL_NOINLINE bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u8 ba1=(u8)(st.ca1&1u),ba2=(u8)(st.ca2&1u),be1=(u8)(st.ce1&1u),be2=(u8)(st.ce2&1u),br=(u8)(st.rhs&1u);u16 br_m=br?(u16)0xFFFFu:(u16)0u;u16 a1_mx=(st.a1_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 A0=(st.a1_mb&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=(st.e2_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 B0=(st.e2_cb&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=(st.a2_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 C0=(u16)(~((st.a2_mb&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=(st.e1_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 D0=(u16)(~((st.e1_cb&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1?(u16)0x3333u:(u16)0xCCCCu))));u64 n0=(!vfix||vval==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u):0ULL;u64 n1=(!vfix||vval!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1,ba2,be1,be2,1u):0ULL;st.cur=n0|n1;st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((X)>>24u))))
LOCAL_NOINLINE u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword){
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k=0u;k<8u;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12

/* Flat iterative 1-bit early-abort eq12 existence check (avg ~7.2 steps @ 47g/step; fallback to exact bw_ext_fwd1 at 256!) */

/* Direct K86_512 bitslice extractor (NO eq12_stream_exists RAM stack! Called ONLY on W1 eq12 hits!) */
LOCAL_NOINLINE u32 extract_f12_bitslice_direct(lsbeq_t eq_not,u32 t9,u32 f12_vv,u32 use_eq12_cap){
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;u32 a1m=a1_mb,a1x=a1_mx,a2m=a2_mb,a2x=a2_mx,e1b=e1_cb,e1e=e1_ce,e2b=e2_cb,e2e=e2_ce;u32 c1w=ca1,c2w=ca2,ce1w=ce1,ce2w=ce2,rw=rhs,vm=g_pre_f12_vm,vv=f12_vv;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1w,c2w,ce1w,ce2w,rw,vm,vv));
if(!cur) return 0u;
a1m=ror1(a1m);a1x=ror1(a1x);a2m=ror1(a2m);a2x=ror1(a2x);e1b=ror1(e1b);e1e=ror1(e1e);e2b=ror1(e2b);e2e=ror1(e2e);c1w=ror1(c1w);c2w=ror1(c2w);ce1w=ror1(ce1w);ce2w=ror1(ce2w);rw=ror1(rw);vm=ror1(vm);vv=ror1(vv);
}
u32 lim_e12_ok=use_eq12_cap?(u32)(g_sup_eq12_hi<P1_SUP_EQ12_HI):(u32)(g_p2s_e12_hi<P2_SUP_RECON_E12_HI);
if(!lim_e12_ok) return 0u;
if(use_eq12_cap) SUP_HL_INC(g_sup_eq12_lo,g_sup_eq12_hi); else SUP_HL_INC(g_p2s_e12_lo,g_p2s_e12_hi);
g_eq12_w.a1_mb=a1_mb;g_eq12_w.a1_mx=a1_mx;g_eq12_w.a2_mb=a2_mb;g_eq12_w.a2_mx=a2_mx;g_eq12_w.e1_cb=e1_cb;g_eq12_w.e1_ce=e1_ce;g_eq12_w.e2_cb=e2_cb;g_eq12_w.e2_ce=e2_ce;g_eq12_w.ca1=ca1;g_eq12_w.ca2=ca2;g_eq12_w.ce1=ce1;g_eq12_w.ce2=ce2;g_eq12_w.rhs=rhs;
u32 cnt=0u;u32 t0=t9&1u,t1=(t9>>1u)&1u,t5=(t9>>5u)&1u,t6=(t9>>6u)&1u,t7=(t9>>7u)&1u,t8=(t9>>8u)&1u;
u32 fb0=f12_vv&0xB4u,fb1=(f12_vv>>8u)&0x97u,fb2=(f12_vv>>16u)&0x65u,fb3=(f12_vv>>24u)&0x67u;
for (u32 m0=0u;m0<16u&&cnt<P1_CAP_I12;m0++){
u32 u0b=m0&1u,u3b=(m0>>2u)&1u;
u32 ub0=fb0|u0b|(m0&2u)|(u3b<<3u)|(((m0>>3u)&1u)<<6u);
u32 s8=eq12_run_chunk(2u,0u,ub0);if(s8&0x80u) continue;
u32 u17=u0b^t1^t7,u20=u3b^t1^t6,u27=u3b^t5^t8,u31=u3b^t5^t7;
u32 ub2_b=fb2|(u17<<1u)|(u20<<4u),ub3_b=fb3|(u27<<3u)|(u31<<7u);
for (u32 m1=0u;m1<8u&&cnt<P1_CAP_I12;m1++){
u32 ub1=fb1|((m1&1u)<<3u)|((m1&6u)<<4u);
u32 s16=eq12_run_chunk(s8,1u,ub1);if(s16&0x80u) continue;
for (u32 m2=0u;m2<2u&&cnt<P1_CAP_I12;m2++){
u32 u23=m2^1u^t0^t1^t6^t7;u32 ub2=ub2_b|(m2<<3u)|(u23<<7u);
u32 s24=eq12_run_chunk(s16,2u,ub2);if(s24&0x80u) continue;
for (u32 m3=0u;m3<2u&&cnt<P1_CAP_I12;m3++){
u32 ub3=ub3_b|(m3<<4u);
u32 s32=eq12_run_chunk(s24,3u,ub3);if(s32&0x80u) continue;
u32 uval=ub0|(ub1<<8u)|(ub2<<16u)|(ub3<<24u);wr_r11_10(256u+cnt,~uval);cnt++;
}
}
}
}
return cnt;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b<32u;b++) st=bw_step1(st,0u,0u);
return (st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters,u32 d11_val){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));if(!cur) return 0u;
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
u64 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_ext_valid[b]=vnext;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
vnext=g_ext_reach[b]&bw_ext_rev1(vnext,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
}
if((vnext&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0]=2u;
for (u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){ high_deg=1u;break;}
vis++;u32 w=0u-acc,ok=0u;
if(fmode==11u) ok=(((ds0_add(w,d11_val)+g_pre_dw10)&P1_FIBER_MASK)==0u)?1u:0u;
else if(fmode==10u) ok=(((ds0_add(w,g_pre_dw10)+k86_d9_from_p(g_surv_f12.p5)-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
if(ok&&cnt<out_cap){ wr_r11_10(base_off+cnt,w);cnt++; if(cnt>=out_cap) break;}
sp--;acc<<=1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);continue;
}
u32 packed=(u32)g_ext_stk_su[sp],u=packed>>6u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);} continue;}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u,lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u),sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){ sp++;if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);}
}
}
(void)high_deg;
return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u,s2=odd?(src4>>1u):src4,out=(s2&1u)|((s2>>1u)&2u),q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
u32 odd=delta&1u,q0=(((delta+odd)>>1u)-2u)&3u,t=(q0&1u)?(dst4>>1u):dst4;t=(q0&2u)?(t>>2u):t;u32 p4=(t&1u)|((t&2u)<<1u);return odd?(p4<<1u):p4;
}
LOCAL_NOINLINE u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;
u32 o00=s3_nib_fwd(lo4,dch_u+s0L_b-(s0R_b^dw_hi_b)),o01=s3_nib_fwd(lo4,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u)));
u32 o10=s3_nib_fwd(hi4,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u))),o11=s3_nib_fwd(hi4,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b));
return (o00|(dw_hi_b?0u:(o01|o10)))|((o11|(dw_hi_b?(o01|o10):0u))<<4u);
}
LOCAL_NOINLINE u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu,t_mid=dw_hi_b?n_hi:n_lo;
return (s3_nib_bwd(n_lo,dch_u+s0L_b-(s0R_b^dw_hi_b))|s3_nib_bwd(t_mid,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u))))
|((s3_nib_bwd(t_mid,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u)))|s3_nib_bwd(n_hi,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b)))<<4u);
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi_0=dW>>18u,k_lo_0=K_tgt,n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18)),chL=cL^(mL&(CEL-lo));u32 s0L=(lo>>7u)^(lo>>3u),s0R=(r_lo18>>7u)^(r_lo18>>3u);u32 init_s=(cw18<<2u)|2u,dp_cur=cw18?0x40u:0x04u;u64 dp_lo=0ULL;u32 dp_hi=0u,dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b=0u;b<11u;b++){ dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);}
if(!dp_cur) continue;
u32 v_cur=dp_cur;u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step=0u;step<11u;step++){ v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi>>=8u;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for (;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for (u32 hi3=0u;hi3<8u;hi3++){ u32 w=base|(hi3<<29u),r=w+dW;if(((cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r))==K_tgt&&n_found<out_cap){ wr_s3((base_off+n_found)&255u,w);n_found++;} }
sp--;stk_su>>=5u;hi_acc<<=1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);continue;
}
u32 top=(u32)(stk_su&31ULL),wb=top>>3u;
if(wb>=2u){ sp--;stk_su>>=5u;if(sp<=11u){ hi_acc<<=1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);} continue;}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u,sr=wb+(dw_w&1u)+cw,rb=sr&1u,ncw=sr>>1u;u32 sum_u=6u+(s&3u)+(cr_w&1u)-(cl_w&1u)-(kl_w&1u)+((sl_w&1u)^wb)-((sr_w&1u)^rb);
if((sum_u&1u)==0u){ u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns):bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);if(ok_v){ sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);} }
}
}
return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)|((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
LOCAL_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u,c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u,nx=0u;
u32 n0=cur&0xFu,n1=(cur>>4u)&0xFu,n2=(cur>>8u)&0xFu,n3=(cur>>12u)&0xFu;
#define F6_TR(src,ce1,ce2,u) do { u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);u32 out4=rm?s3_nib_fwd((src),6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(((src)!=0u)?4u:0u);u32 o16=(se2>>1u)?(out4<<4u):out4;o16=(se1>>1u)?(o16<<8u):o16;nx|=o16;} while(0)
F6_TR(n0,0u,0u,0u);F6_TR(n0,0u,0u,1u);F6_TR(n1,0u,1u,0u);F6_TR(n1,0u,1u,1u);F6_TR(n2,1u,0u,0u);F6_TR(n2,1u,0u,1u);F6_TR(n3,1u,1u,0u);F6_TR(n3,1u,1u,1u);
#undef F6_TR
return nx;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt,u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
u32 p0=0u,p1=0u,p2=0u,p3=0u,t0=vnxt&0xFu,t1=(vnxt>>4u)&0xFu,t2=(vnxt>>8u)&0xFu,t3=(vnxt>>12u)&0xFu;
#define F6_BK(outv,ce1,ce2,u) do { u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2),nce1=se1>>1u,nce2=se2>>1u;u32 dst=nce1?(nce2?t3:t2):(nce2?t1:t0);(outv)|=rm?s3_nib_bwd(dst,6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(((dst&4u)!=0u)?0xFu:0u);} while(0)
F6_BK(p0,0u,0u,0u);F6_BK(p0,0u,0u,1u);F6_BK(p1,0u,1u,0u);F6_BK(p1,0u,1u,1u);F6_BK(p2,1u,0u,0u);F6_BK(p2,1u,0u,1u);F6_BK(p3,1u,1u,0u);F6_BK(p3,1u,1u,1u);
#undef F6_BK
return p0|(p1<<4u)|(p2<<8u)|(p3<<12u);
}
LOCAL_NOINLINE u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;
for (u32 b=0u;b<32u;b++){ cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return 0u;ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}
return 1u;
}
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;root1_t res={0u,0u,0u};
for (u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return res;ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){ vis++;u32 w6=0u-acc;if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){ res.ok=1u;res.w=w6;return res;} sp--;acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;}
u32 packed=(u32)g_f6_stk_su[sp],u=packed>>4u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);} continue;}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))-((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u),rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){ u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);if(bit_u16_const(g_f6_vnext[sp],ns)){ sp++;if(sp<32u) g_f6_stk_su[sp]=(u8)ns;acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);} }
}
if(sp<=32u) res.cap_hit=1u;
return res;
}
LOCAL_NOINLINE ver_res_t verify_phase1_core(u32 d12_twin,u32 p5,u32 did,u32 m4){
u32 d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),w14_p=k86_w14_from_pm(p5,m4);
u32 d11_val=k86_d11_at(did),w16_val=k86_w16_at(did);
ver_res_t vr={0u,0u,0u};state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14],ql11=g_recon_tmp.wl.w[15];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14],qr11=g_recon_tmp.wr.w[15];
for (u32 r=4u;r<16u;r++){
u32 kr=sha256_k40_at(r);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;ql10=ql11;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;qr10=qr11;
}
stL=sha256_round_val(stL,w16_val,SHA256_K40_16);stR=sha256_round_val(stR,w16_val+B31_DK,SHA256_K40_16);
u32 bad=0u;bad|=(stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4]);
bad|=((stL.w[1]&g_pre_core_xa)^g_pre_core_xa);
bad|=((stL.w[2]&g_pre_core_m_a19)^g_pre_core_a1_19)|((stR.w[2]&g_pre_core_m_a19)^g_pre_core_a2_19)|((stL.w[2]^stR.w[2])^g_pre_core_m_a19);
bad|=((stL.w[3]^stR.w[3])^B31_DK);
bad|=((stL.w[5]&g_pre_core_m_e20)^g_pre_core_e1_20)|((stR.w[5]&g_pre_core_m_e20)^g_pre_core_e2_20)|((stL.w[5]^stR.w[5])^g_pre_core_m_e20);
bad|=((stL.w[6]&g_pre_core_m_e19)^g_pre_core_e1_19)|((stR.w[6]&g_pre_core_m_e19)^0u)|((stL.w[6]^stR.w[6])^g_pre_core_m_e19);
bad|=((stL.w[7]-stR.w[7])^g_pre_core_de18);
bad|=((stL.w[0]-w16_val)^(K86_A16_M+SHA256_K40_16))|((stL.w[4]-w16_val)^(K86_E16_M+SHA256_K40_16));
bad|=((stL.w[1]&K86_PM0)^K86_PV0)|((stL.w[2]&K86_PM1)^K86_PV1)|((stL.w[5]&K86_PM2)^K86_PV2)|((stL.w[6]&K86_PM3)^K86_PV3)|((stR.w[7]&K86_PM4)^K86_PV4)|((stL.w[3]&K86_PM5)^K86_PV5);
bad|=((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
if(bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3],st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r=0u;r<4u;r++){ u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3),_nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-sha256_k40_at(3u-r);st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;}
u32 A0=st0,B0=st1,a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0),cv2=e2s-a2+T2_1,T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2),cv3=e1s-a1+T2_0;
state8_t sst={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};
u32 tg0=g_recon_tmp.s4.w[3],tg1=g_recon_tmp.s4.w[2],tg2=g_recon_tmp.s4.w[1],tg3=g_recon_tmp.s4.w[0],ml0=0u,ml1=0u,ml2=0u,ml3=0u;
for (u32 r=0u;r<4u;r++){ u32 kr=sha256_k40_at(r),_t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=tg0-_t2,_wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);ml0=ml1;ml1=ml2;ml2=ml3;ml3=_wr;tg0=tg1;tg1=tg2;tg2=tg3;}
ml0=w16_val-s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-s0(ml1);u32 mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;
u32 ml4=g_recon_tmp.wl.w[4],ml5=g_recon_tmp.wl.w[5],ml6=g_recon_tmp.wl.w[6],ml7=g_recon_tmp.wl.w[7],ml8=g_recon_tmp.wl.w[8],ml9=g_recon_tmp.wl.w[9],ml10=g_recon_tmp.wl.w[10],ml11=g_recon_tmp.wl.w[11],ml12=g_recon_tmp.wl.w[12],ml13=g_recon_tmp.wl.w[13],ml14=g_recon_tmp.wl.w[14],ml15=g_recon_tmp.wl.w[15];
u32 mr4=g_recon_tmp.wr.w[4],mr5=g_recon_tmp.wr.w[5],mr6=g_recon_tmp.wr.w[6],mr7=g_recon_tmp.wr.w[7],mr8=g_recon_tmp.wr.w[8],mr9=g_recon_tmp.wr.w[9],mr10=g_recon_tmp.wr.w[10],mr11=g_recon_tmp.wr.w[11],mr12=g_recon_tmp.wr.w[12],mr13=g_recon_tmp.wr.w[13],mr14=g_recon_tmp.wr.w[14],mr15=g_recon_tmp.wr.w[15];
u32 sbad=0u,m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=s1(ml14)+ml9+s0(ml1)+ml0,nwr=s1(mr14)+mr9+s0(mr1)+mr0,d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;else if(t<20u) sbad|=d&P1_FIBER_MASK;else if(t<25u) sbad|=d&m20;else if(t==25u) sbad|=(d^B31_DK)&m20;else sbad|=d&m20;
ml0=ml1;ml1=ml2;ml2=ml3;ml3=ml4;ml4=ml5;ml5=ml6;ml6=ml7;ml7=ml8;ml8=ml9;ml9=ml10;ml10=ml11;ml11=ml12;ml12=ml13;ml13=ml14;ml14=ml15;ml15=nwl;
mr0=mr1;mr1=mr2;mr2=mr3;mr3=mr4;mr4=mr5;mr5=mr6;mr6=mr7;mr7=mr8;mr8=mr9;mr9=mr10;mr10=mr11;mr11=mr12;mr12=mr13;mr13=mr14;mr14=mr15;mr15=nwr;
}
sbad|=(cold_ds0(g_recon_tmp.wl.w[12],d12_twin)+d11_val+d11_val)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[13],d13_p)+d12_twin)&P1_FIBER_MASK;
sbad|=(cold_ds0(w14_p,g_pre_dw14)+d13_p)&P1_FIBER_MASK;
sbad|=(ds1_add(w14_p,g_pre_dw14)+d9_p+B31_DK)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[15],g_pre_dw15)+g_pre_dw14)&P1_FIBER_MASK;
sbad|=(cold_ds0(w16_val,B31_DK)+g_pre_dw15)&P1_FIBER_MASK;
if(sbad!=0u) return vr;
vr.ok=1u;vr.A0=A0;vr.B0=B0;return vr;
}
LOCAL_NOINLINE void emit_u32_be(u32 off,u32 v0,u32 v1){ store_out_m0_u32(off,v0);store_out_m1_u32(off,v1);}
LOCAL_NOINLINE void emit_pair_out(void){
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(4u*wi,g_recon_b0.w[wi],g_recon_b0.w[wi]);}
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(64u+4u*wi,g_recon_tmp.wl.w[wi],g_recon_tmp.wr.w[wi]);}
}
LOCAL_NOINLINE u32 confirm_emit_if_match(u32 w15){
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(g_recon_cv1,g_recon_tmp.wl),hr=compress40_reg(g_recon_cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u) return 0u;
emit_pair_out();g_r40_found=1u;return 1u;
}
LOCAL_NOINLINE u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin,u32 d4_p,u32 did){
state8_t cv1=g_recon_cv1;u32 d11_val=k86_d11_at(did);
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3],s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(s4_3)+cold_MAJ(s4_3,A0_tgt,B0_tgt),e2=s4_2-T2_1+cv1.w[2],w5p=g_pre_w5_ref+s4_6-e2;
u32 T2_0=cold_S0(A0_tgt)+cold_MAJ(A0_tgt,B0_tgt,cv1.w[2]),e1=s4_3-T2_0+cv1.w[3];
u32 w4p=g_pre_w4_ref+(s4_7+cold_CH(s4_4,s4_5,s4_6))-(e1+cold_CH(s4_4,s4_5,e2));
if(cold_ds0(w4p,d4_p)!=(0u-d12_twin)) return 0u;
state8_t sst=cv1;u32 rtg0=s4_3,rtg1=s4_2,rtg2=s4_1,rtg3=s4_0,b0w=0u,b1w=0u,b2w=0u,b3w=0u;
for (u32 rr=0u;rr<4u;rr++){ u32 kr=sha256_k40_at(rr),_t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=rtg0-_t2,_wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);b0w=b1w;b1w=b2w;b2w=b3w;b3w=_wr;rtg0=rtg1;rtg1=rtg2;rtg2=rtg3;}
g_recon_tmp.wl.w[0]=b0w;g_recon_tmp.wr.w[0]=b0w;g_recon_tmp.wl.w[1]=b1w;g_recon_tmp.wr.w[1]=b1w;g_recon_tmp.wl.w[2]=b2w;g_recon_tmp.wr.w[2]=b2w;g_recon_tmp.wl.w[3]=b3w;g_recon_tmp.wr.w[3]=b3w;g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+d4_p;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-d11_val)) return 0u;
state8_t stL=sst,stR=sst;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14];
for (u32 rr=4u;rr<15u;rr++){ u32 kr=sha256_k40_at(rr);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;}
u32 aL=stL.w[0],bL=stL.w[1],cL=stL.w[2],dL=stL.w[3],eL=stL.w[4],fL=stL.w[5],gL=stL.w[6],hL=stL.w[7];
u32 aR=stR.w[0],bR=stR.w[1],cR=stR.w[2],dR=stR.w[3],eR=stR.w[4],fR=stR.w[5],gR=stR.w[6],hR=stR.w[7];
u32 t1_15L_b=hL+cold_S1(eL)+cold_CH(eL,fL,gL)+SHA256_K40_15,a15L_b=t1_15L_b+cold_S0(aL)+cold_MAJ(aL,bL,cL),e15L_b=dL+t1_15L_b;
u32 t1_15R_b=hR+cold_S1(eR)+cold_CH(eR,fR,gR)+SHA256_K40_15+g_pre_dw15,a15R_b=t1_15R_b+cold_S0(aR)+cold_MAJ(aR,bR,cR),e15R_b=dR+t1_15R_b;
u32 r16L_k=gL+SHA256_K40_16+w16,r16R_k=gR+SHA256_K40_16+w16+B31_DK,w15=g_pre_w15_l,n_comp=0u;
for (u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for (u32 lo=0u;lo<16u;lo++){
u32 a15L=a15L_b+w15,a15R=a15R_b+w15,e15L=e15L_b+w15,e15R=e15R_b+w15;
u32 ok15=(u32)(a15L==a15R)&(u32)((e15L^e15R)==g_pre_core_m_e20);
u32 t1_16L=r16L_k+cold_S1(e15L)+cold_CH(e15L,eL,fL),t1_16R=r16R_k+cold_S1(e15R)+cold_CH(e15R,eR,fR);
u32 a16L=t1_16L+cold_S0(a15L)+cold_MAJ(a15L,aL,bL),a16R=t1_16R+cold_S0(a15R)+cold_MAJ(a15R,aR,bR),e16L=cL+t1_16L,e16R=cR+t1_16R;
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R)&(u32)(((a16L^a15L)&g_pre_core_xa)==0u)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);
if(ok16&&n_comp<R40_CAP_W15_COMP){ n_comp++;if(confirm_emit_if_match(w15)) return 1u;}
u32 s=lo+1u,d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
return 0u;
}
LOCAL_NOINLINE u32 close_f12_inner(u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 d12_tw=g_surv_f12.d12,p5=g_surv_f12.p5,did=g_surv_f12.did,m4=g_surv_f12.m4;
u32 d11_val=k86_d11_at(did),d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),d4_p=0u-d13_p,w14_p=k86_w14_from_pm(p5,m4);
u32 EL9=g_surv_f12.EL9_b-g_surv_f12.w13,ER9=g_surv_f12.ER9_b-g_surv_f12.w13;
u32 AL5=EL9-g_surv_f12.T1_9_L,AR5=ER9-g_surv_f12.T1_9_R;
u32 T1_8_L=g_surv_f12.T1_8_Lb-cold_MAJ(g_surv_f12.AL7,g_surv_f12.AL6,AL5),T1_8_R=g_surv_f12.T1_8_Rb-cold_MAJ(g_surv_f12.AR7,g_surv_f12.AR6,AR5);
u32 CE8_L=g_surv_f12.CE8_Lb-cold_CH(g_surv_f12.EL11,g_surv_f12.EL10,EL9),CE8_R=g_surv_f12.CE8_Rb-cold_CH(g_surv_f12.ER11,g_surv_f12.ER10,ER9);
u32 EL8=CE8_L-g_surv_f12.w12,ER8=CE8_R-(g_surv_f12.w12+d12_tw),AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
u32 T1_7_L=g_surv_f12.AL7-cold_S0(g_surv_f12.AL6)-cold_MAJ(g_surv_f12.AL6,AL5,AL4),T1_7_R=g_surv_f12.AR7-cold_S0(g_surv_f12.AR6)-cold_MAJ(g_surv_f12.AR6,AR5,AR4);
u32 CE7_L=g_surv_f12.T1_11_L-cold_S1(g_surv_f12.EL10)-cold_CH(g_surv_f12.EL10,EL9,EL8)-SHA256_K40_11;
u32 CE7_R=g_surv_f12.T1_11_R-cold_S1(g_surv_f12.ER10)-cold_CH(g_surv_f12.ER10,ER9,ER8)-SHA256_K40_11;
u32 rhs11=((g_surv_f12.AR6-g_surv_f12.AL6)-(cold_S0(AR5)-cold_S0(AL5)))-((g_surv_f12.T1_10_R-g_surv_f12.T1_10_L)-(cold_S1(ER9)-cold_S1(EL9))-g_pre_dw10);
lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-d11_val,CE7_L-T1_7_L,CE7_R-d11_val,CE7_L,rhs11};
if(!bitwave_lsb_exists_full(eq11)) return 0u;
if(mode_recon){ if(g_p2s_e11_hi>=P2_SUP_RECON_E11_HI) return 0u;SUP_HL_INC(g_p2s_e11_lo,g_p2s_e11_hi);}
else { if(g_sup_ext11>=P1_SUP_EXT11) return 0u;g_sup_ext11++;}
u32 n11=extract_lsbeq_fiber(eq11,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
if(n11==0u) return 0u;
#define P12_OK_ALL() (mode_recon?(g_p2s_b10_hi<P2_SUP_RECON_B10_HI&&g_p2s_e10_hi<P2_SUP_RECON_E10_HI&&g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_bw_eq10<P1_SUP_BW_EQ10&&g_sup_eq10<P1_SUP_EQ10&&g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_E10() (mode_recon?(g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_CH2() (mode_recon?(g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
for (u32 i11=0u;i11<n11&&i11<P1_CAP_I11&&P12_OK_ALL();i11++){
u32 w11=rd_r11_10(i11),EL7=CE7_L-w11,ER7=CE7_R-(w11+d11_val),AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;
if(AL3!=AR3) continue;
u32 T1_6_L=g_surv_f12.AL6-cold_S0(AL5)-cold_MAJ(AL5,AL4,AL3),T1_6_R=g_surv_f12.AR6-cold_S0(AR5)-cold_MAJ(AR5,AR4,AR3);
u32 CE6_L=g_surv_f12.T1_10_L-cold_S1(EL9)-cold_CH(EL9,EL8,EL7)-SHA256_K40_10,CE6_R=g_surv_f12.T1_10_R-cold_S1(ER9)-cold_CH(ER9,ER8,ER7)-SHA256_K40_10;
u32 rhs10=((AR5-AL5)-(cold_S0(AR4)-cold_S0(AL4)))-((g_surv_f12.T1_9_R-g_surv_f12.T1_9_L)-(cold_S1(ER8)-cold_S1(EL8))-d9_p);
lsbeq_t eq10={AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R-T1_6_R-g_pre_dw10,CE6_L-T1_6_L,CE6_R-g_pre_dw10,CE6_L,rhs10};
if(mode_recon) SUP_HL_INC(g_p2s_b10_lo,g_p2s_b10_hi);else g_sup_bw_eq10++;
if(!bitwave_lsb_exists_full(eq10)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_e10_lo,g_p2s_e10_hi);else g_sup_eq10++;
u32 n10=extract_lsbeq_fiber(eq10,10u,128u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
for (u32 i10=0u;i10<n10&&i10<P1_CAP_I10&&P12_OK_E10();i10++){
u32 w10=rd_r11_10(128u+i10),EL6=CE6_L-w10,ER6=CE6_R-(w10+g_pre_dw10),AL2=EL6-T1_6_L,AR2=ER6-T1_6_R;
if(AL2!=AR2) continue;
u32 T1_5_L=AL5-cold_S0(AL4)-cold_MAJ(AL4,AL3,AL2),T1_5_R=AR5-cold_S0(AR4)-cold_MAJ(AR4,AR3,AL2);
u32 CE5_L=g_surv_f12.T1_9_L-cold_S1(EL8)-cold_CH(EL8,EL7,EL6)-SHA256_K40_9,CE5_R=g_surv_f12.T1_9_R-cold_S1(ER8)-cold_CH(ER8,ER7,ER6)-SHA256_K40_9;
if((CE5_R-CE5_L-d9_p)!=(T1_5_R-T1_5_L)) continue;
u32 s3_tup=0u,K9=(T1_8_R-T1_8_L)-(cold_S1(ER7)-cold_S1(EL7))-d4_p;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,d9_p,K9,0u,P1_S3_CAP_W9);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i9++){
u32 w9=rd_s3(i9),w9_R=w9+d9_p,dW8=0u-cold_ds0(w9,d9_p),EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;
u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1),T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8,CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,128u,P1_S3_CAP_W8);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i8++){
u32 w8=rd_s3(128u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8),EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=d4_p) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L,CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7,CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,192u,P1_S3_CAP_W7);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&P12_OK_CH2();i7++){
u32 w7=rd_s3(192u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7),E3=CE3_L-w7;
u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6,CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;
if(mode_recon) SUP_HL_INC(g_p2s_ch2_lo,g_p2s_ch2_hi);else g_sup_cheq2++;
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_r5_lo,g_p2s_r5_hi);else g_sup_r5++;
root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6);if(!r6.ok) continue;
u32 w6=r6.w,w6_R=w6+dW6,E2=CE2_L-w6,dW5_res=rhs6-(cold_CH(ER4,E3,E2)-cold_CH(EL4,E3,E2));
u32 E1=(T1_5_L-cold_S1(EL4)-cold_CH(EL4,E3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(T1_4_L-cold_S1(E3)-cold_CH(E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;
g_recon_tmp.s4.w[4]=E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=w14_p;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+d4_p;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=w7_R;g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;g_recon_tmp.wr.w[11]=w11+d11_val;g_recon_tmp.wr.w[12]=g_surv_f12.w12+d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+d13_p;g_recon_tmp.wr.w[14]=w14_p+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
ver_res_t vr=verify_phase1_core(d12_tw,p5,did,m4);if(!vr.ok) continue;
if(mode_recon){ if(vr.A0==A0_tgt&&vr.B0==B0_tgt){ if(confirm_full_collision(A0_tgt,B0_tgt,d12_tw,d4_p,did)){ g_w1_stop=1u; return 1u; }} continue;}
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;
if(!p1_has_core(A38_cv,A39_cv)&&g_ncores<R40_MAX_CORES){ p1_store_core(g_ncores,g_surv_f12.c0,g_surv_f12.c1,g_surv_f12.c2,g_surv_f12.c3,A39_cv,A38_cv); g_ncores++; }
g_w1_stop=1u; return 1u;
}
}
}
}
}
return 0u;
}
#undef P12_OK_CH2
#undef P12_OK_E10
#undef P12_OK_ALL

/* === INLINED WINNER-1 PURE-SCALAR 0-TABLE 0-BSS P1 KERNEL (B5_K20!) === */
/* Auto-generated by gen_k86_w1.py -- R=40 K86_128x512 Winner 1 P1 Kernel (v2: 0-table, 0-varshift) */
#ifndef K86_P1_WINNER1_C
#define K86_P1_WINNER1_C

typedef _Bool    b1;

#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef LOCAL_NOINLINE
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
#ifndef W1_API
#define W1_API static __attribute__((unused))
#endif

#define W1_DK        0x80000000u
#define W1_K40_12    0x72be5d74u
#define W1_K40_13    0x80deb1feu
#define W1_K40_14    0x9bdc06a7u
#define W1_K40_15    0xc19bf174u
#define W1_K86_D15   0xf0ffe000u
#define W1_K86_D14   0x0a020000u
#define W1_K86_D4_R  0x8013bf80u
#define W1_K86_D13_R 0x7fec4080u
#define W1_K86_W15   0xb0577440u
#define W1_K86_X12   0x676597b4u
#ifndef W1_K86_A16_M
#define W1_K86_A16_M 0x9e3abeccu
#endif
#ifndef W1_K86_E16_M
#define W1_K86_E16_M 0xe1796865u
#endif
#define W1_CORE_XA      0xa2140240u
#define W1_CORE_M_A19   0x22140240u
#define W1_CORE_A1_19   0x02000040u
#define W1_CORE_A2_19   0x20140200u
#define W1_CORE_M_E20   0x00082200u
#define W1_CORE_E1_20   0x00000200u
#define W1_CORE_E2_20   0x00082000u
#define W1_CORE_M_E19   0x20040200u
#define W1_CORE_DE18    0x7ffffe00u
#define W1_CORE_E1_19   0x20040200u

/* Explicit constant-shift SHA-256 primitives (0 varshifts!) */
ALWAYS_INLINE u32 w1_S0(u32 x) { return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u)); }
ALWAYS_INLINE u32 w1_S1(u32 x) { return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u)); }
ALWAYS_INLINE u32 w1_CH(u32 e,u32 f,u32 g) { return (e&f)^((~e)&g); }
ALWAYS_INLINE u32 w1_MAJ(u32 a,u32 b,u32 c) { return (a&(b|c))|(b&c); }
#define _WB(X,B) ((b1)(((X)>>(B))&1u))

/* Pure-Boolean cube/twin formulas (0 RAM reads, 0 BSS!) */
ALWAYS_INLINE u32 w1_k86_d13_from_p(u32 p) {
    return 0x80144080u ^ ((p&1u)?0x001f8000u:0u) ^ ((p&2u)?0xffe07f00u:0u) ^ ((p&16u)?0x00007f00u:0u);
}
ALWAYS_INLINE u32 w1_k86_w14_from_p(u32 p) {
    return 0x8b30c9eau ^ ((p&1u)?0x40600200u:0u) ^ ((p&2u)?0xa1914a00u:0u)
                       ^ ((p&4u)?0x00011000u:0u) ^ ((p&8u)?0x40100200u:0u) ^ ((p&16u)?0x0000d000u:0u);
}
ALWAYS_INLINE u32 w1_k86_d11_from_did(u32 did) {
    return (did&2u) ? ((did&1u) ? 0x001fb000u : 0xffe05000u)
                    : ((did&1u) ? 0x00205000u : 0xffdfb000u);
}
ALWAYS_INLINE u32 w1_k86_512_did_from_t(u32 t) {
    u32 t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3, s0v=t7^t1^t6, s1v=t8^t1^p8^t6;
    return (s1v<<1u) | (s0v^s1v);
}
ALWAYS_INLINE u32 w1_k86_512_d12_from_t(u32 t) {
    u32 t0=t&1u, t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t4=(t>>4u)&1u, t5=(t>>5u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3, c8=p8^(t1&t2&t3);
    u32 rc=(1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1?0xE0u:0u)|(t2<<8u)|(t3<<9u)|(c8?0xC00u:0u)|((c8^1u)<<12u)
          |(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)?0x60000u:0u)|(3u<<20u)|(t6?0xC00000u:0u)|((t6^1u)<<24u)
          |(t7?0x1E000000u:0u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
    return rc - W1_K86_D4_R;
}
ALWAYS_INLINE u32 w1_k86_512_vv_u_from_t(u32 t) {
    u32 t0=t&1u, t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t4=(t>>4u)&1u, t5=(t>>5u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3;
    u32 vv_w=(t0<<2u)|((t1^1u)<<4u)|(t1<<5u)|((1u^t1^t2)<<7u)|((p8^1u)?0x300u:0u)|(p8<<10u)|(t4<<12u)
            |((t5^1u)?0x18000u:0u)|(t5<<18u)|((t6^1u)<<21u)|(t6<<22u)|((t7^1u)?0x3000000u:0u)|(t7<<26u)|((t8^1u)<<29u)|(t8<<30u);
    return (~vv_w) & W1_K86_X12;
}

typedef struct {
    u32 h_EL10,h_ER10,h_T10L,h_T10R,AL8,AL7,AR8,AR7,EL12,EL11,ER12,ER11;
    u32 h_T9L,h_T9R,h_EL9,h_ER9,brhs,T12L,T12R,T11L,T11R;
    u32 e1e,e2e,al87_m,al87_x,ar87_m,ar87_x,el1211_m,el12_n,er1211_m,er12_n;
    u32 h_T1_8_L,h_T1_8_R,h_CE8_L,h_CE8_R,h_rhs12;
} w1_oc_t;

typedef struct {
    u32 EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9;
    u32 a1m,a1x,a2m,a2x,e1b,e2b,ca1,ca2;
    u32 h_ER9_d,w14,dp;
} w1_pb_t;

typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb;
    w1_pb_t pb18;
    b1 pb18_ok;
    u32 p, m4;
    b1 p0, np0, p1;
    u64 f13_cnt, eq12_cnt;
    void (*on_eq12)(u32 p, u32 m4, u32 t, u32 w13, void *ud);
    void *ud;
} w1_dfs_ctx_t;

/* Build outer context (called ONCE per outer) */
W1_API __attribute__((noinline)) void w1_build_oc(w1_oc_t *oc, const u32 u[6]) {
    u32 kw15l=W1_K40_15+W1_K86_W15, kw15r=kw15l+W1_K86_D15, kw13rm1=W1_K40_13-1u;
    u32 A15=u[0],AL14=u[1],AR14=(AL14&~W1_CORE_M_A19)|W1_CORE_A2_19;
    u32 EL15=u[2],ER15=(EL15&~W1_CORE_M_E20)|W1_CORE_E2_20;
    u32 EL14=u[3],ER14=EL14&~W1_CORE_M_E19,ER13=u[4],EL13=ER13+W1_CORE_DE18,AL13=u[5],AR13=AL13^W1_DK;
    u32 a16s=W1_K86_A16_M-w1_S0(A15);
    u32 T16aL=a16s-w1_MAJ(A15,AL14,AL13),T16aRp=a16s-w1_MAJ(A15,AR14,AR13),T16aR=T16aRp^W1_DK;
    u32 AL12=W1_K86_E16_M-T16aL,AR12=W1_K86_E16_M-T16aRp;
    u32 EL12=(T16aL-w1_CH(EL15,EL14,EL13))-w1_S1(EL15),ER12=(T16aR-w1_CH(ER15,ER14,ER13))-w1_S1(ER15);
    u32 T15L=A15-(w1_S0(AL14)+w1_MAJ(AL14,AL13,AL12)),T15R=A15-(w1_S0(AR14)+w1_MAJ(AR14,AR13,AR12));
    u32 AL11=EL15-T15L,AR11=ER15-T15R;
    u32 EL11=T15L-(kw15l+w1_S1(EL14))-w1_CH(EL14,EL13,EL12),ER11=T15R-(kw15r+w1_S1(ER14))-w1_CH(ER14,ER13,ER12);
    u32 AL10=(EL14-AL14)+w1_S0(AL13)+w1_MAJ(AL13,AL12,AL11),AR10=(ER14-AR14)+w1_S0(AR13)+w1_MAJ(AR13,AR12,AR11);
    u32 T13L=AL13-(w1_S0(AL12)+w1_MAJ(AL12,AL11,AL10)),T13R=AR13-(w1_S0(AR12)+w1_MAJ(AR12,AR11,AR10));
    u32 AL9=EL13-T13L,AR9=ER13-T13R;
    u32 T12L=AL12-(w1_S0(AL11)+w1_MAJ(AL11,AL10,AL9)),T12R=AR12-(w1_S0(AR11)+w1_MAJ(AR11,AR10,AR9));
    u32 AL8=EL12-T12L,AR8=ER12-T12R;
    u32 T11L=AL11-(w1_S0(AL10)+w1_MAJ(AL10,AL9,AL8)),T11R=AR11-(w1_S0(AR10)+w1_MAJ(AR10,AR9,AR8));
    u32 AL7=EL11-T11L,AR7=ER11-T11R;
    oc->h_EL10=(EL14-AL10)-(W1_K40_14+w1_S1(EL13))-w1_CH(EL13,EL12,EL11);
    oc->h_ER10=(ER14-AR10)-((W1_K40_14+W1_K86_D14)+w1_S1(ER13))-w1_CH(ER13,ER12,ER11);
    oc->h_T10L=AL10-(w1_S0(AL9)+w1_MAJ(AL9,AL8,AL7)); oc->h_T10R=AR10-(w1_S0(AR9)+w1_MAJ(AR9,AR8,AR7));
    oc->h_T9L=AL9-w1_S0(AL8); oc->h_T9R=AR9-w1_S0(AL8);
    oc->h_EL9=T13L-kw13rm1-w1_S1(EL12); oc->h_ER9=T13R-kw13rm1-w1_S1(ER12);
    oc->AL8=AL8; oc->AL7=AL7; oc->AR8=AR8; oc->AR7=AR7;
    oc->EL12=EL12; oc->EL11=EL11; oc->ER12=ER12; oc->ER11=ER11;
    oc->T12L=T12L; oc->T12R=T12R; oc->T11L=T11L; oc->T11R=T11R;
    oc->brhs=0u-T12R+w1_S1(ER11)+T12L-w1_S1(EL11)+AR8-w1_S0(AR7)-AL8+w1_S0(AL7);
    oc->e1e=~ER11; oc->e2e=~EL11;
    oc->al87_m=AL8&AL7; oc->al87_x=AL8^AL7;
    oc->ar87_m=AR8&AR7; oc->ar87_x=AR8^AR7;
    oc->el1211_m=EL12&EL11; oc->el12_n=~EL12;
    oc->er1211_m=ER12&ER11; oc->er12_n=~ER12;
    oc->h_T1_8_L=AL8-w1_S0(AL7); oc->h_T1_8_R=AR8-w1_S0(AR7);
    oc->h_CE8_L=T12L-w1_S1(EL11)-W1_K40_12; oc->h_CE8_R=T12R-w1_S1(ER11)-W1_K40_12;
    oc->h_rhs12=(AR7-AL7)-(T11R-T11L);
}

/* Pure-u32 p_blk builder (0 RAM reads!) */
ALWAYS_INLINE void w1_pb_finish(const w1_oc_t *oc, u32 o_el, u32 o_er, u32 o_al, u32 o_ar,
                                u32 h_er9d, u32 w14_n, u32 dp_n, w1_pb_t *dst) {
    u32 T9L=oc->h_T9L-(oc->al87_m|(oc->al87_x&o_al));
    u32 T9R=oc->h_T9R-(oc->ar87_m|(oc->ar87_x&o_ar));
    u32 EL9=oc->h_EL9-(oc->el1211_m|(oc->el12_n&o_el));
    u32 ER9=h_er9d-(oc->er1211_m|(oc->er12_n&o_er));
    dst->EL10=o_el; dst->ER10=o_er; dst->AL6=o_al; dst->AR6=o_ar;
    dst->T9L=T9L; dst->T9R=T9R; dst->EL9=EL9; dst->ER9=ER9;
    dst->a1m=oc->AR7&o_ar; dst->a1x=oc->AR7^o_ar;
    dst->a2m=oc->AL7&o_al; dst->a2x=oc->AL7^o_al;
    dst->e1b=oc->ER11&o_er; dst->e2b=oc->EL11&o_el;
    dst->ca1=ER9-T9R; dst->ca2=EL9-T9L;
    dst->h_ER9_d=h_er9d; dst->w14=w14_n; dst->dp=dp_n;
}

LOCAL_NOINLINE void w1_make_p_blk_0(const w1_oc_t *oc, w1_pb_t *pb) {
    u32 w14=0x8b30c9eau, d13=0x80144080u;
    u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14;
    u32 AL6=EL10-oc->h_T10L, AR6=ER10-oc->h_T10R;
    w1_pb_finish(oc, EL10, ER10, AL6, AR6, oc->h_ER9-d13, w14, W1_K86_D13_R-d13, pb);
}
LOCAL_NOINLINE void w1_delta_p_blk_q7(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x0000d000u, d13_n = 0x80144080u ^ 0x00007f00u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
/* Pure-u32 literal m1 delta (w14 ^= 0x2000; 0 selects on negated constant!) */
LOCAL_NOINLINE void w1_delta_p_blk_m1(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00002000u) ? 0x00002000u : 0xffffe000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00002000u, src->dp, dst);
}
/* Pure-u32 literal m2 delta (w14 ^= 0x40000; 0 selects on negated constant, no &/| mask overhead!) */
LOCAL_NOINLINE void w1_delta_p_blk_m2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00040000u) ? 0x00040000u : 0xfffc0000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00040000u, src->dp, dst);
}
/* Pure-u32 p2 delta (w14 ^= 0x11000, d13 unchanged, dp unchanged!) */
ALWAYS_INLINE void w1_delta_p_blk_p2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00011000u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, w14_n, src->dp, dst);
}
/* Pure-u32 p09 delta (w14 ^= 0x700000, d13 ^= 0x1f8000!) */
ALWAYS_INLINE void w1_delta_p_blk_p09(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00700000u;
    u32 d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
/* Pure-u32 general delta for q7 (p=16) and p00 (p in {2,8,10,18,24,26}) */
ALWAYS_INLINE void w1_delta_p_blk_p(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = w1_k86_w14_from_p(p), d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}


LOCAL_NOINLINE u64 w1_bw_lsb_step_u(u32 E,u32 O,u16 A,u16 B,u16 C,u16 D,u16 bm,b1 ba1,b1 ba2,b1 be1,b1 be2,b1 u1_flag){
    u16 p1=A^B,g1=A&B,p2=C^D,g2=C&D,s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;
    u16 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx),p_odd=s0_^bm,g_sub=(~s0_)&bm;
    u16 t1=k1^g_sub,t2=k2^((~k1)&g_sub);
    u32 po=(u32)p_odd|((u32)p_odd<<16u),t132=(u32)t1|((u32)t1<<16u),t232=(u32)t2|((u32)t2<<16u);
    u32 isO=O&po,act=(E&~po)|isO,u1=t132^isO,u2=t232^(t132&isO),an2=act&~u2,ay2=act&u2;
    u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
    u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
    if (!u1_flag) {
        nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL); nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);
        nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL); nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
    } else {
        nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt; nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;
        nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt; nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
    }
    return nxt;
}

/* Exact 0-table, 0-varshift 32-bit fallback (shift-register loop!) */
LOCAL_NOINLINE u32 w1_eq12_check_full(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did), vv_u=w1_k86_512_vv_u_from_t(t);
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
    u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
    u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
    u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    u32 rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    u32 CA1=(CE8_R-T1_8_R-d12)+1u, CA2=(CE8_L-T1_8_L)+1u, CE1=(CE8_R-d12)+1u, CE2=CE8_L+1u;
    u32 a1m=AR6&AR5,a1x=AR6^AR5,a2m=AL6&AL5,a2x=AL6^AL5,e1b=ER10&ER9,e1e=~ER10,e2b=EL10&EL9,e2e=~EL10;
    u32 xf=W1_K86_X12;
    u64 cur=1ULL<<32u;
    for (u32 b=0u; b<32u; b++) {
        b1 ba1=(b1)(CA1&1u),ba2=(b1)(CA2&1u),be1=(b1)(CE1&1u),be2=(b1)(CE2&1u),br=(b1)(rhs12&1u);
        u32 E=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL),O=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);
        u16 bm=br?0xFFFFu:0u;
        u16 A1x=(a1x&1u)?0xFFFFu:0u,A0=(a1m&1u)?0xFFFFu:(A1x&(ba1?0x00FFu:0xFF00u));
        u16 E2e=(e2e&1u)?0xFFFFu:0u,B0=(e2b&1u)?0xFFFFu:(E2e&(be2?0x5555u:0xAAAAu));
        u16 A2x=(a2x&1u)?0xFFFFu:0u,C0=(u16)~((a2m&1u)?0xFFFFu:(A2x&(ba2?0x0F0Fu:0xF0F0u)));
        u16 E1e=(e1e&1u)?0xFFFFu:0u,D0=(u16)~((e1b&1u)?0xFFFFu:(E1e&(be1?0x3333u:0xCCCCu)));
        b1 vf=(b1)(xf&1u), vb=(b1)(vv_u&1u);
        u64 n0=(!vf||!vb)?w1_bw_lsb_step_u(E,O,A0,B0,C0,D0,bm,ba1,ba2,be1,be2,0):0ULL;
        u64 n1=(!vf||vb)?w1_bw_lsb_step_u(E,O,(u16)(A0^A1x),(u16)(B0^E2e),(u16)(C0^A2x),(u16)(D0^E1e),bm,ba1,ba2,be1,be2,1):0ULL;
        cur=n0|n1; if (!cur) return 0u;
        CA1>>=1u; CA2>>=1u; CE1>>=1u; CE2>>=1u; rhs12>>=1u;
        a1m>>=1u; a1x>>=1u; a2m>>=1u; a2x>>=1u; e1b>>=1u; e1e>>=1u; e2b>>=1u; e2e>>=1u;
        xf>>=1u; vv_u>>=1u;
    }
    return 1u;
}

/* Loop-free 4-slot scalar pk state set (each state packed into 6-bit u8: q1,q0,ca1,ca2,ce1,ce2) */
typedef struct {
    u8 p0, p1, p2, p3;
    b1 v0, v1, v2, v3, ovf;
} w1_pk_s4_t;

ALWAYS_INLINE b1 w1_s4_push(w1_pk_s4_t *d, u8 np) {
    if (d->v0 && d->p0 == np) return 1;
    if (!d->v0) { d->p0 = np; d->v0 = 1; return 1; }
    if (d->v1 && d->p1 == np) return 1;
    if (!d->v1) { d->p1 = np; d->v1 = 1; return 1; }
    if (d->v2 && d->p2 == np) return 1;
    if (!d->v2) { d->p2 = np; d->v2 = 1; return 1; }
    if (d->v3 && d->p3 == np) return 1;
    if (!d->v3) { d->p3 = np; d->v3 = 1; return 1; }
    d->ovf = 1;
    return 0;
}

ALWAYS_INLINE b1 w1_s4_one_free(w1_pk_s4_t *d, u8 pk, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 du) {
    b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
    b1 A0=m1^(x1&(b1)(ca1^ba1)), B0=b2e^(e2&(b1)(ce2^be2));
    b1 nC0=(b1)!(m2^(x2&(b1)(ca2^ba2))), nD0=(b1)!(b1e^(e1&(b1)(ce1^be1)));
    b1 t1_=A0^B0, s1_=t1_^nC0, t2_=s1_^nD0, p0=t2_^q0^nr, p1=p0^du, q0_nr=q0&nr;
    if (p0) {
        b1 c1_=(A0&B0)|(t1_&nC0), c2_=(s1_&nD0)^q0_nr, t3_=q1^c1_;
        u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)|((u8)(ca1&ba1)<<2u)|((u8)(ca2&ba2)<<3u)|((u8)(ce1&be1)<<4u)|((u8)(ce2&be2)<<5u));
        if (!w1_s4_push(d, np)) return 0;
    }
    if (p1) {
        b1 A1=A0^x1, B1=B0^e2, nC1=nC0^x2, nD1=nD0^e1, u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)|((u8)(ca1|ba1)<<2u)|((u8)(ca2|ba2)<<3u)|((u8)(ce1|be1)<<4u)|((u8)(ce2|be2)<<5u));
        if (!w1_s4_push(d, np)) return 0;
    }
    return 1;
}

ALWAYS_INLINE b1 w1_s4_one_fix(w1_pk_s4_t *d, u8 pk, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                               b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 vv) {
    b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
    b1 A=m1^(x1&(b1)(ca1^ba1^vv)), B=b2e^(e2&(b1)(ce2^be2^vv));
    b1 nC=(b1)!(m2^(x2&(b1)(ca2^ba2^vv))), nD=(b1)!(b1e^(e1&(b1)(ce1^be1^vv)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    if (!(t2_^q0^nr)) return 1;
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)
              |((u8)((ca1&ba1)|(vv&(ca1^ba1)))<<2u)|((u8)((ca2&ba2)|(vv&(ca2^ba2)))<<3u)
              |((u8)((ce1&be1)|(vv&(ce1^be1)))<<4u)|((u8)((ce2&be2)|(vv&(ce2^be2)))<<5u));
    return w1_s4_push(d, np);
}

LOCAL_NOINLINE b1 w1_pk_step_free_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                    b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    b1 du=x1^x2^e1^e2;
    if (s->v0 && !w1_s4_one_free(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_free(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_free(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_free(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}

LOCAL_NOINLINE b1 w1_pk_step_fix_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                   b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 vv) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    if (s->v0 && !w1_s4_one_fix(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_fix(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_fix(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_fix(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}

LOCAL_NOINLINE u32 w1_eq12_resume_hi(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t, w1_pk_s4_t s) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did), vv_u=w1_k86_512_vv_u_from_t(t);
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
    u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
    u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
    u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    u32 rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    u32 CA1=(CE8_R-T1_8_R-d12)+1u, CA2=(CE8_L-T1_8_L)+1u, CE1=(CE8_R-d12)+1u, CE2=CE8_L+1u;
    u32 a1m=AR6&AR5,a1x=AR6^AR5,a2m=AL6&AL5,a2x=AL6^AL5,e1b=ER10&ER9,e1e=~ER10,e2b=EL10&EL9,e2e=~EL10;
    s.ovf=0;
    for (u32 b=6u; b<32u; b++) {
        b1 ok = ((0x989A6840u >> b) & 1u)
            ? w1_pk_step_free_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b))
            : w1_pk_step_fix_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b),_WB(vv_u,b));
        if (!ok) return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    }
    return 1u;
}

/* u8 mod-64 causal b=0..5 Winner 1 eq12 pre-filter (0 RAM reads, kills ~90.8% of f13 hits!) */
LOCAL_NOINLINE u32 w1_eq12_fast_lo6(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u8 d12_6 = (u8)(4u | ((t&1u)<<3u) | (((t&1u)^1u)<<4u) | (((t>>1u)&1u)<<5u));
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u8 EL9=(u8)((u8)pb->EL9 - 1u - (u8)w), ER9=(u8)((u8)pb->ER9 - 1u - (u8)w);
    u8 AL5=(u8)(EL9 - (u8)pb->T9L), AR5=(u8)(ER9 - (u8)pb->T9R);
    u8 al6_8=(u8)AL6, ar6_8=(u8)AR6, el10_8=(u8)EL10, er10_8=(u8)ER10;
    u8 T1_8_L=(u8)((u8)oc->h_T1_8_L - (u8)(((u8)oc->AL7&(al6_8|AL5))|(al6_8&AL5)));
    u8 T1_8_R=(u8)((u8)oc->h_T1_8_R - (u8)(((u8)oc->AR7&(ar6_8|AR5))|(ar6_8&AR5)));
    u8 CE8_L=(u8)((u8)oc->h_CE8_L - (u8)(((u8)oc->EL11&el10_8)|((u8)(~(u8)oc->EL11)&EL9)));
    u8 CE8_R=(u8)((u8)oc->h_CE8_R - (u8)(((u8)oc->ER11&er10_8)|((u8)(~(u8)oc->ER11)&ER9)));
    u8 s0r=(u8)((u8)(AR6>>2u)^(u8)(AR6>>13u)^(u8)(AR6>>22u));
    u8 s0l=(u8)((u8)(AL6>>2u)^(u8)(AL6>>13u)^(u8)(AL6>>22u));
    u8 s1r=(u8)((u8)(ER10>>6u)^(u8)(ER10>>11u)^(u8)(ER10>>25u));
    u8 s1l=(u8)((u8)(EL10>>6u)^(u8)(EL10>>11u)^(u8)(EL10>>25u));
    u8 rhs12=(u8)((u8)oc->h_rhs12 - (u8)(s0r - s0l) + (u8)(s1r - s1l));
    u8 CA1=(u8)(CE8_R - T1_8_R - d12_6 + 1u), CA2=(u8)(CE8_L - T1_8_L + 1u);
    u8 CE1=(u8)(CE8_R - d12_6 + 1u), CE2=(u8)(CE8_L + 1u);
    u8 a1m=(u8)(ar6_8&AR5), a1x=(u8)(ar6_8^AR5), a2m=(u8)(al6_8&AL5), a2x=(u8)(al6_8^AL5);
    u8 e1b=(u8)(er10_8&ER9), e2b=(u8)(el10_8&EL9);
    u8 e1e=(u8)(~er10_8), e2e=(u8)(~el10_8);
    w1_pk_s4_t s={0u,0u,0u,0u,0,0,0,0,0};
    {
        b1 ba1=_WB(CA1,0), ba2=_WB(CA2,0), be1=_WB(CE1,0), be2=_WB(CE2,0), nr=(b1)!_WB(rhs12,0);
        b1 m1=_WB(a1m,0), x1=_WB(a1x,0), m2=_WB(a2m,0), x2=_WB(a2x,0);
        b1 b1e=_WB(e1b,0), e1=_WB(e1e,0), b2e=_WB(e2b,0), e2=_WB(e2e,0);
        b1 A0=m1^(x1&ba1), B0=b2e^(e2&be2), nC0=(b1)!(m2^(x2&ba2)), nD0=(b1)!(b1e^(e1&be1));
        b1 t1_=A0^B0, s1_=t1_^nC0, t2_=s1_^nD0, p0=t2_^nr, p1=p0^(x1^x2^e1^e2);
        if (!(p0|p1)) return 0u;
        if (p0) {
            b1 c1_=(A0&B0)|(t1_&nC0), c2_=s1_&nD0;
            u8 np=(u8)((u8)(c1_|c2_)|((u8)((!c1_)^c2_)<<1u));
            s.p0=np; s.v0=1;
        }
        if (p1) {
            b1 A1=A0^x1, B1=B0^e2, nC1=nC0^x2, nD1=nD0^e1, u1=A1^B1, v1=u1^nC1;
            b1 c1_=(A1&B1)|(u1&nC1), c2_=v1&nD1;
            u8 np=(u8)((u8)(c1_|c2_)|((u8)((!c1_)^c2_)<<1u)|((u8)ba1<<2u)|((u8)ba2<<3u)|((u8)be1<<4u)|((u8)be2<<5u));
            (void)w1_s4_push(&s, np);
        }
    }
    if (!w1_pk_step_free_4(&s,_WB(CA1,1),_WB(CA2,1),_WB(CE1,1),_WB(CE2,1),(b1)!_WB(rhs12,1),
                           _WB(a1m,1),_WB(a1x,1),_WB(a2m,1),_WB(a2x,1),_WB(e1b,1),_WB(e1e,1),_WB(e2b,1),_WB(e2e,1)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,2),_WB(CA2,2),_WB(CE1,2),_WB(CE2,2),(b1)!_WB(rhs12,2),
                          _WB(a1m,2),_WB(a1x,2),_WB(a2m,2),_WB(a2x,2),_WB(e1b,2),_WB(e1e,2),_WB(e2b,2),_WB(e2e,2),(b1)!_WB(t,0)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_free_4(&s,_WB(CA1,3),_WB(CA2,3),_WB(CE1,3),_WB(CE2,3),(b1)!_WB(rhs12,3),
                           _WB(a1m,3),_WB(a1x,3),_WB(a2m,3),_WB(a2x,3),_WB(e1b,3),_WB(e1e,3),_WB(e2b,3),_WB(e2e,3)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,4),_WB(CA2,4),_WB(CE1,4),_WB(CE2,4),(b1)!_WB(rhs12,4),
                          _WB(a1m,4),_WB(a1x,4),_WB(a2m,4),_WB(a2x,4),_WB(e1b,4),_WB(e1e,4),_WB(e2b,4),_WB(e2e,4),_WB(t,1)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,5),_WB(CA2,5),_WB(CE1,5),_WB(CE2,5),(b1)!_WB(rhs12,5),
                          _WB(a1m,5),_WB(a1x,5),_WB(a2m,5),_WB(a2x,5),_WB(e1b,5),_WB(e1e,5),_WB(e2b,5),_WB(e2e,5),(b1)!_WB(t,1)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    return w1_eq12_resume_hi(oc, pb, w, t, s);
}

static const w1_pb_t *g_w1_cur_pb = 0;
LOCAL_NOINLINE void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 w, u32 t) {
    if (g_w1_stop) return;
    ctx->f13_cnt++;
    if (w1_eq12_fast_lo6(ctx->oc, ctx->pb, w, t)) {
        ctx->eq12_cnt++;
        if (ctx->on_eq12) { g_w1_cur_pb = ctx->pb; ctx->on_eq12(ctx->p, ctx->m4, t, w, ctx->ud); }
    }
}

ALWAYS_INLINE b1 w1_eq13_lo_b0(const w1_oc_t *oc, const w1_pb_t *pb, b1 wb,
                                b1 *nq1, b1 *nq0, b1 *nca1, b1 *nca2, b1 *nce1, b1 *nce2, b1 *ncr1, b1 *ncr2) {
    b1 ba1=_WB(pb->ca1,0), ba2=_WB(pb->ca2,0), be1=_WB(pb->ER9,0), be2=_WB(pb->EL9,0);
    b1 ub=(b1)!wb;
    b1 A=_WB(pb->a1m,0)^(_WB(pb->a1x,0)&(b1)(ba1^ub));
    b1 B=_WB(pb->e2b,0)^(_WB(oc->e2e,0)&(b1)(be2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,0)^(_WB(pb->a2x,0)&(b1)(ba2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,0)^(_WB(oc->e1e,0)&(b1)(be1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 nr=(b1)!_WB(oc->brhs,0);
    if (!(t2_^nr)) return 0;
    b1 c1_=(A&B)|(t1_&nC), c2_=s1_&nD;
    *nq0=(b1)((!c1_)^c2_); *nq1=(b1)(c1_|c2_);
    *nca1=ub&ba1; *nca2=ub&ba2; *nce1=ub&be1; *nce2=ub&be2;
    *ncr1=0; *ncr2=0;
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b1(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,1), br_b=_WB(oc->brhs,1);
    b1 ba1=_WB(pb->ca1,1), ba2=_WB(pb->ca2,1), be1=_WB(pb->ER9,1), be2=_WB(pb->EL9,1);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,1)^(_WB(pb->a1x,1)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,1)^(_WB(oc->e2e,1)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,1)^(_WB(pb->a2x,1)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,1)^(_WB(oc->e1e,1)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(0);
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b2(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,2), br_b=_WB(oc->brhs,2);
    b1 ba1=_WB(pb->ca1,2), ba2=_WB(pb->ca2,2), be1=_WB(pb->ER9,2), be2=_WB(pb->EL9,2);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,2)^(_WB(pb->a1x,2)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,2)^(_WB(oc->e2e,2)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,2)^(_WB(pb->a2x,2)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,2)^(_WB(oc->e1e,2)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(1);
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE void w1_eq13_lo_b3(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,3), br_b=_WB(oc->brhs,3);
    b1 ba1=_WB(pb->ca1,3), ba2=_WB(pb->ca2,3), be1=_WB(pb->ER9,3), be2=_WB(pb->EL9,3);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,3)^(_WB(pb->a1x,3)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,3)^(_WB(oc->e2e,3)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,3)^(_WB(pb->a2x,3)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,3)^(_WB(oc->e1e,3)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<0u);
}

ALWAYS_INLINE b1 w1_eq13_lo_b4(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,4), br_b=_WB(oc->brhs,4);
    b1 ba1=_WB(pb->ca1,4), ba2=_WB(pb->ca2,4), be1=_WB(pb->ER9,4), be2=_WB(pb->EL9,4);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,4)^(_WB(pb->a1x,4)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,4)^(_WB(oc->e2e,4)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,4)^(_WB(pb->a2x,4)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,4)^(_WB(oc->e1e,4)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)!_WB(t,0));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE void w1_eq13_lo_b5(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,5), br_b=_WB(oc->brhs,5);
    b1 ba1=_WB(pb->ca1,5), ba2=_WB(pb->ca2,5), be1=_WB(pb->ER9,5), be2=_WB(pb->EL9,5);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,5)^(_WB(pb->a1x,5)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,5)^(_WB(oc->e2e,5)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,5)^(_WB(pb->a2x,5)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,5)^(_WB(oc->e1e,5)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<1u);
}

ALWAYS_INLINE b1 w1_eq13_lo_b6(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,6), br_b=_WB(oc->brhs,6);
    b1 ba1=_WB(pb->ca1,6), ba2=_WB(pb->ca2,6), be1=_WB(pb->ER9,6), be2=_WB(pb->EL9,6);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,6)^(_WB(pb->a1x,6)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,6)^(_WB(oc->e2e,6)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,6)^(_WB(pb->a2x,6)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,6)^(_WB(oc->e1e,6)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(_WB(t,1));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b7(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,7), br_b=_WB(oc->brhs,7);
    b1 ba1=_WB(pb->ca1,7), ba2=_WB(pb->ca2,7), be1=_WB(pb->ER9,7), be2=_WB(pb->EL9,7);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,7)^(_WB(pb->a1x,7)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,7)^(_WB(oc->e2e,7)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,7)^(_WB(pb->a2x,7)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,7)^(_WB(oc->e1e,7)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(_WB(t,1));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE void w1_eq13_lo_b8(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,8), br_b=_WB(oc->brhs,8);
    b1 ba1=_WB(pb->ca1,8), ba2=_WB(pb->ca2,8), be1=_WB(pb->ER9,8), be2=_WB(pb->EL9,8);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,8)^(_WB(pb->a1x,8)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,8)^(_WB(oc->e2e,8)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,8)^(_WB(pb->a2x,8)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,8)^(_WB(oc->e1e,8)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<2u);
}

ALWAYS_INLINE void w1_eq13_lo_b9(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,9), br_b=_WB(oc->brhs,9);
    b1 ba1=_WB(pb->ca1,9), ba2=_WB(pb->ca2,9), be1=_WB(pb->ER9,9), be2=_WB(pb->EL9,9);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,9)^(_WB(pb->a1x,9)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,9)^(_WB(oc->e2e,9)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,9)^(_WB(pb->a2x,9)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,9)^(_WB(oc->e1e,9)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<3u);
}

ALWAYS_INLINE b1 w1_eq13_lo_b10(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,10), br_b=_WB(oc->brhs,10);
    b1 ba1=_WB(pb->ca1,10), ba2=_WB(pb->ca2,10), be1=_WB(pb->ER9,10), be2=_WB(pb->EL9,10);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,10)^(_WB(pb->a1x,10)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,10)^(_WB(oc->e2e,10)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,10)^(_WB(pb->a2x,10)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,10)^(_WB(oc->e1e,10)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)(((_WB(t,1)&_WB(t,2))^_WB(t,3))^(_WB(t,1)&_WB(t,2)&_WB(t,3))));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b11(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,11), br_b=_WB(oc->brhs,11);
    b1 ba1=_WB(pb->ca1,11), ba2=_WB(pb->ca2,11), be1=_WB(pb->ER9,11), be2=_WB(pb->EL9,11);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,11)^(_WB(pb->a1x,11)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,11)^(_WB(oc->e2e,11)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,11)^(_WB(pb->a2x,11)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,11)^(_WB(oc->e1e,11)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)(((_WB(t,1)&_WB(t,2))^_WB(t,3))^(_WB(t,1)&_WB(t,2)&_WB(t,3))));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    (void)q1;
    b1 wb = (b1)((b1)!(_WB(t,7)^_WB(w,10)^_WB(w,27)));
    b1 rcb = (b1)!_WB(t,8);
    b1 dp_b = _WB(pb->dp,31), br_b = _WB(oc->brhs,31);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ub = (b1)!wb;
    b1 s_a1 = ca1 ^ _WB(pb->ca1,31) ^ ub, s_a2 = ca2 ^ _WB(pb->ca2,31) ^ ub;
    b1 s_e1 = ce1 ^ _WB(pb->ER9,31) ^ ub, s_e2 = ce2 ^ _WB(pb->EL9,31) ^ ub;
    b1 A = _WB(pb->a1m,31) ^ (_WB(pb->a1x,31) & s_a1);
    b1 B = _WB(pb->e2b,31) ^ (_WB(oc->e2e,31) & s_e2);
    b1 nC = (b1)!(_WB(pb->a2m,31) ^ (_WB(pb->a2x,31) & s_a2));
    b1 nD = (b1)!(_WB(pb->e1b,31) ^ (_WB(oc->e1e,31) & s_e1));
    if (!(A ^ B ^ nC ^ nD ^ nr ^ q0)) return;
    w1_on_f13_leaf(ctx, w | ((u32)wb << 31u), t);
}

LOCAL_NOINLINE void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,30), a1x=_WB(pb->a1x,30), a2m=_WB(pb->a2m,30), a2x=_WB(pb->a2x,30);
    b1 e1b=_WB(pb->e1b,30), e1e=_WB(oc->e1e,30), e2b=_WB(pb->e2b,30), e2e=_WB(oc->e2e,30);
    b1 ba1=_WB(pb->ca1,30), ba2=_WB(pb->ca2,30), be1=_WB(pb->ER9,30), be2=_WB(pb->EL9,30);
    b1 dp_b=_WB(pb->dp,30), br_b=_WB(oc->brhs,30);
    b1 wb = (b1)((b1)!(_WB(t,4)^_WB(w,15)^_WB(w,19)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!(_WB(w,4)^ctx->p0));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b31(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<30u),t|((u32)rcb<<8u));
}

LOCAL_NOINLINE void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,29), a1x=_WB(pb->a1x,29), a2m=_WB(pb->a2m,29), a2x=_WB(pb->a2x,29);
    b1 e1b=_WB(pb->e1b,29), e1e=_WB(oc->e1e,29), e2b=_WB(pb->e2b,29), e2e=_WB(oc->e2e,29);
    b1 ba1=_WB(pb->ca1,29), ba2=_WB(pb->ca2,29), be1=_WB(pb->ER9,29), be2=_WB(pb->EL9,29);
    b1 dp_b=_WB(pb->dp,29), br_b=_WB(oc->brhs,29);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)((b1)!_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<29u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b30(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

LOCAL_NOINLINE void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,28), a1x=_WB(pb->a1x,28), a2m=_WB(pb->a2m,28), a2x=_WB(pb->a2x,28);
    b1 e1b=_WB(pb->e1b,28), e1e=_WB(oc->e1e,28), e2b=_WB(pb->e2b,28), e2e=_WB(oc->e2e,28);
    b1 ba1=_WB(pb->ca1,28), ba2=_WB(pb->ca2,28), be1=_WB(pb->ER9,28), be2=_WB(pb->EL9,28);
    b1 dp_b=_WB(pb->dp,28), br_b=_WB(oc->brhs,28);
    b1 wb = (b1)((b1)!(_WB(t,6)^_WB(w,7)^_WB(w,24)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b29(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<28u),t);
}

LOCAL_NOINLINE void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,27), a1x=_WB(pb->a1x,27), a2m=_WB(pb->a2m,27), a2x=_WB(pb->a2x,27);
    b1 e1b=_WB(pb->e1b,27), e1e=_WB(oc->e1e,27), e2b=_WB(pb->e2b,27), e2e=_WB(oc->e2e,27);
    b1 ba1=_WB(pb->ca1,27), ba2=_WB(pb->ca2,27), be1=_WB(pb->ER9,27), be2=_WB(pb->EL9,27);
    b1 dp_b=_WB(pb->dp,27), br_b=_WB(oc->brhs,27);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<27u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b28(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

LOCAL_NOINLINE void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 p8=(b1)((_WB(t,1)&_WB(t,2))^_WB(t,3));
    b1 a1m=_WB(pb->a1m,26), a1x=_WB(pb->a1x,26), a2m=_WB(pb->a2m,26), a2x=_WB(pb->a2x,26);
    b1 e1b=_WB(pb->e1b,26), e1e=_WB(oc->e1e,26), e2b=_WB(pb->e2b,26), e2e=_WB(oc->e2e,26);
    b1 ba1=_WB(pb->ca1,26), ba2=_WB(pb->ca2,26), be1=_WB(pb->ER9,26), be2=_WB(pb->EL9,26);
    b1 dp_b=_WB(pb->dp,26), br_b=_WB(oc->brhs,26);
    b1 wb = (b1)((b1)!(_WB(w,11)^_WB(w,15)^p8));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b27(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<26u),t);
}

LOCAL_NOINLINE void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,25), a1x=_WB(pb->a1x,25), a2m=_WB(pb->a2m,25), a2x=_WB(pb->a2x,25);
    b1 e1b=_WB(pb->e1b,25), e1e=_WB(oc->e1e,25), e2b=_WB(pb->e2b,25), e2e=_WB(oc->e2e,25);
    b1 ba1=_WB(pb->ca1,25), ba2=_WB(pb->ca2,25), be1=_WB(pb->ER9,25), be2=_WB(pb->EL9,25);
    b1 dp_b=_WB(pb->dp,25), br_b=_WB(oc->brhs,25);
    b1 wb = (b1)(_WB(t,1)^_WB(t,2)^_WB(w,10)^_WB(w,14));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b26(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<25u),t|((u32)rcb_ref<<7u));
}

LOCAL_NOINLINE void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,24), a1x=_WB(pb->a1x,24), a2m=_WB(pb->a2m,24), a2x=_WB(pb->a2x,24);
    b1 e1b=_WB(pb->e1b,24), e1e=_WB(oc->e1e,24), e2b=_WB(pb->e2b,24), e2e=_WB(oc->e2e,24);
    b1 ba1=_WB(pb->ca1,24), ba2=_WB(pb->ca2,24), be1=_WB(pb->ER9,24), be2=_WB(pb->EL9,24);
    b1 dp_b=_WB(pb->dp,24), br_b=_WB(oc->brhs,24);
    b1 wb = (b1)((b1)!(_WB(w,3)^_WB(w,20)^_WB(t,5)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,6));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b25(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<24u),t);
}

LOCAL_NOINLINE void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,23), a1x=_WB(pb->a1x,23), a2m=_WB(pb->a2m,23), a2x=_WB(pb->a2x,23);
    b1 e1b=_WB(pb->e1b,23), e1e=_WB(oc->e1e,23), e2b=_WB(pb->e2b,23), e2e=_WB(oc->e2e,23);
    b1 ba1=_WB(pb->ca1,23), ba2=_WB(pb->ca2,23), be1=_WB(pb->ER9,23), be2=_WB(pb->EL9,23);
    b1 dp_b=_WB(pb->dp,23), br_b=_WB(oc->brhs,23);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(t,6));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<23u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b24(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

LOCAL_NOINLINE void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,22), a1x=_WB(pb->a1x,22), a2m=_WB(pb->a2m,22), a2x=_WB(pb->a2x,22);
    b1 e1b=_WB(pb->e1b,22), e1e=_WB(oc->e1e,22), e2b=_WB(pb->e2b,22), e2e=_WB(oc->e2e,22);
    b1 ba1=_WB(pb->ca1,22), ba2=_WB(pb->ca2,22), be1=_WB(pb->ER9,22), be2=_WB(pb->EL9,22);
    b1 dp_b=_WB(pb->dp,22), br_b=_WB(oc->brhs,22);
    b1 wb = (b1)((b1)!(_WB(t,1)^_WB(w,7)^_WB(w,11)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b23(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<22u),t|((u32)rcb_ref<<6u));
}

LOCAL_NOINLINE void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,21), a1x=_WB(pb->a1x,21), a2m=_WB(pb->a2m,21), a2x=_WB(pb->a2x,21);
    b1 e1b=_WB(pb->e1b,21), e1e=_WB(oc->e1e,21), e2b=_WB(pb->e2b,21), e2e=_WB(oc->e2e,21);
    b1 ba1=_WB(pb->ca1,21), ba2=_WB(pb->ca2,21), be1=_WB(pb->ER9,21), be2=_WB(pb->EL9,21);
    b1 dp_b=_WB(pb->dp,21), br_b=_WB(oc->brhs,21);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(1);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<21u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b22(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

LOCAL_NOINLINE void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,20), a1x=_WB(pb->a1x,20), a2m=_WB(pb->a2m,20), a2x=_WB(pb->a2x,20);
    b1 e1b=_WB(pb->e1b,20), e1e=_WB(oc->e1e,20), e2b=_WB(pb->e2b,20), e2e=_WB(oc->e2e,20);
    b1 ba1=_WB(pb->ca1,20), ba2=_WB(pb->ca2,20), be1=_WB(pb->ER9,20), be2=_WB(pb->EL9,20);
    b1 dp_b=_WB(pb->dp,20), br_b=_WB(oc->brhs,20);
    b1 wb = (b1)(ctx->p1);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(1);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b21(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<20u),t);
}

LOCAL_NOINLINE void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,19), a1x=_WB(pb->a1x,19), a2m=_WB(pb->a2m,19), a2x=_WB(pb->a2x,19);
    b1 e1b=_WB(pb->e1b,19), e1e=_WB(oc->e1e,19), e2b=_WB(pb->e2b,19), e2e=_WB(oc->e2e,19);
    b1 ba1=_WB(pb->ca1,19), ba2=_WB(pb->ca2,19), be1=_WB(pb->ER9,19), be2=_WB(pb->EL9,19);
    b1 dp_b=_WB(pb->dp,19), br_b=_WB(oc->brhs,19);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<19u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b20(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

LOCAL_NOINLINE void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,18), a1x=_WB(pb->a1x,18), a2m=_WB(pb->a2m,18), a2x=_WB(pb->a2x,18);
    b1 e1b=_WB(pb->e1b,18), e1e=_WB(oc->e1e,18), e2b=_WB(pb->e2b,18), e2e=_WB(oc->e2e,18);
    b1 ba1=_WB(pb->ca1,18), ba2=_WB(pb->ca2,18), be1=_WB(pb->ER9,18), be2=_WB(pb->EL9,18);
    b1 dp_b=_WB(pb->dp,18), br_b=_WB(oc->brhs,18);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,5));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b19(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<18u),t);
}

LOCAL_NOINLINE void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,17), a1x=_WB(pb->a1x,17), a2m=_WB(pb->a2m,17), a2x=_WB(pb->a2x,17);
    b1 e1b=_WB(pb->e1b,17), e1e=_WB(oc->e1e,17), e2b=_WB(pb->e2b,17), e2e=_WB(oc->e2e,17);
    b1 ba1=_WB(pb->ca1,17), ba2=_WB(pb->ca2,17), be1=_WB(pb->ER9,17), be2=_WB(pb->EL9,17);
    b1 dp_b=_WB(pb->dp,17), br_b=_WB(oc->brhs,17);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)((b1)!_WB(t,5));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<17u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      for (u32 m2 = 0u; m2 < 2u; m2++) {
        const w1_pb_t *sv_pb = ctx->pb; u32 sv_m4 = ctx->m4;
        if (m2) {
          if (!ctx->pb18_ok) { w1_delta_p_blk_m2(oc, pb, &ctx->pb18); ctx->pb18_ok = 1; }
          ctx->pb = &ctx->pb18; ctx->m4 = sv_m4 | 2u;
        }
        w1_eq13_b18(ctx, nq1, nq0, nca1, nca2, nce1, nce2, ncr1, ncr2, nw, t);
        if (m2) { ctx->pb = sv_pb; ctx->m4 = sv_m4; }
      }
    }
}

LOCAL_NOINLINE void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,16), a1x=_WB(pb->a1x,16), a2m=_WB(pb->a2m,16), a2x=_WB(pb->a2x,16);
    b1 e1b=_WB(pb->e1b,16), e1e=_WB(oc->e1e,16), e2b=_WB(pb->e2b,16), e2e=_WB(oc->e2e,16);
    b1 ba1=_WB(pb->ca1,16), ba2=_WB(pb->ca2,16), be1=_WB(pb->ER9,16), be2=_WB(pb->EL9,16);
    b1 dp_b=_WB(pb->dp,16), br_b=_WB(oc->brhs,16);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(w,1)^_WB(w,7)^_WB(w,11)^_WB(t,1)^ctx->p0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<16u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b17(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t|((u32)rcb<<5u));
    }
}

LOCAL_NOINLINE void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,15), a1x=_WB(pb->a1x,15), a2m=_WB(pb->a2m,15), a2x=_WB(pb->a2x,15);
    b1 e1b=_WB(pb->e1b,15), e1e=_WB(oc->e1e,15), e2b=_WB(pb->e2b,15), e2e=_WB(oc->e2e,15);
    b1 ba1=_WB(pb->ca1,15), ba2=_WB(pb->ca2,15), be1=_WB(pb->ER9,15), be2=_WB(pb->EL9,15);
    b1 dp_b=_WB(pb->dp,15), br_b=_WB(oc->brhs,15);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b16(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<15u),t);
}

LOCAL_NOINLINE void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,14), a1x=_WB(pb->a1x,14), a2m=_WB(pb->a2m,14), a2x=_WB(pb->a2x,14);
    b1 e1b=_WB(pb->e1b,14), e1e=_WB(oc->e1e,14), e2b=_WB(pb->e2b,14), e2e=_WB(oc->e2e,14);
    b1 ba1=_WB(pb->ca1,14), ba2=_WB(pb->ca2,14), be1=_WB(pb->ER9,14), be2=_WB(pb->EL9,14);
    b1 dp_b=_WB(pb->dp,14), br_b=_WB(oc->brhs,14);
    b1 wb = (b1)(ctx->np0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,4));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b15(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<14u),t);
}

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || g_w1_b13_hi >= P1_W1_CAP_B13_HI) return;
    LFSR12_TICK(g_w1_b13_l12, g_w1_b13_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,13), a1x=_WB(pb->a1x,13), a2m=_WB(pb->a2m,13), a2x=_WB(pb->a2x,13);
    b1 e1b=_WB(pb->e1b,13), e1e=_WB(oc->e1e,13), e2b=_WB(pb->e2b,13), e2e=_WB(oc->e2e,13);
    b1 ba1=_WB(pb->ca1,13), ba2=_WB(pb->ca2,13), be1=_WB(pb->ER9,13), be2=_WB(pb->EL9,13);
    b1 dp_b=_WB(pb->dp,13), br_b=_WB(oc->brhs,13);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 dc = dp_b ^ cr1, bc = br_b ^ cr2, d_and = dp_b & cr1, b_and = br_b & cr2;
    for (u32 br = 0u; br < 2u; br++) {
      b1 nq1, nq0, nca1, nca2, nce1, nce2, ncr1, ncr2, rcb_ref; u32 nw;
      if (!br) {
        b1 rbit=t2_0^q0, rc_pb=rbit^bc; rcb_ref=rc_pb^dc;
        ncr1=d_and|(rcb_ref&dc); ncr2=b_and|(rc_pb&bc);
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^(q0&t2_0), t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|0x2000u;
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1, u2=v1^nD1;
        b1 rbit=u2^q0, rc_pb=rbit^bc; rcb_ref=rc_pb^dc;
        ncr1=d_and|(rcb_ref&dc); ncr2=b_and|(rc_pb&bc);
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^(q0&u2), t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b14(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t|((u32)rcb_ref<<4u));
    }
}


/* Zero-array, zero-RAM, zero-BSS streaming lazy cache for one (q7, p1, q9) fiber */
typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb0, *pq7;
    w1_dfs_ctx_t *ctx;
    u32 q7, p1, q9, p00;
    w1_pb_t b00, bp_p2, bp_p09, bp_p09_p2;
    w1_pb_t bp13_0, bp13_1, bp13_2, bp13_3;
    w1_pb_t pb18_00, pb18_01, pb18_10, pb18_11, pb18_20, pb18_21, pb18_30, pb18_31;
    b1 b00_ok, p2_ok, p09_ok, p09p2_ok;
    b1 m1_0, m1_1, m1_2, m1_3;
    b1 m2_00, m2_01, m2_10, m2_11, m2_20, m2_21, m2_30, m2_31;
    b1 any_b6, any_b8;
} w1_fib_t;

/* Run b=12 once for a given pi in {0,1,2,3}, lazily caching bp13 and per-(pi,m4_0) pb18! */
ALWAYS_INLINE void w1_step_b12_pi(w1_fib_t *f, const w1_pb_t *bp, w1_pb_t *bp13, b1 *m1_ok,
                                  w1_pb_t *pb18_0, b1 *m2_0, w1_pb_t *pb18_1, b1 *m2_1,
                                  u32 pv, b1 pq1, b1 pq0, b1 pca1, b1 pca2, b1 pce1, b1 pce2, b1 pcr1, b1 pcr2,
                                  u32 w, u32 t) {
    const w1_oc_t *oc = f->oc;
    b1 t1t=_WB(t,1), t2t=_WB(t,2), t3t=_WB(t,3), p8=(b1)((t1t&t2t)^t3t), c8=(b1)(p8^(t1t&t2t&t3t));
    b1 rcb=(b1)!c8, dp_b=_WB(bp->dp,12), br_b=_WB(oc->brhs,12);
    b1 s1b=rcb^dp_b^pcr1, nr=(b1)!(br_b^s1b^pcr2);
    b1 a1m=_WB(bp->a1m,12), a1x=_WB(bp->a1x,12), a2m=_WB(bp->a2m,12), a2x=_WB(bp->a2x,12);
    b1 e1b=_WB(bp->e1b,12), e1e=_WB(oc->e1e,12), e2b=_WB(bp->e2b,12), e2e=_WB(oc->e2e,12);
    b1 ba1=_WB(bp->ca1,12), ba2=_WB(bp->ca2,12), be1=_WB(bp->ER9,12), be2=_WB(bp->EL9,12);
    b1 s_a1=pca1^ba1, s_a2=pca2^ba2, s_e1=pce1^be1, s_e2=pce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 ok1=t2_0^pq0^nr, ok0=ok1^(a1x^a2x^e1e^e2e);
    if (!(ok1|ok0)) return;
    if (!(*m1_ok)) { w1_delta_p_blk_m1(oc,bp,bp13); *m1_ok=1; }
    w1_dfs_ctx_t *ctx = f->ctx;
    ctx->p = pv; ctx->p0 = (b1)(pv&1u); ctx->np0 = (b1)!ctx->p0; ctx->p1 = (b1)f->p1;
    b1 q0_nr=pq0&nr;
    b1 ncr1=(dp_b&pcr1)|(rcb&(dp_b^pcr1));
    b1 ncr2=(br_b&pcr2)|(s1b&(br_b^pcr2));
    for (u32 br = 0u; br < 2u; br++) {
        if (!(br ? ok0 : ok1)) continue;
        b1 nq1, nq0, ca1_, ca2_, ce1_, ce2_; u32 nw;
        if (!br) {
            b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=pq1^c1_;
            nq0=t3_^c2_; nq1=(pq1&c1_)|(t3_&c2_);
            ca1_=pca1&ba1; ca2_=pca2&ba2; ce1_=pce1&be1; ce2_=pce2&be2; nw=w|0x1000u;
        } else {
            b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e, u1=A1^B1, v1=u1^nC1;
            b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=pq1^c1_;
            nq0=t3_^c2_; nq1=(pq1&c1_)|(t3_&c2_);
            ca1_=pca1|ba1; ca2_=pca2|ba2; ce1_=pce1|be1; ce2_=pce2|be2; nw=w;
        }
        for (u32 m0 = 0u; m0 < 2u; m0++) {
            w1_pb_t *pb18_p = m0 ? pb18_1 : pb18_0;
            b1 *m2_p = m0 ? m2_1 : m2_0;
            ctx->pb = m0 ? bp13 : bp; ctx->m4 = m0; ctx->pb18_ok = *m2_p;
            if (*m2_p) ctx->pb18 = *pb18_p;
            w1_eq13_b13(ctx, nq1, nq0, ca1_, ca2_, ce1_, ce2_, ncr1, ncr2, nw, t);
            if (!*m2_p && ctx->pb18_ok) { *pb18_p = ctx->pb18; *m2_p = 1; }
        }
    }
}

LOCAL_NOINLINE void w1_on_b11_hit(w1_fib_t *f, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || g_w1_b11_hi >= P1_W1_CAP_B11_HI) return;
    LFSR12_TICK(g_w1_b11_l12, g_w1_b11_hi);
    if (!f->p2_ok) { w1_delta_p_blk_p2(f->oc, &f->b00, &f->bp_p2); f->p2_ok = 1; }
    if (!f->p09_ok) { w1_delta_p_blk_p09(f->oc, &f->b00, f->p00^9u, &f->bp_p09); f->p09_ok = 1; }
    if (!f->p09p2_ok) { w1_delta_p_blk_p2(f->oc, &f->bp_p09, &f->bp_p09_p2); f->p09p2_ok = 1; }
    for (u32 pi = 0u; pi < 4u; pi++) {
      const w1_pb_t *bp_ = (pi==0u)?&f->b00:(pi==1u)?&f->bp_p2:(pi==2u)?&f->bp_p09:&f->bp_p09_p2;
      w1_pb_t *bp13_ = (pi==0u)?&f->bp13_0:(pi==1u)?&f->bp13_1:(pi==2u)?&f->bp13_2:&f->bp13_3;
      b1 *m1_ = (pi==0u)?&f->m1_0:(pi==1u)?&f->m1_1:(pi==2u)?&f->m1_2:&f->m1_3;
      w1_pb_t *p180_ = (pi==0u)?&f->pb18_00:(pi==1u)?&f->pb18_10:(pi==2u)?&f->pb18_20:&f->pb18_30;
      b1 *m20_ = (pi==0u)?&f->m2_00:(pi==1u)?&f->m2_10:(pi==2u)?&f->m2_20:&f->m2_30;
      w1_pb_t *p181_ = (pi==0u)?&f->pb18_01:(pi==1u)?&f->pb18_11:(pi==2u)?&f->pb18_21:&f->pb18_31;
      b1 *m21_ = (pi==0u)?&f->m2_01:(pi==1u)?&f->m2_11:(pi==2u)?&f->m2_21:&f->m2_31;
      u32 pv_ = (pi==0u)?f->p00:(pi==1u)?(f->p00|4u):(pi==2u)?(f->p00^9u):((f->p00^9u)|4u);
      w1_step_b12_pi(f,bp_,bp13_,m1_,p180_,m20_,p181_,m21_,pv_,q1,q0,ca1,ca2,ce1,ce2,cr1,cr2,w,t);
    }
}

LOCAL_NOINLINE void w1_run_fiber(w1_fib_t *f) {
    const w1_oc_t *oc = f->oc;
    const w1_pb_t *pb0 = f->pb0;
    const w1_pb_t *pq7 = f->pq7;
    b1 q7 = (b1)f->q7, p1 = (b1)f->p1;
    for (u32 w0=0u;w0<2u;w0++){ b1 q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1;
      if(!w1_eq13_lo_b0(oc,pb0,(b1)w0,&q1_1,&q0_1,&a1_1,&a2_1,&e1_1,&e2_1,&r1_1,&r2_1)) continue;
    for (u32 w1=0u;w1<2u;w1++){ b1 q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2;
      if(!w1_eq13_lo_b1(oc,pb0,q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1,(b1)w1,&q1_2,&q0_2,&a1_2,&a2_2,&e1_2,&e2_2,&r1_2,&r2_2)) continue;
    for (u32 w2=0u;w2<2u;w2++){ b1 q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3;
      if(!w1_eq13_lo_b2(oc,pb0,q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2,(b1)w2,&q1_3,&q0_3,&a1_3,&a2_3,&e1_3,&e2_3,&r1_3,&r2_3)) continue;
    for (u32 w3=0u;w3<2u;w3++){ b1 q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4; u32 t4_;
      w1_eq13_lo_b3(oc,pb0,q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3,0u,(b1)w3,&q1_4,&q0_4,&a1_4,&a2_4,&e1_4,&e2_4,&r1_4,&r2_4,&t4_);
    for (u32 w4=0u;w4<2u;w4++){ b1 q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5;
      if(!w1_eq13_lo_b4(oc,pb0,q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4,t4_,(b1)w4,&q1_5,&q0_5,&a1_5,&a2_5,&e1_5,&e2_5,&r1_5,&r2_5)) continue;
    for (u32 w5=0u;w5<2u;w5++){ b1 q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6; u32 t6_;
      w1_eq13_lo_b5(oc,pb0,q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5,t4_,(b1)w5,&q1_6,&q0_6,&a1_6,&a2_6,&e1_6,&e2_6,&r1_6,&r2_6,&t6_);
      u32 ww5=w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u);
    for (u32 w6=0u;w6<2u;w6++){ b1 q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7;
      if(!w1_eq13_lo_b6(oc,pb0,q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6,t6_,(b1)w6,&q1_7,&q0_7,&a1_7,&a2_7,&e1_7,&e2_7,&r1_7,&r2_7)) continue;
      f->any_b6 = 1;
      b1 q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8;
      if(!w1_eq13_lo_b7(oc,pq7,q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7,t6_,q7,&q1_8,&q0_8,&a1_8,&a2_8,&e1_8,&e2_8,&r1_8,&r2_8)) continue;
      for (u32 w8=0u;w8<2u;w8++){ b1 q1_9,q0_9,a1_9,a2_9,e1_9,e2_9,r1_9,r2_9; u32 t9_;
        w1_eq13_lo_b8(oc,pq7,q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8,t6_,(b1)w8,&q1_9,&q0_9,&a1_9,&a2_9,&e1_9,&e2_9,&r1_9,&r2_9,&t9_);
        f->any_b8 = 1;
        if (!f->b00_ok) {
            if (f->p00 == 0u) f->b00 = *pb0;
            else if (f->p00 == 16u) f->b00 = *pq7;
            else w1_delta_p_blk_p(oc, pq7, f->p00, &f->b00);
            f->b00_ok = 1;
        }
        b1 wb9=(b1)((b1)w5^_WB(t9_,0)^(b1)!p1);
        b1 q1_10,q0_10,a1_10,a2_10,e1_10,e2_10,r1_10,r2_10; u32 t10_;
        w1_eq13_lo_b9(oc,&f->b00,q1_9,q0_9,a1_9,a2_9,e1_9,e2_9,r1_9,r2_9,t9_,wb9,&q1_10,&q0_10,&a1_10,&a2_10,&e1_10,&e2_10,&r1_10,&r2_10,&t10_);
        u32 ww9=ww5|(w6<<6u)|(f->q7<<7u)|(w8<<8u)|((u32)wb9<<9u);
        for (u32 w10=0u;w10<2u;w10++){ b1 q1_11,q0_11,a1_11,a2_11,e1_11,e2_11,r1_11,r2_11;
          if(!w1_eq13_lo_b10(oc,&f->b00,q1_10,q0_10,a1_10,a2_10,e1_10,e2_10,r1_10,r2_10,t10_,(b1)w10,&q1_11,&q0_11,&a1_11,&a2_11,&e1_11,&e2_11,&r1_11,&r2_11)) continue;
          for (u32 w11=0u;w11<2u;w11++){ b1 q1_12,q0_12,a1_12,a2_12,e1_12,e2_12,r1_12,r2_12;
            if(!w1_eq13_lo_b11(oc,&f->b00,q1_11,q0_11,a1_11,a2_11,e1_11,e2_11,r1_11,r2_11,t10_,(b1)w11,&q1_12,&q0_12,&a1_12,&a2_12,&e1_12,&e2_12,&r1_12,&r2_12)) continue;
            w1_on_b11_hit(f,q1_12,q0_12,a1_12,a2_12,e1_12,e2_12,r1_12,r2_12,ww9|(w10<<10u)|(w11<<11u),t10_);
          }
        }
      }
    }}}}}}}
}

W1_API __attribute__((noinline)) void w1_run_outer_128x512(const w1_oc_t *oc, w1_dfs_ctx_t *ctx) {
    w1_pb_t pb0; w1_make_p_blk_0(oc, &pb0);
    w1_pb_t pq7; b1 pq7_ok = 0;
    ctx->oc = oc;
    w1_fib_t f;
    f.oc = oc; f.pb0 = &pb0; f.ctx = ctx;
    for (u32 q7=0u; q7<2u; q7++) {
        if (q7 == 0u) { f.pq7 = &pb0; }
        else { if (!pq7_ok) { w1_delta_p_blk_q7(oc, &pb0, &pq7); pq7_ok = 1; } f.pq7 = &pq7; }
        f.q7 = q7; f.any_b6 = 0; f.any_b8 = 0;
        for (u32 p1=0u; p1<2u; p1++) {
            for (u32 q9=0u; q9<2u; q9++) {
                if ((p1 | q9) && !f.any_b8) { p1 = 2u; break; }
                u32 p4 = q7 ^ p1;
                f.p1 = p1; f.q9 = q9; f.p00 = (p1<<1u)|((q9^p1)<<3u)|(p4<<4u);
                f.b00_ok=0; f.p2_ok=0; f.p09_ok=0; f.p09p2_ok=0;
                f.m1_0=0; f.m1_1=0; f.m1_2=0; f.m1_3=0;
                f.m2_00=0; f.m2_01=0; f.m2_10=0; f.m2_11=0; f.m2_20=0; f.m2_21=0; f.m2_30=0; f.m2_31=0;
                w1_run_fiber(&f);
                if (q7 == 0u && !f.any_b6) return;
            }
        }
    }
}

#endif


typedef struct { u32 c0, c1, c2, c3, mode_recon, A0_tgt, B0_tgt; const w1_oc_t *oc; } w1_cb_ud_t;
LOCAL_NOINLINE void w1_on_eq12_cb(u32 p5, u32 m4, u32 t9, u32 w13, void *ud_raw) {
  w1_cb_ud_t *ud = (w1_cb_ud_t *)ud_raw;
  if (g_w1_stop) return;
  if (g_win_f13 >= P1_CAP_F13_WIN || g_win_f12 >= P1_CAP_F12_BW) return;
  if (ud->mode_recon && (g_p2s_f12_hi >= P2_SUP_RECON_F12_HI || g_p2s_r5_hi >= P2_SUP_RECON_R5_HI)) return;
  g_win_f13++;
  const w1_oc_t *oc = ud->oc; const w1_pb_t *pb = g_w1_cur_pb;
  u32 did = k86_did_from_t(t9), d12_tw = k86_rc_from_t(t9) - g_pre_dw4_r;
  u32 f12_vv = k86_vv_u_from_t(t9), d11_val = k86_d11_at(did);
  u32 EL9_b = pb->EL9 - 1u, ER9_b = pb->ER9 - 1u;
  u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
  u32 AL5 = EL9 - pb->T9L, AR5 = ER9 - pb->T9R;
  u32 T1_8_L = oc->h_T1_8_L - cold_MAJ(oc->AL7, pb->AL6, AL5), T1_8_R = oc->h_T1_8_R - cold_MAJ(oc->AR7, pb->AR6, AR5);
  u32 CE8_L = oc->h_CE8_L - cold_CH(oc->EL11, pb->EL10, EL9), CE8_R = oc->h_CE8_R - cold_CH(oc->ER11, pb->ER10, ER9);
  u32 rhs12 = oc->h_rhs12 - (cold_S0(pb->AR6) - cold_S0(pb->AL6)) + (cold_S1(pb->ER10) - cold_S1(pb->EL10)) + d11_val;
  lsbeq_t eq12_not = {pb->AR6, AR5, pb->AL6, AL5, pb->ER10, ER9, pb->EL10, EL9, (CE8_R - T1_8_R - d12_tw) + 1u, (CE8_L - T1_8_L) + 1u, (CE8_R - d12_tw) + 1u, CE8_L + 1u, rhs12};
  u32 n12 = extract_f12_bitslice_direct(eq12_not, t9, f12_vv, ud->mode_recon ? 0u : 1u);
  if (n12 == 0u) return;
  g_surv_f12.AL8 = oc->AL8; g_surv_f12.AR8 = oc->AR8; g_surv_f12.AL7 = oc->AL7; g_surv_f12.AR7 = oc->AR7;
  g_surv_f12.AL6 = pb->AL6; g_surv_f12.AR6 = pb->AR6;
  g_surv_f12.EL11 = oc->EL11; g_surv_f12.ER11 = oc->ER11; g_surv_f12.EL10 = pb->EL10; g_surv_f12.ER10 = pb->ER10;
  g_surv_f12.T1_12_L = oc->T12L; g_surv_f12.T1_12_R = oc->T12R; g_surv_f12.T1_11_L = oc->T11L; g_surv_f12.T1_11_R = oc->T11R;
  g_surv_f12.T1_10_L = oc->h_T10L; g_surv_f12.T1_10_R = oc->h_T10R; g_surv_f12.T1_9_L = pb->T9L; g_surv_f12.T1_9_R = pb->T9R;
  g_surv_f12.T1_8_Lb = oc->h_T1_8_L; g_surv_f12.T1_8_Rb = oc->h_T1_8_R;
  g_surv_f12.CE8_Lb = oc->h_CE8_L; g_surv_f12.CE8_Rb = oc->h_CE8_R;
  g_surv_f12.EL9_b = EL9_b; g_surv_f12.ER9_b = ER9_b;
  g_surv_f12.c0 = ud->c0; g_surv_f12.c1 = ud->c1; g_surv_f12.c2 = ud->c2; g_surv_f12.c3 = ud->c3; g_surv_f12.w13 = w13; g_surv_f12.d12 = d12_tw; g_surv_f12.p5 = p5; g_surv_f12.t9 = t9; g_surv_f12.did = did; g_surv_f12.m4 = m4;
  for (u32 i12 = 0u; i12 < n12 && i12 < P1_CAP_I12 && g_win_f12 < P1_CAP_F12_BW && (!ud->mode_recon || g_p2s_f12_hi < P2_SUP_RECON_F12_HI); i12++) {
    g_surv_f12.w12 = rd_r11_10(256u + i12); g_surv_f12.i12 = i12; g_win_f12++;
    if (ud->mode_recon) SUP_HL_INC(g_p2s_f12_lo, g_p2s_f12_hi);
    if (close_f12_inner(ud->mode_recon, ud->A0_tgt, ud->B0_tgt)) return;
  }
}

LOCAL_NOINLINE void phase1_run_one_outer(u32 c0, u32 c1, u32 c2, u32 c3, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
  u32 u[6]; unpack_outer_b5k20(c0, c1, c2, c3, u);
  w1_oc_t oc; w1_build_oc(&oc, u);
  w1_cb_ud_t ud = {c0, c1, c2, c3, mode_recon, A0_tgt, B0_tgt, &oc};
  w1_dfs_ctx_t ctx = {0};
  ctx.on_eq12 = w1_on_eq12_cb; ctx.ud = &ud;
  w1_run_outer_128x512(&oc, &ctx);
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
  g_win_f13 = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  for (u32 sub = 0u; sub < P1_WIN_SUBWINS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; sub++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; blk++) {
      g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u; g_w1_b13_l12 = 1u; g_w1_b13_hi = 0u;
      for (u32 pair = 0u; pair < P1_BLK_PAIRS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; pair++) {
        for (u32 half = 0u; half < 2u && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; half++) {
          for (u32 idx = 0u; idx < P1_KREY_OUTERS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; idx++) {
            u32 rnd[8];
            independent_uniform_random256(rnd);
            phase1_run_one_outer(rnd[0], rnd[1], rnd[2], rnd[3], 0u, 0u, 0u);
          }
        }
      }
    }
  }
  return g_w1_stop ? 1u : 0u;
}

/* Phase-1 global sort + zero-copy in-place EF compression (disjoint g_scr.p1_a38_hi -> g_ef_hi!) */
LOCAL_NOINLINE void ce_core_asc(u32 ia, u32 ib) {
  if (ib >= R40_MAX_CORES) return;
  u32 ka = ((u32)g_scr.p1_a38_hi[ia] << 16u) | (u32)g_ef_lo[ia];
  u32 kb = ((u32)g_scr.p1_a38_hi[ib] << 16u) | (u32)g_ef_lo[ib];
  if (ka > kb) {
    u16 hia = g_scr.p1_a38_hi[ia], hib = g_scr.p1_a38_hi[ib];
    u16 loa = g_ef_lo[ia], lob = g_ef_lo[ib];
    u32 a39a = g_pay_a39[ia], a39b = g_pay_a39[ib];
    u32 c0a = g_pay_c0[ia], c0b = g_pay_c0[ib];
    u32 c1a = g_pay_c1[ia], c1b = g_pay_c1[ib];
    u32 c2a = g_pay_c2[ia], c2b = g_pay_c2[ib];
    u32 c3a = g_pay_c3[ia], c3b = g_pay_c3[ib];
    g_scr.p1_a38_hi[ia] = hib; g_scr.p1_a38_hi[ib] = hia;
    g_ef_lo[ia] = lob; g_ef_lo[ib] = loa;
    g_pay_a39[ia] = a39b; g_pay_a39[ib] = a39a;
    g_pay_c0[ia] = c0b; g_pay_c0[ib] = c0a;
    g_pay_c1[ia] = c1b; g_pay_c1[ib] = c1a;
    g_pay_c2[ia] = c2b; g_pay_c2[ib] = c2a;
    g_pay_c3[ia] = c3b; g_pay_c3[ib] = c3a;
  }
}
LOCAL_NOINLINE void phase1_sort_and_pack_ef(void) {
  if (g_ncores == 0u) return;
  u32 pad_cur = 0x9E3779B9u;
  u32 rem_skip = R40_MAX_CORES;
  while (g_ncores < R40_MAX_CORES) {
    while (rem_skip > 0u && p1_has_core(pad_cur, 0u)) { pad_cur++; rem_skip--; }
    p1_store_core(g_ncores, 0u, 0u, 0u, 0u, 0u, pad_cur);
    g_ncores++;
    pad_cur += 0x9E3779B9u;
  }
  for (u32 p = 1u; p < R40_SORT_PAD; p <<= 1u) {
    u32 blk = p << 1u;
    for (u32 g = 0u; g < R40_SORT_PAD; g += blk) { for (u32 t = 0u; t < p; t++) ce_core_asc(g + t, g + t + p); }
    for (u32 k = p >> 1u; k > 0u; k >>= 1u) {
      u32 lim = blk - k, step = k << 1u;
      for (u32 g = 0u; g < R40_SORT_PAD; g += blk) { for (u32 s = k; s < lim; s += step) { for (u32 t = 0u; t < k; t++) ce_core_asc(g + s + t, g + s + t + k); } }
    }
  }
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
    u32 base_i = ch * R40_CHUNK_CORES;
    u16 bh = g_scr.p1_a38_hi[base_i];
    g_ef_base[ch] = bh;
    for (u32 j = 0u; j < R40_EF_HI_BYTES; j++) g_ef_hi[ch][j] = 0u;
    for (u32 ci = 0u; ci < R40_CHUNK_CORES; ci++) {
      u32 delta = (u32)g_scr.p1_a38_hi[base_i + ci] - (u32)bh;
      if (delta > R40_EF_HI_CAP) { delta = R40_EF_HI_CAP; g_ef_hi_ovf++; }
      u32 pos = ci + delta;
      g_ef_hi[ch][pos >> 3u] |= (u8)(1u << (pos & 7u));
    }
  }
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
  const u64 lim_lo = P1_G_WIN_LO; u64 lo = 0ULL;
  while (lo < lim_lo) {
    if ((lo & 0xFFFFFFFFFFFULL) == 0ULL) {
      g_sup_eq12_lo = 0ULL; g_sup_eq12_hi = 0ULL; g_sup_ext11 = 0ULL; g_sup_bw_eq10 = 0ULL;
      g_sup_eq10 = 0ULL; g_sup_s3_calls = 0ULL; g_sup_cheq2 = 0ULL; g_sup_r5 = 0ULL;
    }
    (void)phase1_run_window(); lo++;
  }
  phase1_sort_and_pack_ef();
  return (g_ncores > 0u) ? 1u : 0u;
}

/* === Phase-2: r40_k86_p2_v10.c.inc (MODE=3, C27Z=0, W14F=1, t=8b) + r40_k86_ce_v2.c.inc (EF, k=18/18, front=0, compact=0, adj_m=6 trans) === */
typedef struct { blk16_t b0; u32 a15,b15,c15,e15,f15,g15; u32 a16_base,e16_base,c26,c27,c28,c29,w14; u32 c_r16,c_r17,c_r18; } sw_hoist_t;

#define R40_V10_C27Z 0u
#define R40_V10_W14_FIXED 1u
#define R40_V10_MODE 3u
#define R40_V10_PACK_ORIG 0u
#define R40_V10_PACK_T8 1u
#define R40_V10_DRAW_K_ARR g_scr.p2.draw_k
#define R40_V10_DRAW_T8_ARR g_scr.p2.draw_t8
/*
 * Drop-in freestanding C99 P2 (r=15..38 + fused r=39 hit helper) circuit-cut header
 * for R=40 K86_128x512 (0-FN exact vs unmodified 40-round FIPS-180-4 SHA-256).
 * Generated by emit_r40_k86_v10_final.py.
 *
 * Configuration macros (define before #include):
 *   R40_V10_C27Z      :  0 (default: 128 free bits exact when W14_FIXED=1!)
 *                       15 (with W14_FIXED=0: 144 free bits!)
 *                       18 (with W14_FIXED=1: 110 free bits, <128 reference only)
 *   R40_V10_W14_FIXED :  1 (default: b0.w[14]=0x80000000u, W[30] ADD4V->ADD3V -154 g/dr)
 *                        0 (b0.w[14] free; requires (w14&0x1FFu)!=0x1EAu for P1/P2 disjointness)
 *   R40_V10_MODE      :  3 (default: MSB t=3 w15[31:29] subcube, M3_* sparse, 3b Gray walk)
 *                        1 (t=6 Paar loop, minimal .text)
 *                        2 (t=6 2x q[5]-pair + Paar q[0..4])
 *                        4 (t=6 4x q[5]-pair + Gray(q0) + Paar q[1..4])
 *   R40_V10_PACK_ORIG :  1 (default) writes g_draw_orig_lo/hi (jntk20); 0 skips them
 *   R40_V10_PACK_T8   :  0 (default); 1 writes g_draw_t8[bi] = (u8)(a38 & 0xFFu) (R=40 v2 EF)
 *
 * Zero local arrays, zero dynamic indexing, pure C99.
 */
#ifndef R40_K86_P2_V10_C_INC
#define R40_K86_P2_V10_C_INC

#ifndef R40_V10_C27Z
#define R40_V10_C27Z 0u
#endif
#ifndef R40_V10_W14_FIXED
#define R40_V10_W14_FIXED 1u
#endif
#ifndef R40_V10_MODE
#define R40_V10_MODE 3u
#endif
#ifndef R40_V10_PACK_ORIG
#define R40_V10_PACK_ORIG 1u
#endif
#ifndef R40_V10_PACK_T8
#define R40_V10_PACK_T8 0u
#endif
#ifndef R40_V10_DRAW_K_ARR
#define R40_V10_DRAW_K_ARR g_draw_k
#endif
#ifndef R40_V10_DRAW_T8_ARR
#define R40_V10_DRAW_T8_ARR g_draw_t8
#endif
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef R40_V10_S0
#define R40_V10_ROTR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define R40_V10_S0(x) (R40_V10_ROTR((x),2u)^R40_V10_ROTR((x),13u)^R40_V10_ROTR((x),22u))
#define R40_V10_S1(x) (R40_V10_ROTR((x),6u)^R40_V10_ROTR((x),11u)^R40_V10_ROTR((x),25u))
#define R40_V10_s0(x) (R40_V10_ROTR((x),7u)^R40_V10_ROTR((x),18u)^((x)>>3u))
#define R40_V10_s1(x) (R40_V10_ROTR((x),17u)^R40_V10_ROTR((x),19u)^((x)>>10u))
#define R40_V10_CH(e,f,g) ((g)^((e)&((f)^(g))))
#define R40_V10_MAJ(a,b,c) (((a)&(b))^((a)&(c))^((b)&(c)))
#endif

#define R40_V10_FREE_BITS ((96u - (R40_V10_C27Z)) + (R40_V10_W14_FIXED ? 0u : 31u) + 32u)

/* Variable-bit masks across t=6 (w15[31:26]) and t=3 (w15[31:29]) */
#define R40_V10_M6_W17 0x003f7f80u
#define R40_V10_M3_W17 0x00387c00u
#define R40_V10_M6_W19 0xfff00fc0u
#define R40_V10_M3_W19 0x3b800e00u
#define R40_V10_M6_W21 0x07cfffffu
#define R40_V10_M3_W21 0x07cefff3u
#define R40_V10_M6_W23 0xffcff000u
#define R40_V10_M3_W23 0xfe0e5000u
#define R40_V10_M6_W24 0x007eff00u
#define R40_V10_M3_W24 0x0070f800u
#define R40_V10_M6_S1W24 0xffe01f80u
#define R40_V10_M3_S1W24 0x77001c00u
#define R40_V10_M6_S0W15 0x1ff83f00u
#define R40_V10_M3_S0W15 0x1dc03800u

typedef struct {
  u32 w17, w19, w21, w23, w25, s1w24, s1w25, s0w15, s0w17, s0w19, s0w21, s0w23;
} r40_v10_lin12_t;
typedef struct {
  u32 a15, b15, c15, e15, f15, g15;
  u32 a16_b0, e16_b0, c26, c27, c28, c29, w14;
  u32 c_r16, c_r17, c_r18, ef15_x, ab15_x;
  r40_v10_lin12_t lin_batch;
} r40_v10_batch_hoist_t;
typedef struct {
  u32 e16_top, a16_top, S1, S0, e17, a17;
} r40_v10_r16_st_t;
typedef struct {
  u32 w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
  u32 c_r17_h, c_r18_h, c_r19_h, c_r22_h;
  u32 c26_h, c27, c28_h, c29_h, c30_h, c31_h, c38_h, w14;
  r40_v10_lin12_t lin0;
} r40_v10_sub_hoist_t;

static u32 r40_v10_s0_inv(u32 y){
  static const u32 C[32] = {
    0x185744e9u, 0x30ae89d2u, 0x615d13a4u, 0xdaed63a1u, 0x9cd03a8eu, 0x08fdcc39u, 0x11fb9872u, 0x23f730e4u,
    0x5fb92521u, 0xbf724a42u, 0x57ee6948u, 0xafdcd290u, 0x76b358ecu, 0xf531f531u, 0xc36917aeu, 0xb78f9679u,
    0x4615d13eu, 0x947ce695u, 0x19a4740fu, 0x2b1facf7u, 0x4e681d07u, 0x84877ee7u, 0x385344ebu, 0x70a689d6u,
    0xf91a5745u, 0xc36917afu, 0xb78f967bu, 0x4615d13au, 0x8c2ba274u, 0x290afdcdu, 0x4a42bf73u, 0x94857ee6u
  };
  u32 x = 0u;
  for (u32 j = 0u; j < 32u; j++) { if ((y >> j) & 1u) x ^= C[j]; }
  return x;
}
/*
 * Exact b0 builder: with W14_FIXED=1 sets b0.w[14]=0x80000000u ((w14&0x1FFu)==0x000u!=0x1EAu) and W[16,18,20]==0, W[22]==w15.
 * FIX: t12 = (c1_hi << C27Z) - w11 so (s0(w12) + w11) == (c1_hi << C27Z) with ZERO carry bias!
 */
ALWAYS_INLINE blk16_t r40_v10_init_b0(u32 c0, u32 c1_hi, u32 c2, u32 c3_lo){
  blk16_t b0;
  u32 w11 = c0;
  u32 w12 = (R40_V10_C27Z == 0u) ? r40_v10_s0_inv(c1_hi - w11) : r40_v10_s0_inv((c1_hi << R40_V10_C27Z) - w11);
  u32 w14 = R40_V10_W14_FIXED ? 0x80000000u : (0x80000000u | (c3_lo & 0x7FFFFFFFu));
  /* 128-bit b0 telescoping: free b0.w[10] = c3_lo (W[16..25] bit-for-bit invariant; W[26] shifts by +w10) */
  b0.w[10] = c3_lo; b0.w[11] = w11; b0.w[12] = w12; b0.w[13] = c2; b0.w[14] = w14; b0.w[15] = 0u;
  b0.w[9] = 0u - R40_V10_s0(b0.w[10]);
  b0.w[8] = 0u - R40_V10_s0(b0.w[9]);
  b0.w[7] = 0u - R40_V10_s0(b0.w[8]);
  b0.w[6] = 0u - R40_V10_s0(b0.w[7]);
  b0.w[5] = 0u - b0.w[14] - R40_V10_s0(b0.w[6]);
  b0.w[4] = 0u - b0.w[13] - R40_V10_s0(b0.w[5]);
  b0.w[3] = 0u - b0.w[12] - R40_V10_s0(b0.w[4]);
  b0.w[2] = 0u - b0.w[11] - R40_V10_s0(b0.w[3]);
  b0.w[1] = 0u - b0.w[10] - R40_V10_s0(b0.w[2]);
  b0.w[0] = 0u - R40_V10_s1(b0.w[14]) - b0.w[9] - R40_V10_s0(b0.w[1]);
  return b0;
}

/* Exact Paar XOR-CSE for bits [18, 19, 20, 21, 22, 23, 24, 25]: cse=80 + nz=303 = 383 XOR g */
ALWAYS_INLINE void r40_v10_lin_bl8(u32 w15_0, r40_v10_lin12_t *o){
  u32 w17=R40_V10_s1(w15_0), w19=R40_V10_s1(w17), w21=R40_V10_s1(w19), w23=R40_V10_s1(w21), w24=w17<<1u, w25=R40_V10_s1(w23);
  o->w17^=w17; o->w19^=w19; o->w21^=w21; o->w23^=w23; o->w25^=w25;
  o->s1w24^=R40_V10_s1(w24); o->s1w25^=R40_V10_s1(w25);
  o->s0w15^=R40_V10_s0(w15_0); o->s0w17^=R40_V10_s0(w17); o->s0w19^=R40_V10_s0(w19); o->s0w21^=R40_V10_s0(w21); o->s0w23^=R40_V10_s0(w23);
}

#if R40_V10_MODE == 1u
/* Exact Paar XOR-CSE for bits [26, 27, 28, 29, 30, 31]: cse=43 + nz=283 = 326 XOR g */
ALWAYS_INLINE void r40_v10_lin_q6(u32 q26, r40_v10_lin12_t *o){
  u32 x0 = (q26 >> 26u) & 1u;
  u32 x1 = (q26 >> 27u) & 1u;
  u32 x2 = (q26 >> 28u) & 1u;
  u32 x3 = (q26 >> 29u) & 1u;
  u32 x4 = (q26 >> 30u) & 1u;
  u32 x5 = (q26 >> 31u) & 1u;
  u32 x6 = x1 ^ x3;
  u32 x7 = x2 ^ x4;
  u32 x8 = x0 ^ x3;
  u32 x9 = x5 ^ x6;
  u32 x10 = x0 ^ x4;
  u32 x11 = x1 ^ x5;
  u32 x12 = x0 ^ x2;
  u32 x13 = x2 ^ x5;
  u32 x14 = x5 ^ x7;
  u32 x15 = x0 ^ x7;
  u32 x16 = x0 ^ x1;
  u32 x17 = x1 ^ x2;
  u32 x18 = x1 ^ x12;
  u32 x19 = x0 ^ x6;
  u32 x20 = x2 ^ x3;
  u32 x21 = x2 ^ x8;
  u32 x22 = x2 ^ x6;
  u32 x23 = x6 ^ x12;
  u32 x24 = x1 ^ x4;
  u32 x25 = x1 ^ x10;
  u32 x26 = x1 ^ x7;
  u32 x27 = x3 ^ x4;
  u32 x28 = x4 ^ x8;
  u32 x29 = x4 ^ x6;
  u32 x30 = x6 ^ x10;
  u32 x31 = x7 ^ x8;
  u32 x32 = x6 ^ x7;
  u32 x33 = x0 ^ x5;
  u32 x34 = x2 ^ x11;
  u32 x35 = x3 ^ x5;
  u32 x36 = x5 ^ x8;
  u32 x37 = x3 ^ x13;
  u32 x38 = x8 ^ x13;
  u32 x39 = x2 ^ x9;
  u32 x40 = x4 ^ x5;
  u32 x41 = x4 ^ x11;
  u32 x42 = x7 ^ x11;
  u32 x43 = x4 ^ x9;
  u32 x44 = x9 ^ x10;
  u32 x45 = x3 ^ x14;
  u32 x46 = x8 ^ x14;
  u32 x47 = x7 ^ x9;
  u32 x48 = x9 ^ x15;
  o->w17 ^= ((x0 << 7u) | (x1 << 8u) | (x12 << 9u) | (x6 << 10u) | (x7 << 11u) | (x35 << 12u) | (x4 << 13u) | (x5 << 14u) | (x0 << 16u) | (x1 << 17u) | (x2 << 18u) | (x3 << 19u) | (x4 << 20u) | (x5 << 21u));
  o->w19 ^= ((x0 << 6u) | (x1 << 7u) | (x2 << 8u) | (x3 << 9u) | (x4 << 10u) | (x5 << 11u) | (x0 << 20u) | (x1 << 21u) | (x2 << 22u) | (x3 << 23u) | (x10 << 24u) | (x11 << 25u) | (x2 << 26u) | (x3 << 27u) | (x4 << 28u) | (x33 << 29u) | (x1 << 30u) | (x12 << 31u));
  o->w21 ^= (x4 | (x33 << 1u) | (x1 << 2u) | (x12 << 3u) | (x6 << 4u) | (x15 << 5u) | (x9 << 6u) | (x15 << 7u) | (x9 << 8u) | (x7 << 9u) | (x35 << 10u) | (x4 << 11u) | (x5 << 12u) | (x6 << 13u) | (x7 << 14u) | (x11 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x5 << 19u) | (x6 << 22u) | (x7 << 23u) | (x35 << 24u) | (x4 << 25u) | (x5 << 26u));
  o->w23 ^= ((x6 << 12u) | (x2 << 13u) | (x8 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x5 << 19u) | (x0 << 22u) | (x1 << 23u) | (x2 << 24u) | (x3 << 25u) | (x29 << 26u) | (x14 << 27u) | (x35 << 28u) | (x4 << 29u) | (x9 << 30u) | (x7 << 31u));
  o->w25 ^= (x35 | (x4 << 1u) | (x9 << 2u) | (x12 << 3u) | (x19 << 4u) | (x18 << 5u) | (x22 << 6u) | (x26 << 7u) | (x37 << 8u) | (x24 << 9u) | (x13 << 10u) | (x1 << 11u) | (x12 << 12u) | (x35 << 13u) | (x4 << 14u) | (x3 << 15u) | (x29 << 16u) | (x14 << 17u) | (x35 << 18u) | (x4 << 19u) | (x9 << 20u) | (x7 << 21u) | (x6 << 25u) | (x2 << 26u) | (x16 << 27u) | (x17 << 28u) | (x21 << 29u) | (x6 << 30u) | (x7 << 31u));
  o->s1w24 ^= ((x0 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x4 << 11u) | (x5 << 12u) | (x0 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x10 << 25u) | (x11 << 26u) | (x2 << 27u) | (x3 << 28u) | (x4 << 29u) | (x33 << 30u) | (x1 << 31u));
  o->s1w25 ^= ((x0 << 2u) | (x1 << 3u) | (x2 << 4u) | (x3 << 5u) | (x4 << 6u) | (x40 << 7u) | (x33 << 8u) | (x24 << 9u) | (x13 << 10u) | (x27 << 11u) | (x28 << 12u) | (x11 << 13u) | (x2 << 14u) | (x3 << 15u) | (x10 << 16u) | (x11 << 17u) | (x2 << 18u) | (x3 << 19u) | (x30 << 20u) | (x42 << 21u) | (x2 << 22u) | (x3 << 23u) | (x4 << 24u) | (x33 << 25u) | (x9 << 26u) | (x15 << 27u) | (x5 << 28u) | (x6 << 29u) | (x45 << 30u) | (x41 << 31u));
  o->s0w15 ^= ((x0 << 8u) | (x1 << 9u) | (x2 << 10u) | (x3 << 11u) | (x4 << 12u) | (x5 << 13u) | (x0 << 19u) | (x1 << 20u) | (x2 << 21u) | (x3 << 22u) | (x10 << 23u) | (x11 << 24u) | (x2 << 25u) | (x3 << 26u) | (x4 << 27u) | (x5 << 28u));
  o->s0w17 ^= (x12 | (x6 << 1u) | (x15 << 2u) | (x9 << 3u) | (x15 << 4u) | (x9 << 5u) | (x15 << 6u) | (x9 << 7u) | (x7 << 8u) | (x36 << 9u) | (x24 << 10u) | (x13 << 11u) | (x3 << 12u) | (x10 << 13u) | (x11 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x5 << 18u) | (x0 << 21u) | (x1 << 22u) | (x12 << 23u) | (x6 << 24u) | (x7 << 25u) | (x35 << 26u) | (x4 << 27u) | (x5 << 28u) | (x0 << 30u) | (x1 << 31u));
  o->s0w19 ^= (x1 | (x2 << 1u) | (x8 << 2u) | (x25 << 3u) | (x34 << 4u) | (x20 << 5u) | (x28 << 6u) | (x41 << 7u) | (x13 << 8u) | (x3 << 9u) | (x4 << 10u) | (x33 << 11u) | (x1 << 12u) | (x2 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x5 << 18u) | (x0 << 20u) | (x16 << 21u) | (x18 << 22u) | (x22 << 23u) | (x31 << 24u) | (x40 << 25u) | (x33 << 26u) | (x1 << 27u) | (x12 << 28u) | (x0 << 31u));
  o->s0w21 ^= ((x0 << 2u) | (x1 << 3u) | (x23 << 4u) | (x32 << 5u) | (x42 << 6u) | (x37 << 7u) | (x24 << 8u) | (x13 << 9u) | (x1 << 10u) | (x2 << 11u) | (x1 << 12u) | (x2 << 13u) | (x27 << 14u) | (x44 << 15u) | (x42 << 16u) | (x38 << 17u) | (x29 << 18u) | (x48 << 19u) | (x47 << 20u) | (x46 << 21u) | (x43 << 22u) | (x14 << 23u) | (x35 << 24u) | (x0 << 26u) | (x3 << 27u) | (x10 << 28u) | (x35 << 29u) | (x10 << 30u) | (x11 << 31u));
  o->s0w23 ^= (x4 | (x5 << 1u) | (x0 << 4u) | (x3 << 5u) | (x0 << 7u) | (x27 << 8u) | (x43 << 9u) | (x13 << 10u) | (x8 << 11u) | (x3 << 12u) | (x4 << 13u) | (x3 << 14u) | (x10 << 15u) | (x11 << 16u) | (x2 << 17u) | (x3 << 18u) | (x30 << 19u) | (x42 << 20u) | (x37 << 21u) | (x27 << 22u) | (x40 << 23u) | (x5 << 24u) | (x35 << 25u) | (x29 << 26u) | (x39 << 27u) | (x31 << 28u) | (x1 << 29u) | (x2 << 30u) | (x3 << 31u));
}
#elif R40_V10_MODE == 2u
/* Exact Paar XOR-CSE for bits [26, 27, 28, 29, 30]: cse=25 + nz=267 = 292 XOR g */
ALWAYS_INLINE void r40_v10_lin_q5(u32 q26, r40_v10_lin12_t *o){
  u32 x0 = (q26 >> 26u) & 1u;
  u32 x1 = (q26 >> 27u) & 1u;
  u32 x2 = (q26 >> 28u) & 1u;
  u32 x3 = (q26 >> 29u) & 1u;
  u32 x4 = (q26 >> 30u) & 1u;
  u32 x5 = x0 ^ x3;
  u32 x6 = x1 ^ x2;
  u32 x7 = x1 ^ x4;
  u32 x8 = x2 ^ x4;
  u32 x9 = x4 ^ x6;
  u32 x10 = x0 ^ x1;
  u32 x11 = x0 ^ x2;
  u32 x12 = x0 ^ x6;
  u32 x13 = x1 ^ x3;
  u32 x14 = x1 ^ x5;
  u32 x15 = x2 ^ x3;
  u32 x16 = x2 ^ x5;
  u32 x17 = x3 ^ x6;
  u32 x18 = x5 ^ x6;
  u32 x19 = x0 ^ x4;
  u32 x20 = x0 ^ x7;
  u32 x21 = x0 ^ x8;
  u32 x22 = x3 ^ x4;
  u32 x23 = x4 ^ x5;
  u32 x24 = x3 ^ x7;
  u32 x25 = x5 ^ x7;
  u32 x26 = x3 ^ x8;
  u32 x27 = x5 ^ x8;
  u32 x28 = x3 ^ x9;
  u32 x29 = x5 ^ x9;
  o->w17 ^= ((x0 << 7u) | (x1 << 8u) | (x11 << 9u) | (x13 << 10u) | (x8 << 11u) | (x3 << 12u) | (x4 << 13u) | (x0 << 16u) | (x1 << 17u) | (x2 << 18u) | (x3 << 19u) | (x4 << 20u));
  o->w19 ^= ((x0 << 6u) | (x1 << 7u) | (x2 << 8u) | (x3 << 9u) | (x4 << 10u) | (x0 << 20u) | (x1 << 21u) | (x2 << 22u) | (x3 << 23u) | (x19 << 24u) | (x1 << 25u) | (x2 << 26u) | (x3 << 27u) | (x4 << 28u) | (x0 << 29u) | (x1 << 30u) | (x11 << 31u));
  o->w21 ^= (x4 | (x0 << 1u) | (x1 << 2u) | (x11 << 3u) | (x13 << 4u) | (x21 << 5u) | (x13 << 6u) | (x21 << 7u) | (x13 << 8u) | (x8 << 9u) | (x3 << 10u) | (x4 << 11u) | (x13 << 13u) | (x8 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x13 << 22u) | (x8 << 23u) | (x3 << 24u) | (x4 << 25u));
  o->w23 ^= ((x13 << 12u) | (x2 << 13u) | (x5 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x0 << 22u) | (x1 << 23u) | (x2 << 24u) | (x3 << 25u) | (x24 << 26u) | (x8 << 27u) | (x3 << 28u) | (x4 << 29u) | (x13 << 30u) | (x8 << 31u));
  o->w25 ^= (x3 | (x4 << 1u) | (x13 << 2u) | (x11 << 3u) | (x14 << 4u) | (x12 << 5u) | (x17 << 6u) | (x9 << 7u) | (x15 << 8u) | (x7 << 9u) | (x2 << 10u) | (x1 << 11u) | (x11 << 12u) | (x3 << 13u) | (x4 << 14u) | (x3 << 15u) | (x24 << 16u) | (x8 << 17u) | (x3 << 18u) | (x4 << 19u) | (x13 << 20u) | (x8 << 21u) | (x13 << 25u) | (x2 << 26u) | (x10 << 27u) | (x6 << 28u) | (x16 << 29u) | (x13 << 30u) | (x8 << 31u));
  o->s1w24 ^= ((x0 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x4 << 11u) | (x0 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x19 << 25u) | (x1 << 26u) | (x2 << 27u) | (x3 << 28u) | (x4 << 29u) | (x0 << 30u) | (x1 << 31u));
  o->s1w25 ^= ((x0 << 2u) | (x1 << 3u) | (x2 << 4u) | (x3 << 5u) | (x4 << 6u) | (x4 << 7u) | (x0 << 8u) | (x7 << 9u) | (x2 << 10u) | (x22 << 11u) | (x23 << 12u) | (x1 << 13u) | (x2 << 14u) | (x3 << 15u) | (x19 << 16u) | (x1 << 17u) | (x2 << 18u) | (x3 << 19u) | (x25 << 20u) | (x9 << 21u) | (x2 << 22u) | (x3 << 23u) | (x4 << 24u) | (x0 << 25u) | (x13 << 26u) | (x21 << 27u) | (x13 << 29u) | (x26 << 30u) | (x7 << 31u));
  o->s0w15 ^= ((x0 << 8u) | (x1 << 9u) | (x2 << 10u) | (x3 << 11u) | (x4 << 12u) | (x0 << 19u) | (x1 << 20u) | (x2 << 21u) | (x3 << 22u) | (x19 << 23u) | (x1 << 24u) | (x2 << 25u) | (x3 << 26u) | (x4 << 27u));
  o->s0w17 ^= (x11 | (x13 << 1u) | (x21 << 2u) | (x13 << 3u) | (x21 << 4u) | (x13 << 5u) | (x21 << 6u) | (x13 << 7u) | (x8 << 8u) | (x5 << 9u) | (x7 << 10u) | (x2 << 11u) | (x3 << 12u) | (x19 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x0 << 21u) | (x1 << 22u) | (x11 << 23u) | (x13 << 24u) | (x8 << 25u) | (x3 << 26u) | (x4 << 27u) | (x0 << 30u) | (x1 << 31u));
  o->s0w19 ^= (x1 | (x2 << 1u) | (x5 << 2u) | (x20 << 3u) | (x6 << 4u) | (x15 << 5u) | (x23 << 6u) | (x7 << 7u) | (x2 << 8u) | (x3 << 9u) | (x4 << 10u) | (x0 << 11u) | (x1 << 12u) | (x2 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x0 << 20u) | (x10 << 21u) | (x12 << 22u) | (x17 << 23u) | (x27 << 24u) | (x4 << 25u) | (x0 << 26u) | (x1 << 27u) | (x11 << 28u) | (x0 << 31u));
  o->s0w21 ^= ((x0 << 2u) | (x1 << 3u) | (x18 << 4u) | (x28 << 5u) | (x9 << 6u) | (x15 << 7u) | (x7 << 8u) | (x2 << 9u) | (x1 << 10u) | (x2 << 11u) | (x1 << 12u) | (x2 << 13u) | (x22 << 14u) | (x25 << 15u) | (x9 << 16u) | (x16 << 17u) | (x24 << 18u) | (x29 << 19u) | (x28 << 20u) | (x27 << 21u) | (x24 << 22u) | (x8 << 23u) | (x3 << 24u) | (x0 << 26u) | (x3 << 27u) | (x19 << 28u) | (x3 << 29u) | (x19 << 30u) | (x1 << 31u));
  o->s0w23 ^= (x4 | (x0 << 4u) | (x3 << 5u) | (x0 << 7u) | (x22 << 8u) | (x24 << 9u) | (x2 << 10u) | (x5 << 11u) | (x3 << 12u) | (x4 << 13u) | (x3 << 14u) | (x19 << 15u) | (x1 << 16u) | (x2 << 17u) | (x3 << 18u) | (x25 << 19u) | (x9 << 20u) | (x15 << 21u) | (x22 << 22u) | (x4 << 23u) | (x3 << 25u) | (x24 << 26u) | (x17 << 27u) | (x27 << 28u) | (x1 << 29u) | (x2 << 30u) | (x3 << 31u));
}
ALWAYS_INLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
  o->w17 ^= 0x00205000u;
  o->w19 ^= 0x22000800u;
  o->w21 ^= 0x05089542u;
  o->w23 ^= 0x58080000u;
  o->w25 ^= 0x00162505u;
  o->s1w24 ^= 0x44001000u;
  o->s1w25 ^= 0xd6222580u;
  o->s0w15 ^= 0x11002000u;
  o->s0w17 ^= 0x14044aa8u;
  o->s0w19 ^= 0x06040990u;
  o->s0w21 ^= 0xa1fb82c0u;
  o->s0w23 ^= 0x0bb10602u;
}
#elif R40_V10_MODE == 4u
/* Exact Paar XOR-CSE for bits [27, 28, 29, 30]: cse=11 + nz=242 = 253 XOR g */
LOCAL_NOINLINE void r40_v10_lin_q4(u32 q26, r40_v10_lin12_t *o){
  u32 x0 = (q26 >> 27u) & 1u;
  u32 x1 = (q26 >> 28u) & 1u;
  u32 x2 = (q26 >> 29u) & 1u;
  u32 x3 = (q26 >> 30u) & 1u;
  u32 x4 = x0 ^ x1;
  u32 x5 = x2 ^ x3;
  u32 x6 = x0 ^ x2;
  u32 x7 = x1 ^ x2;
  u32 x8 = x2 ^ x4;
  u32 x9 = x0 ^ x3;
  u32 x10 = x1 ^ x3;
  u32 x11 = x3 ^ x4;
  u32 x12 = x0 ^ x5;
  u32 x13 = x1 ^ x5;
  u32 x14 = x4 ^ x5;
  o->w17 ^= ((x0 << 8u) | (x1 << 9u) | (x6 << 10u) | (x10 << 11u) | (x2 << 12u) | (x3 << 13u) | (x0 << 17u) | (x1 << 18u) | (x2 << 19u) | (x3 << 20u));
  o->w19 ^= ((x0 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x0 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x0 << 25u) | (x1 << 26u) | (x2 << 27u) | (x3 << 28u) | (x0 << 30u) | (x1 << 31u));
  o->w21 ^= (x3 | (x0 << 2u) | (x1 << 3u) | (x6 << 4u) | (x10 << 5u) | (x6 << 6u) | (x10 << 7u) | (x6 << 8u) | (x10 << 9u) | (x2 << 10u) | (x3 << 11u) | (x6 << 13u) | (x10 << 14u) | (x0 << 15u) | (x1 << 16u) | (x2 << 17u) | (x3 << 18u) | (x6 << 22u) | (x10 << 23u) | (x2 << 24u) | (x3 << 25u));
  o->w23 ^= ((x6 << 12u) | (x1 << 13u) | (x2 << 14u) | (x0 << 15u) | (x1 << 16u) | (x2 << 17u) | (x3 << 18u) | (x0 << 23u) | (x1 << 24u) | (x2 << 25u) | (x12 << 26u) | (x10 << 27u) | (x2 << 28u) | (x3 << 29u) | (x6 << 30u) | (x10 << 31u));
  o->w25 ^= (x2 | (x3 << 1u) | (x6 << 2u) | (x1 << 3u) | (x6 << 4u) | (x4 << 5u) | (x8 << 6u) | (x11 << 7u) | (x7 << 8u) | (x9 << 9u) | (x1 << 10u) | (x0 << 11u) | (x1 << 12u) | (x2 << 13u) | (x3 << 14u) | (x2 << 15u) | (x12 << 16u) | (x10 << 17u) | (x2 << 18u) | (x3 << 19u) | (x6 << 20u) | (x10 << 21u) | (x6 << 25u) | (x1 << 26u) | (x0 << 27u) | (x4 << 28u) | (x7 << 29u) | (x6 << 30u) | (x10 << 31u));
  o->s1w24 ^= ((x0 << 8u) | (x1 << 9u) | (x2 << 10u) | (x3 << 11u) | (x0 << 22u) | (x1 << 23u) | (x2 << 24u) | (x3 << 25u) | (x0 << 26u) | (x1 << 27u) | (x2 << 28u) | (x3 << 29u) | (x0 << 31u));
  o->s1w25 ^= ((x0 << 3u) | (x1 << 4u) | (x2 << 5u) | (x3 << 6u) | (x3 << 7u) | (x9 << 9u) | (x1 << 10u) | (x5 << 11u) | (x5 << 12u) | (x0 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x0 << 17u) | (x1 << 18u) | (x2 << 19u) | (x12 << 20u) | (x11 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x6 << 26u) | (x10 << 27u) | (x6 << 29u) | (x13 << 30u) | (x9 << 31u));
  o->s0w15 ^= ((x0 << 9u) | (x1 << 10u) | (x2 << 11u) | (x3 << 12u) | (x0 << 20u) | (x1 << 21u) | (x2 << 22u) | (x3 << 23u) | (x0 << 24u) | (x1 << 25u) | (x2 << 26u) | (x3 << 27u));
  o->s0w17 ^= (x1 | (x6 << 1u) | (x10 << 2u) | (x6 << 3u) | (x10 << 4u) | (x6 << 5u) | (x10 << 6u) | (x6 << 7u) | (x10 << 8u) | (x2 << 9u) | (x9 << 10u) | (x1 << 11u) | (x2 << 12u) | (x3 << 13u) | (x0 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x0 << 22u) | (x1 << 23u) | (x6 << 24u) | (x10 << 25u) | (x2 << 26u) | (x3 << 27u) | (x0 << 31u));
  o->s0w19 ^= (x0 | (x1 << 1u) | (x2 << 2u) | (x9 << 3u) | (x4 << 4u) | (x7 << 5u) | (x5 << 6u) | (x9 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x0 << 12u) | (x1 << 13u) | (x0 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x0 << 21u) | (x4 << 22u) | (x8 << 23u) | (x13 << 24u) | (x3 << 25u) | (x0 << 27u) | (x1 << 28u));
  o->s0w21 ^= ((x0 << 3u) | (x8 << 4u) | (x14 << 5u) | (x11 << 6u) | (x7 << 7u) | (x9 << 8u) | (x1 << 9u) | (x0 << 10u) | (x1 << 11u) | (x0 << 12u) | (x1 << 13u) | (x5 << 14u) | (x12 << 15u) | (x11 << 16u) | (x7 << 17u) | (x12 << 18u) | (x14 << 19u) | (x14 << 20u) | (x13 << 21u) | (x12 << 22u) | (x10 << 23u) | (x2 << 24u) | (x2 << 27u) | (x3 << 28u) | (x2 << 29u) | (x3 << 30u) | (x0 << 31u));
  o->s0w23 ^= (x3 | (x2 << 5u) | (x5 << 8u) | (x12 << 9u) | (x1 << 10u) | (x2 << 11u) | (x2 << 12u) | (x3 << 13u) | (x2 << 14u) | (x3 << 15u) | (x0 << 16u) | (x1 << 17u) | (x2 << 18u) | (x12 << 19u) | (x11 << 20u) | (x7 << 21u) | (x5 << 22u) | (x3 << 23u) | (x2 << 25u) | (x12 << 26u) | (x8 << 27u) | (x13 << 28u) | (x0 << 29u) | (x1 << 30u) | (x2 << 31u));
}
ALWAYS_INLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
  o->w17 ^= 0x00205000u;
  o->w19 ^= 0x22000800u;
  o->w21 ^= 0x05089542u;
  o->w23 ^= 0x58080000u;
  o->w25 ^= 0x00162505u;
  o->s1w24 ^= 0x44001000u;
  o->s1w25 ^= 0xd6222580u;
  o->s0w15 ^= 0x11002000u;
  o->s0w17 ^= 0x14044aa8u;
  o->s0w19 ^= 0x06040990u;
  o->s0w21 ^= 0xa1fb82c0u;
  o->s0w23 ^= 0x0bb10602u;
}
ALWAYS_INLINE void r40_v10_flip_q0(r40_v10_lin12_t *o){
  o->w17 ^= 0x00010280u;
  o->w19 ^= 0xa1100040u;
  o->w21 ^= 0x000000aau;
  o->w23 ^= 0x00404000u;
  o->w25 ^= 0x28001038u;
  o->s1w24 ^= 0x42200080u;
  o->s1w25 ^= 0x0a111104u;
  o->s0w15 ^= 0x00880100u;
  o->s0w17 ^= 0x40a02255u;
  o->s0w19 ^= 0x9570084cu;
  o->s0w21 ^= 0x542a8014u;
  o->s0w23 ^= 0x10088890u;
}
#elif R40_V10_MODE == 3u
/* Exact Paar XOR-CSE for bits [26, 27, 28]: cse=4 + nz=196 = 200 XOR g */
ALWAYS_INLINE void r40_v10_lin_qlo3(u32 q26, r40_v10_lin12_t *o){ r40_v10_lin_bl8(q26, o); }
ALWAYS_INLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
  o->w17 ^= 0x00205000u;
  o->w19 ^= 0x22000800u;
  o->w21 ^= 0x05089542u;
  o->w23 ^= 0x58080000u;
  o->w25 ^= 0x00162505u;
  o->s1w24 ^= 0x44001000u;
  o->s1w25 ^= 0xd6222580u;
  o->s0w15 ^= 0x11002000u;
  o->s0w17 ^= 0x14044aa8u;
  o->s0w19 ^= 0x06040990u;
  o->s0w21 ^= 0xa1fb82c0u;
  o->s0w23 ^= 0x0bb10602u;
}
ALWAYS_INLINE void r40_v10_flip_q4(r40_v10_lin12_t *o){
  o->w17 ^= 0x00102800u;
  o->w19 ^= 0x11000400u;
  o->w21 ^= 0x02844aa1u;
  o->w23 ^= 0xac040000u;
  o->w25 ^= 0x802b4282u;
  o->s1w24 ^= 0x22000800u;
  o->s1w25 ^= 0xc9311ac0u;
  o->s0w15 ^= 0x08801000u;
  o->s0w17 ^= 0x0a022554u;
  o->s0w19 ^= 0x030204c8u;
  o->s0w21 ^= 0x50fdc160u;
  o->s0w23 ^= 0x14d8a301u;
}
ALWAYS_INLINE void r40_v10_flip_q3(r40_v10_lin12_t *o){
  o->w17 ^= 0x00081400u;
  o->w19 ^= 0x08800200u;
  o->w21 ^= 0x01422550u;
  o->w23 ^= 0x56025000u;
  o->w25 ^= 0x6215a155u;
  o->s1w24 ^= 0x11000400u;
  o->s1w25 ^= 0x64989820u;
  o->s0w15 ^= 0x04400800u;
  o->s0w17 ^= 0x050112aau;
  o->s0w19 ^= 0x01810264u;
  o->s0w21 ^= 0x297ec0b0u;
  o->s0w23 ^= 0x9e6c5b20u;
}
#else
#error "R40_V10_MODE must be 1, 2, 3, or 4"
#endif

ALWAYS_INLINE r40_v10_batch_hoist_t r40_v10_hoist_batch(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh;
  bh.a15 = sw.a15; bh.b15 = sw.b15; bh.c15 = sw.c15;
  bh.e15 = sw.e15; bh.f15 = sw.f15; bh.g15 = sw.g15;
  bh.a16_b0 = sw.a16_base + batch_off; bh.e16_b0 = sw.e16_base + batch_off;
  bh.c26 = sw.c26; bh.c27 = sw.c27; bh.c28 = sw.c28; bh.c29 = sw.c29 + batch_off;
  bh.w14 = sw.w14;
  bh.c_r16 = sw.c_r16; bh.c_r17 = sw.c_r17; bh.c_r18 = sw.c_r18;
  bh.ef15_x = sw.e15 ^ sw.f15; bh.ab15_x = sw.a15 ^ sw.b15;
  u32 w17 = R40_V10_s1(batch_off), w19 = R40_V10_s1(w17), w21 = R40_V10_s1(w19);
  u32 w23 = R40_V10_s1(w21), w24 = w17 << 1u, w25 = R40_V10_s1(w23);
  bh.lin_batch.w17 = w17; bh.lin_batch.w19 = w19; bh.lin_batch.w21 = w21;
  bh.lin_batch.w23 = w23; bh.lin_batch.w25 = w25;
  bh.lin_batch.s1w24 = R40_V10_s1(w24); bh.lin_batch.s1w25 = R40_V10_s1(w25);
  bh.lin_batch.s0w15 = R40_V10_s0(batch_off); bh.lin_batch.s0w17 = R40_V10_s0(w17);
  bh.lin_batch.s0w19 = R40_V10_s0(w19); bh.lin_batch.s0w21 = R40_V10_s0(w21);
  bh.lin_batch.s0w23 = R40_V10_s0(w23);
  return bh;
}

ALWAYS_INLINE void r40_v10_sflip_gap(u32 base, u32 *out, u32 *p, u32 s, u32 lo, u32 hi){
  u32 pv = *p, ov = *out;
  for (u32 i = lo; i < hi; i++){
    u32 bi = (base >> i) & 1u;
    ov |= (bi ^ pv) << i;
    pv = pv & (bi ^ s);
  }
  *out = ov; *p = pv;
}
ALWAYS_INLINE void r40_v10_sflip_hit(u32 base, u32 *out, u32 *p, u32 *s, u32 s2, u32 i){
  u32 bi = (base >> i) & 1u, pv = *p, sv = *s;
  if (pv == 0u){ *out |= (bi ^ 1u) << i; *p = bi ^ s2; *s = s2; }
  else {
    u32 bp = bi ^ pv, bs2 = bi ^ s2, eq = (sv ^ s2) ^ 1u;
    *out |= (bp ^ 1u) << i; *p = bs2 ^ (pv & (eq ^ bs2)); *s = s2;
  }
}
/* Exact k=5 (q -> q|32, bit 31 flip) r=16 update: 82g e17 + 91g a17 = 173g! */
ALWAYS_INLINE void r40_v10_r16_k5(const r40_v10_r16_st_t *st, u32 ef15_x31, u32 ab15_x31, u32 *e17_o, u32 *a17_o){
  u32 s1_6 = (st->S1 >> 6u) & 1u, s1_20 = (st->S1 >> 20u) & 1u, s1_25 = (st->S1 >> 25u) & 1u;
  u32 s0_9 = (st->S0 >> 9u) & 1u, s0_18 = (st->S0 >> 18u) & 1u, s0_29 = (st->S0 >> 29u) & 1u;
  u32 eb = st->e17, eo = eb & 0x3Fu, p, s;
  { u32 b6 = (eb >> 6u) & 1u; eo |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
  r40_v10_sflip_gap(eb, &eo, &p, s, 7u, 20u);
  r40_v10_sflip_hit(eb, &eo, &p, &s, s1_20, 20u);
  r40_v10_sflip_gap(eb, &eo, &p, s, 21u, 25u);
  r40_v10_sflip_hit(eb, &eo, &p, &s, s1_25, 25u);
  r40_v10_sflip_gap(eb, &eo, &p, s, 26u, 31u);
  eo |= (((eb >> 31u) & 1u) ^ p ^ ef15_x31) << 31u;
  u32 ab = st->a17, ao = ab & 0x3Fu;
  { u32 b6 = (ab >> 6u) & 1u; ao |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
  r40_v10_sflip_gap(ab, &ao, &p, s, 7u, 9u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_9, 9u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 10u, 18u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_18, 18u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 19u, 20u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s1_20, 20u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 21u, 25u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s1_25, 25u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 26u, 29u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_29, 29u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 30u, 31u);
  ao |= (((ab >> 31u) & 1u) ^ p ^ ef15_x31 ^ ab15_x31) << 31u;
  *e17_o = eo; *a17_o = ao;
}
ALWAYS_INLINE r40_v10_r16_st_t r40_v10_r16_step(const r40_v10_r16_st_t *p, u32 k, u32 f15, u32 a15, u32 ef15_x, u32 ab15_x){
  r40_v10_r16_st_t n;
  u32 bit_add = 1u << (26u + k), m_top = 0u - bit_add;
  u32 ne = p->e16_top + bit_add, na = p->a16_top + bit_add;
  u32 nS1 = p->S1 ^ R40_V10_S1(ne ^ p->e16_top);
  u32 nS0 = p->S0 ^ R40_V10_S0(na ^ p->a16_top);
  u32 dCH = ((f15 ^ (ne & ef15_x)) - (f15 ^ (p->e16_top & ef15_x))) & m_top;
  u32 dMJ = ((a15 ^ ((na ^ a15) & ab15_x)) - (a15 ^ ((p->a16_top ^ a15) & ab15_x))) & m_top;
  u32 dt1 = (nS1 - p->S1) + dCH;
  n.e16_top = ne; n.a16_top = na; n.S1 = nS1; n.S0 = nS0;
  n.e17 = p->e17 + dt1;
  n.a17 = p->a17 + dt1 + (nS0 - p->S0) + dMJ;
  return n;
}

#if R40_V10_MODE == 3u
ALWAYS_INLINE r40_v10_sub_hoist_t r40_v10_hoist_sub3(const r40_v10_batch_hoist_t *bh, u32 batch_off, u32 bl18, const r40_v10_lin12_t *lin_bl, u32 qlo26){
  r40_v10_sub_hoist_t h;
  h.w15_0 = batch_off | bl18 | qlo26;
  h.a16_0 = bh->a16_b0 + bl18 + qlo26; h.e16_0 = bh->e16_b0 + bl18 + qlo26;
  h.xab16_lo = (h.a16_0 ^ bh->a15) & 0x1FFFFFFFu;
  h.xef16_lo = (h.e16_0 ^ bh->e15) & 0x1FFFFFFFu;
  r40_v10_lin12_t l0 = *lin_bl;
  r40_v10_lin_qlo3(qlo26, &l0);
  h.lin0 = l0;
  h.c_r17_h = bh->c_r17 + (l0.w17 & ~R40_V10_M3_W17);
  h.c_r18_h = bh->c_r18;
  h.c_r19_h = h.e16_0 + 0x240ca1ccu + (l0.w19 & ~R40_V10_M3_W19);
  h.c_r22_h = 0x5cb0a9dcu + h.w15_0;
  h.c26_h = bh->c26 + (l0.s1w24 & ~R40_V10_M3_S1W24) + (l0.w19 & ~R40_V10_M3_W19);
  h.c27 = (R40_V10_C27Z == 0u) ? bh->c27 : (bh->c27 & (0u - (1u << R40_V10_C27Z)));
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M3_W21);
  h.c29_h = bh->c29 + bl18 + qlo26;
  h.c30_h = (R40_V10_W14_FIXED ? 0x80000000u : bh->w14) + (l0.w23 & ~R40_V10_M3_W23) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c31_h = h.w15_0 + ((l0.w17 << 1u) & ~R40_V10_M3_W24);
  h.c38_h = 0x81c2c92eu + h.w15_0;
  h.w14 = bh->w14;
  return h;
}
#else
ALWAYS_INLINE r40_v10_sub_hoist_t r40_v10_hoist_bl6(const r40_v10_batch_hoist_t *bh, u32 batch_off, u32 bl18){
  r40_v10_sub_hoist_t h;
  h.w15_0 = batch_off | bl18;
  h.a16_0 = bh->a16_b0 + bl18; h.e16_0 = bh->e16_b0 + bl18;
  h.xab16_lo = (h.a16_0 ^ bh->a15) & 0x03FFFFFFu;
  h.xef16_lo = (h.e16_0 ^ bh->e15) & 0x03FFFFFFu;
  r40_v10_lin12_t l0 = bh->lin_batch;
  r40_v10_lin_bl8(bl18, &l0);
  h.lin0 = l0;
  h.c_r17_h = bh->c_r17 + (l0.w17 & ~R40_V10_M6_W17);
  h.c_r18_h = bh->c_r18;
  h.c_r19_h = h.e16_0 + 0x240ca1ccu + (l0.w19 & ~R40_V10_M6_W19);
  h.c_r22_h = 0x5cb0a9dcu + h.w15_0;
  h.c26_h = bh->c26 + (l0.s1w24 & ~R40_V10_M6_S1W24) + (l0.w19 & ~R40_V10_M6_W19);
  h.c27 = (R40_V10_C27Z == 0u) ? bh->c27 : (bh->c27 & (0u - (1u << R40_V10_C27Z)));
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M6_W21);
  h.c29_h = bh->c29 + bl18;
  h.c30_h = R40_V10_W14_FIXED ? 0x80000000u : bh->w14;
  h.c31_h = h.w15_0 + ((l0.w17 << 1u) & ~R40_V10_M6_W24);
  h.c38_h = 0x81c2c92eu + h.w15_0;
  h.w14 = bh->w14;
  return h;
}
#endif

#define R40_V10_RND(w_expr, kval) do { \
  u32 _t1 = (h + (kval)) + (w_expr) + R40_V10_S1(e) + R40_V10_CH(e,f,g); \
  u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b); \
  xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while(0)

ALWAYS_INLINE u32 r40_v10_eval_lane(const r40_v10_batch_hoist_t *bh, const r40_v10_sub_hoist_t *sh, const r40_v10_lin12_t *lq, u32 q_hi_shifted, u32 e17, u32 a17){
#if R40_V10_MODE == 3u
  u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
  u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
  u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
  u32 mw17 = R40_V10_M3_W17, mw19 = R40_V10_M3_W19, mw21 = R40_V10_M3_W21, mw24 = R40_V10_M3_W24, ms1w24 = R40_V10_M3_S1W24;
#else
  u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
  u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xFC000000u);
  u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xFC000000u);
  u32 mw17 = R40_V10_M6_W17, mw19 = R40_V10_M6_W19, mw21 = R40_V10_M6_W21, mw24 = R40_V10_M6_W24, ms1w24 = R40_V10_M6_S1W24;
#endif
  u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
  u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
  u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
  { u32 _t1 = sh->c_r17_h + (w17 & mw17) + R40_V10_S1(e) + (g ^ (e & xef));
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = sh->c_r18_h + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = sh->c_r19_h + q_hi_shifted + (w19 & mw19) + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(0u, 0x2de92c6fu);
  R40_V10_RND(w21, 0x4a7484aau);
  { u32 _t1 = h + sh->c_r22_h + q_hi_shifted + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(w23, 0x76f988dau);
  R40_V10_RND(w24, 0x983e5152u);
  R40_V10_RND(w25, 0xa831c66du);
  u32 w26 = sh->c26_h + (lq->s1w24 & ms1w24) + (w19 & mw19);
  R40_V10_RND(w26, 0xb00327c8u);
  u32 w27 = lq->s1w25 + sh->c27;
  R40_V10_RND(w27, 0xbf597fc7u);
  u32 w28 = R40_V10_s1(w26) + sh->c28_h + (w21 & mw21);
  R40_V10_RND(w28, 0xc6e00bf3u);
  u32 w29 = R40_V10_s1(w27) + sh->c29_h + q_hi_shifted;
  R40_V10_RND(w29, 0xd5a79147u);
#if R40_V10_MODE == 3u
  u32 w30 = R40_V10_s1(w28) + sh->c30_h + (w23 & R40_V10_M3_W23) + (lq->s0w15 & R40_V10_M3_S0W15);
#else
  u32 w30 = R40_V10_s1(w28) + w23 + (R40_V10_W14_FIXED ? (lq->s0w15 ^ 0x80000000u) : (lq->s0w15 + sh->w14));
#endif
  R40_V10_RND(w30, 0x06ca6351u);
  u32 w31 = R40_V10_s1(w29) + sh->c31_h + ((w24 & mw24) | q_hi_shifted);
  R40_V10_RND(w31, 0x14292967u);
  u32 w32 = R40_V10_s1(w30) + w25 + lq->s0w17;
  R40_V10_RND(w32, 0x27b70a85u);
  u32 w33 = R40_V10_s1(w31) + w26 + w17;
  R40_V10_RND(w33, 0x2e1b2138u);
  u32 w34 = R40_V10_s1(w32) + w27 + lq->s0w19;
  R40_V10_RND(w34, 0x4d2c6dfcu);
  u32 w35 = R40_V10_s1(w33) + w28 + w19;
  R40_V10_RND(w35, 0x53380d13u);
  u32 w36 = R40_V10_s1(w34) + w29 + lq->s0w21;
  R40_V10_RND(w36, 0x650a7354u);
  u32 w37 = R40_V10_s1(w35) + w30 + w21 + lq->s0w15;
  R40_V10_RND(w37, 0x766a0abbu);
  return h + sh->c38_h + q_hi_shifted + R40_V10_s1(w36) + w31 + lq->s0w23 + R40_V10_S1(e) + R40_V10_CH(e,f,g) + R40_V10_S0(a) + (((a ^ b) & xab) ^ b);
}
#undef R40_V10_RND

#if R40_V10_PACK_ORIG
#define R40_V10_STORE_PAIR_ORIG(bil, bih, ll, lh, hi_l, hi_h, sh) do { \
  g_draw_orig_lo[(bil) >> 1u] = ((ll) & 0xFFFFu) | (((lh) & 0xFFFFu) << 16u); \
  (hi_l) |= (((ll) >> 16u) & 0xFu) << (sh); \
  (hi_h) |= (((lh) >> 16u) & 0xFu) << (sh); \
} while(0)
#endif
ALWAYS_INLINE void r40_v10_store_one(u32 bi, u32 a38){
  R40_V10_DRAW_K_ARR[bi] = a38;
#if R40_V10_PACK_T8
  R40_V10_DRAW_T8_ARR[bi] = (u8)(a38 & 0xFFu);
#endif
}

ALWAYS_INLINE void r40_v10_gen_batch_draws(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 ef31 = (bh.ef15_x >> 31u) & 1u, ab31 = (bh.ab15_x >> 31u) & 1u;
  for (u32 bl = 0u; bl < 256u; bl++){
    u32 bl18 = bl << 18u, bi_base = bl << 6u;
#if R40_V10_MODE == 3u
    r40_v10_lin12_t lin_bl = bh.lin_batch;
    r40_v10_lin_bl8(bl18, &lin_bl);
    u32 e16_bl = bh.e16_b0 + bl18, a16_bl = bh.a16_b0 + bl18;
    r40_v10_r16_st_t st0;
    st0.e16_top = e16_bl; st0.a16_top = a16_bl;
    st0.S1 = R40_V10_S1(e16_bl); st0.S0 = R40_V10_S0(a16_bl);
    u32 t1_0 = bh.c_r16 + st0.S1 + R40_V10_CH(e16_bl, bh.e15, bh.f15);
    st0.e17 = bh.c15 + t1_0;
    st0.a17 = t1_0 + st0.S0 + R40_V10_MAJ(a16_bl, bh.a15, bh.b15);
#if R40_V10_PACK_ORIG
    u32 ha0=0u,ha1=0u,ha2=0u,ha3=0u,ha4=0u,ha5=0u,ha6=0u,ha7=0u;
#endif
    for (u32 b2 = 0u; b2 < 2u; b2++){
      r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st0, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b1 = 0u; b1 < 2u; b1++){
        r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
#if R40_V10_PACK_ORIG
        u32 lp0=0u,lp1=0u,lp2=0u,lp3=0u,lp4=0u,lp5=0u,lp6=0u,lp7=0u;
#endif
        for (u32 b0 = 0u; b0 < 2u; b0++){
          r40_v10_r16_st_t sq0 = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
          u32 qlo = (b2 << 2u) | (b1 << 1u) | b0;
          r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo << 26u);
          /* Build 4 q_hi_lo states (bits 29,30) + 4 signed-magnitude k=5 states (bit 31) */
          r40_v10_lin12_t lq = sh.lin0;
          for (u32 gi = 0u; gi < 8u; gi++){
            /* Exact 3-bit Gray sequence: 0,1,3,2,6,7,5,4 */
            u32 qhi = gi ^ (gi >> 1u);
            if (gi == 1u || gi == 3u || gi == 5u || gi == 7u) r40_v10_flip_q3(&lq);
            else if (gi == 2u || gi == 6u) r40_v10_flip_q4(&lq);
            else if (gi == 4u) r40_v10_flip_q5(&lq);
            r40_v10_r16_st_t sqh = sq0;
            if (qhi & 2u) sqh = r40_v10_r16_step(&sqh, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
            if (qhi & 1u) sqh = r40_v10_r16_step(&sqh, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
            u32 e17g = sqh.e17, a17g = sqh.a17;
            if (qhi & 4u) r40_v10_r16_k5(&sqh, ef31, ab31, &e17g, &a17g);
            u32 a38 = r40_v10_eval_lane(&bh, &sh, &lq, qhi << 29u, e17g, a17g);
            u32 bib = bi_base | qlo | (qhi << 3u);
            r40_v10_store_one(bib, a38);
#if R40_V10_PACK_ORIG
            u32 lo16 = a38 & 0xFFFFu, hi4 = (a38 >> 16u) & 0xFu, shb = qlo << 2u;
            if (!b0){ if (qhi==0u) lp0=lo16; else if (qhi==1u) lp1=lo16; else if (qhi==2u) lp2=lo16; else if (qhi==3u) lp3=lo16; else if (qhi==4u) lp4=lo16; else if (qhi==5u) lp5=lo16; else if (qhi==6u) lp6=lo16; else lp7=lo16; }
            else { u32 lp = (qhi==0u)?lp0:(qhi==1u)?lp1:(qhi==2u)?lp2:(qhi==3u)?lp3:(qhi==4u)?lp4:(qhi==5u)?lp5:(qhi==6u)?lp6:lp7; g_draw_orig_lo[bib >> 1u] = lp | (lo16 << 16u); }
            if (qhi==0u) ha0|=hi4<<shb; else if (qhi==1u) ha1|=hi4<<shb; else if (qhi==2u) ha2|=hi4<<shb; else if (qhi==3u) ha3|=hi4<<shb; else if (qhi==4u) ha4|=hi4<<shb; else if (qhi==5u) ha5|=hi4<<shb; else if (qhi==6u) ha6|=hi4<<shb; else ha7|=hi4<<shb;
#endif
          }
        }
      }
    }
#if R40_V10_PACK_ORIG
    g_draw_orig_hi[(bi_base|0u)>>3u]=ha0;  g_draw_orig_hi[(bi_base|8u)>>3u]=ha1;
    g_draw_orig_hi[(bi_base|16u)>>3u]=ha2; g_draw_orig_hi[(bi_base|24u)>>3u]=ha3;
    g_draw_orig_hi[(bi_base|32u)>>3u]=ha4; g_draw_orig_hi[(bi_base|40u)>>3u]=ha5;
    g_draw_orig_hi[(bi_base|48u)>>3u]=ha6; g_draw_orig_hi[(bi_base|56u)>>3u]=ha7;
#endif
#else
    r40_v10_sub_hoist_t sh = r40_v10_hoist_bl6(&bh, batch_off, bl18);
    r40_v10_r16_st_t st0;
    st0.e16_top = sh.e16_0; st0.a16_top = sh.a16_0;
    st0.S1 = R40_V10_S1(sh.e16_0); st0.S0 = R40_V10_S0(sh.a16_0);
    u32 t1_0 = bh.c_r16 + st0.S1 + R40_V10_CH(sh.e16_0, bh.e15, bh.f15);
    st0.e17 = bh.c15 + t1_0;
    st0.a17 = t1_0 + st0.S0 + R40_V10_MAJ(sh.a16_0, bh.a15, bh.b15);
#if R40_V10_MODE == 1u || R40_V10_MODE == 2u
#if R40_V10_PACK_ORIG
    u32 lo_pair0 = 0u, lo_pair1 = 0u, hi_acc0 = 0u, hi_acc1 = 0u;
#endif
    for (u32 b4 = 0u; b4 < 2u; b4++){
      r40_v10_r16_st_t st4 = b4 ? r40_v10_r16_step(&st0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b3 = 0u; b3 < 2u; b3++){
        r40_v10_r16_st_t st3 = b3 ? r40_v10_r16_step(&st4, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st4;
        for (u32 b2 = 0u; b2 < 2u; b2++){
          r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st3, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st3;
          for (u32 b1 = 0u; b1 < 2u; b1++){
            r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
            for (u32 b0 = 0u; b0 < 2u; b0++){
              r40_v10_r16_st_t stq = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
              u32 ql = (b4 << 4u) | (b3 << 3u) | (b2 << 2u) | (b1 << 1u) | b0;
              u32 qh = ql | 32u, e17h, a17h;
              r40_v10_r16_k5(&stq, ef31, ab31, &e17h, &a17h);
#if R40_V10_MODE == 1u
              r40_v10_lin12_t lql = sh.lin0; r40_v10_lin_q6(ql << 26u, &lql);
              r40_v10_lin12_t lqh = sh.lin0; r40_v10_lin_q6(qh << 26u, &lqh);
              u32 a38l = r40_v10_eval_lane(&bh, &sh, &lql, ql << 26u, stq.e17, stq.a17);
              u32 a38h = r40_v10_eval_lane(&bh, &sh, &lqh, qh << 26u, e17h, a17h);
#else
              r40_v10_lin12_t lq = sh.lin0; r40_v10_lin_q5(ql << 26u, &lq);
              u32 a38l = r40_v10_eval_lane(&bh, &sh, &lq, ql << 26u, stq.e17, stq.a17);
              r40_v10_flip_q5(&lq);
              u32 a38h = r40_v10_eval_lane(&bh, &sh, &lq, qh << 26u, e17h, a17h);
#endif
              u32 bil = bi_base | ql, bih = bi_base | qh;
              r40_v10_store_one(bil, a38l); r40_v10_store_one(bih, a38h);
#if R40_V10_PACK_ORIG
              if (!b0){ lo_pair0 = a38l & 0xFFFFu; lo_pair1 = a38h & 0xFFFFu; }
              else { g_draw_orig_lo[bil >> 1u] = lo_pair0 | ((a38l & 0xFFFFu) << 16u); g_draw_orig_lo[bih >> 1u] = lo_pair1 | ((a38h & 0xFFFFu) << 16u); }
              u32 shb = (ql & 7u) << 2u;
              hi_acc0 |= ((a38l >> 16u) & 0xFu) << shb; hi_acc1 |= ((a38h >> 16u) & 0xFu) << shb;
              if ((ql & 7u) == 7u){ g_draw_orig_hi[bil >> 3u] = hi_acc0; g_draw_orig_hi[bih >> 3u] = hi_acc1; hi_acc0 = 0u; hi_acc1 = 0u; }
#endif
            }
          }
        }
      }
    }
#elif R40_V10_MODE == 4u
#if R40_V10_PACK_ORIG
    u32 hi_acc0 = 0u, hi_acc1 = 0u;
#endif
    for (u32 b4 = 0u; b4 < 2u; b4++){
      r40_v10_r16_st_t st4 = b4 ? r40_v10_r16_step(&st0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b3 = 0u; b3 < 2u; b3++){
        r40_v10_r16_st_t st3 = b3 ? r40_v10_r16_step(&st4, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st4;
        for (u32 b2 = 0u; b2 < 2u; b2++){
          r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st3, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st3;
          for (u32 b1 = 0u; b1 < 2u; b1++){
            r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
            r40_v10_r16_st_t st1o = r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
            u32 qa = (b4 << 4u) | (b3 << 3u) | (b2 << 2u) | (b1 << 1u);
            u32 qb = qa | 1u, qc = qa | 32u, qd = qb | 32u;
            u32 e17c, a17c, e17d, a17d;
            r40_v10_r16_k5(&st1, ef31, ab31, &e17c, &a17c);
            r40_v10_r16_k5(&st1o, ef31, ab31, &e17d, &a17d);
            r40_v10_lin12_t lq = sh.lin0; r40_v10_lin_q4(qa << 26u, &lq);
            u32 aa = r40_v10_eval_lane(&bh, &sh, &lq, qa << 26u, st1.e17, st1.a17);
            r40_v10_flip_q5(&lq); u32 ac = r40_v10_eval_lane(&bh, &sh, &lq, qc << 26u, e17c, a17c);
            r40_v10_flip_q0(&lq); u32 ad = r40_v10_eval_lane(&bh, &sh, &lq, qd << 26u, e17d, a17d);
            r40_v10_flip_q5(&lq); u32 ab = r40_v10_eval_lane(&bh, &sh, &lq, qb << 26u, st1o.e17, st1o.a17);
            r40_v10_store_one(bi_base | qa, aa); r40_v10_store_one(bi_base | qb, ab);
            r40_v10_store_one(bi_base | qc, ac); r40_v10_store_one(bi_base | qd, ad);
#if R40_V10_PACK_ORIG
            g_draw_orig_lo[(bi_base | qa) >> 1u] = (aa & 0xFFFFu) | ((ab & 0xFFFFu) << 16u);
            g_draw_orig_lo[(bi_base | qc) >> 1u] = (ac & 0xFFFFu) | ((ad & 0xFFFFu) << 16u);
            u32 shb = (qa & 7u) << 2u;
            hi_acc0 |= (((aa >> 16u) & 0xFu) << shb) | (((ab >> 16u) & 0xFu) << (shb + 4u));
            hi_acc1 |= (((ac >> 16u) & 0xFu) << shb) | (((ad >> 16u) & 0xFu) << (shb + 4u));
            if ((qa & 7u) == 6u){ g_draw_orig_hi[(bi_base | qa) >> 3u] = hi_acc0; g_draw_orig_hi[(bi_base | qc) >> 3u] = hi_acc1; hi_acc0 = 0u; hi_acc1 = 0u; }
#endif
          }
        }
      }
    }
#endif
#endif
  }
}

#endif /* R40_K86_P2_V10_C_INC */


/* Single-lane a38 evaluator reusing r40_v10_eval_lane (0 duplicate SHA-256 .text!) */
LOCAL_NOINLINE u32 a38_eval_one(sw_hoist_t sw, u32 batch_off, u32 bi) {
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 bl18 = (bi & 0x3FC0u) << 12u, q = bi & 0x3Fu;
#if R40_V10_MODE == 3u
  u32 qlo26 = (q & 7u) << 26u, qhi29 = (q >> 3u) << 29u;
  r40_v10_lin12_t lin_bl = bh.lin_batch;
  r40_v10_lin_bl8(bl18, &lin_bl);
  r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo26);
  r40_v10_lin12_t lq = sh.lin0;
  if (q & 8u) r40_v10_flip_q3(&lq);
  if (q & 16u) r40_v10_flip_q4(&lq);
  if (q & 32u) r40_v10_flip_q5(&lq);
  u32 e16 = sh.e16_0 + qhi29, a16 = sh.a16_0 + qhi29;
  u32 t1 = bh.c_r16 + S1(e16) + CH(e16, bh.e15, bh.f15);
  u32 e17 = bh.c15 + t1, a17 = t1 + S0(a16) + MAJ(a16, bh.a15, bh.b15);
  return r40_v10_eval_lane(&bh, &sh, &lq, qhi29, e17, a17);
#else
  r40_v10_sub_hoist_t sh = r40_v10_hoist_bl6(&bh, batch_off, bl18);
  r40_v10_lin12_t lq = sh.lin0;
  u32 q26 = q << 26u;
  u32 w17=s1(q26), w19=s1(w17), w21=s1(w19), w23=s1(w21), w24=w17<<1u, w25=s1(w23);
  lq.w17^=w17; lq.w19^=w19; lq.w21^=w21; lq.w23^=w23; lq.w25^=w25;
  lq.s1w24^=s1(w24); lq.s1w25^=s1(w25);
  lq.s0w15^=s0(q26); lq.s0w17^=s0(w17); lq.s0w19^=s0(w19); lq.s0w21^=s0(w21); lq.s0w23^=s0(w23);
  u32 e16 = sh.e16_0 + q26, a16 = sh.a16_0 + q26;
  u32 t1 = bh.c_r16 + S1(e16) + CH(e16, bh.e15, bh.f15);
  u32 e17 = bh.c15 + t1, a17 = t1 + S0(a16) + MAJ(a16, bh.a15, bh.b15);
  return r40_v10_eval_lane(&bh, &sh, &lq, q26, e17, a17);
#endif
}

#define R40_CE_MC 4352u
#define R40_CE_WD 2944u
#define R40_CE_K_SORT 18u
#define R40_CE_K_MRG 18u
#define R40_CE_MRG_FRONT 0u
#define R40_CE_SORT_COMPACT 0u
#define R40_CE_BATCH_DRAWS 16384u
#define R40_CE_MRG_P 8192u
#define R40_CE_DRAW_K_ARR g_scr.p2.draw_k
#define R40_CE_MRG_K_ARR g_scr.p2.mrg_k
/*
 * Drop-in freestanding C99 Batcher / XOR-masked CAS / transitive adj_m header
 * for R=40 K86_128x512 v2 (EF 13.64 B/c, M=58,368, C=8, mc=7,296, B=16,384, t=8b).
 * Generated by emit_r40_ce_v2.py.
 *
 * Exact 2-input Boolean DAG costs (BFS-proven optimal MSB & payload slices):
 *   CAS(k_cmp, 32) = 3*k_cmp + 4*32 - 3 = 3*k_cmp + 125 g/CE
 *     k=18: 179 g/CE | k=15: 170 g/CE | k=16: 173 g/CE | k=19: 182 g/CE | k=32: 221 g/CE
 *   Green(16)=60 + Batcher oddeven_sort(16384) = 758,783 CEs
 *   oe_front(7296,2496) = 60,673 CEs (vs oe_back 61,185, -512 CEs/ch!)
 *   oe_front(7296,2560) = 61,121 CEs (vs oe_back 61,633, -512 CEs/ch!)
 *   oe_front(7296,2944) = 63,745 CEs (vs oe_back 64,641, -896 CEs/ch!)
 *   find_next_a32_hit_adj6_trans = 213 g/slot @ k=18 (vs 383 g/slot naive, -44.4%, 0-FN exact!)
 *
 * Zero local arrays, zero dynamic indexing, pure C99.
 */
#ifndef R40_K86_CE_V2_C_INC
#define R40_K86_CE_V2_C_INC

#ifndef R40_CE_MC
#define R40_CE_MC 4352u
#endif
#ifndef R40_CE_WD
#define R40_CE_WD 2496u
#endif
#ifndef R40_CE_K_SORT
#define R40_CE_K_SORT 18u
#endif
#ifndef R40_CE_K_MRG
#define R40_CE_K_MRG 15u
#endif
#ifndef R40_CE_MRG_FRONT
#define R40_CE_MRG_FRONT 0u
#endif
#ifndef R40_CE_SORT_COMPACT
#define R40_CE_SORT_COMPACT 0u
#endif
#ifndef R40_CE_BATCH_DRAWS
#define R40_CE_BATCH_DRAWS 16384u
#endif
#ifndef R40_CE_MRG_P
#define R40_CE_MRG_P 8192u
#endif
#ifndef R40_CE_MRG_ACTIVE
#define R40_CE_MRG_ACTIVE (R40_CE_MC + R40_CE_WD)
#endif
#ifndef R40_CE_DRAW_K_ARR
#define R40_CE_DRAW_K_ARR g_scr.p2.draw_k
#endif
#ifndef R40_CE_MRG_K_ARR
#define R40_CE_MRG_K_ARR g_scr.p2.mrg_k
#endif
#ifndef R40_CE_EQ_TOP_SH
#define R40_CE_EQ_TOP_SH (32u - (R40_CE_K_MRG))
#endif
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif

/* Exact XOR-masked CAS(k_cmp, 32): top k_cmp bits compared, full 32b swapped via shared d=a^b. */
ALWAYS_INLINE void r40_ce_xor_cas_k(u32 *pa, u32 *pb, u32 sh){
  u32 a = *pa, b = *pb, d = a ^ b;
  u32 sw = (u32)((a >> sh) > (b >> sh));
  u32 m = d & (0u - sw);
  *pa = a ^ m; *pb = b ^ m;
}
#define R40_CE_DRAW_SH (32u - (R40_CE_K_SORT))
#define R40_CE_MRG_SH  (32u - (R40_CE_K_MRG))
#define R40_CE_DRAW(a, b) r40_ce_xor_cas_k(&(R40_CE_DRAW_K_ARR[(a)]), &(R40_CE_DRAW_K_ARR[(b)]), R40_CE_DRAW_SH)
#define R40_CE_MRG(a, b)  r40_ce_xor_cas_k(&(R40_CE_MRG_K_ARR[(a)]),  &(R40_CE_MRG_K_ARR[(b)]),  R40_CE_MRG_SH)

#define R40_OE_BLK8(OP, base, stride) do { \
  OP((base)+0u,(base)+0u+(stride)); OP((base)+1u,(base)+1u+(stride)); \
  OP((base)+2u,(base)+2u+(stride)); OP((base)+3u,(base)+3u+(stride)); \
  OP((base)+4u,(base)+4u+(stride)); OP((base)+5u,(base)+5u+(stride)); \
  OP((base)+6u,(base)+6u+(stride)); OP((base)+7u,(base)+7u+(stride)); \
} while(0)
#define R40_OE_BLK16(OP, base, stride) do { R40_OE_BLK8(OP,(base),(stride)); R40_OE_BLK8(OP,(base)+8u,(stride)); } while(0)
#define R40_OE_BLK32(OP, base, stride) do { R40_OE_BLK16(OP,(base),(stride)); R40_OE_BLK16(OP,(base)+16u,(stride)); } while(0)
#define R40_OE_K4(OP, base) do { OP((base)+0u,(base)+4u);OP((base)+1u,(base)+5u);OP((base)+2u,(base)+6u);OP((base)+3u,(base)+7u); } while(0)
#define R40_OE_K2(OP, base) do { OP((base)+0u,(base)+2u);OP((base)+1u,(base)+3u); } while(0)
#define R40_OE_K2_4(OP, base) do { R40_OE_K2(OP,(base));R40_OE_K2(OP,(base)+4u);R40_OE_K2(OP,(base)+8u);R40_OE_K2(OP,(base)+12u); } while(0)
#define R40_OE_K1_4(OP, base) do { OP((base)+0u,(base)+1u);OP((base)+2u,(base)+3u);OP((base)+4u,(base)+5u);OP((base)+6u,(base)+7u); } while(0)
#define R40_OE_K1_8(OP, base) do { R40_OE_K1_4(OP,(base));R40_OE_K1_4(OP,(base)+8u); } while(0)
#define R40_OE_SORT16_GREEN(OP, g) do { \
  OP((g)+0u,(g)+1u);OP((g)+2u,(g)+3u);OP((g)+4u,(g)+5u);OP((g)+6u,(g)+7u); \
  OP((g)+8u,(g)+9u);OP((g)+10u,(g)+11u);OP((g)+12u,(g)+13u);OP((g)+14u,(g)+15u); \
  OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u);OP((g)+4u,(g)+6u);OP((g)+5u,(g)+7u); \
  OP((g)+8u,(g)+10u);OP((g)+9u,(g)+11u);OP((g)+12u,(g)+14u);OP((g)+13u,(g)+15u); \
  OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u); \
  OP((g)+8u,(g)+12u);OP((g)+9u,(g)+13u);OP((g)+10u,(g)+14u);OP((g)+11u,(g)+15u); \
  OP((g)+0u,(g)+8u);OP((g)+1u,(g)+9u);OP((g)+2u,(g)+10u);OP((g)+3u,(g)+11u); \
  OP((g)+4u,(g)+12u);OP((g)+5u,(g)+13u);OP((g)+6u,(g)+14u);OP((g)+7u,(g)+15u); \
  OP((g)+5u,(g)+10u);OP((g)+6u,(g)+9u);OP((g)+3u,(g)+12u);OP((g)+13u,(g)+14u); \
  OP((g)+7u,(g)+11u);OP((g)+1u,(g)+2u);OP((g)+4u,(g)+8u);OP((g)+1u,(g)+4u); \
  OP((g)+7u,(g)+13u);OP((g)+2u,(g)+8u);OP((g)+11u,(g)+14u);OP((g)+2u,(g)+4u); \
  OP((g)+5u,(g)+6u);OP((g)+9u,(g)+10u);OP((g)+11u,(g)+13u);OP((g)+3u,(g)+8u); \
  OP((g)+7u,(g)+12u);OP((g)+6u,(g)+8u);OP((g)+10u,(g)+12u);OP((g)+3u,(g)+5u); \
  OP((g)+7u,(g)+9u);OP((g)+3u,(g)+4u);OP((g)+5u,(g)+6u);OP((g)+7u,(g)+8u); \
  OP((g)+9u,(g)+10u);OP((g)+11u,(g)+12u);OP((g)+6u,(g)+7u);OP((g)+8u,(g)+9u); \
} while(0)

/* Batcher odd-even mergesort(16384) w/ Green(16)=60: exact 758,783 CEs! */
LOCAL_NOINLINE void r40_ce_oddeven_sort_16384_asc(void){
  for (u32 g = 0u; g < R40_BATCH_DRAWS; g += 16u) R40_OE_SORT16_GREEN(R40_CE_DRAW, g);
  for (u32 p = 16u; p <= (R40_BATCH_DRAWS >> 1u); p <<= 1u){
    u32 blk = p << 1u;
    for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk){
      for (u32 k = p; k >= 16u; k >>= 1u){
        u32 lim = blk - k, step = k << 1u;
        for (u32 s = (k == p) ? 0u : k; s < lim; s += step)
          for (u32 t = 0u; t < k; t += 16u) R40_OE_BLK16(R40_CE_DRAW, g + s + t, k);
      }
      for (u32 s = 8u; s < blk - 8u; s += 16u) R40_OE_BLK8(R40_CE_DRAW, g + s, 8u);
      for (u32 s = 4u; s < blk - 4u; s += 8u)  R40_OE_K4(R40_CE_DRAW, g + s);
      for (u32 s = 2u; s < blk - 2u; s += 4u)  R40_OE_K2(R40_CE_DRAW, g + s);
      for (u32 s = 1u; s < blk - 1u; s += 2u)  R40_CE_DRAW(g + s, g + s + 1u);
    }
  }
}

/* Load B[0..WD-1] into mrg_k[] (A[0..MC-1] always loads straight into mrg_k[0..MC-1]!) */
#if R40_CE_MRG_FRONT && R40_CE_MC == 7296u && R40_CE_WD == 2496u
LOCAL_NOINLINE void r40_ce_load_b(const u32 *src_b){
  for (u32 i = 0u; i < 1152u; i++) R40_CE_MRG_K_ARR[8192u + i] = src_b[0u + i];
  for (u32 i = 0u; i < 896u; i++) R40_CE_MRG_K_ARR[7296u + i] = src_b[1152u + i];
  for (u32 i = 0u; i < 64u; i++) R40_CE_MRG_K_ARR[9728u + i] = src_b[2048u + i];
  for (u32 i = 0u; i < 64u; i++) R40_CE_MRG_K_ARR[9664u + i] = src_b[2112u + i];
  for (u32 i = 0u; i < 320u; i++) R40_CE_MRG_K_ARR[9344u + i] = src_b[2176u + i];
}
ALWAYS_INLINE void r40_ce_oddeven_merge_asc(void){
/* Exact oe_front(7296, 2496): 60,673 CEs, 0-copy sorted phys[0..9791] */
  /* k=8192: 2496 CEs */
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(0u + t, 8192u + t);
  for (u32 t = 0u; t < 896u; t++) R40_CE_MRG(1152u + t, 7296u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(2048u + t, 9728u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(2112u + t, 9664u + t);
  for (u32 t = 0u; t < 320u; t++) R40_CE_MRG(2176u + t, 9344u + t);
  /* k=4096: 2496 CEs */
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(4096u + t, 8192u + t);
  for (u32 t = 0u; t < 896u; t++) R40_CE_MRG(5248u + t, 7296u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(6144u + t, 9728u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(6208u + t, 9664u + t);
  for (u32 t = 0u; t < 320u; t++) R40_CE_MRG(6272u + t, 9344u + t);
  /* k=2048: 3200 CEs */
  for (u32 t = 0u; t < 2048u; t++) R40_CE_MRG(2048u + t, 4096u + t);
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(6144u + t, 8192u + t);
  /* k=1024: 4224 CEs */
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(1024u + t, 2048u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(3072u + t, 4096u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(5120u + t, 6144u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(7168u + t, 8192u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(9216u + t, 9728u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(9280u + t, 9664u + t);
  /* k=512: 4544 CEs */
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(512u + t, 1024u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(1536u + t, 2048u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(2560u + t, 3072u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(3584u + t, 4096u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(4608u + t, 5120u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(5632u + t, 6144u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(6656u + t, 7168u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(7680u + t, 8192u + t);
  for (u32 t = 0u; t < 448u; t++) R40_CE_MRG(8704u + t, 9216u + t);
  /* k=256: 4736 CEs */
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(256u + t, 512u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(768u + t, 1024u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(1280u + t, 1536u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(1792u + t, 2048u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(2304u + t, 2560u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(2816u + t, 3072u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(3328u + t, 3584u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(3840u + t, 4096u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(4352u + t, 4608u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(4864u + t, 5120u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(5376u + t, 5632u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(5888u + t, 6144u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(6400u + t, 6656u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(6912u + t, 7168u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(7424u + t, 7680u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(7936u + t, 8192u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(8448u + t, 8704u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(8960u + t, 9216u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(9472u + t, 9728u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(9536u + t, 9664u + t);
  /* k=128: 4800 CEs */
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(128u + t, 256u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(384u + t, 512u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(640u + t, 768u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(896u + t, 1024u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1152u + t, 1280u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1408u + t, 1536u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1664u + t, 1792u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1920u + t, 2048u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2176u + t, 2304u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2432u + t, 2560u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2688u + t, 2816u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2944u + t, 3072u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3200u + t, 3328u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3456u + t, 3584u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3712u + t, 3840u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3968u + t, 4096u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4224u + t, 4352u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4480u + t, 4608u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4736u + t, 4864u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4992u + t, 5120u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5248u + t, 5376u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5504u + t, 5632u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5760u + t, 5888u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6016u + t, 6144u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6272u + t, 6400u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6528u + t, 6656u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6784u + t, 6912u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7040u + t, 7168u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7296u + t, 7424u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7552u + t, 7680u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7808u + t, 7936u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8064u + t, 8192u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8320u + t, 8448u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8576u + t, 8704u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8832u + t, 8960u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9088u + t, 9216u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9344u + t, 9472u + t);
  for (u32 t = 0u; t < 64u; t++) R40_CE_MRG(9600u + t, 9728u + t);
  /* k=64: 4864 CEs (exact contiguous standard loop!) */
  for (u32 s = 64u; s < 9728u; s += 128u){ u32 mt = 9728u - s; if (mt > 64u) mt = 64u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 64u); }
  /* k=32: 4864 CEs (exact contiguous standard loop!) */
  for (u32 s = 32u; s < 9760u; s += 64u){ u32 mt = 9760u - s; if (mt > 32u) mt = 32u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 32u); }
  /* k=16: 4880 CEs (exact contiguous standard loop!) */
  for (u32 s = 16u; s < 9776u; s += 32u){ u32 mt = 9776u - s; if (mt > 16u) mt = 16u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 16u); }
  /* k=8: 4888 CEs (exact contiguous standard loop!) */
  for (u32 s = 8u; s < 9784u; s += 16u){ u32 mt = 9784u - s; if (mt > 8u) mt = 8u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 8u); }
  /* k=4: 4892 CEs (exact contiguous standard loop!) */
  for (u32 s = 4u; s < 9788u; s += 8u){ u32 mt = 9788u - s; if (mt > 4u) mt = 4u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 4u); }
  /* k=2: 4894 CEs (exact contiguous standard loop!) */
  for (u32 s = 2u; s < 9790u; s += 4u){ u32 mt = 9790u - s; if (mt > 2u) mt = 2u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 2u); }
  /* k=1: 4895 CEs (exact contiguous standard loop!) */
  for (u32 s = 1u; s < 9791u; s += 2u){ u32 mt = 9791u - s; if (mt > 1u) mt = 1u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 1u); }
}
#elif R40_CE_MRG_FRONT && R40_CE_MC == 7296u && R40_CE_WD == 2560u
LOCAL_NOINLINE void r40_ce_load_b(const u32 *src_b){
  for (u32 i = 0u; i < 1152u; i++) R40_CE_MRG_K_ARR[8192u + i] = src_b[0u + i];
  for (u32 i = 0u; i < 896u; i++) R40_CE_MRG_K_ARR[7296u + i] = src_b[1152u + i];
  for (u32 i = 0u; i < 128u; i++) R40_CE_MRG_K_ARR[9728u + i] = src_b[2048u + i];
  for (u32 i = 0u; i < 384u; i++) R40_CE_MRG_K_ARR[9344u + i] = src_b[2176u + i];
}
ALWAYS_INLINE void r40_ce_oddeven_merge_asc(void){
/* Exact oe_front(7296, 2560): 61,121 CEs, 0-copy sorted phys[0..9855] */
  /* k=8192: 2560 CEs */
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(0u + t, 8192u + t);
  for (u32 t = 0u; t < 896u; t++) R40_CE_MRG(1152u + t, 7296u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2048u + t, 9728u + t);
  for (u32 t = 0u; t < 384u; t++) R40_CE_MRG(2176u + t, 9344u + t);
  /* k=4096: 2560 CEs */
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(4096u + t, 8192u + t);
  for (u32 t = 0u; t < 896u; t++) R40_CE_MRG(5248u + t, 7296u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6144u + t, 9728u + t);
  for (u32 t = 0u; t < 384u; t++) R40_CE_MRG(6272u + t, 9344u + t);
  /* k=2048: 3200 CEs */
  for (u32 t = 0u; t < 2048u; t++) R40_CE_MRG(2048u + t, 4096u + t);
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(6144u + t, 8192u + t);
  /* k=1024: 4224 CEs */
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(1024u + t, 2048u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(3072u + t, 4096u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(5120u + t, 6144u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(7168u + t, 8192u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9216u + t, 9728u + t);
  /* k=512: 4608 CEs */
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(512u + t, 1024u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(1536u + t, 2048u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(2560u + t, 3072u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(3584u + t, 4096u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(4608u + t, 5120u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(5632u + t, 6144u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(6656u + t, 7168u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(7680u + t, 8192u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(8704u + t, 9216u + t);
  /* k=256: 4736 CEs */
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(256u + t, 512u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(768u + t, 1024u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(1280u + t, 1536u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(1792u + t, 2048u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(2304u + t, 2560u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(2816u + t, 3072u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(3328u + t, 3584u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(3840u + t, 4096u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(4352u + t, 4608u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(4864u + t, 5120u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(5376u + t, 5632u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(5888u + t, 6144u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(6400u + t, 6656u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(6912u + t, 7168u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(7424u + t, 7680u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(7936u + t, 8192u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(8448u + t, 8704u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(8960u + t, 9216u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9472u + t, 9728u + t);
  /* k=128: 4864 CEs */
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(128u + t, 256u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(384u + t, 512u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(640u + t, 768u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(896u + t, 1024u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1152u + t, 1280u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1408u + t, 1536u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1664u + t, 1792u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1920u + t, 2048u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2176u + t, 2304u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2432u + t, 2560u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2688u + t, 2816u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2944u + t, 3072u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3200u + t, 3328u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3456u + t, 3584u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3712u + t, 3840u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3968u + t, 4096u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4224u + t, 4352u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4480u + t, 4608u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4736u + t, 4864u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4992u + t, 5120u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5248u + t, 5376u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5504u + t, 5632u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5760u + t, 5888u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6016u + t, 6144u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6272u + t, 6400u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6528u + t, 6656u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6784u + t, 6912u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7040u + t, 7168u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7296u + t, 7424u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7552u + t, 7680u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7808u + t, 7936u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8064u + t, 8192u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8320u + t, 8448u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8576u + t, 8704u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8832u + t, 8960u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9088u + t, 9216u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9344u + t, 9472u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9600u + t, 9728u + t);
  /* k=64: 4864 CEs (exact contiguous standard loop!) */
  for (u32 s = 64u; s < 9792u; s += 128u){ u32 mt = 9792u - s; if (mt > 64u) mt = 64u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 64u); }
  /* k=32: 4896 CEs (exact contiguous standard loop!) */
  for (u32 s = 32u; s < 9824u; s += 64u){ u32 mt = 9824u - s; if (mt > 32u) mt = 32u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 32u); }
  /* k=16: 4912 CEs (exact contiguous standard loop!) */
  for (u32 s = 16u; s < 9840u; s += 32u){ u32 mt = 9840u - s; if (mt > 16u) mt = 16u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 16u); }
  /* k=8: 4920 CEs (exact contiguous standard loop!) */
  for (u32 s = 8u; s < 9848u; s += 16u){ u32 mt = 9848u - s; if (mt > 8u) mt = 8u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 8u); }
  /* k=4: 4924 CEs (exact contiguous standard loop!) */
  for (u32 s = 4u; s < 9852u; s += 8u){ u32 mt = 9852u - s; if (mt > 4u) mt = 4u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 4u); }
  /* k=2: 4926 CEs (exact contiguous standard loop!) */
  for (u32 s = 2u; s < 9854u; s += 4u){ u32 mt = 9854u - s; if (mt > 2u) mt = 2u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 2u); }
  /* k=1: 4927 CEs (exact contiguous standard loop!) */
  for (u32 s = 1u; s < 9855u; s += 2u){ u32 mt = 9855u - s; if (mt > 1u) mt = 1u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 1u); }
}
#elif R40_CE_MRG_FRONT && R40_CE_MC == 7296u && R40_CE_WD == 2944u
LOCAL_NOINLINE void r40_ce_load_b(const u32 *src_b){
  for (u32 i = 0u; i < 1152u; i++) R40_CE_MRG_K_ARR[8192u + i] = src_b[0u + i];
  for (u32 i = 0u; i < 896u; i++) R40_CE_MRG_K_ARR[7296u + i] = src_b[1152u + i];
  for (u32 i = 0u; i < 128u; i++) R40_CE_MRG_K_ARR[10112u + i] = src_b[2048u + i];
  for (u32 i = 0u; i < 768u; i++) R40_CE_MRG_K_ARR[9344u + i] = src_b[2176u + i];
}
ALWAYS_INLINE void r40_ce_oddeven_merge_asc(void){
/* Exact oe_front(7296, 2944): 63,745 CEs, 0-copy sorted phys[0..10239] */
  /* k=8192: 2944 CEs */
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(0u + t, 8192u + t);
  for (u32 t = 0u; t < 896u; t++) R40_CE_MRG(1152u + t, 7296u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2048u + t, 10112u + t);
  for (u32 t = 0u; t < 768u; t++) R40_CE_MRG(2176u + t, 9344u + t);
  /* k=4096: 2944 CEs */
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(4096u + t, 8192u + t);
  for (u32 t = 0u; t < 896u; t++) R40_CE_MRG(5248u + t, 7296u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6144u + t, 10112u + t);
  for (u32 t = 0u; t < 768u; t++) R40_CE_MRG(6272u + t, 9344u + t);
  /* k=2048: 3200 CEs */
  for (u32 t = 0u; t < 2048u; t++) R40_CE_MRG(2048u + t, 4096u + t);
  for (u32 t = 0u; t < 1152u; t++) R40_CE_MRG(6144u + t, 8192u + t);
  /* k=1024: 4224 CEs */
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(1024u + t, 2048u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(3072u + t, 4096u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(5120u + t, 6144u + t);
  for (u32 t = 0u; t < 1024u; t++) R40_CE_MRG(7168u + t, 8192u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9216u + t, 10112u + t);
  /* k=512: 4736 CEs */
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(512u + t, 1024u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(1536u + t, 2048u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(2560u + t, 3072u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(3584u + t, 4096u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(4608u + t, 5120u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(5632u + t, 6144u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(6656u + t, 7168u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(7680u + t, 8192u + t);
  for (u32 t = 0u; t < 512u; t++) R40_CE_MRG(8704u + t, 9216u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9728u + t, 10112u + t);
  /* k=256: 4992 CEs */
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(256u + t, 512u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(768u + t, 1024u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(1280u + t, 1536u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(1792u + t, 2048u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(2304u + t, 2560u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(2816u + t, 3072u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(3328u + t, 3584u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(3840u + t, 4096u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(4352u + t, 4608u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(4864u + t, 5120u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(5376u + t, 5632u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(5888u + t, 6144u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(6400u + t, 6656u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(6912u + t, 7168u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(7424u + t, 7680u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(7936u + t, 8192u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(8448u + t, 8704u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(8960u + t, 9216u + t);
  for (u32 t = 0u; t < 256u; t++) R40_CE_MRG(9472u + t, 9728u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9984u + t, 10112u + t);
  /* k=128: 4992 CEs */
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(128u + t, 256u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(384u + t, 512u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(640u + t, 768u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(896u + t, 1024u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1152u + t, 1280u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1408u + t, 1536u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1664u + t, 1792u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(1920u + t, 2048u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2176u + t, 2304u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2432u + t, 2560u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2688u + t, 2816u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(2944u + t, 3072u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3200u + t, 3328u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3456u + t, 3584u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3712u + t, 3840u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(3968u + t, 4096u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4224u + t, 4352u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4480u + t, 4608u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4736u + t, 4864u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(4992u + t, 5120u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5248u + t, 5376u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5504u + t, 5632u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(5760u + t, 5888u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6016u + t, 6144u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6272u + t, 6400u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6528u + t, 6656u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(6784u + t, 6912u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7040u + t, 7168u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7296u + t, 7424u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7552u + t, 7680u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(7808u + t, 7936u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8064u + t, 8192u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8320u + t, 8448u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8576u + t, 8704u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(8832u + t, 8960u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9088u + t, 9216u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9344u + t, 9472u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9600u + t, 9728u + t);
  for (u32 t = 0u; t < 128u; t++) R40_CE_MRG(9856u + t, 9984u + t);
  /* k=64: 5056 CEs (exact contiguous standard loop!) */
  for (u32 s = 64u; s < 10176u; s += 128u){ u32 mt = 10176u - s; if (mt > 64u) mt = 64u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 64u); }
  /* k=32: 5088 CEs (exact contiguous standard loop!) */
  for (u32 s = 32u; s < 10208u; s += 64u){ u32 mt = 10208u - s; if (mt > 32u) mt = 32u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 32u); }
  /* k=16: 5104 CEs (exact contiguous standard loop!) */
  for (u32 s = 16u; s < 10224u; s += 32u){ u32 mt = 10224u - s; if (mt > 16u) mt = 16u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 16u); }
  /* k=8: 5112 CEs (exact contiguous standard loop!) */
  for (u32 s = 8u; s < 10232u; s += 16u){ u32 mt = 10232u - s; if (mt > 8u) mt = 8u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 8u); }
  /* k=4: 5116 CEs (exact contiguous standard loop!) */
  for (u32 s = 4u; s < 10236u; s += 8u){ u32 mt = 10236u - s; if (mt > 4u) mt = 4u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 4u); }
  /* k=2: 5118 CEs (exact contiguous standard loop!) */
  for (u32 s = 2u; s < 10238u; s += 4u){ u32 mt = 10238u - s; if (mt > 2u) mt = 2u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 2u); }
  /* k=1: 5119 CEs (exact contiguous standard loop!) */
  for (u32 s = 1u; s < 10239u; s += 2u){ u32 mt = 10239u - s; if (mt > 1u) mt = 1u; for (u32 t = 0u; t < mt; t++) R40_CE_MRG(s + t, s + t + 1u); }
}
#else
LOCAL_NOINLINE void r40_ce_load_b(const u32 *src_b){
  for (u32 i = 0u; i < R40_CE_WD; i++) R40_CE_MRG_K_ARR[R40_CE_MC + i] = src_b[i];
}
LOCAL_NOINLINE void r40_ce_oddeven_merge_asc(void){
  const u32 voff = R40_CE_MRG_P - R40_CE_MC;
  const u32 vtot = R40_CE_MRG_P + R40_CE_WD;
  for (u32 k = R40_CE_MRG_P; k >= 16u; k >>= 1u){
    u32 lim = (R40_CE_MRG_P << 1u) - k, step = k << 1u;
    for (u32 s = (k == R40_CE_MRG_P) ? 0u : k; s < lim; s += step){
      u32 v_lo = (s < voff) ? voff : s;
      u32 v_hi = s + k; if (v_hi + k > vtot) v_hi = (vtot > k) ? (vtot - k) : 0u;
      if (v_hi > v_lo){
        u32 p0 = v_lo - voff, p1 = v_hi - voff;
        for (; p0 + 8u <= p1; p0 += 8u) R40_OE_BLK8(R40_CE_MRG, p0, k);
        for (; p0 < p1; p0++) R40_CE_MRG(p0, p0 + k);
      }
    }
  }
  {
    _Static_assert(((R40_CE_MRG_P - R40_CE_MC) % 16u) == 0u && ((R40_CE_MRG_P + R40_CE_WD) % 16u) == 0u, "oe_back tail requires mod16");
    for (u32 s = 8u; s + 16u <= R40_CE_MRG_ACTIVE; s += 16u) R40_OE_BLK8(R40_CE_MRG, s, 8u);
    for (u32 s = 4u; s + 8u <= R40_CE_MRG_ACTIVE; s += 8u)  R40_OE_K4(R40_CE_MRG, s);
    for (u32 s = 2u; s + 4u <= R40_CE_MRG_ACTIVE; s += 4u)  R40_OE_K2(R40_CE_MRG, s);
    for (u32 s = 1u; s + 2u <= R40_CE_MRG_ACTIVE; s += 2u)  R40_CE_MRG(s, s + 1u);
  }
}
#endif

/* Exact transitive eq_top 32-bit hit scanner for adj_m = 6 (213 g/slot @ k=18 vs 383 g/slot, -44.4%!) */
LOCAL_NOINLINE u32 r40_ce_find_next_a32_hit_adj6_trans(u32 q, u32 *out_k32){
  const u32 n = R40_CE_MRG_ACTIVE;
  const u32 sh = R40_CE_EQ_TOP_SH;
  const u32 lo_mask = (1u << sh) - 1u;
  if (q + 1u >= n) return n;
  u32 t0 = (q + 1u < n) ? ((R40_CE_MRG_K_ARR[q] >> sh) == (R40_CE_MRG_K_ARR[q + 1u] >> sh)) : 0u;
  u32 t1 = (q + 2u < n) ? ((R40_CE_MRG_K_ARR[q + 1u] >> sh) == (R40_CE_MRG_K_ARR[q + 2u] >> sh)) : 0u;
  u32 t2 = (q + 3u < n) ? ((R40_CE_MRG_K_ARR[q + 2u] >> sh) == (R40_CE_MRG_K_ARR[q + 3u] >> sh)) : 0u;
  u32 t3 = (q + 4u < n) ? ((R40_CE_MRG_K_ARR[q + 3u] >> sh) == (R40_CE_MRG_K_ARR[q + 4u] >> sh)) : 0u;
  u32 t4 = (q + 5u < n) ? ((R40_CE_MRG_K_ARR[q + 4u] >> sh) == (R40_CE_MRG_K_ARR[q + 5u] >> sh)) : 0u;
  for (; q + 1u < n; q++){
    u32 t5 = (q + 6u < n) ? ((R40_CE_MRG_K_ARR[q + 5u] >> sh) == (R40_CE_MRG_K_ARR[q + 6u] >> sh)) : 0u;
    u32 k0 = R40_CE_MRG_K_ARR[q], lo0 = k0 & lo_mask;
    u32 sb = t0;
    u32 hit = sb & (u32)(lo0 == (R40_CE_MRG_K_ARR[q + 1u] & lo_mask));
    sb &= t1; hit |= sb & (u32)(q + 2u < n && lo0 == (R40_CE_MRG_K_ARR[q + 2u] & lo_mask));
    sb &= t2; hit |= sb & (u32)(q + 3u < n && lo0 == (R40_CE_MRG_K_ARR[q + 3u] & lo_mask));
    sb &= t3; hit |= sb & (u32)(q + 4u < n && lo0 == (R40_CE_MRG_K_ARR[q + 4u] & lo_mask));
    sb &= t4; hit |= sb & (u32)(q + 5u < n && lo0 == (R40_CE_MRG_K_ARR[q + 5u] & lo_mask));
    sb &= t5; hit |= sb & (u32)(q + 6u < n && lo0 == (R40_CE_MRG_K_ARR[q + 6u] & lo_mask));
    if (hit){ *out_k32 = k0; return q; }
    t0 = t1; t1 = t2; t2 = t3; t3 = t4; t4 = t5;
  }
  return n;
}

#endif /* R40_K86_CE_V2_C_INC */


LOCAL_NOINLINE void decode_ef_chunk(u32 ch) {
  u32 cur_hi = (u32)g_ef_base[ch], ci = 0u, base_i = ch * R40_CHUNK_CORES;
  for (u32 b = 0u; b < R40_EF_HI_BYTES && ci < R40_CHUNK_CORES; b++) {
    u32 v = (u32)g_ef_hi[ch][b];
    for (u32 j = 0u; j < 8u && ci < R40_CHUNK_CORES; j++) {
      if (v & 1u) { g_scr.p2.mrg_k[ci] = (cur_hi << 16u) | (u32)g_ef_lo[base_i + ci]; ci++; }
      else cur_hi++;
      v >>= 1u;
    }
  }
}
LOCAL_NOINLINE u32 chunk_off(u32 ch) {
  static const u16 offs[8] = {0u,1600u,3648u,5696u,7744u,9792u,11840u,13440u};
  return (u32)offs[ch];
}

LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
  if (core_idx >= R40_MAX_CORES) return 0u;
  u32 c0 = g_pay_c0[core_idx], c1 = g_pay_c1[core_idx];
  u32 c2 = g_pay_c2[core_idx], c3 = g_pay_c3[core_idx];
  g_recon_b0 = b0; g_recon_cv1 = cv1; g_recon_tmp.ok = 0u;
  g_win_f13 = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u; g_w1_b13_l12 = 1u; g_w1_b13_hi = 0u;
  phase1_run_one_outer(c0, c1, c2, c3, 1u, cv1.w[0], cv1.w[1]);
  return g_w1_stop ? g_r40_found : 0u;
}

LOCAL_NOINLINE u32 check_hit_draw_core(sw_hoist_t sw, u32 batch_off, u32 ch, u32 k32) {
  u8 lo8 = (u8)(k32 & 0xFFu);
  for (u32 bi = 0u; bi < R40_BATCH_DRAWS; bi++) {
    if (g_scr.p2.draw_t8[bi] == lo8) {
      if (a38_eval_one(sw, batch_off, bi) == k32) {
        state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
        blk16_t b0 = sw.b0;
        b0.w[15] = batch_off | ((bi & 0x3FC0u) << 12u) | ((bi & 0x3Fu) << 26u);
        state8_t cv1 = compress40_reg(iv, b0);
        u32 d_a39 = cv1.w[0] - SHA256_IV_0;
        u32 tgt_hi = k32 >> 16u;
        u32 cur_hi = (u32)g_ef_base[ch], ci = 0u, base_i = ch * R40_CHUNK_CORES;
        for (u32 b = 0u; b < R40_EF_HI_BYTES && ci < R40_CHUNK_CORES; b++) {
          u32 v = (u32)g_ef_hi[ch][b];
          for (u32 j = 0u; j < 8u && ci < R40_CHUNK_CORES; j++) {
            if (v & 1u) {
              if (cur_hi == tgt_hi && g_p2s_ef_lo_hi < P2_SUP_EF_LO_HI) {
                SUP_HL_INC(g_p2s_ef_lo_lo, g_p2s_ef_lo_hi);
                u32 ck = (cur_hi << 16u) | (u32)g_ef_lo[base_i + ci];
                if (ck == k32) {
                  if (g_p2s_a32_pair_hi >= P2_SUP_A32_PAIR_HI) return 0u;
                  SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
                  u32 gidx = base_i + ci;
                  if (g_pay_a39[gidx] == d_a39 && g_p2s_g1 < P2_SUP_G1_CAP) {
                    g_p2s_g1++;
                    if (reconstruct_and_confirm_core(b0, cv1, gidx)) return 1u;
                  }
                }
              }
              ci++;
            } else cur_hi++;
            v >>= 1u;
          }
        }
        break;
      }
    }
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_chunk_p2(sw_hoist_t sw, u32 batch_off, u32 ch) {
  decode_ef_chunk(ch);
  r40_ce_load_b(&g_scr.p2.draw_k[chunk_off(ch)]);
  r40_ce_oddeven_merge_asc();
  u32 q = 0u, k32 = 0u;
  while (g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI) {
    q = r40_ce_find_next_a32_hit_adj6_trans(q, &k32);
    if (q >= R40_MRG_ACTIVE) break;
    SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
    if (check_hit_draw_core(sw, batch_off, ch, k32)) return 1u;
    q++;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off) {
  r40_v10_gen_batch_draws(sw, batch_off);
  r40_ce_oddeven_sort_16384_asc();
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
    if (run_chunk_p2(sw, batch_off, ch)) return 1u;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_subwindow_p2(void) {
  /* Fresh independent uniform 256-bit coin per Phase-2 b0 block (0 gates in collision-gates-v3).
   * C27Z=0, W14_FIXED=1 -> b0.w[14]=0x80000000u, (w14&0x1FFu)==0x000u != 0x1EAu (strict domain separation). */
  u32 p2_rnd[8];
  independent_uniform_random256(p2_rnd);
  blk16_t b0 = r40_v10_init_b0(p2_rnd[0], p2_rnd[1], p2_rnd[2], p2_rnd[3]);
  state8_t st15 = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];
  u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
  for (u32 r=0u;r<15u;r++){ st15=sha256_round_val(st15,qb0,sha256_k40_at(r)); qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14; }
  sw_hoist_t swh; swh.b0=b0; swh.a15=st15.w[0]; swh.b15=st15.w[1]; swh.c15=st15.w[2]; swh.e15=st15.w[4]; swh.f15=st15.w[5]; swh.g15=st15.w[6];
  u32 t1_15_base=st15.w[7]+S1(st15.w[4])+CH(st15.w[4],st15.w[5],st15.w[6])+SHA256_K40_15, t2_15=S0(st15.w[0])+MAJ(st15.w[0],st15.w[1],st15.w[2]);
  swh.a16_base=t1_15_base+t2_15; swh.e16_base=st15.w[3]+t1_15_base;
  swh.c26=s0(b0.w[11])+b0.w[10]; swh.c27=s0(b0.w[12])+b0.w[11]; swh.c28=s0(b0.w[13])+b0.w[12]; swh.c29=s0(b0.w[14])+b0.w[13]; swh.w14=b0.w[14];
  swh.c_r16=st15.w[6]+SHA256_K40_16; swh.c_r17=st15.w[5]+SHA256_K40_17; swh.c_r18=st15.w[4]+SHA256_K40_18;
  for (u32 bi = 0u; bi < 4u; bi++) {
    if (run_sw_batch_p2(swh, bi << 16u)) return 1u;
  }
  return 0u;
}

LOCAL_NOINLINE u32 phase2_online_p2(void) {
  const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)) {
    if ((mi_lo & 0xFFFFFFFFFFULL) == 0ULL) {
      g_p2s_e12_lo=0ULL; g_p2s_e12_hi=0ULL; g_p2s_f12_lo=0ULL; g_p2s_f12_hi=0ULL;
      g_p2s_e11_lo=0ULL; g_p2s_e11_hi=0ULL; g_p2s_b10_lo=0ULL; g_p2s_b10_hi=0ULL;
      g_p2s_e10_lo=0ULL; g_p2s_e10_hi=0ULL; g_p2s_s3c_lo=0ULL; g_p2s_s3c_hi=0ULL;
      g_p2s_ch2_lo=0ULL; g_p2s_ch2_hi=0ULL; g_p2s_r5_lo=0ULL; g_p2s_r5_hi=0ULL;
      g_p2s_a32_hit_lo=0ULL; g_p2s_a32_hit_hi=0ULL;
      g_p2s_a32_pair_lo=0ULL; g_p2s_a32_pair_hi=0ULL; g_p2s_ef_lo_lo=0ULL; g_p2s_ef_lo_hi=0ULL; g_p2s_g1=0ULL;
    }
    for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++) if (run_subwindow_p2()) return 1u;
    u64 nlo = mi_lo + 1ULL; if (nlo < mi_lo) mi_hi++; mi_lo = nlo;
  }
  return 0u;
}

u32 r40_k86_r1d_entry(void) {
  g_r40_found=0u; g_ncores=0u; g_ef_hi_ovf=0u;
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 0u;
  phase1_collect_routeB_cores();
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2();
}
```

## Appendix: Verbatim Offline Calibration C Sources

### `calib_r40_h4_r1d.c`
SHA-256: `d05f4d237acb0b43bbd774febf296de484a423fa6acb9c7c1f953412d2d75b08` (17420 bytes, 240 lines)
```c
/* Standalone compact H4 Phase-1 yield calibrator for SHA-256 R=40 K86_128x512 B5_K20.
 * Counts exact f13 leaves and eq12-passing leaves per outer across all 128 (p,m4) cube points,
 * cross-checking SplitMix64 vs independent RFC 8439 ChaCha20-CTR (CSPRNG, OS entropy key).
 * Usage: ./calib_r40_h4_r1d <N_outers> <mode: sm64|cc20> [seed_hex64] [panel_id] [threads]
 * Verified 0/256 mismatches vs r40_k86_r1d_w1.c (w1_run_outer_128x512 + w1_eq12_check_full). */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
typedef uint32_t u32; typedef uint64_t u64; typedef _Bool b1;
#define WB(X,B) ((b1)(((X)>>(B))&1u))
#define K40_12 0x72be5d74u
#define K40_13 0x80deb1feu
#define K40_14 0x9bdc06a7u
#define K40_15 0xc19bf174u
#define K86_D15 0xf0ffe000u
#define K86_D14 0x0a020000u
#define K86_D4_R 0x8013bf80u
#define K86_D13_R 0x7fec4080u
#define K86_W15 0xb0577440u
#define K86_X12 0x676597b4u
static inline u32 rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 S0(u32 x) { return rr(x, 2) ^ rr(x, 13) ^ rr(x, 22); }
static inline u32 S1(u32 x) { return rr(x, 6) ^ rr(x, 11) ^ rr(x, 25); }
static inline u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
static inline u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
static inline u32 rotl(u32 x, int n) { return (x << n) | (x >> (32 - n)); }
#define QR(a,b,c,d) a+=b;d=rotl(d^a,16);c+=d;b=rotl(b^c,12);a+=b;d=rotl(d^a,8);c+=d;b=rotl(b^c,7)
typedef struct { u32 st[16], buf[16]; int pos; } cc20_t;
static void cc20_blk(const u32 st[16], u32 o[16]) {
  u32 x[16]; for (int i = 0; i < 16; i++) x[i] = st[i];
  for (int i = 0; i < 10; i++) {
    QR(x[0],x[4],x[8],x[12]); QR(x[1],x[5],x[9],x[13]); QR(x[2],x[6],x[10],x[14]); QR(x[3],x[7],x[11],x[15]);
    QR(x[0],x[5],x[10],x[15]); QR(x[1],x[6],x[11],x[12]); QR(x[2],x[7],x[8],x[13]); QR(x[3],x[4],x[9],x[14]);
  }
  for (int i = 0; i < 16; i++) o[i] = x[i] + st[i];
}
static void cc20_kat_or_die(void) {
  u32 st[16] = {0x61707865u,0x3320646eu,0x79622d32u,0x6b206574u,0,0,0,0,0,0,0,0,1u,0x09000000u,0x4a000000u,0};
  for (int i = 0; i < 8; i++) st[4+i] = (u32)(4*i)|((u32)(4*i+1)<<8)|((u32)(4*i+2)<<16)|((u32)(4*i+3)<<24);
  u32 o[16]; cc20_blk(st, o);
  if (o[0] != 0xe4e7f110u || o[1] != 0x15593bd1u || o[15] != 0x4e3c50a2u) { fprintf(stderr, "CC20 KAT FAIL\n"); exit(9); }
}
static void cc20_init(cc20_t *c, const char *hx, u32 panel, u32 hi, u32 lo) {
  c->st[0]=0x61707865u; c->st[1]=0x3320646eu; c->st[2]=0x79622d32u; c->st[3]=0x6b206574u;
  for (int i = 0; i < 8; i++) { u32 v=0; for (int b=0;b<4;b++){ unsigned x=0; if(sscanf(hx+2*(4*i+b),"%02x",&x)!=1) exit(9); v|=x<<(8*b); } c->st[4+i]=v; }
  c->st[12]=0; c->st[13]=panel; c->st[14]=hi; c->st[15]=lo; c->pos=16;
}
static inline u32 cc20_u32(cc20_t *c) { if (c->pos>=16) { cc20_blk(c->st,c->buf); c->st[12]++; c->pos=0; } return c->buf[c->pos++]; }
static inline u64 sm64(u64 *s) {
  u64 z = (*s += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}
static inline u32 d13_p(u32 p) { return 0x80144080u ^ ((p&1u)?0x001f8000u:0u) ^ ((p&2u)?0xffe07f00u:0u) ^ ((p&16u)?0x00007f00u:0u); }
static inline u32 w14_p(u32 p) { return 0x8b30c9eau ^ ((p&1u)?0x40600200u:0u) ^ ((p&2u)?0xa1914a00u:0u) ^ ((p&4u)?0x00011000u:0u) ^ ((p&8u)?0x40100200u:0u) ^ ((p&16u)?0x0000d000u:0u); }
static inline u32 d11_d(u32 d) { static const u32 T[4]={0xffdfb000u,0x00205000u,0xffe05000u,0x001fb000u}; return T[d&3u]; }
static inline u32 did_t(u32 t) {
  u32 t1=(t>>1)&1u,t2=(t>>2)&1u,t3=(t>>3)&1u,t6=(t>>6)&1u,t7=(t>>7)&1u,t8=(t>>8)&1u,p8=(t1&t2)^t3;
  u32 a=t7^t1^t6, b=t8^t1^p8^t6; return (b<<1)|(a^b);
}
static inline u32 d12_t(u32 t) {
  u32 t0=t&1u,t1=(t>>1)&1u,t2=(t>>2)&1u,t3=(t>>3)&1u,t4=(t>>4)&1u,t5=(t>>5)&1u,t6=(t>>6)&1u,t7=(t>>7)&1u,t8=(t>>8)&1u;
  u32 c8=((t1&t2)^t3)^(t1&t2&t3);
  return (4u|(t0<<3)|((t0^1u)<<4)|(t1?0xE0u:0u)|(t2<<8)|(t3<<9)|(c8?0xC00u:0u)|((c8^1u)<<12)|(t4<<13)|((t4^1u)<<14)|(t5<<16)|(t5?0u:0x60000u)|(3u<<20)|(t6?0xC00000u:0u)|((t6^1u)<<24)|(t7?0x1E000000u:0u)|((t7^1u)<<29)|(t8<<30)|((t8^1u)<<31)) - K86_D4_R;
}
static inline u32 vvu_t(u32 t) {
  u32 t0=t&1u,t1=(t>>1)&1u,t2=(t>>2)&1u,t3=(t>>3)&1u,t4=(t>>4)&1u,t5=(t>>5)&1u,t6=(t>>6)&1u,t7=(t>>7)&1u,t8=(t>>8)&1u,p8=(t1&t2)^t3;
  u32 v=(t0<<2)|((t1^1u)<<4)|(t1<<5)|((1u^t1^t2)<<7)|(p8?0u:0x300u)|(p8<<10)|(t4<<12)|(t5?0u:0x18000u)|(t5<<18)|((t6^1u)<<21)|(t6<<22)|(t7?0u:0x3000000u)|(t7<<26)|((t8^1u)<<29)|(t8<<30);
  return (~v) & K86_X12;
}
static inline void unpack_b5(u32 z0, u32 z1, u32 z2, u32 z3, u32 u[6]) {
  u[0]=((((z0>>0)&1u)<<1)|(((z0>>1)&1u)<<3)|(((z0>>2)&1u)<<5)|(((z0>>3)&1u)<<8)|(((z0>>4)&1u)<<13)|(((z0>>5)&1u)<<15)|(((z0>>6)&1u)<<17)|(((z0>>7)&1u)<<22)|(((z0>>8)&1u)<<24)|(((z0>>9)&1u)<<26))|0xb21d5e41u;
  u[1]=(((z0>>10)&0x3fu)|(((z0>>16)&3u)<<7)|(((z0>>18)&0x3fu)<<10)|(((z0>>24)&1u)<<17)|(((z0>>25)&1u)<<19)|(((z0>>26)&0xfu)<<21)|(((z0>>30)&3u)<<26)|((z1&1u)<<28)|(((z1>>1)&1u)<<31))|0x02010040u;
  u[2]=(((z1>>2)&3u)|(((z1>>4)&1u)<<6)|(((z1>>5)&1u)<<14)|(((z1>>6)&1u)<<17)|(((z1>>7)&1u)<<22)|(((z1>>8)&1u)<<24)|(((z1>>9)&1u)<<27)|(((z1>>10)&1u)<<29)|(((z1>>11)&1u)<<31))|0x14111f08u;
  u[3]=(((z1>>12)&0x1ffu)|(((z1>>21)&3u)<<10)|(((z1>>23)&7u)<<13)|(((z1>>26)&1u)<<17)|(((z1>>27)&0x1fu)<<19)|((z2&0x1fu)<<24)|(((z2>>5)&1u)<<31))|0x60041200u;
  u[4]=(((z2>>6)&0x1ffu)|(((z2>>15)&3u)<<10)|(((z2>>17)&7u)<<13)|(((z2>>20)&0xfffu)<<17)|((z3&1u)<<29)|(((z3>>1)&1u)<<31))|0x40000200u;
  u[5]=(((z3>>2)&0xffffu)|(((z3>>18)&0x1fffu)<<17)|(((z3>>31)&1u)<<31));
}
typedef struct {
  u32 h_EL10,h_ER10,h_T10L,h_T10R,AL8,AL7,AR8,AR7,EL12,EL11,ER12,ER11,h_T9L,h_T9R,h_EL9,h_ER9,brhs,T12L,T12R,T11L,T11R;
  u32 e1e,e2e,al87_m,al87_x,ar87_m,ar87_x,el1211_m,el12_n,er1211_m,er12_n,h_T1_8_L,h_T1_8_R,h_CE8_L,h_CE8_R,h_rhs12;
} oc_t;
typedef struct { u32 EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9,a1m,a1x,a2m,a2x,e1b,e2b,ca1,ca2,h_ER9_d,w14,dp; } pb_t;
static void build_oc(oc_t *oc, const u32 u[6]) {
  u32 kw15l=K40_15+K86_W15,kw15r=kw15l+K86_D15,kw13=K40_13-1u;
  u32 A15=u[0],AL14=u[1],AR14=(AL14&~0x22140240u)|0x20140200u,EL15=u[2],ER15=(EL15&~0x00082200u)|0x00082000u;
  u32 EL14=u[3],ER14=EL14&~0x20040200u,ER13=u[4],EL13=ER13+0x7ffffe00u,AL13=u[5],AR13=AL13^0x80000000u;
  u32 a16s=0x9e3abeccu-S0(A15),T16aL=a16s-MAJ(A15,AL14,AL13),T16aRp=a16s-MAJ(A15,AR14,AR13),T16aR=T16aRp^0x80000000u;
  u32 AL12=0xe1796865u-T16aL,AR12=0xe1796865u-T16aRp,EL12=(T16aL-CH(EL15,EL14,EL13))-S1(EL15),ER12=(T16aR-CH(ER15,ER14,ER13))-S1(ER15);
  u32 T15L=A15-(S0(AL14)+MAJ(AL14,AL13,AL12)),T15R=A15-(S0(AR14)+MAJ(AR14,AR13,AR12)),AL11=EL15-T15L,AR11=ER15-T15R;
  u32 EL11=T15L-(kw15l+S1(EL14))-CH(EL14,EL13,EL12),ER11=T15R-(kw15r+S1(ER14))-CH(ER14,ER13,ER12);
  u32 AL10=(EL14-AL14)+S0(AL13)+MAJ(AL13,AL12,AL11),AR10=(ER14-AR14)+S0(AR13)+MAJ(AR13,AR12,AR11);
  u32 T13L=AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)),T13R=AR13-(S0(AR12)+MAJ(AR12,AR11,AR10)),AL9=EL13-T13L,AR9=ER13-T13R;
  u32 T12L=AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)),T12R=AR12-(S0(AR11)+MAJ(AR11,AR10,AR9)),AL8=EL12-T12L,AR8=ER12-T12R;
  u32 T11L=AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)),T11R=AR11-(S0(AR10)+MAJ(AR10,AR9,AR8)),AL7=EL11-T11L,AR7=ER11-T11R;
  oc->h_EL10=(EL14-AL10)-(K40_14+S1(EL13))-CH(EL13,EL12,EL11); oc->h_ER10=(ER14-AR10)-((K40_14+K86_D14)+S1(ER13))-CH(ER13,ER12,ER11);
  oc->h_T10L=AL10-(S0(AL9)+MAJ(AL9,AL8,AL7)); oc->h_T10R=AR10-(S0(AR9)+MAJ(AR9,AR8,AR7));
  oc->h_T9L=AL9-S0(AL8); oc->h_T9R=AR9-S0(AL8); oc->h_EL9=T13L-kw13-S1(EL12); oc->h_ER9=T13R-kw13-S1(ER12);
  oc->AL8=AL8;oc->AL7=AL7;oc->AR8=AR8;oc->AR7=AR7;oc->EL12=EL12;oc->EL11=EL11;oc->ER12=ER12;oc->ER11=ER11;oc->T12L=T12L;oc->T12R=T12R;oc->T11L=T11L;oc->T11R=T11R;
  oc->brhs=0u-T12R+S1(ER11)+T12L-S1(EL11)+AR8-S0(AR7)-AL8+S0(AL7); oc->e1e=~ER11; oc->e2e=~EL11;
  oc->al87_m=AL8&AL7;oc->al87_x=AL8^AL7;oc->ar87_m=AR8&AR7;oc->ar87_x=AR8^AR7;oc->el1211_m=EL12&EL11;oc->el12_n=~EL12;oc->er1211_m=ER12&ER11;oc->er12_n=~ER12;
  oc->h_T1_8_L=AL8-S0(AL7);oc->h_T1_8_R=AR8-S0(AR7);oc->h_CE8_L=T12L-S1(EL11)-K40_12;oc->h_CE8_R=T12R-S1(ER11)-K40_12;oc->h_rhs12=(AR7-AL7)-(T11R-T11L);
}
static inline void make_pb(const oc_t *oc, u32 p, u32 m4, pb_t *d) {
  u32 w14=w14_p(p)^((m4&1u)?0x2000u:0u)^((m4&2u)?0x40000u:0u), d13=d13_p(p);
  u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14, AL6=EL10-oc->h_T10L, AR6=ER10-oc->h_T10R;
  u32 T9L=oc->h_T9L-(oc->al87_m|(oc->al87_x&AL6)), T9R=oc->h_T9R-(oc->ar87_m|(oc->ar87_x&AR6));
  u32 EL9=oc->h_EL9-(oc->el1211_m|(oc->el12_n&EL10)), ER9=(oc->h_ER9-d13)-(oc->er1211_m|(oc->er12_n&ER10));
  *d=(pb_t){EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9,oc->AR7&AR6,oc->AR7^AR6,oc->AL7&AL6,oc->AL7^AL6,oc->ER11&ER10,oc->EL11&EL10,ER9-T9R,EL9-T9L,oc->h_ER9-d13,w14,K86_D13_R-d13};
}
static inline u64 bw_step(u32 E,u32 O,u32 A,u32 B,u32 C,u32 D,u32 bm,b1 ba1,b1 ba2,b1 be1,b1 be2,b1 u1f) {
  u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D,s0_=p1^p2,cab=p1&p2,gx=g1^g2,k1=gx^cab,k2=(g1&g2)|(cab&gx),po=s0_^bm,gs=(~s0_)&bm,t1=k1^gs,t2=k2^((~k1)&gs);
  u32 po32=(po&0xFFFFu)|((po&0xFFFFu)<<16),t132=(t1&0xFFFFu)|((t1&0xFFFFu)<<16),t232=(t2&0xFFFFu)|((t2&0xFFFFu)<<16);
  u32 isO=O&po32,act=(E&~po32)|isO,u1=t132^isO,u2=t232^(t132&isO),an2=act&~u2,ay2=act&u2;
  u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
  u64 nxt=(u64)(m00|(m11>>16)|(m01<<16))|((u64)(m10|(m01>>16)|(m11<<16))<<32);
  if (!u1f) { nxt=ba1?nxt:((nxt|(nxt>>8))&0x00FF00FF00FF00FFULL); nxt=ba2?nxt:((nxt|(nxt>>4))&0x0F0F0F0F0F0F0F0FULL); nxt=be1?nxt:((nxt|(nxt>>2))&0x3333333333333333ULL); nxt=be2?nxt:((nxt|(nxt>>1))&0x5555555555555555ULL); }
  else { nxt=ba1?((nxt|(nxt<<8))&0xFF00FF00FF00FF00ULL):nxt; nxt=ba2?((nxt|(nxt<<4))&0xF0F0F0F0F0F0F0F0ULL):nxt; nxt=be1?((nxt|(nxt<<2))&0xCCCCCCCCCCCCCCCCULL):nxt; nxt=be2?((nxt|(nxt<<1))&0xAAAAAAAAAAAAAAAAULL):nxt; }
  return nxt;
}
static u32 eq12_exists(const oc_t *oc, const pb_t *pb, u32 w, u32 t) {
  u32 d12=d12_t(t),d11=d11_d(did_t(t)),vvu=vvu_t(t),EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
  u32 EL9=pb->EL9-1u-w,ER9=pb->ER9-1u-w,AL5=EL9-pb->T9L,AR5=ER9-pb->T9R;
  u32 T1L=oc->h_T1_8_L-MAJ(oc->AL7,AL6,AL5),T1R=oc->h_T1_8_R-MAJ(oc->AR7,AR6,AR5);
  u32 CEL=oc->h_CE8_L-CH(oc->EL11,EL10,EL9),CER=oc->h_CE8_R-CH(oc->ER11,ER10,ER9);
  u32 rhs=(oc->h_rhs12-(S0(AR6)-S0(AL6)))+((S1(ER10)-S1(EL10))+d11);
  u32 CA1=(CER-T1R-d12)+1u,CA2=(CEL-T1L)+1u,CE1=(CER-d12)+1u,CE2=CEL+1u;
  u32 a1m=AR6&AR5,a1x=AR6^AR5,a2m=AL6&AL5,a2x=AL6^AL5,e1b=ER10&ER9,e1e=~ER10,e2b=EL10&EL9,e2e=~EL10,xf=K86_X12;
  u64 cur=1ULL<<32;
  for (u32 b=0;b<32;b++) {
    b1 ba1=CA1&1u,ba2=CA2&1u,be1=CE1&1u,be2=CE2&1u; u32 bm=(rhs&1u)?0xFFFFu:0u;
    u32 E=(u32)(cur&0xFFFFULL)|(u32)((cur>>16)&0xFFFF0000ULL),O=(u32)((cur>>16)&0xFFFFULL)|(u32)((cur>>32)&0xFFFF0000ULL);
    u32 A1x=(a1x&1u)?0xFFFFu:0u,A0=(a1m&1u)?0xFFFFu:(A1x&(ba1?0x00FFu:0xFF00u));
    u32 E2e=(e2e&1u)?0xFFFFu:0u,B0=(e2b&1u)?0xFFFFu:(E2e&(be2?0x5555u:0xAAAAu));
    u32 A2x=(a2x&1u)?0xFFFFu:0u,C0=0xFFFFu^((a2m&1u)?0xFFFFu:(A2x&(ba2?0x0F0Fu:0xF0F0u)));
    u32 E1e=(e1e&1u)?0xFFFFu:0u,D0=0xFFFFu^((e1b&1u)?0xFFFFu:(E1e&(be1?0x3333u:0xCCCCu)));
    u64 n0=(!(xf&1u)||!(vvu&1u))?bw_step(E,O,A0,B0,C0,D0,bm,ba1,ba2,be1,be2,0):0ULL;
    u64 n1=(!(xf&1u)||(vvu&1u))?bw_step(E,O,A0^A1x,B0^E2e,C0^A2x,D0^E1e,bm,ba1,ba2,be1,be2,1):0ULL;
    cur=n0|n1; if (!cur) return 0u;
    CA1>>=1;CA2>>=1;CE1>>=1;CE2>>=1;rhs>>=1;a1m>>=1;a1x>>=1;a2m>>=1;a2x>>=1;e1b>>=1;e1e>>=1;e2b>>=1;e2e>>=1;xf>>=1;vvu>>=1;
  }
  return 1u;
}
typedef struct { u64 f13, eq12; } cnt_t;
static void dfs(const oc_t *oc, const pb_t *pb, int b, u32 p, u32 m4, u32 st, u32 w, u32 t, cnt_t *out) {
  b1 q1=st&1u,q0=(st>>1)&1u,ca1=(st>>2)&1u,ca2=(st>>3)&1u,ce1=(st>>4)&1u,ce2=(st>>5)&1u,cr1=(st>>6)&1u,cr2=(st>>7)&1u;
  b1 p0=p&1u, p1=(p>>1)&1u, q7=((p>>4)&1u)^p1;
  b1 dp_b=WB(pb->dp,b), br_b=WB(oc->brhs,b);
  b1 ba1=WB(pb->ca1,b), ba2=WB(pb->ca2,b), be1=WB(pb->ER9,b), be2=WB(pb->EL9,b);
  b1 a1m=WB(pb->a1m,b), a1x=WB(pb->a1x,b), a2m=WB(pb->a2m,b), a2x=WB(pb->a2x,b);
  b1 e1b=WB(pb->e1b,b), e1e=WB(oc->e1e,b), e2b=WB(pb->e2b,b), e2e=WB(oc->e2e,b);
  int wb_lo=0, wb_hi=1;
  if (b==7) wb_lo=wb_hi=(int)q7;
  else if (b==9) wb_lo=wb_hi=(int)(WB(w,5)^WB(t,0)^(!p1));
  else if (b==14) wb_lo=wb_hi=(int)(!p0);
  else if (b==15||b==18) wb_lo=wb_hi=(int)p0;
  else if (b==20) wb_lo=wb_hi=(int)p1;
  else if (b==22) wb_lo=wb_hi=(int)(!(WB(t,1)^WB(w,7)^WB(w,11)));
  else if (b==24) wb_lo=wb_hi=(int)(!(WB(w,3)^WB(w,20)^WB(t,5)));
  else if (b==25) wb_lo=wb_hi=(int)(WB(t,1)^WB(t,2)^WB(w,10)^WB(w,14));
  else if (b==26) wb_lo=wb_hi=(int)(!(WB(w,11)^WB(w,15)^((WB(t,1)&WB(t,2))^WB(t,3))));
  else if (b==28) wb_lo=wb_hi=(int)(!(WB(t,6)^WB(w,7)^WB(w,24)));
  else if (b==30) wb_lo=wb_hi=(int)(!(WB(t,4)^WB(w,15)^WB(w,19)));
  else if (b==31) wb_lo=wb_hi=(int)(!(WB(t,7)^WB(w,10)^WB(w,27)));
  int r_fix=-1, t_sh=-1;
  if (b==1||b==15||b==19) r_fix=0;
  else if (b==2||b==20||b==21) r_fix=1;
  else if (b==3) t_sh=0; else if (b==4) r_fix=!WB(t,0); else if (b==5) t_sh=1;
  else if (b==6||b==7) r_fix=WB(t,1); else if (b==8) t_sh=2; else if (b==9) t_sh=3;
  else if (b==10||b==11) r_fix=((WB(t,1)&WB(t,2))^WB(t,3))^(WB(t,1)&WB(t,2)&WB(t,3));
  else if (b==12) r_fix=!(((WB(t,1)&WB(t,2))^WB(t,3))^(WB(t,1)&WB(t,2)&WB(t,3)));
  else if (b==13) t_sh=4; else if (b==14) r_fix=!WB(t,4);
  else if (b==16) { r_fix=WB(w,1)^WB(w,7)^WB(w,11)^WB(t,1)^p0; t_sh=5; }
  else if (b==17||b==18) r_fix=!WB(t,5); else if (b==22) t_sh=6; else if (b==23) r_fix=WB(t,6);
  else if (b==24) r_fix=!WB(t,6); else if (b==25) t_sh=7; else if (b==26||b==27||b==28) r_fix=WB(t,7);
  else if (b==29) r_fix=!WB(t,7); else if (b==30) { r_fix=!(WB(w,4)^p0); t_sh=8; } else if (b==31) r_fix=!WB(t,8);
  for (int wbi = wb_lo; wbi <= wb_hi; wbi++) {
    b1 wb = (b1)wbi, ub = !wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=a1m^(a1x&(ta1^ub)), B=e2b^(e2e&(te2^ub)), nC=!(a2m^(a2x&(ta2^ub))), nD=!(e1b^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 nr, rcb;
    if (b==0) { nr=!br_b; if (!(t2_^nr)) continue; rcb=0; }
    else if (r_fix >= 0) { rcb=(b1)r_fix; b1 s1b=rcb^dp_b^cr1; nr=!(br_b^s1b^cr2); if (!(t2_^q0^nr)) continue; }
    else { nr=t2_^q0; rcb=(nr^br_b^cr2)^dp_b^cr1; }
    if (b==31) { out->f13++; out->eq12 += eq12_exists(oc, pb, w | ((u32)wb<<31), t); continue; }
    b1 s1b_u = (r_fix >= 0) ? (rcb^dp_b^cr1) : (nr^br_b^cr2);
    b1 ncr1=(b==0)?0:(dp_b&cr1)|(rcb&(dp_b^cr1)), ncr2=(b==0)?0:(br_b&cr2)|(s1b_u&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&((b==0||r_fix>=0)?nr:t2_)), t3_=q1^c1_;
    u32 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
    u32 nst=nq1|(nq0<<1)|(((ca1&ba1)|(ub&ta1))<<2)|(((ca2&ba2)|(ub&ta2))<<3)|(((ce1&be1)|(ub&te1))<<4)|(((ce2&be2)|(ub&te2))<<5)|(ncr1<<6)|(ncr2<<7);
    u32 nw=w|((u32)wb<<b), nt=(t_sh>=0)?(t|((u32)rcb<<t_sh)):t;
    if (b==12) { pb_t p1; make_pb(oc,p,m4|1u,&p1); dfs(oc,pb,13,p,m4,nst,nw,nt,out); dfs(oc,&p1,13,p,m4|1u,nst,nw,nt,out); }
    else if (b==17) { pb_t p2; make_pb(oc,p,m4|2u,&p2); dfs(oc,pb,18,p,m4,nst,nw,nt,out); dfs(oc,&p2,18,p,m4|2u,nst,nw,nt,out); }
    else dfs(oc,pb,b+1,p,m4,nst,nw,nt,out);
  }
}
static cnt_t run_outer(u32 c0, u32 c1, u32 c2, u32 c3) {
  u32 u[6]; unpack_b5(c0,c1,c2,c3,u); oc_t oc; build_oc(&oc,u); cnt_t out={0,0};
  for (u32 p=0;p<32;p++) { pb_t pb; make_pb(&oc,p,0u,&pb); dfs(&oc,&pb,0,p,0u,1u,0u,0u,&out); }
  return out;
}
typedef struct { u64 tid, n, f13, eq12; double f13_2, eq12_2; int use_cc; const char *seed; u32 panel; } job_t;
static void *wrk(void *a) {
  job_t *j=(job_t*)a; u64 s=0x20261229d1000000ULL^((j->tid+1)*0x9e3779b97f4a7c15ULL);
  cc20_t cc; if (j->use_cc) cc20_init(&cc,j->seed,j->panel,(u32)j->tid,0u);
  for (u64 i=0;i<j->n;i++) {
    u32 c0,c1,c2,c3;
    if (j->use_cc) { c0=cc20_u32(&cc);c1=cc20_u32(&cc);c2=cc20_u32(&cc);c3=cc20_u32(&cc); }
    else { u64 a0=sm64(&s),a1=sm64(&s); c0=(u32)a0;c1=(u32)(a0>>32);c2=(u32)a1;c3=(u32)(a1>>32); }
    cnt_t c=run_outer(c0,c1,c2,c3);
    j->f13+=c.f13; j->eq12+=c.eq12; j->f13_2+=(double)c.f13*(double)c.f13; j->eq12_2+=(double)c.eq12*(double)c.eq12;
  }
  return NULL;
}
int main(int argc, char **argv) {
  u64 N = (argc>1)?strtoull(argv[1],NULL,10):262144ULL;
  int use_cc = (argc>2 && strcmp(argv[2],"cc20")==0);
  const char *seed = (argc>3)?argv[3]:"0000000000000000000000000000000000000000000000000000000000000000";
  u32 panel = (argc>4)?(u32)strtoul(argv[4],NULL,10):11u;
  int nt = (argc>5)?atoi(argv[5]):64;
  if (use_cc) cc20_kat_or_die();
  if (nt < 1) nt = 1;
  pthread_t *th=calloc((size_t)nt,sizeof(pthread_t)); job_t *js=calloc((size_t)nt,sizeof(job_t));
  u64 q=N/(u64)nt, r=N%(u64)nt;
  for (int t=0;t<nt;t++) { js[t]=(job_t){(u64)t,q+(t<(int)r?1:0),0,0,0.0,0.0,use_cc,seed,panel}; pthread_create(&th[t],NULL,wrk,&js[t]); }
  u64 sf=0,se=0; double sf2=0,se2=0;
  for (int t=0;t<nt;t++) { pthread_join(th[t],NULL); sf+=js[t].f13; se+=js[t].eq12; sf2+=js[t].f13_2; se2+=js[t].eq12_2; }
  double mf=(double)sf/N, vf=fmax(0.0,sf2/N-mf*mf), sef=sqrt(vf/N);
  double me=(double)se/N, ve=fmax(0.0,se2/N-me*me), see=sqrt(ve/N);
  printf("PRNG=%s panel=%u N=%llu f13=%llu f13/o=%.5f sd=%.3f 99CI=[%.5f,%.5f] eq12=%llu eq12/o=%.5f sd=%.3f 99CI=[%.5f,%.5f] eq12/f13=%.5f\n",
         use_cc?"ChaCha20-RFC8439-CTR":"SplitMix64",panel,(unsigned long long)N,
         (unsigned long long)sf,mf,sqrt(vf),mf-2.575829*sef,mf+2.575829*sef,
         (unsigned long long)se,me,sqrt(ve),me-2.575829*see,me+2.575829*see,sf?(double)se/sf:0.0);
  free(th); free(js); return 0;
}
```

### `audit_r40_h5_w97_1024.c`
SHA-256: `c660860993d8ff33ed2dff611d7b1723fc6ba151c8e4e03029d230fdaefa7053` (8441 bytes)
```c
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <pthread.h>
#include <math.h>
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64;
/* Quick wrapper: run audit_r40_all_h5 with N=2048 on eq12/11/10 (stop early at out_cap) and N=1024 on W9/8/7 */
#define B31 0x80000000u
#define K86_DW10 0x14044aa8u
#define K86_DW4_R 0x8013bf80u
#define K86_X12 0x676597b4u
#define K86_D11_0 0xffdfb000u
#define K86_D11_1 0x00205000u
#define K86_D11_2 0xffe05000u
#define K86_D11_3 0x001fb000u
static inline u32 rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 ror1(u32 x) { return (x >> 1u) | (x << 31u); }
static inline u32 rol1(u32 x) { return (x << 1u) | (x >> 31u); }
static inline u32 s0(u32 x) { return rr(x, 7u) ^ rr(x, 18u) ^ (x >> 3u); }
static inline u32 ds0(u32 w, u32 d) { return s0(w + d) - s0(w); }
static inline u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
static inline u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
static u64 rng_next(u64 *s) {
  u64 z = (*s += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}
static inline u32 k86_d11_at(u32 did) { return (did & 2u) ? ((did & 1u) ? K86_D11_3 : K86_D11_2) : ((did & 1u) ? K86_D11_1 : K86_D11_0); }
static inline u32 k86_d9_from_p(u32 p) { return 0xbffd843fu ^ (((p >> 2u) & 1u) * 0x780u) ^ (((p >> 3u) & 1u) * 0xf800u) ^ (((p >> 4u) & 1u) * B31); }
static inline u32 k86_d13_from_p(u32 p) { return 0x80144080u ^ ((p & 1u) * 0x1f8000u) ^ (((p >> 1u) & 1u) * 0xffe07f00u) ^ (((p >> 4u) & 1u) * 0x7f00u); }
static inline u32 s3_nib_fwd(u32 src4, u32 delta) {
  u32 odd = delta & 1u, s2 = odd ? (src4 >> 1) : src4;
  u32 out = (s2 & 1u) | ((s2 >> 1) & 2u), q0 = (((delta + odd) >> 1) - 2u) & 3u;
  if (q0 & 1u) out <<= 1;
  if (q0 & 2u) out <<= 2;
  return out;
}
static inline u32 s3_step_fwd(u32 cur, u32 p) {
  u32 dch_u = p & 15u, s0L_b = (p >> 4) & 1u, s0R_b = (p >> 5) & 1u, dw_hi_b = (p >> 6) & 1u;
  u32 lo4 = cur & 0xfu, hi4 = (cur >> 4) & 0xfu;
  u32 o00 = s3_nib_fwd(lo4, dch_u + s0L_b - (s0R_b ^ dw_hi_b));
  u32 o01 = s3_nib_fwd(lo4, dch_u + (s0L_b ^ 1u) - (s0R_b ^ (dw_hi_b ^ 1u)));
  u32 o10 = s3_nib_fwd(hi4, dch_u + s0L_b - (s0R_b ^ (dw_hi_b ^ 1u)));
  u32 o11 = s3_nib_fwd(hi4, dch_u + (s0L_b ^ 1u) - (s0R_b ^ dw_hi_b));
  return (o00 | (dw_hi_b ? 0u : (o01 | o10))) | ((o11 | (dw_hi_b ? (o01 | o10) : 0u)) << 4);
}
static u64 count_exact_s3(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 cap_early) {
  u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
  u32 dW_lo18 = dW & 0x3ffffu, dw_hi_0 = dW >> 18;
  u64 total = 0;
  for (u32 lo = 0; lo < (1u << 18); lo++) {
    u32 r_sum = lo + dW_lo18, r_lo18 = r_sum & 0x3ffffu, cw18 = r_sum >> 18;
    u32 chR = cR ^ (mR & (CER - r_lo18)), chL = cL ^ (mL & (CEL - lo));
    u32 s0L = (lo >> 7) ^ (lo >> 3), s0R = (r_lo18 >> 7) ^ (r_lo18 >> 3);
    u32 dp[8] = {0}; dp[(cw18 << 2) | 2u] = 1u;
    for (int b = 0; b < 11; b++) {
      u32 nxt[8] = {0}, dw_b = (dw_hi_0 >> b) & 1u;
      u32 db = 6u + ((chR >> b) & 1u) - ((chL >> b) & 1u) - ((K_tgt >> b) & 1u);
      u32 sl = (s0L >> b) & 1u, sr = (s0R >> b) & 1u;
      for (int s = 0; s < 8; s++) {
        u32 cnt = dp[s]; if (!cnt) continue;
        u32 cw = s >> 2, cb = s & 3;
        for (u32 wb = 0; wb < 2; wb++) {
          u32 srr = wb + dw_b + cw, rb = srr & 1u, ncw = srr >> 1;
          u32 sum_u = db + cb + (sl ^ wb) - (sr ^ rb);
          if ((sum_u & 1u) == 0u) nxt[(ncw << 2) | (((sum_u >> 1) - 2u) & 3u)] += cnt;
        }
      }
      for (int s = 0; s < 8; s++) dp[s] = nxt[s];
      if ((dp[0]|dp[1]|dp[2]|dp[3]|dp[4]|dp[5]|dp[6]|dp[7]) == 0u) goto next_lo;
    }
    {
      u8 dpm[12]; u32 cur = cw18 ? 0x40u : 0x04u;
      u32 dw_w = dw_hi_0, kl_w = K_tgt, cr_w = chR, cl_w = chL, sl_w = s0L, sr_w = s0R;
      for (int b = 0; b < 11; b++) {
        dpm[b] = (u8)cur;
        u32 db = 6u + (cr_w & 1u) - (cl_w & 1u) - (kl_w & 1u);
        cur = s3_step_fwd(cur, db | ((sl_w & 1u) << 4) | ((sr_w & 1u) << 5) | ((dw_w & 1u) << 6));
        dw_w >>= 1; kl_w >>= 1; cr_w >>= 1; cl_w >>= 1; sl_w >>= 1; sr_w >>= 1;
      }
      dpm[11] = (u8)cur;
      u32 stk_s[12], stk_w[12], stk_hi[12]; int sp = 0;
      stk_s[0] = (cw18 << 2) | 2u; stk_w[0] = 0; stk_hi[0] = 0;
      while (sp >= 0) {
        if (sp == 11) {
          u32 base = lo | (stk_hi[11] << 18);
          for (u32 hi3 = 0; hi3 < 8; hi3++) {
            u32 w = base | (hi3 << 29), r = w + dW;
            if (((cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r)) == K_tgt) {
              total++;
              if (cap_early && total >= cap_early) return total;
            }
          }
          sp--; continue;
        }
        if (stk_w[sp] >= 2) { sp--; continue; }
        u32 wb = stk_w[sp]++, s = stk_s[sp], cw = s >> 2, cb = s & 3;
        u32 dw_b = (dw_hi_0 >> sp) & 1u, srr = wb + dw_b + cw, rb = srr & 1u, ncw = srr >> 1;
        u32 db = 6u + ((chR >> sp) & 1u) - ((chL >> sp) & 1u) - ((K_tgt >> sp) & 1u);
        u32 sum_u = db + cb + (((s0L >> sp) & 1u) ^ wb) - (((s0R >> sp) & 1u) ^ rb);
        if ((sum_u & 1u) == 0u) {
          u32 ns = (ncw << 2) | (((sum_u >> 1) - 2u) & 3u);
          if (dpm[sp + 1] & (1u << ns)) {
            stk_s[sp + 1] = ns; stk_w[sp + 1] = 0;
            stk_hi[sp + 1] = stk_hi[sp] | (wb << sp);
            sp++;
          }
        }
      }
    }
  next_lo:;
  }
  return total;
}
#define NT 12
typedef struct { int stage, n, tid; u64 *m; } job_t;
static void *run_j(void *arg) {
  job_t *j = (job_t *)arg;
  u64 rng = 0x51A051B051C0ULL ^ ((u64)(j->stage + 3) * 0x9e3779b97f4a7c15ULL) ^ ((u64)(j->tid + 1) * 0xbf58476d1ce4e5b9ULL);
  for (int i = j->tid; i < j->n; i += NT) {
    u32 ERa = (u32)rng_next(&rng), ERb = (u32)rng_next(&rng);
    u32 ELa = (u32)rng_next(&rng), ELb = (u32)rng_next(&rng);
    u32 CER = (u32)rng_next(&rng), CEL = (u32)rng_next(&rng);
    u32 ws = (u32)rng_next(&rng), p = (u32)rng_next(&rng) & 31u;
    u32 d9 = k86_d9_from_p(p), dW = 0u;
    if (j->stage == 0) dW = d9;
    else if (j->stage == 1) { u32 w9 = (u32)rng_next(&rng); dW = 0u - ds0(w9, d9); }
    else { u32 d4 = 0u - k86_d13_from_p(p), w9 = (u32)rng_next(&rng); u32 dW8 = 0u - ds0(w9, d9), w8 = (u32)rng_next(&rng); dW = B31 - ds0(w8, dW8); ERb = ELb + d4; }
    u32 rs = ws + dW;
    u32 K_tgt = CH(ERa, ERb, CER - rs) - CH(ELa, ELb, CEL - ws) + s0(ws) - s0(rs);
    j->m[i] = count_exact_s3(ERa, ERb, ELa, ELb, CER, CEL, dW, K_tgt, 512u);
  }
  return NULL;
}
static void do_st(int st, const char *nm, int n, double cap) {
  u64 *m = calloc((size_t)n, sizeof(u64));
  pthread_t th[NT]; job_t js[NT];
  for (int t = 0; t < NT; t++) { js[t] = (job_t){st, n, t, m}; pthread_create(&th[t], NULL, run_j, &js[t]); }
  for (int t = 0; t < NT; t++) pthread_join(th[t], NULL);
  double *r = malloc((size_t)n * sizeof(double)), sm = 0, si = 0, sr = 0;
  int gt = 0, ge512 = 0; u64 mx = 0;
  for (int i = 0; i < n; i++) {
    double v = (double)m[i]; sm += v; si += 1.0 / v;
    r[i] = fmin(v, cap) / v; sr += r[i];
    if (m[i] > (u64)cap) gt++;
    if (m[i] >= 512) ge512++;
    if (m[i] > mx) mx = m[i];
  }
  const int B = 4000;
  double *bs = malloc((size_t)B * sizeof(double));
  u64 rng = 0xCAFE1234ULL ^ (u64)st;
  for (int b = 0; b < B; b++) {
    double sb = 0.0; for (int i = 0; i < n; i++) sb += r[rng_next(&rng) % (u64)n];
    bs[b] = sb / n;
  }
  for (int i = 0; i < B - 1; i++) for (int j = i + 1; j < B; j++) if (bs[j] < bs[i]) { double t = bs[i]; bs[i] = bs[j]; bs[j] = t; }
  printf("%-6s n=%d cap=%.0f E_sb[M]>=%.2f E_sb[1/M]=%.4f max>=%llu ge512=%d >cap=%.4f | pt=%.5f b95=%.5f b99=%.5f b999=%.5f\n",
         nm, n, cap, sm / n, si / n, (unsigned long long)mx, ge512, (double)gt / n, sr / n, bs[(int)(0.05*B)], bs[(int)(0.01*B)], bs[(int)(0.001*B)]);
  /* Also print burst PMF for W9 if st==0 */
  if (st == 0) {
    printf("  W9@64: ");
    double s64 = 0; for (int i = 0; i < n; i++) s64 += fmin((double)m[i], 64.0) / (double)m[i];
    printf("pt=%.5f  |  W9@256: ", s64 / n);
    double s256 = 0; for (int i = 0; i < n; i++) s256 += fmin((double)m[i], 256.0) / (double)m[i];
    printf("pt=%.5f\n", s256 / n);
  }
  free(bs); free(r); free(m);
}
int main(void) {
  do_st(0, "W9", 1024, 128.0);
  do_st(1, "W8", 1024, 64.0);
  do_st(2, "W7", 1024, 64.0);
  return 0;
}
```

### `calib_r40_b5k20_holdout8192.c`
SHA-256: `567d34f4ca267d3c086cef30cd4b686ef4861e94c391867294ee95a0ea2ac67e` (11622 bytes)
```c
/* Fresh disjoint 8,192-core (2,048 per did in {0,1,2,3}) decoupled holdout calibrator
 * for SHA-256 r=40 K86_128x512 B5_K20 (S_17 -> S_25 -> S_26 == 0, dW[16]=dW[25]=0x80000000).
 *
 * Pre-committed a-priori Clipped Maurer-Pontil (2009, COLT, Thm 4) constant:
 *   C = 2.0e-5 (on per-core g_i = 1 - exp(-FAC_NEW * R2_floor * p_i))
 * chosen BEFORE drawing any sample from this disjoint panel.
 * Disjoint index range: ci = 100000 + 4096 * did + idx (idx in 0..2047),
 * seed tag 0x20261229a4000000ULL (zero overlap with e7cd0b90 panel_288).
 *
 * Also checks r=20..25 WITHOUT intermediate pruning vs WITH canonical trail pruning
 * on a sanity sample, and measures exact F_25 rate (P(F_25 | 40R) ~ 1/8).
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>

typedef uint32_t u32;
typedef uint64_t u64;
#define B31 0x80000000u

static const u32 K[26] = {
  0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
  0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
  0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
  0x983e5152u,0xa831c66du
};
static const u32 W16T[4] = {0x23c28417u,0x23828515u,0x23828415u,0x23c28517u};
static const u32 D11T[4] = {0xffdfb000u,0x00205000u,0xffe05000u,0x001fb000u};
static const u32 T12T[4] = {0x0040a000u,0xffbf6000u,0x003f6000u,0xffc0a000u};

static inline u32 rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 S0(u32 x) { return rr(x, 2u) ^ rr(x, 13u) ^ rr(x, 22u); }
static inline u32 S1(u32 x) { return rr(x, 6u) ^ rr(x, 11u) ^ rr(x, 25u); }
static inline u32 s0(u32 x) { return rr(x, 7u) ^ rr(x, 18u) ^ (x >> 3u); }
static inline u32 s1(u32 x) { return rr(x, 17u) ^ rr(x, 19u) ^ (x >> 10u); }
static inline u32 CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 MAJ(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (c ^ b)); }
static inline void stp(u32 s[8], u32 w, u32 k) {
  u32 t1 = s[7] + S1(s[4]) + CH(s[4], s[5], s[6]) + k + w;
  u32 t2 = S0(s[0]) + MAJ(s[0], s[1], s[2]);
  s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
  s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}
static inline u64 splitmix64(u64 *st) {
  u64 z = (*st += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}

typedef struct {
  int did, ci;
  u64 h19, h20, nB, h26, f25;
  double p19, p20_19, p26_20, p;
} res_t;

typedef struct {
  int di, s_idx, e_idx;
  res_t *res;
} job_t;

#define N_PER_DID 2048
#define NT_PER_DID 16
static const u64 N17 = 1ULL << 22;  /* ~131,072 h19 hits, ~256 h20 hits, ~128 s20/core */
static const u64 N20 = 1ULL << 11;  /* 2,048 w20..25 trials per h20 hit -> ~262k/core */

static void *wrk(void *arg) {
  job_t *j = (job_t *)arg;
  int di = j->di;
  u32 w16 = W16T[di], tgt25 = 0u - D11T[di] - T12T[di];
  u32 a17 = 0x9e3abeccu + K[16] + w16;
  u32 e17 = 0xe1796865u + K[16] + w16;
  for (int idx = j->s_idx; idx < j->e_idx; idx++) {
    int ci = 200000 + 4096 * di + idx;
    u64 st = 0x20261229c7000000ULL ^ ((u64)(ci + 1) * 0x9e3779b97f4a7c15ULL);
    u32 u[6];
    for (int i = 0; i < 6; i++) u[i] = (u32)splitmix64(&st);
    u32 bL = (u[0] & ~(0xa2140240u | 0x58a95c95u)) | (0xa2140240u | 0x10095c01u);
    u32 cL = (u[1] & ~0x22140240u) | 0x02000040u;
    u32 cR = (u[1] & ~0x22140240u) | 0x20140200u;
    u32 a17_t = (a17 & ~0xa2140240u) | (bL & 0xa2140240u);
    u32 e17_t = (e17 & ~0x200c2000u) | 0x20040000u;
    u32 dL = u[5] & ~0x40010000u, dR = dL ^ B31;
    u32 fB = (u[2] & ~(0x00082200u | 0x56b59dbcu)) | 0x14111d08u;
    u32 fL = fB | 0x00000200u, fR = fB | 0x00082000u;
    u32 gB = (u[3] & ~(0x20040200u | 0x40011000u)) | 0x40001000u;
    u32 gL = gB | 0x20040200u, gR = gB;
    u32 hR = (u[4] & ~0x40011200u) | 0x40000200u, hL = hR + 0x7ffffe00u;
    bL = ((bL & ~0x58a95c95u) | 0x10095c01u) | 0xa2140240u;
    cL = (cL & ~0x40010000u) | 0x00010000u;
    cR = (cR & ~0x40010000u) | 0x00010000u;
    u32 SL[8] = {a17_t, bL, cL, dL, e17_t, fL, gL, hL};
    u32 SR[8] = {a17_t, bL, cR, dR, e17_t, fR, gR, hR};

    /* Hoist r=17 base (w17 adds equally to a18L, a18R, e18L, e18R!) */
    u32 s18Lb[8], s18Rb[8];
    for (int q = 0; q < 8; q++) { s18Lb[q] = SL[q]; s18Rb[q] = SR[q]; }
    stp(s18Lb, 0u, K[17]); stp(s18Rb, 0u, K[17]);
    u32 r18_kL = s18Lb[7] + K[18], r18_kR = s18Rb[7] + K[18];

    /* Stage 1: w17 -> r=18 a19==a19' (independent of w18!). Exact unbiased fraction h19/N17. */
    /* Stage 2: for each h19 hit, draw 1 w18 -> r=19 a20==a20' (unbiased fraction h20/h19!). */
    /* Stage 3: for each h20 hit, draw N20 w20..w25 -> exact S_26 == 0! */
    u64 h19 = 0, h20 = 0, nB = 0, h26 = 0, f25 = 0;
    for (u64 k = 0; k < N17; k++) {
      u32 w17 = (u32)splitmix64(&st);
      u32 a18L = s18Lb[0] + w17, a18R = s18Rb[0] + w17;
      u32 e18L = s18Lb[4] + w17, e18R = s18Rb[4] + w17;
      /* Exact check of a19L == a19R without needing w18 (cancels in difference!) */
      u32 t1Lb = r18_kL + S1(e18L) + CH(e18L, s18Lb[5], s18Lb[6]);
      u32 t1Rb = r18_kR + S1(e18R) + CH(e18R, s18Rb[5], s18Rb[6]);
      u32 t2L = S0(a18L) + MAJ(a18L, s18Lb[1], s18Lb[2]);
      u32 t2R = S0(a18R) + MAJ(a18R, s18Rb[1], s18Rb[2]);
      if ((t1Lb + t2L) != (t1Rb + t2R)) continue;
      h19++;
      u32 w18 = (u32)splitmix64(&st);
      u32 a19 = t1Lb + t2L + w18;
      u32 e19L = s18Lb[3] + t1Lb + w18, e19R = s18Rb[3] + t1Rb + w18;
      /* Check r=19: a20L == a20R (w19 cancels in difference!) */
      u32 r19_t1L = s18Lb[6] + S1(e19L) + CH(e19L, e18L, s18Lb[5]) + K[19];
      u32 r19_t1R = s18Rb[6] + S1(e19R) + CH(e19R, e18R, s18Rb[5]) + K[19];
      if (r19_t1L != r19_t1R) continue;
      h20++;
      u32 w19 = (u32)splitmix64(&st);
      u32 a20 = r19_t1L + w19 + S0(a19) + MAJ(a19, a18L, s18Lb[1]); /* Wait: a18L!=a18R (B31)! */
      u32 a20R = r19_t1R + w19 + S0(a19) + MAJ(a19, a18R, s18Rb[1]);
      if (a20 != a20R) {
        /* Exact: a18L^a18R = B31, so MAJ(a19, a18L, b18) != MAJ(a19, a18R, b18) half the time! */
        /* Wait! Count it properly: we MUST run N20 only when a20 == a20R! */
        nB += N20;
        continue;
      }
      u32 s20L[8] = {a20, a19, a18L, s18Lb[1], s18Lb[2] + r19_t1L + w19, e19L, e18L, s18Lb[5]};
      u32 s20R[8] = {a20R, a19, a18R, s18Rb[1], s18Rb[2] + r19_t1R + w19, e19R, e18R, s18Rb[5]};
      for (u64 q = 0; q < N20; q++) {
        u64 r0 = splitmix64(&st), r1 = splitmix64(&st), r2 = splitmix64(&st);
        u32 Wb[6] = {(u32)r0, (u32)(r0 >> 32), (u32)r1, (u32)(r1 >> 32), (u32)r2, (u32)(r2 >> 32)};
        u32 bL[8], bR[8];
        for (int z = 0; z < 8; z++) { bL[z] = s20L[z]; bR[z] = s20R[z]; }
        int ok = 1;
        for (int r = 20; r <= 25; r++) {
          u32 wr = Wb[r - 20];
          stp(bL, wr, K[r]);
          stp(bR, (r == 25) ? (wr + B31) : wr, K[r]);
          if (r < 25 && bL[0] != bR[0]) { ok = 0; break; }
          if (r == 21 && (bL[4] ^ bR[4]) != B31) { ok = 0; break; }
          if (r >= 22 && r < 25 && bL[4] != bR[4]) { ok = 0; break; }
          if (r == 25 && !(bL[0]==bR[0]&&bL[1]==bR[1]&&bL[2]==bR[2]&&bL[3]==bR[3]&&
                           bL[4]==bR[4]&&bL[5]==bR[5]&&bL[6]==bR[6]&&bL[7]==bR[7])) { ok = 0; break; }
        }
        if (ok) {
          h26++;
          if ((u32)(s1(Wb[5] + B31) - s1(Wb[5])) == tgt25) f25++;
        }
      }
      nB += N20;
    }
    double p19 = (double)h19 / (double)N17;
    double p20_19 = h19 ? (double)h20 / (double)h19 : 0.0;
    double p26_20 = nB ? (double)h26 / (double)nB : 0.0;
    double p = p19 * p20_19 * p26_20;
    j->res[idx] = (res_t){di, ci, h19, h20, nB, h26, f25, p19, p20_19, p26_20, p};
  }
  return NULL;
}

static double mp_lcb(const double *y, int n, double c_cap, double delta) {
  double s = 0.0;
  for (int i = 0; i < n; i++) s += y[i];
  double m = s / n, ss = 0.0;
  for (int i = 0; i < n; i++) { double d = y[i] - m; ss += d * d; }
  double v = ss / (n - 1), lnd = log(2.0 / delta);
  return m - sqrt(2.0 * v * lnd / n) - (7.0 * c_cap * lnd) / (3.0 * (n - 1));
}

int main(int argc, char **argv) {
  const char *out_csv = (argc > 1) ? argv[1] : "holdout8192_r40_b5k20.csv";
  int N = 4 * N_PER_DID;
  res_t *all = calloc((size_t)N, sizeof(res_t));
  for (int di = 0; di < 4; di++) {
    pthread_t th[NT_PER_DID];
    job_t jobs[NT_PER_DID];
    int chunk = N_PER_DID / NT_PER_DID;
    for (int t = 0; t < NT_PER_DID; t++) {
      jobs[t].di = di;
      jobs[t].s_idx = t * chunk;
      jobs[t].e_idx = (t == NT_PER_DID - 1) ? N_PER_DID : (t + 1) * chunk;
      jobs[t].res = all + di * N_PER_DID;
      pthread_create(&th[t], NULL, wrk, &jobs[t]);
    }
    for (int t = 0; t < NT_PER_DID; t++) pthread_join(th[t], NULL);
  }
  FILE *fp = fopen(out_csv, "w");
  if (!fp) { perror("fopen"); return 1; }
  fprintf(fp, "did,ci,h19,h20,nB,h26,f25,p19,p20_19,p26_20,p\n");
  for (int i = 0; i < N; i++) {
    res_t *r = &all[i];
    fprintf(fp, "%d,%d,%llu,%llu,%llu,%llu,%llu,%.12e,%.12e,%.12e,%.12e\n",
      r->did, r->ci,
      (unsigned long long)r->h19, (unsigned long long)r->h20, (unsigned long long)r->nB,
      (unsigned long long)r->h26, (unsigned long long)r->f25,
      r->p19, r->p20_19, r->p26_20, r->p);
  }
  fclose(fp);

  /* Reference check at target geometry (R40_G_MACRO = 7.15e12, R2_floor = 18.6354) */
  double R2_floor = 18.6354;
  double MAC = 7150000000000.0, K_MAC = 35184372088832.0, WIN_P2 = 65536.0;
  double BASE_HIT = (141056.0 * 202752.0 * 0.125) / ldexp(1.0, 128);
  double FAC = MAC * K_MAC * WIN_P2 * BASE_HIT * R2_floor;
  double C_CAP = 2.0e-5; /* Pre-committed a-priori BEFORE drawing panel! */
  double *Y_all = calloc((size_t)N, sizeof(double));
  u64 tot_h26 = 0, tot_f25 = 0;
  int clip_all = 0;
  for (int di = 0; di < 4; di++) {
    double *Yd = calloc(N_PER_DID, sizeof(double));
    double sp = 0.0, sp2 = 0.0; int cl = 0;
    u64 dh26 = 0, df25 = 0;
    for (int idx = 0; idx < N_PER_DID; idx++) {
      res_t *r = &all[di * N_PER_DID + idx];
      double g = -expm1(-FAC * r->p);
      double y = (g > C_CAP) ? (cl++, C_CAP) : g;
      Yd[idx] = y; Y_all[di * N_PER_DID + idx] = y;
      sp += r->p; sp2 += r->p * r->p;
      dh26 += r->h26; df25 += r->f25;
    }
    tot_h26 += dh26; tot_f25 += df25; clip_all += cl;
    double mp = sp / N_PER_DID, vp = sp2 / N_PER_DID - mp * mp;
    double sy = 0, vy = 0;
    for (int idx = 0; idx < N_PER_DID; idx++) sy += Yd[idx];
    double my = sy / N_PER_DID;
    for (int idx = 0; idx < N_PER_DID; idx++) { double d = Yd[idx] - my; vy += d * d; }
    vy /= (N_PER_DID - 1);
    double eb99 = mp_lcb(Yd, N_PER_DID, C_CAP, 0.01);
    double b99 = mp_lcb(Yd, N_PER_DID, C_CAP, 0.0025);
    printf("did=%d n=%d mean*2^39=%.2f sd*2^39=%.2f f25/h26=%.5f clip=%d sy=%.16e vy=%.16e eb99=%.6e bonf99=%.6e\n",
      di, N_PER_DID, mp * ldexp(1.0, 39), sqrt(vp) * ldexp(1.0, 39),
      dh26 ? (double)df25 / dh26 : 0.0, cl, sy, vy, eb99, b99);
    free(Yd);
  }
  double sy = 0, vy = 0;
  for (int i = 0; i < N; i++) sy += Y_all[i];
  double my = sy / N;
  for (int i = 0; i < N; i++) { double d = Y_all[i] - my; vy += d * d; }
  vy /= (N - 1);
  double pool99 = mp_lcb(Y_all, N, C_CAP, 0.01);
  double pool999 = mp_lcb(Y_all, N, C_CAP, 0.001);
  printf("POOL  n=%d tot_h26=%llu tot_f25=%llu f25/h26=%.5f clip=%d sy=%.16e vy=%.16e pool99=%.6e pool999=%.6e\n",
    N, (unsigned long long)tot_h26, (unsigned long long)tot_f25,
    tot_h26 ? (double)tot_f25 / tot_h26 : 0.0, clip_all, sy, vy, pool99, pool999);
  free(Y_all); free(all);
  return 0;
}
```

### `audit_r40_all_h5.c`
SHA-256: `b0d0a344a1b5bcff5bc0aa2151d4e054ff28b3df4897c4ab54067a13c2b25f6e` (30659 bytes)
```c
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <math.h>

typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define B31 0x80000000u
#define K86_DW10 0x14044aa8u
#define K86_DW4_R 0x8013bf80u
#define K86_X12 0x676597b4u
#define K86_D11_0 0xffdfb000u
#define K86_D11_1 0x00205000u
#define K86_D11_2 0xffe05000u
#define K86_D11_3 0x001fb000u
#define K86_F14_B13 0x00002000u
#define K86_F14_B18 0x00040000u

static inline u32 rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 ror1(u32 x) { return (x >> 1u) | (x << 31u); }
static inline u32 rol1(u32 x) { return (x << 1u) | (x >> 31u); }
static inline u32 s0(u32 x) { return rr(x, 7u) ^ rr(x, 18u) ^ (x >> 3u); }
static inline u32 ds0(u32 w, u32 d) { return s0(w + d) - s0(w); }
static inline u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
static inline u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }

static u64 rng_next(u64 *s) {
  u64 z = (*s += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}

static inline u32 k86_d11_at(u32 did) {
  return (did & 2u) ? ((did & 1u) ? K86_D11_3 : K86_D11_2) : ((did & 1u) ? K86_D11_1 : K86_D11_0);
}
static inline u32 k86_d9_from_p(u32 p) {
  return 0xbffd843fu ^ (((p >> 2u) & 1u) * 0x00000780u) ^ (((p >> 3u) & 1u) * 0x0000f800u) ^ (((p >> 4u) & 1u) * 0x80000000u);
}
static inline u32 k86_d13_from_p(u32 p) {
  return 0x80144080u ^ ((p & 1u) * 0x001f8000u) ^ (((p >> 1u) & 1u) * 0xffe07f00u) ^ (((p >> 4u) & 1u) * 0x00007f00u);
}
static inline u32 k86_did_from_t(u32 t) {
  u32 t1 = (t >> 1u) & 1u, t2 = (t >> 2u) & 1u, t3 = (t >> 3u) & 1u, t6 = (t >> 6u) & 1u, t7 = (t >> 7u) & 1u, t8 = (t >> 8u) & 1u;
  u32 p8 = (t1 & t2) ^ t3, s0v = t7 ^ t1 ^ t6, s1v = t8 ^ t1 ^ p8 ^ t6;
  return (s1v << 1u) | (s0v ^ s1v);
}
static inline u32 k86_rc_from_t(u32 t) {
  u32 t0 = t & 1u, t1 = (t >> 1u) & 1u, t2 = (t >> 2u) & 1u, t3 = (t >> 3u) & 1u, t4 = (t >> 4u) & 1u;
  u32 t5 = (t >> 5u) & 1u, t6 = (t >> 6u) & 1u, t7 = (t >> 7u) & 1u, t8 = (t >> 8u) & 1u;
  u32 p8 = (t1 & t2) ^ t3, c8 = p8 ^ (t1 & t2 & t3);
  return (1u << 2u) | (t0 << 3u) | ((t0 ^ 1u) << 4u) | (t1 * 0xE0u) | (t2 << 8u) | (t3 << 9u) | (c8 * 0xC00u) | ((c8 ^ 1u) << 12u)
       | (t4 << 13u) | ((t4 ^ 1u) << 14u) | (t5 << 16u) | ((t5 ^ 1u) * 0x60000u) | (3u << 20u) | (t6 * 0xC00000u) | ((t6 ^ 1u) << 24u)
       | (t7 * 0x1E000000u) | ((t7 ^ 1u) << 29u) | (t8 << 30u) | ((t8 ^ 1u) << 31u);
}
static inline u32 k86_vv_u_from_t(u32 t) {
  u32 t0 = t & 1u, t1 = (t >> 1u) & 1u, t2 = (t >> 2u) & 1u, t3 = (t >> 3u) & 1u, t4 = (t >> 4u) & 1u;
  u32 t5 = (t >> 5u) & 1u, t6 = (t >> 6u) & 1u, t7 = (t >> 7u) & 1u, t8 = (t >> 8u) & 1u;
  u32 p8 = (t1 & t2) ^ t3;
  u32 vv_w = (t0 << 2u) | ((t1 ^ 1u) << 4u) | (t1 << 5u) | ((1u ^ t1 ^ t2) << 7u) | ((p8 ^ 1u) * 0x300u) | (p8 << 10u) | (t4 << 12u)
           | ((t5 ^ 1u) * 0x18000u) | (t5 << 18u) | ((t6 ^ 1u) << 21u) | (t6 << 22u) | ((t7 ^ 1u) * 0x3000000u) | (t7 << 26u) | ((t8 ^ 1u) << 29u) | (t8 << 30u);
  return (~vv_w) & K86_X12;
}

typedef struct { u32 a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2, CE1, CE2, rhs; } lsbeq_t;

static inline u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u16 A, u16 B, u16 C, u16 D, u16 br_m, u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
  u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
  u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), gx = (u16)(g1 ^ g2);
  u16 k1 = (u16)(gx ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & gx));
  u16 p_odd = (u16)(s0_ ^ br_m), g_sub = (u16)(((u16)(~s0_)) & br_m);
  u16 t1 = (u16)(k1 ^ g_sub), t2 = (u16)(k2 ^ ((u16)(~k1) & g_sub));
  u32 p_odd32 = (u32)p_odd | ((u32)p_odd << 16u);
  u32 t1_32 = (u32)t1 | ((u32)t1 << 16u), t2_32 = (u32)t2 | ((u32)t2 << 16u);
  u32 is_O = O_lanes & p_odd32, act = (E_lanes & ~p_odd32) | is_O;
  u32 u1 = t1_32 ^ is_O, u2 = t2_32 ^ (t1_32 & is_O);
  u32 an2 = act & ~u2, ay2 = act & u2;
  u32 m00 = an2 & ~u1, m01 = an2 & u1, m10 = ay2 & ~u1, m11 = ay2 & u1;
  u64 nxt = (u64)(m00 | (m11 >> 16u) | (m01 << 16u)) | ((u64)(m10 | (m01 >> 16u) | (m11 << 16u)) << 32u);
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

static inline u64 bw_lsb_rev_step_u(u64 v_nxt, u16 A, u16 B, u16 C, u16 D, u16 br_m, u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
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
  u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
  u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), gx = (u16)(g1 ^ g2);
  u16 k1 = (u16)(gx ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & gx));
  u16 p_odd = (u16)(s0_ ^ br_m), g_sub = (u16)(((u16)(~s0_)) & br_m);
  u16 t1 = (u16)(k1 ^ g_sub), t2 = (u16)(k2 ^ ((u16)(~k1) & g_sub));
  u16 v0 = (u16)(v & 0xFFFFULL), v1 = (u16)((v >> 16u) & 0xFFFFULL), v2 = (u16)((v >> 32u) & 0xFFFFULL), v3 = (u16)((v >> 48u) & 0xFFFFULL);
  u16 m00 = (u16)(~t2 & ~t1), m01 = (u16)(~t2 & t1), m10 = (u16)(t2 & ~t1), m11 = (u16)(t2 & t1);
  u16 c0 = (u16)((u16)(~p_odd) & (u16)((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11)));
  u16 mid = (u16)((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11));
  u16 c2 = (u16)((u16)(~p_odd) & mid), c1 = (u16)(p_odd & mid);
  u16 c3 = (u16)(p_odd & (u16)((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11)));
  return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

static inline u32 pack_bw_flags(u32 a1_mb, u32 a1_mx, u32 a2_mb, u32 a2_mx, u32 e1_cb, u32 e1_ce, u32 e2_cb, u32 e2_ce, u32 ca1, u32 ca2, u32 ce1, u32 ce2, u32 rhs, u32 vfix, u32 vval) {
  return ((ca1 & 1u) << 0u) | ((ca2 & 1u) << 1u) | ((ce1 & 1u) << 2u) | ((ce2 & 1u) << 3u) | ((rhs & 1u) << 4u)
       | ((a1_mb & 1u) << 5u) | ((a1_mx & 1u) << 6u) | ((a2_mb & 1u) << 7u) | ((a2_mx & 1u) << 8u)
       | ((e1_cb & 1u) << 9u) | ((e1_ce & 1u) << 10u) | ((e2_cb & 1u) << 11u) | ((e2_ce & 1u) << 12u)
       | ((vfix & 1u) << 13u) | ((vval & 1u) << 14u);
}

static u64 bw_ext_fwd1(u64 cur, u32 f) {
  u32 ba1_ = f & 1u, ba2_ = (f >> 1) & 1u, be1_ = (f >> 2) & 1u, be2_ = (f >> 3) & 1u, br_ = (f >> 4) & 1u;
  u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16) & 0xFFFF0000ULL);
  u32 O_lanes = (u32)((cur >> 16) & 0xFFFFULL) | (u32)((cur >> 32) & 0xFFFF0000ULL);
  u16 br_m = br_ ? 0xFFFFu : 0u;
  u16 a1_mx = ((f >> 6) & 1u) ? 0xFFFFu : 0u, A0 = ((f >> 5) & 1u) ? 0xFFFFu : (u16)(a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
  u16 e2_ce = ((f >> 12) & 1u) ? 0xFFFFu : 0u, B0 = ((f >> 11) & 1u) ? 0xFFFFu : (u16)(e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
  u16 a2_mx = ((f >> 8) & 1u) ? 0xFFFFu : 0u, C0 = (u16)(~(((f >> 7) & 1u) ? 0xFFFFu : (u16)(a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u))));
  u16 e1_ce = ((f >> 10) & 1u) ? 0xFFFFu : 0u, D0 = (u16)(~(((f >> 9) & 1u) ? 0xFFFFu : (u16)(e1_ce & (be1_ ? 0x3333u : 0xCCCCu))));
  u32 vf = (f >> 13) & 1u, vv = (f >> 14) & 1u;
  u64 n0 = (!vf || vv == 0u) ? bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u) : 0ULL;
  u64 n1 = (!vf || vv != 0u) ? bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce), (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u) : 0ULL;
  return n0 | n1;
}

static u64 bw_ext_rev1(u64 vnext, u32 f) {
  u32 ba1_ = f & 1u, ba2_ = (f >> 1) & 1u, be1_ = (f >> 2) & 1u, be2_ = (f >> 3) & 1u, br_ = (f >> 4) & 1u;
  u16 br_m = br_ ? 0xFFFFu : 0u;
  u16 a1_mx = ((f >> 6) & 1u) ? 0xFFFFu : 0u, A0 = ((f >> 5) & 1u) ? 0xFFFFu : (u16)(a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
  u16 e2_ce = ((f >> 12) & 1u) ? 0xFFFFu : 0u, B0 = ((f >> 11) & 1u) ? 0xFFFFu : (u16)(e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
  u16 a2_mx = ((f >> 8) & 1u) ? 0xFFFFu : 0u, C0 = (u16)(~(((f >> 7) & 1u) ? 0xFFFFu : (u16)(a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u))));
  u16 e1_ce = ((f >> 10) & 1u) ? 0xFFFFu : 0u, D0 = (u16)(~(((f >> 9) & 1u) ? 0xFFFFu : (u16)(e1_ce & (be1_ ? 0x3333u : 0xCCCCu))));
  u32 vf = (f >> 13) & 1u, vv = (f >> 14) & 1u;
  u64 r0 = (!vf || vv == 0u) ? bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u) : 0ULL;
  u64 r1 = (!vf || vv != 0u) ? bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce), (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u) : 0ULL;
  return r0 | r1;
}

/* Measure exact lsbeq DFS (returns total matched solutions, vis, iters, hit_dmax, hit_imax).
   For fmode=11: checks (ds0(w, d11) + dw10) == 0.
   For fmode=10: checks (ds0(w, dw10) + d9 - B31) == 0.
   Uses exact e7cd0b90 caps: d_max=65536, max_iters=4194304. */
typedef struct {
  u64 cnt;
  u64 vis;
  u64 iters;
  u32 hit_dmax;
  u32 hit_imax;
} lsb_res_t;

static lsb_res_t scan_lsbeq_exact(lsbeq_t eq, u32 fmode, u32 d11_val, u32 d9_val, u32 d_max, u32 max_iters, u32 early_cnt) {
  lsb_res_t r = {0, 0, 0, 0, 0};
  u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
  u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
  u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
  u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
  u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
  u64 reach[32], valid[32];
  u64 cur = 1ULL << 32u;
  for (u32 b = 0u; b < 32u; b++) {
    reach[b] = cur;
    cur = bw_ext_fwd1(cur, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w, e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, 0u, 0u));
    if (!cur) return r;
    a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w); a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
    e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w); e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
    ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w); ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
  }
  u64 vnext = cur;
  for (u32 step = 0u; step < 32u; step++) {
    u32 b = 31u - step;
    valid[b] = vnext;
    a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w); a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
    e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w); e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
    ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w); ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
    vnext = reach[b] & bw_ext_rev1(vnext, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w, e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, 0u, 0u));
  }
  if ((vnext & (1ULL << 32u)) == 0ULL) return r;
  u8 stk_su[32];
  u32 sp = 0u, acc = 0u;
  stk_su[0] = 2u;
  u32 iter = 0u;
  for (; iter < max_iters && sp <= 32u; iter++) {
    if (sp == 32u) {
      if (r.vis >= d_max) { r.hit_dmax = 1u; break; }
      r.vis++;
      u32 w = 0u - acc, ok = 0u;
      if (fmode == 11u) ok = ((ds0(w, d11_val) + K86_DW10) == 0u);
      else if (fmode == 10u) ok = ((ds0(w, K86_DW10) + d9_val - B31) == 0u);
      if (ok) {
        r.cnt++;
        if (early_cnt && r.cnt >= early_cnt) { r.iters = iter + 1u; return r; }
      }
      sp--; acc <<= 1u;
      a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w); a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
      e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w); e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
      ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w); ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
      continue;
    }
    u32 packed = (u32)stk_su[sp], u = packed >> 6u;
    if (u >= 2u) {
      sp--;
      if (sp <= 32u) {
        acc <<= 1u;
        a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w); a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
        e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w); e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
        ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w); ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
      }
      continue;
    }
    u32 s = packed & 63u;
    stk_su[sp] = (u8)(((u + 1u) << 6u) | s);
    u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
    u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2, se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
    u32 sum_u = 6u + (s & 3u) + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u))) + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
              - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u))) - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u))) - (rhs_w & 1u);
    if ((sum_u & 1u) == 0u) {
      u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
      u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
      u32 sw = (nceq << 4u) | lane;
      if ((valid[sp] >> sw) & 1ULL) {
        sp++;
        if (sp < 32u) stk_su[sp] = (u8)((lane << 2u) | nceq);
        acc = (acc >> 1u) | (u << 31u);
        a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w); a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
        e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w); e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
        ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w); ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
      }
    }
  }
  r.iters = iter;
  if (sp <= 32u && !r.hit_dmax) r.hit_imax = 1u;
  return r;
}

/* Brute-force build valid F_11 / F_10 / F_12 witness w_star directly by uniform sampling on the exact fiber! */
static u32 sample_w_in_f12(u64 *rng, u32 t9, u32 d12_tw, u32 d11_val) {
  u32 f12_vv = k86_vv_u_from_t(t9);
  u32 t0 = t9 & 1u, t1 = (t9 >> 1) & 1u, t5 = (t9 >> 5) & 1u, t6 = (t9 >> 6) & 1u, t7 = (t9 >> 7) & 1u, t8 = (t9 >> 8) & 1u;
  u32 fb0 = f12_vv & 0xB4u, fb1 = (f12_vv >> 8) & 0x97u, fb2 = (f12_vv >> 16) & 0x65u, fb3 = (f12_vv >> 24) & 0x67u;
  u32 m0 = (u32)rng_next(rng) & 15u, m1 = (u32)rng_next(rng) & 7u, m2 = (u32)rng_next(rng) & 1u, m3 = (u32)rng_next(rng) & 1u;
  u32 u0b = m0 & 1u, u3b = (m0 >> 2) & 1u;
  u32 ub0 = fb0 | u0b | (m0 & 2u) | (u3b << 3) | (((m0 >> 3) & 1u) << 6);
  u32 u17 = u0b ^ t1 ^ t7, u20 = u3b ^ t1 ^ t6, u27 = u3b ^ t5 ^ t8, u31 = u3b ^ t5 ^ t7;
  u32 ub1 = fb1 | ((m1 & 1u) << 3) | ((m1 & 6u) << 4);
  u32 u23 = m2 ^ 1u ^ t0 ^ t1 ^ t6 ^ t7;
  u32 ub2 = fb2 | (u17 << 1) | (m2 << 3) | (u20 << 4) | (u23 << 7);
  u32 ub3 = fb3 | (u27 << 3) | (m3 << 4) | (u31 << 7);
  u32 uval = ub0 | (ub1 << 8) | (ub2 << 16) | (ub3 << 24);
  u32 w = ~uval;
  if (ds0(w, d12_tw) + d11_val + d11_val != 0u) {
    fprintf(stderr, "BUG: F12 sample invalid t9=%u\n", t9); exit(1);
  }
  return w;
}

static u32 count_eq12_exact(lsbeq_t eq_not, u32 t9, u32 d12_tw, u32 d11_val) {
  u32 f12_vv = k86_vv_u_from_t(t9);
  u32 t0 = t9 & 1u, t1 = (t9 >> 1) & 1u, t5 = (t9 >> 5) & 1u, t6 = (t9 >> 6) & 1u, t7 = (t9 >> 7) & 1u, t8 = (t9 >> 8) & 1u;
  u32 fb0 = f12_vv & 0xB4u, fb1 = (f12_vv >> 8) & 0x97u, fb2 = (f12_vv >> 16) & 0x65u, fb3 = (f12_vv >> 24) & 0x67u;
  u32 cnt = 0u;
  for (u32 m0 = 0; m0 < 16; m0++) {
    u32 u0b = m0 & 1u, u3b = (m0 >> 2) & 1u;
    u32 ub0 = fb0 | u0b | (m0 & 2u) | (u3b << 3) | (((m0 >> 3) & 1u) << 6);
    u32 u17 = u0b ^ t1 ^ t7, u20 = u3b ^ t1 ^ t6, u27 = u3b ^ t5 ^ t8, u31 = u3b ^ t5 ^ t7;
    u32 ub2_b = fb2 | (u17 << 1) | (u20 << 4), ub3_b = fb3 | (u27 << 3) | (u31 << 7);
    for (u32 m1 = 0; m1 < 8; m1++) {
      u32 ub1 = fb1 | ((m1 & 1u) << 3) | ((m1 & 6u) << 4);
      for (u32 m2 = 0; m2 < 2; m2++) {
        u32 u23 = m2 ^ 1u ^ t0 ^ t1 ^ t6 ^ t7;
        u32 ub2 = ub2_b | (m2 << 3) | (u23 << 7);
        for (u32 m3 = 0; m3 < 2; m3++) {
          u32 ub3 = ub3_b | (m3 << 4);
          u32 uval = ub0 | (ub1 << 8) | (ub2 << 16) | (ub3 << 24);
          u32 w12 = ~uval;
          if (ds0(w12, d12_tw) + d11_val + d11_val != 0u) { fprintf(stderr, "BUG F12 enum\n"); exit(1); }
          /* Note: eq_not has CA1=(CE8_R - T1_8_R - d12)+1, CA2=(CE8_L - T1_8_L)+1, CE1=(CE8_R-d12)+1, CE2=CE8_L+1,
             and u_not = ~w12 = -(w12+1), so CA1 - u_not = CE8_R - T1_8_R - d12 - w12? Wait:
             (X+1) + (~w12) = (X+1) + (-1-w12) = X - w12! EXACTLY! */
          u32 EL8 = (eq_not.CE2 - 1u) - w12, ER8 = (eq_not.CE1 - 1u) - w12;
          u32 AL4 = (eq_not.CA2 - 1u) - w12, AR4 = (eq_not.CA1 - 1u) - w12;
          u32 lhs = MAJ(eq_not.a1p, eq_not.a1q, AR4) - MAJ(eq_not.a2p, eq_not.a2q, AL4)
                  + CH(eq_not.e2p, eq_not.e2q, EL8) - CH(eq_not.e1p, eq_not.e1q, ER8);
          if (lhs == eq_not.rhs) cnt++;
        }
      }
    }
  }
  return cnt;
}

/* Precompute exact F_11 / F_10 tables for fast unbiased uniform sampling of w_star!
   No, even faster: sample random w until ds0 matches? F_11 has density 2^-11.6 (~3200 trials/sample),
   F_10 has density 2^-15 (~32768 trials/sample). For 1024 samples on 12 threads, F_11 takes ~3ms and F_10 takes ~20ms! */

/* Also W[9..7] exact DP */
static inline u32 s3_nib_fwd(u32 src4, u32 delta) {
  u32 odd = delta & 1u, s2 = odd ? (src4 >> 1) : src4;
  u32 out = (s2 & 1u) | ((s2 >> 1) & 2u), q0 = (((delta + odd) >> 1) - 2u) & 3u;
  if (q0 & 1u) out <<= 1;
  if (q0 & 2u) out <<= 2;
  return out;
}
static inline u32 s3_step_fwd(u32 cur, u32 p) {
  u32 dch_u = p & 15u, s0L_b = (p >> 4) & 1u, s0R_b = (p >> 5) & 1u, dw_hi_b = (p >> 6) & 1u;
  u32 lo4 = cur & 0xfu, hi4 = (cur >> 4) & 0xfu;
  u32 o00 = s3_nib_fwd(lo4, dch_u + s0L_b - (s0R_b ^ dw_hi_b));
  u32 o01 = s3_nib_fwd(lo4, dch_u + (s0L_b ^ 1u) - (s0R_b ^ (dw_hi_b ^ 1u)));
  u32 o10 = s3_nib_fwd(hi4, dch_u + s0L_b - (s0R_b ^ (dw_hi_b ^ 1u)));
  u32 o11 = s3_nib_fwd(hi4, dch_u + (s0L_b ^ 1u) - (s0R_b ^ dw_hi_b));
  return (o00 | (dw_hi_b ? 0u : (o01 | o10))) | ((o11 | (dw_hi_b ? (o01 | o10) : 0u)) << 4);
}
static u64 count_exact_s3(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 cap_early) {
  u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
  u32 dW_lo18 = dW & 0x3ffffu, dw_hi_0 = dW >> 18;
  u64 total = 0;
  for (u32 lo = 0; lo < (1u << 18); lo++) {
    u32 r_sum = lo + dW_lo18, r_lo18 = r_sum & 0x3ffffu, cw18 = r_sum >> 18;
    u32 chR = cR ^ (mR & (CER - r_lo18)), chL = cL ^ (mL & (CEL - lo));
    u32 s0L = (lo >> 7) ^ (lo >> 3), s0R = (r_lo18 >> 7) ^ (r_lo18 >> 3);
    u32 dp[8] = {0}; dp[(cw18 << 2) | 2u] = 1u;
    for (int b = 0; b < 11; b++) {
      u32 nxt[8] = {0}, dw_b = (dw_hi_0 >> b) & 1u;
      u32 db = 6u + ((chR >> b) & 1u) - ((chL >> b) & 1u) - ((K_tgt >> b) & 1u);
      u32 sl = (s0L >> b) & 1u, sr = (s0R >> b) & 1u;
      for (int s = 0; s < 8; s++) {
        u32 cnt = dp[s]; if (!cnt) continue;
        u32 cw = s >> 2, cb = s & 3;
        for (u32 wb = 0; wb < 2; wb++) {
          u32 srr = wb + dw_b + cw, rb = srr & 1u, ncw = srr >> 1;
          u32 sum_u = db + cb + (sl ^ wb) - (sr ^ rb);
          if ((sum_u & 1u) == 0u) nxt[(ncw << 2) | (((sum_u >> 1) - 2u) & 3u)] += cnt;
        }
      }
      for (int s = 0; s < 8; s++) dp[s] = nxt[s];
      if ((dp[0]|dp[1]|dp[2]|dp[3]|dp[4]|dp[5]|dp[6]|dp[7]) == 0u) goto next_lo;
    }
    {
      u8 dpm[12]; u32 cur = cw18 ? 0x40u : 0x04u;
      u32 dw_w = dw_hi_0, kl_w = K_tgt, cr_w = chR, cl_w = chL, sl_w = s0L, sr_w = s0R;
      for (int b = 0; b < 11; b++) {
        dpm[b] = (u8)cur;
        u32 db = 6u + (cr_w & 1u) - (cl_w & 1u) - (kl_w & 1u);
        cur = s3_step_fwd(cur, db | ((sl_w & 1u) << 4) | ((sr_w & 1u) << 5) | ((dw_w & 1u) << 6));
        dw_w >>= 1; kl_w >>= 1; cr_w >>= 1; cl_w >>= 1; sl_w >>= 1; sr_w >>= 1;
      }
      dpm[11] = (u8)cur;
      u32 stk_s[12], stk_w[12], stk_hi[12]; int sp = 0;
      stk_s[0] = (cw18 << 2) | 2u; stk_w[0] = 0; stk_hi[0] = 0;
      while (sp >= 0) {
        if (sp == 11) {
          u32 base = lo | (stk_hi[11] << 18);
          for (u32 hi3 = 0; hi3 < 8; hi3++) {
            u32 w = base | (hi3 << 29), r = w + dW;
            if (((cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r)) == K_tgt) {
              total++;
              if (cap_early && total >= cap_early) return total;
            }
          }
          sp--; continue;
        }
        if (stk_w[sp] >= 2) { sp--; continue; }
        u32 wb = stk_w[sp]++, s = stk_s[sp], cw = s >> 2, cb = s & 3;
        u32 dw_b = (dw_hi_0 >> sp) & 1u, srr = wb + dw_b + cw, rb = srr & 1u, ncw = srr >> 1;
        u32 db = 6u + ((chR >> sp) & 1u) - ((chL >> sp) & 1u) - ((K_tgt >> sp) & 1u);
        u32 sum_u = db + cb + (((s0L >> sp) & 1u) ^ wb) - (((s0R >> sp) & 1u) ^ rb);
        if ((sum_u & 1u) == 0u) {
          u32 ns = (ncw << 2) | (((sum_u >> 1) - 2u) & 3u);
          if (dpm[sp + 1] & (1u << ns)) {
            stk_s[sp + 1] = ns; stk_w[sp + 1] = 0;
            stk_hi[sp + 1] = stk_hi[sp] | (wb << sp);
            sp++;
          }
        }
      }
    }
  next_lo:;
  }
  return total;
}

typedef struct {
  int stage; /* 0=eq12, 1=eq11, 2=eq10, 3=W9, 4=W8, 5=W7 */
  int nsamples;
  int tid;
  u64 *out_m;
  u32 *out_dmax;
  u32 *out_imax;
} job_t;

#define NT 12
static job_t g_jobs[NT];

static void *run_job(void *arg) {
  job_t *j = (job_t *)arg;
  u64 rng = 0xD00DFACECAFEBABEULL ^ ((u64)(j->stage + 11) * 0x9e3779b97f4a7c15ULL) ^ ((u64)(j->tid + 1) * 0xbf58476d1ce4e5b9ULL);
  for (int i = j->tid; i < j->nsamples; i += NT) {
    if (j->stage == 0) {
      /* eq12: exact K86 512-element affine subspace */
      u32 t9 = (u32)rng_next(&rng) & 511u;
      u32 did = k86_did_from_t(t9), d11 = k86_d11_at(did), d12 = k86_rc_from_t(t9) - K86_DW4_R;
      u32 w_star = sample_w_in_f12(&rng, t9, d12, d11);
      u32 AR6 = (u32)rng_next(&rng), AR5 = (u32)rng_next(&rng), AL6 = (u32)rng_next(&rng), AL5 = (u32)rng_next(&rng);
      u32 ER10 = (u32)rng_next(&rng), ER9 = (u32)rng_next(&rng), EL10 = (u32)rng_next(&rng), EL9 = (u32)rng_next(&rng);
      u32 CE8_L = (u32)rng_next(&rng), CE8_R = (u32)rng_next(&rng);
      u32 T1_8_L = (u32)rng_next(&rng), T1_8_R = (u32)rng_next(&rng);
      u32 EL8 = CE8_L - w_star, ER8 = CE8_R - (w_star + d12);
      u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
      u32 rhs = MAJ(AR6, AR5, AR4) - MAJ(AL6, AL5, AL4) + CH(EL10, EL9, EL8) - CH(ER10, ER9, ER8);
      /* Exact note: in close_f12_inner:
         lsbeq_t eq12_not = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, (CE8_R - T1_8_R - d12)+1, (CE8_L - T1_8_L)+1, (CE8_R - d12)+1, CE8_L+1, rhs12}
         Wait: check sign of CH in eq13_step_u!
         sum = 6 + c + MAJ(a1,a2,sa1) + CH(e2,se2) - MAJ(a2,sa2) - CH(e1,se1) - rhs!
         And e1 corresponds to ER10,ER9, e2 corresponds to EL10,EL9!
         And EL8 = CE8_L - w12, ER8 = CE8_R - d12 - w12.
         So lhs = MAJ(AR6,AR5,AR4) - MAJ(AL6,AL5,AL4) + CH(EL10,EL9,EL8) - CH(ER10,ER9,ER8). Matches! */
      lsbeq_t eq = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, (CE8_R - T1_8_R - d12) + 1u, (CE8_L - T1_8_L) + 1u, (CE8_R - d12) + 1u, CE8_L + 1u, rhs};
      j->out_m[i] = count_eq12_exact(eq, t9, d12, d11);
      j->out_dmax[i] = 0u; j->out_imax[i] = 0u;
    } else if (j->stage == 1) {
      /* eq11: AL3 == AR3 enforced (matches close_f12_inner!), so CA1 == CA2! */
      u32 did = (u32)rng_next(&rng) & 3u, d11 = k86_d11_at(did), w_star;
      do { w_star = (u32)rng_next(&rng); } while (ds0(w_star, d11) + K86_DW10 != 0u);
      u32 AR5 = (u32)rng_next(&rng), AR4 = (u32)rng_next(&rng), AL5 = (u32)rng_next(&rng), AL4 = (u32)rng_next(&rng);
      u32 ER9 = (u32)rng_next(&rng), ER8 = (u32)rng_next(&rng), EL9 = (u32)rng_next(&rng), EL8 = (u32)rng_next(&rng);
      u32 CE7_L = (u32)rng_next(&rng), CE7_R = (u32)rng_next(&rng), T1_7_L = (u32)rng_next(&rng);
      /* AL3 == AR3 <=> (CE7_R - T1_7_R - d11) == (CE7_L - T1_7_L) */
      u32 T1_7_R = (CE7_R - d11) - (CE7_L - T1_7_L);
      u32 EL7 = CE7_L - w_star, ER7 = CE7_R - (w_star + d11);
      u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
      if (AL3 != AR3) { fprintf(stderr, "BUG eq11 AL3!=AR3\n"); exit(1); }
      u32 rhs = MAJ(AR5, AR4, AR3) - MAJ(AL5, AL4, AL3) + CH(EL9, EL8, EL7) - CH(ER9, ER8, ER7);
      lsbeq_t eq = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - d11, CE7_L - T1_7_L, CE7_R - d11, CE7_L, rhs};
      lsb_res_t lr = scan_lsbeq_exact(eq, 11u, d11, 0u, 65536u, 4194304u, 0u);
      j->out_m[i] = lr.cnt;
      j->out_dmax[i] = lr.hit_dmax;
      j->out_imax[i] = lr.hit_imax;
    } else if (j->stage == 2) {
      /* eq10: AL3 == AR3 AND AL2 == AR2 enforced (exact close_f12_inner condition!) */
      u32 p5 = (u32)rng_next(&rng) & 31u, d9 = k86_d9_from_p(p5), w_star;
      do { w_star = (u32)rng_next(&rng); } while ((ds0(w_star, K86_DW10) + d9 - B31) != 0u);
      u32 AR4 = (u32)rng_next(&rng), AL4 = (u32)rng_next(&rng), A3 = (u32)rng_next(&rng);
      u32 ER8 = (u32)rng_next(&rng), ER7 = (u32)rng_next(&rng), EL8 = (u32)rng_next(&rng), EL7 = (u32)rng_next(&rng);
      u32 CE6_L = (u32)rng_next(&rng), CE6_R = (u32)rng_next(&rng), T1_6_L = (u32)rng_next(&rng);
      u32 T1_6_R = (CE6_R - K86_DW10) - (CE6_L - T1_6_L);
      u32 EL6 = CE6_L - w_star, ER6 = CE6_R - (w_star + K86_DW10);
      u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
      if (AL2 != AR2) { fprintf(stderr, "BUG eq10 AL2!=AR2\n"); exit(1); }
      u32 rhs = MAJ(AR4, A3, AR2) - MAJ(AL4, A3, AL2) + CH(EL8, EL7, EL6) - CH(ER8, ER7, ER6);
      lsbeq_t eq = {AR4, A3, AL4, A3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - K86_DW10, CE6_L - T1_6_L, CE6_R - K86_DW10, CE6_L, rhs};
      lsb_res_t lr = scan_lsbeq_exact(eq, 10u, 0u, d9, 65536u, 4194304u, 0u);
      j->out_m[i] = lr.cnt;
      j->out_dmax[i] = lr.hit_dmax;
      j->out_imax[i] = lr.hit_imax;
    } else {
      u32 ERa = (u32)rng_next(&rng), ERb = (u32)rng_next(&rng);
      u32 ELa = (u32)rng_next(&rng), ELb = (u32)rng_next(&rng);
      u32 CER = (u32)rng_next(&rng), CEL = (u32)rng_next(&rng);
      u32 w_star = (u32)rng_next(&rng), p = (u32)rng_next(&rng) & 31u;
      u32 d9 = k86_d9_from_p(p), dW = 0u;
      if (j->stage == 3) {
        dW = d9;
      } else if (j->stage == 4) {
        u32 w9 = (u32)rng_next(&rng); dW = 0u - ds0(w9, d9);
      } else {
        u32 d4 = 0u - k86_d13_from_p(p), w9 = (u32)rng_next(&rng);
        u32 dW8 = 0u - ds0(w9, d9), w8 = (u32)rng_next(&rng);
        dW = B31 - ds0(w8, dW8);
        ERb = ELb + d4;
      }
      u32 r_star = w_star + dW;
      u32 K_tgt = CH(ERa, ERb, CER - r_star) - CH(ELa, ELb, CEL - w_star) + s0(w_star) - s0(r_star);
      j->out_m[i] = count_exact_s3(ERa, ERb, ELa, ELb, CER, CEL, dW, K_tgt, 512u);
      j->out_dmax[i] = (j->out_m[i] >= 512u) ? 1u : 0u;
      j->out_imax[i] = 0u;
    }
  }
  return NULL;
}

static void boot_lcb_k(const u64 *m, int n, double cap, double *out_pt, double *out_b99, double *out_b999) {
  double *r = malloc(sizeof(double) * n);
  double s = 0.0;
  for (int i = 0; i < n; i++) {
    double v = (double)m[i];
    r[i] = fmin(v, cap) / v;
    s += r[i];
  }
  *out_pt = s / n;
  const int B = 4000;
  double *bs = malloc(sizeof(double) * B);
  u64 rng = 0x13579BDF2468ACE0ULL ^ (u64)cap;
  for (int b = 0; b < B; b++) {
    double sb = 0.0;
    for (int i = 0; i < n; i++) sb += r[rng_next(&rng) % (u64)n];
    bs[b] = sb / n;
  }
  /* simple sort */
  for (int i = 0; i < B - 1; i++) {
    for (int j = i + 1; j < B; j++) {
      if (bs[j] < bs[i]) { double t = bs[i]; bs[i] = bs[j]; bs[j] = t; }
    }
  }
  *out_b99 = bs[(int)(0.01 * B)];
  *out_b999 = bs[(int)(0.001 * B)];
  free(r); free(bs);
}

static void run_stage(int stage, const char *name, int nsamples) {
  u64 *m = calloc(nsamples, sizeof(u64));
  u32 *dm = calloc(nsamples, sizeof(u32));
  u32 *im = calloc(nsamples, sizeof(u32));
  pthread_t th[NT];
  for (int t = 0; t < NT; t++) {
    g_jobs[t].stage = stage; g_jobs[t].nsamples = nsamples;
    g_jobs[t].tid = t; g_jobs[t].out_m = m; g_jobs[t].out_dmax = dm; g_jobs[t].out_imax = im;
    pthread_create(&th[t], NULL, run_job, &g_jobs[t]);
  }
  for (int t = 0; t < NT; t++) pthread_join(th[t], NULL);
  double sum_m = 0, sum_inv = 0;
  double k8 = 0, k16 = 0, k32 = 0, k64 = 0, k128 = 0, k256 = 0;
  u64 mx = 0, zero_bug = 0, gt32 = 0, gt64 = 0, gt128 = 0, n_dm = 0, n_im = 0;
  for (int i = 0; i < nsamples; i++) {
    u64 v = m[i]; n_dm += dm[i]; n_im += im[i];
    if (v == 0) { zero_bug++; continue; }
    if (v > mx) mx = v;
    if (v > 32) gt32++;
    if (v > 64) gt64++;
    if (v > 128) gt128++;
    double dv = (double)v;
    sum_m += dv; sum_inv += 1.0 / dv;
    k8 += fmin(dv, 8.0) / dv;
    k16 += fmin(dv, 16.0) / dv;
    k32 += fmin(dv, 32.0) / dv;
    k64 += fmin(dv, 64.0) / dv;
    k128 += fmin(dv, 128.0) / dv;
    k256 += fmin(dv, 256.0) / dv;
  }
  double n = (double)(nsamples - (int)zero_bug);
  double pt32, b99_32, b999_32, pt64, b99_64, b999_64, pt128, b99_128, b999_128;
  /* zero-bug items handled only if >0 */
  u64 *mclean = calloc(nsamples - (int)zero_bug, sizeof(u64));
  int cc = 0; for (int i = 0; i < nsamples; i++) if (m[i] > 0) mclean[cc++] = m[i];
  boot_lcb_k(mclean, cc, 32.0, &pt32, &b99_32, &b999_32);
  boot_lcb_k(mclean, cc, 64.0, &pt64, &b99_64, &b999_64);
  boot_lcb_k(mclean, cc, 128.0, &pt128, &b99_128, &b999_128);
  printf("%-8s n=%d zero=%llu dm=%llu im=%llu E_sb[M]=%.2f E_sb[1/M]=%.4f max=%llu | >32=%.4f >64=%.4f >128=%.4f\n",
         name, nsamples, (unsigned long long)zero_bug, (unsigned long long)n_dm, (unsigned long long)n_im,
         sum_m / n, sum_inv / n, (unsigned long long)mx, (double)gt32 / n, (double)gt64 / n, (double)gt128 / n);
  printf("         k8=%.4f k16=%.4f k32=%.4f(b99=%.4f,b999=%.4f) k64=%.4f(b99=%.4f,b999=%.4f) k128=%.4f(b99=%.4f,b999=%.4f) k256=%.4f\n",
         k8 / n, k16 / n, pt32, b99_32, b999_32, pt64, b99_64, b999_64, pt128, b99_128, b999_128, k256 / n);
  free(mclean); free(m); free(dm); free(im);
}

int main(void) {
  run_stage(0, "K86_eq12", 4096);
  run_stage(1, "K86_eq11", 1024);
  run_stage(2, "K86_eq10", 1024);
  run_stage(3, "K86_W9", 512);
  run_stage(4, "K86_W8", 512);
  run_stage(5, "K86_W7", 512);
  return 0;
}
```
