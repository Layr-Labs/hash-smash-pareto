# `R46 v4b` (`FORTRESS-3B`): Zero-RAM Two-Phase `p = 10` `25b-CG` Floating-`W[21]` + `BitSlice-Unified v4` (`100%` Whole-Outer `B_det`, Zero `CP99`) + Zero-RAM `K = 32` `M_lin^(-1)` With Exhibited 64R SHA-256 CTR-DRBG (`214.178430580496 b`, `memory_log2_bytes = 20`)

- **Target & Scope:** `sha256-r46-prefix-v1` (unmodified 46R FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, two distinct 128-byte messages `B_0||M_L`, `B_0||M_R` + `PAD3`, bit length `1024`). Exploratory `ordinary-collision` construction at `time_log2 = board_score = 214.178430580496` (`memory_log2_bytes = 20`, `D_46 = 72,546`, `N_46 = 80,606`, `M_proc = 1`), referencing `baseline_improved = sha256-r46-nominal-v2` per profile schema, improving on scored live `R46 v2b` (`218.926304 b`) by `-4.7479 b` (above `2^128` birthday bound).
- **Probability Space:** Claimed `success_probability = 0.39` is over the uniform choice of the 256-bit fresh independent algorithmic coins passed as input parameters `(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` to `r46_p10_v4_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` for the fixed selected target `sha256-r46-prefix-v1` under declared heuristics `H1..H12`. Input coins `(seed0..seed3)` are fresh independent uniform bits expanded via `init_rng_seed_cv(seed0..seed3)` and `sha256_ctr_rng_u256(dom)` (`H-PRG` under `H1-b0-uniform-cv1`; 256-bit CTR counter `g_rng_c0..c3`, total calls `<= 2^207.0088 < 2^256`); every single Phase-1 `S_23` outer (`dom = 1u`) and Phase-2 `B_0` (`dom = 2u, 3u`) consumes its own fresh CTR output (ZERO stepped outers). Public-seed runs are reproducibility evidence only, not ideal fresh-coin establishment.
- **Zero Advice / Zero RAM Tables / `100%` Whole-Outer `B_det` (Zero `CP99`):** `nonuniform_advice_log2_bytes = 0`, `nm -u` EMPTY, `0` `addressed_memory_caps` rows, `0` ROM/static-const/local arrays, `0` variable shifts, `0` `int8/int16` rows. All loops bill `iterations + 1` exit compares & `+1` decisions; shared startup call-frame billed once; `2 * R46_CAP_G1` (`6` calls/win) `compress46_reg` billed once under `target_compressions` (`N_46 = 80,606`). All per-outer & per-`CV_1` caps are removed (`0.00e+00` deterministic, ZERO `CP99`); every aggregate cap reserves full `B_det` (`C_rem = C - B_det`, full `+B_det` billed in ledger) -> grand cap loss `<= 4.707e-08` (`2x`: `<= 9.414e-08`) `<< EPS_CAP_TOTAL = 5.000e-5`. Unified peak memory `179,829` B `<= 1,048,576` B (`memory_log2_bytes = 20`, `0` surcharge).

---

## 1. Architecture (`r46_p10_v4.c`, SHA-256 `1ac5cd2788b952fe6d29ce41b899d47965276685a4d4c75660c3d31104d5ff37`, `159,735` B)

1. **Phase 0 (`init_rng_seed_cv` & `sha256_ctr_rng_u256`):** One-time 64R SHA-256 compression of `(seed0..seed3 || domain tag)` into `g_rng_cv0..7` (`32 B`) + **256-bit CTR counter** `g_rng_c0..c3 = 0` (`32 B`, `141,043 g`). Every fresh draw increments `(g_rng_c0..c3)` (Phase 1: `2^207.0037` calls; Phase 2: `2^198.8681` calls; total `<= 2^207.0088 < 2^256`, no wrap) and runs 64R FIPS SHA-256 (`143,658 g/draw`).
2. **Phase 1 (`phase1_collect_routeB_cores`, `B_pre = 2^214.145887 D_46`, `M_max = 1`):** Up to `P1_G_WIN = 2665276596835584569526753830435874423` windows of `2^42` sub-windows x `2^44` independent fresh-PRF `S_23` outers (`2^86` outers/win). Each uncapped outer sweeps all `1,024` (`32 x 32`) exact `25b-CG` `k6`-aligned `w21_base` cosets (`2^96` DFS/win) via 15-level acyclic unsigned 1-bit Wallace/CSA LSB-to-MSB DFS (`dfs20_b0..b30`, `F_20_jt` sheet `#0 = 32,768`, `W[19] = 0x30f8f143`, wrap-proof `bool_inc21/23`), followed by exhaustive zero-RAM downstream: `F_18_jt(2)` -> exact affine `F_17_live(202)` across all `10` active `d12`s -> full-`2^32` `r = 16` scan with branchless `38`-`d11` witness lookup `r46_find_w11_for_d11(d11)` (exact `F_16_live = 12,540` + `O(1)` `w11`) -> `F_15_jt(4)` + `W[14] = 0xf90fd86e` -> full-`2^32` `r = 13, 12` scans -> `O(1)` `w11` + `W[10] = 0x0019252d` -> `verify_phase1_core_r46` (retaining `C_1`, `g_c_W21_BASE`, `S_21^L`). Caps: `P1_SUB_PAIR_HI_CAP = 2,605,000,000,000,000`, `P1_SUB_EX1_HI_CAP = 1,200,000,000,000,000`, `P1_CAP_EQ19 = 412,350,000,000`, `P1_CAP_EQ18 = 268,435,456`, `P1_CAP_EQ17 = 281,488,532,701,184 = B_det_eq17 + 2^48`, `P1_CAP_EQ16 = 171,091,632,848,896 = B_det_eq16 + 2^40`, `P1_CAP_EQ14 = 679,968,484,884,481 = B_det_eq14 + 1`, `P1_CAP_EQ13 = 21,758,991,516,303,361 = B_det_eq13 + 1`, `eq12/r=11` uncapped.
3. **Phase 2 (`phase2_online_r46`, `B_online = 2^208.691962 D_46`):** Up to `R46_G_WIN = 4519224309792657981367991164` windows of `2^52` sub-windows x `2^54` fresh standard-IV `B_0 -> CV_1` compressions (`p = 10` `0`-bit `CV_1` pin, `2` CTR calls/`CV_1`) x `65,536` Top-6-Bit `W[0]` sweeps (`2^122` draws/win, `2,006.46 g/draw = 0.027658 D_46/draw`, ZERO per-`CV_1` cap). `r46v4_mlin_k32_top6_bs64` (`64`-lane `u64`, `0 B` RAM) tests exact `K = 32` borrow vectors for `s0(W[1]) - W[1] == R_16` (`6,413,633 / 2^32 = 2^-9.387290`, `0` FP/FN); triggers (`R46_SUB_CAP_TRIG = 1,772,000,000,000,000,000`) recover `w1_pick` via branchless `r46v4_recover_w1_k32`, verify `W[17..20]'`, `25b-CG` `64`-word `k6` Floating-`W[21]`, and dynamic `2q-SG(W[22]')` (`R46_CAP_G1 = 3`, `6` `compress46_reg`/win).

---

## 2. Differential Mechanism (`S_31 -> S_32 -> S_46`) & Fiber Cardinalities

Champion `#03` (`b = 31`, `p = 10`, `K = 31`, `Q = 14`, `q22 = 1`, `IMG22 = 0xffe03000`, `IMG31 = 0x001fb000`, `CG25_MASK_U0/U2/U4`): `dW[0..9] = 0`, `W[10] = 0x0019252d` (`dW[10] = 0x64175964`), zero-state-eq `W[11]`, `W[14] = 0xf90fd86e`, `W[19] = 0x30f8f143`, `25b-CG` Floating-`W[21]` (`1,024` `k6`-aligned `w21_base` cosets x `64`-word `k6` around `0x514a38ad`, verified `2,097,152/2,097,152` `bad_cg = 0`), `W[22]` in dynamic `2q-SG` (`dW[22] = 2^31`), `dW[23..30] = 0`, `dW[31] = 2^31`, `dW[32..45] = 0`. Round 23 deterministically yields `dA_23 = 2^31, dE_23 = 0` (`bad0 = 0`); rounds `24..30` converge to `dS_31 = (0^4; 0^3, 2^31)`; Round 31 cancels `dh_31` (`S_32^L == S_32^R -> S_46^L == S_46^R -> CV_2^L == CV_2^R`, equal 3-block `PAD3` digest).

```text
ML[0..15]: cfeacf85 a26a6cfe 0c099e1b 835ef6f4 97df68ae dbc949f9 c9cb0886 e8f60786 4eb53b7e ebf19905 0019252d c115b623 7d82e3b5 01dbe1a3 f90fd86e adea5215
MR[0..15]: cfeacf85 a26a6cfe 0c099e1b 835ef6f4 97df68ae dbc949f9 c9cb0886 e8f60786 4eb53b7e ebf19905 64307e91 467de29e 9caf1a4d 3f8b6eb6 1c6052b0 edeccdd4
dW[0..9]=0, W[10]=0019252d(dW=64175964), W[14]=f90fd86e, W[19]=30f8f143, W[21]=11ea2839(k6), W[22]=14eed1b9(2q-SG), dW[23..30]=0, dW[31]=80000000, dW[32..45]=0
S_23->r=23(dW=0)->dA_23=80000000,dE_23=0 | S_31: dA=0,dE=(0,0,0,80000000)->r=31(dW=80000000)->S_32^L==S_32^R->S_46^L==S_46^R->CV_2^L==CV_2^R
```

- **Online factor:** `base_pin_f = (6413633/2^32) * (190464 * 0.125 / 2^192) = 5.663801058258e-57` (`186.848131 b`) x `prod_i = R(c_i) * p_fl(c_i)` (`R_mean = 18.271914 = +4.1916 b`, `prod_mean = 2^-23.986240`).
- **Phase-1 exact 100%-coverage `J_8(sh0)` per outer:** `1,024` `w21_base` x `32,768` `F_20_jt(sh0)` x `|F_19|=1` x `|F_18|=2` x `|F_15|=4` x `|F_14|=1` x exact `inner_sum = 10,205,120` (all `10` active `d12`s [`|F_17_live|=202`, `max|F_13|=32`] x `38` active `d11`s [`|F_16_live|=12,540`, `63` pairs, `max|F_12|=708`]) -> `(1024*32768*2*4*10205120)/2^256 = 2^-204.717210` -> **`H4_EXACT_J8_SH0 = 204.717210 b/outer`** (`verify_r46_v4_consistency.py`: `sched7_ok = 7/7`, `f17_live_cnt = 202`, `f10_d11_k6_ok = 1`).

---

## 2.5 Exact Direct Gate Components & Gate-by-Gate Boolean Lowerings (`6/6`)

- **`p0_ctrl_wb_frame_direct`** = `1,539` g (`count = 1`, Table 3.0C): `3*1 (dc) + 3*512 (wb) = 1,539` (`init_rng_seed_cv` `K_f=1` frame `3 g` billed once in Table 4.4).
- **`p1_ctrl_wb_frame_direct`** = `2665276596835584569526753830435874423` * `323,687,860,134,158,442,748,263,439,132,523` = `3*1,639,545,883,252,795,684,809,093,831,922 (dc) + 3*78,927,502,509,671,521,110,234,616,447,680 (wb) + 81,986,714,955,385,492,363,132,308,293,717 (Table 3.3)` = `323,687,860,134,158,442,748,263,439,132,523` g/win.
- **`p1_bool_v4_d1_s01`** = `2665276596835584569526753830435874423` * `20,282,409,603,651,670,423,947,251,286,016` = `79,228,162,514,264,337,593,543,950,336 * (2*64 + 2*64) = 20,282,409,603,651,670,423,947,251,286,016` g/win (Table 2.5A).
- **`p1_bool_v4_slice1`** = `2665276596835584569526753830435874423` * `84,216,433,514,228,499,695,632,998,465,536` = `355,164,246,151,773,105,329,490,886,656*191 + 163,607,330,863,370,580,589,883,162,624*96 + 11,456,911,166,186,229,204,177,125,376*39 + 5,277,655,834,302,276,793,222,037,504*43 = 84,216,433,514,228,499,695,632,998,465,536` g/win (Table 2.5A).
- **`p2_ctrl_wb_frame_direct`** = `4519224309792657981367991164` * `218,046,409,318,015,671,801,514,718,774,406,711,337` = `3*1,674,470,928,345,323,827,382,353,510,484,934,678 (dc) + 3*70,878,044,761,257,232,636,116,829,499,643,926,848 (wb) + 388,862,249,208,002,411,017,169,744,020,126,759 (Table 4.2C)` = `218,046,409,318,015,671,801,514,718,774,406,711,337` g/win.
- **`top_level_dispatcher`** = `2,927` g (`count = 1`, Table 4.4): `462 + 1,343 + 1,122 = 2,927` g.

### Table 2.5A — Exact 2-Input Boolean Gate Lowering (`p1_bool_v4_d1_s01`, `p1_bool_v4_slice1`, Verified in Live C KAT)
| Primitive | Operation in `r46_p10_v4.c` | Gate Formula (`AND`/`OR`/`XOR`=1g; `NOT`/rot=0g) | Gates |
|---|---|---|---:|
| `bool_S0_64` (2/w21) | `S0(AL13), S0(AR13)` | `32 * 2` XOR (wire-rot) | `64` |
| `bool_S1_64` (2/w21) | `S1(EL17), S1(ER17)` | `32 * 2` XOR (wire-rot) | `64` |
| **`p1_bool_v4_d1_s01` / w21** | `2*bool_S0_64 + 2*bool_S1_64` | `128 + 128 = 256` (`* 2^96 = 20,282,409,603,651,670,423,947,251,286,016`) | **`256`** |
| `bool_slice1_w20_b`: `4*SUB1_B` | `e16L/R, a12L/R` | `4*(2 XOR + 2 AND + 1 OR)` | `20` |
| `bool_slice1_w20_b`: `2*AND` | `mL, mR` | `2*1 AND` | `2` |
| `bool_slice1_w20_b`: `2*SUB1_B` | `e15L, e15R` | `2*5` | `10` |
| `bool_slice1_w20_b`: `2*AND` | `xaL, xaR` | `2*1 AND` | `2` |
| `bool_slice1_w20_b`: `4*FA_B` | Wallace `a11L, a11R` | `4*5` | `20` |
| `bool_slice1_w20_b`: `chL, chR` | `e15^(e17&(e16^e15))` | `2*(2 XOR + 1 AND)` | `6` |
| `bool_slice1_w20_b`: `mjL, mjR` | `(a13&a12)^((a13^a12)&a11)` | `2*(2 AND + 2 XOR)` | `8` |
| `bool_slice1_w20_b`: `eq19` check | `2*FA_B + XNOR` (`bok`) | `5 + 5 + 1` | `11` |
| `bool_slice1_w20_b`: `nc0..nc2` | `2*FA_B + HA` | `5 + 2 + 5` | `12` |
| **`bool_slice1_w20_0..31` SUBTOTAL** | **1b Wallace/CSA slice (KAT `91`)** | `20+2+10+2+20+6+8+11+12 = 91` | **`91`** |
| `bool_cond_tog_0..30` | `w ^ F20_VEC[b]` (`hw <= 4`) | `<= 4` XOR | `4` |
| `bool_lfsr5` + `bool_eq5_1` | `x^5+x^3+1` (period 31) + `==1` | `1 XOR + (3 OR + 1 AND)` | `5` |
| `bool_inc21` (1/31 pair) | 21b HA ripple (`max 2,097,151 > 1,082,368`) | `19*(XOR+AND)+XOR` (KAT `39`) | `39` |
| `bool_inc23` (1/31 ex1) | 23b HA ripple (`max 8,388,607 > 4,769,725`) | `21*(XOR+AND)+XOR` (KAT `43`) | `43` |
| **`p1_bool_v4_slice1` / win** | `PAIR*191+EX1*96+PAIR_HI*39+EX1_HI*43` | `84,216,433,514,228,499,695,632,998,465,536` | **`84,216,433,514,228,499,695,632,998,465,536`** |

---

## 3. Phase 0 (`B_P0_INIT = 141,043` g = `2^0.959167 D_46`) & Phase 1 (`B_WIN_P1 = 792,878,189,264,892,932,443,631,337,799,440` g/win)

### 3.0 Phase 0 (`init_rng_seed_cv(seed0..seed3)`, `count = 1`, `0` RAM)
| Site | Mult | `dc` | `wb` | Exact AST Ops (`cat:count`) | Gates |
|---|---:|---:|---:|---|---:|
| `P0_rng_seed_cv_init` | `1` | `1` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512` | `141,043` |

| Ledger Category (`Phase 0`, `count = 1`) | Count | Cap (g) | Gates |
|---|---:|---:|---:|
| `p0_int32_add` | `600` | `154` | `92,400` |
| `p0_int32_and` | `256` | `32` | `8,192` |
| `p0_int32_or` | `704` | `32` | `22,528` |
| `p0_int32_xor` | `512` | `32` | `16,384` |
| `p0_ctrl_wb_frame_direct` | `1` | `direct` | `1,539` |
| **Phase-0 Total (`B_P0_INIT`)** | — | — | **`141,043`** |

Table 3.0C (`p0_ctrl_wb_frame_direct`, `1,539` g; `init_rng_seed_cv` `K_f=1` frame `3g` billed once in Table 4.4):

| Lowered Op | Basis | Gates |
|---|---|---:|
| `init_rng_seed_cv`: entry decode (`dc=1`) | `3*1` | `3` |
| `g_rng_cv0` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv1` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv2` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv3` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv4` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv5` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv6` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv7` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_c0` write-enable (`64b`) | `3*64` | `192` |
| `g_rng_c1` write-enable (`64b`) | `3*64` | `192` |
| `g_rng_c2` write-enable (`64b`) | `3*64` | `192` |
| `g_rng_c3` write-enable (`64b`) | `3*64` | `192` |
| **Total `p0_ctrl_wb_frame_direct`** | `3 + 8*96 + 4*192 = 1,539` | **`1,539`** |

[LEDGER-CITE:P0_DIRECT_SUM] p0_ctrl_wb_frame_direct = 3*1 (dc) + 3*512 (wb) = 1,539 g (count=1; init_rng_seed_cv K_f=1 call-frame 3g billed once in Table 4.4).

### 3.1 Phase-1 Per-Site Worst-Case Matrix (`0.1379 D_46/w21_base`)
Every Phase-1 loop (`sa`, `sb`, `ohi`, `olo`, `h21`, `l21`, `i18`, `m`, `hi`, `lo`, `i15`) explicitly bills `iterations + 1` terminating exit tests and `+1` decisions. Outer-boundary sub-window caps bill full `+B_det` overshoot (`P1_SUB_PAIR_HI_WORST = 2,605,000,001,082,369`, `P1_SUB_EX1_HI_WORST = 1,200,000,004,769,726`).

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call AST Ops (`cat:count`) | Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `311,298,839,448,130,370,765,062,162` | `2,475,881,259,162,662,742,320,482,752` | `int32_add:77371270902084738939355140, int32_equal:17592186044420, int32_ucompare:77371289348833210697515009, int64_add:2, int64_equal:2, int64_ucompare:233927550099292762016841730` | `89,131,797,358,479,757,571,088,459,459` |
| `D1_rng_sha256_ctr` | `77,371,252,455,336,267,181,195,264` | `4` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512, int64_add:4, int64_equal:3, int64_or:4` | `11,059,833,682,228,042,712,215,957,012,480` |
| `D1a_outer_hoist` | `77,371,252,455,336,267,181,195,264` | `105` | `2,688` | `int32_add:64, int32_and:260, int32_or:120, int32_subtract:240, int32_ucompare:65, int32_xor:240, int64_add:4` | `6,531,371,647,269,666,330,367,779,405,824` |
| `D1b_inner_w21` | `79,228,162,514,264,337,593,543,950,336` | `3` | `640` | `int32_add:5, int32_and:12, int32_subtract:14, int32_ucompare:1, int32_xor:8` | `445,262,273,330,165,577,275,717,000,888,320` |
| `D1c_dfs_pair_ctrl` | `355,164,246,151,773,105,329,490,886,656` | `3` | `64` | `int32_not_equal:2` | `116,138,708,491,629,805,442,743,519,936,512` |
| `D1d_dfs_ex1_ctrl` | `163,607,330,863,370,580,589,883,162,624` | `2` | `32` | `int32_not_equal:1` | `26,995,209,592,456,145,797,330,721,832,960` |
| `D2_close_eq19_f18` | `1,813,534,478,853,734,400,000,000` | `10` | `1,280` | `int32_add:8, int32_and:36, int32_equal:2, int32_not_equal:2, int32_or:68, int32_select:2, int32_subtract:64, int32_ucompare:8, int32_xor:40, int64_add:1` | `38,671,809,227,077,032,345,600,000,000` |
| `D3_close_eq18_f17` | `1,180,591,620,717,411,303,424` | `640` | `20,480` | `int32_add:1200, int32_and:3600, int32_equal:256, int32_not_equal:256, int32_or:4000, int32_select:64, int32_subtract:4200, int32_ucompare:800, int32_xor:4000, int64_add:202, int64_ucompare:512` | `1,886,023,448,294,961,775,091,122,176` |
| `D4a_scan_2p32_zram` | `22,720,448,533,889,026` | `17,180,069,184` | `137,440,953,472` | `int32_add:21476836480, int32_and:8597934592, int32_equal:8597934592, int32_not_equal:4295967296, int32_or:34367738368, int32_select:16384, int32_subtract:17187869184, int32_ucompare:12885901888, int32_xor:25771803776, int64_add:16384, int64_ucompare:4295167296` | `275,543,707,200,482,342,372,372,117,248` |
| `D4b_close_eq16_f15` | `171,091,632,848,896` | `24` | `2,048` | `int32_add:24, int32_and:80, int32_equal:16, int32_not_equal:16, int32_or:160, int32_select:16, int32_subtract:160, int32_ucompare:10, int32_xor:100, int64_add:4, int64_ucompare:10` | `9,242,370,006,497,361,920` |
| `D5_verify_core_r46` | `15,405,365,993,542,779,588` | `24` | `3,072` | `int32_add:220, int32_and:120, int32_equal:4, int32_not_equal:24, int32_or:280, int32_subtract:48, int32_ucompare:2, int32_xor:210` | `1,110,634,455,938,473,151,617,272` |

### 3.2 Phase-1 Category Reconciliation (`B_WIN_P1 = 792,878,189,264,892,932,443,631,337,799,440` g/win)
| Ledger Category ID | Per-Win Count | Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `448,096,587,205,441,960,012,205,222,260` | `154` | `69,006,874,429,638,061,841,879,604,228,040` |
| `p1_int32_and` | `990,926,404,588,251,768,803,812,536,288` | `32` | `31,709,644,946,824,056,601,722,001,161,216` |
| `p1_int32_equal` | `199,278,292,432,110,299,511,009,044` | `63` | `12,554,532,423,222,948,869,193,569,772` |
| `p1_int32_not_equal` | `874,037,359,140,912,962,089,500,198,624` | `63` | `55,064,353,625,877,516,611,638,512,513,312` |
| `p1_int32_or` | `64,662,809,478,588,167,822,067,051,104` | `32` | `2,069,209,903,314,821,370,306,145,635,328` |
| `p1_int32_select` | `3,702,999,075,999,628,486,803,456` | `96` | `355,487,911,295,964,334,733,131,776` |
| `p1_int32_subtract` | `1,128,274,917,317,122,314,083,146,967,232` | `154` | `173,754,337,266,836,836,368,804,632,953,728` |
| `p1_int32_ucompare` | `84,642,891,463,808,922,310,791,825,929` | `125` | `10,580,361,432,976,115,288,848,978,241,125` |
| `p1_int32_xor` | `692,671,295,882,626,655,361,324,502,472` | `32` | `22,165,481,468,244,052,971,562,384,079,104` |
| `p1_int64_add` | `621,022,405,881,441,934,702,051,330` | `314` | `195,001,035,446,772,767,496,444,117,620` |
| `p1_int64_equal` | `232,113,757,366,008,801,543,585,794` | `127` | `29,478,447,185,483,117,796,035,395,838` |
| `p1_int64_or` | `309,485,009,821,345,068,724,781,056` | `64` | `19,807,040,628,566,084,398,385,987,584` |
| `p1_int64_ucompare` | `332,120,140,504,022,285,101,177,474` | `253` | `84,026,395,547,517,638,130,597,900,922` |
| `p1_ctrl_wb_frame_direct` | `1` | `direct` | `323,687,860,134,158,442,748,263,439,132,523` |
| `p1_bool_v4_d1_s01` | `1` | `direct` | `20,282,409,603,651,670,423,947,251,286,016` |
| `p1_bool_v4_slice1` | `1` | `direct` | `84,216,433,514,228,499,695,632,998,465,536` |
| **Phase-1 Per-Win (`B_WIN_P1`)** | — | — | **`792,878,189,264,892,932,443,631,337,799,440`** |

### 3.3 Phase-1 Call-Frame Mux (`Table 3.3`)
| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls/Win | g/Call | Gates/Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `verify_phase1_core_r46` | `1` | `576` | `32` | `15,405,365,993,542,779,588` | `3` | `46,216,097,980,628,338,764` | phase1_close_eq13_hit (O(1) w11 witness, K_f=1) |
| `phase1_close_eq13_hit` | `1` | `832` | `32` | `21,758,991,516,303,361` | `3` | `65,276,974,548,910,083` | phase1_close_eq14_hit (K_f=1) |
| `phase1_close_eq14_hit` | `1` | `896` | `32` | `679,968,484,884,481` | `3` | `2,039,905,454,653,443` | phase1_close_eq16_hit (K_f=1) |
| `phase1_close_eq16_hit` | `1` | `992` | `32` | `171,091,632,848,896` | `3` | `513,274,898,546,688` | phase1_close_eq17_hit (K_f=1) |
| `phase1_close_eq17_hit` | `1` | `928` | `32` | `281,488,532,701,184` | `3` | `844,465,598,103,552` | phase1_try_f17 (K_f=1) |
| `phase1_try_f17` | `10` | `896` | `32` | `238,479,507,384,917,083,291,648` | `24,510` | `5,845,132,726,004,317,711,478,292,480` | phase1_close_eq18_hit (10 affine F17_live sites, K_f=10) |
| `phase1_close_eq18_hit` | `1` | `832` | `32` | `1,180,591,620,717,411,303,424` | `3` | `3,541,774,862,152,233,910,272` | phase1_close_eq19_hit (K_f=1) |
| `phase1_close_eq19_hit` | `2` | `32` | `32` | `1,813,534,478,853,734,400,000,000` | `134` | `243,013,620,166,400,409,600,000,000` | dfs20_b30 (br=0 and br=1 -> K_f=2) |
| `dfs20_b0` | `1` | `64` | `32` | `79,228,162,514,264,337,593,543,950,336` | `3` | `237,684,487,542,793,012,780,631,851,008` | phase1_run_subwindow (K_f=1 = 3 g/call) |
| `dfs20_b1_to_b30_dag` | `2` | `64` | `32` | `355,164,246,151,773,105,329,490,886,656` | `230` | `81,687,776,614,907,814,225,782,903,930,880` | 14 acyclic K_f=2 call-frame DAG nodes dfs20_b1, dfs20_b3, dfs20_b5, dfs20_b6, dfs20_b7, dfs20_b8, dfs20_b9, dfs20_b10, dfs20_b11, dfs20_b13, dfs20_b18, dfs20_b22, dfs20_b24, dfs20_b30 (total calls <= PAIR_WIN, 230 g/call) |
| `phase1_run_subwindow` | `1` | `0` | `32` | `4,398,046,511,104` | `3` | `13,194,139,533,312` | phase1_run_window (2^42 sub-windows of 2^44 fresh-PRF outers) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |
| `sha256_ctr_rng_u256` | `3` | `32` | `256` | `77,371,252,455,336,267,181,195,264` | `713` | `55,165,703,000,654,758,500,192,223,232` | phase1_run_subwindow (dom=1u, 1 fresh call per outer!) + run_subwindow_r46 (dom=2u, dom=3u) |

