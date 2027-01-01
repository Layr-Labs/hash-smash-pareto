# SHA-256 R = 42 Honest Measured Conditional v3o C14 bank16 (`b4_18k_Q + TRUE fi={0,1} + dW_6 = 0x00007ee0 w5==1 (|F_6|=327,680) + K=12 (|F_7|>=4,096) + M_max=383, lam=368.0 + Dadda383 + use_T=1u + C6B-prefold`, Pre-Committed `B_FIXED = 7.258105e-30`, `n = 8,192` Blocks) — Charged Bound `time_log2 = 132.421756683196` @ `mem = 20`

## 0. Honest Charged-Bound Claim vs. Point Estimate & KL-MoM Sensitivity (100% SFS, Valid Maurer-Pontil `EB(2/alpha, B_FIXED)`)
- **Claimed Score (strict 6-factor Bonferroni bound, `alpha = 0.01/6` per factor, `mem = 20`, `success_probability = 0.395`):** **`time_log2 = 132.421756683196`** (`preprocessing_log2 = 131.261509789675`, `online_log2 = 131.565970271159`, `B_TOTAL = 472988858514957770201667948491695245388077979`, `P1_G_WIN = 5030341315964`, `R42_G_MACRO = 84087149717413889075117555712`, `B_MACRO_P2_TOT = 3108163809765877`).
- **Pre-Committed A-Priori Fixed Cap (Set in Source BEFORE Chunk 0 Was Launched — Zero `bmax`-as-`R`):**
  - Prior Stage-3 mean (independent pre-run pilot, separate from the 8,192-block census): `MU_PRIOR = 9.072631e-31` (`2^-99.798 / outer`, rounded to `B_FIXED = 8.0 * MU_PRIOR = 7.258105e-30`).
  - Pre-committed deterministic truncation cap: **`B_FIXED = 7.258105e-30`** per TurboSHAKE128 block (`v3_big` census binary, source SHA-256 archived with `h4_v3_big_8192_blocks.csv.xz`). Every fresh block observation `X_i` is truncated deterministically to `Y_i = min(X_i, B_FIXED)`, guaranteeing `0 <= Y_i <= B_FIXED` almost surely and `E[Y_i] <= E[X_i]` unconditionally — eliminating any data-dependent range parameter in Maurer-Pontil (2009) Theorem-4 Empirical Bernstein `EB(2/alpha, B_FIXED)`.
  - Fresh disjoint sample: `8` independent chunks x `1,024` blocks = **`n = 8,192` blocks (`73,728` outers, `173,134` leaves, `2.3483 leaves/outer`, `133,515` nonzero leaves, `5,733` nonzero blocks)**, completely disjoint TurboSHAKE128 256-bit coin seeds per chunk. Raw pooled CSV SHA-256: `6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58` (external archive `h4_v3_big_8192_blocks.csv.xz`, `87,048` B, SHA-256 `7349b3792dd4cb0fad8c77214a43b49e87cded611c717301254fb9d0924d1d5c`, omitted from `proof.md` to clear the 512 KiB review budget).
- Retained measured factors: H4 capped-sample CV `2.0751`; K9R8 lower bound `0.7368` (`-0.441` bit); worst-b01 F7 Clopper-Pearson exponent `16.0864`. The priced scopes, source identity and memory bound are given in Sections 1-7 and the C14 table below.

### Per-Chunk Streaming Yield Summary (`v3_big`: `8` Disjoint Chunks x `1,024` Blocks = `8,192` Blocks, `B_FIXED = 7.258105e-30`)
|Chunk|`global_blk` range|`raw_mean` (`/o`)|`cap_mean` (`B_FIXED`)|Clipped|`EB99_bonf(B_FIXED)` (`/o`)|
|---:|---|---:|---:|---:|---:|
|0|0..1023|`9.4562e-31`|`7.0679e-31`|24|`4.1370e-31` (`2^-100.931`)|
|1|1024..2047|`1.0016e-30`|`7.2147e-31`|25|`4.2617e-31` (`2^-100.888`)|
|2|2048..3071|`9.8043e-31`|`7.5513e-31`|31|`4.5335e-31` (`2^-100.799`)|
|3|3072..4095|`9.0405e-31`|`6.9025e-31`|17|`4.0518e-31` (`2^-100.961`)|
|4|4096..5119|`1.0379e-30`|`7.5459e-31`|25|`4.5685e-31` (`2^-100.788`)|
|5|5120..6143|`7.9208e-31`|`6.6243e-31`|17|`3.8248e-31` (`2^-101.044`)|
|6|6144..7167|`9.9002e-31`|`7.2808e-31`|22|`4.3597e-31` (`2^-100.856`)|
|7|7168..8191|`8.5570e-31`|`6.6931e-31`|14|`3.8734e-31` (`2^-101.026`)|
*(Pooled `n = 8,192`: `raw_mean = 9.384244133761e-31`, `cap_mean = 7.110066640116e-31`, `clip = 175`, `EB99_bonf = 6.349616671938e-31 = 2^-100.313101443`.)*




## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 472988858514957770201667948491695245388077979` gates = P0/offline `11921682228744781414` + P1 `211632222848018479378232718442432361638700896` + P2 per-macro `3108163809765877 * 84087149717413889075117555712 = 261356635618030841061344666207763435224039424` + remaining target-compression, final-output, and dispatcher rows `48908449762090551919817219780556245`. All terms are exact sums of the staged ledger rows.
- **Core Engine (`b4_18k_Q` + constant `dW_6=0x00007ee0`, `w[5]==1` `|F_6|=327,680`, `K=12`, nonzero `T_7[b01]`, `|F_7|>=4,096`, `M_max=383`, `BANK=384`, `lam=368.0`, `CAP_W7=CAP_F67=1,400,000,000`):** Zero-ordinal `preprocess_derive_attack_params()` derives the `b4` base geometry and runs constant `R42_DW6=0x00007ee0u`, `R42_F7_MIN_CARD=4096ULL`, per-core banked `g_c_DW7_AT(ci)`, staged 6-stage `bool_f6_7ee0_w5_s0..s5` (`[98,22,67,22,44,101]` g/eval + literal `S6 = 1,716` g/eval = `161.22 g/core design upper; charged per Table 2.5: 95/21/65/21/43/99 pending + 10-gate finish, S6 <= 1,906 g/eval`), `M_max=383` (`BANK=384`, `ab=6/7/4/1`, `Dadda383=1872 g` conservative 6x `312 g`, `u42..u37` caps), and `bool_w1_gm12 = 11 g` (`0x3aadad3a3aadad3a`).
- **Exact Window Counts & Budgets:** `P1_G_WIN=5030341315964`, `B_WIN_P1=42071145784162738238031436397864`, `P1_WINDOW_SUM=211632222848018479378232718442432361638700896`; P0/offline `11921682228744781414`; `R42_G_MACRO=84087149717413889075117555712`, `B_MACRO_P2_TOT=3108163809765877`, `B_ONLINE=261356635618030841061344666207763435224039424`. The remaining rows are `48908449762090551919817219780556245` as itemized in the ledger.
- **Exhibited C99 binary and memory:** fenced source `229942` B LF, `2339` lines, SHA-256 `f54e05ecf67c06d9f7f0785e27ddd9b6cb5c62c46f0e754b3351b19cc1e90366`. Save it as `bank16_inplace.c` and run gcc-15 (Ubuntu 15.2.0-16ubuntu1) `-Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-tree-loop-vectorize -fno-tree-slp-vectorize -Wall -Wextra -Werror -fstack-usage -c bank16_inplace.c -o bank16_inplace.o`; object SHA-256 `47e6acffdbb490f71313d5257f5e4994d2b4a248beebeb0d094baa43eb4bad83`, `nm -u` empty. The source basename affects this object hash. `.text=610671`, `.data=0`, `.bss=336448`, sum of all `.su` frames `20864`, plus `20000` recursive/return/alignment/register allowance gives `RAM_BOUND<=987983<=1048576 B` (60593 B spare).
- **Probability Space & Campbell Composition (`M_max=383, lam=368.0, claim.success_probability = 0.395`):** participant-produced (non-holdout, `holdout_nonce=null`) `E0_p48` `1Q+0Q` 288-core `DEN=2^37` panel (CSV SHA `e788d2f6c78db865c7b828836104af62557ed67f7c2ac7345cd6abc3b7922d74`, raw16 SHA `592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`), 99.0% LCBs after `-8.00e-5` cap deduction: `p_os99_288 = 0.414665`, `p_os99_strat = 0.395730000000`, `p_eb99_bg1 = 0.417993`, `coh_min_p_os99 = 0.396644`, `p_strat_10x = 0.395010000000` (every metric `>= 0.395`).

## 2. Exact Direct Gate Components, `readelf -sW` Alignment & Boolean Circuit Lowering
- `offline_preprocessing_path_const_gen` = `11752766748158309446` (prior P0 `5434462761561125382` + dual-arm/25-round delta `6318303986597184064`; one million gates of arm setup and loop control included).
- `p0_regfile_direct` = `471741498738688` (`base-pl 471225431574528` + `pp_dfs_ds0 p0_417_rf 516067164160`, Table 2.3D).
- `p1_rch_regfile_direct` = `5030341315964` * `61021149696000000000000000` g/win (Table 2.3D).
- `p1_find_ds0_dfs_regfile_direct` = `5030341315964` * `1406107409616000000000000000000` g/win (Table 2.3D, `pp_find_ds0_dfs` `piv[32]`/`rhs[32]`, 6 runtime-indexed sites, unconditional `F_33` leaf cap).
- `p1_pack_lane_direct` = `5030341315964` * `4569402703872000000000000000` g/win (Table 2.3C, `g_c_*[384]` `ab=6`, `g_c_KEY[384]` `ab=7`, `g_c_B01/D13_ID[384]` `ab=4`).
- `p2_pack_lane_direct` = `84087149717413889075117555712` * `422017622724` g/macro (Table 2.3C, `g_p2_*[6]` `ab=1`, NO `g_p2_dw7s`, NO `g_c_C7B` read).
- `p1_ctrl_wb_frame_direct` = `5030341315964` * `5570232655316446887571870980144` = `3*322130049665229392793893339152 + 3*1438158320155400525598062282752 + 289367545854557132396004114432` g/win.
- `p1_bool_turboshake128` = `5030341315964` * `90223656145322087533273677824` = `1209043419614629174706176 * 74624` g/win.
- `p1_bool_eval_outer` = `5030341315964` * `189524509666805030347861917696` = `10880332376531662572355584 * 17419` g/win.
- `p1_bool_v6_b20_rh` = `5030341315964` * `1571090548162219189503560515584` = `2914824764679441910025158656 * 539` g/win.
- `p1_bool_v6_quad` = `5030341315964` * `721583507269799059381655961600` = `9621113430263987458422079488 * 75` g/win.
- `p1_bool_v6_pair17` = `5030341315964` * `2335635700089889255900198207488` = `18247153906952259811720298496 * 128` g/win (`b4` `bool_w1_gm12 = 11 g`).
- `p1_bool_v6_pair18` = `5030341315964` * `3590347363190898464691496943616` = `27407231780083194386957991936 * 131` g/win.
- `p1_bool_v6_ex1` = `5030341315964` * `1757195757904719187221436956672` = `27891996157217764876530745344 * 63` g/win.
- `p1_bool_w1_adv` = `5030341315964` * `4935384887348095334960641081344` = `(46139150064170024688251043840)*54 + (37028345210347181845380071424)*66` g/win.
- `p1_bool_v6_inc_hi` = `5030341315964` * `385716151188022998534348341248` g/win (`bool_inc28=53, bool_inc36=69`).
- `p1_bool_v6_eq17_leaf` = `5030341315964` * `508492200333135681571132538880` = `102518588776841871284502528 * 4960` g/win.
- `p1_bool_f13_pair` = `5030341315964` * `101039765383182374289641832448` = `944296872740022189622820864 * 107` g/win.
- `p1_bool_f13_ex1` = `5030341315964` * `65672396633350187260219228160` = `1262930704487503601158062080 * 52` g/win.
- `p2_ctrl_wb_frame_direct` = `84087149717413889075117555712` * `705702359714634` = exact source-cap `C95-p2a/p2b` sum `3*34730570957712 + 3*141665644089046 + 176513714574360 = 705702359714634` g/macro (`S0..S6` caps `L546..L558` + `382` last-draw overshoot, `v42_rb_p2` `6*F67_CAP+6*W16_CAP = 8,400,001,536` calls at `L2386`/`L2432`, Section 2.6).
- `p2_bool_turboshake128` = `84087149717413889075117555712` * `74624` g/macro.
- `p2_bool_a3_sweep` = `84087149717413889075117555712` * `1325052642738129` (the 6-stage `7ee0` sum at the worst-case enforced multiplicities `CAP_Sk + 383` of Table 2.5 (source caps `L551..L556`), finish terms at next-cap + 383: `124382252892160` [Mode B `7240 g`] + `792673034128771` [`bool_f6_7ee0_w5_s0..s5` `95/21/65/21/43/99 g` = `130.15625 g/core`] + `195963410228270` [inline `S6 <= 1906 g` @ `1/64` = `29.78125 g/core`: two `ds0_add` (two `s0` each), the `(0u-_d14)` negate, `eq` x2] + `192964290674688` [`6x bool_popcnt383_dadda` `1872 g`] + `19069654814240` [`6x bool_add_u9_cmp_s1..s6 <= 1110 g`/draw x `17179869184` + `20,000 g` fixed per macro] = `1325052642738129` g/macro; Table 2.5 & Section 2.6; the enforced caps `R42_CAP_S1..S6_MACRO` sit at mean + 10 sigma, Table 4.2).
- `top_level_dispatcher` = `4788` g; `top_turboshake_init_int64_or` = `256` g (combined `top_level_dispatcher` = `5044` g).
- `confirm_full_r42` post-compression verification & final output (`L558`, `L2418..L2426`; pure `caps-v7`, zero pointer-dereference allowance): **(a) Per-confirmation (`3 * R42_G_MACRO = 252261449152241667225352667136` max, incl. failed confirmations):** `found_output_confirm_loops = 2144726840692358654749948375990272` (`8,502` g/confirm: `diff 3,728 + neq_m 4,612 + guard 162`), `found_output_src_r32_ab3 = 4036183186435866675605642674176 * read(32,3) = 2712315101284902406006991877046272`, and the `60 * R42_G_MACRO` `neq_m` reads in `found_output_src_r32_ab4`; **(b) One-time final output (success returns immediately):** `found_output_update = 4668963` (`256 * 17,789 + 192 * 32 + 108,800 + 35`), the `64` serialization reads in `found_output_src_r32_ab4` (total `ab4 = 5045228983044833344507053342784 * read(32,4) = 7265129735584560016090156813608960`), `found_output_r256 = 512 * read(256,59) = 226673591177742969864192`, and `found_output_w256 = 512 * write(256,59) = 227263886988101675908096`. Combined total = `12122171678015758555012941717086755` g.

