# `R46 v7` (`FORTRESS-3B`, Route-B Exhibited): Zero-Hardcode Startup + 9-Outer Void `TurboSHAKE128` + `d5` Dual Precomp + Lazy Stage C (`m04->16b m05`) + Compact 15b `hi17` + `K_f=1` Fused-Pair/Split-Ex1 Phase-1 DFS + Zero-RAM `lo9` `K=464` Phase-2 (`210.522889872507 b`, `memory_log2_bytes = 20`)

- **Target & Scope:** `sha256-r46-prefix-v1` (unmodified 46R FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, two distinct 128-byte messages `B_0||M_L`, `B_0||M_R` + `PAD3`, bit length `1024`). Exploratory `ordinary-collision` construction at `time_log2 = board_score = 210.522889872507` (`memory_log2_bytes = 20`, `D_46 = 72,546`, `N_46 = 80,606`, `M_proc = 1`), referencing `baseline_improved = sha256-r46-nominal-v2` per profile schema, improving on scored live `R46 v6` (`210.644407 b`) by `-0.1215 b` (above `2^128` birthday bound).
- **Probability Space:** Claimed `success_probability = 0.39` is over the uniform choice of the 256-bit fresh independent algorithmic coins passed as input parameters `(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` to `r46_p10_v7_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` for the fixed selected target `sha256-r46-prefix-v1` under declared heuristics `H1..H12`. Input coins `(seed0..seed3)` are stored once via `init_ts128_seed(seed0..seed3)` into `g_ts_s0..s3` (`32 B`) alongside a strictly non-wrapping 256-bit counter `g_ts_c0..c3` (`32 B`): Phase 1 expands `(g_ts_s0..s3, g_ts_c0..c3, dom=1u)` via RFC-9861 `TurboSHAKE128` (`bool_turboshake128_s9`, `void` `W_r=0`, total calls `<= 2^203.8338 < 2^256`, yielding `9` strictly disjoint 148-bit `S_23` outers/call = `1,332 / 1,344` rate bits); Phase 2 embeds `g_ts_s0..s3` directly into `B_0[0..7]` with a strictly injective 240-bit counter `B_0[8..15]` compressed via 46R `compress46(IV, B_0)` (total calls `<= 2^195.4079 < 2^240 < 2^256`). Modeling both counter-indexed keyed streams as behaving as independent uniform for the counted events is declared as `H-PRG` under `H1-b0-uniform-cv1`. Public-seed runs are reproducibility evidence only and enter no bound.
- **Route-B Exhibited Zero-Hardcode Preprocessing / Zero Advice / Zero RAM Tables / `100%` Whole-Unit `B_det` (Zero `CP99`):** Champion `#03` differential path, `CORE`/`CG25` masks, `K6`/`W21`/`F20`/`F17_live`/`D11_W11_38` fibers, and fixed witness constants are genuinely derived/selected from scratch at startup by zero-hardcode freestanding C99 `preprocess_select_path_and_witness(&g_pre_sel)` (taking ONLY public FIPS-180-4 SHA-256 primitives, enforced `u32` loop/stage bounds, `0 B` RAM, `< 2 s` standalone), bound into `g_pre_*` via `bind_preproc_sel(&g_pre_sel)`, consumed directly by Phase 1 & Phase 2, and explicitly charged inside `preprocessing_log2` and `B_TOTAL` via `preprocessing_path_witness_generation` (`758,430,475,373,227` g). `nonuniform_advice_log2_bytes = 0`, `nm -u` EMPTY, `0` `addressed_memory_caps` rows, `0` ROM/static-const/local arrays, `0` variable shifts, `0` `int8/int16` rows. All loops bill `iterations + 1` terminating exit compares & `+1` decisions; all `42` `LOCAL_NOINLINE` call-frames partition pairwise-disjointly; `2 * R46_CAP_G1` (`6` calls/win) `compress46_reg` billed exclusively under `target_compressions` (`N_46 = 80,606`). All per-outer & per-`CV_1` caps are removed (`0.00e+00`, ZERO `CP99`); every aggregate cap reserves full `B_det` (`C_rem = C - B_det`, full `+B_det` billed) -> grand cap loss `<= 5.296e-08` (`2x`: `<= 1.060e-07`) `<< EPS_CAP_TOTAL = 5.000e-5`. Unified peak memory `453,784` B `<= 1,048,576` B (`memory_log2_bytes = 20`, `0` surcharge).

---

## 1. Architecture & Setup/Advice Accounting (`r46_p10_v7.c`, SHA-256 `87db85abc8de93ff7053c127668dc821b9d772f38928e8e292d8ebc967a303ef`, `224,440` B)

1. **Zero-Hardcode Constructive Preprocessing (`preprocess_select_path_and_witness`, `bind_preproc_sel`) & Phase 0 (`init_ts128_seed`):** At startup, `r46_p10_v7_attack(seed0..seed3)` runs freestanding `preprocess_select_path_and_witness(&g_pre_sel)` — containing ZERO hardcoded Champion `#03` target literals — deriving `s0^-1`/`s1^-1`, `b=31` `CORE`/`CG25` masks, `DW21..DW10`, witness anchors, `K6B`/`W21B`/`F20_BASE`, all `202` `F_17_live` words, and all `38` active `(d11, w11)` pairs purely from public FIPS-180-4 primitives (`preprocessing_path_witness_generation = 758,430,475,373,227` g, Table 2.5B; derived outputs Table 2.5C). `bind_preproc_sel(&g_pre_sel)` binds every field into `g_pre_*` (`21,631` g, Table 4.4), and `init_ts128_seed(seed0..seed3)` stores `(seed0..seed3)` in `g_ts_s0..s3` and zeroes `g_ts_c0..c3` (`B_P0_INIT = 1,539` g).
2. **Phase 1 (`phase1_collect_routeB_cores`, `B_pre = 2^210.499274 D_46`, `799.07 g/w21_base`, `M_max = 1`):** Up to `P1_G_WIN = 2369134752742741839579336738165221709` windows of `2^42` sub-windows x `2^41` RFC-9861 `TurboSHAKE128` batches (`bool_turboshake128_s9`, `void` `W_r=0`, `77,568 g` permutation + `1,600 b` wb = `9.12 g/w21`) x `9` strictly disjoint 148-bit `S_23` outers (`P1_WIN_OUTERS = 9 * 2^83` outers/win, checked per-outer against sub-window caps so overshoot is strictly `<= 1 * B_det`). Each uncapped outer hoists rounds `22..17`, factors `1,024` `w21_base` cosets into a 5-level 17-bit incremental `w_low` tree (`2` full + `30` narrow-width Boolean updates, `20,950 g/outer` incl. narrow `lo..16` `mChL/R/LR, dA11L/R`), precomputes zero-array `d5` (`2,946 g`, `2x/outer` ONLY — zero `b6..b7` precomp!) using fused dual-branch `bool_f_step_dual_130` (`47 + 34 + 49 = 130 g`), evaluates minimal-width lazy `bd` trees Stage A (`bd[0..1]`, `m01`), Stage B (`bd[2..3]`, `m03`), and Lazy Stage C (`bd[4]` -> `m04!=0` -> `bd[5]` -> 16-bit `m05!=0` -> `bd[6..8]` + compact 15-bit `g_bd9_*_hi` + 5-bit `g_o_w21_hi5`), extracts active `m05` lanes via strict `K_f=1` 16-bit `phase1_dispatch_m05`, lazily patches `b9` (`bd[9..16]`) and 15-bit Boolean Slice `b17` (`bool_patch_hi17_slice`, `1,402 g`), and runs strict `K_f=1` acyclic `void` DFS `dfs20_b6..dfs20_b30` (`bool_f_pair_ctx_48` `48 g` + `bool_f_carry_u0_34`/`u1_49` `<= 49 g`, split `bool_f_sum_chk_43` `43 g` + `bool_f_carry_from_sum_42` `42 g` on survivors only!) into zero-RAM `F_18..W[10] -> verify_phase1_core_r46` (`100%` whole-outer `B_det` caps).
3. **Phase 2 (`phase2_online_r46`, `B_online = 2^204.578233 D_46`, `10.7190 g/exp-draw = 77,612.3 g/W[16]`):** Up to `R46_G_WIN = 12831775717379621956678751` windows of `2^70` sub-windows x `2^42` raw keyed 46R `compress46(IV, B_0)` `CV_1`s (`g_ts_s0..s3` in `B_0[0..7]`, 240-bit injective counter in `B_0[8..15]`). Setting `w0_zero = 0u - c_a0` zeroes `a0` and 2-mode zero-carry `L = 56` accepts `17/64 = 0.265625` of `CV_1`s, yielding `14,680,064 = 256 * 16 * 64 * 56` draws/accepted `CV_1` (`119 * 2^127` expected draws/win). `bool_r46_k6_lo9_step` (`6,658 g / 3,584 draws = 1.858 g/draw`) causally solves `R_16[0..8] == 0` (`1/512`), extracted with zero stock ops into canonical `K = 464` `M_lin^(-1)` (`593,177 / 8,388,608` of `lo9` = `593,177 / 2^32` per draw; `bool_r46_s1_lo9_pb0/1 <= 1,254 g`, `r46v7_s2_pb0/1` `0` FP/FN) -> `check_p2_k464_w17` -> `confirm_candidate_r46` (`25b-CG` `64-k6` Floating-`W[21]`, dynamic `2q-SG(W[22]')`, `R46_CAP_G1 = 3`, `6` `compress46_reg`/win).
4. **Setup, Constructive Path/Witness Selection, & Zero-Advice Accounting (Route-B Exhibited):**
   - *Exhibited Charged Zero-Hardcode Path & Witness Generation (Uniform Design):* Generation and selection of Champion `#03` path, `CORE`/`CG25` masks, `K6`/`W21`/`F20`/`F17_live`/`D11_W11_38` fibers, and fixed witness constants is **explicitly charged** inside `preprocessing_log2 = 210.499274` and `B_TOTAL` via `preprocessing_path_witness_generation` (`758,430,475,373,227` g), exhibited in freestanding C99 (`preprocess_select_path_and_witness(preproc_sel_t *sel)`, Table 2.5B & Appendix A, zero hardcoded target constants, enforced `u32` loop/stage bounds), populating `g_pre_*` consumed by Phase 1 & Phase 2 (`bind_preproc_sel`). Because the search domain and selection objectives depend solely on public FIPS-180-4 SHA-256 primitives, it remains target-independent **uniform algorithm design**; every runtime `S_23` core is generated online inside `phase1_collect_routeB_cores()` and fully **counted** within `preprocessing_log2 = 210.499274`.
   - *Archival `288`-core panel & zero runtime advice:* The archival `288`-core panel is offline statistical validation evidence only for `H3/H5/H6` — zero panel entries, zero precomputed cores, and no target-specific material are compiled into, read by, or retained at runtime by `r46_p10_v7.c`, justifying **`nonuniform_advice_log2_bytes = 0`**.

---

## 2. Differential Mechanism (`S_31 -> S_32 -> S_46`) & Fiber Cardinalities

Champion `#03` (`b = 31`, `p = 10`, `K = 31`, `Q = 14`, `q22 = 1`, `IMG22 = 0xffe03000`, `IMG31 = 0x001fb000`, `25b-CG` Floating-`W[21]` `1,024` `w21_base` x `64-k6`, dynamic `2q-SG(W[22]')`): `dW[0..9] = 0`, `W[10] = 0x0019252d` (`dW[10] = 0x64175964`), zero-state-eq `W[11]`, `W[14] = 0xf90fd86e`, `W[19] = 0x30f8f143`, `dW[22] = 2^31`, `dW[23..30] = 0`, `dW[31] = 2^31`, `dW[32..45] = 0`. Round 23 deterministically yields `dA_23 = 2^31, dE_23 = 0` (`bad0 = 0`); rounds `24..30` converge to `dS_31 = (0^4; 0^3, 2^31)`; Round 31 cancels `dh_31` (`S_32^L == S_32^R -> S_46^L == S_46^R -> CV_2^L == CV_2^R`, equal 3-block `PAD3` digest).

```text
ML[0..15]: cfeacf85 a26a6cfe 0c099e1b 835ef6f4 97df68ae dbc949f9 c9cb0886 e8f60786 4eb53b7e ebf19905 0019252d c115b623 7d82e3b5 01dbe1a3 f90fd86e adea5215
MR[0..15]: cfeacf85 a26a6cfe 0c099e1b 835ef6f4 97df68ae dbc949f9 c9cb0886 e8f60786 4eb53b7e ebf19905 64307e91 467de29e 9caf1a4d 3f8b6eb6 1c6052b0 edeccdd4
dW[0..9]=0, W[10]=0019252d(dW=64175964), W[14]=f90fd86e, W[19]=30f8f143, W[21]=11ea2839(k6), W[22]=14eed1b9(2q-SG), dW[23..30]=0, dW[31]=80000000, dW[32..45]=0
S_23->r=23(dW=0)->dA_23=80000000,dE_23=0 | S_31: dA=0,dE=(0,0,0,80000000)->r=31(dW=80000000)->S_32^L==S_32^R->S_46^L==S_46^R->CV_2^L==CV_2^R
```

- **Online factor:** `base_pin_f = (593177/2^32) * (190464 * 0.125 / 2^192) = 5.238273721516e-58` (`190.282738 b`) x `prod_i = R(c_i) * p_fl(c_i)` (`R_mean = 18.271914`, `prod_mean = 2^-23.986240`).
- **Phase-1 exact 100%-coverage `J_8(sh0)` per outer:** `(1024*32768*2*4*10205120)/2^256 = 2^-204.717210` -> **`H4_EXACT_J8_SH0 = 204.717210 b/outer`**.

---

## 2.5 Exact Direct Gate Components & Gate-by-Gate Boolean Lowerings (`13/13`)

- **`preprocessing_path_witness_generation`** = `758,430,475,373,227` g (`count = 1`, Table 2.5B): `112,659,008 + 2,822,114 + 20,527,520 + 29,436,133,984 + 1,513,695,232 + 47,888,267,370 + 98,423,097,131,008 + 285,576,577,024 + 428,697,798,574,080 + 198,078,803,924,992 + 4,490,994,880,896 + 410,546,646 + 1,238,764,441,600 + 850,403,646,018 + 7,973,457 + 300,897,892 + 11,950,919,450 + 1,254,583,552 + 1,126,187,401,216 + 328,172,208,128 + 160,654,524,680 + 191,218,878,638 + 594,523,776 + 265,998,565,376 + 1,905,374,593,024 + 50,219,778,048 + 22,219,818,230,338 + 23,895,539,712 + 2,928,448 = 758,430,475,373,227` g (`preprocess_select_path_and_witness` `K_f=1, W_r=32` `99 g` frame & `bind_preproc_sel` `21,631` g billed once in Table 4.4).
- **`p0_ctrl_wb_frame_direct`** = `1,539` g (`count = 1`): `3*1 (dc) + 3*512 (wb: 4x64b g_ts_s0..s3 + 4x64b g_ts_c0..c3) = 1,539` g (`init_ts128_seed` `K_f=1` frame `3 g` billed once in Table 4.4).
- **`p1_ctrl_wb_frame_direct`** = `2369134752742741839579336738165221709` * `30,678,902,845,290,005,444,663,571,465,003` = `3*1,448,396,925,557,803,296,160,495,960,082 (dc) + 3*8,572,146,894,415,405,881,238,606,581,760 (wb) + 617,271,385,370,377,912,466,263,839,477 (Table 3.3)` = `30,678,902,845,290,005,444,663,571,465,003` g/win.
- **`p1_bool_turboshake128`** = `2369134752742741839579336738165221709` * `750,191,663,806,940,446,588,869,279,744` = `9,671,406,556,917,033,397,649,408 * 77,568` g/win (Table 2.5A: `12 * (1,280 Theta parity XOR + 320 Theta col XOR + 1,600 Theta apply XOR + 1,600 Chi AND + 1,600 Chi XOR + 64 Iota XOR) = 12 * 6,464 = 77,568 g`, `0` absorb/pad gates on zero-initialized sponge; `g_ts_w0..41` `1,344 b` + `g_ts_c0..c3` `256 b` = `1,600 b` write-enable billed in `D1_rng_ts128_s9` `wb`).
- **`p1_bool_v7_precomp`** = `2369134752742741839579336738165221709` * `512,855,346,900,196,447,010,552,807,424` = `174,085,318,024,506,601,157,689,344 * 2,946` g/win (Table 2.5A).
- **`p1_bool_v7_tree`** = `2369134752742741839579336738165221709` * `16,774,525,905,286,029,568,815,589,752,832` = `87,042,659,012,253,300,578,844,672*(1472+20950) + 2,785,365,088,392,105,618,523,029,504*926 + 13,884,632,835,556,467,094,046,375,936*237 + 14,249,670,695,979,268,974,418,329,600*146 + 17,363,487,625,843,117,589,859,926,016*98 + 13,792,273,858,826,669,589,859,926,016*140 + 8,650,957,487,346,093,589,859,926,016*227 + 818,036,651,069,847,599,627,370,496*1402 + 8,620,171,161,766,096,197,860,196,352*15` g/win (Table 2.5A).
- **`p1_bool_v7_dfs`** = `2369134752742741839579336738165221709` * `19,748,300,501,022,259,110,367,463,473,152` = `23,353,626,974,034,345,972,549,550,080*79 + 126,993,593,155,557,863,789,879,623,680*53 + 150,745,090,057,430,915,331,485,859,840*49 + 47,500,948,564,544,495,929,629,081,600*47 + 23,749,451,662,671,444,388,022,845,440*42 + 1,556,908,464,935,623,064,836,636,672*21 + 11,632,833,108,564,979,757,300,580,352*45` g/win (Table 2.5A).
- **`p2_ctrl_wb_frame_direct`** = `12831775717379621956678751` * `31,892,545,743,163,797,645,950,939,139,918,167,844,495` = `3*1,204,708,452,425,003,773,873,094,015,364,892,721,176 (dc) + 3*9,043,232,710,966,589,420,431,905,170,111,598,696,768 (wb, incl. constant-offset output buffers g_r46_out_m0 and g_r46_out_m1, 4 bytes packed into each aligned 32-bit word via store_u32_be, write-enable 2,112 bits (3*2,112 MUX, 6,336 g) in A4c_confirm_out) + 1,148,722,252,989,018,063,035,941,583,488,693,590,663 (Table 4.2C)` = `31,892,545,743,163,797,645,950,939,139,918,167,844,495` g/win.
- **`p2_bool_k6_lo9`** = `12831775717379621956678751` * `38,073,275,076,920,374,808,629,062,982,410,153,492,480` = `1,381,292,196,240,551,816,626,797,411,303,424*1,536 + 353,610,802,237,581,265,056,460,137,293,676,544*128 + 5,657,772,835,801,300,240,903,362,196,698,824,704*6,721` g/win (Table 2.5D).
- **`p2_bool_lo9_hdr`** = `12831775717379621956678751` * `57,621,371,351,125,733,322,657,875,079,238,583,844,864` = `39,903,996,780,557,987,065,552,545,068,724,781,056*1,444` g/win (Table 2.5D).
- **`p2_bool_s1_k464`** = `12831775717379621956678751` * `50,039,611,962,819,715,780,202,891,516,180,875,444,224` = `39,903,996,780,557,987,065,552,545,068,724,781,056*1,254` g/win (Table 2.5D).
- **`p2_bool_s2_k464`** = `12831775717379621956678751` * `12,061,409,420,317,105,642,375,326,510,561,443,708,928` = `27,684,873,506,132,780,075,114,145,068,724,781,056*174 + 49,958,363,656,068,935,867,453,465,026,422,112,256*116 + 3,329,268,371,021,437,876,134,712,657,510,924,288*37 + 17,816,756,916,663,392,404,020,169,921,701,871,616*66 + 1,186,494,588,394,401,645,239,159,650,529,574,912*43 + 2,827,516,931,927,685,081,521,825,068,724,781,056*35` g/win (Table 2.5D).
- **`top_level_dispatcher`** = `25,107` g (`count = 1`, Table 4.4): `22,642 + 1,343 + 1,122 = 25,107` g.

### Table 2.5A — Complete Gate-by-Gate 2-Input Boolean Lowering — Phase 1 (`p1_bool_turboshake128`, `p1_bool_v7_precomp`, `p1_bool_v7_tree`, `p1_bool_v7_dfs`)
Elementary 1-bit building blocks (`AND`/`OR`/`XOR`=1g, `NOT`/wire/const-shift=0g): `SUB1_B` = `2 XOR + 2 AND + 1 OR = 5 g`; `FA_B` = `2 XOR + 2 AND + 1 OR = 5 g`; `S0B`/`S1B` = `2 XOR = 2 g`; `1b bd_step` (`4 S0B/S1B + 4 FA_B`) = `8 + 20 = 28 g`; `bool_lfsr3 + eq3_1` = `1 XOR + (1 OR + 1 AND) = 3 g`; `bool_lfsr4 + eq4_1` = `1 XOR + (2 OR + 1 AND) = 4 g`; `bool_ne8_0` = `7 OR = 7 g`; `bool_ne16_0` = `15 OR = 15 g`; `bool_inc_n` ripple HA = `2*n - 3` (`inc7=11, inc9=15, inc11=19, inc12=21, inc22=41, inc23=43, inc24=45`).

| Primitive (`r46_p10_v7.c`) | Exact Elementary 2-Input Gate Breakdown From C Body | Formula (`AND`/`OR`/`XOR`=1g) | Gates |
|---|---|---|---:|
| `bool_turboshake128_s9` (`p1_bool_turboshake128`) | `12` rounds x (`5*4*64=1,280` Theta parity XOR + `5*64=320` Theta col XOR + `25*64=1,600` Theta apply XOR + `0` Rho/Pi wires + `25*64=1,600` Chi AND + `25*64=1,600` Chi XOR + `0` NOT + `<=64` Iota XOR); `0` absorb/pad gates from zero-init sponge; `g_ts_w0..41` (`1,344 b`) + `g_ts_c0..c3` (`256 b`) = `1,600 b` wb billed in `D1_rng_ts128_s9` | `12*(3,200+3,200+64) = 77,568` | `77,568` |
| `bool_S0_64` / `bool_S1_64` (`D1a_outer_hoist`) | `23` wire-rot `S0`/`S1` (`32 * 2 = 64` 2-input XOR each) | `23 * 64 = 1,472` | `1,472` |
| `bool_f_step_full` (`p1_bool_v7_precomp`) | `6*SUB1(30) + 4*FA(20) + 4*AND(4) + 2*CH(6) + 2*MAJ(8) + 3*FA(15)` | `30+20+4+6+8+15 = 83` | `83` |
| `bool_f_pair_ctx_48` (`p1_bool_v7_precomp`, `dfs`) | `e16/a12(4 XOR) + m16(2 AND) + t15/e15(4 XOR) + a11(8 XOR+2 AND) + ch(4 XOR+2 AND) + mj(6 XOR+2 AND) + chk0(5 XOR) + dMj(4 XOR+2 AND) + chk1(3 XOR)` (`bdb=0` saves 1 XOR -> `47 g` in `dual`) | `37 XOR + 11 AND = 48` | `48` |
| `bool_f_carry_u0_34` (`p1_bool_v7_precomp`, `dfs`) | `nb16/12(4 AND) + nb15 MAJ-3g(4 AND+2 OR) + ncA(8 AND+4 OR) + s0(1 XOR) + c0/c1(4 AND+2 OR) + FA(2 XOR+2 AND+1 OR)` | `3 XOR + 22 AND + 9 OR = 34` | `34` |
| `bool_f_carry_u1_49` (`p1_bool_v7_precomp`, `dfs`) | `nb16/12(4 OR) + m16/e15/nb15-3g(4 XOR+4 AND+2 OR) + ncA(6 XOR+8 AND+4 OR) + ch/mj(4 XOR) + s0/c0/c1/FA(4 XOR+6 AND+3 OR)` | `18 XOR + 18 AND + 13 OR = 49` | `49` |
| `bool_f_step_dual_130` (`p1_bool_v7_precomp`) | `bool_f_pair_ctx_48(bdb=0: 47 g) + bool_f_carry_u0_34(34 g) + bool_f_carry_u1_49(49 g)` | `47 + 34 + 49 = 130` | `130` |
| `phase1_precomp_d5` (`p1_bool_v7_precomp`, `2x/outer`) | `15*bool_f_step_dual_130 + 12*bool_f_step_full` (`0` arrays, `0` `b6..b7` precomp) | `15*130 + 12*83 = 2,946` | `2,946` |
| `bool_f_sum_chk_43` / `carry_from_sum_42` (`dfs`) | `sum`: `u/e/a(8 XOR)+m/t/e15(4 XOR+2 AND)+a11(8 XOR+2 AND)+ch(4 XOR+2 AND)+mj(6 XOR+2 AND)+ok(5 XOR)=43`; `carry`: `nb(12 AND+6 OR)+ncA(8 AND+4 OR)+s0/c0/c1/FA(3 XOR+6 AND+3 OR)=42` | `35 XOR + 8 AND = 43` / `3 XOR + 26 AND + 13 OR = 42` | `43 / 42` |
| `bool_wlow_upd_{6,8,9,14}` (`D1b_wlow_inc_tree`) | `2*1118 + 4*950 + 8*866 + 16*446` (17b `SUB1`/`FA`/`CH`/`MAJ`) + narrow `lo..16` `mCh/dA11` (`(2*11+4*9+8*8+16*3)*5 = 170*5 = 850 g`) | `20,100 + 850 = 20,950` | `20,950` |
| Stage A (`D1b_stageA_wlow`, `32/outer`) | `f17(170: 2*10*5+2*7*5) + 2*f18(300: 2*(2*9*5+2*6*5)) + 4*f25(80: 4*2*2*5) + 8*(bd_0_1 [41] + m0/m01 [6])` | `170 + 300 + 80 + 376 = 926` | `926` |
| Stage B (`D1b_stageB_m01`) / Stage C (`m03`) | `m01`: `20(2*sub24_25) + 2*(20[sub27_28]+56[bd2_3]+8[m02]+16[m03]+7[ne8]) + 3[lfsr3] = 237`; `m03`: `2*(10[sub29]+10[sub26]+28[bd4]+16[m04]+7[ne8]) + 4[lfsr4] = 146` | `237` / `146` | `237 / 146` |
| Lazy Stage C (`D1b_stageC_m04`, `m05`) | `m04`: `3+10[e30]+10[a27]+28[bd5]+32[16b m05]+15[ne16]=98`; `m05`: `3+4[fe31]+34[a28..31]+84[bd6..8]+15[ne16 exit]=140` | `98` / `140` | `98 / 140` |
| `D1b_b9_patch` / `D1b_b17_patch` (`p1_bool_v7_tree`) | `b9`: `8*28[bd9_16] + 3[lfsr3] = 227`; `b17`: `255[15b MAJ/AND/OR/XOR] + 720[14*50+20 SUB1/FA] + 408[14*28+16 bd17_31] + 19[inc11] = 1,402` | `227` / `1,402` | `227 / 1,402` |
| `D1c_b6_root` / `pair_b7p` / `surv` / `ex1` (`dfs`) | `b6`: `11[4-lvl bin-pick]+15[ne16]+4[lfsr4]+48[pair48]+1[ub^br]=79`; `pair_b7p`: `4+48+1=53`; `pair_surv`: `max(34,49)=49`; `ex1_chk`: `43+4=47`; `ex1_surv`: `42`; `inc_small/b6/dfs`: `15/21/45` | `79 / 53 / 49 / 47 / 42 / 15 / 21 / 45` | `15..79` |

### Table 2.5B — Worst-Case Gate-by-Gate Lowering of Exhibited Zero-Hardcode `preprocess_select_path_and_witness(preproc_sel_t *sel)` (`preprocessing_path_witness_generation = 758,430,475,373,227` g)
Every program-enforced `u32` `for`-loop bills `N + 1` terminating unsigned compares (`int32_ucompare`, `125 g`), `N + 1` control decisions (`dc = 3 g`), `N` increments (`154 g`), compound `&&` guards (`66 g`/`128 g`), and `96 g` per 32b write-back. Every helper gate allowance decomposes strictly into 32-bit `collision-gates-v3` ops (`XOR`/`AND`/`OR`/adder/compare/mux, cited in `[LEDGER-CITE:CIRCUIT_SPEC]`).

| Stage (`preprocess_select_path_and_witness()` in `r46_p10_v7.c`) | Exact 32-Bit Primitive Lowering From C Body | `count * gates_per_iter + fixed` | Gates |
|---|---|---|---:|
| `P0` Derive `s0^-1, s1^-1` polynomials (`2*PREPROC_P0_TR=64` trials, `+1` exit tests) | `gf_init(3,264)+32*(32*(s0+row)+gf_add(22,873))+gf_solve(36,064)+loop_step` | `64 * 1,760,284 + 832` | `112,659,008` |
| `P1a` `CORE_b31` closed-form + `IMG22/31/DW17` (`8*8=64` `q2` iters, `+1` exit tests) | `signed_pat(37,856)+eq+3*ucompare+3*wb+loop_step` | `64 * 39,134 + 317,538` | `2,822,114` |
| `P1c` `DW16` scan (`PREPROC_P1C_Q=512`, `+1` exit tests) | `signed_pat(37,856)+popcnt32(1,410)+2*ucompare+loop_step` | `512 * 40,092 + 416` | `20,527,520` |
| `P2a` `DW15` carry-compat scan (`128*32*4,096=16,777,216`, `+1` exit tests) | `or+xor+s0(128)+2*carry_compat(414)+ucompare+loop_step` | `16,777,216 * 1,754 + 8,897,120` | `29,436,133,984` |
| `P2b` `DW15` GF(2) sheet builds (`PREPROC_P2_SH_CAP=1,024` enforced cap) | `build_sheet(1,458,152)+popcnt32(1,410)+24*shift_loop+add` | `1,024 * 1,478,218` | `1,513,695,232` |
| `P3a` `DW19` outer carry screen (`256*512*128=16,777,216`, `+1` exit tests) | `or+xor+carry_compat(414)+popcnt32(1,410)+guards+loop_step` | `16,777,216 * 2,846 + 140,310,634` | `47,888,267,370` |
| `P3b` `DW18/g19` closure (`32,768*2,048=67,108,864`, `+1` exit tests) | `11_sign_sum+carry_compat(414)+build_sheet(1,458,152)+popcnt32(1,410)+guards+loop_step` | `67,108,864 * 1,466,618 + 29,229,056` | `98,423,097,131,008` |
| `P3c1` `W19` `m19` outer (`PREPROC_P3_G19_CAP=4,096` x `lim19<=256`, `+1` exit tests) | `scatter(29,024)+gf_solve(36,064)+ds1(564)+r0..r2_loops+guards+loop_step` | `1,048,576 * 272,328 + 19,972,096` | `285,576,577,024` |
| `P3c2` `W19->F15` `x15` sheet check (`4,096*256*280=293,601,280`, `+1` exit tests) | `3*or+xor+s0(128)+2*carry_compat(414)+build_sheet(1,458,152)+guard+loop_step` | `293,601,280 * 1,460,136` | `428,697,798,574,080` |
| `P3d1` `y16->W14/W18` sheets (`512*131,072=67,108,864`, `+1` exit tests) | `2*carry_compat(414)+apply_poly(30,080)+2*build_sheet(1,458,152)+2*popcnt32(1,410)+guards+loop_step` | `67,108,864 * 2,951,604 + 12,507,136` | `198,078,803,924,992` |
| `P3d2` `m14 x m18` exact `W14/DW13/W18` (`16*64*65,536=67,108,864`, `+1` exit tests) | `scatter(29,024)+gf_solve(36,064)+ds1(564)+eq+add+loop_step` | `67,108,864 * 66,920 + 69,702,016` | `4,490,994,880,896` |
| `P4a` `DW10/W15` `x15` sheet builds (`280` `r0..r3` iters, `+1` exit tests) | `build_sheet(1,458,152)+popcnt32(1,410)+lim15_loop+guards+loop_step` | `280 * 1,465,340 + 251,446` | `410,546,646` |
| `P4b` `W15` multiplicity-4 inner scan (`280*256*256=18,350,080`, `+1` exit tests) | `scatter(29,024)+gf_solve(36,064)+ds1(564)+4_slot_eq+loop_step` | `18,350,080 * 67,244 + 4,831,662,080` | `1,238,764,441,600` |
| `P4c` `W10_WIT` search (`PREPROC_P4_W10_CAP=256` x `2,097,152`, `+1` exit tests) | `ds0(564)+eq+6*wb+loop_step` | `536,870,912 * 1,584 + 121,410` | `850,403,646,018` |
| `P5a` `g21/g20/g22` `build_both` (`3`) + `f20` basis (`32`) + `PP_CLR/MIN20` (`46 msb`) | `build_both(2,180,041)+gf_solve(36,064)+dc+wb` | `3 * 2,216,267 + 1,324,656` | `7,973,457` |
| `P5b` `K6B/W21B` weight-1/2/3 subspace checks (`10,976` checks, `+1` exit tests) | `bigS(160)+ds0(564)+ds1(564)+gf_add(22,873)+10_slot+loop_step` | `10,976 * 27,347 + 737,220` | `300,897,892` |
| `P6a` `F_17_live` `x17` sheet screen (`PREPROC_P6_CM=8,192`, `+1` exit tests) | `xor+build_sheet(1,458,152)+guard+loop_step` | `8,192 * 1,458,852 + 3,866` | `11,950,919,450` |
| `P6b` `F_17_live` `im12_build` + `4,096` `t_and/t_or` (`PREPROC_P6_SH_CAP=64`) | `s1+im12_build(2,005,728)+4096*im12_eval(3,000)+cc_first(26,146)` | `64 * 19,602,868` | `1,254,583,552` |
| `P6c` `F_17_live` `c13` carry-chain scan (`64*524,288=33,554,432`, `+1` exit tests) | `xor+s0(128)+cc_fixed(771)+cc_next(31,802)+guard+loop_step` | `33,554,432 * 33,563` | `1,126,187,401,216` |
| `P6d` `F_17_live` `im12_eval` filter (`16,384*4,096=67,108,864`, `+1` exit tests) | `im12_eval(3,000)+4*sub+carry_compat(414)+guard+loop_step` | `67,108,864 * 4,890 + 9,863,168` | `328,172,208,128` |
| `P6e` `F_17_live` coset closure (`PREPROC_P6_HIT_CAP=32,768` enforced cap) | `build_sheet(1,458,152)+build_both(2,180,041)+33*gf_solve(36,064)+6*msb32` | `32,768 * 4,902,787 + 264` | `160,654,524,680` |
| `P7a` `D11` `x16` sheet screen (`32*4,096=131,072`, `+1` exit tests) | `or+xor+build_sheet(1,458,152)+guard+loop_step` | `131,072 * 1,458,884 + 34,990` | `191,218,878,638` |
| `P7b` `D11` `im12_build` + `4,096` `d_and/d_or` (`PREPROC_P7_SH_CAP=32`) | `s1+im12_build(2,005,728)+4096*im12_eval(3,000)+cc_first(26,146)` | `32 * 18,578,868` | `594,523,776` |
| `P7c` `D11` `c11` carry-chain scan (`32*131,072=4,194,304`, `+1` exit tests) | `xor+apply_poly(30,080)+cc_fixed(771)+cc_next(31,802)+guard+loop_step` | `4,194,304 * 63,419` | `265,998,565,376` |
| `P7d` `D11` `im12_eval+d11_seen` (`32,768*4,096=134,217,728`, `+1` exit tests) | `im12_eval(3,000)+carry_compat(414)+d11_seen(9,740)+guard+loop_step` | `134,217,728 * 14,196 + 19,726,336` | `1,905,374,593,024` |
| `P7e` `D11` `g11` sheet & solve (`PREPROC_P7_G11_CAP=32,768` enforced cap) | `build_sheet(1,458,152)+2*gf_solve(36,064)+popcnt32(1,410)` | `32,768 * 1,532,586` | `50,219,778,048` |
| `P7f` `pp_f12_any_live` `c12` scan (`256*10*262,144=671,088,640`, `+1` exit tests) | `xor+s0(128)+carry_compat(414)+cc_next(31,802)+loop_step` | `671,088,640 * 33,110 + 73,359,938` | `22,219,818,230,338` |
| `P7g` `pp_f12_any_live` `g12` sheets (`PREPROC_P7_G12_CAP=16,384` enforced cap) | `add+wb+build_sheet(1,458,152)+dc` | `16,384 * 1,458,468` | `23,895,539,712` |
| `P8` `S_23->r=23` deterministic ring check (`PREPROC_P8_RING=256`, `+1` exit tests) | `7*(add+s0/s1)+s23_setup+2*sha256_round(2,582)+chk+loop_step` | `256 * 11,438 + 320` | `2,928,448` |
| **Total `preprocessing_path_witness_generation`** | `29` stages (`P0..P8`), `0` target hardcodes, `0` RAM arrays, `0` `u64`, `0` varshifts | `112,659,008 + 2,822,114 + 20,527,520 + 29,436,133,984 + 1,513,695,232 + 47,888,267,370 + 98,423,097,131,008 + 285,576,577,024 + 428,697,798,574,080 + 198,078,803,924,992 + 4,490,994,880,896 + 410,546,646 + 1,238,764,441,600 + 850,403,646,018 + 7,973,457 + 300,897,892 + 11,950,919,450 + 1,254,583,552 + 1,126,187,401,216 + 328,172,208,128 + 160,654,524,680 + 191,218,878,638 + 594,523,776 + 265,998,565,376 + 1,905,374,593,024 + 50,219,778,048 + 22,219,818,230,338 + 23,895,539,712 + 2,928,448` | **`758,430,475,373,227`** |

### Table 2.5C — Bit-Exact Outputs Derived by `preprocess_select_path_and_witness(&g_pre_sel)` (Matched Bit-for-Bit in C99 KAT & Experiment Scripts)
- **Schedule Differences (`P1..P4`):** `dw21=0xeeffe000`, `dw20=0x09fe0000`, `dw19=0x812c3e80`, `dw18=0xe15e20c6`, `dw17=0x001fd000`, `dw16=0x0c043558`, `dw15=0x40027bbf`, `dw14=0x23507a42`, `dw13=0x3daf8d13`, `dw10=0x64175964`, `img22=0xffe03000`, `img31=0x001fb000`.
- **`CORE_b31` & `25b-CG` Masks (`P1`, `P5`):** `core_xa=ring_apm=0xa2140240`, `core_me4_2q=0x200c2000`, `core_ve4_2q=0x20040000`, `core_m_a21=0x22140240`, `core_a1_21=0x02000040`, `core_a2_21=0x20140200`, `core_m_e22=0x00082200`, `core_e1_22=0x00000200`, `core_e2_22=0x00082000`, `core_m_e21=core_e1_21=0x20040200`, `core_de20=0x7ffffe00`, `cg25_mask_u0=0x58a91495`, `cg25_val_u0=0x50081084`, `cg25_mask_u2=0x50a11494`, `cg25_val_u2=0x40001084`, `cg25_mask_u4=0x40000200`, `k6_sup=0x40a11494`.
- **`K6B`, `W21B`, Witnesses, & Pure-FIPS Canonical Ring Gauge (`P3..P5`):** `k6=(0x40200004, 0x00800010, 0x00000080, 0x00000400, 0x00001000, 0x00010000)`, `w21b=(0x00000040, 0x00000100, 0x00000200, 0x00004000, 0x00040000, 0x02000000, 0x040a0000, 0x08000000, 0x20000000, 0x80000002)`, `w22_ref=0x89104000`, `a22=0xbe7ef372`, `e22=0xa547d53a`, `ring_ca=0x356eb372`, `ring_ce=0x1c37953a`, `w21_ref=0x514a38ad`, `f20_base=0x0103a504`, `w19_fix=0x30f8f143`, `w18=(0x640c4819, 0x640d4819)`, `w15=(0xadea5215, 0xadea521d, 0xadfa5235, 0xadfa523d)`, `w14_wit=0xf90fd86e`, `w10_wit=0x0019252d`.
- **`F_17_live` (`10` cosets / `202` words, `P6`):** dim-6 `(0x1f2c3698:0x56069004, 0x1f2c46a8:0x161e9000)` basis `(0x20040002, 0x80000008, 0x00000020, 0x00000080, 0x00800100, 0x01500200)`; dim-5 `(0x5f2c8758:0x3af36226, 0x5f2c9758:0x2af36aa6)` basis `(0x540208a1, 0xa014220a, 0x00080004, 0x00000100, 0x00008000)`; dim-1 `(0xcf2c9718:0x7ef1a207, 0x4f2c9718:0x2afbaaa2, 0xcf2c4708:0x9eeda209, 0x4f2c4708:0xcae7aaac)` basis `(0x00000100)`; singletons `(0xcf2ce708:0xbde9a20b, 0x4f2ce708:0xe9e3aaae)`.
- **`38` Active `(d11, w11)` Witnesses (`P7`, `n_d11_live = 38`):** `(0x8d5a1856,0xfa050500), (0x7d5a2856,0x02021e26), (0x7d5a2836,0x8093b912), (0x85682c7b,0xe199e6c8), (0xed582c33,0xedc88281), (0xfd6c1a71,0xa0acb1b4), (0xed681c79,0x34a9b931), (0xed581c79,0x75b0bb35), (0xed582c73,0x75b0b336), (0xed581c33,0xdefca400), (0x95682c79,0xe1a8b311), (0x856c1a7b,0x866861a5), (0x855c2a71,0x0b31c540), (0x85581c7b,0x8ef5a814), (0x85681c31,0xf5a0bf05), (0x85580839,0xbb6e8165), (0xeff8145a,0xbc817dd8), (0xeafc165a,0xb8c31990), (0xeaf80652,0xabb55f12), (0x92bc1e5a,0xc4b14e12), (0x92bc1e7a,0x80b1ce02), (0xeaf82652,0x9e872815), (0xefbc2472,0xeb11b350), (0xeabc165a,0xabd13710), (0xeff8147a,0x63bdd564), (0xeff82452,0xbc6175be), (0x97bc2c72,0xa4ac8390), (0xeaf8167a,0x738ce312), (0xeff82472,0x3060768e), (0xefbc2452,0x81992052), (0xefbc2432,0x81a8a062), (0x92f82e52,0xf7f14c13), (0xeaf8163a,0xdc27f82c), (0xeab8163a,0xfe87fd2a), (0xeffc3455,0xa219d550), (0xeffc3415,0xa619d770), (0xeff81475,0xb0a06e8d), (0x97f81c77,0x359bd146)` (archival 288-core panel gauge `RCA_ARCH=0x0b4d133c`, `RCE_ARCH=0x8aa5001a` used solely for offline archival panel replay in Section 5.3 / `verify_r46_v7_h6_panel_provenance.py`).

### Table 2.5D — Complete Gate-by-Gate 2-Input Boolean Lowering — Phase 2 `lo9 + K = 464` Engine (`r46_p10_v7.c`)
| Circuit ID / Primitive | Exact Elementary 2-Input Gate Breakdown From Exhibited `r46_p10_v7.c` Body | Formula (`AND`/`OR`/`XOR` = 1 g) | Gates |
|---|---|---|---:|
| `prep_p2_k6_cv1` (`p2_bool_k6_lo9`) | `24` 64-bit bitwise ripple/adder ops (`c1..c6`, `e3..e5`) | `24 * 64 = 1,536` | `1,536` |
| `bool_r46_k6_lo9_step` (`p2_bool_k6_lo9`) | `104` 64-lane bitwise ops (causal bits `0..8` + `L=56` range) + `2` scalar XORs | `104 * 64 + 2 = 6,658` (`+ 63 bool_ne64_0 = 6,721`) | `6,658` |
| `bool_ctz64_const` / `bool_clr_bit64` (`p2_bool_lo9_hdr`) | `57 OR + 186 MUX = 243` / `24 decode + 128 AND = 152` (0 varshifts) | `243` / `152` | `243 / 152` |
| `bool_add6` / `bool_add4_c` / `rec_m6` (`p2_bool_lo9_hdr`) | `1 HA+5 FA=27` / `3 HA+1 XOR=7` / scalar causal 6b recovery `91` (`XOR`/`AND`/`OR`) | `27 + 7 + 91 = 125` | `125` |
| `bool_r46_r16_lo9_hdr` (`p2_bool_lo9_hdr`) | `128 [S0/S1 XOR] + 64 [mc_hi AND/XOR] + 529 [32b CSA/rip FA/HA] + 9 [P_MASK XOR] + 65 [Minv_same XOR]` | `128+64+529+9+65 = 795` (`+ 35 inc19 + 31 ne32 + 63 ne64 -> 1,444`) | `795` |
| `bool_r46_s1_lo9_pb0/1` (`p2_bool_s1_k464`) | `42 AND [same_hi9] + 1,009/1,008 OR [greedy CSE, 232 vecs] + 203 AND [29 grps]` | `42+1009+203 = 1,254` (worst case billed) | `1,254` |
| `r46v7_s2_pb0/1` hdr / grp / chk (`p2_bool_s2_k464`) | `hdr: 99 XOR+40 AND+35 inc19 = 174`; `grp: 97 OR+15 AND+4 lfsr4 = 116`; `chk: 4 lfsr4+1 OR+61 s0 = 66` | `174` / `116` / `66`; `inc{19,20,23} = 35/37/43` | `35..174` |

---

## 3. Phase 0 (`B_P0_INIT = 1,539` g = `2^-5.558831 D_46`) & Phase 1 (`B_WIN_P1 = 71,222,832,834,236,937,334,481,383,148,048` g/win = `799.07 g/w21`)

### 3.0 Phase 0 (`init_ts128_seed(seed0..seed3)`, `count = 1`, `0` RAM)
| Site | Mult | `dc` | `wb` | Boolean g | Gates |
|---|---:|---:|---:|---:|---:|
| `P0_ts128_seed_init` | `1` | `1` | `512` | `0` | `1,539` |
- `p0_ctrl_wb_frame_direct` = `3 * 1 (dc) + 3 * 512 (wb: 4*64b g_ts_s0..s3 + 4*64b g_ts_c0..c3) = 1,539` g (`init_ts128_seed` `K_f=1, W_r=0` `3 g` frame billed once in Table 4.4).

### 3.1 Phase-1 Per-Site Worst-Case Matrix (`P1_WIN_OUTERS = 9 * 2^83` Outers/Win = `799.07 g/w21_base`)
Every Phase-1 loop (`sa`, `sb`, `ohi`, `olo`, `i18`, `m`, `hi`, `lo`, `i15`) explicitly bills `iterations + 1` terminating exit tests and `+1` decisions. Per-outer sub-window cap guards ensure strict `<= 1 * B_det` overshoot on every counter (`P1_SUB_*_W = CAP + B_DET`).

| Site ID | Per-Win Mult | `dc` | `wb` | Boolean g / Exec | Worst-Case Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `125,728,525,047,660,363,099,668,498` | `590,296,091,833,816,584,192` | `0` | `29,991,089,286,864,848,050,951,567,131` |
| `D1_rng_ts128_s9` | `9,671,406,556,917,033,397,649,408` | `4` | `1,600` | `77,568` | `812,562,564,692,498,394,970,310,311,936` |
| `D1a_outer_hoist` | `87,042,659,012,253,300,578,844,672` | `30` | `2,880` | `1,472` | `2,784,668,747,120,007,592,118,398,746,624` |
| `D1b_load_wlow_f1` | `174,085,318,024,506,601,157,689,344` | `4` | `768` | `0` | `1,200,144,182,460,948,508,381,110,337,536` |
| `D1b_wlow_inc_tree` | `87,042,659,012,253,300,578,844,672` | `30` | `5,010` | `20,950` | `3,139,628,710,571,976,551,878,927,319,040` |
| `D1b_precomp_d5` | `174,085,318,024,506,601,157,689,344` | `0` | `384` | `2,946` | `713,401,633,264,428,051,544,210,931,712` |
| `D1b_stageA_wlow` | `2,785,365,088,392,105,618,523,029,504` | `28` | `112` | `926` | `3,749,101,408,975,774,162,531,997,712,384` |
| `D1b_stageB_m01` | `13,884,632,835,556,467,094,046,375,936` | `6` | `29` | `237` | `4,748,544,429,760,311,746,163,860,570,112` |
| `D1b_stageC_m03` | `14,249,670,695,979,268,974,418,329,600` | `6` | `20` | `146` | `3,191,926,235,899,356,250,269,705,830,400` |
| `D1b_stageC_m04` | `17,363,487,625,843,117,589,859,926,016` | `2` | `32` | `98` | `3,472,697,525,168,623,517,971,985,203,200` |
| `D1b_stageC_m05` | `13,792,273,858,826,669,589,859,926,016` | `2` | `93` | `140` | `5,861,716,390,001,334,575,690,468,556,800` |
| `D1c_b6_root` | `23,353,626,974,034,345,972,549,550,080` | `10` | `28` | `79` | `4,507,250,005,988,628,772,702,063,165,440` |
| `D1b_b9_patch` | `8,650,957,487,346,093,589,859,926,016` | `2` | `15` | `227` | `2,404,966,181,482,214,017,981,059,432,448` |
| `D1b_b17_patch` | `818,036,651,069,847,599,627,370,496` | `2` | `240` | `1,402` | `1,740,781,993,476,635,692,007,044,415,488` |
| `D1c_dfs_pair_b7p` | `126,993,593,155,557,863,789,879,623,680` | `5` | `9` | `53` | `12,064,391,349,777,997,060,038,564,249,600` |
| `D1c_dfs_pair_surv` | `150,745,090,057,430,915,331,485,859,840` | `1` | `12` | `49` | `13,265,567,925,053,920,549,170,755,665,920` |
| `D1c_dfs_ex1_chk` | `47,500,948,564,544,495,929,629,081,600` | `2` | `5` | `47` | `3,230,064,502,389,025,723,214,777,548,800` |
| `D1c_dfs_ex1_surv` | `23,749,451,662,671,444,388,022,845,440` | `0` | `12` | `42` | `1,852,457,229,688,372,662,265,781,944,320` |
| `D1c_inc_hi_small` | `8,620,171,161,766,096,197,860,196,352` | `0` | `9` | `15` | `362,047,188,794,176,040,310,128,246,784` |
| `D1c_inc_hi_b6` | `1,556,908,464,935,623,064,836,636,672` | `0` | `12` | `21` | `88,743,782,501,330,514,695,688,290,304` |
| `D1c_inc_hi_dfs` | `11,632,833,108,564,979,757,300,580,352` | `0` | `24` | `45` | `1,361,041,473,702,102,631,604,167,901,184` |
| `D2_close_eq19` | `2,045,091,627,663,360,000,000,000` | `8` | `768` | `0` | `22,802,771,648,446,464,000,000,000,000` |
| `D3_close_eq18` | `1,180,591,620,717,411,303,424` | `400` | `32,768` | `0` | `1,064,102,645,501,224,330,115,153,920` |
| `D4_close_eq17_full` | `281,488,532,701,184` | `32,000` | `262,144` | `0` | `24,516,083,870,123,046,207,488` |

### 3.2 Phase-1 Category Reconciliation (`B_WIN_P1 = 71,222,832,834,236,937,334,481,383,148,048` g/win)
| Ledger Category ID | Per-Win Count | Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `3,683,240,604,818,396,092,972,400,640` | `154` | `567,219,053,142,032,998,317,749,698,560` |
| `p1_int32_and` | `5,269,676,672,129,019,181,289,963,520` | `32` | `168,629,653,508,128,613,801,278,832,640` |
| `p1_int32_equal` | `91,371,328,530,707,314,676,596,740` | `63` | `5,756,393,697,434,560,824,625,594,620` |
| `p1_int32_not_equal` | `3,377,862,392,414,208,000` | `63` | `212,805,330,722,095,104,000` |
| `p1_int32_or` | `2,123,634,271,153,120,737,155,350,528` | `32` | `67,956,296,676,899,863,588,971,216,896` |
| `p1_int32_subtract` | `7,210,100,743,227,126,043,067,285,504` | `154` | `1,110,355,514,456,977,410,632,361,967,616` |
| `p1_int32_ucompare` | `714,547,243,404,519,031,114,301,441` | `125` | `89,318,405,425,564,878,889,287,680,125` |
| `p1_int32_xor` | `5,953,747,411,350,377,387,991,760,896` | `32` | `190,519,917,163,212,076,415,736,348,672` |
| `p1_int64_add` | `909,112,216,350,201,139,379,044,354` | `314` | `285,461,235,933,963,157,765,019,927,156` |
| `p1_int64_equal` | `29,014,219,670,751,100,192,948,226` | `127` | `3,684,805,898,185,389,724,504,424,702` |
| `p1_int64_ucompare` | `1,063,854,924,175,106,863,058,124,802` | `253` | `269,155,295,816,302,036,353,705,574,906` |
| `p1_ctrl_wb_frame_direct` | `1` | `direct` | `30,678,902,845,290,005,444,663,571,465,003` |
| `p1_bool_turboshake128` | `1` | `direct` | `750,191,663,806,940,446,588,869,279,744` |
| `p1_bool_v7_precomp` | `1` | `direct` | `512,855,346,900,196,447,010,552,807,424` |
| `p1_bool_v7_tree` | `1` | `direct` | `16,774,525,905,286,029,568,815,589,752,832` |
| `p1_bool_v7_dfs` | `1` | `direct` | `19,748,300,501,022,259,110,367,463,473,152` |
| **Phase-1 Per-Win (`B_WIN_P1`)** | — | — | **`71,222,832,834,236,937,334,481,383,148,048`** |

### 3.3 Phase-1 Call-Frame Mux (`Table 3.3`, Universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`)
| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls/Win | g/Call | Gates/Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `bool_turboshake128_s9` | `1` | `32` | `0` | `9,671,406,556,917,033,397,649,408` | `3` | `29,014,219,670,751,100,192,948,224` | phase1_run_subwindow (K_f=1, void W_r=0 -> 3 g/call) |
| `phase1_run_outer` | `9` | `0` | `0` | `87,042,659,012,253,300,578,844,672` | `27` | `2,350,151,793,330,839,115,628,806,144` | phase1_run_subwindow (9 unrolled scalar-global sites, W_a=0, W_r=0 -> 27 g/call) |
| `phase1_run_w21_1024` | `1` | `32` | `0` | `87,042,659,012,253,300,578,844,672` | `3` | `261,127,977,036,759,901,736,534,016` | phase1_run_outer (K_f=1, W_r=0 -> 3 g/call) |
| `phase1_load_wlow_full` | `1` | `32` | `0` | `174,085,318,024,506,601,157,689,344` | `3` | `522,255,954,073,519,803,473,068,032` | phase1_run_w21_1024 (K_f=1, W_r=0 -> 3 g/call) |
| `phase1_precomp_d5` | `1` | `0` | `0` | `174,085,318,024,506,601,157,689,344` | `3` | `522,255,954,073,519,803,473,068,032` | phase1_run_w21_1024 (K_f=1, W_r=0 -> 3 g/call) |
| `phase1_run_stage_bc` | `1` | `416` | `0` | `13,884,632,835,556,467,094,046,375,936` | `3` | `41,653,898,506,669,401,282,139,127,808` | phase1_run_w21_1024 (K_f=1, W_r=0 -> 3 g/call) |
| `phase1_dispatch_m05` | `1` | `32` | `0` | `13,792,273,858,826,669,589,859,926,016` | `3` | `41,376,821,576,480,008,769,579,778,048` | phase1_run_stage_bc (K_f=1, W_r=0 -> 3 g/call) |
| `dfs20_b6` | `1` | `64` | `0` | `23,353,626,974,034,345,972,549,550,080` | `3` | `70,060,880,922,103,037,917,648,650,240` | phase1_dispatch_m05 (single K_f=1 site, W_r=0 -> 3 g/call) |
| `dfs20_b7_to_b30_dag` | `1` | `64` | `0` | `151,563,126,708,500,762,931,113,230,336` | `3` | `454,689,380,125,502,288,793,339,691,008` | 11 acyclic K_f=1 void nodes dfs20_b7..b30 + patch_hi17 (single static site per callee, W_r=0 -> 3 g/call) |
| `phase1_close_eq19_hit` | `1` | `32` | `0` | `2,045,091,627,663,360,000,000,000` | `3` | `6,135,274,882,990,080,000,000,000` | dfs20_b30 (K_f=1, W_r=0 -> 3 g/call) |
| `phase1_close_eq18_hit` | `1` | `800` | `32` | `1,180,591,620,717,411,303,424` | `99` | `116,878,570,451,023,719,038,976` | phase1_close_eq19_hit |
| `phase1_try_f17` | `10` | `864` | `32` | `238,479,507,384,917,083,291,648` | `24,318` | `5,799,344,660,586,413,631,486,296,064` | phase1_close_eq18_hit |
| `phase1_close_eq17_hit` | `1` | `800` | `32` | `281,488,532,701,184` | `99` | `27,867,364,737,417,216` | phase1_try_f17 |
| `phase1_close_eq16_hit` | `1` | `832` | `32` | `171,091,632,848,896` | `99` | `16,938,071,652,040,704` | phase1_close_eq17_hit |
| `phase1_close_eq14_hit` | `1` | `704` | `32` | `679,968,484,884,481` | `99` | `67,316,880,003,563,619` | phase1_close_eq16_hit |
| `phase1_close_eq13_hit` | `1` | `704` | `32` | `21,758,991,516,303,361` | `99` | `2,154,140,160,114,032,739` | phase1_close_eq14_hit |
| `verify_phase1_core_r46` | `1` | `512` | `32` | `15,405,365,993,542,779,588` | `99` | `1,525,131,233,360,735,179,212` | phase1_close_eq13_hit |
| `phase1_run_subwindow` | `1` | `0` | `32` | `4,398,046,511,104` | `99` | `435,406,604,599,296` | phase1_run_window |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores |

Complete `42/42` `LOCAL_NOINLINE` call-frame enumeration (pairwise disjoint across Table 4.4 [4], Table 3.3 [29], Table 4.2C [9]):
- **Table 4.4 (4):** `preprocess_select_path_and_witness`, `init_ts128_seed`, `phase1_collect_routeB_cores`, `phase2_online_r46`.
- **Table 3.3 (29):** `bool_turboshake128_s9`, `phase1_run_window`, `phase1_run_subwindow`, `phase1_run_outer`, `phase1_run_w21_1024`, `phase1_load_wlow_full`, `phase1_precomp_d5`, `phase1_run_stage_bc`, `phase1_dispatch_m05`, `dfs20_b6`, `dfs20_b7`, `dfs20_b8`, `dfs20_b9`, `dfs20_b10`, `dfs20_b11`, `dfs20_b13`, `phase1_patch_hi17_and_b18`, `dfs20_b18`, `dfs20_b22`, `dfs20_b24`, `dfs20_b30`, `phase1_close_eq19_hit`, `phase1_close_eq18_hit`, `phase1_try_f17`, `phase1_close_eq17_hit`, `phase1_close_eq16_hit`, `phase1_close_eq14_hit`, `phase1_close_eq13_hit`, `verify_phase1_core_r46`.
- **Table 4.2C (9):** `run_window_r46`, `run_subwindow_r46`, `r46v7_s2_pb0`, `r46v7_s2_pb1`, `inc_p2_s2g_hi`, `inc_p2_s2c_hi`, `check_p2_k464_w17`, `confirm_candidate_r46`, `compress46_reg`.

---

## 4. Phase 2 (`B_WIN_P2_TOT = 217,025,793,988,300,786,245,807,419,739,930,016,355,337` g/win = `10.7190 g/exp-draw`), Zero-RAM Proof & Grand Total

### 4.1 Phase-2 Per-Site Worst-Case Matrix (`119 * 2^127` Expected Draws/Win, `0 B` RAM)
Every Phase-2 loop (`sh`, `sl`, `sc_id`, `st`, `so`, `si`, `jo < 256`, `uh < 16`, `while(bool_ne64_0(eq64))`) explicitly bills `iterations + 1` terminating exit tests and `+1` decisions. The `2 * R46_CAP_G1` (`6` calls/win) `compress46_reg` calls are billed exclusively under `target_compressions` (`N_46 = 80,606`, disjoint partition).

| Site ID | Per-Win Mult | `dc` | `wb` | Boolean g / Exec | Worst-Case Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `36,350,515,057,654,601,122,008,004,575,625,234` | `10,141,823,847,403,350,635,225,190,236,288` | `0` | `9,606,883,170,962,932,274,647,913,316,554,377,119` |
| `A2a_b0_raw_cv1` | `5,192,296,858,534,827,628,530,496,329,220,096` | `12` | `4,096` | `0` | `607,789,501,072,652,782,885,265,778,313,187,557,376` |
| `A2b_acc_cv1_prep` | `1,381,292,196,240,551,816,626,797,411,303,424` | `6` | `1,024` | `1,536` | `12,091,831,885,889,790,602,750,984,538,550,173,696` |
| `A2c_jo_prep` | `353,610,802,237,581,265,056,460,137,293,676,544` | `2` | `384` | `128` | `1,037,494,093,765,063,431,675,654,042,819,646,980,096` |
| `A3a_k6_lo9_uh` | `5,657,772,835,801,300,240,903,362,196,698,824,704` | `2` | `96` | `6,721` | `42,682,238,273,285,009,017,374,964,411,895,933,566,976` |
| `A3b_lo9_hit_hdr` | `39,903,996,780,557,987,065,552,545,068,724,781,056` | `3` | `83` | `1,444` | `67,916,602,520,509,693,985,570,431,706,969,577,357,312` |
| `A3b_s1_k464_eval` | `39,903,996,780,557,987,065,552,545,068,724,781,056` | `0` | `0` | `1,254` | `50,039,611,962,819,715,780,202,891,516,180,875,444,224` |
| `A3c_s2_hdr` | `27,684,873,506,132,780,075,114,145,068,724,781,056` | `31` | `84` | `174` | `14,368,449,349,682,912,858,984,241,290,668,161,368,064` |
| `A3d_s2_grp` | `49,958,363,656,068,935,867,453,465,026,422,112,256` | `3` | `5` | `116` | `6,994,170,911,849,651,021,443,485,103,699,095,715,840` |
| `A3d_s2g_hi` | `3,329,268,371,021,437,876,134,712,657,510,924,288` | `0` | `20` | `37` | `322,939,031,989,079,473,985,067,127,778,559,655,936` |
| `A3e_s2_chk` | `17,816,756,916,663,392,404,020,169,921,701,871,616` | `3` | `69` | `66` | `9,460,697,922,748,261,366,534,710,228,423,693,828,096` |
| `A3e_s2c_hi` | `1,186,494,588,394,401,645,239,159,650,529,574,912` | `0` | `23` | `43` | `132,887,393,900,172,984,266,785,880,859,312,390,144` |
| `A4a_k464_w17_kill` | `2,827,516,931,927,685,081,521,825,068,724,781,056` | `4` | `400` | `35` | `22,292,143,491,317,869,182,718,068,841,826,173,845,504` |
| `A4b_confirm_full` | `7,083,549,724,304,467,820,544,000,000,000` | `34` | `3,840` | `0` | `348,567,314,833,574,252,513,329,152,000,000,000` |
| `A4c_confirm_out` | `3` | `2` | `2,112` | `0` | `20,655` |

### 4.2 Phase-2 Category Reconciliation (`B_WIN_P2_TOT = 217,025,793,988,300,786,245,807,419,739,930,016,355,337` g/win)
| Ledger Category ID | Per-Win Count | Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `75,168,522,613,984,134,919,369,559,458,935,996,416` | `154` | `11,575,952,482,553,556,777,582,912,156,676,143,448,064` |
| `p2_int32_and` | `54,777,096,282,148,786,170,263,830,163,028,443,136` | `32` | `1,752,867,081,028,761,157,448,442,565,216,910,180,352` |
| `p2_int32_equal` | `17,816,771,083,762,841,012,955,811,009,701,871,616` | `63` | `1,122,456,578,277,058,983,816,216,093,611,217,911,808` |
| `p2_int32_not_equal` | `5,655,189,701,949,304,861,335,702,105,449,562,115` | `63` | `356,276,951,222,806,206,264,149,232,643,322,413,245` |
| `p2_int32_or` | `76,159,452,699,069,932,819,707,244,328,062,550,037` | `32` | `2,437,102,486,370,237,850,230,631,818,498,001,601,184` |
| `p2_int32_select` | `13,147,178,109,550,758,890,314,587,481,047,040` | `96` | `1,262,129,098,516,872,853,470,200,398,180,515,840` |
| `p2_int32_subtract` | `40,801,284,446,824,085,026,706,242,065,452,236,800` | `154` | `6,283,397,804,810,909,094,112,761,278,079,644,467,200` |
| `p2_int32_ucompare` | `9,224,012,826,245,220,908,409,081,566,054,055,937` | `125` | `1,153,001,603,280,652,613,551,135,195,756,756,992,125` |
| `p2_int32_xor` | `82,649,315,436,782,946,130,974,236,849,104,486,424` | `32` | `2,644,778,093,977,054,276,191,175,579,171,343,565,568` |
| `p2_int64_add` | `8,287,753,177,443,310,899,760,784,467,820,546` | `314` | `2,602,354,497,717,199,622,524,886,322,895,651,444` |
| `p2_int64_equal` | `2` | `127` | `254` |
| `p2_int64_ucompare` | `31,157,584,335,130,491,375,120,574,096,343,042` | `253` | `7,882,868,836,788,014,317,905,505,246,374,789,626` |
| `p2_ctrl_wb_frame_direct` | `1` | `direct` | `31,892,545,743,163,797,645,950,939,139,918,167,844,495` |
| `p2_bool_k6_lo9` | `1` | `direct` | `38,073,275,076,920,374,808,629,062,982,410,153,492,480` |
| `p2_bool_lo9_hdr` | `1` | `direct` | `57,621,371,351,125,733,322,657,875,079,238,583,844,864` |
| `p2_bool_s1_k464` | `1` | `direct` | `50,039,611,962,819,715,780,202,891,516,180,875,444,224` |
| `p2_bool_s2_k464` | `1` | `direct` | `12,061,409,420,317,105,642,375,326,510,561,443,708,928` |
| `target_compressions` (`compress46_reg`) | `6` | `80,606` | `483,636` |
| **Phase-2 Per-Win (`B_WIN_P2_TOT`)** | — | — | **`217,025,793,988,300,786,245,807,419,739,930,016,355,337`** |

Table 4.2C (Phase-2 Call-Frame Mux, universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`; `r46v7_s2_pb0` and `r46v7_s2_pb1` are mutually exclusive branches totalling `S1_WIN` calls):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls/Win | g/Call | Gates/Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r46v7_s2_pb0_or_pb1` | `1` | `96` | `0` | `27,684,873,506,132,780,075,114,145,068,724,781,056` | `3` | `83,054,620,518,398,340,225,342,435,206,174,343,168` | run_subwindow_r46 |
| `inc_p2_s2g_hi` | `58` | `0` | `0` | `3,329,268,371,021,437,876,134,712,657,510,924,288` | `174` | `579,292,696,557,730,190,447,440,002,406,900,826,112` | r46v7_s2_pb0/1 |
| `inc_p2_s2c_hi` | `58` | `0` | `0` | `1,186,494,588,394,401,645,239,159,650,529,574,912` | `174` | `206,450,058,380,625,886,271,613,779,192,146,034,688` | r46v7_s2_pb0/1 |
| `check_p2_k464_w17` | `1` | `864` | `32` | `2,827,516,931,927,685,081,521,825,068,724,781,056` | `99` | `279,924,176,260,840,823,070,660,681,803,753,324,544` | run_subwindow_r46 |
| `confirm_candidate_r46` | `1` | `1120` | `32` | `7,083,549,724,304,467,820,544,000,000,000` | `99` | `701,271,422,706,142,314,233,856,000,000,000` | check_p2_k464_w17 |
| `compress46_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r46 |
| `run_subwindow_r46` | `1` | `96` | `32` | `1,180,591,620,717,411,303,424` | `99` | `116,878,570,451,023,719,038,976` | run_window_r46 |
| `run_window_r46` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r46 |

### 4.3 Zero-Addressed-Memory & Output-Buffer Proof (`0` RAM Banks, `0` `addressed_memory_caps`)
Zero dynamically indexed RAM arrays exist in `r46_p10_v7.c`. Externally visible output buffers `g_r46_out_m0[128]` and `g_r46_out_m1[128]` (constant-offset output buffers, `4` bytes packed into each aligned 32-bit word via `store_u32_be` at compile-time literal offsets `OUT_W(0..15)`, NOT an addressed-memory bank) are explicitly billed in `A4c_confirm_out` inside `p2_ctrl_wb_frame_direct` at write-enable `2,112 bits` (`3 * 2,112 MUX`, `6,336 g`).

### 4.4 `top_level_dispatcher` (`Table 4.4`) & Grand Total
| Lowered C99 Operation (`top_level_dispatcher`, `count = 1`) | Basis | Gates |
|---|---|---:|
| `r46_p10_v7_attack(): g_ncores = 0u; g_p1_found = 0u; g_r46_found = 0u` | `3*3*32` wb | `288` |
| `r46_p10_v7_attack(): call preprocess_select_path_and_witness(&g_pre_sel)` | `K_f=1, W_r=32` (`3*1*32+3`) | `99` |
| `r46_p10_v7_attack(): if (!ret_pre) return 0u` | `eq(63)+dc(3)+wb(96)` | `162` |
| `r46_p10_v7_attack(): bind_preproc_sel(&g_pre_sel)` (inlined) | `186*96 wb + 9*add + 2*sub + 2*and + 25*or + 31*xor + eq(63) + guard(162)` | `21,631` |
| `r46_p10_v7_attack(): call init_ts128_seed(seed0..seed3)` | `K_f=1, W_r=0` (`3*1`) | `3` |
| `r46_p10_v7_attack(): call phase1_collect_routeB_cores()` + guard | `99 + 162` | `261` |
| `r46_p10_v7_attack(): return phase2_online_r46()` | `99 + dc(3) + wb(96)` | `198` |
| `phase1_collect_routeB_cores()` + `phase2_online_r46()` loop boundaries | `1,343 + 1,122` (`wb+exit+ret`) | `2,465` |
| **Total `top_level_dispatcher`** | `22,642 + 1,343 + 1,122 = 25,107` | **`25,107`** |

- **Grand Total:** `preprocessing_path_witness_generation (758,430,475,373,227) + B_P0_INIT (1,539) + P1_G_WIN (2369134752742741839579336738165221709) * B_WIN_P1 (71,222,832,834,236,937,334,481,383,148,048) + R46_G_WIN (12831775717379621956678751) * B_WIN_P2_TOT (217,025,793,988,300,786,245,807,419,739,930,016,355,337) + 25,107` = **`171,521,314,769,721,671,888,123,378,869,645,403,445,497,520,148,338,670,159,769,139,317,992` g** -> **`time_log2 = board_score = 210.522889872507`**.

---

## 5. Statistical Analysis (`H4`, `H1/H2`, `H3/H5/H6/H11`), Sensitivity, `r31` Calibration, & 8 Public-Seed Experiments

### 5.1 Declared `H4_r46_v7 = 205.853137 b` per Counter-Indexed Generated `S_23` Outer (`H4-phase1-core`)
Define `rho_j = mu_prod,j / mu_Q,j`, `rho_chain_eff = prod_j min(1, rho_j) = 2^(-Delta_P1)`. Per `TurboSHAKE128`-generated `S_23` outer (`2^25` leaves, modeled under `H1`/`H-PRG`): exact 100%-coverage `J_8(sh0) = 204.717210 b` + exact Rao-Blackwellized full-32b `L7 eq12` 99% EB union bound across ALL `63/63` pairs (`4.58B` evals, receipt `e5715e39593d7ab94087e013b901f5ccc4cca1113d416becf1f998e2eba0287f`, **`joint_99_EB = 0.91008475` [`+0.135927 b`]**) = `H4_BASE_B = 204.853137 b`, PLUS explicit declared collective floor **`rho_chain_eff >= 0.500000` (`+1.000000 b`)** -> **`H4_r46_v7 = 205.853137 b/outer`**. With `P1_G_WIN = 2369134752742741839579336738165221709` (`2^207.003697` outers), `lam_LCB = 2.220000`, `p_eb99_bg1 = 0.852489`, `p_os99_288 = 0.872822`, `p_os99_strat = 0.837194` (fixed `FORTRESS-3B` keeps `p_os99_288 = 0.4170` & `p_os99_strat = 0.4000 > 0.39` at `+3.00 b`!).
- **Route-Own `70.37T`-Leaf Assay (`d7618207a5f6789c5ad63debfe28730d6970e6e7201d7d3ac2a9761df81ec644`) + v7 `524,288`-Outer (`17.592T`-Leaf) Uncapped FIPS Census (`b016f5903569850419f4a92d809e668898383f62262e4c35c168f114c2cceca6`):** `96 x 16,384`-outer full-32b `eq19`: **`12,415 / 12,288.0` (`rat = 1.010335`, `LCB99_t95 = 0.972544`)** + v7 d5 `524,288`-outer census (`4,191 / 4,096.0`, `rat = 1.023193`, `2.684B`-leaf `BF_EQUIV bad = 0`). Reduced-width checks (`verify_r46_v7_h4_eq19_live.py`, `1.04412/1.01903`) are diagnostic-only; full-width transfer remains a declared premise under `H4-phase1-core`.

**Table 5.1A — `H4` Fixed-Bound Sensitivity (FIXED `P1_G_WIN`, `R46_G_WIN`; `Delta_P1` Above `204.8531 b`):**

| Scenario | True `H4` | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| Point (`204.8528 b`) | `204.8528 b` | `0.9676` | `0.9281` | `0.9451` | `PASS >= 0.39` | `209.5458 b` |
| `L7 EB99` Baseline (`rho_chain_eff=1.0000`) | `204.8531 b` | `0.9676` | `0.9281` | `0.9451` | `PASS >= 0.39` | `209.5461 b` |
| `0.90x` floor (`rho_chain_eff=0.9000`, `lam=3.9960`) | `205.0051 b` | `0.9612` | `0.9219` | `0.9388` | `PASS >= 0.39` | `209.6935 b` |
| **SUBMITTED (`rho_chain_eff=0.5000`, `+1.0000 b`, `lam=2.2200`)** | `205.8531 b` | `0.8728` | `0.8372` | `0.8525` | `PASS >= 0.39` | `210.5229 b` |
| **FORTRESS-3B `rho_chain_eff=0.1250` (`+3.0000 b`)** | `207.8531 b` | `0.4170` | `0.4000` | `0.4073` | `PASS >= 0.39` | `212.5052 b` |
| Boundary `p_os99_strat` (`+3.0486 b`; row `+3.0491 b`) | `207.9022 b` | `0.4065` | `0.3899` | `0.3970` | `BELOW-0.39` | `212.5541 b` |
| Boundary `p_os99_288` (`+3.1276 b`) | `207.9812 b` | `0.3899` | `0.3740` | `0.3808` | `BELOW-0.39` | `212.6328 b` |
| Severe `rho_chain_eff=0.0625` (`+4.0000 b`) | `208.8531 b` | `0.2372` | `0.2276` | `0.2317` | `BELOW-0.39` | `213.5022 b` |

**Table 5.1B — Online (`H1/H2/H3/H5`) & `H12` Fixed-Bound Sensitivity:**

| Scenario | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | `min p_coh` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED (`0.0000 b`)** | `0.8728` | `0.8372` | `0.8525` | `0.8453` | `PASS >= 0.39` | `210.5229 b` |
| `-1.0000 b` (`0.500x`) | `0.8152` | `0.7930` | `0.8349` | `0.7896` | `PASS >= 0.39` | `210.5461 b` |
| `-2.0000 b` (`0.250x`) | `0.6440` | `0.6423` | `0.7295` | `0.6238` | `PASS >= 0.39` | `210.5915 b` |
| Past `p_os99_strat < 0.39` (`-3.2158 b`, cross `-3.2153 b`) | `0.3813` | `0.3899` | `0.4747` | `0.3693` | `BELOW-0.39` | `210.7051 b` |
| Past `p_os99_288 < 0.39` (`-3.1723 b`, cross `-3.1718 b`) | `0.3899` | `0.3984` | `0.4845` | `0.3776` | `BELOW-0.39` | `210.6994 b` |
| Drop all 8 public-seed runs (`H12`, `0.0000 b`) | `0.8728` | `0.8372` | `0.8525` | `0.8453` | `PASS >= 0.39` | `210.5229 b` |

### 5.2 Standard-IV `p = 10` Binding & `2.35B`-Draw Zero-RAM `lo9 + K = 464` Live Audit (`646a33334c16a50241143f866a81be32fb263f2b6dd712c9bc73b6e7bb692ae2`)
`verify_r46_v7_binding_path.py` checks `8,192/8,192` messages (`p = 10`, separable MITM, `rec_k464`, 46R tail; enters no bound); `verify_r46_v7_fips_s32_witness.py` verifies `18` distinct 8-bit digest-XOR-mask pairs (`backsolve_s10_ok = 18/18`; enters no bound). Participant-run exact `2^23` + `2.35B`-draw (`583` raw -> `160` acc `CV_1`s x `14,680,064` draws = `2,348,810,240` draws, `bad_w1 = 0`) live 46R `lo9 + K = 464` audit:
- Exact `2^23 = 8,388,608` census: `ex_s1 = 5,820,428` (`0.69384909`), `ex_s2g = 10,480,949` (`1.24942648`), **`ex_k464 = 593,177` (`0.07071221` -> `593,177 / 2^32` per draw)**, `ex_bad = 0`, `fn_miss = 0/2,911`.
- `58.7M`-draw brute-force causal `lo9` KAT: `bf_lo9 = kat_lo9 = 114,690`, `fn_lo9 = 0`, `fp_lo9 = 0`, `bad_r16 = 0`.
- `2.35B`-draw live census: `LO9 = 4,587,832` (`p = 0.00195326`, Fano `0.034`), `S1 = 3,181,838` (`0.693538`, Fano `0.312`), `S2G = 5,728,425` (`1.248613`, Fano `0.951`), `S2C = 2,027,325` (`0.441892`, Fano `1.766`), **`K464 = 324,089` (`0.07064099` vs exact `0.07071221`, `rat = 0.998993`, Fano `0.984`)**, `W17` uniformity `200,000` samples `max_|z| = 1.6726`.

### 5.3 Participant-Run Archival `288`-Core (`3 x 96`) 46R Panel (`H3`, `H5`, `H6`, `H11`) & Two-Arm CI
Pre-declared consecutive schedule (`cid = 0..287`, `COH_SEEDS = (0x202612274630C001, 0x202612274630C102, 0x202612274630C203)`): **`288/288` retained (`0` dropped, zero outcome selection)**, archival JSONL SHA-256 `ab2f6d93c1d29dddff21f50949de942fdab1c9a4233fbbdf640520b25dbd9dd1`, canonical 288-row JSONL SHA-256 **`e1f69cead922611761839dca7276dc1146ce3068a118f0ec64c2097ff45340bc`** (**no bound depends on any public-seed experiment**):
- **Panel & Stationarity:** `32,590` 46R convergences (`p_fl_mean = 2^-28.177783`), `R_mean = 18.271914` (`[3,285,436, 3,750,784]`), `prod_mean = 2^-23.986240`, `P(F_31|46R) = 4,053/32,590 = 0.124363`, ANOVA `F(2,285) = 1.8989`, 90% TOST **`0.084569 b < 0.100 b`**.
- **Jensen, LTV, & `99.0%` LCBs Under `H6` (`-5e-5` cap deduction):** Pooled `B_g = 1.0` `EB99`: **`p_eb99_bg1 = 0.852489`**; `n = 288` Order-Stat `99.0%` LCB (`delta_99 = 0.0158630101`): **`p_os99_288 = 0.872822`**; Stratified `96/96/96` (`delta_strat = 0.0576838083`): **`p_os99_strat = 0.837194`**; single-cohort LCBs `[`0.847194`, `0.845349`, `0.847948`]` (all `> 0.770`).
- **Single-Core (`M_max = 1`) Two-Phase Composition Under `H1`/`H-PRG` (`H11`):** Across `P1_WIN_OUTERS = 9 * 2^83` counter-indexed `TurboSHAKE128` outers/win with `p_outer >= 2^-205.853137`, `p_win = 1 - (1 - p_outer)^(9*2^83) >= 9.370509623524e-37 >= 2.220000 / P1_G_WIN`; across `P1_G_WIN` windows, `N ~ Bin(P1_G_WIN, p_win)` gives `P(N >= 1) >= 1 - exp(-lam_LCB) = 0.891390891175` (`P(N=0) <= 1.086e-01`). Stopping on `C_1` (`M_max = 1`) and testing against keyed 46R `compress46(IV, B_0)` under `H1`/`H-PRG` gives `P(coll) >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL`.
- **Two-Arm Reduced-Scale Check (`verify_r46_v7_h6_panel_provenance.py` — Enters No Bound):** `288/288` digests + `6` archival cores (`live_r46_hits = 1`, `live_biject_err = 0`) + `255`-trial Arm A vs Arm R (`arch_col = 3`, `rt_no_core = 10`, Newcombe 95% CI `E8` `+0.00093 [-0.00158, +0.00352]`, `tail8` `+0.00000 [-0.00094, +0.00096]`, `biject_err = 0`). **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Complete `288`-core raw archival table (`sum_sg_64/fl_r46/fl_f31`; `prod_i=(sum_sg_64/190464)*(fl_r46/2^35)`, `g1_i=1-exp(-1.360916e+08*prod_i)`; canonical JSONL SHA-256 `e1f69cead922611761839dca7276dc1146ce3068a118f0ec64c2097ff45340bc`):
```text
c000..011: 3446528/100/9 3499416/140/12 3719384/113/13 3708008/124/10 3350464/119/13 3494972/113/13 3536352/113/18 3529020/80/11 3394064/120/15 3388312/110/18 3316352/118/13 3585128/103/5
c012..023: 3581472/129/13 3500064/128/18 3346776/111/14 3526864/98/16 3394394/93/7 3450080/123/22 3324420/132/22 3366210/88/12 3436536/99/10 3620720/102/13 3431513/147/21 3433396/101/15
c024..035: 3410519/122/12 3323744/110/13 3399824/108/9 3320352/127/11 3300708/103/14 3504392/105/12 3580784/120/18 3446744/139/21 3571984/104/16 3454076/112/10 3652034/105/14 3459354/118/17
c036..047: 3449968/115/11 3720632/121/14 3397390/133/18 3599104/128/13 3517736/103/12 3299035/113/16 3299528/119/14 3728184/121/12 3394997/136/14 3634280/103/8 3383668/114/21 3734416/104/13
c048..059: 3540812/110/7 3386017/101/11 3410296/125/13 3679178/123/13 3447200/107/19 3556312/120/21 3743512/88/12 3692776/105/13 3525392/112/14 3296934/116/16 3598592/109/15 3552024/94/8
c060..071: 3559496/103/16 3692800/121/11 3496178/125/10 3331036/118/17 3438010/125/17 3593640/147/16 3318440/96/15 3420916/122/12 3450144/105/16 3553052/111/19 3527008/150/14 3405656/101/8
c072..083: 3480412/101/13 3465167/94/14 3528360/117/15 3565664/108/16 3591320/114/15 3574302/121/17 3605856/127/18 3466760/113/18 3576924/116/10 3723144/101/12 3482836/111/18 3728120/125/22
c084..095: 3743872/149/19 3572432/120/15 3377704/101/11 3362773/113/16 3507936/113/13 3445800/110/15 3421843/112/17 3346500/109/11 3357416/110/21 3431834/122/16 3403288/99/11 3501352/129/17
c096..107: 3339688/104/20 3323014/116/18 3520482/122/17 3435908/124/16 3515520/127/22 3387740/104/14 3643070/110/12 3449998/115/12 3588580/118/10 3411210/109/14 3407412/123/10 3462416/116/11
c108..119: 3451660/98/11 3438910/115/12 3602072/86/5 3570168/116/19 3608760/112/8 3426088/114/13 3287028/120/15 3463786/107/12 3317183/127/14 3609192/91/17 3301392/113/19 3285436/112/13
c120..131: 3447292/124/13 3420078/94/8 3511296/105/7 3332537/119/11 3600464/109/10 3446600/98/12 3544408/116/16 3384856/116/16 3461136/100/13 3396242/114/12 3436208/87/13 3319316/123/14
c132..143: 3704964/114/12 3338526/113/10 3672680/102/10 3478056/117/17 3450688/116/8 3425102/99/15 3297072/135/18 3363257/103/16 3512752/103/11 3518272/102/9 3373232/107/13 3505112/124/16
c144..155: 3387967/116/17 3314204/102/10 3328086/112/9 3447212/92/11 3454428/106/15 3482368/122/16 3739400/117/11 3314040/106/15 3398940/117/12 3470580/114/18 3388376/147/15 3358976/99/11
c156..167: 3501736/115/17 3396816/118/15 3642092/98/15 3507536/114/11 3450640/101/17 3729928/127/11 3565968/121/15 3477552/103/12 3429992/98/13 3392947/123/15 3364264/110/18 3668266/137/20
c168..179: 3322079/129/17 3625818/116/15 3569032/93/14 3318192/109/13 3421260/121/11 3333316/112/9 3444888/117/7 3679472/84/6 3598104/123/20 3439164/111/17 3591368/120/17 3657784/99/8
c180..191: 3398864/110/11 3308904/120/11 3561804/121/17 3451840/114/12 3398177/75/16 3531386/89/9 3379217/119/13 3745272/114/13 3321468/103/12 3739744/128/13 3338052/110/15 3399872/122/21
c192..203: 3720752/103/16 3430656/112/15 3425478/118/15 3409023/106/18 3395410/127/12 3371766/118/17 3306512/113/13 3374792/137/22 3338716/90/12 3346282/114/8 3295960/102/9 3613104/114/12
c204..215: 3580748/108/16 3396653/125/17 3531320/108/18 3613544/117/13 3420840/106/13 3504608/122/14 3477376/107/8 3411825/116/15 3625936/114/14 3371630/114/16 3382652/102/12 3338992/117/13
c216..227: 3613320/112/15 3584840/116/19 3561936/113/14 3698092/96/16 3314696/121/12 3718902/119/21 3563464/107/16 3750784/100/21 3607920/118/14 3448402/101/12 3463224/97/8 3621664/122/6
c228..239: 3436298/108/21 3411544/108/16 3622728/108/12 3296748/118/15 3502336/91/10 3724432/99/24 3330437/109/12 3507368/112/16 3583000/112/15 3442912/120/10 3448180/128/23 3334548/123/18
c240..251: 3290253/98/10 3651320/115/6 3452850/123/12 3441446/100/8 3603128/130/15 3621464/100/10 3386570/119/19 3322952/103/14 3451974/131/19 3709692/91/13 3722836/115/15 3421944/120/13
c252..263: 3310332/116/18 3323156/131/13 3618976/131/16 3547632/103/9 3389590/118/11 3496992/94/10 3439331/133/18 3465304/101/17 3439520/112/18 3298504/132/16 3383411/122/12 3462571/129/16
c264..275: 3491920/109/9 3313444/130/17 3474800/115/17 3481728/110/16 3638248/105/17 3543420/107/18 3392392/121/15 3570664/104/12 3550368/131/19 3408508/104/16 3310048/106/13 3450748/130/18
c276..287: 3741404/130/19 3711040/134/18 3313306/107/9 3317764/111/18 3363776/100/11 3574112/137/17 3402328/94/5 3604888/129/17 3436280/117/11 3692280/120/18 3432536/117/15 3525568/118/17
```

### 5.4 Methodology Calibration on `sha256-r31` (Not Declared as a 46R Experiment)
Pre-declared end-to-end two-phase `B_0 -> CV_1` calibration on `sha256-r31` realized `12/12` distinct complete 128-byte ordinary collisions at `1.0367x` (`+0.0521 b`) of predicted cost (archived witness re-verified in `verify_r46_v7_fips_s32_witness.py`, `r31_cal_wit_ok = 1`). Cited strictly as methodology calibration; not a 46-round experiment.

### 5.5 Eight Pure-Python Public-Seed Experiments (`H12`, `65,379 B <= 65,536 B`, `2x` Byte-Identical — Enters No Bound)
Public-seed derivation (`hashsmash-public-seed-v1`, `target_config_sha256 = f84cc6899e4325886dd4fc21f7fcb1101ccd7943246f965667d9d7ec2dd8d444`): pure-Python stdlib checks only; removing all 8 runs shifts bounds by `0.0000 b`. Verbatim Trial-0 observations:
1. **`r46-p10-v7-consistency`** (`1dc654dcf806ad38a1e6ff36674da7573dbd31a0197eedc2f2718efb4d56607d`, H11 `148/256`; enters no bound): `{"c46_ok":1,"core23_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f20_32k_ok":1,"f19_f18_f15_f14_ok":1,"f17_live_cnt":202,"f10_d11_k6_ok":1,"j8_exact_b":204.71721,"bern_pair":140710.61,"cp_eq19":6007.6,"cp_k464_e4":56.16,"all_kat_ok":1}`
2. **`r46-p10-v7-fips-s32-witness`** (`65e273b7b9e8d03e8755ba8ddcda15c2d5cac2943b7aca84b886528f48574a8d`; enters no bound): `{"fips_sched_dw_ok":1,"s23_core_ok":1,"s24_r23_det_ok":1,"s31_only_h_msb":1,"s32_r31_cancel_eq":1,"s46_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":2391,"p2_prefix_hits":613,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. **`r46-p10-v7-h1h2-h3-smc`** (`03693571e69302a6824ca433a7713deca38a0608fbe46918da6770fdbf201ef6`; enters no bound): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r46_eq":0,"smc_f31_46r":0,"smc_pool_b":99.0,"h1_col24":25,"h1_hit16":1,"h1_hit12":14,"h2_m17_cnt":943,"h2_f31_cnt":3141,"h2_joint_cnt":126,"h2_exp_prod":120.52,"h2_cp99_rat_lo":1.0564,"complete":1}`
4. **`r46-p10-v7-h4-eq19-live`** (`0492184644f30abe3fe961145970b1ee6a6a448539aa9daab3e71b990c23e483`, agg `4,336` outers/arm `lo6 rho=1.04412`, `lo8 rho=1.01903`; diagnostic-only, enters no bound): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":1072,"q_lo6":1024,"rho_lo6":1.04688,"lcb99_lo6":0.94646,"prod_lo8":280,"q_lo8":276,"rho_lo8":1.01449,"lcb99_lo8":0.83317,"n_bridge_fail":0,"complete":1}`
5. **`r46-p10-v7-iv-to-s10-binding`** (`cfa1c98669e2cd69577d24233d013a01afda984f341109f29b1f0a5f9b030dd9`; enters no bound): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k464_rec_ok":32,"tail46_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. **`r46-p10-v7-h6-panel-provenance`** (`c54cedad00c1d95441a5bd0e6073399e354e29d2e23ba4b16e1dc08c297b7527`; enters no bound): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.872822,"p_os99_strat":0.837194,"p_eb99_bg1":0.852489,"coh_min_p_os99":0.845349,"anova_F":1.898897,"tost90_b":0.084569,"f31_given_46r":0.124363,"live_cores":6,"live_r46_hits":1,"live_biject_err":0,"live_p_mean_e9":2.207579,"complete":1}`
7. **`r46-p10-v7-h8-h10-census`** (`bb4388e0181b2371e7235f46d8ba832ebfa01a56a48700219bf2a2c608415bf5`, agg `5,104` DFS calls, `16,384` `lo9` samples, `trips_bdet=0/256`; enters no bound): `{"w21_dfs_calls":1024,"leaves_covered":33554432,"pair_b9p":621,"ex1_b8p":360,"eq19_hits":0,"lo9_samples":64,"mitm_k464_trigs":4,"eq8_kat_ok":1,"trips_bdet":0,"complete":1}`
8. **`r46-p10-v7-h1-balance`** (`807ea13018a5e4ccf906b3102b8b7139e104b3300750d7162e166592f5d60c6f`, `bal_eps_b=0.0614`, `bal_margin_rem_b=2.4386`, `bal_bound_ok=1`; enters no bound): `{"n_p1":4176,"n_p2":4096,"ctr_distinct_ok":1,"cross_win_hd_min":111,"max_bit_dev":0.01724,"max_pair_dev":0.02083,"col16":1,"col24":0,"bal_eps_b":0.0614,"bal_margin_rem_b":2.4386,"bal_bound_ok":1}`

---

## 6. Freestanding Build, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build & Audit (Participant-Run):** `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`x86_64-linux-gnu`), `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wredundant-decls -fstack-usage -c r46_p10_v7.c` PASS; `nm -u` EMPTY; `objdump -d` `0` variable shifts; `0 B` `.rodata*`/`.data`; `0` runtime-indexed local arrays; `-fstack-usage`: `max_fn = 2,528` B, `preproc_chain = 1,120` B, `p1_chain = 7,032` B, `p2_chain = 3,432` B.
- **Live C KAT (Participant-Run):** `LIVE_R46_V7_C_KAT_PASS preproc_ok=1 preproc_dt=0.9476s g_pre_bound=1 ts128_s9_rfc9861=1 p1_v7_536M_ph=14 p1_v7_rh=0 lo9_hits=57334 k464_hits=3982 c46_256=1 entry_ok=1`.
```text
r46_p10_v7.o  :
section                size   addr
.text                442700      0
.data                     0      0
.bss                   2860      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
Total                445631
```
| `.bss` Region (`r46_p10_v7.o`) | Exact Bytes |
|---|---:|
| Runtime-derived preprocessing struct `g_pre_sel` & scalars `g_pre_*` (`0 B` RAM arrays) | `1,468` B |
| Single-core scalars `g_c_*` (`M_max=1`, `28 x 4 B`) | `112` B |
| Phase-1 outer/d5/tree/DFS scalars `g_p1_*`, `g_o_*`, `g_lo_*`, `g_h_*`, `g_in_*`, `g_cs5_*`, `g_bd*`, `g_f0_m..g_f5_m`, `g_hi17_valid` | `456` B |
| Unified 256-bit coin store `g_ts_s0..s3` (`32 B`) + 256-bit counter `g_ts_c0..c3` (`32 B`) + void output lanes `g_ts_w0..41` (`168 B`) | `232` B |
| Output buffers `g_r46_out_m0[128]` / `g_r46_out_m1[128]` (4 bytes packed into each aligned 32-bit word via `store_u32_be`, constant-offset write-enable `2,112 bits` (3*2,112 MUX, 6,336 g), not an addressed-memory bank) + scalar counters (`g_ncores`, `g_r46_found`, `g_win_*`, `g_out_*`, `g_sub_*`, `g_p2_*`) | `576` B |
| ELF alignment padding | `16` B |
| **Total `.bss` (`0 B` RAM tables, `0 B` unitemized)** | **`2,860` B** |

- **Unified Peak Memory (counting the live scalar register working state in the bytes):** `text (442,732) + data (0) + bss (2,860) + stack-and-live-state envelope (8,192 B >= max(1,120,7,032,3,432) + 256 + 256 + 512 = 8,056 B, which counts the live scalar register working state in the bytes)` = **`453,784` B (`443.1 KiB <= 1,048,576` B, `594,792` B headroom, `0 B` RAM tables)** -> **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R=46 v7 (Route-B Exhibited Zero-Hardcode Preprocessing + Champion #03 FORTRESS-3B + Ultra-Lean v7 9-Outer TurboSHAKE128/Dual-Precomp/Lazy-Stage-C/Fused-Pair-Split-Ex1/K_f=1 Phase-1 + lo9 K=464 Phase-2, ZERO RAM tables, 0 addressed_memory_caps, 100% whole-unit B_det, ZERO CP99): D_46=72546, N_46=80606, M_proc=1, preprocessing_path_witness_generation=758430475373227, P1_WIN_OUTERS=87042659012253300578844672, P1_WIN_W21=89131682828547379792736944128, P1_G_WIN=2369134752742741839579336738165221709, B_P0_INIT=1539, B_WIN_P1=71222832834236937334481383148048, B_pre=168736488456377561520518821367681818549903580712319218898258765948798 (2^210.499274 D_46), R46_G_WIN=12831775717379621956678751, WIN_P2_EXP_DRAWS=20246800831795838576070789142190208581632, R46_CAP_G1=3, target_compressions=76990654304277731740072506, B_WIN_P2_TOT=217025793988300786245807419739930016355337, B_online=2784826313344110367604557501963584895593939436019451261510373344087 (2^204.578233 D_46), top_level_dispatcher=25107, B_TOTAL=171521314769721671888123378869645403445497520148338670159769139317992, time_log2=210.522889872507, memory_log2_bytes=20 (peak 453784 B <= 1,048,576 B).
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean Gate Lowering (collision-gates-v3, AND/OR/XOR=1g, NOT/wire/const-shift=0g): 1b 2:1 MUX=3g; w-bit write-enable=3*w g (wb); 1-hot decode=3g/site (dc); universal K_f-site LOCAL_NOINLINE call-frame=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f g/call; 0 static const arrays, 0 RAM tables, 0 addressed_memory_caps, 0 signed ints, 0 int8/int16 rows. All Phase-0 helpers decomposed into XOR/AND/OR/adder/compare/mux gates in Table 2.5B (s0/s1=128g (64 XOR + 96 OR/rot), bigS=160g (64 XOR + 96 OR/rot), ds0/ds1=564g (1 adder + 1 sub + 2 s0 XOR), carry_compat=414g (4 XOR/AND/OR + compare), cc_fixed=771g (XOR/AND/OR + compare), popcnt32=1,410g (32 bit-adder/XOR/AND), gf_init=3,264g (32x32 XOR/mux), gf_add=22,873g (32-bit XOR/mux/compare), gf_solve=36,064g (32-step XOR/mux/compare), build_sheet=1,458,152g (31-step gf_add XOR/compare), build_both=2,180,041g (31-step dual gf_add XOR/compare), apply_poly=30,080g (32-bit AND/XOR/mux), scatter=29,024g (32-bit AND/OR/mux), signed_pat=37,856g (32-bit adder/XOR/mux), cc_first=26,146g (XOR/AND/OR/compare), cc_next=31,802g (adder/XOR/AND/compare), im12_build=2,005,728g (32-bit XOR/AND/adder), im12_eval=3,000g (32-bit XOR/AND/mux), d11_seen=9,740g (38-step compare/mux), d11_push=10,278g (38-step mux/write-enable), sha256_round=2,582g (adder/XOR/AND/OR), loop_step=378g (adder + compare + decode), loop_fix=224g (compare + decode)).
[LEDGER-CITE:PTR_TARGET_AUDIT] Zero dynamically indexed RAM arrays exist anywhere in r46_p10_v7.c (0 addressed_memory_caps rows): preprocess_select_path_and_witness, bind_preproc_sel, init_ts128_seed, bool_turboshake128_s9, all Phase-1 functions, and all Phase-2 functions operate strictly on plain scalars/by-value structs (0 [idx] array indexing); externally visible constant-offset output buffers g_r46_out_m0[128] and g_r46_out_m1[128] (4 bytes packed into each aligned 32-bit word via store_u32_be at compile-time literal offsets, not an addressed-memory bank) are billed inline via write-enable 2,112 bits (3*2,112 MUX, 6,336 g) in A4c_confirm_out inside p2_ctrl_wb_frame_direct.
[LEDGER-CITE:C99_INT32_PROMOTION] Strictly 32-bit/64-bit integer_caps_by_width ONLY (0 int8_*/int16_* categories; u32/u64 arithmetic everywhere; output bytes g_r46_out_m0/g_r46_out_m1 billed via write-enable wb=2,112 bits (3*2,112 MUX, 6,336 g) in A4c_confirm_out).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons in r46_p10_v7.c; all counters/guards are unsigned u32/u64 covered by int32_ucompare and int64_ucompare.
[LEDGER-CITE:PREPROC_PATH_SETUP] preprocessing_path_witness_generation (count=1, exhibited zero-hardcode freestanding C99 preprocess_select_path_and_witness(preproc_sel_t *sel) with program-enforced u32 loop/stage bounds and +1 terminating exit tests, Table 2.5B) = 64*1760284+832 + 64*39134+317538 + 512*40092+416 + 16777216*1754+8897120 + 1024*1478218 + 16777216*2846+140310634 + 67108864*1466618+29229056 + 1048576*272328+19972096 + 293601280*1460136 + 67108864*2951604+12507136 + 67108864*66920+69702016 + 280*1465340+251446 + 18350080*67244+4831662080 + 536870912*1584+121410 + 3*2216267+1324656 + 10976*27347+737220 + 8192*1458852+3866 + 64*19602868 + 33554432*33563 + 67108864*4890+9863168 + 32768*4902787+264 + 131072*1458884+34990 + 32*18578868 + 4194304*63419 + 134217728*14196+19726336 + 32768*1532586 + 671088640*33110+73359938 + 16384*1458468 + 256*11438+320 = 758430475373227 g.
[LEDGER-CITE:PREPROC_PATH_SUM] preprocessing_path_witness_generation = 64*1760284+832 + 64*39134+317538 + 512*40092+416 + 16777216*1754+8897120 + 1024*1478218 + 16777216*2846+140310634 + 67108864*1466618+29229056 + 1048576*272328+19972096 + 293601280*1460136 + 67108864*2951604+12507136 + 67108864*66920+69702016 + 280*1465340+251446 + 18350080*67244+4831662080 + 536870912*1584+121410 + 3*2216267+1324656 + 10976*27347+737220 + 8192*1458852+3866 + 64*19602868 + 33554432*33563 + 67108864*4890+9863168 + 32768*4902787+264 + 131072*1458884+34990 + 32*18578868 + 4194304*63419 + 134217728*14196+19726336 + 32768*1532586 + 671088640*33110+73359938 + 16384*1458468 + 256*11438+320 = 758,430,475,373,227 g.
[LEDGER-CITE:P0_DIRECT] p0_ctrl_wb_frame_direct = 3*1 (dc) + 3*512 (wb: 4x64b g_ts_s0..s3 + 4x64b g_ts_c0..c3) = 1539 g (P0 init_ts128_seed count=1; K_f=1 frame 3g billed once in Table 4.4).
[LEDGER-CITE:P1_DIRECT] p1_ctrl_wb_frame_direct = 3*1448396925557803296160495960082 (dc) + 3*8572146894415405881238606581760 (wb) + 617271385370377912466263839477 (Table 3.3: bool_turboshake128_s9:9,671,406,556,917,033,397,649,408*3 + phase1_run_outer:87,042,659,012,253,300,578,844,672*27 + phase1_run_w21_1024:87,042,659,012,253,300,578,844,672*3 + phase1_load_wlow_full:174,085,318,024,506,601,157,689,344*3 + phase1_precomp_d5:174,085,318,024,506,601,157,689,344*3 + phase1_run_stage_bc:13,884,632,835,556,467,094,046,375,936*3 + phase1_dispatch_m05:13,792,273,858,826,669,589,859,926,016*3 + dfs20_b6:23,353,626,974,034,345,972,549,550,080*3 + dfs20_b7_to_b30_dag:151,563,126,708,500,762,931,113,230,336*3 + phase1_close_eq19_hit:2,045,091,627,663,360,000,000,000*3 + phase1_close_eq18_hit:1,180,591,620,717,411,303,424*99 + phase1_try_f17:238,479,507,384,917,083,291,648*24318 + phase1_close_eq17_hit:281,488,532,701,184*99 + phase1_close_eq16_hit:171,091,632,848,896*99 + phase1_close_eq14_hit:679,968,484,884,481*99 + phase1_close_eq13_hit:21,758,991,516,303,361*99 + verify_phase1_core_r46:15,405,365,993,542,779,588*99 + phase1_run_subwindow:4,398,046,511,104*99 + phase1_run_window:1*99) = 30678902845290005444663571465003 g/win x P1_G_WIN=2369134752742741839579336738165221709.
[LEDGER-CITE:P1_BOOL_TS128] p1_bool_turboshake128 = 9671406556917033397649408 * 77568 = 750191663806940446588869279744 g/win x P1_G_WIN=2369134752742741839579336738165221709 (Table 2.5A; 12 rounds x [3,200 Theta XOR + 1,600 Chi AND + 1,600 Chi XOR + 64 Iota XOR] = 77,568 g; 0 absorb/pad gates from zero-initialized sponge; g_ts_w0..41 [1,344 b] + g_ts_c0..c3 [256 b] = 1,600 b write-enable billed in D1_rng_ts128_s9 wb).
[LEDGER-CITE:P1_BOOL_PRECOMP] p1_bool_v7_precomp = 174085318024506601157689344 * 2946 = 512855346900196447010552807424 g/win x P1_G_WIN=2369134752742741839579336738165221709 (Table 2.5A).
[LEDGER-CITE:P1_BOOL_TREE] p1_bool_v7_tree = 87042659012253300578844672*(1472+20950) + 2785365088392105618523029504*926 + 13884632835556467094046375936*237 + 14249670695979268974418329600*146 + 17363487625843117589859926016*98 + 13792273858826669589859926016*140 + 8650957487346093589859926016*227 + 818036651069847599627370496*1402 + 8620171161766096197860196352*15 = 16774525905286029568815589752832 g/win x P1_G_WIN=2369134752742741839579336738165221709 (Table 2.5A).
[LEDGER-CITE:P1_BOOL_DFS] p1_bool_v7_dfs = 23353626974034345972549550080*79 + 126993593155557863789879623680*53 + 150745090057430915331485859840*49 + 47500948564544495929629081600*47 + 23749451662671444388022845440*42 + 1556908464935623064836636672*21 + 11632833108564979757300580352*45 = 19748300501022259110367463473152 g/win x P1_G_WIN=2369134752742741839579336738165221709 (Table 2.5A).
[LEDGER-CITE:P2_DIRECT] P2 direct/win (incl. constant-offset output buffers g_r46_out_m0 and g_r46_out_m1, 4 bytes packed into each aligned 32-bit word via store_u32_be, write-enable 2,112 bits (3*2,112 MUX, 6,336 g) in A4c_confirm_out): 3*1204708452425003773873094015364892721176 (dc) + 3*9043232710966589420431905170111598696768 (wb) + 1148722252989018063035941583488693590663 (Table 4.2C: r46v7_s2_pb0_or_pb1:27,684,873,506,132,780,075,114,145,068,724,781,056*3 + inc_p2_s2g_hi:3,329,268,371,021,437,876,134,712,657,510,924,288*174 + inc_p2_s2c_hi:1,186,494,588,394,401,645,239,159,650,529,574,912*174 + check_p2_k464_w17:2,827,516,931,927,685,081,521,825,068,724,781,056*99 + confirm_candidate_r46:7,083,549,724,304,467,820,544,000,000,000*99 + compress46_reg:6*3846 + run_subwindow_r46:1,180,591,620,717,411,303,424*99 + run_window_r46:1*99) = 31892545743163797645950939139918167844495 g/win x R46_G_WIN=12831775717379621956678751.
[LEDGER-CITE:P2_BOOL_K6_LO9] p2_bool_k6_lo9 = 1381292196240551816626797411303424*1536 + 353610802237581265056460137293676544*128 + 5657772835801300240903362196698824704*6721 = 38073275076920374808629062982410153492480 g/win x R46_G_WIN=12831775717379621956678751 (Table 2.5D).
[LEDGER-CITE:P2_BOOL_LO9_HDR] p2_bool_lo9_hdr = 39903996780557987065552545068724781056*1444 = 57621371351125733322657875079238583844864 g/win x R46_G_WIN=12831775717379621956678751 (Table 2.5D).
[LEDGER-CITE:P2_BOOL_S1] p2_bool_s1_k464 = 39903996780557987065552545068724781056*1254 = 50039611962819715780202891516180875444224 g/win x R46_G_WIN=12831775717379621956678751 (Table 2.5D).
[LEDGER-CITE:P2_BOOL_S2] p2_bool_s2_k464 = 27684873506132780075114145068724781056*174 + 49958363656068935867453465026422112256*116 + 3329268371021437876134712657510924288*37 + 17816756916663392404020169921701871616*66 + 1186494588394401645239159650529574912*43 + 2827516931927685081521825068724781056*35 = 12061409420317105642375326510561443708928 g/win x R46_G_WIN=12831775717379621956678751 (Table 2.5D).
[LEDGER-CITE:TARGET_COMP_A5] target_compressions = 2 * R46_CAP_G1 (6 calls/win) * R46_G_WIN (12831775717379621956678751) = 76990654304277731740072506 compress46_reg calls at N_46=80606 g/call (0 compress46_reg internals in p2_*).
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count=1, Table 4.4): r46_p10_v7_attack (22,642 g, incl. g_ncores/g_p1_found/g_r46_found 288g + preprocess_select_path_and_witness K_f=1 W_r=32 frame 99g + guard 162g + bind_preproc_sel(&g_pre_sel) 21,631g + init_ts128_seed K_f=1 frame 3g + phase1/phase2 K_f=1 W_r=32 frames 99g each) + phase1_collect_routeB_cores entry/exit (1,343 g) + phase2_online_r46 entry/exit (1,122 g) = 25,107 g.
[LEDGER-CITE:P1_int32_add] P1/win count=3683240604818396092972400640 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 154 g).
[LEDGER-CITE:P1_int32_and] P1/win count=5269676672129019181289963520 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 32 g).
[LEDGER-CITE:P1_int32_equal] P1/win count=91371328530707314676596740 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 63 g).
[LEDGER-CITE:P1_int32_not_equal] P1/win count=3377862392414208000 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 63 g).
[LEDGER-CITE:P1_int32_or] P1/win count=2123634271153120737155350528 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 32 g).
[LEDGER-CITE:P1_int32_subtract] P1/win count=7210100743227126043067285504 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 154 g).
[LEDGER-CITE:P1_int32_ucompare] P1/win count=714547243404519031114301441 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 125 g).
[LEDGER-CITE:P1_int32_xor] P1/win count=5953747411350377387991760896 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 32 g).
[LEDGER-CITE:P1_int64_add] P1/win count=909112216350201139379044354 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 314 g).
[LEDGER-CITE:P1_int64_equal] P1/win count=29014219670751100192948226 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 127 g).
[LEDGER-CITE:P1_int64_ucompare] P1/win count=1063854924175106863058124802 x P1_G_WIN=2369134752742741839579336738165221709 (cap: 253 g).
[LEDGER-CITE:P2_int32_add] P2/win count=75168522613984134919369559458935996416 x R46_G_WIN=12831775717379621956678751 (cap: 154 g).
[LEDGER-CITE:P2_int32_and] P2/win count=54777096282148786170263830163028443136 x R46_G_WIN=12831775717379621956678751 (cap: 32 g).
[LEDGER-CITE:P2_int32_equal] P2/win count=17816771083762841012955811009701871616 x R46_G_WIN=12831775717379621956678751 (cap: 63 g).
[LEDGER-CITE:P2_int32_not_equal] P2/win count=5655189701949304861335702105449562115 x R46_G_WIN=12831775717379621956678751 (cap: 63 g).
[LEDGER-CITE:P2_int32_or] P2/win count=76159452699069932819707244328062550037 x R46_G_WIN=12831775717379621956678751 (cap: 32 g).
[LEDGER-CITE:P2_int32_select] P2/win count=13147178109550758890314587481047040 x R46_G_WIN=12831775717379621956678751 (cap: 96 g).
[LEDGER-CITE:P2_int32_subtract] P2/win count=40801284446824085026706242065452236800 x R46_G_WIN=12831775717379621956678751 (cap: 154 g).
[LEDGER-CITE:P2_int32_ucompare] P2/win count=9224012826245220908409081566054055937 x R46_G_WIN=12831775717379621956678751 (cap: 125 g).
[LEDGER-CITE:P2_int32_xor] P2/win count=82649315436782946130974236849104486424 x R46_G_WIN=12831775717379621956678751 (cap: 32 g).
[LEDGER-CITE:P2_int64_add] P2/win count=8287753177443310899760784467820546 x R46_G_WIN=12831775717379621956678751 (cap: 314 g).
[LEDGER-CITE:P2_int64_equal] P2/win count=2 x R46_G_WIN=12831775717379621956678751 (cap: 127 g).
[LEDGER-CITE:P2_int64_ucompare] P2/win count=31157584335130491375120574096343042 x R46_G_WIN=12831775717379621956678751 (cap: 253 g).

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r46_p10_v7.c`, SHA-256 `87db85abc8de93ff7053c127668dc821b9d772f38928e8e292d8ebc967a303ef`, `224,440` B)

```c
#include <stdint.h>
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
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
#define SHA256_K_42 0xc24b8b70u
#define SHA256_K_43 0xc76c51a3u
#define SHA256_K_44 0xd192e819u
#define SHA256_K_45 0xd6990624u
#define R46_MAX_CORES 1u
#define B31_DK 0x80000000u
#define PREPROC_P0_TR 32u
#define PREPROC_P1B_Q 8u
#define PREPROC_P1C_Q 512u
#define PREPROC_P2_Q 128u
#define PREPROC_P2_CHI 32u
#define PREPROC_P2_CLO 4096u
#define PREPROC_P2_SH_CAP 1024u
#define PREPROC_P3_Q19 256u
#define PREPROC_P3_CA 512u
#define PREPROC_P3_CB 128u
#define PREPROC_P3_C19_CAP 32768u
#define PREPROC_P3_Q18 2048u
#define PREPROC_P3_G19_CAP 4096u
#define PREPROC_P3_F15_CAP 512u
#define PREPROC_P3_YC 8u
#define PREPROC_P3_YB 2u
#define PREPROC_P3_YA 8192u
#define PREPROC_P3_G14_CAP 16u
#define PREPROC_P4_W10_CAP 256u
#define PREPROC_P4_W10_LIM 2097152u
#define PREPROC_P6_CM 8192u
#define PREPROC_P6_SH_CAP 64u
#define PREPROC_P6_C13_LIM 524288u
#define PREPROC_P6_CC_CAP 16384u
#define PREPROC_P6_HIT_CAP 32768u
#define PREPROC_P7_CHI 32u
#define PREPROC_P7_CLO 4096u
#define PREPROC_P7_SH_CAP 32u
#define PREPROC_P7_C11_LIM 131072u
#define PREPROC_P7_CC_CAP 32768u
#define PREPROC_P7_G11_CAP 32768u
#define PREPROC_P7_F12_CAP 256u
#define PREPROC_P7_C12_LIM 262144u
#define PREPROC_P7_G12_CAP 16384u
#define PREPROC_P8_RING 256u
#ifndef P1_WIN_SUB_HI
#define P1_WIN_SUB_HI 2097152u
#endif
#ifndef P1_WIN_SUB_LO
#define P1_WIN_SUB_LO 2097152u
#endif
#ifndef P1_SUB_HI
#define P1_SUB_HI 2097152u
#endif
#ifndef P1_SUB_LO
#define P1_SUB_LO 1048576u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 128431052291729454ULL
#endif
#ifndef P1_G_WIN_LO
#define P1_G_WIN_LO 6387133458644724045ULL
#endif
#define P1_SUB_M01_HI_CAP 451000000000000ULL
#define P1_SUB_M03_HI_CAP 216000000000000ULL
#define P1_SUB_M04_HI_CAP 564000000000000ULL
#define P1_SUB_M05_HI_CAP 448000000000000ULL
#define P1_SUB_B6_HI_CAP 354000000000000ULL
#define P1_SUB_B9_HI_CAP 281000000000000ULL
#define P1_SUB_B17_CAP 186000000000000ULL
#define P1_SUB_PAIR_HI_CAP 1925000000000000ULL
#define P1_SUB_EX1S_HI_CAP 360000000000000ULL
#define P1_SUB_EX1F_HI_CAP 360000000000000ULL
#define P1_CAP_EQ19 465000000000ULL
#define P1_CAP_EQ18 268435456u
#define P1_CAP_EQ17 281488532701184ULL
#define P1_CAP_EQ16 171091632848896ULL
#define P1_CAP_EQ14 679968484884481ULL
#define P1_CAP_EQ13 21758991516303361ULL
#ifndef R46_P2_SUB_HI
#define R46_P2_SUB_HI 16777216u
#endif
#ifndef R46_P2_SUB_LO
#define R46_P2_SUB_LO 16777216u
#endif
#ifndef R46_P2_SUB_C
#define R46_P2_SUB_C 4194304u
#endif
#ifndef R46_SUB_TOP
#define R46_SUB_TOP 16384u
#endif
#ifndef R46_SUB_OUT
#define R46_SUB_OUT 16384u
#endif
#ifndef R46_SUB_IN
#define R46_SUB_IN 16384u
#endif
#ifndef R46_G_WIN_HI
#define R46_G_WIN_HI 695611ULL
#endif
#ifndef R46_G_WIN_LO
#define R46_G_WIN_LO 17625522447047521375ULL
#endif
#define R46_SUB_CAP_ACC 1170000000000ULL
#define R46_SUB_CAP_LO9 33800000000000000ULL
#define R46_SUB_CAP_S1 23450000000000000ULL
#define R46_SUB_CAP_S2G_HI 2820000000000000ULL
#define R46_SUB_CAP_S2C_HI 1005000000000000ULL
#define R46_SUB_CAP_K464 2395000000000000ULL
#define R46_SUB_CAP_W17 6000000000ULL
#define R46_CAP_G1 3u
typedef struct{u32 w[8];}state8_t;
typedef struct{u32 w[16];}blk16_t;
ALWAYS_INLINE u32 rotr(u32 x,u32 n){return (x>>n)|(x<<(32u-n));}
ALWAYS_INLINE u32 s0(u32 x){return rotr(x,7u)^rotr(x,18u)^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){return rotr(x,17u)^rotr(x,19u)^(x>>10u);}
ALWAYS_INLINE u32 S0(u32 x){return rotr(x,2u)^rotr(x,13u)^rotr(x,22u);}
ALWAYS_INLINE u32 S1(u32 x){return rotr(x,6u)^rotr(x,11u)^rotr(x,25u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}
ALWAYS_INLINE void store_u32_be(u8 *dst,u32 v){
dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)v;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 kv){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+kv+w,t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
ALWAYS_INLINE u32 bit_at(u32 x,u32 b){return (x>>b)&1u;}
ALWAYS_INLINE u32 shl_at(u32 x,u32 b){return x<<b;}
ALWAYS_INLINE u32 bool_not1(u32 x){return (~x)&1u;}
ALWAYS_INLINE u32 bool_xor_const(u32 x,u32 c){return x^c;}
ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
ALWAYS_INLINE u32 bool_s0_61(u32 x){return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 bool_ne32_0(u32 x){u32 a=x|(x>>16u);a|=a>>8u;a|=a>>4u;a|=a>>2u;return (a|(a>>1u))&1u;}
ALWAYS_INLINE u32 bool_ne64_0(u64 x){return bool_ne32_0((u32)x|(u32)(x>>32u));}
ALWAYS_INLINE u32 bool_lfsr3(u32 x){return (((x<<1u)&0x7u)|(((x>>2u)^(x>>1u))&1u));}
ALWAYS_INLINE u32 bool_eq3_1(u32 x){return (((x&1u)&(~(((x>>1u)|(x>>2u))&1u)))&1u);}
ALWAYS_INLINE u32 bool_lfsr4(u32 x){return (((x<<1u)&0xFu)|(((x>>3u)^(x>>2u))&1u));}
ALWAYS_INLINE u32 bool_eq4_1(u32 x){return (((x&1u)&(~(((x>>1u)|(x>>2u)|(x>>3u))&1u)))&1u);}
ALWAYS_INLINE u32 bool_inc7(u32 x){return (x+1u)&0x7Fu;}
ALWAYS_INLINE u32 bool_inc9(u32 x){return (x+1u)&0x1FFu;}
ALWAYS_INLINE u32 bool_inc11(u32 x){return (x+1u)&0x7FFu;}
ALWAYS_INLINE u32 bool_inc12(u32 x){return (x+1u)&0xFFFu;}
ALWAYS_INLINE u32 bool_inc19(u32 x){return (x+1u)&0x7FFFFu;}
ALWAYS_INLINE u32 bool_inc20(u32 x){return (x+1u)&0xFFFFFu;}
ALWAYS_INLINE u32 bool_inc22(u32 x){return (x+1u)&0x3FFFFFu;}
ALWAYS_INLINE u32 bool_inc23(u32 x){return (x+1u)&0x7FFFFFu;}
ALWAYS_INLINE u32 bool_inc24(u32 x){return (x+1u)&0xFFFFFFu;}
static u32 g_pre_a22,g_pre_e22,g_pre_kw22l,g_pre_kw22r,g_pre_k21r,g_pre_k20r,g_pre_kw19l,g_pre_kw19r,g_pre_dw18_10;
static u32 g_pre_u0_keep,g_pre_u0_set,g_pre_m_a21_inv,g_pre_a1_21,g_pre_a2_21;
static u32 g_pre_u2_keep,g_pre_e1_22_set,g_pre_e2_22_set,g_pre_m_e21_inv,g_pre_e1_21,g_pre_cg25_u4,g_pre_core_de20;
static u32 g_pre_core_xa,g_pre_ring_apm,g_pre_core_me4_2q,g_pre_core_ve4_2q;
static u32 g_pre_core_m_a21,g_pre_core_m_e22,g_pre_core_m_e21,g_pre_u0_mask,g_pre_u2_mask;
static u32 g_pre_a1_xor_a2,g_pre_e1_xor_e2,g_pre_img22,g_pre_w22_ref,g_pre_w21_ref;
static u32 g_pre_k6_sup_inv,g_pre_k6_0,g_pre_k6_1,g_pre_neg_dw21,g_pre_tgt16;
static u32 g_pre_dw21,g_pre_dw20,g_pre_dw19,g_pre_dw18,g_pre_dw17,g_pre_dw16,g_pre_dw15,g_pre_dw14,g_pre_dw13,g_pre_dw10;
static u32 g_pre_w19_fix,g_pre_w18_0,g_pre_w18_1,g_pre_w15_0,g_pre_w15_1,g_pre_w15_2,g_pre_w15_3,g_pre_w14_wit,g_pre_w10_wit;
static u32 g_pre_w21b_0,g_pre_w21b_1,g_pre_w21b_2,g_pre_w21b_3,g_pre_w21b_4,g_pre_w21b_5,g_pre_w21b_6,g_pre_w21b_7,g_pre_w21b_8,g_pre_w21b_9,g_pre_f20_base_hi;
static u32 g_pre_w1_0,g_pre_w1_1,g_pre_w1_2,g_pre_w1_3;
static u32 g_pre_w3_0,g_pre_w3_1,g_pre_w3_2,g_pre_w3_3,g_pre_w3_4,g_pre_w3_5,g_pre_w3_6,g_pre_w3_7;
static u32 g_pre_f17_d6_d0,g_pre_f17_d6_b0,g_pre_f17_d6_d1,g_pre_f17_d6_b1;
static u32 g_pre_f17_d6_v0,g_pre_f17_d6_v1,g_pre_f17_d6_v2,g_pre_f17_d6_v3,g_pre_f17_d6_v4,g_pre_f17_d6_v5;
static u32 g_pre_f17_d5_d0,g_pre_f17_d5_b0,g_pre_f17_d5_d1,g_pre_f17_d5_b1;
static u32 g_pre_f17_d5_v0,g_pre_f17_d5_v1,g_pre_f17_d5_v2,g_pre_f17_d5_v3,g_pre_f17_d5_v4;
static u32 g_pre_f17_d1_d0,g_pre_f17_d1_b0,g_pre_f17_d1_d1,g_pre_f17_d1_b1,g_pre_f17_d1_d2,g_pre_f17_d1_b2,g_pre_f17_d1_d3,g_pre_f17_d1_b3,g_pre_f17_d1_v0;
static u32 g_pre_f17_s_d0,g_pre_f17_s_b0,g_pre_f17_s_d1,g_pre_f17_s_b1;
static u32 g_pre_d11_0,g_pre_d11_1,g_pre_d11_2,g_pre_d11_3,g_pre_d11_4,g_pre_d11_5,g_pre_d11_6,g_pre_d11_7,g_pre_d11_8,g_pre_d11_9,g_pre_d11_10,g_pre_d11_11,g_pre_d11_12,g_pre_d11_13,g_pre_d11_14,g_pre_d11_15,g_pre_d11_16,g_pre_d11_17,g_pre_d11_18,g_pre_d11_19,g_pre_d11_20,g_pre_d11_21,g_pre_d11_22,g_pre_d11_23,g_pre_d11_24,g_pre_d11_25,g_pre_d11_26,g_pre_d11_27,g_pre_d11_28,g_pre_d11_29,g_pre_d11_30,g_pre_d11_31,g_pre_d11_32,g_pre_d11_33,g_pre_d11_34,g_pre_d11_35,g_pre_d11_36,g_pre_d11_37;
static u32 g_pre_w11_0,g_pre_w11_1,g_pre_w11_2,g_pre_w11_3,g_pre_w11_4,g_pre_w11_5,g_pre_w11_6,g_pre_w11_7,g_pre_w11_8,g_pre_w11_9,g_pre_w11_10,g_pre_w11_11,g_pre_w11_12,g_pre_w11_13,g_pre_w11_14,g_pre_w11_15,g_pre_w11_16,g_pre_w11_17,g_pre_w11_18,g_pre_w11_19,g_pre_w11_20,g_pre_w11_21,g_pre_w11_22,g_pre_w11_23,g_pre_w11_24,g_pre_w11_25,g_pre_w11_26,g_pre_w11_27,g_pre_w11_28,g_pre_w11_29,g_pre_w11_30,g_pre_w11_31,g_pre_w11_32,g_pre_w11_33,g_pre_w11_34,g_pre_w11_35,g_pre_w11_36,g_pre_w11_37;
static u32 g_ncores,g_p1_found;
static u32 g_c_A2,g_c_A3,g_c_A4,g_c_A5,g_c_A6,g_c_A7,g_c_A8,g_c_A9;
static u32 g_c_CR_BASE,g_c_WL_11,g_c_WL_12,g_c_WL_13,g_c_WL_15,g_c_DW11,g_c_DW12;
static u32 g_c_W16,g_c_W17,g_c_W18,g_c_W20,g_c_W21_BASE;
static u32 g_c_L21_0,g_c_L21_1,g_c_L21_2,g_c_L21_3,g_c_L21_4,g_c_L21_5,g_c_L21_6,g_c_L21_7;
static u32 g_in_u0,g_in_u1,g_in_u2,g_in_u3,g_in_u4,g_in_u5;
static u32 g_p1_AL15,g_p1_AR15,g_p1_AL14,g_p1_AR14,g_p1_T18L,g_p1_T18R,g_p1_T17L,g_p1_T17R,g_p1_T16L,g_p1_T16R;
static u32 g_p1_CE17L,g_p1_CE17R,g_p1_T16sL,g_p1_T16sR,g_p1_c16sL,g_p1_c16sR,g_p1_ne19L,g_p1_ne19R,g_p1_EL18,g_p1_ER18;
static u32 g_p1_c15sL,g_p1_c15sR,g_p1_bA11sL,g_p1_bA11sR,g_p1_bd_o,g_o_ne18L,g_o_ne18R,g_o_w21_low,g_o_w21_hi5,g_p1_f20_base;
static u32 g_lo_c16L,g_lo_c16R,g_lo_c12L,g_lo_c12R,g_lo_c15L,g_lo_c15R,g_lo_bA11L,g_lo_bA11R,g_lo_axL,g_lo_axR,g_lo_e17L,g_lo_e17R,g_lo_a13L,g_lo_a13R;
static u32 g_h_c16L,g_h_c16R,g_h_c12L,g_h_c12R,g_h_c15L,g_h_c15R,g_h_bA11L,g_h_bA11R,g_h_axL,g_h_axR,g_h_e17L,g_h_e17R,g_h_a13L,g_h_a13R,g_h_bd;
static u32 g_bd_lo,g_bd_cy9,g_bd9_valid,g_hi17_valid;
static u32 g_out_m01_lo,g_out_m01_hi,g_out_m03_lo,g_out_m03_hi,g_out_m04_lo,g_out_m04_hi,g_out_m05_lo,g_out_m05_hi;
static u32 g_out_b6_lo,g_out_b6_hi,g_out_b9_lo,g_out_b9_hi,g_out_b17_patch;
static u32 g_out_pair_lo,g_out_pair_hi,g_out_ex1s_lo,g_out_ex1s_hi,g_out_ex1f_lo,g_out_ex1f_hi;
static u64 g_sub_m01_hi,g_sub_m03_hi,g_sub_m04_hi,g_sub_m05_hi,g_sub_b6_hi,g_sub_b9_hi,g_sub_b17_patch;
static u64 g_sub_pair_hi,g_sub_ex1s_hi,g_sub_ex1f_hi,g_sub_n_eq19;
static u32 g_sub_n_eq18;
static u64 g_win_n_eq17,g_win_n_eq16,g_win_n_eq14,g_win_n_eq13;
static u64 g_p2_win_hi,g_p2_win_lo;
static u64 g_sub_n_acc,g_sub_n_lo9,g_sub_n_s1,g_sub_n_s2g_hi,g_sub_n_s2c_hi,g_sub_n_k464,g_sub_n_w17;
static u32 g_p2_cv_lo9,g_p2_cv_s1,g_p2_cv_s2g_lo,g_p2_cv_s2g_hi,g_p2_cv_s2c_lo,g_p2_cv_s2c_hi,g_p2_cv_k464;
static u32 g_p2_s2_hit,g_p2_s2_w1,g_win_n_g1;
u32 g_r46_found;u8 g_r46_out_m0[128];u8 g_r46_out_m1[128];
#define TS_RND(RC) do{ \
u64 _c0=a0^a5^a10^a15^a20,_c1=a1^a6^a11^a16^a21,_c2=a2^a7^a12^a17^a22,_c3=a3^a8^a13^a18^a23,_c4=a4^a9^a14^a19^a24;\
u64 _d0=_c4^((_c1<<1u)|(_c1>>63u)),_d1=_c0^((_c2<<1u)|(_c2>>63u)),_d2=_c1^((_c3<<1u)|(_c3>>63u)),_d3=_c2^((_c4<<1u)|(_c4>>63u)),_d4=_c3^((_c0<<1u)|(_c0>>63u));\
u64 _b0=(a0^_d0),_b1=(((a6^_d1)<<44u)|((a6^_d1)>>20u)),_b2=(((a12^_d2)<<43u)|((a12^_d2)>>21u)),_b3=(((a18^_d3)<<21u)|((a18^_d3)>>43u)),_b4=(((a24^_d4)<<14u)|((a24^_d4)>>50u));\
u64 _b5=(((a3^_d3)<<28u)|((a3^_d3)>>36u)),_b6=(((a9^_d4)<<20u)|((a9^_d4)>>44u)),_b7=(((a10^_d0)<<3u)|((a10^_d0)>>61u)),_b8=(((a16^_d1)<<45u)|((a16^_d1)>>19u)),_b9=(((a22^_d2)<<61u)|((a22^_d2)>>3u));\
u64 _b10=(((a1^_d1)<<1u)|((a1^_d1)>>63u)),_b11=(((a7^_d2)<<6u)|((a7^_d2)>>58u)),_b12=(((a13^_d3)<<25u)|((a13^_d3)>>39u)),_b13=(((a19^_d4)<<8u)|((a19^_d4)>>56u)),_b14=(((a20^_d0)<<18u)|((a20^_d0)>>46u));\
u64 _b15=(((a4^_d4)<<27u)|((a4^_d4)>>37u)),_b16=(((a5^_d0)<<36u)|((a5^_d0)>>28u)),_b17=(((a11^_d1)<<10u)|((a11^_d1)>>54u)),_b18=(((a17^_d2)<<15u)|((a17^_d2)>>49u)),_b19=(((a23^_d3)<<56u)|((a23^_d3)>>8u));\
u64 _b20=(((a2^_d2)<<62u)|((a2^_d2)>>2u)),_b21=(((a8^_d3)<<55u)|((a8^_d3)>>9u)),_b22=(((a14^_d4)<<39u)|((a14^_d4)>>25u)),_b23=(((a15^_d0)<<41u)|((a15^_d0)>>23u)),_b24=(((a21^_d1)<<2u)|((a21^_d1)>>62u));\
a0=_b0^((~_b1)&_b2)^(RC);a1=_b1^((~_b2)&_b3);a2=_b2^((~_b3)&_b4);a3=_b3^((~_b4)&_b0);a4=_b4^((~_b0)&_b1);\
a5=_b5^((~_b6)&_b7);a6=_b6^((~_b7)&_b8);a7=_b7^((~_b8)&_b9);a8=_b8^((~_b9)&_b5);a9=_b9^((~_b5)&_b6);\
a10=_b10^((~_b11)&_b12);a11=_b11^((~_b12)&_b13);a12=_b12^((~_b13)&_b14);a13=_b13^((~_b14)&_b10);a14=_b14^((~_b10)&_b11);\
a15=_b15^((~_b16)&_b17);a16=_b16^((~_b17)&_b18);a17=_b17^((~_b18)&_b19);a18=_b18^((~_b19)&_b15);a19=_b19^((~_b15)&_b16);\
a20=_b20^((~_b21)&_b22);a21=_b21^((~_b22)&_b23);a22=_b22^((~_b23)&_b24);a23=_b23^((~_b24)&_b20);a24=_b24^((~_b20)&_b21);\
}while(0)
static u64 g_ts_s0,g_ts_s1,g_ts_s2,g_ts_s3,g_ts_c0,g_ts_c1,g_ts_c2,g_ts_c3;
static u32 g_ts_w0,g_ts_w1,g_ts_w2,g_ts_w3,g_ts_w4,g_ts_w5,g_ts_w6,g_ts_w7,g_ts_w8,g_ts_w9,g_ts_w10,g_ts_w11,g_ts_w12,g_ts_w13,g_ts_w14,g_ts_w15,g_ts_w16,g_ts_w17,g_ts_w18,g_ts_w19,g_ts_w20,g_ts_w21,g_ts_w22,g_ts_w23,g_ts_w24,g_ts_w25,g_ts_w26,g_ts_w27,g_ts_w28,g_ts_w29,g_ts_w30,g_ts_w31,g_ts_w32,g_ts_w33,g_ts_w34,g_ts_w35,g_ts_w36,g_ts_w37,g_ts_w38,g_ts_w39,g_ts_w40,g_ts_w41;
LOCAL_NOINLINE void init_ts128_seed(u64 s0_,u64 s1_,u64 s2_,u64 s3_){
g_ts_s0=s0_;g_ts_s1=s1_;g_ts_s2=s2_;g_ts_s3=s3_;g_ts_c0=0ULL;g_ts_c1=0ULL;g_ts_c2=0ULL;g_ts_c3=0ULL;}
LOCAL_NOINLINE void bool_turboshake128_s9(u32 dom){
u64 a0=g_ts_s0,a1=g_ts_s1,a2=g_ts_s2,a3=g_ts_s3,a4=g_ts_c0,a5=g_ts_c1,a6=g_ts_c2,a7=g_ts_c3;u64 a8=((u64)(dom&0xFFu))|0x1F00ULL,a9=0ULL,a10=0ULL,a11=0ULL,a12=0ULL,a13=0ULL,a14=0ULL;u64 a15=0ULL,a16=0ULL,a17=0ULL,a18=0ULL,a19=0ULL,a20=0x8000000000000000ULL,a21=0ULL,a22=0ULL,a23=0ULL,a24=0ULL;g_ts_c0=g_ts_c0+1ULL;if(g_ts_c0==0ULL){g_ts_c1=g_ts_c1+1ULL;if(g_ts_c1==0ULL){g_ts_c2=g_ts_c2+1ULL;if(g_ts_c2==0ULL)g_ts_c3=g_ts_c3+1ULL;}}
TS_RND(0x000000008000808bULL);TS_RND(0x800000000000008bULL);TS_RND(0x8000000000008089ULL);TS_RND(0x8000000000008003ULL);TS_RND(0x8000000000008002ULL);TS_RND(0x8000000000000080ULL);TS_RND(0x000000000000800aULL);TS_RND(0x800000008000000aULL);TS_RND(0x8000000080008081ULL);TS_RND(0x8000000000008080ULL);TS_RND(0x0000000080000001ULL);TS_RND(0x8000000080008008ULL);g_ts_w0=(u32)a0;g_ts_w1=(u32)(a0>>32u);g_ts_w2=(u32)a1;g_ts_w3=(u32)(a1>>32u);g_ts_w4=(u32)a2;g_ts_w5=(u32)(a2>>32u);g_ts_w6=(u32)a3;g_ts_w7=(u32)(a3>>32u);g_ts_w8=(u32)a4;g_ts_w9=(u32)(a4>>32u);g_ts_w10=(u32)a5;g_ts_w11=(u32)(a5>>32u);g_ts_w12=(u32)a6;g_ts_w13=(u32)(a6>>32u);g_ts_w14=(u32)a7;g_ts_w15=(u32)(a7>>32u);g_ts_w16=(u32)a8;g_ts_w17=(u32)(a8>>32u);g_ts_w18=(u32)a9;g_ts_w19=(u32)(a9>>32u);g_ts_w20=(u32)a10;g_ts_w21=(u32)(a10>>32u);g_ts_w22=(u32)a11;g_ts_w23=(u32)(a11>>32u);g_ts_w24=(u32)a12;g_ts_w25=(u32)(a12>>32u);g_ts_w26=(u32)a13;g_ts_w27=(u32)(a13>>32u);g_ts_w28=(u32)a14;g_ts_w29=(u32)(a14>>32u);g_ts_w30=(u32)a15;g_ts_w31=(u32)(a15>>32u);g_ts_w32=(u32)a16;g_ts_w33=(u32)(a16>>32u);g_ts_w34=(u32)a17;g_ts_w35=(u32)(a17>>32u);g_ts_w36=(u32)a18;g_ts_w37=(u32)(a18>>32u);g_ts_w38=(u32)a19;g_ts_w39=(u32)(a19>>32u);g_ts_w40=(u32)a20;g_ts_w41=(u32)(a20>>32u);
}
#undef TS_RND
ALWAYS_INLINE void bool_unpack_r46_outer_0(void){
g_in_u0=((g_ts_w0&0x1u)<<1u)|(((g_ts_w0>>1u)&0x1u)<<3u)|(((g_ts_w0>>2u)&0x1u)<<5u)|(((g_ts_w0>>3u)&0x1u)<<8u)|(((g_ts_w0>>4u)&0x1u)<<11u)|(((g_ts_w0>>5u)&0x7u)<<13u)|(((g_ts_w0>>8u)&0x1u)<<17u)|(((g_ts_w0>>9u)&0x1u)<<22u)|(((g_ts_w0>>10u)&0x1u)<<24u)|(((g_ts_w0>>11u)&0x1u)<<26u);g_in_u1=((g_ts_w0>>12u)&0x3fu)|(((g_ts_w0>>18u)&0x3u)<<7u)|(((g_ts_w0>>20u)&0xffu)<<10u)|(((g_ts_w0>>28u)&0x1u)<<19u)|(((g_ts_w0>>29u)&0x7u)<<21u)|((g_ts_w1&0x1u)<<24u)|(((g_ts_w1>>1u)&0x7u)<<26u)|(((g_ts_w1>>4u)&0x3u)<<30u);g_in_u2=((g_ts_w1>>6u)&0x3u)|(((g_ts_w1>>8u)&0x1u)<<3u)|(((g_ts_w1>>9u)&0x3u)<<5u)|(((g_ts_w1>>11u)&0x1u)<<8u)|(((g_ts_w1>>12u)&0x1u)<<11u)|(((g_ts_w1>>13u)&0x3u)<<14u)|(((g_ts_w1>>15u)&0x3u)<<17u)|(((g_ts_w1>>17u)&0x1u)<<20u)|(((g_ts_w1>>18u)&0x1u)<<22u)|(((g_ts_w1>>19u)&0xfu)<<24u)|(((g_ts_w1>>23u)&0x1u)<<29u)|(((g_ts_w1>>24u)&0x1u)<<31u);g_in_u3=((g_ts_w1>>25u)&0x7fu)|((g_ts_w2&0x3u)<<7u)|(((g_ts_w2>>2u)&0xffu)<<10u)|(((g_ts_w2>>10u)&0x3ffu)<<19u)|(((g_ts_w2>>20u)&0x3u)<<30u);g_in_u4=((g_ts_w2>>22u)&0x1ffu)|(((g_ts_w2>>31u)&0x1u)<<10u)|((g_ts_w3&0x7ffffu)<<11u)|(((g_ts_w3>>19u)&0x1u)<<31u);g_in_u5=((g_ts_w3>>20u)&0xfffu)|((g_ts_w4&0xfffffu)<<12u);
}
ALWAYS_INLINE void bool_unpack_r46_outer_1(void){
g_in_u0=(((g_ts_w4>>20u)&0x1u)<<1u)|(((g_ts_w4>>21u)&0x1u)<<3u)|(((g_ts_w4>>22u)&0x1u)<<5u)|(((g_ts_w4>>23u)&0x1u)<<8u)|(((g_ts_w4>>24u)&0x1u)<<11u)|(((g_ts_w4>>25u)&0x7u)<<13u)|(((g_ts_w4>>28u)&0x1u)<<17u)|(((g_ts_w4>>29u)&0x1u)<<22u)|(((g_ts_w4>>30u)&0x1u)<<24u)|(((g_ts_w4>>31u)&0x1u)<<26u);g_in_u1=(g_ts_w5&0x3fu)|(((g_ts_w5>>6u)&0x3u)<<7u)|(((g_ts_w5>>8u)&0xffu)<<10u)|(((g_ts_w5>>16u)&0x1u)<<19u)|(((g_ts_w5>>17u)&0xfu)<<21u)|(((g_ts_w5>>21u)&0x7u)<<26u)|(((g_ts_w5>>24u)&0x3u)<<30u);g_in_u2=((g_ts_w5>>26u)&0x3u)|(((g_ts_w5>>28u)&0x1u)<<3u)|(((g_ts_w5>>29u)&0x3u)<<5u)|(((g_ts_w5>>31u)&0x1u)<<8u)|((g_ts_w6&0x1u)<<11u)|(((g_ts_w6>>1u)&0x3u)<<14u)|(((g_ts_w6>>3u)&0x3u)<<17u)|(((g_ts_w6>>5u)&0x1u)<<20u)|(((g_ts_w6>>6u)&0x1u)<<22u)|(((g_ts_w6>>7u)&0xfu)<<24u)|(((g_ts_w6>>11u)&0x1u)<<29u)|(((g_ts_w6>>12u)&0x1u)<<31u);g_in_u3=((g_ts_w6>>13u)&0x1ffu)|(((g_ts_w6>>22u)&0xffu)<<10u)|(((g_ts_w6>>30u)&0x3u)<<19u)|((g_ts_w7&0xffu)<<21u)|(((g_ts_w7>>8u)&0x3u)<<30u);g_in_u4=((g_ts_w7>>10u)&0x1ffu)|(((g_ts_w7>>19u)&0x1fffu)<<10u)|((g_ts_w8&0x7fu)<<23u)|(((g_ts_w8>>7u)&0x1u)<<31u);g_in_u5=((g_ts_w8>>8u)&0xffffffu)|((g_ts_w9&0xffu)<<24u);
}
ALWAYS_INLINE void bool_unpack_r46_outer_2(void){
g_in_u0=(((g_ts_w9>>8u)&0x1u)<<1u)|(((g_ts_w9>>9u)&0x1u)<<3u)|(((g_ts_w9>>10u)&0x1u)<<5u)|(((g_ts_w9>>11u)&0x1u)<<8u)|(((g_ts_w9>>12u)&0x1u)<<11u)|(((g_ts_w9>>13u)&0x7u)<<13u)|(((g_ts_w9>>16u)&0x1u)<<17u)|(((g_ts_w9>>17u)&0x1u)<<22u)|(((g_ts_w9>>18u)&0x1u)<<24u)|(((g_ts_w9>>19u)&0x1u)<<26u);g_in_u1=((g_ts_w9>>20u)&0x3fu)|(((g_ts_w9>>26u)&0x3u)<<7u)|(((g_ts_w9>>28u)&0xfu)<<10u)|((g_ts_w10&0xfu)<<14u)|(((g_ts_w10>>4u)&0x1u)<<19u)|(((g_ts_w10>>5u)&0xfu)<<21u)|(((g_ts_w10>>9u)&0x7u)<<26u)|(((g_ts_w10>>12u)&0x3u)<<30u);g_in_u2=((g_ts_w10>>14u)&0x3u)|(((g_ts_w10>>16u)&0x1u)<<3u)|(((g_ts_w10>>17u)&0x3u)<<5u)|(((g_ts_w10>>19u)&0x1u)<<8u)|(((g_ts_w10>>20u)&0x1u)<<11u)|(((g_ts_w10>>21u)&0x3u)<<14u)|(((g_ts_w10>>23u)&0x3u)<<17u)|(((g_ts_w10>>25u)&0x1u)<<20u)|(((g_ts_w10>>26u)&0x1u)<<22u)|(((g_ts_w10>>27u)&0xfu)<<24u)|(((g_ts_w10>>31u)&0x1u)<<29u)|((g_ts_w11&0x1u)<<31u);g_in_u3=((g_ts_w11>>1u)&0x1ffu)|(((g_ts_w11>>10u)&0xffu)<<10u)|(((g_ts_w11>>18u)&0x3ffu)<<19u)|(((g_ts_w11>>28u)&0x3u)<<30u);g_in_u4=((g_ts_w11>>30u)&0x3u)|((g_ts_w12&0x7fu)<<2u)|(((g_ts_w12>>7u)&0xfffffu)<<10u)|(((g_ts_w12>>27u)&0x1u)<<31u);g_in_u5=((g_ts_w12>>28u)&0xfu)|((g_ts_w13&0xfffffffu)<<4u);
}
ALWAYS_INLINE void bool_unpack_r46_outer_3(void){
g_in_u0=(((g_ts_w13>>28u)&0x1u)<<1u)|(((g_ts_w13>>29u)&0x1u)<<3u)|(((g_ts_w13>>30u)&0x1u)<<5u)|(((g_ts_w13>>31u)&0x1u)<<8u)|((g_ts_w14&0x1u)<<11u)|(((g_ts_w14>>1u)&0x7u)<<13u)|(((g_ts_w14>>4u)&0x1u)<<17u)|(((g_ts_w14>>5u)&0x1u)<<22u)|(((g_ts_w14>>6u)&0x1u)<<24u)|(((g_ts_w14>>7u)&0x1u)<<26u);g_in_u1=((g_ts_w14>>8u)&0x3fu)|(((g_ts_w14>>14u)&0x3u)<<7u)|(((g_ts_w14>>16u)&0xffu)<<10u)|(((g_ts_w14>>24u)&0x1u)<<19u)|(((g_ts_w14>>25u)&0xfu)<<21u)|(((g_ts_w14>>29u)&0x7u)<<26u)|((g_ts_w15&0x3u)<<30u);g_in_u2=((g_ts_w15>>2u)&0x3u)|(((g_ts_w15>>4u)&0x1u)<<3u)|(((g_ts_w15>>5u)&0x3u)<<5u)|(((g_ts_w15>>7u)&0x1u)<<8u)|(((g_ts_w15>>8u)&0x1u)<<11u)|(((g_ts_w15>>9u)&0x3u)<<14u)|(((g_ts_w15>>11u)&0x3u)<<17u)|(((g_ts_w15>>13u)&0x1u)<<20u)|(((g_ts_w15>>14u)&0x1u)<<22u)|(((g_ts_w15>>15u)&0xfu)<<24u)|(((g_ts_w15>>19u)&0x1u)<<29u)|(((g_ts_w15>>20u)&0x1u)<<31u);g_in_u3=((g_ts_w15>>21u)&0x1ffu)|(((g_ts_w15>>30u)&0x3u)<<10u)|((g_ts_w16&0x3fu)<<12u)|(((g_ts_w16>>6u)&0x3ffu)<<19u)|(((g_ts_w16>>16u)&0x3u)<<30u);g_in_u4=((g_ts_w16>>18u)&0x1ffu)|(((g_ts_w16>>27u)&0x1fu)<<10u)|((g_ts_w17&0x7fffu)<<15u)|(((g_ts_w17>>15u)&0x1u)<<31u);g_in_u5=((g_ts_w17>>16u)&0xffffu)|((g_ts_w18&0xffffu)<<16u);
}
ALWAYS_INLINE void bool_unpack_r46_outer_4(void){
g_in_u0=(((g_ts_w18>>16u)&0x1u)<<1u)|(((g_ts_w18>>17u)&0x1u)<<3u)|(((g_ts_w18>>18u)&0x1u)<<5u)|(((g_ts_w18>>19u)&0x1u)<<8u)|(((g_ts_w18>>20u)&0x1u)<<11u)|(((g_ts_w18>>21u)&0x7u)<<13u)|(((g_ts_w18>>24u)&0x1u)<<17u)|(((g_ts_w18>>25u)&0x1u)<<22u)|(((g_ts_w18>>26u)&0x1u)<<24u)|(((g_ts_w18>>27u)&0x1u)<<26u);g_in_u1=((g_ts_w18>>28u)&0xfu)|((g_ts_w19&0x3u)<<4u)|(((g_ts_w19>>2u)&0x3u)<<7u)|(((g_ts_w19>>4u)&0xffu)<<10u)|(((g_ts_w19>>12u)&0x1u)<<19u)|(((g_ts_w19>>13u)&0xfu)<<21u)|(((g_ts_w19>>17u)&0x7u)<<26u)|(((g_ts_w19>>20u)&0x3u)<<30u);g_in_u2=((g_ts_w19>>22u)&0x3u)|(((g_ts_w19>>24u)&0x1u)<<3u)|(((g_ts_w19>>25u)&0x3u)<<5u)|(((g_ts_w19>>27u)&0x1u)<<8u)|(((g_ts_w19>>28u)&0x1u)<<11u)|(((g_ts_w19>>29u)&0x3u)<<14u)|(((g_ts_w19>>31u)&0x1u)<<17u)|((g_ts_w20&0x1u)<<18u)|(((g_ts_w20>>1u)&0x1u)<<20u)|(((g_ts_w20>>2u)&0x1u)<<22u)|(((g_ts_w20>>3u)&0xfu)<<24u)|(((g_ts_w20>>7u)&0x1u)<<29u)|(((g_ts_w20>>8u)&0x1u)<<31u);g_in_u3=((g_ts_w20>>9u)&0x1ffu)|(((g_ts_w20>>18u)&0xffu)<<10u)|(((g_ts_w20>>26u)&0x3fu)<<19u)|((g_ts_w21&0xfu)<<25u)|(((g_ts_w21>>4u)&0x3u)<<30u);g_in_u4=((g_ts_w21>>6u)&0x1ffu)|(((g_ts_w21>>15u)&0x1ffffu)<<10u)|((g_ts_w22&0x7u)<<27u)|(((g_ts_w22>>3u)&0x1u)<<31u);g_in_u5=((g_ts_w22>>4u)&0xfffffffu)|((g_ts_w23&0xfu)<<28u);
}
ALWAYS_INLINE void bool_unpack_r46_outer_5(void){
g_in_u0=(((g_ts_w23>>4u)&0x1u)<<1u)|(((g_ts_w23>>5u)&0x1u)<<3u)|(((g_ts_w23>>6u)&0x1u)<<5u)|(((g_ts_w23>>7u)&0x1u)<<8u)|(((g_ts_w23>>8u)&0x1u)<<11u)|(((g_ts_w23>>9u)&0x7u)<<13u)|(((g_ts_w23>>12u)&0x1u)<<17u)|(((g_ts_w23>>13u)&0x1u)<<22u)|(((g_ts_w23>>14u)&0x1u)<<24u)|(((g_ts_w23>>15u)&0x1u)<<26u);g_in_u1=((g_ts_w23>>16u)&0x3fu)|(((g_ts_w23>>22u)&0x3u)<<7u)|(((g_ts_w23>>24u)&0xffu)<<10u)|((g_ts_w24&0x1u)<<19u)|(((g_ts_w24>>1u)&0xfu)<<21u)|(((g_ts_w24>>5u)&0x7u)<<26u)|(((g_ts_w24>>8u)&0x3u)<<30u);g_in_u2=((g_ts_w24>>10u)&0x3u)|(((g_ts_w24>>12u)&0x1u)<<3u)|(((g_ts_w24>>13u)&0x3u)<<5u)|(((g_ts_w24>>15u)&0x1u)<<8u)|(((g_ts_w24>>16u)&0x1u)<<11u)|(((g_ts_w24>>17u)&0x3u)<<14u)|(((g_ts_w24>>19u)&0x3u)<<17u)|(((g_ts_w24>>21u)&0x1u)<<20u)|(((g_ts_w24>>22u)&0x1u)<<22u)|(((g_ts_w24>>23u)&0xfu)<<24u)|(((g_ts_w24>>27u)&0x1u)<<29u)|(((g_ts_w24>>28u)&0x1u)<<31u);g_in_u3=((g_ts_w24>>29u)&0x7u)|((g_ts_w25&0x3fu)<<3u)|(((g_ts_w25>>6u)&0xffu)<<10u)|(((g_ts_w25>>14u)&0x3ffu)<<19u)|(((g_ts_w25>>24u)&0x3u)<<30u);g_in_u4=((g_ts_w25>>26u)&0x3fu)|((g_ts_w26&0x7u)<<6u)|(((g_ts_w26>>3u)&0xfffffu)<<10u)|(((g_ts_w26>>23u)&0x1u)<<31u);g_in_u5=((g_ts_w26>>24u)&0xffu)|((g_ts_w27&0xffffffu)<<8u);
}
ALWAYS_INLINE void bool_unpack_r46_outer_6(void){
g_in_u0=(((g_ts_w27>>24u)&0x1u)<<1u)|(((g_ts_w27>>25u)&0x1u)<<3u)|(((g_ts_w27>>26u)&0x1u)<<5u)|(((g_ts_w27>>27u)&0x1u)<<8u)|(((g_ts_w27>>28u)&0x1u)<<11u)|(((g_ts_w27>>29u)&0x7u)<<13u)|((g_ts_w28&0x1u)<<17u)|(((g_ts_w28>>1u)&0x1u)<<22u)|(((g_ts_w28>>2u)&0x1u)<<24u)|(((g_ts_w28>>3u)&0x1u)<<26u);g_in_u1=((g_ts_w28>>4u)&0x3fu)|(((g_ts_w28>>10u)&0x3u)<<7u)|(((g_ts_w28>>12u)&0xffu)<<10u)|(((g_ts_w28>>20u)&0x1u)<<19u)|(((g_ts_w28>>21u)&0xfu)<<21u)|(((g_ts_w28>>25u)&0x7u)<<26u)|(((g_ts_w28>>28u)&0x3u)<<30u);g_in_u2=((g_ts_w28>>30u)&0x3u)|((g_ts_w29&0x1u)<<3u)|(((g_ts_w29>>1u)&0x3u)<<5u)|(((g_ts_w29>>3u)&0x1u)<<8u)|(((g_ts_w29>>4u)&0x1u)<<11u)|(((g_ts_w29>>5u)&0x3u)<<14u)|(((g_ts_w29>>7u)&0x3u)<<17u)|(((g_ts_w29>>9u)&0x1u)<<20u)|(((g_ts_w29>>10u)&0x1u)<<22u)|(((g_ts_w29>>11u)&0xfu)<<24u)|(((g_ts_w29>>15u)&0x1u)<<29u)|(((g_ts_w29>>16u)&0x1u)<<31u);g_in_u3=((g_ts_w29>>17u)&0x1ffu)|(((g_ts_w29>>26u)&0x3fu)<<10u)|((g_ts_w30&0x3u)<<16u)|(((g_ts_w30>>2u)&0x3ffu)<<19u)|(((g_ts_w30>>12u)&0x3u)<<30u);g_in_u4=((g_ts_w30>>14u)&0x1ffu)|(((g_ts_w30>>23u)&0x1ffu)<<10u)|((g_ts_w31&0x7ffu)<<19u)|(((g_ts_w31>>11u)&0x1u)<<31u);g_in_u5=((g_ts_w31>>12u)&0xfffffu)|((g_ts_w32&0xfffu)<<20u);
}
ALWAYS_INLINE void bool_unpack_r46_outer_7(void){
g_in_u0=(((g_ts_w32>>12u)&0x1u)<<1u)|(((g_ts_w32>>13u)&0x1u)<<3u)|(((g_ts_w32>>14u)&0x1u)<<5u)|(((g_ts_w32>>15u)&0x1u)<<8u)|(((g_ts_w32>>16u)&0x1u)<<11u)|(((g_ts_w32>>17u)&0x7u)<<13u)|(((g_ts_w32>>20u)&0x1u)<<17u)|(((g_ts_w32>>21u)&0x1u)<<22u)|(((g_ts_w32>>22u)&0x1u)<<24u)|(((g_ts_w32>>23u)&0x1u)<<26u);g_in_u1=((g_ts_w32>>24u)&0x3fu)|(((g_ts_w32>>30u)&0x3u)<<7u)|((g_ts_w33&0xffu)<<10u)|(((g_ts_w33>>8u)&0x1u)<<19u)|(((g_ts_w33>>9u)&0xfu)<<21u)|(((g_ts_w33>>13u)&0x7u)<<26u)|(((g_ts_w33>>16u)&0x3u)<<30u);g_in_u2=((g_ts_w33>>18u)&0x3u)|(((g_ts_w33>>20u)&0x1u)<<3u)|(((g_ts_w33>>21u)&0x3u)<<5u)|(((g_ts_w33>>23u)&0x1u)<<8u)|(((g_ts_w33>>24u)&0x1u)<<11u)|(((g_ts_w33>>25u)&0x3u)<<14u)|(((g_ts_w33>>27u)&0x3u)<<17u)|(((g_ts_w33>>29u)&0x1u)<<20u)|(((g_ts_w33>>30u)&0x1u)<<22u)|(((g_ts_w33>>31u)&0x1u)<<24u)|((g_ts_w34&0x7u)<<25u)|(((g_ts_w34>>3u)&0x1u)<<29u)|(((g_ts_w34>>4u)&0x1u)<<31u);g_in_u3=((g_ts_w34>>5u)&0x1ffu)|(((g_ts_w34>>14u)&0xffu)<<10u)|(((g_ts_w34>>22u)&0x3ffu)<<19u)|((g_ts_w35&0x3u)<<30u);g_in_u4=((g_ts_w35>>2u)&0x1ffu)|(((g_ts_w35>>11u)&0xfffffu)<<10u)|(((g_ts_w35>>31u)&0x1u)<<31u);g_in_u5=g_ts_w36;
}
ALWAYS_INLINE void bool_unpack_r46_outer_8(void){
g_in_u0=((g_ts_w37&0x1u)<<1u)|(((g_ts_w37>>1u)&0x1u)<<3u)|(((g_ts_w37>>2u)&0x1u)<<5u)|(((g_ts_w37>>3u)&0x1u)<<8u)|(((g_ts_w37>>4u)&0x1u)<<11u)|(((g_ts_w37>>5u)&0x7u)<<13u)|(((g_ts_w37>>8u)&0x1u)<<17u)|(((g_ts_w37>>9u)&0x1u)<<22u)|(((g_ts_w37>>10u)&0x1u)<<24u)|(((g_ts_w37>>11u)&0x1u)<<26u);g_in_u1=((g_ts_w37>>12u)&0x3fu)|(((g_ts_w37>>18u)&0x3u)<<7u)|(((g_ts_w37>>20u)&0xffu)<<10u)|(((g_ts_w37>>28u)&0x1u)<<19u)|(((g_ts_w37>>29u)&0x7u)<<21u)|((g_ts_w38&0x1u)<<24u)|(((g_ts_w38>>1u)&0x7u)<<26u)|(((g_ts_w38>>4u)&0x3u)<<30u);g_in_u2=((g_ts_w38>>6u)&0x3u)|(((g_ts_w38>>8u)&0x1u)<<3u)|(((g_ts_w38>>9u)&0x3u)<<5u)|(((g_ts_w38>>11u)&0x1u)<<8u)|(((g_ts_w38>>12u)&0x1u)<<11u)|(((g_ts_w38>>13u)&0x3u)<<14u)|(((g_ts_w38>>15u)&0x3u)<<17u)|(((g_ts_w38>>17u)&0x1u)<<20u)|(((g_ts_w38>>18u)&0x1u)<<22u)|(((g_ts_w38>>19u)&0xfu)<<24u)|(((g_ts_w38>>23u)&0x1u)<<29u)|(((g_ts_w38>>24u)&0x1u)<<31u);g_in_u3=((g_ts_w38>>25u)&0x7fu)|((g_ts_w39&0x3u)<<7u)|(((g_ts_w39>>2u)&0xffu)<<10u)|(((g_ts_w39>>10u)&0x3ffu)<<19u)|(((g_ts_w39>>20u)&0x3u)<<30u);g_in_u4=((g_ts_w39>>22u)&0x1ffu)|(((g_ts_w39>>31u)&0x1u)<<10u)|((g_ts_w40&0x7ffffu)<<11u)|(((g_ts_w40>>19u)&0x1u)<<31u);g_in_u5=((g_ts_w40>>20u)&0xfffu)|((g_ts_w41&0xfffffu)<<12u);
}
LOCAL_NOINLINE state8_t compress46_reg(state8_t iv,blk16_t m){
u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];u32 a=iv.w[0],b=iv.w[1],c=iv.w[2],d=iv.w[3],e=iv.w[4],f=iv.w[5],g=iv.w[6],h=iv.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define C46_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
C46_STEP(SHA256_K_16,w0,w14,w9,w1,w0);C46_STEP(SHA256_K_17,w1,w15,w10,w2,w1);C46_STEP(SHA256_K_18,w2,w0,w11,w3,w2);C46_STEP(SHA256_K_19,w3,w1,w12,w4,w3);C46_STEP(SHA256_K_20,w4,w2,w13,w5,w4);C46_STEP(SHA256_K_21,w5,w3,w14,w6,w5);C46_STEP(SHA256_K_22,w6,w4,w15,w7,w6);C46_STEP(SHA256_K_23,w7,w5,w0,w8,w7);C46_STEP(SHA256_K_24,w8,w6,w1,w9,w8);C46_STEP(SHA256_K_25,w9,w7,w2,w10,w9);C46_STEP(SHA256_K_26,w10,w8,w3,w11,w10);C46_STEP(SHA256_K_27,w11,w9,w4,w12,w11);C46_STEP(SHA256_K_28,w12,w10,w5,w13,w12);C46_STEP(SHA256_K_29,w13,w11,w6,w14,w13);C46_STEP(SHA256_K_30,w14,w12,w7,w15,w14);C46_STEP(SHA256_K_31,w15,w13,w8,w0,w15);C46_STEP(SHA256_K_32,w0,w14,w9,w1,w0);C46_STEP(SHA256_K_33,w1,w15,w10,w2,w1);C46_STEP(SHA256_K_34,w2,w0,w11,w3,w2);C46_STEP(SHA256_K_35,w3,w1,w12,w4,w3);C46_STEP(SHA256_K_36,w4,w2,w13,w5,w4);C46_STEP(SHA256_K_37,w5,w3,w14,w6,w5);C46_STEP(SHA256_K_38,w6,w4,w15,w7,w6);C46_STEP(SHA256_K_39,w7,w5,w0,w8,w7);C46_STEP(SHA256_K_40,w8,w6,w1,w9,w8);C46_STEP(SHA256_K_41,w9,w7,w2,w10,w9);C46_STEP(SHA256_K_42,w10,w8,w3,w11,w10);C46_STEP(SHA256_K_43,w11,w9,w4,w12,w11);C46_STEP(SHA256_K_44,w12,w10,w5,w13,w12);C46_STEP(SHA256_K_45,w13,w11,w6,w14,w13);
#undef C46_STEP
state8_t out;out.w[0]=iv.w[0]+a;out.w[1]=iv.w[1]+b;out.w[2]=iv.w[2]+c;out.w[3]=iv.w[3]+d;out.w[4]=iv.w[4]+e;out.w[5]=iv.w[5]+f;out.w[6]=iv.w[6]+g;out.w[7]=iv.w[7]+h;
return out;
}
ALWAYS_INLINE u32 pp_s0_T(u32 m){return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
ALWAYS_INLINE u32 pp_s1_T(u32 m){return ((m<<17u)|(m>>15u))^((m<<19u)|(m>>13u))^(m<<10u);}
ALWAYS_INLINE u32 pp_carry_compat(u32 d,u32 x){
u32 c=d^x;
return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);
}
ALWAYS_INLINE u32 pp_cc_fixed(u32 d_and,u32 d_or,u32 x){
u32 fixm=~(d_or^d_and);
if ((fixm&1u)&&((x^d_and)&1u)) return 0u;
u32 pair_fix=fixm&(fixm>>1u)&0x7FFFFFFFu;
return (u32)(((((x^d_and)>>1u)^d_and)&(~x)&pair_fix)==0u);
}
ALWAYS_INLINE u32 pp_popcnt32(u32 x){
x=x-((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x=x+(x>>8u);x=x+(x>>16u);
return x&63u;
}
ALWAYS_INLINE u32 pp_parity32(u32 x){
x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;return x&1u;
}
ALWAYS_INLINE u32 pp_msb32(u32 x){
x|=x>>1u;x|=x>>2u;x|=x>>4u;x|=x>>8u;x|=x>>16u;
return x^(x>>1u);
}
typedef struct{
u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;u32 pv,rhs;
}pp_gf32_t;
ALWAYS_INLINE void pp_gf_init(pp_gf32_t *g){
g->r0=0u;g->r1=0u;g->r2=0u;g->r3=0u;g->r4=0u;g->r5=0u;g->r6=0u;g->r7=0u;g->r8=0u;g->r9=0u;g->r10=0u;g->r11=0u;g->r12=0u;g->r13=0u;g->r14=0u;g->r15=0u;g->r16=0u;g->r17=0u;g->r18=0u;g->r19=0u;g->r20=0u;g->r21=0u;g->r22=0u;g->r23=0u;g->r24=0u;g->r25=0u;g->r26=0u;g->r27=0u;g->r28=0u;g->r29=0u;g->r30=0u;g->r31=0u;g->pv=0u;g->rhs=0u;
}
#define PP_GF_INS(bm, rf) do { if (m & (bm)) { if (g->pv & (bm)) { m ^= g->rf; vm ^= (0u - (u32)((g->rhs & (bm)) != 0u)); } else { g->rf = m; g->pv |= (bm); g->rhs |= vm & (bm); return 1u; } } } while (0)
ALWAYS_INLINE u32 pp_gf_add(pp_gf32_t *g,u32 m,u32 v){
u32 vm=0u-(v&1u);PP_GF_INS(0x80000000u,r31);PP_GF_INS(0x40000000u,r30);PP_GF_INS(0x20000000u,r29);PP_GF_INS(0x10000000u,r28);PP_GF_INS(0x08000000u,r27);PP_GF_INS(0x04000000u,r26);PP_GF_INS(0x02000000u,r25);PP_GF_INS(0x01000000u,r24);PP_GF_INS(0x00800000u,r23);PP_GF_INS(0x00400000u,r22);PP_GF_INS(0x00200000u,r21);PP_GF_INS(0x00100000u,r20);PP_GF_INS(0x00080000u,r19);PP_GF_INS(0x00040000u,r18);PP_GF_INS(0x00020000u,r17);PP_GF_INS(0x00010000u,r16);PP_GF_INS(0x00008000u,r15);PP_GF_INS(0x00004000u,r14);PP_GF_INS(0x00002000u,r13);PP_GF_INS(0x00001000u,r12);PP_GF_INS(0x00000800u,r11);PP_GF_INS(0x00000400u,r10);PP_GF_INS(0x00000200u,r9);PP_GF_INS(0x00000100u,r8);PP_GF_INS(0x00000080u,r7);PP_GF_INS(0x00000040u,r6);PP_GF_INS(0x00000020u,r5);PP_GF_INS(0x00000010u,r4);PP_GF_INS(0x00000008u,r3);PP_GF_INS(0x00000004u,r2);PP_GF_INS(0x00000002u,r1);PP_GF_INS(0x00000001u,r0);
return (u32)(vm==0u);
}
#undef PP_GF_INS
#define PP_GF_SOL(bm, rf) do { if (g->pv & (bm)) { if (((u32)((g->rhs & (bm)) != 0u) ^ pp_parity32(g->rf & x)) != 0u) x |= (bm); } } while (0)
ALWAYS_INLINE u32 pp_gf_solve(const pp_gf32_t *g,u32 free_bits){
u32 x=free_bits&(~g->pv);PP_GF_SOL(0x00000001u,r0);PP_GF_SOL(0x00000002u,r1);PP_GF_SOL(0x00000004u,r2);PP_GF_SOL(0x00000008u,r3);PP_GF_SOL(0x00000010u,r4);PP_GF_SOL(0x00000020u,r5);PP_GF_SOL(0x00000040u,r6);PP_GF_SOL(0x00000080u,r7);PP_GF_SOL(0x00000100u,r8);PP_GF_SOL(0x00000200u,r9);PP_GF_SOL(0x00000400u,r10);PP_GF_SOL(0x00000800u,r11);PP_GF_SOL(0x00001000u,r12);PP_GF_SOL(0x00002000u,r13);PP_GF_SOL(0x00004000u,r14);PP_GF_SOL(0x00008000u,r15);PP_GF_SOL(0x00010000u,r16);PP_GF_SOL(0x00020000u,r17);PP_GF_SOL(0x00040000u,r18);PP_GF_SOL(0x00080000u,r19);PP_GF_SOL(0x00100000u,r20);PP_GF_SOL(0x00200000u,r21);PP_GF_SOL(0x00400000u,r22);PP_GF_SOL(0x00800000u,r23);PP_GF_SOL(0x01000000u,r24);PP_GF_SOL(0x02000000u,r25);PP_GF_SOL(0x04000000u,r26);PP_GF_SOL(0x08000000u,r27);PP_GF_SOL(0x10000000u,r28);PP_GF_SOL(0x20000000u,r29);PP_GF_SOL(0x40000000u,r30);PP_GF_SOL(0x80000000u,r31);
return x;
}
#undef PP_GF_SOL
ALWAYS_INLINE u32 pp_derive_inv_poly(u32 is_s1){
u32 seed=1u;
for (u32 tr=0u;tr<PREPROC_P0_TR;tr++){
pp_gf32_t g;pp_gf_init(&g);u32 bit=1u;
for (u32 b=0u;b<32u;b++){
u32 row=0u,cur=is_s1?s1(seed):s0(seed),kbit=1u;
for (u32 k=0u;k<32u;k++){
if (cur&bit) row|=kbit;
cur=is_s1?s1(cur):s0(cur);kbit<<=1u;
}
(void)pp_gf_add(&g,row,(seed&bit)!=0u?1u:0u);bit<<=1u;
}
if (g.pv==0xFFFFFFFFu) return pp_gf_solve(&g,0u);
seed=(seed<<1u)^0x1du;
}
return 0u;
}
ALWAYS_INLINE u32 pp_apply_poly(u32 is_s1,u32 im,u32 y){
u32 a=0u,c=y;
for (u32 k=0u;k<32u;k++){
if (im&1u) a^=c;
im>>=1u;c=is_s1?s1(c):s0(c);
}
return a;
}
ALWAYS_INLINE u32 pp_scatter(u32 free_mask,u32 idx){
u32 res=0u,bit=1u;
for (u32 k=0u;k<32u;k++){if (free_mask&bit){if (idx&1u) res|=bit;idx>>=1u;}bit<<=1u;}
return res;
}
ALWAYS_INLINE u32 pp_signed_pat(u32 mask,u32 pat){
u32 res=0u,bit=1u;
for (u32 b=0u;b<32u;b++){if (mask&bit){res=(pat&1u)?(res-bit):(res+bit);pat>>=1u;}bit<<=1u;}
return res;
}
ALWAYS_INLINE u32 pp_build_sheet(pp_gf32_t *g,u32 is_s1,u32 d,u32 x,u32 tgt){
u32 y=is_s1?s1(x):s0(x);
if (!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init(g);u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if (x&bit){if (!pp_gf_add(g,bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if (y&bit){if (!pp_gf_add(g,is_s1?pp_s1_T(bit):pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit<<=1u;
}
return 1u;
}
ALWAYS_INLINE u32 pp_build_both(pp_gf32_t *g,u32 d,u32 x,u32 t0,u32 t1){
u32 y0=s0(x),y1=s1(x);
if (!pp_carry_compat(d,x)||!pp_carry_compat(t0,y0)||!pp_carry_compat(t1,y1)) return 0u;
pp_gf_init(g);u32 cx=d^x,c0=t0^y0,c1=t1^y1,bit=1u;
for (u32 b=0u;b<31u;b++){
if (x&bit){if (!pp_gf_add(g,bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if (y0&bit){if (!pp_gf_add(g,pp_s0_T(bit),((c0>>1u)&bit)!=0u?1u:0u)) return 0u;}
if (y1&bit){if (!pp_gf_add(g,pp_s1_T(bit),((c1>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit<<=1u;
}
return 1u;
}
ALWAYS_INLINE u32 pp_cc_first(u32 M){
u32 c=0u,bit=1u;
for (u32 b=0u;b<31u;b++){if (((M^c)&bit)==0u){if (M&bit) c|=(bit<<1u);}bit<<=1u;}
return c;
}
ALWAYS_INLINE u32 pp_cc_next(u32 M,u32 *cp){
u32 c=*cp,x=M^c,fz=x&(~(c>>1u))&0x7FFFFFFFu;
if (fz==0u) return 0u;
u32 hb=pp_msb32(fz);c=(c&(hb|(hb-1u)))|(hb<<1u);u32 kb=hb<<1u;
for (u32 k=0u;k<31u;k++){
if (kb==0u||kb==0x80000000u) break;
if (((M^c)&kb)==0u){if (M&kb) c|=(kb<<1u);}
kb<<=1u;
}
*cp=c;return 1u;
}
typedef struct{u32 v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,base,dim;}pp_im12_t;
ALWAYS_INLINE void pp_im12_build(pp_im12_t *im,const pp_gf32_t *g,u32 y1){
u32 w0=pp_gf_solve(g,0u);im->base=s1(w0)&y1;im->v0=0u;im->v1=0u;im->v2=0u;im->v3=0u;im->v4=0u;im->v5=0u;im->v6=0u;im->v7=0u;im->v8=0u;im->v9=0u;im->v10=0u;im->v11=0u;im->dim=0u;pp_gf32_t sp;pp_gf_init(&sp);u32 fm=~g->pv,bit=1u;
for (u32 b=0u;b<32u;b++){
if (fm&bit){
u32 vk=pp_gf_solve(g,bit)^w0;u32 iv=s1(vk)&y1;
if (iv!=0u&&pp_gf_add(&sp,iv,1u)&&im->dim<12u){
u32 id=im->dim;
if (id==0u) im->v0=iv;else if (id==1u) im->v1=iv;else if (id==2u) im->v2=iv;
else if (id==3u) im->v3=iv;else if (id==4u) im->v4=iv;else if (id==5u) im->v5=iv;
else if (id==6u) im->v6=iv;else if (id==7u) im->v7=iv;else if (id==8u) im->v8=iv;
else if (id==9u) im->v9=iv;else if (id==10u) im->v10=iv;else if (id==11u) im->v11=iv;
im->dim++;
}
}
bit<<=1u;
}
}
ALWAYS_INLINE u32 pp_im12_eval(const pp_im12_t *im,u32 idx){
return im->base
^((0u-((idx>>0u)&1u))&im->v0)^((0u-((idx>>1u)&1u))&im->v1)
^((0u-((idx>>2u)&1u))&im->v2)^((0u-((idx>>3u)&1u))&im->v3)
^((0u-((idx>>4u)&1u))&im->v4)^((0u-((idx>>5u)&1u))&im->v5)
^((0u-((idx>>6u)&1u))&im->v6)^((0u-((idx>>7u)&1u))&im->v7)
^((0u-((idx>>8u)&1u))&im->v8)^((0u-((idx>>9u)&1u))&im->v9)
^((0u-((idx>>10u)&1u))&im->v10)^((0u-((idx>>11u)&1u))&im->v11);
}
typedef struct{
u32 dk,dw21,dw20,dw19,dw18,dw17,dw16,dw15,dw14,dw13,dw10;u32 img22,img31;u32 core_xa,ring_apm,core_me4_1q,core_ve4_1q,core_me4_2q,core_ve4_2q;u32 core_m_a21,core_a1_21,core_a2_21,core_m_e22,core_e1_22,core_e2_22;u32 core_m_e21,core_e1_21,core_de20;u32 cg25_mask_u0,cg25_val_u0,cg25_mask_u2,cg25_val_u2,cg25_mask_u4;u32 k6_sup,k6_0,k6_1,k6_2,k6_3,k6_4,k6_5;u32 w21b_0,w21b_1,w21b_2,w21b_3,w21b_4,w21b_5,w21b_6,w21b_7,w21b_8,w21b_9;u32 w22_ref,a22,e22,ring_ca,ring_ce,w21_ref;u32 f20_base,f20_v0,f20_v1,f20_v2,f20_v3,f20_v4,f20_v5,f20_v6,f20_v7;u32 f20_v8,f20_v9,f20_v10,f20_v11,f20_v12,f20_v13,f20_v14;u32 w19_fix,w18_0,w18_1,w15_0,w15_1,w15_2,w15_3,w14_wit,w10_wit;u32 f17_d6_d0,f17_d6_b0,f17_d6_d1,f17_d6_b1;u32 f17_d6_v0,f17_d6_v1,f17_d6_v2,f17_d6_v3,f17_d6_v4,f17_d6_v5;u32 f17_d5_d0,f17_d5_b0,f17_d5_d1,f17_d5_b1;u32 f17_d5_v0,f17_d5_v1,f17_d5_v2,f17_d5_v3,f17_d5_v4;u32 f17_d1_d0,f17_d1_b0,f17_d1_d1,f17_d1_b1,f17_d1_d2,f17_d1_b2,f17_d1_d3,f17_d1_b3,f17_d1_v0;u32 f17_s_d0,f17_s_b0,f17_s_d1,f17_s_b1;u32 n_d11_live;u32 d11_0,d11_1,d11_2,d11_3,d11_4,d11_5,d11_6,d11_7,d11_8,d11_9,d11_10,d11_11,d11_12,d11_13,d11_14,d11_15,d11_16,d11_17,d11_18;u32 d11_19,d11_20,d11_21,d11_22,d11_23,d11_24,d11_25,d11_26,d11_27,d11_28,d11_29,d11_30,d11_31,d11_32,d11_33,d11_34,d11_35,d11_36,d11_37;
u32 w11_0,w11_1,w11_2,w11_3,w11_4,w11_5,w11_6,w11_7,w11_8,w11_9,w11_10,w11_11,w11_12,w11_13,w11_14,w11_15,w11_16,w11_17,w11_18;u32 w11_19,w11_20,w11_21,w11_22,w11_23,w11_24,w11_25,w11_26,w11_27,w11_28,w11_29,w11_30,w11_31,w11_32,w11_33,w11_34,w11_35,w11_36,w11_37;
}preproc_sel_t;
static preproc_sel_t g_pre_sel;
ALWAYS_INLINE u32 pp_d11_seen(const preproc_sel_t *sel,u32 d){
u32 n=sel->n_d11_live,h=0u;h|=(u32)(n>0u&&sel->d11_0==d)|(u32)(n>1u&&sel->d11_1==d)|(u32)(n>2u&&sel->d11_2==d)|(u32)(n>3u&&sel->d11_3==d);h|=(u32)(n>4u&&sel->d11_4==d)|(u32)(n>5u&&sel->d11_5==d)|(u32)(n>6u&&sel->d11_6==d)|(u32)(n>7u&&sel->d11_7==d);h|=(u32)(n>8u&&sel->d11_8==d)|(u32)(n>9u&&sel->d11_9==d)|(u32)(n>10u&&sel->d11_10==d)|(u32)(n>11u&&sel->d11_11==d);h|=(u32)(n>12u&&sel->d11_12==d)|(u32)(n>13u&&sel->d11_13==d)|(u32)(n>14u&&sel->d11_14==d)|(u32)(n>15u&&sel->d11_15==d);h|=(u32)(n>16u&&sel->d11_16==d)|(u32)(n>17u&&sel->d11_17==d)|(u32)(n>18u&&sel->d11_18==d)|(u32)(n>19u&&sel->d11_19==d);h|=(u32)(n>20u&&sel->d11_20==d)|(u32)(n>21u&&sel->d11_21==d)|(u32)(n>22u&&sel->d11_22==d)|(u32)(n>23u&&sel->d11_23==d);h|=(u32)(n>24u&&sel->d11_24==d)|(u32)(n>25u&&sel->d11_25==d)|(u32)(n>26u&&sel->d11_26==d)|(u32)(n>27u&&sel->d11_27==d);h|=(u32)(n>28u&&sel->d11_28==d)|(u32)(n>29u&&sel->d11_29==d)|(u32)(n>30u&&sel->d11_30==d)|(u32)(n>31u&&sel->d11_31==d);h|=(u32)(n>32u&&sel->d11_32==d)|(u32)(n>33u&&sel->d11_33==d)|(u32)(n>34u&&sel->d11_34==d)|(u32)(n>35u&&sel->d11_35==d);h|=(u32)(n>36u&&sel->d11_36==d)|(u32)(n>37u&&sel->d11_37==d);
return h;
}
ALWAYS_INLINE void pp_d11_push(preproc_sel_t *sel,u32 d,u32 w){
u32 i=sel->n_d11_live;
if (i>=38u) return;
if (i==0u){sel->d11_0=d;sel->w11_0=w;}else if (i==1u){sel->d11_1=d;sel->w11_1=w;}
else if (i==2u){sel->d11_2=d;sel->w11_2=w;}else if (i==3u){sel->d11_3=d;sel->w11_3=w;}
else if (i==4u){sel->d11_4=d;sel->w11_4=w;}else if (i==5u){sel->d11_5=d;sel->w11_5=w;}
else if (i==6u){sel->d11_6=d;sel->w11_6=w;}else if (i==7u){sel->d11_7=d;sel->w11_7=w;}
else if (i==8u){sel->d11_8=d;sel->w11_8=w;}else if (i==9u){sel->d11_9=d;sel->w11_9=w;}
else if (i==10u){sel->d11_10=d;sel->w11_10=w;}else if (i==11u){sel->d11_11=d;sel->w11_11=w;}
else if (i==12u){sel->d11_12=d;sel->w11_12=w;}else if (i==13u){sel->d11_13=d;sel->w11_13=w;}
else if (i==14u){sel->d11_14=d;sel->w11_14=w;}else if (i==15u){sel->d11_15=d;sel->w11_15=w;}
else if (i==16u){sel->d11_16=d;sel->w11_16=w;}else if (i==17u){sel->d11_17=d;sel->w11_17=w;}
else if (i==18u){sel->d11_18=d;sel->w11_18=w;}else if (i==19u){sel->d11_19=d;sel->w11_19=w;}
else if (i==20u){sel->d11_20=d;sel->w11_20=w;}else if (i==21u){sel->d11_21=d;sel->w11_21=w;}
else if (i==22u){sel->d11_22=d;sel->w11_22=w;}else if (i==23u){sel->d11_23=d;sel->w11_23=w;}
else if (i==24u){sel->d11_24=d;sel->w11_24=w;}else if (i==25u){sel->d11_25=d;sel->w11_25=w;}
else if (i==26u){sel->d11_26=d;sel->w11_26=w;}else if (i==27u){sel->d11_27=d;sel->w11_27=w;}
else if (i==28u){sel->d11_28=d;sel->w11_28=w;}else if (i==29u){sel->d11_29=d;sel->w11_29=w;}
else if (i==30u){sel->d11_30=d;sel->w11_30=w;}else if (i==31u){sel->d11_31=d;sel->w11_31=w;}
else if (i==32u){sel->d11_32=d;sel->w11_32=w;}else if (i==33u){sel->d11_33=d;sel->w11_33=w;}
else if (i==34u){sel->d11_34=d;sel->w11_34=w;}else if (i==35u){sel->d11_35=d;sel->w11_35=w;}
else if (i==36u){sel->d11_36=d;sel->w11_36=w;}else if (i==37u){sel->d11_37=d;sel->w11_37=w;}
sel->n_d11_live=i+1u;
}
ALWAYS_INLINE u32 pp_f12_any_live(const preproc_sel_t *sel,u32 d11,u32 *g12_cnt){
u32 t12=0u-sel->dw20-d11;
for (u32 k=0u;k<10u;k++){
u32 d12=(k==0u)?sel->f17_d6_d0:(k==1u)?sel->f17_d6_d1:(k==2u)?sel->f17_d5_d0:(k==3u)?sel->f17_d5_d1:
(k==4u)?sel->f17_d1_d0:(k==5u)?sel->f17_d1_d1:(k==6u)?sel->f17_d1_d2:(k==7u)?sel->f17_d1_d3:
(k==8u)?sel->f17_s_d0:sel->f17_s_d1;u32 c12=pp_cc_first(d12);
for (u32 st=0u;st<PREPROC_P7_C12_LIM;st++){
u32 x12=d12^c12;
if (pp_carry_compat(t12,s0(x12))){
if (*g12_cnt>=PREPROC_P7_G12_CAP) return 0u;
*g12_cnt=*g12_cnt+1u;pp_gf32_t g12;
if (pp_build_sheet(&g12,0u,d12,x12,t12)) return 1u;
}
if (!pp_cc_next(d12,&c12)) break;
}
}
return 0u;
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(preproc_sel_t *sel){
u32 im_s0=pp_derive_inv_poly(0u);u32 im_s1=pp_derive_inv_poly(1u);u32 dk=1u<<31u;u32 x21=s0(dk),dw21=0u-x21,pp_x20=s0(x21),dw20=pp_x20-((pp_x20&(0u-pp_x20))<<1u);u32 y22=s1(dk),z21=s1(x21),s0_20=s0(pp_x20),s1_20=s1(pp_x20);u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk);u32 r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));sel->dk=dk;sel->dw21=dw21;sel->dw20=dw20;sel->core_m_e21=s0_dk;sel->core_e1_21=s0_dk;sel->core_m_e22=s1s1_dk;sel->core_e1_22=s1s1_dk&s0_dk;sel->core_e2_22=s1s1_dk&(~s0_dk);sel->core_de20=dk-sel->core_e1_22;sel->core_m_a21=s0_dk|s1_dk;sel->ring_apm=dk|sel->core_m_a21;sel->core_xa=sel->ring_apm;sel->core_a2_21=s0_dk|r11_dk;sel->core_a1_21=s1_dk&(~r11_dk);sel->core_ve4_1q=sel->core_a2_21&(~sel->core_e1_22);sel->core_me4_1q=sel->core_ve4_1q|sel->core_e2_22;sel->core_ve4_2q=sel->core_ve4_1q&(~r11_dk);sel->core_me4_2q=sel->core_me4_1q&(~r11_dk);sel->cg25_mask_u4=(dk>>1u)|sel->core_e1_22;u32 img22=0u,img31=0u,dw17=0xFFFFFFFFu;
for (u32 q1=0u;q1<PREPROC_P1B_Q;q1++){
u32 i22=pp_signed_pat(y22,q1),d17=0u-i22;
if (d17>=dk) continue;
for (u32 q2=0u;q2<PREPROC_P1B_Q;q2++){
u32 i31=pp_signed_pat(y22,q2);
if (i31==0u||i31>=d17) continue;
if (d17<dw17||(d17==dw17&&i31<img31)){dw17=d17;img22=i22;img31=i31;}
}
}
sel->img22=img22;sel->img31=img31;sel->dw17=dw17;u32 dw16=0xFFFFFFFFu;
for (u32 q=0u;q<PREPROC_P1C_Q;q++){
u32 v=pp_signed_pat(z21,q);
if (pp_popcnt32(v)<=10u&&v<dw16) dw16=v;
}
sel->dw16=dw16;u32 dw15=0u,best_f16=0u,p2_sh=0u;
for (u32 q=0u;q<PREPROC_P2_Q;q++){
if (((q>>1u)&1u)==((q>>2u)&1u)) continue;
u32 v=pp_signed_pat(s1_20,q);
if (v>=dk) continue;
u32 t16=dk-v,tot=0u;
for (u32 c_hi=0u;c_hi<PREPROC_P2_CHI;c_hi++){
u32 ch=((c_hi&3u)<<19u)|(((c_hi>>2u)&7u)<<27u);
for (u32 c_lo=0u;c_lo<PREPROC_P2_CLO;c_lo++){
u32 x16=dw16^((c_lo<<4u)|ch);
if (pp_carry_compat(dw16,x16)&&pp_carry_compat(t16,s0(x16))&&p2_sh<PREPROC_P2_SH_CAP){
p2_sh++;pp_gf32_t g16;
if (pp_build_sheet(&g16,0u,dw16,x16,t16)){
u32 dim=32u-pp_popcnt32(g16.pv),sz=1u;
for (u32 k=0u;k<dim&&k<24u;k++) sz<<=1u;
tot+=sz;
}
}
}
}
if (tot>best_f16||(tot==best_f16&&(pp_popcnt32(v)<pp_popcnt32(dw15)||(pp_popcnt32(v)==pp_popcnt32(dw15)&&v>dw15)))){
best_f16=tot;dw15=v;
}
}
sel->dw15=dw15;u32 rm0=0u,rm1=0u,rm2=0u,rm3=0u;{
u32 d_lo=dw15&0x7FFFFu,bit=1u,cur=0u,ri=0u;
for (u32 k=0u;k<20u;k++){
if (d_lo&bit) cur|=(bit<<1u);
else if (cur){
if (ri==0u) rm0=cur;else if (ri==1u) rm1=cur;else if (ri==2u) rm2=cur;else if (ri==3u) rm3=cur;
ri++;cur=0u;
}
bit<<=1u;
}
}
u32 tgt18=img22-img31,neg_t18=0u-tgt18,lb18=neg_t18&(0u-neg_t18),hb18=neg_t18+lb18;u32 y18_d=(neg_t18^(hb18>>1u))|hb18;u32 x18=pp_apply_poly(0u,im_s0,y18_d);u32 b18_0=0u,b18_1=0u,b18_2=0u,b18_3=0u,b18_4=0u,b18_5=0u,b18_6=0u,b18_7=0u,b18_8=0u,b18_9=0u,b18_10=0u;{
u32 bit=1u,idx=0u;
for (u32 k=0u;k<32u;k++){
if (x18&bit){
if (idx==0u) b18_0=bit;else if (idx==1u) b18_1=bit;else if (idx==2u) b18_2=bit;
else if (idx==3u) b18_3=bit;else if (idx==4u) b18_4=bit;else if (idx==5u) b18_5=bit;
else if (idx==6u) b18_6=bit;else if (idx==7u) b18_7=bit;else if (idx==8u) b18_8=bit;
else if (idx==9u) b18_9=bit;else if (idx==10u) b18_10=bit;
idx++;
}
bit<<=1u;
}
}
u32 found=0u,p3_c19=0u,p3_g19=0u,p3_f15=0u,p3_g14=0u;
for (u32 q19=0u;q19<PREPROC_P3_Q19&&!found&&p3_c19<PREPROC_P3_C19_CAP;q19++){
if (((q19>>1u)&1u)==((q19>>2u)&1u)) continue;
u32 dw19=pp_signed_pat(s0_20,q19);
if (pp_popcnt32(dw19)>11u) continue;
for (u32 ca=0u;ca<PREPROC_P3_CA&&!found&&p3_c19<PREPROC_P3_C19_CAP;ca++){
for (u32 cb=0u;cb<PREPROC_P3_CB&&!found&&p3_c19<PREPROC_P3_C19_CAP;cb++){
u32 c19=(ca<<8u)|(cb<<19u),x19=dw19^c19;
if (!pp_carry_compat(dw19,x19)||pp_popcnt32(c19)>10u) continue;
p3_c19++;u32 y19=s0(x19);
for (u32 q18=0u;q18<PREPROC_P3_Q18&&!found&&p3_g19<PREPROC_P3_G19_CAP;q18++){
u32 dw18=((q18&1u)?(0u-b18_0):b18_0)+(((q18>>1u)&1u)?(0u-b18_1):b18_1)
+(((q18>>2u)&1u)?(0u-b18_2):b18_2)+(((q18>>3u)&1u)?(0u-b18_3):b18_3)
+(((q18>>4u)&1u)?(0u-b18_4):b18_4)+(((q18>>5u)&1u)?(0u-b18_5):b18_5)
+(((q18>>6u)&1u)?(0u-b18_6):b18_6)+(((q18>>7u)&1u)?(0u-b18_7):b18_7)
+(((q18>>8u)&1u)?(0u-b18_8):b18_8)+(((q18>>9u)&1u)?(0u-b18_9):b18_9)
+(((q18>>10u)&1u)?(0u-b18_10):b18_10);u32 neg18=0u-dw18;
if (!pp_carry_compat(neg18,y19)) continue;
pp_gf32_t g19;
if (!pp_build_sheet(&g19,0u,dw19,x19,neg18)) continue;
u32 rk19=pp_popcnt32(g19.pv);
if (rk19<24u) continue;
p3_g19++;u32 lim19=1u;for (u32 t=rk19;t<32u;t++) lim19<<=1u;u32 fm19=~g19.pv;
for (u32 m19=0u;m19<lim19&&!found&&p3_f15<PREPROC_P3_F15_CAP;m19++){
u32 w19=pp_gf_solve(&g19,pp_scatter(fm19,m19));u32 dw14=dw21-ds1_add(w19,dw19),neg14=0u-dw14;u32 has15=0u,c0=rm0;
for (u32 r0=0u;r0<7u&&!has15;r0++){
u32 cv0=(r0==0u)?0u:c0,c1=rm1;
for (u32 r1=0u;r1<4u&&!has15;r1++){
u32 cv1=(r1==0u)?0u:c1,c2=rm2;
for (u32 r2=0u;r2<5u&&!has15;r2++){
u32 cv2=(r2==0u)?0u:c2;
for (u32 r3=0u;r3<2u&&!has15;r3++){
u32 x15=dw15^(cv0|cv1|cv2|(r3?rm3:0u));
if (!pp_carry_compat(dw15,x15)||!pp_carry_compat(neg14,s0(x15))) continue;
pp_gf32_t g15;
if (pp_build_sheet(&g15,0u,dw15,x15,neg14)) has15=1u;
}
if (r2>0u) c2=(c2<<1u)&rm2;
}
if (r1>0u) c1=(c1<<1u)&rm1;
}
if (r0>0u) c0=(c0<<1u)&rm0;
}
if (!has15) continue;
p3_f15++;
for (u32 yc=0u;yc<PREPROC_P3_YC&&!found&&p3_g14<PREPROC_P3_G14_CAP;yc++){
for (u32 yb=0u;yb<PREPROC_P3_YB&&!found&&p3_g14<PREPROC_P3_G14_CAP;yb++){
for (u32 ya=0u;ya<PREPROC_P3_YA&&!found&&p3_g14<PREPROC_P3_G14_CAP;ya++){
u32 y16=dw16^((ya<<4u)|(yb<<19u)|(yc<<27u));
if (!pp_carry_compat(dw16,y16)) continue;
u32 x14=pp_apply_poly(1u,im_s1,y16);
if (!pp_carry_compat(dw14,x14)) continue;
pp_gf32_t g14;
if (!pp_build_sheet(&g14,1u,dw14,x14,dw16)) continue;
u32 rk14=pp_popcnt32(g14.pv);
if (rk14<26u) continue;
pp_gf32_t g18;
if (!pp_build_sheet(&g18,0u,dw18,x18,tgt18)) continue;
u32 rk18=pp_popcnt32(g18.pv);
if (rk18<16u) continue;
p3_g14++;u32 lim14=1u;for (u32 t=rk14;t<32u;t++) lim14<<=1u;u32 lim18=1u;for (u32 t=rk18;t<32u;t++) lim18<<=1u;u32 fm14=~g14.pv,fm18=~g18.pv;
for (u32 m14=0u;m14<lim14&&!found;m14++){
u32 w14=pp_gf_solve(&g14,pp_scatter(fm14,m14));u32 dw13=dk-ds0_add(w14,dw14);u32 m18c=0u,w18a=0u,w18b=0u;
for (u32 m18=0u;m18<lim18;m18++){
u32 w18=pp_gf_solve(&g18,pp_scatter(fm18,m18));
if ((dw20-ds1_add(w18,dw18))==dw13){
if (m18c==0u) w18a=w18;else if (m18c==1u) w18b=w18;
m18c++;
}
}
if (m18c==2u){
found=1u;sel->dw19=dw19;sel->dw18=dw18;sel->w19_fix=w19;sel->dw14=dw14;sel->w14_wit=w14;sel->dw13=dw13;sel->w18_0=w18a;sel->w18_1=w18b;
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
if (!found) return 0u;
sel->dw10=0u;sel->w10_wit=0u;sel->w15_0=0u;sel->w15_1=0u;sel->w15_2=0u;sel->w15_3=0u;{
u32 neg14=0u-sel->dw14,neg18=0u-sel->dw18,c0=rm0,p4_w10=0u;
for (u32 r0=0u;r0<7u&&!sel->w10_wit&&p4_w10<PREPROC_P4_W10_CAP;r0++){
u32 cv0=(r0==0u)?0u:c0,c1=rm1;
for (u32 r1=0u;r1<4u&&!sel->w10_wit&&p4_w10<PREPROC_P4_W10_CAP;r1++){
u32 cv1=(r1==0u)?0u:c1,c2=rm2;
for (u32 r2=0u;r2<5u&&!sel->w10_wit&&p4_w10<PREPROC_P4_W10_CAP;r2++){
u32 cv2=(r2==0u)?0u:c2;
for (u32 r3=0u;r3<2u&&!sel->w10_wit&&p4_w10<PREPROC_P4_W10_CAP;r3++){
u32 x15=dw15^(cv0|cv1|cv2|(r3?rm3:0u));pp_gf32_t g15;
if (!pp_build_sheet(&g15,0u,dw15,x15,neg14)) continue;
u32 rk15=pp_popcnt32(g15.pv);
if (rk15<24u) continue;
u32 lim15=1u;for (u32 t=rk15;t<32u;t++) lim15<<=1u;u32 fm15=~g15.pv;
for (u32 m15=0u;m15<lim15&&!sel->w10_wit&&p4_w10<PREPROC_P4_W10_CAP;m15++){
u32 w15=pp_gf_solve(&g15,pp_scatter(fm15,m15));u32 d10=dw17-ds1_add(w15,dw15);u32 cnt4=0u,a0=0u,a1=0u,a2=0u,a3=0u;
for (u32 k=0u;k<lim15;k++){
u32 wk=pp_gf_solve(&g15,pp_scatter(fm15,k));
if ((dw17-ds1_add(wk,dw15))==d10){
if (cnt4==0u) a0=wk;else if (cnt4==1u) a1=wk;else if (cnt4==2u) a2=wk;else if (cnt4==3u) a3=wk;
cnt4++;
}
}
if (cnt4!=4u||w15!=a0) continue;
p4_w10++;
for (u32 w=1u;w<PREPROC_P4_W10_LIM;w++){
if (ds0_add(w,d10)==neg18){
sel->dw10=d10;sel->w10_wit=w;sel->w15_0=a0;sel->w15_1=a1;sel->w15_2=a2;sel->w15_3=a3;break;
}
}
}
}
if (r2>0u) c2=(c2<<1u)&rm2;
}
if (r1>0u) c1=(c1<<1u)&rm1;
}
if (r0>0u) c0=(c0<<1u)&rm0;
}
}
if (!sel->w10_wit) return 0u;
{
pp_gf32_t g21;
if (!pp_build_both(&g21,dw21,x21,0u-dw20,0u-dw16)) return 0u;
u32 w21_0=pp_gf_solve(&g21,0u),t21_0=0u-dw20,t21_1=0u-dw16;u32 forbid=sel->core_xa|sel->core_m_e22|sel->core_me4_1q;u32 k6_sup=0u,nk6=0u,nw21=0u;sel->k6_0=0u;sel->k6_1=0u;sel->k6_2=0u;sel->k6_3=0u;sel->k6_4=0u;sel->k6_5=0u;sel->w21b_0=0u;sel->w21b_1=0u;sel->w21b_2=0u;sel->w21b_3=0u;sel->w21b_4=0u;sel->w21b_5=0u;sel->w21b_6=0u;sel->w21b_7=0u;sel->w21b_8=0u;sel->w21b_9=0u;pp_gf32_t ksp;pp_gf_init(&ksp);u32 cg_forbid=forbid|(r2_dk>>2u)|(sel->core_e1_22>>1u)|((sel->core_m_e22&(~sel->core_e1_22))<<1u);u32 s1_e1=S1(sel->core_e1_22),m1=1u;
for (u32 i=0u;i<32u;i++){
if ((m1&cg_forbid)==0u&&(S1(m1)&s1_e1)==0u&&
ds0_add(w21_0^m1,dw21)==t21_0&&ds1_add(w21_0^m1,dw21)==t21_1){
u32 opv=ksp.pv;(void)pp_gf_add(&ksp,m1,0u);
if (ksp.pv!=opv){
if (nk6==0u) sel->k6_2=m1;else if (nk6==1u) sel->k6_3=m1;else if (nk6==2u) sel->k6_4=m1;else if (nk6==3u) sel->k6_5=m1;
nk6++;k6_sup|=m1;
}
}
m1<<=1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 v=m1|m2;
if ((v&cg_forbid)==0u&&(S1(v)&s1_e1)==0u&&
ds0_add(w21_0^v,dw21)==t21_0&&ds1_add(w21_0^v,dw21)==t21_1){
u32 opv=ksp.pv;(void)pp_gf_add(&ksp,v,0u);
if (ksp.pv!=opv){sel->k6_1=v;nk6++;k6_sup|=v;}
}
m2<<=1u;
}
m1<<=1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 m3=m2<<1u;
for (u32 l=j+1u;l<32u;l++){
u32 v=m1|m2|m3;
if ((v&cg_forbid)==0u&&(S1(v)&s1_e1)==0u&&
ds0_add(w21_0^v,dw21)==t21_0&&ds1_add(w21_0^v,dw21)==t21_1){
u32 opv=ksp.pv;(void)pp_gf_add(&ksp,v,0u);
if (ksp.pv!=opv){sel->k6_0=v;nk6++;k6_sup|=v;}
}
m3<<=1u;
}
m2<<=1u;
}
m1<<=1u;
}
pp_gf32_t wsp;pp_gf_init(&wsp);m1=1u;
for (u32 i=0u;i<32u;i++){
if ((m1&k6_sup)==0u&&ds0_add(w21_0^m1,dw21)==t21_0&&ds1_add(w21_0^m1,dw21)==t21_1){
u32 opv=wsp.pv;(void)pp_gf_add(&wsp,m1,0u);
if (wsp.pv!=opv){
if (nw21==0u) sel->w21b_0=m1;else if (nw21==1u) sel->w21b_1=m1;else if (nw21==2u) sel->w21b_2=m1;
else if (nw21==3u) sel->w21b_3=m1;else if (nw21==4u) sel->w21b_4=m1;else if (nw21==5u) sel->w21b_5=m1;
else if (nw21==6u) sel->w21b_6=m1;else if (nw21==7u) sel->w21b_7=m1;else if (nw21==8u) sel->w21b_8=m1;
else if (nw21==9u) sel->w21b_9=m1;
nw21++;
}
}
m1<<=1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 v=m1|m2;
if ((v&k6_sup)==0u&&ds0_add(w21_0^v,dw21)==t21_0&&ds1_add(w21_0^v,dw21)==t21_1){
u32 opv=wsp.pv;(void)pp_gf_add(&wsp,v,0u);
if (wsp.pv!=opv){if (nw21==8u) sel->w21b_8=v;else if (nw21==9u) sel->w21b_9=v;nw21++;}
}
m2<<=1u;
}
m1<<=1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 m3=m2<<1u;
for (u32 l=j+1u;l<32u;l++){
u32 v=m1|m2|m3;
if ((v&k6_sup)==0u&&ds0_add(w21_0^v,dw21)==t21_0&&ds1_add(w21_0^v,dw21)==t21_1){
u32 opv=wsp.pv;(void)pp_gf_add(&wsp,v,0u);
if (wsp.pv!=opv){if (nw21==8u) sel->w21b_8=v;else if (nw21==9u) sel->w21b_9=v;nw21++;}
}
m3<<=1u;
}
m2<<=1u;
}
m1<<=1u;
}
if (nk6!=6u||nw21!=10u) return 0u;
sel->k6_sup=k6_sup;u32 wm=w21_0;
#define PP_CLR(vec) do { if (wm & pp_msb32(vec)) wm ^= (vec); } while (0)
PP_CLR(sel->w21b_9);PP_CLR(sel->w21b_8);PP_CLR(sel->w21b_7);PP_CLR(sel->w21b_6);PP_CLR(sel->w21b_5);PP_CLR(sel->w21b_4);PP_CLR(sel->w21b_3);PP_CLR(sel->w21b_2);PP_CLR(sel->w21b_1);PP_CLR(sel->w21b_0);PP_CLR(sel->k6_0);PP_CLR(sel->k6_1);PP_CLR(sel->k6_2);PP_CLR(sel->k6_3);PP_CLR(sel->k6_4);PP_CLR(sel->k6_5);
#undef PP_CLR
u32 avoid_up=((sel->core_xa|sel->core_m_e22)>>1u)|(sel->core_e1_22>>2u);
#define PP_POL(kv) do { u32 hit = (kv) & avoid_up; if (hit && ((wm & hit) == 0u)) wm ^= (kv); } while (0)
PP_POL(sel->k6_0);PP_POL(sel->k6_1);PP_POL(sel->k6_2);PP_POL(sel->k6_3);PP_POL(sel->k6_4);PP_POL(sel->k6_5);
#undef PP_POL
sel->w21_ref=wm;sel->cg25_mask_u2=k6_sup|(r2_dk>>1u);sel->cg25_val_u2=wm&k6_sup;sel->cg25_mask_u0=sel->cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));sel->cg25_val_u0=sel->cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);pp_gf32_t g20;
if (!pp_build_both(&g20,dw20,pp_x20,0u-sel->dw19,dk-dw15)) return 0u;
sel->f20_v0=0u;sel->f20_v1=0u;sel->f20_v2=0u;sel->f20_v3=0u;sel->f20_v4=0u;sel->f20_v5=0u;sel->f20_v6=0u;sel->f20_v7=0u;sel->f20_v8=0u;sel->f20_v9=0u;sel->f20_v10=0u;sel->f20_v11=0u;sel->f20_v12=0u;sel->f20_v13=0u;sel->f20_v14=0u;u32 f20=pp_gf_solve(&g20,0u),fm20=~g20.pv,bit=1u,fi=0u;
for (u32 b=0u;b<32u;b++){
if (fm20&bit){
u32 vk=pp_gf_solve(&g20,bit)^f20;
if (fi==0u) sel->f20_v0=vk;else if (fi==1u) sel->f20_v1=vk;else if (fi==2u) sel->f20_v2=vk;
else if (fi==3u) sel->f20_v3=vk;else if (fi==4u) sel->f20_v4=vk;else if (fi==5u) sel->f20_v5=vk;
else if (fi==6u) sel->f20_v6=vk;else if (fi==7u) sel->f20_v7=vk;else if (fi==8u) sel->f20_v8=vk;
else if (fi==9u) sel->f20_v9=vk;else if (fi==10u) sel->f20_v10=vk;else if (fi==11u) sel->f20_v11=vk;
else if (fi==12u) sel->f20_v12=vk;else if (fi==13u) sel->f20_v13=vk;else if (fi==14u) sel->f20_v14=vk;
fi++;
}
bit<<=1u;
}
if (fi!=15u) return 0u;
for (u32 pass=0u;pass<2u;pass++){
#define PP_MIN20(v) do { if (f20 & pp_msb32(v)) f20 ^= (v); } while (0)
PP_MIN20(sel->f20_v14);PP_MIN20(sel->f20_v13);PP_MIN20(sel->f20_v12);PP_MIN20(sel->f20_v11);PP_MIN20(sel->f20_v10);PP_MIN20(sel->f20_v9);PP_MIN20(sel->f20_v8);PP_MIN20(sel->f20_v7);PP_MIN20(sel->f20_v6);PP_MIN20(sel->f20_v5);PP_MIN20(sel->f20_v4);PP_MIN20(sel->f20_v3);PP_MIN20(sel->f20_v2);PP_MIN20(sel->f20_v1);PP_MIN20(sel->f20_v0);
#undef PP_MIN20
}
sel->f20_base=f20;pp_gf32_t g22;
if (!pp_build_both(&g22,dk,dk,0u-dw21,img22)) return 0u;
sel->w22_ref=pp_gf_solve(&g22,0u);sel->a22=(SHA256_IV_2&(~sel->core_xa))|sel->ring_apm;sel->e22=(SHA256_IV_3&(~sel->core_me4_2q))|sel->core_ve4_2q;sel->ring_ca=sel->a22-sel->w22_ref;sel->ring_ce=sel->e22-sel->w22_ref;
}
{
u32 neg16=0u-dw16,n_d6=0u,n_d5=0u,n_d1=0u,n_s=0u;u32 p6_sh=0u,p6_cc=0u,p6_hit=0u;sel->f17_d6_d0=0u;sel->f17_d6_b0=0u;sel->f17_d6_d1=0u;sel->f17_d6_b1=0u;sel->f17_d6_v0=0u;sel->f17_d6_v1=0u;sel->f17_d6_v2=0u;sel->f17_d6_v3=0u;sel->f17_d6_v4=0u;sel->f17_d6_v5=0u;sel->f17_d5_d0=0u;sel->f17_d5_b0=0u;sel->f17_d5_d1=0u;sel->f17_d5_b1=0u;sel->f17_d5_v0=0u;sel->f17_d5_v1=0u;sel->f17_d5_v2=0u;sel->f17_d5_v3=0u;sel->f17_d5_v4=0u;sel->f17_d1_d0=0u;sel->f17_d1_b0=0u;sel->f17_d1_d1=0u;sel->f17_d1_b1=0u;sel->f17_d1_d2=0u;sel->f17_d1_b2=0u;sel->f17_d1_d3=0u;sel->f17_d1_b3=0u;sel->f17_d1_v0=0u;sel->f17_s_d0=0u;sel->f17_s_b0=0u;sel->f17_s_d1=0u;sel->f17_s_b1=0u;
for (u32 cm=0u;cm<PREPROC_P6_CM&&p6_sh<PREPROC_P6_SH_CAP;cm++){
u32 x17=dw17^(cm<<13u);pp_gf32_t g17;
if (!pp_build_sheet(&g17,0u,dw17,x17,neg16)) continue;
p6_sh++;u32 y17_1=s1(x17);pp_im12_t im;pp_im12_build(&im,&g17,y17_1);u32 n_im=1u;for (u32 k=0u;k<im.dim;k++) n_im<<=1u;u32 t_and=0xFFFFFFFFu,t_or=0u;
for (u32 q=0u;q<n_im;q++){
u32 ds=y17_1-(pp_im12_eval(&im,q)<<1u);u32 tgt13=0u-dw21-(sel->dw19-ds);t_and&=tgt13;t_or|=tgt13;
}
u32 c13=pp_cc_first(sel->dw13);
for (u32 st=0u;st<PREPROC_P6_C13_LIM&&p6_cc<PREPROC_P6_CC_CAP;st++){
u32 x13=sel->dw13^c13,y13=s0(x13);
if (pp_cc_fixed(t_and,t_or,y13)){
p6_cc++;
for (u32 q=0u;q<n_im&&p6_hit<PREPROC_P6_HIT_CAP;q++){
u32 ds=y17_1-(pp_im12_eval(&im,q)<<1u);u32 d12=sel->dw19-ds,tgt13=0u-dw21-d12;
if (!pp_carry_compat(tgt13,y13)) continue;
p6_hit++;pp_gf32_t g13,gb;
if (!pp_build_sheet(&g13,0u,sel->dw13,x13,tgt13)) continue;
if (!pp_build_both(&gb,dw17,x17,neg16,ds)) continue;
u32 seen=(u32)(n_d6>0u&&sel->f17_d6_d0==d12)|(u32)(n_d6>1u&&sel->f17_d6_d1==d12)
|(u32)(n_d5>0u&&sel->f17_d5_d0==d12)|(u32)(n_d5>1u&&sel->f17_d5_d1==d12)
|(u32)(n_d1>0u&&sel->f17_d1_d0==d12)|(u32)(n_d1>1u&&sel->f17_d1_d1==d12)
|(u32)(n_d1>2u&&sel->f17_d1_d2==d12)|(u32)(n_d1>3u&&sel->f17_d1_d3==d12)
|(u32)(n_s>0u&&sel->f17_s_d0==d12)|(u32)(n_s>1u&&sel->f17_s_d1==d12);
if (seen) continue;
u32 dim=32u-pp_popcnt32(gb.pv),w0=pp_gf_solve(&gb,0u),fm=~gb.pv;u32 v0=0u,v1=0u,v2=0u,v3=0u,v4=0u,v5=0u,bi=0u,bit=1u;
for (u32 b=0u;b<32u;b++){
if (fm&bit){
u32 vk=pp_gf_solve(&gb,bit)^w0;
if (bi==0u) v0=vk;else if (bi==1u) v1=vk;else if (bi==2u) v2=vk;
else if (bi==3u) v3=vk;else if (bi==4u) v4=vk;else if (bi==5u) v5=vk;
bi++;
}
bit<<=1u;
}
if (v5&&(w0&pp_msb32(v5))) w0^=v5;
if (v4&&(w0&pp_msb32(v4))) w0^=v4;
if (v3&&(w0&pp_msb32(v3))) w0^=v3;
if (v2&&(w0&pp_msb32(v2))) w0^=v2;
if (v1&&(w0&pp_msb32(v1))) w0^=v1;
if (v0&&(w0&pp_msb32(v0))) w0^=v0;
if (dim==6u){
if (n_d6==0u){sel->f17_d6_d0=d12;sel->f17_d6_b0=w0;sel->f17_d6_v0=v0;sel->f17_d6_v1=v1;sel->f17_d6_v2=v2;sel->f17_d6_v3=v3;sel->f17_d6_v4=v4;sel->f17_d6_v5=v5;}
else if (n_d6==1u){sel->f17_d6_d1=d12;sel->f17_d6_b1=w0;}
n_d6++;
}else if (dim==5u){
if (n_d5==0u){sel->f17_d5_d0=d12;sel->f17_d5_b0=w0;sel->f17_d5_v0=v0;sel->f17_d5_v1=v1;sel->f17_d5_v2=v2;sel->f17_d5_v3=v3;sel->f17_d5_v4=v4;}
else if (n_d5==1u){sel->f17_d5_d1=d12;sel->f17_d5_b1=w0;}
n_d5++;
}else if (dim==1u){
if (n_d1==0u){sel->f17_d1_d0=d12;sel->f17_d1_b0=w0;sel->f17_d1_v0=v0;}
else if (n_d1==1u){sel->f17_d1_d1=d12;sel->f17_d1_b1=w0;}
else if (n_d1==2u){sel->f17_d1_d2=d12;sel->f17_d1_b2=w0;}
else if (n_d1==3u){sel->f17_d1_d3=d12;sel->f17_d1_b3=w0;}
n_d1++;
}else if (dim==0u){
if (n_s==0u){sel->f17_s_d0=d12;sel->f17_s_b0=w0;}
else if (n_s==1u){sel->f17_s_d1=d12;sel->f17_s_b1=w0;}
n_s++;
}
}
}
if (!pp_cc_next(sel->dw13,&c13)) break;
}
}
if (n_d6!=2u||n_d5!=2u||n_d1!=4u||n_s!=2u) return 0u;
}
sel->n_d11_live=0u;{
u32 t16=dk-dw15,tgt11=0u-sel->dw19-sel->dw10;u32 p7_sh=0u,p7_cc=0u,p7_g11=0u,p7_f12=0u,p7_g12=0u;
for (u32 c_hi=0u;c_hi<PREPROC_P7_CHI&&p7_sh<PREPROC_P7_SH_CAP;c_hi++){
u32 ch=((c_hi&3u)<<19u)|(((c_hi>>2u)&7u)<<27u);
for (u32 c_lo=0u;c_lo<PREPROC_P7_CLO&&p7_sh<PREPROC_P7_SH_CAP;c_lo++){
u32 x16=dw16^((c_lo<<4u)|ch);pp_gf32_t g16;
if (!pp_build_sheet(&g16,0u,dw16,x16,t16)) continue;
p7_sh++;u32 y16_1=s1(x16);pp_im12_t im;pp_im12_build(&im,&g16,y16_1);u32 n_im=1u;for (u32 k=0u;k<im.dim;k++) n_im<<=1u;u32 d_and=0xFFFFFFFFu,d_or=0u;
for (u32 q=0u;q<n_im;q++){
u32 d11=sel->dw18-(y16_1-(pp_im12_eval(&im,q)<<1u));d_and&=d11;d_or|=d11;
}
u32 c11=pp_cc_first(tgt11);
for (u32 st=0u;st<PREPROC_P7_C11_LIM&&p7_cc<PREPROC_P7_CC_CAP;st++){
u32 x11=pp_apply_poly(0u,im_s0,tgt11^c11);
if (pp_cc_fixed(d_and,d_or,x11)){
p7_cc++;
for (u32 q=0u;q<n_im&&p7_g11<PREPROC_P7_G11_CAP;q++){
u32 d11=sel->dw18-(y16_1-(pp_im12_eval(&im,q)<<1u));
if (!pp_carry_compat(d11,x11)||pp_d11_seen(sel,d11)) continue;
p7_g11++;pp_gf32_t g11;
if (!pp_build_sheet(&g11,0u,d11,x11,tgt11)) continue;
u32 w11=pp_gf_solve(&g11,0u);
if (w11==0u&&pp_popcnt32(g11.pv)<32u) w11=pp_gf_solve(&g11,~g11.pv);
if (w11!=0u&&p7_f12<PREPROC_P7_F12_CAP){
p7_f12++;
if (pp_f12_any_live(sel,d11,&p7_g12)) pp_d11_push(sel,d11,w11);
}
}
}
if (!pp_cc_next(tgt11,&c11)) break;
}
}
}
if (sel->n_d11_live!=38u) return 0u;
}
u32 ok=1u;
for (u32 t=0u;t<PREPROC_P8_RING;t++){
u32 u0=s0(t+SHA256_K_0),u1=s1(t+SHA256_K_1),u2=s0(t+SHA256_K_2);u32 u3=s1(t+SHA256_K_3),u4=s0(t+SHA256_K_4),u5=s1(t+SHA256_K_5),w23=s0(t+SHA256_K_6);u32 a21=(u0&(~(sel->core_xa|sel->cg25_mask_u0)))|(sel->ring_apm|sel->cg25_val_u0);u32 db=u1&(~sel->core_m_a21),gb=u2&(~(sel->core_m_e22|sel->cg25_mask_u2)),hb=u3&(~sel->core_m_e21);u32 e4r=u4|sel->cg25_mask_u4,e4l=e4r+sel->core_de20;u32 la=sel->a22,lb=a21,lc=db|sel->core_a1_21,ld=u5;u32 le=sel->e22,lf=gb|sel->core_e1_22|sel->cg25_val_u2,lg=hb|sel->core_e1_21,lh=e4l;u32 ra=sel->a22,rb=a21,rc=db|sel->core_a2_21,rd=u5^dk;u32 re=sel->e22,rf=gb|sel->core_e2_22|sel->cg25_val_u2,rg=hb,rh=e4r;sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,w23,SHA256_K_23);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,w23,SHA256_K_23);ok&=(u32)((la-ra)==dk)&(u32)(le==re);
}
return ok;
}
ALWAYS_INLINE u32 bind_preproc_sel(const preproc_sel_t *sel){
g_pre_a22=sel->a22;g_pre_e22=sel->e22;g_pre_kw22l=SHA256_K_22+sel->w22_ref;g_pre_kw22r=SHA256_K_22+(sel->w22_ref+sel->dk);g_pre_k21r=SHA256_K_21+sel->dw21;g_pre_k20r=SHA256_K_20+sel->dw20;g_pre_kw19l=SHA256_K_19+sel->w19_fix;g_pre_kw19r=SHA256_K_19+(sel->w19_fix+sel->dw19);g_pre_dw18_10=sel->dw18+sel->dw10;g_pre_u0_mask=sel->core_xa|sel->cg25_mask_u0;g_pre_u0_keep=~g_pre_u0_mask;g_pre_u0_set=sel->ring_apm|sel->cg25_val_u0;g_pre_m_a21_inv=~sel->core_m_a21;g_pre_a1_21=sel->core_a1_21;g_pre_a2_21=sel->core_a2_21;g_pre_u2_mask=sel->core_m_e22|sel->cg25_mask_u2;g_pre_u2_keep=~g_pre_u2_mask;g_pre_e1_22_set=sel->core_e1_22|sel->cg25_val_u2;g_pre_e2_22_set=sel->core_e2_22|sel->cg25_val_u2;g_pre_m_e21_inv=~sel->core_m_e21;g_pre_e1_21=sel->core_e1_21;g_pre_cg25_u4=sel->cg25_mask_u4;g_pre_core_de20=sel->core_de20;g_pre_core_xa=sel->core_xa;g_pre_ring_apm=sel->ring_apm;g_pre_core_me4_2q=sel->core_me4_2q;g_pre_core_ve4_2q=sel->core_ve4_2q;g_pre_core_m_a21=sel->core_m_a21;g_pre_core_m_e22=sel->core_m_e22;g_pre_core_m_e21=sel->core_m_e21;g_pre_a1_xor_a2=sel->core_a1_21^sel->core_a2_21;g_pre_e1_xor_e2=sel->core_e1_22^sel->core_e2_22;g_pre_img22=sel->img22;g_pre_w22_ref=sel->w22_ref;g_pre_w21_ref=sel->w21_ref;g_pre_k6_sup_inv=~sel->k6_sup;g_pre_k6_0=sel->k6_0;g_pre_k6_1=sel->k6_1;g_pre_neg_dw21=0u-sel->dw21;g_pre_tgt16=sel->dk-sel->dw15;
g_pre_dw21=sel->dw21;g_pre_dw20=sel->dw20;g_pre_dw19=sel->dw19;g_pre_dw18=sel->dw18;g_pre_dw17=sel->dw17;g_pre_dw16=sel->dw16;g_pre_dw15=sel->dw15;g_pre_dw14=sel->dw14;g_pre_dw13=sel->dw13;g_pre_dw10=sel->dw10;g_pre_w19_fix=sel->w19_fix;g_pre_w18_0=sel->w18_0;g_pre_w18_1=sel->w18_1;g_pre_w15_0=sel->w15_0;g_pre_w15_1=sel->w15_1;g_pre_w15_2=sel->w15_2;g_pre_w15_3=sel->w15_3;g_pre_w14_wit=sel->w14_wit;g_pre_w10_wit=sel->w10_wit;g_pre_w21b_0=sel->w21b_0;g_pre_w21b_1=sel->w21b_1;g_pre_w21b_2=sel->w21b_2;g_pre_w21b_3=sel->w21b_3;g_pre_w21b_4=sel->w21b_4;g_pre_w21b_5=sel->w21b_5;g_pre_w21b_6=sel->w21b_6;g_pre_w21b_7=sel->w21b_7;g_pre_w21b_8=sel->w21b_8;g_pre_w21b_9=sel->w21b_9;g_pre_f20_base_hi=sel->f20_base&(~0x0020001Fu);g_pre_w1_0=sel->f20_base;g_pre_w1_1=sel->f20_base^sel->f20_v1;g_pre_w1_2=sel->f20_base^sel->f20_v0;g_pre_w1_3=sel->f20_base^sel->f20_v0^sel->f20_v1;g_pre_w3_0=g_pre_w1_0;g_pre_w3_1=g_pre_w1_0^sel->f20_v2;g_pre_w3_2=g_pre_w1_1;g_pre_w3_3=g_pre_w1_1^sel->f20_v2;g_pre_w3_4=g_pre_w1_2;g_pre_w3_5=g_pre_w1_2^sel->f20_v2;g_pre_w3_6=g_pre_w1_3;g_pre_w3_7=g_pre_w1_3^sel->f20_v2;g_pre_f17_d6_d0=sel->f17_d6_d0;g_pre_f17_d6_b0=sel->f17_d6_b0;g_pre_f17_d6_d1=sel->f17_d6_d1;g_pre_f17_d6_b1=sel->f17_d6_b1;g_pre_f17_d6_v0=sel->f17_d6_v0;g_pre_f17_d6_v1=sel->f17_d6_v1;g_pre_f17_d6_v2=sel->f17_d6_v2;
g_pre_f17_d6_v3=sel->f17_d6_v3;g_pre_f17_d6_v4=sel->f17_d6_v4;g_pre_f17_d6_v5=sel->f17_d6_v5;g_pre_f17_d5_d0=sel->f17_d5_d0;g_pre_f17_d5_b0=sel->f17_d5_b0;g_pre_f17_d5_d1=sel->f17_d5_d1;g_pre_f17_d5_b1=sel->f17_d5_b1;g_pre_f17_d5_v0=sel->f17_d5_v0;g_pre_f17_d5_v1=sel->f17_d5_v1;g_pre_f17_d5_v2=sel->f17_d5_v2;g_pre_f17_d5_v3=sel->f17_d5_v3;g_pre_f17_d5_v4=sel->f17_d5_v4;g_pre_f17_d1_d0=sel->f17_d1_d0;g_pre_f17_d1_b0=sel->f17_d1_b0;g_pre_f17_d1_d1=sel->f17_d1_d1;g_pre_f17_d1_b1=sel->f17_d1_b1;g_pre_f17_d1_d2=sel->f17_d1_d2;g_pre_f17_d1_b2=sel->f17_d1_b2;g_pre_f17_d1_d3=sel->f17_d1_d3;g_pre_f17_d1_b3=sel->f17_d1_b3;g_pre_f17_d1_v0=sel->f17_d1_v0;g_pre_f17_s_d0=sel->f17_s_d0;g_pre_f17_s_b0=sel->f17_s_b0;g_pre_f17_s_d1=sel->f17_s_d1;g_pre_f17_s_b1=sel->f17_s_b1;g_pre_d11_0=sel->d11_0;g_pre_w11_0=sel->w11_0;g_pre_d11_1=sel->d11_1;g_pre_w11_1=sel->w11_1;g_pre_d11_2=sel->d11_2;g_pre_w11_2=sel->w11_2;g_pre_d11_3=sel->d11_3;g_pre_w11_3=sel->w11_3;g_pre_d11_4=sel->d11_4;g_pre_w11_4=sel->w11_4;g_pre_d11_5=sel->d11_5;g_pre_w11_5=sel->w11_5;g_pre_d11_6=sel->d11_6;g_pre_w11_6=sel->w11_6;g_pre_d11_7=sel->d11_7;g_pre_w11_7=sel->w11_7;g_pre_d11_8=sel->d11_8;g_pre_w11_8=sel->w11_8;g_pre_d11_9=sel->d11_9;g_pre_w11_9=sel->w11_9;g_pre_d11_10=sel->d11_10;g_pre_w11_10=sel->w11_10;g_pre_d11_11=sel->d11_11;g_pre_w11_11=sel->w11_11;
g_pre_d11_12=sel->d11_12;g_pre_w11_12=sel->w11_12;g_pre_d11_13=sel->d11_13;g_pre_w11_13=sel->w11_13;g_pre_d11_14=sel->d11_14;g_pre_w11_14=sel->w11_14;g_pre_d11_15=sel->d11_15;g_pre_w11_15=sel->w11_15;g_pre_d11_16=sel->d11_16;g_pre_w11_16=sel->w11_16;g_pre_d11_17=sel->d11_17;g_pre_w11_17=sel->w11_17;g_pre_d11_18=sel->d11_18;g_pre_w11_18=sel->w11_18;g_pre_d11_19=sel->d11_19;g_pre_w11_19=sel->w11_19;g_pre_d11_20=sel->d11_20;g_pre_w11_20=sel->w11_20;g_pre_d11_21=sel->d11_21;g_pre_w11_21=sel->w11_21;g_pre_d11_22=sel->d11_22;g_pre_w11_22=sel->w11_22;g_pre_d11_23=sel->d11_23;g_pre_w11_23=sel->w11_23;g_pre_d11_24=sel->d11_24;g_pre_w11_24=sel->w11_24;g_pre_d11_25=sel->d11_25;g_pre_w11_25=sel->w11_25;g_pre_d11_26=sel->d11_26;g_pre_w11_26=sel->w11_26;g_pre_d11_27=sel->d11_27;g_pre_w11_27=sel->w11_27;g_pre_d11_28=sel->d11_28;g_pre_w11_28=sel->w11_28;g_pre_d11_29=sel->d11_29;g_pre_w11_29=sel->w11_29;g_pre_d11_30=sel->d11_30;g_pre_w11_30=sel->w11_30;g_pre_d11_31=sel->d11_31;g_pre_w11_31=sel->w11_31;g_pre_d11_32=sel->d11_32;g_pre_w11_32=sel->w11_32;g_pre_d11_33=sel->d11_33;g_pre_w11_33=sel->w11_33;g_pre_d11_34=sel->d11_34;g_pre_w11_34=sel->w11_34;g_pre_d11_35=sel->d11_35;g_pre_w11_35=sel->w11_35;g_pre_d11_36=sel->d11_36;g_pre_w11_36=sel->w11_36;g_pre_d11_37=sel->d11_37;g_pre_w11_37=sel->w11_37;u32 wire_chk=((sel->f20_base&0x002000FFu)^0x00000004u)
|(sel->f20_v0^0x00200015u)|(sel->f20_v1^0x00000002u)|(sel->f20_v2^0x00000008u)
|(sel->f20_v3^0x00000020u)|(sel->f20_v4^0x00811040u)|(sel->f20_v5^0x00000080u)
|(sel->f20_v6^0x20100100u)|(sel->f20_v7^0x00000200u)|(sel->f20_v8^0x80084400u)
|(sel->f20_v9^0x00000800u)|(sel->f20_v10^0x10002000u)|(sel->f20_v11^0x00040000u)
|(sel->f20_v12^0x00400000u)|(sel->f20_v13^0x05000000u)|(sel->f20_v14^0x40000000u)
|(sel->w21b_9^0x040a0000u)|(sel->w21b_4^0x00040000u)|(sel->w21b_5^0x02000000u)
|(sel->w21b_6^0x08000000u)|(sel->w21b_7^0x20000000u);
return (u32)(wire_chk==0u);
}
ALWAYS_INLINE u32 r46_find_w11_for_d11(u32 d11){
u32 w=0u;w|=(0u-(u32)(d11==g_pre_d11_0))&g_pre_w11_0;w|=(0u-(u32)(d11==g_pre_d11_1))&g_pre_w11_1;w|=(0u-(u32)(d11==g_pre_d11_2))&g_pre_w11_2;w|=(0u-(u32)(d11==g_pre_d11_3))&g_pre_w11_3;w|=(0u-(u32)(d11==g_pre_d11_4))&g_pre_w11_4;w|=(0u-(u32)(d11==g_pre_d11_5))&g_pre_w11_5;w|=(0u-(u32)(d11==g_pre_d11_6))&g_pre_w11_6;w|=(0u-(u32)(d11==g_pre_d11_7))&g_pre_w11_7;w|=(0u-(u32)(d11==g_pre_d11_8))&g_pre_w11_8;w|=(0u-(u32)(d11==g_pre_d11_9))&g_pre_w11_9;w|=(0u-(u32)(d11==g_pre_d11_10))&g_pre_w11_10;w|=(0u-(u32)(d11==g_pre_d11_11))&g_pre_w11_11;w|=(0u-(u32)(d11==g_pre_d11_12))&g_pre_w11_12;w|=(0u-(u32)(d11==g_pre_d11_13))&g_pre_w11_13;w|=(0u-(u32)(d11==g_pre_d11_14))&g_pre_w11_14;w|=(0u-(u32)(d11==g_pre_d11_15))&g_pre_w11_15;w|=(0u-(u32)(d11==g_pre_d11_16))&g_pre_w11_16;w|=(0u-(u32)(d11==g_pre_d11_17))&g_pre_w11_17;w|=(0u-(u32)(d11==g_pre_d11_18))&g_pre_w11_18;w|=(0u-(u32)(d11==g_pre_d11_19))&g_pre_w11_19;w|=(0u-(u32)(d11==g_pre_d11_20))&g_pre_w11_20;w|=(0u-(u32)(d11==g_pre_d11_21))&g_pre_w11_21;w|=(0u-(u32)(d11==g_pre_d11_22))&g_pre_w11_22;w|=(0u-(u32)(d11==g_pre_d11_23))&g_pre_w11_23;w|=(0u-(u32)(d11==g_pre_d11_24))&g_pre_w11_24;w|=(0u-(u32)(d11==g_pre_d11_25))&g_pre_w11_25;w|=(0u-(u32)(d11==g_pre_d11_26))&g_pre_w11_26;w|=(0u-(u32)(d11==g_pre_d11_27))&g_pre_w11_27;w|=(0u-(u32)(d11==g_pre_d11_28))&g_pre_w11_28;w|=(0u-(u32)(d11==g_pre_d11_29))&g_pre_w11_29;
w|=(0u-(u32)(d11==g_pre_d11_30))&g_pre_w11_30;w|=(0u-(u32)(d11==g_pre_d11_31))&g_pre_w11_31;w|=(0u-(u32)(d11==g_pre_d11_32))&g_pre_w11_32;w|=(0u-(u32)(d11==g_pre_d11_33))&g_pre_w11_33;w|=(0u-(u32)(d11==g_pre_d11_34))&g_pre_w11_34;w|=(0u-(u32)(d11==g_pre_d11_35))&g_pre_w11_35;w|=(0u-(u32)(d11==g_pre_d11_36))&g_pre_w11_36;w|=(0u-(u32)(d11==g_pre_d11_37))&g_pre_w11_37;
return w;
}
typedef struct{u32 A9,A8,A7,A6,E9,E8,E7,E6,w20,w18,w17,w16,w15,w13,w12,w11,d12,d11;}core_cand_t;
LOCAL_NOINLINE u32 verify_phase1_core_r46(core_cand_t c){
u32 la=c.A9,lb=c.A8,lc=c.A7,ld=c.A6,le=c.E9,lf=c.E8,lg=c.E7,lh=c.E6;u32 ra=la,rb=lb,rc=lc,rd=ld,re=le,rf=lf,rg=lg,rh=lh;sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_pre_w10_wit,SHA256_K_10);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_pre_w10_wit+g_pre_dw10,SHA256_K_10);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w11,SHA256_K_11);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w11+c.d11,SHA256_K_11);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w12,SHA256_K_12);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w12+c.d12,SHA256_K_12);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w13,SHA256_K_13);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w13+g_pre_dw13,SHA256_K_13);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_pre_w14_wit,SHA256_K_14);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_pre_w14_wit+g_pre_dw14,SHA256_K_14);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w15,SHA256_K_15);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w15+g_pre_dw15,SHA256_K_15);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w16,SHA256_K_16);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w16+g_pre_dw16,SHA256_K_16);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w17,SHA256_K_17);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w17+g_pre_dw17,SHA256_K_17);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w18,SHA256_K_18);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w18+g_pre_dw18,SHA256_K_18);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_pre_w19_fix,SHA256_K_19);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_pre_w19_fix+g_pre_dw19,SHA256_K_19);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w20,SHA256_K_20);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w20+g_pre_dw20,SHA256_K_20);u32 l21_0=la,l21_1=lb,l21_2=lc,l21_3=ld,l21_4=le,l21_5=lf,l21_6=lg,l21_7=lh,w21_b=g_o_w21_low,w21_h=g_o_w21_hi5;
if(w21_h&1u){w21_b^=g_pre_w21b_9;}
if(w21_h&2u){w21_b^=g_pre_w21b_4;}
if(w21_h&4u){w21_b^=g_pre_w21b_5;}
if(w21_h&8u){w21_b^=g_pre_w21b_6;}
if(w21_h&16u){w21_b^=g_pre_w21b_7;}
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,w21_b,SHA256_K_21);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,w21_b+g_pre_dw21,SHA256_K_21);sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_pre_w22_ref,SHA256_K_22);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_pre_w22_ref+B31_DK,SHA256_K_22);
if(la!=ra||lb!=rb||le!=re)return 0u;
if((la&g_pre_core_xa)!=g_pre_ring_apm||(lb&g_pre_u0_mask)!=g_pre_u0_set)return 0u;
if((le&g_pre_core_me4_2q)!=g_pre_core_ve4_2q)return 0u;
if((lc&g_pre_core_m_a21)!=g_pre_a1_21||(rc&g_pre_core_m_a21)!=g_pre_a2_21||(lc^rc)!=g_pre_a1_xor_a2)return 0u;
if((ld^rd)!=B31_DK)return 0u;
if((lf&g_pre_u2_mask)!=g_pre_e1_22_set||(rf&g_pre_u2_mask)!=g_pre_e2_22_set||(lf^rf)!=g_pre_e1_xor_e2)return 0u;
if((lg&g_pre_core_m_e21)!=g_pre_e1_21||(rg&g_pre_core_m_e21)!=0u||(lg^rg)!=g_pre_e1_21)return 0u;
if((rh&g_pre_cg25_u4)!=g_pre_cg25_u4||(lh-rh)!=g_pre_core_de20)return 0u;
if(g_ncores>=R46_MAX_CORES)return 0u;
u32 T1_9=c.A9-S0(c.A8)-MAJ(c.A8,c.A7,c.A6),A5=c.E9-T1_9;u32 T1_8=c.A8-S0(c.A7)-MAJ(c.A7,c.A6,A5),A4=c.E8-T1_8;u32 T1_7=c.A7-S0(c.A6)-MAJ(c.A6,A5,A4),A3=c.E7-T1_7;u32 T1_6=c.A6-S0(A5)-MAJ(A5,A4,A3),A2=c.E6-T1_6;u32 T1_5=A5-S0(A4)-MAJ(A4,A3,A2),CW9=(T1_9-S1(c.E8)-CH(c.E8,c.E7,c.E6)-SHA256_K_9)-T1_5;g_c_A2=A2;g_c_A3=A3;g_c_A4=A4;g_c_A5=A5;g_c_A6=c.A6;g_c_A7=c.A7;g_c_A8=c.A8;g_c_A9=c.A9;g_c_CR_BASE=c.w16-s1(g_pre_w14_wit)-CW9;g_c_WL_11=c.w11;g_c_WL_12=c.w12;g_c_WL_13=c.w13;g_c_WL_15=c.w15;g_c_DW11=c.d11;g_c_DW12=c.d12;g_c_W16=c.w16;g_c_W17=c.w17;g_c_W18=c.w18;g_c_W20=c.w20;g_c_W21_BASE=w21_b;g_c_L21_0=l21_0;g_c_L21_1=l21_1;g_c_L21_2=l21_2;g_c_L21_3=l21_3;g_c_L21_4=l21_4;g_c_L21_5=l21_5;g_c_L21_6=l21_6;g_c_L21_7=l21_7;g_ncores=1u;g_p1_found=1u;return 1u;
}
typedef struct{u32 A9,A8,A7,A6,E9,EL10,ER10,CE8L,T11L,T11R,T10L,w20,w18,w17,w16,w15,w13,w11,d12,d11;}eq13_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq13_hit(eq13_ctx_t c){
u32 tgt12=0u-g_pre_dw20-c.d11;
for(u32 hi=0u;hi<65536u;hi++){u32 base=hi<<16u;for(u32 lo=0u;lo<65536u;lo++){
u32 w12=base|lo;if(ds0_add(w12,c.d12)==tgt12){
u32 E8=c.CE8L-w12,CE7L=c.T11L-S1(c.EL10)-CH(c.EL10,c.E9,E8)-SHA256_K_11,CE7R=c.T11R-S1(c.ER10)-CH(c.ER10,c.E9,E8)-SHA256_K_11;
if((CE7R-CE7L)==c.d11){
u32 E7=CE7L-c.w11,E6=c.T10L-S1(c.E9)-CH(c.E9,E8,E7)-SHA256_K_10-g_pre_w10_wit;core_cand_t cc={c.A9,c.A8,c.A7,c.A6,c.E9,E8,E7,E6,c.w20,c.w18,c.w17,c.w16,c.w15,c.w13,w12,c.w11,c.d12,c.d11};
if(verify_phase1_core_r46(cc))return 1u;}}}}
return 0u;
}
typedef struct{u32 A9,A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,T12L,T12R,T11L,T11R,T10L,w20,w18,w17,w16,w15,w11,d12,d11;}eq14_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq14_hit(eq14_ctx_t c){
u32 tgt13=0u-g_pre_dw21-c.d12;
for(u32 hi=0u;hi<65536u&&g_win_n_eq13<P1_CAP_EQ13;hi++){u32 base=hi<<16u;for(u32 lo=0u;lo<65536u&&g_win_n_eq13<P1_CAP_EQ13;lo++){
u32 w13=base|lo;if(ds0_add(w13,g_pre_dw13)==tgt13){
u32 E9=c.CE9L-w13,CE8L=c.T12L-S1(c.EL11)-CH(c.EL11,c.EL10,E9)-SHA256_K_12,CE8R=c.T12R-S1(c.ER11)-CH(c.ER11,c.ER10,E9)-SHA256_K_12;
if((CE8R-CE8L)==c.d12&&g_win_n_eq13<P1_CAP_EQ13){g_win_n_eq13=g_win_n_eq13+1ULL;
eq13_ctx_t nx={c.A9,c.A8,c.A7,c.A6,E9,c.EL10,c.ER10,CE8L,c.T11L,c.T11R,c.T10L,c.w20,c.w18,c.w17,c.w16,c.w15,w13,c.w11,c.d12,c.d11};
if(phase1_close_eq13_hit(nx))return 1u;}}}}
return 0u;
}
typedef struct{u32 AL11,AR11,AL10,AR10,A9,A8,EL14,ER14,EL13,ER13,EL12,ER12,T15L,T15R,T14L,T14R,T13L,T13R,T12L,T12R,T11L,T11R,CE11L,CE11R,w20,w18,w17,w16,w11,d12,d11;}eq16_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq16_hit(eq16_ctx_t c){
for(u32 i15=0u;i15<4u&&g_win_n_eq14<P1_CAP_EQ14;i15++){
u32 w15=(i15==0u)?g_pre_w15_0:((i15==1u)?g_pre_w15_1:((i15==2u)?g_pre_w15_2:g_pre_w15_3));u32 EL11=c.CE11L-w15,ER11=c.CE11R-(w15+g_pre_dw15),A7=EL11-c.T11L;u32 T10L=c.AL10-S0(c.A9)-MAJ(c.A9,c.A8,A7),T10R=c.AR10-S0(c.A9)-MAJ(c.A9,c.A8,A7);u32 CE10L=c.T14L-S1(c.EL13)-CH(c.EL13,c.EL12,EL11)-SHA256_K_14,CE10R=c.T14R-S1(c.ER13)-CH(c.ER13,c.ER12,ER11)-SHA256_K_14;
if((CE10R-CE10L-g_pre_dw14)!=(T10R-T10L))continue;
u32 EL10=CE10L-g_pre_w14_wit,ER10=CE10R-(g_pre_w14_wit+g_pre_dw14),A6=EL10-T10L;u32 CE9L=c.T13L-S1(c.EL12)-CH(c.EL12,EL11,EL10)-SHA256_K_13,CE9R=c.T13R-S1(c.ER12)-CH(c.ER12,ER11,ER10)-SHA256_K_13;
if((CE9R-CE9L)==g_pre_dw13&&g_win_n_eq14<P1_CAP_EQ14){g_win_n_eq14=g_win_n_eq14+1ULL;
eq14_ctx_t nx={c.A9,c.A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,c.T12L,c.T12R,c.T11L,c.T11R,T10L,c.w20,c.w18,c.w17,c.w16,w15,c.w11,c.d12,c.d11};
if(phase1_close_eq14_hit(nx))return 1u;}}
return 0u;
}
typedef struct{u32 AL12,AR12,AL11,AR11,AL10,AR10,A9,EL15,ER15,EL14,ER14,EL13,ER13,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,T12L,T12R,CE12L,CE12R,w20,w18,w17,d12;}eq17_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq17_hit(eq17_ctx_t c){
u32 tgt16=g_pre_tgt16;
for(u32 hi=0u;hi<65536u&&g_win_n_eq16<P1_CAP_EQ16;hi++){u32 base=hi<<16u;for(u32 lo=0u;lo<65536u&&g_win_n_eq16<P1_CAP_EQ16;lo++){
u32 w16=base|lo;if(ds0_add(w16,g_pre_dw16)==tgt16){
u32 d11=g_pre_dw18-ds1_add(w16,g_pre_dw16),w11=r46_find_w11_for_d11(d11);if(w11==0u)continue;u32 EL12=c.CE12L-w16,ER12=c.CE12R-(w16+g_pre_dw16),A8=EL12-c.T12L;u32 T11L=c.AL11-S0(c.AL10)-MAJ(c.AL10,c.A9,A8),T11R=c.AR11-S0(c.AR10)-MAJ(c.AR10,c.A9,A8);u32 CE11L=c.T15L-S1(c.EL14)-CH(c.EL14,c.EL13,EL12)-SHA256_K_15,CE11R=c.T15R-S1(c.ER14)-CH(c.ER14,c.ER13,ER12)-SHA256_K_15;
if((CE11R-g_pre_dw15-T11R)==(CE11L-T11L)&&g_win_n_eq16<P1_CAP_EQ16){g_win_n_eq16=g_win_n_eq16+1ULL;
eq16_ctx_t nx={c.AL11,c.AR11,c.AL10,c.AR10,c.A9,A8,c.EL14,c.ER14,c.EL13,c.ER13,EL12,ER12,c.T15L,c.T15R,c.T14L,c.T14R,c.T13L,c.T13R,c.T12L,c.T12R,T11L,T11R,CE11L,CE11R,c.w20,c.w18,c.w17,w16,w11,c.d12,d11};
if(phase1_close_eq16_hit(nx))return 1u;}}}}
return 0u;
}
typedef struct{u32 AL13,AR13,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,T17L,T17R,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,CE13L,CE13R,w20,w18;}eq18_ctx_t;
LOCAL_NOINLINE u32 phase1_try_f17(eq18_ctx_t c,u32 d12,u32 w17){
if(g_win_n_eq17>=P1_CAP_EQ17)return 0u;
u32 EL13=c.CE13L-w17,ER13=c.CE13R-(w17+g_pre_dw17),A9=EL13-c.T13L;u32 T12L=c.AL12-S0(c.AL11)-MAJ(c.AL11,c.AL10,A9),T12R=c.AR12-S0(c.AR11)-MAJ(c.AR11,c.AR10,A9);u32 CE12L=c.T16L-S1(c.EL15)-CH(c.EL15,c.EL14,EL13)-SHA256_K_16,CE12R=c.T16R-S1(c.ER15)-CH(c.ER15,c.ER14,ER13)-SHA256_K_16;
if((CE12R-g_pre_dw16-T12R)==(CE12L-T12L)&&g_win_n_eq17<P1_CAP_EQ17){g_win_n_eq17=g_win_n_eq17+1ULL;
eq17_ctx_t nx={c.AL12,c.AR12,c.AL11,c.AR11,c.AL10,c.AR10,A9,c.EL15,c.ER15,c.EL14,c.ER14,EL13,ER13,c.T16L,c.T16R,c.T15L,c.T15R,c.T14L,c.T14R,c.T13L,c.T13R,T12L,T12R,CE12L,CE12R,c.w20,c.w18,w17,d12};
if(phase1_close_eq17_hit(nx))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 phase1_close_eq18_hit(eq18_ctx_t c){
for(u32 m=0u;m<64u&&g_win_n_eq17<P1_CAP_EQ17;m++){
u32 dm=((0u-(m&1u))&g_pre_f17_d6_v0)^((0u-((m>>1u)&1u))&g_pre_f17_d6_v1)^((0u-((m>>2u)&1u))&g_pre_f17_d6_v2)^((0u-((m>>3u)&1u))&g_pre_f17_d6_v3)^((0u-((m>>4u)&1u))&g_pre_f17_d6_v4)^((0u-((m>>5u)&1u))&g_pre_f17_d6_v5);
if(phase1_try_f17(c,g_pre_f17_d6_d0,g_pre_f17_d6_b0^dm))return 1u;
if(phase1_try_f17(c,g_pre_f17_d6_d1,g_pre_f17_d6_b1^dm))return 1u;
}
for(u32 m=0u;m<32u&&g_win_n_eq17<P1_CAP_EQ17;m++){
u32 dm=((0u-(m&1u))&g_pre_f17_d5_v0)^((0u-((m>>1u)&1u))&g_pre_f17_d5_v1)^((0u-((m>>2u)&1u))&g_pre_f17_d5_v2)^((0u-((m>>3u)&1u))&g_pre_f17_d5_v3)^((0u-((m>>4u)&1u))&g_pre_f17_d5_v4);
if(phase1_try_f17(c,g_pre_f17_d5_d0,g_pre_f17_d5_b0^dm))return 1u;
if(phase1_try_f17(c,g_pre_f17_d5_d1,g_pre_f17_d5_b1^dm))return 1u;
}
for(u32 m=0u;m<2u&&g_win_n_eq17<P1_CAP_EQ17;m++){
u32 dm=(0u-(m&1u))&g_pre_f17_d1_v0;
if(phase1_try_f17(c,g_pre_f17_d1_d0,g_pre_f17_d1_b0^dm))return 1u;
if(phase1_try_f17(c,g_pre_f17_d1_d1,g_pre_f17_d1_b1^dm))return 1u;
if(phase1_try_f17(c,g_pre_f17_d1_d2,g_pre_f17_d1_b2^dm))return 1u;
if(phase1_try_f17(c,g_pre_f17_d1_d3,g_pre_f17_d1_b3^dm))return 1u;
}
if(phase1_try_f17(c,g_pre_f17_s_d0,g_pre_f17_s_b0))return 1u;
if(phase1_try_f17(c,g_pre_f17_s_d1,g_pre_f17_s_b1))return 1u;
return 0u;
}
LOCAL_NOINLINE void phase1_close_eq19_hit(u32 w20){
u32 EL16=g_h_c16L-w20,ER16=g_h_c16R-w20,AL12=g_h_c12L-w20,AR12=g_h_c12R-w20;u32 EL15=g_h_c15L-(g_o_ne18L&EL16),ER15=g_h_c15R-(g_o_ne18R&ER16);u32 T15L=g_p1_AL15-S0(g_p1_AL14)-MAJ(g_p1_AL14,g_h_a13L,AL12),T15R=g_p1_AR15-S0(g_p1_AR14)-MAJ(g_p1_AR14,g_h_a13R,AR12);u32 AL11=EL15-T15L,AR11=ER15-T15R;u32 T14L=g_p1_AL14-S0(g_h_a13L)-MAJ(g_h_a13L,AL12,AL11),T14R=g_p1_AR14-S0(g_h_a13R)-MAJ(g_h_a13R,AR12,AR11);u32 cEL14=g_p1_T18L-S1(g_h_e17L)-CH(g_h_e17L,EL16,EL15)-SHA256_K_18,cER14=g_p1_T18R-S1(g_h_e17R)-CH(g_h_e17R,ER16,ER15)-SHA256_K_18-g_pre_dw18;
for(u32 i18=0u;i18<2u&&g_sub_n_eq18<P1_CAP_EQ18;i18++){
u32 w18=(i18!=0u)?g_pre_w18_1:g_pre_w18_0,EL14=cEL14-w18,ER14=cER14-w18,AL10=EL14-T14L,AR10=ER14-T14R;u32 T13L=g_h_a13L-S0(AL12)-MAJ(AL12,AL11,AL10),T13R=g_h_a13R-S0(AR12)-MAJ(AR12,AR11,AR10);u32 CE13L=g_p1_T17L-S1(EL16)-CH(EL16,EL15,EL14)-SHA256_K_17,CE13R=g_p1_T17R-S1(ER16)-CH(ER16,ER15,ER14)-SHA256_K_17;
if((CE13R-g_pre_dw17-T13R)==(CE13L-T13L)&&g_sub_n_eq18<P1_CAP_EQ18){g_sub_n_eq18++;
eq18_ctx_t nx={g_h_a13L,g_h_a13R,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,g_p1_T17L,g_p1_T17R,g_p1_T16L,g_p1_T16R,T15L,T15R,T14L,T14R,T13L,T13R,CE13L,CE13R,w20,w18};(void)phase1_close_eq18_hit(nx);}}
}
typedef struct{u32 v,bo;}sub_res_t;
#define SUB1_B(a,b,bi,d,bo) do{u32 _t=(b)^(bi);(d)=(a)^_t;(bo)=((b)&(bi))|(((~(a))&1u)&_t);}while(0)
#define FA_B(a,b,ci,s,co) do{u32 _t=(a)^(b);(s)=_t^(ci);(co)=((a)&(b))|(_t&(ci));}while(0)
#define SB(J) do{SUB1_B(bit_at(a,J),bit_at(b,J),bi,d,bi);r|=shl_at(d,J);}while(0)
ALWAYS_INLINE sub_res_t bool_sub_17_26(u32 a,u32 b,u32 old_d,u32 old_b){
u32 bi=((a>>17u)^(old_b>>17u)^(old_d>>17u))&1u,d,r=old_d&0x0001ffffu;SB(17u);SB(18u);SB(19u);SB(20u);SB(21u);SB(22u);SB(23u);SB(24u);SB(25u);SB(26u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_lhs_17_23(u32 a,u32 b,u32 old_d,u32 old_a){
u32 bi=((old_a>>17u)^(b>>17u)^(old_d>>17u))&1u,d,r=old_d&0x0001ffffu;SB(17u);SB(18u);SB(19u);SB(20u);SB(21u);SB(22u);SB(23u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_18_26(u32 a,u32 b,u32 old_d,u32 old_b){
u32 bi=((a>>18u)^(old_b>>18u)^(old_d>>18u))&1u,d,r=old_d&0x0003ffffu;SB(18u);SB(19u);SB(20u);SB(21u);SB(22u);SB(23u);SB(24u);SB(25u);SB(26u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_lhs_18_23(u32 a,u32 b,u32 old_d,u32 old_a){
u32 bi=((old_a>>18u)^(b>>18u)^(old_d>>18u))&1u,d,r=old_d&0x0003ffffu;SB(18u);SB(19u);SB(20u);SB(21u);SB(22u);SB(23u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_25_26(u32 a,u32 b,u32 old_d,u32 old_b){
u32 bi=((a>>25u)^(old_b>>25u)^(old_d>>25u))&1u,d,r=old_d&0x01ffffffu;SB(25u);SB(26u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_24_25_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 d,r=old_d&0x00ffffffu;SB(24u);SB(25u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_27_28_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 d,r=old_d&0x07ffffffu;SB(27u);SB(28u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_29_29_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 d,r=old_d&0x1fffffffu;SB(29u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_30_30_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 d,r=old_d&0x3fffffffu;SB(30u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_31_31_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 r=old_d&0x7fffffffu;r|=((((a>>31u)^(b>>31u)^bi)&1u)<<31u);sub_res_t o;o.v=r;o.bo=0u;return o;}
ALWAYS_INLINE sub_res_t bool_sub_26_26_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 d,r=old_d&0x03ffffffu;SB(26u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_27_27_a_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 d,r=old_d&0x07ffffffu;SB(27u);sub_res_t o;o.v=r;o.bo=bi;return o;}
ALWAYS_INLINE sub_res_t bool_sub_a28_31_bo(u32 a,u32 b,u32 old_d,u32 bi){
u32 d,r=old_d&0x0fffffffu;SB(28u);SB(29u);SB(30u);r|=((((a>>31u)^(b>>31u)^bi)&1u)<<31u);sub_res_t o;o.v=r;o.bo=0u;return o;}
#undef SB
typedef struct{u32 bd,cy;}bd_res_t;
#define S1B(x,i) (bit_at((x),((i)+6u)&31u)^bit_at((x),((i)+11u)&31u)^bit_at((x),((i)+25u)&31u))
#define S0B(x,i) (bit_at((x),((i)+2u)&31u)^bit_at((x),((i)+13u)&31u)^bit_at((x),((i)+22u)&31u))
ALWAYS_INLINE bd_res_t bool_bd_0_1(u32 bd_o,u32 eL,u32 eR,u32 aR,u32 aL){
u32 s1,c1,s2,c2,s3,nc1,nc2,nc3,out;FA_B(bd_o&1u,S1B(eL,0u),(~S1B(eR,0u))&1u,s1,c1);FA_B(s1,S0B(aR,0u),(~S0B(aL,0u))&1u,s2,c2);out=s2;FA_B((bd_o>>1u)&1u,S1B(eL,1u),(~S1B(eR,1u))&1u,s1,nc1);FA_B(s1,S0B(aR,1u),(~S0B(aL,1u))&1u,s2,nc2);FA_B(s2,c1,c2,s3,nc3);out|=(((~s3)&1u)<<1u);bd_res_t o;o.bd=out;o.cy=nc1|(nc2<<1u)|(nc3<<2u)|(s3<<3u);return o;}
#define BDB(I) do{u32 nc1,nc2,nc3,nr;FA_B(bit_at(bd_o,I),S1B(eL,I),(~S1B(eR,I))&1u,s1,nc1);FA_B(s1,S0B(aR,I),(~S0B(aL,I))&1u,s2,nc2);FA_B(s2,c1,c2,s3,nc3);FA_B(s3,c3,r,oi,nr);out|=shl_at(oi,I);c1=nc1;c2=nc2;c3=nc3;r=nr;}while(0)
ALWAYS_INLINE bd_res_t bool_bd_2_3(u32 bd_o,u32 eL,u32 eR,u32 aR,u32 aL,u32 cy,u32 bd_k){
u32 c1=cy&1u,c2=(cy>>1u)&1u,c3=(cy>>2u)&1u,r=(cy>>3u)&1u,s1,s2,s3,oi,out=bd_k;BDB(2u);BDB(3u);bd_res_t o;o.bd=out;o.cy=c1|(c2<<1u)|(c3<<2u)|(r<<3u);return o;}
ALWAYS_INLINE bd_res_t bool_bd_4(u32 bd_o,u32 eL,u32 eR,u32 aR,u32 aL,u32 cy,u32 bd_k){
u32 c1=cy&1u,c2=(cy>>1u)&1u,c3=(cy>>2u)&1u,r=(cy>>3u)&1u,s1,s2,s3,oi,out=bd_k;BDB(4u);bd_res_t o;o.bd=out;o.cy=c1|(c2<<1u)|(c3<<2u)|(r<<3u);return o;}
ALWAYS_INLINE bd_res_t bool_bd_5(u32 bd_o,u32 eL,u32 eR,u32 aR,u32 aL,u32 cy,u32 bd_k){
u32 c1=cy&1u,c2=(cy>>1u)&1u,c3=(cy>>2u)&1u,r=(cy>>3u)&1u,s1,s2,s3,oi,out=bd_k;BDB(5u);bd_res_t o;o.bd=out;o.cy=c1|(c2<<1u)|(c3<<2u)|(r<<3u);return o;}
ALWAYS_INLINE bd_res_t bool_bd_6_8(u32 bd_o,u32 eL,u32 eR,u32 aR,u32 aL,u32 cy,u32 bd_k){
u32 c1=cy&1u,c2=(cy>>1u)&1u,c3=(cy>>2u)&1u,r=(cy>>3u)&1u,s1,s2,s3,oi,out=bd_k;BDB(6u);BDB(7u);BDB(8u);bd_res_t o;o.bd=out;o.cy=c1|(c2<<1u)|(c3<<2u)|(r<<3u);return o;}
ALWAYS_INLINE bd_res_t bool_bd_9_16(u32 bd_o,u32 eL,u32 eR,u32 aR,u32 aL,u32 cy,u32 bd_k){
u32 c1=cy&1u,c2=(cy>>1u)&1u,c3=(cy>>2u)&1u,r=(cy>>3u)&1u,s1,s2,s3,oi,out=bd_k;BDB(9u);BDB(10u);BDB(11u);BDB(12u);BDB(13u);BDB(14u);BDB(15u);BDB(16u);bd_res_t o;o.bd=out;o.cy=c1|(c2<<1u)|(c3<<2u)|(r<<3u);return o;}
ALWAYS_INLINE bd_res_t bool_bd_17_31(u32 bd_o,u32 eL,u32 eR,u32 aR,u32 aL,u32 cy,u32 bd_k){
u32 c1=cy&1u,c2=(cy>>1u)&1u,c3=(cy>>2u)&1u,r=(cy>>3u)&1u,s1,s2,s3,oi,out=bd_k;BDB(17u);BDB(18u);BDB(19u);BDB(20u);BDB(21u);BDB(22u);BDB(23u);BDB(24u);BDB(25u);BDB(26u);BDB(27u);BDB(28u);BDB(29u);BDB(30u);out|=((((bd_o>>31u)^S1B(eL,31u)^(~S1B(eR,31u))^S0B(aR,31u)^(~S0B(aL,31u))^c1^c2^c3^r)&1u)<<31u);bd_res_t o;o.bd=out;o.cy=0u;return o;}
#undef BDB
ALWAYS_INLINE u32 bool_dup2_4(u32 m){return ((m&1u)?3u:0u)|((m&2u)?12u:0u);}
ALWAYS_INLINE u32 bool_dup2_8(u32 m){return ((m&1u)?3u:0u)|((m&2u)?12u:0u)|((m&4u)?48u:0u)|((m&8u)?192u:0u);}
ALWAYS_INLINE u32 bool_dup2_16(u32 m){return ((m&1u)?3u:0u)|((m&2u)?12u:0u)|((m&4u)?48u:0u)|((m&8u)?192u:0u)|((m&16u)?768u:0u)|((m&32u)?3072u:0u)|((m&64u)?12288u:0u)|((m&128u)?49152u:0u);}
ALWAYS_INLINE u32 bool_ne8_0(u32 x){u32 a=x|(x>>4u);a|=a>>2u;return (a|(a>>1u))&1u;}
ALWAYS_INLINE u32 bool_ne16_0(u32 x){u32 a=x|(x>>8u);a|=a>>4u;a|=a>>2u;return (a|(a>>1u))&1u;}
typedef struct{u32 ok0,ok1,t15L,t15R,m16L0,m16R0,e15L0,e15R0,qAL,qAR,tL0,tR0,xaL0,xaR0,pAL1,pAR1,chL0,chR0,mjL0,mjR0,pCh,dMjL,dMjR;}fpair_ctx_t;
typedef struct{u32 ok,u16L,u16R,u12L,u12R,m16L,m16R,t15L,t15R,e15L,e15R,qAL,qAR,tL,tR,xaL,xaR,pAL1,pAR1,chL,chR,mjL,mjR,pCh;}fsum_ctx_t;
typedef struct{u32 fb0,fb1,cs0,cs1;}fdual_res_t;
ALWAYS_INLINE u32 bool_f_step_full(u32 u20,u32 cs,u32 c16Lb,u32 c16Rb,u32 c12Lb,u32 c12Rb,u32 c15Lb,u32 c15Rb,u32 ne18Lb,u32 ne18Rb,u32 bA11Lb,u32 bA11Rb,u32 axLb,u32 axRb,u32 e17Lb,u32 e17Rb,u32 a13Lb,u32 a13Rb,u32 *out_cs){
u32 b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u,b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u;u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,fc0=(cs>>10u)&1u,fc1=(cs>>11u)&1u;u32 e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R;SUB1_B(c16Lb,u20,b16L,e16L,b16L);SUB1_B(c16Rb,u20,b16R,e16R,b16R);SUB1_B(c12Lb,u20,b12L,a12L,b12L);SUB1_B(c12Rb,u20,b12R,a12R,b12R);SUB1_B(c15Lb,ne18Lb&e16L,b15L,e15L,b15L);SUB1_B(c15Rb,ne18Rb&e16R,b15R,e15R,b15R);FA_B(e15L,bA11Lb,cAL0,tL,cAL0);FA_B(tL,axLb&a12L,cAL1,a11L,cAL1);FA_B(e15R,bA11Rb,cAR0,tR,cAR0);FA_B(tR,axRb&a12R,cAR1,a11R,cAR1);u32 chL=e15L^(e17Lb&(e16L^e15L)),chR=e15R^(e17Rb&(e16R^e15R));u32 mjL=(a13Lb&a12L)^((a13Lb^a12L)&a11L),mjR=(a13Rb&a12R)^((a13Rb^a12R)&a11R);u32 s0_,c0_,fb,c1_,nfc0,nfc1;FA_B(chR,(~chL)&1u,mjL,s0_,c0_);FA_B(s0_,(~mjR)&1u,fc0,fb,c1_);FA_B(c0_,c1_,fc1,nfc0,nfc1);*out_cs=(b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(nfc0<<10u)|(nfc1<<11u);
return fb;}
ALWAYS_INLINE fpair_ctx_t bool_f_pair_ctx_48(u32 cs,u32 c16Lb,u32 c16Rb,u32 c12Lb,u32 c12Rb,u32 c15Lb,u32 c15Rb,u32 ne18Lb,u32 ne18Rb,u32 bA11Lb,u32 bA11Rb,u32 axLb,u32 axRb,u32 e17Lb,u32 e17Rb,u32 a13Lb,u32 a13Rb,u32 bdb,u32 dA11Lb,u32 dA11Rb,u32 mChLRb){
u32 b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u,b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u;u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,fc0=(cs>>10u)&1u;u32 e16L0=c16Lb^b16L,e16R0=c16Rb^b16R,a12L0=c12Lb^b12L,a12R0=c12Rb^b12R;u32 m16L0=ne18Lb&e16L0,m16R0=ne18Rb&e16R0,t15L=c15Lb^b15L,t15R=c15Rb^b15R,e15L0=t15L^m16L0,e15R0=t15R^m16R0;u32 qAL=bA11Lb^cAL0,tL0=e15L0^qAL,xaL0=axLb&a12L0,pAL1=tL0^xaL0,a11L0=pAL1^cAL1;u32 qAR=bA11Rb^cAR0,tR0=e15R0^qAR,xaR0=axRb&a12R0,pAR1=tR0^xaR0,a11R0=pAR1^cAR1;u32 chL0=e15L0^(e17Lb&(e16L0^e15L0)),chR0=e15R0^(e17Rb&(e16R0^e15R0));u32 tML=a12L0^a11L0,sML=a13Lb^a11L0,mjL0=a11L0^(tML&sML),tMR=a12R0^a11R0,sMR=a13Rb^a11R0,mjR0=a11R0^(tMR&sMR);u32 pCh=chR0^chL0,chk0=pCh^mjL0^mjR0^fc0^bdb;u32 dMjL=sML^(dA11Lb&(sML^((~tML)&1u))),dMjR=sMR^(dA11Rb&(sMR^((~tMR)&1u)));u32 chk1=chk0^mChLRb^dMjL^dMjR;fpair_ctx_t o={((~chk0)&1u),((~chk1)&1u),t15L,t15R,m16L0,m16R0,e15L0,e15R0,qAL,qAR,tL0,tR0,xaL0,xaR0,pAL1,pAR1,chL0,chR0,mjL0,mjR0,pCh,dMjL,dMjR};return o;}
ALWAYS_INLINE u32 bool_f_carry_u0_34(fpair_ctx_t p,u32 cs,u32 c16Lb,u32 c16Rb,u32 c12Lb,u32 c12Rb,u32 bA11Lb,u32 bA11Rb,u32 bdb){
u32 b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u,b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u;u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,fc0=(cs>>10u)&1u,fc1=(cs>>11u)&1u;u32 nb16L=((~c16Lb)&1u)&b16L,nb16R=((~c16Rb)&1u)&b16R,nb12L=((~c12Lb)&1u)&b12L,nb12R=((~c12Rb)&1u)&b12R;u32 nb15L=(p.m16L0&((~p.t15L)&1u))|(b15L&p.t15L),nb15R=(p.m16R0&((~p.t15R)&1u))|(b15R&p.t15R);u32 ncAL0=(bA11Lb&cAL0)|(p.e15L0&p.qAL),ncAL1=(p.tL0&p.xaL0)|(p.pAL1&cAL1);u32 ncAR0=(bA11Rb&cAR0)|(p.e15R0&p.qAR),ncAR1=(p.tR0&p.xaR0)|(p.pAR1&cAR1);u32 npCh=(~p.pCh)&1u,s0_=npCh^p.mjL0,c0_=(p.chR0&((~p.chL0)&1u))|(npCh&p.mjL0);u32 c1_=(s0_&((~p.mjR0)&1u))|(((~bdb)&1u)&fc0),nfc0,nfc1;FA_B(c0_,c1_,fc1,nfc0,nfc1);
return nb16L|(nb16R<<1u)|(nb12L<<2u)|(nb12R<<3u)|(nb15L<<4u)|(nb15R<<5u)|(ncAL0<<6u)|(ncAL1<<7u)|(ncAR0<<8u)|(ncAR1<<9u)|(nfc0<<10u)|(nfc1<<11u);}
ALWAYS_INLINE u32 bool_f_carry_u1_49(fpair_ctx_t p,u32 cs,u32 c16Lb,u32 c16Rb,u32 c12Lb,u32 c12Rb,u32 ne18Lb,u32 ne18Rb,u32 bA11Lb,u32 bA11Rb,u32 axLb,u32 axRb,u32 bdb,u32 dA11Lb,u32 dA11Rb,u32 mChLb,u32 mChRb,u32 mChLRb){
u32 b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u,b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u;u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,fc0=(cs>>10u)&1u,fc1=(cs>>11u)&1u;u32 nb16L=((~c16Lb)&1u)|b16L,nb16R=((~c16Rb)&1u)|b16R,nb12L=((~c12Lb)&1u)|b12L,nb12R=((~c12Rb)&1u)|b12R;u32 m16L1=p.m16L0^ne18Lb,e15L1=p.e15L0^ne18Lb,nb15L=(m16L1&((~p.t15L)&1u))|(b15L&p.t15L);u32 m16R1=p.m16R0^ne18Rb,e15R1=p.e15R0^ne18Rb,nb15R=(m16R1&((~p.t15R)&1u))|(b15R&p.t15R);u32 ncAL0=(bA11Lb&cAL0)|(e15L1&p.qAL),tL1=p.tL0^ne18Lb,xaL1=p.xaL0^axLb,ncAL1=(tL1&xaL1)|((p.pAL1^dA11Lb)&cAL1);u32 ncAR0=(bA11Rb&cAR0)|(e15R1&p.qAR),tR1=p.tR0^ne18Rb,xaR1=p.xaR0^axRb,ncAR1=(tR1&xaR1)|((p.pAR1^dA11Rb)&cAR1);u32 chL1=p.chL0^mChLb,chR1=p.chR0^mChRb,mjL1=p.mjL0^p.dMjL,mjR1=p.mjR0^p.dMjR;u32 npCh1=(~(p.pCh^mChLRb))&1u,s0_=npCh1^mjL1,c0_=(chR1&((~chL1)&1u))|(npCh1&mjL1);u32 c1_=(s0_&((~mjR1)&1u))|(((~bdb)&1u)&fc0),nfc0,nfc1;FA_B(c0_,c1_,fc1,nfc0,nfc1);
return nb16L|(nb16R<<1u)|(nb12L<<2u)|(nb12R<<3u)|(nb15L<<4u)|(nb15R<<5u)|(ncAL0<<6u)|(ncAL1<<7u)|(ncAR0<<8u)|(ncAR1<<9u)|(nfc0<<10u)|(nfc1<<11u);}
ALWAYS_INLINE fsum_ctx_t bool_f_sum_chk_43(u32 u20,u32 cs,u32 c16Lb,u32 c16Rb,u32 c12Lb,u32 c12Rb,u32 c15Lb,u32 c15Rb,u32 ne18Lb,u32 ne18Rb,u32 bA11Lb,u32 bA11Rb,u32 axLb,u32 axRb,u32 e17Lb,u32 e17Rb,u32 a13Lb,u32 a13Rb,u32 bdb){
u32 b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u,b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u;u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,fc0=(cs>>10u)&1u;u32 u16L=u20^b16L,u16R=u20^b16R,u12L=u20^b12L,u12R=u20^b12R;u32 e16L=c16Lb^u16L,e16R=c16Rb^u16R,a12L=c12Lb^u12L,a12R=c12Rb^u12R;u32 m16L=ne18Lb&e16L,t15L=m16L^b15L,e15L=c15Lb^t15L,m16R=ne18Rb&e16R,t15R=m16R^b15R,e15R=c15Rb^t15R;u32 qAL=bA11Lb^cAL0,tL=e15L^qAL,xaL=axLb&a12L,pAL1=tL^xaL,a11L=pAL1^cAL1;u32 qAR=bA11Rb^cAR0,tR=e15R^qAR,xaR=axRb&a12R,pAR1=tR^xaR,a11R=pAR1^cAR1;u32 chL=e15L^(e17Lb&(e16L^e15L)),chR=e15R^(e17Rb&(e16R^e15R));u32 mjL=a11L^((a12L^a11L)&(a13Lb^a11L)),mjR=a11R^((a12R^a11R)&(a13Rb^a11R));u32 pCh=chR^chL,ok=(~(pCh^mjL^mjR^fc0^bdb))&1u;fsum_ctx_t o={ok,u16L,u16R,u12L,u12R,m16L,m16R,t15L,t15R,e15L,e15R,qAL,qAR,tL,tR,xaL,xaR,pAL1,pAR1,chL,chR,mjL,mjR,pCh};return o;}
ALWAYS_INLINE u32 bool_f_carry_from_sum_42(fsum_ctx_t s,u32 u20,u32 cs,u32 c16Lb,u32 c16Rb,u32 c12Lb,u32 c12Rb,u32 c15Lb,u32 c15Rb,u32 bA11Lb,u32 bA11Rb,u32 bdb){
u32 b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u,b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u;u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,fc0=(cs>>10u)&1u,fc1=(cs>>11u)&1u;u32 nb16L=(u20&b16L)|(((~c16Lb)&1u)&s.u16L),nb16R=(u20&b16R)|(((~c16Rb)&1u)&s.u16R);u32 nb12L=(u20&b12L)|(((~c12Lb)&1u)&s.u12L),nb12R=(u20&b12R)|(((~c12Rb)&1u)&s.u12R);u32 nb15L=(s.m16L&b15L)|(((~c15Lb)&1u)&s.t15L),nb15R=(s.m16R&b15R)|(((~c15Rb)&1u)&s.t15R);u32 ncAL0=(bA11Lb&cAL0)|(s.e15L&s.qAL),ncAL1=(s.tL&s.xaL)|(s.pAL1&cAL1);u32 ncAR0=(bA11Rb&cAR0)|(s.e15R&s.qAR),ncAR1=(s.tR&s.xaR)|(s.pAR1&cAR1);u32 npCh=(~s.pCh)&1u,s0_=npCh^s.mjL,c0_=(s.chR&((~s.chL)&1u))|(npCh&s.mjL);u32 c1_=(s0_&((~s.mjR)&1u))|(((~bdb)&1u)&fc0),nfc0,nfc1;FA_B(c0_,c1_,fc1,nfc0,nfc1);
return nb16L|(nb16R<<1u)|(nb12L<<2u)|(nb12R<<3u)|(nb15L<<4u)|(nb15R<<5u)|(ncAL0<<6u)|(ncAL1<<7u)|(ncAR0<<8u)|(ncAR1<<9u)|(nfc0<<10u)|(nfc1<<11u);}
ALWAYS_INLINE fdual_res_t bool_f_step_dual_130(u32 cs,u32 c16Lb,u32 c16Rb,u32 c12Lb,u32 c12Rb,u32 c15Lb,u32 c15Rb,u32 ne18Lb,u32 ne18Rb,u32 bA11Lb,u32 bA11Rb,u32 axLb,u32 axRb,u32 e17Lb,u32 e17Rb,u32 a13Lb,u32 a13Rb,u32 dA11Lb,u32 dA11Rb,u32 mChLb,u32 mChRb,u32 mChLRb){
fpair_ctx_t p=bool_f_pair_ctx_48(cs,c16Lb,c16Rb,c12Lb,c12Rb,c15Lb,c15Rb,ne18Lb,ne18Rb,bA11Lb,bA11Rb,axLb,axRb,e17Lb,e17Rb,a13Lb,a13Rb,0u,dA11Lb,dA11Rb,mChLRb);u32 fb0=(~p.ok0)&1u,fb1=(~p.ok1)&1u;u32 cs0=bool_f_carry_u0_34(p,cs,c16Lb,c16Rb,c12Lb,c12Rb,bA11Lb,bA11Rb,fb0);u32 cs1=bool_f_carry_u1_49(p,cs,c16Lb,c16Rb,c12Lb,c12Rb,ne18Lb,ne18Rb,bA11Lb,bA11Rb,axLb,axRb,fb1,dA11Lb,dA11Rb,mChLb,mChRb,mChLRb);fdual_res_t o={fb0,fb1,cs0,cs1};return o;}
static u32 g_lo_ebL27,g_lo_ebR27,g_lo_abL24,g_lo_abR24,g_lo_T16L,g_lo_T16R,g_lo_cy17,g_bd_cy17;
static u32 g_lo_mChL,g_lo_mChR,g_lo_mChLR,g_lo_dA11L,g_lo_dA11R;
static u32 g_h_mChL,g_h_mChR,g_h_mChLR,g_h_dA11L,g_h_dA11R;
static u32 g_bd9_eL_hi,g_bd9_eR_hi,g_bd9_aL_hi,g_bd9_aR_hi;
static u32 g_f0_m,g_f1_m,g_f2_m,g_f3_m,g_f4_m,g_f5_m;
static u32 g_cs5_0,g_cs5_1,g_cs5_2,g_cs5_3,g_cs5_4,g_cs5_5,g_cs5_6,g_cs5_7,g_cs5_8,g_cs5_9,g_cs5_10,g_cs5_11,g_cs5_12,g_cs5_13,g_cs5_14,g_cs5_15;
#define FST(u,cs,b,oc) bool_f_step_full((u),(cs),bit_at(g_lo_c16L,b),bit_at(g_lo_c16R,b),bit_at(g_lo_c12L,b),bit_at(g_lo_c12R,b),bit_at(g_lo_c15L,b),bit_at(g_lo_c15R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_lo_bA11L,b),bit_at(g_lo_bA11R,b),bit_at(g_lo_axL,b),bit_at(g_lo_axR,b),bit_at(g_lo_e17L,b),bit_at(g_lo_e17R,b),bit_at(g_lo_a13L,b),bit_at(g_lo_a13R,b),(oc))
#define FDUAL(cs,b) bool_f_step_dual_130((cs),bit_at(g_lo_c16L,b),bit_at(g_lo_c16R,b),bit_at(g_lo_c12L,b),bit_at(g_lo_c12R,b),bit_at(g_lo_c15L,b),bit_at(g_lo_c15R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_lo_bA11L,b),bit_at(g_lo_bA11R,b),bit_at(g_lo_axL,b),bit_at(g_lo_axR,b),bit_at(g_lo_e17L,b),bit_at(g_lo_e17R,b),bit_at(g_lo_a13L,b),bit_at(g_lo_a13R,b),bit_at(g_lo_dA11L,b),bit_at(g_lo_dA11R,b),bit_at(g_lo_mChL,b),bit_at(g_lo_mChR,b),bit_at(g_lo_mChLR,b))
#define FDM(fm,ci,b,s0,s1,o0,o1) do{fdual_res_t d=FDUAL((ci),(b));(fm)|=shl_at(d.fb0,s0)|shl_at(d.fb1,s1);(o0)=d.cs0;(o1)=d.cs1;}while(0)
LOCAL_NOINLINE void phase1_precomp_d5(void){
u32 f0=0u,f1=0u,f2=0u,f3=0u,f4=0u,f5=0u;u32 c1_0,c1_1,c2_0,c2_1,c2_2,c2_3,c3_0,c3_1,c3_2,c3_3;u32 c4_0,c4_1,c4_2,c4_3,c4_4,c4_5,c4_6,c4_7,c5_0,c5_1,c5_2,c5_3,c5_4,c5_5,c5_6,c5_7;FDM(f0,0x800u,0u,0u,1u,c1_0,c1_1);FDM(f1,c1_0,1u,0u,1u,c2_0,c2_1);FDM(f1,c1_1,1u,2u,3u,c2_2,c2_3);f2|=FST(1u,c2_0,2u,&c3_0)<<0u;f2|=FST(1u,c2_1,2u,&c3_1)<<1u;f2|=FST(0u,c2_2,2u,&c3_2)<<2u;f2|=FST(0u,c2_3,2u,&c3_3)<<3u;FDM(f3,c3_0,3u,0u,1u,c4_0,c4_1);FDM(f3,c3_1,3u,2u,3u,c4_2,c4_3);FDM(f3,c3_2,3u,4u,5u,c4_4,c4_5);FDM(f3,c3_3,3u,6u,7u,c4_6,c4_7);f4|=FST(0u,c4_0,4u,&c5_0)<<0u;f4|=FST(0u,c4_1,4u,&c5_1)<<1u;f4|=FST(0u,c4_2,4u,&c5_2)<<2u;f4|=FST(0u,c4_3,4u,&c5_3)<<3u;f4|=FST(1u,c4_4,4u,&c5_4)<<4u;f4|=FST(1u,c4_5,4u,&c5_5)<<5u;f4|=FST(1u,c4_6,4u,&c5_6)<<6u;f4|=FST(1u,c4_7,4u,&c5_7)<<7u;FDM(f5,c5_0,5u,0u,1u,g_cs5_0,g_cs5_1);FDM(f5,c5_1,5u,2u,3u,g_cs5_2,g_cs5_3);FDM(f5,c5_2,5u,4u,5u,g_cs5_4,g_cs5_5);FDM(f5,c5_3,5u,6u,7u,g_cs5_6,g_cs5_7);FDM(f5,c5_4,5u,8u,9u,g_cs5_8,g_cs5_9);FDM(f5,c5_5,5u,10u,11u,g_cs5_10,g_cs5_11);FDM(f5,c5_6,5u,12u,13u,g_cs5_12,g_cs5_13);FDM(f5,c5_7,5u,14u,15u,g_cs5_14,g_cs5_15);g_f0_m=f0;g_f1_m=f1;g_f2_m=f2;g_f3_m=f3;g_f4_m=f4;g_f5_m=f5;}
#undef FDM
#define FP_LO(b,cs) bool_f_pair_ctx_48((cs),bit_at(g_lo_c16L,b),bit_at(g_lo_c16R,b),bit_at(g_lo_c12L,b),bit_at(g_lo_c12R,b),bit_at(g_lo_c15L,b),bit_at(g_lo_c15R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_lo_bA11L,b),bit_at(g_lo_bA11R,b),bit_at(g_lo_axL,b),bit_at(g_lo_axR,b),bit_at(g_lo_e17L,b),bit_at(g_lo_e17R,b),bit_at(g_lo_a13L,b),bit_at(g_lo_a13R,b),bit_at(g_bd_lo,b),bit_at(g_lo_dA11L,b),bit_at(g_lo_dA11R,b),bit_at(g_lo_mChLR,b))
#define FC0_LO(p,cs,b) bool_f_carry_u0_34((p),(cs),bit_at(g_lo_c16L,b),bit_at(g_lo_c16R,b),bit_at(g_lo_c12L,b),bit_at(g_lo_c12R,b),bit_at(g_lo_bA11L,b),bit_at(g_lo_bA11R,b),bit_at(g_bd_lo,b))
#define FC1_LO(p,cs,b) bool_f_carry_u1_49((p),(cs),bit_at(g_lo_c16L,b),bit_at(g_lo_c16R,b),bit_at(g_lo_c12L,b),bit_at(g_lo_c12R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_lo_bA11L,b),bit_at(g_lo_bA11R,b),bit_at(g_lo_axL,b),bit_at(g_lo_axR,b),bit_at(g_bd_lo,b),bit_at(g_lo_dA11L,b),bit_at(g_lo_dA11R,b),bit_at(g_lo_mChL,b),bit_at(g_lo_mChR,b),bit_at(g_lo_mChLR,b))
#define FS_LO(u,cs,b) bool_f_sum_chk_43((u),(cs),bit_at(g_lo_c16L,b),bit_at(g_lo_c16R,b),bit_at(g_lo_c12L,b),bit_at(g_lo_c12R,b),bit_at(g_lo_c15L,b),bit_at(g_lo_c15R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_lo_bA11L,b),bit_at(g_lo_bA11R,b),bit_at(g_lo_axL,b),bit_at(g_lo_axR,b),bit_at(g_lo_e17L,b),bit_at(g_lo_e17R,b),bit_at(g_lo_a13L,b),bit_at(g_lo_a13R,b),bit_at(g_bd_lo,b))
#define FCS_LO(s,u,cs,b) bool_f_carry_from_sum_42((s),(u),(cs),bit_at(g_lo_c16L,b),bit_at(g_lo_c16R,b),bit_at(g_lo_c12L,b),bit_at(g_lo_c12R,b),bit_at(g_lo_c15L,b),bit_at(g_lo_c15R,b),bit_at(g_lo_bA11L,b),bit_at(g_lo_bA11R,b),bit_at(g_bd_lo,b))
#define FP_HI(b,cs) bool_f_pair_ctx_48((cs),bit_at(g_h_c16L,b),bit_at(g_h_c16R,b),bit_at(g_h_c12L,b),bit_at(g_h_c12R,b),bit_at(g_h_c15L,b),bit_at(g_h_c15R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_h_bA11L,b),bit_at(g_h_bA11R,b),bit_at(g_h_axL,b),bit_at(g_h_axR,b),bit_at(g_h_e17L,b),bit_at(g_h_e17R,b),bit_at(g_h_a13L,b),bit_at(g_h_a13R,b),bit_at(g_h_bd,b),bit_at(g_h_dA11L,b),bit_at(g_h_dA11R,b),bit_at(g_h_mChLR,b))
#define FC0_HI(p,cs,b) bool_f_carry_u0_34((p),(cs),bit_at(g_h_c16L,b),bit_at(g_h_c16R,b),bit_at(g_h_c12L,b),bit_at(g_h_c12R,b),bit_at(g_h_bA11L,b),bit_at(g_h_bA11R,b),bit_at(g_h_bd,b))
#define FC1_HI(p,cs,b) bool_f_carry_u1_49((p),(cs),bit_at(g_h_c16L,b),bit_at(g_h_c16R,b),bit_at(g_h_c12L,b),bit_at(g_h_c12R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_h_bA11L,b),bit_at(g_h_bA11R,b),bit_at(g_h_axL,b),bit_at(g_h_axR,b),bit_at(g_h_bd,b),bit_at(g_h_dA11L,b),bit_at(g_h_dA11R,b),bit_at(g_h_mChL,b),bit_at(g_h_mChR,b),bit_at(g_h_mChLR,b))
#define FS_HI(u,cs,b) bool_f_sum_chk_43((u),(cs),bit_at(g_h_c16L,b),bit_at(g_h_c16R,b),bit_at(g_h_c12L,b),bit_at(g_h_c12R,b),bit_at(g_h_c15L,b),bit_at(g_h_c15R,b),bit_at(g_o_ne18L,b),bit_at(g_o_ne18R,b),bit_at(g_h_bA11L,b),bit_at(g_h_bA11R,b),bit_at(g_h_axL,b),bit_at(g_h_axR,b),bit_at(g_h_e17L,b),bit_at(g_h_e17R,b),bit_at(g_h_a13L,b),bit_at(g_h_a13R,b),bit_at(g_h_bd,b))
#define FCS_HI(s,u,cs,b) bool_f_carry_from_sum_42((s),(u),(cs),bit_at(g_h_c16L,b),bit_at(g_h_c16R,b),bit_at(g_h_c12L,b),bit_at(g_h_c12R,b),bit_at(g_h_c15L,b),bit_at(g_h_c15R,b),bit_at(g_h_bA11L,b),bit_at(g_h_bA11R,b),bit_at(g_h_bd,b))
#define TICK_M01()      do{g_out_m01_lo=bool_lfsr3(g_out_m01_lo);if(bool_eq3_1(g_out_m01_lo))g_out_m01_hi=bool_inc7(g_out_m01_hi);}while(0)
#define TICK_M03()      do{g_out_m03_lo=bool_lfsr4(g_out_m03_lo);if(bool_eq4_1(g_out_m03_lo))g_out_m03_hi=bool_inc7(g_out_m03_hi);}while(0)
#define TICK_M04()      do{g_out_m04_lo=bool_lfsr3(g_out_m04_lo);if(bool_eq3_1(g_out_m04_lo))g_out_m04_hi=bool_inc9(g_out_m04_hi);}while(0)
#define TICK_M05()      do{g_out_m05_lo=bool_lfsr3(g_out_m05_lo);if(bool_eq3_1(g_out_m05_lo))g_out_m05_hi=bool_inc9(g_out_m05_hi);}while(0)
#define TICK_B6()       do{g_out_b6_lo=bool_lfsr4(g_out_b6_lo);if(bool_eq4_1(g_out_b6_lo))g_out_b6_hi=bool_inc12(g_out_b6_hi);}while(0)
#define TICK_B9()       do{g_out_b9_lo=bool_lfsr3(g_out_b9_lo);if(bool_eq3_1(g_out_b9_lo))g_out_b9_hi=bool_inc9(g_out_b9_hi);}while(0)
#define TICK_PAIR()     do{g_out_pair_lo=bool_lfsr4(g_out_pair_lo);if(bool_eq4_1(g_out_pair_lo))g_out_pair_hi=bool_inc22(g_out_pair_hi);}while(0)
#define TICK_EX1_SURV() do{g_out_ex1s_lo=bool_lfsr4(g_out_ex1s_lo);if(bool_eq4_1(g_out_ex1s_lo))g_out_ex1s_hi=bool_inc23(g_out_ex1s_hi);}while(0)
#define TICK_EX1_FAIL() do{g_out_ex1f_lo=bool_lfsr4(g_out_ex1f_lo);if(bool_eq4_1(g_out_ex1f_lo))g_out_ex1f_hi=bool_inc24(g_out_ex1f_hi);}while(0)
#define EXL(B) if(ok){u32 un=bit_at(nw,B);fsum_ctx_t s=FS_LO(un,cur,B);if(s.ok){TICK_EX1_SURV();cur=FCS_LO(s,un,cur,B);}else{TICK_EX1_FAIL();ok=0u;}}
#define EXH(B) if(ok){u32 un=bit_at(nw,B);fsum_ctx_t s=FS_HI(un,cur,B);if(s.ok){TICK_EX1_SURV();cur=FCS_HI(s,un,cur,B);}else{TICK_EX1_FAIL();ok=0u;}}
LOCAL_NOINLINE void dfs20_b30(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_HI(30u,cs);u32 ub=(w20>>30u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_HI(p,cs,30u):FC0_HI(p,cs,30u);
u32 ok=1u;
if(ok){fsum_ctx_t s=FS_HI((nw>>31u)&1u,cur,31u);if(s.ok){if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw);}}else{TICK_EX1_FAIL();ok=0u;}}
}nw=bool_xor_const(nw,0x40000000u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b24(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_HI(24u,cs);u32 ub=(w20>>24u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_HI(p,cs,24u):FC0_HI(p,cs,24u);
u32 ok=1u;EXH(25u);EXH(26u);EXH(27u);EXH(28u);EXH(29u);
if(ok)dfs20_b30(nw,cur);
}nw=bool_xor_const(nw,0x05000000u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b22(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_HI(22u,cs);u32 ub=(w20>>22u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_HI(p,cs,22u):FC0_HI(p,cs,22u);
u32 ok=1u;EXH(23u);
if(ok)dfs20_b24(nw,cur);
}nw=bool_xor_const(nw,0x00400000u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b18(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_HI(18u,cs);u32 ub=(w20>>18u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_HI(p,cs,18u):FC0_HI(p,cs,18u);
u32 ok=1u;EXH(19u);EXH(20u);EXH(21u);
if(ok)dfs20_b22(nw,cur);
}nw=bool_xor_const(nw,0x00040000u);br=bool_not1(br);}while(br);}
#define PHB(J) do{SUB1_B(bit_at(g_p1_T16sL,J),bit_at(mjL,J),bT16L,d,bT16L);T16L|=shl_at(d,J);SUB1_B(bit_at(g_p1_T16sR,J),bit_at(mjR,J),bT16R,d,bT16R);T16R|=shl_at(d,J);SUB1_B(bit_at(g_p1_c16sL,J),bit_at(neL,J),bc16L,d,bc16L);c16L|=shl_at(d,J);SUB1_B(bit_at(g_p1_c16sR,J),bit_at(neR,J),bc16R,d,bc16R);c16R|=shl_at(d,J);SUB1_B(bit_at(c16L,J),bit_at(T16L,J),bc12L,d,bc12L);c12L|=shl_at(d,J);SUB1_B(bit_at(c16R,J),bit_at(T16R,J),bc12R,d,bc12R);c12R|=shl_at(d,J);SUB1_B(bit_at(g_p1_c15sL,J),bit_at(e8L,J),bc15L,d,bc15L);c15L|=shl_at(d,J);SUB1_B(bit_at(g_p1_c15sR,J),bit_at(e8R,J),bc15R,d,bc15R);c15R|=shl_at(d,J);FA_B(bit_at(g_p1_bA11sL,J),bit_at(aaL,J),cbAL,d,cbAL);bAL|=shl_at(d,J);FA_B(bit_at(g_p1_bA11sR,J),bit_at(aaR,J),cbAR,d,cbAR);bAR|=shl_at(d,J);}while(0)
ALWAYS_INLINE void bool_patch_hi17_slice(void){
u32 EL17=(g_lo_e17L&0x1FFFFu)|(g_bd9_eL_hi<<17u),ER17=(g_lo_e17R&0x1FFFFu)|(g_bd9_eR_hi<<17u);u32 AL13=(g_lo_a13L&0x1FFFFu)|(g_bd9_aL_hi<<17u),AR13=(g_lo_a13R&0x1FFFFu)|(g_bd9_aR_hi<<17u);u32 aaL=(g_p1_AL14&AL13)&0xFFFE0000u,axL=(g_p1_AL14^AL13)&0xFFFE0000u;u32 aaR=(g_p1_AR14&AR13)&0xFFFE0000u,axR=(g_p1_AR14^AR13)&0xFFFE0000u;u32 mjL=aaL^(axL&(g_p1_AL15&0xFFFE0000u)),mjR=aaR^(axR&(g_p1_AR15&0xFFFE0000u));u32 neL=(g_p1_ne19L&EL17)&0xFFFE0000u,neR=(g_p1_ne19R&ER17)&0xFFFE0000u;u32 e8L=(g_p1_EL18&EL17)&0xFFFE0000u,e8R=(g_p1_ER18&ER17)&0xFFFE0000u;u32 cy=g_lo_cy17,bT16L=cy&1u,bT16R=(cy>>1u)&1u,bc16L=(cy>>2u)&1u,bc16R=(cy>>3u)&1u,bc12L=(cy>>4u)&1u,bc12R=(cy>>5u)&1u,bc15L=(cy>>6u)&1u,bc15R=(cy>>7u)&1u,cbAL=(cy>>8u)&1u,cbAR=(cy>>9u)&1u;u32 T16L=g_lo_T16L&0x1FFFFu,T16R=g_lo_T16R&0x1FFFFu,c16L=g_lo_c16L&0x1FFFFu,c16R=g_lo_c16R&0x1FFFFu;u32 c12L=g_lo_c12L&0x1FFFFu,c12R=g_lo_c12R&0x1FFFFu,c15L=g_lo_c15L&0x1FFFFu,c15R=g_lo_c15R&0x1FFFFu,bAL=g_lo_bA11L&0x1FFFFu,bAR=g_lo_bA11R&0x1FFFFu,d;PHB(17u);PHB(18u);PHB(19u);PHB(20u);PHB(21u);PHB(22u);PHB(23u);PHB(24u);PHB(25u);PHB(26u);PHB(27u);PHB(28u);PHB(29u);PHB(30u);
T16L|=((((g_p1_T16sL>>31u)^(mjL>>31u)^bT16L)&1u)<<31u);T16R|=((((g_p1_T16sR>>31u)^(mjR>>31u)^bT16R)&1u)<<31u);c16L|=((((g_p1_c16sL>>31u)^(neL>>31u)^bc16L)&1u)<<31u);c16R|=((((g_p1_c16sR>>31u)^(neR>>31u)^bc16R)&1u)<<31u);c12L|=((((c16L>>31u)^(T16L>>31u)^bc12L)&1u)<<31u);c12R|=((((c16R>>31u)^(T16R>>31u)^bc12R)&1u)<<31u);c15L|=((((g_p1_c15sL>>31u)^(e8L>>31u)^bc15L)&1u)<<31u);c15R|=((((g_p1_c15sR>>31u)^(e8R>>31u)^bc15R)&1u)<<31u);bAL|=((((g_p1_bA11sL>>31u)^(aaL>>31u)^cbAL)&1u)<<31u);bAR|=((((g_p1_bA11sR>>31u)^(aaR>>31u)^cbAR)&1u)<<31u);g_p1_T16L=T16L;g_p1_T16R=T16R;g_h_c16L=c16L;g_h_c16R=c16R;g_h_c12L=c12L;g_h_c12R=c12R;g_h_c15L=c15L;g_h_c15R=c15R;g_h_bA11L=bAL;g_h_bA11R=bAR;g_h_axL=(g_lo_axL&0x1FFFFu)|axL;g_h_axR=(g_lo_axR&0x1FFFFu)|axR;g_h_e17L=EL17;g_h_e17R=ER17;g_h_a13L=AL13;g_h_a13R=AR13;u32 mL=(EL17|g_o_ne18L)&0xFFFE0000u,mR=(ER17|g_o_ne18R)&0xFFFE0000u;g_h_mChL=mL;g_h_mChR=mR;g_h_mChLR=mL^mR;g_h_dA11L=(g_o_ne18L&0xFFFE0000u)^axL;g_h_dA11R=(g_o_ne18R&0xFFFE0000u)^axR;bd_res_t bh=bool_bd_17_31(g_p1_bd_o,EL17,ER17,AR13,AL13,g_bd_cy17,g_bd_lo);g_h_bd=bh.bd;}
#undef PHB
LOCAL_NOINLINE void phase1_patch_hi17_and_b18(u32 w20,u32 cs){
if(!g_hi17_valid){g_hi17_valid=1u;g_out_b17_patch=bool_inc11(g_out_b17_patch);bool_patch_hi17_slice();}
u32 un=(w20>>17u)&1u;fsum_ctx_t s=FS_HI(un,cs,17u);if(s.ok){TICK_EX1_SURV();u32 nx=FCS_HI(s,un,cs,17u);dfs20_b18(w20,nx);}else{TICK_EX1_FAIL();}}
LOCAL_NOINLINE void dfs20_b13(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_LO(13u,cs);u32 ub=(w20>>13u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_LO(p,cs,13u):FC0_LO(p,cs,13u);
u32 ok=1u;EXL(14u);EXL(15u);EXL(16u);
if(ok)phase1_patch_hi17_and_b18(nw,cur);
}nw=bool_xor_const(nw,0x10002000u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b11(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_LO(11u,cs);u32 ub=(w20>>11u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_LO(p,cs,11u):FC0_LO(p,cs,11u);
u32 ok=1u;EXL(12u);
if(ok)dfs20_b13(nw,cur);
}nw=bool_xor_const(nw,0x00000800u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b10(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_LO(10u,cs);u32 ub=(w20>>10u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_LO(p,cs,10u):FC0_LO(p,cs,10u);
dfs20_b11(nw,cur);
}nw=bool_xor_const(nw,0x80084400u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b9(u32 w20,u32 cs){
if(!g_bd9_valid){g_bd9_valid=1u;TICK_B9();u32 eL=(g_lo_e17L&0x1FFFFu)|(g_bd9_eL_hi<<17u),eR=(g_lo_e17R&0x1FFFFu)|(g_bd9_eR_hi<<17u);u32 aL=(g_lo_a13L&0x1FFFFu)|(g_bd9_aL_hi<<17u),aR=(g_lo_a13R&0x1FFFFu)|(g_bd9_aR_hi<<17u);bd_res_t br9=bool_bd_9_16(g_p1_bd_o,eL,eR,aR,aL,g_bd_cy9,g_bd_lo);g_bd_lo=br9.bd;g_bd_cy17=br9.cy;}
TICK_PAIR();fpair_ctx_t p=FP_LO(9u,cs);u32 ub=(w20>>9u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_LO(p,cs,9u):FC0_LO(p,cs,9u);
dfs20_b10(nw,cur);
}nw=bool_xor_const(nw,0x00000200u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b8(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_LO(8u,cs);u32 ub=(w20>>8u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_LO(p,cs,8u):FC0_LO(p,cs,8u);
dfs20_b9(nw,cur);
}nw=bool_xor_const(nw,0x20100100u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b7(u32 w20,u32 cs){
TICK_PAIR();fpair_ctx_t p=FP_LO(7u,cs);u32 ub=(w20>>7u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_LO(p,cs,7u):FC0_LO(p,cs,7u);
dfs20_b8(nw,cur);
}nw=bool_xor_const(nw,0x00000080u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void dfs20_b6(u32 w20,u32 cs){
TICK_B6();fpair_ctx_t p=FP_LO(6u,cs);u32 ub=(w20>>6u)&1u,br=0u,nw=w20;
do{u32 u=ub^br;if(u?p.ok1:p.ok0){u32 cur=u?FC1_LO(p,cs,6u):FC0_LO(p,cs,6u);
dfs20_b7(nw,cur);
}nw=bool_xor_const(nw,0x00811040u);br=bool_not1(br);}while(br);}
LOCAL_NOINLINE void phase1_dispatch_m05(u32 m05){
u32 fb=g_p1_f20_base,rem=m05;
while(bool_ne16_0(rem)){u32 w20=fb,cs=0u;
if(rem&0xffu){
if(rem&0xfu){
if(rem&0x3u){
if(rem&0x1u){
w20=fb;cs=g_cs5_0;rem^=0x1u;
}else{
w20=bool_xor_const(fb,0x00000020u);cs=g_cs5_1;rem^=0x2u;
}
}else{
if(rem&0x4u){
w20=bool_xor_const(fb,0x00000008u);cs=g_cs5_2;rem^=0x4u;
}else{
w20=bool_xor_const(fb,0x00000028u);cs=g_cs5_3;rem^=0x8u;
}
}
}else{
if(rem&0x30u){
if(rem&0x10u){
w20=bool_xor_const(fb,0x00000002u);cs=g_cs5_4;rem^=0x10u;
}else{
w20=bool_xor_const(fb,0x00000022u);cs=g_cs5_5;rem^=0x20u;
}
}else{
if(rem&0x40u){
w20=bool_xor_const(fb,0x0000000au);cs=g_cs5_6;rem^=0x40u;
}else{
w20=bool_xor_const(fb,0x0000002au);cs=g_cs5_7;rem^=0x80u;
}
}
}
}else{
if(rem&0xf00u){
if(rem&0x300u){
if(rem&0x100u){
w20=bool_xor_const(fb,0x00200015u);cs=g_cs5_8;rem^=0x100u;
}else{
w20=bool_xor_const(fb,0x00200035u);cs=g_cs5_9;rem^=0x200u;
}
}else{
if(rem&0x400u){
w20=bool_xor_const(fb,0x0020001du);cs=g_cs5_10;rem^=0x400u;
}else{
w20=bool_xor_const(fb,0x0020003du);cs=g_cs5_11;rem^=0x800u;
}
}
}else{
if(rem&0x3000u){
if(rem&0x1000u){
w20=bool_xor_const(fb,0x00200017u);cs=g_cs5_12;rem^=0x1000u;
}else{
w20=bool_xor_const(fb,0x00200037u);cs=g_cs5_13;rem^=0x2000u;
}
}else{
if(rem&0x4000u){
w20=bool_xor_const(fb,0x0020001fu);cs=g_cs5_14;rem^=0x4000u;
}else{
w20=bool_xor_const(fb,0x0020003fu);cs=g_cs5_15;rem^=0x8000u;
}
}
}
}
dfs20_b6(w20,cs);}}
#define WLU_HEAD(LO,MLO) u32 oeL=g_lo_e17L,oeR=g_lo_e17R,oaL=g_lo_a13L,oaR=g_lo_a13R,beL=(bit_at(g_p1_CE17L,LO)^bit_at(w_old,LO)^bit_at(oeL,LO)),beR=(bit_at(g_p1_CE17R,LO)^bit_at(w_old,LO)^bit_at(oeR,LO)),baL=(bit_at(oeL,LO)^bit_at(g_p1_T17L,LO)^bit_at(oaL,LO)),baR=(bit_at(oeR,LO)^bit_at(g_p1_T17R,LO)^bit_at(oaR,LO)),eL=oeL&(MLO),eR=oeR&(MLO),aL=oaL&(MLO),aR=oaR&(MLO),d
#define WLU_MID(LO,MLO) g_lo_e17L=eL;g_lo_e17R=eR;g_lo_ebL27=beL;g_lo_ebR27=beR;g_lo_a13L=aL;g_lo_a13R=aR;g_lo_abL24=baL;g_lo_abR24=baR;u32 oaaL=g_p1_AL14&oaL,oaxL=g_p1_AL14^oaL,oaaR=g_p1_AR14&oaR,oaxR=g_p1_AR14^oaR,aaL=g_p1_AL14&aL,axL=g_p1_AL14^aL,aaR=g_p1_AR14&aR,axR=g_p1_AR14^aR,omjL=oaaL^(oaxL&g_p1_AL15),omjR=oaaR^(oaxR&g_p1_AR15),mjL=aaL^(axL&g_p1_AL15),mjR=aaR^(axR&g_p1_AR15),oc16L=g_lo_c16L,oc16R=g_lo_c16R,oT16L=g_lo_T16L,oT16R=g_lo_T16R,bT16L=(bit_at(g_p1_T16sL,LO)^bit_at(omjL,LO)^bit_at(oT16L,LO)),bT16R=(bit_at(g_p1_T16sR,LO)^bit_at(omjR,LO)^bit_at(oT16R,LO)),bc16L=(bit_at(g_p1_c16sL,LO)^bit_at(g_p1_ne19L&oeL,LO)^bit_at(oc16L,LO)),bc16R=(bit_at(g_p1_c16sR,LO)^bit_at(g_p1_ne19R&oeR,LO)^bit_at(oc16R,LO)),bc12L=(bit_at(oc16L,LO)^bit_at(oT16L,LO)^bit_at(g_lo_c12L,LO)),bc12R=(bit_at(oc16R,LO)^bit_at(oT16R,LO)^bit_at(g_lo_c12R,LO)),bc15L=(bit_at(g_p1_c15sL,LO)^bit_at(g_p1_EL18&oeL,LO)^bit_at(g_lo_c15L,LO)),bc15R=(bit_at(g_p1_c15sR,LO)^bit_at(g_p1_ER18&oeR,LO)^bit_at(g_lo_c15R,LO)),cbAL=(bit_at(g_p1_bA11sL,LO)^bit_at(oaaL,LO)^bit_at(g_lo_bA11L,LO)),cbAR=(bit_at(g_p1_bA11sR,LO)^bit_at(oaaR,LO)^bit_at(g_lo_bA11R,LO)),T16L=oT16L&(MLO),T16R=oT16R&(MLO),c16L=oc16L&(MLO),c16R=oc16R&(MLO),c12L=g_lo_c12L&(MLO),c12R=g_lo_c12R&(MLO),c15L=g_lo_c15L&(MLO),c15R=g_lo_c15R&(MLO),bAL=g_lo_bA11L&(MLO),bAR=g_lo_bA11R&(MLO)
#define WLU_TAIL(MLO,MHI) g_lo_T16L=T16L;g_lo_T16R=T16R;g_lo_c16L=c16L;g_lo_c16R=c16R;g_lo_c12L=c12L;g_lo_c12R=c12R;g_lo_c15L=c15L;g_lo_c15R=c15R;g_lo_bA11L=bAL;g_lo_bA11R=bAR;g_lo_axL=axL;g_lo_axR=axR;g_lo_cy17=bT16L|(bT16R<<1u)|(bc16L<<2u)|(bc16R<<3u)|(bc12L<<4u)|(bc12R<<5u)|(bc15L<<6u)|(bc15R<<7u)|(cbAL<<8u)|(cbAR<<9u);u32 mL=(eL|g_o_ne18L)&(MHI),mR=(eR|g_o_ne18R)&(MHI);g_lo_mChL=(g_lo_mChL&(MLO))|mL;g_lo_mChR=(g_lo_mChR&(MLO))|mR;g_lo_mChLR=(g_lo_mChLR&(MLO))|(mL^mR);g_lo_dA11L=(g_lo_dA11L&(MLO))|((g_o_ne18L^axL)&(MHI));g_lo_dA11R=(g_lo_dA11R&(MLO))|((g_o_ne18R^axR)&(MHI))
#define WLE(J) do{SUB1_B(bit_at(g_p1_CE17L,J),bit_at(w_new,J),beL,d,beL);eL|=shl_at(d,J);SUB1_B(bit_at(g_p1_CE17R,J),bit_at(w_new,J),beR,d,beR);eR|=shl_at(d,J);}while(0)
#define WLEA(J) do{WLE(J);SUB1_B(bit_at(eL,J),bit_at(g_p1_T17L,J),baL,d,baL);aL|=shl_at(d,J);SUB1_B(bit_at(eR,J),bit_at(g_p1_T17R,J),baR,d,baR);aR|=shl_at(d,J);}while(0)
#define WLL(J) do{SUB1_B(bit_at(g_p1_T16sL,J),bit_at(mjL,J),bT16L,d,bT16L);T16L|=shl_at(d,J);SUB1_B(bit_at(g_p1_T16sR,J),bit_at(mjR,J),bT16R,d,bT16R);T16R|=shl_at(d,J);SUB1_B(bit_at(g_p1_c16sL,J),bit_at(g_p1_ne19L&eL,J),bc16L,d,bc16L);c16L|=shl_at(d,J);SUB1_B(bit_at(g_p1_c16sR,J),bit_at(g_p1_ne19R&eR,J),bc16R,d,bc16R);c16R|=shl_at(d,J);SUB1_B(bit_at(c16L,J),bit_at(T16L,J),bc12L,d,bc12L);c12L|=shl_at(d,J);SUB1_B(bit_at(c16R,J),bit_at(T16R,J),bc12R,d,bc12R);c12R|=shl_at(d,J);SUB1_B(bit_at(g_p1_c15sL,J),bit_at(g_p1_EL18&eL,J),bc15L,d,bc15L);c15L|=shl_at(d,J);SUB1_B(bit_at(g_p1_c15sR,J),bit_at(g_p1_ER18&eR,J),bc15R,d,bc15R);c15R|=shl_at(d,J);FA_B(bit_at(g_p1_bA11sL,J),bit_at(aaL,J),cbAL,d,cbAL);bAL|=shl_at(d,J);FA_B(bit_at(g_p1_bA11sR,J),bit_at(aaR,J),cbAR,d,cbAR);bAR|=shl_at(d,J);}while(0)
ALWAYS_INLINE void bool_wlow_upd_6(u32 w_new,u32 w_old){WLU_HEAD(6u,0x0000003fu);WLEA(6u);WLEA(7u);WLEA(8u);WLEA(9u);WLEA(10u);WLEA(11u);WLEA(12u);WLEA(13u);WLEA(14u);WLEA(15u);WLEA(16u);WLEA(17u);WLEA(18u);WLEA(19u);WLEA(20u);WLEA(21u);WLEA(22u);WLEA(23u);WLE(24u);WLE(25u);WLE(26u);WLU_MID(6u,0x0000003fu);WLL(6u);WLL(7u);WLL(8u);WLL(9u);WLL(10u);WLL(11u);WLL(12u);WLL(13u);WLL(14u);WLL(15u);WLL(16u);WLU_TAIL(0x0000003fu,0x0001ffc0u);}
ALWAYS_INLINE void bool_wlow_upd_8(u32 w_new,u32 w_old){WLU_HEAD(8u,0x000000ffu);WLEA(8u);WLEA(9u);WLEA(10u);WLEA(11u);WLEA(12u);WLEA(13u);WLEA(14u);WLEA(15u);WLEA(16u);WLEA(17u);WLEA(18u);WLEA(19u);WLEA(20u);WLEA(21u);WLEA(22u);WLEA(23u);WLE(24u);WLE(25u);WLE(26u);WLU_MID(8u,0x000000ffu);WLL(8u);WLL(9u);WLL(10u);WLL(11u);WLL(12u);WLL(13u);WLL(14u);WLL(15u);WLL(16u);WLU_TAIL(0x000000ffu,0x0001ff00u);}
ALWAYS_INLINE void bool_wlow_upd_9(u32 w_new,u32 w_old){WLU_HEAD(9u,0x000001ffu);WLEA(9u);WLEA(10u);WLEA(11u);WLEA(12u);WLEA(13u);WLEA(14u);WLEA(15u);WLEA(16u);WLEA(17u);WLEA(18u);WLEA(19u);WLEA(20u);WLEA(21u);WLEA(22u);WLEA(23u);WLE(24u);WLE(25u);WLE(26u);WLU_MID(9u,0x000001ffu);WLL(9u);WLL(10u);WLL(11u);WLL(12u);WLL(13u);WLL(14u);WLL(15u);WLL(16u);WLU_TAIL(0x000001ffu,0x0001fe00u);}
ALWAYS_INLINE void bool_wlow_upd_14(u32 w_new,u32 w_old){WLU_HEAD(14u,0x00003fffu);WLEA(14u);WLEA(15u);WLEA(16u);WLEA(17u);WLEA(18u);WLEA(19u);WLEA(20u);WLEA(21u);WLEA(22u);WLEA(23u);WLE(24u);WLE(25u);WLE(26u);WLU_MID(14u,0x00003fffu);WLL(14u);WLL(15u);WLL(16u);WLU_TAIL(0x00003fffu,0x0001c000u);}
#undef WLL
#undef WLEA
#undef WLE
#undef WLU_TAIL
#undef WLU_MID
#undef WLU_HEAD
LOCAL_NOINLINE void phase1_load_wlow_full(u32 w_low){
u32 eL0=g_p1_CE17L-w_low,eR0=g_p1_CE17R-w_low,aL0=eL0-g_p1_T17L,aR0=eR0-g_p1_T17R;u32 aaL=g_p1_AL14&aL0,axL=g_p1_AL14^aL0,aaR=g_p1_AR14&aR0,axR=g_p1_AR14^aR0;u32 mjL=aaL^(axL&g_p1_AL15),mjR=aaR^(axR&g_p1_AR15),T16L=g_p1_T16sL-mjL,T16R=g_p1_T16sR-mjR;u32 neL=g_p1_ne19L&eL0,neR=g_p1_ne19R&eR0,c16L=g_p1_c16sL-neL,c16R=g_p1_c16sR-neR;u32 c12L=c16L-T16L,c12R=c16R-T16R,e8L=g_p1_EL18&eL0,e8R=g_p1_ER18&eR0,c15L=g_p1_c15sL-e8L,c15R=g_p1_c15sR-e8R;u32 bAL=g_p1_bA11sL+aaL,bAR=g_p1_bA11sR+aaR;g_lo_T16L=T16L;g_lo_T16R=T16R;g_lo_c16L=c16L;g_lo_c16R=c16R;g_lo_c12L=c12L;g_lo_c12R=c12R;g_lo_c15L=c15L;g_lo_c15R=c15R;g_lo_bA11L=bAL;g_lo_bA11R=bAR;g_lo_axL=axL;g_lo_axR=axR;g_lo_e17L=eL0;g_lo_e17R=eR0;g_lo_a13L=aL0;g_lo_a13R=aR0;g_lo_ebL27=((g_p1_CE17L>>27u)^(w_low>>27u)^(eL0>>27u))&1u;g_lo_ebR27=((g_p1_CE17R>>27u)^(w_low>>27u)^(eR0>>27u))&1u;g_lo_abL24=((eL0>>24u)^(g_p1_T17L>>24u)^(aL0>>24u))&1u;g_lo_abR24=((eR0>>24u)^(g_p1_T17R>>24u)^(aR0>>24u))&1u;u32 bT16L=((g_p1_T16sL>>17u)^(mjL>>17u)^(T16L>>17u))&1u,bT16R=((g_p1_T16sR>>17u)^(mjR>>17u)^(T16R>>17u))&1u;u32 bc16L=((g_p1_c16sL>>17u)^(neL>>17u)^(c16L>>17u))&1u,bc16R=((g_p1_c16sR>>17u)^(neR>>17u)^(c16R>>17u))&1u;u32 bc12L=((c16L>>17u)^(T16L>>17u)^(c12L>>17u))&1u,bc12R=((c16R>>17u)^(T16R>>17u)^(c12R>>17u))&1u;u32 bc15L=((g_p1_c15sL>>17u)^(e8L>>17u)^(c15L>>17u))&1u,bc15R=((g_p1_c15sR>>17u)^(e8R>>17u)^(c15R>>17u))&1u;
u32 cbAL=((g_p1_bA11sL>>17u)^(aaL>>17u)^(bAL>>17u))&1u,cbAR=((g_p1_bA11sR>>17u)^(aaR>>17u)^(bAR>>17u))&1u;g_lo_cy17=bT16L|(bT16R<<1u)|(bc16L<<2u)|(bc16R<<3u)|(bc12L<<4u)|(bc12R<<5u)|(bc15L<<6u)|(bc15R<<7u)|(cbAL<<8u)|(cbAR<<9u);u32 mL=(eL0|g_o_ne18L)&0x1FFFFu,mR=(eR0|g_o_ne18R)&0x1FFFFu;g_lo_mChL=mL;g_lo_mChR=mR;g_lo_mChLR=mL^mR;g_lo_dA11L=(g_o_ne18L^axL)&0x1FFFFu;g_lo_dA11R=(g_o_ne18R^axR)&0x1FFFFu;}
LOCAL_NOINLINE void phase1_run_stage_bc(u32 w25,u32 f_hi3,u32 m01,u32 bd01,u32 cy2,u32 eL25,u32 eR25,u32 ebL27,u32 ebR27,u32 aL23,u32 aR23,u32 abL24,u32 abR24){
TICK_M01();sub_res_t saL=bool_sub_24_25_bo(eL25,g_p1_T17L,aL23,abL24),saR=bool_sub_24_25_bo(eR25,g_p1_T17R,aR23,abR24);u32 f27=0u;do{
u32 wb27=f27?(w25^g_pre_w21b_6):w25;sub_res_t seL=bool_sub_27_28_bo(g_p1_CE17L,wb27,eL25,ebL27),seR=bool_sub_27_28_bo(g_p1_CE17R,wb27,eR25,ebR27);bd_res_t b23=bool_bd_2_3(g_p1_bd_o,seL.v,seR.v,saR.v,saL.v,cy2,bd01);u32 bd2=(b23.bd>>2u)&1u,bd3=(b23.bd>>3u)&1u;u32 m02=m01&(bd2?g_f2_m:(~g_f2_m))&15u;u32 m03=bool_dup2_8(m02)&(bd3?g_f3_m:(~g_f3_m))&255u;
if(m03!=0u){
TICK_M03();u32 f29=0u;do{
u32 wb29=f29?(wb27^g_pre_w21b_7):wb27;sub_res_t e29L=bool_sub_29_29_bo(g_p1_CE17L,wb29,seL.v,seL.bo),e29R=bool_sub_29_29_bo(g_p1_CE17R,wb29,seR.v,seR.bo);sub_res_t a26L=bool_sub_26_26_bo(e29L.v,g_p1_T17L,saL.v,saL.bo),a26R=bool_sub_26_26_bo(e29R.v,g_p1_T17R,saR.v,saR.bo);bd_res_t b4=bool_bd_4(g_p1_bd_o,e29L.v,e29R.v,a26R.v,a26L.v,b23.cy,b23.bd);u32 m04=m03&(((b4.bd>>4u)&1u)?g_f4_m:(~g_f4_m))&255u;
if(m04!=0u){
TICK_M04();sub_res_t e30L=bool_sub_30_30_bo(g_p1_CE17L,wb29,e29L.v,e29L.bo),e30R=bool_sub_30_30_bo(g_p1_CE17R,wb29,e29R.v,e29R.bo);sub_res_t a27L=bool_sub_27_27_a_bo(e30L.v,g_p1_T17L,a26L.v,a26L.bo),a27R=bool_sub_27_27_a_bo(e30R.v,g_p1_T17R,a26R.v,a26R.bo);bd_res_t b5=bool_bd_5(g_p1_bd_o,e30L.v,e30R.v,a27R.v,a27L.v,b4.cy,b4.bd);u32 m05=bool_dup2_16(m04)&(((b5.bd>>5u)&1u)?g_f5_m:(~g_f5_m))&0xffffu;
if(bool_ne16_0(m05)){
TICK_M05();sub_res_t feL=bool_sub_31_31_bo(g_p1_CE17L,wb29,e30L.v,e30L.bo),feR=bool_sub_31_31_bo(g_p1_CE17R,wb29,e30R.v,e30R.bo);sub_res_t taL=bool_sub_a28_31_bo(feL.v,g_p1_T17L,a27L.v,a27L.bo),taR=bool_sub_a28_31_bo(feR.v,g_p1_T17R,a27R.v,a27R.bo);bd_res_t b68=bool_bd_6_8(g_p1_bd_o,feL.v,feR.v,taR.v,taL.v,b5.cy,b5.bd);g_o_w21_hi5=f_hi3|(f27<<3u)|(f29<<4u);g_bd_lo=b68.bd;g_bd_cy9=b68.cy;g_bd9_eL_hi=feL.v>>17u;g_bd9_eR_hi=feR.v>>17u;g_bd9_aL_hi=taL.v>>17u;g_bd9_aR_hi=taR.v>>17u;g_bd9_valid=0u;g_hi17_valid=0u;phase1_dispatch_m05(m05);}}
f29=bool_not1(f29);
}while(f29);}
f27=bool_not1(f27);
}while(f27);}
LOCAL_NOINLINE void phase1_run_w21_1024(u32 w21_ref){
for(u32 f1=0u;f1<2u;f1++){
u32 w_f1=f1?(w21_ref^g_pre_w21b_8):w21_ref;phase1_load_wlow_full(w_f1);phase1_precomp_d5();u32 w_cur=w_f1;
for(u32 f6=0u;f6<2u;f6++){
u32 w_f6=f6?(w_f1^g_pre_w21b_0):w_f1;
if(f6!=0u){bool_wlow_upd_6(w_f6,w_cur);w_cur=w_f6;}
for(u32 f8=0u;f8<2u;f8++){
u32 w_f8=f8?(w_f6^g_pre_w21b_1):w_f6;
if(f8!=0u){bool_wlow_upd_8(w_f8,w_cur);w_cur=w_f8;}
for(u32 f9=0u;f9<2u;f9++){
u32 w_f9=f9?(w_f8^g_pre_w21b_2):w_f8;
if(f9!=0u){bool_wlow_upd_9(w_f9,w_cur);w_cur=w_f9;}
for(u32 f14=0u;f14<2u;f14++){
u32 w_low=f14?(w_f9^g_pre_w21b_3):w_f9;
if(f14!=0u){bool_wlow_upd_14(w_low,w_cur);w_cur=w_low;}
g_o_w21_low=w_low;u32 eL0=g_lo_e17L,eR0=g_lo_e17R,aL0=g_lo_a13L,aR0=g_lo_a13R;u32 ebL0=g_lo_ebL27,ebR0=g_lo_ebR27,abL0=g_lo_abL24,abR0=g_lo_abR24;u32 f17=0u,w17=w_low,eL17=eL0,eR17=eR0,ebL17=ebL0,ebR17=ebR0,aL17=aL0,aR17=aR0,abL17=abL0,abR17=abR0;
do{if(f17){w17=(w_low^g_pre_w21b_9);
sub_res_t rEL=bool_sub_17_26(g_p1_CE17L,w17,eL0,w_low),rER=bool_sub_17_26(g_p1_CE17R,w17,eR0,w_low);sub_res_t rAL=bool_sub_lhs_17_23(rEL.v,g_p1_T17L,aL0,eL0),rAR=bool_sub_lhs_17_23(rER.v,g_p1_T17R,aR0,eR0);eL17=rEL.v;ebL17=rEL.bo;eR17=rER.v;ebR17=rER.bo;aL17=rAL.v;abL17=rAL.bo;aR17=rAR.v;abR17=rAR.bo;}
u32 f18=0u,w18=w17,eL18=eL17,eR18=eR17,ebL18=ebL17,ebR18=ebR17,aL18=aL17,aR18=aR17,abL18=abL17,abR18=abR17;
do{if(f18){w18=(w17^g_pre_w21b_4);
sub_res_t rEL=bool_sub_18_26(g_p1_CE17L,w18,eL17,w17),rER=bool_sub_18_26(g_p1_CE17R,w18,eR17,w17);sub_res_t rAL=bool_sub_lhs_18_23(rEL.v,g_p1_T17L,aL17,eL17),rAR=bool_sub_lhs_18_23(rER.v,g_p1_T17R,aR17,eR17);eL18=rEL.v;ebL18=rEL.bo;eR18=rER.v;ebR18=rER.bo;aL18=rAL.v;abL18=rAL.bo;aR18=rAR.v;abR18=rAR.bo;}
u32 f25=0u,w25=w18,eL25=eL18,eR25=eR18,ebL25=ebL18,ebR25=ebR18;
do{if(f25){w25=(w18^g_pre_w21b_5);
sub_res_t rEL=bool_sub_25_26(g_p1_CE17L,w25,eL18,w18),rER=bool_sub_25_26(g_p1_CE17R,w25,eR18,w18);eL25=rEL.v;ebL25=rEL.bo;eR25=rER.v;ebR25=rER.bo;}
bd_res_t b01=bool_bd_0_1(g_p1_bd_o,eL25,eR25,aR18,aL18);u32 m0=((b01.bd&1u)?g_f0_m:(~g_f0_m))&3u;u32 m01=bool_dup2_4(m0)&(((b01.bd>>1u)&1u)?g_f1_m:(~g_f1_m))&15u;
if(m01!=0u)phase1_run_stage_bc(w25,f17|(f18<<1u)|(f25<<2u),m01,b01.bd,b01.cy,eL25,eR25,ebL25,ebR25,aL18,aR18,abL18,abR18);
f25=bool_not1(f25);
}while(f25);f18=bool_not1(f18);
}while(f18);f17=bool_not1(f17);
}while(f17);}}}}}}
#undef EXL
#undef EXH
#undef TICK_M01
#undef TICK_M03
#undef TICK_M04
#undef TICK_M05
#undef TICK_B6
#undef TICK_B9
#undef TICK_PAIR
#undef TICK_EX1_SURV
#undef TICK_EX1_FAIL
#undef FP_LO
#undef FC0_LO
#undef FC1_LO
#undef FS_LO
#undef FCS_LO
#undef FP_HI
#undef FC0_HI
#undef FC1_HI
#undef FS_HI
#undef FCS_HI
#undef FDUAL
#undef FST
#undef S1B
#undef S0B
#undef SUB1_B
#undef FA_B
LOCAL_NOINLINE void phase1_run_outer(void){
if(g_p1_found!=0u||g_sub_n_eq19>=P1_CAP_EQ19||g_sub_m01_hi>=P1_SUB_M01_HI_CAP||g_sub_m03_hi>=P1_SUB_M03_HI_CAP||g_sub_m04_hi>=P1_SUB_M04_HI_CAP||g_sub_m05_hi>=P1_SUB_M05_HI_CAP||g_sub_b6_hi>=P1_SUB_B6_HI_CAP||g_sub_b9_hi>=P1_SUB_B9_HI_CAP||g_sub_b17_patch>=P1_SUB_B17_CAP||g_sub_pair_hi>=P1_SUB_PAIR_HI_CAP||g_sub_ex1s_hi>=P1_SUB_EX1S_HI_CAP||g_sub_ex1f_hi>=P1_SUB_EX1F_HI_CAP)return;
u32 A22=g_pre_a22,E22=g_pre_e22,KW22L=g_pre_kw22l,KW22R=g_pre_kw22r,K21R=g_pre_k21r,K20R=g_pre_k20r,KW19L=g_pre_kw19l,KW19R=g_pre_kw19r,DW18_10=g_pre_dw18_10;u32 A21=(g_in_u0&g_pre_u0_keep)|g_pre_u0_set;u32 db=g_in_u1&g_pre_m_a21_inv,AL20=db|g_pre_a1_21,AR20=db|g_pre_a2_21;u32 gb=g_in_u2&g_pre_u2_keep,EL21=gb|g_pre_e1_22_set,ER21=gb|g_pre_e2_22_set;u32 hb=g_in_u3&g_pre_m_e21_inv,EL20=hb|g_pre_e1_21,ER20=hb;u32 AL19=g_in_u5,AR19=AL19^B31_DK,ER19=g_in_u4|g_pre_cg25_u4,EL19=ER19+g_pre_core_de20;u32 a22s=A22-bool_S0_64(A21),T22L=a22s-MAJ(A21,AL20,AL19),T22R=a22s-MAJ(A21,AR20,AR19);u32 AL18=E22-T22L,AR18=E22-T22R;u32 T21L=A21-bool_S0_64(AL20)-MAJ(AL20,AL19,AL18),T21R=A21-bool_S0_64(AR20)-MAJ(AR20,AR19,AR18);u32 AL17=EL21-T21L,AR17=ER21-T21R;u32 T20L=AL20-bool_S0_64(AL19)-MAJ(AL19,AL18,AL17),T20R=AR20-bool_S0_64(AR19)-MAJ(AR19,AR18,AR17);u32 AL16=EL20-T20L,AR16=ER20-T20R;u32 T19L=AL19-bool_S0_64(AL18)-MAJ(AL18,AL17,AL16),T19R=AR19-bool_S0_64(AR18)-MAJ(AR18,AR17,AR16);u32 EL18=T22L-bool_S1_64(EL21)-CH(EL21,EL20,EL19)-KW22L,ER18=T22R-bool_S1_64(ER21)-CH(ER21,ER20,ER19)-KW22R;u32 AL15=EL19-T19L,AR15=ER19-T19R;u32 T18L=AL18-bool_S0_64(AL17)-MAJ(AL17,AL16,AL15),T18R=AR18-bool_S0_64(AR17)-MAJ(AR17,AR16,AR15);u32 AL14=EL18-T18L,AR14=ER18-T18R;u32 T17L=AL17-bool_S0_64(AL16)-MAJ(AL16,AL15,AL14),T17R=AR17-bool_S0_64(AR16)-MAJ(AR16,AR15,AR14);
g_p1_CE17L=T21L-bool_S1_64(EL20)-CH(EL20,EL19,EL18)-SHA256_K_21;g_p1_CE17R=T21R-bool_S1_64(ER20)-CH(ER20,ER19,ER18)-K21R;g_p1_AL15=AL15;g_p1_AR15=AR15;g_p1_AL14=AL14;g_p1_AR14=AR14;g_p1_T18L=T18L;g_p1_T18R=T18R;g_p1_T17L=T17L;g_p1_T17R=T17R;g_p1_T16sL=AL16-bool_S0_64(AL15);g_p1_T16sR=AR16-bool_S0_64(AR15);g_p1_c16sL=T20L-SHA256_K_20-bool_S1_64(EL19)-(EL19&EL18);g_p1_c16sR=T20R-K20R-bool_S1_64(ER19)-(ER19&ER18);g_p1_ne19L=~EL19;g_p1_ne19R=~ER19;g_o_ne18L=~EL18;g_o_ne18R=~ER18;g_p1_EL18=EL18;g_p1_ER18=ER18;g_p1_c15sL=T19L-KW19L-bool_S1_64(EL18);g_p1_c15sR=T19R-KW19R-bool_S1_64(ER18);g_p1_bA11sL=bool_S0_64(AL14)-AL15;g_p1_bA11sR=bool_S0_64(AR14)-AR15;g_p1_bd_o=(T18R-T18L)-DW18_10-(AR14-AL14);g_p1_f20_base=g_pre_w1_0;g_out_m01_lo=1u;g_out_m01_hi=0u;g_out_m03_lo=1u;g_out_m03_hi=0u;g_out_m04_lo=1u;g_out_m04_hi=0u;g_out_m05_lo=1u;g_out_m05_hi=0u;g_out_b6_lo=1u;g_out_b6_hi=0u;g_out_b9_lo=1u;g_out_b9_hi=0u;g_out_b17_patch=0u;g_out_pair_lo=1u;g_out_pair_hi=0u;g_out_ex1s_lo=1u;g_out_ex1s_hi=0u;g_out_ex1f_lo=1u;g_out_ex1f_hi=0u;phase1_run_w21_1024(g_pre_w21_ref);g_sub_m01_hi=g_sub_m01_hi+(u64)(g_out_m01_hi+1u);g_sub_m03_hi=g_sub_m03_hi+(u64)(g_out_m03_hi+1u);g_sub_m04_hi=g_sub_m04_hi+(u64)(g_out_m04_hi+1u);g_sub_m05_hi=g_sub_m05_hi+(u64)(g_out_m05_hi+1u);g_sub_b6_hi=g_sub_b6_hi+(u64)(g_out_b6_hi+1u);
g_sub_b9_hi=g_sub_b9_hi+(u64)(g_out_b9_hi+1u);g_sub_b17_patch=g_sub_b17_patch+(u64)g_out_b17_patch;g_sub_pair_hi=g_sub_pair_hi+(u64)(g_out_pair_hi+1u);g_sub_ex1s_hi=g_sub_ex1s_hi+(u64)(g_out_ex1s_hi+1u);g_sub_ex1f_hi=g_sub_ex1f_hi+(u64)(g_out_ex1f_hi+1u);
}
LOCAL_NOINLINE u32 phase1_run_subwindow(void){
g_sub_m01_hi=0ULL;g_sub_m03_hi=0ULL;g_sub_m04_hi=0ULL;g_sub_m05_hi=0ULL;g_sub_b6_hi=0ULL;g_sub_b9_hi=0ULL;g_sub_b17_patch=0ULL;g_sub_pair_hi=0ULL;g_sub_ex1s_hi=0ULL;g_sub_ex1f_hi=0ULL;g_sub_n_eq19=0ULL;g_sub_n_eq18=0u;
for(u32 ohi=0u;ohi<P1_SUB_HI&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_m01_hi<P1_SUB_M01_HI_CAP&&g_sub_m03_hi<P1_SUB_M03_HI_CAP&&g_sub_m04_hi<P1_SUB_M04_HI_CAP&&g_sub_m05_hi<P1_SUB_M05_HI_CAP&&g_sub_b6_hi<P1_SUB_B6_HI_CAP&&g_sub_b9_hi<P1_SUB_B9_HI_CAP&&g_sub_b17_patch<P1_SUB_B17_CAP&&g_sub_pair_hi<P1_SUB_PAIR_HI_CAP&&g_sub_ex1s_hi<P1_SUB_EX1S_HI_CAP&&g_sub_ex1f_hi<P1_SUB_EX1F_HI_CAP;ohi++){
for(u32 olo=0u;olo<P1_SUB_LO&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_m01_hi<P1_SUB_M01_HI_CAP&&g_sub_m03_hi<P1_SUB_M03_HI_CAP&&g_sub_m04_hi<P1_SUB_M04_HI_CAP&&g_sub_m05_hi<P1_SUB_M05_HI_CAP&&g_sub_b6_hi<P1_SUB_B6_HI_CAP&&g_sub_b9_hi<P1_SUB_B9_HI_CAP&&g_sub_b17_patch<P1_SUB_B17_CAP&&g_sub_pair_hi<P1_SUB_PAIR_HI_CAP&&g_sub_ex1s_hi<P1_SUB_EX1S_HI_CAP&&g_sub_ex1f_hi<P1_SUB_EX1F_HI_CAP;olo++){
bool_turboshake128_s9(1u);bool_unpack_r46_outer_0();phase1_run_outer();bool_unpack_r46_outer_1();phase1_run_outer();bool_unpack_r46_outer_2();phase1_run_outer();bool_unpack_r46_outer_3();phase1_run_outer();bool_unpack_r46_outer_4();phase1_run_outer();bool_unpack_r46_outer_5();phase1_run_outer();bool_unpack_r46_outer_6();phase1_run_outer();bool_unpack_r46_outer_7();phase1_run_outer();bool_unpack_r46_outer_8();phase1_run_outer();
if(g_p1_found!=0u)return 1u;}}
return 0u;
}
LOCAL_NOINLINE u32 phase1_run_window(void){
g_win_n_eq17=0ULL;g_win_n_eq16=0ULL;g_win_n_eq14=0ULL;g_win_n_eq13=0ULL;
for(u32 sa=0u;sa<P1_WIN_SUB_HI;sa++){for(u32 sb=0u;sb<P1_WIN_SUB_LO;sb++){if(phase1_run_subwindow())return 1u;}}
return 0u;
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){if(phase1_run_window())return 1u;lo=lo+1ULL;if(lo==0ULL)hi=hi+1ULL;}
return (g_ncores>0u)?1u:0u;
}
typedef struct{u64 e_l3,e_l4,e_l5,ce28;u32 e_mid0,e_hi_lo6,e_hi_top4,mode;}r46v7_p2k6_t;
typedef struct{u32 R,ws,par0;}r46_r16_lo9_t;
#define B_HA(A,B,S,C) do{u32 _a=(A),_b=(B);(S)=_a^_b;(C)=_a&_b;}while(0)
#define B_FA(A,B,C,S,CO) do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
ALWAYS_INLINE u32 bool_add6(u32 a,u32 b){
u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5;B_HA(a&1u,b&1u,s0,c0);B_FA((a>>1u)&1u,(b>>1u)&1u,c0,s1,c1);B_FA((a>>2u)&1u,(b>>2u)&1u,c1,s2,c2);B_FA((a>>3u)&1u,(b>>3u)&1u,c2,s3,c3);B_FA((a>>4u)&1u,(b>>4u)&1u,c3,s4,c4);B_FA((a>>5u)&1u,(b>>5u)&1u,c4,s5,c5);
return s0|(s1<<1u)|(s2<<2u)|(s3<<3u)|(s4<<4u)|(s5<<5u)|(c5<<6u);
}
ALWAYS_INLINE u32 bool_add4_c(u32 a,u32 c){
u32 s0,c0,s1,c1,s2,c2,s3;B_HA(a&1u,c,s0,c0);B_HA((a>>1u)&1u,c0,s1,c1);B_HA((a>>2u)&1u,c1,s2,c2);s3=((a>>3u)&1u)^c2;
return s0|(s1<<1u)|(s2<<2u)|(s3<<3u);
}
ALWAYS_INLINE u32 bool_ctz64_const(u64 x){
u32 lo=(u32)x,hi=(u32)(x>>32u);u32 b5=(~bool_ne32_0(lo))&1u;u32 m5=b5?~0u:0u;u32 v1=(m5&(hi^lo))^lo;u32 t16=v1&0xffffu;t16|=t16>>8u;t16|=t16>>4u;t16|=t16>>2u;u32 b4=(~(t16|(t16>>1u)))&1u;u32 m4=b4?0xffffu:0u;u32 v2=(m4&((v1>>16u)^(v1&0xffffu)))^(v1&0xffffu);u32 t8=v2&0xffu;t8|=t8>>4u;t8|=t8>>2u;u32 b3=(~(t8|(t8>>1u)))&1u;u32 m3=b3?0xffu:0u;u32 v3=(m3&((v2>>8u)^(v2&0xffu)))^(v2&0xffu);u32 t4=v3&0xfu;t4|=t4>>2u;u32 b2=(~(t4|(t4>>1u)))&1u;u32 m2=b2?0xfu:0u;u32 v4=(m2&((v3>>4u)^(v3&0xfu)))^(v3&0xfu);u32 b1=(~(v4|(v4>>1u)))&1u;u32 m1=b1?3u:0u;u32 v5=(m1&((v4>>2u)^(v4&3u)))^(v4&3u);u32 b0=(~v5)&1u;return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u);
}
ALWAYS_INLINE u64 bool_clr_bit64(u64 x,u32 idx){
u32 b0=idx&1u,b1=(idx>>1u)&1u,b2=(idx>>2u)&1u,b3=(idx>>3u)&1u,b4=(idx>>4u)&1u,b5=(idx>>5u)&1u;u32 a0=(~b1)&(~b0)&1u,a1=(~b1)&b0,a2=b1&(~b0)&1u,a3=b1&b0;u32 lo8=((~b2)&a0)|(((~b2)&a1)<<1u)|(((~b2)&a2)<<2u)|(((~b2)&a3)<<3u)|((b2&a0)<<4u)|((b2&a1)<<5u)|((b2&a2)<<6u)|((b2&a3)<<7u);u32 c0=(~b4)&(~b3)&1u,c1=(~b4)&b3,c2=b4&(~b3)&1u,c3=b4&b3;u32 h0=(~b5)&c0,h1=(~b5)&c1,h2=(~b5)&c2,h3=(~b5)&c3,h4=b5&c0,h5=b5&c1,h6=b5&c2,h7=b5&c3;u64 m=(h0?(u64)lo8:0ULL)|(h1?((u64)lo8<<8u):0ULL)|(h2?((u64)lo8<<16u):0ULL)|(h3?((u64)lo8<<24u):0ULL)
|(h4?((u64)lo8<<32u):0ULL)|(h5?((u64)lo8<<40u):0ULL)|(h6?((u64)lo8<<48u):0ULL)|(h7?((u64)lo8<<56u):0ULL);
return x&(~m);
}
ALWAYS_INLINE r46v7_p2k6_t prep_p2_k6_cv1(u32 e_mid0,u32 e_hi_seg,u32 mode){
const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL;const u64 L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;u32 el=e_hi_seg&63u,et=(e_hi_seg>>6u)&15u;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 c1=L0&W64(el>>0u);u64 bp_t1=L1^W64(el>>1u),c2=(L1&W64(el>>1u))|(bp_t1&c1);u64 bp_t2=L2^W64(el>>2u),c3=(L2&W64(el>>2u))|(bp_t2&c2);u64 bp_t3=L3^W64(el>>3u),e3=bp_t3^c3,c4=(L3&W64(el>>3u))|(bp_t3&c3);u64 bp_t4=L4^W64(el>>4u),e4=bp_t4^c4,c5=(L4&W64(el>>4u))|(bp_t4&c4);u64 bp_t5=L5^W64(el>>5u),e5=bp_t5^c5,c6=(L5&W64(el>>5u))|(bp_t5&c5);
#undef W64
r46v7_p2k6_t P;P.e_l3=e3;P.e_l4=e4;P.e_l5=e5;P.ce28=c6;P.e_mid0=e_mid0;P.e_hi_lo6=el;P.e_hi_top4=et;P.mode=mode;return P;
}
ALWAYS_INLINE u64 bool_r46_k6_lo9_step(r46v7_p2k6_t P,u32 p0_u,u32 p1_c,u32 K_sc,u32 eu){
const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL;const u64 L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;u32 de=P.e_mid0;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 e28=P.ce28^W64(eu>>0u),c29=P.ce28&W64(eu>>0u);u64 e29=c29^W64(eu>>1u),c30=c29&W64(eu>>1u);u64 e30=c30^W64(eu>>2u),c31=c30&W64(eu>>2u);u64 e31=c31^W64(eu>>3u);u64 S0_0=L0^W64(p0_u>>0u),S1_0=P.e_l3^W64(p1_c>>0u),x0=S0_0^S1_0;u64 eq64=~(x0^W64(K_sc>>0u)),c1=S0_0|W64(K_sc>>0u);u64 S0_1=L1^W64(p0_u>>1u),S1_1=P.e_l4^W64(p1_c>>1u),x1=S0_1^S1_1;u64 cA2=(S0_1&S1_1)|(x1&W64(K_sc>>1u)),s1v=x1^W64(K_sc>>1u),cB2=s1v;eq64=eq64&(~(s1v^c1));u64 S0_2=L2^W64(p0_u>>2u),S1_2=P.e_l5^W64(p1_c>>2u),x2=S0_2^S1_2;u64 cA3=(S0_2&S1_2)|(x2&W64(K_sc>>2u)),s2v=x2^W64(K_sc>>2u),k6_t2=s2v^cA2;eq64=eq64&(~(k6_t2^cB2));u64 cB3=s2v|cB2;u64 S1_3=e28^W64(p1_c>>3u),s3v=cA3^cB3,cB4=s3v|cB3,x3=s3v^W64(K_sc>>3u),S0_3=x3^S1_3;u64 cA4=(S0_3&S1_3)|(x3&W64(K_sc>>3u)),m0=(S0_3^L3)^W64(p0_u>>3u);u64 em0=m0^W64(de>>0u),ce1=m0&W64(de>>0u);
u64 S1_4=e29^W64(p1_c>>4u),s4v=cA4^cB4,cB5=s4v|cB4,x4=s4v^W64(K_sc>>4u),S0_4=x4^S1_4;u64 cA5=(S0_4&S1_4)|(x4&W64(K_sc>>4u)),m1=(S0_4^L4)^W64(p0_u>>4u);u64 te1=m1^ce1,em1=te1^W64(de>>1u),ce2=(m1&ce1)|(te1&W64(de>>1u));u64 S1_5=(e30^em0)^W64(p1_c>>5u),s5v=cA5^cB5,cB6=s5v|cB5,x5=s5v^W64(K_sc>>5u),S0_5=x5^S1_5;u64 cA6=(S0_5&S1_5)|(x5&W64(K_sc>>5u)),m2=(S0_5^L5)^W64(p0_u>>5u);u64 te2=m2^ce2,em2=te2^W64(de>>2u),ce3=(m2&ce2)|(te2&W64(de>>2u));u64 S1_6=(e31^em1)^W64(p1_c>>6u),s6v=cA6^cB6,cB7=s6v|cB6,x6=s6v^W64(K_sc>>6u),S0_6=x6^S1_6;u64 cA7=(S0_6&S1_6)|(x6&W64(K_sc>>6u)),m3=S0_6^W64(p0_u>>6u);u64 em3=(m3^ce3)^W64(de>>3u);u64 S1_7=em2^W64(p1_c>>7u),s7v=cA7^cB7,cB8=s7v|cB7,x7=s7v^W64(K_sc>>7u),S0_7=x7^S1_7;u64 cA8=(S0_7&S1_7)|(x7&W64(K_sc>>7u)),m4=S0_7^W64(p0_u>>7u);u64 m5=((em3^cA8)^cB8)^W64((p1_c>>8u)^(K_sc>>8u)^(p0_u>>8u));u64 rng_ok=(P.mode!=0u)?((m5|m4)|m3):(~((m5&m4)&m3));
#undef W64
return eq64&rng_ok;
}
ALWAYS_INLINE u32 bool_r46_lo9_rec_m6(u32 l,u32 el,u32 eu_l,u32 de,u32 p0_u,u32 p1_c,u32 K_sc){
u32 S0_1=((l>>1u)^(p0_u>>1u))&1u,S1_1=((el>>4u)^(p1_c>>1u))&1u,cB2=S0_1^S1_1^((K_sc>>1u)&1u);u32 S0_2=((l>>2u)^(p0_u>>2u))&1u,S1_2=((el>>5u)^(p1_c>>2u))&1u,x2=S0_2^S1_2,k2=(K_sc>>2u)&1u;u32 cA3=(S0_2&S1_2)|(x2&k2),s2v=x2^k2,cB3=s2v|cB2;u32 S1_3=(eu_l^(p1_c>>3u))&1u,s3v=cA3^cB3,cB4=s3v|cB3,k3=(K_sc>>3u)&1u,x3=s3v^k3,S0_3=x3^S1_3;u32 cA4=(S0_3&S1_3)|(x3&k3),m0=S0_3^((l>>3u)&1u)^((p0_u>>3u)&1u);u32 em0=m0^(de&1u),ce1=m0&(de&1u);u32 S1_4=((eu_l>>1u)^(p1_c>>4u))&1u,s4v=cA4^cB4,cB5=s4v|cB4,k4=(K_sc>>4u)&1u,x4=s4v^k4,S0_4=x4^S1_4;u32 cA5=(S0_4&S1_4)|(x4&k4),m1=S0_4^((l>>4u)&1u)^((p0_u>>4u)&1u);u32 d1=(de>>1u)&1u,te1=m1^ce1,em1=te1^d1,ce2=(m1&ce1)|(te1&d1);u32 S1_5=((eu_l>>2u)^em0^(p1_c>>5u))&1u,s5v=cA5^cB5,cB6=s5v|cB5,k5=(K_sc>>5u)&1u,x5=s5v^k5,S0_5=x5^S1_5;u32 cA6=(S0_5&S1_5)|(x5&k5),m2=S0_5^((l>>5u)&1u)^((p0_u>>5u)&1u);u32 d2=(de>>2u)&1u,te2=m2^ce2,em2=te2^d2,ce3=(m2&ce2)|(te2&d2);u32 S1_6=((eu_l>>3u)^em1^(p1_c>>6u))&1u,s6v=cA6^cB6,cB7=s6v|cB6,k6=(K_sc>>6u)&1u,x6=s6v^k6,S0_6=x6^S1_6;u32 cA7=(S0_6&S1_6)|(x6&k6),m3=S0_6^((p0_u>>6u)&1u);u32 d3=(de>>3u)&1u,te3=m3^ce3,em3=te3^d3,ce4=(m3&ce3)|(te3&d3);u32 S1_7=(em2^(p1_c>>7u))&1u,s7v=cA7^cB7,cB8=s7v|cB7,k7=(K_sc>>7u)&1u,x7=s7v^k7,S0_7=x7^S1_7;u32 cA8=(S0_7&S1_7)|(x7&k7),m4=S0_7^((p0_u>>7u)&1u);u32 d4=(de>>4u)&1u,te4=m4^ce4,em4=te4^d4,ce5=(m4&ce4)|(te4&d4);u32 m5=em3^cA8^cB8^(((p1_c^K_sc^p0_u)>>8u)&1u);u32 em5=m5^ce5^((de>>5u)&1u);
return m0|(m1<<1u)|(m2<<2u)|(m3<<3u)|(m4<<4u)|(m5<<5u)|(em0<<6u)|(em1<<7u)|(em2<<8u)|(em3<<9u)|(em4<<10u)|(em5<<11u);
}
ALWAYS_INLINE r46_r16_lo9_t bool_r46_r16_lo9_hdr(u32 a0,u32 e0,u32 w_hi,u32 K_sc_32,u32 AB,u32 AxB,u32 Fv,u32 ExF){
u32 sa=bool_S0_64(a0),se=bool_S1_64(e0);u32 mj=(AB^(AxB&a0))&0xffff0000u,ch=(Fv^(ExF&e0))&0xffff0000u,nw=(~w_hi)&0xffff0000u;u32 r0,rc0;B_FA(((K_sc_32)&1u),((sa)&1u),((se)&1u),r0,rc0);u32 rs1,rc1;B_FA(((K_sc_32>>1u)&1u),((sa>>1u)&1u),((se>>1u)&1u),rs1,rc1);u32 r1,rc2;B_HA(rc0,rs1,r1,rc2);u32 rs3,rc3;B_FA(((K_sc_32>>2u)&1u),((sa>>2u)&1u),((se>>2u)&1u),rs3,rc3);u32 r2,rc4;B_FA(rc1,rc2,rs3,r2,rc4);u32 rs5,rc5;B_FA(((K_sc_32>>3u)&1u),((sa>>3u)&1u),((se>>3u)&1u),rs5,rc5);u32 r3,rc6;B_FA(rc3,rc4,rs5,r3,rc6);u32 rs7,rc7;B_FA(((K_sc_32>>4u)&1u),((sa>>4u)&1u),((se>>4u)&1u),rs7,rc7);u32 r4,rc8;B_FA(rc5,rc6,rs7,r4,rc8);u32 rs9,rc9;B_FA(((K_sc_32>>5u)&1u),((sa>>5u)&1u),((se>>5u)&1u),rs9,rc9);u32 r5,rc10;B_FA(rc7,rc8,rs9,r5,rc10);u32 rs11,rc11;B_FA(((K_sc_32>>6u)&1u),((sa>>6u)&1u),((se>>6u)&1u),rs11,rc11);
u32 r6,rc12;B_FA(rc9,rc10,rs11,r6,rc12);u32 rs13,rc13;B_FA(((K_sc_32>>7u)&1u),((sa>>7u)&1u),((se>>7u)&1u),rs13,rc13);u32 r7,rc14;B_FA(rc11,rc12,rs13,r7,rc14);u32 rs15,rc15;B_FA(((K_sc_32>>8u)&1u),((sa>>8u)&1u),((se>>8u)&1u),rs15,rc15);u32 r8,rc16;B_FA(rc13,rc14,rs15,r8,rc16);u32 rs17,rc17;B_FA(((K_sc_32>>9u)&1u),((sa>>9u)&1u),((se>>9u)&1u),rs17,rc17);u32 r9,rc18;B_FA(rc15,rc16,rs17,r9,rc18);u32 rs19,rc19;B_FA(((K_sc_32>>10u)&1u),((sa>>10u)&1u),((se>>10u)&1u),rs19,rc19);u32 r10,rc20;B_FA(rc17,rc18,rs19,r10,rc20);u32 rs21,rc21;B_FA(((K_sc_32>>11u)&1u),((sa>>11u)&1u),((se>>11u)&1u),rs21,rc21);u32 r11,rc22;B_FA(rc19,rc20,rs21,r11,rc22);u32 rs23,rc23;B_FA(((K_sc_32>>12u)&1u),((sa>>12u)&1u),((se>>12u)&1u),rs23,rc23);
u32 r12,rc24;B_FA(rc21,rc22,rs23,r12,rc24);u32 rs25,rc25;B_FA(((K_sc_32>>13u)&1u),((sa>>13u)&1u),((se>>13u)&1u),rs25,rc25);u32 r13,rc26;B_FA(rc23,rc24,rs25,r13,rc26);u32 rs27,rc27;B_FA(((K_sc_32>>14u)&1u),((sa>>14u)&1u),((se>>14u)&1u),rs27,rc27);u32 r14,rc28;B_FA(rc25,rc26,rs27,r14,rc28);u32 rs29,rc29;B_FA(((K_sc_32>>15u)&1u),((sa>>15u)&1u),((se>>15u)&1u),rs29,rc29);u32 r15,rc30;B_FA(rc27,rc28,rs29,r15,rc30);u32 rs31,rc31;B_FA(((K_sc_32>>16u)&1u),((sa>>16u)&1u),((se>>16u)&1u),rs31,rc31);u32 rs32,rc32;B_FA(((mj>>16u)&1u),((ch>>16u)&1u),((nw>>16u)&1u),rs32,rc32);u32 rs33,rc33;B_FA(1u,rc29,rc30,rs33,rc33);u32 r16,rc34;B_FA(rs31,rs32,rs33,r16,rc34);u32 rs35,rc35;B_FA(((K_sc_32>>17u)&1u),((sa>>17u)&1u),((se>>17u)&1u),rs35,rc35);
u32 rs36,rc36;B_FA(((mj>>17u)&1u),((ch>>17u)&1u),((nw>>17u)&1u),rs36,rc36);u32 rs37,rc37;B_FA(rc31,rc32,rc33,rs37,rc37);u32 rs38,rc38;B_FA(rc34,rs35,rs36,rs38,rc38);u32 r17,rc39;B_HA(rs37,rs38,r17,rc39);u32 rs40,rc40;B_FA(((K_sc_32>>18u)&1u),((sa>>18u)&1u),((se>>18u)&1u),rs40,rc40);u32 rs41,rc41;B_FA(((mj>>18u)&1u),((ch>>18u)&1u),((nw>>18u)&1u),rs41,rc41);u32 rs42,rc42;B_FA(rc35,rc36,rc37,rs42,rc42);u32 rs43,rc43;B_FA(rc38,rc39,rs40,rs43,rc43);u32 r18,rc44;B_FA(rs41,rs42,rs43,r18,rc44);u32 rs45,rc45;B_FA(((K_sc_32>>19u)&1u),((sa>>19u)&1u),((se>>19u)&1u),rs45,rc45);u32 rs46,rc46;B_FA(((mj>>19u)&1u),((ch>>19u)&1u),((nw>>19u)&1u),rs46,rc46);u32 rs47,rc47;B_FA(rc40,rc41,rc42,rs47,rc47);u32 rs48,rc48;B_FA(rc43,rc44,rs45,rs48,rc48);u32 r19,rc49;B_FA(rs46,rs47,rs48,r19,rc49);u32 rs50,rc50;B_FA(((K_sc_32>>20u)&1u),((sa>>20u)&1u),((se>>20u)&1u),rs50,rc50);u32 rs51,rc51;B_FA(((mj>>20u)&1u),((ch>>20u)&1u),((nw>>20u)&1u),rs51,rc51);u32 rs52,rc52;B_FA(rc45,rc46,rc47,rs52,rc52);u32 rs53,rc53;B_FA(rc48,rc49,rs50,rs53,rc53);u32 r20,rc54;B_FA(rs51,rs52,rs53,r20,rc54);u32 rs55,rc55;B_FA(((K_sc_32>>21u)&1u),((sa>>21u)&1u),((se>>21u)&1u),rs55,rc55);u32 rs56,rc56;B_FA(((mj>>21u)&1u),((ch>>21u)&1u),((nw>>21u)&1u),rs56,rc56);u32 rs57,rc57;B_FA(rc50,rc51,rc52,rs57,rc57);u32 rs58,rc58;B_FA(rc53,rc54,rs55,rs58,rc58);u32 r21,rc59;B_FA(rs56,rs57,rs58,r21,rc59);
u32 rs60,rc60;B_FA(((K_sc_32>>22u)&1u),((sa>>22u)&1u),((se>>22u)&1u),rs60,rc60);u32 rs61,rc61;B_FA(((mj>>22u)&1u),((ch>>22u)&1u),((nw>>22u)&1u),rs61,rc61);u32 rs62,rc62;B_FA(rc55,rc56,rc57,rs62,rc62);u32 rs63,rc63;B_FA(rc58,rc59,rs60,rs63,rc63);u32 r22,rc64;B_FA(rs61,rs62,rs63,r22,rc64);u32 rs65,rc65;B_FA(((K_sc_32>>23u)&1u),((sa>>23u)&1u),((se>>23u)&1u),rs65,rc65);u32 rs66,rc66;B_FA(((mj>>23u)&1u),((ch>>23u)&1u),((nw>>23u)&1u),rs66,rc66);u32 rs67,rc67;B_FA(rc60,rc61,rc62,rs67,rc67);u32 rs68,rc68;B_FA(rc63,rc64,rs65,rs68,rc68);u32 r23,rc69;B_FA(rs66,rs67,rs68,r23,rc69);u32 rs70,rc70;B_FA(((K_sc_32>>24u)&1u),((sa>>24u)&1u),((se>>24u)&1u),rs70,rc70);u32 rs71,rc71;B_FA(((mj>>24u)&1u),((ch>>24u)&1u),((nw>>24u)&1u),rs71,rc71);u32 rs72,rc72;B_FA(rc65,rc66,rc67,rs72,rc72);u32 rs73,rc73;B_FA(rc68,rc69,rs70,rs73,rc73);u32 r24,rc74;B_FA(rs71,rs72,rs73,r24,rc74);u32 rs75,rc75;B_FA(((K_sc_32>>25u)&1u),((sa>>25u)&1u),((se>>25u)&1u),rs75,rc75);u32 rs76,rc76;B_FA(((mj>>25u)&1u),((ch>>25u)&1u),((nw>>25u)&1u),rs76,rc76);u32 rs77,rc77;B_FA(rc70,rc71,rc72,rs77,rc77);u32 rs78,rc78;B_FA(rc73,rc74,rs75,rs78,rc78);u32 r25,rc79;B_FA(rs76,rs77,rs78,r25,rc79);u32 rs80,rc80;B_FA(((K_sc_32>>26u)&1u),((sa>>26u)&1u),((se>>26u)&1u),rs80,rc80);u32 rs81,rc81;B_FA(((mj>>26u)&1u),((ch>>26u)&1u),((nw>>26u)&1u),rs81,rc81);u32 rs82,rc82;B_FA(rc75,rc76,rc77,rs82,rc82);u32 rs83,rc83;B_FA(rc78,rc79,rs80,rs83,rc83);
u32 r26,rc84;B_FA(rs81,rs82,rs83,r26,rc84);u32 rs85,rc85;B_FA(((K_sc_32>>27u)&1u),((sa>>27u)&1u),((se>>27u)&1u),rs85,rc85);u32 rs86,rc86;B_FA(((mj>>27u)&1u),((ch>>27u)&1u),((nw>>27u)&1u),rs86,rc86);u32 rs87,rc87;B_FA(rc80,rc81,rc82,rs87,rc87);u32 rs88,rc88;B_FA(rc83,rc84,rs85,rs88,rc88);u32 r27,rc89;B_FA(rs86,rs87,rs88,r27,rc89);u32 rs90,rc90;B_FA(((K_sc_32>>28u)&1u),((sa>>28u)&1u),((se>>28u)&1u),rs90,rc90);u32 rs91,rc91;B_FA(((mj>>28u)&1u),((ch>>28u)&1u),((nw>>28u)&1u),rs91,rc91);u32 rs92,rc92;B_FA(rc85,rc86,rc87,rs92,rc92);u32 rs93,rc93;B_FA(rc88,rc89,rs90,rs93,rc93);u32 r28,rc94;B_FA(rs91,rs92,rs93,r28,rc94);u32 rs95,rc95;B_FA(((K_sc_32>>29u)&1u),((sa>>29u)&1u),((se>>29u)&1u),rs95,rc95);
u32 rs96,rc96;B_FA(((mj>>29u)&1u),((ch>>29u)&1u),((nw>>29u)&1u),rs96,rc96);u32 rs97,rc97;B_FA(rc90,rc91,rc92,rs97,rc97);u32 rs98,rc98;B_FA(rc93,rc94,rs95,rs98,rc98);u32 r29,rc99;B_FA(rs96,rs97,rs98,r29,rc99);u32 rs100,rc100;B_FA(((K_sc_32>>30u)&1u),((sa>>30u)&1u),((se>>30u)&1u),rs100,rc100);u32 rs101,rc101;B_FA(((mj>>30u)&1u),((ch>>30u)&1u),((nw>>30u)&1u),rs101,rc101);u32 rs102,rc102;B_FA(rc95,rc96,rc97,rs102,rc102);u32 rs103,rc103;B_FA(rc98,rc99,rs100,rs103,rc103);u32 r30,rc104;B_FA(rs101,rs102,rs103,r30,rc104);u32 r31=((K_sc_32>>31u)&1u)^((sa>>31u)&1u)^((se>>31u)&1u)^((mj>>31u)&1u)^((ch>>31u)&1u)^((nw>>31u)&1u)^rc100^rc101^rc102^rc103^rc104;u32 par0=r9^r10^r11^r13^r18^r21^r23^r27^r29^r31;u32 sm0=r11^r21,sm1=r16^r25,sm2=r9^sm1,sm3=r12^r23,sm4=r13^r20,sm5=r17^r28,sm6=r14^r18,sm7=r15^r30;u32 sm8=r19^sm0,sm9=r22^r24,sm10=r26^sm3,sm11=r10^r29,sm12=r27^sm2,sm13=sm4^sm7,sm14=r10^sm5,sm15=r11^sm6;u32 sm16=r27^sm10,sm17=r30^sm8,sm18=sm0^sm5,sm19=sm9^sm10;u32 ws0=r22^r23^sm2^sm4^sm14^sm17;u32 ws1=r21^sm12^sm13^sm19;u32 ws2=r26^r29^sm2^sm5^sm9^sm15;u32 ws3=r19^r21^r22^sm3^sm6^sm11;u32 ws4=r11^r19^r23^sm9^sm13;u32 ws5=r12^r24^sm4^sm11^sm12^sm15;u32 ws6=r12^r13^r14^r25^r26^sm7^sm8^sm14;u32 ws7=sm6^sm13^sm16^sm18;u32 ws8=sm1^sm16^sm17;u32 ws9=r18^r20^sm11^sm18^sm19;u32 ws10=r29^sm8^sm12;
r46_r16_lo9_t o;o.R=r0|(r1<<1u)|(r2<<2u)|(r3<<3u)|(r4<<4u)|(r5<<5u)|(r6<<6u)|(r7<<7u)|(r8<<8u)|(r9<<9u)|(r10<<10u)|(r11<<11u)|(r12<<12u)|(r13<<13u)|(r14<<14u)|(r15<<15u)|(r16<<16u)|(r17<<17u)|(r18<<18u)|(r19<<19u)|(r20<<20u)|(r21<<21u)|(r22<<22u)|(r23<<23u)|(r24<<24u)|(r25<<25u)|(r26<<26u)|(r27<<27u)|(r28<<28u)|(r29<<29u)|(r30<<30u)|(r31<<31u);o.ws=ws0|(ws1<<1u)|(ws2<<2u)|(ws3<<3u)|(ws4<<4u)|(ws5<<5u)|(ws6<<6u)|(ws7<<7u)|(ws8<<8u)|(ws9<<9u)|(ws10<<10u);o.par0=par0;return o;
}
#define B(X) ((X)&1u)
ALWAYS_INLINE u32 bool_r46_s1_lo9_pb0(u32 R,u32 ws){
u32 r9=B(R>>9u),rA=B(R>>10u),rB=B(R>>11u),rC=B(R>>12u),rD=B(R>>13u),rE=B(R>>14u),rF=B(R>>15u),rG=B(R>>16u),rH=B(R>>17u),rI=B(R>>18u),rJ=B(R>>19u),rK=B(R>>20u),rL=B(R>>21u),rM=B(R>>22u),rN=B(R>>23u),rO=B(R>>24u),rP=B(R>>25u),rQ=B(R>>26u),rR=B(R>>27u),rS=B(R>>28u),rT=B(R>>29u),rU=B(R>>30u);u32 w9=ws&1u,w11=B(ws>>1u),w12=B(ws>>2u),w14=B(ws>>3u),w15=B(ws>>4u),w16=B(ws>>5u),w17=B(ws>>6u),w19=B(ws>>7u),w27=B(ws>>8u),w28=B(ws>>9u),w30=B(ws>>10u);u32 p9=w9&r9,q9=(~w9)&r9,pB=w11&rB,qB=(~w11)&rB,uB=w11&(~rB),vB=(~w11)&(~rB),pC=w12&rC,qC=(~w12)&rC,uC=w12&(~rC),vC=(~w12)&(~rC),pE=w14&rE,qE=(~w14)&rE,uE=w14&(~rE),vE=(~w14)&(~rE),pF=w15&rF,qF=(~w15)&rF,uF=w15&(~rF),vF=(~w15)&(~rF),pG=w16&rG,qG=(~w16)&rG,uG=w16&(~rG),vG=(~w16)&(~rG),pH=w17&rH,qH=(~w17)&rH,uH=w17&(~rH),vH=(~w17)&(~rH),pJ=w19&rJ,qJ=(~w19)&rJ,uJ=w19&(~rJ),vJ=(~w19)&(~rJ),pR=w27&rR,qR=(~w27)&rR;u32 uR=w27&(~rR),vR=(~w27)&(~rR),pS=w28&rS,qS=(~w28)&rS,uS=w28&(~rS),vS=(~w28)&(~rS),pU=w30&rU,qU=(~w30)&rU,uU=w30&(~rU),vU=(~w30)&(~rU);u32 o0=pB|q9,o1=p9|pB,o2=p9|qB,o3=q9|qB,o4=pR|pS,o5=qR|qS,o6=pS|qR,o7=pR|qS,o8=pC|qE,o9=pE|qC,o10=qC|qE,o11=pG|qF,o12=qF|qG,o13=pC|pE,o14=pF|qG,o15=qH|qJ,o16=pF|pG,o17=uH|uJ,o18=uG|vH,o19=uH|vJ,o20=vF|vG,o21=pH|pJ,o22=pH|qJ,o23=uF|vG,o24=pJ|qH,o25=uC|vB,o26=qU|o6,o27=vH|vJ,o28=~qU|o3,o29=uJ|o18,o30=vS|rT,o31=~pU|o4,o32=~pU|o5,o33=~qU|o1,o34=p9|~rA,o35=pU|vE,o36=uE|vC,o37=uG|vF,o38=~qU|o0,o39=pC|~rD;
u32 o40=pU|o0,o41=uF|uG,o42=pU|o2,o43=q9|~rA,o44=qU|o1,o45=vJ|o18,o46=~qU|o2,o47=pS|~uR,o48=pU|o1,o49=pU|o3,o50=qU|o2,o51=uB|uC,o52=uE|o23,o53=uR|~uS,o54=uR|o30,o55=vE|o17,o56=vR|vS,o57=pH|~rI,o58=qC|~rD,o59=qH|o8,o60=uJ|vH,o61=uR|uS,o62=uS|vR,o63=~pU|o6,o64=~pU|o7,o65=o9|o16,o66=o11|o13,o67=p9|~pB,o68=q9|~pB,o69=qU|o0,o70=uE|o20,o71=vB|vC,o72=vE|o20,o73=vF|o29,o74=~qU|o7,o75=rM|o5,o76=rO|o7,o77=o8|o24,o78=o9|o11,o79=o9|o12;u32 o80=o10|o11,o81=o10|o12,o82=o10|o16,o83=o12|o13,o84=pF|~pG,o85=q9|~qB,o86=qC|~pE,o87=qC|~qE,o88=qJ|rI,o89=qU|o4,o90=qU|o7,o91=uE|uF,o92=~qU|o4,o93=rN|o4,o94=o0|o26,o95=o0|o31,o96=o6|o33,o97=o8|o15,o98=o9|o14,o99=o10|o14,o100=o13|o14,o101=o19|o37,o102=pJ|uH,o103=qF|~pG,o104=qF|~qG,o105=qJ|~uH,o106=qS|~vR,o107=uE|vF,o108=uF|o45,o109=uG|~pF,o110=uJ|o57,o111=vB|o36,o112=vC|o35,o113=vE|o23,o114=vG|~qF,o115=vJ|~pH,o116=vR|~vS,o117=~p9|o25,o118=~pU|o0,o119=rI|o102;u32 o120=rL|o19,o121=rP|o5,o122=rQ|o5,o123=rT|o62,o124=~rL|o22,o125=~rM|o22,o126=o2|o8,o127=o3|o21,o128=o4|o42,o129=o6|o46,o130=o25|o43,o131=pC|~pE,o132=pC|~qE,o133=pG|o15,o134=pJ|~vH,o135=pS|~vR,o136=qS|~uR,o137=uC|o68,o138=uH|~uJ,o139=uJ|~pH,o140=uR|vS,o141=uR|~vS,o142=uU|o3,o143=vE|vF,o144=vE|o34,o145=vH|o88,o146=vJ|o57,o147=vR|~uS,o148=vR|o30,o149=vU|o56,o150=~q9|o25,o151=~q9|o51,o152=~uG|o15,o153=~vU|o56,o154=rK|o60,o155=rP|o4,o156=rP|o7,o157=rP|o32,o158=rQ|o2,o159=rT|o61;
u32 o160=~rI|o59,o161=o2|o64,o162=o3|o26,o163=o4|o48,o164=o5|o28,o165=o5|o41,o166=o7|o40,o167=o7|o49,o168=o8|o11,o169=o10|o17,o170=o13|o16,o171=o14|o15,o172=o15|o65,o173=o17|o20,o174=o17|o41,o175=o19|o41,o176=o22|o100,o177=o23|o55,o178=o24|o98,o179=o25|o34,o180=o27|o47,o181=o37|o55,o182=p9|~qB,o183=pE|rD,o184=pH|~pJ,o185=pH|~qJ,o186=qE|rD,o187=qG|~uF,o188=qH|~qJ,o189=qH|~rI,o190=qU|o70,o191=uB|~q9,o192=uB|~uC,o193=uC|o67,o194=uC|o85,o195=uE|~pC,o196=uE|~qC,o197=uF|o29,o198=uF|o152,o199=uG|~qF;u32 o200=uJ|~qH,o201=uU|o61,o202=vC|o21,o203=vE|~pU,o204=vH|~vJ,o205=vJ|~qH,o206=~p9|o35,o207=~pC|o0,o208=~pC|o113,o209=~pC|o129,o210=~pF|o9,o211=~pJ|o59,o212=~pU|~rO,o213=~pU|o1,o214=~q9|o14,o215=~qJ|o16,o216=~uF|o133,o217=~uU|o62,o218=~vG|o91,o219=~vJ|o18,o220=~vU|o24,o221=rK|o175,o222=rM|o19,o223=rN|o1,o224=rN|o3,o225=rO|o4,o226=rO|o32,o227=rO|o63,o228=rQ|o4,o229=rQ|o6,o230=rQ|o7,o231=~rK|o12,o232=~rK|o22,o233=~rK|o97,o234=~rL|o21,o235=~rN|o15,o236=~rN|o21,o237=o0|o8,o238=o1|o64,o239=o1|o157;
u32 o240=o2|o149,o241=o3|o9,o242=o3|o15,o243=o5|o50,o244=o5|o79,o245=o6|o130,o246=o8|o17,o247=o12|o21,o248=o13|o84,o249=o14|o49,o250=o14|o97,o251=o15|o78,o252=o19|o23,o253=o19|o31,o254=o19|o75,o255=o20|o55,o256=o20|o87,o257=o21|o33,o258=o22|o74,o259=o24|o90,o260=o27|o70,o261=o27|o76,o262=o28|o229,o263=o29|o91,o264=o32|o117,o265=o33|o148,o266=o34|o71,o267=o34|o73,o268=o35|o165,o269=o36|o68,o270=o36|o191,o271=o38|o93,o272=o38|o156,o273=o39|o52,o274=o39|o94,o275=o39|o181,o276=o40|o135,o277=o43|o111,o278=o45|o143,o279=o48|o147;u32 o280=o49|o66,o281=o51|o144,o282=o52|o151,o283=o53|o69,o284=o54|o118,o285=o59|o215,o286=o63|o223,o287=o67|o74,o288=o67|o112,o289=o72|o92,o290=o77|o231,o291=o79|o236,o292=o81|o115,o293=o83|o124,o294=o99|o125,o295=o114|o169,o296=o140|o142;
u32 g0=B(~((o21|o163|o170)&(o19|o217|o282)&(uU|o56|o108|o281)&(vC|~vU|o61|o85|o255)&(o45|o107|o153|o207)&(o17|o240|o273)&(o86|o108|o240)&(o1|o9|o17|o109|o149))),g1=B(~((o17|o248|o296)&(o2|o65|o115|o201)&(~uU|o14|o110|o126|o140)&(o3|o83|o153|o188)&(~rK|o1|o62|o170|o220)&(o8|o16|o124|o296)&(o1|o78|o125|o201)&(~uU|~rN|o56|o82|o127))),g2=B(~((~rO|o217|o237|o247)&(~rP|o2|o61|o80|o220)&(~rQ|o1|o22|o153|o168)&(uU|vS|~qR|o126|o247)&(qR|~qS|o15|o81|o142)&(~vU|~rT|o6|o66|o242)&(pB|rA|o64|o77|o214)&(~p9|~vB|o22|o26|o80))),g3=B(~((pE|~p9|o12|o192|o259)&(o16|o150|o183|o258)&(~uE|o24|o71|o74|o214)&(o187|o258|o270)&(o22|o218|o264)&(pJ|~q9|~uH|o23|o63|o111)&(uH|o88|o150|o268)&(~uJ|o18|o90|o107|o117)));u32 g4=B(~((rK|o27|o89|o282)&(rL|o177|o264)&(rM|o63|o173|o270)&(rN|o7|o71|o206|o252)&(o51|o101|o206|o225)&(~q9|rP|o26|o27|o71|o72)&(rQ|o90|o151|o255)&(o101|o136|o150|o203))),g5=B(~((~p9|o71|o73|o141|o203)&(o60|o117|o159|o190)&(~qU|~vB|o15|o43|o244)&(qE|o11|o21|o43|o92|o192)&(o89|o171|o179|o186)&(~vE|o16|o21|o89|o266)&(uB|vC|o89|o144|o216)&(o35|o198|o245))),g6=B(~((o134|o266|o268)&(o52|o63|o145|o179)&(o130|o138|o289)&(o74|o221|o281)&(pU|rL|o245|o263)&(uB|o75|o112|o267)&(rN|o31|o108|o277)&(rO|o43|o51|o64|o260))),g7=B(~((~qU|o34|o101|o111|o121)&(uE|rQ|o51|o92|o267)&(pU|o70|o179|o180)&(pU|o53|o173|o277)&(~qU|o54|o130|o181)&(pU|qE|~vC|o5|o171|o182)&(o11|o32|o68|o186|o202)&(~vE|o12|o15|o32|o137)));
u32 g8=B(~((qG|vE|~vF|o21|o32|o194)&(~vG|o143|o202|o287)&(o105|o137|o289)&(o37|o90|o119|o269)&(uF|o5|o219|o288)&(o6|o20|o85|o112|o154)&(o20|o36|o120|o287)&(o92|o113|o194|o222))),g9=B(~((rN|o5|o17|o190|o193)&(rO|o26|o36|o174|o182)&(pU|o52|o60|o137|o155)&(pU|o36|o85|o122|o252)&(~qU|o106|o174|o269)&(~qU|o45|o91|o116|o193)&(o23|o27|o123|o288)&(~pC|o12|o31|o183|o242))),g10=B(~((~qC|~uE|o11|o31|o127)&(~vF|o95|o133|o196)&(o107|o152|o209)&(o37|o134|o164|o196)&(~pC|o72|o145|o162)&(~pC|o52|o128|o138)&(rK|o101|o166|o195)&(vE|rL|o73|o209))),g11=B(~((~qC|o38|o75|o263)&(~qC|o50|o93|o278)&(o44|o208|o261)&(~qC|o3|o35|o121|o175)&(o35|o197|o207|o228)&(o28|o180|o208)&(~qC|o46|o53|o177)&(o42|o54|o174|o195)));u32 g12=B(~((~uE|o58|o163|o171)&(uE|o21|o58|o128|o187)&(o21|o218|o274)&(o5|o44|o52|o58|o105)&(vE|o39|o41|o96|o119)&(o39|o95|o107|o219)&(o154|o161|o273)&(o113|o120|o274))),g13=B(~((o50|o58|o70|o254)&(o58|o177|o271)&(o28|o76|o275)&(o58|o60|o72|o239)&(o39|o72|o158|o253)&(o44|o47|o275)&(o58|o278|o283)&(o39|o260|o284))),g14=B(~((o128|o131|o216)&(o86|o94|o198)&(o44|o131|o134|o165)&(o23|o87|o96|o145)&(o20|o86|o95|o138)&(o86|o161|o221)&(rL|o87|o94|o197)&(o50|o73|o75|o131))),g15=B(~((o108|o132|o271)&(o28|o256|o261)&(o101|o132|o239)&(o31|o73|o87|o158)&(o44|o180|o256)&(o132|o173|o283)&(o17|o37|o86|o284)&(~uG|o26|o127|o210)));
u32 g16=B(~((o13|o105|o109|o243)&(vG|~pF|o10|o119|o129)&(o31|o114|o204|o241)&(rK|o29|o210|o238)&(o10|o109|o120|o162)&(o13|o44|o199|o254)&(o28|o93|o109|o246)&(o38|o76|o295))),g17=B(~((~qF|o29|o126|o157)&(rQ|o1|o10|o199|o253)&(o47|o50|o295)&(qU|o3|o8|o27|o53|o114)&(~pU|~qF|o45|o54|o241)&(o9|o84|o105|o166)&(pF|~qG|o8|o95|o119)&(o13|o96|o104|o204))),g18=B(~((o154|o164|o248)&(o8|o84|o120|o163)&(o9|o103|o167|o222)&(o84|o169|o286)&(o17|o104|o126|o226)&(o10|o60|o103|o272)&(o8|o19|o103|o262)&(o104|o246|o276))),g19=B(~((o10|o27|o104|o279)&(o13|o27|o103|o265)&(~pH|o88|o99|o238)&(~qH|~uJ|o38|o244)&(rK|o65|o129|o205)&(rL|o82|o139|o166)&(rM|o66|o128|o139)&(rN|o16|o32|o115|o237)));u32 g20=B(~((o3|o227|o292)&(o33|o155|o168|o205)&(o46|o80|o122|o139)&(o48|o106|o292)&(o8|o12|o40|o116|o200)&(o38|o78|o123|o200)&(~vJ|o11|o94|o160)&(uJ|rK|o14|o160|o243))),g21=B(~((rL|o95|o100|o146)&(rM|o81|o146|o161)&(rN|o6|o40|o98|o110)&(rO|o5|o110|o280)&(uJ|o44|o79|o156|o189)&(o26|o83|o146|o158)&(o66|o110|o135|o213)&(vJ|o78|o118|o147|o189))),g22=B(~((vJ|o12|o69|o148|o160)&(rK|o83|o167|o185)&(rL|o12|o96|o211)&(qH|~pJ|o28|o75|o98)&(o44|o81|o93|o188)&(o50|o76|o285)&(o40|o99|o121|o185)&(o211|o228|o249))),g23=B(~((o38|o47|o285)&(o33|o53|o82|o184)&(o48|o54|o100|o184)&(rL|o16|o164|o233)&(rM|~rK|o96|o251)&(~rK|o82|o224|o259)&(o69|o225|o290)&(rP|~rK|o6|o21|o42|o80)));
u32 g24=B(~((o11|o48|o230|o233)&(o46|o136|o290)&(o28|o81|o141|o232)&(o159|o232|o280)&(rM|o80|o167|o234)&(o65|o124|o286)&(o2|o226|o293)&(~rL|o251|o272))),g25=B(~((o66|o234|o262)&(o276|o293)&(~rL|o24|o79|o279)&(~rL|o11|o77|o265)&(o32|o125|o168|o224)&(o0|o227|o294)&(~rM|o16|o46|o97|o155)&(~rM|o82|o122|o257))),g26=B(~((o42|o106|o294)&(~rM|o77|o116|o249)&(~rM|o24|o28|o65|o123)&(o42|o76|o291)&(~rN|o24|o66|o69|o121)&(rQ|~rN|o3|o22|o78|o89)&(o47|o118|o291)&(o53|o83|o213|o235))),g27=B(~((o44|o54|o80|o235)&(rP|~rO|o162|o178)&(~rO|o69|o176|o230)&(o127|o136|o170|o212)&(o2|o141|o172|o212)&(~rO|o50|o159|o250)&(~rP|o42|o122|o172)&(~rP|o33|o106|o178)));u32 g28=B(~((~rP|o38|o116|o176)&(~rP|o22|o40|o82|o123)&(~rQ|o46|o47|o176)&(~rQ|o28|o53|o178)&(~rQ|o16|o49|o54|o77)&(~pR|~uS|o40|o172)&(~pR|o30|o38|o250)&(pR|~qS|rT|o99|o257)));
return g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(g10<<10u)|(g11<<11u)|(g12<<12u)|(g13<<13u)|(g14<<14u)|(g15<<15u)|(g16<<16u)|(g17<<17u)|(g18<<18u)|(g19<<19u)|(g20<<20u)|(g21<<21u)|(g22<<22u)|(g23<<23u)|(g24<<24u)|(g25<<25u)|(g26<<26u)|(g27<<27u)|(g28<<28u);}
ALWAYS_INLINE u32 bool_r46_s1_lo9_pb1(u32 R,u32 ws){
u32 r9=B(R>>9u),rA=B(R>>10u),rB=B(R>>11u),rC=B(R>>12u),rD=B(R>>13u),rE=B(R>>14u),rF=B(R>>15u),rG=B(R>>16u),rH=B(R>>17u),rI=B(R>>18u),rJ=B(R>>19u),rK=B(R>>20u),rL=B(R>>21u),rM=B(R>>22u),rN=B(R>>23u),rO=B(R>>24u),rP=B(R>>25u),rQ=B(R>>26u),rR=B(R>>27u),rS=B(R>>28u),rT=B(R>>29u),rU=B(R>>30u);u32 w9=ws&1u,w11=B(ws>>1u),w12=B(ws>>2u),w14=B(ws>>3u),w15=B(ws>>4u),w16=B(ws>>5u),w17=B(ws>>6u),w19=B(ws>>7u),w27=B(ws>>8u),w28=B(ws>>9u),w30=B(ws>>10u);u32 p9=w9&r9,q9=(~w9)&r9,pB=w11&rB,qB=(~w11)&rB,uB=w11&(~rB),vB=(~w11)&(~rB),pC=w12&rC,qC=(~w12)&rC,uC=w12&(~rC),vC=(~w12)&(~rC),pE=w14&rE,qE=(~w14)&rE,uE=w14&(~rE),vE=(~w14)&(~rE),pF=w15&rF,qF=(~w15)&rF,uF=w15&(~rF),vF=(~w15)&(~rF),pG=w16&rG,qG=(~w16)&rG,uG=w16&(~rG),vG=(~w16)&(~rG),pH=w17&rH,qH=(~w17)&rH,uH=w17&(~rH),vH=(~w17)&(~rH),pJ=w19&rJ,qJ=(~w19)&rJ,uJ=w19&(~rJ),vJ=(~w19)&(~rJ),pR=w27&rR,qR=(~w27)&rR;u32 uR=w27&(~rR),vR=(~w27)&(~rR),pS=w28&rS,qS=(~w28)&rS,uS=w28&(~rS),vS=(~w28)&(~rS),pU=w30&rU,qU=(~w30)&rU,uU=w30&(~rU),vU=(~w30)&(~rU);u32 o0=pB|q9,o1=p9|pB,o2=p9|qB,o3=q9|qB,o4=pR|pS,o5=qR|qS,o6=pS|qR,o7=pR|qS,o8=pC|qE,o9=pE|qC,o10=qC|qE,o11=pG|qF,o12=qF|qG,o13=pC|pE,o14=pF|qG,o15=qH|qJ,o16=pF|pG,o17=uH|uJ,o18=uG|vH,o19=uH|vJ,o20=vF|vG,o21=pH|pJ,o22=pH|qJ,o23=uF|vG,o24=pJ|qH,o25=uC|vB,o26=qU|o3,o27=vH|vJ,o28=~qU|o6,o29=pU|o4,o30=pU|o5,o31=qU|o1,o32=uJ|o18,o33=vS|rT,o34=p9|~rA,o35=qU|o0,o36=uE|vC,o37=uG|vF,o38=vC|vE,o39=~pU|o0;
u32 o40=pC|~rD,o41=uF|uG,o42=~pU|o4,o43=q9|~rA,o44=qU|o2,o45=vJ|o18,o46=~pU|o5,o47=~qU|o1,o48=pS|~uR,o49=uB|uC,o50=uE|o23,o51=uR|~uS,o52=uR|o33,o53=vR|vS,o54=~qU|o2,o55=pH|~rI,o56=pU|o6,o57=pU|o7,o58=qC|~rD,o59=qH|o8,o60=uJ|vH,o61=uR|uS,o62=uS|vR,o63=vE|o17,o64=vE|o19,o65=o3|o11,o66=o9|o16,o67=p9|~pB,o68=q9|~pB,o69=qU|o7,o70=uE|o20,o71=vF|o32,o72=~pU|o7,o73=~qU|o0,o74=o8|o24,o75=o9|o12,o76=o10|o12,o77=o10|o16,o78=o12|o13,o79=pF|~pG;u32 o80=q9|~qB,o81=qC|~pE,o82=qC|~qE,o83=qJ|rI,o84=qU|o4,o85=uE|uF,o86=vE|~pC,o87=~qU|o4,o88=~qU|o7,o89=rM|o5,o90=rN|o4,o91=rO|o7,o92=o0|o28,o93=o0|o29,o94=o3|o9,o95=o6|o31,o96=o8|o15,o97=o9|o11,o98=o10|o11,o99=o10|o14,o100=o13|o14,o101=pJ|uH,o102=pU|o0,o103=qF|~pG,o104=qF|~qG,o105=qJ|~uH,o106=qS|~vR,o107=uE|vF,o108=uF|o45,o109=uG|~pF,o110=uJ|o55,o111=vB|o36,o112=vB|o38,o113=vG|~qF,o114=vJ|~pH,o115=vR|~vS,o116=~p9|o25,o117=~pU|o1,o118=~pU|o6,o119=rI|o101;u32 o120=rQ|o2,o121=rT|o62,o122=~rL|o22,o123=~rM|o22,o124=o2|o8,o125=o2|o42,o126=o6|o44,o127=o9|o14,o128=o11|o13,o129=o17|o20,o130=o25|o43,o131=pC|~pE,o132=pC|~qE,o133=pG|o15,o134=pJ|~vH,o135=pS|~vR,o136=qS|~uR,o137=uC|o68,o138=uH|~uJ,o139=uJ|~pH,o140=uR|vS,o141=uR|~vS,o142=vE|o20,o143=vH|o83,o144=vJ|o55,o145=vR|~uS,o146=vR|o33,o147=vU|o53,o148=~q9|o25,o149=~q9|o49,o150=~uG|o15,o151=~uU|o3,o152=~vU|o53,o153=rK|o57,o154=rL|o19,o155=rP|o5,o156=rP|o7,o157=rP|o30,o158=rQ|o19,o159=rT|o61;
u32 o160=~rI|o59,o161=~rN|o21,o162=o1|o42,o163=o5|o26,o164=o7|o39,o165=o10|o17,o166=o13|o16,o167=o13|o65,o168=o14|o15,o169=o15|o66,o170=o17|o41,o171=o19|o37,o172=o20|o27,o173=o22|o100,o174=o23|o27,o175=o23|o63,o176=o25|o34,o177=o27|o70,o178=o34|o49,o179=o37|o63,o180=o38|o67,o181=o41|o46,o182=p9|~qB,o183=pE|rD,o184=pH|~pJ,o185=pH|~qJ,o186=pU|~rO,o187=pU|o1,o188=qE|rD,o189=qG|~uF,o190=qH|~qJ,o191=qH|~rI,o192=uB|~q9,o193=uB|~uC,o194=uB|o34,o195=uC|o67,o196=uC|o80,o197=uE|~pC,o198=uE|~qC,o199=uF|o32;u32 o200=uF|o150,o201=uG|~qF,o202=uJ|~qH,o203=uU|o62,o204=vB|vC,o205=vE|vF,o206=vH|~vJ,o207=vJ|~qH,o208=vU|o24,o209=~p9|o112,o210=~pC|o107,o211=~pJ|o59,o212=~pU|o2,o213=~pU|o3,o214=~q9|o14,o215=~qJ|o16,o216=~qU|o70,o217=~uF|o133,o218=~uU|o61,o219=~vG|o21,o220=~vJ|o18,o221=rK|o60,o222=rL|o92,o223=rM|o72,o224=rN|o1,o225=rN|o8,o226=rO|o2,o227=rO|o49,o228=rO|o56,o229=rP|o4,o230=rP|o28,o231=rQ|o5,o232=~rK|o1,o233=~rK|o12,o234=~rK|o22,o235=~rL|o21,o236=~rN|o15,o237=~rO|o14,o238=o1|o9,o239=o1|o157;
u32 o240=o2|o40,o241=o2|o81,o242=o2|o98,o243=o3|o28,o244=o3|o77,o245=o3|o78,o246=o5|o47,o247=o5|o54,o248=o5|o75,o249=o6|o26,o250=o8|o11,o251=o8|o12,o252=o8|o17,o253=o11|o21,o254=o12|o15,o255=o13|o79,o256=o15|o97,o257=o16|o96,o258=o17|o152,o259=o19|o89,o260=o21|o31,o261=o21|o166,o262=o22|o69,o263=o23|o64,o264=o24|o26,o265=o24|o88,o266=o26|o91,o267=o29|o120,o268=o30|o116,o269=o30|o225,o270=o31|o146,o271=o32|o85,o272=o35|o90,o273=o35|o156,o274=o36|o68,o275=o36|o192,o276=o37|o64,o277=o38|o80,o278=o38|o194,o279=o39|o135;u32 o280=o40|o179,o281=o43|o111,o282=o45|o205,o283=o47|o48,o284=o50|o60,o285=o50|o149,o286=o51|o73,o287=o52|o102,o288=o56|o224,o289=o59|o215,o290=o74|o213,o291=o74|o233,o292=o75|o161,o293=o76|o114,o294=o78|o122,o295=o82|o172,o296=o84|o142,o297=o86|o174,o298=o99|o123,o299=o113|o165,o300=o117|o145,o301=o118|o130,o302=o140|o151;
u32 g0=B(~((o162|o261)&(o19|o203|o285)&(vE|~uU|o53|o108|o178)&(vU|o61|o129|o277)&(o0|o45|o147|o210)&(o50|o240|o258)&(o108|o152|o241)&(o109|o238|o258))),g1=B(~((o17|o255|o302)&(o2|o66|o114|o218)&(uU|o14|o110|o124|o140)&(o147|o190|o245)&(o62|o166|o208|o232)&(o8|o16|o122|o302)&(o1|o97|o123|o218)&(uU|o53|o161|o244))),g2=B(~((~rO|o0|o21|o203|o251)&(~rP|o61|o208|o242)&(~rQ|o1|o22|o147|o250)&(vS|~qR|~uU|o12|o21|o124)&(qR|~qS|o15|o76|o151)&(vU|~rT|o6|o15|o167)&(pB|rA|o57|o74|o214)&(~p9|~vB|o22|o28|o98))),g3=B(~((pE|~p9|o12|o193|o265)&(o16|o148|o183|o262)&(~uE|o24|o69|o204|o214)&(o189|o262|o275)&(~vG|o22|o85|o268)&(pJ|~q9|~uH|o23|o56|o111)&(uH|vE|o83|o148|o181)&(~uJ|o18|o88|o107|o116)));u32 g4=B(~((rK|o27|o87|o285)&(rL|o175|o268)&(rM|o56|o129|o275)&(rN|o19|o23|o72|o209)&(~p9|o42|o227|o276)&(~q9|o112|o172|o230)&(rQ|o20|o63|o88|o149)&(pU|o136|o148|o276))),g5=B(~((pU|o71|o141|o209)&(o60|o116|o159|o216)&(qU|~vB|o15|o43|o248)&(qE|o43|o84|o193|o253)&(o87|o168|o176|o188)&(~vE|o16|o21|o34|o87|o204)&(o87|o217|o278)&(vE|o200|o301))),g6=B(~((o34|o112|o134|o181)&(o50|o56|o143|o176)&(o130|o138|o296)&(rK|o41|o64|o69|o178)&(rL|o271|o301)&(rM|o46|o71|o278)&(rN|o29|o108|o281)&(o43|o57|o177|o227))),g7=B(~((qU|o34|o111|o155|o171)&(uE|rQ|o71|o84|o178)&(~pU|o48|o176|o177)&(~pU|o51|o129|o281)&(qU|o52|o130|o179)&(qE|~vC|o46|o168|o182)&(vC|o30|o68|o188|o253)&(~vE|o30|o137|o254)));
u32 g8=B(~((qG|vE|~vF|o21|o30|o196)&(vF|o69|o180|o219)&(o105|o137|o296)&(o37|o88|o119|o274)&(uF|o46|o180|o220)&(o20|o118|o221|o277)&(o20|o36|o67|o69|o154)&(rM|o84|o196|o263))),g9=B(~((rN|o5|o17|o195|o216)&(rO|o28|o36|o170|o182)&(rP|o42|o137|o284)&(o23|o36|o46|o80|o158)&(qU|o106|o170|o274)&(qU|o45|o85|o115|o195)&(~pU|o121|o174|o180)&(~pC|o3|o29|o183|o254))),g10=B(~((~qC|~uE|o21|o29|o65)&(~vF|o93|o133|o198)&(o126|o150|o210)&(o37|o134|o163|o198)&(o20|o86|o143|o243)&(~pC|o50|o125|o138)&(rK|o164|o171|o197)&(rL|o71|o86|o126))),g11=B(~((~qC|o35|o89|o271)&(~qC|o54|o90|o282)&(o47|o91|o297)&(~qC|rP|o3|o64|o181)&(rQ|o4|o39|o86|o199)&(o26|o48|o297)&(~qC|o44|o51|o175)&(o52|o170|o197|o212)));u32 g12=B(~((~uE|o58|o162|o168)&(uE|o21|o58|o125|o189)&(o40|o85|o92|o219)&(o50|o58|o105|o246)&(vE|o40|o41|o95|o119)&(o40|o93|o107|o220)&(o153|o240|o284)&(o40|o222|o263))),g13=B(~((o54|o58|o70|o259)&(o58|o175|o272)&(o266|o280)&(o58|o60|o142|o239)&(o20|o40|o64|o267)&(o280|o283)&(o58|o282|o286)&(o40|o177|o287))),g14=B(~((o125|o131|o217)&(o81|o92|o200)&(o41|o131|o134|o246)&(o23|o82|o95|o143)&(o20|o81|o93|o138)&(o19|o41|o153|o241)&(o82|o199|o222)&(o54|o71|o89|o131))),g15=B(~((o108|o132|o272)&(o266|o295)&(o132|o171|o239)&(o71|o82|o267)&(o283|o295)&(o129|o132|o286)&(o17|o37|o81|o287)&(~pF|~uG|o21|o28|o94)));
u32 g16=B(~((o13|o105|o109|o247)&(vG|~pF|o10|o119|o126)&(o29|o94|o113|o206)&(~pF|o32|o153|o238)&(o10|o109|o154|o243)&(o13|o47|o201|o259)&(o26|o90|o109|o252)&(o35|o91|o299))),g17=B(~((~qF|o32|o124|o157)&(o1|o10|o29|o158|o201)&(o48|o54|o299)&(~qU|o3|o8|o27|o51|o113)&(pU|~qF|o45|o52|o94)&(o9|o79|o105|o164)&(pF|~qG|o8|o93|o119)&(o13|o95|o104|o206))),g18=B(~((o163|o221|o255)&(o8|o79|o154|o162)&(o19|o94|o103|o223)&(o79|o165|o288)&(rO|o17|o30|o104|o124)&(o10|o60|o103|o273)&(o8|o103|o158|o249)&(o104|o252|o279))),g19=B(~((o10|o27|o104|o300)&(o13|o27|o103|o270)&(~pH|o1|o57|o83|o99)&(~qH|~uJ|o35|o248)&(rK|o66|o126|o207)&(rL|o77|o139|o164)&(rM|o125|o128|o139)&(o0|o16|o114|o269)));u32 g20=B(~((o3|o228|o293)&(o31|o207|o229|o250)&(o44|o98|o139|o231)&(o106|o117|o293)&(o39|o115|o202|o251)&(o35|o97|o121|o202)&(~vJ|o11|o92|o160)&(uJ|rK|o14|o160|o247))),g21=B(~((rL|o93|o100|o144)&(rM|o2|o57|o76|o144)&(rN|o6|o39|o110|o127)&(rO|o46|o110|o167)&(uJ|o47|o75|o156|o191)&(o28|o78|o120|o144)&(o110|o128|o135|o187)&(vJ|o97|o102|o145|o191))),g22=B(~((vJ|o12|o73|o146|o160)&(rK|o72|o185|o245)&(rL|o12|o95|o211)&(qH|~pJ|o26|o89|o127)&(o47|o76|o90|o190)&(o54|o91|o289)&(o39|o99|o155|o185)&(rQ|o3|o14|o42|o211))),g23=B(~((o35|o48|o289)&(o31|o51|o77|o184)&(o52|o100|o117|o184)&(rL|~rK|o163|o257)&(rM|~rK|o95|o256)&(rN|~rK|o244|o265)&(rO|o4|o73|o291)&(rP|~rK|o21|o118|o242)));
u32 g24=B(~((rQ|o11|o72|o96|o232)&(o44|o136|o291)&(o26|o76|o141|o234)&(~pU|o159|o167|o234)&(o10|o65|o223|o235)&(o66|o122|o288)&(o30|o226|o294)&(~rL|o256|o273))),g25=B(~((rQ|o128|o235|o249)&(o279|o294)&(~rL|o24|o75|o300)&(~rL|o11|o74|o270)&(o65|o123|o269)&(o0|o228|o298)&(~rM|o44|o229|o257)&(~rM|o77|o231|o260))),g26=B(~((o106|o212|o298)&(~rM|o14|o115|o290)&(~rM|o66|o121|o264)&(o72|o226|o292)&(~rN|o24|o73|o128|o155)&(rQ|~rN|o9|o22|o65|o87)&(o48|o102|o292)&(o51|o78|o187|o236))),g27=B(~((o47|o52|o98|o236)&(o24|o94|o230|o237)&(rQ|~rO|o7|o73|o173)&(o3|o136|o186|o261)&(o2|o141|o169|o186)&(o54|o96|o159|o237)&(~rP|o46|o120|o169)&(~rP|o24|o31|o106|o127)));u32 g28=B(~((~rP|o35|o115|o173)&(~rP|o22|o39|o77|o121)&(~rQ|o44|o48|o173)&(~rQ|o51|o127|o264)&(~rQ|o16|o52|o290)&(~pR|~uS|o39|o169)&(~pR|o14|o33|o35|o96)&(pR|~qS|rT|o99|o260)));
return g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(g10<<10u)|(g11<<11u)|(g12<<12u)|(g13<<13u)|(g14<<14u)|(g15<<15u)|(g16<<16u)|(g17<<17u)|(g18<<18u)|(g19<<19u)|(g20<<20u)|(g21<<21u)|(g22<<22u)|(g23<<23u)|(g24<<24u)|(g25<<25u)|(g26<<26u)|(g27<<27u)|(g28<<28u);}
LOCAL_NOINLINE void inc_p2_s2g_hi(void){g_p2_cv_s2g_hi=bool_inc20(g_p2_cv_s2g_hi);}
LOCAL_NOINLINE void inc_p2_s2c_hi(void){g_p2_cv_s2c_hi=bool_inc23(g_p2_cv_s2c_hi);}
#define G(M) if(gmask&(M)){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();
#define M16(a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p) if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE&fF)==0u){u32 _w=0u;C(f0,a)C(f1,b)C(f2,c)C(f3,d)C(f4,e)C(f5,f)C(f6,g)C(f7,h)C(f8,i)C(f9,j)C(fA,k)C(fB,l)C(fC,m)C(fD,n)C(fE,o)C(fF,p)if(_w)inc_p2_s2c_hi();}}
#define M15(a,b,c,d,e,f,g,h,i,j,k,l,m,n,o) if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD&fE)==0u){u32 _w=0u;C(f0,a)C(f1,b)C(f2,c)C(f3,d)C(f4,e)C(f5,f)C(f6,g)C(f7,h)C(f8,i)C(f9,j)C(fA,k)C(fB,l)C(fC,m)C(fD,n)C(fE,o)if(_w)inc_p2_s2c_hi();}}
#define C(F,K) if((F)==0u){g_p2_cv_s2c_lo=bool_lfsr4(g_p2_cv_s2c_lo);_w|=bool_eq4_1(g_p2_cv_s2c_lo);u32 _v=w0_full^(K);if((bool_s0_61(_v)-_v)==R){g_p2_s2_hit=1u;g_p2_s2_w1=_v;}}
LOCAL_NOINLINE void r46v7_s2_pb0(u32 R,u32 ws,u32 gmask){
g_p2_s2_hit=0u;g_p2_s2_w1=0u;u32 r9=B(R>>9u),rA=B(R>>10u),rB=B(R>>11u),rC=B(R>>12u),rD=B(R>>13u),rE=B(R>>14u),rF=B(R>>15u),rG=B(R>>16u),rH=B(R>>17u),rI=B(R>>18u),rJ=B(R>>19u),rK=B(R>>20u),rL=B(R>>21u),rM=B(R>>22u),rN=B(R>>23u),rO=B(R>>24u),rP=B(R>>25u),rQ=B(R>>26u),rR=B(R>>27u),rS=B(R>>28u),rT=B(R>>29u),rU=B(R>>30u);u32 df0=rA^rU,df1=rC^rO,df2=rR^rT,df3=r9^rP,df4=rE^rI,df5=rJ^rK,df6=rB^rD,df7=rF^rL,df8=rM^rS,df9=rG^df0,df10=rH^rQ,df11=rN^rU,df12=rJ^df1,df13=rM^df6,df14=df2^df4,df15=rF^df5;u32 df16=rL^df5,df17=rO^rQ,df18=rS^df7,df19=df9^df14,df20=r9^df0,df21=rA^rN,df22=rB^rT,df23=rC^rK,df24=rE^df12,df25=rH^df2,df26=rK^df1,df27=rO^df13,df28=rQ^df8,df29=df0^df1,df30=df2^df11,df31=df3^df6;u32 df32=df3^df10,df33=df4^df16,df34=df8^df20,df35=df17^df19,df36=df22^df32;u32 w0=rI^rL^rP^df12^df13^df30;u32 w1=df4^df9^df26^df28;u32 w2=rN^df7^df13^df25^df29;u32 w3=rB^df24^df34;
u32 w4=rT^df11^df15^df27;u32 w5=rD^df29^df33;u32 w6=rM^rP^df14^df15^df21;u32 w7=rB^rG^df5^df11^df17^df18;u32 w8=df9^df16^df25;u32 w10=df11^df33^df36;u32 w13=r9^rA^df7^df10^df27;u32 w18=df15^df31^df35;u32 w20=rD^df3^df18^df19;u32 w21=rR^df10^df18^df24;u32 w22=rF^rS^df3^df26^df30;u32 w23=rC^rR^df28^df31;u32 w24=df8^df35;u32 w25=rG^rH^df3^df7^df8^df12^df21;u32 w26=df0^df23^df36;u32 w31=df10^df23^df34;u32 w0_full=((ws&1u)<<9u)|(((ws>>1u)&1u)<<11u)|(((ws>>2u)&1u)<<12u)|(((ws>>3u)&1u)<<14u)|(((ws>>4u)&1u)<<15u)|(((ws>>5u)&1u)<<16u)|(((ws>>6u)&1u)<<17u)|(((ws>>7u)&1u)<<19u)|(((ws>>8u)&1u)<<27u)|(((ws>>9u)&1u)<<28u)|(((ws>>10u)&1u)<<30u)|w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u)|(w6<<6u)|(w7<<7u)|(w8<<8u)|(w10<<10u)|(w13<<13u)|(w18<<18u)|(w20<<20u)|(w21<<21u)|(w22<<22u)|(w23<<23u)|(w24<<24u)|(w25<<25u)|(w26<<26u)|(w31<<31u);u32 pA=w10&rA,qA=(~w10)&rA,uA=w10&(~rA),vA=(~w10)&(~rA),pD=w13&rD,qD=(~w13)&rD,uD=w13&(~rD),vD=(~w13)&(~rD),pI=w18&rI,qI=(~w18)&rI,uI=w18&(~rI),vI=(~w18)&(~rI),pK=w20&rK,qK=(~w20)&rK;u32 uK=w20&(~rK),vK=(~w20)&(~rK),pL=w21&rL,qL=(~w21)&rL,uL=w21&(~rL),vL=(~w21)&(~rL),pM=w22&rM,qM=(~w22)&rM,uM=w22&(~rM),vM=(~w22)&(~rM),pN=w23&rN,qN=(~w23)&rN,uN=w23&(~rN),vN=(~w23)&(~rN);u32 pO=w24&rO,qO=(~w24)&rO,uO=w24&(~rO),vO=(~w24)&(~rO),pP=w25&rP,qP=(~w25)&rP,uP=w25&(~rP),vP=(~w25)&(~rP),pQ=w26&rQ,qQ=(~w26)&rQ,uQ=w26&(~rQ),vQ=(~w26)&(~rQ);
G(0x1u)u32 z0=uM|vP,z1=uP|vM,z2=pA|uO,z3=qA|vO,z4=uI|uK,z5=uL|vI,z6=uQ|vL,z7=vQ|~rT,z8=uN|vK,z9=vK|vN,zA=vN|z4,zB=z0|z3,zC=z1|z2,zD=qD|z5,zE=uD|uI,zF=uK|vD,zG=uN|z4,zH=uO|zE,zI=vL|z7,zJ=vO|zF,zK=vQ|z5,zL=~rT|z6,zM=z0|z2,zN=z1|z3,zO=z6|zA,zP=z7|z8;u32 f0=B(pA|pD|pI|pK|pL|pM|pN|pO|pP|pQ),f1=B(qA|qD|qI|qK|qL|qM|qN|qO|qP|qQ|rT),f2=B(vA|vM|vP|z9|zH|zL),f3=B(uA|uM|uN|uP|zJ|zK),f4=B(vI|vN|~pA|z1|zI|zJ),f5=B(uL|uQ|~qA|z0|z8|zH),f6=B(uD|zG|zL|zN),f7=B(vD|z9|zK|zM),f8=B(uD|uL|z7|zA|zB),f9=B(vD|vI|z6|z8|zC),fA=B(~pD|z5|zB|zP),fB=B(~qD|zC|zO),fC=B(pD|zG|zI|zM),fD=B(uQ|z9|zD|zN),fE=B(zC|zD|zP),fF=B(pD|zB|zO);M16(0x00000000u,0x27f42515u,0x5506fbcfu,0x72f2dedau,0xc21198a1u,0xe5e5bdb4u,0x9e9e2e3cu,0xb96a0b29u,0x00756613u,0x27814306u,0x00eacc26u,0x271ee933u,0x01d5984cu,0x2621bd59u,0x03ab3098u,0x245f158du)
G(0x2u)u32 z0=pD|~rT,z1=pA|vQ,z2=qA|uQ,z3=uL|vP,z4=uN|uO,z5=uP|vL,z6=vN|vO,z7=qD|uM,z8=pA|uQ,z9=pI|qK,zA=pK|qI,zB=qA|vQ,zC=vM|z0,zD=z1|z3,zE=z2|z5,zF=pL|z0,zG=qD|qL,zH=qD|vM,zI=uI|uK,zJ=uK|z6,zK=uN|vO,zL=uO|vI,zM=uP|z4,zN=vK|vN,zO=vK|z4,zP=vP|z6,zQ=z7|zB,zR=z8|zA,zS=z9|zF,zT=zC|zO,zU=zI|zK,zV=zL|zN;u32 f0=B(~rT|zD|zH|zU),f1=B(pD|uM|zE|zV),f2=B(zC|zE|zU),f3=B(z7|zD|zV),f4=B(~pI|z5|z8|zT),f5=B(~qI|z3|zJ|zQ),f6=B(qI|z2|z3|zT),f7=B(pI|z1|z5|z7|zJ),f8=B(pI|uM|~pK|z0|z4|zD),f9=B(qI|~qK|z6|zE|zH),fA=B(~pL|~rT|z9|zM|zQ),fB=B(pD|vM|~qL|zP|zR),fC=B(~qM|zB|zP|zS),fD=B(~pM|zG|zM|zR),fE=B(pM|uP|vO|~pN|z1|zS),fF=B(qM|uO|vP|~qN|z2|zA|zG);M16(0x48be2b1au,0x6f4a0e0fu,0xde941c1eu,0xf960390bu,0xcf89487du,0xe87d6d68u,0x85af8f84u,0xa25baa91u,0x11e20076u,0x36162563u,0x4bd86fd3u,0x6c2c4ac6u,0xd858958cu,0xffacb099u,0xc2105b59u,0xe5e47e4cu)
G(0x4u)u32 z0=pI|qN,z1=pK|pM,z2=pN|qI,z3=qD|qL,z4=pA|~rT,z5=pD|pL,z6=qK|qM,z7=pO|pP,z8=pQ|z0,z9=qO|qP,zA=qA|z0,zB=qQ|z2,zC=z1|z4,zD=z3|z6,zE=pD|qL,zF=pK|qM,zG=pL|qD,zH=pM|qK,zI=pO|qP,zJ=qO|zA,zK=uQ|z1,zL=vQ|z2,zM=rT|z7,zN=z5|zC,zO=z8|z9,zP=zB|zG,zQ=zF|zM;u32 f0=B(vP|~qO|z4|zD|zL),f1=B(uP|~pO|z5|zA|zK),f2=B(~qP|~rT|z3|zJ|zK),f3=B(pA|pO|~pP|z5|z6|zL),f4=B(~pQ|z2|zI|zN),f5=B(pP|~qQ|zD|zJ),f6=B(z4|z6|zE|zO),f7=B(qA|z1|z7|zP),f8=B(pI|pN|pQ|z7|zN),f9=B(qA|qI|qN|qQ|z9|zD),fA=B(z3|z8|zC|zI),fB=B(~vA|z9|zH|zP),fC=B(~uA|z8|zE|zQ),fD=B(uA|z5|zH|zO),fE=B(vA|z3|zB|zQ);M15(0xd175e3e6u,0xf681c6f3u,0x9fa2fda7u,0xb856d8b2u,0x020cc125u,0x25f8e430u,0x4bf1c860u,0x6c05ed75u,0xd80bdaeau,0xffffffffu,0xaaaaaaaau,0x9717636eu,0xb0e3467bu,0xcb98d5f3u,0xec6cf0e6u)
G(0x8u)u32 z0=pN|rT,z1=pI|qK,z2=pK|pO,z3=pL|pQ,z4=pM|qN,z5=pP|qL,z6=qM|qQ,z7=qO|uA,z8=qP|vA,z9=qI|z2,zA=uD|z3,zB=vD|z0,zC=z5|z6,zD=z1|z7,zE=z4|z8,zF=pK|qI,zG=pL|z6,zH=pO|z1,zI=qK|zB,zJ=qM|z0,zK=qP|zA,zL=qQ|vD,zM=z4|z5,zN=z7|zC,zO=z9|zE;u32 f0=B(pD|pN|zC|zD),f1=B(qD|rT|z3|zO),f2=B(qN|~uD|zF|zN),f3=B(pM|~vD|z0|z3|z8|zH),f4=B(pP|qN|uD|vA|zG|zH),f5=B(pM|pQ|qL|qP|z7|zB|zF),f6=B(qL|zL|zO),f7=B(pP|zA|zD|zJ),f8=B(qO|vA|z1|zL|zM),f9=B(uA|z9|zJ|zK),fA=B(z4|zD|zK),fB=B(vA|z9|zB|zC),fC=B(~uI|z2|zA|zE),fD=B(~vI|zI|zN),fE=B(pQ|uA|uD|vI|z2|zM),fF=B(qO|uI|z8|zG|zI);M16(0x55739ddcu,0x7287b8c9u,0x55ec37e9u,0x721812fcu,0x54d36383u,0x73274696u,0x56adcb57u,0x7159ee42u,0x1db8d0d5u,0x3a4cf5c0u,0x8b92e7d1u,0xac66c2c4u,0x9a8fb3b2u,0xbd7b96a7u,0xd0a9744bu,0xf75d515eu)
G(0x10u)u32 z0=uA|vD,z1=uD|vA,z2=vI|rT,z3=pQ|vK,z4=qQ|uK,z5=uI|uN,z6=uL|uM,z7=vL|vM,z8=pN|qO,z9=pO|qN,zA=uI|z4,zB=uO|vN,zC=vO|z5,zD=z0|z2,zE=pM|z8,zF=pP|z1,zG=pP|z6,zH=qM|z9,zI=qP|z3,zJ=qP|zA,zK=uA|uD,zL=uK|z6,zM=uP|z1,zN=vA|vD,zO=vK|z7,zP=z0|zC,zQ=zB|zO;u32 f0=B(qL|qQ|uI|~vK|zF|zH),f1=B(pL|pQ|qP|~uK|zD|zE),f2=B(~vL|z0|zH|zJ),f3=B(~uL|z2|z3|zE|zF),f4=B(pP|vL|~uM|z8|zA|zK),f5=B(uL|~vM|z2|z9|zI|zN),f6=B(qO|~vN|z1|z7|zJ),f7=B(pO|~uN|z3|zD|zG),f8=B(vI|vN|~vO|z4|zG|zN),f9=B(~uO|rT|z5|z7|zI|zK),fA=B(uL|vM|~uP|z3|zP),fB=B(uM|vL|~vP|z1|z2|z4|zB),fC=B(vI|~uQ|zM|zQ),fD=B(vP|~vQ|rT|zL|zP),fE=B(uQ|zC|zL|zM),fF=B(vP|vQ|zD|zQ);M16(0x44e4fbb9u,0x6310deacu,0x1ede941cu,0x392ab109u,0x8d5e6e43u,0xaaaa4b56u,0x9716a096u,0xb0e28583u,0x84731829u,0xa3873d3cu,0xcaa40668u,0xed50237du,0x570a3aeau,0x70fe1fffu,0x1ef733afu,0x390316bau)
G(0x20u)u32 z0=pI|qK,z1=pK|qI,z2=pL|qQ,z3=pM|pP,z4=pN|rT,z5=pO|~qA,z6=pQ|qL,z7=qM|qP,z8=qO|~pA,z9=qN|z0,zA=qN|z1,zB=z0|z4,zC=z2|z3,zD=z5|z7,zE=pD|z8,zF=uA|uK,zG=uD|vL,zH=uD|z3,zI=uM|vI,zJ=vD|z2,zK=vN|vP,zL=vO|vQ,zM=rT|zF,zN=z1|z4,zO=z6|z9,zP=zG|zK,zQ=zI|zL,zR=zM|zQ;u32 f0=B(uI|uO|uQ|vA|vK|vM|zP),f1=B(uL|uN|uP|vD|zR),f2=B(zP|zR),f3=B(qD|z5|zA|zC),f4=B(z6|z7|zB|zE),f5=B(pN|qD|z1|z6|zD),f6=B(rT|z9|zC|zE),f7=B(~vD|zD|zO),f8=B(~uD|z8|zC|zN),f9=B(pL|pQ|vD|z7|z8|zA),fA=B(qL|qQ|z5|zB|zH),fB=B(z8|zH|zO),fC=B(zD|zJ|zN),fD=B(pM|pO|qP|uD|~pA|z6|zA),fE=B(pP|qM|qO|~qA|zB|zJ);M15(0x8d0d2125u,0xaaf90430u,0xd8587470u,0x5c8fb69du,0x7b7b9388u,0xc264feb2u,0xe590dba7u,0xc2fb5487u,0xe50f7192u,0xc3c400edu,0xe43025f8u,0xc1baa839u,0xe64e8d2cu,0x8aafb3bbu,0xad5b96aeu)
G(0x40u)u32 z0=uD|rT,z1=pM|qQ,z2=pN|pO,z3=pQ|qM,z4=qN|qO,z5=pL|pP,z6=qL|qP,z7=vD|vI,z8=vD|z1,z9=pQ|vK,zA=qP|uI,zB=qQ|uK,zC=vL|z7,zD=~pA|z0,zE=~qA|z0,zF=z3|z6,zG=pK|z2,zH=pP|vM,zI=pP|z4,zJ=qK|z4,zK=uL|uM,zL=vI|z3,zM=~pA|z8,zN=~pA|z9,zO=~qA|z8,zP=~qA|zC,zQ=zA|zK;u32 f0=B(pK|pO|qI|qN|z5|zO),f1=B(pI|pN|qK|qO|zD|zF),f2=B(~vI|z5|zJ|zM),f3=B(~uI|zE|zF|zG),f4=B(uI|z6|zJ|zO),f5=B(z5|zD|zG|zL),f6=B(~pA|~uK|z4|z7|zF),f7=B(uI|~vK|z1|z2|z5|zE),f8=B(uD|vK|~qA|~vL|zI|zL),f9=B(uK|~uL|rT|z2|zA|zM),fA=B(qP|~uM|z2|z9|zP),fB=B(uI|uL|~vM|zB|zD|zI),fC=B(pO|~vN|zC|zH|zN),fD=B(qO|~uN|zB|zE|zQ),fE=B(uD|vN|~uO|zN|zQ),fF=B(uN|~vO|rT|zB|zH|zP);M16(0x1c8584bfu,0x3b71a1aau,0x0d98d0dcu,0x2a6cf5c9u,0x47be1725u,0x604a3230u,0xd3f398d7u,0xf407bdc2u,0x89c9f772u,0xae3dd267u,0x1a490d2du,0x3dbd2838u,0x0001c3f8u,0x27f5e6edu,0x13647b47u,0x34905e52u)
G(0x80u)u32 z0=uM|vK,z1=vL|vN,z2=pQ|rT,z3=uD|~qA,z4=uI|z1,z5=uK|vM,z6=uL|uN,z7=uO|z0,z8=vD|~pA,z9=pA|pO,zA=pI|pK,zB=pL|qA,zC=pM|pP,zD=qI|qK,zE=qL|z9,zF=qM|qP,zG=qO|zB,zH=qQ|zF,zI=uP|rT,zJ=vI|z6,zK=vO|z4,zL=z2|zC,zM=pN|zD,zN=qN|zA,zO=uQ|z3,zP=vP|z7,zQ=vQ|z8,zR=z3|zJ,zS=z5|zK,zT=z7|zI,zU=zE|zH,zV=zG|zL;u32 f0=B(qQ|uO|~vP|z5|zR),f1=B(~uP|z0|z2|z8|zK),f2=B(vP|~vQ|z8|zS),f3=B(~uQ|zR|zT),f4=B(zJ|zP|zQ),f5=B(zI|zO|zS),f6=B(uP|vI|vO|z1|z5|zQ),f7=B(uI|rT|z6|zO|zP),f8=B(uQ|vD|~qA|z4|zT),f9=B(pD|zN|zU),fA=B(qD|zM|zV),fB=B(~uD|zM|zU),fC=B(~vD|zN|zV),fD=B(pN|uD|zA|zG|zH),fE=B(qN|vD|zD|zE|zL);M15(0x5db36506u,0x7a474013u,0xc01d5984u,0xe7e97c91u,0x89e050c1u,0xae1475d4u,0x1a1a424bu,0x3dee675eu,0x4f4f171eu,0x9eeb482fu,0xb91f6d3au,0x9e74e21au,0xb980c70fu,0x9f4bb670u,0xb8bf9365u)
G(0x100u)u32 z0=qN|rT,z1=pN|qO,z2=pQ|uD,z3=qQ|vD,z4=pA|pO,z5=pL|pP,z6=qL|qP,z7=qM|z0,z8=pM|qA,z9=pI|pK,zA=pP|z1,zB=qI|qK,zC=z2|z5,zD=z3|z6,zE=pK|z7,zF=pM|vI,zG=pN|z9,zH=pO|z8,zI=pQ|vD,zJ=qA|uI,zK=qK|z1,zL=qO|z7,zM=qP|z2,zN=qQ|uD,zO=uI|vK,zP=uK|vI,zQ=z3|zA,zR=zB|zL;u32 f0=B(qL|z8|zB|zQ),f1=B(pL|z4|z7|z9|zM),f2=B(zD|zG|zH),f3=B(pA|zC|zR),f4=B(pM|z4|zC|zG),f5=B(qA|zD|zR),f6=B(~uI|z8|zC|zK),f7=B(~vI|z4|zD|zE),f8=B(pA|z2|z6|zF|zK),f9=B(pO|z3|z5|zE|zJ),fA=B(qM|~uK|z1|z6|zJ|zN),fB=B(~vK|z0|z4|z5|zF|zI),fC=B(pA|qM|~vL|zO|zQ),fD=B(~uL|z0|zH|zM|zP),fE=B(qN|qP|vL|~uM|z4|zN|zO),fF=B(qA|uL|~vM|rT|zA|zI|zP);M16(0x9d351ea4u,0xbac13bb1u,0xd6200526u,0xf1d42033u,0x400a3222u,0x67fe1737u,0x51176641u,0x76e34354u,0x1b31a1b8u,0x3cc584adu,0x8f7c2e4au,0xa8880b5fu,0xd54641efu,0xf2b264fau,0x46c6bbb0u,0x61329ea5u)
G(0x200u)u32 z0=pA|rT,z1=uD|vL,z2=uM|vK,z3=uK|vM,z4=uL|vD,z5=uN|vI,z6=qA|qQ,z7=uI|vN,z8=uO|z2,z9=uP|z0,zA=vO|z1,zB=pA|pQ,zC=pO|pP,zD=pQ|z0,zE=qA|uQ,zF=qO|qP,zG=vI|z4,zH=vP|z8,zI=vQ|z5,zJ=rT|z6,zK=z2|z5,zL=z3|z7,zM=z3|zA,zN=z8|z9;u32 f0=B(uI|vK|vM|~uN|z1|z6|zC),f1=B(uK|uM|~vN|zD|zF|zG),f2=B(qP|~uO|z4|z6|zK),f3=B(pP|~vO|z1|zD|zL),f4=B(uO|~vP|z4|zB|zL),f5=B(~uP|zA|zJ|zK),f6=B(qA|vP|~uQ|z5|zM),f7=B(~vQ|z4|z7|zN),f8=B(uD|uL|z7|zE|zH),f9=B(vD|vL|vO|z3|z9|zI),fA=B(uI|uN|uP|zE|zM),fB=B(vN|vQ|z0|zG|zH),fC=B(z1|zI|zN),fD=B(pL|pM|qI|qK|qN|~uD|zB|zC),fE=B(pI|pK|pN|qL|qM|~vD|zF|zJ);M15(0x5c8e7565u,0x7b7a5070u,0x4febcddau,0x681fe8cfu,0x013cd39bu,0x26c8f68eu,0x9c92ef19u,0xbb66ca0cu,0xd56fe65cu,0xf29bc349u,0x4695f4d6u,0x6161d1c3u,0x13c0a183u,0x009faa35u,0x276b8f20u)
G(0x400u)u32 z0=pN|rT,z1=pA|qQ,z2=pM|pQ,z3=pO|z0,z4=qN|qO,z5=pL|pP,z6=qL|qP,z7=pI|pK,z8=qA|qM,z9=qA|z2,zA=qI|qK,zB=qM|z1,zC=uD|z4,zD=vD|z3,zE=pA|z2,zF=pK|zD,zG=pL|qP,zH=pM|uD,zI=pO|qN,zJ=pP|qL,zK=pQ|vD,zL=qK|zC,zM=qO|z0,zN=qQ|z8,zO=uI|z9,zP=vI|zB,zQ=z1|zH,zR=z7|zI,zS=z7|zJ,zT=z8|zK,zU=zA|zG,zV=zA|zM;u32 f0=B(z9|zC|zS),f1=B(zB|zD|zU),f2=B(z4|zT|zU),f3=B(z3|zQ|zS),f4=B(z5|zR|zT),f5=B(z6|zQ|zV),f6=B(uD|z6|zB|zR),f7=B(vD|z5|z9|zV),f8=B(~uI|z6|zL|zN),f9=B(~vI|z5|zE|zF),fA=B(z5|zL|zP),fB=B(z6|zF|zO),fC=B(~uK|z5|zC|zO),fD=B(~vK|z6|zD|zP),fE=B(qP|uI|vD|vK|~uL|z4|zE),fF=B(pP|uD|uK|vI|~vL|z3|zN);M16(0x01a0fe5fu,0x2654db4au,0x03de568bu,0x242a739eu,0x48cb4d09u,0x6f3f681cu,0xdee17a0du,0xf9155f18u,0xcffc2e6eu,0xe8080b7bu,0x85dae997u,0xa22ecc82u,0x11976665u,0x36634370u,0x4bad09c0u,0x6c592cd5u)
G(0x800u)u32 z0=uD|uL,z1=pA|rT,z2=vD|vL,z3=vK|vM,z4=uK|uM,z5=vI|vN,z6=qA|z0,z7=uI|uN,z8=uO|z3,z9=qQ|z2,zA=uQ|z1,zB=vO|z4,zC=pO|pQ,zD=pQ|z3,zE=qO|uK,zF=uI|vK,zG=uP|z8,zH=vI|z9,zI=vP|z5,zJ=z1|z7,zK=z5|z6,zL=zA|zI,zM=zC|zF,zN=zE|zH;u32 f0=B(pA|pN|pP|~vM|z0|zM),f1=B(qA|qN|qP|~uM|rT|zN),f2=B(qP|uM|~vN|z6|zM),f3=B(pP|vM|~uN|z1|zN),f4=B(pP|qA|~uO|z2|z5|zD),f5=B(qP|qQ|~vO|z0|z4|zJ),f6=B(pA|uO|~uP|z4|z7|z9),f7=B(vO|~vP|rT|zD|zK),f8=B(uP|~vQ|zB|zK),f9=B(vP|~uQ|z2|z8|zJ),fA=B(qA|uD|vL|vQ|z7|zG),fB=B(uL|vD|zB|zL),fC=B(uI|vN|vP|vQ|z6|zB),fD=B(uN|vI|z2|zA|zG),fE=B(z0|z8|zL);M15(0xd82df39fu,0xffd9d68au,0xc2653d4au,0xe591185fu,0xd10085f5u,0xf6f4a0e0u,0x9fd79bb4u,0xb823bea1u,0x0279a736u,0x258d8223u,0x4b84ae73u,0x6c708b66u,0xd87ebcf9u,0xff8a99ecu,0x8d2be9acu)
G(0x1000u)u32 z0=qN|rT,z1=pA|qQ,z2=pM|pQ,z3=pN|qO,z4=pO|z0,z5=pL|pP,z6=qL|qP,z7=pI|pK,z8=qA|qM,z9=qA|z2,zA=qI|qK,zB=qM|z1,zC=~pD|z3,zD=~qD|z4,zE=pA|z2,zF=pK|zC,zG=pL|qP,zH=pM|~pD,zI=pN|pO,zJ=pP|qL,zK=pQ|~qD,zL=qK|zD,zM=qO|z0,zN=qQ|z8,zO=uI|zB,zP=vI|z9,zQ=z1|zH,zR=z7|zG,zS=z7|zM,zT=z8|zK,zU=zA|zI,zV=zA|zJ;u32 f0=B(z9|zC|zV),f1=B(zB|zD|zR),f2=B(z3|zR|zT),f3=B(z4|zQ|zV),f4=B(z5|zT|zU),f5=B(z6|zQ|zS),f6=B(~pD|z6|zB|zU),f7=B(~qD|z5|z9|zS),f8=B(~vI|z6|zF|zN),f9=B(~uI|z5|zE|zL),fA=B(z5|zF|zO),fB=B(z6|zL|zP),fC=B(~vK|z5|zC|zP),fD=B(~uK|z6|zD|zO),fE=B(qP|uK|vI|~qD|~uL|z3|zE),fF=B(pP|uI|vK|~pD|~vL|z4|zN);M16(0x013f546au,0x26cb717fu,0x0341fcbeu,0x24b5d9abu,0x4854e73cu,0x6fa0c229u,0xde7ed038u,0xf98af52du,0xcf63845bu,0xe897a14eu,0x854543a2u,0xa2b166b7u,0x1108cc50u,0x36fce945u,0x4b32a3f5u,0x6cc686e0u)
G(0x2000u)u32 z0=uL|~pD,z1=pA|rT,z2=uK|vM,z3=vL|~qD,z4=uI|uN,z5=uM|vK,z6=qA|z0,z7=uO|vN,z8=qQ|z3,z9=uQ|z1,zA=vI|z5,zB=vO|z4,zC=z2|z3,zD=pO|pQ,zE=qO|uI,zF=uK|vI,zG=uP|z7,zH=vK|z8,zI=vP|z9,zJ=z5|zB,zK=zD|zF,zL=zE|zH;u32 f0=B(pA|pP|qN|~vM|z0|zK),f1=B(pN|qA|qP|~uM|rT|zL),f2=B(qP|uM|~uN|z6|zK),f3=B(pP|vM|~vN|z1|zL),f4=B(pP|pQ|qA|~uO|z4|zC),f5=B(qP|qQ|vN|~vO|z0|z1|zA),f6=B(pA|~uP|z7|z8|zA),f7=B(pQ|~vP|rT|z2|z6|zB),f8=B(uP|~vQ|z6|zJ),f9=B(vI|vP|~uQ|z1|z7|zC),fA=B(qA|vI|vL|vQ|~pD|z2|zG),fB=B(uL|~qD|zI|zJ),fC=B(uN|vO|vP|vQ|z6|zA),fD=B(uI|z9|zC|zG),fE=B(uO|z0|z2|z4|zI);M15(0xd8b259aau,0xff467cbfu,0xc2fa977fu,0xe50eb26au,0xd19f2fc0u,0xf66b0ad5u,0x9f483181u,0xb8bc1494u,0x02e60d03u,0x25122816u,0x4b1b0446u,0x6cef2153u,0xd8e116ccu,0xff1533d9u,0x8db44399u)
G(0x4000u)u32 z0=qN|rT,z1=pD|qQ,z2=pN|pO,z3=pQ|qD,z4=pK|qO,z5=pL|qP,z6=pM|z0,z7=pP|qL,z8=pA|qM,z9=qA|z1,zA=pI|z4,zB=qI|qK,zC=qP|z2,zD=z3|z6,zE=pA|uI,zF=pD|pQ,zG=pN|zA,zH=pO|zB,zI=pP|qO,zJ=qA|uI,zK=qD|qQ,zL=qK|z2,zM=qM|vI,zN=uK|vI,zO=vK|zJ,zP=z1|z8,zQ=z3|z8,zR=z4|zD,zS=z5|z9;u32 f0=B(qL|zB|zC|zQ),f1=B(pL|pP|z6|z9|zA),f2=B(z7|zG|zQ),f3=B(z6|zH|zS),f4=B(qM|zG|zS),f5=B(pA|z7|zD|zH),f6=B(~uI|z5|zL|zP),f7=B(qA|~vI|z7|zR),f8=B(z7|z9|zL|zM),f9=B(z5|zE|zR),fA=B(pM|~uK|z2|z7|zE|zF),fB=B(qA|qO|~vK|z0|z5|zK|zM),fC=B(pM|~vL|z3|zC|zO),fD=B(~uL|z0|zI|zN|zP),fE=B(qN|vL|~vM|zF|zI|zO),fF=B(pA|uL|~uM|rT|zC|zK|zN);M16(0x027ea8d4u,0x258a8dc1u,0x496bb356u,0x6e9f9643u,0xdf418452u,0xf8b5a147u,0xce5cd031u,0xe9a8f524u,0x847a17c8u,0xa38e32ddu,0x1037983au,0x37c3bd2fu,0x4a0df79fu,0x6df9d28au,0xd98d0dc0u,0xfe7928d5u)
G(0x8000u)u32 z0=qA|rT,z1=pA|pD,z2=vK|vM,z3=qD|uL,z4=uK|uM,z5=uN|vI,z6=uI|vN,z7=uO|vL,z8=vO|z2,z9=pQ|z1,zA=qQ|z0,zB=uQ|z0,zC=z4|z7,zD=pD|vL,zE=pO|pP,zF=qO|qP,zG=uP|z1,zH=vI|z3,zI=vP|z5,zJ=z2|z5,zK=z3|z6,zL=z8|zB,zM=z9|zF,zN=zA|zE;u32 f0=B(uI|uM|vK|vL|~uN|zM),f1=B(uK|vM|~vN|zH|zN),f2=B(pA|pP|pQ|~vO|z3|zJ),f3=B(qP|~uO|z4|z6|zA|zD),f4=B(qA|qQ|vO|~uP|z4|zK),f5=B(~vP|rT|z7|z9|zJ),f6=B(~vQ|z5|zC|zG),f7=B(vP|~uQ|z0|z8|zK),f8=B(uL|vQ|z6|z8|zG),f9=B(qD|zB|zC|zI),fA=B(uI|uN|vP|vQ|z1|zC),fB=B(uP|vN|zH|zL),fC=B(zD|zI|zL),fD=B(pL|pM|pN|qI|qK|zM),fE=B(pI|pK|qD|qL|qM|qN|zN);M15(0xc3c5c315u,0xe431e600u,0xd0a07baau,0xf7545ebfu,0x9e7765ebu,0xb98340feu,0x03d95969u,0x242d7c7cu,0x4a24502cu,0x6dd07539u,0xd9de42a6u,0xfe2a67b3u,0x8c8b17f3u,0x4b151b82u,0x6ce13e97u)
G(0x10000u)u32 z0=pD|rT,z1=pA|pQ,z2=pM|qQ,z3=pN|pO,z4=qN|qO,z5=pL|qP,z6=pP|qA,z7=qD|vI,z8=qD|z2,z9=qM|z0,zA=qP|uI,zB=qQ|vK,zC=uL|z7,zD=pA|pP,zE=pD|uK,zF=pK|z3,zG=pP|z1,zH=pQ|qA,zI=qK|qL,zJ=qM|z3,zK=uI|z0,zL=uK|zC,zM=uM|vL,zN=z1|z5,zO=z4|z9,zP=z8|zF,zQ=zA|zM;u32 f0=B(pN|qI|qO|z6|z8|zI),f1=B(pI|pK|pO|qN|z9|zN),f2=B(qL|~vI|zD|zP),f3=B(qK|~uI|z5|zH|zO),f4=B(qA|uI|z5|zP),f5=B(vI|zG|zI|zO),f6=B(~vK|z7|zJ|zN),f7=B(qL|~uK|z2|z4|z6|zK),f8=B(pQ|vI|~uL|z6|zE|zJ),f9=B(pA|vK|~vL|rT|z4|z8|zA),fA=B(qP|~uM|z4|zH|zL),fB=B(vL|~vM|z3|zB|zD|zK),fC=B(qO|vM|~uN|zG|zL),fD=B(pO|qA|~vN|z0|zB|zQ),fE=B(uN|~vO|z1|zE|zQ),fF=B(vM|vN|~uO|rT|z6|zB|zC);M16(0xdd3f2c86u,0xfacb0993u,0xcc2278e5u,0xebd65df0u,0x8604bf1cu,0xa1f09a09u,0x124930eeu,0x35bd15fbu,0x48735f4bu,0x6f877a5eu,0xdbf3a514u,0xfc078001u,0xc1bb6bc1u,0xe64f4ed4u,0xd2ded37eu,0xf52af66bu)
G(0x20000u)u32 z0=pD|rT,z1=pA|qD,z2=uK|uM,z3=uL|uN,z4=qA|vO,z5=uI|z3,z6=vK|vM,z7=vL|vN,z8=pK|pO,z9=pL|pP,zA=pM|pN,zB=pQ|qM,zC=qK|qO,zD=qL|qP,zE=qN|z0,zF=qQ|zA,zG=uO|z1,zH=vI|z7,zI=z2|z4,zJ=zB|zE,zK=pA|zJ,zL=qA|qD,zM=uP|uQ,zN=rT|z5,zO=z0|zI,zP=z5|z6,zQ=z8|zD,zR=z9|zC,zS=zF|zL;u32 f0=B(pD|qQ|~vP|z4|z6|zH),f1=B(pQ|~uP|z2|zG|zN),f2=B(vP|~vQ|zG|zP),f3=B(uP|~uQ|zH|zO),f4=B(vO|vP|vQ|z1|z2|zH),f5=B(qA|uO|z0|zM|zP),f6=B(uP|vI|vQ|z3|z6|zG),f7=B(uI|uQ|vP|z7|zO),f8=B(qD|zI|zM|zN),f9=B(pI|zQ|zS),fA=B(qI|zK|zR),fB=B(~uI|z1|zC|zD|zF),fC=B(qA|~vI|z8|z9|zJ),fD=B(vI|zR|zS),fE=B(uI|zK|zQ);M15(0x9c09cd3fu,0xbbfde82au,0x01a7f1bdu,0x2653d4a8u,0x485af8f8u,0x6faeddedu,0xdba0ea72u,0xfc54cf67u,0x8ef5bf27u,0x962a3704u,0xb1de1211u,0x87376367u,0xa0c34672u,0xcd11a49eu,0xeae5818bu)
G(0x40000u)u32 z0=pA|qD,z1=pD|qA,z2=vI|rT,z3=pQ|vK,z4=qQ|uK,z5=uI|vN,z6=uL|vM,z7=uM|vL,z8=pN|qO,z9=pO|qN,zA=uI|z3,zB=uN|vO,zC=uO|z5,zD=z1|z2,zE=pA|pD,zF=pM|z9,zG=pP|z0,zH=pP|z7,zI=qA|qD,zJ=qM|z8,zK=qP|z4,zL=qP|zA,zM=uK|z6,zN=uP|z0,zO=vK|z7,zP=z1|zC,zQ=zB|zM;u32 f0=B(pL|pQ|uI|~uK|zG|zJ),f1=B(qL|qP|qQ|~vK|zD|zF),f2=B(~uL|z1|zJ|zL),f3=B(~vL|z2|z4|zF|zG),f4=B(pP|uL|~uM|z9|zA|zI),f5=B(vL|~vM|z2|z8|zE|zK),f6=B(pO|~uN|z0|z6|zL),f7=B(qO|~vN|z4|zD|zH),f8=B(uN|vI|~uO|z3|zE|zH),f9=B(~vO|rT|z5|z6|zI|zK),fA=B(vL|vM|~uP|z4|zP),fB=B(uL|uM|~vP|z0|z2|z3|zB),fC=B(vI|~vQ|zN|zQ),fD=B(vP|~uQ|rT|zO|zP),fE=B(vQ|zC|zN|zO),fF=B(uQ|vP|zD|zQ);M16(0x595c2b6cu,0x7ea80e79u,0x036644c9u,0x249261dcu,0x90e6be96u,0xb7129b83u,0x8aae7043u,0xad5a5556u,0x99cbc8fcu,0xbe3fede9u,0xd71cd6bdu,0xf0e8f3a8u,0x4ab2ea3fu,0x6d46cf2au,0x034fe37au,0x24bbc66fu)
G(0x80000u)u32 z0=qD|rT,z1=pD|qA,z2=pN|qO,z3=pO|qN,z4=pQ|vI,z5=qQ|uI,z6=pA|qP,z7=pL|pP,z8=pM|z4,z9=qA|z0,zA=qM|z5,zB=uK|uL,zC=vK|vL,zD=pA|qD,zE=pD|z6,zF=pK|z3,zG=pP|z2,zH=qK|z2,zI=qP|z1,zJ=uM|uO,zK=uN|vP,zL=uQ|vI,zM=z0|z6,zN=z1|zC,zO=z3|z8,zP=z4|zB,zQ=zJ|zL;u32 f0=B(uI|vM|vO|vQ|zB|zD|zK),f1=B(uP|vN|rT|zN|zQ),f2=B(uL|vK|z9|zK|zQ),f3=B(pM|pQ|~uI|z1|z7|zH),f4=B(qL|qM|qQ|~vI|zF|zM),f5=B(qL|z8|zE|zH),f6=B(z7|z9|zA|zF),f7=B(qL|~uK|z2|zA|zI),f8=B(pA|~vK|z0|z7|zO),f9=B(vK|~vL|zA|zD|zG),fA=B(uK|~uL|rT|zI|zO),fB=B(~uM|z3|z5|zC|zE),fC=B(~vM|z9|zG|zP),fD=B(pO|pP|vM|~uN|z5|zN),fE=B(qO|uM|~vN|zM|zP);M15(0x90b5f1f0u,0xb741d4e5u,0xc5e0a4a5u,0x111d5463u,0x36e97176u,0x5b3b939au,0x7ccfb68fu,0xcf761c68u,0xe882397du,0x954c73cdu,0xb2b856d8u,0x06cc8992u,0x2138ac87u,0x1c844747u,0x3b706252u)
G(0x100000u)u32 z0=pA|rT,z1=uM|vK,z2=pD|qA,z3=uK|vM,z4=uN|vI,z5=qD|uL,z6=uI|vN,z7=uO|z1,z8=vL|vO,z9=uP|z0,zA=z2|z8,zB=pD|vL,zC=pL|pP,zD=pM|pQ,zE=pN|pO,zF=pQ|z3,zG=qD|qN,zH=qL|qP,zI=qM|qQ,zJ=qO|zC,zK=qQ|z1,zL=vP|z7,zM=vQ|z4,zN=~pI|zI,zO=~qI|zD,zP=z3|zA,zQ=z4|zK,zR=z5|z6,zS=z7|z9,zT=zE|zH,zU=zG|zJ;u32 f0=B(qA|qP|~uO|z5|zQ),f1=B(pP|~vO|z0|z6|zB|zF),f2=B(pA|uO|~vP|zF|zR),f3=B(~uP|rT|zA|zQ),f4=B(vP|~uQ|z4|zP),f5=B(~vQ|zR|zS),f6=B(uL|uQ|z2|z6|zL),f7=B(qD|z3|z8|z9|zM),f8=B(uI|uN|uP|uQ|zP),f9=B(vI|vN|vQ|z0|z5|zL),fA=B(zB|zM|zS),fB=B(pK|z2|zO|zT),fC=B(qK|z0|zN|zU),fD=B(pA|pD|~vK|zN|zT),fE=B(qA|~uK|rT|zO|zU);M15(0x0fe1fff8u,0x2815daedu,0x4136e1b9u,0x66c2c4acu,0xdc98dd3bu,0xfb6cf82eu,0x9565d47eu,0xb291f16bu,0x069fc6f4u,0x216be3e1u,0x53ca93a1u,0x4a26c7f9u,0x6dd2e2ecu,0xde6b480bu,0xf99f6d1eu)
G(0x200000u)u32 z0=pA|pD,z1=qA|qD,z2=~qI|rT,z3=pQ|vK,z4=qQ|uK,z5=uL|uM,z6=vL|vM,z7=uN|uO,z8=vN|vO,z9=pP|~pI,zA=uK|z5,zB=vK|z6,zC=~pI|z8,zD=z0|z7,zE=z1|z2,zF=pA|qD,zG=pD|qA,zH=pN|pO,zI=qN|qO,zJ=qP|z3,zK=qP|z4,zL=uL|z3,zM=uP|zB,zN=vP|zA,zO=vQ|zE,zP=z1|zC,zQ=z4|z9;u32 f0=B(qM|~vL|z1|zH|zQ),f1=B(pM|~uL|z0|z2|zI|zJ),f2=B(vL|~pI|~uM|zG|zI|zK),f3=B(pP|~vM|z2|zF|zH|zL),f4=B(qO|~uN|z0|z6|zQ),f5=B(pO|~vN|z5|zE|zJ),f6=B(uN|~qI|~vO|z5|zF|zK),f7=B(vN|~uO|rT|z3|z6|z9|zG),f8=B(vM|~vP|zL|zP),f9=B(uM|vL|~uP|z2|z4|zD),fA=B(vP|~qI|~uQ|zB|zD),fB=B(uP|~vQ|rT|zA|zP),fC=B(uQ|z0|zC|zN),fD=B(z7|zM|zO),fE=B(uQ|~pI|zD|zM),fF=B(z8|zN|zO);M16(0x845127aeu,0xa3a502bbu,0x17d1ddf1u,0x3025f8e4u,0x0d991324u,0x2a6d3631u,0x1efcab9bu,0x39088e8eu,0x502bb5dau,0x77df90cfu,0xcd858958u,0xea71ac4du,0x8478801du,0xa38ca508u,0x17829297u,0x3076b782u)
G(0x400000u)u32 z0=pD|qA,z1=pA|qD,z2=pI|rT,z3=pQ|vK,z4=qQ|uK,z5=uM|vL,z6=pN|pO,z7=qI|qP,z8=qN|qO,z9=uL|vM,zA=uN|z0,zB=z2|z3,zC=pA|pD,zD=pM|z8,zE=pP|qI,zF=pP|z5,zG=qA|qD,zH=qI|vN,zI=qM|z6,zJ=uK|vO,zK=uL|z4,zL=uO|zA,zM=rT|z5,zN=z1|zH,zO=z4|z7,zP=zJ|zM;u32 f0=B(uP|vQ|~qI|zA|zP),f1=B(pL|qQ|~vK|z0|zE|zI),f2=B(pQ|qL|qP|~uK|z1|z2|zD),f3=B(~uL|z1|zI|zO),f4=B(pP|~vL|z0|zB|zD),f5=B(~uM|z8|zC|zE|zK),f6=B(qP|vL|~vM|z6|zB|zG),f7=B(qO|~uN|z0|z9|zO),f8=B(pO|~vN|z1|zB|zF),f9=B(pI|uN|~vO|z4|zF|zG),fA=B(vN|~uO|rT|z3|z7|z9|zC),fB=B(vL|vM|vO|~uP|z3|zN),fC=B(uM|~vP|z2|zK|zL),fD=B(pI|uP|vK|~uQ|z9|zL),fE=B(vP|~vQ|zN|zP);M15(0x42d7c7c2u,0x944d8ff2u,0xb3b9aae7u,0xce77e057u,0xe983c542u,0x5df71a08u,0x7a033f1du,0x47bfd4ddu,0x604bf1c8u,0x54da6c62u,0x732e4977u,0x1a0d7223u,0x3df95736u,0x87a34ea1u,0xa0576bb4u)
G(0x800000u)u32 z0=pA|rT,z1=pD|uL,z2=pI|uM,z3=pQ|~qK,z4=qD|vL,z5=qQ|~pK,z6=qI|vM,z7=qA|vN,z8=uK|vO,z9=uN|uO,zA=vQ|z0,zB=z1|z2,zC=z4|z5,zD=pA|z3,zE=pD|qI,zF=pI|qA,zG=pN|pO,zH=pP|qN,zI=pP|z6,zJ=qO|zH,zK=qP|zB,zL=qP|zG,zM=uP|z8,zN=vK|vP,zO=z1|z3,zP=z6|z9;u32 f0=B(uM|uQ|vL|z7|zE|zM),f1=B(pI|qD|uL|vM|z9|zA|zN),f2=B(qA|uQ|z1|zN|zP),f3=B(vN|z2|z4|zA|zM),f4=B(uN|vP|z8|zA|zB),f5=B(pM|qD|~uL|z3|zF|zL),f6=B(qM|~vL|z0|z5|zE|zJ),f7=B(~vM|zF|zJ|zO),f8=B(qI|~uM|z0|zC|zL),f9=B(qO|~uN|zD|zK),fA=B(pO|qA|~vN|rT|zC|zI),fB=B(uN|~vO|z4|zD|zI),fC=B(~uO|rT|z5|z7|zK),fD=B(vO|~uP|z2|z7|zC),fE=B(~vP|z0|zO|zP);M15(0xce5e47e4u,0xe9aa62f1u,0x5da4556eu,0x7a50707bu,0x08f1003bu,0x5a3a6fa5u,0x7dce4ab0u,0xc9ba95fau,0xee4eb0efu,0xd3f25b2fu,0xf4067e3au,0xc097e390u,0xe763c685u,0x8e40fdd1u,0xa9b4d8c4u)
G(0x1000000u)u32 z0=qA|qI,z1=pA|pD,z2=qD|rT,z3=pI|uM,z4=pK|pQ,z5=qK|qQ,z6=uL|uN,z7=vM|vO,z8=~qK|z7,z9=pD|z0,zA=uO|~pK,zB=vL|vN,zC=vP|z6,zD=~pL|z4,zE=~qL|z5,zF=z0|z2,zG=z8|zB,zH=pI|zG,zI=pO|rT,zJ=pP|z3,zK=qD|qO,zL=qI|z1,zM=qP|vM,zN=uM|zA,zO=uQ|zC,zP=vQ|z1,zQ=zD|zK,zR=zE|zI;u32 f0=B(uP|~vQ|z6|zL|zN),f1=B(qA|vP|~uQ|z2|zH),f2=B(uP|zH|zP),f3=B(zF|zN|zO),f4=B(z3|zA|zC|zP),f5=B(uP|uQ|zF|zG),f6=B(rT|z8|z9|zO),f7=B(pA|pI|qN|qP|~vM|zQ),f8=B(pN|pP|~uM|z9|zR),f9=B(qA|~uN|zJ|zQ),fA=B(~vN|zL|zM|zR),fB=B(uN|~qL|~vO|z4|z9|zM),fC=B(pA|vN|~pL|~uO|z2|z5|zJ),fD=B(vN|vO|~vP|z1|z3|zE),fE=B(uN|uO|vM|~uP|zD|zF);M15(0x13eec153u,0x341ae446u,0x5a13c816u,0x7de7ed03u,0xc9e9da9cu,0xee1dff89u,0x9cbc8fc9u,0x9380fa5fu,0xb474df4au,0x89c8348au,0xae3c119fu,0x9aad8c35u,0xbd59a920u,0xd47a9274u,0xf38eb761u)
G(0x2000000u)u32 z0=pA|rT,z1=pK|vN,z2=qD|uN,z3=pD|pL,z4=qA|qI,z5=qI|z0,z6=qK|uO,z7=vM|vO,z8=pI|qA,z9=pI|z0,zA=qL|~pM,zB=uM|~pL,zC=uQ|z5,zD=~qL|z1,zE=~qM|z3,zF=z2|z6,zG=z7|zD,zH=pD|uP,zI=pK|z2,zJ=pP|qD,zK=pQ|z1,zL=qK|qQ,zM=qP|zE,zN=vO|z4,zO=vP|zG,zP=vQ|z8,zQ=~uQ|z9,zR=zA|zJ,zS=zB|zF;u32 f0=B(vP|~vQ|z4|zS),f1=B(zG|zH|zQ),f2=B(qD|zO|zP),f3=B(uN|z6|zB|zC|zH),f4=B(uP|zP|zS),f5=B(pD|zC|zO),f6=B(uP|~pL|z7|zC|zI),f7=B(pK|pO|pQ|~vN|z8|zM),f8=B(qO|~uN|z5|zL|zR),f9=B(~uO|z4|zK|zR),fA=B(uN|~vO|z9|zL|zM),fB=B(pA|pI|qL|qQ|~qM|~uP|zF),fC=B(~pM|~vP|rT|z3|zK|zN),fD=B(qK|uP|vN|~vQ|zE|zN),fE=B(uO|vP|zA|zI|zQ);M15(0x49d4aef6u,0x6e208be3u,0x0029a7b3u,0x27dd82a6u,0x93d3b539u,0xb427902cu,0xc686e06cu,0x1a48ced5u,0x3dbcebc0u,0x092d766au,0x2ed9537fu,0x47fa682bu,0x600e4d3eu,0xda5454a9u,0xfda071bcu)
G(0x4000000u)u32 z0=pA|qI,z1=pD|pL,z2=pK|qL,z3=pI|qA,z4=pM|qK,z5=qD|rT,z6=uO|z2,z7=uQ|z5,z8=vO|~pN,z9=qM|~qN,zA=uP|z6,zB=vN|vP,zC=rT|z1,zD=z4|z8,zE=pA|pI,zF=pD|vQ,zG=pK|z0,zH=pL|z7,zI=pQ|qM,zJ=qA|qI,zK=qK|vO,zL=qQ|~qN,zM=uN|~pM,zN=uP|zD,zO=vP|z6,zP=vQ|z1,zQ=~qM|zB,zR=z3|z4,zS=z3|zA,zT=z9|zO,zU=zC|zG,zV=zK|zQ,zW=zL|zR;u32 f0=B(zF|zM|zS),f1=B(z0|zH|zV),f2=B(z3|zP|zV),f3=B(z0|z7|zA|zM),f4=B(uO|uQ|~pM|zB|zU),f5=B(qD|qP|~pN|~uO|z0|z2|zI),f6=B(pP|~vO|zC|zW),f7=B(qD|qL|uO|~vP|zW),f8=B(~uP|z8|zI|zU),f9=B(vP|~vQ|z0|z1|zD),fA=B(~uQ|z5|z9|zS),fB=B(zE|zF|zT),fC=B(zH|zJ|zN),fD=B(zE|zN|zP),fE=B(z7|zJ|zT);M15(0x93a95decu,0xb45d78f9u,0x00534f66u,0x27a76a73u,0x55061a33u,0x1365b8bfu,0x34919daau,0x5db2a6feu,0x7a4683ebu,0xc01c9a7cu,0xe7e8bf69u,0x89e19339u,0xae15b62cu,0x1a1b81b3u,0x3defa4a6u)
G(0x8000000u)u32 z0=pK|pM,z1=pD|rT,z2=pI|pN,z3=qK|qM,z4=pL|qA,z5=qD|qL,z6=qI|qN,z7=~pO|z0,z8=z2|z3,z9=pA|vQ,zA=uQ|z1,zB=~qO|z5,zC=pA|~vQ,zD=pO|z8,zE=qA|vP,zF=qO|z0,zG=uP|z4,zH=~qP|z1,zI=~uQ|z6,zJ=rT|z2,zK=z6|z9,zL=zA|zG;u32 f0=B(pK|qI|qM|uO|~pN|zL),f1=B(pD|qQ|~pO|~uP|z3|z4|z6),f2=B(pA|pQ|~vP|z0|zB|zJ),f3=B(uP|z8|zB|zC),f4=B(vP|z1|z4|z7|zI),f5=B(pL|qD|uP|z7|zK),f6=B(qL|~qO|z8|zA|zE),f7=B(pN|qI|vP|z3|z9|zB),f8=B(pI|qN|z7|zL),f9=B(uQ|z5|z7|zE|zJ),fA=B(qA|~pP|z5|zF|zI),fB=B(pL|zC|zD|zH),fC=B(qD|uQ|~pP|z4|zD),fD=B(qL|zF|zH|zK);if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD)==0u){u32 _w=0u;C(f0,0x4f4ed4e6u)C(f1,0x4ed71e41u)C(f2,0x69233b54u)C(f3,0xd37922c3u)C(f4,0xf48d07d6u)C(f5,0x9a842b86u)C(f6,0xbd700e93u)C(f7,0x097e390cu)C(f8,0x2e8a1c19u)C(f9,0x5c2b6c59u)C(fA,0x9dae3c82u)C(fB,0xba5a1997u)C(fC,0xd45335c7u)C(fD,0xf3a710d2u)if(_w)inc_p2_s2c_hi();}}
G(0x10000000u)u32 z0=qK|qM,z1=pL|pN,z2=qA|rT,z3=qL|qN,z4=pD|qI,z5=pK|pM,z6=qO|z0,z7=pO|z1,z8=pA|z3,z9=pI|qD,zA=pP|z2,zB=qP|z2,zC=z5|z7,zD=pA|z4,zE=pD|pI,zF=qD|qI,zG=qQ|z4,zH=vQ|rT,zI=~qQ|z6,zJ=z0|zH,zK=z3|z5,zL=z6|z8;u32 f0=B(qA|qO|uQ|~qP|z9|zK),f1=B(~pP|z7|zD|zJ),f2=B(pO|~qP|z8|zF|zJ),f3=B(pP|~pQ|z4|zL),f4=B(~qQ|z9|zB|zC),f5=B(qP|~pQ|zC|zD),f6=B(z3|z9|zA|zI),f7=B(z1|zB|zE|zI),f8=B(pQ|qP|zE|zL),f9=B(qQ|zA|zC|zF),fA=B(pO|zB|zG|zK),fB=B(z1|z6|zA|zG);if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB)==0u){u32 _w=0u;C(f0,0x47a9274du)C(f1,0x605d0258u)C(f2,0x12fc7218u)C(f3,0x49fd0945u)C(f4,0x6e092c50u)C(f5,0xda071bcfu)C(f6,0xfdf33edau)C(f7,0x8f524e9au)C(f8,0x93fa128au)C(f9,0xb40e379fu)C(fA,0xc6af47dfu)C(fB,0x55555555u)if(_w)inc_p2_s2c_hi();}}
}
LOCAL_NOINLINE void r46v7_s2_pb1(u32 R,u32 ws,u32 gmask){
g_p2_s2_hit=0u;g_p2_s2_w1=0u;u32 r9=B(R>>9u),rA=B(R>>10u),rB=B(R>>11u),rC=B(R>>12u),rD=B(R>>13u),rE=B(R>>14u),rF=B(R>>15u),rG=B(R>>16u),rH=B(R>>17u),rI=B(R>>18u),rJ=B(R>>19u),rK=B(R>>20u),rL=B(R>>21u),rM=B(R>>22u),rN=B(R>>23u),rO=B(R>>24u),rP=B(R>>25u),rQ=B(R>>26u),rR=B(R>>27u),rS=B(R>>28u),rT=B(R>>29u),rU=B(R>>30u);u32 df0=rA^rU,df1=rC^rO,df2=rR^rT,df3=r9^rP,df4=rE^rI,df5=rJ^rK,df6=rB^rD,df7=rF^rL,df8=rM^rS,df9=rG^df0,df10=rH^rQ,df11=rN^rU,df12=rJ^df1,df13=rM^df6,df14=df2^df4,df15=rF^df5;u32 df16=rL^df5,df17=rO^rQ,df18=rS^df7,df19=df9^df14,df20=r9^df0,df21=rA^rN,df22=rB^rT,df23=rC^rK,df24=rE^df12,df25=rH^df2,df26=rK^df1,df27=rO^df13,df28=rQ^df8,df29=df0^df1,df30=df2^df11,df31=df3^df6;u32 df32=df3^df10,df33=df4^df16,df34=df8^df20,df35=df17^df19,df36=df22^df32;u32 w0=rI^rL^rP^df12^df13^df30;u32 w1=df4^df9^df26^df28;u32 w2=rN^df7^df13^df25^df29;u32 w3=rB^df24^df34;
u32 w4=rT^df11^df15^df27;u32 w5=rD^df29^df33;u32 w6=rM^rP^df14^df15^df21;u32 w7=rB^rG^df5^df11^df17^df18;u32 w8=df9^df16^df25;u32 w10=df11^df33^df36;u32 w13=r9^rA^df7^df10^df27;u32 w18=df15^df31^df35;u32 w20=rD^df3^df18^df19;u32 w21=rR^df10^df18^df24;u32 w22=rF^rS^df3^df26^df30;u32 w23=rC^rR^df28^df31;u32 w24=df8^df35;u32 w25=rG^rH^df3^df7^df8^df12^df21;u32 w26=df0^df23^df36;u32 w31=df10^df23^df34;u32 w0_full=((ws&1u)<<9u)|(((ws>>1u)&1u)<<11u)|(((ws>>2u)&1u)<<12u)|(((ws>>3u)&1u)<<14u)|(((ws>>4u)&1u)<<15u)|(((ws>>5u)&1u)<<16u)|(((ws>>6u)&1u)<<17u)|(((ws>>7u)&1u)<<19u)|(((ws>>8u)&1u)<<27u)|(((ws>>9u)&1u)<<28u)|(((ws>>10u)&1u)<<30u)|w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u)|(w6<<6u)|(w7<<7u)|(w8<<8u)|(w10<<10u)|(w13<<13u)|(w18<<18u)|(w20<<20u)|(w21<<21u)|(w22<<22u)|(w23<<23u)|(w24<<24u)|(w25<<25u)|(w26<<26u)|(w31<<31u);u32 pA=w10&rA,qA=(~w10)&rA,uA=w10&(~rA),vA=(~w10)&(~rA),pD=w13&rD,qD=(~w13)&rD,uD=w13&(~rD),vD=(~w13)&(~rD),pI=w18&rI,qI=(~w18)&rI,uI=w18&(~rI),vI=(~w18)&(~rI),pK=w20&rK,qK=(~w20)&rK;u32 uK=w20&(~rK),vK=(~w20)&(~rK),pL=w21&rL,qL=(~w21)&rL,uL=w21&(~rL),vL=(~w21)&(~rL),pM=w22&rM,qM=(~w22)&rM,uM=w22&(~rM),vM=(~w22)&(~rM),pN=w23&rN,qN=(~w23)&rN,uN=w23&(~rN),vN=(~w23)&(~rN);u32 pO=w24&rO,qO=(~w24)&rO,uO=w24&(~rO),vO=(~w24)&(~rO),pP=w25&rP,qP=(~w25)&rP,uP=w25&(~rP),vP=(~w25)&(~rP),pQ=w26&rQ,qQ=(~w26)&rQ,uQ=w26&(~rQ),vQ=(~w26)&(~rQ);
G(0x1u)u32 z0=uM|vP,z1=uP|vM,z2=pA|uO,z3=qA|vO,z4=uI|uK,z5=uL|vI,z6=uQ|vL,z7=vQ|~rT,z8=uN|vK,z9=vK|vN,zA=vN|z4,zB=z0|z3,zC=z1|z2,zD=qD|z5,zE=uD|uI,zF=uK|vD,zG=uN|z4,zH=uO|zE,zI=vL|z7,zJ=vO|zF,zK=vQ|z5,zL=~rT|z6,zM=z0|z2,zN=z1|z3,zO=z6|zA,zP=z7|z8;u32 f0=B(pA|pD|pI|pK|pL|pM|pN|pO|pP|pQ),f1=B(qA|qD|qI|qK|qL|qM|qN|qO|qP|qQ|rT),f2=B(vA|vM|vP|z9|zH|zL),f3=B(uA|uM|uN|uP|zJ|zK),f4=B(vI|vN|~pA|z1|zI|zJ),f5=B(uL|uQ|~qA|z0|z8|zH),f6=B(uD|zG|zL|zN),f7=B(vD|z9|zK|zM),f8=B(uD|uL|z7|zA|zB),f9=B(vD|vI|z6|z8|zC),fA=B(~pD|z5|zB|zP),fB=B(~qD|zC|zO),fC=B(pD|zG|zI|zM),fD=B(uQ|z9|zD|zN),fE=B(zC|zD|zP),fF=B(pD|zB|zO);M16(0x00000000u,0x27f42515u,0x5506fbcfu,0x72f2dedau,0xc21198a1u,0xe5e5bdb4u,0x9e9e2e3cu,0xb96a0b29u,0x00756613u,0x27814306u,0x00eacc26u,0x271ee933u,0x01d5984cu,0x2621bd59u,0x03ab3098u,0x245f158du)
G(0x2u)u32 z0=pD|~rT,z1=pA|vQ,z2=qA|uQ,z3=uL|vP,z4=uN|uO,z5=uP|vL,z6=vN|vO,z7=qD|uM,z8=pA|uQ,z9=pI|qK,zA=pK|qI,zB=qA|vQ,zC=vM|z0,zD=z1|z3,zE=z2|z5,zF=pL|z0,zG=qD|qL,zH=qD|vM,zI=uI|uK,zJ=uK|z6,zK=uN|vO,zL=uO|vI,zM=uP|z4,zN=vK|vN,zO=vK|z4,zP=vP|z6,zQ=z7|zB,zR=z8|zA,zS=z9|zF,zT=zC|zO,zU=zI|zK,zV=zL|zN;u32 f0=B(~rT|zD|zH|zU),f1=B(pD|uM|zE|zV),f2=B(zC|zE|zU),f3=B(z7|zD|zV),f4=B(~pI|z5|z8|zT),f5=B(~qI|z3|zJ|zQ),f6=B(qI|z2|z3|zT),f7=B(pI|z1|z5|z7|zJ),f8=B(pI|uM|~pK|z0|z4|zD),f9=B(qI|~qK|z6|zE|zH),fA=B(~pL|~rT|z9|zM|zQ),fB=B(pD|vM|~qL|zP|zR),fC=B(~qM|zB|zP|zS),fD=B(~pM|zG|zM|zR),fE=B(pM|uP|vO|~pN|z1|zS),fF=B(qM|uO|vP|~qN|z2|zA|zG);M16(0x48be2b1au,0x6f4a0e0fu,0xde941c1eu,0xf960390bu,0xcf89487du,0xe87d6d68u,0x85af8f84u,0xa25baa91u,0x11e20076u,0x36162563u,0x4bd86fd3u,0x6c2c4ac6u,0xd858958cu,0xffacb099u,0xc2105b59u,0xe5e47e4cu)
G(0x4u)u32 z0=pI|qN,z1=pK|pM,z2=pN|qI,z3=qD|qL,z4=pA|~rT,z5=pD|pL,z6=qK|qM,z7=pO|pP,z8=pQ|z0,z9=qO|qP,zA=qA|z0,zB=qQ|z2,zC=z1|z4,zD=z3|z6,zE=pD|qL,zF=pK|qM,zG=pL|qD,zH=pM|qK,zI=pO|qP,zJ=qO|zA,zK=uQ|z1,zL=vQ|z2,zM=rT|z7,zN=z5|zC,zO=z8|z9,zP=zB|zG,zQ=zF|zM;u32 f0=B(vP|~qO|z4|zD|zL),f1=B(uP|~pO|z5|zA|zK),f2=B(~qP|~rT|z3|zJ|zK),f3=B(pA|pO|~pP|z5|z6|zL),f4=B(~pQ|z2|zI|zN),f5=B(pP|~qQ|zD|zJ),f6=B(z4|z6|zE|zO),f7=B(qA|z1|z7|zP),f8=B(pI|pN|pQ|z7|zN),f9=B(qA|qI|qN|qQ|z9|zD),fA=B(z3|z8|zC|zI),fB=B(~vA|z9|zH|zP),fC=B(~uA|z8|zE|zQ),fD=B(uA|z5|zH|zO),fE=B(vA|z3|zB|zQ);M15(0xd175e3e6u,0xf681c6f3u,0x9fa2fda7u,0xb856d8b2u,0x020cc125u,0x25f8e430u,0x4bf1c860u,0x6c05ed75u,0xd80bdaeau,0xffffffffu,0xaaaaaaaau,0x9717636eu,0xb0e3467bu,0xcb98d5f3u,0xec6cf0e6u)
G(0x8u)u32 z0=pN|rT,z1=pI|qK,z2=pK|pO,z3=pL|pQ,z4=pM|qN,z5=pP|qL,z6=qM|qQ,z7=qO|uA,z8=qP|vA,z9=qI|z2,zA=uD|z3,zB=vD|z0,zC=z5|z6,zD=z1|z7,zE=z4|z8,zF=pK|qI,zG=pL|z6,zH=pO|z1,zI=qK|zB,zJ=qM|z0,zK=qP|zA,zL=qQ|vD,zM=z4|z5,zN=z7|zC,zO=z9|zE;u32 f0=B(pD|pN|zC|zD),f1=B(qD|rT|z3|zO),f2=B(qN|~uD|zF|zN),f3=B(pM|~vD|z0|z3|z8|zH),f4=B(pP|qN|uD|vA|zG|zH),f5=B(pM|pQ|qL|qP|z7|zB|zF),f6=B(qL|zL|zO),f7=B(pP|zA|zD|zJ),f8=B(qO|vA|z1|zL|zM),f9=B(uA|z9|zJ|zK),fA=B(z4|zD|zK),fB=B(vA|z9|zB|zC),fC=B(~uI|z2|zA|zE),fD=B(~vI|zI|zN),fE=B(pQ|uA|uD|vI|z2|zM),fF=B(qO|uI|z8|zG|zI);M16(0x55739ddcu,0x7287b8c9u,0x55ec37e9u,0x721812fcu,0x54d36383u,0x73274696u,0x56adcb57u,0x7159ee42u,0x1db8d0d5u,0x3a4cf5c0u,0x8b92e7d1u,0xac66c2c4u,0x9a8fb3b2u,0xbd7b96a7u,0xd0a9744bu,0xf75d515eu)
G(0x10u)u32 z0=uA|vD,z1=uD|vA,z2=vI|rT,z3=pQ|vK,z4=qQ|uK,z5=uI|uN,z6=uL|uM,z7=vL|vM,z8=pN|qO,z9=pO|qN,zA=uI|z4,zB=uO|vN,zC=vO|z5,zD=z0|z2,zE=pM|z8,zF=pP|z1,zG=pP|z6,zH=qM|z9,zI=qP|z3,zJ=qP|zA,zK=uA|uD,zL=uK|z6,zM=uP|z1,zN=vA|vD,zO=vK|z7,zP=z0|zC,zQ=zB|zO;u32 f0=B(qL|qQ|uI|~vK|zF|zH),f1=B(pL|pQ|qP|~uK|zD|zE),f2=B(~vL|z0|zH|zJ),f3=B(~uL|z2|z3|zE|zF),f4=B(pP|vL|~uM|z8|zA|zK),f5=B(uL|~vM|z2|z9|zI|zN),f6=B(qO|~vN|z1|z7|zJ),f7=B(pO|~uN|z3|zD|zG),f8=B(vI|vN|~vO|z4|zG|zN),f9=B(~uO|rT|z5|z7|zI|zK),fA=B(uL|vM|~uP|z3|zP),fB=B(uM|vL|~vP|z1|z2|z4|zB),fC=B(vI|~uQ|zM|zQ),fD=B(vP|~vQ|rT|zL|zP),fE=B(uQ|zC|zL|zM),fF=B(vP|vQ|zD|zQ);M16(0x44e4fbb9u,0x6310deacu,0x1ede941cu,0x392ab109u,0x8d5e6e43u,0xaaaa4b56u,0x9716a096u,0xb0e28583u,0x84731829u,0xa3873d3cu,0xcaa40668u,0xed50237du,0x570a3aeau,0x70fe1fffu,0x1ef733afu,0x390316bau)
G(0x20u)u32 z0=pI|qK,z1=pK|qI,z2=pL|qQ,z3=pM|pP,z4=pN|rT,z5=pO|~qA,z6=pQ|qL,z7=qM|qP,z8=qO|~pA,z9=qN|z0,zA=qN|z1,zB=z0|z4,zC=z2|z3,zD=z5|z7,zE=pD|z8,zF=uA|uK,zG=uD|vL,zH=uD|z3,zI=uM|vI,zJ=vD|z2,zK=vN|vP,zL=vO|vQ,zM=rT|zF,zN=z1|z4,zO=z6|z9,zP=zG|zK,zQ=zI|zL,zR=zM|zQ;u32 f0=B(uI|uO|uQ|vA|vK|vM|zP),f1=B(uL|uN|uP|vD|zR),f2=B(zP|zR),f3=B(qD|z5|zA|zC),f4=B(z6|z7|zB|zE),f5=B(pN|qD|z1|z6|zD),f6=B(rT|z9|zC|zE),f7=B(~vD|zD|zO),f8=B(~uD|z8|zC|zN),f9=B(pL|pQ|vD|z7|z8|zA),fA=B(qL|qQ|z5|zB|zH),fB=B(z8|zH|zO),fC=B(zD|zJ|zN),fD=B(pM|pO|qP|uD|~pA|z6|zA),fE=B(pP|qM|qO|~qA|zB|zJ);M15(0x8d0d2125u,0xaaf90430u,0xd8587470u,0x5c8fb69du,0x7b7b9388u,0xc264feb2u,0xe590dba7u,0xc2fb5487u,0xe50f7192u,0xc3c400edu,0xe43025f8u,0xc1baa839u,0xe64e8d2cu,0x8aafb3bbu,0xad5b96aeu)
G(0x40u)u32 z0=uD|rT,z1=pM|qQ,z2=pN|pO,z3=pQ|qM,z4=qN|qO,z5=pL|pP,z6=qL|qP,z7=vD|vI,z8=vD|z1,z9=pQ|vK,zA=qP|uI,zB=qQ|uK,zC=vL|z7,zD=~pA|z0,zE=~qA|z0,zF=z3|z6,zG=pK|z2,zH=pP|vM,zI=pP|z4,zJ=qK|z4,zK=uL|uM,zL=vI|z3,zM=~pA|z8,zN=~pA|z9,zO=~qA|z8,zP=~qA|zC,zQ=zA|zK;u32 f0=B(pK|pO|qI|qN|z5|zO),f1=B(pI|pN|qK|qO|zD|zF),f2=B(~vI|z5|zJ|zM),f3=B(~uI|zE|zF|zG),f4=B(uI|z6|zJ|zO),f5=B(z5|zD|zG|zL),f6=B(~pA|~uK|z4|z7|zF),f7=B(uI|~vK|z1|z2|z5|zE),f8=B(uD|vK|~qA|~vL|zI|zL),f9=B(uK|~uL|rT|z2|zA|zM),fA=B(qP|~uM|z2|z9|zP),fB=B(uI|uL|~vM|zB|zD|zI),fC=B(pO|~vN|zC|zH|zN),fD=B(qO|~uN|zB|zE|zQ),fE=B(uD|vN|~uO|zN|zQ),fF=B(uN|~vO|rT|zB|zH|zP);M16(0x1c8584bfu,0x3b71a1aau,0x0d98d0dcu,0x2a6cf5c9u,0x47be1725u,0x604a3230u,0xd3f398d7u,0xf407bdc2u,0x89c9f772u,0xae3dd267u,0x1a490d2du,0x3dbd2838u,0x0001c3f8u,0x27f5e6edu,0x13647b47u,0x34905e52u)
G(0x80u)u32 z0=uM|vK,z1=vL|vN,z2=pQ|rT,z3=uD|~qA,z4=uI|z1,z5=uK|vM,z6=uL|uN,z7=uO|z0,z8=vD|~pA,z9=pA|pO,zA=pI|pK,zB=pL|qA,zC=pM|pP,zD=qI|qK,zE=qL|z9,zF=qM|qP,zG=qO|zB,zH=qQ|zF,zI=uP|rT,zJ=vI|z6,zK=vO|z4,zL=z2|zC,zM=pN|zD,zN=qN|zA,zO=uQ|z3,zP=vP|z7,zQ=vQ|z8,zR=z3|zJ,zS=z5|zK,zT=z7|zI,zU=zE|zH,zV=zG|zL;u32 f0=B(qQ|uO|~vP|z5|zR),f1=B(~uP|z0|z2|z8|zK),f2=B(vP|~vQ|z8|zS),f3=B(~uQ|zR|zT),f4=B(zJ|zP|zQ),f5=B(zI|zO|zS),f6=B(uP|vI|vO|z1|z5|zQ),f7=B(uI|rT|z6|zO|zP),f8=B(uQ|vD|~qA|z4|zT),f9=B(pD|zN|zU),fA=B(qD|zM|zV),fB=B(~uD|zM|zU),fC=B(~vD|zN|zV),fD=B(pN|uD|zA|zG|zH),fE=B(qN|vD|zD|zE|zL);M15(0x5db36506u,0x7a474013u,0xc01d5984u,0xe7e97c91u,0x89e050c1u,0xae1475d4u,0x1a1a424bu,0x3dee675eu,0x4f4f171eu,0x9eeb482fu,0xb91f6d3au,0x9e74e21au,0xb980c70fu,0x9f4bb670u,0xb8bf9365u)
G(0x100u)u32 z0=qN|rT,z1=pN|qO,z2=pQ|uD,z3=qQ|vD,z4=pA|pO,z5=pL|pP,z6=qL|qP,z7=qM|z0,z8=pM|qA,z9=pI|pK,zA=pP|z1,zB=qI|qK,zC=z2|z5,zD=z3|z6,zE=pK|z7,zF=pM|vI,zG=pN|z9,zH=pO|z8,zI=pQ|vD,zJ=qA|uI,zK=qK|z1,zL=qO|z7,zM=qP|z2,zN=qQ|uD,zO=uI|vK,zP=uK|vI,zQ=z3|zA,zR=zB|zL;u32 f0=B(qL|z8|zB|zQ),f1=B(pL|z4|z7|z9|zM),f2=B(zD|zG|zH),f3=B(pA|zC|zR),f4=B(pM|z4|zC|zG),f5=B(qA|zD|zR),f6=B(~uI|z8|zC|zK),f7=B(~vI|z4|zD|zE),f8=B(pA|z2|z6|zF|zK),f9=B(pO|z3|z5|zE|zJ),fA=B(qM|~uK|z1|z6|zJ|zN),fB=B(~vK|z0|z4|z5|zF|zI),fC=B(pA|qM|~vL|zO|zQ),fD=B(~uL|z0|zH|zM|zP),fE=B(qN|qP|vL|~uM|z4|zN|zO),fF=B(qA|uL|~vM|rT|zA|zI|zP);M16(0x9d351ea4u,0xbac13bb1u,0xd6200526u,0xf1d42033u,0x400a3222u,0x67fe1737u,0x51176641u,0x76e34354u,0x1b31a1b8u,0x3cc584adu,0x8f7c2e4au,0xa8880b5fu,0xd54641efu,0xf2b264fau,0x46c6bbb0u,0x61329ea5u)
G(0x200u)u32 z0=pA|rT,z1=uD|vL,z2=uM|vK,z3=uK|vM,z4=uL|vD,z5=uN|vI,z6=qA|qQ,z7=uI|vN,z8=uO|z2,z9=uP|z0,zA=vO|z1,zB=pA|pQ,zC=pO|pP,zD=pQ|z0,zE=qA|uQ,zF=qO|qP,zG=vI|z4,zH=vP|z8,zI=vQ|z5,zJ=rT|z6,zK=z2|z5,zL=z3|z7,zM=z3|zA,zN=z8|z9;u32 f0=B(uI|vK|vM|~uN|z1|z6|zC),f1=B(uK|uM|~vN|zD|zF|zG),f2=B(qP|~uO|z4|z6|zK),f3=B(pP|~vO|z1|zD|zL),f4=B(uO|~vP|z4|zB|zL),f5=B(~uP|zA|zJ|zK),f6=B(qA|vP|~uQ|z5|zM),f7=B(~vQ|z4|z7|zN),f8=B(uD|uL|z7|zE|zH),f9=B(vD|vL|vO|z3|z9|zI),fA=B(uI|uN|uP|zE|zM),fB=B(vN|vQ|z0|zG|zH),fC=B(z1|zI|zN),fD=B(pL|pM|qI|qK|qN|~uD|zB|zC),fE=B(pI|pK|pN|qL|qM|~vD|zF|zJ);M15(0x5c8e7565u,0x7b7a5070u,0x4febcddau,0x681fe8cfu,0x013cd39bu,0x26c8f68eu,0x9c92ef19u,0xbb66ca0cu,0xd56fe65cu,0xf29bc349u,0x4695f4d6u,0x6161d1c3u,0x13c0a183u,0x009faa35u,0x276b8f20u)
G(0x400u)u32 z0=pN|rT,z1=pA|qQ,z2=pM|pQ,z3=pO|z0,z4=qN|qO,z5=pL|pP,z6=qL|qP,z7=pI|pK,z8=qA|qM,z9=qA|z2,zA=qI|qK,zB=qM|z1,zC=uD|z4,zD=vD|z3,zE=pA|z2,zF=pK|zD,zG=pL|qP,zH=pM|uD,zI=pO|qN,zJ=pP|qL,zK=pQ|vD,zL=qK|zC,zM=qO|z0,zN=qQ|z8,zO=uI|z9,zP=vI|zB,zQ=z1|zH,zR=z7|zI,zS=z7|zJ,zT=z8|zK,zU=zA|zG,zV=zA|zM;u32 f0=B(z9|zC|zS),f1=B(zB|zD|zU),f2=B(z4|zT|zU),f3=B(z3|zQ|zS),f4=B(z5|zR|zT),f5=B(z6|zQ|zV),f6=B(uD|z6|zB|zR),f7=B(vD|z5|z9|zV),f8=B(~uI|z6|zL|zN),f9=B(~vI|z5|zE|zF),fA=B(z5|zL|zP),fB=B(z6|zF|zO),fC=B(~uK|z5|zC|zO),fD=B(~vK|z6|zD|zP),fE=B(qP|uI|vD|vK|~uL|z4|zE),fF=B(pP|uD|uK|vI|~vL|z3|zN);M16(0x01a0fe5fu,0x2654db4au,0x03de568bu,0x242a739eu,0x48cb4d09u,0x6f3f681cu,0xdee17a0du,0xf9155f18u,0xcffc2e6eu,0xe8080b7bu,0x85dae997u,0xa22ecc82u,0x11976665u,0x36634370u,0x4bad09c0u,0x6c592cd5u)
G(0x800u)u32 z0=uD|uL,z1=pA|rT,z2=vD|vL,z3=vK|vM,z4=uK|uM,z5=vI|vN,z6=qA|z0,z7=uI|uN,z8=uO|z3,z9=qQ|z2,zA=uQ|z1,zB=vO|z4,zC=pO|pQ,zD=pQ|z3,zE=qO|uK,zF=uI|vK,zG=uP|z8,zH=vI|z9,zI=vP|z5,zJ=z1|z7,zK=z5|z6,zL=zA|zI,zM=zC|zF,zN=zE|zH;u32 f0=B(pA|pN|pP|~vM|z0|zM),f1=B(qA|qN|qP|~uM|rT|zN),f2=B(qP|uM|~vN|z6|zM),f3=B(pP|vM|~uN|z1|zN),f4=B(pP|qA|~uO|z2|z5|zD),f5=B(qP|qQ|~vO|z0|z4|zJ),f6=B(pA|uO|~uP|z4|z7|z9),f7=B(vO|~vP|rT|zD|zK),f8=B(uP|~vQ|zB|zK),f9=B(vP|~uQ|z2|z8|zJ),fA=B(qA|uD|vL|vQ|z7|zG),fB=B(uL|vD|zB|zL),fC=B(uI|vN|vP|vQ|z6|zB),fD=B(uN|vI|z2|zA|zG),fE=B(z0|z8|zL);M15(0xd82df39fu,0xffd9d68au,0xc2653d4au,0xe591185fu,0xd10085f5u,0xf6f4a0e0u,0x9fd79bb4u,0xb823bea1u,0x0279a736u,0x258d8223u,0x4b84ae73u,0x6c708b66u,0xd87ebcf9u,0xff8a99ecu,0x8d2be9acu)
G(0x1000u)u32 z0=qN|rT,z1=pA|qQ,z2=pM|pQ,z3=pN|qO,z4=pO|z0,z5=pL|pP,z6=qL|qP,z7=pI|pK,z8=qA|qM,z9=qA|z2,zA=qI|qK,zB=qM|z1,zC=~pD|z3,zD=~qD|z4,zE=pA|z2,zF=pK|zC,zG=pL|qP,zH=pM|~pD,zI=pN|pO,zJ=pP|qL,zK=pQ|~qD,zL=qK|zD,zM=qO|z0,zN=qQ|z8,zO=uI|zB,zP=vI|z9,zQ=z1|zH,zR=z7|zG,zS=z7|zM,zT=z8|zK,zU=zA|zI,zV=zA|zJ;u32 f0=B(z9|zC|zV),f1=B(zB|zD|zR),f2=B(z3|zR|zT),f3=B(z4|zQ|zV),f4=B(z5|zT|zU),f5=B(z6|zQ|zS),f6=B(~pD|z6|zB|zU),f7=B(~qD|z5|z9|zS),f8=B(~vI|z6|zF|zN),f9=B(~uI|z5|zE|zL),fA=B(z5|zF|zO),fB=B(z6|zL|zP),fC=B(~vK|z5|zC|zP),fD=B(~uK|z6|zD|zO),fE=B(qP|uK|vI|~qD|~uL|z3|zE),fF=B(pP|uI|vK|~pD|~vL|z4|zN);M16(0x013f546au,0x26cb717fu,0x0341fcbeu,0x24b5d9abu,0x4854e73cu,0x6fa0c229u,0xde7ed038u,0xf98af52du,0xcf63845bu,0xe897a14eu,0x854543a2u,0xa2b166b7u,0x1108cc50u,0x36fce945u,0x4b32a3f5u,0x6cc686e0u)
G(0x2000u)u32 z0=uL|~pD,z1=pA|rT,z2=uK|vM,z3=vL|~qD,z4=uI|uN,z5=uM|vK,z6=qA|z0,z7=uO|vN,z8=qQ|z3,z9=uQ|z1,zA=vI|z5,zB=vO|z4,zC=z2|z3,zD=pO|pQ,zE=qO|uI,zF=uK|vI,zG=uP|z7,zH=vK|z8,zI=vP|z9,zJ=z5|zB,zK=zD|zF,zL=zE|zH;u32 f0=B(pA|pP|qN|~vM|z0|zK),f1=B(pN|qA|qP|~uM|rT|zL),f2=B(qP|uM|~uN|z6|zK),f3=B(pP|vM|~vN|z1|zL),f4=B(pP|pQ|qA|~uO|z4|zC),f5=B(qP|qQ|vN|~vO|z0|z1|zA),f6=B(pA|~uP|z7|z8|zA),f7=B(pQ|~vP|rT|z2|z6|zB),f8=B(uP|~vQ|z6|zJ),f9=B(vI|vP|~uQ|z1|z7|zC),fA=B(qA|vI|vL|vQ|~pD|z2|zG),fB=B(uL|~qD|zI|zJ),fC=B(uN|vO|vP|vQ|z6|zA),fD=B(uI|z9|zC|zG),fE=B(uO|z0|z2|z4|zI);M15(0xd8b259aau,0xff467cbfu,0xc2fa977fu,0xe50eb26au,0xd19f2fc0u,0xf66b0ad5u,0x9f483181u,0xb8bc1494u,0x02e60d03u,0x25122816u,0x4b1b0446u,0x6cef2153u,0xd8e116ccu,0xff1533d9u,0x8db44399u)
G(0x4000u)u32 z0=qN|rT,z1=pD|qQ,z2=pN|pO,z3=pQ|qD,z4=pK|qO,z5=pL|qP,z6=pM|z0,z7=pP|qL,z8=pA|qM,z9=qA|z1,zA=pI|z4,zB=qI|qK,zC=qP|z2,zD=z3|z6,zE=pA|uI,zF=pD|pQ,zG=pN|zA,zH=pO|zB,zI=pP|qO,zJ=qA|uI,zK=qD|qQ,zL=qK|z2,zM=qM|vI,zN=uK|vI,zO=vK|zJ,zP=z1|z8,zQ=z3|z8,zR=z4|zD,zS=z5|z9;u32 f0=B(qL|zB|zC|zQ),f1=B(pL|pP|z6|z9|zA),f2=B(z7|zG|zQ),f3=B(z6|zH|zS),f4=B(qM|zG|zS),f5=B(pA|z7|zD|zH),f6=B(~uI|z5|zL|zP),f7=B(qA|~vI|z7|zR),f8=B(z7|z9|zL|zM),f9=B(z5|zE|zR),fA=B(pM|~uK|z2|z7|zE|zF),fB=B(qA|qO|~vK|z0|z5|zK|zM),fC=B(pM|~vL|z3|zC|zO),fD=B(~uL|z0|zI|zN|zP),fE=B(qN|vL|~vM|zF|zI|zO),fF=B(pA|uL|~uM|rT|zC|zK|zN);M16(0x027ea8d4u,0x258a8dc1u,0x496bb356u,0x6e9f9643u,0xdf418452u,0xf8b5a147u,0xce5cd031u,0xe9a8f524u,0x847a17c8u,0xa38e32ddu,0x1037983au,0x37c3bd2fu,0x4a0df79fu,0x6df9d28au,0xd98d0dc0u,0xfe7928d5u)
G(0x8000u)u32 z0=qA|rT,z1=pA|pD,z2=vK|vM,z3=qD|uL,z4=uK|uM,z5=uN|vI,z6=uI|vN,z7=uO|vL,z8=vO|z2,z9=pQ|z1,zA=qQ|z0,zB=uQ|z0,zC=z4|z7,zD=pD|vL,zE=pO|pP,zF=qO|qP,zG=uP|z1,zH=vI|z3,zI=vP|z5,zJ=z2|z5,zK=z3|z6,zL=z8|zB,zM=z9|zF,zN=zA|zE;u32 f0=B(uI|uM|vK|vL|~uN|zM),f1=B(uK|vM|~vN|zH|zN),f2=B(pA|pP|pQ|~vO|z3|zJ),f3=B(qP|~uO|z4|z6|zA|zD),f4=B(qA|qQ|vO|~uP|z4|zK),f5=B(~vP|rT|z7|z9|zJ),f6=B(~vQ|z5|zC|zG),f7=B(vP|~uQ|z0|z8|zK),f8=B(uL|vQ|z6|z8|zG),f9=B(qD|zB|zC|zI),fA=B(uI|uN|vP|vQ|z1|zC),fB=B(uP|vN|zH|zL),fC=B(zD|zI|zL),fD=B(pL|pM|pN|qI|qK|zM),fE=B(pI|pK|qD|qL|qM|qN|zN);M15(0xc3c5c315u,0xe431e600u,0xd0a07baau,0xf7545ebfu,0x9e7765ebu,0xb98340feu,0x03d95969u,0x242d7c7cu,0x4a24502cu,0x6dd07539u,0xd9de42a6u,0xfe2a67b3u,0x8c8b17f3u,0x4b151b82u,0x6ce13e97u)
G(0x10000u)u32 z0=pD|rT,z1=pA|pQ,z2=pM|qQ,z3=pN|pO,z4=qN|qO,z5=pL|qP,z6=pP|qA,z7=qD|vI,z8=qD|z2,z9=qM|z0,zA=qP|uI,zB=qQ|vK,zC=uL|z7,zD=pA|pP,zE=pD|uK,zF=pK|z3,zG=pP|z1,zH=pQ|qA,zI=qK|qL,zJ=qM|z3,zK=uI|z0,zL=uK|zC,zM=uM|vL,zN=z1|z5,zO=z4|z9,zP=z8|zF,zQ=zA|zM;u32 f0=B(pN|qI|qO|z6|z8|zI),f1=B(pI|pK|pO|qN|z9|zN),f2=B(qL|~vI|zD|zP),f3=B(qK|~uI|z5|zH|zO),f4=B(qA|uI|z5|zP),f5=B(vI|zG|zI|zO),f6=B(~vK|z7|zJ|zN),f7=B(qL|~uK|z2|z4|z6|zK),f8=B(pQ|vI|~uL|z6|zE|zJ),f9=B(pA|vK|~vL|rT|z4|z8|zA),fA=B(qP|~uM|z4|zH|zL),fB=B(vL|~vM|z3|zB|zD|zK),fC=B(qO|vM|~uN|zG|zL),fD=B(pO|qA|~vN|z0|zB|zQ),fE=B(uN|~vO|z1|zE|zQ),fF=B(vM|vN|~uO|rT|z6|zB|zC);M16(0xdd3f2c86u,0xfacb0993u,0xcc2278e5u,0xebd65df0u,0x8604bf1cu,0xa1f09a09u,0x124930eeu,0x35bd15fbu,0x48735f4bu,0x6f877a5eu,0xdbf3a514u,0xfc078001u,0xc1bb6bc1u,0xe64f4ed4u,0xd2ded37eu,0xf52af66bu)
G(0x20000u)u32 z0=pD|rT,z1=pA|qD,z2=uK|uM,z3=uL|uN,z4=qA|vO,z5=uI|z3,z6=vK|vM,z7=vL|vN,z8=pK|pO,z9=pL|pP,zA=pM|pN,zB=pQ|qM,zC=qK|qO,zD=qL|qP,zE=qN|z0,zF=qQ|zA,zG=uO|z1,zH=vI|z7,zI=z2|z4,zJ=zB|zE,zK=pA|zJ,zL=qA|qD,zM=uP|uQ,zN=rT|z5,zO=z0|zI,zP=z5|z6,zQ=z8|zD,zR=z9|zC,zS=zF|zL;u32 f0=B(pD|qQ|~vP|z4|z6|zH),f1=B(pQ|~uP|z2|zG|zN),f2=B(vP|~vQ|zG|zP),f3=B(uP|~uQ|zH|zO),f4=B(vO|vP|vQ|z1|z2|zH),f5=B(qA|uO|z0|zM|zP),f6=B(uP|vI|vQ|z3|z6|zG),f7=B(uI|uQ|vP|z7|zO),f8=B(qD|zI|zM|zN),f9=B(pI|zQ|zS),fA=B(qI|zK|zR),fB=B(~uI|z1|zC|zD|zF),fC=B(qA|~vI|z8|z9|zJ),fD=B(vI|zR|zS),fE=B(uI|zK|zQ);M15(0x9c09cd3fu,0xbbfde82au,0x01a7f1bdu,0x2653d4a8u,0x485af8f8u,0x6faeddedu,0xdba0ea72u,0xfc54cf67u,0x8ef5bf27u,0x962a3704u,0xb1de1211u,0x87376367u,0xa0c34672u,0xcd11a49eu,0xeae5818bu)
G(0x40000u)u32 z0=pA|qD,z1=pD|qA,z2=vI|rT,z3=pQ|vK,z4=qQ|uK,z5=uI|vN,z6=uL|vM,z7=uM|vL,z8=pN|qO,z9=pO|qN,zA=uI|z3,zB=uN|vO,zC=uO|z5,zD=z1|z2,zE=pA|pD,zF=pM|z9,zG=pP|z0,zH=pP|z7,zI=qA|qD,zJ=qM|z8,zK=qP|z4,zL=qP|zA,zM=uK|z6,zN=uP|z0,zO=vK|z7,zP=z1|zC,zQ=zB|zM;u32 f0=B(pL|pQ|uI|~uK|zG|zJ),f1=B(qL|qP|qQ|~vK|zD|zF),f2=B(~uL|z1|zJ|zL),f3=B(~vL|z2|z4|zF|zG),f4=B(pP|uL|~uM|z9|zA|zI),f5=B(vL|~vM|z2|z8|zE|zK),f6=B(pO|~uN|z0|z6|zL),f7=B(qO|~vN|z4|zD|zH),f8=B(uN|vI|~uO|z3|zE|zH),f9=B(~vO|rT|z5|z6|zI|zK),fA=B(vL|vM|~uP|z4|zP),fB=B(uL|uM|~vP|z0|z2|z3|zB),fC=B(vI|~vQ|zN|zQ),fD=B(vP|~uQ|rT|zO|zP),fE=B(vQ|zC|zN|zO),fF=B(uQ|vP|zD|zQ);M16(0x595c2b6cu,0x7ea80e79u,0x036644c9u,0x249261dcu,0x90e6be96u,0xb7129b83u,0x8aae7043u,0xad5a5556u,0x99cbc8fcu,0xbe3fede9u,0xd71cd6bdu,0xf0e8f3a8u,0x4ab2ea3fu,0x6d46cf2au,0x034fe37au,0x24bbc66fu)
G(0x80000u)u32 z0=qD|rT,z1=pD|qA,z2=pN|qO,z3=pO|qN,z4=pQ|vI,z5=qQ|uI,z6=pA|qP,z7=pL|pP,z8=pM|z4,z9=qA|z0,zA=qM|z5,zB=uK|uL,zC=vK|vL,zD=pA|qD,zE=pD|z6,zF=pK|z3,zG=pP|z2,zH=qK|z2,zI=qP|z1,zJ=uM|uO,zK=uN|vP,zL=uQ|vI,zM=z0|z6,zN=z1|zC,zO=z3|z8,zP=z4|zB,zQ=zJ|zL;u32 f0=B(uI|vM|vO|vQ|zB|zD|zK),f1=B(uP|vN|rT|zN|zQ),f2=B(uL|vK|z9|zK|zQ),f3=B(pM|pQ|~uI|z1|z7|zH),f4=B(qL|qM|qQ|~vI|zF|zM),f5=B(qL|z8|zE|zH),f6=B(z7|z9|zA|zF),f7=B(qL|~uK|z2|zA|zI),f8=B(pA|~vK|z0|z7|zO),f9=B(vK|~vL|zA|zD|zG),fA=B(uK|~uL|rT|zI|zO),fB=B(~uM|z3|z5|zC|zE),fC=B(~vM|z9|zG|zP),fD=B(pO|pP|vM|~uN|z5|zN),fE=B(qO|uM|~vN|zM|zP);M15(0x90b5f1f0u,0xb741d4e5u,0xc5e0a4a5u,0x111d5463u,0x36e97176u,0x5b3b939au,0x7ccfb68fu,0xcf761c68u,0xe882397du,0x954c73cdu,0xb2b856d8u,0x06cc8992u,0x2138ac87u,0x1c844747u,0x3b706252u)
G(0x100000u)u32 z0=pA|rT,z1=uM|vK,z2=pD|qA,z3=uK|vM,z4=uN|vI,z5=qD|uL,z6=uI|vN,z7=uO|z1,z8=vL|vO,z9=uP|z0,zA=z2|z8,zB=pD|vL,zC=pL|pP,zD=pM|pQ,zE=pN|pO,zF=pQ|z3,zG=qD|qN,zH=qL|qP,zI=qM|qQ,zJ=qO|zC,zK=qQ|z1,zL=vP|z7,zM=vQ|z4,zN=~pI|zI,zO=~qI|zD,zP=z3|zA,zQ=z4|zK,zR=z5|z6,zS=z7|z9,zT=zE|zH,zU=zG|zJ;u32 f0=B(qA|qP|~uO|z5|zQ),f1=B(pP|~vO|z0|z6|zB|zF),f2=B(pA|uO|~vP|zF|zR),f3=B(~uP|rT|zA|zQ),f4=B(vP|~uQ|z4|zP),f5=B(~vQ|zR|zS),f6=B(uL|uQ|z2|z6|zL),f7=B(qD|z3|z8|z9|zM),f8=B(uI|uN|uP|uQ|zP),f9=B(vI|vN|vQ|z0|z5|zL),fA=B(zB|zM|zS),fB=B(pK|z2|zO|zT),fC=B(qK|z0|zN|zU),fD=B(pA|pD|~vK|zN|zT),fE=B(qA|~uK|rT|zO|zU);M15(0x0fe1fff8u,0x2815daedu,0x4136e1b9u,0x66c2c4acu,0xdc98dd3bu,0xfb6cf82eu,0x9565d47eu,0xb291f16bu,0x069fc6f4u,0x216be3e1u,0x53ca93a1u,0x4a26c7f9u,0x6dd2e2ecu,0xde6b480bu,0xf99f6d1eu)
G(0x200000u)u32 z0=pA|pD,z1=qA|qD,z2=~qI|rT,z3=pQ|vK,z4=qQ|uK,z5=uL|uM,z6=vL|vM,z7=uN|uO,z8=vN|vO,z9=pP|~pI,zA=uK|z5,zB=vK|z6,zC=~pI|z8,zD=z0|z7,zE=z1|z2,zF=pA|qD,zG=pD|qA,zH=pN|pO,zI=qN|qO,zJ=qP|z3,zK=qP|z4,zL=uL|z3,zM=uP|zB,zN=vP|zA,zO=vQ|zE,zP=z1|zC,zQ=z4|z9;u32 f0=B(qM|~vL|z1|zH|zQ),f1=B(pM|~uL|z0|z2|zI|zJ),f2=B(vL|~pI|~uM|zG|zI|zK),f3=B(pP|~vM|z2|zF|zH|zL),f4=B(qO|~uN|z0|z6|zQ),f5=B(pO|~vN|z5|zE|zJ),f6=B(uN|~qI|~vO|z5|zF|zK),f7=B(vN|~uO|rT|z3|z6|z9|zG),f8=B(vM|~vP|zL|zP),f9=B(uM|vL|~uP|z2|z4|zD),fA=B(vP|~qI|~uQ|zB|zD),fB=B(uP|~vQ|rT|zA|zP),fC=B(uQ|z0|zC|zN),fD=B(z7|zM|zO),fE=B(uQ|~pI|zD|zM),fF=B(z8|zN|zO);M16(0x845127aeu,0xa3a502bbu,0x17d1ddf1u,0x3025f8e4u,0x0d991324u,0x2a6d3631u,0x1efcab9bu,0x39088e8eu,0x502bb5dau,0x77df90cfu,0xcd858958u,0xea71ac4du,0x8478801du,0xa38ca508u,0x17829297u,0x3076b782u)
G(0x400000u)u32 z0=pD|qA,z1=pA|qD,z2=pI|rT,z3=pQ|vK,z4=qQ|uK,z5=uM|vL,z6=pN|pO,z7=qI|qP,z8=qN|qO,z9=uL|vM,zA=uN|z0,zB=z2|z3,zC=pA|pD,zD=pM|z8,zE=pP|qI,zF=pP|z5,zG=qA|qD,zH=qI|vN,zI=qM|z6,zJ=uK|vO,zK=uL|z4,zL=uO|zA,zM=rT|z5,zN=z1|zH,zO=z4|z7,zP=zJ|zM;u32 f0=B(uP|vQ|~qI|zA|zP),f1=B(pL|qQ|~vK|z0|zE|zI),f2=B(pQ|qL|qP|~uK|z1|z2|zD),f3=B(~uL|z1|zI|zO),f4=B(pP|~vL|z0|zB|zD),f5=B(~uM|z8|zC|zE|zK),f6=B(qP|vL|~vM|z6|zB|zG),f7=B(qO|~uN|z0|z9|zO),f8=B(pO|~vN|z1|zB|zF),f9=B(pI|uN|~vO|z4|zF|zG),fA=B(vN|~uO|rT|z3|z7|z9|zC),fB=B(vL|vM|vO|~uP|z3|zN),fC=B(uM|~vP|z2|zK|zL),fD=B(pI|uP|vK|~uQ|z9|zL),fE=B(vP|~vQ|zN|zP);M15(0x42d7c7c2u,0x944d8ff2u,0xb3b9aae7u,0xce77e057u,0xe983c542u,0x5df71a08u,0x7a033f1du,0x47bfd4ddu,0x604bf1c8u,0x54da6c62u,0x732e4977u,0x1a0d7223u,0x3df95736u,0x87a34ea1u,0xa0576bb4u)
G(0x800000u)u32 z0=pA|rT,z1=pD|uL,z2=pI|uM,z3=pQ|~qK,z4=qD|vL,z5=qQ|~pK,z6=qI|vM,z7=qA|vN,z8=uK|vO,z9=uN|uO,zA=vQ|z0,zB=z1|z2,zC=z4|z5,zD=pA|z3,zE=pD|qI,zF=pI|qA,zG=pN|pO,zH=pP|qN,zI=pP|z6,zJ=qO|zH,zK=qP|zB,zL=qP|zG,zM=uP|z8,zN=vK|vP,zO=z1|z3,zP=z6|z9;u32 f0=B(uM|uQ|vL|z7|zE|zM),f1=B(pI|qD|uL|vM|z9|zA|zN),f2=B(qA|uQ|z1|zN|zP),f3=B(vN|z2|z4|zA|zM),f4=B(uN|vP|z8|zA|zB),f5=B(pM|qD|~uL|z3|zF|zL),f6=B(qM|~vL|z0|z5|zE|zJ),f7=B(~vM|zF|zJ|zO),f8=B(qI|~uM|z0|zC|zL),f9=B(qO|~uN|zD|zK),fA=B(pO|qA|~vN|rT|zC|zI),fB=B(uN|~vO|z4|zD|zI),fC=B(~uO|rT|z5|z7|zK),fD=B(vO|~uP|z2|z7|zC),fE=B(~vP|z0|zO|zP);M15(0xce5e47e4u,0xe9aa62f1u,0x5da4556eu,0x7a50707bu,0x08f1003bu,0x5a3a6fa5u,0x7dce4ab0u,0xc9ba95fau,0xee4eb0efu,0xd3f25b2fu,0xf4067e3au,0xc097e390u,0xe763c685u,0x8e40fdd1u,0xa9b4d8c4u)
G(0x1000000u)u32 z0=qA|qI,z1=pA|pD,z2=qD|rT,z3=pI|uM,z4=pK|pQ,z5=qK|qQ,z6=uL|uN,z7=vM|vO,z8=~qK|z7,z9=pD|z0,zA=uO|~pK,zB=vL|vN,zC=vP|z6,zD=~pL|z4,zE=~qL|z5,zF=z0|z2,zG=z8|zB,zH=pI|zG,zI=pO|rT,zJ=pP|z3,zK=qD|qO,zL=qI|z1,zM=qP|vM,zN=uM|zA,zO=uQ|zC,zP=vQ|z1,zQ=zD|zK,zR=zE|zI;u32 f0=B(uP|~vQ|z6|zL|zN),f1=B(qA|vP|~uQ|z2|zH),f2=B(uP|zH|zP),f3=B(zF|zN|zO),f4=B(z3|zA|zC|zP),f5=B(uP|uQ|zF|zG),f6=B(rT|z8|z9|zO),f7=B(pA|pI|qN|qP|~vM|zQ),f8=B(pN|pP|~uM|z9|zR),f9=B(qA|~uN|zJ|zQ),fA=B(~vN|zL|zM|zR),fB=B(uN|~qL|~vO|z4|z9|zM),fC=B(pA|vN|~pL|~uO|z2|z5|zJ),fD=B(vN|vO|~vP|z1|z3|zE),fE=B(uN|uO|vM|~uP|zD|zF);M15(0x13eec153u,0x341ae446u,0x5a13c816u,0x7de7ed03u,0xc9e9da9cu,0xee1dff89u,0x9cbc8fc9u,0x9380fa5fu,0xb474df4au,0x89c8348au,0xae3c119fu,0x9aad8c35u,0xbd59a920u,0xd47a9274u,0xf38eb761u)
G(0x2000000u)u32 z0=pA|rT,z1=pK|vN,z2=qD|uN,z3=pD|pL,z4=qA|qI,z5=qI|z0,z6=qK|uO,z7=vM|vO,z8=pI|qA,z9=pI|z0,zA=qL|~pM,zB=uM|~pL,zC=uQ|z5,zD=~qL|z1,zE=~qM|z3,zF=z2|z6,zG=z7|zD,zH=pD|uP,zI=pK|z2,zJ=pP|qD,zK=pQ|z1,zL=qK|qQ,zM=qP|zE,zN=vO|z4,zO=vP|zG,zP=vQ|z8,zQ=~uQ|z9,zR=zA|zJ,zS=zB|zF;u32 f0=B(vP|~vQ|z4|zS),f1=B(zG|zH|zQ),f2=B(qD|zO|zP),f3=B(uN|z6|zB|zC|zH),f4=B(uP|zP|zS),f5=B(pD|zC|zO),f6=B(uP|~pL|z7|zC|zI),f7=B(pK|pO|pQ|~vN|z8|zM),f8=B(qO|~uN|z5|zL|zR),f9=B(~uO|z4|zK|zR),fA=B(uN|~vO|z9|zL|zM),fB=B(pA|pI|qL|qQ|~qM|~uP|zF),fC=B(~pM|~vP|rT|z3|zK|zN),fD=B(qK|uP|vN|~vQ|zE|zN),fE=B(uO|vP|zA|zI|zQ);M15(0x49d4aef6u,0x6e208be3u,0x0029a7b3u,0x27dd82a6u,0x93d3b539u,0xb427902cu,0xc686e06cu,0x1a48ced5u,0x3dbcebc0u,0x092d766au,0x2ed9537fu,0x47fa682bu,0x600e4d3eu,0xda5454a9u,0xfda071bcu)
G(0x4000000u)u32 z0=pA|qI,z1=pD|pL,z2=pK|qL,z3=pI|qA,z4=pM|qK,z5=qD|rT,z6=uO|z2,z7=uQ|z5,z8=vO|~pN,z9=qM|~qN,zA=uP|z6,zB=vN|vP,zC=rT|z1,zD=z4|z8,zE=pA|pI,zF=pD|vQ,zG=pK|z0,zH=pL|z7,zI=pQ|qM,zJ=qA|qI,zK=qK|vO,zL=qQ|~qN,zM=uN|~pM,zN=uP|zD,zO=vP|z6,zP=vQ|z1,zQ=~qM|zB,zR=z3|z4,zS=z3|zA,zT=z9|zO,zU=zC|zG,zV=zK|zQ,zW=zL|zR;u32 f0=B(zF|zM|zS),f1=B(z0|zH|zV),f2=B(z3|zP|zV),f3=B(z0|z7|zA|zM),f4=B(uO|uQ|~pM|zB|zU),f5=B(qD|qP|~pN|~uO|z0|z2|zI),f6=B(pP|~vO|zC|zW),f7=B(qD|qL|uO|~vP|zW),f8=B(~uP|z8|zI|zU),f9=B(vP|~vQ|z0|z1|zD),fA=B(~uQ|z5|z9|zS),fB=B(zE|zF|zT),fC=B(zH|zJ|zN),fD=B(zE|zN|zP),fE=B(z7|zJ|zT);M15(0x93a95decu,0xb45d78f9u,0x00534f66u,0x27a76a73u,0x55061a33u,0x1365b8bfu,0x34919daau,0x5db2a6feu,0x7a4683ebu,0xc01c9a7cu,0xe7e8bf69u,0x89e19339u,0xae15b62cu,0x1a1b81b3u,0x3defa4a6u)
G(0x8000000u)u32 z0=pK|pM,z1=pD|rT,z2=pI|pN,z3=qK|qM,z4=pL|qA,z5=qD|qL,z6=qI|qN,z7=~pO|z0,z8=z2|z3,z9=pA|vQ,zA=uQ|z1,zB=~qO|z5,zC=pA|~vQ,zD=pO|z8,zE=qA|vP,zF=qO|z0,zG=uP|z4,zH=~qP|z1,zI=~uQ|z6,zJ=rT|z2,zK=z6|z9,zL=zA|zG;u32 f0=B(pK|qI|qM|uO|~pN|zL),f1=B(pD|qQ|~pO|~uP|z3|z4|z6),f2=B(pA|pQ|~vP|z0|zB|zJ),f3=B(uP|z8|zB|zC),f4=B(vP|z1|z4|z7|zI),f5=B(pL|qD|uP|z7|zK),f6=B(qL|~qO|z8|zA|zE),f7=B(pN|qI|vP|z3|z9|zB),f8=B(pI|qN|z7|zL),f9=B(uQ|z5|z7|zE|zJ),fA=B(qA|~pP|z5|zF|zI),fB=B(pL|zC|zD|zH),fC=B(qD|uQ|~pP|z4|zD),fD=B(qL|zF|zH|zK);if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB&fC&fD)==0u){u32 _w=0u;C(f0,0x4f4ed4e6u)C(f1,0x4ed71e41u)C(f2,0x69233b54u)C(f3,0xd37922c3u)C(f4,0xf48d07d6u)C(f5,0x9a842b86u)C(f6,0xbd700e93u)C(f7,0x097e390cu)C(f8,0x2e8a1c19u)C(f9,0x5c2b6c59u)C(fA,0x9dae3c82u)C(fB,0xba5a1997u)C(fC,0xd45335c7u)C(fD,0xf3a710d2u)if(_w)inc_p2_s2c_hi();}}
G(0x10000000u)u32 z0=qK|qM,z1=pL|pN,z2=qA|rT,z3=qL|qN,z4=pD|qI,z5=pK|pM,z6=qO|z0,z7=pO|z1,z8=pA|z3,z9=pI|qD,zA=pP|z2,zB=qP|z2,zC=z5|z7,zD=pA|z4,zE=pD|pI,zF=qD|qI,zG=qQ|z4,zH=vQ|rT,zI=~qQ|z6,zJ=z0|zH,zK=z3|z5,zL=z6|z8;u32 f0=B(qA|qO|uQ|~qP|z9|zK),f1=B(~pP|z7|zD|zJ),f2=B(pO|~qP|z8|zF|zJ),f3=B(pP|~pQ|z4|zL),f4=B(~qQ|z9|zB|zC),f5=B(qP|~pQ|zC|zD),f6=B(z3|z9|zA|zI),f7=B(z1|zB|zE|zI),f8=B(pQ|qP|zE|zL),f9=B(qQ|zA|zC|zF),fA=B(pO|zB|zG|zK),fB=B(z1|z6|zA|zG);if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&fA&fB)==0u){u32 _w=0u;C(f0,0x47a9274du)C(f1,0x605d0258u)C(f2,0x12fc7218u)C(f3,0x49fd0945u)C(f4,0x6e092c50u)C(f5,0xda071bcfu)C(f6,0xfdf33edau)C(f7,0x8f524e9au)C(f8,0x93fa128au)C(f9,0xb40e379fu)C(fA,0xc6af47dfu)C(fB,0x55555555u)if(_w)inc_p2_s2c_hi();}}
}
#undef C
#undef M15
#undef M16
#undef G
#undef B
#undef B_FA
#undef B_HA
LOCAL_NOINLINE u32 confirm_candidate_r46(blk16_t b0,state8_t cv1,u32 w0_pick,u32 w1_pick,u32 w2_pick,
u32 sa,u32 sb,u32 sc,u32 sd,u32 se,u32 sf,u32 sg,u32 sh){
blk16_t ml,mr;ml.w[0]=w0_pick;mr.w[0]=w0_pick;ml.w[1]=w1_pick;mr.w[1]=w1_pick;ml.w[2]=w2_pick;mr.w[2]=w2_pick;
#define R46_BACK_STEP(rk,kv,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kv);ml.w[(rk)]=wr;mr.w[(rk)]=wr;sh=sg;sg=sf;sf=se;se=sd+t1;sd=sc;sc=sb;sb=sa;sa=(tgt);}while(0)
R46_BACK_STEP(3,SHA256_K_3,g_c_A3);R46_BACK_STEP(4,SHA256_K_4,g_c_A4);R46_BACK_STEP(5,SHA256_K_5,g_c_A5);R46_BACK_STEP(6,SHA256_K_6,g_c_A6);R46_BACK_STEP(7,SHA256_K_7,g_c_A7);R46_BACK_STEP(8,SHA256_K_8,g_c_A8);R46_BACK_STEP(9,SHA256_K_9,g_c_A9);
#undef R46_BACK_STEP
ml.w[10]=g_pre_w10_wit;mr.w[10]=g_pre_w10_wit+g_pre_dw10;ml.w[11]=g_c_WL_11;mr.w[11]=ml.w[11]+g_c_DW11;ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+g_c_DW12;ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+g_pre_dw13;ml.w[14]=g_pre_w14_wit;mr.w[14]=g_pre_w14_wit+g_pre_dw14;ml.w[15]=g_c_WL_15;mr.w[15]=ml.w[15]+g_pre_dw15;u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];if(w16!=g_c_W16)return 0u;u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];if(w17!=g_c_W17)return 0u;u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2];if(w18!=g_c_W18)return 0u;u32 w19=s1(w17)+ml.w[12]+s0(ml.w[4])+ml.w[3];if(w19!=g_pre_w19_fix)return 0u;u32 w20=s1(w18)+ml.w[13]+s0(ml.w[5])+ml.w[4];if(w20!=g_c_W20)return 0u;u32 w21=s1(w19)+ml.w[14]+s0(ml.w[6])+ml.w[5],dw21=w21^g_c_W21_BASE;u32 k0=dw21&g_pre_k6_0,k1=dw21&g_pre_k6_1;
if((dw21&g_pre_k6_sup_inv)!=0u)return 0u;
if((k0!=0u&&k0!=g_pre_k6_0)||(k1!=0u&&k1!=g_pre_k6_1))return 0u;
u32 w22=s1(w20)+ml.w[15]+s0(ml.w[7])+ml.w[6];
if(ds0_add(w22,B31_DK)!=g_pre_neg_dw21||ds1_add(w22,B31_DK)!=g_pre_img22)return 0u;
u32 t1_21=g_c_L21_7+S1(g_c_L21_4)+CH(g_c_L21_4,g_c_L21_5,g_c_L21_6)+SHA256_K_21+w21;u32 a21_v=t1_21+S0(g_c_L21_0)+MAJ(g_c_L21_0,g_c_L21_1,g_c_L21_2),e21_v=g_c_L21_3+t1_21;u32 t1_22=g_c_L21_6+S1(e21_v)+CH(e21_v,g_c_L21_4,g_c_L21_5)+SHA256_K_22;u32 ca_v=t1_22+S0(a21_v)+MAJ(a21_v,g_c_L21_0,g_c_L21_1),ce_v=g_c_L21_2+t1_22;
if(((ca_v+w22)&g_pre_core_xa)!=g_pre_ring_apm||((ce_v+w22)&g_pre_core_me4_2q)!=g_pre_core_ve4_2q)return 0u;
if(g_win_n_g1>=R46_CAP_G1)return 0u;
g_win_n_g1++;state8_t hl=compress46_reg(cv1,ml),hr=compress46_reg(cv1,mr);u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u)return 0u;
#define OUT_W(i) do{store_u32_be(&g_r46_out_m0[4u*(i)],b0.w[(i)]);store_u32_be(&g_r46_out_m1[4u*(i)],b0.w[(i)]);store_u32_be(&g_r46_out_m0[64u+4u*(i)],ml.w[(i)]);store_u32_be(&g_r46_out_m1[64u+4u*(i)],mr.w[(i)]);}while(0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r46_found=1u;return 1u;
}
LOCAL_NOINLINE u32 check_p2_k464_w17(blk16_t b0,state8_t cv1,u32 w0_pick,u32 w1_pick,u32 w17_c){
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w0_pick,SHA256_K_0);sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w1_pick,SHA256_K_1);u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=g_c_A2-t2,w2=t1-sh-S1(se)-CH(se,sf,sg)-SHA256_K_2;
if((w17_c+s0(w2)+w1_pick)!=g_c_W17)return 0u;
if(g_sub_n_w17>=R46_SUB_CAP_W17)return 0u;
g_sub_n_w17=g_sub_n_w17+1ULL;sh=sg;sg=sf;sf=se;se=sd+t1;sd=sc;sc=sb;sb=sa;sa=g_c_A2;
return confirm_candidate_r46(b0,cv1,w0_pick,w1_pick,w2,sa,sb,sc,sd,se,sf,sg,sh);
}
LOCAL_NOINLINE u32 run_subwindow_r46(u32 sh,u32 sl,u32 sc_id){
const u32 c_r_base=g_c_CR_BASE,w17_c=s1(g_c_WL_15)+g_pre_w10_wit;const u32 b0_0=(u32)g_ts_s0,b0_1=(u32)(g_ts_s0>>32u),b0_2=(u32)g_ts_s1,b0_3=(u32)(g_ts_s1>>32u);const u32 b0_4=(u32)g_ts_s2,b0_5=(u32)(g_ts_s2>>32u),b0_6=(u32)g_ts_s3,b0_7=(u32)(g_ts_s3>>32u);const u32 w8=(u32)g_p2_win_lo,w9=(u32)(g_p2_win_lo>>32u),w10=(u32)g_p2_win_hi,w11=(u32)(g_p2_win_hi>>32u);const u32 w12=sh|((sl&0xffu)<<24u),w13=(sl>>8u)|((sc_id&0xffffu)<<16u),w14_hi=sc_id>>16u;g_sub_n_acc=0ULL;g_sub_n_lo9=0ULL;g_sub_n_s1=0ULL;g_sub_n_s2g_hi=0ULL;g_sub_n_s2c_hi=0ULL;g_sub_n_k464=0ULL;g_sub_n_w17=0ULL;
#define R46_B0_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
for(u32 st=0u;st<R46_SUB_TOP&&g_sub_n_acc<R46_SUB_CAP_ACC&&g_sub_n_lo9<R46_SUB_CAP_LO9&&g_sub_n_s1<R46_SUB_CAP_S1&&g_sub_n_s2g_hi<R46_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R46_SUB_CAP_S2C_HI&&g_sub_n_k464<R46_SUB_CAP_K464;st++){
for(u32 so=0u;so<R46_SUB_OUT&&g_sub_n_acc<R46_SUB_CAP_ACC&&g_sub_n_lo9<R46_SUB_CAP_LO9&&g_sub_n_s1<R46_SUB_CAP_S1&&g_sub_n_s2g_hi<R46_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R46_SUB_CAP_S2C_HI&&g_sub_n_k464<R46_SUB_CAP_K464;so++){
for(u32 si=0u;si<R46_SUB_IN&&g_sub_n_acc<R46_SUB_CAP_ACC&&g_sub_n_lo9<R46_SUB_CAP_LO9&&g_sub_n_s1<R46_SUB_CAP_S1&&g_sub_n_s2g_hi<R46_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R46_SUB_CAP_S2C_HI&&g_sub_n_k464<R46_SUB_CAP_K464;si++){
u32 b0_14=w14_hi|(st<<6u)|((so&0xfffu)<<20u),b0_15=(so>>12u)|(si<<2u);blk16_t b0;b0.w[0]=b0_0;b0.w[1]=b0_1;b0.w[2]=b0_2;b0.w[3]=b0_3;b0.w[4]=b0_4;b0.w[5]=b0_5;b0.w[6]=b0_6;b0.w[7]=b0_7;b0.w[8]=w8;b0.w[9]=w9;b0.w[10]=w10;b0.w[11]=w11;b0.w[12]=w12;b0.w[13]=w13;b0.w[14]=b0_14;b0.w[15]=b0_15;u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_1,SHA256_K_1);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_3,SHA256_K_3);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_5,SHA256_K_5);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_7,SHA256_K_7);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_15,SHA256_K_15);u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45;
R46_B0_STEP(SHA256_K_16,w16,b0_14,w9,b0_1,b0_0);R46_B0_STEP(SHA256_K_17,w17,b0_15,w10,b0_2,b0_1);R46_B0_STEP(SHA256_K_18,w18,w16,w11,b0_3,b0_2);R46_B0_STEP(SHA256_K_19,w19,w17,w12,b0_4,b0_3);R46_B0_STEP(SHA256_K_20,w20,w18,w13,b0_5,b0_4);R46_B0_STEP(SHA256_K_21,w21,w19,b0_14,b0_6,b0_5);R46_B0_STEP(SHA256_K_22,w22,w20,b0_15,b0_7,b0_6);R46_B0_STEP(SHA256_K_23,w23,w21,w16,w8,b0_7);R46_B0_STEP(SHA256_K_24,w24,w22,w17,w9,w8);R46_B0_STEP(SHA256_K_25,w25,w23,w18,w10,w9);R46_B0_STEP(SHA256_K_26,w26,w24,w19,w11,w10);R46_B0_STEP(SHA256_K_27,w27,w25,w20,w12,w11);R46_B0_STEP(SHA256_K_28,w28,w26,w21,w13,w12);R46_B0_STEP(SHA256_K_29,w29,w27,w22,b0_14,w13);R46_B0_STEP(SHA256_K_30,w30,w28,w23,b0_15,b0_14);R46_B0_STEP(SHA256_K_31,w31,w29,w24,w16,b0_15);R46_B0_STEP(SHA256_K_32,w32,w30,w25,w17,w16);R46_B0_STEP(SHA256_K_33,w33,w31,w26,w18,w17);R46_B0_STEP(SHA256_K_34,w34,w32,w27,w19,w18);R46_B0_STEP(SHA256_K_35,w35,w33,w28,w20,w19);R46_B0_STEP(SHA256_K_36,w36,w34,w29,w21,w20);R46_B0_STEP(SHA256_K_37,w37,w35,w30,w22,w21);R46_B0_STEP(SHA256_K_38,w38,w36,w31,w23,w22);R46_B0_STEP(SHA256_K_39,w39,w37,w32,w24,w23);R46_B0_STEP(SHA256_K_40,w40,w38,w33,w25,w24);R46_B0_STEP(SHA256_K_41,w41,w39,w34,w26,w25);R46_B0_STEP(SHA256_K_42,w42,w40,w35,w27,w26);R46_B0_STEP(SHA256_K_43,w43,w41,w36,w28,w27);R46_B0_STEP(SHA256_K_44,w44,w42,w37,w29,w28);R46_B0_STEP(SHA256_K_45,w45,w43,w38,w30,w29);state8_t cv1;
cv1.w[0]=a+SHA256_IV_0;cv1.w[1]=b+SHA256_IV_1;cv1.w[2]=c+SHA256_IV_2;cv1.w[3]=d+SHA256_IV_3;cv1.w[4]=e+SHA256_IV_4;cv1.w[5]=f+SHA256_IV_5;cv1.w[6]=g+SHA256_IV_6;cv1.w[7]=h+SHA256_IV_7;u32 c_t1_0=cv1.w[7]+S1(cv1.w[4])+CH(cv1.w[4],cv1.w[5],cv1.w[6])+SHA256_K_0;u32 c_a0=c_t1_0+S0(cv1.w[0])+MAJ(cv1.w[0],cv1.w[1],cv1.w[2]),c_e0=cv1.w[3]+c_t1_0;u32 w0_zero=0u-c_a0,E_z=c_e0+w0_zero,j_base=((E_z&0xffffu)<=0xff00u)?0u:256u;u32 w0_0=w0_zero+j_base,E_0=c_e0+w0_0,e_mid0=(E_0>>16u)&63u;
if(e_mid0>8u&&e_mid0<56u)continue;
g_sub_n_acc=g_sub_n_acc+1ULL;u32 mode=(e_mid0<=8u)?0u:1u,e_hi_seg=((E_0>>22u)+mode)&1023u;r46v7_p2k6_t P=prep_p2_k6_cv1(e_mid0,e_hi_seg,mode);u32 C_R=c_r_base+cv1.w[6]+SHA256_K_1,AB=cv1.w[0]&cv1.w[1],AxB=cv1.w[0]^cv1.w[1],Fv=cv1.w[5],ExF=cv1.w[4]^Fv;g_p2_cv_lo9=0u;g_p2_cv_s1=0u;g_p2_cv_s2g_lo=1u;g_p2_cv_s2g_hi=0u;g_p2_cv_s2c_lo=1u;g_p2_cv_s2c_hi=0u;g_p2_cv_k464=0u;
for(u32 jo=0u;jo<256u;jo++){
u32 a0_lo=j_base+jo,e0_lo=(E_0+jo)&0xffffu,mj_lo=(AB^(AxB&a0_lo))&0xffffu,ch_lo=(Fv^(ExF&e0_lo))&0xffffu;u32 p0_c=bool_S0_64(a0_lo)&0x1ffu,p1_c=bool_S1_64(e0_lo)&0x1ffu,w0_jo=w0_0+jo,K_sc_32=C_R+mj_lo+ch_lo-w0_jo,K_sc=K_sc_32&0x1ffu;
for(u32 uh=0u;uh<16u;uh++){
u32 p0_u=p0_c^((uh&7u)<<6u),eu=(P.e_hi_top4+uh)&15u;u64 eq64=bool_r46_k6_lo9_step(P,p0_u,p1_c,K_sc,eu);
while(bool_ne64_0(eq64)){
u32 l=bool_ctz64_const(eq64);eq64=bool_clr_bit64(eq64,l);g_p2_cv_lo9=bool_inc19(g_p2_cv_lo9);u32 el=bool_add6(P.e_hi_lo6,l),eu_l=bool_add4_c(eu,el>>6u);u32 mem=bool_r46_lo9_rec_m6(l,el,eu_l,P.e_mid0,p0_u,p1_c,K_sc),mv=mem&63u,em_lo6=(mem>>6u)&63u;u32 w_hi=(mv<<16u)|(l<<22u)|(uh<<28u),a0=a0_lo|w_hi,e0=e0_lo|(em_lo6<<16u)|((el&63u)<<22u)|(eu_l<<28u);r46_r16_lo9_t ro=bool_r46_r16_lo9_hdr(a0,e0,w_hi,K_sc_32,AB,AxB,Fv,ExF);u32 gmask=(ro.par0==0u)?bool_r46_s1_lo9_pb0(ro.R,ro.ws):bool_r46_s1_lo9_pb1(ro.R,ro.ws);
if(bool_ne32_0(gmask)){g_p2_cv_s1=bool_inc19(g_p2_cv_s1);
if(ro.par0==0u)r46v7_s2_pb0(ro.R,ro.ws,gmask);else r46v7_s2_pb1(ro.R,ro.ws,gmask);
if(g_p2_s2_hit!=0u){g_p2_cv_k464=bool_inc19(g_p2_cv_k464);
if(check_p2_k464_w17(b0,cv1,w0_jo+w_hi,g_p2_s2_w1,w17_c))return 1u;}}}}}
g_sub_n_lo9=g_sub_n_lo9+(u64)g_p2_cv_lo9;g_sub_n_s1=g_sub_n_s1+(u64)g_p2_cv_s1;g_sub_n_s2g_hi=g_sub_n_s2g_hi+(u64)g_p2_cv_s2g_hi;g_sub_n_s2c_hi=g_sub_n_s2c_hi+(u64)g_p2_cv_s2c_hi;g_sub_n_k464=g_sub_n_k464+(u64)g_p2_cv_k464;}}}
#undef R46_B0_STEP
return 0u;
}
LOCAL_NOINLINE u32 run_window_r46(void){
g_win_n_g1=0u;
for(u32 sh=0u;sh<R46_P2_SUB_HI;sh++){for(u32 sl=0u;sl<R46_P2_SUB_LO;sl++){for(u32 sc_id=0u;sc_id<R46_P2_SUB_C;sc_id++){
if(run_subwindow_r46(sh,sl,sc_id))return 1u;}}}
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r46(void){
const u64 lim_hi=R46_G_WIN_HI,lim_lo=R46_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){g_p2_win_hi=hi;g_p2_win_lo=lo;if(run_window_r46())return 1u;lo=lo+1ULL;if(lo==0ULL)hi=hi+1ULL;}
return 0u;
}
u32 r46_p10_v7_attack(u64 seed0,u64 seed1,u64 seed2,u64 seed3){
g_ncores=0u;g_p1_found=0u;g_r46_found=0u;
if(!preprocess_select_path_and_witness(&g_pre_sel))return 0u;
if(!bind_preproc_sel(&g_pre_sel))return 0u;
init_ts128_seed(seed0,seed1,seed2,seed3);
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r46();
}
```

---

## Appendix F: Deterministic Uncapped `B_det` Ceilings & Native Censuses (`H8`)

### Table F.0: Exact Deterministic Per-`S_23`-Outer & Per-`CV_1` Bounds `B_det` (ZERO Per-Outer / Per-`CV_1` Truncation!)
| Stage / Counter | Uncapped Geometry in `r46_p10_v7.c` | Exact `B_det` | C99 Width / Limit | Per-Unit Trunc |
|---|---|---:|---|---:|
| `m01_hi/m03_hi` | `floor(256/7)+1 = 37`, `floor(512/15)+1 = 35` | `37 / 35` | `bool_inc7` (`127 > B_det`) | **`0.00e+00`** |
| `m04_hi/m05_hi/b9_hi` | `floor(1024/7)+1 = 147` | `147` | `bool_inc9` (`511 > 147`) | **`0.00e+00`** |
| `b6_hi` / `b17_patch` | `floor(16384/15)+1 = 1,093` / `1,024` | `1,093 / 1,024` | `bool_inc12/11` (`> B_det`) | **`0.00e+00`** |
| `pair_hi` / `ex1s_hi` / `ex1f_hi` | `floor(33521664/15)+1`, `floor(114302976/15)+1`, `floor(147857408/15)+1` | `2,234,778 / 7,620,199 / 9,857,162` | `bool_inc22/23/24` (`> B_det`) | **`0.00e+00`** |
| `eq19..eq13` (`P1_CAP_EQ*`) | `2^25`, `2^26`, `202*2^26`, `12,540*B17`, `4*B16`, `32*B14` | `2^25..2.176e16` | `u64`/`u32` (`C = B_det + slack`) | **`0.00e+00`** |
| `eq12/r=11` (`verify_phase1_core_r46`) | `O(1)` `w11`, `max |F_12| = 708` | `708 * B_det_eq13` | **UNCAPPED** (`<= 708*P1_CAP_EQ13`) | **`0.00e+00`** |
| Phase 2 `acc/lo9/s1/k464/w17` | `1`, `262,144` (`256*16*64`) per accepted `CV_1` | `1 / 262,144` | `bool_inc19` (`max 524,287 > 262,144`) | **`0.00e+00`** |
| Phase 2 `s2g_hi` / `s2c_hi` | `floor(262,144*29/15)+1` / `floor(262,144*464/15)+1` | `506,812` / `8,108,988` | `bool_inc20/23` (`> B_det`) | **`0.00e+00`** |

### Table F.1: Phase-1 `524,288`-Outer (`17.592T`-Leaf) Uncapped v7 d5 FIPS Census (`b016f5903569850419f4a92d809e668898383f62262e4c35c168f114c2cceca6`, `BF_EQUIV bad = 0`, `eq19 = 4,191 / 4,096.0`)
| Counter | `B_det` | Mean/Outer | `mu_eff (+10 SE)` | `W_sub` (`9*2^41` Outers) | `C_rem = W_sub - B_det` | Ledger `W_sub + B_det` | Structural Bernstein Exp | Max Obs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `m01_hi` | `37` | `22.4264` | `22.5519` | `451,000,000,000,000` | `450,999,999,999,963` | `451,000,000,000,037` | `6.58e+08` (`<1e-40`) | `37` |
| `m03_hi` | `35` | `10.7380` | `10.7995` | `216,000,000,000,000` | `215,999,999,999,965` | `216,000,000,000,035` | `3.42e+08` (`<1e-40`) | `35` |
| `m04_hi` | `147` | `28.0312` | `28.1966` | `564,000,000,000,000` | `563,999,999,999,853` | `564,000,000,000,147` | `2.15e+08` (`<1e-40`) | `147` |
| `m05_hi` | `147` | `22.2117` | `22.3518` | `448,000,000,000,000` | `447,999,999,999,853` | `448,000,000,000,147` | `2.43e+08` (`<1e-40`) | `138` |
| `b6_hi` | `1,093` | `17.5174` | `17.6220` | `354,000,000,000,000` | `353,999,999,998,907` | `354,000,000,001,093` | `3.58e+07` (`<1e-40`) | `137` |
| `b9_hi` | `147` | `13.8925` | `13.9799` | `281,000,000,000,000` | `280,999,999,999,853` | `281,000,000,000,147` | `2.28e+08` (`<1e-40`) | `102` |
| `b17_patch` | `1,024` | `9.0179` | `9.0988` | `186,000,000,000,000` | `185,999,999,998,976` | `186,000,000,001,024` | `9.41e+07` (`<1e-40`) | `83` |
| `pair_hi` | `2,234,778` | `94.9177` | `95.5179` | `1,925,000,000,000,000` | `1,924,999,997,765,222` | `1,925,000,002,234,778` | `1.41e+05` (`<1e-40`) | `727` |
| `ex1s_hi` | `7,620,199` | `17.5172` | `17.6515` | `360,000,000,000,000` | `359,999,992,379,801` | `360,000,007,620,199` | `2.11e+04` (`<1e-40`) | `179` |
| `ex1f_hi` | `9,857,161` | `17.5208` | `17.6422` | `360,000,000,000,000` | `359,999,990,142,839` | `360,000,009,857,161` | `1.69e+04` (`<1e-40`) | `153` |

### Table F.2: Phase-2 `2.35B`-Draw (`160` Accepted `CV_1`s) Uncapped `lo9 + K = 464` Census (`646a33334c16a50241143f866a81be32fb263f2b6dd712c9bc73b6e7bb692ae2`, `bad_w1 = 0`)
| Counter | `B_det` | Exact Mean / Raw `B_0` | Sub-Win Cap (`2^42` Raw `B_0`) | `C_rem = C - B_det` | CP-Chernoff Exp | Live Fano |
|---|---:|---:|---:|---:|---:|---:|
| `acc` | `1` | `17/64 = 0.265625` | `1,170,000,000,000` | `1,169,999,999,999` | `1.34e+06` (`<1e-40`) | `0.73` |
| `lo9` | `262,144` | `7,616.53` | `33,800,000,000,000,000` | `33,799,999,999,737,856` | `5.26e+06` (`<1e-40`) | `0.034` |
| `s1` | `262,144` | `5,285.11` | `23,450,000,000,000,000` | `23,449,999,999,737,856` | `3.52e+06` (`<1e-40`) | `0.312` |
| `s2g_hi` | `506,812` | `634.51` | `2,820,000,000,000,000` | `2,819,999,999,493,188` | `3.09e+05` (`<1e-40`) | `0.951` |
| `s2c_hi` | `8,108,988` | `224.94` | `1,005,000,000,000,000` | `1,004,999,991,891,012` | `1.54e+04` (`<1e-40`) | `1.766` |
| `k464` | `262,144` | `538.58` | `2,395,000,000,000,000` | `2,394,999,999,737,856` | `5.62e+05` (`<1e-40`) | `0.984` |
| `w17` | `262,144` | `1.254e-7` | `6,000,000,000` | `5,999,737,856` | `1.90e+05` (`<1e-40`) | — |

---

## Appendix G: Transfer-Free Enumeration of All Static Caps (`H7/H8/H10`, `100%` Whole-Unit `B_det`, Zero `CP99`)

### G.1 Lemma G.1 (Parent-Conditioned Cluster-Size Dependence Lemma With `100%` Whole-Unit `B_det` & First-Hit Qualification)
Every unit satisfies `0 <= Y_i <= B_det` deterministically (Table F.0, zero per-outer/per-`CV_1` truncation). Under `H1`/`H-PRG`, conditioned on hitting unit `u*`, an aggregate cap `C` fires only if `X^{(-u*)} = sum_{i != u*} Y_i >= C_rem := C - B_det` across the `N - 1` non-hitting generated siblings. *First-hit selection qualification under `H1`/`H-PRG`:* Earlier generated units modeled as independent under H1/H-PRG remain independent conditioned on non-hit; each conditional unit mean satisfies E[Y_j | non-hit] <= E[Y_j]/(1 - m). Applying the bounded-variable MGF/Bennett/Markov bound with mu_cond <= mu/(1 - m) (and Var_cond <= B * mu_cond where variance is used) leaves all numeric cap bounds unchanged at the reported precision (since m <= 2^-197, so 1/(1 - m) <= 1 + 2^-196).
1. *Bounded Independent-Sibling Bernstein (`P1_SUB_M01_HI..EX1F_HI_CAP`):* `var_sum <= B_det * mu_cond` -> all `10` Bernstein exponents `> 10,000` (`< 1e-40`, full `+B_det` billed).
2. *Compound-Poisson Chernoff Convexity (`P1_CAP_EQ19`, `P1_CAP_EQ18`, `R46_SUB_CAP_ACC..W17`):* On `[0, B_det]` under arbitrary intra-unit dependence, `Pr[X^{(-u*)} >= C_rem] <= exp(-((C_rem/B_det)*ln(C_rem/mu_cond) - (C_rem - mu_cond)/B_det))`: `P1_CAP_EQ19 = 465,000,000,000` (`mu < 9*2^34`) -> `exp(-6007.6) < 1e-40` (`2x`: `exp(-1010.6)`); `P1_CAP_EQ18 = 268,435,456` (`mu < 72`) -> **`9.188e-19`** (`2x`: `7.350e-18`); all `7` Phase-2 `R46_SUB_CAP_*` have CP-Chernoff exponents `> 700` (`< 1e-40`).
3. *Window-Level Whole-Outer `B_det` Markov (`P1_CAP_EQ17..EQ13`, explicit `H4` first-moment scope, `9*2^83 - 1` outers/win):* `P1_CAP_EQ17` (`C_rem=2^48`) `<= 5.292e-08` (`2x`: `1.059e-07`); `P1_CAP_EQ16` (`C_rem=2^40`) `<= 3.955e-11` (`2x`: `7.910e-11`); `P1_CAP_EQ14` (`C_rem=1`) `<= 9.429e-18` (`2x`: `1.886e-17`); `P1_CAP_EQ13` (`C_rem=1`) `<= 7.026e-26` (`2x`: `1.406e-25`); `eq12/r=11` UNCAPPED (`0.00e+00`); `R46_CAP_G1 = 3` conditional Markov `<= 5.570e-16` (`2x`: `1.114e-15`).

### G.2 Complete Table of All Static Caps in `r46_p10_v7.c` (4-Digit Upward Rounded, ZERO `CP99`)
| C99 Cap Constant | Limit (`C`) | `B_det` -> `C_rem` | Transfer-Free Bound (`N - 1` Siblings Under `H1`/`H-PRG`) | `1x` Loss | `2x` Stress | Status |
|---|---:|---:|---|---:|---:|---|
| Per-outer / per-`CV_1` caps | Removed | Table F.0 | Wrap-proof `bool_inc* > B_det` -> zero truncation | **`0.00e+00`** | **`0.00e+00`** | Det. zero |
| `P1_SUB_M01_HI..EX1F_HI_CAP` (10 caps) | Table F.1 | Table F.1 | G.1(1) Bernstein all `exp > 10,000` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_CAP_EQ19` (sub-win, `mu<9*2^34`) | `465,000,000,000` | `33,554,432` -> `464,966,445,568` | G.1(2) CP-Chernoff `exp=6007.6` (`2x`: `1010.6`) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_CAP_EQ18` (sub-win, `mu<72`) | `268,435,456` | `67,108,864` -> `201,326,592` | G.1(2) CP-Chernoff `exp=41.53` | `9.188e-19` | `7.350e-18` | `H10` |
| `P1_CAP_EQ17..EQ13` (4 win caps) | `B_det + {2^48,2^40,1,1}` | Table F.0 | G.1(3) `H4` first-moment Markov (`eq17=5.292e-08`, `eq16=3.955e-11`, `eq14=9.429e-18`, `eq13=7.026e-26`) | `5.292e-08` | `1.059e-07` | `H10` |
| `eq12 / r = 11` (`verify_phase1_core_r46`) | UNCAPPED | `O(1)` `w11` | Zero cap (`<= 708*P1_CAP_EQ13` billed) | **`0.00e+00`** | **`0.00e+00`** | Det. zero |
| `R46_SUB_CAP_ACC..W17` (7 P2 caps) | Table F.2 | Table F.2 | G.1(2) CP-Chernoff all `exp > 700` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H7`/`H8` |
| `R46_CAP_G1` / `R46_MAX_CORES` | `3` / `1` | `119*2^127` / `M_max=1` | Pairwise Markov `/ 3` (`5.570e-16`) / Exact `H11` (`0.00e+00`) | `5.570e-16` | `1.114e-15` | `H7`/`H11` |
| **Grand Cap-Loss Budget** | **All Caps** | **`100%` Whole-Unit `B_det`** | **ZERO `CP99`; sum of all dependence-controlled bounds** | **`<= 5.296e-08`** | **`<= 1.060e-07`** | **`<< 5.000e-5`** |