[LEDGER-CITE:P1_DIRECT_SUM] p1_ctrl_wb_frame_direct = 3*1,639,545,883,252,795,684,809,093,831,922 (dc) + 3*78,927,502,509,671,521,110,234,616,447,680 (wb) + 81,986,714,955,385,492,363,132,308,293,717 (Table 3.3 call-frame mux: verify_phase1_core_r46:15,405,365,993,542,779,588*3 + phase1_close_eq13_hit:21,758,991,516,303,361*3 + phase1_close_eq14_hit:679,968,484,884,481*3 + phase1_close_eq16_hit:171,091,632,848,896*3 + phase1_close_eq17_hit:281,488,532,701,184*3 + phase1_try_f17:238,479,507,384,917,083,291,648*24510 + phase1_close_eq18_hit:1,180,591,620,717,411,303,424*3 + phase1_close_eq19_hit:1,813,534,478,853,734,400,000,000*134 + dfs20_b0:79,228,162,514,264,337,593,543,950,336*3 + dfs20_b1_to_b30_dag:355,164,246,151,773,105,329,490,886,656*230 + phase1_run_subwindow:4,398,046,511,104*3 + phase1_run_window:1*3 + sha256_ctr_rng_u256:77,371,252,455,336,267,181,195,264*713) = 323,687,860,134,158,442,748,263,439,132,523 g/win.

---

## 4. Phase 2 (`B_WIN_P2_TOT = 10,668,168,279,508,627,089,195,147,933,704,553,756,067` g/win = `0.027658 D_46/draw`), Zero-RAM Proof & Grand Total

### 4.1 Phase-2 Per-Site Worst-Case Matrix
Every Phase-2 loop (`sh`, `sl`, `st`, `so`, `si`, `m < 1024`, `l < 64`) explicitly bills `iterations + 1` terminating exit tests and `+1` decisions. The `2 * R46_CAP_G1` (`6` calls/win) `compress46_reg` calls are billed strictly once under `target_compressions` (`N_46 = 80,606`, disjoint partition).

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call AST Ops (`cat:count`) | Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `A1_win_ctrl` | `1` | `1,237,944,761,669,877,543,322,255,370` | `9,903,558,093,359,020,346,578,043,008` | `int32_add:81129947900797099165174835707904, int32_ucompare:81130257386987516634560666271745, int64_add:2, int64_equal:2, int64_ucompare:2` | `22,635,327,574,604,757,937,450,677,683,881,863` |
| `A2_rng_sha256_ctr` | `162,259,276,829,213,363,391,578,010,288,128` | `4` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512, int64_add:4, int64_equal:3, int64_or:4` | `23,194,152,326,351,904,230,009,118,680,636,456,960` |
| `A2_b0_cv1_prep` | `81,129,638,414,606,681,695,789,005,144,064` | `10` | `4,096` | `int32_add:444, int32_and:284, int32_not_equal:80, int32_or:512, int32_ucompare:2, int32_xor:376, int64_and:128, int64_or:64, int64_select:80, int64_xor:192` | `13,258,530,028,268,682,349,452,622,376,663,515,136` |
| `A3_mlin_k32_bs64` | `83,076,749,736,557,242,056,487,941,267,521,536` | `4` | `384` | `int32_add:8, int32_and:76, int32_not_equal:69, int32_or:7, int32_select:2, int32_subtract:1, int32_ucompare:1, int32_xor:6, int64_and:274, int64_not_equal:1, int64_or:762, int64_select:97, int64_ucompare:1, int64_xor:305` | `9,544,687,777,233,061,539,869,899,572,225,549,271,040` |
| `A3b_w0_alive_scan64` | `7,980,378,539,700,518,912,000,000,000,000,000` | `132` | `224` | `int32_add:64, int32_or:1, int32_ucompare:65, int64_add:1, int64_and:64, int64_not_equal:64, int64_ucompare:64` | `381,549,878,361,621,509,701,632,000,000,000,000,000` |
| `A4a_confirm_mlin_wc` | `7,980,378,539,700,518,912,000,000,000,000,000` | `36` | `4,608` | `int32_add:120, int32_and:128, int32_equal:68, int32_not_equal:52, int32_or:178, int32_select:96, int32_subtract:128, int32_ucompare:2, int32_xor:294` | `705,066,443,982,540,845,875,200,000,000,000,000,000` |
| `A4c_confirm_out_wc` | `3` | `4` | `2,112` | `int32_not_equal:1, int32_or:7, int32_xor:8` | `20,673` |

### 4.2 Phase-2 Category Reconciliation (`B_WIN_P2_TOT = 10,668,168,279,508,627,089,195,147,933,704,553,756,067` g/win)
| Ledger Category ID | Per-Win Count | Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `2,266,461,904,698,867,598,066,945,829,432,721,408` | `154` | `349,035,133,323,625,610,102,309,657,732,639,096,832` |
| `p2_int32_and` | `7,399,900,625,238,043,735,658,931,584,426,311,680` | `32` | `236,796,820,007,617,399,541,085,810,701,641,973,760` |
| `p2_int32_equal` | `542,665,740,699,635,286,016,000,000,000,000,000` | `63` | `34,187,941,664,077,023,019,008,000,000,000,000,000` |
| `p2_int32_not_equal` | `6,153,765,786,960,045,219,857,331,067,870,511,107` | `63` | `387,687,244,578,482,848,851,011,857,275,842,199,741` |
| `p2_int32_or` | `2,165,793,912,518,338,408,499,330,478,749,253,653` | `32` | `69,305,405,200,586,829,071,978,575,319,976,116,896` |
| `p2_int32_select` | `932,269,839,284,364,299,664,975,882,535,043,072` | `96` | `89,497,904,571,298,972,767,837,684,723,364,134,912` |
| `p2_int32_subtract` | `1,104,565,202,818,223,662,792,487,941,267,521,536` | `154` | `170,103,041,234,006,444,070,043,142,955,198,316,544` |
| `p2_int32_ucompare` | `618,005,501,430,708,210,040,514,079,944,081,409` | `125` | `77,250,687,678,838,526,255,064,259,993,010,176,125` |
| `p2_int32_xor` | `2,958,273,282,871,745,366,841,032,254,806,818,840` | `32` | `94,664,745,051,895,851,738,913,032,153,818,202,880` |
| `p2_int64_add` | `8,629,415,647,017,372,365,566,312,041,152,514` | `314` | `2,709,636,513,163,454,922,787,821,980,921,889,396` |
| `p2_int64_and` | `23,284,158,248,074,587,189,102,756,899,959,341,056` | `64` | `1,490,186,127,876,773,580,102,576,441,597,397,827,584` |
| `p2_int64_equal` | `486,777,830,487,640,090,174,734,030,864,386` | `127` | `61,820,784,471,930,291,452,191,221,919,777,022` |
| `p2_int64_not_equal` | `593,820,976,277,390,452,424,487,941,267,521,536` | `127` | `75,415,263,987,228,587,457,909,968,540,975,235,072` |
| `p2_int64_or` | `63,310,324,633,222,470,128,125,908,054,221,783,040` | `64` | `4,051,860,776,526,238,088,200,058,115,470,194,114,560` |
| `p2_int64_select` | `8,064,935,095,519,221,014,014,993,423,361,114,112` | `192` | `1,548,467,538,339,690,434,690,878,737,285,333,909,504` |
| `p2_int64_ucompare` | `593,820,976,277,390,452,424,487,941,267,521,538` | `253` | `150,236,706,998,179,784,463,395,449,140,682,949,114` |
| `p2_int64_xor` | `25,353,985,560,225,563,310,114,413,575,581,728,768` | `64` | `1,622,655,075,854,436,051,847,322,468,837,230,641,152` |
| `p2_ctrl_wb_frame_direct` | `1` | `direct` | `218,046,409,318,015,671,801,514,718,774,406,711,337` |
| `target_compressions` (`compress46_reg`) | `6` | `80,606` | `483,636` |
| **Phase-2 Per-Win (`B_WIN_P2_TOT`)** | — | — | **`10,668,168,279,508,627,089,195,147,933,704,553,756,067`** |

Table 4.2C (Phase-2 Call-Frame Mux; `init_rng_seed_cv`, `phase1_collect_routeB_cores`, `phase2_online_r46` appear once in Table 4.4):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls/Win | g/Call | Gates/Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r46v4_mlin_k32_top6_bs64` | `1` | `3232` | `64` | `83,076,749,736,557,242,056,487,941,267,521,536` | `3` | `249,230,249,209,671,726,169,463,823,802,564,608` | run_subwindow_r46 (single call site in m loop -> K_f=1 = 3 g/call!) |
| `compress46_reg` | `2` | `768` | `256` | `6` | `2,566` | `15,396` | confirm_candidate_r46 (hl, hr) |
| `confirm_candidate_r46` | `1` | `896` | `32` | `7,980,378,539,700,518,912,000,000,000,000,000` | `3` | `23,941,135,619,101,556,736,000,000,000,000,000` | run_subwindow_r46 (M_max=1 K=32 trigger confirm, capped at R46_SUB_CAP_TRIG) |
| `run_subwindow_r46` | `1` | `0` | `32` | `4,503,599,627,370,496` | `3` | `13,510,798,882,111,488` | run_window_r46 (2^52 sub-windows of 2^70 draws) |
| `run_window_r46` | `1` | `0` | `32` | `1` | `3` | `3` | phase2_online_r46 (A1) |
| `sha256_ctr_rng_u256` | `3` | `32` | `256` | `162,259,276,829,213,363,391,578,010,288,128` | `713` | `115,690,864,379,229,128,098,195,121,335,435,264` | run_subwindow_r46 (dom=2u, dom=3u) + phase1_run_subwindow (dom=1u) |

[LEDGER-CITE:P2_DIRECT_SUM] p2_ctrl_wb_frame_direct = 3*1,674,470,928,345,323,827,382,353,510,484,934,678 (dc) + 3*70,878,044,761,257,232,636,116,829,499,643,926,848 (wb) + 388,862,249,208,002,411,017,169,744,020,126,759 (Table 4.2C call-frame mux: r46v4_mlin_k32_top6_bs64:83,076,749,736,557,242,056,487,941,267,521,536*3 + compress46_reg:6*2566 + confirm_candidate_r46:7,980,378,539,700,518,912,000,000,000,000,000*3 + run_subwindow_r46:4,503,599,627,370,496*3 + run_window_r46:1*3 + sha256_ctr_rng_u256:162,259,276,829,213,363,391,578,010,288,128*713) = 218,046,409,318,015,671,801,514,718,774,406,711,337 g/win.

### 4.3 Zero-Addressed-Memory & Pointer-Target Proof (`0` RAM Banks, `0` `addressed_memory_caps`)
[LEDGER-CITE:PTR_TARGET_AUDIT] Zero dynamically indexed RAM arrays exist anywhere in r46_p10_v4.c (0 addressed_memory_caps rows across Phases 0/1/2): init_rng_seed_cv, sha256_ctr_rng_u256, all Phase-1 functions (phase1_run_window/subwindow, dfs20_b0..b30, eq19..13_hit, try_f17, r46_find_w11_for_d11, verify_phase1_core_r46), r46v4_mlin_k32_top6_bs64, r46v4_recover_w1_k32, and confirm_candidate_r46 operate strictly on plain scalars/by-value structs; store_u32_be writes externally visible g_r46_out_m0/m1[0..127] at compile-time literal offsets (billed inline in A4c wb=2,112).

| Callee (`r46_p10_v4.c`) | `K_f` | Pointer/Array Args | Physical Target | RAM Access |
|---|---:|---|---|---|
| `init_rng_seed_cv`, `sha256_ctr_rng_u256` | `1`/`3` | None | `g_rng_cv0..7`, `g_rng_c0..c3` | Zero |
| `dfs20_b0..b30`, `phase1_*`, `verify_phase1_core_r46` | `1`/`2`/`10` | None (by-value) | `g_o_*`, `g_p1_*`, `g_c_*`, `g_sub/win_*` | Zero |
| `r46v4_mlin_k32_top6_bs64`, `confirm_candidate_r46` | `1` | None (by-value) | Register `u64`/`u32` + `g_c_*` | Zero |
| `store_u32_be` (`ALWAYS_INLINE`) | inl | `u8 *dst` | `g_r46_out_m0/m1[0..127]` (literal offsets) | Constant (`A4c wb=2,112`) |

### 4.4 Circuit Lowering Proofs, `top_level_dispatcher` (`Table 4.4`), & Grand Total
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean Gate Lowering (collision-gates-v3, NOT/wiring=0g): 1b 2:1 MUX=3g; w-bit write-enable=3*w g (wb); 1-hot control-decode=3g/site (dc); K_f-site LOCAL_NOINLINE call-frame=3*(K_f-1)*W_a+(K_f-1)*W_r+3*K_f g/call (each shared startup frame billed once); BitSlice-Unified v4 (Table 2.5A): bool_S0_64=64 XOR, bool_S1_64=64 XOR, bool_slice1_w20_0..31=91g, bool_cond_tog<=4 XOR, bool_lfsr5=1 XOR, bool_eq5_1=4g, bool_inc21=39g, bool_inc23=43g (verified in live C KAT); 0 static const arrays, 0 RAM tables, 0 zero-cost RNG rows.
[LEDGER-CITE:C99_INT32_PROMOTION] Strictly 32-bit/64-bit integer_caps_by_width ONLY (0 int8_*/int16_* categories; u32/u64 arithmetic everywhere; output bytes billed via A4c wb=2,112).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons in r46_p10_v4.c; all counters/guards are unsigned u32/u64 covered by int32_ucompare and int64_ucompare.
- **Top-Level Entry-Point Dispatcher (`top_level_dispatcher`, `count = 1`):**

| Lowered C99 Operation (`top_level_dispatcher`) | Basis | Gates |
|---|---|---:|
| `r46_p10_v4_attack(): g_ncores = 0u` | `3*32` wb | `96` |
| `r46_p10_v4_attack(): g_r46_found = 0u` | `3*32` wb | `96` |
| `r46_p10_v4_attack(): call init_rng_seed_cv(seed0..seed3)` | `K_f=1` frame | `3` |
| `r46_p10_v4_attack(): call phase1_collect_routeB_cores()` | `K_f=1` frame | `3` |
| `r46_p10_v4_attack(): if (!ret_p1) return 0u` | `eq(63)+dc(3)+wb(96)` | `162` |
| `r46_p10_v4_attack(): return phase2_online_r46()` | `frame(3)+dc(3)+wb(96)` | `102` |
| `phase1_collect_routeB_cores(): hi=0ULL; lo=0ULL` | `3*128` wb | `384` |
| `phase1_collect_routeB_cores(): final while exit compare` | `2*253+127+6` | `639` |
| `phase1_collect_routeB_cores(): return (g_ncores>0u)?1u:0u` | `125+96+96+3` | `320` |
| `phase2_online_r46(): hi=0ULL; lo=0ULL` | `3*128` wb | `384` |
| `phase2_online_r46(): final while exit compare` | `2*253+127+6` | `639` |
| `phase2_online_r46(): return 0u` | `dc(3)+wb(96)` | `99` |
| **Total `top_level_dispatcher`** | `462 + 1,343 + 1,122 = 2,927` | **`2,927`** |

- **Grand Total:** `B_P0_INIT (141,043) + P1_G_WIN (2665276596835584569526753830435874423) * B_WIN_P1 (792,878,189,264,892,932,443,631,337,799,440) + R46_G_WIN (4519224309792657981367991164) * B_WIN_P2_TOT (10,668,168,279,508,627,089,195,147,933,704,553,756,067) + 2,927` = **`2,161,451,527,418,808,660,601,913,272,410,794,271,721,149,218,595,653,749,532,771,667,259,078` g** -> **`time_log2 = board_score = 214.178430580496`**.

---

## 5. Statistical Analysis (`H4`, `H1/H2`, `H3/H5/H6/H11`), Sensitivity, `r31` Calibration, & 7 Public-Seed Experiments

### 5.1 Declared `H4_r46_v4 = 205.853137 b` per Fresh-PRF `S_23` Outer (`H4-phase1-core`)
Define `rho_j = mu_prod,j / mu_Q,j`, `delta_j = 1 - min(1, rho_j)`, and charged effective chain ratio `rho_chain_eff = prod_j (1 - delta_j) = prod_j min(1, rho_j) = 2^(-Delta_P1)` (raw `prod_j rho_j >= rho_chain_eff`). Per fresh-PRF `S_23` outer (`2^25` leaves): exact 100%-coverage `J_8(sh0) = 204.717210 b` + exact Rao-Blackwellized full-32b `L7 eq12` simultaneous 99% EB union bound across ALL `63/63` active pairs (`4.58B` word-evals, receipt `e5715e39593d7ab94087e013b901f5ccc4cca1113d416becf1f998e2eba0287f`, `weighted_mean = 0.91027180` [`+0.135631 b`], **`joint_99_EB = 0.91008475` [`+0.135927 b` charged verbatim!]**) = `H4_BASE_B = 204.853137 b`, PLUS explicit declared collective floor **`rho_chain_eff >= 0.500000` (`Delta_P1 = +1.000000 b`)** -> **`H4_r46_v4 = 205.853137 b/outer`**. With `P1_G_WIN = 2665276596835584569526753830435874423` (`2^207.003697` outers), `lam_LCB = 2.220000`, `p_eb99_bg1 = 0.852489`, `p_os99_288 = 0.872822`, `p_os99_strat = 0.837194` (fixed `FORTRESS-3B` keeps `p_os99_288 = 0.4170` & `p_os99_strat = 0.4000 > 0.39` at `rho_chain_eff = 1/8` / `+3.00 b`!).
- **Route-Own `70.37T`-Leaf Assay & Three-Width Trend (`F-CRYPTO-05`, Participant-Run, `d7618207a5f6789c5ad63debfe28730d6970e6e7201d7d3ac2a9761df81ec644`):** `96 x 16,384`-outer (`52.78T` leaves, `verify_bad = 0`) full-32b `eq19`: **`12,415 / 12,288.0` (`rat = 1.010335`, `LCB99_t95 = 0.972544 >> 0.50`)** + `524,288`-outer census (`4,132 / 4,096.0`, `rat = 1.008789`). Three-width `eq18` over `24,830` full-32b `eq19` evals: `lo8 = 80/96.99 (0.8248)`, `lo12 = 4/6.06 (0.6598)`, `lo16 = 0/0.379` (in-sandbox `eq19` `lo6/lo8` ratios `1.02486/1.06600`). Reduced-width checks are diagnostic-only; full-width transfer remains a declared premise under `H4-phase1-core` with `+1.000000 b` paid floor and `+3.1276 b` fixed cushion.

| Sequential Link (`R46 v4b`, Per Fresh-PRF `S_23` Outer) | Exact/Pt (b) | Charged (b) | Source |
|---|---:|---:|---|
| `1. Stage-0 eq19` (`1,024 w21_base x 32,768 F_20_jt sh0`) | `7.000000` | `7.000000` | Exact `2^-7` + `70.37T`-leaf full-32b assay (`12,415/12,288`, `LCB99=0.9725`) |
| `2. Exact eq18..eq12` (`F_18(2)`, `202 F_17_live`, `63` pairs) | `197.717210` | `197.717210` | Exact `(2*4*10,205,120)/2^224`, `0.0000 b` `F_17` cap loss |
| `3. L7 eq12 Clustering` (`63/63` pairs Rao-Blackwellized) | `+0.135631` | `+0.135927` | Exact `4.58B`-eval 99% EB union bound charged verbatim |
| **Collective Floor (`rho_chain_eff >= 0.50`)** | `+1.000000` | `+1.000000` | Conservative deep-link transfer floor -> **`205.853137 b/outer`** |

**Table 5.1A — `H4` Fixed-Bound Sensitivity (FIXED `P1_G_WIN`, `R46_G_WIN`; `Delta_P1` Above `204.8531 b`):**

| Scenario | True `H4` | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| Point (`204.8528 b`) | `204.8528 b` | `0.9676` | `0.9281` | `0.9451` | `PASS >= 0.39` | `213.2100 b` |
| `L7 EB99` Baseline (`rho_chain_eff=1.0000`) | `204.8531 b` | `0.9676` | `0.9281` | `0.9451` | `PASS >= 0.39` | `213.2103 b` |
| `0.90x` floor (`rho_chain_eff=0.900000`, `lam=3.9960`) | `205.0051 b` | `0.9612` | `0.9219` | `0.9388` | `PASS >= 0.39` | `213.3560 b` |
| `0.90^3=0.7290` (`+0.4560 b`) | `205.3091 b` | `0.9407` | `0.9023` | `0.9188` | `PASS >= 0.39` | `213.6491 b` |
| **SUBMITTED (`rho_chain_eff=0.500000`, `+1.0000 b`, `lam=2.2200`)** | `205.8531 b` | `0.8728` | `0.8372` | `0.8525` | `PASS >= 0.39` | `214.1784 b` |
| Stress `rho_chain_eff=0.2500` (`+2.0000 b`) | `206.8531 b` | `0.6565` | `0.6297` | `0.6412` | `PASS >= 0.39` | `215.1623 b` |
| **FORTRESS-3B `rho_chain_eff=0.1250` (`+3.0000 b`)** | `207.8531 b` | `0.4170` | `0.4000` | `0.4073` | `PASS >= 0.39` | `216.1541 b` |
| Boundary `p_os99_strat` (`+3.0486 b`; row `+3.0491 b`) | `207.9022 b` | `0.4065` | `0.3899` | `0.3970` | `BELOW-0.39` | `216.2029 b` |
| Boundary `p_os99_288` (`+3.1276 b`, `rho_chain_eff=0.11442`) | `207.9812 b` | `0.3899` | `0.3740` | `0.3808` | `BELOW-0.39` | `216.2815 b` |
| Severe `rho_chain_eff=0.0625` (`+4.0000 b`) | `208.8531 b` | `0.2372` | `0.2276` | `0.2317` | `BELOW-0.39` | `217.1500 b` |

**Table 5.1B — Online (`H1/H2/H3/H5`) & `H12` Fixed-Bound Sensitivity:**

| Scenario | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | `min p_coh` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED (`0.0000 b`)** | `0.8728` | `0.8372` | `0.8525` | `0.8453` | `PASS >= 0.39` | `214.1784 b` |
| `-0.5000 b` (`0.707x`) | `0.8565` | `0.8255` | `0.8491` | `0.8296` | `PASS >= 0.39` | `214.1917 b` |
| `-1.0000 b` (`0.500x`) | `0.8152` | `0.7930` | `0.8349` | `0.7896` | `PASS >= 0.39` | `214.2103 b` |
| `-2.0000 b` (`0.250x`) | `0.6440` | `0.6423` | `0.7295` | `0.6238` | `PASS >= 0.39` | `214.2719 b` |
| Past `p_os99_strat < 0.39` (`-3.2158 b`, cross `-3.2153 b`) | `0.3813` | `0.3899` | `0.4747` | `0.3693` | `BELOW-0.39` | `214.4232 b` |
| Past `p_os99_288 < 0.39` (`-3.1723 b`, cross `-3.1718 b`) | `0.3899` | `0.3984` | `0.4845` | `0.3776` | `BELOW-0.39` | `214.4157 b` |
| Drop all 7 public-seed runs (`H12`, `0.0000 b`) | `0.8728` | `0.8372` | `0.8525` | `0.8453` | `PASS >= 0.39` | `214.1784 b` |

### 5.2 Standard-IV `p = 10` Binding & `2^33`-Draw Zero-RAM `K = 32` `M_lin^(-1)` Live Audit (`cf9b6d334f62b20c9e8aa0b6f03079d0bd70d88f2ed303f81caabf8a1db5cce2`)
`verify_r46_v4_binding_path.py` checks `8,192/8,192` messages (`p = 10`, separable MITM, `r46v4_recover_w1_k32`, 46R tail; enters no bound); `verify_r46_v4_fips_s32_witness.py` verifies `19` distinct 8-bit digest-XOR-mask pairs (`backsolve_s10_ok = 19/19`; enters no bound). Participant-run `2^33`-draw (`131,072` real `CV_1`s x `65,536` `W[0]`s) live audit: **`12,830,764`** exact `K = 32` hits (`E = 12,827,266.0`, `rat = 1.000273`, `mean = 97.8910`, `var = 97.3686`, **`Fano = 0.9947`**, `max = 142`, `replay_bad = 0`), `0/160` biased `W[17..21]'` bits (`max_|z| = 2.5036`), joint `H2` ratios `0.990–1.003`.