### Table 2.3B: Phase-0 Dedicated Fixed-Bank Memory Rows & `P0_4.16/4.17` Additions (all contiguous `u32`/`u16` arrays lowered to aligned 256-bit words via `p0_pack_lane_direct`, priced at L88; charged `ab` >= aligned word-index bits)
|Row|Width|Address Bits|Op|Worst-Case Count|Region & Index Bound|
|---|---:|---:|---|---:|---|
|`p0_mem_r_ht_k`|`32`|`15`|`read`|`9421520896`|region g_pp_ht_k[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_w_ht_k`|`32`|`15`|`write`|`293634304`|region g_pp_ht_k[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_r_ht_c`|`16`|`15`|`read`|`1812431744`|region g_pp_ht_c[32768] = 32768 x 16-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_w_ht_c`|`16`|`15`|`write`|`67436672`|region g_pp_ht_c[32768] = 32768 x 16-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_r_ht_ab`|`32`|`15`|`read`|`42380404480`|region g_pp_ht_ab[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
|`p0_mem_w_ht_ab`|`32`|`15`|`write`|`407782848`|region g_pp_ht_ab[32768] = 32768 x 32-bit words (2^15 addresses, index & 32767 < 32768)|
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
|`p0_mem_w32_ab5`|`32`|`5`|`write`|`32`|region g_pp_wf_wit_t8[32] = 32 x 32-bit native words (2^5 addresses, index (fi<<2)|b01 in 0..31; aligned native width, zero subword lowering)|
|`p0_mem_w32_ab6`|`32`|`6`|`write`|`64`|region g_pp_w14_t[64] = 64 x 32-bit native words (2^6 addresses, index (fi<<3)|k in 0..63; aligned native width, zero subword lowering)|
[LEDGER-CITE:p0_pack_lane_direct] p0_pack_lane_direct = 43522980448096 g (one-time Phase-0 packed-to-aligned-256-bit lowering for ALL 24 `p0_mem_*` contiguous `u32`/`u16` arrays in Table 2.3B: each `u32[N]` maps element `idx` to aligned 256-bit word `widx=idx>>3` (`ab-3` <= charged `ab`) and lane `idx&7` (read: `7 MUX2 x 32b x 3g = 672 g`; write RMW: `3-NOT+12-AND2` lane decoder `15 g` + `256b x 3g` mask/merge `768 g` = `783 g`); each `u16[N]` maps `widx=idx>>4` (`ab-4` <= charged `ab`) and lane `idx&15` (read: `15 MUX2 x 16b x 3g = 720 g`; write RMW: `4-NOT+28-AND2` decoder `32 g` + `256b x 3g` mask/merge `768 g` = `800 g`); note every Phase-0 `p0_mem_*` row's charged `ab` is `>=` the aligned 256-bit word index bits (`u32`: `widx` needs `ab-3`, `u16`: `ab-4`, so existing `store/load(w,ab)` caps strictly dominate aligned-256b RMW word access plus `p0_pack_lane_direct`); total = `55024247089*672 + 701418816*783 + 8254896128*720 + 67437824*800 = 43522980448096` g, covering `g_pp_ht_k/c/ab[32768]`, `x3_k/v[512]`, `y3_k/v[256]`, `x3[256]`, `y3[128]`, `img[8]`, `d13/w18/imj0/imj1[4]`, `wf_wit_t8[32]`, `w14_t[64]`!).
### Table 2.3C: Packed `g_c_*[384]` (`ab=6`), `g_c_KEY[384]` (`ab=7`), `g_c_B01/D13_ID[384]` (`ab=4`), `g_p2_*[6]` (`ab=1`) Mapping
[LEDGER-CITE:p1_pack_lane_direct] p1_pack_lane_direct = 4569402703872000000000000000 g/win (NO g_p2_dw7s; g_c_C7B write still billed honestly in P1).
[LEDGER-CITE:p2_pack_lane_direct] p2_pack_lane_direct = 422017622724 g/macro (g_p2_*[6] ab=1, NO g_p2_dw7s, NO g_c_C7B read).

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
|`piv[32] read @pp_find_ds0_dfs` (`L1242` 2 sites x <=992 + `L1244` 2 sites x 32)|`405430272000000000000000000`|`31 MUX2 x 32 b x 3 g`|`2976`|`1206560489472000000000000000000`|
|`piv[32] write: per-register load/hold @pp_find_ds0_dfs` (`L1239` <=31 + `L1242` <=31)|`12273768000000000000000000`|`32 reg x 32 b x 3 g`|`3072`|`37705015296000000000000000000`|
|`piv[32] write: 5-bit index decoder @pp_find_ds0_dfs` (`L1239` <=31 + `L1242` <=31)|`12273768000000000000000000`|`5 NOT + (4+8+16+32) AND2`|`65`|`797794920000000000000000000`|
|`rhs[32] read @pp_find_ds0_dfs` (`L1242` <=992 + `L1245` 32)|`202715136000000000000000000`|`31 MUX2 x 8 b x 3 g`|`744`|`150820061184000000000000000000`|
|`rhs[32] write: per-register load/hold @pp_find_ds0_dfs` (`L1239` <=31 + `L1242` <=31)|`12273768000000000000000000`|`32 reg x 8 b x 3 g`|`768`|`9426253824000000000000000000`|
|`rhs[32] write: 5-bit index decoder @pp_find_ds0_dfs` (`L1239` <=31 + `L1242` <=31)|`12273768000000000000000000`|`5 NOT + (4+8+16+32) AND2`|`65`|`797794920000000000000000000`|
[LEDGER-CITE:p1_find_ds0_dfs_regfile_direct] p1_find_ds0_dfs_regfile_direct = 1406107409616000000000000000000 g/win (`piv/rhs[32]` in `pp_find_ds0_dfs`, unconditional global worst-case `use_T=1u max = 10,998` leaves/call x `P1_CAP_F7 = 18,000,000,000,000,000,000` calls/win = `197964000000000000000000` leaves/win; 6 runtime-indexed `piv/rhs[32]` sites at L1239/L1242/L1244-L1245 multiply exactly: `405430272000000000000000000 * 2976 + 12273768000000000000000000 * (3072 + 65) + 202715136000000000000000000 * 744 + 12273768000000000000000000 * (768 + 65) = 1406107409616000000000000000000` g/win, times `P1_G_WIN = 5030341315964` = `7073200197274480627909824000000000000000000` g total).
|Access (`run_window_r42/hit[6]`, per macro, unconditional `6` x `17,179,869,184` draws)|Count / Macro|Gate expression|Gates per access|Gates / Macro|
|---|---:|---|---:|---:|
|`hit[6] read @run_window_r42` (retained conservative allowance for <=6 constant-index reads/draw; no runtime-indexed `hit[kw]` site)|`103079215104`|`5 MUX2 x 64 b x 3 g`|`960`|`98956046499840`|
|`hit[6] write: per-register load/hold @run_window_r42` (6 constant writes/draw)|`103079215104`|`6 reg x 64 b x 3 g`|`1152`|`118747255799808`|
|`hit[6] write: 3-bit index decoder @run_window_r42` (6 constant writes/draw)|`103079215104`|`3 NOT + (4+8) AND2`|`15`|`1546188226560`|
[LEDGER-CITE:p2_run_window_regfile_direct] p2_run_window_regfile_direct = 219249490526208 g/macro (`run_window_r42/hit[6]` read + write load/hold + 3-bit decoder, 6 regs x 64 b x unconditional 6 accesses/draw x `17,179,869,184` draws/macro = `103079215104` accesses/macro: `98956046499840 + 118747255799808 + 1546188226560 = 219249490526208` g/macro, times `R42_G_MACRO = 84087149717413889075117555712` = `18436064735343970177137023522342045636100096` g total; closes PM `M-93695e7b` class 103).

### Table 2.5: Reconciled 6-Stage `7ee0` `F_6` (C4 full-path rows; C7 outer-branch carry subtraction in appendix) (`bool_f6_7ee0_w5_s0..s5`), Inline `S6`, `6x Dadda383` (`1,872 g`), and `bool_add_u9_cmp_s1..s6`
|Component|Exact 2-in g/eval|Rate / Draw|`mult` / Macro|Gates / Macro|
|---|---:|---:|---:|---:|
|Mode B (`run_window_r42`, `r=16..41`)|`7240`|`1/draw`|`17179869184`|`124382252892160`|
|`bool_f6_7ee0_w5_s0` (`nw(0..3)+w(4)`)|`85 pending + 10 accepted` (`<=98`)|`383 x 1`|`6579889897472`|`592190219032800`|
|`bool_f6_7ee0_w5_s1` (`w(5)`)|`11 pending + 10 accepted` (`<=22`)|`CAP_S1 + 383`|`3289957774768`|`52639371343338`|
|`bool_f6_7ee0_w5_s2` (`nw(6..7)+w(8)`)|`55 pending + 10 accepted` (`<=67`)|`CAP_S2 + 383`|`1644983582089`|`98699044224255`|
|`bool_f6_7ee0_w5_s3` (`w(9)`)|`11 pending + 10 accepted` (`<=22`)|`CAP_S3 + 383`|`822494720936`|`13159935211956`|
|`bool_f6_7ee0_w5_s4` (`nw(10)+w(11)`)|`33 pending + 10 accepted` (`<=44`)|`CAP_S4 + 383`|`411249328166`|`15627488057638`|
|`bool_f6_7ee0_w5_s5` (`nw(12..15)+w(16)`)|`99` (`<=101`)|`CAP_S5 + 383`|`205626022816`|`20356976258784`|
|Inline `S6` (`_STG`, `ds0_add` x2 [two `s0` each] + `(0u-_d14)` negate + eq x2)|`<=1906`|`CAP_S6 + 383`|`102813961295`|`195963410228270`|
|`bool_popcnt383_dadda` (`374 FA + 1 HA`)|`1872`|`6/draw`|`103079215104`|`192964290674688`|
|`6x bool_add_u9_cmp_s1..s6` (`W=42..37`)|`<=1110` (constant caps) `+ 20,000 g` fixed per macro|`1/draw`|`17179869184`|`19069654814240` (`= 1110 x 17179869184 + 20,000`)|
|**Conservative executed upper sum**|**`77128.22 g/draw`**|—|—|**`1325052642738129`**|
|**Ledger `p2_bool_a3_sweep` (slack `0`)**|**`77128.22 g/draw`**|—|—|**`1325052642738129`**|


### Section 2.6: Complete Counted Circuits for All Direct Gate Components and Final Output Coverage (`v3o`)
All gate counts below use the canonical 2-input Boolean basis (free inversion/`NOT`, free wire shifts/constant bit-extracts, `u32` add/sub cap `154 g`, `u64` add/sub cap `314 g`, `u32` eq `63 g`, `u32` ucompare `125 g`, `u64` ucompare `253 g`, `bool_S0_64 = bool_S1_64 = 64 g`, `bool_s0_61 = 61 g`, `bool_s1_54 = 54 g`, `CH <= 96 g`, `MAJ <= 128 g`, `MUX2(w) = 3w g`, `addressed_memory_caps` resolved by `gate_ledger_engine.py`). Each `[LEDGER-CITE:<id>]` line proves `derived <= ledger` against the verbatim `bank16_inplace.c` lines cited beside it.

1. **`offline_preprocessing_path_const_gen`** — `p0_design_cal_census_r42` (`L2729..L2758`) + `preprocess_derive_attack_params` (`L1408`):
   - [LEDGER-CITE:offline_preprocessing_path_const_gen] Derived upper bound `<= 11,727,999,797,114,300,240 g <= 11,752,766,748,158,309,446 g` (slack `+24,766,951,044,009,206 g`; zero blanket allowances, every helper/loop/recursion expanded explicitly below; global `g_pp_*` memory billed separately in Table 2.3B, `t_vals/t_n0/t_n1/t_d5[16]` and `pp_dfs_ds0` regfiles billed separately in Table 2.3D, and stack-local `piv[32]`/`rhs[32]` register-file mux+decode **also** included conservatively inside `LEAF_CAP = 21,500,000 g` below):
     - **Loop 2 (`L2742..L2750`, dominating loop; two deterministic arms):** `2 x 288 x 131,072 x 1,048,576 x 25 = 1,979,120,929,996,800` inner `rn` iterations. Per `rn` iter: `wl, wr` each `s1(54) + s0(61) + 3*154 = 577 g`; `t1L, t1R` each `S1(64) + CH(96) + 3*154 = 622 g`; `t2L, t2R` each `S0(64) + MAJ(128) + 154 = 346 g`; `eL, aL, eR, aR` each `154 g` -> `ALU = 2*577 + 2*(622 + 346 + 308) = 3,706 g`. Loop ctrl `rn++(154) + (rn<25)(125) + mux(3) = 282 g`. Conservative writeback `19` 32-bit vars (`wl, wr, aL..hL, aR..hR, rn`) x `96 g = 1,824 g` (only 7 are non-shift mutations = `672 g`). Total: `5,812 g/iter x 1,979,120,929,996,800 = 11,502,650,845,141,401,600 g`.
     - **Loop 2 outer `h0` (both arms; `arm` setup and loop control <= 1,000,000 gates additionally) (`79,164,837,199,872` iters):** `xorshift32(96) + init/add/xor + (aL==aR)&(eL==eR)(127) + acc++(154) + h0++(154) + cmp(125) + wb <= 2,700 g/outer` -> `<= 213,745,060,439,654,400 g`.
     - **Loop 1 (`32 x 33,024 = 1,056,768`, `s0..s5 <= 366 g + ctrl/wb <= 1,000 g`), Loop 3 (`2,097,153 x 1,024 = 2,147,484,672`, `<= 1,000 g`), Loop 4 (`512 x 65,536 = 33,554,432`, `<= 1,000 g`), Loop 5 (`4,096`, `<= 500 g`):** combined `<= 3,000,000,000,000 g`.
     - **Complete `preprocess_derive_attack_params` (`L1408..L1533`) + Helper Call-Closure (`L1328..L1433`, 23 functions, zero uncounted calls):**
       - Non-recursive helpers (canonical caps, `ds0_add = 430 g` = `s0 + s0 + add + sub = 61+61+154+154` and `ds1_add = 416 g` = `54+54+154+154` (source `L807..L810`; the loop lines below carried `308`/`294` per call, one `s0`/`s1` short: each helper call is raised by `<= 122 g`, and since every loop charged each helper call at `>= 294 g`, the uplift over the helper-calling loops Loop B1, Loop B2, Loop B4, Loop C2, Loop D1, Loop D2, Loop E, Loop F2, Loop F3, Loop F4, Loop F5 (charged sum `10,158,046,680,108,800 g`) is `<= 122/294 x 10,158,046,680,108,800 = 4,215,243,860,453,312 g`, inside the stated slack `24,766,951,044,009,206 g`; the row cap `11,752,766,748,158,309,446 g` is unchanged), `u32` add/sub `154 g`, eq `63 g`, ucmp `125 g`, logic `32 g`, wb `96 g`, ctrl `3 g`): `pp_xs32 <= 384 g`, `pp_popcnt32 <= 1,500 g`, `pp_naf_wt32 <= 60,000 g` (`32` iters), `pp_signed_from_mask <= 28,000 g` (`32` iters), `pp_s0inv_ch <= 22,000 g` (`31` iters), `pp_hash <= 1,000 g`, `pp_umul32 <= 26,000 g` (`32` iters), `pp_x3_get <= 25,000 g` (`hash` + `32` probes), `pp_y3_get <= 25,000 g` (`hash` + `32` probes).
       - `pp_enum_dg` (`L1365..L1371`, recursive): early-returns whenever `ndx >= 2048u`; each `b==32` leaf increments `ndx` by `1` (`<= 2,048` leaves, each calling `pp_s0inv_ch <= 22,000 g`), so total calls `<= 2,048*33 + 2,048*32 = 133,120` (`<= 1,500 g`/node) -> `<= 244,736,000 g` (capped `250,000,000 g/call`).
       - `pp_f14_exact_sat` (`L1372..L1385`) & `pp_find_w14_wit` (`L1406..L1407`): stack-local `piv[32]` (`r=2,976 g, w=3,137 g`) + `rhs[32]` (`r=744 g, w=833 g`); per `while(row)` iter (`<= 32`): `<= 32*348 + 8,346 <= 21,000 g`; `31` outer `b`-iters -> `<= 21,500,000 g` (`LEAF_CAP`); `pp_find_w14_wit` trailing `b=0..31` recovery adds `<= 250,000 g` -> `<= 22,000,000 g` (`W14_ITER_CAP`). Note `t_n0[z]..t_n1[z]` partition `g_pp_ht_ab[0..ndg-1]` disjointly (`ndg < 2,048`), so the inner sum over `z = 0..nt-1` in Loop C5 executes `<= 2,048` total `i`-iterations per slot `sl < 32,768`.
       - `pp_dfs_ds0` (`L1386..L1402`, recursive) — **unconditional `2x2` transfer-matrix proof over ALL `2^32` inputs:** starting from `(b=0, c=0)` (`[1, 0]`), bit `ti = (val >> b) & 1` for `b=0..30` applies `M_0 = [[1,0],[1,1]]` (if `ti==0`) or `M_1 = [[1,1],[0,1]]` (if `ti==1`); `b=31` takes exactly `1` call to `b=32` (no branch). Max leaf count over ALL `2^32` `u32` values (attained by alternating `0,1,0,1,...`) is `F_33 = 3,524,578` leaves (`LEAF_CAP = 21,500,000 g` incl. `pp_s0inv_ch`, `piv/rhs`, GF(2) elim), and max internal node count is `sum_{k=2..33} F_k = F_35 - 2 = 9,227,463` nodes (`NODE_CAP = 1,500 g`).
       - Per-loop totals (`preprocess_derive_attack_params`, `L1404..L1529`):
         - Prologue (s0/s1/S0/S1/shifts/consts, L1405-1409): `1 x 10,000 = 10,000 g`
         - Loop A1: m=0..7 g_pp_img (pp_signed_from_mask, L1410): `8 x 28,000 = 224,000 g`
         - Loop A2: i=0..511 x3 zero + i=0..255 y3 zero (L1411-1412): `768 x 500 = 384,000 g`
         - Loop A3: j=0..255 x3 build (32-probe, L1413): `256 x 61,000 = 15,616,000 g`
         - Loop A4: k=0..127 y3 build (32-probe, L1414): `128 x 61,000 = 7,808,000 g`
         - Loop B1: d2 m=0..7 x (4096+naf+32768+4194304, L1416-1423): `8 x 230,709,336,000 = 1,845,674,688,000 g`
         - Loop B2: ht_c zero + 16,777,216 s15 pass (L1425-1427): `1 x 922,763,264,000 = 922,763,264,000 g`
         - Loop B3: gmax 32,768 (L1428): `32,768 x 600 = 19,660,800 g`
         - Loop B4: j=0..255 best_d3 (128+32768+1,048,576, L1430-1436): `256 x 44,066,484,700 = 11,281,020,083,200 g`
         - Loop B5: y3_pk k=0..31 (L1438-1443): `32 x 2,000 = 64,000 g`
         - Loop C1: pp_d3c (32+4096*12+256*256, L1445-1452): `1 x 139,312,000 = 139,312,000 g`
         - Loop C2: ht zero + 16,777,216 s14 pass (L1454-1456): `1 x 704,675,840,000 = 704,675,840,000 g`
         - Loop C3: ht_ab[4096..] col init (32+32*32, L1457-1458): `1 x 1,040,000 = 1,040,000 g`
         - Loop C4: t_vals 8*8*16 + <=16 pp_enum_dg (L1459-1463): `1 x 4,001,536,000 = 4,001,536,000 g`
         - Loop C5: sl<32768 x disjoint ndg<2048 pp_f14_exact_sat (L1464-1469): `32,768 x 44,032,002,000 = 1,442,840,641,536,000 g`
         - Loop D1: got_t0 <=32 cd3 x 4 bi pp_count_ds0 (L1471-1476): `128 x 75,792,268,199,500 = 9,701,410,329,536,000 g`
         - Loop D2: got_t0 <=32 cd3 x 4 w14 pp_find_w14_wit (L1477-1478): `128 x 45,306,000,000 = 5,799,168,000,000 g`
         - Loop E: !got_t0 31*8*(8192+524288*128+128*8388608, L1480-1501): `248 x 1,665,679,104,000 = 413,088,417,792,000 g`
         - Loop F1: w7 2*4096 + w_ref 4096 (L1503-1504): `1 x 19,660,800 = 19,660,800 g`
         - Loop F2: w_m1 65536*(1500+262144*1200) + 32b (L1506-1516): `1 x 20,615,941,404,800 = 20,615,941,404,800 g`
         - Loop F3: d7 128*262144 + w_m2 524288 (L1517-1520): `1 x 41,051,750,400 = 41,051,750,400 g`
         - Loop F4: w15_0 8*4*4,194,304 (L1521): `32 x 5,033,164,800 = 161,061,273,600 g`
         - Loop F5: w18 4*262,144 + col init + 8*6 pp_find_w14_wit (L1522): `1 x 2,176,576,476,800 = 2,176,576,476,800 g`
       - **`preprocess_derive_attack_params` exact upper sum:** **`11,600,891,526,960,400 g`** (`p0_design_cal_census_r42` + Loops 1,3,4,5 + `preprocess_derive_attack_params` = **`11,727,999,797,114,300,240 g <= 11,752,766,748,158,309,446 g`**, slack `+24,766,951,044,009,206 g`). Explicit preprocessing-local 32-word (ab=5) register-file rows (31 MUX2 x 32b x 3g = 2,976 g/read; 32 reg x 32b x 3g = 3,072 g load/hold + 5 NOT + (4+8+16+32) AND2 = 65 g dec -> 3,137 g/write; called once by preprocess_derive_attack_params): `p0_pp_d3c_regfile_direct` (`pp_d3c[32]`, L1448, write L1457, read L1476; n_s0 < 256u, pp_nd3c < 32u): <= 256 writes x 3,137 g + <= 32 reads x 2,976 g = 898304 g; `p0_tm_regfile_direct` (`tm[32]`, L1449, writes L1450 [bi=0..31, nt_s<29u -> <= 30 writes <= 32], reads L1452 [mm < (1u<<nt_s) && nt_s <= 12u -> <= 4,096 x 12 x 2 ternary arms = 98,304 reads]): <= 32 writes x 3,137 g + <= 98,304 reads x 2,976 g = 292653088 g. All other runtime-indexed '[' arrays in Appendix A (L424..L2762) are either billed in Table 2.3B (`g_pp_*`), Table 2.3C/2.3D (`g_c_*`, `g_ext_*`, `g_s3_*`, `g_r12_buf`, `g_r13_buf`, `piv`, `rhs`, `t_vals/t_n0/t_n1/t_d5`, `dp`, `val`, `stk_*`), `p2_mem_w64_ab3` (`g_p2_*`), `p2_run_window_regfile_direct` (`hit`), `p2_confirm_ml_mr_regfile_direct` (`mr.w`/`ml.w`), or are pointer aliases/comments (`out_w` -> `g_r12_buf`/`g_r13_buf`; `d14[fi]` in comment L2185).

2. **`p1_rch_regfile_direct`** — `find_rch_exact` (`L1144..L1184`), five stack-local 33-entry arrays (`dp, val, stk_s, stk_w, stk_a[33]`):
   - [LEDGER-CITE:p1_rch_regfile_direct] Derived `17,843,715,072,000,000,000,000,000 g/win <= 61,021,149,696,000,000,000,000,000 g/win` (`3.420x` conservative slack):
     - Primitive access costs (`33` entries, 6-bit index decoder `6 NOT + (4+8+16+32) AND2 = 66 g` conservative): `u8[33]` read = `32*8*3 = 768 g`, write = `33*8*3 + 66 = 858 g`; `u32[33]` read = `32*32*3 = 3,072 g`, write = `33*32*3 + 66 = 3,234 g`. Const-0 initializers (`dp[0]=1`, `stk_*[0]=0`) = `0 g`.
     - **DP phase (`D7a = 1,536,000,000,000,000,000` calls/win):** fwd `i=0..31`: `32 r(dp) + 32 w(dp)`; bridge `val[32]=dp[32]`: `1 r(dp) + 1 w(val)`; bwd `i=31..0`: `32 r(dp) + 32 r(val) + 32 w(val)`; check `val[0]==0`: `1 r(val)`. Per call: `98 * 768 + 65 * 858 = 75,264 + 55,770 = 131,034 g/call` -> `201,268,224,000,000,000,000,000 g/win`.
     - **DFS step (`D7b = 1,577,472,000,000,000,000,000` steps/win):** max branch reads `stk_w[sp], stk_s[sp], stk_a[sp], val[sp+1]` (`3*768 + 3,072 = 5,376 g`) and writes `stk_w[sp], stk_s[sp+1], stk_w[sp+1], stk_a[sp+1]` (`3*858 + 3,234 = 5,808 g`); `sp==32` leaf reads only `stk_a[32]` (`3,072 g <= 11,184 g`). Per step: `11,184 g` -> `17,642,446,848,000,000,000,000,000 g/win`. Sum = `17,843,715,072,000,000,000,000,000 g/win`.

3. **`p1_pack_lane_direct` & `p2_pack_lane_direct`** — Retained conservative lane-select/mask-merge margin (in `v3o`, all `g_c_*[384]`, `g_c_KEY[384]`, `g_c_B01/D13_ID[384]`, and `g_p2_*[6]` rows are also priced at native element widths `32/64/8` with zero subword lowering; these rows are strictly additive conservative margin, `M_max=383, BANK=384`):
   - [LEDGER-CITE:p1_pack_lane_direct] The quarter-normalized Table 3.3 expression at L231 is `1,142,350,675,968,000,000,000,000,000 g/win`; four times this expression is `4,569,402,703,872,000,000,000,000,000 g/win`. Native Table 3.3 write caps are four times the L231 write coefficients, while the read caps equal the L231 read coefficients, so the fourfold charge covers the complete native selector/merge census with positive margin:
     - `8 x 32-bit` (`g_c_*[384]`, `ab=6`): read MUX8 = `7*32*3 = 672 g`; write = MUX8(`672`) + 3-bit lane-enable dec(`15`) + 8-lane load/hold merge(`2*8*32 = 512`) = `1,199 g`.
     - `4 x 64-bit` (`g_c_KEY[384]`, `ab=7`; `g_p2_*[6]`, `ab=1`): read MUX4 = `3*64*3 = 576 g`; write = `576 + 6 dec + 2*4*64 merge = 1,094 g`.
     - `32 x 8-bit` (`g_c_B01/D13_ID[384]`, `ab=4`): read MUX32 = `31*8*3 = 744 g`; write = `744 + 65 dec + 2*32*8 merge = 1,321 g`.
      - Quarter-normalized P1 expression: `983040000000000000000000*672 + 392822784000000000000000*1199 + 9388032000000000000000*576 + 4767744000000000000000*1094 + 98304000000000000000*1321 = 1,142,350,675,968,000,000,000,000,000 g/win`. Table 3.3 native write counts are four times the three write coefficients shown here; read counts are unchanged. Hence the native census is `2,571,371,544,576,000,000,000,000,000 g/win`, leaving `1,998,031,159,296,000,000,000,000,000 g/win` within the charged fourfold bound.
   - [LEDGER-CITE:p2_pack_lane_direct] Derived `125,718,421,308 g/macro <= 422,017,622,724 g/macro` (`3.357x` slack): Table 3.4 counts `172907936*672 + 12800607*744 + 582*1094 = 125,718,421,308 g/macro`.

4. **Boolean Direct Aggregates, Winner-1 / F13 Helpers, and Control / Frame Direct Counts:**
   - [LEDGER-CITE:p1_bool_turboshake128] `bool_turboshake128_1344` (`L876`) + `11 x bool_keccak_f1600_r1` (`L874`): Round 0 omits 15 zero lanes & folds sparse const XORs (`0 g` free NOT): `theta C(3*64) + D(5*64) + xor-in(8*64) + chi(25 xor + 25 and)*64 = 66*64 = 4,224 g`. Rounds 1..11 (full state): `11 * (C 20 + D 5 + xor-in 25 + chi 50)*64 = 11*6,400 = 70,400 g`. Exact total = **`74,624 g/call`** (both P1 `p1_bool_turboshake128` and P2 `p2_bool_turboshake128`; 128-bit counter in `turboshake128_block_1344` `L849` billed separately in `p1_int64_*`).
   - [LEDGER-CITE:p1_bool_eval_outer] `bool_eval_outer_r42` (`L1930`): `15*S0_64(64) + 7*S1_64(64) + 4*CH(96) + 41*xor32(32) + 20*and32(32) + 10*or32(32) + 21*add32(154) + 65*sub32(154) + bool_add_b21(21) + 2*bool_add_b25(13) + bool_el15_from_er15(32) + bool_s1_el15_from_er15(32)` = `960 + 448 + 384 + 1312 + 640 + 320 + 3234 + 10010 + 21 + 26 + 32 + 32` = **`17,419 g/outer`** exact (`diff = 0`).
   - **Winner-1 & F13 helper circuits** (`L919`, `L1534`, `L1543..L1595`, `L1591`, `L913..L917`, `L1629..L1709`, `L1524`):
     - `p1_bool_v6_inc_hi`: `bool_inc28` = `26 HA + 1 NOT = 53 g`, `bool_inc36` = `34 HA + 1 NOT = 69 g` (`2W-3` exact). Exact sum `641407562017599167330779136*53 + (3075943337611334996396605440 + 2021470436317509100209438720)*69 = 385,716,151,188,022,998,534,348,341,248 g/win` (`diff = 0`).
     - `p1_bool_v6_eq17_leaf`: `eq17_leaf_v13` (`L1568`) = `7 * bool_mux8_u32(7*32*3 = 672 g)` (`L847`) + `2*bool_S0_64(64) + 2*bool_S1_64(64)` = `4,704 + 256` = **`4,960 g/call`** exact (`diff = 0`; remaining `5` adds, `29` subs, `2 MAJ`, `2 CH`, `10` ANDs, `2` XORs billed in Table 3.3 `p1_int32_*`).
     - `p1_bool_v6_b20_rh`: `dfs_L_b20` (`L1720`) = `bool_mux8_hi12_1b(252 g)` (`L832..L846`: 12 independent one-bit `bool_mux8_1b` selections, each a seven-cell `bool_mux2_1b` tree at 3 g per MUX2 = 21 g) + `bool_add_b21(21 g)` (`L1538`) + `2*bool_add_b25(13 g)` (`L1540`) + `_W1_EX_BASE(47 g)` + `g_p1_rh_*` writebacks (`193 g`) <= **`539 g/call`**.
     - `p1_bool_v6_quad/pair17/pair18/ex1`: `_W1_EX_BASE_RHB` = `47` 2-input gates (`35 XOR + 12 AND`, free `^1u` NOT); `bool_w1_gm12` (`L1625`) = `11` 2-input gates (`7 XOR + 4 AND`). `ex1` (`47 + 16 ctrl/lfsr4 = 63 g`), `quad` (`47 + 10 diff + 18 mux/ctrl = 75 g`), `pair17` (`L1743`, base + `u15=1` delta + `11 gm12` = `128 g`), `pair18` (`L1734`, base + `10 diff` + `u16=1` delta = `131 g`).
     - `p1_bool_w1_adv`: after CSE with `_W1_EX_BASE_RHB` (`_x0.._x3`, `_bok00`), `bool_w1_adv_00_r = 32 g`, `bool_w1_adv_ex1 = 44 g` (<= `54 g`, raw un-CSE `51/55/67 g`), and `bool_w1_adv_01_r / 11_r = 56 g` (<= `66 g`, raw un-CSE `79 g`). Multipliers match `c_ex1 + c_p17 = 46,139,150,064,170,024,688,251,043,840` (`diff=0`) and `c_quad + c_p18 = 37,028,345,210,347,181,845,380,071,424` (`diff=0`).
     - `p1_bool_f13_pair / p1_bool_f13_ex1`: `bool_f13_step_k` (`L955`) = `47` 2-input gates (`22 XOR + 14 AND + 11 OR`, free `^1u` NOT); pair (`dfs_f13_b18` `L1524`) `<= 2*47 + 13 = 107 g`, ex1 `<= 47 + 5 = 52 g`.
   - [LEDGER-CITE:p1_ctrl_wb_frame_direct] Complete 2-input Boolean cell circuits in published `caps-v7` `integer_caps_by_width` primitives ONLY (`int1_and = 1 g`, `int1_or = 1 g`, `int1_xor = 1 g`, free `NOT`): (1) **`dc` (1-hot CFG decision cell, `3 g/decision`)**: `p_t = int1_and(p_in, b)` (`1 g`), `p_f = int1_and(p_in, ~b)` (`1 g`, free `NOT` on `b`), `p_merge = int1_or(p_t_out, p_f_out)` (`1 g`) -> `1 + 1 + 1 = 3 g`; (2) **`wb` (1-bit scalar write-enable mux, `3 g/bit`)**: `d = int1_xor(new, old)` (`1 g`), `m = int1_and(en, d)` (`1 g`), `out = int1_xor(old, m)` (`1 g`) implementing `old ^ (en & (new ^ old))` -> `1 + 1 + 1 = 3 g/bit`; (3) **`frame` (multi-site call-frame mux, `g/call = 3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`, conservative over `(K_f - 1)*W_r`)**: `(K_f - 1)` cascaded `W_a`-bit 2:1 argument muxes (`3 g/bit` each = `old^(sel&(new^old))` via `int1_xor+int1_and+int1_xor`), `K_f` full `W_r`-bit return write-enable muxes (`3 g/bit` each), and `K_f` 1-bit return-site guard cells (`1` `dc` cell = `3 g` each). **P1 (`C95-p1a/p1b`, `L309..L346`):** `dc_tot = sum(mult*dc) = 322130049665229392793893339152` decisions (`3*dc_tot = 966390148995688178381680017456` g/win), `wb_tot = sum(mult*wb) = 1438158320155400525598062282752` bits (`3*wb_tot = 4314474960466201576794186848256` g/win), `fr_tot = sum(calls*g_call) = 289367545854557132396004114432` g/win (`14/16` frame rows match `3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` exactly; `bitwave_lsb_exists_full/extract_lsbeq_fiber` `3372 >= 1926` and `find_rch_exact` `3030 >= 1446` are conservatively over-charged); exact sum = `5570232655316446887571870980144` g/win (`diff = 0`). **P2 (`C95-p2a/p2b`, `L376..L402`):** `dc_tot = sum(mult*dc) = 34730570957712` decisions (`3*dc_tot = 104191712873136` g/macro), `wb_tot = sum(mult*wb) = 141665644089046` bits (`3*wb_tot = 424996932267138` g/macro), `fr_tot = sum(calls*g_call) = 176513714574360` g/macro (`9/9` frame rows match `3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` exactly; `S0..S6` multiplicities derived directly from `L546..L558` incl. `+382` batch overshoot; `v42_rb_p2` = `6*R42_CAP_F67_MACRO+6*R42_CAP_W16_MACRO = 8,400,001,536` calls at `L2386`/`L2432`); exact sum = `705702359714634` g/macro (slack `0` g/macro).

5. **`p2_bool_a3_sweep`** — The active `_STG` hot path (`L2693`) calls `f6p_s0..s4` (`L2346..L2368`) and `f6p_finish` (`L2339`), then `bool_f6_7ee0_w5_s5_ssa`; the supporting Dadda popcount is at `L2048`, `bool_add_u9_cmp_s1..s6` at `L2147..L2157`, and Mode B is in `run_window_r42` (`L2578`). The stated pending-stage and S6 gate counts apply to this active path.
   - [LEDGER-CITE:p2_bool_a3_sweep] With the source-exact 51-gate constant adder at S6, the six-stage sum at the worst-case enforced multiplicities `CAP_Sk + 383` (Table 2.5; finish terms at next-stage cap + 383) is `1,325,052,642,738,129 g/macro` (S6 at 1,906 g); the ledger charges exactly that amount. The component terms are shown in Table 2.5 and below:
     - `f6w_bit_nw`: `b=0: 11 g` (`2+1+2+5+1`), `b=1: 19 g` (`5+1+2+5+6`), `b>=2: 22 g` (`5+1+2+5+9`); `f6w_bit_w`: `23 g` (`5+1+2+5+5+5`). C4 full-path stage totals (free NOT on `w^1`), prior to C8 pending-bit deferral adjustment (Table 2.5 charges 10-gate finish only on accepted next-stage calls): `s0 = 11+19+22+22+21 = 95 g (<=98)`, `s1 = 21 g (<=22)`, `s2 = 22+22+21 = 65 g (<=67)`, `s3 = 21 g (<=22)`, `s4 = 22+21 = 43 g (<=44) (`f6w_bit_w_end0/end1` cost 21 g at terminal b=4,5,8,9,11: if accepted w_b=0 then outgoing carry=OR(s2,k2); if accepted w_b=1 then carry=AND(s2,k2). Five calls save two gates each. P2 invokes the next stage only after acceptance; P0 calls all stages but ANDs their bits, so an already failed prefix cannot affect its accumulator)`, `s5 = 4*22+11 = 99 g (<=101) (the final w16 sum is 2 XOR for sg, 1 AND for mj, 2 gates for nc, and 6 XOR for the accumulated sum; no outgoing carry is consumed)` -> **`130.15625 g/core`**.
     - Inline `S6` (`_STG`, `L2693`, `1/64` rate): `_sg(154) + _mj(32) + _ch(64) + _w6p(3*154) + _w7p(154) + R42_T7_WT1(96) + neg_d14 (0u-_d14)(61) + ds0_add(w6p,0x7ee0)(s0 61 + s0 61 + const-add 51 + sub 154) + ds0_add(w7p,dw7)(s0 61 + s0 61 + add 154 + sub 154) + 2*eq32(63) = 1,906 g/eval`, or `29.78125 g/core` (`ds0_add(w,d) = s0(w+d) - s0(w)` evaluates two `s0`, `L807..L808`). The constant-adder circuit is proved in Table 2.5.
     - `6x bool_popcnt383_dadda` (`L2048`): exact `374 FA * 5 + 1 HA * 2 = 1,872 g` each = `11,232 g/draw` (`192,964,290,674,688 g/macro`).
     - `6x bool_add_u9_cmp_s1..s6` (`L2147..L2157`, accumulator widths `W = 42,41,40,39,38,37`, `sum W = 237`): constant-cap circuit: 9 FA at 5 gates each, (W-9) HA at 2 gates each, and <=2W gates for comparison, summed over W=42..37: <=270+366+474 = `1,110 g/draw` (the direct fixed-bit comparator costs <=W; 2W is a conservative allowance); `1,110 x 17179869184 = 19,069,654,794,240 g` plus a `20,000 g` fixed per-macro allowance (accumulator reset/finalization) = `19,069,654,814,240 g/macro`.
     - `Mode B` (`run_window_r42`, `L2578`, `r=16..41`, `26` rounds): `7,240 g/draw` (`124,382,252,892,160 g/macro`, DAG-verified by `r42-f9fe-kat`).

6. **`top_level_dispatcher`** — `r42_b4_7ee0_v3_attack` (`L2759..L2762`) calls `preprocess_derive_attack_params` (`L1408`), `p0_design_cal_census_r42` (`L2729..L2758`), `turboshake128_init_coins` (`L882`), `phase1_collect_routeB_cores` (`L1958`), and `phase2_online_r42` (`L2718`):
   - [LEDGER-CITE:top_level_dispatcher] Derived `3,469 + 256 = 3,725 g <= 4,788 + 256 = 5,044 g` (slack `+1,319 g`):
     - `turboshake128_init_coins` (`L882`): `4 x int64_or(64) = 256 g` exact (`top_turboshake_init_int64_or`).
     - Dispatcher control/frames: 5 calls (`preprocess_derive_attack_params`, `p0_design_cal_census_r42`, `turboshake128_init_coins`, `phase1_collect_routeB_cores`, `phase2_online_r42`) = `3+99+3+3+3 = 111 g`; 3 `if(!ret)` guards = `9 g`; `g_ncores=0, g_r42_found=0` wemux = `192 g`; `g_ncores>0` = `128 g`; two outer loop controls `2*(127+253+64+314) = 1,516 g` each = `3,032 g`; exit return wemux = `96 g` -> `3,469 g <= 4,788 g`.

7. **`p2_bool_7ee0_f7k12_cap1400m`** — six `check_w7_hit_r42_b0..b5` clones (`L2487..L2577`) called by the ordered six-group path at `L2711`, with one shared `R42_CAP_W7_MACRO=1400000000u` at `L549`:
   - [LEDGER-CITE:p2_bool_7ee0_f7k12_cap1400m] Derived `<= 54,380 g/call <= 54,380 g/call` (`48,384 + 5,996`), total `76,132,000,000,000 g/macro` (`= 1,400,000,000 x 54,380`, zero slack; `K=12`):
     - The changed 7 W7-checker and 9 candidate-confirmation logical reads are charged as 96 independent bank16 `u32[64]` regions at the full W7 cap in the C14 table. The 30 guarded full-confirmation `u32[384]` reads remain charged in `p2_mem_r32_ab9`; unchanged u8, ab3 and ab2 rows remain. The `48,384 g/call` read(256,6) margin is retained.
     - `check_w7_hit_r42` ALU/cap/ctrl/wb: `a3 = add_const(154) + sg_f(154) + maj_f(32) + ch_f(64) + w6p(4*154=616) + w7p(154) + t7_w(96) + neg_d14 (0u-d14_w)(61) + 2*ds0_add(2*430=860; two s0 each) + 2*eq32(126) + (w6p>>5)&1(0) + 7x cv1.w[k]=x42+IV_k adds(7*154=1,078) + cap/ctrl/wb(n_w7/n_f67 inc/cmp/select + flags + 16b cvi/call frame <= 2,601)` = **`<= 5,996 g/call`**, charged in full inside the `54,380 g/call` row (`48,384 + 5,996`).

8. **`found_output_update` (Final Conditional Message-Output Coverage, Pure Published Primitives)** — `confirm_full_r42` (`L2378..L2426`):
   - [LEDGER-CITE:found_output_update] Split explicitly by exact execution multiplicity across `confirm_full_r42` (`L2378`, `L2418..L2426`), totaling `12122171678015758555012941717086755` g combined using ONLY published `caps-v7` `integer_caps_by_width` and `addressed_memory_caps` `read`/`write` primitives (NO `pointer_dereference_caps_by_width`, NO `28,303`-gate allowance). **Failed-confirmation coverage:** Every unsuccessful confirmation that passes `g_macro_n_g1 < R42_CAP_G1_MACRO` (`R42_CAP_G1_MACRO = 3u` at `L558`, enforced at `L2418`) and invokes the pair of `compress42_reg` calls executes the `diff` loop, `neq_m` loop, rejection guard, `16` `hl`/`hr` indexed reads, and `20` `ml`/`mr` indexed reads; all five are charged at the full hard cap `3 * R42_G_MACRO = 252261449152241667225352667136` executions (covering all failed confirmations across all `R42_G_MACRO` macros), whereas serialization (`L2425`), its `64` source reads, the destination RMW (`L2425`), and `g_r42_found=1u` (`L2426`) execute at most once because the `if(diff!=0u||neq_m==0u) return 0u;` guard (`L2424`) exits on failure and success returns immediately. **(a) Per-confirmation part (`3 * R42_G_MACRO = 252261449152241667225352667136` max, `L558`, `L2418..L2424`):** `found_output_confirm_loops = 252261449152241667225352667136 x 8502 = 2144726840692358654749948375990272` g (`diff` loop `8` iters `L2422` `3728` g = init `2x32=64` + `9 x int32_ucompare(125)=1,125` + `9 x cfg_br(3)=27` + `8 x int32_add(154)=1,232` + `8 x [int32_xor(32)+int32_or(32)+wemux32(96)]=1,280`; `neq_m` loop `10` iters `L2423` `4612` g = init `2x32=64` + `11 x int32_ucompare(125)=1,375` + `11 x cfg_br(3)=33` + `10 x int32_add(154)=1,540` + `10 x [int32_xor(32)+int32_or(32)+wemux32(96)]=1,600`; guard `L2424` `162` g = `int32_neq(63)+int32_eq(63)+int1_or(1)+cfg_br(3)+ret_mux(32)`); `found_output_src_r32_ab3 = 16 x 3 x R42_G_MACRO = 4036183186435866675605642674176 x read(width=32, address_bits=3) = 4036183186435866675605642674176 x 672 = 2712315101284902406006991877046272` g (`8 hl.w[i] + 8 hr.w[i]`, `u32[8]`, `L2422`); and the `20 x 3 x R42_G_MACRO = 60 x R42_G_MACRO` `neq_m` reads (`10 ml.w[i] + 10 mr.w[i]`, `u32[16]`, `L2423`) inside `found_output_src_r32_ab4`. **(b) One-time final-output part (at most `1` execution, `L2425..L2426`):** `64` serialization reads (`32 b0.w[i] + 16 ml.w[i] + 16 mr.w[i]`, `u32[16]`, `L2425`) combined into `found_output_src_r32_ab4 = (60 x R42_G_MACRO + 64) = 5045228983044833344507053342784 x read(width=32, address_bits=4) = 5045228983044833344507053342784 x 1440 = 7265129735584560016090156813608960` g; destination `g_r42_out_m0[128]`/`g_r42_out_m1[128]` (the 256 one-time byte stores of `L2425`) charged ONCE, as an unaligned 2-word 256-bit RMW over `2^59` words: `found_output_r256 = 512 x read(256,59) = 226673591177742969864192` g + `found_output_w256 = 512 x write(256,59) = 227263886988101675908096` g (these two rows are the only rows pricing that destination; the byte-level `p2_mem_r8_output_address`/`p2_mem_w8_output` rows of the C7 census were retired in this revision so the partition holds); and `found_output_update = 4668963` g non-memory = per-byte EA/bounds/lane/shift/mask/merge/ctrl `256 x 17,789 = 4553984` g (`ea_add 314 + bounds_cmp 253 + trap_sel 192 + 5->32 dec 128 + 4x5x256x3=15,360 + 4x256x1=1,024 + 2x256x1=512 + 2x3=6`) + conservative `store_u32_be` shifts `192 x int32_or(32) = 6144` g + serialization loop `16` iters `L2425` `108800` g (`init 32 + 17 x int32_ucompare(125)=2,125 + 17 x cfg_br(3)=51 + 16 x int32_add(154)=2,464 + 16 x 2 x int32_add(154)=4,928 + 16 x 4 x [call_br 3 + ret_br 3 + arg32_mux 96 + dst_base_mux 192]=18,816 + 16 x 16 x int64_add(314)=80,384`) + flag/return `L2426` `35` g (`wemux32(32) + cfg_br(3)`). `B_TOTAL = 472988858514957770201667948491695245388077979`, `time_log2 = 132.421756683196`. The success-path `g_r42_found=1u` is a separate single 32-bit store. `found_output_flag_store` charges it once with `addressed_memory_caps.write(width=32,address_bits=18)=25,690,110` gates over the full 1 MiB arena; the existing 35-gate flag/return allowance covers ALU/control only, not this addressed write.

## 3. Exact Phase-1 (`B_WIN_P1 = 42071145784162738238031436397864`) & Phase-2 (`B_MACRO_P2_TOT = 3108163809765877`) Tables
### Table 3.3: Phase-1 Per-Window Categories (`P1_G_WIN = 5030341315964`)
|Category|Count / Win|Cap (g)|Gates / Win|Region & Index Bound|
|---|---:|---:|---:|---|
|`p1_int32_add`|`9427484504430229327878291456`|`154`|`1451832613682255316493256884224`|ALU primitive|
|`p1_int32_and`|`5265059563596288389585371136`|`32`|`168481906035081228466731876352`|ALU primitive|
|`p1_int32_equal`|`3074315264071004383204671488`|`63`|`193681861636473276141894303744`|ALU primitive|
|`p1_int32_or`|`6577240200404578461521018880`|`32`|`210471686412946510768672604160`|ALU primitive|
|`p1_int32_select`|`1412555458092695836518645760`|`96`|`135605323976898800305789992960`|ALU primitive|
|`p1_int32_subtract`|`14749593763203131157435777024`|`154`|`2271437439533282198245109661696`|ALU primitive|
|`p1_int32_ucompare`|`3124563798763489572187865088`|`125`|`390570474845436196523483136000`|ALU primitive|
|`p1_int32_xor`|`14990277246741559212069748736`|`32`|`479688871895729894786231959552`|ALU primitive|
|`p1_int64_add`|`2323068871036128582987153412`|`314`|`729443625505344375057966171368`|ALU primitive|
|`p1_int64_and`|`7560415479229258349412352`|`64`|`483866590670672534362390528`|ALU primitive|
|`p1_int64_equal`|`27199416288843887524118532`|`127`|`3454325868683173715563053564`|ALU primitive|
|`p1_int64_or`|`7071420992000000000000000`|`64`|`452570943488000000000000000`|ALU primitive|
|`p1_int64_select`|`28672194560000000000000000`|`192`|`5505061355520000000000000000`|ALU primitive|
|`p1_int64_ucompare`|`12134199584146326106800132`|`253`|`3069952494789020505020433396`|ALU primitive|
|`p1_mem_r1_ab5`|`543267225600000000000000000`|`93`|`50523851980800000000000000000`|region g_s3_dw_hi[16]+g_s3_k_lo[16] = 32 x 1-bit entries (2^5 addresses, index < 32)|
|`p1_mem_r1_ab7`|`871038451712000000000000000`|`381`|`331865650102272000000000000000`|region g_s3_dp[128]+g_s3_valid[128] = 128 x 1-bit entries (2^7 addresses, index < 128)|
|`p1_mem_r32_ab13`|`20093120000000000000000`|`786336`|`15799943608320000000000000000`|region g_r13_buf[4096]+fiber bank = 8192 x 32-bit words (2^13 addresses, index < 8192)|
|`p1_mem_r32_ab2`|`410094627015367485138010112`|`288`|`118107252580425835719746912256`|region g_pp_d13/w18/d13_imj0/d13_imj1[4] = 4 x 32-bit words (2^2 addresses, d13_id in 0..3)|
|`p1_mem_r32_ab4`|`196608000000000000000000`|`1440`|`283115520000000000000000000`|region g_s3_w8[16] and g_s3_w9[16] = 16 x 32-bit words (2^4 addresses, index < 16)|
|`p1_mem_r32_ab6`|`260768291008000000000000000`|`6048`|`1577126624016384000000000000000`|region g_r12_buf[32]+g_s3_stk_acc[64] = 64 x 32-bit words (2^6 addresses, index < 64)|
|`p1_mem_r32_ab5`|`4900000000000000000`|`2976`|`14582400000000000000000`|region g_pp_wf_wit_t8[32] = 32 x 32-bit native words (2^5 addresses, index (fi<<2)|b01 in 0..31; aligned native width)|
|`p1_mem_r32_ab9`|`983040000000000000000000`|`49056`|`48224010240000000000000000000`|region g_c_*[384] (22 retained u32[384] arrays, ci in 0..383 < 2^9 = 512 words; 96 u32[64] banks charged separately; aligned native width)|
|`p1_mem_r64_ab6`|`23530415700000000000000000`|`12096`|`284623908307200000000000000000`|region g_ext_reach[64]+g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64). Per-site read census per `extract_lsbeq_fiber` call (source L1112-L1143): 1 read `g_ext_reach[32].v` (L1118) + 32 reads `g_ext_reach[b].v`, b = 31..0 (reverse pass, L1122) + 1 read `g_ext_valid[0].v` (L1123) + at most `P1_DFS_ITERS_HOST = 4194304` DFS iterations (loop L1125, cap L534) x 1 read `g_ext_valid[sp+1u].v` (L1140; the `sp == 32` branch continues at L1126, so `sp <= 31` there and `sp+1 <= 32 < 64`) = 4194338 <= 4194370 = 2^22 + 66 reads budgeted per call; x 5610000000000000000 calls per window (frame L337) = 23530415700000000000000000 reads per window, the row count (slack 32 reads per call).|
|`p1_mem_r64_ab9`|`9388032000000000000000`|`98112`|`921078595584000000000000000`|region g_c_KEY[384] = 384 x 64-bit native words (2^9 addresses, ci in 0..383; aligned native width)|
|`p1_mem_r8_ab4`|`814900838400000000000000000`|`360`|`293364301824000000000000000000`|region g_s3_chd/s0L_b/s0R_b[16] = 16 aligned 256-bit words (2^4 addresses, index < 16)|
|`p1_mem_r8_ab6`|`487118077952000000000000000`|`1512`|`736522533863424000000000000000`|region g_ext_stk_su/s3_stk_st/s3_stk_u[64] = 64 aligned 256-bit words (2^6 addresses, index < 64); packed-layout mapping: element `g_ext_stk_su[sp].v` (u8) lives in word `sp>>5` at byte lane `sp&31` of a 2-word (ab=1) store, whose exact cost is a 24 g read plus a counted 32-way lane select `3*8*31 = 744` g = 768 g per access; this row charges each element as its own aligned word at the ab=6 cap (1512 g), which exceeds that packed cost - the lane select is over-charged, not omitted|
|`p1_mem_w1_ab5`|`196608000000000000000000`|`158`|`31064064000000000000000000`|region g_s3_dw_hi[16]+g_s3_k_lo[16] = 32 x 1-bit entries (2^5 addresses, index < 32)|
|`p1_mem_w1_ab7`|`1001422585856000000000000000`|`638`|`638907609776128000000000000000`|region g_s3_dp[128]+g_s3_valid[128] = 128 x 1-bit entries (2^7 addresses, index < 128)|
|`p1_mem_w32_ab13`|`20093120000000000000000`|`802814`|`16131038039680000000000000000`|region g_r13_buf[4096]+fiber bank = 8192 x 32-bit words (2^13 addresses, index < 8192)|
|`p1_mem_w32_ab4`|`196608000000000000000000`|`1566`|`307888128000000000000000000`|region g_s3_w8[16] and g_s3_w9[16] = 16 x 32-bit words (2^4 addresses, index < 16)|
|`p1_mem_w32_ab6`|`233604929728000000000000000`|`6270`|`1464702909394560000000000000000`|region g_r12_buf[32]+g_s3_stk_acc[64] = 64 x 32-bit words (2^6 addresses, index < 64)|
|`p1_mem_w32_ab9`|`1571291136000000000000000`|`50174`|`78837961457664000000000000000`|region g_c_*[384] (22 retained u32[384] arrays, ci in 0..383 < 2^9 = 512 words; 96 u32[64] banks charged separately; aligned native width, zero subword lowering)|
|`p1_mem_w64_ab6`|`370260000000000000000`|`12414`|`4596407640000000000000000`|region g_ext_reach[64]+g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64). Per-site write census per `extract_lsbeq_fiber` call: 1 write `g_ext_reach[0].v` (L1113) + 32 writes `g_ext_reach[b+1u].v`, b = 0..31 (L1116) + 1 write `g_ext_valid[32].v` (L1118) + 32 writes `g_ext_valid[b].v`, b = 31..0 (L1122) = 66 writes per call; x 5610000000000000000 calls per window (frame L337) = 370260000000000000000 writes per window, the row count exactly.|
|`p1_mem_w64_ab9`|`19070976000000000000000`|`99326`|`1894243762176000000000000000`|region g_c_KEY[384] = 384 x 64-bit native words (2^9 addresses, ci in 0..383; aligned native width, zero subword lowering)|
|`p1_mem_w8_ab4`|`59759394816000000000000000`|`414`|`24740389453824000000000000000`|region g_s3_chd/s0L_b/s0R_b[16] = 16 aligned 256-bit words (2^4 addresses, index < 16)|
|`p1_mem_w8_ab6`|`746063926762000000000000000`|`1662`|`1239958246278444000000000000000`|region g_ext_stk_su/s3_stk_st/s3_stk_u[64] = 64 aligned 256-bit words (2^6 addresses, index < 64); packed-layout mapping: element `g_ext_stk_su[sp].v` (u8) lives in word `sp>>5` at byte lane `sp&31` of a 2-word (ab=1) store, whose exact cost is a 50 g write plus a counted lane select `744` g plus a 32-lane mask-merge `2*32*8 = 512` g = 1306 g per access; this row charges each element as its own aligned word at the ab=6 cap (1662 g), which exceeds that packed cost - select and mask-merge are over-charged, not omitted|
|`p1_mem_w8_ab9`|`393216000000000000000`|`13310`|`5233704960000000000000000`|region g_c_B01/D13_ID[384] (2 fixed-base u8[384] arrays, ci in 0..383 < 2^9 = 512 native 8-bit slots each; aligned native width, zero subword lowering)|

#### C95-p1a / C95-p1b — Complete Exhibited `caps-v7` Circuits (`dc = 1 AND + 1 AND + 1 OR = 3 g`, `wb = 1 XOR + 1 AND + 1 XOR = 3 g/bit`, `frame = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f`; sum = `3*322130049665229392793893339152 + 3*1438158320155400525598062282752 + 289367545854557132396004114432 = 5570232655316446887571870980144` g/win, `diff = 0`; `14/16` frame rows exact, `2/16` conservatively over-charged)
- `D0_p1_win_ctrl`: mult=`1`, dc=`16`, wb=`2048` -> `3*(1*16) + 3*(1*2048) = 48 + 6144 = 6192` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D0_p1_sub_loop`: mult=`17179869184`, dc=`8`, wb=`1248` -> `3*(17179869184*8) + 3*(17179869184*1248) = 412316860416 + 64321430224896 = 64733747085312` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D0a_p1_turboshake128`: mult=`1209043419614629174706176`, dc=`2`, wb=`1600` -> `3*(1209043419614629174706176*2) + 3*(1209043419614629174706176*1600) = 7254260517687775048237056 + 5803408414150220038589644800 = 5810662674667907813637881856` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D1_blk_loop`: mult=`1208925819614629174706176`, dc=`13`, wb=`1184` -> `3*(1208925819614629174706176*13) + 3*(1208925819614629174706176*1184) = 47148106964970537813540864 + 4294104511271162828556337152 = 4341252618236133366369878016` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D1_eval_outer`: mult=`10880332376531662572355584`, dc=`0`, wb=`1440` -> `3*(10880332376531662572355584*0) + 3*(10880332376531662572355584*1440) = 0 + 47003035866616782312576122880 = 47003035866616782312576122880` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D2_v6_quad`: mult=`9621113430263987458422079488`, dc=`5`, wb=`18` -> `3*(9621113430263987458422079488*5) + 3*(9621113430263987458422079488*18) = 144316701453959811876331192320 + 519540125234255322754792292352 = 663856826688215134631123484672` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D2_v6_pair17`: mult=`18247153906952259811720298496`, dc=`4`, wb=`10` -> `3*(18247153906952259811720298496*4) + 3*(18247153906952259811720298496*10) = 218965846883427117740643581952 + 547414617208567794351608954880 = 766380464091994912092252536832` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D2_v6_pair18`: mult=`27407231780083194386957991936`, dc=`5`, wb=`16` -> `3*(27407231780083194386957991936*5) + 3*(27407231780083194386957991936*16) = 411108476701247915804369879040 + 1315547125443993330573983612928 = 1726655602145241246378353491968` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D2_v6_ex1`: mult=`27891996157217764876530745344`, dc=`2`, wb=`6` -> `3*(27891996157217764876530745344*2) + 3*(27891996157217764876530745344*6) = 167351976943306589259184472064 + 502055930829919767777553416192 = 669407907773226357036737888256` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D2_v6_inc_hi19`: mult=`641407562017599167330779136`, dc=`0`, wb=`28` -> `3*(641407562017599167330779136*0) + 3*(641407562017599167330779136*28) = 0 + 53878235209478330055785447424 = 53878235209478330055785447424` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D2_v6_inc_hi29`: mult=`3075943337611334996396605440`, dc=`0`, wb=`36` -> `3*(3075943337611334996396605440*0) + 3*(3075943337611334996396605440*36) = 0 + 332201880462024179610833387520 = 332201880462024179610833387520` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D2_v6_inc_hi28`: mult=`2021470436317509100209438720`, dc=`0`, wb=`36` -> `3*(2021470436317509100209438720*0) + 3*(2021470436317509100209438720*36) = 0 + 218318807122290982822619381760 = 218318807122290982822619381760` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D3a_eq17_leaf`: mult=`102518588776841871284502528`, dc=`9`, wb=`1120` -> `3*(102518588776841871284502528*9) + 3*(102518588776841871284502528*1120) = 2768001896974730524681568256 + 344462458290188687515928494080 = 347230460187163418040610062336` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D3c_f13_pair`: mult=`944296872740022189622820864`, dc=`5`, wb=`64` -> `3*(944296872740022189622820864*5) + 3*(944296872740022189622820864*64) = 14164453091100332844342312960 + 181304999566084260407581605888 = 195469452657184593251923918848` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D3d_f13_ex1`: mult=`1262930704487503601158062080`, dc=`2`, wb=`64` -> `3*(1262930704487503601158062080*2) + 3*(1262930704487503601158062080*64) = 7577584226925021606948372480 + 242482695261600691422347919360 = 250060279488525713029296291840` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D3b_f13_leaf`: mult=`4900000000000000000`, dc=`8`, wb=`1088` -> `3*(4900000000000000000*8) + 3*(4900000000000000000*1088) = 117600000000000000000 + 15993600000000000000000 = 16111200000000000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D5_close_eq13`: mult=`4900000000000000000`, dc=`4194368`, wb=`8389760` -> `3*(4900000000000000000*4194368) + 3*(4900000000000000000*8389760) = 61657209600000000000000000 + 123329472000000000000000000 = 184986681600000000000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D6_ext12_r12`: mult=`710000000000000000`, dc=`4194368`, wb=`8388608` -> `3*(710000000000000000*4194368) + 3*(710000000000000000*8388608) = 8934003840000000000000000 + 17867735040000000000000000 = 26801738880000000000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D7a_rch_dp`: mult=`1536000000000000000`, dc=`3200`, wb=`65536` -> `3*(1536000000000000000*3200) + 3*(1536000000000000000*65536) = 14745600000000000000000 + 301989888000000000000000 = 316735488000000000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D7b_rch_dfs`: mult=`1577472000000000000000`, dc=`64`, wb=`512` -> `3*(1577472000000000000000*64) + 3*(1577472000000000000000*512) = 302874624000000000000000 + 2422996992000000000000000 = 2725871616000000000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `D8_s3_r8_f7_ver`: mult=`49152000000000000000`, dc=`80000`, wb=`160040` -> `3*(49152000000000000000*80000) + 3*(49152000000000000000*160040) = 11796480000000000000000000 + 23598858240000000000000000 = 35395338240000000000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- frame `dfs_L_b*`: K_f=`1`, W_a=`128`, W_r=`0`, calls=`86082320039196648443656273920`, g/call=`3` -> `3*(1-1)*128 + 3*1*0 + 3*1 = 3 <= 3` g/call (exact), subtotal `258246960117589945330968821760` g
- frame `dfs_f13_b*`: K_f=`1`, W_a=`64`, W_r=`0`, calls=`944296872740022189622820864`, g/call=`3` -> `3*(1-1)*64 + 3*1*0 + 3*1 = 3 <= 3` g/call (exact), subtotal `2832890618220066568868462592` g
- frame `eq17_leaf_v13`: K_f=`6`, W_a=`0`, W_r=`0`, calls=`102518588776841871284502528`, g/call=`18` -> `3*(6-1)*0 + 3*6*0 + 3*6 = 18 <= 18` g/call (exact), subtotal `1845334597983153683121045504` g
- frame `f13_leaf_v13`: K_f=`1`, W_a=`0`, W_r=`0`, calls=`4900000000000000000`, g/call=`3` -> `3*(1-1)*0 + 3*1*0 + 3*1 = 3 <= 3` g/call (exact), subtotal `14700000000000000000` g
- frame `phase1_eval_outer`: K_f=`9`, W_a=`0`, W_r=`0`, calls=`10880332376531662572355584`, g/call=`27` -> `3*(9-1)*0 + 3*9*0 + 3*9 = 27 <= 27` g/call (exact), subtotal `293768974166354889453600768` g
- frame `phase1_run_subwindow/window`: K_f=`1`, W_a=`0`, W_r=`32`, calls=`17179869184`, g/call=`99` -> `3*(1-1)*0 + 3*1*32 + 3*1 = 99 <= 99` g/call (exact), subtotal `1700807049216` g
- frame `bitwave_lsb_exists_full/extract_lsbeq_fiber`: K_f=`2`, W_a=`576`, W_r=`32`, calls=`5610000000000000000`, g/call=`3372` -> `3*(2-1)*576 + 3*2*32 + 3*2 = 1926 <= 3372` g/call (conservative slack +1446 g/call), subtotal `18916920000000000000000` g
- frame `bw_lsb_step_u32`: K_f=`4`, W_a=`384`, W_r=`64`, calls=`359040000000000000000`, g/call=`4236` -> `3*(4-1)*384 + 3*4*64 + 3*4 = 4236 <= 4236` g/call (exact), subtotal `1520893440000000000000000` g
- frame `bw_lsb_rev_step_u32`: K_f=`2`, W_a=`384`, W_r=`64`, calls=`359040000000000000000`, g/call=`1542` -> `3*(2-1)*384 + 3*2*64 + 3*2 = 1542 <= 1542` g/call (exact), subtotal `553639680000000000000000` g
- frame `find_rch_exact`: K_f=`2`, W_a=`288`, W_r=`96`, calls=`1536000000000000000`, g/call=`3030` -> `3*(2-1)*288 + 3*2*96 + 3*2 = 1446 <= 3030` g/call (conservative slack +1584 g/call), subtotal `4654080000000000000000` g
- frame `bit_u32_p1_rch`: K_f=`25`, W_a=`64`, W_r=`32`, calls=`14880768000000000000000`, g/call=`7083` -> `3*(25-1)*64 + 3*25*32 + 3*25 = 7083 <= 7083` g/call (exact), subtotal `105400479744000000000000000` g
- frame `verify_phase1_core_r42`: K_f=`1`, W_a=`160`, W_r=`288`, calls=`49152000000000000000`, g/call=`867` -> `3*(1-1)*160 + 3*1*288 + 3*1 = 867 <= 867` g/call (exact), subtotal `42614784000000000000000` g
- frame `v42_rnd_p1`: K_f=`26`, W_a=`320`, W_r=`256`, calls=`1277952000000000000000`, g/call=`44046` -> `3*(26-1)*320 + 3*26*256 + 3*26 = 44046 <= 44046` g/call (exact), subtotal `56288673792000000000000000` g
- frame `phase1_close_f14_survivor`: K_f=`1`, W_a=`0`, W_r=`32`, calls=`4900000000000000000`, g/call=`99` -> `3*(1-1)*0 + 3*1*32 + 3*1 = 99 <= 99` g/call (exact), subtotal `485100000000000000000` g
- frame `turboshake128_block_1344`: K_f=`3`, W_a=`0`, W_r=`0`, calls=`1209043419614629174706176`, g/call=`9` -> `3*(3-1)*0 + 3*3*0 + 3*3 = 9 <= 9` g/call (exact), subtotal `10881390776531662572355584` g
- frame `bool_keccak_f1600_r1`: K_f=`11`, W_a=`64`, W_r=`0`, calls=`13299477615760920921767936`, g/call=`1953` -> `3*(11-1)*64 + 3*11*0 + 3*11 = 1953 <= 1953` g/call (exact), subtotal `25973879783581078560212779008` g

### Table 3.4: Phase-2 Per-Macro Categories (`M_max=383, lam=368.0, B_MACRO_P2_TOT = 3108163809765877`)
|Category|Count / Macro|Cap (g)|Gates / Macro|Region & Index Bound|
|---|---:|---:|---:|---|
|`p2_int32_add`|`3127430139227`|`154`|`481624241440958`|ALU primitive|
|`p2_int32_and`|`948675774370`|`32`|`30357624779840`|ALU primitive|
|`p2_int32_equal`|`153946752`|`63`|`9698645376`|ALU primitive|
|`p2_int32_not_equal`|`1400000000`|`63`|`88200000000`|ALU primitive (1x `w16!=w16_core` per capped `confirm_candidate_r42` call at L557, L2427-L2436; ledger charges full 1.4e9/macro)|
|`p2_int32_or`|`83415210522`|`32`|`2669286736704`|ALU primitive|
|`p2_int32_select`|`1400000000`|`96`|`134400000000`|ALU primitive|
|`p2_int32_subtract`|`1457648128`|`154`|`224477811712`|ALU primitive|
|`p2_int32_ucompare`|`1832148960`|`125`|`229018620000`|ALU primitive (`108,037,240` base + `1,400,000,000` `confirm_full_r42` entry `g_macro_n_w16>=R42_CAP_W16_MACRO` guard at L2378-L2380, called from L2436; ledger charges `1,832,148,960`/macro)|
|`p2_int32_xor`|`1770511876352`|`32`|`56656380043264`|ALU primitive|
|`p2_int64_add`|`24`|`314`|`7536`|ALU primitive|
|`p2_int64_and`|`11609603016`|`64`|`743014593024`|ALU primitive (`409603016` base + `8 x 1,400,000,000 = 11200000000` per macro for `bool_ctz64` `x&(0ULL-x)` + `6` mask ANDs at L1970-L1977 and caller `m&=m-1ULL` at L2711, capped at L2488-L2489)|
|`p2_int64_equal`|`69129079764`|`127`|`8779393130028`|ALU primitive|
|`p2_int64_or`|`274877909224`|`64`|`17592186190336`|ALU primitive|
|`p2_int64_subtract`|`2902400752`|`314`|`911353836128`|ALU primitive (`102400752` base + `2 x 1,400,000,000 = 2800000000` per macro for `bool_ctz64` `0ULL-x` at L1971 and caller `m-1ULL` at L2711, capped at L2488-L2489)|
|`p2_int64_ucompare`|`8`|`253`|`2024`|ALU primitive|
|`p2_mem_r32_ab2`|`1280`|`288`|`368640`|region g_pp_d13[4] (1024 retained + 256 confirm_full_r42 reads (guard L2379, cap L550), ab=2)|
|`p2_mem_w64_ab3`|`1746`|`1550`|`2706300`|region g_p2_live[6], g_p2_b0[6], g_p2_b1[6], g_p2_f9[6] (4 fixed-base u64[6] bitmask arrays, idx in 0..5 < 2^3 = 8 native 64-bit words each; aligned native width, zero subword lowering)|
|`p2_mem_r32_ab9`|`7680`|`49056`|`376750080`|Retained guarded confirm_full(30 x 256) native u32[384] reads; hot 16 reads use 96 bank rows below.|
|`p2_mem_r8_ab9`|`1400000895`|`12264`|`17169610976280`|all rt g_c_* u8[384] reads: phase2_setup(1x383)+check_w7(1x1.4B)+confirm_full(2x256)=1,400,000,895 (ab=9)|
|`p2_mem_r32_ab3`|`1400000256`|`672`|`940800172032`|all rt g_pp_d14_t8[8] reads: check_w7(1x1.4B)+confirm_full(1x256)=1,400,000,256 (ab=3)|
|`p2_mem_r64_ab3`|`1532`|`1344`|`2059008`|phase2_online_r42 setup g_p2_{live,b0,b1,f9}[kw] |= m reads (4x383=1,532, ab=3)|

**P2/P1 runtime-indexed read census:** the 7 W7 checker and 9 candidate-confirmation logical reads per hit use bank16's 96 physical u32[64] arrays, charged per field under one shared union cap of 1.4e9 reads/macro across its six regions (16 `p2_mem_r32_ab6_*` rows; the single `g_macro_n_w7` counter caps all six banks together). The old guarded full-confirmation 30 x 256 u32[384] reads remain charged in `p2_mem_r32_ab9`. The six W7 and six candidate clones share one W7 counter. Other C13c classes remain charged.
|`target_compressions`|`6 * 84087149717413889075117555712`|`72913`|`36786278084074793364804278037774336`|6x 42R compressions|

#### C95-p2a / C95-p2b — Complete Exhibited `caps-v7` Circuits (`dc = 1 AND + 1 AND + 1 OR = 3 g`, `wb = 1 XOR + 1 AND + 1 XOR = 3 g/bit`, `frame = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f`; exact source-cap sum = `3*34730570957712 + 3*141665644089046 + 176513714574360 = 705702359714634` g/macro, `1.000x` exact; C13 frame baseline retained; C14 clone/frame increment charged separately below; caps `L546..L558`)
- `A1_macro_win_ctrl`: mult=`1`, dc=`156000`, wb=`2510000` -> `3*(1*156000) + 3*(1*2510000) = 468000 + 7530000 = 7998000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `A2_s15_hoist_preload`: mult=`262144`, dc=`40`, wb=`6144` -> `3*(262144*40) + 3*(262144*6144) = 31457280 + 4831838208 = 4863295488` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `A2a_p2_turboshake128`: mult=`1`, dc=`2`, wb=`1600` -> `3*(1*2) + 3*(1*1600) = 6 + 4800 = 4806` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `A3_sweep_r15_41`: mult=`17179869184`, dc=`106`, wb=`320` -> `3*(17179869184*106) + 3*(17179869184*320) = 5463198400512 + 16492674416640 = 21955872817152` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`)
- `A3_s0_stage`: mult=`6579889897472`, dc=`3`, wb=`8` -> `3*(6579889897472*3) + 3*(6579889897472*8) = 59219009077248 + 157917357539328 = 217136366616576` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [383*2^34, L546..L547, L2693]
- `A3_s1_stage`: mult=`3289957774767`, dc=`2`, wb=`12` -> `3*(3289957774767*2) + 3*(3289957774767*12) = 19739746648602 + 118438479891612 = 138178226540214` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [L551+382, L2148, L2693]
- `A3_s2_stage`: mult=`1644983582088`, dc=`2`, wb=`12` -> `3*(1644983582088*2) + 3*(1644983582088*12) = 9869901492528 + 59219408955168 = 69089310447696` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [L552+382, L2150, L2693]
- `A3_s3_stage`: mult=`822494720935`, dc=`2`, wb=`12` -> `3*(822494720935*2) + 3*(822494720935*12) = 4934968325610 + 29609809953660 = 34544778279270` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [L553+382, L2152, L2693]
- `A3_s4_stage`: mult=`411249328165`, dc=`2`, wb=`12` -> `3*(411249328165*2) + 3*(411249328165*12) = 2467495968990 + 14804975813940 = 17272471782930` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [L554+382, L2154, L2693]
- `A3_s5_stage`: mult=`205626022815`, dc=`2`, wb=`12` -> `3*(205626022815*2) + 3*(205626022815*12) = 1233756136890 + 7402536821340 = 8636292958230` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [L555+382, L2156, L2693]
- `A3_s6_inline`: mult=`102813961294`, dc=`3`, wb=`1` -> `3*(102813961294*3) + 3*(102813961294*1) = 925325651646 + 308441883882 = 1233767535528` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [L556+382, L2158, L2693]
- `A3_hit_or_check`: mult=`17179869184`, dc=`2`, wb=`0` -> `3*(17179869184*2) + 3*(17179869184*0) = 103079215104 + 0 = 103079215104` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [2^34 draws, L2709]
- `A4a_ctz_dispatch`: mult=`1400000000`, dc=`9`, wb=`136` -> `3*(1400000000*9) + 3*(1400000000*136) = 37800000000 + 571200000000 = 609000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [L1970-L1977 `bool_ctz64` + L2711 `m&=m-1ULL` @ cap 1.4e9 (L2488-L2489): `2.8e9` `i64.subtract` in `p2_int64_subtract`, `11.2e9` `i64.and` in `p2_int64_and`, `8.4e9` `i64.not_equal` <= `p2_int64_equal` `17.28e9`, `8.4e9` `i32.or` <= `p2_int32_or` `83.42e9`, `6` `dc` inside `dc=9`]
- `A4b_w7_check`: mult=`1400000000`, dc=`14`, wb=`1024` -> `3*(1400000000*14) + 3*(1400000000*1024) = 58800000000 + 4300800000000 = 4359600000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [W7_CAP, L549, L2488]
- `A4c1_w16_match`: mult=`1400000000`, dc=`20`, wb=`3600` -> `3*(1400000000*20) + 3*(1400000000*3600) = 84000000000 + 15120000000000 = 15204000000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [F67_CAP, L557, L2496]
- `A4c2_full_confirm` (body past guard, L2380..L2426): mult=`256`, dc=`40`, wb=`9920` -> `7649280` g; `A4c2_full_confirm_entry` (entry guard `if(g_macro_n_w16>=R42_CAP_W16_MACRO)`, L2379, invoked from L2436): mult=`1400000000`, dc=`1`, wb=`0` -> `3*(1400000000*1) = 4200000000` g [F67_CAP, L557, L2379, L2436]; `p2_confirm_ml_mr_regfile_direct` (local copy `for(u32 i=0u;i<6u;i++)mr.w[i]=ml.w[i];` at L2389, capped at 256 body entries/macro, L550): `ml.w[i]` 16-entry u32 read `15 MUX2 x 32b x 3g = 1440 g` + `mr.w[i]` 16-entry u32 write (`4-NOT+28-AND2=32 g` dec + `16x32x3=1536 g` load/hold = `1568 g`) = `3008 g/iter x 6 = 18048 g/call x 256 = 4620288 g/macro` (loop `i` inc/cmp and `i` writeback covered by `p2_int32_add`/`p2_int32_ucompare`/`A4c2_full_confirm`).
- frame `compress42_reg`: K_f=`2`, W_a=`768`, W_r=`256`, calls=`6`, g/call=`3846` -> `3*(2-1)*768 + 3*2*256 + 3*2 = 3846 <= 3846` g/call (exact), subtotal `23076` g
- frame `confirm_full_r42`: K_f=`1`, W_a=`800`, W_r=`32`, calls=`1400000000`, g/call=`99` -> `3*(1-1)*800 + 3*1*32 + 3*1 = 99 <= 99` g/call (exact), subtotal `138600000000` g [entry guard invoked at caller cap F67_CAP, L557, L2436; body capped at 256, L550, L2379]
- frame `confirm_candidate_r42`: K_f=`1`, W_a=`800`, W_r=`32`, calls=`1400000000`, g/call=`99` -> `3*(1-1)*800 + 3*1*32 + 3*1 = 99 <= 99` g/call (exact), subtotal `138600000000` g
- frame `v42_rb_p2`: K_f=`12`, W_a=`320`, W_r=`288`, calls=`8400001536`, g/call=`20964` -> `3*(12-1)*320 + 3*12*288 + 3*12 = 20964 <= 20964` g/call (exact), subtotal `176097632200704` g [6*L557+6*L550, L2386, L2432]
- frame `check_w7_hit_r42`: K_f=`1`, W_a=`327`, W_r=`32`, calls=`1400000000`, g/call=`99` -> `3*(1-1)*327 + 3*1*32 + 3*1 = 99 <= 99` g/call (exact), subtotal `138600000000` g
- frame `run_window_r42`: K_f=`1`, W_a=`0`, W_r=`32`, calls=`262144`, g/call=`99` -> `3*(1-1)*0 + 3*1*32 + 3*1 = 99 <= 99` g/call (exact), subtotal `25952256` g
- frame `turboshake128_block_1344`: K_f=`3`, W_a=`0`, W_r=`0`, calls=`1`, g/call=`9` -> `3*(3-1)*0 + 3*3*0 + 3*3 = 9 <= 9` g/call (exact), subtotal `9` g
- frame `bool_keccak_f1600_r1`: K_f=`11`, W_a=`64`, W_r=`0`, calls=`11`, g/call=`1953` -> `3*(11-1)*64 + 3*11*0 + 3*11 = 1953 <= 1953` g/call (exact), subtotal `21483` g
- frame `pp_s0inv_ch`: K_f=`3`, W_a=`32`, W_r=`32`, calls=`524288`, g/call=`489` -> `3*(3-1)*32 + 3*3*32 + 3*3 = 489 <= 489` g/call (exact), subtotal `256376832` g
- `A4a_kw_outer`: mult=`8400000000`, dc=`2`, wb=`32` -> `3*(8400000000*2) + 3*(8400000000*32) = 50400000000 + 806400000000 = 856800000000` g (`dc` = `int1_and+int1_and+int1_or = 3 g`, `wb` = `int1_xor+int1_and+int1_xor = 3 g/bit`) [6*W7_CAP, L549, L2711]

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Sampled `2,097,153`-Outer Compiled-C Cohort
- gcc-15 `-Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-tree-loop-vectorize -fno-tree-slp-vectorize -Wall -Wextra -Werror -fstack-usage`: `.text=610671`, `.data=0`, `.bss=336448`, sum `.su=20864`, extra recursive/frame allowance `20000` -> **`RAM_BOUND <= 987983 B <= 1048576 B`** (60593 B spare). Object SHA-256 `47e6acffdbb490f71313d5257f5e4994d2b4a248beebeb0d094baa43eb4bad83`.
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

### Table 4.2: Complete Cap-Loss Budget (`1.786e-06 < 8.000e-05`: prior rows `1.302e-09` + `CAP_W16` `1.785e-06`)
- Phase-1 `P1_SUB_CAP_*` Chebyshev: `5.687e-11`; `P1_CAP_F14 = 4900000000000000000` (`>= 1.12x f14_theo`), `P1_CAP_EQ12 = 710000000000000000`, `P1_CAP_R11/R10/S3 = 768000000000000000`, `P1_CAP_R8 = 6140000000000000000`, `P1_CAP_F7 = 18000000000000000000`.
- Phase-2 six-stage caps as shipped (`R42_CAP_S1..S6_MACRO`, source `L551..L556`) at exact rates `(1/2, 1/4, 1/8, 1/16, 1/32, 1/64)` of `N = 383 x 2^34` draws/macro: `3289957774385 / 1644983581706 / 822494720553 / 411249327783 / 205626022433 / 102813960912`, each `= mean + 10.000 sigma` (excess `12825649 / 11107338 / 8483369 / 6209191 / 4463137 / 3181264`); Bernstein tail `exp(-t^2 / (2 (sigma^2 + t/3))) <= 1.93e-22` per stage, sum `1.16e-21`. `CAP_W7 = CAP_F67 = 1400000000`: Chebyshev `6.23e-10` each (`E[N] = 502,005,760`). `CAP_W16 = 256`: `confirm_full_r42` returns `0u` once `g_macro_n_w16 >= 256` in a macro (L2379), a loss term bounded under `H1` by Chebyshev `P(N_W16 >= 256) <= 1.786e-06` (`E[N_W16] = 502,005,760 x 2^-32 = 0.11688`, Table 4.2). `TOTAL = 5.687e-11 + 1.16e-21 + 2 x 6.23e-10 = 1.302e-09 < 8.000e-05` (the `-8.00e-5` panel deduction is kept).
- `CAP_W16 = 256` (confirm_full_r42 entry): a candidate reaches `confirm_full_r42` only after the `32`-bit equality `w16 != w16_core -> return 0u` (`L2435`) on an F67 candidate (`<= R42_CAP_F67_MACRO`), so under `H1` `E[N_W16] = E[N_F67] x 2^-32 = 502,005,760 x 2^-32 = 0.11688` per macro; Chebyshev `P(N_W16 >= 256) <= 0.11688 / (256 - 0.11688)^2 = 1.786e-06`, added to the total.

### Table 4.3: Embedded `H4` Decisive Stage-3 Census (`CRYPTO-EVIDENCE-3` Fix, `T-dd913978`)
- **Census File Summary (External Archive, NOT Embedded in `proof.md`):** `h4_v3_big_8192_blocks.csv.xz` (`87048` B, SHA-256 `7349b3792dd4cb0fad8c77214a43b49e87cded611c717301254fb9d0924d1d5c`), decompressing losslessly via stdlib `lzma` to `379,603` B (raw CSV SHA-256 `6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58`, header `chunk,global_blk,leaves,nz_leaves,x_raw,y_cap`, `n = 8,192` disjoint blocks = `73,728` outers across 8 chunks x 1,024 blocks, `nz = 5,733`, pre-committed `B_FIXED = 7.258105e-30`, `clip = 175`, `raw_mean = 9.384244133761e-31` = `2^-99.749530396`, valid Theorem-4 `EB99_bonf(alpha=0.01/6, B_FIXED) = 6.349616671938e-31` = **`2^-100.313101443`** -> exact `P1_G_WIN = 5030341315964`).
- **H4 census replay (non-holdout):** `verify_r42_f9fe_h4_bound.py` embeds all 8,192 block levels (table SHA-256 `29aa865a1120ae172569d04dd01c8b7b88dacd9c6ed069cf73913fd930cd8399`; raw CSV SHA-256 `6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58`). It recomputes 5,733 nonzero blocks, 175 clipped blocks, and downward-floored `EB99_lo=6.349616553790e-31 <= 6.349616671938e-31`. The extra 21 generated blocks and 96 F11 checks are deterministic diagnostics; they add no statistical power. Fresh-window transfer remains a declared premise (`holdout_nonce=null`).
- **Variant Reconciliation (`v3o`, `T-1f89af86`, same exhibited `v3g` C99 source & ledger):** Every field in `claim.json`, `experiments/manifest.json`, and `proof.md` Sections 0-6 now refers exclusively to the single exhibited `bank16_inplace.c` (`7ee0`, `K=12`, `F_7>=4,096`, `M_max=383`, `BANK=384`, `lam=368.0`, `CAP_W7=CAP_F67=1,400,000,000`, `P1_G_WIN=5030341315964`, `R42_G_MACRO=84087149717413889075117555712`, `v3_big` `n=8,192`, `B_FIXED=7.258105e-30`).
- **Scope Note (`081327ad`):** All organizer experiments are component diagnostics (`0` full-collision message pairs returned); `p_strat_10x = 0.395010000000 >= 0.395` remains conditional on H1-H11 (including H6 non-holdout panel).

## 5. Participant-produced `E0_p48` (non-holdout) 288-Core `DEN=2^37` Panel (`1Q+0Q`, `F=148`), `b4_18k_Q` Invariance & `W11` Super-Hub `H4`
- `bank16_inplace.c` preserves identical `S_19` (`E0_p48`, `A_top=0xbe7ef372, E_top=0xa547d53a, wm0=0x888c82c3, ds0(w15b,d15)=0xe0c7f09e`), exact `32/32` `T8 x B0..B3` `|F_6| >= 18,112` (verified independently in immutable independent exact b4 census `exact b4 census log`), and exact `|F_7| = 2^32`.
- Conditional 99.0% LCBs (`M_max=383, lam=368.0, -8.00e-5` cap deduction): `p_os99_288=0.414665`, `p_os99_strat=0.395730000000`, `p_eb99_bg1=0.417993`, `coh_min_p_os99=0.396644`, `p_strat_10x=0.395010000000` (all `>= 0.395`). Declared non-holdout premise (`holdout_nonce=null`): `verify_r42_f9fe_h6_panel.py` replay and paired Arm A/R live diagnostic are reproducibility evidence only (`0` statistical power added; no coverage guarantee).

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
- `verify_r42_f9fe_h4_bound.py` trial 0: `cube_valid=16`, `dw11_dyn_ok=1`, `w7_2p_valid=1`, `f6_f7_exact_ok=1`, `h4_chain_ok=1`, `in_support=1`, `census_sha_ok=1`, `census_eb_ok=1`, `census_n=8192`, `census_nz=5733`, `census_clip=175`; deterministic replay only, no new bound.
- `verify_r42_f9fe_h6_panel.py` trial 0 (`seed=0123..`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.414665,"p_os99_strat":0.39573,"p_eb99_bg1":0.417993,"coh_min_p_os99":0.396644,"p_strat_10x":0.39501,"anova_F":0.618764,"tost90_b":0.033858,"f27_given_42r":0.123432,"R_mean":15.255974,"a_g8":0,"r_g8":0,"a_tail8":0,"r_tail8":0,"fail_cnt":0}`
- `verify_r42_f9fe_h6_regen.py` trial 0 (`seed=0123..`): `{"regen_cores":256,"total_r19_fails":0,"live_f27_draws":8192,"live_f27_hits":1059,"live_f27_rate":0.129272,"live_f27_lcb99":0.120649,"live_anova_F":0.071017,"t0_f27_hits":4,"t0_r19_fails":0,"h6_live_regen_ok":1}`
- `verify_r42_f9fe_h7_overflow.py` trial 0 (`seed=0123..`): `{"p_s1":0.5,"p_s2a":0.25,"p_s2b":0.09375,"p_s3":0.046875,"p_s4a1":0.015625,"p_s4a2":0.0068359375,"p_s4b":0.00170898,"p_s4c":0.00021362,"s04_mis":0,"cs_ovf":0,"pop_bad":0,"pooled_draws":1584,"model_le_ucb999":1,"dummy_slot_hits":0,"cheb_sum":7.40317e-05,"h7_overflow_ok":1}`
- `verify_r42_f9fe_h8_h10_regen.py` trial 0 (`seed=0123..`): `{"outers":1,"q_hi":1.0,"p15_hi":0.0,"p16_hi":0.0,"ex1_hi":1.0,"b20_hi":0.0,"eq17":0.0,"f13_p":0.0,"f13_ex":0.0,"f14_tot":0,"bdet_viol":0,"trips_h10":0,"rch_exact_ok":1,"rch_miss":0,"t8_4d13_ok":1}`
- `verify_r42_f9fe_kat.py` trial 0 (`seed=0123..`): `{"kat_bad":0,"g_ts128":74624,"g_s0":86,"g_s1":74,"g_s2a":53,"g_s2b":49,"g_s3":76,"g_s4a1":95,"g_s4a2":48,"g_s4b":97,"g_s4c":183,"g_dadda95":442,"g_r15_41_mb":7240,"g_k42_23":1367,"modeb_ok":1,"cv_u16_ok":1}`
- `verify_r42_f9fe_liveslot_macro.py` trial 0 (`seed=0123..`): `{"k_retained":90,"unused_slots":5,"n_draws":128,"dummy_slot_hits":0,"planted_unused_blocked":1,"planted_live_hit":1,"old_bug_would_fire":300,"live_guard_ok":1}`
- `verify_r42_f9fe_p8.py` trial 0 (`seed=0123..`): `{"hoist42_ok":1,"complete":1,"f15_b21_ok":1,"f15_dw11_classes":64,"f14_8192_z_ok":1,"b0b3_cube_ok":1,"t8_4d13_ok":1,"t8_4d13_w14":1024,"dim_joint":44,"b19_b26_ok":1,"w6_w7_2p_ok":1,"w18_w17_s1_ok":1,"all_kat_ok":1}`

## 7. Honest Heuristic Scope & Limitations (`H1..H12`)
- All 12 pure-Python stdlib scripts are deterministic (`PYTHONHASHSEED=0 == 1`), zero external file reads, zero compiler calls, `<= 16` scalar keys/trial, and total `65060 B <= 65,536 B` (`verify_r42_f9fe_h4_bound.py` and `verify_r42_f9fe_h6_panel.py` plain readable Python; the other 9 unchanged `v3g` scripts plus `verify_r42_f9fe_h8_h10_regen.py` (32 live `T8 x 4d13` outers on trials 0..31 + 256 `dp32` checks, trimmed for `<= 6 s` WSL replay) are `lzma`+`base92` packed with their `v3g` SHA-256 prefix comment to stay under `64 KiB` alongside the embedded 8,192-block census table). Every script records `no_pair_returned = 256`, `returned_pairs = 0`, `full_collisions = 0`, `probability_inference = none`, adding `0` statistical power and entering no bound; `0.395` rests strictly on declared non-holdout premises `H1..H11` (`holdout_nonce = null`, no coverage guarantee). All 12 `experiments/manifest.json` entries declare the organizer-checked event `full-collision` and return no message pairs.
- **Current fixed variant and premise scope:** `b4_18k_Q`, `R42_DW6=0x00007ee0`, `K=12`, `|F_7|>=4096`, `M_max=383`, `BANK=384`, `lam=368.0`, and `CAP_W7=CAP_F67=1400000000`. The runtime source and priced ledger use these constants. The finite H4 census and H6 panel are non-holdout samples; H1-H8 and H10-H12 are the declared transfer and composition premises for the 0.395 claim.

## Exact exhibited C99 source (`bank16_inplace.c`, 229942 bytes LF, 2339 lines, SHA-256 `f54e05ecf67c06d9f7f0785e27ddd9b6cb5c62c46f0e754b3351b19cc1e90366`)
```c
/*r42_b4_7ee0_v3.c:Freestanding SHA-256 R=42 b4_18k_Q + TRUE fi={0,1} + constant dW_6=0x00007ee0u (w5==1=>w16==0, |F_6|=327,680 exact), K=12 (|F_7|>=4096), nonzero R42_T7_WT1(b01), real count_f7_v16(d7,t7), g_c_DW7[384], 6-stage bool_f6_7ee0_w5_s0..s5 (130.15625g/c), Dadda383 (1,872g), CAP_W7=CAP_F67=1400000000u, M_max=383 BANK=384 lam=368.0, exact FIPS ModeB 16b cvi, union g_arena, Zero-Ordinal Preproc, RFC 9861 TS128*/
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
      u32 C7B_0[64] __attribute__((aligned(32)));u32 C7B_1[64] __attribute__((aligned(32)));u32 C7B_2[64] __attribute__((aligned(32)));u32 C7B_3[64] __attribute__((aligned(32)));u32 C7B_4[64] __attribute__((aligned(32)));u32 C7B_5[64] __attribute__((aligned(32)));
      u32 DW7_0[64] __attribute__((aligned(32)));u32 DW7_1[64] __attribute__((aligned(32)));u32 DW7_2[64] __attribute__((aligned(32)));u32 DW7_3[64] __attribute__((aligned(32)));u32 DW7_4[64] __attribute__((aligned(32)));u32 DW7_5[64] __attribute__((aligned(32)));
      u32 C6B_0[64] __attribute__((aligned(32)));u32 C6B_1[64] __attribute__((aligned(32)));u32 C6B_2[64] __attribute__((aligned(32)));u32 C6B_3[64] __attribute__((aligned(32)));u32 C6B_4[64] __attribute__((aligned(32)));u32 C6B_5[64] __attribute__((aligned(32)));
      u32 D14[384] __attribute__((aligned(32)));
      u32 CGIV_0[64] __attribute__((aligned(32)));u32 CGIV_1[64] __attribute__((aligned(32)));u32 CGIV_2[64] __attribute__((aligned(32)));u32 CGIV_3[64] __attribute__((aligned(32)));u32 CGIV_4[64] __attribute__((aligned(32)));u32 CGIV_5[64] __attribute__((aligned(32)));
      u32 M54X_0[64] __attribute__((aligned(32)));u32 M54X_1[64] __attribute__((aligned(32)));u32 M54X_2[64] __attribute__((aligned(32)));u32 M54X_3[64] __attribute__((aligned(32)));u32 M54X_4[64] __attribute__((aligned(32)));u32 M54X_5[64] __attribute__((aligned(32)));
      u32 CH54B_0[64] __attribute__((aligned(32)));u32 CH54B_1[64] __attribute__((aligned(32)));u32 CH54B_2[64] __attribute__((aligned(32)));u32 CH54B_3[64] __attribute__((aligned(32)));u32 CH54B_4[64] __attribute__((aligned(32)));u32 CH54B_5[64] __attribute__((aligned(32)));
      u32 CH54X_0[64] __attribute__((aligned(32)));u32 CH54X_1[64] __attribute__((aligned(32)));u32 CH54X_2[64] __attribute__((aligned(32)));u32 CH54X_3[64] __attribute__((aligned(32)));u32 CH54X_4[64] __attribute__((aligned(32)));u32 CH54X_5[64] __attribute__((aligned(32)));
      u32 S6_0_0[64] __attribute__((aligned(32)));u32 S6_0_1[64] __attribute__((aligned(32)));u32 S6_0_2[64] __attribute__((aligned(32)));u32 S6_0_3[64] __attribute__((aligned(32)));u32 S6_0_4[64] __attribute__((aligned(32)));u32 S6_0_5[64] __attribute__((aligned(32)));
      u32 S6_1_0[64] __attribute__((aligned(32)));u32 S6_1_1[64] __attribute__((aligned(32)));u32 S6_1_2[64] __attribute__((aligned(32)));u32 S6_1_3[64] __attribute__((aligned(32)));u32 S6_1_4[64] __attribute__((aligned(32)));u32 S6_1_5[64] __attribute__((aligned(32)));
      u32 S6_2_0[64] __attribute__((aligned(32)));u32 S6_2_1[64] __attribute__((aligned(32)));u32 S6_2_2[64] __attribute__((aligned(32)));u32 S6_2_3[64] __attribute__((aligned(32)));u32 S6_2_4[64] __attribute__((aligned(32)));u32 S6_2_5[64] __attribute__((aligned(32)));
      u32 S6_3_0[64] __attribute__((aligned(32)));u32 S6_3_1[64] __attribute__((aligned(32)));u32 S6_3_2[64] __attribute__((aligned(32)));u32 S6_3_3[64] __attribute__((aligned(32)));u32 S6_3_4[64] __attribute__((aligned(32)));u32 S6_3_5[64] __attribute__((aligned(32)));
      u32 S6_4_0[64] __attribute__((aligned(32)));u32 S6_4_1[64] __attribute__((aligned(32)));u32 S6_4_2[64] __attribute__((aligned(32)));u32 S6_4_3[64] __attribute__((aligned(32)));u32 S6_4_4[64] __attribute__((aligned(32)));u32 S6_4_5[64] __attribute__((aligned(32)));
      u32 S6_5_0[64] __attribute__((aligned(32)));u32 S6_5_1[64] __attribute__((aligned(32)));u32 S6_5_2[64] __attribute__((aligned(32)));u32 S6_5_3[64] __attribute__((aligned(32)));u32 S6_5_4[64] __attribute__((aligned(32)));u32 S6_5_5[64] __attribute__((aligned(32)));
      u32 S6_6[384] __attribute__((aligned(32)));
      u32 S6_7[384] __attribute__((aligned(32)));
      u32 WL_6[384] __attribute__((aligned(32)));
      u32 WL_7[384] __attribute__((aligned(32)));
      u32 WL_8[384] __attribute__((aligned(32)));
      u32 WL_9_0[64] __attribute__((aligned(32)));u32 WL_9_1[64] __attribute__((aligned(32)));u32 WL_9_2[64] __attribute__((aligned(32)));u32 WL_9_3[64] __attribute__((aligned(32)));u32 WL_9_4[64] __attribute__((aligned(32)));u32 WL_9_5[64] __attribute__((aligned(32)));
      u32 WL_10[384] __attribute__((aligned(32)));
      u32 WL_11[384] __attribute__((aligned(32)));
      u32 WL_12[384] __attribute__((aligned(32)));
      u32 WL_13[384] __attribute__((aligned(32)));
      u32 WL_14_0[64] __attribute__((aligned(32)));u32 WL_14_1[64] __attribute__((aligned(32)));u32 WL_14_2[64] __attribute__((aligned(32)));u32 WL_14_3[64] __attribute__((aligned(32)));u32 WL_14_4[64] __attribute__((aligned(32)));u32 WL_14_5[64] __attribute__((aligned(32)));
      u32 WL_15[384] __attribute__((aligned(32)));
      u32 W16_0[64] __attribute__((aligned(32)));u32 W16_1[64] __attribute__((aligned(32)));u32 W16_2[64] __attribute__((aligned(32)));u32 W16_3[64] __attribute__((aligned(32)));u32 W16_4[64] __attribute__((aligned(32)));u32 W16_5[64] __attribute__((aligned(32)));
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
#define g_b_C7B(B,S) g_arena.p12.c.C7B_##B[(S)]
#define g_c_C7B_AT(CI) (*g_b_C7B_ptr(CI))
#define g_b_DW7(B,S) g_arena.p12.c.DW7_##B[(S)]
#define g_c_DW7_AT(CI) (*g_b_DW7_ptr(CI))
#define g_b_C6B(B,S) g_arena.p12.c.C6B_##B[(S)]
#define g_c_C6B_AT(CI) (*g_b_C6B_ptr(CI))
#define g_c_D14 g_arena.p12.c.D14
#define g_b_CGIV(B,S) g_arena.p12.c.CGIV_##B[(S)]
#define g_c_CGIV_AT(CI) (*g_b_CGIV_ptr(CI))
#define g_b_M54X(B,S) g_arena.p12.c.M54X_##B[(S)]
#define g_c_M54X_AT(CI) (*g_b_M54X_ptr(CI))
#define g_b_CH54B(B,S) g_arena.p12.c.CH54B_##B[(S)]
#define g_c_CH54B_AT(CI) (*g_b_CH54B_ptr(CI))
#define g_b_CH54X(B,S) g_arena.p12.c.CH54X_##B[(S)]
#define g_c_CH54X_AT(CI) (*g_b_CH54X_ptr(CI))
#define g_b_S6_0(B,S) g_arena.p12.c.S6_0_##B[(S)]
#define g_c_S6_0_AT(CI) (*g_b_S6_0_ptr(CI))
#define g_b_S6_1(B,S) g_arena.p12.c.S6_1_##B[(S)]
#define g_c_S6_1_AT(CI) (*g_b_S6_1_ptr(CI))
#define g_b_S6_2(B,S) g_arena.p12.c.S6_2_##B[(S)]
#define g_c_S6_2_AT(CI) (*g_b_S6_2_ptr(CI))
#define g_b_S6_3(B,S) g_arena.p12.c.S6_3_##B[(S)]
#define g_c_S6_3_AT(CI) (*g_b_S6_3_ptr(CI))
#define g_b_S6_4(B,S) g_arena.p12.c.S6_4_##B[(S)]
#define g_c_S6_4_AT(CI) (*g_b_S6_4_ptr(CI))
#define g_b_S6_5(B,S) g_arena.p12.c.S6_5_##B[(S)]
#define g_c_S6_5_AT(CI) (*g_b_S6_5_ptr(CI))
#define g_c_S6_6 g_arena.p12.c.S6_6
#define g_c_S6_7 g_arena.p12.c.S6_7
#define g_c_WL_6 g_arena.p12.c.WL_6
#define g_c_WL_7 g_arena.p12.c.WL_7
#define g_c_WL_8 g_arena.p12.c.WL_8
#define g_b_WL_9(B,S) g_arena.p12.c.WL_9_##B[(S)]
#define g_c_WL_9_AT(CI) (*g_b_WL_9_ptr(CI))
#define g_c_WL_10 g_arena.p12.c.WL_10
#define g_c_WL_11 g_arena.p12.c.WL_11
#define g_c_WL_12 g_arena.p12.c.WL_12
#define g_c_WL_13 g_arena.p12.c.WL_13
#define g_b_WL_14(B,S) g_arena.p12.c.WL_14_##B[(S)]
#define g_c_WL_14_AT(CI) (*g_b_WL_14_ptr(CI))
#define g_c_WL_15 g_arena.p12.c.WL_15
#define g_b_W16(B,S) g_arena.p12.c.W16_##B[(S)]
#define g_c_W16_AT(CI) (*g_b_W16_ptr(CI))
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
static inline __attribute__((always_inline)) u32 *g_b_CGIV_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_CGIV(0,sh);case 1u:return &g_b_CGIV(1,sh);case 2u:return &g_b_CGIV(2,sh);case 3u:return &g_b_CGIV(3,sh);case 4u:return &g_b_CGIV(4,sh);case 5u:return &g_b_CGIV(5,sh);default:return &g_b_CGIV(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_M54X_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_M54X(0,sh);case 1u:return &g_b_M54X(1,sh);case 2u:return &g_b_M54X(2,sh);case 3u:return &g_b_M54X(3,sh);case 4u:return &g_b_M54X(4,sh);case 5u:return &g_b_M54X(5,sh);default:return &g_b_M54X(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_CH54B_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_CH54B(0,sh);case 1u:return &g_b_CH54B(1,sh);case 2u:return &g_b_CH54B(2,sh);case 3u:return &g_b_CH54B(3,sh);case 4u:return &g_b_CH54B(4,sh);case 5u:return &g_b_CH54B(5,sh);default:return &g_b_CH54B(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_CH54X_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_CH54X(0,sh);case 1u:return &g_b_CH54X(1,sh);case 2u:return &g_b_CH54X(2,sh);case 3u:return &g_b_CH54X(3,sh);case 4u:return &g_b_CH54X(4,sh);case 5u:return &g_b_CH54X(5,sh);default:return &g_b_CH54X(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_C6B_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_C6B(0,sh);case 1u:return &g_b_C6B(1,sh);case 2u:return &g_b_C6B(2,sh);case 3u:return &g_b_C6B(3,sh);case 4u:return &g_b_C6B(4,sh);case 5u:return &g_b_C6B(5,sh);default:return &g_b_C6B(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_C7B_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_C7B(0,sh);case 1u:return &g_b_C7B(1,sh);case 2u:return &g_b_C7B(2,sh);case 3u:return &g_b_C7B(3,sh);case 4u:return &g_b_C7B(4,sh);case 5u:return &g_b_C7B(5,sh);default:return &g_b_C7B(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_DW7_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_DW7(0,sh);case 1u:return &g_b_DW7(1,sh);case 2u:return &g_b_DW7(2,sh);case 3u:return &g_b_DW7(3,sh);case 4u:return &g_b_DW7(4,sh);case 5u:return &g_b_DW7(5,sh);default:return &g_b_DW7(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_S6_0_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_S6_0(0,sh);case 1u:return &g_b_S6_0(1,sh);case 2u:return &g_b_S6_0(2,sh);case 3u:return &g_b_S6_0(3,sh);case 4u:return &g_b_S6_0(4,sh);case 5u:return &g_b_S6_0(5,sh);default:return &g_b_S6_0(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_S6_1_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_S6_1(0,sh);case 1u:return &g_b_S6_1(1,sh);case 2u:return &g_b_S6_1(2,sh);case 3u:return &g_b_S6_1(3,sh);case 4u:return &g_b_S6_1(4,sh);case 5u:return &g_b_S6_1(5,sh);default:return &g_b_S6_1(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_S6_2_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_S6_2(0,sh);case 1u:return &g_b_S6_2(1,sh);case 2u:return &g_b_S6_2(2,sh);case 3u:return &g_b_S6_2(3,sh);case 4u:return &g_b_S6_2(4,sh);case 5u:return &g_b_S6_2(5,sh);default:return &g_b_S6_2(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_S6_3_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_S6_3(0,sh);case 1u:return &g_b_S6_3(1,sh);case 2u:return &g_b_S6_3(2,sh);case 3u:return &g_b_S6_3(3,sh);case 4u:return &g_b_S6_3(4,sh);case 5u:return &g_b_S6_3(5,sh);default:return &g_b_S6_3(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_S6_4_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_S6_4(0,sh);case 1u:return &g_b_S6_4(1,sh);case 2u:return &g_b_S6_4(2,sh);case 3u:return &g_b_S6_4(3,sh);case 4u:return &g_b_S6_4(4,sh);case 5u:return &g_b_S6_4(5,sh);default:return &g_b_S6_4(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_S6_5_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_S6_5(0,sh);case 1u:return &g_b_S6_5(1,sh);case 2u:return &g_b_S6_5(2,sh);case 3u:return &g_b_S6_5(3,sh);case 4u:return &g_b_S6_5(4,sh);case 5u:return &g_b_S6_5(5,sh);default:return &g_b_S6_5(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_WL_14_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_WL_14(0,sh);case 1u:return &g_b_WL_14(1,sh);case 2u:return &g_b_WL_14(2,sh);case 3u:return &g_b_WL_14(3,sh);case 4u:return &g_b_WL_14(4,sh);case 5u:return &g_b_WL_14(5,sh);default:return &g_b_WL_14(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_WL_9_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_WL_9(0,sh);case 1u:return &g_b_WL_9(1,sh);case 2u:return &g_b_WL_9(2,sh);case 3u:return &g_b_WL_9(3,sh);case 4u:return &g_b_WL_9(4,sh);case 5u:return &g_b_WL_9(5,sh);default:return &g_b_WL_9(0,0u);}}
static inline __attribute__((always_inline)) u32 *g_b_W16_ptr(u32 ci){u32 sh=ci&63u;switch(ci>>6u){case 0u:return &g_b_W16(0,sh);case 1u:return &g_b_W16(1,sh);case 2u:return &g_b_W16(2,sh);case 3u:return &g_b_W16(3,sh);case 4u:return &g_b_W16(4,sh);case 5u:return &g_b_W16(5,sh);default:return &g_b_W16(0,0u);}}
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
u32 ci=g_ncores++;g_c_KEY[ci]=key;g_c_C7B_AT(ci)=c7_base;g_c_DW7_AT(ci)=dW7;g_c_C6B_AT(ci)=(c6_base+1u)+(a5&a4);g_c_D14[ci]=d14_v;g_c_CGIV_AT(ci)=cg_iv;g_c_M54X_AT(ci)=a5^a4;g_c_CH54B_AT(ci)=~(S6[4]&S6[5]);g_c_CH54X_AT(ci)=~S6[4];g_c_S6_0_AT(ci)=S6[0];g_c_S6_1_AT(ci)=S6[1];g_c_S6_2_AT(ci)=S6[2];g_c_S6_3_AT(ci)=S6[3];g_c_S6_4_AT(ci)=S6[4];g_c_S6_5_AT(ci)=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];
g_c_WL_6[ci]=WL[6];g_c_WL_7[ci]=WL[7];g_c_WL_8[ci]=WL[8];g_c_WL_9_AT(ci)=WL[9];g_c_WL_10[ci]=WL[10];g_c_WL_11[ci]=WL[11];g_c_WL_12[ci]=WL[12];g_c_WL_13[ci]=WL[13];g_c_WL_14_AT(ci)=WL[14];g_c_WL_15[ci]=WL[15];g_c_W16_AT(ci)=sv.w16;g_c_WR_8[ci]=WR[8];g_c_WR_9[ci]=WR[9];g_c_WR_10[ci]=WR[10];g_c_L17_0[ci]=vc.L17[0];g_c_L17_1[ci]=vc.L17[1];g_c_L17_2[ci]=vc.L17[2];g_c_L17_3[ci]=vc.L17[3];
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

static inline u32 f6w_bit_w_end0(u32 bit,u32 a3,u32 nb42,u32 a42,u32 cg,     u32 mx,u32 ncb,u32 cx,u32 c6e,u32 *sgc,u32 *k1,u32 *k2,u32 *rc){     u32 ab=(a42>>bit)&1u,cb=(cg>>bit)&1u;     u32 t=ab^cb,sg=t^*sgc;     u32 mj=((mx>>bit)&1u)&((a3>>bit)&1u);     u32 nc=((ncb>>bit)&1u)^(((cx>>bit)&1u)&sg);     u32 c6=(c6e>>bit)&1u,n4=(nb42>>bit)&1u;     u32 t1=c6^n4,s1=t1^mj,t2=s1^nc,s2=t2^*k1;     u32 t3=s2^*k2,wb=t3^*rc;     if(!wb){         u32 sgco=*sgc,k1o=*k1,k2o=*k2;         *sgc=(ab&cb)|(t&sgco);         *k1=(c6&n4)|(t1&mj);         *k2=(s1&nc)|(t2&k1o);         *rc=s2|k2o;     }     return wb; }  static inline u32 f6w_bit_w_end1(u32 bit,u32 a3,u32 nb42,u32 a42,u32 cg,     u32 mx,u32 ncb,u32 cx,u32 c6e,u32 *sgc,u32 *k1,u32 *k2,u32 *rc){     u32 ab=(a42>>bit)&1u,cb=(cg>>bit)&1u;     u32 t=ab^cb,sg=t^*sgc;     u32 mj=((mx>>bit)&1u)&((a3>>bit)&1u);     u32 nc=((ncb>>bit)&1u)^(((cx>>bit)&1u)&sg);     u32 c6=(c6e>>bit)&1u,n4=(nb42>>bit)&1u;     u32 t1=c6^n4,s1=t1^mj,t2=s1^nc,s2=t2^*k1;     u32 t3=s2^*k2,wb=t3^*rc;     if(wb){         u32 sgco=*sgc,k1o=*k1,k2o=*k2;         *sgc=(ab&cb)|(t&sgco);         *k1=(c6&n4)|(t1&mj);         *k2=(s1&nc)|(t2&k1o);         *rc=s2&k2o;     }     return wb; }  static inline u32 bool_f6_7ee0_w5_s0(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 *cs_o) {
    u32 sgc=0u, k1=0u, k2=0u, rc=0u;
    (void)f6w_bit_nw(0u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(1u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(2u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(3u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w4=f6w_bit_w_end0(4u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return (w4^1u)&1u;
}
static inline u32 bool_f6_7ee0_w5_s1(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    u32 w5=f6w_bit_w_end1(5u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return w5&1u;
}
static inline u32 bool_f6_7ee0_w5_s2(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(6u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(7u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w8=f6w_bit_w_end0(8u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return (w8^1u)&1u;
}
static inline u32 bool_f6_7ee0_w5_s3(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    u32 w9=f6w_bit_w_end1(9u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    *cs_o=sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
    return w9&1u;
}
static inline u32 bool_f6_7ee0_w5_s4(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs, u32 *cs_o) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(10u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w11=f6w_bit_w_end1(11u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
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
typedef struct{u32 p,cs;} f6stage_t;
/* Last tested bit needs its sum only; no carry is consumed after bit 16. */
static inline u32 f6w_bit_w_last(u32 b,u32 a3,u32 nb42,u32 a42,u32 cg,
                                u32 mx,u32 ncb,u32 cx,u32 c6e,
                                u32 sgc,u32 k1,u32 k2,u32 rc){
    u32 ab=(a42>>b)&1u, cb=(cg>>b)&1u, sg=ab^cb^sgc;
    u32 mj=((mx>>b)&1u)&((a3>>b)&1u);
    u32 nc=((ncb>>b)&1u)^(((cx>>b)&1u)&sg);
    u32 c6=(c6e>>b)&1u, n4=(nb42>>b)&1u;
    return (c6^n4)^mj^nc^k1^k2^rc;
}
static inline f6stage_t bool_f6_7ee0_w5_s0_ssa(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e) {
    u32 sgc=0u, k1=0u, k2=0u, rc=0u;
    (void)f6w_bit_nw(0u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(1u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(2u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(3u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w4=f6w_bit_w_end0(4u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return (f6stage_t){(w4^1u)&1u,sgc|(k1<<1u)|(k2<<2u)|(rc<<3u)};
}
static inline f6stage_t bool_f6_7ee0_w5_s1_ssa(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    u32 w5=f6w_bit_w_end1(5u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return (f6stage_t){w5&1u,sgc|(k1<<1u)|(k2<<2u)|(rc<<3u)};
}
static inline f6stage_t bool_f6_7ee0_w5_s2_ssa(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(6u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(7u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w8=f6w_bit_w_end0(8u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return (f6stage_t){(w8^1u)&1u,sgc|(k1<<1u)|(k2<<2u)|(rc<<3u)};
}
static inline f6stage_t bool_f6_7ee0_w5_s3_ssa(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    u32 w9=f6w_bit_w_end1(9u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return (f6stage_t){w9&1u,sgc|(k1<<1u)|(k2<<2u)|(rc<<3u)};
}
static inline f6stage_t bool_f6_7ee0_w5_s4_ssa(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(10u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w11=f6w_bit_w_end1(11u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return (f6stage_t){w11&1u,sgc|(k1<<1u)|(k2<<2u)|(rc<<3u)};
}
static inline f6stage_t bool_f6_7ee0_w5_s5_ssa(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(12u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(13u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(14u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(15u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    u32 w16=f6w_bit_w_last(16u,a3,nb42,a42,cg,mx,ncb,cx,c6e,sgc,k1,k2,rc);
    return (f6stage_t){(w16^1u)&1u,0u};
}
typedef u32 f6pending_t;
static inline f6pending_t f6w_bit_pending(u32 bit,u32 a3,u32 nb42,u32 a42,u32 cg,
    u32 mx,u32 ncb,u32 cx,u32 c6e,u32 sgco,u32 k1o,u32 k2o,u32 rco,u32 want){
    u32 ab=(a42>>bit)&1u,cb=(cg>>bit)&1u,t=ab^cb,sg=t^sgco;
    u32 mj=((mx>>bit)&1u)&((a3>>bit)&1u);
    u32 nc=((ncb>>bit)&1u)^(((cx>>bit)&1u)&sg);
    u32 c6=(c6e>>bit)&1u,n4=(nb42>>bit)&1u;
    u32 t1=c6^n4,s1=t1^mj,t2=s1^nc,s2=t2^k1o;
    u32 wb=(s2^k2o)^rco;
    return (((wb^want^1u)&1u)<<0u)|((ab)<<1u)|((cb)<<2u)|((t)<<3u)|((mj)<<4u)|((nc)<<5u)|((c6)<<6u)|((n4)<<7u)|((t1)<<8u)|((s1)<<9u)|((t2)<<10u)|((s2)<<11u)|((sgco)<<12u)|((k1o)<<13u)|((k2o)<<14u);
}
static inline u32 f6p_finish(f6pending_t q,u32 want){
    u32 sgc=(((q>>1u)&1u)&((q>>2u)&1u))|(((q>>3u)&1u)&((q>>12u)&1u));
    u32 k1=(((q>>6u)&1u)&((q>>7u)&1u))|(((q>>8u)&1u)&((q>>4u)&1u));
    u32 k2=(((q>>9u)&1u)&((q>>5u)&1u))|(((q>>10u)&1u)&((q>>13u)&1u));
    u32 rc=want?(((q>>11u)&1u)&((q>>14u)&1u)):(((q>>11u)&1u)|((q>>14u)&1u));
    return sgc|(k1<<1u)|(k2<<2u)|(rc<<3u);
}
static inline f6pending_t f6p_s0(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e) {
    u32 sgc=0u, k1=0u, k2=0u, rc=0u;
    (void)f6w_bit_nw(0u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(1u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(2u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(3u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return f6w_bit_pending(4u,a3,nb42,a42,cg,mx,ncb,cx,c6e,sgc,k1,k2,rc,0u);
}
static inline f6pending_t f6p_s1(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    return f6w_bit_pending(5u,a3,nb42,a42,cg,mx,ncb,cx,c6e,sgc,k1,k2,rc,1u);
}
static inline f6pending_t f6p_s2(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(6u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    (void)f6w_bit_nw(7u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return f6w_bit_pending(8u,a3,nb42,a42,cg,mx,ncb,cx,c6e,sgc,k1,k2,rc,0u);
}
static inline f6pending_t f6p_s3(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    return f6w_bit_pending(9u,a3,nb42,a42,cg,mx,ncb,cx,c6e,sgc,k1,k2,rc,1u);
}
static inline f6pending_t f6p_s4(u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 cs) {
    u32 sgc=cs&1u, k1=(cs>>1u)&1u, k2=(cs>>2u)&1u, rc=(cs>>3u)&1u;
    (void)f6w_bit_nw(10u,a3,nb42,a42,cg,mx,ncb,cx,c6e,&sgc,&k1,&k2,&rc);
    return f6w_bit_pending(11u,a3,nb42,a42,cg,mx,ncb,cx,c6e,sgc,k1,k2,rc,1u);
}
typedef struct{state8_t s;u32 wr;}rb_p2_t;
LOCAL_NOINLINE rb_p2_t v42_rb_p2(state8_t s,u32 k,u32 tgt){
u32 a=s.w[0],b=s.w[1],c=s.w[2],d=s.w[3],e=s.w[4],f=s.w[5],g=s.w[6],h=s.w[7];
u32 t2=S0(a)+MAJ(a,b,c),t1=tgt-t2,wr=t1-h-S1(e)-CH(e,f,g)-k;
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,k);rb_p2_t r={{{a,b,c,d,e,f,g,h}},wr};return r;}
LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core,u32 ci){
  if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
  g_macro_n_w16++;
  u32 s6_0=g_c_S6_0_AT(ci),s6_1=g_c_S6_1_AT(ci),s6_2=g_c_S6_2_AT(ci),s6_3=g_c_S6_3_AT(ci);
  u32 s6_4=g_c_S6_4_AT(ci),s6_5=g_c_S6_5_AT(ci),s6_6=g_c_S6_6[ci],s6_7=g_c_S6_7[ci];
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
  u32 dw7_c=g_c_DW7_AT(ci),t7_c=R42_T7_WT1(bf_c&3u);
  if(((w6p>>5u)&1u)!=1u||ds0_add(w6p,d6_c)!=(0u-d14_c)||ds0_add(w7p,dw7_c)!=t7_c)return 0u;
  ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+dw7_c;
  ml.w[8]=g_c_WL_8[ci];mr.w[8]=g_c_WR_8[ci];ml.w[9]=g_c_WL_9_AT(ci);mr.w[9]=g_c_WR_9[ci];
  ml.w[10]=g_c_WL_10[ci];mr.w[10]=g_c_WR_10[ci];
  u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
  ml.w[11]=g_c_WL_11[ci];mr.w[11]=ml.w[11]+dw11_k;
  ml.w[12]=g_c_WL_12[ci];mr.w[12]=ml.w[12]+R42_DW12;
  u32 d13_id=(u32)g_c_D13_ID[ci],d13_v=g_pp_d13[d13_id];
  ml.w[13]=g_c_WL_13[ci];mr.w[13]=ml.w[13]+d13_v;
  ml.w[14]=g_c_WL_14_AT(ci);mr.w[14]=ml.w[14]+d14_c;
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
LOCAL_NOINLINE u32 confirm_candidate_r42_b0(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_b_S6_0(0,ci&63u),a8=g_b_S6_1(0,ci&63u),a7=g_b_S6_2(0,ci&63u),a6=g_b_S6_3(0,ci&63u);
  u32 a5=g_b_S6_4(0,ci&63u)-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_b_S6_5(0,ci&63u)-a8+S0(a7)+MAJ(a7,a6,a5);
  state8_t _ss=cv1;blk16_t ml;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_b_WL_14(0,ci&63u))+g_b_WL_9(0,ci&63u)+s0(ml.w[1])+ml.w[0],w16_core=g_b_W16(0,ci&63u);
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 confirm_candidate_r42_b1(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_b_S6_0(1,ci&63u),a8=g_b_S6_1(1,ci&63u),a7=g_b_S6_2(1,ci&63u),a6=g_b_S6_3(1,ci&63u);
  u32 a5=g_b_S6_4(1,ci&63u)-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_b_S6_5(1,ci&63u)-a8+S0(a7)+MAJ(a7,a6,a5);
  state8_t _ss=cv1;blk16_t ml;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_b_WL_14(1,ci&63u))+g_b_WL_9(1,ci&63u)+s0(ml.w[1])+ml.w[0],w16_core=g_b_W16(1,ci&63u);
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 confirm_candidate_r42_b2(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_b_S6_0(2,ci&63u),a8=g_b_S6_1(2,ci&63u),a7=g_b_S6_2(2,ci&63u),a6=g_b_S6_3(2,ci&63u);
  u32 a5=g_b_S6_4(2,ci&63u)-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_b_S6_5(2,ci&63u)-a8+S0(a7)+MAJ(a7,a6,a5);
  state8_t _ss=cv1;blk16_t ml;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_b_WL_14(2,ci&63u))+g_b_WL_9(2,ci&63u)+s0(ml.w[1])+ml.w[0],w16_core=g_b_W16(2,ci&63u);
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 confirm_candidate_r42_b3(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_b_S6_0(3,ci&63u),a8=g_b_S6_1(3,ci&63u),a7=g_b_S6_2(3,ci&63u),a6=g_b_S6_3(3,ci&63u);
  u32 a5=g_b_S6_4(3,ci&63u)-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_b_S6_5(3,ci&63u)-a8+S0(a7)+MAJ(a7,a6,a5);
  state8_t _ss=cv1;blk16_t ml;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_b_WL_14(3,ci&63u))+g_b_WL_9(3,ci&63u)+s0(ml.w[1])+ml.w[0],w16_core=g_b_W16(3,ci&63u);
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 confirm_candidate_r42_b4(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_b_S6_0(4,ci&63u),a8=g_b_S6_1(4,ci&63u),a7=g_b_S6_2(4,ci&63u),a6=g_b_S6_3(4,ci&63u);
  u32 a5=g_b_S6_4(4,ci&63u)-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_b_S6_5(4,ci&63u)-a8+S0(a7)+MAJ(a7,a6,a5);
  state8_t _ss=cv1;blk16_t ml;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_b_WL_14(4,ci&63u))+g_b_WL_9(4,ci&63u)+s0(ml.w[1])+ml.w[0],w16_core=g_b_W16(4,ci&63u);
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 confirm_candidate_r42_b5(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_b_S6_0(5,ci&63u),a8=g_b_S6_1(5,ci&63u),a7=g_b_S6_2(5,ci&63u),a6=g_b_S6_3(5,ci&63u);
  u32 a5=g_b_S6_4(5,ci&63u)-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_b_S6_5(5,ci&63u)-a8+S0(a7)+MAJ(a7,a6,a5);
  state8_t _ss=cv1;blk16_t ml;
#define _RB(rk,kval,tgt) do{rb_p2_t _q=v42_rb_p2(_ss,(kval),(tgt));_ss=_q.s;ml.w[(rk)]=_q.wr;}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_b_WL_14(5,ci&63u))+g_b_WL_9(5,ci&63u)+s0(ml.w[1])+ml.w[0],w16_core=g_b_W16(5,ci&63u);
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}
LOCAL_NOINLINE u32 check_w7_hit_r42_b0(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 sh){u32 ci=(0u<<6u)|sh;
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_b_CGIV(0,sh),maj_f=g_b_M54X(0,sh)&a3;
    u32 ch_f=(~g_b_CH54B(0,sh))^(g_b_CH54X(0,sh)&sg_f);
    u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
    (void)b0_w;(void)b1_w;
    u32 w6p=(g_b_C6B(0,sh)-1u)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_b_C7B(0,sh)-a42,dw7_w=g_b_DW7(0,sh),t7_w=R42_T7_WT1(bf_w&3u);
    if(((w6p>>5u)&1u)==1u&&ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
      g_macro_n_f67++;
      state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
      cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
      b0.w[15]=w15;if(confirm_candidate_r42_b0(b0,cv1,ci))return 1u;}}return 0u;}
LOCAL_NOINLINE u32 check_w7_hit_r42_b1(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 sh){u32 ci=(1u<<6u)|sh;
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_b_CGIV(1,sh),maj_f=g_b_M54X(1,sh)&a3;
    u32 ch_f=(~g_b_CH54B(1,sh))^(g_b_CH54X(1,sh)&sg_f);
    u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
    (void)b0_w;(void)b1_w;
    u32 w6p=(g_b_C6B(1,sh)-1u)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_b_C7B(1,sh)-a42,dw7_w=g_b_DW7(1,sh),t7_w=R42_T7_WT1(bf_w&3u);
    if(((w6p>>5u)&1u)==1u&&ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
      g_macro_n_f67++;
      state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
      cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
      b0.w[15]=w15;if(confirm_candidate_r42_b1(b0,cv1,ci))return 1u;}}return 0u;}
LOCAL_NOINLINE u32 check_w7_hit_r42_b2(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 sh){u32 ci=(2u<<6u)|sh;
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_b_CGIV(2,sh),maj_f=g_b_M54X(2,sh)&a3;
    u32 ch_f=(~g_b_CH54B(2,sh))^(g_b_CH54X(2,sh)&sg_f);
    u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
    (void)b0_w;(void)b1_w;
    u32 w6p=(g_b_C6B(2,sh)-1u)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_b_C7B(2,sh)-a42,dw7_w=g_b_DW7(2,sh),t7_w=R42_T7_WT1(bf_w&3u);
    if(((w6p>>5u)&1u)==1u&&ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
      g_macro_n_f67++;
      state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
      cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
      b0.w[15]=w15;if(confirm_candidate_r42_b2(b0,cv1,ci))return 1u;}}return 0u;}
LOCAL_NOINLINE u32 check_w7_hit_r42_b3(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 sh){u32 ci=(3u<<6u)|sh;
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_b_CGIV(3,sh),maj_f=g_b_M54X(3,sh)&a3;
    u32 ch_f=(~g_b_CH54B(3,sh))^(g_b_CH54X(3,sh)&sg_f);
    u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
    (void)b0_w;(void)b1_w;
    u32 w6p=(g_b_C6B(3,sh)-1u)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_b_C7B(3,sh)-a42,dw7_w=g_b_DW7(3,sh),t7_w=R42_T7_WT1(bf_w&3u);
    if(((w6p>>5u)&1u)==1u&&ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
      g_macro_n_f67++;
      state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
      cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
      b0.w[15]=w15;if(confirm_candidate_r42_b3(b0,cv1,ci))return 1u;}}return 0u;}
LOCAL_NOINLINE u32 check_w7_hit_r42_b4(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 sh){u32 ci=(4u<<6u)|sh;
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_b_CGIV(4,sh),maj_f=g_b_M54X(4,sh)&a3;
    u32 ch_f=(~g_b_CH54B(4,sh))^(g_b_CH54X(4,sh)&sg_f);
    u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
    (void)b0_w;(void)b1_w;
    u32 w6p=(g_b_C6B(4,sh)-1u)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_b_C7B(4,sh)-a42,dw7_w=g_b_DW7(4,sh),t7_w=R42_T7_WT1(bf_w&3u);
    if(((w6p>>5u)&1u)==1u&&ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
      g_macro_n_f67++;
      state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
      cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
      b0.w[15]=w15;if(confirm_candidate_r42_b4(b0,cv1,ci))return 1u;}}return 0u;}
LOCAL_NOINLINE u32 check_w7_hit_r42_b5(blk16_t b0,u32 w15,u32 a42,u32 b42,u32 c42,u32 d42,u32 e42,u32 f42,u32 g42,u32 h42,u32 sh){u32 ci=(5u<<6u)|sh;
  if(ci<g_ncores&&g_macro_n_w7<R42_CAP_W7_MACRO){
    g_macro_n_w7++;g_macro_w7_open=(u32)(g_macro_n_w7<R42_CAP_W7_MACRO);
    u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_b_CGIV(5,sh),maj_f=g_b_M54X(5,sh)&a3;
    u32 ch_f=(~g_b_CH54B(5,sh))^(g_b_CH54X(5,sh)&sg_f);
    u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
    (void)b0_w;(void)b1_w;
    u32 w6p=(g_b_C6B(5,sh)-1u)-b42+maj_f-ch_f,d6_w=R42_DW6;
    u32 w7p=g_b_C7B(5,sh)-a42,dw7_w=g_b_DW7(5,sh),t7_w=R42_T7_WT1(bf_w&3u);
    if(((w6p>>5u)&1u)==1u&&ds0_add(w6p,d6_w)==(0u-d14_w)&&ds0_add(w7p,dw7_w)==t7_w&&g_macro_n_f67<R42_CAP_F67_MACRO){
      g_macro_n_f67++;
      state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
      cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
      b0.w[15]=w15;if(confirm_candidate_r42_b5(b0,cv1,ci))return 1u;}}return 0u;}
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
#define _STG(i,s) {if(_B##s(_lv)&&wo){u32 _b0=_B##s(_b0m),_b1=_B##s(_b1m);(void)_f9m;u32 _d14=g_c_D14[i];u32 _cg=g_c_CGIV_AT(i),_mx=g_c_M54X_AT(i),_ncb=~g_c_CH54B_AT(i),_cx=g_c_CH54X_AT(i);u32 _c6e=g_c_C6B_AT(i);const f6pending_t _r0=f6p_s0(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e);if((_r0&1u)){_p0|=_M##s;if(g_macro_s2_open){u32 _cs0=f6p_finish(_r0,0u);const f6pending_t _r1=f6p_s1(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs0);if((_r1&1u)){_p1|=_M##s;if(g_macro_s3_open){u32 _cs1=f6p_finish(_r1,1u);const f6pending_t _r2=f6p_s2(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs1);if((_r2&1u)){_p2|=_M##s;if(g_macro_s4_open){u32 _cs2=f6p_finish(_r2,0u);const f6pending_t _r3=f6p_s3(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs2);if((_r3&1u)){_p3|=_M##s;if(g_macro_s5_open){u32 _cs3=f6p_finish(_r3,1u);const f6pending_t _r4=f6p_s4(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs3);if((_r4&1u)){_p4|=_M##s;if(g_macro_s6_open){u32 _cs4=f6p_finish(_r4,1u);const f6stage_t _r5=bool_f6_7ee0_w5_s5_ssa(a3,nb42,a42,_cg,_mx,_ncb,_cx,_c6e,_cs4);if(_r5.p){_p5|=_M##s;u32 _sg=a42+_cg,_mj=_mx&a3,_ch=_ncb^(_cx&_sg);u32 _w6p=_c6e+nb42+_mj-_ch,_w7p=g_c_C7B_AT(i)-a42;u32 _t7=R42_T7_WT1(_b0|(_b1<<1u));if(ds0_add(_w6p,R42_DW6)==(0u-_d14)&&ds0_add(_w7p,g_c_DW7_AT(i))==_t7){_ht|=_M##s;}}}}}}}}}}}}}}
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
        {u64 m=hit[0];while(m&&g_macro_w7_open){u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42_b0(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}}{u64 m=hit[1];while(m&&g_macro_w7_open){u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42_b1(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}}{u64 m=hit[2];while(m&&g_macro_w7_open){u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42_b2(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}}{u64 m=hit[3];while(m&&g_macro_w7_open){u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42_b3(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}}{u64 m=hit[4];while(m&&g_macro_w7_open){u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42_b4(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}}{u64 m=hit[5];while(m&&g_macro_w7_open){u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42_b5(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}}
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
      (void)b0;(void)b1;(void)f9;(void)f11;(void)f6;
      const f6stage_t r0=bool_f6_7ee0_w5_s0_ssa(st,acc,su,au,st,acc,u,sa);
      const f6stage_t r1=bool_f6_7ee0_w5_s1_ssa(st,acc,su,au,st,acc,u,sa,r0.cs);
      const f6stage_t r2=bool_f6_7ee0_w5_s2_ssa(st,acc,su,au,st,acc,u,sa,r1.cs);
      const f6stage_t r3=bool_f6_7ee0_w5_s3_ssa(st,acc,su,au,st,acc,u,sa,r2.cs);
      const f6stage_t r4=bool_f6_7ee0_w5_s4_ssa(st,acc,su,au,st,acc,u,sa,r3.cs);
      const f6stage_t r5=bool_f6_7ee0_w5_s5_ssa(st,acc,su,au,st,acc,u,sa,r4.cs);
      acc+=(r0.p&r1.p&r2.p&r3.p&r4.p&r5.p);u++;}while(u<33024u);
    br++;}while(br<32u);
  u32 arm=0u;do{st^=arm*0x9e3779b9u;u32 ci=0u;do{u32 h1=0u;do{u32 h0=0u;do{
    st^=st<<13u;st^=st>>17u;st^=st<<5u;
    u32 aL=g_pp_A_top+ci,bL=st,cL=h1,dL=h0,eL=g_pp_E_top,fL=st^ci,gL=h1^h0,hL=acc;
    u32 aR=aL,bR=bL,cR=cL,dR=dL,eR=eL^g_pp_core_de18,fR=fL,gR=gL,hR=hL,wl=st+h0,wr=wl^0x80000000u,rn=0u;
    do{wl=s1(wl)+s0(bL)+cL+rn;wr=s1(wr)+s0(bR)+cR+rn;
      u32 t1L=hL+S1(eL)+CH(eL,fL,gL)+wl,t2L=S0(aL)+MAJ(aL,bL,cL);hL=gL;gL=fL;fL=eL;eL=dL+t1L;dL=cL;cL=bL;bL=aL;aL=t1L+t2L;
      u32 t1R=hR+S1(eR)+CH(eR,fR,gR)+wr,t2R=S0(aR)+MAJ(aR,bR,cR);hR=gR;gR=fR;fR=eR;eR=dR+t1R;dR=cR;cR=bR;bR=aR;aR=t1R+t2R;
      rn++;}while(rn<25u);
    acc+=(u32)((aL==aR)&(eL==eR));h0++;}while(h0<1048576u);h1++;}while(h1<131072u);ci++;}while(ci<288u);arm++;}while(arm<2u);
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


## C14 bank16 source and conservative caps-v7 recharge

Each of 16 fields has six named `u32[64]` banks; C15 charges their variable-index reads at one shared W7/candidate union cap per field. The P2 `_STG` stage sweep uses literal indices; these accesses require fixed wiring, not variable-index memory selection, and its other logic remains in the existing P2 charge. Original P1 writes and guarded ab9 reads remain charged; selector/frame bounds follow.

| Memory row | Region | Count bound | Cap | Gates per macro or P1 instance |
|---|---|---:|---:|---:|
|`p2_mem_r32_ab6_CGIV` read; `p1_mem_w32_ab6_CGIV` write|six u32[64] regions `g_arena.p12.c.CGIV_0`, `g_arena.p12.c.CGIV_1`, `g_arena.p12.c.CGIV_2`, `g_arena.p12.c.CGIV_3`, `g_arena.p12.c.CGIV_4`, `g_arena.p12.c.CGIV_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_M54X` read; `p1_mem_w32_ab6_M54X` write|six u32[64] regions `g_arena.p12.c.M54X_0`, `g_arena.p12.c.M54X_1`, `g_arena.p12.c.M54X_2`, `g_arena.p12.c.M54X_3`, `g_arena.p12.c.M54X_4`, `g_arena.p12.c.M54X_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_CH54B` read; `p1_mem_w32_ab6_CH54B` write|six u32[64] regions `g_arena.p12.c.CH54B_0`, `g_arena.p12.c.CH54B_1`, `g_arena.p12.c.CH54B_2`, `g_arena.p12.c.CH54B_3`, `g_arena.p12.c.CH54B_4`, `g_arena.p12.c.CH54B_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_CH54X` read; `p1_mem_w32_ab6_CH54X` write|six u32[64] regions `g_arena.p12.c.CH54X_0`, `g_arena.p12.c.CH54X_1`, `g_arena.p12.c.CH54X_2`, `g_arena.p12.c.CH54X_3`, `g_arena.p12.c.CH54X_4`, `g_arena.p12.c.CH54X_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_C6B` read; `p1_mem_w32_ab6_C6B` write|six u32[64] regions `g_arena.p12.c.C6B_0`, `g_arena.p12.c.C6B_1`, `g_arena.p12.c.C6B_2`, `g_arena.p12.c.C6B_3`, `g_arena.p12.c.C6B_4`, `g_arena.p12.c.C6B_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_C7B` read; `p1_mem_w32_ab6_C7B` write|six u32[64] regions `g_arena.p12.c.C7B_0`, `g_arena.p12.c.C7B_1`, `g_arena.p12.c.C7B_2`, `g_arena.p12.c.C7B_3`, `g_arena.p12.c.C7B_4`, `g_arena.p12.c.C7B_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_DW7` read; `p1_mem_w32_ab6_DW7` write|six u32[64] regions `g_arena.p12.c.DW7_0`, `g_arena.p12.c.DW7_1`, `g_arena.p12.c.DW7_2`, `g_arena.p12.c.DW7_3`, `g_arena.p12.c.DW7_4`, `g_arena.p12.c.DW7_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_S6_0` read; `p1_mem_w32_ab6_S6_0` write|six u32[64] regions `g_arena.p12.c.S6_0_0`, `g_arena.p12.c.S6_0_1`, `g_arena.p12.c.S6_0_2`, `g_arena.p12.c.S6_0_3`, `g_arena.p12.c.S6_0_4`, `g_arena.p12.c.S6_0_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_S6_1` read; `p1_mem_w32_ab6_S6_1` write|six u32[64] regions `g_arena.p12.c.S6_1_0`, `g_arena.p12.c.S6_1_1`, `g_arena.p12.c.S6_1_2`, `g_arena.p12.c.S6_1_3`, `g_arena.p12.c.S6_1_4`, `g_arena.p12.c.S6_1_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_S6_2` read; `p1_mem_w32_ab6_S6_2` write|six u32[64] regions `g_arena.p12.c.S6_2_0`, `g_arena.p12.c.S6_2_1`, `g_arena.p12.c.S6_2_2`, `g_arena.p12.c.S6_2_3`, `g_arena.p12.c.S6_2_4`, `g_arena.p12.c.S6_2_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_S6_3` read; `p1_mem_w32_ab6_S6_3` write|six u32[64] regions `g_arena.p12.c.S6_3_0`, `g_arena.p12.c.S6_3_1`, `g_arena.p12.c.S6_3_2`, `g_arena.p12.c.S6_3_3`, `g_arena.p12.c.S6_3_4`, `g_arena.p12.c.S6_3_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_S6_4` read; `p1_mem_w32_ab6_S6_4` write|six u32[64] regions `g_arena.p12.c.S6_4_0`, `g_arena.p12.c.S6_4_1`, `g_arena.p12.c.S6_4_2`, `g_arena.p12.c.S6_4_3`, `g_arena.p12.c.S6_4_4`, `g_arena.p12.c.S6_4_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_S6_5` read; `p1_mem_w32_ab6_S6_5` write|six u32[64] regions `g_arena.p12.c.S6_5_0`, `g_arena.p12.c.S6_5_1`, `g_arena.p12.c.S6_5_2`, `g_arena.p12.c.S6_5_3`, `g_arena.p12.c.S6_5_4`, `g_arena.p12.c.S6_5_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_WL_14` read; `p1_mem_w32_ab6_WL_14` write|six u32[64] regions `g_arena.p12.c.WL_14_0`, `g_arena.p12.c.WL_14_1`, `g_arena.p12.c.WL_14_2`, `g_arena.p12.c.WL_14_3`, `g_arena.p12.c.WL_14_4`, `g_arena.p12.c.WL_14_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_WL_9` read; `p1_mem_w32_ab6_WL_9` write|six u32[64] regions `g_arena.p12.c.WL_9_0`, `g_arena.p12.c.WL_9_1`, `g_arena.p12.c.WL_9_2`, `g_arena.p12.c.WL_9_3`, `g_arena.p12.c.WL_9_4`, `g_arena.p12.c.WL_9_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|
|`p2_mem_r32_ab6_W16` read; `p1_mem_w32_ab6_W16` write|six u32[64] regions `g_arena.p12.c.W16_0`, `g_arena.p12.c.W16_1`, `g_arena.p12.c.W16_2`, `g_arena.p12.c.W16_3`, `g_arena.p12.c.W16_4`, `g_arena.p12.c.W16_5`|read 1400000000/P2 shared union; write 6*383/P1|read(32,6)=6048; write(32,6)=6270|read 8467200000000/P2; write 14408460/P1|

[LEDGER-CITE:p1_bank16_control_direct] Exhibited circuit, counted in caps-v7 primitives: each of the 16 `g_b_*_ptr` store selectors (`L750..L765`, form `sh = ci & 63u; switch (ci >> 6u) { case 0..5: bank_j(sh); default: bank_0(0) }`) is, per store, a 3-to-6 one-hot decoder on the bank index `ci >> 6u` (`12` g) + one `32`-bit write-enable `MUX2` (`32 x 3 = 96` g) = `108` g; constant masks/shifts are wiring (`0` g); `write(32,6)` is in the memory rows (`L2772`). Per core `16 x 108 = 1,728` g counted, inside the retained `<= 5,000` g/store + `1,536` WE = `81,536`/core; charge `100,000`/core x `383` cores x P1 instances.
[LEDGER-CITE:p2_bank16_hot_control_direct] Exhibited circuit: in the six W7 clones `check_w7_hit_r42_b0..b5` (`L2487..L2577`) and the six candidate clones the bank is a compile-time literal (`g_b_*(0, sh)`, `L2490..L2495`), so per-hit bank dispatch costs `0` g; the new per-hit control is `ci = (j << 6u) | sh` (`L2487`, constant OR: `0` g), the `b0_w`, `b1_w`, `fi_w` masks/shifts (`L2492`, constant: `0` g); the cap compares/increment (`L2488..L2489`) are in the existing P2 rows; counted new control `<= 320` g/hit inside the retained `20,000`/hit x `1,400,000,000` hits per P2 macro.
[LEDGER-CITE:p2_bank16_full_control_direct] Exhibited circuit: the nine dynamic six-bank reads in `confirm_full_r42` (`S6_0..S6_3` `L2381`, `S6_4`, `S6_5` `L2382`, `DW7` `L2394`, `WL_9` `L2397`, `WL_14` `L2404`, each `*_AT(ci)`) are each one read selector `D` = `1`-of-`6` dispatch of the `32`-bit word on `ci >> 6u` (`5` `MUX2_32` = `5 x 96 = 480` g) + default guard (`b in {6,7}` detect `3` g + `1` `MUX2_32` `96` g = `99` g) = `579` g per select (`read(32,6)` in the memory rows, `L2772`); `9 x 579 = 5,211` g counted, retained as `<= 45,000` g pointer selection. Frame: `K_f = 6` call frames of `W_a = 1,344` argument bits (`blk16 512 + state8 256 + blk16 512 + u32 32 + u32 32`, `L2378` signature) and `W_r = 32`: `3 (K_f - 1) W_a + 3 K_f W_r + 3 K_f = 20,160 + 576 + 18 = 20,754` g (C95 frame formula); counted `5,211 + 20,754 = 25,965` g/body inside the retained `<= 65,754`/body; charge `100,000`/body x `256` bodies per P2 macro.
[LEDGER-CITE:p0_mem_r32_ab3] P0 p0_mem_r32_ab3: read g_pp_d14_t8[8]; 8 accesses x 672 g/read x 1 phase repetition = 5376 g.
[LEDGER-CITE:p0_mem_w32_ab3] P0 p0_mem_w32_ab3: write g_pp_d14_t8[8]; 8 accesses x 782 g/write x 1 phase repetition = 6256 g.
[LEDGER-CITE:p1_mem_r32_ab3] P1 p1_mem_r32_ab3: read g_pp_d14_t8[8]; 22900000000000000000 accesses x 672 g/read x 5030341315964 phase repetitions.
[LEDGER-CITE:p1_mem_r_ht_ab_slice] P1 p1_mem_r_ht_ab_slice: read g_pp_ht_ab[4096+i]; 1972851408000000000000000000 accesses x 2976 g/read x 5030341315964 phase repetitions.
[LEDGER-NOTE] p2_mem_r8_output_address: retired (no ledger row) - the one-time g_r42_out_m0[128]/g_r42_out_m1[128] destination accesses are charged once, in found_output_r256 (Section 2.6 item 8(b)); a partition, not a second charge of the same events.
[LEDGER-NOTE] p2_mem_w8_output: retired (no ledger row) - the one-time g_r42_out_m0[128]/g_r42_out_m1[128] destination writes are charged once, in found_output_w256 (Section 2.6 item 8(b)).

C14 per P2 macro: retained ab9 `30*256=7680` reads at 49056; new ab6 shared-union banks `+135475200000000` gates, removed hot ab9 `-1098854400000000`, new control `+28000025600000`. Per P1: bank writes `+230535360`, control `+38300000`. P2 macro total `3108163809765877`; P1 window `42071145784162738238031436397864`; P1 sum `211632222848018479378232718442432361638700896`; online `261356635618030841061344666207763435224039424`; B_TOTAL `472988858514957770201667948491695245388077979`; time `132.421756683196`; preprocessing `131.261509789675`; online exponent `131.565970271159`.
## Appendix: H4 8,192-Block Census Archive Reference (`h4_v3_big_8192_blocks.csv.xz`: external archive, not embedded here; see Section 8 and `verify_r42_f9fe_h4_bound.py`, which embeds the 8,192 per-block levels)




## Appendix D.1: Phase-1 ALU category derivation (per window)

Model: each Phase-1 ALU category counts the scalar operations of the exhibited source outside the bit-level direct circuits (priced exact at P201-P208). Term = calls or iterations per window, bounded by the named program cap (source line in the table), times operations per call from the shared AST walker `appd_gen.py v0.3` (direct-circuit helpers stopped; inner loops at their own caps: `extract` iter `<= P1_DFS_ITERS_HOST` L534, `scan` `tot_it <= 33,554,432`, `rch` `<= P1_CAP_RCH_HI x 2^64` L618). Survivor-path multiplicities: `P1_CAP_F14` L504, `P1_OUT_CAP_HOST` L531, `P1_OUT_CAP_R12` L513, `P1_CAP_EQ12` L507, `P1_CAP_R11` L510, `P1_CAP_R10` L516, `P1_CAP_S3` L519, `P1_S3_ROOT_CAP` L543, `P1_CAP_R8` L522, `P1_CAP_F7` L525; blocks/window `2^80` (L491, L494). The charged row in Table 3.3 is `max(charged literal, derived bound)`.

| category | derived bound / window | prior literal / window | charged | dominant terms (multiplicity x ops/call) |
|---|---:|---:|---:|---|
| `p1_int32_add` | `9427484504430229327878291456` | `435412352075614646354575376` | `9427484504430229327878291456` | `E_scan` `6908000000000000000` x `1239416832`; `C_eq17` `102518588776841871284502528` x `5` |
| `p1_int32_and` | `5265059563596288389585371136` | `2646409365597469940552040448` | `5265059563596288389585371136` | `E_scan` `6908000000000000000` x `537395202`; `C_eq17` `102518588776841871284502528` x `14` |
| `p1_int32_equal` | `3074315264071004383204671488` | `331432012580000000000000016` | `3074315264071004383204671488` | `E_scan` `6908000000000000000` x `427819008`; `E_extract` `5610000000000000000` x `20971649` |
| `p1_int32_or` | `6577240200404578461521018880` | `813045529428209356422512640` | `6577240200404578461521018880` | `E_scan` `6908000000000000000` x `711720960`; `E_extract` `5610000000000000000` x `138413984` |
| `p1_int32_select` | `1412555458092695836518645760` | `149536264960000000000000000` | `1412555458092695836518645760` | `D_f13_ex` `1262930704487503601158062080` x `1`; `E_extract` `5610000000000000000` x `25166656` |
| `p1_int32_subtract` | `14749593763203131157435777024` | `3671891932779781752388583424` | `14749593763203131157435777024` | `E_scan` `6908000000000000000` x `1407451136`; `C_eq17` `102518588776841871284502528` x `29` |
| `p1_int32_ucompare` | `3124563798763489572187865088` | `144808759240000000000000016` | `3124563798763489572187865088` | `E_scan` `6908000000000000000` x `301989888`; `D_f13_leaf` `944296872740022189622820864` x `1` |
| `p1_int32_xor` | `14990277246741559212069748736` | `873070945965051227707015168` | `14990277246741559212069748736` | `E_scan` `6908000000000000000` x `1868562432`; `D_f13_ex` `1262930704487503601158062080` x `1` |
| `p1_int64_add` | `4835882798458516698824704` | `2323068871036128582987153412` | `2323068871036128582987153412` | `A_block` `1208925819614629174706176` x `4`; `E_extract` `5610000000000000000` x `32` |
| `p1_int64_and` | `2418031159229258349412352` | `7560415479229258349412352` | `7560415479229258349412352` | `A_block` `1208925819614629174706176` x `2`; `E_extract` `5610000000000000000` x `32` |
| `p1_int64_equal` | `3633671458843887524118528` | `27199416288843887524118532` | `27199416288843887524118532` | `A_block` `1208925819614629174706176` x `3`; `E9_tail` `18000000000000000000` x `383` |
| `p1_int64_or` | `6428063440000000000000000` | `7071420992000000000000000` | `7071420992000000000000000` | `E_bitwave` `20075300000000000000000` x `320`; `E_extract` `5610000000000000000` x `704` |
| `p1_int64_select` | `28672194560000000000000000` | `5142149120000000000000000` | `28672194560000000000000000` | `E_extract` `5610000000000000000` x `4194816`; `E_bitwave` `20075300000000000000000` x `256` |
| `p1_int64_ucompare` | `0` | `12134199584146326106800132` | `12134199584146326106800132` | none |

The table above is the complete charged set.