### 5.3 Participant-Run Archival `288`-Core (`3 x 96`) 46R Panel (`H3`, `H5`, `H6`, `H11`), Order-Stat LCB, Exact `H11` Composition (`F-CRYPTO-02`), & Two-Arm CI (`F-CRYPTO-04`)
Pre-declared consecutive schedule (`cid = 0..287`, `COH_SEEDS = (0x202612274630C001, 0x202612274630C102, 0x202612274630C203)`, `src_seed = COH_SEEDS[cid//96] ^ ((cid+1)*0xD1B54A32D192ED03ULL)`): **`288/288` retained (`0` dropped, zero outcome selection)**, evaluated with exact `256`-state `2^32` DP `sum_sg_64(c_i)` + unmodified `expand46` (`N_0 = 131,072, BF1 = 262,144, denom = 2^35, bad0 = 0, berr = 0`; archival JSONL SHA-256 `ab2f6d93c1d29dddff21f50949de942fdab1c9a4233fbbdf640520b25dbd9dd1`, canonical 288-row JSONL SHA-256 **`e1f69cead922611761839dca7276dc1146ce3068a118f0ec64c2097ff45340bc`**). **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness` (no bound depends on any public-seed experiment):**
- **Panel & Stationarity:** `32,590` 46R convergences (`p_fl_mean = 2^-28.177783`), `R_mean = 18.271914` (`[3,285,436, 3,750,784]`), `prod_mean = 2^-23.986240`, `P(F_31|46R) = 4,053/32,590 = 0.124363`, Cohort means `2^-23.9789/2^-24.0224/2^-23.9860`, ANOVA `F(2,285) = 1.8989`, 90% TOST **`0.084569 b < 0.100 b`**.
- **Jensen, LTV, & `99.0%` LCBs Under `H6` (`-5e-5` cap deduction):** Concavity gives `E[hat_g(C)] <= E[g_1(C)]`; LTV gives `Var(hat_g) = Var(E[hat_g|C]) + E[Var(hat_g|C)]`. Pooled `B_g = 1.0` `EB99`: **`p_eb99_bg1 = 0.852489`**; `n = 288` Order-Stat `99.0%` LCB (`delta_99 = 0.0158630101`): **`p_os99_288 = 0.872822`**; Stratified `96/96/96` (`delta_strat = 0.0576838083`): **`p_os99_strat = 0.837194`**; single-cohort LCBs `[`0.847194`, `0.845349`, `0.847948`]` (all `> 0.770`).
- **Exact `M_max = 1` Two-Phase Composition (`H11`, `F-CRYPTO-02`):** Across `N_outer = 2^86` disjoint counter-indexed fresh-PRF outers/win (`H1`/`H-PRG`) with declared `p_outer >= 2^-205.853137 = 1.076542e-62`, cross-outer independence gives `p_win = 1 - (1 - p_outer)^(2^86) >= 1 - exp(-2^86 * p_outer) >= 8.329341887577e-37 >= 2.220000 / P1_G_WIN`. Cross-window independence gives `N ~ Bin(P1_G_WIN, p_win)` with `E[N] >= lam_LCB = 2.220000`, so `P(N >= 1) = 1 - (1 - p_win)^P1_G_WIN >= 1 - exp(-lam_LCB) = 0.891390891175` (`P(N=0) <= 1.086e-01`). Stopping on `C_1` (`M_max = 1`) and testing against domain-separated `sha256_ctr_rng_u256(2u/3u)` gives `P(coll) >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL`.
- **Two-Arm Reduced-Scale Selection Observation (`F-CRYPTO-04`, `verify_r46_v4_h6_panel_provenance.py` — Enters No Bound):** `288/288` digests + `6` archival cores (`live_r46_hits = 3`, `live_biject_err = 0`) + `255`-trial (`510` slots/arm) Arm A (`13/4,080` `E8`, `4080/4,080` `tail8`, `arch_col = 0`) vs Arm R (`499` emitted, `11` `rt_no_core`, `21/3,992` `E8`, `3992/3,992` `tail8`, `biject_err = 0`): Newcombe 95% CI `E8` `-0.00207 [-0.00514, +0.00082]`, `tail8` `+0.00000 [-0.00094, +0.00096]`. Tolerated `H6` shift: `-3.2153 b` (`strat`) / `-3.1718 b` (`pooled`). **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Complete `288`-core raw archival table (`cid:sum_sg_64/fl_r46/fl_f31`; `cohort=cid//96`, `prod_i=(sum_sg_64/190464)*(fl_r46/2^35)`, `g1_i=1-exp(-1.360916e+08*prod_i)`; canonical JSONL SHA-256 `e1f69cead922611761839dca7276dc1146ce3068a118f0ec64c2097ff45340bc` re-verified in `verify_r46_v4_h6_panel_provenance.py`):
```text
0:3446528/100/9 1:3499416/140/12 2:3719384/113/13 3:3708008/124/10 4:3350464/119/13 5:3494972/113/13 6:3536352/113/18 7:3529020/80/11
8:3394064/120/15 9:3388312/110/18 10:3316352/118/13 11:3585128/103/5 12:3581472/129/13 13:3500064/128/18 14:3346776/111/14 15:3526864/98/16
16:3394394/93/7 17:3450080/123/22 18:3324420/132/22 19:3366210/88/12 20:3436536/99/10 21:3620720/102/13 22:3431513/147/21 23:3433396/101/15
24:3410519/122/12 25:3323744/110/13 26:3399824/108/9 27:3320352/127/11 28:3300708/103/14 29:3504392/105/12 30:3580784/120/18 31:3446744/139/21
32:3571984/104/16 33:3454076/112/10 34:3652034/105/14 35:3459354/118/17 36:3449968/115/11 37:3720632/121/14 38:3397390/133/18 39:3599104/128/13
40:3517736/103/12 41:3299035/113/16 42:3299528/119/14 43:3728184/121/12 44:3394997/136/14 45:3634280/103/8 46:3383668/114/21 47:3734416/104/13
48:3540812/110/7 49:3386017/101/11 50:3410296/125/13 51:3679178/123/13 52:3447200/107/19 53:3556312/120/21 54:3743512/88/12 55:3692776/105/13
56:3525392/112/14 57:3296934/116/16 58:3598592/109/15 59:3552024/94/8 60:3559496/103/16 61:3692800/121/11 62:3496178/125/10 63:3331036/118/17
64:3438010/125/17 65:3593640/147/16 66:3318440/96/15 67:3420916/122/12 68:3450144/105/16 69:3553052/111/19 70:3527008/150/14 71:3405656/101/8
72:3480412/101/13 73:3465167/94/14 74:3528360/117/15 75:3565664/108/16 76:3591320/114/15 77:3574302/121/17 78:3605856/127/18 79:3466760/113/18
80:3576924/116/10 81:3723144/101/12 82:3482836/111/18 83:3728120/125/22 84:3743872/149/19 85:3572432/120/15 86:3377704/101/11 87:3362773/113/16
88:3507936/113/13 89:3445800/110/15 90:3421843/112/17 91:3346500/109/11 92:3357416/110/21 93:3431834/122/16 94:3403288/99/11 95:3501352/129/17
96:3339688/104/20 97:3323014/116/18 98:3520482/122/17 99:3435908/124/16 100:3515520/127/22 101:3387740/104/14 102:3643070/110/12 103:3449998/115/12
104:3588580/118/10 105:3411210/109/14 106:3407412/123/10 107:3462416/116/11 108:3451660/98/11 109:3438910/115/12 110:3602072/86/5 111:3570168/116/19
112:3608760/112/8 113:3426088/114/13 114:3287028/120/15 115:3463786/107/12 116:3317183/127/14 117:3609192/91/17 118:3301392/113/19 119:3285436/112/13
120:3447292/124/13 121:3420078/94/8 122:3511296/105/7 123:3332537/119/11 124:3600464/109/10 125:3446600/98/12 126:3544408/116/16 127:3384856/116/16
128:3461136/100/13 129:3396242/114/12 130:3436208/87/13 131:3319316/123/14 132:3704964/114/12 133:3338526/113/10 134:3672680/102/10 135:3478056/117/17
136:3450688/116/8 137:3425102/99/15 138:3297072/135/18 139:3363257/103/16 140:3512752/103/11 141:3518272/102/9 142:3373232/107/13 143:3505112/124/16
144:3387967/116/17 145:3314204/102/10 146:3328086/112/9 147:3447212/92/11 148:3454428/106/15 149:3482368/122/16 150:3739400/117/11 151:3314040/106/15
152:3398940/117/12 153:3470580/114/18 154:3388376/147/15 155:3358976/99/11 156:3501736/115/17 157:3396816/118/15 158:3642092/98/15 159:3507536/114/11
160:3450640/101/17 161:3729928/127/11 162:3565968/121/15 163:3477552/103/12 164:3429992/98/13 165:3392947/123/15 166:3364264/110/18 167:3668266/137/20
168:3322079/129/17 169:3625818/116/15 170:3569032/93/14 171:3318192/109/13 172:3421260/121/11 173:3333316/112/9 174:3444888/117/7 175:3679472/84/6
176:3598104/123/20 177:3439164/111/17 178:3591368/120/17 179:3657784/99/8 180:3398864/110/11 181:3308904/120/11 182:3561804/121/17 183:3451840/114/12
184:3398177/75/16 185:3531386/89/9 186:3379217/119/13 187:3745272/114/13 188:3321468/103/12 189:3739744/128/13 190:3338052/110/15 191:3399872/122/21
192:3720752/103/16 193:3430656/112/15 194:3425478/118/15 195:3409023/106/18 196:3395410/127/12 197:3371766/118/17 198:3306512/113/13 199:3374792/137/22
200:3338716/90/12 201:3346282/114/8 202:3295960/102/9 203:3613104/114/12 204:3580748/108/16 205:3396653/125/17 206:3531320/108/18 207:3613544/117/13
208:3420840/106/13 209:3504608/122/14 210:3477376/107/8 211:3411825/116/15 212:3625936/114/14 213:3371630/114/16 214:3382652/102/12 215:3338992/117/13
216:3613320/112/15 217:3584840/116/19 218:3561936/113/14 219:3698092/96/16 220:3314696/121/12 221:3718902/119/21 222:3563464/107/16 223:3750784/100/21
224:3607920/118/14 225:3448402/101/12 226:3463224/97/8 227:3621664/122/6 228:3436298/108/21 229:3411544/108/16 230:3622728/108/12 231:3296748/118/15
232:3502336/91/10 233:3724432/99/24 234:3330437/109/12 235:3507368/112/16 236:3583000/112/15 237:3442912/120/10 238:3448180/128/23 239:3334548/123/18
240:3290253/98/10 241:3651320/115/6 242:3452850/123/12 243:3441446/100/8 244:3603128/130/15 245:3621464/100/10 246:3386570/119/19 247:3322952/103/14
248:3451974/131/19 249:3709692/91/13 250:3722836/115/15 251:3421944/120/13 252:3310332/116/18 253:3323156/131/13 254:3618976/131/16 255:3547632/103/9
256:3389590/118/11 257:3496992/94/10 258:3439331/133/18 259:3465304/101/17 260:3439520/112/18 261:3298504/132/16 262:3383411/122/12 263:3462571/129/16
264:3491920/109/9 265:3313444/130/17 266:3474800/115/17 267:3481728/110/16 268:3638248/105/17 269:3543420/107/18 270:3392392/121/15 271:3570664/104/12
272:3550368/131/19 273:3408508/104/16 274:3310048/106/13 275:3450748/130/18 276:3741404/130/19 277:3711040/134/18 278:3313306/107/9 279:3317764/111/18
280:3363776/100/11 281:3574112/137/17 282:3402328/94/5 283:3604888/129/17 284:3436280/117/11 285:3692280/120/18 286:3432536/117/15 287:3525568/118/17
```

### 5.4 Methodology Calibration on `sha256-r31` (Not Declared as a 46R Experiment)
Pre-declared end-to-end two-phase `B_0 -> CV_1` calibration on `sha256-r31` realized `12/12` distinct complete 128-byte ordinary collisions at `1.0367x` (`+0.0521 b`) of predicted cost (archived 128-byte witness re-verified bit-exact in `verify_r46_v4_fips_s32_witness.py` as `r31_cal_wit_ok = 1`). Cited strictly as methodology calibration; not a 46-round experiment.

### 5.5 Seven Pure-Python Public-Seed Experiments (`H12`, `63,121 B <= 65,536 B`, `2x` Byte-Identical — Enters No Bound)
Public-seed derivation (`hashsmash-public-seed-v1`, `target_config_sha256 = f84cc6899e4325886dd4fc21f7fcb1101ccd7943246f965667d9d7ec2dd8d444`): pure-Python stdlib checks only (zero `subprocess`/`gcc`/file reads); C99 compilation, ELF/KAT, and AST gate counts are participant-run evidence. Removing all 7 runs shifts bounds by `0.0000 b`. Verbatim Trial-0 observations:
1. **`r46-p10-v4-consistency`** (`70b7c49583e39e4576e1c2547ccd9890a82cd79272b718b3d3e5d2322edc0ccf`, H11 `147/256`; enters no bound): `{"c46_ok":1,"core23_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f20_32k_ok":1,"f19_f18_f15_f14_ok":1,"f17_live_cnt":202,"f10_d11_k6_ok":1,"j8_exact_b":204.71721,"bern_pair":162847.71,"cp_eq19":5307.73,"bern_trig_e6":352.58,"all_kat_ok":1}`
2. **`r46-p10-v4-fips-s32-witness`** (`d77e0df0f9f44ffe2bdfbda8a80a88b3f709581dc9a7e286c15a5702fa3ff55c`; enters no bound): `{"fips_sched_dw_ok":1,"s23_core_ok":1,"s24_r23_det_ok":1,"s31_only_h_msb":1,"s32_r31_cancel_eq":1,"s46_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":192,"p2_prefix_hits":53,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. **`r46-p10-v4-h1h2-h3-smc`** (`a13ebe2407ea57fd3c42f147d91dca7aa4bd9c393d9037b56b972c94500e4b7e`; enters no bound): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r46_eq":3,"smc_f31_46r":1,"smc_pool_b":27.585,"h1_col24":107,"h1_hit16":0,"h1_hit12":19,"h2_m17_cnt":920,"h2_f31_cnt":4090,"h2_joint_cnt":105,"h2_exp_prod":114.83,"h2_cp99_rat_lo":0.6458,"complete":1}`
4. **`r46-p10-v4-h4-eq19-live`** (`8d115958de4ac3dfcd5dde9279ca492efc9f35eab75f9632bd5c20ab15d0a93c`, agg `4,336` outers/arm `lo6 rho=1.02486`, `lo8 rho=1.06600`; diagnostic-only, enters no bound): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":992,"q_lo6":928,"rho_lo6":1.06897,"lcb99_lo6":0.96197,"prod_lo8":288,"q_lo8":220,"rho_lo8":1.30909,"lcb99_lo8":1.06335,"n_bridge_fail":0,"complete":1}`
5. **`r46-p10-v4-iv-to-s10-binding`** (`05e3b99b6a5831aebed8e9ce534b03b3fdf277d515e8773359510e94468f72b4`; enters no bound): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k32_rec_ok":32,"tail46_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. **`r46-p10-v4-h6-panel-provenance`** (`2408b2fdac22dde009a88c86077f594c50e184b982466d4c0b7bdd8000517bc8`; enters no bound): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.872822,"p_os99_strat":0.837194,"p_eb99_bg1":0.852489,"coh_min_p_os99":0.845349,"anova_F":1.898897,"tost90_b":0.084569,"f31_given_46r":0.124363,"live_cores":6,"live_r46_hits":3,"live_biject_err":0,"live_p_mean_e9":6.622738,"complete":1}`
7. **`r46-p10-v4-h8-h10-census`** (`b5e463560bfae797f53c4168ce035a23f195e9372d8865452a04df2b1651a8e6`, agg `5,104` DFS calls, `trips_bdet=0/256`; enters no bound): `{"w21_dfs_calls":1024,"leaves_covered":33554432,"pair_steps":5688,"ex1_steps":3466,"eq19_hits":0,"mitm_draws":256,"mitm_k32_trigs":2,"eq8_kat_ok":1,"trips_bdet":0,"complete":1}`

---

## 6. Freestanding Build, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build & Audit (Participant-Run):** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -fstack-usage -c r46_p10_v4.c` PASS; `nm -u` EMPTY; `objdump -d` `0` variable shifts; `0` `static const` arrays (`.rodata* = 12` B inside `text = 162,805` B); `0` runtime-indexed local arrays; `-fstack-usage`: `max_fn = 2,352` B, `p1_chain = 7,640` B, `p2_chain = 3,984` B.
- **Live C KAT (Participant-Run):** `LIVE_R46_V4_C_KAT_PASS c03_fibers=1 d11_w11_38=1 w21_1024xk6_65536=1 slice1_91g_1000=1 inc21_39g_inc23_43g=1 lfsr5_31=1 dfs20_20x32k_bf=1 mlin_k32_262k_hits=379 c46_256=1 sha256_ctr256_fips=1`.
```text
r46_p10_v4.o  :
section                size   addr
.text                158849      0
.data                     0      0
.bss                    640      0
.rodata                  12      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
.eh_frame              3912      0
Total                163484
```
| `.bss` Region (`r46_p10_v4.o`) | Exact Bytes |
|---|---:|
| Single-core scalars `g_c_*` (`M_max=1`, `28 x 4 B`) | `112` B |
| Phase-1 outer/DFS scalars `g_p1_*`, `g_o_*` (`28 x 4 B`) | `112` B |
| CTR-DRBG midstate `g_rng_cv0..7` (`32 B`) + 256-bit counter `g_rng_c0..c3` (`32 B`) | `64` B |
| Output buffers `g_r46_out_m0/m1[128]` + scalar counters (`g_ncores`, `g_r46_found`, `g_win_*`, `g_out_*`, `g_sub_*`) | `344` B |
| ELF alignment padding | `8` B |
| **Total `.bss` (`0 B` RAM tables, `0 B` unitemized)** | **`640` B** |

- **Unified Peak Memory (counting the live scalar register working state in the bytes):** `text (162,805) + data (0) + bss (640) + stack-and-live-state envelope (16,384 B >= max(7,640,3,984) + 256 + 256 + 512 = 8,664 B, which counts the live scalar register working state in the bytes)` = **`179,829` B (`175.6 KiB <= 1,048,576` B, `868,747` B headroom, `0 B` RAM tables)** -> **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R=46 v4b (Champion #03 FORTRESS-3B, ZERO RAM tables, 0 addressed_memory_caps, 100% whole-outer B_det, ZERO CP99): D_46=72546, N_46=80606, M_proc=1, P1_WIN_OUTERS=2^86, P1_WIN_W21=2^96, P1_G_WIN=2665276596835584569526753830435874423, B_P0_INIT=141043, B_WIN_P1=792878189264892932443631337799440, B_pre=2113239681989094357751877304940417942056012548220884581243248999864163 (2^214.145887 D_46), R46_G_WIN=4519224309792657981367991164, WIN_P2_DRAWS=2^122, R46_SUB_CAP_TRIG=1772000000000000000, R46_CAP_G1=3, target_compressions=27115345858755947888207946984, B_WIN_P2_TOT=10668168279508627089195147933704553756067, B_online=48211845429714302850035967470376329665136670374769168289522667391988 (2^208.691962 D_46), top_level_dispatcher=2927, B_TOTAL=2161451527418808660601913272410794271721149218595653749532771667259078, time_log2=214.178430580496, memory_log2_bytes=20 (peak 179829 B <= 1,048,576 B).
[LEDGER-CITE:TARGET_COMP_A5] target_compressions = 2 * R46_CAP_G1 (6 calls/win) * R46_G_WIN (4519224309792657981367991164) = 27115345858755947888207946984 compress46_reg calls at N_46=80606 g/call.
[LEDGER-CITE:P0_int32_add] P0 count=600 (count=1, cap=154 g).
[LEDGER-CITE:P0_int32_and] P0 count=256 (count=1, cap=32 g).
[LEDGER-CITE:P0_int32_or] P0 count=704 (count=1, cap=32 g).
[LEDGER-CITE:P0_int32_xor] P0 count=512 (count=1, cap=32 g).
[LEDGER-CITE:P0_DIRECT] P0 direct (count=1): 3*1 + 3*512 = 1539 g.
[LEDGER-CITE:P1_int32_add] P1/win count=448096587205441960012205222260 x P1_G_WIN=2665276596835584569526753830435874423 (cap=154 g).
[LEDGER-CITE:P1_int32_and] P1/win count=990926404588251768803812536288 x P1_G_WIN=2665276596835584569526753830435874423 (cap=32 g).
[LEDGER-CITE:P1_int32_equal] P1/win count=199278292432110299511009044 x P1_G_WIN=2665276596835584569526753830435874423 (cap=63 g).
[LEDGER-CITE:P1_int32_not_equal] P1/win count=874037359140912962089500198624 x P1_G_WIN=2665276596835584569526753830435874423 (cap=63 g).
[LEDGER-CITE:P1_int32_or] P1/win count=64662809478588167822067051104 x P1_G_WIN=2665276596835584569526753830435874423 (cap=32 g).
[LEDGER-CITE:P1_int32_select] P1/win count=3702999075999628486803456 x P1_G_WIN=2665276596835584569526753830435874423 (cap=96 g).
[LEDGER-CITE:P1_int32_subtract] P1/win count=1128274917317122314083146967232 x P1_G_WIN=2665276596835584569526753830435874423 (cap=154 g).
[LEDGER-CITE:P1_int32_ucompare] P1/win count=84642891463808922310791825929 x P1_G_WIN=2665276596835584569526753830435874423 (cap=125 g).
[LEDGER-CITE:P1_int32_xor] P1/win count=692671295882626655361324502472 x P1_G_WIN=2665276596835584569526753830435874423 (cap=32 g).
[LEDGER-CITE:P1_int64_add] P1/win count=621022405881441934702051330 x P1_G_WIN=2665276596835584569526753830435874423 (cap=314 g).
[LEDGER-CITE:P1_int64_equal] P1/win count=232113757366008801543585794 x P1_G_WIN=2665276596835584569526753830435874423 (cap=127 g).
[LEDGER-CITE:P1_int64_or] P1/win count=309485009821345068724781056 x P1_G_WIN=2665276596835584569526753830435874423 (cap=64 g).
[LEDGER-CITE:P1_int64_ucompare] P1/win count=332120140504022285101177474 x P1_G_WIN=2665276596835584569526753830435874423 (cap=253 g).
[LEDGER-CITE:P1_DIRECT] P1 direct/win: 3*1639545883252795684809093831922 + 3*78927502509671521110234616447680 + 81986714955385492363132308293717 = 323687860134158442748263439132523 g/win x P1_G_WIN=2665276596835584569526753830435874423.
[LEDGER-CITE:P1_BOOL_S01] p1_bool_v4_d1_s01 = 79228162514264337593543950336 * 256 = 20282409603651670423947251286016 g/win x P1_G_WIN=2665276596835584569526753830435874423.
[LEDGER-CITE:P1_BOOL_SLICE1] p1_bool_v4_slice1 = 355164246151773105329490886656*191 + 163607330863370580589883162624*96 + 11456911166186229204177125376*39 + 5277655834302276793222037504*43 = 84216433514228499695632998465536 g/win x P1_G_WIN=2665276596835584569526753830435874423.
[LEDGER-CITE:P2_int32_add] P2/win count=2266461904698867598066945829432721408 x R46_G_WIN=4519224309792657981367991164 (cap=154 g).
[LEDGER-CITE:P2_int32_and] P2/win count=7399900625238043735658931584426311680 x R46_G_WIN=4519224309792657981367991164 (cap=32 g).
[LEDGER-CITE:P2_int32_equal] P2/win count=542665740699635286016000000000000000 x R46_G_WIN=4519224309792657981367991164 (cap=63 g).
[LEDGER-CITE:P2_int32_not_equal] P2/win count=6153765786960045219857331067870511107 x R46_G_WIN=4519224309792657981367991164 (cap=63 g).
[LEDGER-CITE:P2_int32_or] P2/win count=2165793912518338408499330478749253653 x R46_G_WIN=4519224309792657981367991164 (cap=32 g).
[LEDGER-CITE:P2_int32_select] P2/win count=932269839284364299664975882535043072 x R46_G_WIN=4519224309792657981367991164 (cap=96 g).
[LEDGER-CITE:P2_int32_subtract] P2/win count=1104565202818223662792487941267521536 x R46_G_WIN=4519224309792657981367991164 (cap=154 g).
[LEDGER-CITE:P2_int32_ucompare] P2/win count=618005501430708210040514079944081409 x R46_G_WIN=4519224309792657981367991164 (cap=125 g).
[LEDGER-CITE:P2_int32_xor] P2/win count=2958273282871745366841032254806818840 x R46_G_WIN=4519224309792657981367991164 (cap=32 g).
[LEDGER-CITE:P2_int64_add] P2/win count=8629415647017372365566312041152514 x R46_G_WIN=4519224309792657981367991164 (cap=314 g).
[LEDGER-CITE:P2_int64_and] P2/win count=23284158248074587189102756899959341056 x R46_G_WIN=4519224309792657981367991164 (cap=64 g).
[LEDGER-CITE:P2_int64_equal] P2/win count=486777830487640090174734030864386 x R46_G_WIN=4519224309792657981367991164 (cap=127 g).
[LEDGER-CITE:P2_int64_not_equal] P2/win count=593820976277390452424487941267521536 x R46_G_WIN=4519224309792657981367991164 (cap=127 g).
[LEDGER-CITE:P2_int64_or] P2/win count=63310324633222470128125908054221783040 x R46_G_WIN=4519224309792657981367991164 (cap=64 g).
[LEDGER-CITE:P2_int64_select] P2/win count=8064935095519221014014993423361114112 x R46_G_WIN=4519224309792657981367991164 (cap=192 g).
[LEDGER-CITE:P2_int64_ucompare] P2/win count=593820976277390452424487941267521538 x R46_G_WIN=4519224309792657981367991164 (cap=253 g).
[LEDGER-CITE:P2_int64_xor] P2/win count=25353985560225563310114413575581728768 x R46_G_WIN=4519224309792657981367991164 (cap=64 g).
[LEDGER-CITE:P2_DIRECT] P2 direct/win: 3*1674470928345323827382353510484934678 + 3*70878044761257232636116829499643926848 + 388862249208002411017169744020126759 = 218046409318015671801514718774406711337 g/win x R46_G_WIN=4519224309792657981367991164.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count=1, Table 4.4): r46_p10_v4_attack (462 g, incl. init_rng_seed_cv K_f=1 frame 3g once) + phase1_collect_routeB_cores entry/exit (1,343 g) + phase2_online_r46 entry/exit (1,122 g) = 2,927 g.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r46_p10_v4.c`, SHA-256 `1ac5cd2788b952fe6d29ce41b899d47965276685a4d4c75660c3d31104d5ff37`, `159,735` B)

```c
/*
 * r46_p10_v4.c — Self-Contained Two-Phase R46-P10 v4 (Champion #03 FORTRESS-3B, 100% Whole-Outer B_det Caps, ZERO CP99!
 *   p=10 0-bit CV_1 pin, K=31, Q=14, b=31, dW[0..9]=0, FIXED W[10]=0x0019252d / dW[10]=0x64175964,
 *   ZERO-state-eq W[11], FIXED W[14]=0xf90fd86e, FIXED W[19]=0x30f8f143,
 *   25b-CG Floating-W[21] 64-word k6 subspace around retained g_c_W21_BASE + Dynamic 2q-SG(W[22]'),
 *   Phase 1: Per-Outer Fresh 64R SHA-256 CTR + Uncapped 1,024 (32x32) Exact 25b-CG k6-Aligned w21_base Cosets +
 *     Uncapped BitSlice-Unified v4 15-Level Acyclic Unsigned 1-bit Wallace/CSA LSB-to-MSB Carry-Save eq19 DFS
 *     over F_20_jt sheet #0 (32,768 = 2^15) [wrap-proof bool_inc21/23, ZERO per-outer truncation caps!] +
 *     Exhaustive Zero-RAM Downstream: F_18_jt(2) -> Exact Affine F_17_live(202 across all 10 live d12s) ->
 *     Full-2^32 Zero-RAM r=16 scan with branchless 38-d11 witness lookup r46_find_w11_for_d11(d11) ->
 *     F_15_jt(4) -> W[14]=0xf90fd86e -> Full-2^32 Zero-RAM r=13, 12 scans -> O(1) r=11 witness + W[10]=0x0019252d ->
 *     verify_phase1_core_r46 (retaining M_max=1 core + g_c_W21_BASE + S_21^L scalars!),
 *   Phase 2: ZERO-RAM Top-6-Bit W[0] + K=32 M_lin^(-1) 64-Lane BS64 Filter (6,413,633 / 2^32 exact unique R,
 *     0 FP, 0 FN, 0 B RAM, ZERO per-CV_1 cap!) + Straight-Line Branchless r46v4_recover_w1_k32 + Dynamic 25b-CG 2q-SG Confirm,
 *   Phase 0: Exhibited 2-Block 64-Round FIPS-180-4 SHA-256 CTR-DRBG init_rng_seed_cv(seed0..seed3) ONLY [256-bit CTR
 *     counter g_rng_c0..c3 period 2^256, domain-separated dom=1u/2u/3u, ZERO external oracle!])
 *   Freestanding C99 Ordinary 2-Block Collision Construction on 46-Round SHA-256
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed-memory RAM arrays across ALL phases (0 B RAM tables, peak memory << 1,048,576 B -> mem=20!).
 * ZERO .rodata arrays, ZERO Bloom arrays, ZERO libc, ZERO dynamic memory, ZERO variable shifts,
 * ZERO signed integers, ZERO 16-bit arithmetic (strictly u32/u64 caps ONLY!), ZERO runtime-indexed local arrays.
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): NONE (0 external symbols — 100% self-contained freestanding C99!).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_t;

/* Phase-1 2^86-outer window = 2^42 sub-windows (2^21 x 2^21) x 2^44 independent fresh-PRF outers (2^22 x 2^22)
 *   (every single outer draws its own fresh sha256_ctr_rng_u256(1u) output and sweeps ALL 1,024 = 32x32 w21_base cosets UNCAPPED!) */
#ifndef P1_WIN_SUB_HI
#define P1_WIN_SUB_HI      2097152u
#define P1_WIN_SUB_LO      2097152u
#define P1_SUB_HI          4194304u
#define P1_SUB_LO          4194304u
#endif

#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI        144484933828195636ULL
#define P1_G_WIN_LO        2573839122547926647ULL
#endif

/* 100% Whole-Outer Deterministic B_det-Reserved Sub-Window & Window Caps (ZERO per-outer caps!) */
#ifndef P1_SUB_PAIR_HI_CAP
#define P1_SUB_PAIR_HI_CAP 2605000000000000ULL
#define P1_SUB_EX1_HI_CAP  1200000000000000ULL
#define P1_CAP_EQ19        412350000000ULL
#define P1_CAP_EQ18        268435456u
#define P1_CAP_EQ17        281488532701184ULL
#define P1_CAP_EQ16        171091632848896ULL
#define P1_CAP_EQ14        679968484884481ULL
#define P1_CAP_EQ13        21758991516303361ULL
#endif

/* Phase-2 2^122-draw window = 2^52 sub-windows (2^26 x 2^26) x 2^70 draws/sub-win (2^54 CV_1 x 2^16 Top-6-Bit W[0]) */
#ifndef R46_P2_SUB_HI
#define R46_P2_SUB_HI      67108864u
#define R46_P2_SUB_LO      67108864u
#define R46_SUB_TOP        262144u
#define R46_SUB_OUT        262144u
#define R46_SUB_IN         262144u
#endif

#ifndef R46_G_WIN_HI
#define R46_G_WIN_HI       244987640ULL
#define R46_G_WIN_LO       13490568885505964924ULL
#endif

#ifndef R46_SUB_CAP_TRIG
#define R46_SUB_CAP_TRIG   1772000000000000000ULL
#define R46_CAP_G1         3u
#endif

#define R46_MAX_CORES      1u

/* Champion #03 exact constants (q22=1, IMG22=0xffe03000, IMG31=0x001fb000, 25b-CG W21_REF=0x514a38ad) */
#define B31_DK             0x80000000u
#define RING_CA            0x0b4d133cu
#define RING_CE            0x8aa5001au
#define CORE_XA            0xa2140240u
#define RING_APM           0xa2140240u
#define CORE_ME4_2Q        0x200c2000u
#define CORE_VE4_2Q        0x20040000u
#define CORE_M_A21         0x22140240u
#define CORE_A1_21         0x02000040u
#define CORE_A2_21         0x20140200u
#define CORE_M_E22         0x00082200u
#define CORE_E1_22         0x00000200u
#define CORE_E2_22         0x00082000u
#define CORE_M_E21         0x20040200u
#define CORE_E1_21         0x20040200u
#define CORE_DE20          0x7ffffe00u
#define CG25_MASK_U0       0x58a91495u
#define CG25_VAL_U0        0x50081084u
#define CG25_MASK_U2       0x50a11494u
#define CG25_VAL_U2        0x40001084u
#define CG25_MASK_U4       0x40000200u
#define R46_W21_HI0        0x02000000u
#define R46_W21_HI1        0x040a0000u
#define R46_W21_HI2        0x08000000u
#define R46_W21_HI3        0x20000000u
#define R46_W21_HI4        0x80000002u

#define R46_IMG22          0xffe03000u
#define R46_IMG31          0x001fb000u
#define R46_W22_REF        0x970f0408u
#define R46_W21_REF        0x514a38adu
#define R46_K6_SUP         0x40a11494u
#define R46_F20_BASE       0x0482b544u
#define R46_W19_FIX        0x30f8f143u
#define R46_W18_0          0x640c4819u
#define R46_W18_1          0x640d4819u
#define R46_W15_0          0xadea5215u
#define R46_W15_1          0xadea521du
#define R46_W15_2          0xadfa5235u
#define R46_W15_3          0xadfa523du
#define R46_W14_WIT        0xf90fd86eu
#define R46_W10_WIT        0x0019252du

#define R46_DW21           0xeeffe000u
#define R46_DW20           0x09fe0000u
#define R46_DW19           0x812c3e80u
#define R46_DW18           0xe15e20c6u
#define R46_DW17           0x001fd000u
#define R46_DW16           0x0c043558u
#define R46_DW15           0x40027bbfu
#define R46_DW14           0x23507a42u
#define R46_DW13           0x3daf8d13u
#define R46_DW10           0x64175964u

#define R46_M0_VAR         0x3f07e3f0u
#define R46_M1_VAR         0x03ff807eu

#define SHA256_IV_0  0x6a09e667u
#define SHA256_IV_1  0xbb67ae85u
#define SHA256_IV_2  0x3c6ef372u
#define SHA256_IV_3  0xa54ff53au
#define SHA256_IV_4  0x510e527fu
#define SHA256_IV_5  0x9b05688cu
#define SHA256_IV_6  0x1f83d9abu
#define SHA256_IV_7  0x5be0cd19u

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
#define SHA256_K_10  0x243185beu
#define SHA256_K_11  0x550c7dc3u
#define SHA256_K_12  0x72be5d74u
#define SHA256_K_13  0x80deb1feu
#define SHA256_K_14  0x9bdc06a7u
#define SHA256_K_15  0xc19bf174u
#define SHA256_K_16  0xe49b69c1u
#define SHA256_K_17  0xefbe4786u
#define SHA256_K_18  0x0fc19dc6u
#define SHA256_K_19  0x240ca1ccu
#define SHA256_K_20  0x2de92c6fu
#define SHA256_K_21  0x4a7484aau
#define SHA256_K_22  0x5cb0a9dcu
#define SHA256_K_23  0x76f988dau
#define SHA256_K_24  0x983e5152u
#define SHA256_K_25  0xa831c66du
#define SHA256_K_26  0xb00327c8u
#define SHA256_K_27  0xbf597fc7u
#define SHA256_K_28  0xc6e00bf3u
#define SHA256_K_29  0xd5a79147u
#define SHA256_K_30  0x06ca6351u
#define SHA256_K_31  0x14292967u
#define SHA256_K_32  0x27b70a85u
#define SHA256_K_33  0x2e1b2138u
#define SHA256_K_34  0x4d2c6dfcu
#define SHA256_K_35  0x53380d13u
#define SHA256_K_36  0x650a7354u
#define SHA256_K_37  0x766a0abbu
#define SHA256_K_38  0x81c2c92eu
#define SHA256_K_39  0x92722c85u
#define SHA256_K_40  0xa2bfe8a1u
#define SHA256_K_41  0xa81a664bu
#define SHA256_K_42  0xc24b8b70u
#define SHA256_K_43  0xc76c51a3u
#define SHA256_K_44  0xd192e819u
#define SHA256_K_45  0xd6990624u
#define SHA256_K_46  0xf40e3585u
#define SHA256_K_47  0x106aa070u
#define SHA256_K_48  0x19a4c116u
#define SHA256_K_49  0x1e376c08u
#define SHA256_K_50  0x2748774cu
#define SHA256_K_51  0x34b0bcb5u
#define SHA256_K_52  0x391c0cb3u
#define SHA256_K_53  0x4ed8aa4au
#define SHA256_K_54  0x5b9cca4fu
#define SHA256_K_55  0x682e6ff3u
#define SHA256_K_56  0x748f82eeu
#define SHA256_K_57  0x78a5636fu
#define SHA256_K_58  0x84c87814u
#define SHA256_K_59  0x8cc70208u
#define SHA256_K_60  0x90befffau
#define SHA256_K_61  0xa4506cebu
#define SHA256_K_62  0xbef9a3f7u
#define SHA256_K_63  0xc67178f2u

#define ALWAYS_INLINE  __attribute__((always_inline)) static inline
#define LOCAL_NOINLINE __attribute__((noinline)) static

typedef struct { u32 w[8];  } state8_t;
typedef struct { u32 w[16]; } blk16_t;

ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

ALWAYS_INLINE void store_u32_be(u8 *p, u32 v) {
    p[0] = (u8)(v >> 24u); p[1] = (u8)(v >> 16u); p[2] = (u8)(v >> 8u); p[3] = (u8)v;
}

/* ==========================================================================================
 * GLOBAL STATIC SCALAR STATE (ZERO ADDRESSED-MEMORY RAM ARRAYS ACROSS ALL PHASES!)
 * ========================================================================================== */
/* Exhibited 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG state (64 B .bss) */
static u32 g_rng_cv0, g_rng_cv1, g_rng_cv2, g_rng_cv3, g_rng_cv4, g_rng_cv5, g_rng_cv6, g_rng_cv7;
static u64 g_rng_c0, g_rng_c1, g_rng_c2, g_rng_c3;

/* Single retained core C_1 (M_max = 1) + g_c_W21_BASE + S_21^L scalars for dynamic 25b-CG 2q-SG in Phase 2 (116 B .bss) */
static u32 g_ncores;
static u32 g_c_A2, g_c_A3, g_c_A4, g_c_A5, g_c_A6, g_c_A7, g_c_A8, g_c_A9, g_c_CR_BASE;
static u32 g_c_WL_11, g_c_WL_12, g_c_WL_13, g_c_WL_15, g_c_DW11, g_c_DW12;
static u32 g_c_W16, g_c_W17, g_c_W18, g_c_W20, g_c_W21_BASE;
static u32 g_c_L21_0, g_c_L21_1, g_c_L21_2, g_c_L21_3, g_c_L21_4, g_c_L21_5, g_c_L21_6, g_c_L21_7;

/* Active Phase-1 outer S_23 scalar working registers (ZERO indexed arrays, 112 B .bss) */
static u32 g_p1_AL15, g_p1_AR15, g_p1_AL14, g_p1_AR14;
static u32 g_p1_T18L, g_p1_T18R, g_p1_T17L, g_p1_T17R, g_p1_T16L, g_p1_T16R;
static u32 g_o_w21_base, g_o_c16L, g_o_c16R, g_o_c12L, g_o_c12R, g_o_c15L, g_o_c15R, g_o_ne18L, g_o_ne18R;
static u32 g_o_bA11L, g_o_axL, g_o_bA11R, g_o_axR;
static u32 g_o_e17L, g_o_e17R, g_o_a13L, g_o_a13R, g_o_bd;

/* Enforced Phase-1 & Phase-2 static cap counters (80 B .bss; ZERO per-outer truncation caps!) */
static u64 g_sub_pair_hi, g_sub_ex1_hi, g_sub_n_eq19;
static u64 g_win_n_eq17, g_win_n_eq16, g_win_n_eq14, g_win_n_eq13;
static u32 g_out_pair_lo, g_out_pair_hi, g_out_ex1_lo, g_out_ex1_hi;
static u32 g_sub_n_eq18, g_win_n_g1;

/* Colliding 128-byte output buffers (externally visible for caller readback, indexed strictly by compile-time literals 0..15; 260 B .bss) */
u32 g_r46_found;
u8  g_r46_out_m0[128];
u8  g_r46_out_m1[128];

/* ==========================================================================================
 * EXHIBITED 2-BLOCK 64-ROUND FIPS-180-4 SHA-256 CTR-DRBG (ZERO EXTERNAL ORACLE!)
 * ========================================================================================== */
LOCAL_NOINLINE void init_rng_seed_cv(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    u32 w0  = (u32)(seed0),       w1  = (u32)(seed0 >> 32u);
    u32 w2  = (u32)(seed1),       w3  = (u32)(seed1 >> 32u);
    u32 w4  = (u32)(seed2),       w5  = (u32)(seed2 >> 32u);
    u32 w6  = (u32)(seed3),       w7  = (u32)(seed3 >> 32u);
    u32 w8  = 0x52343656u,        w9  = 0x34435452u;
    u32 w10 = 0x44524247u,        w11 = 0x56340001u;
    u32 w12 = 0u, w13 = 0u, w14 = 0u, w15 = 0u;
    u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
    u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0, SHA256_K_0); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1, SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2, SHA256_K_2); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3, SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4, SHA256_K_4); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5, SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6, SHA256_K_6); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7, SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8, SHA256_K_8); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9, SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R64_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    R64_STEP(SHA256_K_16, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_17, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_18, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_19, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_20, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_21, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_22, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_23, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_24, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_25, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_26, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_27, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_28, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_29, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_30, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_31, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_32, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_33, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_34, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_35, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_36, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_37, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_38, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_39, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_40, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_41, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_42, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_43, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_44, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_45, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_46, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_47, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_48, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_49, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_50, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_51, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_52, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_53, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_54, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_55, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_56, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_57, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_58, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_59, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_60, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_61, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_62, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_63, w15, w13, w8, w0, w15);
#undef R64_STEP
    g_rng_cv0 = SHA256_IV_0 + a; g_rng_cv1 = SHA256_IV_1 + b;
    g_rng_cv2 = SHA256_IV_2 + c; g_rng_cv3 = SHA256_IV_3 + d;
    g_rng_cv4 = SHA256_IV_4 + e; g_rng_cv5 = SHA256_IV_5 + f;
    g_rng_cv6 = SHA256_IV_6 + g; g_rng_cv7 = SHA256_IV_7 + h;
    g_rng_c0 = 0ULL; g_rng_c1 = 0ULL; g_rng_c2 = 0ULL; g_rng_c3 = 0ULL;
}

LOCAL_NOINLINE u256_t sha256_ctr_rng_u256(u32 dom) {
    g_rng_c0 = g_rng_c0 + 1ULL;
    if (g_rng_c0 == 0ULL) {
        g_rng_c1 = g_rng_c1 + 1ULL;
        if (g_rng_c1 == 0ULL) {
            g_rng_c2 = g_rng_c2 + 1ULL;
            if (g_rng_c2 == 0ULL) g_rng_c3 = g_rng_c3 + 1ULL;
        }
    }
    u32 w0  = (u32)(g_rng_c0),       w1  = (u32)(g_rng_c0 >> 32u);
    u32 w2  = (u32)(g_rng_c1),       w3  = (u32)(g_rng_c1 >> 32u);
    u32 w4  = (u32)(g_rng_c2),       w5  = (u32)(g_rng_c2 >> 32u);
    u32 w6  = (u32)(g_rng_c3),       w7  = (u32)(g_rng_c3 >> 32u);
    u32 w8  = dom,                   w9  = 0x80000000u;
    u32 w10 = 0u, w11 = 0u, w12 = 0u, w13 = 0u, w14 = 0u, w15 = 800u;
    u32 a = g_rng_cv0, b = g_rng_cv1, c = g_rng_cv2, d = g_rng_cv3;
    u32 e = g_rng_cv4, f = g_rng_cv5, g = g_rng_cv6, h = g_rng_cv7;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0, SHA256_K_0); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1, SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2, SHA256_K_2); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3, SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4, SHA256_K_4); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5, SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6, SHA256_K_6); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7, SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8, SHA256_K_8); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9, SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R64_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    R64_STEP(SHA256_K_16, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_17, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_18, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_19, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_20, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_21, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_22, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_23, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_24, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_25, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_26, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_27, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_28, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_29, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_30, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_31, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_32, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_33, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_34, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_35, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_36, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_37, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_38, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_39, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_40, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_41, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_42, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_43, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_44, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_45, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_46, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_47, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_48, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_49, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_50, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_51, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_52, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_53, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_54, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_55, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_56, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_57, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_58, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_59, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_60, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_61, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_62, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_63, w15, w13, w8, w0, w15);
#undef R64_STEP
    u32 o0 = g_rng_cv0 + a, o1 = g_rng_cv1 + b, o2 = g_rng_cv2 + c, o3 = g_rng_cv3 + d;
    u32 o4 = g_rng_cv4 + e, o5 = g_rng_cv5 + f, o6 = g_rng_cv6 + g, o7 = g_rng_cv7 + h;
    u256_t out;
    out.w0 = (u64)o0 | ((u64)o1 << 32u);
    out.w1 = (u64)o2 | ((u64)o3 << 32u);
    out.w2 = (u64)o4 | ((u64)o5 << 32u);
    out.w3 = (u64)o6 | ((u64)o7 << 32u);
    return out;
}

/* ==========================================================================================
 * EXACT UNMODIFIED 46-ROUND FIPS-180-4 COMPRESSION (REGISTER-ONLY, 0 LOCAL ARRAYS!)
 * ========================================================================================== */
LOCAL_NOINLINE state8_t compress46_reg(state8_t iv, blk16_t m) {
    u32 w0=m.w[0], w1=m.w[1], w2=m.w[2], w3=m.w[3], w4=m.w[4], w5=m.w[5], w6=m.w[6], w7=m.w[7];
    u32 w8=m.w[8], w9=m.w[9], w10=m.w[10], w11=m.w[11], w12=m.w[12], w13=m.w[13], w14=m.w[14], w15=m.w[15];
    u32 a=iv.w[0], b=iv.w[1], c=iv.w[2], d=iv.w[3], e=iv.w[4], f=iv.w[5], g=iv.w[6], h=iv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define C46_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    C46_STEP(SHA256_K_16, w0,  w14, w9,  w1,  w0);  C46_STEP(SHA256_K_17, w1,  w15, w10, w2,  w1);
    C46_STEP(SHA256_K_18, w2,  w0,  w11, w3,  w2);  C46_STEP(SHA256_K_19, w3,  w1,  w12, w4,  w3);
    C46_STEP(SHA256_K_20, w4,  w2,  w13, w5,  w4);  C46_STEP(SHA256_K_21, w5,  w3,  w14, w6,  w5);
    C46_STEP(SHA256_K_22, w6,  w4,  w15, w7,  w6);  C46_STEP(SHA256_K_23, w7,  w5,  w0,  w8,  w7);
    C46_STEP(SHA256_K_24, w8,  w6,  w1,  w9,  w8);  C46_STEP(SHA256_K_25, w9,  w7,  w2,  w10, w9);
    C46_STEP(SHA256_K_26, w10, w8,  w3,  w11, w10); C46_STEP(SHA256_K_27, w11, w9,  w4,  w12, w11);
    C46_STEP(SHA256_K_28, w12, w10, w5,  w13, w12); C46_STEP(SHA256_K_29, w13, w11, w6,  w14, w13);
    C46_STEP(SHA256_K_30, w14, w12, w7,  w15, w14); C46_STEP(SHA256_K_31, w15, w13, w8,  w0,  w15);
    C46_STEP(SHA256_K_32, w0,  w14, w9,  w1,  w0);  C46_STEP(SHA256_K_33, w1,  w15, w10, w2,  w1);
    C46_STEP(SHA256_K_34, w2,  w0,  w11, w3,  w2);  C46_STEP(SHA256_K_35, w3,  w1,  w12, w4,  w3);
    C46_STEP(SHA256_K_36, w4,  w2,  w13, w5,  w4);  C46_STEP(SHA256_K_37, w5,  w3,  w14, w6,  w5);
    C46_STEP(SHA256_K_38, w6,  w4,  w15, w7,  w6);  C46_STEP(SHA256_K_39, w7,  w5,  w0,  w8,  w7);
    C46_STEP(SHA256_K_40, w8,  w6,  w1,  w9,  w8);  C46_STEP(SHA256_K_41, w9,  w7,  w2,  w10, w9);
    C46_STEP(SHA256_K_42, w10, w8,  w3,  w11, w10); C46_STEP(SHA256_K_43, w11, w9,  w4,  w12, w11);
    C46_STEP(SHA256_K_44, w12, w10, w5,  w13, w12); C46_STEP(SHA256_K_45, w13, w11, w6,  w14, w13);
#undef C46_STEP
    state8_t out;
    out.w[0]=iv.w[0]+a; out.w[1]=iv.w[1]+b; out.w[2]=iv.w[2]+c; out.w[3]=iv.w[3]+d;
    out.w[4]=iv.w[4]+e; out.w[5]=iv.w[5]+f; out.w[6]=iv.w[6]+g; out.w[7]=iv.w[7]+h;
    return out;
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: CHAMPION #03 25b-CG BITSLICE-UNIFIED v4 + ZERO-RAM DOWNSTREAM
 *   (100% Whole-Outer Deterministic B_det Caps, ZERO Per-Outer Truncation Caps!)
 * ========================================================================================== */
/* Exact branchless zero-RAM / zero-.rodata lookup of all 38 live d11 -> verified non-zero w11 witness (0u if dead) */
ALWAYS_INLINE u32 r46_find_w11_for_d11(u32 d11) {
    u32 w = 0u;
    w |= (0u - (u32)(d11 == 0x7d5a2836u)) & 0x02129e36u; w |= (0u - (u32)(d11 == 0x7d5a2856u)) & 0x02021e26u;
    w |= (0u - (u32)(d11 == 0x85580839u)) & 0xbb6e8165u; w |= (0u - (u32)(d11 == 0x85581c7bu)) & 0x8ef5a814u;
    w |= (0u - (u32)(d11 == 0x855c2a71u)) & 0x0b31c540u; w |= (0u - (u32)(d11 == 0x85681c31u)) & 0xf5a0bf05u;
    w |= (0u - (u32)(d11 == 0x85682c7bu)) & 0xa64055a9u; w |= (0u - (u32)(d11 == 0x856c1a7bu)) & 0x866861a5u;
    w |= (0u - (u32)(d11 == 0x8d5a1856u)) & 0x78a04001u; w |= (0u - (u32)(d11 == 0x92bc1e5au)) & 0x4cb14693u;
    w |= (0u - (u32)(d11 == 0x92bc1e7au)) & 0x08b1c683u; w |= (0u - (u32)(d11 == 0x92f82e52u)) & 0xd7f14c1du;
    w |= (0u - (u32)(d11 == 0x95682c79u)) & 0xe1a8b311u; w |= (0u - (u32)(d11 == 0x97bc2c72u)) & 0x068dc390u;
    w |= (0u - (u32)(d11 == 0x97f81c77u)) & 0x159bd146u; w |= (0u - (u32)(d11 == 0xeab8163au)) & 0xbe8ffd28u;
    w |= (0u - (u32)(d11 == 0xeabc165au)) & 0xabd13710u; w |= (0u - (u32)(d11 == 0xeaf80652u)) & 0xabb55f12u;
    w |= (0u - (u32)(d11 == 0xeaf8163au)) & 0xdc27f82cu; w |= (0u - (u32)(d11 == 0xeaf8167au)) & 0x612ce253u;
    w |= (0u - (u32)(d11 == 0xeaf82652u)) & 0x9e852414u; w |= (0u - (u32)(d11 == 0xeafc165au)) & 0xb8c11111u;
    w |= (0u - (u32)(d11 == 0xed581c33u)) & 0x16fcec4cu; w |= (0u - (u32)(d11 == 0xed581c79u)) & 0x75b0bb35u;
    w |= (0u - (u32)(d11 == 0xed582c33u)) & 0x65c882c1u; w |= (0u - (u32)(d11 == 0xed582c73u)) & 0x75b0b336u;
    w |= (0u - (u32)(d11 == 0xed681c79u)) & 0x12e5a823u; w |= (0u - (u32)(d11 == 0xefbc2432u)) & 0x04b8a262u;
    w |= (0u - (u32)(d11 == 0xefbc2452u)) & 0x04892252u; w |= (0u - (u32)(d11 == 0xefbc2472u)) & 0x04a9a242u;
    w |= (0u - (u32)(d11 == 0xeff8145au)) & 0xbc617db8u; w |= (0u - (u32)(d11 == 0xeff81475u)) & 0x38a16e8du;
    w |= (0u - (u32)(d11 == 0xeff8147au)) & 0x30607e88u; w |= (0u - (u32)(d11 == 0xeff82452u)) & 0xbc6175beu;
    w |= (0u - (u32)(d11 == 0xeff82472u)) & 0x3060768eu; w |= (0u - (u32)(d11 == 0xeffc3415u)) & 0x28e9d47au;
    w |= (0u - (u32)(d11 == 0xeffc3455u)) & 0x28a9d658u; w |= (0u - (u32)(d11 == 0xfd6c1a71u)) & 0x61e5b39au;
    return w;
}

typedef struct {
    u32 A9, A8, A7, A6, E9, E8, E7, E6;
    u32 w20, w18, w17, w16, w15, w13, w12, w11, d12, d11;
} core_cand_t;

LOCAL_NOINLINE u32 verify_phase1_core_r46(core_cand_t c) {
    u32 la=c.A9, lb=c.A8, lc=c.A7, ld=c.A6, le=c.E9, lf=c.E8, lg=c.E7, lh=c.E6;
    u32 ra=la, rb=lb, rc=lc, rd=ld, re=le, rf=lf, rg=lg, rh=lh;
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, R46_W10_WIT, SHA256_K_10);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, R46_W10_WIT + R46_DW10, SHA256_K_10);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w11, SHA256_K_11);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w11 + c.d11, SHA256_K_11);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w12, SHA256_K_12);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w12 + c.d12, SHA256_K_12);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w13, SHA256_K_13);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w13 + R46_DW13, SHA256_K_13);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, R46_W14_WIT, SHA256_K_14);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, R46_W14_WIT + R46_DW14, SHA256_K_14);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w15, SHA256_K_15);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w15 + R46_DW15, SHA256_K_15);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w16, SHA256_K_16);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w16 + R46_DW16, SHA256_K_16);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w17, SHA256_K_17);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w17 + R46_DW17, SHA256_K_17);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w18, SHA256_K_18);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w18 + R46_DW18, SHA256_K_18);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, R46_W19_FIX, SHA256_K_19);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, R46_W19_FIX + R46_DW19, SHA256_K_19);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w20, SHA256_K_20);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w20 + R46_DW20, SHA256_K_20);
    u32 l21_0=la, l21_1=lb, l21_2=lc, l21_3=ld, l21_4=le, l21_5=lf, l21_6=lg, l21_7=lh;
    u32 w21_b = g_o_w21_base;
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, w21_b, SHA256_K_21);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, w21_b + R46_DW21, SHA256_K_21);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, R46_W22_REF, SHA256_K_22);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, R46_W22_REF + B31_DK, SHA256_K_22);
    if (la != ra || lb != rb || le != re) return 0u;
    if ((la & CORE_XA) != RING_APM || (lb & (CORE_XA | CG25_MASK_U0)) != (RING_APM | CG25_VAL_U0)) return 0u;
    if ((le & CORE_ME4_2Q) != CORE_VE4_2Q) return 0u;
    if ((lc & CORE_M_A21) != CORE_A1_21 || (rc & CORE_M_A21) != CORE_A2_21 || (lc ^ rc) != (CORE_A1_21 ^ CORE_A2_21)) return 0u;
    if ((ld ^ rd) != B31_DK) return 0u;
    if ((lf & (CORE_M_E22 | CG25_MASK_U2)) != (CORE_E1_22 | CG25_VAL_U2)) return 0u;
    if ((rf & (CORE_M_E22 | CG25_MASK_U2)) != (CORE_E2_22 | CG25_VAL_U2)) return 0u;
    if ((lf ^ rf) != (CORE_E1_22 ^ CORE_E2_22)) return 0u;
    if ((lg & CORE_M_E21) != CORE_E1_21 || (rg & CORE_M_E21) != 0u || (lg ^ rg) != CORE_E1_21) return 0u;
    if ((rh & CG25_MASK_U4) != CG25_MASK_U4 || (lh - rh) != CORE_DE20) return 0u;
    if (g_ncores >= R46_MAX_CORES) return 0u;

    /* Precompute p=10 Phase-2 back-solve targets A_2..A_9 and C_R_base = W16 - s1(W14) - CW9_base */
    u32 T1_9 = c.A9 - S0(c.A8) - MAJ(c.A8, c.A7, c.A6); u32 A5 = c.E9 - T1_9;
    u32 T1_8 = c.A8 - S0(c.A7) - MAJ(c.A7, c.A6, A5);   u32 A4 = c.E8 - T1_8;
    u32 T1_7 = c.A7 - S0(c.A6) - MAJ(c.A6, A5, A4);     u32 A3 = c.E7 - T1_7;
    u32 T1_6 = c.A6 - S0(A5)   - MAJ(A5, A4, A3);       u32 A2 = c.E6 - T1_6;
    u32 T1_5 = A5   - S0(A4)   - MAJ(A4, A3, A2);
    u32 CW9  = (T1_9 - S1(c.E8) - CH(c.E8, c.E7, c.E6) - SHA256_K_9) - T1_5;

    g_c_A2 = A2; g_c_A3 = A3; g_c_A4 = A4; g_c_A5 = A5;
    g_c_A6 = c.A6; g_c_A7 = c.A7; g_c_A8 = c.A8; g_c_A9 = c.A9;
    g_c_CR_BASE = c.w16 - s1(R46_W14_WIT) - CW9;
    g_c_WL_11 = c.w11; g_c_WL_12 = c.w12; g_c_WL_13 = c.w13; g_c_WL_15 = c.w15;
    g_c_DW11 = c.d11;  g_c_DW12 = c.d12;
    g_c_W16 = c.w16;   g_c_W17 = c.w17; g_c_W18 = c.w18; g_c_W20 = c.w20; g_c_W21_BASE = w21_b;
    g_c_L21_0 = l21_0; g_c_L21_1 = l21_1; g_c_L21_2 = l21_2; g_c_L21_3 = l21_3;
    g_c_L21_4 = l21_4; g_c_L21_5 = l21_5; g_c_L21_6 = l21_6; g_c_L21_7 = l21_7;
    g_ncores = 1u;
    return 1u;
}

typedef struct {
    u32 A9, A8, A7, A6, E9, EL10, ER10, CE8L, T11L, T11R, T10L;
    u32 w20, w18, w17, w16, w15, w13, w11, d12, d11;
} eq13_ctx_t;

/* Zero-RAM full-2^32 scan for F_12(d12, d11) + eq12 + O(1) pre-resolved w11 witness (UNCAPPED at eq12 -> 0.00e+00 loss!) */
LOCAL_NOINLINE u32 phase1_close_eq13_hit(eq13_ctx_t c) {
    u32 tgt12 = 0u - R46_DW20 - c.d11;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 w12 = base | lo;
            if (ds0_add(w12, c.d12) == tgt12) {
                u32 E8 = c.CE8L - w12;
                u32 CE7L = c.T11L - S1(c.EL10) - CH(c.EL10, c.E9, E8) - SHA256_K_11;
                u32 CE7R = c.T11R - S1(c.ER10) - CH(c.ER10, c.E9, E8) - SHA256_K_11;
                if ((CE7R - CE7L) == c.d11) {
                    u32 E7 = CE7L - c.w11;
                    u32 E6 = c.T10L - S1(c.E9) - CH(c.E9, E8, E7) - SHA256_K_10 - R46_W10_WIT;
                    core_cand_t cc;
                    cc.A9 = c.A9; cc.A8 = c.A8; cc.A7 = c.A7; cc.A6 = c.A6;
                    cc.E9 = c.E9; cc.E8 = E8;   cc.E7 = E7;   cc.E6 = E6;
                    cc.w20 = c.w20; cc.w18 = c.w18; cc.w17 = c.w17; cc.w16 = c.w16;
                    cc.w15 = c.w15; cc.w13 = c.w13; cc.w12 = w12;   cc.w11 = c.w11;
                    cc.d12 = c.d12; cc.d11 = c.d11;
                    if (verify_phase1_core_r46(cc)) return 1u;
                }
            }
        }
    }
    return 0u;
}

typedef struct {
    u32 A9, A8, A7, A6, EL11, ER11, EL10, ER10, CE9L, T12L, T12R, T11L, T11R, T10L;
    u32 w20, w18, w17, w16, w15, w11, d12, d11;
} eq14_ctx_t;

/* Zero-RAM full-2^32 scan for F_13(d12) + eq13 (window-level cap P1_CAP_EQ13 = B_det_eq13 + 1!) */
LOCAL_NOINLINE u32 phase1_close_eq14_hit(eq14_ctx_t c) {
    u32 tgt13 = 0u - R46_DW21 - c.d12;
    for (u32 hi = 0u; hi < 65536u && g_win_n_eq13 < P1_CAP_EQ13; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u && g_win_n_eq13 < P1_CAP_EQ13; lo++) {
            u32 w13 = base | lo;
            if (ds0_add(w13, R46_DW13) == tgt13) {
                u32 E9 = c.CE9L - w13;
                u32 CE8L = c.T12L - S1(c.EL11) - CH(c.EL11, c.EL10, E9) - SHA256_K_12;
                u32 CE8R = c.T12R - S1(c.ER11) - CH(c.ER11, c.ER10, E9) - SHA256_K_12;
                if ((CE8R - CE8L) == c.d12 && g_win_n_eq13 < P1_CAP_EQ13) {
                    g_win_n_eq13 = g_win_n_eq13 + 1ULL;
                    eq13_ctx_t nx;
                    nx.A9 = c.A9; nx.A8 = c.A8; nx.A7 = c.A7; nx.A6 = c.A6;
                    nx.E9 = E9; nx.EL10 = c.EL10; nx.ER10 = c.ER10;
                    nx.CE8L = CE8L; nx.T11L = c.T11L; nx.T11R = c.T11R; nx.T10L = c.T10L;
                    nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = c.w17; nx.w16 = c.w16;
                    nx.w15 = c.w15; nx.w13 = w13; nx.w11 = c.w11; nx.d12 = c.d12; nx.d11 = c.d11;
                    if (phase1_close_eq13_hit(nx)) return 1u;
                }
            }
        }
    }
    return 0u;
}

typedef struct {
    u32 AL11, AR11, AL10, AR10, A9, A8;
    u32 EL14, ER14, EL13, ER13, EL12, ER12;
    u32 T15L, T15R, T14L, T14R, T13L, T13R, T12L, T12R, T11L, T11R, CE11L, CE11R;
    u32 w20, w18, w17, w16, w11, d12, d11;
} eq16_ctx_t;

/* Exhaustive F_15_jt(4) + FIXED W[14]=0xf90fd86e (window-level cap P1_CAP_EQ14 = B_det_eq14 + 1!) */
LOCAL_NOINLINE u32 phase1_close_eq16_hit(eq16_ctx_t c) {
    for (u32 i15 = 0u; i15 < 4u && g_win_n_eq14 < P1_CAP_EQ14; i15++) {
        u32 w15 = (i15 == 0u) ? R46_W15_0 : ((i15 == 1u) ? R46_W15_1 : ((i15 == 2u) ? R46_W15_2 : R46_W15_3));
        u32 EL11 = c.CE11L - w15, ER11 = c.CE11R - (w15 + R46_DW15);
        u32 A7 = EL11 - c.T11L;
        u32 T10L = c.AL10 - S0(c.A9) - MAJ(c.A9, c.A8, A7);
        u32 T10R = c.AR10 - S0(c.A9) - MAJ(c.A9, c.A8, A7);
        u32 CE10L = c.T14L - S1(c.EL13) - CH(c.EL13, c.EL12, EL11) - SHA256_K_14;
        u32 CE10R = c.T14R - S1(c.ER13) - CH(c.ER13, c.ER12, ER11) - SHA256_K_14;
        if ((CE10R - CE10L - R46_DW14) != (T10R - T10L)) continue;
        u32 EL10 = CE10L - R46_W14_WIT, ER10 = CE10R - (R46_W14_WIT + R46_DW14);
        u32 A6 = EL10 - T10L;
        u32 CE9L = c.T13L - S1(c.EL12) - CH(c.EL12, EL11, EL10) - SHA256_K_13;
        u32 CE9R = c.T13R - S1(c.ER12) - CH(c.ER12, ER11, ER10) - SHA256_K_13;
        if ((CE9R - CE9L) == R46_DW13 && g_win_n_eq14 < P1_CAP_EQ14) {
            g_win_n_eq14 = g_win_n_eq14 + 1ULL;
            eq14_ctx_t nx;
            nx.A9 = c.A9; nx.A8 = c.A8; nx.A7 = A7; nx.A6 = A6;
            nx.EL11 = EL11; nx.ER11 = ER11; nx.EL10 = EL10; nx.ER10 = ER10;
            nx.CE9L = CE9L; nx.T12L = c.T12L; nx.T12R = c.T12R;
            nx.T11L = c.T11L; nx.T11R = c.T11R; nx.T10L = T10L;
            nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = c.w17; nx.w16 = c.w16;
            nx.w15 = w15; nx.w11 = c.w11; nx.d12 = c.d12; nx.d11 = c.d11;
            if (phase1_close_eq14_hit(nx)) return 1u;
        }
    }
    return 0u;
}

typedef struct {
    u32 AL12, AR12, AL11, AR11, AL10, AR10, A9;
    u32 EL15, ER15, EL14, ER14, EL13, ER13;
    u32 T16L, T16R, T15L, T15R, T14L, T14R, T13L, T13R, T12L, T12R, CE12L, CE12R;
    u32 w20, w18, w17, d12;
} eq17_ctx_t;

/* Zero-RAM full-2^32 scan for F_16_live (12,540 exact across 38 live d11s via branchless r46_find_w11_for_d11!) + eq16 */
LOCAL_NOINLINE u32 phase1_close_eq17_hit(eq17_ctx_t c) {
    u32 tgt16 = B31_DK - R46_DW15;
    for (u32 hi = 0u; hi < 65536u && g_win_n_eq16 < P1_CAP_EQ16; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u && g_win_n_eq16 < P1_CAP_EQ16; lo++) {
            u32 w16 = base | lo;
            if (ds0_add(w16, R46_DW16) == tgt16) {
                u32 d11 = R46_DW18 - ds1_add(w16, R46_DW16);
                u32 w11 = r46_find_w11_for_d11(d11);
                if (w11 == 0u) continue;
                u32 EL12 = c.CE12L - w16, ER12 = c.CE12R - (w16 + R46_DW16);
                u32 A8 = EL12 - c.T12L;
                u32 T11L = c.AL11 - S0(c.AL10) - MAJ(c.AL10, c.A9, A8);
                u32 T11R = c.AR11 - S0(c.AR10) - MAJ(c.AR10, c.A9, A8);
                u32 CE11L = c.T15L - S1(c.EL14) - CH(c.EL14, c.EL13, EL12) - SHA256_K_15;
                u32 CE11R = c.T15R - S1(c.ER14) - CH(c.ER14, c.ER13, ER12) - SHA256_K_15;
                if ((CE11R - R46_DW15 - T11R) == (CE11L - T11L) && g_win_n_eq16 < P1_CAP_EQ16) {
                    g_win_n_eq16 = g_win_n_eq16 + 1ULL;
                    eq16_ctx_t nx;
                    nx.AL11 = c.AL11; nx.AR11 = c.AR11; nx.AL10 = c.AL10; nx.AR10 = c.AR10; nx.A9 = c.A9; nx.A8 = A8;
                    nx.EL14 = c.EL14; nx.ER14 = c.ER14; nx.EL13 = c.EL13; nx.ER13 = c.ER13; nx.EL12 = EL12; nx.ER12 = ER12;
                    nx.T15L = c.T15L; nx.T15R = c.T15R; nx.T14L = c.T14L; nx.T14R = c.T14R;
                    nx.T13L = c.T13L; nx.T13R = c.T13R; nx.T12L = c.T12L; nx.T12R = c.T12R;
                    nx.T11L = T11L; nx.T11R = T11R; nx.CE11L = CE11L; nx.CE11R = CE11R;
                    nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = c.w17; nx.w16 = w16; nx.w11 = w11; nx.d12 = c.d12; nx.d11 = d11;
                    if (phase1_close_eq16_hit(nx)) return 1u;
                }
            }
        }
    }
    return 0u;
}

typedef struct {
    u32 AL13, AR13, AL12, AR12, AL11, AR11, AL10, AR10;
    u32 EL16, ER16, EL15, ER15, EL14, ER14;
    u32 T17L, T17R, T16L, T16R, T15L, T15R, T14L, T14R, T13L, T13R, CE13L, CE13R;
    u32 w20, w18;
} eq18_ctx_t;

LOCAL_NOINLINE u32 phase1_try_f17(eq18_ctx_t c, u32 d12, u32 w17) {
    if (g_win_n_eq17 >= P1_CAP_EQ17) return 0u;
    u32 EL13 = c.CE13L - w17, ER13 = c.CE13R - (w17 + R46_DW17);
    u32 A9 = EL13 - c.T13L;
    u32 T12L = c.AL12 - S0(c.AL11) - MAJ(c.AL11, c.AL10, A9);
    u32 T12R = c.AR12 - S0(c.AR11) - MAJ(c.AR11, c.AR10, A9);
    u32 CE12L = c.T16L - S1(c.EL15) - CH(c.EL15, c.EL14, EL13) - SHA256_K_16;
    u32 CE12R = c.T16R - S1(c.ER15) - CH(c.ER15, c.ER14, ER13) - SHA256_K_16;
    if ((CE12R - R46_DW16 - T12R) == (CE12L - T12L) && g_win_n_eq17 < P1_CAP_EQ17) {
        g_win_n_eq17 = g_win_n_eq17 + 1ULL;
        eq17_ctx_t nx;
        nx.AL12 = c.AL12; nx.AR12 = c.AR12; nx.AL11 = c.AL11; nx.AR11 = c.AR11;
        nx.AL10 = c.AL10; nx.AR10 = c.AR10; nx.A9 = A9;
        nx.EL15 = c.EL15; nx.ER15 = c.ER15; nx.EL14 = c.EL14; nx.ER14 = c.ER14; nx.EL13 = EL13; nx.ER13 = ER13;
        nx.T16L = c.T16L; nx.T16R = c.T16R; nx.T15L = c.T15L; nx.T15R = c.T15R;
        nx.T14L = c.T14L; nx.T14R = c.T14R; nx.T13L = c.T13L; nx.T13R = c.T13R;
        nx.T12L = T12L; nx.T12R = T12R; nx.CE12L = CE12L; nx.CE12R = CE12R;
        nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = w17; nx.d12 = d12;
        if (phase1_close_eq17_hit(nx)) return 1u;
    }
    return 0u;
}

/* Zero-RAM exact compile-time affine enumeration of ALL 202 F17_live words across all 10 live d12s (0.0000 b cap loss!) */
LOCAL_NOINLINE u32 phase1_close_eq18_hit(eq18_ctx_t c) {
    for (u32 m = 0u; m < 64u && g_win_n_eq17 < P1_CAP_EQ17; m++) {
        u32 dm =
            ((0u - (m & 1u)) & 0x00000020u)
            ^ ((0u - ((m >> 1u) & 1u)) & 0x00000080u)
            ^ ((0u - ((m >> 2u) & 1u)) & 0x00800100u)
            ^ ((0u - ((m >> 3u) & 1u)) & 0x01500200u)
            ^ ((0u - ((m >> 4u) & 1u)) & 0x20040002u)
            ^ ((0u - ((m >> 5u) & 1u)) & 0x80000008u);
        if (phase1_try_f17(c, 0x1f2c3698u, 0x56069004u ^ dm)) return 1u;
        if (phase1_try_f17(c, 0x1f2c46a8u, 0x161e9000u ^ dm)) return 1u;
    }
    for (u32 m = 0u; m < 32u && g_win_n_eq17 < P1_CAP_EQ17; m++) {
        u32 dm =
            ((0u - (m & 1u)) & 0x00000100u)
            ^ ((0u - ((m >> 1u) & 1u)) & 0x00008000u)
            ^ ((0u - ((m >> 2u) & 1u)) & 0x00080004u)
            ^ ((0u - ((m >> 3u) & 1u)) & 0x540208a1u)
            ^ ((0u - ((m >> 4u) & 1u)) & 0xa014220au);
        if (phase1_try_f17(c, 0x5f2c8758u, 0x3af36226u ^ dm)) return 1u;
        if (phase1_try_f17(c, 0x5f2c9758u, 0x2af36aa6u ^ dm)) return 1u;
    }
    for (u32 m = 0u; m < 2u && g_win_n_eq17 < P1_CAP_EQ17; m++) {
        u32 dm = (0u - (m & 1u)) & 0x00000100u;
        if (phase1_try_f17(c, 0x4f2c4708u, 0xcae7aaacu ^ dm)) return 1u;
        if (phase1_try_f17(c, 0x4f2c9718u, 0x2afbaaa2u ^ dm)) return 1u;
        if (phase1_try_f17(c, 0xcf2c4708u, 0x9eeda209u ^ dm)) return 1u;
        if (phase1_try_f17(c, 0xcf2c9718u, 0x7ef1a207u ^ dm)) return 1u;
    }
    if (phase1_try_f17(c, 0x4f2ce708u, 0xe9e3aaaeu)) return 1u;
    if (phase1_try_f17(c, 0xcf2ce708u, 0xbde9a20bu)) return 1u;
    return 0u;
}

/* F_18_jt has size 2 (0x640c4819u, 0x640d4819u) -> whole-outer B_det_eq18 = 2^26, P1_CAP_EQ18 = 2^28 reserves 2^26! */
LOCAL_NOINLINE u32 phase1_close_eq19_hit(u32 w20) {
    u32 EL16 = g_o_c16L - w20, ER16 = g_o_c16R - w20;
    u32 AL12 = g_o_c12L - w20, AR12 = g_o_c12R - w20;
    u32 EL15 = g_o_c15L - (g_o_ne18L & EL16);
    u32 ER15 = g_o_c15R - (g_o_ne18R & ER16);
    u32 T15L = g_p1_AL15 - S0(g_p1_AL14) - MAJ(g_p1_AL14, g_o_a13L, AL12);
    u32 T15R = g_p1_AR15 - S0(g_p1_AR14) - MAJ(g_p1_AR14, g_o_a13R, AR12);
    u32 AL11 = EL15 - T15L, AR11 = ER15 - T15R;
    u32 T14L = g_p1_AL14 - S0(g_o_a13L) - MAJ(g_o_a13L, AL12, AL11);
    u32 T14R = g_p1_AR14 - S0(g_o_a13R) - MAJ(g_o_a13R, AR12, AR11);
    u32 cEL14 = g_p1_T18L - S1(g_o_e17L) - CH(g_o_e17L, EL16, EL15) - SHA256_K_18;
    u32 cER14 = g_p1_T18R - S1(g_o_e17R) - CH(g_o_e17R, ER16, ER15) - SHA256_K_18 - R46_DW18;
    for (u32 i18 = 0u; i18 < 2u && g_sub_n_eq18 < P1_CAP_EQ18; i18++) {
        u32 w18 = (i18 != 0u) ? R46_W18_1 : R46_W18_0;
        u32 EL14 = cEL14 - w18, ER14 = cER14 - w18;
        u32 AL10 = EL14 - T14L, AR10 = ER14 - T14R;
        u32 T13L = g_o_a13L - S0(AL12) - MAJ(AL12, AL11, AL10);
        u32 T13R = g_o_a13R - S0(AR12) - MAJ(AR12, AR11, AR10);
        u32 CE13L = g_p1_T17L - S1(EL16) - CH(EL16, EL15, EL14) - SHA256_K_17;
        u32 CE13R = g_p1_T17R - S1(ER16) - CH(ER16, ER15, ER14) - SHA256_K_17;
        if ((CE13R - R46_DW17 - T13R) == (CE13L - T13L) && g_sub_n_eq18 < P1_CAP_EQ18) {
            g_sub_n_eq18++;
            eq18_ctx_t nx;
            nx.AL13 = g_o_a13L; nx.AR13 = g_o_a13R; nx.AL12 = AL12; nx.AR12 = AR12;
            nx.AL11 = AL11; nx.AR11 = AR11; nx.AL10 = AL10; nx.AR10 = AR10;
            nx.EL16 = EL16; nx.ER16 = ER16; nx.EL15 = EL15; nx.ER15 = ER15; nx.EL14 = EL14; nx.ER14 = ER14;
            nx.T17L = g_p1_T17L; nx.T17R = g_p1_T17R; nx.T16L = g_p1_T16L; nx.T16R = g_p1_T16R;
            nx.T15L = T15L; nx.T15R = T15R; nx.T14L = T14L; nx.T14R = T14R;
            nx.T13L = T13L; nx.T13R = T13R; nx.CE13L = CE13L; nx.CE13R = CE13R;
            nx.w20 = w20; nx.w18 = w18;
            if (phase1_close_eq18_hit(nx)) return 1u;
        }
    }
    return 0u;
}

/* CIRCUIT_BOOL_ATOMS: exact 5-gate 1-bit SUB1 (2 XOR + 2 AND + 1 OR) & FA (2 XOR + 2 AND + 1 OR) */
#define SUB1_B(a, b, bi, d, bo) do { u32 _t = (b) ^ (bi); (d) = (a) ^ _t; (bo) = ((b) & (bi)) | (((~(a)) & 1u) & _t); } while (0)
#define FA_B(a, b, ci, s, co)   do { u32 _t = (a) ^ (b);  (s) = _t ^ (ci); (co) = ((a) & (b)) | (_t & (ci)); } while (0)

/* CIRCUIT_BOOL_PRIM: exact 2-input Boolean primitives (BitSlice-Unified v4, wrap-proof > B_det!) */
ALWAYS_INLINE u32 bool_S0_64(u32 x)   { return S0(x); }                                              /* 64g pure wire-rot 64-XOR */
ALWAYS_INLINE u32 bool_S1_64(u32 x)   { return S1(x); }                                              /* 64g pure wire-rot 64-XOR */
ALWAYS_INLINE u32 bool_lfsr5(u32 x)   { return (((x << 1u) & 0x1Fu) | (((x >> 4u) ^ (x >> 2u)) & 1u)); } /* 1g 5b maximal LFSR x^5+x^3+1 (period 31) */
ALWAYS_INLINE u32 bool_eq5_1(u32 x)   { return (((x & 1u) & (~(((x >> 1u) | (x >> 2u) | (x >> 3u) | (x >> 4u)) & 1u))) & 1u); } /* 4g (x&0x1F)==1 */
ALWAYS_INLINE u32 bool_inc21(u32 x)   { return (x + 1u) & 0x1FFFFFu; }                               /* 39g exact 21b HA ripple (max 2,097,151 > 1,082,368) */
ALWAYS_INLINE u32 bool_inc23(u32 x)   { return (x + 1u) & 0x7FFFFFu; }                               /* 43g exact 23b HA ripple (max 8,388,607 > 4,769,725) */

/* CIRCUIT_BOOL_TOG: sparse SSA bit toggle (<= 4 2-input XOR gates, 0 wb!) */
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w) { return w ^ 0x00200015u; } /* 4 XOR gates (hw=0x00200015 -> 4 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w) { return w ^ 0x00000002u; } /* 1 XOR gates (hw=0x00000002 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w) { return w ^ 0x00000008u; } /* 1 XOR gates (hw=0x00000008 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w) { return w ^ 0x00000020u; } /* 1 XOR gates (hw=0x00000020 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w) { return w ^ 0x00811040u; } /* 4 XOR gates (hw=0x00811040 -> 4 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w) { return w ^ 0x00000080u; } /* 1 XOR gates (hw=0x00000080 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w) { return w ^ 0x20100100u; } /* 3 XOR gates (hw=0x20100100 -> 3 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w) { return w ^ 0x00000200u; } /* 1 XOR gates (hw=0x00000200 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w) { return w ^ 0x80084400u; } /* 4 XOR gates (hw=0x80084400 -> 4 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w) { return w ^ 0x00000800u; } /* 1 XOR gates (hw=0x00000800 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w) { return w ^ 0x10002000u; } /* 2 XOR gates (hw=0x10002000 -> 2 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_18(u32 w) { return w ^ 0x00040000u; } /* 1 XOR gates (hw=0x00040000 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w) { return w ^ 0x00400000u; } /* 1 XOR gates (hw=0x00400000 -> 1 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_24(u32 w) { return w ^ 0x05000000u; } /* 2 XOR gates (hw=0x05000000 -> 2 <= 4) */
ALWAYS_INLINE u32 bool_cond_tog_30(u32 w) { return w ^ 0x40000000u; } /* 1 XOR gates (hw=0x40000000 -> 1 <= 4) */

/* CIRCUIT_BOOL_SLICE1_W20: exact 91-gate 1-bit unsigned Wallace/CSA carry-save slice (bits 0..12=cs, bit 13=bok) */
ALWAYS_INLINE u32 bool_slice1_w20_0(u32 w20, u32 cs) { u32 u20=(w20)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L)&1u,((g_o_ne18L)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R)&1u,((g_o_ne18R)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L)&1u, a13R=(g_o_a13R)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_1(u32 w20, u32 cs) { u32 u20=(w20 >> 1u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 1u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 1u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 1u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 1u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 1u)&1u,((g_o_ne18L >> 1u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 1u)&1u,((g_o_ne18R >> 1u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 1u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 1u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 1u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 1u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 1u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 1u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 1u)&1u, a13R=(g_o_a13R >> 1u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 1u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_2(u32 w20, u32 cs) { u32 u20=(w20 >> 2u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 2u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 2u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 2u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 2u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 2u)&1u,((g_o_ne18L >> 2u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 2u)&1u,((g_o_ne18R >> 2u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 2u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 2u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 2u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 2u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 2u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 2u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 2u)&1u, a13R=(g_o_a13R >> 2u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 2u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_3(u32 w20, u32 cs) { u32 u20=(w20 >> 3u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 3u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 3u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 3u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 3u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 3u)&1u,((g_o_ne18L >> 3u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 3u)&1u,((g_o_ne18R >> 3u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 3u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 3u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 3u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 3u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 3u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 3u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 3u)&1u, a13R=(g_o_a13R >> 3u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 3u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_4(u32 w20, u32 cs) { u32 u20=(w20 >> 4u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 4u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 4u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 4u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 4u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 4u)&1u,((g_o_ne18L >> 4u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 4u)&1u,((g_o_ne18R >> 4u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 4u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 4u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 4u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 4u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 4u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 4u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 4u)&1u, a13R=(g_o_a13R >> 4u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 4u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_5(u32 w20, u32 cs) { u32 u20=(w20 >> 5u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 5u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 5u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 5u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 5u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 5u)&1u,((g_o_ne18L >> 5u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 5u)&1u,((g_o_ne18R >> 5u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 5u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 5u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 5u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 5u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 5u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 5u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 5u)&1u, a13R=(g_o_a13R >> 5u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 5u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_6(u32 w20, u32 cs) { u32 u20=(w20 >> 6u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 6u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 6u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 6u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 6u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 6u)&1u,((g_o_ne18L >> 6u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 6u)&1u,((g_o_ne18R >> 6u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 6u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 6u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 6u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 6u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 6u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 6u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 6u)&1u, a13R=(g_o_a13R >> 6u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 6u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_7(u32 w20, u32 cs) { u32 u20=(w20 >> 7u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 7u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 7u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 7u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 7u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 7u)&1u,((g_o_ne18L >> 7u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 7u)&1u,((g_o_ne18R >> 7u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 7u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 7u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 7u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 7u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 7u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 7u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 7u)&1u, a13R=(g_o_a13R >> 7u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 7u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_8(u32 w20, u32 cs) { u32 u20=(w20 >> 8u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 8u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 8u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 8u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 8u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 8u)&1u,((g_o_ne18L >> 8u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 8u)&1u,((g_o_ne18R >> 8u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 8u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 8u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 8u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 8u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 8u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 8u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 8u)&1u, a13R=(g_o_a13R >> 8u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 8u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_9(u32 w20, u32 cs) { u32 u20=(w20 >> 9u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 9u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 9u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 9u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 9u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 9u)&1u,((g_o_ne18L >> 9u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 9u)&1u,((g_o_ne18R >> 9u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 9u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 9u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 9u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 9u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 9u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 9u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 9u)&1u, a13R=(g_o_a13R >> 9u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 9u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_10(u32 w20, u32 cs) { u32 u20=(w20 >> 10u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 10u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 10u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 10u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 10u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 10u)&1u,((g_o_ne18L >> 10u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 10u)&1u,((g_o_ne18R >> 10u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 10u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 10u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 10u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 10u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 10u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 10u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 10u)&1u, a13R=(g_o_a13R >> 10u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 10u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_11(u32 w20, u32 cs) { u32 u20=(w20 >> 11u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 11u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 11u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 11u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 11u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 11u)&1u,((g_o_ne18L >> 11u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 11u)&1u,((g_o_ne18R >> 11u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 11u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 11u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 11u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 11u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 11u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 11u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 11u)&1u, a13R=(g_o_a13R >> 11u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 11u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_12(u32 w20, u32 cs) { u32 u20=(w20 >> 12u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 12u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 12u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 12u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 12u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 12u)&1u,((g_o_ne18L >> 12u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 12u)&1u,((g_o_ne18R >> 12u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 12u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 12u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 12u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 12u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 12u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 12u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 12u)&1u, a13R=(g_o_a13R >> 12u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 12u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_13(u32 w20, u32 cs) { u32 u20=(w20 >> 13u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 13u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 13u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 13u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 13u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 13u)&1u,((g_o_ne18L >> 13u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 13u)&1u,((g_o_ne18R >> 13u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 13u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 13u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 13u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 13u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 13u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 13u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 13u)&1u, a13R=(g_o_a13R >> 13u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 13u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_14(u32 w20, u32 cs) { u32 u20=(w20 >> 14u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 14u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 14u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 14u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 14u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 14u)&1u,((g_o_ne18L >> 14u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 14u)&1u,((g_o_ne18R >> 14u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 14u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 14u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 14u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 14u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 14u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 14u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 14u)&1u, a13R=(g_o_a13R >> 14u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 14u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_15(u32 w20, u32 cs) { u32 u20=(w20 >> 15u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 15u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 15u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 15u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 15u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 15u)&1u,((g_o_ne18L >> 15u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 15u)&1u,((g_o_ne18R >> 15u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 15u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 15u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 15u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 15u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 15u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 15u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 15u)&1u, a13R=(g_o_a13R >> 15u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 15u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_16(u32 w20, u32 cs) { u32 u20=(w20 >> 16u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 16u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 16u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 16u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 16u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 16u)&1u,((g_o_ne18L >> 16u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 16u)&1u,((g_o_ne18R >> 16u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 16u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 16u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 16u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 16u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 16u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 16u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 16u)&1u, a13R=(g_o_a13R >> 16u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 16u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_17(u32 w20, u32 cs) { u32 u20=(w20 >> 17u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 17u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 17u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 17u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 17u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 17u)&1u,((g_o_ne18L >> 17u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 17u)&1u,((g_o_ne18R >> 17u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 17u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 17u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 17u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 17u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 17u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 17u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 17u)&1u, a13R=(g_o_a13R >> 17u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 17u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_18(u32 w20, u32 cs) { u32 u20=(w20 >> 18u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 18u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 18u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 18u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 18u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 18u)&1u,((g_o_ne18L >> 18u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 18u)&1u,((g_o_ne18R >> 18u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 18u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 18u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 18u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 18u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 18u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 18u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 18u)&1u, a13R=(g_o_a13R >> 18u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 18u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_19(u32 w20, u32 cs) { u32 u20=(w20 >> 19u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 19u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 19u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 19u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 19u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 19u)&1u,((g_o_ne18L >> 19u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 19u)&1u,((g_o_ne18R >> 19u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 19u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 19u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 19u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 19u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 19u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 19u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 19u)&1u, a13R=(g_o_a13R >> 19u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 19u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_20(u32 w20, u32 cs) { u32 u20=(w20 >> 20u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 20u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 20u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 20u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 20u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 20u)&1u,((g_o_ne18L >> 20u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 20u)&1u,((g_o_ne18R >> 20u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 20u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 20u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 20u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 20u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 20u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 20u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 20u)&1u, a13R=(g_o_a13R >> 20u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 20u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_21(u32 w20, u32 cs) { u32 u20=(w20 >> 21u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 21u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 21u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 21u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 21u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 21u)&1u,((g_o_ne18L >> 21u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 21u)&1u,((g_o_ne18R >> 21u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 21u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 21u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 21u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 21u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 21u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 21u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 21u)&1u, a13R=(g_o_a13R >> 21u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 21u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_22(u32 w20, u32 cs) { u32 u20=(w20 >> 22u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 22u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 22u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 22u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 22u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 22u)&1u,((g_o_ne18L >> 22u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 22u)&1u,((g_o_ne18R >> 22u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 22u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 22u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 22u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 22u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 22u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 22u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 22u)&1u, a13R=(g_o_a13R >> 22u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 22u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_23(u32 w20, u32 cs) { u32 u20=(w20 >> 23u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 23u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 23u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 23u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 23u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 23u)&1u,((g_o_ne18L >> 23u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 23u)&1u,((g_o_ne18R >> 23u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 23u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 23u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 23u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 23u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 23u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 23u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 23u)&1u, a13R=(g_o_a13R >> 23u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 23u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_24(u32 w20, u32 cs) { u32 u20=(w20 >> 24u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 24u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 24u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 24u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 24u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 24u)&1u,((g_o_ne18L >> 24u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 24u)&1u,((g_o_ne18R >> 24u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 24u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 24u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 24u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 24u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 24u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 24u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 24u)&1u, a13R=(g_o_a13R >> 24u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 24u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_25(u32 w20, u32 cs) { u32 u20=(w20 >> 25u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 25u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 25u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 25u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 25u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 25u)&1u,((g_o_ne18L >> 25u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 25u)&1u,((g_o_ne18R >> 25u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 25u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 25u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 25u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 25u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 25u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 25u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 25u)&1u, a13R=(g_o_a13R >> 25u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 25u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_26(u32 w20, u32 cs) { u32 u20=(w20 >> 26u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 26u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 26u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 26u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 26u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 26u)&1u,((g_o_ne18L >> 26u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 26u)&1u,((g_o_ne18R >> 26u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 26u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 26u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 26u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 26u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 26u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 26u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 26u)&1u, a13R=(g_o_a13R >> 26u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 26u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_27(u32 w20, u32 cs) { u32 u20=(w20 >> 27u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 27u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 27u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 27u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 27u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 27u)&1u,((g_o_ne18L >> 27u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 27u)&1u,((g_o_ne18R >> 27u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 27u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 27u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 27u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 27u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 27u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 27u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 27u)&1u, a13R=(g_o_a13R >> 27u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 27u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_28(u32 w20, u32 cs) { u32 u20=(w20 >> 28u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 28u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 28u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 28u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 28u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 28u)&1u,((g_o_ne18L >> 28u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 28u)&1u,((g_o_ne18R >> 28u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 28u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 28u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 28u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 28u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 28u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 28u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 28u)&1u, a13R=(g_o_a13R >> 28u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 28u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_29(u32 w20, u32 cs) { u32 u20=(w20 >> 29u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 29u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 29u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 29u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 29u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 29u)&1u,((g_o_ne18L >> 29u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 29u)&1u,((g_o_ne18R >> 29u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 29u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 29u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 29u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 29u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 29u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 29u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 29u)&1u, a13R=(g_o_a13R >> 29u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 29u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_30(u32 w20, u32 cs) { u32 u20=(w20 >> 30u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 30u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 30u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 30u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 30u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 30u)&1u,((g_o_ne18L >> 30u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 30u)&1u,((g_o_ne18R >> 30u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 30u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 30u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 30u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 30u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 30u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 30u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 30u)&1u, a13R=(g_o_a13R >> 30u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 30u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }
ALWAYS_INLINE u32 bool_slice1_w20_31(u32 w20, u32 cs) { u32 u20=(w20 >> 31u)&1u, b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u, b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u,cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u, cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u, e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R; SUB1_B((g_o_c16L >> 31u)&1u,u20,b16L,e16L,b16L); SUB1_B((g_o_c16R >> 31u)&1u,u20,b16R,e16R,b16R); SUB1_B((g_o_c12L >> 31u)&1u,u20,b12L,a12L,b12L); SUB1_B((g_o_c12R >> 31u)&1u,u20,b12R,a12R,b12R); SUB1_B((g_o_c15L >> 31u)&1u,((g_o_ne18L >> 31u)&1u)&e16L,b15L,e15L,b15L); SUB1_B((g_o_c15R >> 31u)&1u,((g_o_ne18R >> 31u)&1u)&e16R,b15R,e15R,b15R); FA_B(e15L,(g_o_bA11L >> 31u)&1u,cAL0,tL,cAL0); FA_B(tL,((g_o_axL >> 31u)&1u)&a12L,cAL1,a11L,cAL1); FA_B(e15R,(g_o_bA11R >> 31u)&1u,cAR0,tR,cAR0); FA_B(tR,((g_o_axR >> 31u)&1u)&a12R,cAR1,a11R,cAR1); u32 chL=e15L^(((g_o_e17L >> 31u)&1u)&(e16L^e15L)), chR=e15R^(((g_o_e17R >> 31u)&1u)&(e16R^e15R)); u32 a13L=(g_o_a13L >> 31u)&1u, a13R=(g_o_a13R >> 31u)&1u; u32 mjL=(a13L&a12L)^((a13L^a12L)&a11L), mjR=(a13R&a12R)^((a13R^a12R)&a11R); u32 s0_,c0_,s1_,c1_,sc,cc2; FA_B(mjR,chL,(~mjL)&1u,s0_,c0_); FA_B(s0_,(~chR)&1u,(g_o_bd >> 31u)&1u,s1_,c1_); u32 bok=(~(c0^s1_))&1u; FA_B(c0_,c1_,c0,sc,cc2); u32 nc0=c1^sc; u32 h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0; return (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u)|(bok<<13u); }

LOCAL_NOINLINE u32 dfs20_b30(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_30(w20, cs);
    u32 w1  = bool_cond_tog_30(w20);
    u32 cs1 = bool_slice1_w20_30(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_31(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u && g_sub_n_eq19 < P1_CAP_EQ19) {
            g_sub_n_eq19 = g_sub_n_eq19 + 1ULL;
            if (phase1_close_eq19_hit(w20)) return 1u;
        }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_31(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u && g_sub_n_eq19 < P1_CAP_EQ19) {
            g_sub_n_eq19 = g_sub_n_eq19 + 1ULL;
            if (phase1_close_eq19_hit(w1)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b24(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_24(w20, cs);
    u32 w1  = bool_cond_tog_24(w20);
    u32 cs1 = bool_slice1_w20_24(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_25(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_26(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_27(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_28(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_29(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) { if (dfs20_b30(w20, cur0)) return 1u; }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_25(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_26(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_27(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_28(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_29(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) { if (dfs20_b30(w1, cur1)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b22(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_22(w20, cs);
    u32 w1  = bool_cond_tog_22(w20);
    u32 cs1 = bool_slice1_w20_22(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_23(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) { if (dfs20_b24(w20, cur0)) return 1u; }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_23(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) { if (dfs20_b24(w1, cur1)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b18(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_18(w20, cs);
    u32 w1  = bool_cond_tog_18(w20);
    u32 cs1 = bool_slice1_w20_18(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_19(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_20(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_21(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) { if (dfs20_b22(w20, cur0)) return 1u; }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_19(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_20(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_21(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) { if (dfs20_b22(w1, cur1)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b13(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_13(w20, cs);
    u32 w1  = bool_cond_tog_13(w20);
    u32 cs1 = bool_slice1_w20_13(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_14(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_15(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_16(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_17(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) { if (dfs20_b18(w20, cur0)) return 1u; }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_14(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_15(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_16(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_17(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) { if (dfs20_b18(w1, cur1)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b11(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_11(w20, cs);
    u32 w1  = bool_cond_tog_11(w20);
    u32 cs1 = bool_slice1_w20_11(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_12(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) { if (dfs20_b13(w20, cur0)) return 1u; }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_12(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) { if (dfs20_b13(w1, cur1)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b10(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_10(w20, cs);
    u32 w1  = bool_cond_tog_10(w20);
    u32 cs1 = bool_slice1_w20_10(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        if (dfs20_b11(w20, cs0)) return 1u;
    }
    if ((cs1 >> 13u) != 0u) {
        if (dfs20_b11(w1, cs1)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b9(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_9(w20, cs);
    u32 w1  = bool_cond_tog_9(w20);
    u32 cs1 = bool_slice1_w20_9(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        if (dfs20_b10(w20, cs0)) return 1u;
    }
    if ((cs1 >> 13u) != 0u) {
        if (dfs20_b10(w1, cs1)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b8(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_8(w20, cs);
    u32 w1  = bool_cond_tog_8(w20);
    u32 cs1 = bool_slice1_w20_8(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        if (dfs20_b9(w20, cs0)) return 1u;
    }
    if ((cs1 >> 13u) != 0u) {
        if (dfs20_b9(w1, cs1)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b7(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_7(w20, cs);
    u32 w1  = bool_cond_tog_7(w20);
    u32 cs1 = bool_slice1_w20_7(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        if (dfs20_b8(w20, cs0)) return 1u;
    }
    if ((cs1 >> 13u) != 0u) {
        if (dfs20_b8(w1, cs1)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b6(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_6(w20, cs);
    u32 w1  = bool_cond_tog_6(w20);
    u32 cs1 = bool_slice1_w20_6(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        if (dfs20_b7(w20, cs0)) return 1u;
    }
    if ((cs1 >> 13u) != 0u) {
        if (dfs20_b7(w1, cs1)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b5(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_5(w20, cs);
    u32 w1  = bool_cond_tog_5(w20);
    u32 cs1 = bool_slice1_w20_5(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        if (dfs20_b6(w20, cs0)) return 1u;
    }
    if ((cs1 >> 13u) != 0u) {
        if (dfs20_b6(w1, cs1)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b3(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_3(w20, cs);
    u32 w1  = bool_cond_tog_3(w20);
    u32 cs1 = bool_slice1_w20_3(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_4(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) { if (dfs20_b5(w20, cur0)) return 1u; }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_4(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) { if (dfs20_b5(w1, cur1)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b1(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_1(w20, cs);
    u32 w1  = bool_cond_tog_1(w20);
    u32 cs1 = bool_slice1_w20_1(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        u32 cur0 = cs0;
        if ((cur0 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur0 = bool_slice1_w20_2(w20, cur0);
        }
        if ((cur0 >> 13u) != 0u) { if (dfs20_b3(w20, cur0)) return 1u; }
    }
    if ((cs1 >> 13u) != 0u) {
        u32 cur1 = cs1;
        if ((cur1 >> 13u) != 0u) {
            g_out_ex1_lo = bool_lfsr5(g_out_ex1_lo);
            if (bool_eq5_1(g_out_ex1_lo)) g_out_ex1_hi = bool_inc23(g_out_ex1_hi);
            cur1 = bool_slice1_w20_2(w1, cur1);
        }
        if ((cur1 >> 13u) != 0u) { if (dfs20_b3(w1, cur1)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 dfs20_b0(u32 w20, u32 cs) {
    g_out_pair_lo = bool_lfsr5(g_out_pair_lo);
    if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi);
    u32 cs0 = bool_slice1_w20_0(w20, cs);
    u32 w1  = bool_cond_tog_0(w20);
    u32 cs1 = bool_slice1_w20_0(w1, cs);
    if ((cs0 >> 13u) != 0u) {
        if (dfs20_b1(w20, cs0)) return 1u;
    }
    if ((cs1 >> 13u) != 0u) {
        if (dfs20_b1(w1, cs1)) return 1u;
    }
    return 0u;
}


LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
    const u32 A22   = RING_CA + R46_W22_REF, E22 = RING_CE + R46_W22_REF;
    const u32 KW22L = SHA256_K_22 + R46_W22_REF, KW22R = SHA256_K_22 + (R46_W22_REF + B31_DK);
    const u32 K21R  = SHA256_K_21 + R46_DW21;
    const u32 K20R  = SHA256_K_20 + R46_DW20;
    const u32 KW19L = SHA256_K_19 + R46_W19_FIX, KW19R = SHA256_K_19 + (R46_W19_FIX + R46_DW19);
    const u32 DW18_10 = R46_DW18 + R46_DW10;

    g_sub_pair_hi = 0ULL; g_sub_ex1_hi = 0ULL; g_sub_n_eq19 = 0ULL;
    g_sub_n_eq18 = 0u;

    for (u32 ohi = 0u; ohi < P1_SUB_HI && g_sub_n_eq19 < P1_CAP_EQ19 && g_sub_pair_hi < P1_SUB_PAIR_HI_CAP && g_sub_ex1_hi < P1_SUB_EX1_HI_CAP; ohi++) {
    for (u32 olo = 0u; olo < P1_SUB_LO && g_sub_n_eq19 < P1_CAP_EQ19 && g_sub_pair_hi < P1_SUB_PAIR_HI_CAP && g_sub_ex1_hi < P1_SUB_EX1_HI_CAP; olo++) {
        u256_t rv = sha256_ctr_rng_u256(1u);
        u32 u0 = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2 = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4 = (u32)(rv.w2),       u5 = (u32)(rv.w2 >> 32u);

        u32 A21 = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
        u32 db  = u1 & ~CORE_M_A21, AL20 = db | CORE_A1_21, AR20 = db | CORE_A2_21;
        u32 gb  = u2 & ~(CORE_M_E22 | CG25_MASK_U2), EL21 = gb | CORE_E1_22 | CG25_VAL_U2, ER21 = gb | CORE_E2_22 | CG25_VAL_U2;
        u32 hb  = u3 & ~CORE_M_E21, EL20 = hb | CORE_E1_21, ER20 = hb;
        u32 AL19 = u5, AR19 = AL19 ^ B31_DK;
        u32 ER19 = u4 | CG25_MASK_U4, EL19 = ER19 + CORE_DE20;

        u32 a22s = A22 - S0(A21);
        u32 T22L = a22s - MAJ(A21, AL20, AL19), T22R = a22s - MAJ(A21, AR20, AR19);
        u32 AL18 = E22 - T22L, AR18 = E22 - T22R;
        u32 T21L = A21 - S0(AL20) - MAJ(AL20, AL19, AL18), T21R = A21 - S0(AR20) - MAJ(AR20, AR19, AR18);
        u32 AL17 = EL21 - T21L, AR17 = ER21 - T21R;
        u32 T20L = AL20 - S0(AL19) - MAJ(AL19, AL18, AL17), T20R = AR20 - S0(AR19) - MAJ(AR19, AR18, AR17);
        u32 AL16 = EL20 - T20L, AR16 = ER20 - T20R;
        u32 T19L = AL19 - S0(AL18) - MAJ(AL18, AL17, AL16), T19R = AR19 - S0(AR18) - MAJ(AR18, AR17, AR16);

        u32 EL18 = T22L - S1(EL21) - CH(EL21, EL20, EL19) - KW22L;
        u32 ER18 = T22R - S1(ER21) - CH(ER21, ER20, ER19) - KW22R;
        u32 AL15 = EL19 - T19L, AR15 = ER19 - T19R;
        u32 T18L = AL18 - S0(AL17) - MAJ(AL17, AL16, AL15);
        u32 T18R = AR18 - S0(AR17) - MAJ(AR17, AR16, AR15);
        u32 AL14 = EL18 - T18L, AR14 = ER18 - T18R;
        u32 T17L = AL17 - S0(AL16) - MAJ(AL16, AL15, AL14);
        u32 T17R = AR17 - S0(AR16) - MAJ(AR16, AR15, AR14);

        u32 CE17L_o = T21L - S1(EL20) - CH(EL20, EL19, EL18) - SHA256_K_21;
        u32 CE17R_o = T21R - S1(ER20) - CH(ER20, ER19, ER18) - K21R;
        u32 T16sL   = AL16 - S0(AL15), T16sR = AR16 - S0(AR15);
        u32 c16sL   = T20L - SHA256_K_20 - S1(EL19) - (EL19 & EL18);
        u32 c16sR   = T20R - K20R        - S1(ER19) - (ER19 & ER18);
        u32 ne19L   = ~EL19, ne19R = ~ER19, ne18L = ~EL18, ne18R = ~ER18;
        u32 c15sL   = T19L - KW19L - S1(EL18), c15sR = T19R - KW19R - S1(ER18);
        u32 bA11sL  = S0(AL14) - AL15, bA11sR = S0(AR14) - AR15;
        u32 bd_o    = (T18R - T18L) - DW18_10 - (AR14 - AL14);

        g_p1_AL15 = AL15; g_p1_AR15 = AR15; g_p1_AL14 = AL14; g_p1_AR14 = AR14;
        g_p1_T18L = T18L; g_p1_T18R = T18R; g_p1_T17L = T17L; g_p1_T17R = T17R;
        g_o_ne18L = ne18L; g_o_ne18R = ne18R;

        g_out_pair_lo = 1u; g_out_pair_hi = 0u;
        g_out_ex1_lo  = 1u; g_out_ex1_hi  = 0u;

        /* Uncapped sweep of ALL 1,024 (32 x 32) exact 25b-CG k6-aligned w21_base cosets (0.00e+00 per-outer truncation!) */
        for (u32 h21 = 0u; h21 < 32u; h21++) {
            u32 w_hi = R46_W21_REF
                     ^ ((0u - (h21 & 1u)) & 0x02000000u)
                     ^ ((0u - ((h21 >> 1u) & 1u)) & 0x040a0000u)
                     ^ ((0u - ((h21 >> 2u) & 1u)) & 0x08000000u)
                     ^ ((0u - ((h21 >> 3u) & 1u)) & 0x20000000u)
                     ^ ((0u - ((h21 >> 4u) & 1u)) & 0x80000002u);
            for (u32 l21 = 0u; l21 < 32u; l21++) {
                u32 wb = w_hi
                       ^ ((l21 & 1u) << 6u)
                       ^ ((l21 & 6u) << 7u)
                       ^ ((l21 & 8u) << 11u)
                       ^ ((l21 & 16u) << 14u);
                u32 EL17 = CE17L_o - wb, ER17 = CE17R_o - wb;
                u32 AL13 = EL17 - T17L,  AR13 = ER17 - T17R;
                u32 aaL  = AL14 & AL13,  axL  = AL14 ^ AL13;
                u32 aaR  = AR14 & AR13,  axR  = AR14 ^ AR13;
                u32 T16L = T16sL - (aaL ^ (axL & AL15));
                u32 T16R = T16sR - (aaR ^ (axR & AR15));
                u32 c16L = c16sL - (ne19L & EL17);
                u32 c16R = c16sR - (ne19R & ER17);
                u32 c15L = c15sL - (EL18 & EL17);
                u32 c15R = c15sR - (ER18 & ER17);

                g_o_w21_base = wb;
                g_p1_T16L = T16L; g_p1_T16R = T16R;
                g_o_c16L  = c16L; g_o_c16R  = c16R;
                g_o_c12L  = c16L - T16L; g_o_c12R = c16R - T16R;
                g_o_c15L  = c15L; g_o_c15R  = c15R;
                g_o_bA11L = bA11sL + aaL;
                g_o_bA11R = bA11sR + aaR;
                g_o_axL   = axL;  g_o_axR   = axR;
                g_o_e17L  = EL17; g_o_e17R  = ER17; g_o_a13L = AL13; g_o_a13R = AR13;
                g_o_bd    = bd_o
                            + (bool_S1_64(EL17) - bool_S1_64(ER17))
                            + (bool_S0_64(AR13) - bool_S0_64(AL13));

                /* Initial carry-save state cs0: bias +2 -> c1 = 1 (bit 11 = 0x800u)! */
                if (dfs20_b0(R46_F20_BASE, 0x800u)) return 1u;
            }
        }
        g_sub_pair_hi = g_sub_pair_hi + (u64)g_out_pair_hi + 1ULL;
        g_sub_ex1_hi  = g_sub_ex1_hi  + (u64)g_out_ex1_hi  + 1ULL;
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    g_win_n_eq17 = 0ULL; g_win_n_eq16 = 0ULL; g_win_n_eq14 = 0ULL; g_win_n_eq13 = 0ULL;
    for (u32 sa = 0u; sa < P1_WIN_SUB_HI; sa++) {
        for (u32 sb = 0u; sb < P1_WIN_SUB_LO; sb++) {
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
        lo = lo + 1ULL;
        if (lo == 0ULL) hi = hi + 1ULL;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: ZERO-RAM TOP-6-BIT W[0] + K=32 M_lin^(-1) 64-LANE BS64 ENGINE
 *   + DYNAMIC 25b-CG FLOATING-W[21] (64 k6) + DYNAMIC 2q-SG(W[22]') CONFIRMATION
 * ========================================================================================== */
typedef struct { u64 b0, b1, b2, b3, b4, b5; } bank6_t;
typedef struct {
    bank6_t abk0, abk1, ebk0, ebk1;
    bank6_t mc0, mc1, mc2, mc3;
} r46v4_mitmctx_t;

#define R47M_FA(A,B,C,S,CO) do{u64 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
#define R47M_HA(A,B,S,CO) do{u64 _a=(A),_b=(B);(S)=_a^_b;(CO)=_a&_b;}while(0)
#define R47M_B(X,M) ((((X)&(M))!=0u)?~0ULL:0ULL)
#define R47M_X(X,M,V) ((((X)&(M))!=0u)?~(V):(V))
/* Straight-line unrolled (loop_depth=0, branchless, K_f=1, ZERO pointer args, ZERO RAM, ZERO local arrays, ZERO .rodata)
 * 64-lane Top-6-Bit W[0] Hoisted Zero-RAM K=32 M_lin^{-1} Exact W[16]' Preimage Filter (6,413,633 / 2^32 exact unique R)! */
LOCAL_NOINLINE u64 r46v4_mlin_k32_top6_bs64(r46v4_mitmctx_t ctx, u32 ca, u32 ce, u32 K_sc, u32 p0_s, u32 p1_s) {
  u32 ca_nz=(ca!=0u)?1u:0u, ce_nz=(ce!=0u)?1u:0u;
  u64 ab0=ca_nz?ctx.abk1.b0:ctx.abk0.b0, eb0=ce_nz?ctx.ebk1.b0:ctx.ebk0.b0, mlo0=ca_nz?ctx.mc2.b0:ctx.mc0.b0, mhi0=ca_nz?ctx.mc3.b0:ctx.mc1.b0, mc0=ce_nz?mhi0:mlo0;
  u64 ab1=ca_nz?ctx.abk1.b1:ctx.abk0.b1, eb1=ce_nz?ctx.ebk1.b1:ctx.ebk0.b1, mlo1=ca_nz?ctx.mc2.b1:ctx.mc0.b1, mhi1=ca_nz?ctx.mc3.b1:ctx.mc1.b1, mc1=ce_nz?mhi1:mlo1;
  u64 ab2=ca_nz?ctx.abk1.b2:ctx.abk0.b2, eb2=ce_nz?ctx.ebk1.b2:ctx.ebk0.b2, mlo2=ca_nz?ctx.mc2.b2:ctx.mc0.b2, mhi2=ca_nz?ctx.mc3.b2:ctx.mc1.b2, mc2=ce_nz?mhi2:mlo2;
  u64 ab3=ca_nz?ctx.abk1.b3:ctx.abk0.b3, eb3=ce_nz?ctx.ebk1.b3:ctx.ebk0.b3, mlo3=ca_nz?ctx.mc2.b3:ctx.mc0.b3, mhi3=ca_nz?ctx.mc3.b3:ctx.mc1.b3, mc3=ce_nz?mhi3:mlo3;
  u64 ab4=ca_nz?ctx.abk1.b4:ctx.abk0.b4, eb4=ce_nz?ctx.ebk1.b4:ctx.ebk0.b4, mlo4=ca_nz?ctx.mc2.b4:ctx.mc0.b4, mhi4=ca_nz?ctx.mc3.b4:ctx.mc1.b4, mc4=ce_nz?mhi4:mlo4;
  u64 ab5=ca_nz?ctx.abk1.b5:ctx.abk0.b5, eb5=ce_nz?ctx.ebk1.b5:ctx.ebk0.b5, mlo5=ca_nz?ctx.mc2.b5:ctx.mc0.b5, mhi5=ca_nz?ctx.mc3.b5:ctx.mc1.b5, mc5=ce_nz?mhi5:mlo5;
  u64 s0_24=R47M_X(p0_s,0x1000000u,ab0), s0_13=R47M_X(p0_s,0x2000u,ab0), s0_4=R47M_X(p0_s,0x10u,ab0);
  u64 s0_25=R47M_X(p0_s,0x2000000u,ab1), s0_14=R47M_X(p0_s,0x4000u,ab1), s0_5=R47M_X(p0_s,0x20u,ab1);
  u64 s0_26=R47M_X(p0_s,0x4000000u,ab2), s0_15=R47M_X(p0_s,0x8000u,ab2), s0_6=R47M_X(p0_s,0x40u,ab2);
  u64 s0_27=R47M_X(p0_s,0x8000000u,ab3), s0_16=R47M_X(p0_s,0x10000u,ab3), s0_7=R47M_X(p0_s,0x80u,ab3);
  u64 s0_28=R47M_X(p0_s,0x10000000u,ab4), s0_17=R47M_X(p0_s,0x20000u,ab4), s0_8=R47M_X(p0_s,0x100u,ab4);
  u64 s0_29=R47M_X(p0_s,0x20000000u,ab5), s0_18=R47M_X(p0_s,0x40000u,ab5), s0_9=R47M_X(p0_s,0x200u,ab5);
  u64 ex20=eb0^eb5, s1_20=R47M_X(p1_s,0x100000u,ex20);
  u64 s1_15=R47M_X(p1_s,0x8000u,eb0), s1_1=R47M_X(p1_s,0x2u,eb0);
  u64 s1_21=R47M_X(p1_s,0x200000u,eb1), s1_16=R47M_X(p1_s,0x10000u,eb1), s1_2=R47M_X(p1_s,0x4u,eb1);
  u64 s1_22=R47M_X(p1_s,0x400000u,eb2), s1_17=R47M_X(p1_s,0x20000u,eb2), s1_3=R47M_X(p1_s,0x8u,eb2);
  u64 s1_23=R47M_X(p1_s,0x800000u,eb3), s1_18=R47M_X(p1_s,0x40000u,eb3), s1_4=R47M_X(p1_s,0x10u,eb3);
  u64 s1_24=R47M_X(p1_s,0x1000000u,eb4), s1_19=R47M_X(p1_s,0x80000u,eb4), s1_5=R47M_X(p1_s,0x20u,eb4);
  u64 s1_25=R47M_X(p1_s,0x2000000u,eb5), s1_6=R47M_X(p1_s,0x40u,eb5);
  u64 r0=R47M_B(K_sc,0x1u);
  u64 kb1=R47M_B(K_sc,0x2u), r1, cc1; R47M_HA(s1_1,kb1,r1,cc1);
  u64 kb2=R47M_B(K_sc,0x4u), cs2, cc2; R47M_HA(s1_2,kb2,cs2,cc2);
  u64 kb3=R47M_B(K_sc,0x8u), cs3, cc3; R47M_HA(s1_3,kb3,cs3,cc3);
  u64 kb4=R47M_B(K_sc,0x10u), cs4, cc4; R47M_FA(s0_4,s1_4,kb4,cs4,cc4);
  u64 kb5=R47M_B(K_sc,0x20u), cs5, cc5; R47M_FA(s0_5,s1_5,kb5,cs5,cc5);
  u64 kb6=R47M_B(K_sc,0x40u), cs6, cc6; R47M_FA(s0_6,s1_6,kb6,cs6,cc6);
  u64 kb7=R47M_B(K_sc,0x80u), cs7, cc7; R47M_HA(s0_7,kb7,cs7,cc7);
  u64 kb8=R47M_B(K_sc,0x100u), cs8, cc8; R47M_HA(s0_8,kb8,cs8,cc8);
  u64 kb9=R47M_B(K_sc,0x200u), cs9, cc9; R47M_HA(s0_9,kb9,cs9,cc9);
  u64 kb10=R47M_B(K_sc,0x400u), cs10=kb10, cc10=0ULL;
  u64 kb11=R47M_B(K_sc,0x800u), cs11=kb11, cc11=0ULL;
  u64 kb12=R47M_B(K_sc,0x1000u), cs12=kb12, cc12=0ULL;
  u64 kb13=R47M_B(K_sc,0x2000u), cs13, cc13; R47M_HA(s0_13,kb13,cs13,cc13);
  u64 kb14=R47M_B(K_sc,0x4000u), cs14, cc14; R47M_HA(s0_14,kb14,cs14,cc14);
  u64 kb15=R47M_B(K_sc,0x8000u), cs15, cc15; R47M_FA(s0_15,s1_15,kb15,cs15,cc15);
  u64 kb16=R47M_B(K_sc,0x10000u), cs16, cc16; R47M_FA(s0_16,s1_16,kb16,cs16,cc16);
  u64 kb17=R47M_B(K_sc,0x20000u), cs17, cc17; R47M_FA(s0_17,s1_17,kb17,cs17,cc17);
  u64 kb18=R47M_B(K_sc,0x40000u), cs18, cc18; R47M_FA(s0_18,s1_18,kb18,cs18,cc18);
  u64 kb19=R47M_B(K_sc,0x80000u), cs19, cc19; R47M_HA(s1_19,kb19,cs19,cc19);
  u64 kb20=R47M_B(K_sc,0x100000u), cs20, cc20; R47M_HA(s1_20,kb20,cs20,cc20);
  u64 kb21=R47M_B(K_sc,0x200000u), cs21, cc21; R47M_HA(s1_21,kb21,cs21,cc21);
  u64 kb22=R47M_B(K_sc,0x400000u), cs22, cc22; R47M_HA(s1_22,kb22,cs22,cc22);
  u64 kb23=R47M_B(K_sc,0x800000u), cs23, cc23; R47M_HA(s1_23,kb23,cs23,cc23);
  u64 kb24=R47M_B(K_sc,0x1000000u), cs24, cc24; R47M_FA(s0_24,s1_24,kb24,cs24,cc24);
  u64 kb25=R47M_B(K_sc,0x2000000u), cs25, cc25; R47M_FA(s0_25,s1_25,kb25,cs25,cc25);
  u64 kb26=R47M_B(K_sc,0x4000000u), cs26, cc26; R47M_FA(s0_26,mc0,kb26,cs26,cc26);
  u64 kb27=R47M_B(K_sc,0x8000000u), cs27, cc27; R47M_FA(s0_27,mc1,kb27,cs27,cc27);
  u64 kb28=R47M_B(K_sc,0x10000000u), cs28, cc28; R47M_FA(s0_28,mc2,kb28,cs28,cc28);
  u64 kb29=R47M_B(K_sc,0x20000000u), cs29, cc29; R47M_FA(s0_29,mc3,kb29,cs29,cc29);
  u64 kb30=R47M_B(K_sc,0x40000000u), cs30, cc30; R47M_HA(mc4,kb30,cs30,cc30);
  u64 kb31=R47M_B(K_sc,0x80000000u), cs31=mc5^kb31;
  u64 cr=0ULL, r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;
  R47M_HA(cs2,cc1,r2,cr);
  R47M_FA(cs3,cc2,cr,r3,cr); R47M_FA(cs4,cc3,cr,r4,cr);
  R47M_FA(cs5,cc4,cr,r5,cr); R47M_FA(cs6,cc5,cr,r6,cr);
  R47M_FA(cs7,cc6,cr,r7,cr); R47M_FA(cs8,cc7,cr,r8,cr);
  R47M_FA(cs9,cc8,cr,r9,cr); R47M_FA(cs10,cc9,cr,r10,cr);
  R47M_FA(cs11,cc10,cr,r11,cr); R47M_FA(cs12,cc11,cr,r12,cr);
  R47M_FA(cs13,cc12,cr,r13,cr); R47M_FA(cs14,cc13,cr,r14,cr);
  R47M_FA(cs15,cc14,cr,r15,cr); R47M_FA(cs16,cc15,cr,r16,cr);
  R47M_FA(cs17,cc16,cr,r17,cr); R47M_FA(cs18,cc17,cr,r18,cr);
  R47M_FA(cs19,cc18,cr,r19,cr); R47M_FA(cs20,cc19,cr,r20,cr);
  R47M_FA(cs21,cc20,cr,r21,cr); R47M_FA(cs22,cc21,cr,r22,cr);
  R47M_FA(cs23,cc22,cr,r23,cr); R47M_FA(cs24,cc23,cr,r24,cr);
  R47M_FA(cs25,cc24,cr,r25,cr); R47M_FA(cs26,cc25,cr,r26,cr);
  R47M_FA(cs27,cc26,cr,r27,cr); R47M_FA(cs28,cc27,cr,r28,cr);
  R47M_FA(cs29,cc28,cr,r29,cr); R47M_FA(cs30,cc29,cr,r30,cr);
  r31=cs31^cc30^cr;
  u64 x0=r3^r21, x1=r7^r11, x2=r20^r30, x3=r0^r12;
  u64 x4=r6^r10, x5=r9^r25, x6=r22^r24, x7=r1^r4;
  u64 x8=r14^r18, x9=r27^r29, x10=r19^r23, x11=r2^r28;
  u64 x12=r13^r15, x13=r5^r8, x14=r16^x0, x15=r17^r26;
  u64 x16=x1^x6, x17=x2^x3, x18=x7^x10, x19=r11^x5;
  u64 x20=r16^x8, x21=x4^x9, x22=r15^x11, x23=r28^r30;
  u64 x24=r29^x15, x25=x0^x8, x26=x5^x14, x27=x12^x16;
  u64 x28=r4^r19, x29=r5^x10, x30=r6^x18, x31=r8^x4;
  u64 x32=r10^x9, x33=r12^r21, x34=r13^x13, x35=r14^r19;
  u64 x36=r23^x17, x37=r24^x22, x38=r26^r27, x39=r26^x20;
  u64 x40=x2^x14, x41=r0^x13, x42=r1^x5, x43=r2^r18;
  u64 x44=r4^x11, x45=r5^x12, x46=r6^x9, x47=r7^x18;
  u64 x48=r9^x31, x49=r12^x21, x50=r13^x19, x51=r17^x40;
  u64 x52=r22^x3, x53=r25^r30, x54=r27^x15, x55=x0^x27;
  u64 x56=x1^x12, x57=x2^x19, x58=x2^x27, x59=x3^x35;
  u64 x60=x4^x6, x61=x6^x39, x62=x7^x11, x63=x7^x23;
  u64 x64=x26^x45, x65=x30^x58;
  u64 w0=r13^x9^x16^x29^x33^x43^x53;
  u64 w1=x17^x31^x44^x61;
  u64 w2=r1^r17^r23^r30^x13^x49^x55;
  u64 w3=r3^x16^x23^x48^x59;
  u64 w4=r29^x65;
  u64 w5=r7^r10^r24^x17^x25^x28^x34;
  u64 w6=r2^r15^r20^r22^r25^x8^x32^x47;
  u64 w7=r11^r26^x10^x13^x37^x40;
  u64 w8=r8^x28^x32^x51;
  u64 w9=r0^r10^r22^x11^x29^x50^x51;
  u64 w10=r8^x18^x24^x25^x57;
  u64 w11=x6^x36^x38^x64;
  u64 w12=x5^x13^x16^x20^x24^x62;
  u64 w13=x15^x48^x55;
  u64 w14=r29^x4^x25^x29^x52;
  u64 w15=x65;
  u64 w16=r20^r24^x20^x49^x50;
  u64 w17=r10^r25^x15^x23^x33^x35^x56;
  u64 w18=r19^r24^x12^x21^x39^x57;
  u64 w19=x25^x36^x44^x54^x56;
  u64 w20=x8^x21^x63^x64;
  u64 w21=r6^x0^x37^x54^x59;
  u64 w22=r7^r8^x36^x37^x42^x46;
  u64 w23=x19^x34^x38^x52^x62;
  u64 w24=x32^x41^x61^x63;
  u64 w25=r17^x3^x22^x26^x47^x60;
  u64 w26=r5^x1^x4^x17^x24^x42;
  u64 w27=r8^x1^x3^x14^x30^x38^x53;
  u64 w28=r11^r18^r20^r23^r28^x7^x24^x33^x60;
  u64 w30=x1^x26^x28^x41^x46;
  u64 par0=r9^r21^r23^r31^x1^x21^x34^x43;
  u64 P0_0=w0&r0, P1_0=(~w0)&r0;
  u64 P0_1=w1&r1, P1_1=(~w1)&r1, Q0_1=w1&(~r1);
  u64 P0_2=w2&r2, P1_2=(~w2)&r2, Q0_2=w2&(~r2), Q1_2=(~w2)&(~r2);
  u64 P0_3=w3&r3, P1_3=(~w3)&r3, Q1_3=(~w3)&(~r3);
  u64 P0_4=w4&r4, P1_4=(~w4)&r4, Q0_4=w4&(~r4), Q1_4=(~w4)&(~r4);
  u64 P0_5=w5&r5, P1_5=(~w5)&r5, Q0_5=w5&(~r5), Q1_5=(~w5)&(~r5);
  u64 P0_6=w6&r6, P1_6=(~w6)&r6, Q0_6=w6&(~r6), Q1_6=(~w6)&(~r6);
  u64 P0_7=w7&r7, P1_7=(~w7)&r7, Q0_7=w7&(~r7), Q1_7=(~w7)&(~r7);
  u64 P0_8=w8&r8, P1_8=(~w8)&r8, Q0_8=w8&(~r8), Q1_8=(~w8)&(~r8);
  u64 P0_9=w9&r9, P1_9=(~w9)&r9, Q0_9=w9&(~r9), Q1_9=(~w9)&(~r9);
  u64 P0_10=w10&r10, P1_10=(~w10)&r10, Q0_10=w10&(~r10), Q1_10=(~w10)&(~r10);
  u64 P0_11=w11&r11, P1_11=(~w11)&r11, Q0_11=w11&(~r11), Q1_11=(~w11)&(~r11);
  u64 P0_12=w12&r12, P1_12=(~w12)&r12, Q0_12=w12&(~r12), Q1_12=(~w12)&(~r12);
  u64 P0_13=w13&r13, P1_13=(~w13)&r13, Q0_13=w13&(~r13), Q1_13=(~w13)&(~r13);
  u64 P0_14=w14&r14, P1_14=(~w14)&r14, Q0_14=w14&(~r14), Q1_14=(~w14)&(~r14);
  u64 P0_15=w15&r15, P1_15=(~w15)&r15, Q0_15=w15&(~r15), Q1_15=(~w15)&(~r15);
  u64 P0_16=w16&r16, P1_16=(~w16)&r16, Q0_16=w16&(~r16), Q1_16=(~w16)&(~r16);
  u64 P0_17=w17&r17, P1_17=(~w17)&r17, Q0_17=w17&(~r17), Q1_17=(~w17)&(~r17);
  u64 P0_18=w18&r18, P1_18=(~w18)&r18, Q0_18=w18&(~r18), Q1_18=(~w18)&(~r18);
  u64 P0_19=w19&r19, P1_19=(~w19)&r19, Q0_19=w19&(~r19), Q1_19=(~w19)&(~r19);
  u64 P0_20=w20&r20, P1_20=(~w20)&r20, Q0_20=w20&(~r20), Q1_20=(~w20)&(~r20);
  u64 P0_21=w21&r21, P1_21=(~w21)&r21, Q0_21=w21&(~r21), Q1_21=(~w21)&(~r21);
  u64 P0_22=w22&r22, P1_22=(~w22)&r22, Q0_22=w22&(~r22), Q1_22=(~w22)&(~r22);
  u64 P0_23=w23&r23, P1_23=(~w23)&r23, Q0_23=w23&(~r23), Q1_23=(~w23)&(~r23);
  u64 P0_24=w24&r24, P1_24=(~w24)&r24, Q0_24=w24&(~r24), Q1_24=(~w24)&(~r24);
  u64 P0_25=w25&r25, P1_25=(~w25)&r25, Q0_25=w25&(~r25), Q1_25=(~w25)&(~r25);
  u64 P0_26=w26&r26, P1_26=(~w26)&r26, Q0_26=w26&(~r26), Q1_26=(~w26)&(~r26);
  u64 P0_27=w27&r27, P1_27=(~w27)&r27, Q0_27=w27&(~r27), Q1_27=(~w27)&(~r27);
  u64 P0_28=w28&r28, Q0_28=w28&(~r28), Q1_28=(~w28)&(~r28);
  u64 P0_30=w30&r30, P1_30=(~w30)&r30, Q0_30=w30&(~r30), Q1_30=(~w30)&(~r30);
  u64 o0=P0_3|Q1_27, o1=P0_0|Q1_25, o2=P0_1|P0_9, o3=P0_2|Q1_26;
  u64 o4=P0_5|par0, o5=P1_0|Q0_25, o6=P1_2|Q0_26, o7=P1_3|Q0_30;
  u64 o8=P1_5|(~par0), o9=P0_6|P0_7, o10=P1_11|Q1_28, o11=Q0_23|Q0_24;
  u64 o12=Q1_23|Q1_24, o13=Q1_30|(~r29), o14=P0_4|P1_1, o15=P0_12|P0_17;
  u64 o16=P1_6|P1_14, o17=Q0_20|Q1_21, o18=Q0_21|Q1_20, o19=Q0_27|Q0_28;
  u64 o20=P0_8|P0_10, o21=P1_1|P1_4, o22=P1_7|P1_15, o23=P0_15|P0_16;
  u64 o24=P1_8|P1_10, o25=Q0_15|Q1_19, o26=Q0_18|Q1_22, o27=Q0_22|Q1_18;
  u64 o28=Q1_16|Q1_17, o29=P0_1|Q1_15, o30=P0_5|(~par0), o31=P0_11|P0_14;
  u64 o32=P1_13|P1_21, o33=Q0_14|o0, o34=Q1_9|Q1_11, o35=o2|o15;
  u64 o36=o10|o16, o37=P0_6|o22, o38=P0_8|P1_10, o39=P0_10|P1_8;
  u64 o40=P0_13|P0_21, o41=(~r29)|o7, o42=P0_3|P0_19, o43=P0_7|o36;
  u64 o44=P0_18|P0_22, o45=P1_5|par0, o46=P1_6|Q0_28, o47=P1_7|o25;
  u64 o48=P1_9|P1_16, o49=P1_12|o4, o50=Q0_5|o28, o51=Q0_7|Q0_9;
  u64 o52=Q0_16|Q1_17, o53=Q0_17|Q0_19, o54=Q1_12|Q1_14, o55=P0_0|Q0_25;
  u64 o56=P0_2|P0_20, o57=P0_23|P0_24, o58=P1_0|Q1_25, o59=P1_11|P1_17;
  u64 o60=P1_18|P1_22, o61=P1_23|P1_24, o62=Q0_8|Q0_10, o63=Q0_13|o26;
  u64 o64=Q0_23|Q1_24, o65=Q0_24|Q1_23, o66=Q1_8|Q1_10, o67=Q1_13|o27;
  u64 o68=o3|o12, o69=o6|o11, o70=P0_0|P0_26, o71=P0_11|o8;
  u64 o72=P0_12|o10, o73=P0_19|o0, o74=P0_27|o35, o75=P1_2|P1_20;
  u64 o76=Q0_11|Q0_12, o77=Q0_17|o47, o78=Q0_18|Q0_22, o79=Q0_19|Q0_27;
  u64 o80=Q0_20|Q0_21, o81=Q1_3|o50, o82=Q1_7|o34, o83=Q1_12|o33;
  u64 o84=Q1_18|Q1_22, o85=Q1_20|Q1_21, o86=Q1_30|o5, o87=o1|o13;
  u64 o88=o2|o49, o89=o9|o23, o90=o9|o53, o91=o19|o29;
  u64 o92=o32|o60, o93=o40|o44, o94=o42|o74, o95=P0_9|o14;
  u64 o96=P0_9|o21, o97=P0_16|P1_19, o98=P1_0|P1_26, o99=Q0_30|(~r29);
  u64 o100=Q1_28|Q1_30, o101=Q1_28|o13, o102=o3|o11, o103=o6|o12;
  u64 o104=o20|o31, o105=o24|o31, o106=P0_1|o30, o107=P0_4|P0_13;
  u64 o108=P0_14|o48, o109=P0_18|Q0_22, o110=P0_25|o57, o111=P0_28|P1_25;
  u64 o112=P1_3|Q1_27, o113=P1_4|P1_13, o114=P1_9|P1_12, o115=P1_12|o59;
  u64 o116=P1_16|o43, o117=P1_17|o73, o118=P1_18|Q1_22, o119=Q0_6|par0;
  u64 o120=Q0_14|o76, o121=Q0_15|Q1_6, o122=Q0_16|o34, o123=Q0_19|o82;
  u64 o124=Q0_27|o4, o125=Q1_11|(~par0), o126=Q1_16|o90, o127=Q1_19|o51;
  u64 o128=o1|o18, o129=o3|o39, o130=o4|o46, o131=o5|o17;
  u64 o132=o6|o38, o133=o8|o19, o134=o8|o79, o135=o16|o22;
  u64 o136=o29|o83, o137=o37|o88, o138=o48|o135, o139=o54|o81;
  u64 o140=o56|o70, o141=o72|o108, o142=o75|o92, o143=o77|o122;
  u64 o144=o89|o94, o145=P0_2|Q0_26, o146=P0_4|o1, o147=P0_12|o8;
  u64 o148=P0_13|o96, o149=P0_14|o59, o150=P0_28|o93, o151=P1_2|Q1_26;
  u64 o152=P1_3|P1_9, o153=P1_4|o5, o154=P1_4|o61, o155=P1_13|o95;
  u64 o156=Q0_26|o56, o157=o1|o14, o158=o5|o21, o159=o17|o55;
  u64 o160=o18|o58, o161=o20|o37, o162=o52|o78, o163=o52|o84;
  u64 o164=o64|o80, o165=o65|o85, o166=o98|o111, o167=o110|o140;
  u64 o168=o142|o166, o169=o150|o167, o170=P0_1|P1_6, o171=P0_2|P0_18;
  u64 o172=P0_3|P1_7, o173=P0_4|o0, o174=P0_4|o104, o175=P0_6|Q1_14;
  u64 o176=P0_7|(~r20), o177=P0_8|Q0_10, o178=P0_11|Q1_15, o179=P0_13|P0_15;
  u64 o180=P0_15|P1_13, o181=P0_16|P1_14, o182=P0_17|P0_19, o183=P0_17|(~r22);
  u64 o184=P0_20|P0_22, o185=P0_20|o23, o186=P0_25|o32, o187=P0_30|o4;
  u64 o188=P1_2|P1_15, o189=P1_3|par0, o190=P1_4|o69, o191=P1_8|Q1_10;
  u64 o192=P1_9|P1_19, o193=P1_14|(~r26), o194=P1_15|P1_20, o195=P1_18|o98;
  u64 o196=P1_19|P1_27, o197=P1_20|o23, o198=P1_22|o70, o199=P1_25|o40;
  u64 o200=P1_30|(~r30), o201=Q0_1|Q0_6, o202=Q0_2|Q1_4, o203=Q0_4|Q0_26;
  u64 o204=Q0_4|o103, o205=Q0_11|Q0_28, o206=Q0_12|Q0_13, o207=Q0_12|Q1_13;
  u64 o208=Q0_13|o27, o209=Q0_13|o162, o210=Q0_14|(~r7), o211=Q0_15|(~r13);
  u64 o212=Q0_16|(~r15), o213=Q0_28|(~r24), o214=Q0_30|o15, o215=Q0_30|o45;
  u64 o216=Q1_2|o125, o217=Q1_4|o102, o218=Q1_5|(~r3), o219=Q1_6|Q1_14;
  u64 o220=Q1_13|o26, o221=Q1_13|o163, o222=Q1_16|Q1_27, o223=Q1_19|(~r12);
  u64 o224=Q1_19|(~r17), o225=Q1_26|o75, o226=Q1_26|o125, o227=Q1_27|(~r0);
  u64 o228=Q1_27|(~r23), o229=Q1_28|(~r5), o230=Q1_28|(~r10), o231=Q1_30|o91;
  u64 o232=(~r1)|o81, o233=(~r2)|o119, o234=(~r4)|o50, o235=(~r6)|o52;
  u64 o236=(~r8)|o83, o237=(~r9)|o30, o238=(~r11)|o54, o239=(~r14)|o25;
  u64 o240=(~r16)|o90, o241=(~r18)|o35, o242=(~r19)|o106, o243=(~r21)|o36;
  u64 o244=(~r25)|o42, o245=(~r27)|o94, o246=(~r28)|o45, o247=r29|o105;
  u64 o248=o2|o47, o249=o3|o96, o250=o6|o95, o251=o7|o19;
  u64 o252=o7|o21, o253=o7|o132, o254=o9|o30, o255=o9|o35;
  u64 o256=o11|o87, o257=o12|o86, o258=o13|o14, o259=o13|o91;
  u64 o260=o14|o41, o261=o15|o99, o262=o17|o58, o263=o17|o86;
  u64 o264=o18|o24, o265=o18|o55, o266=o19|o41, o267=o20|o107;
  u64 o268=o20|o118, o269=o23|o46, o270=o24|o61, o271=o24|o109;
  u64 o272=o25|o51, o273=o26|o148, o274=o27|o155, o275=o28|o54;
  u64 o276=o28|o119, o277=o30|o144, o278=o33|o38, o279=o33|o39;
  u64 o280=o38|o71, o281=o39|o57, o282=o41|o129, o283=o43|o88;
  u64 o284=o43|o106, o285=o45|o72, o286=o45|o99, o287=o46|o77;
  u64 o288=o49|o89, o289=o51|o79, o290=o53|o112, o291=o62|o63;
  u64 o292=o62|o67, o293=o62|o128, o294=o63|o66, o295=o63|o191;
  u64 o296=o64|o126, o297=o65|o126, o298=o66|o67, o299=o66|o131;
  u64 o300=o67|o177, o301=o68|o80, o302=o68|o121, o303=o69|o85;
  u64 o304=o69|o121, o305=o71|o152, o306=o71|o281, o307=o73|o138;
  u64 o308=o76|o175, o309=o78|o207, o310=o82|o134, o311=o84|o206;
  u64 o312=o91|o127, o313=o97|o137, o314=o97|o193, o315=o109|o117;
  u64 o316=o112|o239, o317=o114|o178, o318=o114|o182, o319=o115|o133;
  u64 o320=o115|o138, o321=o116|o134, o322=o116|o245, o323=o117|o118;
  u64 o324=o120|o189, o325=o120|o222, o326=o123|o130, o327=o123|o139;
  u64 o328=o124|o141, o329=o124|o172, o330=o127|o136, o331=o129|o160;
  u64 o332=o130|o143, o333=o132|o159, o334=o133|o143, o335=o136|o235;
  u64 o336=o137|o212, o337=o139|o201, o338=o141|o242, o339=o144|o187;
  u64 o340=o147|o176, o341=o149|o224, o342=o154|o168, o343=o169|o174;
  u64 o344=o170|o210, o345=o171|o194, o346=o181|o244, o347=o183|o313;
  u64 o348=o184|o188, o349=o192|o243, o350=o195|o348, o351=o196|o246;
  u64 o352=o198|o345, o353=o200|o277, o354=o202|o226, o355=o203|o216;
  u64 o356=o205|o218, o357=o211|o285, o358=o213|o307, o359=o219|o232;
  u64 o360=o223|o254, o361=o227|o272, o362=o228|o284, o363=o229|o275;
  u64 o364=o230|o248, o365=o233|o327, o366=o234|o289, o367=o236|o332;
  u64 o368=o237|o287, o369=o238|o305, o370=o240|o328, o371=o241|o321;
  u64 o372=o247|o342, o373=o255|o314, o374=o269|o340, o375=o276|o330;
  u64 o376=o283|o316, o377=o288|o341, o378=o290|o336, o379=o308|o364;
  u64 o380=o310|o363, o381=o312|o359, o382=o317|o360, o383=o318|o362;
  u64 o384=o319|o346, o385=o320|o351, o386=o324|o366, o387=o325|o368;
  u64 o388=o326|o335, o389=o329|o349, o390=o334|o344, o391=o337|o361;
  u64 o392=o356|o375;
  /* Combine all 63 live K=32 check failure masks */
  u64 all_fail = (o339|o343);
  all_fail &= (o339|o372);
  all_fail &= (Q0_10|Q1_8|o5|o18|o65|o101|o220|o354|o391);
  all_fail &= (Q0_8|Q1_10|o1|o17|o64|o100|o208|o355|o391);
  all_fail &= (o66|o87|o164|o309|o355|o381);
  all_fail &= (o62|o86|o165|o311|o354|o381);
  all_fail &= (o204|o220|o259|o299|o365);
  all_fail &= (o208|o217|o231|o293|o365);
  all_fail &= (o99|o160|o204|o291|o392);
  all_fail &= (Q0_30|o159|o217|o298|o392);
  all_fail &= (o80|o101|o158|o294|o304|o386);
  all_fail &= (o85|o100|o157|o292|o302|o386);
  all_fail &= (o260|o265|o294|o302|o380);
  all_fail &= (o252|o262|o292|o304|o380);
  all_fail &= (P1_4|o17|o87|o103|o298|o388);
  all_fail &= (P0_4|o18|o86|o102|o291|o388);
  all_fail &= (P0_4|o41|o68|o299|o311|o390);
  all_fail &= (o7|o190|o293|o309|o390);
  all_fail &= (o11|o131|o151|o258|o300|o367);
  all_fail &= (Q1_30|o12|o21|o128|o145|o295|o367);
  all_fail &= (o41|o58|o165|o250|o295|o387);
  all_fail &= (o7|o55|o164|o249|o300|o387);
  all_fail &= (o38|o68|o131|o173|o221|o286|o379);
  all_fail &= (o0|o39|o128|o190|o209|o215|o379);
  all_fail &= (P1_4|o63|o259|o296|o333|o369);
  all_fail &= (P0_4|o67|o231|o297|o331|o369);
  all_fail &= (o21|o58|o101|o209|o278|o301|o382);
  all_fail &= (o14|o55|o100|o221|o279|o303|o382);
  all_fail &= (o18|o87|o151|o274|o278|o296|o357);
  all_fail &= (o145|o263|o273|o279|o297|o357);
  all_fail &= (o17|o151|o162|o256|o267|o376);
  all_fail &= (o113|o145|o163|o257|o264|o376);
  all_fail &= (o84|o101|o102|o104|o113|o265|o378);
  all_fail &= (o78|o100|o103|o105|o107|o262|o378);
  all_fail &= (o1|o21|o26|o164|o180|o282|o370);
  all_fail &= (o5|o14|o27|o165|o179|o253|o370);
  all_fail &= (o64|o266|o273|o333|o377);
  all_fail &= (o65|o251|o274|o331|o377);
  all_fail &= (o41|o153|o179|o268|o303|o371);
  all_fail &= (o7|o146|o180|o271|o301|o371);
  all_fail &= (o37|o69|o87|o107|o264|o323|o338);
  all_fail &= (o68|o113|o161|o263|o315|o338);
  all_fail &= (Q0_21|o104|o148|o225|o256|o315|o374);
  all_fail &= (Q1_21|o105|o155|o156|o257|o323|o374);
  all_fail &= (o32|o102|o158|o197|o261|o271|o389);
  all_fail &= (o40|o103|o157|o185|o214|o268|o389);
  all_fail &= (o12|o93|o105|o146|o225|o266|o347);
  all_fail &= (o11|o92|o104|o153|o156|o251|o347);
  all_fail &= (P1_23|Q1_24|o93|o153|o197|o282|o383);
  all_fail &= (P0_23|Q0_24|o92|o146|o185|o253|o383);
  all_fail &= (Q1_26|o142|o157|o261|o306|o358);
  all_fail &= (o61|o93|o156|o158|o214|o280|o358);
  all_fail &= (P0_20|P1_0|o13|o37|o44|o186|o250|o270|o384);
  all_fail &= (P0_0|P1_20|Q1_30|o57|o60|o161|o199|o249|o384);
  all_fail &= (o101|o173|o199|o306|o350|o373);
  all_fail &= (o0|o100|o154|o186|o280|o352|o373);
  all_fail &= (P1_21|P1_25|o61|o267|o286|o322|o352);
  all_fail &= (P0_21|o24|o110|o113|o215|o322|o350);
  all_fail &= (o20|o169|o260|o385);
  all_fail &= (o168|o252|o270|o385);
  all_fail &= (P0_24|P1_23|P1_27|o32|o44|o97|o111|o140|o147|o149|o152|o161|o258);
  all_fail &= (o343|o353);
  all_fail &= (o353|o372);
  return ~all_fail;
}
#undef R47M_X
#undef R47M_B
#undef R47M_HA
#undef R47M_FA


ALWAYS_INLINE bank6_t r46v4_build_add6_bank(u32 base6) {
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

ALWAYS_INLINE bank6_t r46v4_build_mc6_bank(bank6_t abk, bank6_t ebk, u32 ab_t, u32 axb_t, u32 f_t, u32 exf_t) {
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

/* Straight-line branchless exact K=32 M_lin^{-1} scalar preimage recovery (ZERO loops, ZERO arrays, ZERO RAM!) */
ALWAYS_INLINE u32 r46v4_recover_w1_k32(u32 rv) {
  u32 wb = 0u;
  wb ^= ((rv & 0x00000001u) != 0u) ? 0x4fe84a2au : 0u;
  wb ^= ((rv & 0x00000002u) != 0u) ? 0x9fd09454u : 0u;
  wb ^= ((rv & 0x00000004u) != 0u) ? 0x02e812c3u : 0u;
  wb ^= ((rv & 0x00000008u) != 0u) ? 0x4a386facu : 0u;
  wb ^= ((rv & 0x00000010u) != 0u) ? 0xdb989572u : 0u;
  wb ^= ((rv & 0x00000020u) != 0u) ? 0xc5905aa5u : 0u;
  wb ^= ((rv & 0x00000040u) != 0u) ? 0xde75e01eu : 0u;
  wb ^= ((rv & 0x00000080u) != 0u) ? 0xce4ab07du : 0u;
  wb ^= ((rv & 0x00000100u) != 0u) ? 0xc9c035aeu : 0u;
  wb ^= ((rv & 0x00000200u) != 0u) ? 0xc6d53e08u : 0u;
  wb ^= ((rv & 0x00000400u) != 0u) ? 0x9717636eu : 0u;
  wb ^= ((rv & 0x00000800u) != 0u) ? 0x5c8fb69du : 0u;
  wb ^= ((rv & 0x00001000u) != 0u) ? 0x9eeb482fu : 0u;
  wb ^= ((rv & 0x00002000u) != 0u) ? 0x009faa35u : 0u;
  wb ^= ((rv & 0x00004000u) != 0u) ? 0x013f546au : 0u;
  wb ^= ((rv & 0x00008000u) != 0u) ? 0x027ea8d4u : 0u;
  wb ^= ((rv & 0x00010000u) != 0u) ? 0x4b151b82u : 0u;
  wb ^= ((rv & 0x00020000u) != 0u) ? 0x962a3704u : 0u;
  wb ^= ((rv & 0x00040000u) != 0u) ? 0x111d5463u : 0u;
  wb ^= ((rv & 0x00080000u) != 0u) ? 0x4a26c7f9u : 0u;
  wb ^= ((rv & 0x00100000u) != 0u) ? 0x944d8ff2u : 0u;
  wb ^= ((rv & 0x00200000u) != 0u) ? 0x5a3a6fa5u : 0u;
  wb ^= ((rv & 0x00400000u) != 0u) ? 0x9380fa5fu : 0u;
  wb ^= ((rv & 0x00800000u) != 0u) ? 0x1a48ced5u : 0u;
  wb ^= ((rv & 0x01000000u) != 0u) ? 0x1365b8bfu : 0u;
  wb ^= ((rv & 0x02000000u) != 0u) ? 0x4ed71e41u : 0u;
  wb ^= ((rv & 0x04000000u) != 0u) ? 0x9dae3c82u : 0u;
  wb ^= ((rv & 0x08000000u) != 0u) ? 0x49fd0945u : 0u;
  wb ^= ((rv & 0x10000000u) != 0u) ? 0x93fa128au : 0u;
  wb ^= ((rv & 0x20000000u) != 0u) ? 0x55555555u : 0u;
  wb ^= ((rv & 0x40000000u) != 0u) ? 0x8d5e8fbfu : 0u;
  wb ^= ((rv & 0x80000000u) != 0u) ? 0x00000000u : 0u;
  u32 sb = s0(wb), w_ok = 0u, w, sw;
  const u32 VK = 0x27f42515u;
  w = wb; sw = sb; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x832486e6u; sw = sb ^ 0xfcdb7918u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x1cf412b2u; sw = sb ^ 0x630bed4eu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x1e1c0071u; sw = sb ^ 0xe1e3ff89u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x54246fddu; sw = sb ^ 0xabdb902du; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x8fbcfaafu; sw = sb ^ 0x7043054fu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x4a2ca00au; sw = sb ^ 0x35d35fcau; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x94594014u; sw = sb ^ 0x6ba6bf94u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x5a13f069u; sw = sb ^ 0x25ec0f69u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x93d3c5c7u; sw = sb ^ 0x6c2c3bc7u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x5506fbcfu; sw = sb ^ 0x2af907cfu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xc21198a1u; sw = sb ^ 0x3dee60a1u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x9e9e2e3cu; sw = sb ^ 0xe161de3cu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x00756613u; sw = sb ^ 0x7f8a8613u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x00eacc26u; sw = sb ^ 0xff150c26u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x01d5984cu; sw = sb ^ 0xfe2a184cu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x03ab3098u; sw = sb ^ 0xfc543098u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x48be2b1au; sw = sb ^ 0xb7402b1au; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xde941c1eu; sw = sb ^ 0x21681c1eu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xcf89487du; sw = sb ^ 0xb071487du; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x85af8f84u; sw = sb ^ 0xfa5f8f84u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x11e20076u; sw = sb ^ 0x6e020076u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x4bd86fd3u; sw = sb ^ 0xb4186fd3u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xd858958cu; sw = sb ^ 0x27d8958cu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xc2105b59u; sw = sb ^ 0xbd105b59u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xd175e3e6u; sw = sb ^ 0xaf75e3e6u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x9fa2fda7u; sw = sb ^ 0xe3a2fda7u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x020cc125u; sw = sb ^ 0x7a0cc125u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x4bf1c860u; sw = sb ^ 0xbbf1c860u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xd80bdaeau; sw = sb ^ 0x380bdaeau; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x8d5e8fbfu; sw = sb ^ 0xcd5e8fbfu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb; sw = sb; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  return w_ok;
}

LOCAL_NOINLINE u32 confirm_candidate_r46(blk16_t b0, state8_t cv1, u32 w0_pick, u32 c_a0, u32 c_e0, u32 C_R) {
    if (g_ncores == 0u) return 0u;

    u32 a0 = c_a0 + w0_pick, e0 = c_e0 + w0_pick;
    u32 R16 = C_R + S0(a0) + MAJ(a0, cv1.w[0], cv1.w[1]) + S1(e0) + CH(e0, cv1.w[4], cv1.w[5]) - w0_pick;
    u32 w1_pick = r46v4_recover_w1_k32(R16);
    if ((s0(w1_pick) - w1_pick) != R16) return 0u;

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

    ml.w[10] = R46_W10_WIT; mr.w[10] = R46_W10_WIT + R46_DW10;
    ml.w[11] = g_c_WL_11;   mr.w[11] = ml.w[11] + g_c_DW11;
    ml.w[12] = g_c_WL_12;   mr.w[12] = ml.w[12] + g_c_DW12;
    ml.w[13] = g_c_WL_13;   mr.w[13] = ml.w[13] + R46_DW13;
    ml.w[14] = R46_W14_WIT; mr.w[14] = R46_W14_WIT + R46_DW14;
    ml.w[15] = g_c_WL_15;   mr.w[15] = ml.w[15] + R46_DW15;

    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != g_c_W16) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_c_W17) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (w18 != g_c_W18) return 0u;
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    if (w19 != R46_W19_FIX) return 0u;
    u32 w20 = s1(w18)      + ml.w[13] + s0(ml.w[5]) + ml.w[4];
    if (w20 != g_c_W20) return 0u;

    /* 25b-CG Floating-W[21] exact 64-word k6 subspace check around retained g_c_W21_BASE */
    u32 w21 = s1(w19)      + ml.w[14] + s0(ml.w[6]) + ml.w[5];
    u32 dw21 = w21 ^ g_c_W21_BASE;
    if ((dw21 & (~R46_K6_SUP)) != 0u) return 0u;
    if (((dw21 >> 2u) & 1u) != ((dw21 >> 21u) & 1u)) return 0u;
    if (((dw21 >> 2u) & 1u) != ((dw21 >> 30u) & 1u)) return 0u;
    if (((dw21 >> 4u) & 1u) != ((dw21 >> 23u) & 1u)) return 0u;

    /* Dynamic 25b-CG (ca_v, ce_v) from retained S_21^L scalars + dynamic 2q-SG(W[22]') check */
    u32 w22 = s1(w20)      + ml.w[15] + s0(ml.w[7]) + ml.w[6];
    if (ds0_add(w22, B31_DK) != (0u - R46_DW21) || ds1_add(w22, B31_DK) != R46_IMG22) return 0u;
    u32 t1_21 = g_c_L21_7 + S1(g_c_L21_4) + CH(g_c_L21_4, g_c_L21_5, g_c_L21_6) + SHA256_K_21 + w21;
    u32 a21_v = t1_21 + S0(g_c_L21_0) + MAJ(g_c_L21_0, g_c_L21_1, g_c_L21_2);
    u32 e21_v = g_c_L21_3 + t1_21;
    u32 t1_22 = g_c_L21_6 + S1(e21_v) + CH(e21_v, g_c_L21_4, g_c_L21_5) + SHA256_K_22;
    u32 ca_v  = t1_22 + S0(a21_v) + MAJ(a21_v, g_c_L21_0, g_c_L21_1);
    u32 ce_v  = g_c_L21_2 + t1_22;
    if (((ca_v + w22) & CORE_XA) != RING_APM || ((ce_v + w22) & CORE_ME4_2Q) != CORE_VE4_2Q) return 0u;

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

LOCAL_NOINLINE u32 run_subwindow_r46(void) {
    u32 c_r_base = g_c_CR_BASE;
    u64 n_trig = 0ULL;

#define R46_B0_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)

    for (u32 st = 0u; st < R46_SUB_TOP; st++) {
    for (u32 so = 0u; so < R46_SUB_OUT; so++) {
    for (u32 si = 0u; si < R46_SUB_IN;  si++) {
        u256_t r0 = sha256_ctr_rng_u256(2u);
        u256_t r1 = sha256_ctr_rng_u256(3u);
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
        u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31;
        u32 w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45;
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
        u32 C_R    = c_r_base + cv1.w[6] + SHA256_K_1;
        u32 AB     = cv1.w[0] & cv1.w[1];
        u32 AxB    = cv1.w[0] ^ cv1.w[1];
        u32 Fv     = cv1.w[5];
        u32 ExF    = cv1.w[4] ^ Fv;
        u32 ca0_lo = c_a0 & 0x03ffffffu, ce0_lo = c_e0 & 0x03ffffffu;

        r46v4_mitmctx_t ctx;
        ctx.abk0 = r46v4_build_add6_bank((c_a0 >> 26u) & 63u);
        ctx.abk1 = r46v4_build_add6_bank(((c_a0 >> 26u) + 1u) & 63u);
        ctx.ebk0 = r46v4_build_add6_bank((c_e0 >> 26u) & 63u);
        ctx.ebk1 = r46v4_build_add6_bank(((c_e0 >> 26u) + 1u) & 63u);
        ctx.mc0  = r46v4_build_mc6_bank(ctx.abk0, ctx.ebk0, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc1  = r46v4_build_mc6_bank(ctx.abk0, ctx.ebk1, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc2  = r46v4_build_mc6_bank(ctx.abk1, ctx.ebk0, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc3  = r46v4_build_mc6_bank(ctx.abk1, ctx.ebk1, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);

        for (u32 m = 0u; m < 1024u; m++) {
            u32 wm = m << 16u;
            u32 a0_lo = ca0_lo + wm, e0_lo = ce0_lo + wm;
            u32 ca = a0_lo >> 26u, ce = e0_lo >> 26u;
            u32 a_fix = a0_lo & 0x03ffffffu, e_fix = e0_lo & 0x03ffffffu;
            u32 mj_lo = (AB ^ (AxB & a_fix)) & 0x03ffffffu;
            u32 ch_lo = (Fv ^ (ExF & e_fix)) & 0x03ffffffu;
            u32 s0_fix = S0(a_fix), s1_fix = S1(e_fix);
            u32 K_sc = C_R + mj_lo + ch_lo - wm + (s0_fix & (~R46_M0_VAR)) + (s1_fix & (~R46_M1_VAR));
            u64 alive = r46v4_mlin_k32_top6_bs64(ctx, ca, ce, K_sc, s0_fix, s1_fix);
            if (alive != 0ULL && n_trig < R46_SUB_CAP_TRIG) {
                u64 m_al = alive;
                for (u32 l = 0u; l < 64u; l++) {
                    if ((m_al & 1ULL) != 0ULL && n_trig < R46_SUB_CAP_TRIG) {
                        n_trig = n_trig + 1ULL;
                        if (confirm_candidate_r46(b0, cv1, wm | (l << 26u), c_a0, c_e0, C_R)) return 1u;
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
    for (u32 sh = 0u; sh < R46_P2_SUB_HI; sh++) {
        for (u32 sl = 0u; sl < R46_P2_SUB_LO; sl++) {
            if (run_subwindow_r46()) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r46(void) {
    const u64 lim_hi = R46_G_WIN_HI, lim_lo = R46_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r46()) return 1u;
        lo = lo + 1ULL;
        if (lo == 0ULL) hi = hi + 1ULL;
    }
    return 0u;
}

u32 r46_p10_v4_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    g_ncores    = 0u;
    g_r46_found = 0u;
    init_rng_seed_cv(seed0, seed1, seed2, seed3);
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r46();
}
```

---

## Appendix F: Deterministic Uncapped `B_det` Ceilings & Native Censuses (`H8`)

### Table F.0: Exact Deterministic Per-`S_23`-Outer & Per-`CV_1` Bounds `B_det` (ZERO Per-Outer / Per-`CV_1` Truncation!)
| Stage / Counter | Uncapped Inner-Loop Geometry in `r46_p10_v4.c` | Exact `B_det` | C99 Type / Limit | Per-Unit Trunc |
|---|---|---:|---|---:|
| `pair_hi` (`g_out_pair_hi+1`) | `1,024*32,767 = 33,553,408` steps -> `floor/31 = 1,082,368` + `1` partial | **`1,082,369`** | `bool_inc21` (`max 2,097,151 > 1,082,368`) | **`0.00e+00`** |
| `ex1_hi` (`g_out_ex1_hi+1`) | `1,024*144,396 = 147,861,504` steps -> `floor/31 = 4,769,725` + `1` partial | **`4,769,726`** | `bool_inc23` (`max 8,388,607 > 4,769,725`) | **`0.00e+00`** |
| `eq19` (`g_sub_n_eq19`) | `1,024 * 32,768 = 2^25` leaves/outer | **`33,554,432`** | `u64` (`P1_CAP_EQ19 = 412,350,000,000`) | **`0.00e+00`** |
| `eq18` (`g_sub_n_eq18`) | `2 * 2^25 = 2^26` (`|F_18_jt| = 2`) | **`67,108,864`** | `u32` (`P1_CAP_EQ18 = 268,435,456 = 4*2^26`) | **`0.00e+00`** |
| `eq17` (`g_win_n_eq17`) | `202 * 2^26` (`|F_17_live| = 202`) | **`13,555,990,528`** | `u64` (`P1_CAP_EQ17 = 281,488,532,701,184 = B_det + 2^48`) | **`0.00e+00`** |
| `eq16` (`g_win_n_eq16`) | `12,540 * B_det_eq17` (`r46_find_w11_for_d11`) | **`169,992,121,221,120`** | `u64` (`P1_CAP_EQ16 = 171,091,632,848,896 = B_det + 2^40`) | **`0.00e+00`** |
| `eq14` (`g_win_n_eq14`) | `4 * B_det_eq16` (`|F_15_jt| = 4`, fixed `W[14]`) | **`679,968,484,884,480`** | `u64` (`P1_CAP_EQ14 = 679,968,484,884,481 = B_det + 1`) | **`0.00e+00`** |
| `eq13` (`g_win_n_eq13`) | `32 * B_det_eq14` (`max |F_13(d12)| = 32`) | **`21,758,991,516,303,360`** | `u64` (`P1_CAP_EQ13 = 21,758,991,516,303,361 = B_det + 1`) | **`0.00e+00`** |
| `eq12/r=11` (`verify_phase1_core_r46`) | `O(1)` `w11`, `max |F_12| = 708` -> `<= 708*P1_CAP_EQ13` | **`708 * B_det_eq13`** | **UNCAPPED** (`D5` bills `708*P1_CAP_EQ13`) | **`0.00e+00`** |
| `k32` (`n_trig`, Phase 2) | `1,024 * 64 = 65,536` `W[0]` draws/`CV_1` | **`65,536`** | `u64` (`R46_SUB_CAP_TRIG = 1,772,000,000,000,000,000`); **0 per-`CV_1` cap** | **`0.00e+00`** |

### Table F.1: Phase-1 `524,288`-Outer (`17.592T`-Leaf) Uncapped Census (`d7618207a5f6789c5ad63debfe28730d6970e6e7201d7d3ac2a9761df81ec644`, `verify_bad = 0`, `0/524,288` legacy trips)
| Counter | `B_det` | Mean/Outer | SD | `mu_eff (+10 SE)` | `W_sub` (`2^44` Outers) | `C_rem = W_sub - B_det` | Ledger `W_sub + B_det` | Structural Bernstein Exp | `1.25x` Exp | Max Obs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `pair_hi` | `1,082,369` | `145.812465` | `39.7306` | `146.3612` | `2,605,000,000,000,000` | `2,604,999,998,917,631` | `2,605,000,001,082,369` | `162,853.2` (`<1e-40`) | `41,701,773` | `591` |
| `ex1_hi` | `4,769,726` | `67.061400` | `24.0853` | `67.3940` | `1,200,000,000,000,000` | `1,199,999,995,230,274` | `1,200,000,004,769,726` | `18,238.9` (`<1e-40`) | `4,523,398` | `363` |
| `eq19` | `33,554,432` | `0.007881` (`2^-7`) | `0.1460` | `0.0078125` | `412,350,000,000` | `412,316,445,568` | `412,350,000,000` | `5,307.7` (CP `<1e-40`) | `886.1` (`2x`) | `24` |

`eq19` histogram `k=0..16`: `[521892,1321,812,57,158,4,16,0,22,0,0,0,3,0,0,0,2]` (`4,132 / 4,096.0`).

### Table F.2: Phase-2 `131,072`-`CV_1` (`2^33`-Draw) Zero-RAM `K = 32` Census (`cf9b6d334f62b20c9e8aa0b6f03079d0bd70d88f2ed303f81caabf8a1db5cce2`, `replay_bad = 0`)
| Counter | `B_det` | Mean/`CV_1` | Var (`Fano`) | `R46_SUB_CAP_TRIG` | `C_rem = C - 65,536` | Bernstein Exp | Max Obs | Per-`CV_1` Trunc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `n_trig` | `65,536` | `97.8910` (`1.000273x`) | `97.3686` (`0.9947`) | `1,772,000,000,000,000,000` | `1,771,999,999,999,934,464` | `3.53e+08` (`<1e-40`) | `142` | **`0.00e+00`** |

In-sandbox real-loop check (`verify_r46_v4_h8_h10_census.py`, enters no bound): `5,104` DFS calls (`167,247,872` leaves, `trips_bdet = 0/256`, `eq8_kat_ok = 256/256`), `65,536` `K = 32` draws (`101` triggers).

---

## Appendix G: Transfer-Free Enumeration of All Static Caps (`H7/H8/H10`, `100%` Whole-Unit `B_det`, Zero `CP99`)

### G.1 Lemma G.1 (Parent-Conditioned Compound Cluster-Size Dependence Lemma With `100%` Whole-Unit `B_det` & First-Hit Qualification)
We avoid assuming intra-outer or intra-parent independence in any cap derivation and never use per-outer `CP99` transfers. Every unit satisfies `0 <= Y_i <= B_det` deterministically (Table F.0, zero per-outer/per-`CV_1` truncation). Conditioned on hitting unit `u*`, an aggregate cap `C` fires only if the sum over the `N - 1` mutually independent non-hitting siblings (`sha256_ctr_rng_u256`, `H1`/`H-PRG`) satisfies `X^{(-u*)} = sum_{i != u*} Y_i >= C_rem := C - B_det`. *First-hit selection qualification under `H1`/`H-PRG`:* conditioning on the *first* hitting unit `u*` restricts earlier units `i < u*` to be non-hitting, multiplying any non-negative expectation or tail on earlier units by at most `1 / (1 - m)` per unit (`m <= 2^-204` per `S_23` outer, `m <= 2^-197` per `CV_1` -> total factor `<= 1 + 2^-110`, absorbed trivially by upward 4-digit rounding and `5.000e-5` headroom; on inline pre-increment `< C` guards at `C = B_det + 1`, `u*` uses `<= B_det` increments, so sibling suppression requires `X^{(-u*)} >= 1` [and `>= 2` whenever `u*` precedes `B_det`], making `mu_rem / 1` strictly conservative).
1. *Bounded Independent-Sibling Bernstein (`P1_SUB_PAIR_HI_CAP`, `P1_SUB_EX1_HI_CAP`, `R46_SUB_CAP_TRIG`):* With `var_sum <= B_det * mu_rem`, `Pr[X^{(-u*)} >= C_rem] <= exp(-t^2 / (2*(var_sum + B_det*t/3))) < 1e-40` (exps `162,853.2`, `18,238.9`, `3.53e+08`; full `+B_det` billed).
2. *Compound-Poisson Chernoff Convexity (`P1_CAP_EQ19`, `P1_CAP_EQ18`):* On `[0, B_det]`, `Pr[X^{(-u*)} >= C_rem] <= exp(-((C_rem/B_det)*ln(C_rem/mu_rem) - (C_rem - mu_rem)/B_det))`, valid under arbitrary intra-outer dependence: `P1_CAP_EQ19` (`E/outer = 2^25/2^32 = 2^-7`, `mu_rem < 2^44*2^-7 = 2^37`) -> `exp(-5307.7) < 1e-40` (`2x`: `exp(-886.4)`); `P1_CAP_EQ18 = 268,435,456` (`E/outer = 2^-7*(2/2^32) = 2^-38`, `mu_rem < 64`, `C_rem = 3*2^26`) -> **`6.453e-19`** (`2x`: `5.162e-18`).
3. *Whole-Outer `B_det` + Exact One-Line Per-Outer `H4` First-Moment Upper Bounds & Unconditional Markov (`P1_CAP_EQ17..EQ13`, explicit `H4-phase1-core` first-moment scope, `2^86 - 1 < 2^86` non-hitting outers/win):*
   - `P1_CAP_EQ17 = 281,488,532,701,184 = B_det_eq17 + 2^48`: `E[N_eq17/outer] = 2^-38*(202/2^32) = 202*2^-70 <= 1.712e-19` -> `mu_rem < 202*2^16 = 13,238,272` -> `mu_rem / 2^48 <= 4.704e-08` (`2x`: `9.407e-08`).
   - `P1_CAP_EQ16 = 171,091,632,848,896 = B_det_eq16 + 2^40`: `E[N_eq16/outer] = 202*2^-70*(12,540/2^32) = 2,533,080*2^-102 <= 4.996e-25` -> `mu_rem < 2,533,080*2^-16 <= 38.652` -> `mu_rem / 2^40 <= 3.516e-11` (`2x`: `7.031e-11`).
   - `P1_CAP_EQ14 = 679,968,484,884,481 = B_det_eq14 + 1`: `E[N_eq14/outer] = 2,533,080*2^-102*(4/2^64) = 10,132,320*2^-166 <= 1.084e-43` -> `mu_rem < 10,132,320*2^-80 <= 8.382e-18` -> `mu_rem / 1 <= 8.382e-18` (`2x`: `1.677e-17`).
   - `P1_CAP_EQ13 = 21,758,991,516,303,361 = B_det_eq13 + 1`: `E[N_eq13/outer] <= 10,132,320*2^-166*(32/2^32) = 324,234,240*2^-198 <= 8.071e-52` -> `mu_rem < 324,234,240*2^-112 <= 6.245e-26` -> `mu_rem / 1 <= 6.245e-26` (`2x`: `1.249e-25`).
   - `eq12/r=11`: **UNCAPPED (`0.00e+00`)** (`O(1)` `w11`, `<= 708 * P1_CAP_EQ13` verify calls billed in `D5`).

### G.2 Complete Table of All Static Caps in `r46_p10_v4.c` (4-Digit Upward Rounded, ZERO `CP99`)
| C99 Cap Constant | Limit (`C`) | `B_det` -> `C_rem` | Transfer-Free Bound (`N - 1` Siblings) | `1x` Loss | `2x` Stress | Status |
|---|---:|---:|---|---:|---:|---|
| Per-outer / per-`CV_1` caps | Removed | Table F.0 | Wrap-proof widths `> B_det` -> zero truncation | **`0.00e+00`** | **`0.00e+00`** | Det. zero |
| `P1_SUB_PAIR_HI_CAP` (sub-win) | `2,605,000,000,000,000` | `1,082,369` -> `2,604,999,998,917,631` | G.1(1) Bernstein `exp=162,853.2` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_SUB_EX1_HI_CAP` (sub-win) | `1,200,000,000,000,000` | `4,769,726` -> `1,199,999,995,230,274` | G.1(1) Bernstein `exp=18,238.9` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_CAP_EQ19` (sub-win, `mu<2^37`) | `412,350,000,000` | `33,554,432` -> `412,316,445,568` | G.1(2) CP-Chernoff `exp=5307.7` (`2x`: `886.4`) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_CAP_EQ18` (sub-win, `mu<64`) | `268,435,456` (`2^28`) | `67,108,864` -> `201,326,592` | G.1(2) CP-Chernoff `exp=41.88` | `6.453e-19` | `5.162e-18` | `H10` |
| `P1_CAP_EQ17` (win, `mu<13,238,272`) | `281,488,532,701,184` | `13,555,990,528` -> `2^48` | G.1(3) `H4` first-moment + Markov `mu/2^48` | `4.704e-08` | `9.407e-08` | `H10` |
| `P1_CAP_EQ16` (win, `mu<38.652`) | `171,091,632,848,896` | `169,992,121,221,120` -> `2^40` | G.1(3) `H4` first-moment + Markov `mu/2^40` | `3.516e-11` | `7.031e-11` | `H10` |
| `P1_CAP_EQ14` (win, `mu<8.382e-18`) | `679,968,484,884,481` | `679,968,484,884,480` -> `1` | G.1(3) `H4` first-moment + Markov `mu/1` | `8.382e-18` | `1.677e-17` | `H10` |
| `P1_CAP_EQ13` (win, `mu<6.245e-26`) | `21,758,991,516,303,361` | `21,758,991,516,303,360` -> `1` | G.1(3) `H4` first-moment + Markov `mu/1` | `6.245e-26` | `1.249e-25` | `H10` |
| `eq12 / r = 11` (`verify_phase1_core_r46`) | UNCAPPED | `O(1)` `w11` | Zero cap (`<= 708*P1_CAP_EQ13` billed in `D5`) | **`0.00e+00`** | **`0.00e+00`** | Det. zero |
| `R46_SUB_CAP_TRIG` (sub-win) | `1,772,000,000,000,000,000` | `65,536` -> `1,771,999,999,999,934,464` | G.1(1) Bernstein `exp=3.53e+08` (`mu=1,762,966,014,946,967,552`) | `< 1e-40` | `< 1e-40` | `H7`/`H8` |
| `R46_CAP_G1` (win) | `3` | `2^122 - 1` draws | Pairwise-`H1` conditional Markov `/ 3` | `1.582e-18` | `3.163e-18` | `H7` |
| `R46_MAX_CORES` | `1` | `M_max = 1` | Exact `P(N >= 1) >= 1 - exp(-lam_LCB)` | **`0.00e+00`** | **`0.00e+00`** | `H11` |
| **Grand Cap-Loss Budget** | **All Caps** | **`100%` Whole-Unit `B_det`** | **ZERO `CP99`; sum of all dependence-controlled bounds** | **`<= 4.707e-08`** | **`<= 9.414e-08`** | **`<< 5.000e-5`** |
