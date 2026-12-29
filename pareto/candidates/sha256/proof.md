# SHA-256 R = 41 v14 (`B19_SAFE = 16x W[15]` + `R4106` `25b-CG` + Exact `17,920 x 524,288` `K_f = 1` Tree + RFC 9861 `TurboSHAKE128` + `M_max = 208` 7-Stage `ab = 9` Bloom Filter + `bool_r40_a40_lo9` + `2q-SG`) — `115.136698706578` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r41-prefix-v1`,`ordinary-collision`,`collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_41=62927`,`N_41=70987`,`target_config_sha256=55e4637a73bd3cd8eb7b408f189193e4ac5281f405a0570900dd5df0fe5550da`).
- **Exact Ledger Totals:** `absolute_gate_work_bound=2873670303250092386147469701628269514304` gates,**`time_log2=115.136698706578`**,`preprocessing_log2=114.135745472656`,`online_log2=114.137651311083`,`memory_log2_bytes=20`,`nonuniform_advice_log2_bytes=0`,`success_probability=0.39`.
- **Track Frontier & Architectural Upgrade:** Track `sha256-r41-prefix-v1` nominal reference `sha256-r41-nominal-v2` (status `nominal-reference-only`). Beats the scored R41 v15d (`115.663573594577`) by **`-0.526875` bits** (`-1.351628` b vs the scored v11 `116.488327`) with **ZERO generator-seeded block-of-outers structure and ZERO rekeying**: (i) exact **`17,920`-word `F15_full` (`C0 [8,192] U C1 [8,192] U C2 [1,024] U C3 [512]=2.1875x`)** 3-split `K_f=1` `BitSlice-Unified v6` tree (`69` acyclic DFS nodes,`587,202,560` pairs/outer,`12,125.29` g/`2^28`-equiv); (ii) per-outer keyed RFC 9861 `TurboSHAKE128` (`74,624 g / 9 outers=8,291.56 g/out`,256-bit counter,under declared PRF heuristic `H1` over the 256-bit uniform seed) + pure-Boolean `bool_eval_outer_r41` (`15594 g`) + whole-block `9*B_det` at EVERY early & downstream cap; (iii) Phase-2 breakthrough replacing the `8,192 g/dr` 256-core linear scan with **`M_max=208` live cores + 9-bit `bool_r40_a40_lo9` (`453 g`) + 7-stage cascaded `w=1,ab=9` (`512`-bit) Bloom filter (`g_bl0..g_bl6[512]`,deterministic occupancy `p_j <= 208/512=0.40625`,3 bit-disjoint slices `[0..8],[9..17],[18..26]` + 4 `S0/S1/s0/s1` stages) + linear-probing `g_ht_idx[512]` (`u16,ab=9`)**,cutting Phase-2 cost to **`44,957.65` g/draw**,shrinking `.text` by `~170 KiB`,and eliminating unused-slot dummy hits structurally (`0` unused slots inserted,`ci < g_ncores` guard).
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN=4975508512` (`P1_N_SUB=68719476736` x `P1_SUB_BLKS=1099511627776` TurboSHAKE128 blocks -> `SUB_P1_OUT=9895604649984` outers/sub-win,`WIN_P1_OUT=9*2^76=680020773533228910772224` PRF-stream outers/win,`B_WIN_P1=288590824359181789350319895391` g/win=`424,385.31` g/out=`12,125.29` g/`2^28`-equiv; plus Route-B exhibited `offline_preprocessing_path_const_gen=536408954` g -> `B_PRE=1435886103084205938267907589441406477146` g); `R41_G_MACRO=1861530765178862917648384` (`K_MACRO=262144` x `65,536` draws -> `R41_G_WIN=487989120907047840684017975296` windows,`B_MACRO_P2_TOT=772366606590968` g/macro=`44,957.65` g/draw,`B_ONLINE=1437784200165886447879562112181534195712` g,`target_compressions=1572864*1861530765178862917648384` @ `N_41=70987`); `top_level_dispatcher=10327967` g; `top_turboshake_init=5318513479` g; `0` rekeys. **256-Bit Counter Non-Wrap:** Total `turboshake128_block_1344()` calls=`376426846653687249495873460109312=2^108.21 << 2^256` (`147.79` bits below `2^256`).
- **Exhibited C99 Binary & Memory Envelope:** `r41_b31_routeB_twophase_v12e.c` (`263,145` B,SHA-256 `7c6fbecee614668c2288885cea9c9349308a1eef0593500277a528f2752c02bb`),compiled with `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (target `x86_64-linux-gnu`) under `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c`,`nm -u` EMPTY; unified peak **`899,548 B <= 1,048,576 B`** (`149,028 B` headroom; `.text=210,364 B`,`.bss=680,208 B`,`.note.gnu.property=32 B`,`.rodata=0 B`,`.data=0 B`,`.eh_frame=0 B`,peak stack `7,920 B`,regs `1,024 B`,Table 4.0).
- **Probability Space (256-Bit Uniform Seed & Declared PRF Heuristic `H1`) & Inclusion-Exclusion (`17,920`-Word `F15_full`,`M_max=208`):** For fixed target `sha256-r41-prefix-v1` (`55e4637a73bd3cd8eb7b408f189193e4ac5281f405a0570900dd5df0fe5550da`),`r41_b31_routeB_twophase_v12e_attack(coins0..coins7)` draws strictly from the 256-bit uniform algorithmic seed (`2^256` equiprobable seeds; deterministic `TurboSHAKE128` expansion produces at most `2^256` streams and does not equal an independent-uniform distribution over `> 256` output bits). Under the declared PRF heuristic (`H1-b0-uniform-cv1`),the keyed `TurboSHAKE128` counter stream and resulting 41-round Block-0 `CV_1` outputs behave,for the counted events (Phase-1 outer hit indicators,window arrivals,cap trips,and Phase-2 draw hits),as pseudorandom / indistinguishable from random draws. Each outer tests `587,202,560` disjoint pairs across 4 disjoint `F15_full` cosets `C0..C3` (`ovl_xcoset_f16=0 / 31,457,286` in census; pairwise cross-coset core overlap `<= 2^-180`),giving `p_outer >= 2^-104.091738` (keeping full paid `rho_chain_eff >= 0.50` floor,`+1.000000 b` reserve; further `+0.117 b` cushion). Under `H1`,Campbell Compound-Poisson composition (`H11`,heuristic consequence of `H1`),Monotone Truncation (`K=min(N,208)`),and Le Cam (`d_TV <= 4.925e-06`) yield 99.0% LCBs after `-8e-5` deduction (`2.085e-05 << 8e-5`): `p_os99=0.404802`,`p_eb99=0.403366`,cohorts `[0.395001,0.411569,0.432364]` (all `>= 0.390001 >= 0.39`).

## 2. Exact Direct Gate Components & Boolean Circuit Lowering
- `p1_ctrl_wb_frame_direct`=`4975508512`*`40719748124125418833066334355`=`3*4271167897871624376338612240 (dc) + 3*8403508380805723624325515264 (wb) + 2695719288093374831073951843 (frames)` g/win (all 69 DFS nodes strictly `K_f=1 -> 3 g/call`).
- `p1_bool_turboshake128`=`4975508512`*`5638430973812027068705144832`=`75557876471537669767168*74624` g/win (RFC 9861 `TurboSHAKE128`,1 call -> 9 disjoint 148-bit outers=`8,291.56 g/out`).
- `p1_bool_eval_outer`=`4975508512`*`10604243942477171634582061056`=`680020773533228910772224*15594` g/win.
- `p1_bool_v6_quad`=`4975508512`*`13623484135228929621981396992`=`92050568481276551499874304*148` g/win.
- `p1_bool_v6_pair14`=`4975508512`*`22812663512616460190947999744`=`196660892350141898197827584*116` g/win (includes `+2 g` `bool_chk_c15`).
- `p1_bool_v6_pair15`=`4975508512`*`47594006504133395211989549056`=`355179153015920859790966784*134` g/win.
- `p1_bool_v6_ex1`=`4975508512`*`17705306587856041233057054720`=`168621967503390868886257664*105` g/win.
- `p1_bool_v6_inc_hi`=`4975508512`*`3177355960995476617228713984`=`6136704565418372628480000*33 [inc18] + (13110726156676062408343552 + 23678610201061326514552832)*61 [inc32] + 11241464500225993787572224*65 [inc34]` g/win.
- `p1_bool_v6_leaf_lo11`=`4975508512`*`2092023513193020807683506176`=`951352211547531063066624*2199` g/win.
- `p2_ctrl_wb_frame_direct`=`1861530765178862917648384`*`5381756967966`=`3*76311493322 (dc) + 3*1717589408064 (wb) + 54263808 (frames)` g/macro. **Class-94 itemized recovery outputs (`g_r41_out_m0[128]`,`g_r41_out_m1[128]`,256 B):** inside `A4c_confirm_out_wc` (`786432` calls/macro,`wb=2112` b=`2048` b out + `64` b flags,`dc=1` `diff==0u`),`OUT_W(0..15)` runs 64 conditional `STORE_BE32` writes (256 fixed-offset byte stores,`0..127` each): `g_r41_out_m0[0..63]` `b0` (`512` b,`wb=1536` g),`g_r41_out_m1[0..63]` `b0` (`512` b,`wb=1536` g),`g_r41_out_m0[64..127]` `ml` (`512` b,`wb=1536` g),`g_r41_out_m1[64..127]` `mr` (`512` b,`wb=1536` g) -> fixed-address write-enable `3 g/bit x 2048 b=6144` g + `dc=3` g=`6147` g/call (`4834197504` g/macro,`<= 6336` g/call billed).
- `p2_bool_turboshake128`=`1861530765178862917648384`*`19562233856`=`262144*74624` g/macro.
- `p2_bool_a3_sweep`=`1861530765178862917648384`*`116464546335232` g/macro (gate-by-gate lowering: `17179869184*6648` [per-draw `bool_r40_a40_lo9=453 g (4x18 s1/s0/S1/S0 + 2x27 CH/MAJ + 8x39 adder + 15 const=453 counted)` + `u16/s1/s0/S0/S1/K41`] + Bloom cascade `S0/S1/s0/s1`=`116464546335232` g/macro).
- `top_level_dispatcher`=`10327967` gates (Table 2.2: startup `turboshake128_init_coins`,one-time 7-stage Bloom/HT initialization loops `s < 512` / `ci < 208` / `pr < 512`,and top-level dispatch).
- `offline_preprocessing_path_const_gen`=`536408954` gates (Table 2.3 gate-by-gate lowering of compiled,attack-called `preprocess_derive_attack_params()` inside Appendix A deriving all `g_pp_*` globals from public FIPS-180-4 SHA-256).

### Table 2.2: Exact Lowering of `top_level_dispatcher` (`10,327,967` Gates) & One-Time Startup/Bloom Init
|Lowered Operation|Circuit Basis|Gates|
|---|---|---:|
|`turboshake128_init_coins` + one-time `g_bl0..6`/`g_ht_idx` init (`for s<512`, `for ci<208`, `for pr<512`)|`3 + 3*(dc+wb) + 208*(64+64+61+54) + 3*(512+208*512)*32`|`10324851`|
|`g_ncores=0u; g_r41_found=0u; call phase1_collect_routeB_cores(); if(!ret_p1) return 0u; return phase2_online_r41();`|`96+96+99+162+198`|`651`|
|`phase1_collect_routeB_cores` & `phase2_online_r41` 128-bit loop init/exit/return|`384+639+320+384+639+99`|`2465`|
|**Total `top_level_dispatcher`**|`10324851 + 651 + 2465 = 10327967`|**`10327967`**|
- `top_turboshake_init_int32_add`: `1*107216` @ `154` g=`16511264` g.
- `top_turboshake_init_int32_and`: `1*108160` @ `32` g=`3461120` g.
- `top_turboshake_init_int32_equal`: `1*106496` @ `63` g=`6709248` g.
- `top_turboshake_init_int32_ucompare`: `1*107635` @ `125` g=`13454375` g.
- `top_turboshake_init_int64_or`: `1*4` @ `64` g=`256` g.
- `top_turboshake_init_mem_r32_ab8`: `1*208` @ `24480` g=`5091840` g.
- `top_turboshake_init_mem_r32_ab9`: `1*106496` @ `49056` g=`5224267776` g.
- `top_turboshake_init_mem_w1_ab9`: `1*5040` @ `2558` g=`12892320` g.
- `top_turboshake_init_mem_w32_ab9`: `1*720` @ `50174` g=`36125280` g.

### Table 2.3: Compiled Attack-Called Preprocessing Parameter Derivation (`offline_preprocessing_path_const_gen` = `536408954` gates)
The top-level attack entrypoint calls `preprocess_derive_attack_params()` (compiled inside the freestanding Appendix A C99 translation unit, Appendix A `preprocess_derive_attack_params()`, and executed live with bit-exact assertions in the compiled KAT) as its very first step before Phase 1 and Phase 2. Every differential-path mask, schedule difference, `k6` subspace support, `25b-CG` carry-guard mask/value, front-word difference/witness, and outer-step constant (`g_pp_*`) is derived at runtime from public FIPS-180-4 SHA-256 (`dk = 1u << 31u`, `IV0..IV5`, `K[0..40]`, `S0`, `S1`, `s0`, `s1`) and written into static `.bss` globals that `bool_eval_outer`, `eq*_leaf`, `extract_lsbeq_fiber`, `phase1_close_*`, `verify_phase1_core_*`, and `confirm_candidate_*` directly read and consume (with zero hardcoded `CORE_*`/`RING_DW*`/`CG25_*`/`K6_SUP` hex macros anywhere in Appendix A, and runtime `g_pp_*` operands inside `bool_eval_outer` billed at full 154-gate 32-bit `var add/sub`). The archival 288-core `DEN = 2^37` panel is external empirical evidence supporting `H3`/`H6` (never read by the attack binary; `nonuniform_advice_log2_bytes = 0`). The complete gate-by-gate lowering below is included in `B_PRE`, `preprocessing_log2`, and `absolute_gate_work_bound`.
[LEDGER-CITE:OFFLINE_GEN] Every `u32` `for`-loop bills `N + 1` terminating unsigned compares (`ucmp32 = 215 g (Table 8.1A 32-bit compare counted)`), `N + 1` control decisions (`dc = 3 g (Table 4.2A control mux counted)`), `N` increments (`add32 = 216 g (Table 8.1A 32-bit adder counted)`), and `96 g` per 32b write-back (`pp_xs32 = 96 g (3x32 XOR counted)`, `ds0_add = 560 g (2x216 adder + 4x32 XOR counted)`, `ds1_add = 560 g (2x216 adder + 4x32 XOR counted)`, `bitop = 32 g (32x 2-input AND/OR/XOR counted)`, `eq32 = 63 g (32-bit equal XOR+OR tree counted)`, `ctrl_4_96 = 300 g (3x 4 dc + 96 mux counted)`, `ctrl_8_128 = 408 g (3x 8 dc + 128 mux counted)`, `ctrl_8_160 = 504 g (3x 8 dc + 160 mux counted)`, `pp_naf_wt32 = 59,300 g (32x [5x216 adder + 4x32 XOR + 215 compare + 3x134 mux] + 216 adder + 2x215 compare + 96 mux + 105 ctrl = 59247 <= 59300 counted)`, `pp_signed_from_mask = 32,752 g (32x [2x216 adder + 2x32 AND + 215 compare + 3x100 mux] + 215 compare + 102 ctrl = 32669 <= 32752 counted)`). Every row below charges a single homogeneous loop/stage with enforced loop bound where `gates_per_iter >= sum` of all sub-steps named in that row (`offline_preprocessing_path_const_gen` = `4052 + 205521228 + 6199248 + 180499666 + 144180200 + 312 + 4248 = 536408954` gates; 0 `u64` ops, 0 varshifts, 0 local arrays, 0 ROM reads; executed live in compiled KAT):
|Stage (`preprocess_derive_attack_params`)|Exact 32-Bit Primitive Lowering From C Body (enforced loop bound)|`count * gates_per_iter + fixed`|Gates|
|---|---|---|---:|
|`P0_1` Closed-form `CORE_*`, `RING_APM`, `DW_m1`, `CG25_MASK_U4`|`6*s0/s1+4*S0/S1+3*sub32+14*bitop+wb` (straight-line, 0 literals)|`1 * 4,052`|`4052`|
|`P0_2` Exhaustive sign-class loops (`y1[8],x2[8],y2[512],x3[512],y3[128],m3[1024]`)|`2,192*(pp_signed_from_mask(32,752)+pp_naf_wt32(59,300)+3*ucmp32(215)+2*eq32(63)+2*add32(216)+ctrl_8_160(504))`|`2,192 * 93,759 + 1,500`|`205521228`|
|`P0_3a` `w_ref` anchor & `RING_CA`/`RING_CE` (`IV0/IV2/IV3`)|`4,096*(pp_xs32(96)+ds1_add(560)+2*eq32(63)+add32(216)+ucmp32(215)+ctrl_4_96(300))`|`4,096 * 1,513 + 2,000`|`6199248`|
|`P0_3b` `w_m1` (`IV1`) + live `k6` invariance scan (`79,058` g) + `CG25_*`|`65,536*(pp_xs32(96)+10*bitop(32)+ds0_add(560)+ds1_add(560)+6*eq32(63)+add32(216)+ucmp32(215)+ctrl_8_128(408))`|`65,536 * 2,753 + 79,058`|`180499666`|
|`P0_3c` `w_m2` minimal-carry fiber witness (`IV4`)|`65,536*(pp_xs32(96)+2*bitop(32)+ds0_add(560)+ds1_add(560)+3*eq32(63)+add32(216)+ucmp32(215)+ctrl_4_96(300))`|`65,536 * 2,200 + 1,000`|`144180200`|
|`P0_3d` Front-word `R4106 25b-CG` derivation|1 algebraic subtraction (`g_pp_dw_front = 0 - g_pp_dw_m3`)|`1 * 312`|`312`|
|`P0_4` Precomputed `bool_eval_outer` sums & call frames|`9*add32+4*S0/S1+ctrl+frames` (straight-line)|`1 * 4,248`|`4248`|
|**Total `offline_preprocessing_path_const_gen`**|`4052 + 205521228 + 6199248 + 180499666 + 144180200 + 312 + 4248 = 536408954`|**7 homogeneous rows**|**`536408954`**|

### Table 2.1: Per-Operation 2-Input Boolean Circuit Lowering (Verified in `kat_r41_v12_prod.c` & `verify_r41_v12_kat.py`)
|Primitive|Exact Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT`/const shift = 0 g)|Gates|
|---|---|---:|
|`bool_turboshake128_1344` / `unpack_0..8`|R0 (`4224`, 17 const lanes folded) + 11x `6400` / wire-tap 9x148b|**`74,624 / 0`**|
|`bool_eval_outer_r41`|`22*64 [S0/S1] + 75*154 [var add/sub32 incl. 10x g_pp_*] + 236 [4x FIPS K] + 75*32`|**`15594`**|
|`pre15_chk / dual / qctx / dual_q / p15ctx / chk1_p15 / carry / chk_c15`|17,920-word BitSlice-Unified v6 + `cond15_split` 2-gate check|**`22/28/6/25/5/20/54/2`**|
|`f13_lo11_8pfx` / `lfsr4` / `eq4_1` / `inc17,28,30`|8-prefix 11b filter / LFSR / non-wrapping `9*B_det` ripples|**`1943 / 1 / 3 / 31,53,57`**|
|`bool_r40_a40_lo9` (`A3_sweep_r15_40_lo9`)|`4*18 [s1/s0/S1/S0 lo9] + 2*27 [CH/MAJ lo9] + 8*39 [add9] + 15 [addk9 0x0a1]`|**`453`**|

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-73/78)
### Table 3.1: Phase-1 Per-`9 * 2^76`-Outer Window (`B_WIN_P1 = 288590824359181789350319895391` g/win = `424,385.31` g/out = `12,125.29` g/`2^28`-equiv)
|Row ID|Max Execs / Win|`dc`|`wb`|Bool g|Total Gates / Win|
|---|---:|---:|---:|---:|---:|
|`D0_p1_win_ctrl`|`1`|`16`|`2048`|`0`|`13052`|
|`D0_p1_sub_loop`|`68719476736`|`7`|`1024`|`0`|`257904196190208`|
|`D0a_p1_turboshake128`|`75557876471537669767168`|`2`|`1600`|`74624`|`6134921780106501096745205760`|
|`D1_blk_loop`|`75557863725914323419136`|`11`|`1024`|`0`|`541523209323627955944947712`|
|`D1_eval_outer`|`680020773533228910772224`|`0`|`800`|`15594`|`12236293798956921020435398656`|
|`D2_v6_quad`|`92050568481276551499874304`|`11`|`10`|`148`|`19422669949549352366473478144`|
|`D2_v6_pair14`|`196660892350141898197827584`|`5`|`6`|`116`|`29302472960171142831476310016`|
|`D2_v6_pair15`|`355179153015920859790966784`|`5`|`6`|`134`|`59314918553658783585091452928`|
|`D2_v6_ex1`|`168621967503390868886257664`|`2`|`4`|`105`|`20740502002917076873009692672`|
|`D2_v6_inc_hi17`|`6136704565418372628480000`|`0`|`18`|`33`|`533893297191398418677760000`|
|`D2_v6_inc_hi28a`|`13110726156676062408343552`|`0`|`32`|`61`|`2058384006598141798109937664`|
|`D2_v6_inc_hi28b`|`23678610201061326514552832`|`0`|`32`|`61`|`3717541801566628262784794624`|
|`D2_v6_inc_hi30`|`11241464500225993787572224`|`0`|`34`|`65`|`1877324571537740962524561408`|
|`D3a_eq14_lo11`|`951352211547531063066624`|`4`|`800`|`2199`|`9805587244420402667027693568`|
|`D3b_f13_full32`|`9131219740476225617920`|`44`|`1120`|`0`|`495405195799797144674631680`|
|`D5_close_eq12`|`12745623346348032`|`4194368`|`8389632`|`0`|`1480546422251767844208377856`|
|`D6_ext11_r11`|`9353545417490432`|`4194368`|`8388608`|`0`|`1017065160177106538083647488`|
|`D7a_r10_s3`|`12208977114824704`|`50000000`|`100000000`|`0`|`2496239200278725135215624192`|
|`D7b_r6`|`781374535348781056`|`200000000`|`400000000`|`0`|`55190328116314948094572625920`|

|Function|`K_f`|`W_a`|`W_r`|Calls / Win|g/Call|Total Frame g|
|---|---:|---:|---:|---:|---:|---:|
|`dfs_17920_69nodes (K_f=1 each)`|`1`|`128`|`0`|`643890613847339309488668672`|`3`|`1931671841542017928466006016`|
|`eq14_leaf_v10`|`5`|`64`|`0`|`951352211547531063066624`|`783`|`744908781641716822381166592`|
|`eq14_leaf_full32`|`1`|`0`|`0`|`9131219740476225617920`|`3`|`27393659221428676853760`|
|`phase1_eval_outer`|`9`|`0`|`0`|`680020773533228910772224`|`27`|`18360560885397180590850048`|
|`phase1_run_subwindow`|`1`|`0`|`0`|`68719476736`|`3`|`206158430208`|
|`bitwave_lsb_exists_full`|`2`|`416`|`32`|`52218818849987887104`|`1350`|`70495405447483647590400`|
|`extract_lsbeq_fiber`|`2`|`576`|`32`|`22099168763838464`|`1830`|`40441478837824389120`|
|`verify_phase1_core_r41`|`1`|`1280`|`64`|`781374535348781056`|`195`|`152368034393012305920`|
|`phase1_close_f13_survivor`|`1`|`0`|`32`|`12745623346348032`|`99`|`1261816711288455168`|
|`phase1_run_window`|`1`|`0`|`32`|`1`|`99`|`99`|
|`turboshake128_block_1344`|`3`|`0`|`0`|`75557876471537669767168`|`9`|`680020888243839027904512`|

|Ledger Category|Count / Win|Cap (g)|Gates / Win|
|---|---:|---:|---:|
|`p1_int32_add`|`98473459975502309714034704`|`154`|`15164912836227355695961344416`|
|`p1_int32_and`|`286725894494319184262987776`|`32`|`9175228623818213896415608832`|
|`p1_int32_equal`|`48603613196783850635657232`|`63`|`3062027631397382590046405616`|
|`p1_int32_or`|`115005392887573576088027136`|`32`|`3680172572402354434816868352`|
|`p1_int32_select`|`870084238502302043865088`|`96`|`83528086896220996211048448`|
|`p1_int32_subtract`|`77845727843659437572096000`|`154`|`11988242087923553386102784000`|
|`p1_int32_ucompare`|`47623476631767564987400208`|`125`|`5952934578970945623425026000`|
|`p1_int32_xor`|`68927381485459941248466944`|`32`|`2205676207534718119950942208`|
|`p1_int64_add`|`764763219161282424864770`|`314`|`240135650816642681407537780`|
|`p1_int64_and`|`31541566977615969046757376`|`64`|`2018660286567422018992472064`|
|`p1_int64_equal`|`319417209448874928766978`|`127`|`40565985600007115953406206`|
|`p1_int64_or`|`31395468474322895201370112`|`64`|`2009309982356665292887687168`|
|`p1_int64_select`|`13379332400003984392192`|`192`|`2568831820800765003300864`|
|`p1_int64_ucompare`|`613701846076636813852674`|`253`|`155266567057389113904726522`|
|`p1_mem_r1_ab10`|`391908165385872998400000`|`3069`|`1202766159569244232089600000`|
|`p1_mem_r1_ab7`|`305224427870617600000000`|`381`|`116290507018705305600000000`|
|`p1_mem_r32_ab13`|`52505386680001232896`|`786336`|`41286875740405449470509056`|
|`p1_mem_r32_ab4`|`1220897711482470400000`|`1440`|`1758092704534757376000000`|
|`p1_mem_r32_ab6`|`122089771148247040000000`|`6048`|`738398935904598097920000000`|
|`p1_mem_r32_ab8`|`78137453534878105600000`|`24480`|`1912804862533816025088000000`|
|`p1_mem_r64_ab6`|`92692090487981138247680`|`12096`|`1121203526542619848243937280`|
|`p1_mem_r8_ab4`|`244179542296494080000000`|`360`|`87904635226737868800000000`|
|`p1_mem_r8_ab6`|`214780403091089764909056`|`1512`|`324747969473727724542492672`|
|`p1_mem_w1_ab10`|`391908165385872998400000`|`5118`|`2005785990444898005811200000`|
|`p1_mem_w1_ab7`|`305224427870617600000000`|`638`|`194733184981454028800000000`|
|`p1_mem_w32_ab13`|`52505386680001232896`|`802814`|`42152059502118509786169344`|
|`p1_mem_w32_ab4`|`1220897711482470400000`|`1566`|`1911925816181548646400000`|
|`p1_mem_w32_ab6`|`122089771148247040000000`|`6270`|`765502865099508940800000000`|
|`p1_mem_w32_ab8`|`7813745353487810560000`|`25086`|`196015615937595215708160000`|
|`p1_mem_w64_ab6`|`1458545138413338624`|`12414`|`18106379348263185678336`|
|`p1_mem_w8_ab4`|`122089771148247040000000`|`414`|`50545165255374274560000000`|
|`p1_mem_w8_ab6`|`307471057133101253656576`|`1662`|`511016896955214283577229312`|
|`p1_mem_r1_ab10` per-bank split (2 fixed banks)|`195954082692936499200000`|`3069`|`1202766159569244232089600000`|
|`p1_mem_r1_ab7` per-bank split (2 fixed banks)|`152612213935308800000000`|`381`|`116290507018705305600000000`|
|`p1_mem_r8_ab4` per-bank split (5 fixed banks)|`48835908459298816000000`|`360`|`87904635226737868800000000`|
|`p1_mem_r64_ab6` per-bank split (2 fixed banks)|`46346045243990569123840`|`12096`|`1121203526542619848243937280`|
|`p1_mem_r8_ab6` per-bank split (3 fixed banks)|`71593467697029921636352`|`1512`|`324747969473727724542492672`|
|`p1_mem_r32_ab6` per-bank split (1 fixed banks)|`122089771148247040000000`|`6048`|`738398935904598097920000000`|
|`p1_mem_r32_ab13_core_union` (24 cold core fields, `ab=13`)|`78137453534878105600000`|`786336`|`61442292662801910045081600000`|

### Table 3.3B: Complete `.bss` Bank-to-Row Mapping (Class-73)
|Static `.bss` Bank|`(w, ab)`|Ledger Row(s)|
|---|---|---|
|`g_bl0[512]`, `g_bl1[512]`, `g_bl2[512]`, `g_bl3[512]`, `g_bl4[512]`, `g_bl5[512]`, `g_bl6[512]` (`w256_u1_t`, 32 B/slot, zero lane-select/mask-merge)|`w=1, ab=9`|`p2_mem_r1_ab9`, `top_turboshake_init_mem_w1_ab9`|
|`g_ht_idx[512]` (`w256_u32_t`, 32 B/slot, zero lane-select/mask-merge)|`w=32, ab=9`|`p2_mem_r32_ab9`, `top_turboshake_init_mem_{r,w}32_ab9`|
|`g_f7_reach[1024]`, `g_f7_valid[1024]`|`w=1, ab=10`|`p1_mem_r1_ab10`, `p1_mem_w1_ab10`|
|`g_s3_dp[128]`, `g_s3_valid[128]`|`w=1, ab=7`|`p1_mem_r1_ab7`, `p1_mem_w1_ab7`|
|`g_s3_dw_hi[16]`, `g_s3_k_lo[16]`, `g_s3_chd[16]`, `g_s3_s0L_b[16]`, `g_s3_s0R_b[16]`|`w=8, ab=4`|`p1_mem_r8_ab4`, `p1_mem_w8_ab4`|
|`g_s3_w9_w8_union[16]`|`w=32, ab=4`|`p1_mem_r32_ab4`, `p1_mem_w32_ab4`|
|`g_r12_r11_union[8192]`|`w=32, ab=13`|`p1_mem_r32_ab13`, `p1_mem_w32_ab13`|
|`g_c_CV1_0`, `g_c_A40`, `g_c_S5_0`, `g_c_S5_1`, `g_c_S5_2`, `g_c_S5_3`, `g_c_S5_4`, `g_c_S5_5`, `g_c_S5_6`, `g_c_S5_7`, `g_c_WL_5`, `g_c_WL_6`, `g_c_WL_7`, `g_c_WL_8`, `g_c_WL_9`, `g_c_WL_10`, `g_c_WL_11`, `g_c_WL_12`, `g_c_WL_13`, `g_c_WL_14`, `g_c_W15`, `g_c_WR_7`, `g_c_WR_8`, `g_c_WR_9` (`[256]`, `ci < g_ncores <= 208`)|`w=32, ab=8`; **mapping (v15e; rulings 5c9ad6a6, 0ea98422):** every field is `w256_u32_t[256]` (C L579, `_Static_assert(sizeof==32)` L583, `aligned(32)` L588-L611), so element `ci` is one aligned 256-bit word (the `u32 .v` is lane 0, the 7 pad words are dead and never read): NO packing, lane select 0 g, mask-merge 0 g. **Region `R_core` of the `ab=13` rows:** the 24 fields (L588-L611) are 24 x 256 = 6,144 aligned words addressed as `256*f + ci` (`f` = field ordinal 0..23, a constant at every call site; `ci < g_ncores <= R41_MAX_CORES = 208 < 256`, guards C L1635, L1638, L4000, L4225, L4255), maximum address 23*256 + 207 = 6,095 < 6,144 <= 2^13 = 8,192, so the index is in range; address formation `(f<<8)|ci` is constant wiring (0 g). The rows `p1_mem_r32_ab13_core_union` / `p2_mem_r32_ab13_core_union` price a read as a 2^13-leaf MUX tree (3*32*8,191 = 786,336 g) over `R_core` with the 2,048 unused leaves tied to 0: an upper bound on the exact per-field 256-leaf tree (3*32*255 = 24,480 g), so nothing is under-charged; lane gates counted: 0|`p1_mem_r32_ab13_core_union`, `p1_mem_w32_ab8`, `p2_mem_r32_ab8`, `top_turboshake_init_mem_r32_ab8`|
|`g_ext_reach[64]`, `g_ext_valid[64]`|`w=64, ab=6`|`p1_mem_r64_ab6`, `p1_mem_w64_ab6`|
|`g_ext_stk_su[64]`, `g_s3_stk_st/u[64]`|`w=8, ab=6`; **mapping (v15e; rulings 5c9ad6a6, 0ea98422):** `g_ext_stk_su` (C L617), `g_s3_stk_st`, `g_s3_stk_u` (C L627-L628) are `w256_u8_t[64]` (C L578, `_Static_assert(sizeof==32)` L582, `aligned(32)`): element `sp` is the 32 B aligned word `sp` of a 64-word region, its `u8 .v` is lane 0 (fixed wiring, 0 g select) and bytes 1..31 are dead padding that is never read, so a write needs no mask-merge (0 g); only `.v` is accessed (C L1142, L1165, L1181, L1197). Index: `g_ext_stk_su` `0 <= sp <= 32 < 64` (loop guard `sp<=32u` C L1143, `if(sp<=32u)` L1169), `g_s3_stk_*` `sp <= 31` (C L1252-L1254: `sp++` only when `sp != 31`), so the 6-bit address is in range. The `ab=6` rows `p1_mem_r8_ab6_ext_su` (3*8*63 = 1,512 g) and `p1_mem_w8_ab6` (1,662 g) therefore apply directly; lane gates counted: 0|`p1_mem_r8_ab6`, `p1_mem_w8_ab6`|
|`g_s3_stk_acc[64]`|`w=32, ab=6`|`p1_mem_r32_ab6`, `p1_mem_w32_ab6`|
|`g_r41_out_m0[128]` (128 B), `g_r41_out_m1[128]` (128 B)|fixed offsets `0..127`, zero lane-select/mask-merge (direct byte slot), `write-enable = 3 g/bit x 2048 b = 6144 g` + `dc=3 g` (`A4c_confirm_out_wc`)|`p2_ctrl_wb_frame_direct`|

|`p1_int64_ucompare` (full u64 node/var list)|`phase1_collect_routeB_cores, phase1_run_window, phase1_run_subwindow, eq14_leaf_v10, eq14_leaf_full32, bitwave_lsb_exists_full, extract_lsbeq_fiber, phase1_close_f13_survivor, scan_ch_s0_all, turboshake128_block_1344, bool_inc34, g_p1_ex1_hi, dfs_T_b0, dfs_T_b1, dfs_T_b2, dfs_T_b3, dfs_split_b5, dfs_A_b6, dfs_A_b7, dfs_A_b8, dfs_A_b9, dfs_A_b10, dfs_A_b11, dfs_A_b12, dfs_A_b13, dfs_A_b15, dfs_A_b16, dfs_A_b17, dfs_A_b18, dfs_A_b19, dfs_A_b20, dfs_A_b21, dfs_A_b22, dfs_A_b24, dfs_A_b27, dfs_A_b28, dfs_A_b30, dfs_S_b6, dfs_S_b7, dfs_split_b8, dfs_B_b9, dfs_B_b10, dfs_B_b11, dfs_B_b12, dfs_B_b13, dfs_B_split_b15, dfs_B0_b15, dfs_B0_b16, dfs_B0_b17, dfs_B0_b18, dfs_B0_b19, dfs_B0_b20, dfs_B0_b21, dfs_B0_b22, dfs_B0_b24, dfs_B0_b27, dfs_B0_b28, dfs_B0_b30, dfs_B1_b15, dfs_B1_b17, dfs_B1_b18, dfs_B1_b19, dfs_B1_b20, dfs_B1_b21, dfs_B1_b22, dfs_B1_b24, dfs_B1_b28, dfs_B1_b30, dfs_D_b9, dfs_D_b10, dfs_D_b11, dfs_D_b12, dfs_D_b13, dfs_D_split_b15, dfs_D0_b15, dfs_D0_b16, dfs_D0_b17, dfs_D0_b18, dfs_D0_b19, dfs_D0_b20, dfs_D0_b21, dfs_D0_b22, dfs_D0_b24, dfs_D0_b27, dfs_D0_b28, dfs_D0_b30, dfs_D1_b15, dfs_D1_b17, dfs_D1_b18, dfs_D1_b19, dfs_D1_b20, dfs_D1_b21, dfs_D1_b22, dfs_D1_b24, dfs_D1_b28, dfs_D1_b30`|—|—|
### Table 3.4: Phase-2 Per-Macro-Window (`M_max = 208` Live Cores + 7-Stage `ab = 9` Bloom + `g_ht_idx[512]`, `B_MACRO_P2_TOT = 772366606590968` g/macro = `44,957.65` g/dr)
|Row ID|Max Execs / Macro|`dc`|`wb`|Bool g|Total Gates / Macro|
|---|---:|---:|---:|---:|---:|
|`A1_macro_win_ctrl`|`1`|`1048586`|`16777536`|`0`|`126618616`|
|`A2_s15_hoist_preload`|`262144`|`1`|`3264`|`0`|`10461904896`|
|`A2a_p2_turboshake128`|`262144`|`2`|`1600`|`74624`|`21284782080`|
|`A3_sweep_r15_40_lo9`|`17179869184`|`3`|`64`|`6648`|`721210908344320`|
|`A3_bl0_a40_full_bl1`|`7015000000`|`2`|`64`|`304`|`27568950000000`|
|`A3_bl1_disjoint_bl2`|`2850000000`|`2`|`32`|`0`|`5546100000000`|
|`A3_bl2_s0_bl3`|`1158500000`|`2`|`32`|`64`|`2328585000000`|
|`A3_bl3_s1_bl4`|`471000000`|`2`|`32`|`64`|`946710000000`|
|`A3_bl4_s0m_bl5`|`191800000`|`2`|`32`|`61`|`384942600000`|
|`A3_bl5_s1m_bl6`|`78300000`|`2`|`32`|`54`|`156600000000`|
|`A3_bl6_ht_entry`|`32200000`|`1`|`32`|`0`|`12171600000`|
|`A3_ht_probe_step`|`120000000`|`10`|`96`|`0`|`9030360000000`|
|`A4a_confirm_w15_f5f16`|`262144`|`8`|`2112`|`0`|`161659748352`|
|`A4b_floatw16_sg_wc`|`524288`|`11`|`2048`|`0`|`24398266368`|
|`A4c_confirm_out_wc`|`786432`|`1`|`2112`|`0`|`52039778304`|

|Function|`K_f`|`W_a`|`W_r`|Calls / Macro|g/Call|Total Frame g|
|---|---:|---:|---:|---:|---:|---:|
|`run_window_r41`|`1`|`0`|`32`|`262144`|`99`|`25952256`|
|`confirm_candidate_r41`|`1`|`800`|`32`|`262144`|`99`|`25952256`|
|`turboshake128_block_1344`|`3`|`0`|`0`|`262144`|`9`|`2359296`|

|Ledger Category|Count / Macro|Cap (g)|Gates / Macro|
|---|---:|---:|---:|
|`p2_int32_add`|`3257177530946`|`154`|`501605339765684`|
|`p2_int32_and`|`1252787606016`|`32`|`40089203392512`|
|`p2_int32_equal`|`240000000`|`63`|`15120000000`|
|`p2_int32_not_equal`|`7077888`|`63`|`445906944`|
|`p2_int32_or`|`47972352`|`32`|`1535115264`|
|`p2_int32_subtract`|`132845056`|`154`|`20458138624`|
|`p2_int32_ucompare`|`29578766337`|`125`|`3697345792125`|
|`p2_int32_xor`|`1258129798976`|`32`|`40260153567232`|
|`p2_int64_add`|`7016048578`|`314`|`2203039253492`|
|`p2_int64_and`|`524288`|`64`|`33554432`|
|`p2_int64_equal`|`786434`|`127`|`99877118`|
|`p2_int64_ucompare`|`17179869187`|`253`|`4346506904311`|
|`p2_mem_r1_ab9`|`28944469184`|`1533`|`44371871259072`|
|`p2_mem_r32_ab8`|`126291456`|`24480`|`3091614842880`|
|`p2_mem_r32_ab9`|`120000000`|`49056`|`5886720000000`|
|`p2_mem_r1_ab9_bl0..bl6` (7 fixed `ab=9` Bloom banks)|`17179869184`, `7015000000`, `2850000000`, `1158500000`, `471000000`, `191800000`, `78300000`|`1533`|`44371871259072`|
|`p2_mem_r32_ab8_A40` (`ab=8`) + `p2_mem_r32_ab13_core_union` (`ab=13`)|`120262144`, `6291456`|`24480`, `786336`|`7891215630336`|
|`target_compressions` (`compress41_reg`, disjoint Class-78)|`1572864` (`1572864 * 1861530765178862917648384`)|`70987`|`111652896768`|

#### C95-p1a: `p1_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`)
|Source Region|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---:|---:|---:|---:|---:|
|`D0_p1_win_ctrl`|`1`|`16`|`2048`|`16`|`2048`|
|`D0_p1_sub_loop`|`68719476736`|`7`|`1024`|`481036337152`|`70368744177664`|
|`D0a_p1_turboshake128`|`75557876471537669767168`|`2`|`1600`|`151115752943075339534336`|`120892602354460271627468800`|
|`D1_blk_loop`|`75557863725914323419136`|`11`|`1024`|`831136500985057557610496`|`77371252455336267181195264`|
|`D1_eval_outer`|`680020773533228910772224`|`0`|`800`|`0`|`544016618826583128617779200`|
|`D2_v6_quad`|`92050568481276551499874304`|`11`|`10`|`1012556253294042066498617344`|`920505684812765514998743040`|
|`D2_v6_pair14`|`196660892350141898197827584`|`5`|`6`|`983304461750709490989137920`|`1179965354100851389186965504`|
|`D2_v6_pair15`|`355179153015920859790966784`|`5`|`6`|`1775895765079604298954833920`|`2131074918095525158745800704`|
|`D2_v6_ex1`|`168621967503390868886257664`|`2`|`4`|`337243935006781737772515328`|`674487870013563475545030656`|
|`D2_v6_inc_hi17`|`6136704565418372628480000`|`0`|`18`|`0`|`110460682177530707312640000`|
|`D2_v6_inc_hi28a`|`13110726156676062408343552`|`0`|`32`|`0`|`419543237013633997066993664`|
|`D2_v6_inc_hi28b`|`23678610201061326514552832`|`0`|`32`|`0`|`757715526433962448465690624`|
|`D2_v6_inc_hi30`|`11241464500225993787572224`|`0`|`34`|`0`|`382209793007683788777455616`|
|`D3a_eq14_lo11`|`951352211547531063066624`|`4`|`800`|`3805408846190124252266496`|`761081769238024850453299200`|
|`D3b_f13_full32`|`9131219740476225617920`|`44`|`1120`|`401773668580953927188480`|`10226966109333372692070400`|
|`D5_close_eq12`|`12745623346348032`|`4194368`|`8389632`|`53459834703975102283776`|`106931089486468532404224`|
|`D6_ext11_r11`|`9353545417490432`|`4194368`|`8388608`|`39232211585668508286976`|`78463225917523577798656`|
|`D7a_r10_s3`|`12208977114824704`|`50000000`|`100000000`|`610448855741235200000000`|`1220897711482470400000000`|
|`D7b_r6`|`781374535348781056`|`200000000`|`400000000`|`156274907069756211200000000`|`312549814139512422400000000`|
|**SUM**|—|`dc=4271167897871624376338612240`|`wb=8403508380805723624325515264`|`3*(dc+wb)=38024028836032044001992382512`|`+fr=2695719288093374831073951843=40719748124125418833066334355`|

#### C95-p1b: `p1` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` or `3*(K_f-1)*(W_a+W_r)+3*K_f`)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`dfs_17920_69nodes (K_f=1 each)`|`1`|`128`|`0`|`643890613847339309488668672`|`3`|`1931671841542017928466006016`|
|`eq14_leaf_v10`|`5`|`64`|`0`|`951352211547531063066624`|`783`|`744908781641716822381166592`|
|`eq14_leaf_full32`|`1`|`0`|`0`|`9131219740476225617920`|`3`|`27393659221428676853760`|
|`phase1_eval_outer`|`9`|`0`|`0`|`680020773533228910772224`|`27`|`18360560885397180590850048`|
|`phase1_run_subwindow`|`1`|`0`|`0`|`68719476736`|`3`|`206158430208`|
|`bitwave_lsb_exists_full`|`2`|`416`|`32`|`52218818849987887104`|`1350`|`70495405447483647590400`|
|`extract_lsbeq_fiber`|`2`|`576`|`32`|`22099168763838464`|`1830`|`40441478837824389120`|
|`verify_phase1_core_r41`|`1`|`1280`|`64`|`781374535348781056`|`195`|`152368034393012305920`|
|`phase1_close_f13_survivor`|`1`|`0`|`32`|`12745623346348032`|`99`|`1261816711288455168`|
|`phase1_run_window`|`1`|`0`|`32`|`1`|`99`|`99`|
|`turboshake128_block_1344`|`3`|`0`|`0`|`75557876471537669767168`|`9`|`680020888243839027904512`|
|**SUM_FRAMES**|—|—|—|—|—|**`2695719288093374831073951843`**|

#### C95-p1c: `p1_*` Category-Count Derivation (Sum of `mult * ops/iter` == Ledger)
|Category|Sum / Win|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p1_int32_add`|`98473459975502309714034704`|D0_p1_win_ctrl:1*16=16+D0_p1_sub_loop:68719476736*1=68719476736+D1_blk_loop:75557863725914323419136*1=75557863725914323419136+D3a_eq14_lo11:951352211547531063066624*2=1902704423095062126133248+D3b_f13_full32:9131219740476225617920*96=876597095085717659320320+D5_close_eq12:12745623346348032*75661428=964352063134830686109696+D6_ext11_r11:9353545417490432*75497536=706169631884618919575552+D7a_r10_s3:12208977114824704*15000000=183134656722370560000000+D7b_r6:781374535348781056*120000000=93764944241853726720000000|
|`p1_int32_and`|`286725894494319184262987776`|D3a_eq14_lo11:951352211547531063066624*16=15221635384760497009065984+D3b_f13_full32:9131219740476225617920*128=1168796126780956879093760+D5_close_eq12:12745623346348032*177787412=2266011389073996260573184+D6_ext11_r11:9353545417490432*171969664=1608526062654569314254848+D7a_r10_s3:12208977114824704*65000000=793583512463605760000000+D7b_r6:781374535348781056*340000000=265667342018585559040000000|
|`p1_int32_equal`|`48603613196783850635657232`|D0_p1_win_ctrl:1*16=16+D3b_f13_full32:9131219740476225617920*33=301330251435715445391360+D5_close_eq12:12745623346348032*58724352=748478471850359745675264+D6_ext11_r11:9353545417490432*58720256=549242581422665044590592+D7a_r10_s3:12208977114824704*10000000=122089771148247040000000+D7b_r6:781374535348781056*60000000=46882472120926863360000000|
|`p1_int32_or`|`115005392887573576088027136`|D3a_eq14_lo11:951352211547531063066624*4=3805408846190124252266496+D3b_f13_full32:9131219740476225617920*32=292199031695239219773440+D5_close_eq12:12745623346348032*53217344=678288222117034362667008+D6_ext11_r11:9353545417490432*50333056=470792525297089293320192+D7a_r10_s3:12208977114824704*30000000=366269313444741120000000+D7b_r6:781374535348781056*140000000=109392434948829347840000000|
|`p1_int32_select`|`870084238502302043865088`|D3b_f13_full32:9131219740476225617920*32=292199031695239219773440+D5_close_eq12:12745623346348032*26871008=342487746904704738656256+D6_ext11_r11:9353545417490432*25166656=235397459902358085435392|
|`p1_int32_subtract`|`77845727843659437572096000`|D3a_eq14_lo11:951352211547531063066624*30=28540566346425931891998720+D3b_f13_full32:9131219740476225617920*130=1187058566261909330329600+D5_close_eq12:12745623346348032*50429992=642761683391344482975744+D6_ext11_r11:9353545417490432*50331648=470779355505141466791936+D7a_r10_s3:12208977114824704*10000000=122089771148247040000000+D7b_r6:781374535348781056*60000000=46882472120926863360000000|
|`p1_int32_ucompare`|`47623476631767564987400208`|D0_p1_win_ctrl:1*16=16+D5_close_eq12:12745623346348032*25301154=322478979111946895228928+D6_ext11_r11:9353545417490432*25165952=235390875006384172171264+D7a_r10_s3:12208977114824704*15000000=183134656722370560000000+D7b_r6:781374535348781056*60000000=46882472120926863360000000|
|`p1_int32_xor`|`68927381485459941248466944`|D3a_eq14_lo11:951352211547531063066624*4=3805408846190124252266496+D3b_f13_full32:9131219740476225617920*160=1460995158476196098867200+D5_close_eq12:12745623346348032*45156638=575549499535386703036416+D6_ext11_r11:9353545417490432*41944576=392330496633379154296832+D7a_r10_s3:12208977114824704*15000000=183134656722370560000000+D7b_r6:781374535348781056*80000000=62509962827902484480000000|
|`p1_int64_add`|`764763219161282424864770`|D0_p1_win_ctrl:1*2=2+D0a_p1_turboshake128:75557876471537669767168*4=302231505886150679068672+D1_blk_loop:75557863725914323419136*6=453347182355485940514816+D3b_f13_full32:9131219740476225617920*1=9131219740476225617920+D5_close_eq12:12745623346348032*4096=52206073226641539072+D6_ext11_r11:9353545417490432*32=299313453359693824+D7a_r10_s3:12208977114824704*2=24417954229649408+D7b_r6:781374535348781056*1=781374535348781056|
|`p1_int64_and`|`31541566977615969046757376`|D0a_p1_turboshake128:75557876471537669767168*2=151115752943075339534336+D5_close_eq12:12745623346348032*1049376=13374951244697312428032+D6_ext11_r11:9353545417490432*544=5088328707114795008+D7a_r10_s3:12208977114824704*10000000=122089771148247040000000+D7b_r6:781374535348781056*40000000=31254981413951242240000000|
|`p1_int64_equal`|`319417209448874928766978`|D0_p1_win_ctrl:1*2=2+D0a_p1_turboshake128:75557876471537669767168*3=226673629414613009301504+D5_close_eq12:12745623346348032*4198434=53511658408501353381888+D6_ext11_r11:9353545417490432*4194337=39231921625760566083584|
|`p1_int64_or`|`31395468474322895201370112`|D5_close_eq12:12745623346348032*1442880=18390405013978648412160+D6_ext11_r11:9353545417490432*736=6884209427272957952+D7a_r10_s3:12208977114824704*10000000=122089771148247040000000+D7b_r6:781374535348781056*40000000=31254981413951242240000000|
|`p1_int64_select`|`13379332400003984392192`|D5_close_eq12:12745623346348032*1049344=13374543384750229291008+D6_ext11_r11:9353545417490432*512=4789015253755101184|
|`p1_int64_ucompare`|`613701846076636813852674`|D0_p1_win_ctrl:1*2=2+D0_p1_sub_loop:68719476736*2=137438953472+D1_blk_loop:75557863725914323419136*8=604462909807314587353088+D3b_f13_full32:9131219740476225617920*1=9131219740476225617920+D5_close_eq12:12745623346348032*8194=104437637699975774208+D6_ext11_r11:9353545417490432*66=617333997554368512+D7a_r10_s3:12208977114824704*90=1098807940334223360+D7b_r6:781374535348781056*2=1562749070697562112|
|`p1_mem_r1_ab10`|`391908165385872998400000`|D7a_r10_s3:12208977114824704*100000=1220897711482470400000+D7b_r6:781374535348781056*500000=390687267674390528000000|
|`p1_mem_r1_ab7`|`305224427870617600000000`|D7a_r10_s3:12208977114824704*25000000=305224427870617600000000|
|`p1_mem_r32_ab13`|`52505386680001232896`|D5_close_eq12:12745623346348032*4096=52206073226641539072+D6_ext11_r11:9353545417490432*32=299313453359693824|
|`p1_mem_r32_ab4`|`1220897711482470400000`|D7a_r10_s3:12208977114824704*100000=1220897711482470400000|
|`p1_mem_r32_ab6`|`122089771148247040000000`|D7a_r10_s3:12208977114824704*10000000=122089771148247040000000|
|`p1_mem_r32_ab8`|`78137453534878105600000`|D7b_r6:781374535348781056*100000=78137453534878105600000|
|`p1_mem_r64_ab6`|`92692090487981138247680`|D5_close_eq12:12745623346348032*4194370=53459860195221794979840+D6_ext11_r11:9353545417490432*4194370=39232230292759343267840|
|`p1_mem_r8_ab4`|`244179542296494080000000`|D7a_r10_s3:12208977114824704*20000000=244179542296494080000000|
|`p1_mem_r8_ab6`|`214780403091089764909056`|D5_close_eq12:12745623346348032*4194304=53459018984080936009728+D6_ext11_r11:9353545417490432*4194304=39231612958761788899328+D7a_r10_s3:12208977114824704*10000000=122089771148247040000000|
|`p1_mem_w1_ab10`|`391908165385872998400000`|D7a_r10_s3:12208977114824704*100000=1220897711482470400000+D7b_r6:781374535348781056*500000=390687267674390528000000|
|`p1_mem_w1_ab7`|`305224427870617600000000`|D7a_r10_s3:12208977114824704*25000000=305224427870617600000000|
|`p1_mem_w32_ab13`|`52505386680001232896`|D5_close_eq12:12745623346348032*4096=52206073226641539072+D6_ext11_r11:9353545417490432*32=299313453359693824|
|`p1_mem_w32_ab4`|`1220897711482470400000`|D7a_r10_s3:12208977114824704*100000=1220897711482470400000|
|`p1_mem_w32_ab6`|`122089771148247040000000`|D7a_r10_s3:12208977114824704*10000000=122089771148247040000000|
|`p1_mem_w32_ab8`|`7813745353487810560000`|D7b_r6:781374535348781056*10000=7813745353487810560000|
|`p1_mem_w64_ab6`|`1458545138413338624`|D5_close_eq12:12745623346348032*66=841211140858970112+D6_ext11_r11:9353545417490432*66=617333997554368512|
|`p1_mem_w8_ab4`|`122089771148247040000000`|D7a_r10_s3:12208977114824704*10000000=122089771148247040000000|
|`p1_mem_w8_ab6`|`307471057133101253656576`|D5_close_eq12:12745623346348032*8388609=106918050713785218367488+D6_ext11_r11:9353545417490432*8388609=78463235271068995289088+D7a_r10_s3:12208977114824704*10000000=122089771148247040000000|

#### C95-p2a: `p2_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`)
|Source Region|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---:|---:|---:|---:|---:|
|`A1_macro_win_ctrl`|`1`|`1048586`|`16777536`|`1048586`|`16777536`|
|`A2_s15_hoist_preload`|`262144`|`1`|`3264`|`262144`|`855638016`|
|`A2a_p2_turboshake128`|`262144`|`2`|`1600`|`524288`|`419430400`|
|`A3_sweep_r15_40_lo9`|`17179869184`|`3`|`64`|`51539607552`|`1099511627776`|
|`A3_bl0_a40_full_bl1`|`7015000000`|`2`|`64`|`14030000000`|`448960000000`|
|`A3_bl1_disjoint_bl2`|`2850000000`|`2`|`32`|`5700000000`|`91200000000`|
|`A3_bl2_s0_bl3`|`1158500000`|`2`|`32`|`2317000000`|`37072000000`|
|`A3_bl3_s1_bl4`|`471000000`|`2`|`32`|`942000000`|`15072000000`|
|`A3_bl4_s0m_bl5`|`191800000`|`2`|`32`|`383600000`|`6137600000`|
|`A3_bl5_s1m_bl6`|`78300000`|`2`|`32`|`156600000`|`2505600000`|
|`A3_bl6_ht_entry`|`32200000`|`1`|`32`|`32200000`|`1030400000`|
|`A3_ht_probe_step`|`120000000`|`10`|`96`|`1200000000`|`11520000000`|
|`A4a_confirm_w15_f5f16`|`262144`|`8`|`2112`|`2097152`|`553648128`|
|`A4b_floatw16_sg_wc`|`524288`|`11`|`2048`|`5767168`|`1073741824`|
|`A4c_confirm_out_wc`|`786432`|`1`|`2112`|`786432`|`1660944384`|
|**SUM**|—|`dc=76311493322`|`wb=1717589408064`|`3*(dc+wb)=5381702704158`|`+fr=54263808=5381756967966`|

#### C95-p2b: `p2` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` or `3*(K_f-1)*(W_a+W_r)+3*K_f`)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`run_window_r41`|`1`|`0`|`32`|`262144`|`99`|`25952256`|
|`confirm_candidate_r41`|`1`|`800`|`32`|`262144`|`99`|`25952256`|
|`turboshake128_block_1344`|`3`|`0`|`0`|`262144`|`9`|`2359296`|
|**SUM_FRAMES**|—|—|—|—|—|**`54263808`**|

#### C95-p2c: `p2_*` Category-Count Derivation (Sum of `mult * ops/iter` == Ledger)
|Category|Sum / Win|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p2_int32_add`|`3257177530946`|A1_macro_win_ctrl:1*262146=262146+A2_s15_hoist_preload:262144*148=38797312+A3_sweep_r15_40_lo9:17179869184*186=3195455668224+A3_bl0_a40_full_bl1:7015000000*8=56120000000+A3_bl1_disjoint_bl2:2850000000*1=2850000000+A3_bl2_s0_bl3:1158500000*1=1158500000+A3_bl3_s1_bl4:471000000*1=471000000+A3_bl4_s0m_bl5:191800000*1=191800000+A3_bl5_s1m_bl6:78300000*1=78300000+A3_bl6_ht_entry:32200000*1=32200000+A3_ht_probe_step:120000000*3=360000000+A4a_confirm_w15_f5f16:262144*71=18612224+A4b_floatw16_sg_wc:524288*190=99614720+A4c_confirm_out_wc:786432*385=302776320|
|`p2_int32_and`|`1252787606016`|A2_s15_hoist_preload:262144*65=17039360+A3_sweep_r15_40_lo9:17179869184*71=1219770712064+A3_bl0_a40_full_bl1:7015000000*4=28060000000+A3_bl1_disjoint_bl2:2850000000*1=2850000000+A3_bl2_s0_bl3:1158500000*1=1158500000+A3_bl3_s1_bl4:471000000*1=471000000+A3_bl4_s0m_bl5:191800000*1=191800000+A3_bl5_s1m_bl6:78300000*1=78300000+A3_ht_probe_step:120000000*1=120000000+A4a_confirm_w15_f5f16:262144*50=13107200+A4b_floatw16_sg_wc:524288*109=57147392|
|`p2_int32_equal`|`240000000`|A3_ht_probe_step:120000000*2=240000000|
|`p2_int32_not_equal`|`7077888`|A4a_confirm_w15_f5f16:262144*4=1048576+A4b_floatw16_sg_wc:524288*10=5242880+A4c_confirm_out_wc:786432*1=786432|
|`p2_int32_or`|`47972352`|A2_s15_hoist_preload:262144*32=8388608+A4a_confirm_w15_f5f16:262144*26=6815744+A4b_floatw16_sg_wc:524288*52=27262976+A4c_confirm_out_wc:786432*7=5505024|
|`p2_int32_subtract`|`132845056`|A3_ht_probe_step:120000000*1=120000000+A4a_confirm_w15_f5f16:262144*41=10747904+A4b_floatw16_sg_wc:524288*4=2097152|
|`p2_int32_ucompare`|`29578766337`|A1_macro_win_ctrl:1*262145=262145+A2_s15_hoist_preload:262144*2=524288+A3_sweep_r15_40_lo9:17179869184*1=17179869184+A3_bl0_a40_full_bl1:7015000000*1=7015000000+A3_bl1_disjoint_bl2:2850000000*1=2850000000+A3_bl2_s0_bl3:1158500000*1=1158500000+A3_bl3_s1_bl4:471000000*1=471000000+A3_bl4_s0m_bl5:191800000*1=191800000+A3_bl5_s1m_bl6:78300000*1=78300000+A3_bl6_ht_entry:32200000*1=32200000+A3_ht_probe_step:120000000*5=600000000+A4a_confirm_w15_f5f16:262144*3=786432+A4b_floatw16_sg_wc:524288*1=524288|
|`p2_int32_xor`|`1258129798976`|A2_s15_hoist_preload:262144*124=32505856+A3_sweep_r15_40_lo9:17179869184*72=1236950581248+A3_bl0_a40_full_bl1:7015000000*3=21045000000+A4a_confirm_w15_f5f16:262144*78=20447232+A4b_floatw16_sg_wc:524288*143=74973184+A4c_confirm_out_wc:786432*8=6291456|
|`p2_int64_add`|`7016048578`|A1_macro_win_ctrl:1*2=2+A2a_p2_turboshake128:262144*4=1048576+A3_bl0_a40_full_bl1:7015000000*1=7015000000|
|`p2_int64_and`|`524288`|A2a_p2_turboshake128:262144*2=524288|
|`p2_int64_equal`|`786434`|A1_macro_win_ctrl:1*2=2+A2a_p2_turboshake128:262144*3=786432|
|`p2_int64_ucompare`|`17179869187`|A1_macro_win_ctrl:1*3=3+A3_sweep_r15_40_lo9:17179869184*1=17179869184|
|`p2_mem_r1_ab9`|`28944469184`|A3_sweep_r15_40_lo9:17179869184*1=17179869184+A3_bl0_a40_full_bl1:7015000000*1=7015000000+A3_bl1_disjoint_bl2:2850000000*1=2850000000+A3_bl2_s0_bl3:1158500000*1=1158500000+A3_bl3_s1_bl4:471000000*1=471000000+A3_bl4_s0m_bl5:191800000*1=191800000+A3_bl5_s1m_bl6:78300000*1=78300000|
|`p2_mem_r32_ab8`|`126291456`|A3_ht_probe_step:120000000*1=120000000+A4a_confirm_w15_f5f16:262144*24=6291456|
|`p2_mem_r32_ab9`|`120000000`|A3_ht_probe_step:120000000*1=120000000|

#### C95-core-union: Exact Per-Field & Per-Path `g_c_*[256]` Read/Write Map (Class 95b)
|Path|Field(s)|R/W|Count/Path|Total|
|---|---|---:|---:|---:|
|`phase1_close_f13_survivor`|all 24: `A40,CV1_0,W15,S5_0..7,WL_5..14,WR_7..9`|W|`1` each|`24*CAP_R6`|
|`phase1_close_f13_survivor` (`L1317`)|`g_c_CV1_0`|R|`1`|`1*CAP_R6` (`p1_mem_r32_ab13_core_union`)|
|`phase2_online_r41` (`L3806`)|`g_c_A40`|R|`1`|`top_turboshake_init_mem_r32_ab8`|
|`run_window_r41` (`L3775`)|`g_c_A40`|R|`1`|`1*K_M` (`p2_mem_r32_ab8_A40`)|
|`confirm_candidate_r41`|24 cold reads: `CV1_0,W15 (x2: dw10_k and ml.w[15]),S5_0..7,WL_5..14,WR_7..9`|R|`1` each (`W15` twice)|`24*CAP_A40` (`p2_mem_r32_ab13_core_union`)|

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Whole-Block `9*B_det` + 7-Stage Bloom Cap Enumeration
- **Auditable Compiled ELF (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`,target `x86_64-linux-gnu`,`gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r41_b31_routeB_twophase_v12e.c -o r41_v12.o`):** `.text=210364` B,`.bss=680208` B (static sum `679096` B across `84` globals + `1112` B align),`.note.gnu.property=32` B,`.rodata=0` B,`.data=0` B,`.eh_frame=0` B,peak stack `7920` B,regs `1024` B -> **total `899548` B `<= 1,048,576` B (`149028` B spare)**; `nm -u` EMPTY.

### Table 4.0: Per-Bank `.bss` & `.su` Stack Breakdown
|Component|Geometry|Bytes|
|---|---|---:|
|Static `.bss` bank (`1` x `8192` x `32` B)|`1 * 262144` B|`262144`|
|Static `.bss` bank (`24` x `256` x `32` B)|`24 * 8192` B|`196608`|
|Static `.bss` bank (`8` x `512` x `32` B)|`8 * 16384` B|`131072`|
|Static `.bss` bank (`2` x `1024` x `32` B)|`2 * 32768` B|`65536`|
|Static `.bss` bank (`6` x `64` x `32` B)|`6 * 2048` B|`12288`|
|Static `.bss` bank (`2` x `128` x `32` B)|`2 * 4096` B|`8192`|
|Static `.bss` bank (`6` x `16` x `32` B)|`6 * 512` B|`3072`|
|Static `.bss` bank (`24` x `1` x `4` B)|`24 * 4` B|`96`|
|Static `.bss` bank (`11` x `1` x `8` B)|`11 * 8` B|`88`|
|`.bss` align + `.text` + `.note.gnu.property`|`1112 + 210364 + 32`|`211508`|
|Peak stack + 512 B margin + 1,024 B regs (top `.su`: `phase1_close_f13_survivor=848`, `eq14_leaf_v10=824`, `confirm_candidate_r41=624`, `run_window_r41=512`, `eq14_leaf_full32=320`, `dfs_D0_b24=256`)|Exact `.su` max path|`8944`|
|**Unified Peak RAM (`memory_log2_bytes = 20`)**|**`149028` B spare**|**`899548`**|

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^40 = 9,895,604,649,984` Outers) Whole-Block `9*B_det` & `31,457,286`-Outer Synced `B19_SAFE` `17,920 x 524,288` H8 Census
`phase1_run_subwindow()` checks `P1_SUB_STOP()` once per 9-outer `TurboSHAKE128` block; all 9 outers run 100% uncapped with non-wrapping `bool_inc18/32/34` (`> ceil(9*B_det/15)`) and `u64` `g_p1_ex1_hi`/`g_win_eq14`/`g_win_f13_lo11`. Under declared PRF heuristic `H1` and block-level first-hit `(1 - 9q)^-1` conditioning, `10x`-var Chebyshev sums to `1.865e-06`.
|Counter|Macro|Stride|`9*B_det`|Mean/Out|SD/Out|`P1_SUB_CAP`|`W_eff` / Sub-Win|Block First-Hit Cheb|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|`quad`|`P1_SUB_CAP_Q_HI`|`15`|`2850813`|`134.993732`|`145.423382`|`89300804427446`|`89300804617500` (`1339512069262514`)|`3.000e-07`|
|`pair14`|`P1_SUB_CAP_P14_HI`|`15`|`34435104768`|`288.021541`|`460.398774`|`190783879940631`|`190786175614282` (`2861792634214244`)|`3.000e-07`|
|`pair15`|`P1_SUB_CAP_P15_HI`|`15`|`57361268736`|`520.305839`|`782.684170`|`344565304286805`|`344569128371387` (`5168536925570819`)|`3.000e-07`|
|`ex1`|`P1_SUB_CAP_EX1_HI`|`15`|`174597343488`|`246.805731`|`448.310331`|`163573198627085`|`163584838449984` (`2453772576749774`)|`3.000e-07`|
|`eq14`|`P1_SUB_CAP_EQ14`|`1`|`84557168640`|`1.357933`|`12.762790`|`13759439566120`|`13843996734759` (`13843996734759`)|`3.000e-07`|
|`f13_lo11`|`P1_SUB_CAP_F13_LO11`|`1`|`84557168640`|`0.004540`|`0.134549`|`48319566956`|`132876735595` (`132876735595`)|`3.000e-07`|

### Table 4.2: Complete Per-Cap Quantitative `H10` & Phase-2 7-Stage Bloom Cap-Loss Derivation (Whole-Block `9*B_det` + Deterministic `p_j <= 208/512`)
Reserving full `9*B_det` at EVERY downstream cap (`F13: 9*9,395,240,960`, `EQ11: 9*4096*9,395,240,960`, `R10: 9*131072*9,395,240,960`, `S3=R10`, `R6=64*R10` pathwise non-binding) guarantees no cap fires inside the 9-outer block containing `t*` whenever preceding blocks stay below `C - 9*B_det`. On Phase 2, ONLY live cores `ci < g_ncores <= 208` are inserted into `g_bl0..g_bl6[512]` and `g_ht_idx[512]`, so every Bloom array has deterministic occupancy `<= 208/512 = 0.40625` with probability 1 (zero unused-slot dummy hits, monotonically worst at `K = 208`; under `H1`, Bernstein on `bl0..bl6` + Chebyshev on `htp` & `a40` sums to `6.056e-06`). Total budget **`2.085e-05 << 8.000e-05`** (`2x` stress `4.170e-05 < 8.000e-05`).
|Cap Constant|Exact Limit (`9*B_det + C_rem`)|Bound Basis (Under Declared PRF Heuristic `H1`)|Analytic Tail|`2x` Stress|
|---|---:|---|---:|---:|
|`P1_SUB_CAP_*` (6 counters)|Table 4.1|`31.46M`-outer census + `9*B_det` + `10x`-var Block First-Hit Cheb|`1.865e-06`|`3.730e-06`|
|`P1_CAP_F13`|`12,745,623,346,348,032` (`84,557,168,640 + 12,745,538,789,179,392`)|Bounded Block First-Hit Bernstein (`mu_sib=1.108e+16`, `expo=1404.3`)|`0.000e+00`|`0.000e+00`|
|`P1_CAP_EQ11`|`9,353,545,417,490,432` (`346,346,162,749,440 + 2^49`)|Bounded Block First-Hit Bernstein (`mu_sib<=6.413e+12`, `expo=38.9`)|`1.324e-17`|`2.648e-17`|
|`P1_CAP_R10` (`S3/R6` non-binding)|`12,208,977,114,824,704` (`11,083,077,207,982,080 + 2^46`)|Block First-Hit Markov (`mu_sib<=2.022e+08` / `2^46`); child caps `0.00e+00`|`1.861e-07`|`3.721e-07`|
|`P1_OUT_CAP_HOST` / `R6 bitwave`|`4,096` / exact max|Markov `3.859e-09` + structural zero (`0.00e+00`)|`3.859e-09`|`7.718e-09`|
|`R41_MAX_CORES=208` + `H11` overlap|`K<=208` live-only|Le Cam `4.925e-06` + 2nd-order inclusion-exclusion `7.816e-06`|`1.274e-05`|`2.548e-05`|
|`R41_CAP_BL0..6` / `HTP` / `A40` / `F5` / `G1`|`7,015,000,000..32,200,000` / `120,000,000` / `262,144` / `2` / `3`|Deterministic `p<=208/512` Bernstein (`bl0..6` `6.42e-09`) + Cheb `htp` `3.52e-06` + `a40` `2.53e-06` + `F5` `3.22e-11` (`0` dummy hits)|`6.056e-06`|`1.211e-05`|
|**TOTAL CAP-LOSS BUDGET**|**All P1 + P2 Caps**|**Exact total `<< EPS_CAP_TOTAL = 8.000e-05`**|**`2.085e-05`**|**`4.170e-05`**|

## 5. `25b-CG` Floating-`W[16]` 288-Core Panel, `17,920`-Word H4 Transfer Law & Sensitivity Tables
- **Pre-Committed 288-Core (`3 x 96`) `DEN=2^37` Unmodified 41R FIPS-180-4 Panel (`COH_SEEDS=0x202612264106C001 / C102 / C203`,SHA `777cbc719dccb7636ba2eebfccced4a3047991c4d01b4c3a45565084d1021cb6`):** `R_mean=27.872426` (`+4.800767` b),`F_26|41R=18389/148227=0.124060`,ANOVA `F=1.202762`,`TOST90=0.047645` b. **99.0% LCBs (`M_max=208`,`lam=156.5395`,`B_z=0.02`,`-8e-5`; success `1-E[(1-x)^min(N,208)]`, `N~Poisson(lam)`, `x`=per-core 99% LCB, `_etr` in `verify_r41_v6h_h6_panel.py`):** `p_os99=0.404802`,`p_eb99=0.403366`,cohorts `[0.395001,0.411569,0.432364]` (`>> 0.39`).
- **Phase-1 `B19_SAFE` `17,920 x 524,288` H4 Transfer Bound:** Base `108.221021 - log2(35.0)=103.091738 b/outer` (dynamic `dW10=B31 - ds1(W15,DW15)` across all 16 `B19_SAFE` `d_s1` classes) PLUS full paid floor `rho_chain_eff >= 0.50` (`+1.000000 b`)=**`104.091738 b/outer`** (v15d rebalance: `P1_G_WIN` x1.036000 -> `lam_LCB=156.5395` (floor of `151.1*P1_G_WIN/4802614394`; the Phase-1 mean lower bound is linear in windows), `R41_G_MACRO` lowered to the smallest count whose lowest printed LCB is `0.395001` (visible margin 0.005001 over 0.39); no further cushion: `p_eb99 = 0.395001` is the lowest printed LCB (visible margin 0.005001 over the `0.39` requirement; v15e)).

### Table 5.1A: Phase-1 H4 Sensitivity & Table 5.1B: Online Sensitivity
|Scenario|`Delta_P1`|`rho_chain_eff`|Fixed `lam`|Fixed `p_os99`|Fixed `p_eb99`|Re-Priced `time_log2`|
|---|---:|---:|---:|---:|---:|---:|
|Submitted floor rho=0.50 (+1.0000 b)|`+1.0000 b`|`0.5000`|`156.5395`|`0.404802`|`0.403366`|`115.136698`|

|Adverse Online Shift (`-Delta_onl`)|Fixed `p_os99`|Re-Priced `time_log2`|
|---:|---:|---:|
|`-0.00 b`|`0.404802`|`115.136698`|
|`-0.10 b`|`0.383788`|`115.187597`|
|`-0.25 b`|`0.353650`|`115.267189`|
|`-0.50 b`|`0.307225`|`115.408415`|
|`-1.00 b`|`0.228650`|`115.721978`|

## Exact exhibited C99 source
File: `r41_b31_routeB_twophase_v12e.c` (`263,145` B, SHA-256 `7c6fbecee614668c2288885cea9c9349308a1eef0593500277a528f2752c02bb`).
```c
/* r41_b31_routeB_twophase_v12.c: Freestanding SHA-256 R=41 v12 (17,920-word F15_full + TurboSHAKE128 + 9*B_det + bool_eval_outer + M=208 7-Stage ab=9 Bloom) */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#define P1_CS_INIT_V3 0x3000u
#ifndef P1_CAP_F13
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS 1099511627776ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB 68719476736ULL
#endif
#define P1_SUB_CAP_Q_HI 89300804427446ULL
#define P1_SUB_CAP_P14_HI 190783879940631ULL
#define P1_SUB_CAP_P15_HI 344565304286805ULL
#define P1_SUB_CAP_EX1_HI 163573198627085ULL
#define P1_SUB_CAP_EQ14 13759439566120ULL
#define P1_SUB_CAP_F13_LO11 48319566956ULL
#define P1_OUT_CAP_R11 32u
#define P1_CAP_F13 12745623346348032ULL
#endif
#ifndef P1_CAP_EQ11
#define P1_CAP_EQ11 9353545417490432ULL
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 12208977114824704ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 12208977114824704ULL
#endif
#ifndef P1_CAP_R6
#define P1_CAP_R6 781374535348781056ULL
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
#define P1_S3_ROOT_CAP 8u
#endif
#ifndef P1_W7_DFS_CAP
#define P1_W7_DFS_CAP 16777216u
#define P1_W7_DFS_ITERS 101655296u
#endif
#define R41_WIN_DRAWS 65536u
#define R41_MAX_CORES 208u
#define R41_CORE_BANK 256u
#define R41_K_MACRO 262144u
#define R41_CAP_BL0 7015000000ULL
#define R41_CAP_BL1 2850000000u
#define R41_CAP_BL2 1158500000u
#define R41_CAP_BL3 471000000u
#define R41_CAP_BL4 191800000u
#define R41_CAP_BL5 78300000u
#define R41_CAP_BL6 32200000u
#define R41_CAP_HTP 120000000u
#define R41_CAP_A40_MACRO 262144u
#define R41_CAP_F5_F16 2u
#define R41_CAP_G1 3u
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x0000000128903C20ULL
#define R41_G_MACRO_HI 0x0000000000018A31ULL
#define R41_G_MACRO_LO 0xC8F4F57B18000000ULL
#define P1_CS_INIT 0x3500u
#define IV0 0x6a09e667u
#define IV1 0xbb67ae85u
#define IV2 0x3c6ef372u
#define IV3 0xa54ff53au
#define IV4 0x510e527fu
#define IV5 0x9b05688cu
#define IV6 0x1f83d9abu
#define IV7 0x5be0cd19u
#define K41_0 0x428a2f98u
#define K41_1 0x71374491u
#define K41_2 0xb5c0fbcfu
#define K41_3 0xe9b5dba5u
#define K41_4 0x3956c25bu
#define K41_5 0x59f111f1u
#define K41_6 0x923f82a4u
#define K41_7 0xab1c5ed5u
#define K41_8 0xd807aa98u
#define K41_9 0x12835b01u
#define K41_10 0x243185beu
#define K41_11 0x550c7dc3u
#define K41_12 0x72be5d74u
#define K41_13 0x80deb1feu
#define K41_14 0x9bdc06a7u
#define K41_15 0xc19bf174u
#define K41_16 0xe49b69c1u
#define K41_17 0xefbe4786u
#define K41_18 0x0fc19dc6u
#define K41_19 0x240ca1ccu
#define K41_20 0x2de92c6fu
#define K41_21 0x4a7484aau
#define K41_22 0x5cb0a9dcu
#define K41_23 0x76f988dau
#define K41_24 0x983e5152u
#define K41_25 0xa831c66du
#define K41_26 0xb00327c8u
#define K41_27 0xbf597fc7u
#define K41_28 0xc6e00bf3u
#define K41_29 0xd5a79147u
#define K41_30 0x06ca6351u
#define K41_31 0x14292967u
#define K41_32 0x27b70a85u
#define K41_33 0x2e1b2138u
#define K41_34 0x4d2c6dfcu
#define K41_35 0x53380d13u
#define K41_36 0x650a7354u
#define K41_37 0x766a0abbu
#define K41_38 0x81c2c92eu
#define K41_39 0x92722c85u
#define K41_40 0xa2bfe8a1u
#define RING_W15_L 0x956a1434u
#define R41V5_W14_BASE 1130141312u
#define R41V5_W15_BASE 2506757172u
#define CG25_MASK_U3 0x00000000u
#define IMG_DS1_0 0x00205000u
#define IMG_DS1_1 0x001fd000u
#define IMG_DS1_2 0x00203000u
#define IMG_DS1_3 0x001fb000u
#define IMG_DS1_4 0xffe05000u
#define IMG_DS1_5 0xffdfd000u
#define IMG_DS1_6 0xffe03000u
#define IMG_DS1_7 0xffdfb000u
typedef struct{
u32 AL9,AR9,AL8,AR8,AL7,AR7;
u32 EL12,ER12,EL11,ER11;
u32 T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R;
u32 T1_9_Lb,T1_9_Rb,CE9_Lb,CE9_Rb;
u32 EL10_b,ER10_b;
u32 w15,w14,w13;
u32 t4;
}f13_surv_t;
typedef struct{
u32 cEL11,cER11,cAL7,cAR7;
u32 EL10_cL,EL10_cR,ne13L,ne13R;
u32 a98xL,a98xR;
u32 bA6L,bA6R;
u32 AL8,AR8,EL12,ER12;
u32 rhs14;
}r41v5_outer_t;
typedef struct{
u32 EL11,ER11,AL7,AR7;
u32 cA_L,cA_R,cE_L,cE_R;
u32 axL,axR,b0bs;
}r41v5_w15loc_t;
typedef struct{u64 alive;u32 ex_slices;}bs64_res_t;
typedef struct{u32 ok,cv1_0;}ver41_res_t;
typedef struct{u32 w[8];}state8_t;
typedef struct{u32 w[16];}blk16_t;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;
typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");
static f13_surv_t g_surv_f13;
static u32 g_p1_dw10;
static u64 g_win_n_eq11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r6=0ULL;
static w256_u32_t g_c_CV1_0[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_A40[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_0[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_1[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_2[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_3[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_4[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_5[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_6[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_S5_7[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_5[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_6[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_7[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_W15[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WR_7[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WR_8[R41_CORE_BANK]__attribute__((aligned(32)));
static w256_u32_t g_c_WR_9[R41_CORE_BANK]__attribute__((aligned(32)));
static u32 g_ncores=0u;
static w256_u32_t g_r12_r11_union[8192]__attribute__((aligned(32)));
static w256_u32_t g_s3_w9_w8_union[16]__attribute__((aligned(32)));
static w256_u64_t g_ext_reach[64]__attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]__attribute__((aligned(32)));
static w256_u8_t g_ext_stk_su[64]__attribute__((aligned(32)));
static w256_u1_t g_f7_reach[1024]__attribute__((aligned(32)));
static w256_u1_t g_f7_valid[1024]__attribute__((aligned(32)));
static w256_u8_t g_s3_dw_hi[16]__attribute__((aligned(32)));
static w256_u8_t g_s3_k_lo[16]__attribute__((aligned(32)));
static w256_u8_t g_s3_chd[16]__attribute__((aligned(32)));
static w256_u8_t g_s3_s0L_b[16]__attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16]__attribute__((aligned(32)));
static w256_u1_t g_s3_dp[128]__attribute__((aligned(32)));
static w256_u1_t g_s3_valid[128]__attribute__((aligned(32)));
static w256_u8_t g_s3_stk_st[64]__attribute__((aligned(32)));
static w256_u8_t g_s3_stk_u[64]__attribute__((aligned(32)));
static w256_u32_t g_s3_stk_acc[64]__attribute__((aligned(32)));
static w256_u1_t g_bl0[512];
static w256_u1_t g_bl1[512];
static w256_u1_t g_bl2[512];
static w256_u1_t g_bl3[512];
static w256_u1_t g_bl4[512];
static w256_u1_t g_bl5[512];
static w256_u1_t g_bl6[512];
static w256_u32_t g_ht_idx[512];
static u64 g_macro_n_bl0=0ULL;
static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit,g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;
static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;
static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;
static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;
static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;
#define B31_DK g_pp_dk
#define RING_DW16 g_pp_dw_m1
#define RING_DW15 g_pp_dw_m2
#define RING_DW14 g_pp_dw_m3
#define RING_DW13 g_pp_dw_m4
#define RING_DW12 g_pp_dw_m5
#define RING_DW11 g_pp_dw_m6
#define RING_DW10 g_pp_dw_m7
#define RING_DW5 g_pp_dw_front
#define RING_W17_REF g_pp_w_ref
#define RING_W16_L g_pp_w_m1
#define RING_CA g_pp_ring_ca
#define RING_CE g_pp_ring_ce
#define RING_APM g_pp_ring_apm
#define CORE_XA g_pp_core_xa
#define CORE_ME4 g_pp_core_me4
#define CORE_VE4 g_pp_core_ve4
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
#define CG25_MASK_U0 g_pp_cg25_mask_u0
#define CG25_VAL_U0 g_pp_cg25_val_u0
#define CG25_MASK_U2 g_pp_cg25_mask_u2
#define CG25_VAL_U2 g_pp_cg25_val_u2
#define CG25_MASK_U4 g_pp_cg25_mask_u4
static u32 g_macro_n_bl1=0u,g_macro_n_bl2=0u,g_macro_n_bl3=0u,g_macro_n_bl4=0u,g_macro_n_bl5=0u,g_macro_n_bl6=0u,g_macro_n_htp=0u;
static u32 g_macro_n_a40=0u;
static u32 g_win_n_f5f16=0u;
static u32 g_win_n_g1=0u;
u8 g_r41_out_m0[128];
u8 g_r41_out_m1[128];
u32 g_r41_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
ALWAYS_INLINE u32 rotr1(u32 x){return(x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rotl1(u32 x){return(x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){return((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){return((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){return((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){return((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return(e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return(a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;
x32=((idx>>4u)&1u)?(x32>>16u):x32;
x32=((idx>>3u)&1u)?(x32>>8u):x32;
x32=((idx>>2u)&1u)?(x32>>4u):x32;
x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE u32 ctz64_const(u64 x){
u32 n=0u;
if((x&0x00000000FFFFFFFFULL)==0ULL){n+=32u;x>>=32u;}
u32 y=(u32)x;
if((y&0x0000FFFFu)==0u){n+=16u;y>>=16u;}
if((y&0x000000FFu)==0u){n+=8u;y>>=8u;}
if((y&0x0000000Fu)==0u){n+=4u;y>>=4u;}
if((y&0x00000003u)==0u){n+=2u;y>>=2u;}
if((y&0x00000001u)==0u){n+=1u;}
return n;
}
#define SHA256_RND(a, b, c, d, e, f, g, h, w, k) do { \
u32 _t1=(h)+S1((e))+CH((e),(f),(g))+(k)+(w);\
u32 _t2=S0((a))+MAJ((a),(b),(c));\
(h)=(g);(g)=(f);(f)=(e);(e)=(d)+_t1;\
(d)=(c);(c)=(b);(b)=(a);(a)=_t1+_t2;\
}while(0)
#define STORE_BE32(arr, off, val) do { \
(arr)[(off)+0u]=(u8)((val)>>24u);\
(arr)[(off)+1u]=(u8)((val)>>16u);\
(arr)[(off)+2u]=(u8)((val)>>8u);\
(arr)[(off)+3u]=(u8)((val));\
}while(0)
static u64 g_rng_ctr_0,g_rng_ctr_1,g_rng_ctr_2,g_rng_ctr_3;
static u64 g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3;
static u64 g_ts_0,g_ts_1,g_ts_2,g_ts_3,g_ts_4,g_ts_5,g_ts_6;
static u64 g_ts_7,g_ts_8,g_ts_9,g_ts_10,g_ts_11,g_ts_12,g_ts_13;
static u64 g_ts_14,g_ts_15,g_ts_16,g_ts_17,g_ts_18,g_ts_19,g_ts_20;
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
ALWAYS_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3){
u64 _k0=_r0,_k1=_r1,_k2=_r2,_k3=_r3,_k4=_c0,_k5=_c1,_k6=_c2,_k7=_c3;
u64 _k8,_k9,_k10,_k11,_k12,_k13,_k14,_k15,_k16,_k17,_k18,_k19,_k20,_k21,_k22,_k23,_k24;
u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4;
u64 _b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12;
u64 _b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;
_tc0=(_k0^_k5)^0x8000000000000000ULL;_tc1=_k1^_k6;_tc2=_k2^_k7;_tc3=_k3^0x1FULL;_tc4=_k4;
_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);
_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;
_k8=_td3^0x1FULL;_k9=_td4;_k10=_td0;_k11=_td1;_k12=_td2;_k13=_td3;_k14=_td4;
_k15=_td0;_k16=_td1;_k17=_td2;_k18=_td3;_k19=_td4;
_k20=_td0^0x8000000000000000ULL;_k21=_td1;_k22=_td2;_k23=_td3;_k24=_td4;
TS_RHO_PI_CHI(0x000000008000808BULL);
TS_RND(0x800000000000008BULL);
TS_RND(0x8000000000008089ULL);
TS_RND(0x8000000000008003ULL);
TS_RND(0x8000000000008002ULL);
TS_RND(0x8000000000000080ULL);
TS_RND(0x000000000000800AULL);
TS_RND(0x800000008000000AULL);
TS_RND(0x8000000080008081ULL);
TS_RND(0x8000000000008080ULL);
TS_RND(0x0000000080000001ULL);
TS_RND(0x8000000080008008ULL);
g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;
g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;
g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;
}
LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;
g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);
g_rng_root_2=(u64)c4|((u64)c5<<32u);
g_rng_root_3=(u64)c6|((u64)c7<<32u);
}
LOCAL_NOINLINE void turboshake128_block_1344(void){
u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;
u64 n0=c0+1ULL;
u64 z0=(u64)(n0==0ULL);
u64 n1=c1+z0;
u64 z1=z0&(u64)(n1==0ULL);
u64 n2=c2+z1;
u64 z2=z1&(u64)(n2==0ULL);
u64 n3=c3+z2;
g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);
}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
LOCAL_NOINLINE state8_t compress41_reg(state8_t cv,blk16_t blk){
u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];
u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];
u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];
u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];
u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];
SHA256_RND(a,b,c,d,e,f,g,h,w0,K41_0);SHA256_RND(a,b,c,d,e,f,g,h,w1,K41_1);
SHA256_RND(a,b,c,d,e,f,g,h,w2,K41_2);SHA256_RND(a,b,c,d,e,f,g,h,w3,K41_3);
SHA256_RND(a,b,c,d,e,f,g,h,w4,K41_4);SHA256_RND(a,b,c,d,e,f,g,h,w5,K41_5);
SHA256_RND(a,b,c,d,e,f,g,h,w6,K41_6);SHA256_RND(a,b,c,d,e,f,g,h,w7,K41_7);
SHA256_RND(a,b,c,d,e,f,g,h,w8,K41_8);SHA256_RND(a,b,c,d,e,f,g,h,w9,K41_9);
SHA256_RND(a,b,c,d,e,f,g,h,w10,K41_10);SHA256_RND(a,b,c,d,e,f,g,h,w11,K41_11);
SHA256_RND(a,b,c,d,e,f,g,h,w12,K41_12);SHA256_RND(a,b,c,d,e,f,g,h,w13,K41_13);
SHA256_RND(a,b,c,d,e,f,g,h,w14,K41_14);SHA256_RND(a,b,c,d,e,f,g,h,w15,K41_15);
#define R41_CSTEP(rk, wt, wm2, wm7, wm15, wm16) do { \
(wt)=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
SHA256_RND(a,b,c,d,e,f,g,h,(wt),rk);\
}while(0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40;
R41_CSTEP(K41_16,w16,w14,w9,w1,w0);R41_CSTEP(K41_17,w17,w15,w10,w2,w1);
R41_CSTEP(K41_18,w18,w16,w11,w3,w2);R41_CSTEP(K41_19,w19,w17,w12,w4,w3);
R41_CSTEP(K41_20,w20,w18,w13,w5,w4);R41_CSTEP(K41_21,w21,w19,w14,w6,w5);
R41_CSTEP(K41_22,w22,w20,w15,w7,w6);R41_CSTEP(K41_23,w23,w21,w16,w8,w7);
R41_CSTEP(K41_24,w24,w22,w17,w9,w8);R41_CSTEP(K41_25,w25,w23,w18,w10,w9);
R41_CSTEP(K41_26,w26,w24,w19,w11,w10);R41_CSTEP(K41_27,w27,w25,w20,w12,w11);
R41_CSTEP(K41_28,w28,w26,w21,w13,w12);R41_CSTEP(K41_29,w29,w27,w22,w14,w13);
R41_CSTEP(K41_30,w30,w28,w23,w15,w14);R41_CSTEP(K41_31,w31,w29,w24,w16,w15);
R41_CSTEP(K41_32,w32,w30,w25,w17,w16);R41_CSTEP(K41_33,w33,w31,w26,w18,w17);
R41_CSTEP(K41_34,w34,w32,w27,w19,w18);R41_CSTEP(K41_35,w35,w33,w28,w20,w19);
R41_CSTEP(K41_36,w36,w34,w29,w21,w20);R41_CSTEP(K41_37,w37,w35,w30,w22,w21);
R41_CSTEP(K41_38,w38,w36,w31,w23,w22);R41_CSTEP(K41_39,w39,w37,w32,w24,w23);
R41_CSTEP(K41_40,w40,w38,w33,w25,w24);
#undef R41_CSTEP
state8_t out;
out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;
out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _x=_a^_b; (S)=_x^_c; (CO)=(_a&_b)|(_x&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}
ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}
ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}
ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}
ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}
ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}
ALWAYS_INLINE u32 bool_inc17(u32 x){return(x+1u)&0x1FFFFu;}
ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el14_from_er14(u32 er14){return er14^0x80000200u;}
ALWAYS_INLINE u32 bool_s1_el14_from_er14(u32 s1_er14){return s1_er14^0x42110048u;}
ALWAYS_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q){return(cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}
ALWAYS_INLINE u32 bool_pack_cx(u32 p,u32 q){return((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd){return((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
ALWAYS_INLINE u32 bool_adv_q(u32 q){return((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}
ALWAYS_INLINE u32 _v6_pre15_chk(u32 cs,u32 u,u32 c0,u32 c1,u32 c2,u32 c3,u32 nL,u32 nR,u32 e4,u32 e5,u32 axL,u32 axR,u32 ar8,u32 al8,u32 er12,u32 el12){
u32 x0=c0^((cs>>0u)&1u),x1=c1^((cs>>1u)&1u),x2=c2^((cs>>2u)&1u),x3=c3^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=nL&eL,aeR=nR&eR;
u32 x4=e4^((cs>>4u)&1u),x5=e5^((cs>>5u)&1u),ebL=x4^aeL,ebR=x5^aeR,xaL=axL&aL,xaR=axR&aR;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 _v6_pre15_dual(u32 cs,u32 c0,u32 c1,u32 c2,u32 c3,u32 nL,u32 nR,u32 e4,u32 e5,u32 axL,u32 axR,u32 ar8,u32 al8,u32 er12,u32 el12){
u32 x0=c0^((cs>>0u)&1u),x1=c1^((cs>>1u)&1u),x2=c2^((cs>>2u)&1u),x3=c3^((cs>>3u)&1u);
u32 aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR,x4=e4^((cs>>4u)&1u),x5=e5^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 _v6_qctx(u32 cs,u32 pd,u32 bL,u32 bR,u32 rh,u32 er12,u32 el12){
u32 k8L=bL^((cs>>8u)&1u),k8R=bR^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^rh,d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(er12^el12);
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 _v6_dual_q(u32 cs,u32 p,u32 qctx,u32 er12,u32 el12){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=(qctx>>0u)&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 _v6_p15ctx(u32 cs,u32 u,u32 bL,u32 bR,u32 rh){
u32 k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,k8L=bL^((cs>>8u)&1u),k8R=bR^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^rh;
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 _v6_chk1_p15(u32 cs,u32 p,u32 ctx,u32 er12,u32 el12){
u32 k6=(ctx>>0u)&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL),chR=((p>>10u)&1u)^((er12^1u)&eR),chL=((p>>11u)&1u)^((el12^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 _v6_post14_chk1(u32 cs,u32 p,u32 u,u32 bL,u32 bR,u32 er12,u32 el12,u32 rh){
return _v6_chk1_p15(cs,p,_v6_p15ctx(cs,u,bL,bR,rh),er12,el12);}
ALWAYS_INLINE u32 _v6_post14_dual(u32 cs,u32 p,u32 bL,u32 bR,u32 er12,u32 el12,u32 rh){
return _v6_dual_q(cs,p,_v6_qctx(cs,p,bL,bR,rh,er12,el12),er12,el12);}
ALWAYS_INLINE u32 _v6_slice1_carry(u32 cm,u32 cx,u32 u15,u32 u14,u32 bL,u32 bR){
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K(bL,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K(bR,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
#define LO11_S(b,pid,qid,iv,op) do { \
u32 _d0=(c0_##b^p##qid##_b0)iv,_d1=(c1_##b^p##qid##_b1)iv,_d2=(c2_##b^p##qid##_b2)iv,_d3=(c3_##b^p##qid##_b3)iv;\
u32 _mR=mb##b^(mx##b&_d0),_mL=lb##b^(lx##b&_d1),_cR=rb##b^(re##b&_d2),_cL=cb##b^(le##b&_d3);\
u32 _x0=_mR^_cL,_s0=_x0^(_mL^1u),_t=_s0^(_cR^1u),_u=_t^(rh##b^1u);\
u32 _ok=p##qid##_ok&((p##qid##_c0^_u)^1u);\
u32 _b0=(c0_##b^1u)op p##qid##_b0,_b1=(c1_##b^1u)op p##qid##_b1,_b2=(c2_##b^1u)op p##qid##_b2,_b3=(c3_##b^1u)op p##qid##_b3;\
u32 _g0=(_mR&_cL)|(_x0&(_mL^1u)),_g1=(_s0&(_cR^1u))|(_t&(rh##b^1u));\
u32 _x1=_g0^_g1,_sc=_x1^p##qid##_c0,_cc2=(_g0&_g1)|(_x1&p##qid##_c0);\
u32 _c0=p##qid##_c1^_sc,_h1=p##qid##_c1&_sc,_u2=p##qid##_c2|_h1,_c1=_u2^_cc2,_c2=_u2&_cc2;\
p##pid##_ok=_ok;p##pid##_b0=_b0;p##pid##_b1=_b1;p##pid##_b2=_b2;p##pid##_b3=_b3;p##pid##_c0=_c0;p##pid##_c1=_c1;p##pid##_c2=_c2;\
}while(0)
#define LO11_E(pid,iv) do { \
u32 _d0=(c0_10^p##pid##_b0)iv,_d1=(c1_10^p##pid##_b1)iv,_d2=(c2_10^p##pid##_b2)iv,_d3=(c3_10^p##pid##_b3)iv;\
u32 _mR=mb10^(mx10&_d0),_mL=lb10^(lx10&_d1),_cR=rb10^(re10&_d2),_cL=cb10^(le10&_d3);\
u32 _u=(((_mR^_cL)^(_mL^1u))^(_cR^1u))^(rh10^1u);\
p##pid##_ok=p##pid##_ok&((p##pid##_c0^_u)^1u);\
}while(0)
#define LO11_S0(b,pid,qid) LO11_S(b,pid,qid,^0u,&)
#define LO11_S1(b,pid,qid) LO11_S(b,pid,qid,^1u,|)
#define LO11_E0(pid) LO11_E(pid,^0u)
#define LO11_E1(pid) LO11_E(pid,^1u)
ALWAYS_INLINE u32 bool_chk_f13_lo11_8pfx(
u32 ca1,u32 ca2,u32 ce1,u32 ce2,
u32 mar_b,u32 mar_x,u32 mal_b,u32 mal_x,
u32 cer_b,u32 cer_e,u32 cel_b,u32 cel_e,u32 rhs13){
u32 c0_0=(ca1>>0u)&1u,c1_0=(ca2>>0u)&1u,c2_0=(ce1>>0u)&1u,c3_0=(ce2>>0u)&1u,mb0=(mar_b>>0u)&1u,mx0=(mar_x>>0u)&1u,lb0=(mal_b>>0u)&1u,lx0=(mal_x>>0u)&1u,rb0=(cer_b>>0u)&1u,re0=(cer_e>>0u)&1u,cb0=(cel_b>>0u)&1u,le0=(cel_e>>0u)&1u,rh0=(rhs13>>0u)&1u;
u32 c0_1=(ca1>>1u)&1u,c1_1=(ca2>>1u)&1u,c2_1=(ce1>>1u)&1u,c3_1=(ce2>>1u)&1u,mb1=(mar_b>>1u)&1u,mx1=(mar_x>>1u)&1u,lb1=(mal_b>>1u)&1u,lx1=(mal_x>>1u)&1u,rb1=(cer_b>>1u)&1u,re1=(cer_e>>1u)&1u,cb1=(cel_b>>1u)&1u,le1=(cel_e>>1u)&1u,rh1=(rhs13>>1u)&1u;
u32 c0_2=(ca1>>2u)&1u,c1_2=(ca2>>2u)&1u,c2_2=(ce1>>2u)&1u,c3_2=(ce2>>2u)&1u,mb2=(mar_b>>2u)&1u,mx2=(mar_x>>2u)&1u,lb2=(mal_b>>2u)&1u,lx2=(mal_x>>2u)&1u,rb2=(cer_b>>2u)&1u,re2=(cer_e>>2u)&1u,cb2=(cel_b>>2u)&1u,le2=(cel_e>>2u)&1u,rh2=(rhs13>>2u)&1u;
u32 c0_3=(ca1>>3u)&1u,c1_3=(ca2>>3u)&1u,c2_3=(ce1>>3u)&1u,c3_3=(ce2>>3u)&1u,mb3=(mar_b>>3u)&1u,mx3=(mar_x>>3u)&1u,lb3=(mal_b>>3u)&1u,lx3=(mal_x>>3u)&1u,rb3=(cer_b>>3u)&1u,re3=(cer_e>>3u)&1u,cb3=(cel_b>>3u)&1u,le3=(cel_e>>3u)&1u,rh3=(rhs13>>3u)&1u;
u32 c0_4=(ca1>>4u)&1u,c1_4=(ca2>>4u)&1u,c2_4=(ce1>>4u)&1u,c3_4=(ce2>>4u)&1u,mb4=(mar_b>>4u)&1u,mx4=(mar_x>>4u)&1u,lb4=(mal_b>>4u)&1u,lx4=(mal_x>>4u)&1u,rb4=(cer_b>>4u)&1u,re4=(cer_e>>4u)&1u,cb4=(cel_b>>4u)&1u,le4=(cel_e>>4u)&1u,rh4=(rhs13>>4u)&1u;
u32 c0_5=(ca1>>5u)&1u,c1_5=(ca2>>5u)&1u,c2_5=(ce1>>5u)&1u,c3_5=(ce2>>5u)&1u,mb5=(mar_b>>5u)&1u,mx5=(mar_x>>5u)&1u,lb5=(mal_b>>5u)&1u,lx5=(mal_x>>5u)&1u,rb5=(cer_b>>5u)&1u,re5=(cer_e>>5u)&1u,cb5=(cel_b>>5u)&1u,le5=(cel_e>>5u)&1u,rh5=(rhs13>>5u)&1u;
u32 c0_6=(ca1>>6u)&1u,c1_6=(ca2>>6u)&1u,c2_6=(ce1>>6u)&1u,c3_6=(ce2>>6u)&1u,mb6=(mar_b>>6u)&1u,mx6=(mar_x>>6u)&1u,lb6=(mal_b>>6u)&1u,lx6=(mal_x>>6u)&1u,rb6=(cer_b>>6u)&1u,re6=(cer_e>>6u)&1u,cb6=(cel_b>>6u)&1u,le6=(cel_e>>6u)&1u,rh6=(rhs13>>6u)&1u;
u32 c0_7=(ca1>>7u)&1u,c1_7=(ca2>>7u)&1u,c2_7=(ce1>>7u)&1u,c3_7=(ce2>>7u)&1u,mb7=(mar_b>>7u)&1u,mx7=(mar_x>>7u)&1u,lb7=(mal_b>>7u)&1u,lx7=(mal_x>>7u)&1u,rb7=(cer_b>>7u)&1u,re7=(cer_e>>7u)&1u,cb7=(cel_b>>7u)&1u,le7=(cel_e>>7u)&1u,rh7=(rhs13>>7u)&1u;
u32 c0_8=(ca1>>8u)&1u,c1_8=(ca2>>8u)&1u,c2_8=(ce1>>8u)&1u,c3_8=(ce2>>8u)&1u,mb8=(mar_b>>8u)&1u,mx8=(mar_x>>8u)&1u,lb8=(mal_b>>8u)&1u,lx8=(mal_x>>8u)&1u,rb8=(cer_b>>8u)&1u,re8=(cer_e>>8u)&1u,cb8=(cel_b>>8u)&1u,le8=(cel_e>>8u)&1u,rh8=(rhs13>>8u)&1u;
u32 c0_9=(ca1>>9u)&1u,c1_9=(ca2>>9u)&1u,c2_9=(ce1>>9u)&1u,c3_9=(ce2>>9u)&1u,mb9=(mar_b>>9u)&1u,mx9=(mar_x>>9u)&1u,lb9=(mal_b>>9u)&1u,lx9=(mal_x>>9u)&1u,rb9=(cer_b>>9u)&1u,re9=(cer_e>>9u)&1u,cb9=(cel_b>>9u)&1u,le9=(cel_e>>9u)&1u,rh9=(rhs13>>9u)&1u;
u32 c0_10=(ca1>>10u)&1u,c1_10=(ca2>>10u)&1u,c2_10=(ce1>>10u)&1u,c3_10=(ce2>>10u)&1u,mb10=(mar_b>>10u)&1u,mx10=(mar_x>>10u)&1u,lb10=(mal_b>>10u)&1u,lx10=(mal_x>>10u)&1u,rb10=(cer_b>>10u)&1u,re10=(cer_e>>10u)&1u,cb10=(cel_b>>10u)&1u,le10=(cel_e>>10u)&1u,rh10=(rhs13>>10u)&1u;
u32 p0_mR=mb0^(mx0&(c0_0^1u)),p0_mL=lb0^(lx0&(c1_0^1u)),p0_cR=rb0^(re0&(c2_0^1u)),p0_cL=cb0^(le0&(c3_0^1u));
u32 p0_x0=p0_mR^p0_cL,p0_s0=p0_x0^(p0_mL^1u),p0_t=p0_s0^(p0_cR^1u),p0_ok=p0_t^(rh0^1u);
u32 p0_g0=(p0_mR&p0_cL)|(p0_x0&(p0_mL^1u)),p0_g1=(p0_s0&(p0_cR^1u))|(p0_t&(rh0^1u));
u32 p0_sc=(p0_g0^p0_g1)^1u,p0_cc2=p0_g0|p0_g1;
u32 p0_c0=p0_sc^1u,p0_c1=p0_sc^p0_cc2,p0_c2=p0_sc&p0_cc2,p0_b0=(c0_0^1u),p0_b1=(c1_0^1u),p0_b2=(c2_0^1u),p0_b3=(c3_0^1u);
u32 p1_mR=mb0^(mx0&c0_0),p1_mL=lb0^(lx0&c1_0),p1_cR=rb0^(re0&c2_0),p1_cL=cb0^(le0&c3_0);
u32 p1_x0=p1_mR^p1_cL,p1_s0=p1_x0^(p1_mL^1u),p1_t=p1_s0^(p1_cR^1u),p1_ok=p1_t^(rh0^1u);
u32 p1_g0=(p1_mR&p1_cL)|(p1_x0&(p1_mL^1u)),p1_g1=(p1_s0&(p1_cR^1u))|(p1_t&(rh0^1u));
u32 p1_sc=(p1_g0^p1_g1)^1u,p1_cc2=p1_g0|p1_g1;
u32 p1_c0=p1_sc^1u,p1_c1=p1_sc^p1_cc2,p1_c2=p1_sc&p1_cc2,p1_b0=0u,p1_b1=0u,p1_b2=0u,p1_b3=0u;
u32 p2_ok=0u,p2_b0=0u,p2_b1=0u,p2_b2=0u,p2_b3=0u,p2_c0=0u,p2_c1=0u,p2_c2=0u;
u32 p3_ok=0u,p3_b0=0u,p3_b1=0u,p3_b2=0u,p3_b3=0u,p3_c0=0u,p3_c1=0u,p3_c2=0u;
u32 p4_ok=0u,p4_b0=0u,p4_b1=0u,p4_b2=0u,p4_b3=0u,p4_c0=0u,p4_c1=0u,p4_c2=0u;
u32 p5_ok=0u,p5_b0=0u,p5_b1=0u,p5_b2=0u,p5_b3=0u,p5_c0=0u,p5_c1=0u,p5_c2=0u;
u32 p6_ok=0u,p6_b0=0u,p6_b1=0u,p6_b2=0u,p6_b3=0u,p6_c0=0u,p6_c1=0u,p6_c2=0u;
u32 p7_ok=0u,p7_b0=0u,p7_b1=0u,p7_b2=0u,p7_b3=0u,p7_c0=0u,p7_c1=0u,p7_c2=0u;
LO11_S0(1,0,0);LO11_S0(1,1,1);
LO11_S1(2,2,0);LO11_S1(2,3,1);LO11_S0(2,0,0);LO11_S0(2,1,1);
LO11_S1(3,0,0);LO11_S1(3,1,1);LO11_S1(3,2,2);LO11_S1(3,3,3);
LO11_S1(4,0,0);LO11_S1(4,1,1);LO11_S1(4,2,2);LO11_S1(4,3,3);
LO11_S1(5,0,0);LO11_S1(5,1,1);LO11_S1(5,2,2);LO11_S1(5,3,3);
LO11_S1(6,0,0);LO11_S1(6,1,1);LO11_S1(6,2,2);LO11_S1(6,3,3);
LO11_S1(7,4,0);LO11_S1(7,5,1);LO11_S1(7,6,2);LO11_S1(7,7,3);LO11_S0(7,0,0);LO11_S0(7,1,1);LO11_S0(7,2,2);LO11_S0(7,3,3);
LO11_S0(8,0,0);LO11_S0(8,1,1);LO11_S0(8,2,2);LO11_S0(8,3,3);LO11_S0(8,4,4);LO11_S0(8,5,5);LO11_S0(8,6,6);LO11_S0(8,7,7);
LO11_S0(9,0,0);LO11_S0(9,1,1);LO11_S1(9,2,2);LO11_S1(9,3,3);LO11_S0(9,4,4);LO11_S0(9,5,5);LO11_S1(9,6,6);LO11_S1(9,7,7);
LO11_E1(0);LO11_E1(1);LO11_E1(2);LO11_E1(3);LO11_E1(4);LO11_E1(5);LO11_E1(6);LO11_E1(7);
return(p0_ok|p1_ok)|(p2_ok|p3_ok)|(p4_ok|p5_ok)|(p6_ok|p7_ok);
}
#undef LO11_S
#undef LO11_E
#undef LO11_S0
#undef LO11_S1
#undef LO11_E0
#undef LO11_E1
#undef SUB1_32
#undef FA_32
typedef struct{
u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;
u32 CA1,CA2,CE1,CE2;
u32 rhs;
}lsbeq_t;
typedef struct{
u32 a1_mb,a1_mx,a2_mb,a2_mx;
u32 e1_cb,e1_ce,e2_cb,e2_ce;
u32 ca1,ca2,ce1,ce2,rhs;
u64 cur;
}bw_stream_t;
typedef struct{u32 ok,w,cap_hit;}root1_t;
ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,k1=g1^g2^c_ab,k2=(g1&g2)|(c_ab&(g1^g2));
u32 p_odd=(s0_^br_m)&0xFFFFu;
u32 g_sub=((~s0_)&br_m)&0xFFFFu;
u32 t1=(k1^g_sub)&0xFFFFu;
u32 t2=(k2^((~k1)&g_sub))&0xFFFFu;
u32 p_odd32=p_odd|(p_odd<<16u);
u32 t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);
u32 is_O=O_lanes&p_odd32;
u32 act=(E_lanes&~p_odd32)|is_O;
u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);
u32 an2=act&~u2,ay2=act&u2;
u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));
u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));
u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);
nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);
nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);
nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
}else{
nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;
nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;
nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;
nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}
{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}
{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}
{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
}else{
{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}
{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}
{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}
{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,k1=g1^g2^c_ab,k2=(g1&g2)|(c_ab&(g1^g2));
u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;
u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;
u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);
u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);
u32 m00=(~t2&~t1)&0xFFFFu,m01=(~t2&t1)&0xFFFFu;
u32 m10=(t2&~t1)&0xFFFFu,m11=(t2&t1)&0xFFFFu;
u32 c0=(~p_odd)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));
u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);
u32 c2=(~p_odd)&mid;
u32 c1=p_odd&mid;
u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));
return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);
u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;
u32 br_m=br?0xFFFFu:0u;
u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u,A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));
u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u,B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));
u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u,C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u,D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;
st.cur=bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)
|bw_lsb_step_u(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);
st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;
st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;
st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
return st;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st;
st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;
st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;
st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;
st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;
st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;
st.cur=1ULL<<32u;
for(u32 b=0u;b<32u;b++)st=bw_step1(st);
return(st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 bank_off,u32 out_cap,u32 d_max,u32 max_iters){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;
u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;
u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;
u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;
u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;
u64 cur=1ULL<<32u;
g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;
u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);
u32 br_m=br_?0xFFFFu:0u;
u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u,A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));
u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u,B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));
u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u,C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u,D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;
cur=bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_step_u(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,
C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);
g_ext_reach[b+1u].v=cur;
if(!cur)return 0u;
a1_mb_w=rotr1(a1_mb_w);a1_mx_w=rotr1(a1_mx_w);
a2_mb_w=rotr1(a2_mb_w);a2_mx_w=rotr1(a2_mx_w);
e1_cb_w=rotr1(e1_cb_w);e1_ce_w=rotr1(e1_ce_w);
e2_cb_w=rotr1(e2_cb_w);e2_ce_w=rotr1(e2_ce_w);
ca1_w=rotr1(ca1_w);ca2_w=rotr1(ca2_w);
ce1_w=rotr1(ce1_w);ce2_w=rotr1(ce2_w);rhs_w=rotr1(rhs_w);
}
u64 vnext=g_ext_reach[32].v;
g_ext_valid[32].v=vnext;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;
a1_mb_w=rotl1(a1_mb_w);a1_mx_w=rotl1(a1_mx_w);
a2_mb_w=rotl1(a2_mb_w);a2_mx_w=rotl1(a2_mx_w);
e1_cb_w=rotl1(e1_cb_w);e1_ce_w=rotl1(e1_ce_w);
e2_cb_w=rotl1(e2_cb_w);e2_ce_w=rotl1(e2_ce_w);
ca1_w=rotl1(ca1_w);ca2_w=rotl1(ca2_w);
ce1_w=rotl1(ce1_w);ce2_w=rotl1(ce2_w);rhs_w=rotl1(rhs_w);
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;
u32 br_m=br_?0xFFFFu:0u;
u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u,A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));
u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u,B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));
u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u,C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u,D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;
u64 rev=bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u(vnext,A0^a1_mx,B0^e2_ce,
C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);
vnext=g_ext_reach[b].v&rev;
g_ext_valid[b].v=vnext;
}
if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;
g_ext_stk_su[0].v=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){high_deg=1u;break;}
vis++;
u32 w=0u-acc;
u32 ok=0u;
if(fmode==12u){
ok=(((ds0_add(w,RING_DW12)+RING_DW11)&P1_FIBER_MASK)==0u)?1u:0u;
}else if(fmode==11u){
ok=(((ds0_add(w,RING_DW11)+g_p1_dw10-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if(ok&&cnt<out_cap)g_r12_r11_union[bank_off+cnt++].v=w;
sp--;
acc<<=1u;
a1_mb_w=rotl1(a1_mb_w);a1_mx_w=rotl1(a1_mx_w);
a2_mb_w=rotl1(a2_mb_w);a2_mx_w=rotl1(a2_mx_w);
e1_cb_w=rotl1(e1_cb_w);e1_ce_w=rotl1(e1_ce_w);
e2_cb_w=rotl1(e2_cb_w);e2_ce_w=rotl1(e2_ce_w);
ca1_w=rotl1(ca1_w);ca2_w=rotl1(ca2_w);
ce1_w=rotl1(ce1_w);ce2_w=rotl1(ce2_w);rhs_w=rotl1(rhs_w);
continue;
}
u32 packed=(u32)g_ext_stk_su[sp].v;
u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc<<=1u;
a1_mb_w=rotl1(a1_mb_w);a1_mx_w=rotl1(a1_mx_w);
a2_mb_w=rotl1(a2_mb_w);a2_mx_w=rotl1(a2_mx_w);
e1_cb_w=rotl1(e1_cb_w);e1_ce_w=rotl1(e1_ce_w);
e2_cb_w=rotl1(e2_cb_w);e2_ce_w=rotl1(e2_ce_w);
ca1_w=rotl1(ca1_w);ca2_w=rotl1(ca2_w);
ce1_w=rotl1(ce1_w);ce2_w=rotl1(ce2_w);rhs_w=rotl1(rhs_w);
}
continue;
}
u32 s=packed&63u;
g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);
u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;
u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)
+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;
u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);
u32 sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp+1u].v,sw)){
sp++;
g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);
acc=(acc>>1u)|(u<<31u);
a1_mb_w=rotr1(a1_mb_w);a1_mx_w=rotr1(a1_mx_w);
a2_mb_w=rotr1(a2_mb_w);a2_mx_w=rotr1(a2_mx_w);
e1_cb_w=rotr1(e1_cb_w);e1_ce_w=rotr1(e1_ce_w);
e2_cb_w=rotr1(e2_cb_w);e2_ce_w=rotr1(e2_ce_w);
ca1_w=rotr1(ca1_w);ca2_w=rotr1(ca2_w);
ce1_w=rotr1(ce1_w);ce2_w=rotr1(ce2_w);rhs_w=rotr1(rhs_w);
}
}
}
if(high_deg||sp<=32u)return 0u;
return cnt;
}
LOCAL_NOINLINE root1_t solve_r10_cheq_f10(u32 er8,u32 er7,u32 el8,u32 el7,u32 ce6r_md10,u32 ce6l,u32 rhs10,u32 y10){
u32 ec1=el8&el7,ee1=~el8,ec2=er8&er7,ee2=~er8;
for(u32 b=0u;b<33u;b++){for(u32 s=0u;s<16u;s++){u32 idx=(b<<4u)|s;g_f7_reach[idx].v=0u;g_f7_valid[idx].v=0u;}}
g_f7_reach[2u].v=1u;
u32 cw1=ce6l,cw2=ce6r_md10,crw=rhs10,c1b_w=ec1,c1e_w=ee1,c2b_w=ec2,c2e_w=ee2;
for(u32 b=0u;b<32u;b++){
u32 be1=cw1&1u,be2=cw2&1u,br=crw&1u,c1b=c1b_w&1u,c1e=c1e_w&1u,c2b=c2b_w&1u,c2e=c2e_w&1u;
for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){
u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
for(u32 u=0u;u<2u;u++){u32 se1=be1+u+c_e1,se2=be2+u+c_e2;
u32 sum_u=6u+(s&3u)+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;
if((sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(((sum_u>>1u)-2u)&3u);g_f7_reach[((b+1u)<<4u)|ns].v=1u;}}}}
cw1=(cw1>>1u)|(cw1<<31u);cw2=(cw2>>1u)|(cw2<<31u);crw=(crw>>1u)|(crw<<31u);
c1b_w=(c1b_w>>1u)|(c1b_w<<31u);c1e_w=(c1e_w>>1u)|(c1e_w<<31u);c2b_w=(c2b_w>>1u)|(c2b_w<<31u);c2e_w=(c2e_w>>1u)|(c2e_w<<31u);}
for(u32 s=0u;s<16u;s++)g_f7_valid[(32u<<4u)|s].v=g_f7_reach[(32u<<4u)|s].v;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;
cw1=(cw1<<1u)|(cw1>>31u);cw2=(cw2<<1u)|(cw2>>31u);crw=(crw<<1u)|(crw>>31u);
c1b_w=(c1b_w<<1u)|(c1b_w>>31u);c1e_w=(c1e_w<<1u)|(c1e_w>>31u);c2b_w=(c2b_w<<1u)|(c2b_w>>31u);c2e_w=(c2e_w<<1u)|(c2e_w>>31u);
u32 be1=cw1&1u,be2=cw2&1u,br=crw&1u,c1b=c1b_w&1u,c1e=c1e_w&1u,c2b=c2b_w&1u,c2e=c2e_w&1u;
for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){
u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
for(u32 u=0u;u<2u;u++){u32 se1=be1+u+c_e1,se2=be2+u+c_e2;
u32 sum_u=6u+(s&3u)+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;
if((sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_f7_valid[((b+1u)<<4u)|ns].v)g_f7_valid[(b<<4u)|s].v=1u;}}}}}
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
if(!g_f7_valid[2u].v)return res;
u32 sp=0u,vis=0u,w_acc=0u,done=0u;
u64 s_lo=2ULL,s_hi=0ULL,stk_u=0ULL;
for(u32 iter=0u;iter<P1_R10_DFS_ITERS&&vis<P1_R10_DFS_CAP;iter++){
u32 u=(u32)(stk_u&3ULL);
if(u>=2u){if(sp==0u){done=1u;break;}sp--;s_lo=(s_lo>>4u)|(s_hi<<60u);s_hi>>=4u;stk_u>>=2u;w_acc<<=1u;
cw1=(cw1<<1u)|(cw1>>31u);cw2=(cw2<<1u)|(cw2>>31u);crw=(crw<<1u)|(crw>>31u);
c1b_w=(c1b_w<<1u)|(c1b_w>>31u);c1e_w=(c1e_w<<1u)|(c1e_w>>31u);c2b_w=(c2b_w<<1u)|(c2b_w>>31u);c2e_w=(c2e_w<<1u)|(c2e_w>>31u);continue;}
stk_u=(stk_u&~3ULL)|(u64)(u+1u);
u32 s=(u32)(s_lo&15ULL),c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 se1=(cw1&1u)+u+c_e1,se2=(cw2&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((c2b_w&1u)^((c2e_w&1u)&(se2&1u)))-((c1b_w&1u)^((c1e_w&1u)&(se1&1u)))-(crw&1u);
if((sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_f7_valid[((sp+1u)<<4u)|ns].v){
if(sp==31u){vis++;u32 w10=0u-((w_acc>>1u)|(u<<31u));
if(((ds0_add(w10,g_p1_dw10)-y10)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w10;return res;}}
else{sp++;s_hi=(s_hi<<4u)|(s_lo>>60u);s_lo=(s_lo<<4u)|(u64)ns;stk_u<<=2u;w_acc=(w_acc>>1u)|(u<<31u);
cw1=(cw1>>1u)|(cw1<<31u);cw2=(cw2>>1u)|(cw2<<31u);crw=(crw>>1u)|(crw<<31u);
c1b_w=(c1b_w>>1u)|(c1b_w<<31u);c1e_w=(c1e_w>>1u)|(c1e_w<<31u);c2b_w=(c2b_w>>1u)|(c2b_w<<31u);c2e_w=(c2e_w>>1u)|(c2e_w<<31u);}}}}
if(!done)res.cap_hit=1u;
return res;
}
LOCAL_NOINLINE u32 count_cheq2_exists(u32 er5,u32 el5,u32 e4,u32 ce3r_md7,u32 ce3l,u32 rhs7){
u32 ce1_w=ce3l,ce2_w=ce3r_md7,rhs_w=rhs7,msk_w=P1_R6_MASK;
u32 ec1=el5&e4,ee1=~el5,ec2=er5&e4,ee2=~er5;
for(u32 b=0u;b<33u;b++){
for(u32 s=0u;s<16u;s++)g_f7_reach[(b<<4u)|s].v=0u;
}
g_f7_reach[2u].v=1u;
for(u32 b=0u;b<32u;b++){
u32 be1=ce1_w&1u,be2=ce2_w&1u,br=rhs_w&1u,rm=msk_w&1u;
u32 c1b=ec1&1u,c1e=ee1&1u,c2b=ec2&1u,c2e=ee2&1u;
u32 any_nxt=0u;
for(u32 s=0u;s<16u;s++){
if(g_f7_reach[(b<<4u)|s].v){
u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
for(u32 u=0u;u<2u;u++){
u32 se1=be1+u+c_e1,se2=be2+u+c_e2;
u32 sum_u=6u+(s&3u)+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;
if(!rm||(sum_u&1u)==0u){
u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)
|(rm?(((sum_u>>1u)-2u)&3u):2u);
g_f7_reach[((b+1u)<<4u)|ns].v=1u;
any_nxt=1u;
}
}
}
}
if(!any_nxt)return 0u;
ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;
ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;
}
return 1u;
}
LOCAL_NOINLINE root1_t solve_cheq2_f7(u32 er5,u32 el5,u32 e4,u32 ce3r_md7,u32 ce3l,u32 rhs7,u32 dW7){
u32 ec1=el5&e4,ee1=~el5,ec2=er5&e4,ee2=~er5;
for(u32 b=0u;b<33u;b++){for(u32 s=0u;s<16u;s++){u32 idx=(b<<4u)|s;g_f7_reach[idx].v=0u;g_f7_valid[idx].v=0u;}}
g_f7_reach[2u].v=1u;
u32 cw1=ce3l,cw2=ce3r_md7,crw=rhs7,cmw=P1_R6_MASK,c1b_w=ec1,c1e_w=ee1,c2b_w=ec2,c2e_w=ee2;
for(u32 b=0u;b<32u;b++){
u32 be1=cw1&1u,be2=cw2&1u,br=crw&1u,rm=cmw&1u,c1b=c1b_w&1u,c1e=c1e_w&1u,c2b=c2b_w&1u,c2e=c2e_w&1u;
for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){
u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
for(u32 u=0u;u<2u;u++){u32 se1=be1+u+c_e1,se2=be2+u+c_e2;
u32 sum_u=6u+(s&3u)+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;
if(!rm||(sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);g_f7_reach[((b+1u)<<4u)|ns].v=1u;}}}}
cw1=(cw1>>1u)|(cw1<<31u);cw2=(cw2>>1u)|(cw2<<31u);crw=(crw>>1u)|(crw<<31u);cmw=(cmw>>1u)|(cmw<<31u);
c1b_w=(c1b_w>>1u)|(c1b_w<<31u);c1e_w=(c1e_w>>1u)|(c1e_w<<31u);c2b_w=(c2b_w>>1u)|(c2b_w<<31u);c2e_w=(c2e_w>>1u)|(c2e_w<<31u);}
for(u32 s=0u;s<16u;s++)g_f7_valid[(32u<<4u)|s].v=g_f7_reach[(32u<<4u)|s].v;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;
cw1=(cw1<<1u)|(cw1>>31u);cw2=(cw2<<1u)|(cw2>>31u);crw=(crw<<1u)|(crw>>31u);cmw=(cmw<<1u)|(cmw>>31u);
c1b_w=(c1b_w<<1u)|(c1b_w>>31u);c1e_w=(c1e_w<<1u)|(c1e_w>>31u);c2b_w=(c2b_w<<1u)|(c2b_w>>31u);c2e_w=(c2e_w<<1u)|(c2e_w>>31u);
u32 be1=cw1&1u,be2=cw2&1u,br=crw&1u,rm=cmw&1u,c1b=c1b_w&1u,c1e=c1e_w&1u,c2b=c2b_w&1u,c2e=c2e_w&1u;
for(u32 s=0u;s<16u;s++){if(g_f7_reach[(b<<4u)|s].v){
u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
for(u32 u=0u;u<2u;u++){u32 se1=be1+u+c_e1,se2=be2+u+c_e2;
u32 sum_u=6u+(s&3u)+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;
if(!rm||(sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);
if(g_f7_valid[((b+1u)<<4u)|ns].v)g_f7_valid[(b<<4u)|s].v=1u;}}}}}
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
if(!g_f7_valid[2u].v)return res;
u32 sp=0u,vis=0u,w_acc=0u,done=0u;
u64 s_lo=2ULL,s_hi=0ULL,stk_u=0ULL;
for(u32 iter=0u;iter<P1_W7_DFS_ITERS&&vis<P1_W7_DFS_CAP;iter++){
u32 u=(u32)(stk_u&3ULL);
if(u>=2u){if(sp==0u){done=1u;break;}sp--;s_lo=(s_lo>>4u)|(s_hi<<60u);s_hi>>=4u;stk_u>>=2u;w_acc<<=1u;
cw1=(cw1<<1u)|(cw1>>31u);cw2=(cw2<<1u)|(cw2>>31u);crw=(crw<<1u)|(crw>>31u);cmw=(cmw<<1u)|(cmw>>31u);
c1b_w=(c1b_w<<1u)|(c1b_w>>31u);c1e_w=(c1e_w<<1u)|(c1e_w>>31u);c2b_w=(c2b_w<<1u)|(c2b_w>>31u);c2e_w=(c2e_w<<1u)|(c2e_w>>31u);continue;}
stk_u=(stk_u&~3ULL)|(u64)(u+1u);
u32 s=(u32)(s_lo&15ULL),c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 se1=(cw1&1u)+u+c_e1,se2=(cw2&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((c2b_w&1u)^((c2e_w&1u)&(se2&1u)))-((c1b_w&1u)^((c1e_w&1u)&(se1&1u)))-(crw&1u);
u32 rm=cmw&1u;
if(!rm||(sum_u&1u)==0u){u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);
if(g_f7_valid[((sp+1u)<<4u)|ns].v){
if(sp==31u){vis++;u32 w7=0u-((w_acc>>1u)|(u<<31u));
if(((ds0_add(w7,dW7)+RING_DW15)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w7;return res;}}
else{sp++;s_hi=(s_hi<<4u)|(s_lo>>60u);s_lo=(s_lo<<4u)|(u64)ns;stk_u<<=2u;w_acc=(w_acc>>1u)|(u<<31u);
cw1=(cw1>>1u)|(cw1<<31u);cw2=(cw2>>1u)|(cw2<<31u);crw=(crw>>1u)|(crw<<31u);cmw=(cmw>>1u)|(cmw<<31u);
c1b_w=(c1b_w>>1u)|(c1b_w<<31u);c1e_w=(c1e_w>>1u)|(c1e_w<<31u);c2b_w=(c2b_w>>1u)|(c2b_w<<31u);c2e_w=(c2e_w>>1u)|(c2e_w<<31u);}}}}
if(!done)res.cap_hit=1u;
return res;
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,u32 bank_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;
u32 dW_lo18=dW&0x3FFFFu;
u32 dw_sh=dW>>18u,k_sh=K_tgt;
for(u32 b=0u;b<11u;b++){
g_s3_dw_hi[b].v=(u8)(dw_sh&1u);
g_s3_k_lo[b].v=(u8)(k_sh&1u);
dw_sh>>=1u;k_sh>>=1u;
}
u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for(u32 step=0u;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;step++){
u32 lo=(step+start_lo)&0x3FFFFu;
u32 r_sum=lo+dW_lo18;
u32 r_lo18=r_sum&0x3FFFFu;
u32 cw18=r_sum>>18u;
u32 chR=cR^(mR&(CER-r_lo18));
u32 chL=cL^(mL&(CEL-lo));
u32 cr_t=chR,cl_t=chL;
u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo18>>7u,wr3=r_lo18>>3u;
for(u32 b=0u;b<11u;b++){
g_s3_chd[b].v=(u8)(((cr_t&1u)<<1u)|(cl_t&1u));
g_s3_s0L_b[b].v=(u8)((wl7^wl3)&1u);
g_s3_s0R_b[b].v=(u8)((wr7^wr3)&1u);
cr_t>>=1u;cl_t>>=1u;
wl7>>=1u;wl3>>=1u;wr7>>=1u;wr3>>=1u;
}
for(u32 b=0u;b<12u;b++){
for(u32 s=0u;s<8u;s++){
u32 idx=(b<<3u)|s;
g_s3_dp[idx].v=0u;g_s3_valid[idx].v=0u;
}
}
u32 init_s=(cw18<<2u)|2u;
g_s3_dp[init_s].v=1u;
for(u32 b=0u;b<11u;b++){
u32 chb=(u32)g_s3_chd[b].v;
u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;
u32 rb=sr&1u,ncw=sr>>1u;
u32 sum_u=dch_u+(s&3u)+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
g_s3_dp[((b+1u)<<3u)|ns].v=1u;
}
}
}
}
}
for(u32 s=0u;s<8u;s++)g_s3_valid[(11u<<3u)|s].v=g_s3_dp[(11u<<3u)|s].v;
for(u32 bk=0u;bk<11u;bk++){
u32 b=10u-bk;
u32 chb=(u32)g_s3_chd[b].v;
u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;
u32 rb=sr&1u,ncw=sr>>1u;
u32 sum_u=dch_u+(s&3u)+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v)g_s3_valid[(b<<3u)|s].v=1u;
}
}
}
}
}
if(g_s3_valid[init_s].v){
u32 sp=0u;
g_s3_stk_st[0].v=(u8)init_s;g_s3_stk_u[0].v=0u;g_s3_stk_acc[0].v=0u;
for(;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;tot_it++){
if(sp==11u){
tot_leaves++;
u32 hi11=g_s3_stk_acc[11].v>>21u;
u32 base=lo|(hi11<<18u);
for(u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);
u32 r=w+dW;
u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt&&n_found<out_cap){
g_s3_w9_w8_union[bank_off+n_found++].v=w;
}
}
sp--;continue;
}
u32 wb=(u32)g_s3_stk_u[sp].v;
if(wb>=2u){sp--;continue;}
g_s3_stk_u[sp].v=(u8)(wb+1u);
u32 b=sp,s=(u32)g_s3_stk_st[sp].v;
u32 cw=(s>>2u)&1u;
u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;
u32 rb=sr&1u,ncw=sr>>1u;
u32 chb=(u32)g_s3_chd[b].v;
u32 sum_u=6u+(s&3u)+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v
+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v){
u32 prev_acc=g_s3_stk_acc[sp].v;
sp++;
g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;
g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);
}
}
}
}
}
return n_found;
}
LOCAL_NOINLINE ver41_res_t verify_phase1_core_r41(state8_t S5,blk16_t WL,blk16_t WR){
ver41_res_t res;res.ok=0u;res.cv1_0=0u;
u32 La=S5.w[0],Lb=S5.w[1],Lc=S5.w[2],Ld=S5.w[3],Le=S5.w[4],Lf=S5.w[5],Lg=S5.w[6],Lh=S5.w[7];
u32 Ra=S5.w[0],Rb=S5.w[1],Rc=S5.w[2],Rd=S5.w[3],Re=S5.w[4],Rf=S5.w[5],Rg=S5.w[6],Rh=S5.w[7];
#define V41_STEP(rk, wl, wr) do { \
SHA256_RND(La,Lb,Lc,Ld,Le,Lf,Lg,Lh,(wl),rk);\
SHA256_RND(Ra,Rb,Rc,Rd,Re,Rf,Rg,Rh,(wr),rk);\
}while(0)
V41_STEP(K41_5,WL.w[5],WR.w[5]);V41_STEP(K41_6,WL.w[6],WR.w[6]);V41_STEP(K41_7,WL.w[7],WR.w[7]);
V41_STEP(K41_8,WL.w[8],WR.w[8]);V41_STEP(K41_9,WL.w[9],WR.w[9]);V41_STEP(K41_10,WL.w[10],WR.w[10]);
V41_STEP(K41_11,WL.w[11],WR.w[11]);V41_STEP(K41_12,WL.w[12],WR.w[12]);V41_STEP(K41_13,WL.w[13],WR.w[13]);
V41_STEP(K41_14,WL.w[14],WR.w[14]);V41_STEP(K41_15,WL.w[15],WR.w[15]);
V41_STEP(K41_16,RING_W16_L,RING_W16_L+RING_DW16);
V41_STEP(K41_17,RING_W17_REF,RING_W17_REF+B31_DK);
#undef V41_STEP
u32 bad=0u;
bad|=(La^Ra)|(Lb^Rb)|(Le^Re);
bad|=((La&CORE_XA)^RING_APM)|((Lb&CORE_XA)^RING_APM);
bad|=((Le&CORE_ME4)^CORE_VE4);
bad|=((Lc&CORE_M_A19)^CORE_A1_19)|((Rc&CORE_M_A19)^CORE_A2_19)|((Lc^Rc)^CORE_M_A19);
bad|=((Ld^Rd)^B31_DK);
bad|=((Lf&CORE_M_E20)^CORE_E1_20)|((Rf&CORE_M_E20)^CORE_E2_20)|((Lf^Rf)^CORE_M_E20);
bad|=((Lg&CORE_M_E19)^CORE_E1_19)|((Rg&CORE_M_E19)^CORE_E2_19)|((Lg^Rg)^CORE_M_E19);
bad|=((Lh-Rh)^CORE_DE18);
bad|=((La-RING_W17_REF)^RING_CA)|((Le-RING_W17_REF)^RING_CE);
bad|=((WL.w[6]^WR.w[6])&P1_R6_MASK);
if(bad!=0u)return res;
u32 a8=S5.w[0],a7=S5.w[1],a6=S5.w[2],a5=S5.w[3],e8=S5.w[4],e7=S5.w[5];
u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);
u32 cv1_0=e7-a7+S0(a6)+MAJ(a6,a5,a4);
u32 w2=0x22222222u;
u32 w1=RING_W17_REF-s1(WL.w[15])-WL.w[10]-s0(w2);
u32 w0=RING_W16_L-s1(WL.w[14])-WL.w[9]-s0(w1);
u32 ml0=w0,mr0=w0,ml1=w1,mr1=w1,ml2=w2,mr2=w2,ml3=0x33333333u,mr3=0x33333333u,ml4=0x44444444u,mr4=0x44444444u;
u32 ml5=WL.w[5],mr5=WR.w[5],ml6=WL.w[6],mr6=WR.w[6],ml7=WL.w[7],mr7=WR.w[7],ml8=WL.w[8],mr8=WR.w[8];
u32 ml9=WL.w[9],mr9=WR.w[9],ml10=WL.w[10],mr10=WR.w[10],ml11=WL.w[11],mr11=WR.w[11],ml12=WL.w[12],mr12=WR.w[12];
u32 ml13=WL.w[13],mr13=WR.w[13],ml14=WL.w[14],mr14=WR.w[14],ml15=WL.w[15],mr15=WR.w[15];
u32 ml16=s1(ml14)+ml9+s0(ml1)+ml0,mr16=s1(mr14)+mr9+s0(mr1)+mr0;
u32 ml17=s1(ml15)+ml10+s0(ml2)+ml1,mr17=s1(mr15)+mr10+s0(mr2)+mr1;
u32 ml18=s1(ml16)+ml11+s0(ml3)+ml2,mr18=s1(mr16)+mr11+s0(mr3)+mr2;
u32 ml19=s1(ml17)+ml12+s0(ml4)+ml3,mr19=s1(mr17)+mr12+s0(mr4)+mr3;
u32 ml20=s1(ml18)+ml13+s0(ml5)+ml4,mr20=s1(mr18)+mr13+s0(mr5)+mr4;
u32 ml21=s1(ml19)+ml14+s0(ml6)+ml5,mr21=s1(mr19)+mr14+s0(mr6)+mr5;
u32 ml22=s1(ml20)+ml15+s0(ml7)+ml6,mr22=s1(mr20)+mr15+s0(mr7)+mr6;
u32 ml23=s1(ml21)+ml16+s0(ml8)+ml7,mr23=s1(mr21)+mr16+s0(mr8)+mr7;
u32 ml24=s1(ml22)+ml17+s0(ml9)+ml8,mr24=s1(mr22)+mr17+s0(mr9)+mr8;
u32 ml25=s1(ml23)+ml18+s0(ml10)+ml9,mr25=s1(mr23)+mr18+s0(mr10)+mr9;
u32 ml26=s1(ml24)+ml19+s0(ml11)+ml10,mr26=s1(mr24)+mr19+s0(mr11)+mr10;
u32 ml27=s1(ml25)+ml20+s0(ml12)+ml11,mr27=s1(mr25)+mr20+s0(mr12)+mr11;
u32 sbad=0u;
u32 m21=(WL.w[6]==WR.w[6])?P1_FIBER_MASK:0u;
sbad|=((mr16-ml16)^RING_DW16)&P1_FIBER_MASK;
sbad|=((mr17-ml17)^B31_DK)&P1_FIBER_MASK;
sbad|=((mr18-ml18)|(mr19-ml19)|(mr20-ml20))&P1_FIBER_MASK;
sbad|=((mr21-ml21)|(mr22-ml22)|(mr23-ml23)|(mr24-ml24)|(mr25-ml25))&m21;
sbad|=((mr26-ml26)^B31_DK)&m21;
sbad|=(mr27-ml27)&m21;
u32 y13=ds0_add(WL.w[13],RING_DW13)+RING_DW12;
u32 f13_ok=((((y13+IMG_DS1_0)&P1_FIBER_MASK)==0u)||
(((y13+IMG_DS1_1)&P1_FIBER_MASK)==0u)||
(((y13+IMG_DS1_2)&P1_FIBER_MASK)==0u)||
(((y13+IMG_DS1_3)&P1_FIBER_MASK)==0u)||
(((y13+IMG_DS1_4)&P1_FIBER_MASK)==0u)||
(((y13+IMG_DS1_5)&P1_FIBER_MASK)==0u)||
(((y13+IMG_DS1_6)&P1_FIBER_MASK)==0u)||
(((y13+IMG_DS1_7)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f13_ok)sbad|=1u;
sbad|=(ds0_add(WL.w[14],RING_DW14)+RING_DW13)&P1_FIBER_MASK;
sbad|=(ds0_add(WL.w[15],RING_DW15)+RING_DW14)&P1_FIBER_MASK;
sbad|=(ds0_add(RING_W16_L,RING_DW16)+RING_DW15)&P1_FIBER_MASK;
sbad|=(ds0_add(RING_W17_REF,B31_DK)+RING_DW16)&P1_FIBER_MASK;
if(sbad!=0u)return res;
res.ok=1u;
res.cv1_0=cv1_0;
return res;
}
LOCAL_NOINLINE u32 phase1_close_f13_survivor(void){
f13_surv_t sv=g_surv_f13;
g_p1_dw10=B31_DK-ds1_add(sv.w15,RING_DW15);
u32 EL10=sv.EL10_b-sv.w14,ER10=sv.ER10_b-sv.w14;
u32 AL6=EL10-sv.T1_10_L,AR6=ER10-sv.T1_10_R;
u32 T1_9_L=sv.T1_9_Lb-MAJ(sv.AL8,sv.AL7,AL6);
u32 T1_9_R=sv.T1_9_Rb-MAJ(sv.AR8,sv.AR7,AR6);
u32 CE9_L=sv.CE9_Lb-CH(sv.EL12,sv.EL11,EL10);
u32 CE9_R=sv.CE9_Rb-CH(sv.ER12,sv.ER11,ER10);
u32 EL9=CE9_L-sv.w13,ER9=CE9_R-(sv.w13+RING_DW13);
u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
u32 T1_8_L=sv.AL8-S0(sv.AL7)-MAJ(sv.AL7,AL6,AL5);
u32 T1_8_R=sv.AR8-S0(sv.AR7)-MAJ(sv.AR7,AR6,AR5);
u32 CE8_L=sv.T1_12_L-S1(sv.EL11)-CH(sv.EL11,EL10,EL9)-K41_12;
u32 CE8_R=sv.T1_12_R-S1(sv.ER11)-CH(sv.ER11,ER10,ER9)-K41_12;
u32 rhs12=((sv.AR7-sv.AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-RING_DW11);
lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-RING_DW12,CE8_L-T1_8_L,CE8_R-RING_DW12,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))return 0u;
u32 n12=extract_lsbeq_fiber(eq12,12u,0u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW9=RING_DW16-ds1_add(sv.w14,RING_DW14);
u32 y10=0u-dW9;
for(u32 i12=0u;i12<n12&&g_win_n_eq11<P1_CAP_EQ11&&g_win_n_s3<P1_CAP_S3;i12++){
u32 w12=g_r12_r11_union[i12].v;
u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+RING_DW12);
u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=sv.AL7-S0(AL6)-MAJ(AL6,AL5,AL4);
u32 T1_7_R=sv.AR7-S0(AR6)-MAJ(AR6,AR5,AR4);
u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-K41_11;
u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-K41_11;
u32 rhs11=((AR6-AL6)-(S0(AR5)-S0(AL5)))-((sv.T1_10_R-sv.T1_10_L)-(S1(ER9)-S1(EL9))-g_p1_dw10);
lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-RING_DW11,CE7_L-T1_7_L,CE7_R-RING_DW11,CE7_L,rhs11};
if(!bitwave_lsb_exists_full(eq11))continue;
g_win_n_eq11++;
u32 n11=extract_lsbeq_fiber(eq11,11u,4096u,P1_OUT_CAP_R11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i11=0u;i11<n11&&g_win_n_r10<P1_CAP_R10&&g_win_n_s3<P1_CAP_S3;i11++){
u32 w11=g_r12_r11_union[4096u+i11].v;
u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+RING_DW11);
u32 AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;
if(AL3!=AR3)continue;
u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,AL3);
u32 T1_6_R=AR6-S0(AR5)-MAJ(AR5,AR4,AL3);
u32 CE6_L=sv.T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-K41_10;
u32 CE6_R=sv.T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-K41_10;
if((CE6_R-CE6_L-g_p1_dw10)!=(T1_6_R-T1_6_L))continue;
g_win_n_r10++;
u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-RING_DW5-dW9;
root1_t r10=solve_r10_cheq_f10(ER8,ER7,EL8,EL7,CE6_R-g_p1_dw10,CE6_L,rhs10,y10);
if(!r10.ok)continue;
u32 w10=r10.w;
u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+g_p1_dw10);
u32 A2=EL6-T1_6_L;
u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-K41_9;
u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-K41_9;
if((CE5_R-CE5_L-dW9)!=RING_DW5)continue;
g_win_n_s3++;
u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))-B31_DK;
u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,0u,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r6<P1_CAP_R6;j9++){
u32 w9=g_s3_w9_w8_union[j9].v,w9_R=w9+dW9,dW8=B31_DK-ds0_add(w9,dW9);
u32 EL5=CE5_L-w9,ER5=CE5_R-w9_R;
if((ER5-EL5)!=RING_DW5)continue;
u32 rhs7=(T1_6_R-T1_6_L)-(S1(ER5)-S1(EL5));
if((rhs7&0x7Fu&P1_R6_MASK)!=0u)continue;
u32 T1_5_L=AL5-S0(AL4)-MAJ(AL4,AL3,A2);
u32 A1_s5=EL5-T1_5_L;
u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,EL5)-K41_8;
u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,ER5)-K41_8;
if((CE4_R-CE4_L)!=dW8)continue;
u32 K8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6))+RING_DW16;
u32 nw8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,sv.t4^0x15555u,8u,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_r6<P1_CAP_R6;j8++){
u32 w8=g_s3_w9_w8_union[8u+j8].v,w8_R=w8+dW8,dW7=0u-RING_DW16-ds0_add(w8,dW8);
u32 E4=CE4_L-w8;
u32 CE3_L=T1_7_L-S1(EL6)-CH(EL6,EL5,E4)-K41_7;
u32 CE3_R=T1_7_R-S1(ER6)-CH(ER6,ER5,E4)-K41_7;
if((CE3_R-CE3_L)!=dW7)continue;
if(!count_cheq2_exists(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7))continue;
g_win_n_r6++;
root1_t r7=solve_cheq2_f7(ER5,EL5,E4,CE3_R-dW7,CE3_L,rhs7,dW7);
if(!r7.ok)continue;
u32 w7=r7.w,w7_R=w7+dW7;
u32 w5=0x04084610u,w6=0x55555555u;
u32 E3=CE3_L-w7;
u32 dW6_res=rhs7-(CH(ER5,E4,E3)-CH(EL5,E4,E3));
u32 w6_R=w6+dW6_res;
u32 E2=T1_6_L-S1(EL5)-CH(EL5,E4,E3)-K41_6-w6;
u32 E1=T1_5_L-S1(E4)-CH(E4,E3,E2)-K41_5-w5;
state8_t S5;
S5.w[0]=AL4;S5.w[1]=AL3;S5.w[2]=A2;S5.w[3]=A1_s5;
S5.w[4]=E4;S5.w[5]=E3;S5.w[6]=E2;S5.w[7]=E1;
blk16_t WL,WR;
WL.w[0]=0u;WL.w[1]=0u;WL.w[2]=0u;WL.w[3]=0u;WL.w[4]=0u;
WL.w[5]=w5;WL.w[6]=w6;WL.w[7]=w7;WL.w[8]=w8;WL.w[9]=w9;
WL.w[10]=w10;WL.w[11]=w11;WL.w[12]=w12;WL.w[13]=sv.w13;WL.w[14]=sv.w14;WL.w[15]=sv.w15;
WR.w[0]=0u;WR.w[1]=0u;WR.w[2]=0u;WR.w[3]=0u;WR.w[4]=0u;
WR.w[5]=w5+RING_DW5;WR.w[6]=w6_R;WR.w[7]=w7_R;WR.w[8]=w8_R;WR.w[9]=w9_R;
WR.w[10]=w10+g_p1_dw10;WR.w[11]=w11+RING_DW11;WR.w[12]=w12+RING_DW12;
WR.w[13]=sv.w13+RING_DW13;WR.w[14]=sv.w14+RING_DW14;WR.w[15]=sv.w15+RING_DW15;
ver41_res_t vr=verify_phase1_core_r41(S5,WL,WR);
if(!vr.ok)continue;
u32 cv1_0=vr.cv1_0;
u32 dup=0u;
for(u32 m=0u;m<g_ncores&&m<R41_MAX_CORES;m++){
if(g_c_CV1_0[m].v==cv1_0)dup=1u;
}
if(!dup&&g_ncores<R41_MAX_CORES){
u32 idx=g_ncores;
g_c_CV1_0[idx].v=cv1_0;
g_c_A40[idx].v=cv1_0-IV0;
g_c_S5_0[idx].v=S5.w[0];g_c_S5_1[idx].v=S5.w[1];g_c_S5_2[idx].v=S5.w[2];g_c_S5_3[idx].v=S5.w[3];
g_c_S5_4[idx].v=S5.w[4];g_c_S5_5[idx].v=S5.w[5];g_c_S5_6[idx].v=S5.w[6];g_c_S5_7[idx].v=S5.w[7];
g_c_WL_5[idx].v=WL.w[5];g_c_WL_6[idx].v=WL.w[6];g_c_WL_7[idx].v=WL.w[7];
g_c_WL_8[idx].v=WL.w[8];g_c_WL_9[idx].v=WL.w[9];g_c_WL_10[idx].v=WL.w[10];
g_c_WL_11[idx].v=WL.w[11];g_c_WL_12[idx].v=WL.w[12];g_c_WL_13[idx].v=WL.w[13];
g_c_WL_14[idx].v=WL.w[14];g_c_W15[idx].v=WL.w[15];
g_c_WR_7[idx].v=WR.w[7];g_c_WR_8[idx].v=WR.w[8];g_c_WR_9[idx].v=WR.w[9];
g_ncores=idx+1u;
return 1u;
}
}
}
}
}
return 0u;
}
static r41v5_outer_t g_p1_o;
static u32 g_out_AL9,g_out_AR9,g_out_T1_13_L,g_out_T1_13_R,g_out_T1_12_L,g_out_T1_12_R;
static u32 g_out_T1_9_Lb,g_out_T1_9_Rb,g_out_CE9_Lb,g_out_CE9_Rb;
static u64 g_p1_n_f13;
static u32 g_p1_win_done;
static u32 g_p1_q_lo,g_p1_p14_lo,g_p1_p15_lo,g_p1_ex1_lo;
static u32 g_p1_q_hi,g_p1_p14_hi,g_p1_p15_hi,g_p1_out_eq14,g_p1_out_f13_lo11;
static u64 g_p1_ex1_hi;
static u64 g_win_q_hi,g_win_p14_hi,g_win_p15_hi,g_win_ex1_hi;
static u64 g_win_eq14,g_win_f13_lo11;
static u32 g_f13_ca1,g_f13_ca2,g_f13_ce1,g_f13_ce2;
static u32 g_f13_mar_b,g_f13_mar_x,g_f13_mal_b,g_f13_mal_x;
static u32 g_f13_cer_b,g_f13_cer_e,g_f13_cel_b,g_f13_cel_e,g_f13_rhs13;
static u32 g_f13_AL7,g_f13_AR7,g_f13_EL11,g_f13_ER11;
static u32 g_f13_T1_10_L,g_f13_T1_10_R,g_f13_EL10_b,g_f13_ER10_b,g_f13_cw14,g_f13_cw15;
static u32 g_in_A16,g_in_db,g_in_gb,g_in_hb,g_in_ER14,g_in_AL14;
ALWAYS_INLINE void bool_unpack_r41_outer_0(void){g_in_A16=0xf21c12c4u|(((u32)(g_ts_0&0x1ULL))<<1u)|(((u32)((g_ts_0>>1u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>2u)&0x1ULL))<<5u)|(((u32)((g_ts_0>>3u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>4u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>5u)&0x7ULL))<<13u)|(((u32)((g_ts_0>>8u)&0x1ULL))<<17u)|(((u32)((g_ts_0>>9u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>10u)&0x1ULL))<<24u)|(((u32)((g_ts_0>>11u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_0>>12u)&0x3fULL))|(((u32)((g_ts_0>>18u)&0x3ULL))<<7u)|(((u32)((g_ts_0>>20u)&0xffULL))<<10u)|(((u32)((g_ts_0>>28u)&0x1ULL))<<19u)|(((u32)((g_ts_0>>29u)&0xfULL))<<21u)|(((u32)((g_ts_0>>33u)&0x7ULL))<<26u)|(((u32)((g_ts_0>>36u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_0>>38u)&0x3ULL))|(((u32)((g_ts_0>>40u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>41u)&0x3ULL))<<5u)|(((u32)((g_ts_0>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>45u)&0x3ULL))<<14u)|(((u32)((g_ts_0>>47u)&0x3ULL))<<17u)|(((u32)((g_ts_0>>49u)&0x1ULL))<<20u)|(((u32)((g_ts_0>>50u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>51u)&0xfULL))<<24u)|(((u32)((g_ts_0>>55u)&0x1ULL))<<29u)|(((u32)((g_ts_0>>56u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_0>>57u)&0x7fULL))|(((u32)(g_ts_1&0x3ULL))<<7u)|(((u32)((g_ts_1>>2u)&0xffULL))<<10u)|(((u32)((g_ts_1>>10u)&0x3ffULL))<<19u)|(((u32)((g_ts_1>>20u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_1>>22u)&0x1ffULL))|(((u32)((g_ts_1>>31u)&0xfffffULL))<<10u)|(((u32)((g_ts_1>>51u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_1>>52u)&0xfffULL))|(((u32)(g_ts_2&0xfffffULL))<<12u);}
ALWAYS_INLINE void bool_unpack_r41_outer_1(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_2>>20u)&0x1ULL))<<1u)|(((u32)((g_ts_2>>21u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>22u)&0x1ULL))<<5u)|(((u32)((g_ts_2>>23u)&0x1ULL))<<8u)|(((u32)((g_ts_2>>24u)&0x1ULL))<<11u)|(((u32)((g_ts_2>>25u)&0x7ULL))<<13u)|(((u32)((g_ts_2>>28u)&0x1ULL))<<17u)|(((u32)((g_ts_2>>29u)&0x1ULL))<<22u)|(((u32)((g_ts_2>>30u)&0x1ULL))<<24u)|(((u32)((g_ts_2>>31u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_2>>32u)&0x3fULL))|(((u32)((g_ts_2>>38u)&0x3ULL))<<7u)|(((u32)((g_ts_2>>40u)&0xffULL))<<10u)|(((u32)((g_ts_2>>48u)&0x1ULL))<<19u)|(((u32)((g_ts_2>>49u)&0xfULL))<<21u)|(((u32)((g_ts_2>>53u)&0x7ULL))<<26u)|(((u32)((g_ts_2>>56u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_2>>58u)&0x3ULL))|(((u32)((g_ts_2>>60u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>61u)&0x3ULL))<<5u)|(((u32)((g_ts_2>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_3&0x1ULL))<<11u)|(((u32)((g_ts_3>>1u)&0x3ULL))<<14u)|(((u32)((g_ts_3>>3u)&0x3ULL))<<17u)|(((u32)((g_ts_3>>5u)&0x1ULL))<<20u)|(((u32)((g_ts_3>>6u)&0x1ULL))<<22u)|(((u32)((g_ts_3>>7u)&0xfULL))<<24u)|(((u32)((g_ts_3>>11u)&0x1ULL))<<29u)|(((u32)((g_ts_3>>12u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_3>>13u)&0x1ffULL))|(((u32)((g_ts_3>>22u)&0xffULL))<<10u)|(((u32)((g_ts_3>>30u)&0x3ffULL))<<19u)|(((u32)((g_ts_3>>40u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_3>>42u)&0x1ffULL))|(((u32)((g_ts_3>>51u)&0x1fffULL))<<10u)|(((u32)(g_ts_4&0x7fULL))<<23u)|(((u32)((g_ts_4>>7u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_4>>8u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r41_outer_2(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_4>>40u)&0x1ULL))<<1u)|(((u32)((g_ts_4>>41u)&0x1ULL))<<3u)|(((u32)((g_ts_4>>42u)&0x1ULL))<<5u)|(((u32)((g_ts_4>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_4>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_4>>45u)&0x7ULL))<<13u)|(((u32)((g_ts_4>>48u)&0x1ULL))<<17u)|(((u32)((g_ts_4>>49u)&0x1ULL))<<22u)|(((u32)((g_ts_4>>50u)&0x1ULL))<<24u)|(((u32)((g_ts_4>>51u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_4>>52u)&0x3fULL))|(((u32)((g_ts_4>>58u)&0x3ULL))<<7u)|(((u32)((g_ts_4>>60u)&0xfULL))<<10u)|(((u32)(g_ts_5&0xfULL))<<14u)|(((u32)((g_ts_5>>4u)&0x1ULL))<<19u)|(((u32)((g_ts_5>>5u)&0xfULL))<<21u)|(((u32)((g_ts_5>>9u)&0x7ULL))<<26u)|(((u32)((g_ts_5>>12u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_5>>14u)&0x3ULL))|(((u32)((g_ts_5>>16u)&0x1ULL))<<3u)|(((u32)((g_ts_5>>17u)&0x3ULL))<<5u)|(((u32)((g_ts_5>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_5>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_5>>21u)&0x3ULL))<<14u)|(((u32)((g_ts_5>>23u)&0x3ULL))<<17u)|(((u32)((g_ts_5>>25u)&0x1ULL))<<20u)|(((u32)((g_ts_5>>26u)&0x1ULL))<<22u)|(((u32)((g_ts_5>>27u)&0xfULL))<<24u)|(((u32)((g_ts_5>>31u)&0x1ULL))<<29u)|(((u32)((g_ts_5>>32u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_5>>33u)&0x1ffULL))|(((u32)((g_ts_5>>42u)&0xffULL))<<10u)|(((u32)((g_ts_5>>50u)&0x3ffULL))<<19u)|(((u32)((g_ts_5>>60u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_5>>62u)&0x3ULL))|(((u32)(g_ts_6&0x7fULL))<<2u)|(((u32)((g_ts_6>>7u)&0xfffffULL))<<10u)|(((u32)((g_ts_6>>27u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_6>>28u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r41_outer_3(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_6>>60u)&0x1ULL))<<1u)|(((u32)((g_ts_6>>61u)&0x1ULL))<<3u)|(((u32)((g_ts_6>>62u)&0x1ULL))<<5u)|(((u32)((g_ts_6>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_7&0x1ULL))<<11u)|(((u32)((g_ts_7>>1u)&0x7ULL))<<13u)|(((u32)((g_ts_7>>4u)&0x1ULL))<<17u)|(((u32)((g_ts_7>>5u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>6u)&0x1ULL))<<24u)|(((u32)((g_ts_7>>7u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_7>>8u)&0x3fULL))|(((u32)((g_ts_7>>14u)&0x3ULL))<<7u)|(((u32)((g_ts_7>>16u)&0xffULL))<<10u)|(((u32)((g_ts_7>>24u)&0x1ULL))<<19u)|(((u32)((g_ts_7>>25u)&0xfULL))<<21u)|(((u32)((g_ts_7>>29u)&0x7ULL))<<26u)|(((u32)((g_ts_7>>32u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_7>>34u)&0x3ULL))|(((u32)((g_ts_7>>36u)&0x1ULL))<<3u)|(((u32)((g_ts_7>>37u)&0x3ULL))<<5u)|(((u32)((g_ts_7>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_7>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_7>>41u)&0x3ULL))<<14u)|(((u32)((g_ts_7>>43u)&0x3ULL))<<17u)|(((u32)((g_ts_7>>45u)&0x1ULL))<<20u)|(((u32)((g_ts_7>>46u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>47u)&0xfULL))<<24u)|(((u32)((g_ts_7>>51u)&0x1ULL))<<29u)|(((u32)((g_ts_7>>52u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_7>>53u)&0x1ffULL))|(((u32)((g_ts_7>>62u)&0x3ULL))<<10u)|(((u32)(g_ts_8&0x3fULL))<<12u)|(((u32)((g_ts_8>>6u)&0x3ffULL))<<19u)|(((u32)((g_ts_8>>16u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_8>>18u)&0x1ffULL))|(((u32)((g_ts_8>>27u)&0xfffffULL))<<10u)|(((u32)((g_ts_8>>47u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_8>>48u)&0xffffULL))|(((u32)(g_ts_9&0xffffULL))<<16u);}
ALWAYS_INLINE void bool_unpack_r41_outer_4(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_9>>16u)&0x1ULL))<<1u)|(((u32)((g_ts_9>>17u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>18u)&0x1ULL))<<5u)|(((u32)((g_ts_9>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>21u)&0x7ULL))<<13u)|(((u32)((g_ts_9>>24u)&0x1ULL))<<17u)|(((u32)((g_ts_9>>25u)&0x1ULL))<<22u)|(((u32)((g_ts_9>>26u)&0x1ULL))<<24u)|(((u32)((g_ts_9>>27u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_9>>28u)&0x3fULL))|(((u32)((g_ts_9>>34u)&0x3ULL))<<7u)|(((u32)((g_ts_9>>36u)&0xffULL))<<10u)|(((u32)((g_ts_9>>44u)&0x1ULL))<<19u)|(((u32)((g_ts_9>>45u)&0xfULL))<<21u)|(((u32)((g_ts_9>>49u)&0x7ULL))<<26u)|(((u32)((g_ts_9>>52u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_9>>54u)&0x3ULL))|(((u32)((g_ts_9>>56u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>57u)&0x3ULL))<<5u)|(((u32)((g_ts_9>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>61u)&0x3ULL))<<14u)|(((u32)((g_ts_9>>63u)&0x1ULL))<<17u)|(((u32)(g_ts_10&0x1ULL))<<18u)|(((u32)((g_ts_10>>1u)&0x1ULL))<<20u)|(((u32)((g_ts_10>>2u)&0x1ULL))<<22u)|(((u32)((g_ts_10>>3u)&0xfULL))<<24u)|(((u32)((g_ts_10>>7u)&0x1ULL))<<29u)|(((u32)((g_ts_10>>8u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_10>>9u)&0x1ffULL))|(((u32)((g_ts_10>>18u)&0xffULL))<<10u)|(((u32)((g_ts_10>>26u)&0x3ffULL))<<19u)|(((u32)((g_ts_10>>36u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_10>>38u)&0x1ffULL))|(((u32)((g_ts_10>>47u)&0x1ffffULL))<<10u)|(((u32)(g_ts_11&0x7ULL))<<27u)|(((u32)((g_ts_11>>3u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_11>>4u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r41_outer_5(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_11>>36u)&0x1ULL))<<1u)|(((u32)((g_ts_11>>37u)&0x1ULL))<<3u)|(((u32)((g_ts_11>>38u)&0x1ULL))<<5u)|(((u32)((g_ts_11>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_11>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_11>>41u)&0x7ULL))<<13u)|(((u32)((g_ts_11>>44u)&0x1ULL))<<17u)|(((u32)((g_ts_11>>45u)&0x1ULL))<<22u)|(((u32)((g_ts_11>>46u)&0x1ULL))<<24u)|(((u32)((g_ts_11>>47u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_11>>48u)&0x3fULL))|(((u32)((g_ts_11>>54u)&0x3ULL))<<7u)|(((u32)((g_ts_11>>56u)&0xffULL))<<10u)|(((u32)(g_ts_12&0x1ULL))<<19u)|(((u32)((g_ts_12>>1u)&0xfULL))<<21u)|(((u32)((g_ts_12>>5u)&0x7ULL))<<26u)|(((u32)((g_ts_12>>8u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_12>>10u)&0x3ULL))|(((u32)((g_ts_12>>12u)&0x1ULL))<<3u)|(((u32)((g_ts_12>>13u)&0x3ULL))<<5u)|(((u32)((g_ts_12>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_12>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_12>>17u)&0x3ULL))<<14u)|(((u32)((g_ts_12>>19u)&0x3ULL))<<17u)|(((u32)((g_ts_12>>21u)&0x1ULL))<<20u)|(((u32)((g_ts_12>>22u)&0x1ULL))<<22u)|(((u32)((g_ts_12>>23u)&0xfULL))<<24u)|(((u32)((g_ts_12>>27u)&0x1ULL))<<29u)|(((u32)((g_ts_12>>28u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_12>>29u)&0x1ffULL))|(((u32)((g_ts_12>>38u)&0xffULL))<<10u)|(((u32)((g_ts_12>>46u)&0x3ffULL))<<19u)|(((u32)((g_ts_12>>56u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_12>>58u)&0x3fULL))|(((u32)(g_ts_13&0x7ULL))<<6u)|(((u32)((g_ts_13>>3u)&0xfffffULL))<<10u)|(((u32)((g_ts_13>>23u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_13>>24u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r41_outer_6(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_13>>56u)&0x1ULL))<<1u)|(((u32)((g_ts_13>>57u)&0x1ULL))<<3u)|(((u32)((g_ts_13>>58u)&0x1ULL))<<5u)|(((u32)((g_ts_13>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_13>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_13>>61u)&0x7ULL))<<13u)|(((u32)(g_ts_14&0x1ULL))<<17u)|(((u32)((g_ts_14>>1u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>2u)&0x1ULL))<<24u)|(((u32)((g_ts_14>>3u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_14>>4u)&0x3fULL))|(((u32)((g_ts_14>>10u)&0x3ULL))<<7u)|(((u32)((g_ts_14>>12u)&0xffULL))<<10u)|(((u32)((g_ts_14>>20u)&0x1ULL))<<19u)|(((u32)((g_ts_14>>21u)&0xfULL))<<21u)|(((u32)((g_ts_14>>25u)&0x7ULL))<<26u)|(((u32)((g_ts_14>>28u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_14>>30u)&0x3ULL))|(((u32)((g_ts_14>>32u)&0x1ULL))<<3u)|(((u32)((g_ts_14>>33u)&0x3ULL))<<5u)|(((u32)((g_ts_14>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_14>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_14>>37u)&0x3ULL))<<14u)|(((u32)((g_ts_14>>39u)&0x3ULL))<<17u)|(((u32)((g_ts_14>>41u)&0x1ULL))<<20u)|(((u32)((g_ts_14>>42u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>43u)&0xfULL))<<24u)|(((u32)((g_ts_14>>47u)&0x1ULL))<<29u)|(((u32)((g_ts_14>>48u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_14>>49u)&0x1ffULL))|(((u32)((g_ts_14>>58u)&0x3fULL))<<10u)|(((u32)(g_ts_15&0x3ULL))<<16u)|(((u32)((g_ts_15>>2u)&0x3ffULL))<<19u)|(((u32)((g_ts_15>>12u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_15>>14u)&0x1ffULL))|(((u32)((g_ts_15>>23u)&0xfffffULL))<<10u)|(((u32)((g_ts_15>>43u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_15>>44u)&0xfffffULL))|(((u32)(g_ts_16&0xfffULL))<<20u);}
ALWAYS_INLINE void bool_unpack_r41_outer_7(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_16>>12u)&0x1ULL))<<1u)|(((u32)((g_ts_16>>13u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>14u)&0x1ULL))<<5u)|(((u32)((g_ts_16>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>17u)&0x7ULL))<<13u)|(((u32)((g_ts_16>>20u)&0x1ULL))<<17u)|(((u32)((g_ts_16>>21u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>22u)&0x1ULL))<<24u)|(((u32)((g_ts_16>>23u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_16>>24u)&0x3fULL))|(((u32)((g_ts_16>>30u)&0x3ULL))<<7u)|(((u32)((g_ts_16>>32u)&0xffULL))<<10u)|(((u32)((g_ts_16>>40u)&0x1ULL))<<19u)|(((u32)((g_ts_16>>41u)&0xfULL))<<21u)|(((u32)((g_ts_16>>45u)&0x7ULL))<<26u)|(((u32)((g_ts_16>>48u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_16>>50u)&0x3ULL))|(((u32)((g_ts_16>>52u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>53u)&0x3ULL))<<5u)|(((u32)((g_ts_16>>55u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>56u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>57u)&0x3ULL))<<14u)|(((u32)((g_ts_16>>59u)&0x3ULL))<<17u)|(((u32)((g_ts_16>>61u)&0x1ULL))<<20u)|(((u32)((g_ts_16>>62u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>63u)&0x1ULL))<<24u)|(((u32)(g_ts_17&0x7ULL))<<25u)|(((u32)((g_ts_17>>3u)&0x1ULL))<<29u)|(((u32)((g_ts_17>>4u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_17>>5u)&0x1ffULL))|(((u32)((g_ts_17>>14u)&0xffULL))<<10u)|(((u32)((g_ts_17>>22u)&0x3ffULL))<<19u)|(((u32)((g_ts_17>>32u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_17>>34u)&0x1ffULL))|(((u32)((g_ts_17>>43u)&0xfffffULL))<<10u)|(((u32)((g_ts_17>>63u)&0x1ULL))<<31u);g_in_AL14=((u32)(g_ts_18&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r41_outer_8(void){g_in_A16=0xf21c12c4u|(((u32)((g_ts_18>>32u)&0x1ULL))<<1u)|(((u32)((g_ts_18>>33u)&0x1ULL))<<3u)|(((u32)((g_ts_18>>34u)&0x1ULL))<<5u)|(((u32)((g_ts_18>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_18>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_18>>37u)&0x7ULL))<<13u)|(((u32)((g_ts_18>>40u)&0x1ULL))<<17u)|(((u32)((g_ts_18>>41u)&0x1ULL))<<22u)|(((u32)((g_ts_18>>42u)&0x1ULL))<<24u)|(((u32)((g_ts_18>>43u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_18>>44u)&0x3fULL))|(((u32)((g_ts_18>>50u)&0x3ULL))<<7u)|(((u32)((g_ts_18>>52u)&0xffULL))<<10u)|(((u32)((g_ts_18>>60u)&0x1ULL))<<19u)|(((u32)((g_ts_18>>61u)&0x7ULL))<<21u)|(((u32)(g_ts_19&0x1ULL))<<24u)|(((u32)((g_ts_19>>1u)&0x7ULL))<<26u)|(((u32)((g_ts_19>>4u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_19>>6u)&0x3ULL))|(((u32)((g_ts_19>>8u)&0x1ULL))<<3u)|(((u32)((g_ts_19>>9u)&0x3ULL))<<5u)|(((u32)((g_ts_19>>11u)&0x1ULL))<<8u)|(((u32)((g_ts_19>>12u)&0x1ULL))<<11u)|(((u32)((g_ts_19>>13u)&0x3ULL))<<14u)|(((u32)((g_ts_19>>15u)&0x3ULL))<<17u)|(((u32)((g_ts_19>>17u)&0x1ULL))<<20u)|(((u32)((g_ts_19>>18u)&0x1ULL))<<22u)|(((u32)((g_ts_19>>19u)&0xfULL))<<24u)|(((u32)((g_ts_19>>23u)&0x1ULL))<<29u)|(((u32)((g_ts_19>>24u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_19>>25u)&0x1ffULL))|(((u32)((g_ts_19>>34u)&0xffULL))<<10u)|(((u32)((g_ts_19>>42u)&0x3ffULL))<<19u)|(((u32)((g_ts_19>>52u)&0x3ULL))<<30u);g_in_ER14=0x40000200u|((u32)((g_ts_19>>54u)&0x1ffULL))|(((u32)((g_ts_19>>63u)&0x1ULL))<<10u)|(((u32)(g_ts_20&0x7ffffULL))<<11u)|(((u32)((g_ts_20>>19u)&0x1ULL))<<31u);g_in_AL14=((u32)((g_ts_20>>20u)&0xffffffffULL));}
LOCAL_NOINLINE void eq14_leaf_full32(void){
u32 ca1=g_f13_ca1,ca2=g_f13_ca2,ce1=g_f13_ce1,ce2=g_f13_ce2;
u32 mar_b=g_f13_mar_b,mar_x=g_f13_mar_x,mal_b=g_f13_mal_b,mal_x=g_f13_mal_x;
u32 cer_b=g_f13_cer_b,cer_e=g_f13_cer_e,cel_b=g_f13_cel_b,cel_e=g_f13_cel_e,rhs13=g_f13_rhs13;
u32 w13=0x8f387479u;
u32 hit13=0u,win_w13=0u;
#define CHK_F13_STEP(gx) do { \
w13^=(gx);\
u32 mR=mar_b^(mar_x&(ca1-w13));\
u32 mL=mal_b^(mal_x&(ca2-w13));\
u32 cR=cer_b^(cer_e&(ce1-w13));\
u32 cL=cel_b^(cel_e&(ce2-w13));\
u32 eq=(u32)((mR+cL)==(mL+cR+rhs13));\
hit13|=eq;\
win_w13=eq?w13:win_w13;\
}while(0)
CHK_F13_STEP(0x00000000u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
CHK_F13_STEP(0x00440000u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
CHK_F13_STEP(0x00840801u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
CHK_F13_STEP(0x00440000u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
CHK_F13_STEP(0x40800204u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
CHK_F13_STEP(0x00440000u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
CHK_F13_STEP(0x00840801u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
CHK_F13_STEP(0x00440000u);CHK_F13_STEP(0x00000080u);CHK_F13_STEP(0x00020801u);CHK_F13_STEP(0x00000080u);
#undef CHK_F13_STEP
if(hit13&&g_p1_n_f13<P1_CAP_F13&&!g_p1_win_done){
g_p1_n_f13++;
turboshake128_block_1344();
g_surv_f13.AL9=g_out_AL9;g_surv_f13.AR9=g_out_AR9;
g_surv_f13.AL8=g_p1_o.AL8;g_surv_f13.AR8=g_p1_o.AR8;
g_surv_f13.AL7=g_f13_AL7;g_surv_f13.AR7=g_f13_AR7;
g_surv_f13.EL12=g_p1_o.EL12;g_surv_f13.ER12=g_p1_o.ER12;
g_surv_f13.EL11=g_f13_EL11;g_surv_f13.ER11=g_f13_ER11;
g_surv_f13.T1_13_L=g_out_T1_13_L;g_surv_f13.T1_13_R=g_out_T1_13_R;
g_surv_f13.T1_12_L=g_out_T1_12_L;g_surv_f13.T1_12_R=g_out_T1_12_R;
g_surv_f13.T1_11_L=g_p1_o.cEL11-g_p1_o.cAL7;g_surv_f13.T1_11_R=g_p1_o.cER11-g_p1_o.cAR7;
g_surv_f13.T1_10_L=g_f13_T1_10_L;g_surv_f13.T1_10_R=g_f13_T1_10_R;
g_surv_f13.T1_9_Lb=g_out_T1_9_Lb;g_surv_f13.T1_9_Rb=g_out_T1_9_Rb;
g_surv_f13.CE9_Lb=g_out_CE9_Lb;g_surv_f13.CE9_Rb=g_out_CE9_Rb;
g_surv_f13.EL10_b=g_f13_EL10_b;g_surv_f13.ER10_b=g_f13_ER10_b;
g_surv_f13.w14=g_f13_cw14;g_surv_f13.w15=g_f13_cw15;
g_surv_f13.w13=win_w13;g_surv_f13.t4=((u32)(g_ts_0));
if(phase1_close_f13_survivor())g_p1_win_done=1u;
}
}
LOCAL_NOINLINE void eq14_leaf_v10(u32 cw14,u32 cw15){
g_p1_out_eq14++;
u32 EL11=g_p1_o.cEL11-cw15,ER11=g_p1_o.cER11-cw15;
u32 AL7=g_p1_o.cAL7-cw15,AR7=g_p1_o.cAR7-cw15;
u32 EL10_b=g_p1_o.EL10_cL-(g_p1_o.ne13L&EL11),ER10_b=g_p1_o.EL10_cR-(g_p1_o.ne13R&ER11);
u32 T1_10_cL=0u-g_p1_o.bA6L,T1_10_cR=0u-g_p1_o.bA6R;
u32 T1_10_L=T1_10_cL-(g_p1_o.a98xL&AL7),T1_10_R=T1_10_cR-(g_p1_o.a98xR&AR7);
u32 EL10=EL10_b-cw14,ER10=ER10_b-cw14;
u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=g_out_T1_9_Lb-MAJ(g_p1_o.AL8,AL7,AL6),T1_9_R=g_out_T1_9_Rb-MAJ(g_p1_o.AR8,AR7,AR6);
u32 CE9_L=g_out_CE9_Lb-CH(g_p1_o.EL12,EL11,EL10),CE9_R=g_out_CE9_Rb-CH(g_p1_o.ER12,ER11,ER10);
u32 rhs13=((g_p1_o.AR8-g_p1_o.AL8)-(bool_S0_64(AR7)-bool_S0_64(AL7)))
-((g_out_T1_12_R-g_out_T1_12_L)-(bool_S1_64(ER11)-bool_S1_64(EL11))-RING_DW12);
u32 ca1=CE9_R-T1_9_R-RING_DW13,ca2=CE9_L-T1_9_L;
u32 ce1=CE9_R-RING_DW13,ce2=CE9_L;
u32 mar_b=AR7&AR6,mar_x=AR7^AR6;
u32 mal_b=AL7&AL6,mal_x=AL7^AL6;
u32 cer_b=ER11&ER10,cer_e=~ER11;
u32 cel_b=EL11&EL10,cel_e=~EL11;
if(bool_chk_f13_lo11_8pfx(ca1,ca2,ce1,ce2,mar_b,mar_x,mal_b,mal_x,cer_b,cer_e,cel_b,cel_e,rhs13)){
g_p1_out_f13_lo11++;
g_f13_ca1=ca1;g_f13_ca2=ca2;g_f13_ce1=ce1;g_f13_ce2=ce2;
g_f13_mar_b=mar_b;g_f13_mar_x=mar_x;g_f13_mal_b=mal_b;g_f13_mal_x=mal_x;
g_f13_cer_b=cer_b;g_f13_cer_e=cer_e;g_f13_cel_b=cel_b;g_f13_cel_e=cel_e;g_f13_rhs13=rhs13;
g_f13_AL7=AL7;g_f13_AR7=AR7;g_f13_EL11=EL11;g_f13_ER11=ER11;
g_f13_T1_10_L=T1_10_L;g_f13_T1_10_R=T1_10_R;
g_f13_EL10_b=EL10_b;g_f13_ER10_b=ER10_b;g_f13_cw14=cw14;g_f13_cw15=cw15;
eq14_leaf_full32();
}
}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_inc18(u32 x){return(x+1u)&0x3FFFFu;}
ALWAYS_INLINE u32 bool_inc32(u32 x){return x+1u;}
ALWAYS_INLINE u64 bool_inc34(u64 x){return(x+1ULL)&0x3FFFFFFFFULL;}
ALWAYS_INLINE u32 bool_chk_c15(u32 w,u32 qd){return((((w>>10u)^(w>>12u))&1u)^1u)&((qd>>16u)&1u);}
ALWAYS_INLINE u32 xsn_0_00000001(u32 w){return((w>>0u)&1u)?(w^0x00000001u):w;}
ALWAYS_INLINE u32 xsn_0_00200015(u32 w){return((w>>0u)&1u)?(w^0x00200015u):w;}
ALWAYS_INLINE u32 xsn_1_00000002(u32 w){return((w>>1u)&1u)?(w^0x00000002u):w;}
ALWAYS_INLINE u32 xsn_2_00000004(u32 w){return((w>>2u)&1u)?(w^0x00000004u):w;}
ALWAYS_INLINE u32 xsn_3_00000008(u32 w){return((w>>3u)&1u)?(w^0x00000008u):w;}
ALWAYS_INLINE u32 xsn_5_00000020(u32 w){return((w>>5u)&1u)?(w^0x00000020u):w;}
ALWAYS_INLINE u32 xsn_6_00000040(u32 w){return((w>>6u)&1u)?(w^0x00000040u):w;}
ALWAYS_INLINE u32 xsn_6_00811040(u32 w){return((w>>6u)&1u)?(w^0x00811040u):w;}
ALWAYS_INLINE u32 xsn_7_00000080(u32 w){return((w>>7u)&1u)?(w^0x00000080u):w;}
ALWAYS_INLINE u32 xsn_8_20100100(u32 w){return((w>>8u)&1u)?(w^0x20100100u):w;}
ALWAYS_INLINE u32 xsn_9_00000200(u32 w){return((w>>9u)&1u)?(w^0x00000200u):w;}
ALWAYS_INLINE u32 xsn_10_2a000400(u32 w){return((w>>10u)&1u)?(w^0x2a000400u):w;}
ALWAYS_INLINE u32 xsn_10_80084400(u32 w){return((w>>10u)&1u)?(w^0x80084400u):w;}
ALWAYS_INLINE u32 xsn_11_00000800(u32 w){return((w>>11u)&1u)?(w^0x00000800u):w;}
ALWAYS_INLINE u32 xsn_12_00801000(u32 w){return((w>>12u)&1u)?(w^0x00801000u):w;}
ALWAYS_INLINE u32 xsn_13_00002000(u32 w){return((w>>13u)&1u)?(w^0x00002000u):w;}
ALWAYS_INLINE u32 xsn_13_10002000(u32 w){return((w>>13u)&1u)?(w^0x10002000u):w;}
ALWAYS_INLINE u32 xsn_15_00008000(u32 w){return((w>>15u)&1u)?(w^0x00008000u):w;}
ALWAYS_INLINE u32 xsn_16_00010000(u32 w){return((w>>16u)&1u)?(w^0x00010000u):w;}
ALWAYS_INLINE u32 xsn_17_00020000(u32 w){return((w>>17u)&1u)?(w^0x00020000u):w;}
ALWAYS_INLINE u32 xsn_18_00040000(u32 w){return((w>>18u)&1u)?(w^0x00040000u):w;}
ALWAYS_INLINE u32 xsn_19_00080000(u32 w){return((w>>19u)&1u)?(w^0x00080000u):w;}
ALWAYS_INLINE u32 xsn_20_00100000(u32 w){return((w>>20u)&1u)?(w^0x00100000u):w;}
ALWAYS_INLINE u32 xsn_21_00200000(u32 w){return((w>>21u)&1u)?(w^0x00200000u):w;}
ALWAYS_INLINE u32 xsn_22_00400000(u32 w){return((w>>22u)&1u)?(w^0x00400000u):w;}
ALWAYS_INLINE u32 xsn_24_05000000(u32 w){return((w>>24u)&1u)?(w^0x05000000u):w;}
ALWAYS_INLINE u32 xsn_27_88000000(u32 w){return((w>>27u)&1u)?(w^0x88000000u):w;}
ALWAYS_INLINE u32 xsn_28_10000000(u32 w){return((w>>28u)&1u)?(w^0x10000000u):w;}
ALWAYS_INLINE u32 xsn_30_40000000(u32 w){return((w>>30u)&1u)?(w^0x40000000u):w;}
ALWAYS_INLINE u32 xtg_00000001(u32 w){return w^0x00000001u;}
ALWAYS_INLINE u32 xtg_00000002(u32 w){return w^0x00000002u;}
ALWAYS_INLINE u32 xtg_00000004(u32 w){return w^0x00000004u;}
ALWAYS_INLINE u32 xtg_00000008(u32 w){return w^0x00000008u;}
ALWAYS_INLINE u32 xtg_00000020(u32 w){return w^0x00000020u;}
ALWAYS_INLINE u32 xtg_00000040(u32 w){return w^0x00000040u;}
ALWAYS_INLINE u32 xtg_00000080(u32 w){return w^0x00000080u;}
ALWAYS_INLINE u32 xtg_00000200(u32 w){return w^0x00000200u;}
ALWAYS_INLINE u32 xtg_00000300(u32 w){return w^0x00000300u;}
ALWAYS_INLINE u32 xtg_00000800(u32 w){return w^0x00000800u;}
ALWAYS_INLINE u32 xtg_00002000(u32 w){return w^0x00002000u;}
ALWAYS_INLINE u32 xtg_00008000(u32 w){return w^0x00008000u;}
ALWAYS_INLINE u32 xtg_00010000(u32 w){return w^0x00010000u;}
ALWAYS_INLINE u32 xtg_00020000(u32 w){return w^0x00020000u;}
ALWAYS_INLINE u32 xtg_00040000(u32 w){return w^0x00040000u;}
ALWAYS_INLINE u32 xtg_00080000(u32 w){return w^0x00080000u;}
ALWAYS_INLINE u32 xtg_00100000(u32 w){return w^0x00100000u;}
ALWAYS_INLINE u32 xtg_00200000(u32 w){return w^0x00200000u;}
ALWAYS_INLINE u32 xtg_00200015(u32 w){return w^0x00200015u;}
ALWAYS_INLINE u32 xtg_00400000(u32 w){return w^0x00400000u;}
ALWAYS_INLINE u32 xtg_00801000(u32 w){return w^0x00801000u;}
ALWAYS_INLINE u32 xtg_00811040(u32 w){return w^0x00811040u;}
ALWAYS_INLINE u32 xtg_04002920(u32 w){return w^0x04002920u;}
ALWAYS_INLINE u32 xtg_05000000(u32 w){return w^0x05000000u;}
ALWAYS_INLINE u32 xtg_10000000(u32 w){return w^0x10000000u;}
ALWAYS_INLINE u32 xtg_10002000(u32 w){return w^0x10002000u;}
ALWAYS_INLINE u32 xtg_20100100(u32 w){return w^0x20100100u;}
ALWAYS_INLINE u32 xtg_2a000400(u32 w){return w^0x2a000400u;}
ALWAYS_INLINE u32 xtg_40000000(u32 w){return w^0x40000000u;}
ALWAYS_INLINE u32 xtg_80084400(u32 w){return w^0x80084400u;}
ALWAYS_INLINE u32 xtg_88000000(u32 w){return w^0x88000000u;}
ALWAYS_INLINE u32 xtg_88018000(u32 w){return w^0x88018000u;}
ALWAYS_INLINE u32 xr1_4(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>4u)&1u,x0=((o.cEL11>>4u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>4u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>4u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>4u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>4u)&1u)&eL,aeR=((o.ne13R>>4u)&1u)&eR;
u32 x4=((o.EL10_cL>>4u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>4u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>4u)&1u)&aL,xaR=((o.a98xR>>4u)&1u)&aR;
u32 ar8=(o.AR8>>4u)&1u,al8=(o.AL8>>4u)&1u,er12=(o.ER12>>4u)&1u,el12=(o.EL12>>4u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_12(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>12u)&1u,x0=((o.cEL11>>12u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>12u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>12u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>12u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>12u)&1u)&eL,aeR=((o.ne13R>>12u)&1u)&eR;
u32 x4=((o.EL10_cL>>12u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>12u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>12u)&1u)&aL,xaR=((o.a98xR>>12u)&1u)&aR;
u32 ar8=(o.AR8>>12u)&1u,al8=(o.AL8>>12u)&1u,er12=(o.ER12>>12u)&1u,el12=(o.EL12>>12u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_14(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>14u)&1u,x0=((o.cEL11>>14u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>14u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>14u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>14u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>14u)&1u)&eL,aeR=((o.ne13R>>14u)&1u)&eR;
u32 x4=((o.EL10_cL>>14u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>14u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>14u)&1u)&aL,xaR=((o.a98xR>>14u)&1u)&aR;
u32 ar8=(o.AR8>>14u)&1u,al8=(o.AL8>>14u)&1u,er12=(o.ER12>>14u)&1u,el12=(o.EL12>>14u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_15(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>15u)&1u,x0=((o.cEL11>>15u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>15u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>15u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>15u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>15u)&1u)&eL,aeR=((o.ne13R>>15u)&1u)&eR;
u32 x4=((o.EL10_cL>>15u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>15u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>15u)&1u)&aL,xaR=((o.a98xR>>15u)&1u)&aR;
u32 ar8=(o.AR8>>15u)&1u,al8=(o.AL8>>15u)&1u,er12=(o.ER12>>15u)&1u,el12=(o.EL12>>15u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_16(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>16u)&1u,x0=((o.cEL11>>16u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>16u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>16u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>16u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>16u)&1u)&eL,aeR=((o.ne13R>>16u)&1u)&eR;
u32 x4=((o.EL10_cL>>16u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>16u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>16u)&1u)&aL,xaR=((o.a98xR>>16u)&1u)&aR;
u32 ar8=(o.AR8>>16u)&1u,al8=(o.AL8>>16u)&1u,er12=(o.ER12>>16u)&1u,el12=(o.EL12>>16u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_17(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>17u)&1u,x0=((o.cEL11>>17u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>17u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>17u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>17u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>17u)&1u)&eL,aeR=((o.ne13R>>17u)&1u)&eR;
u32 x4=((o.EL10_cL>>17u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>17u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>17u)&1u)&aL,xaR=((o.a98xR>>17u)&1u)&aR;
u32 ar8=(o.AR8>>17u)&1u,al8=(o.AL8>>17u)&1u,er12=(o.ER12>>17u)&1u,el12=(o.EL12>>17u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_21(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>21u)&1u,x0=((o.cEL11>>21u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>21u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>21u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>21u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>21u)&1u)&eL,aeR=((o.ne13R>>21u)&1u)&eR;
u32 x4=((o.EL10_cL>>21u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>21u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>21u)&1u)&aL,xaR=((o.a98xR>>21u)&1u)&aR;
u32 ar8=(o.AR8>>21u)&1u,al8=(o.AL8>>21u)&1u,er12=(o.ER12>>21u)&1u,el12=(o.EL12>>21u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_23(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>23u)&1u,x0=((o.cEL11>>23u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>23u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>23u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>23u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>23u)&1u)&eL,aeR=((o.ne13R>>23u)&1u)&eR;
u32 x4=((o.EL10_cL>>23u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>23u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>23u)&1u)&aL,xaR=((o.a98xR>>23u)&1u)&aR;
u32 ar8=(o.AR8>>23u)&1u,al8=(o.AL8>>23u)&1u,er12=(o.ER12>>23u)&1u,el12=(o.EL12>>23u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_25(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>25u)&1u,x0=((o.cEL11>>25u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>25u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>25u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>25u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>25u)&1u)&eL,aeR=((o.ne13R>>25u)&1u)&eR;
u32 x4=((o.EL10_cL>>25u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>25u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>25u)&1u)&aL,xaR=((o.a98xR>>25u)&1u)&aR;
u32 ar8=(o.AR8>>25u)&1u,al8=(o.AL8>>25u)&1u,er12=(o.ER12>>25u)&1u,el12=(o.EL12>>25u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_26(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>26u)&1u,x0=((o.cEL11>>26u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>26u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>26u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>26u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>26u)&1u)&eL,aeR=((o.ne13R>>26u)&1u)&eR;
u32 x4=((o.EL10_cL>>26u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>26u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>26u)&1u)&aL,xaR=((o.a98xR>>26u)&1u)&aR;
u32 ar8=(o.AR8>>26u)&1u,al8=(o.AL8>>26u)&1u,er12=(o.ER12>>26u)&1u,el12=(o.EL12>>26u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_27(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>27u)&1u,x0=((o.cEL11>>27u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>27u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>27u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>27u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>27u)&1u)&eL,aeR=((o.ne13R>>27u)&1u)&eR;
u32 x4=((o.EL10_cL>>27u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>27u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>27u)&1u)&aL,xaR=((o.a98xR>>27u)&1u)&aR;
u32 ar8=(o.AR8>>27u)&1u,al8=(o.AL8>>27u)&1u,er12=(o.ER12>>27u)&1u,el12=(o.EL12>>27u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_28(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>28u)&1u,x0=((o.cEL11>>28u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>28u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>28u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>28u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>28u)&1u)&eL,aeR=((o.ne13R>>28u)&1u)&eR;
u32 x4=((o.EL10_cL>>28u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>28u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>28u)&1u)&aL,xaR=((o.a98xR>>28u)&1u)&aR;
u32 ar8=(o.AR8>>28u)&1u,al8=(o.AL8>>28u)&1u,er12=(o.ER12>>28u)&1u,el12=(o.EL12>>28u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_29(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>29u)&1u,x0=((o.cEL11>>29u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>29u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>29u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>29u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>29u)&1u)&eL,aeR=((o.ne13R>>29u)&1u)&eR;
u32 x4=((o.EL10_cL>>29u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>29u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>29u)&1u)&aL,xaR=((o.a98xR>>29u)&1u)&aR;
u32 ar8=(o.AR8>>29u)&1u,al8=(o.AL8>>29u)&1u,er12=(o.ER12>>29u)&1u,el12=(o.EL12>>29u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr1_31(r41v5_outer_t o,u32 cs,u32 w15){
u32 u=(w15>>31u)&1u,x0=((o.cEL11>>31u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>31u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>31u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>31u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne13L>>31u)&1u)&eL,aeR=((o.ne13R>>31u)&1u)&eR;
u32 x4=((o.EL10_cL>>31u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>31u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a98xL>>31u)&1u)&aL,xaR=((o.a98xR>>31u)&1u)&aR;
u32 ar8=(o.AR8>>31u)&1u,al8=(o.AL8>>31u)&1u,er12=(o.ER12>>31u)&1u,el12=(o.EL12>>31u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar8&aR)<<6u)|((ar8^aR)<<7u)|((al8&aL)<<8u)|((al8^aL)<<9u)|((er12&eR)<<10u)|((el12&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_0(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>0u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>0u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>0u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>0u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>0u)&1u,nR=(o.ne13R>>0u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>0u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>0u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>0u)&1u,axR=(o.a98xR>>0u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>0u)&1u,al8=(o.AL8>>0u)&1u,er12=(o.ER12>>0u)&1u,el12=(o.EL12>>0u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_1(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>1u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>1u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>1u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>1u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>1u)&1u,nR=(o.ne13R>>1u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>1u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>1u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>1u)&1u,axR=(o.a98xR>>1u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>1u)&1u,al8=(o.AL8>>1u)&1u,er12=(o.ER12>>1u)&1u,el12=(o.EL12>>1u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_2(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>2u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>2u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>2u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>2u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>2u)&1u,nR=(o.ne13R>>2u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>2u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>2u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>2u)&1u,axR=(o.a98xR>>2u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>2u)&1u,al8=(o.AL8>>2u)&1u,er12=(o.ER12>>2u)&1u,el12=(o.EL12>>2u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_3(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>3u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>3u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>3u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>3u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>3u)&1u,nR=(o.ne13R>>3u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>3u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>3u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>3u)&1u,axR=(o.a98xR>>3u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>3u)&1u,al8=(o.AL8>>3u)&1u,er12=(o.ER12>>3u)&1u,el12=(o.EL12>>3u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_5(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>5u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>5u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>5u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>5u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>5u)&1u,nR=(o.ne13R>>5u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>5u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>5u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>5u)&1u,axR=(o.a98xR>>5u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>5u)&1u,al8=(o.AL8>>5u)&1u,er12=(o.ER12>>5u)&1u,el12=(o.EL12>>5u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_6(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>6u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>6u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>6u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>6u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>6u)&1u,nR=(o.ne13R>>6u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>6u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>6u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>6u)&1u,axR=(o.a98xR>>6u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>6u)&1u,al8=(o.AL8>>6u)&1u,er12=(o.ER12>>6u)&1u,el12=(o.EL12>>6u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_7(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>7u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>7u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>7u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>7u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>7u)&1u,nR=(o.ne13R>>7u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>7u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>7u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>7u)&1u,axR=(o.a98xR>>7u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>7u)&1u,al8=(o.AL8>>7u)&1u,er12=(o.ER12>>7u)&1u,el12=(o.EL12>>7u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_8(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>8u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>8u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>8u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>8u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>8u)&1u,nR=(o.ne13R>>8u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>8u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>8u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>8u)&1u,axR=(o.a98xR>>8u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>8u)&1u,al8=(o.AL8>>8u)&1u,er12=(o.ER12>>8u)&1u,el12=(o.EL12>>8u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_9(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>9u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>9u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>9u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>9u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>9u)&1u,nR=(o.ne13R>>9u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>9u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>9u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>9u)&1u,axR=(o.a98xR>>9u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>9u)&1u,al8=(o.AL8>>9u)&1u,er12=(o.ER12>>9u)&1u,el12=(o.EL12>>9u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_10(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>10u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>10u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>10u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>10u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>10u)&1u,nR=(o.ne13R>>10u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>10u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>10u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>10u)&1u,axR=(o.a98xR>>10u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>10u)&1u,al8=(o.AL8>>10u)&1u,er12=(o.ER12>>10u)&1u,el12=(o.EL12>>10u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_11(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>11u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>11u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>11u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>11u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>11u)&1u,nR=(o.ne13R>>11u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>11u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>11u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>11u)&1u,axR=(o.a98xR>>11u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>11u)&1u,al8=(o.AL8>>11u)&1u,er12=(o.ER12>>11u)&1u,el12=(o.EL12>>11u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_13(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>13u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>13u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>13u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>13u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>13u)&1u,nR=(o.ne13R>>13u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>13u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>13u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>13u)&1u,axR=(o.a98xR>>13u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>13u)&1u,al8=(o.AL8>>13u)&1u,er12=(o.ER12>>13u)&1u,el12=(o.EL12>>13u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_15(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>15u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>15u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>15u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>15u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>15u)&1u,nR=(o.ne13R>>15u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>15u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>15u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>15u)&1u,axR=(o.a98xR>>15u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>15u)&1u,al8=(o.AL8>>15u)&1u,er12=(o.ER12>>15u)&1u,el12=(o.EL12>>15u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_18(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>18u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>18u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>18u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>18u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>18u)&1u,nR=(o.ne13R>>18u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>18u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>18u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>18u)&1u,axR=(o.a98xR>>18u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>18u)&1u,al8=(o.AL8>>18u)&1u,er12=(o.ER12>>18u)&1u,el12=(o.EL12>>18u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_19(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>19u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>19u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>19u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>19u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>19u)&1u,nR=(o.ne13R>>19u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>19u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>19u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>19u)&1u,axR=(o.a98xR>>19u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>19u)&1u,al8=(o.AL8>>19u)&1u,er12=(o.ER12>>19u)&1u,el12=(o.EL12>>19u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_20(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>20u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>20u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>20u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>20u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>20u)&1u,nR=(o.ne13R>>20u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>20u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>20u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>20u)&1u,axR=(o.a98xR>>20u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>20u)&1u,al8=(o.AL8>>20u)&1u,er12=(o.ER12>>20u)&1u,el12=(o.EL12>>20u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_22(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>22u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>22u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>22u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>22u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>22u)&1u,nR=(o.ne13R>>22u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>22u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>22u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>22u)&1u,axR=(o.a98xR>>22u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>22u)&1u,al8=(o.AL8>>22u)&1u,er12=(o.ER12>>22u)&1u,el12=(o.EL12>>22u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_24(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>24u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>24u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>24u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>24u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>24u)&1u,nR=(o.ne13R>>24u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>24u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>24u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>24u)&1u,axR=(o.a98xR>>24u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>24u)&1u,al8=(o.AL8>>24u)&1u,er12=(o.ER12>>24u)&1u,el12=(o.EL12>>24u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xr2_30(r41v5_outer_t o,u32 cs){
u32 x0=((o.cEL11>>30u)&1u)^((cs>>0u)&1u),x1=((o.cER11>>30u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL7>>30u)&1u)^((cs>>2u)&1u),x3=((o.cAR7>>30u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne13L>>30u)&1u,nR=(o.ne13R>>30u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL10_cL>>30u)&1u)^((cs>>4u)&1u),x5=((o.EL10_cR>>30u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a98xL>>30u)&1u,axR=(o.a98xR>>30u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar8=(o.AR8>>30u)&1u,al8=(o.AL8>>30u)&1u,er12=(o.ER12>>30u)&1u,el12=(o.EL12>>30u)&1u,mRx0=ar8^x3,mLx0=al8^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar8&x3)<<6u)|(mRx0<<7u)|((al8&x2)<<8u)|(mLx0<<9u)|((er12&x1)<<10u)|((el12&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar8&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al8&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er12&(x1^1u))<<10u)|((el12&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 xqc_0(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>0u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>0u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>0u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>0u)&1u)^((o.EL12>>0u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_0(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>0u)&1u,el12=(o.EL12>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_1(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>1u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>1u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>1u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>1u)&1u)^((o.EL12>>1u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_1(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>1u)&1u,el12=(o.EL12>>1u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_2(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>2u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>2u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>2u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>2u)&1u)^((o.EL12>>2u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_2(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>2u)&1u,el12=(o.EL12>>2u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_3(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>3u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>3u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>3u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>3u)&1u)^((o.EL12>>3u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_3(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>3u)&1u,el12=(o.EL12>>3u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_5(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>5u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>5u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>5u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>5u)&1u)^((o.EL12>>5u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_5(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>5u)&1u,el12=(o.EL12>>5u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_6(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>6u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>6u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>6u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>6u)&1u)^((o.EL12>>6u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_6(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>6u)&1u,el12=(o.EL12>>6u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_8(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>8u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>8u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>8u)&1u)^((o.EL12>>8u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_8(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>8u)&1u,el12=(o.EL12>>8u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_10(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>10u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>10u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>10u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>10u)&1u)^((o.EL12>>10u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_10(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>10u)&1u,el12=(o.EL12>>10u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xqc_13(r41v5_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA6L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>13u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>13u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER12>>13u)&1u)^((o.EL12>>13u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 xpq_13(r41v5_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>13u)&1u,el12=(o.EL12>>13u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_7(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>7u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>7u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>7u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>7u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_7(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>7u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>7u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_8(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>8u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>8u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>8u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_8(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>8u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>8u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_9(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>9u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>9u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>9u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>9u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_9(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>9u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>9u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_11(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>11u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>11u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>11u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>11u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_11(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>11u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>11u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_13(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>13u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>13u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>13u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_13(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>13u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>13u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_15(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>15u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>15u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>15u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>15u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_15(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>15u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>15u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_18(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>18u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>18u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>18u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>18u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_18(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>18u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>18u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_19(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>19u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>19u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>19u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>19u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_19(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>19u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>19u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_20(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>20u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>20u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>20u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>20u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_20(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>20u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>20u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_22(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>22u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>22u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>22u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>22u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_22(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>22u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>22u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_24(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>24u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>24u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>24u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>24u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_24(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>24u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>24u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpc_30(r41v5_outer_t o,u32 cs,u32 w14){
u32 u=(w14>>30u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA6L>>30u)&1u)^((cs>>8u)&1u),k8R=((o.bA6R>>30u)&1u)^((cs>>10u)&1u),k_rhs=((cs>>12u)&1u)^((o.rhs14>>30u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 x1p_30(r41v5_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u),majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>30u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>30u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_4(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>4u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>4u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>4u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>4u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>4u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>4u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_14(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>14u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>14u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>14u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>14u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>14u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>14u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_15(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>15u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>15u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>15u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>15u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>15u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>15u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_16(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>16u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>16u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>16u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>16u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>16u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_23(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>23u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>23u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>23u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>23u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>23u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>23u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_25(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>25u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>25u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>25u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>25u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>25u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>25u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_26(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>26u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>26u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>26u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>26u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>26u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>26u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_27(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>27u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>27u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>27u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>27u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>27u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_29(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>29u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>29u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>29u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>29u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>29u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>29u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 x1c_31(r41v5_outer_t o,u32 cs,u32 p,u32 w14){
u32 u=(w14>>31u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA6L>>31u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>31u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER12>>31u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL12>>31u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs14>>31u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpd_12(r41v5_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA6L>>12u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>12u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>12u)&1u,el12=(o.EL12>>12u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs14>>12u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er12^el12));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpd_15(r41v5_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA6L>>15u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>15u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>15u)&1u,el12=(o.EL12>>15u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs14>>15u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er12^el12));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpd_16(r41v5_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA6L>>16u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>16u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>16u)&1u,el12=(o.EL12>>16u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs14>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er12^el12));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpd_17(r41v5_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA6L>>17u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>17u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>17u)&1u,el12=(o.EL12>>17u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs14>>17u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er12^el12));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpd_21(r41v5_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA6L>>21u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>21u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>21u)&1u,el12=(o.EL12>>21u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs14>>21u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er12^el12));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpd_27(r41v5_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA6L>>27u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>27u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>27u)&1u,el12=(o.EL12>>27u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs14>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er12^el12));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xpd_28(r41v5_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA6L>>28u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA6R>>28u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er12=(o.ER12>>28u)&1u,el12=(o.EL12>>28u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er12^1u)&x7),chL=((p>>11u)&1u)^((el12^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs14>>28u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er12^el12));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er12^1u))<<6u)|((chL^(el12^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 xsl_0(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>0u)&1u,u14=(w14>>0u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>0u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>0u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_1(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>1u)&1u,u14=(w14>>1u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>1u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>1u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_2(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>2u)&1u,u14=(w14>>2u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>2u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>2u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_3(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>3u)&1u,u14=(w14>>3u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>3u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>3u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_4(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>4u)&1u,u14=(w14>>4u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>4u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>4u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_5(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>5u)&1u,u14=(w14>>5u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>5u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>5u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_6(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>6u)&1u,u14=(w14>>6u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>6u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>6u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_7(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>7u)&1u,u14=(w14>>7u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>7u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>7u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_8(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>8u)&1u,u14=(w14>>8u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>8u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>8u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_9(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>9u)&1u,u14=(w14>>9u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>9u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>9u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_10(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>10u)&1u,u14=(w14>>10u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>10u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>10u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_11(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>11u)&1u,u14=(w14>>11u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>11u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>11u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_12(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>12u)&1u,u14=(w14>>12u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>12u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>12u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_13(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>13u)&1u,u14=(w14>>13u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>13u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>13u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_14(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>14u)&1u,u14=(w14>>14u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>14u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>14u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_15(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>15u)&1u,u14=(w14>>15u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>15u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>15u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_16(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>16u)&1u,u14=(w14>>16u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>16u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>16u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_17(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>17u)&1u,u14=(w14>>17u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>17u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>17u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_18(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>18u)&1u,u14=(w14>>18u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>18u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>18u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_19(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>19u)&1u,u14=(w14>>19u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>19u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>19u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_20(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>20u)&1u,u14=(w14>>20u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>20u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>20u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_21(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>21u)&1u,u14=(w14>>21u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>21u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>21u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_22(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>22u)&1u,u14=(w14>>22u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>22u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>22u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_23(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>23u)&1u,u14=(w14>>23u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>23u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>23u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_24(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>24u)&1u,u14=(w14>>24u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>24u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>24u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_25(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>25u)&1u,u14=(w14>>25u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>25u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>25u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_26(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>26u)&1u,u14=(w14>>26u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>26u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>26u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_27(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>27u)&1u,u14=(w14>>27u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>27u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>27u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_28(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>28u)&1u,u14=(w14>>28u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>28u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>28u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_29(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>29u)&1u,u14=(w14>>29u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>29u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>29u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
ALWAYS_INLINE u32 xsl_30(r41v5_outer_t o,u32 cm,u32 cx,u32 w14,u32 w15){
u32 u15=(w15>>30u)&1u,u14=(w14>>30u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u15),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u15),b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u15),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u15);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u14,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u14,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA6L>>30u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA6R>>30u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 mR=(cm>>25u)&1u,nmL=((cm>>26u)&1u)^1u,ncR=((cm>>27u)&1u)^1u,cL=(cm>>28u)&1u,c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u;
u32 x0=mR^cL,s0_=x0^nmL,c0_=(mR&cL)|(x0&nmL),ka=(s0_|ncR)|c0,kl=(s0_&ncR)&c0,km=ka^kl,u2=c2|kl,x1=c0_^km,nc0=x1^c1,k1=(c0_&km)|(x1&c1);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|((u2^k1)<<13u)|((u2&k1)<<14u);}
LOCAL_NOINLINE void dfs_D1_b30(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_30(g_p1_o,cs),pc=xpc_30(g_p1_o,cs,w14);
u32 c15=xsn_30_40000000(w15),br=0u;
do{u32 q0=x1p_30(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_30(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_31(g_p1_o,ncs,c15);u32 _eq=x1c_31(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
eq14_leaf_v10(w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_40000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b28(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_28(g_p1_o,cs,w15),qd=xpd_28(g_p1_o,cs,p);
u32 c14=xsn_28_10000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_28(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_29(g_p1_o,ncs,w15);u32 _eq=x1c_29(g_p1_o,ncs,_ep,c14);
if((_eq>>8u)&1u){
u32 _cs29=xsl_29(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),c14,w15);
dfs_D1_b30(_cs29,c14,w15);
}}
}
qd=bool_adv_q(qd);c14=xtg_10000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b24(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_24(g_p1_o,cs),pc=xpc_24(g_p1_o,cs,w14);
u32 c15=xsn_24_05000000(w15),br=0u;
do{u32 q0=x1p_24(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_24(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_25(g_p1_o,ncs,c15);u32 _eq=x1c_25(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs25=xsl_25(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_26(g_p1_o,_cs25,c15);u32 _eq=x1c_26(g_p1_o,_cs25,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs26=xsl_26(g_p1_o,bool_pack_mid(_cs25,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_27(g_p1_o,_cs26,c15);u32 _eq=x1c_27(g_p1_o,_cs26,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs27=xsl_27(g_p1_o,bool_pack_mid(_cs26,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_D1_b28(_cs27,w14,c15);
}}
}}
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_05000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b22(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_22(g_p1_o,cs),pc=xpc_22(g_p1_o,cs,w14);
u32 c15=xsn_22_00400000(w15),br=0u;
do{u32 q0=x1p_22(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_22(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_23(g_p1_o,ncs,c15);u32 _eq=x1c_23(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs23=xsl_23(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_D1_b24(_cs23,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_00400000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b21(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_21(g_p1_o,cs,w15),qd=xpd_21(g_p1_o,cs,p);
u32 c14=xsn_21_00200000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_21(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_D1_b22(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00200000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b20(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_20(g_p1_o,cs),pc=xpc_20(g_p1_o,cs,w14);
u32 c15=xsn_20_00100000(w15),br=0u;
do{u32 q0=x1p_20(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_20(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D1_b21(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00100000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b19(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_19(g_p1_o,cs),pc=xpc_19(g_p1_o,cs,w14);
u32 c15=xsn_19_00080000(w15),br=0u;
do{u32 q0=x1p_19(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_19(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D1_b20(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00080000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b18(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_18(g_p1_o,cs),pc=xpc_18(g_p1_o,cs,w14);
u32 c15=xsn_18_00040000(w15),br=0u;
do{u32 q0=x1p_18(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_18(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D1_b19(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00040000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b17(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_17(g_p1_o,cs,w15),qd=xpd_17(g_p1_o,cs,p);
u32 c14=xsn_17_00020000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_17(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_D1_b18(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00020000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D1_b15(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_15(g_p1_o,cs),pc=xpc_15(g_p1_o,cs,w14);
u32 c15=xsn_15_00008000(w15),br=0u;
do{u32 q0=x1p_15(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_15(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_16(g_p1_o,ncs,c15);u32 _eq=x1c_16(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs16=xsl_16(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_D1_b17(_cs16,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_00008000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b30(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_30(g_p1_o,cs),pc=xpc_30(g_p1_o,cs,w14);
u32 c15=xsn_30_40000000(w15),br=0u;
do{u32 q0=x1p_30(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_30(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_31(g_p1_o,ncs,c15);u32 _eq=x1c_31(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
eq14_leaf_v10(w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_40000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b28(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_28(g_p1_o,cs,w15),qd=xpd_28(g_p1_o,cs,p);
u32 c14=xsn_28_10000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_28(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_29(g_p1_o,ncs,w15);u32 _eq=x1c_29(g_p1_o,ncs,_ep,c14);
if((_eq>>8u)&1u){
u32 _cs29=xsl_29(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),c14,w15);
dfs_D0_b30(_cs29,c14,w15);
}}
}
qd=bool_adv_q(qd);c14=xtg_10000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b27(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_27(g_p1_o,cs,w15),qd=xpd_27(g_p1_o,cs,p);
u32 c14=xsn_27_88000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_27(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_D0_b28(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_88000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b24(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_24(g_p1_o,cs),pc=xpc_24(g_p1_o,cs,w14);
u32 c15=xsn_24_05000000(w15),br=0u;
do{u32 q0=x1p_24(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_24(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_25(g_p1_o,ncs,c15);u32 _eq=x1c_25(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs25=xsl_25(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_26(g_p1_o,_cs25,c15);u32 _eq=x1c_26(g_p1_o,_cs25,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs26=xsl_26(g_p1_o,bool_pack_mid(_cs25,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_D0_b27(_cs26,w14,c15);
}}
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_05000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b22(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_22(g_p1_o,cs),pc=xpc_22(g_p1_o,cs,w14);
u32 c15=xsn_22_00400000(w15),br=0u;
do{u32 q0=x1p_22(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_22(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_23(g_p1_o,ncs,c15);u32 _eq=x1c_23(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs23=xsl_23(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_D0_b24(_cs23,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_00400000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b21(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_21(g_p1_o,cs,w15),qd=xpd_21(g_p1_o,cs,p);
u32 c14=xsn_21_00200000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_21(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_D0_b22(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00200000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b20(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_20(g_p1_o,cs),pc=xpc_20(g_p1_o,cs,w14);
u32 c15=xsn_20_00100000(w15),br=0u;
do{u32 q0=x1p_20(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_20(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D0_b21(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00100000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b19(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_19(g_p1_o,cs),pc=xpc_19(g_p1_o,cs,w14);
u32 c15=xsn_19_00080000(w15),br=0u;
do{u32 q0=x1p_19(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_19(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D0_b20(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00080000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b18(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_18(g_p1_o,cs),pc=xpc_18(g_p1_o,cs,w14);
u32 c15=xsn_18_00040000(w15),br=0u;
do{u32 q0=x1p_18(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_18(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D0_b19(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00040000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b17(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_17(g_p1_o,cs,w15),qd=xpd_17(g_p1_o,cs,p);
u32 c14=xsn_17_00020000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_17(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_D0_b18(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00020000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b16(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_16(g_p1_o,cs,w15),qd=xpd_16(g_p1_o,cs,p);
u32 c14=xsn_16_00010000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_16(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_D0_b17(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00010000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D0_b15(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_15(g_p1_o,cs),pc=xpc_15(g_p1_o,cs,w14);
u32 c15=xsn_15_00008000(w15),br=0u;
do{u32 q0=x1p_15(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_15(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D0_b16(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00008000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D_split_b15(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_15(g_p1_o,cs,w15),qd=xpd_15(g_p1_o,cs,p);
if(bool_chk_c15(w14,qd)){u32 w14_0=xtg_88018000(w14),ncs=xsl_15(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),w14_0,w15);
dfs_D1_b15(ncs,xtg_88018000(w14),w15);
}
qd=bool_adv_q(qd);
if((qd>>16u)&1u){u32 ncs=xsl_15(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),w14,w15);
dfs_D0_b15(ncs,w14,w15);
}}
LOCAL_NOINLINE void dfs_D_b13(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_13(g_p1_o,cs),pc=xpc_13(g_p1_o,cs,w14);
u32 c15=xsn_13_10002000(w15),br=0u;
do{u32 q0=x1p_13(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_13(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_14(g_p1_o,ncs,c15);u32 _eq=x1c_14(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs14=xsl_14(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_D_split_b15(_cs14,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_10002000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D_b12(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_12(g_p1_o,cs,w15),qd=xpd_12(g_p1_o,cs,p);
u32 c14=xsn_12_00801000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_12(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_D_b13(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00801000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D_b11(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_11(g_p1_o,cs),pc=xpc_11(g_p1_o,cs,w14);
u32 c15=xsn_11_00000800(w15),br=0u;
do{u32 q0=x1p_11(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_11(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D_b12(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000800(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_D_b10(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_10(g_p1_o,cs),qc=xqc_10(g_p1_o,cs,pd);
u32 c15=xsn_10_80084400(w15),a14=xsn_10_2a000400(w14),b1=0u;
do{u32 qd=xpq_10(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_10(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_D_b11(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_2a000400(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_80084400(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_D_b9(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_9(g_p1_o,cs),pc=xpc_9(g_p1_o,cs,w14);
u32 c15=xsn_9_00000200(w15),br=0u;
do{u32 q0=x1p_9(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_9(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_D_b10(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000200(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b30(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_30(g_p1_o,cs),pc=xpc_30(g_p1_o,cs,w14);
u32 c15=xsn_30_40000000(w15),br=0u;
do{u32 q0=x1p_30(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_30(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_31(g_p1_o,ncs,c15);u32 _eq=x1c_31(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
eq14_leaf_v10(w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_40000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b28(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_28(g_p1_o,cs,w15),qd=xpd_28(g_p1_o,cs,p);
u32 c14=xsn_28_10000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_28(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_29(g_p1_o,ncs,w15);u32 _eq=x1c_29(g_p1_o,ncs,_ep,c14);
if((_eq>>8u)&1u){
u32 _cs29=xsl_29(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),c14,w15);
dfs_B1_b30(_cs29,c14,w15);
}}
}
qd=bool_adv_q(qd);c14=xtg_10000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b24(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_24(g_p1_o,cs),pc=xpc_24(g_p1_o,cs,w14);
u32 c15=xsn_24_05000000(w15),br=0u;
do{u32 q0=x1p_24(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_24(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_25(g_p1_o,ncs,c15);u32 _eq=x1c_25(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs25=xsl_25(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_26(g_p1_o,_cs25,c15);u32 _eq=x1c_26(g_p1_o,_cs25,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs26=xsl_26(g_p1_o,bool_pack_mid(_cs25,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_27(g_p1_o,_cs26,c15);u32 _eq=x1c_27(g_p1_o,_cs26,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs27=xsl_27(g_p1_o,bool_pack_mid(_cs26,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_B1_b28(_cs27,w14,c15);
}}
}}
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_05000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b22(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_22(g_p1_o,cs),pc=xpc_22(g_p1_o,cs,w14);
u32 c15=xsn_22_00400000(w15),br=0u;
do{u32 q0=x1p_22(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_22(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_23(g_p1_o,ncs,c15);u32 _eq=x1c_23(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs23=xsl_23(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_B1_b24(_cs23,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_00400000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b21(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_21(g_p1_o,cs,w15),qd=xpd_21(g_p1_o,cs,p);
u32 c14=xsn_21_00200000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_21(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_B1_b22(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00200000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b20(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_20(g_p1_o,cs),pc=xpc_20(g_p1_o,cs,w14);
u32 c15=xsn_20_00100000(w15),br=0u;
do{u32 q0=x1p_20(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_20(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B1_b21(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00100000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b19(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_19(g_p1_o,cs),pc=xpc_19(g_p1_o,cs,w14);
u32 c15=xsn_19_00080000(w15),br=0u;
do{u32 q0=x1p_19(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_19(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B1_b20(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00080000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b18(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_18(g_p1_o,cs),pc=xpc_18(g_p1_o,cs,w14);
u32 c15=xsn_18_00040000(w15),br=0u;
do{u32 q0=x1p_18(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_18(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B1_b19(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00040000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b17(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_17(g_p1_o,cs,w15),qd=xpd_17(g_p1_o,cs,p);
u32 c14=xsn_17_00020000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_17(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_B1_b18(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00020000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B1_b15(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_15(g_p1_o,cs),pc=xpc_15(g_p1_o,cs,w14);
u32 c15=xsn_15_00008000(w15),br=0u;
do{u32 q0=x1p_15(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_15(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_16(g_p1_o,ncs,c15);u32 _eq=x1c_16(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs16=xsl_16(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_B1_b17(_cs16,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_00008000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b30(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_30(g_p1_o,cs),pc=xpc_30(g_p1_o,cs,w14);
u32 c15=xsn_30_40000000(w15),br=0u;
do{u32 q0=x1p_30(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_30(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_31(g_p1_o,ncs,c15);u32 _eq=x1c_31(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
eq14_leaf_v10(w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_40000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b28(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_28(g_p1_o,cs,w15),qd=xpd_28(g_p1_o,cs,p);
u32 c14=xsn_28_10000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_28(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_29(g_p1_o,ncs,w15);u32 _eq=x1c_29(g_p1_o,ncs,_ep,c14);
if((_eq>>8u)&1u){
u32 _cs29=xsl_29(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),c14,w15);
dfs_B0_b30(_cs29,c14,w15);
}}
}
qd=bool_adv_q(qd);c14=xtg_10000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b27(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_27(g_p1_o,cs,w15),qd=xpd_27(g_p1_o,cs,p);
u32 c14=xsn_27_88000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_27(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_B0_b28(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_88000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b24(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_24(g_p1_o,cs),pc=xpc_24(g_p1_o,cs,w14);
u32 c15=xsn_24_05000000(w15),br=0u;
do{u32 q0=x1p_24(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_24(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_25(g_p1_o,ncs,c15);u32 _eq=x1c_25(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs25=xsl_25(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_26(g_p1_o,_cs25,c15);u32 _eq=x1c_26(g_p1_o,_cs25,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs26=xsl_26(g_p1_o,bool_pack_mid(_cs25,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_B0_b27(_cs26,w14,c15);
}}
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_05000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b22(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_22(g_p1_o,cs),pc=xpc_22(g_p1_o,cs,w14);
u32 c15=xsn_22_00400000(w15),br=0u;
do{u32 q0=x1p_22(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_22(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_23(g_p1_o,ncs,c15);u32 _eq=x1c_23(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs23=xsl_23(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_B0_b24(_cs23,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_00400000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b21(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_21(g_p1_o,cs,w15),qd=xpd_21(g_p1_o,cs,p);
u32 c14=xsn_21_00200000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_21(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_B0_b22(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00200000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b20(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_20(g_p1_o,cs),pc=xpc_20(g_p1_o,cs,w14);
u32 c15=xsn_20_00100000(w15),br=0u;
do{u32 q0=x1p_20(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_20(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B0_b21(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00100000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b19(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_19(g_p1_o,cs),pc=xpc_19(g_p1_o,cs,w14);
u32 c15=xsn_19_00080000(w15),br=0u;
do{u32 q0=x1p_19(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_19(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B0_b20(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00080000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b18(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_18(g_p1_o,cs),pc=xpc_18(g_p1_o,cs,w14);
u32 c15=xsn_18_00040000(w15),br=0u;
do{u32 q0=x1p_18(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_18(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B0_b19(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00040000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b17(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_17(g_p1_o,cs,w15),qd=xpd_17(g_p1_o,cs,p);
u32 c14=xsn_17_00020000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_17(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_B0_b18(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00020000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b16(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_16(g_p1_o,cs,w15),qd=xpd_16(g_p1_o,cs,p);
u32 c14=xsn_16_00010000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_16(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_B0_b17(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00010000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B0_b15(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_15(g_p1_o,cs),pc=xpc_15(g_p1_o,cs,w14);
u32 c15=xsn_15_00008000(w15),br=0u;
do{u32 q0=x1p_15(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_15(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B0_b16(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00008000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B_split_b15(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_15(g_p1_o,cs,w15),qd=xpd_15(g_p1_o,cs,p);
if(bool_chk_c15(w14,qd)){u32 w14_0=xtg_88018000(w14),ncs=xsl_15(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),w14_0,w15);
dfs_B1_b15(ncs,xtg_88018000(w14),w15);
}
qd=bool_adv_q(qd);
if((qd>>16u)&1u){u32 ncs=xsl_15(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),w14,w15);
dfs_B0_b15(ncs,w14,w15);
}}
LOCAL_NOINLINE void dfs_B_b13(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_13(g_p1_o,cs),qc=xqc_13(g_p1_o,cs,pd);
u32 c15=xsn_13_10002000(w15),a14=xsn_13_00002000(w14),b1=0u;
do{u32 qd=xpq_13(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_13(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_14(g_p1_o,ncs,c15);u32 _eq=x1c_14(g_p1_o,ncs,_ep,c14);
if((_eq>>8u)&1u){
u32 _cs14=xsl_14(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),c14,c15);
dfs_B_split_b15(_cs14,c14,c15);
}}
}
qd=bool_adv_q(qd);c14=xtg_00002000(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_10002000(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_B_b12(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_12(g_p1_o,cs,w15),qd=xpd_12(g_p1_o,cs,p);
u32 c14=xsn_12_00801000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_12(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_B_b13(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00801000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B_b11(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_11(g_p1_o,cs),pc=xpc_11(g_p1_o,cs,w14);
u32 c15=xsn_11_00000800(w15),br=0u;
do{u32 q0=x1p_11(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_11(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B_b12(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000800(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_B_b10(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_10(g_p1_o,cs),qc=xqc_10(g_p1_o,cs,pd);
u32 c15=xsn_10_80084400(w15),a14=xsn_10_2a000400(w14),b1=0u;
do{u32 qd=xpq_10(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_10(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_B_b11(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_2a000400(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_80084400(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_B_b9(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_9(g_p1_o,cs),pc=xpc_9(g_p1_o,cs,w14);
u32 c15=xsn_9_00000200(w15),br=0u;
do{u32 q0=x1p_9(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_9(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_B_b10(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000200(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_split_b8(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_8(g_p1_o,cs),qc=xqc_8(g_p1_o,cs,pd);
u32 c15=xsn_8_20100100(w15),b1=0u;
do{u32 qd=xpq_8(g_p1_o,cs,pd,qc);
if((qd>>16u)&1u){u32 ncs=xsl_8(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),w14,c15);
dfs_B_b9(ncs,w14,c15);
}
qd=bool_adv_q(qd);
if((qd>>16u)&1u){u32 ncs=xsl_8(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),xtg_00000300(w14),c15);
dfs_D_b9(ncs,xtg_00000300(w14),c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_20100100(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_S_b7(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_7(g_p1_o,cs),pc=xpc_7(g_p1_o,cs,w14);
u32 c15=xsn_7_00000080(w15),br=0u;
do{u32 q0=x1p_7(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_7(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_split_b8(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000080(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_S_b6(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_6(g_p1_o,cs),qc=xqc_6(g_p1_o,cs,pd);
u32 c15=xsn_6_00811040(w15),a14=xsn_6_00000040(w14),b1=0u;
do{u32 qd=xpq_6(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_6(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_S_b7(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_00000040(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_00811040(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_A_b30(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_30(g_p1_o,cs),pc=xpc_30(g_p1_o,cs,w14);
u32 c15=xsn_30_40000000(w15),br=0u;
do{u32 q0=x1p_30(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_30(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_31(g_p1_o,ncs,c15);u32 _eq=x1c_31(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
eq14_leaf_v10(w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_40000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b28(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_28(g_p1_o,cs,w15),qd=xpd_28(g_p1_o,cs,p);
u32 c14=xsn_28_10000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_28(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_29(g_p1_o,ncs,w15);u32 _eq=x1c_29(g_p1_o,ncs,_ep,c14);
if((_eq>>8u)&1u){
u32 _cs29=xsl_29(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),c14,w15);
dfs_A_b30(_cs29,c14,w15);
}}
}
qd=bool_adv_q(qd);c14=xtg_10000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b27(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_27(g_p1_o,cs,w15),qd=xpd_27(g_p1_o,cs,p);
u32 c14=xsn_27_88000000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_27(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_A_b28(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_88000000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b24(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_24(g_p1_o,cs),pc=xpc_24(g_p1_o,cs,w14);
u32 c15=xsn_24_05000000(w15),br=0u;
do{u32 q0=x1p_24(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_24(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_25(g_p1_o,ncs,c15);u32 _eq=x1c_25(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs25=xsl_25(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_26(g_p1_o,_cs25,c15);u32 _eq=x1c_26(g_p1_o,_cs25,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs26=xsl_26(g_p1_o,bool_pack_mid(_cs25,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_A_b27(_cs26,w14,c15);
}}
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_05000000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b22(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_22(g_p1_o,cs),pc=xpc_22(g_p1_o,cs,w14);
u32 c15=xsn_22_00400000(w15),br=0u;
do{u32 q0=x1p_22(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_22(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_23(g_p1_o,ncs,c15);u32 _eq=x1c_23(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs23=xsl_23(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_A_b24(_cs23,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_00400000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b21(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_21(g_p1_o,cs,w15),qd=xpd_21(g_p1_o,cs,p);
u32 c14=xsn_21_00200000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_21(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_A_b22(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00200000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b20(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_20(g_p1_o,cs),pc=xpc_20(g_p1_o,cs,w14);
u32 c15=xsn_20_00100000(w15),br=0u;
do{u32 q0=x1p_20(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_20(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b21(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00100000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b19(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_19(g_p1_o,cs),pc=xpc_19(g_p1_o,cs,w14);
u32 c15=xsn_19_00080000(w15),br=0u;
do{u32 q0=x1p_19(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_19(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b20(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00080000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b18(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_18(g_p1_o,cs),pc=xpc_18(g_p1_o,cs,w14);
u32 c15=xsn_18_00040000(w15),br=0u;
do{u32 q0=x1p_18(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_18(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b19(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00040000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b17(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_17(g_p1_o,cs,w15),qd=xpd_17(g_p1_o,cs,p);
u32 c14=xsn_17_00020000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_17(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_A_b18(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00020000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b16(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_16(g_p1_o,cs,w15),qd=xpd_16(g_p1_o,cs,p);
u32 c14=xsn_16_00010000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_16(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_A_b17(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00010000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b15(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_15(g_p1_o,cs),pc=xpc_15(g_p1_o,cs,w14);
u32 c15=xsn_15_00008000(w15),br=0u;
do{u32 q0=x1p_15(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_15(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b16(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00008000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b13(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_13(g_p1_o,cs),pc=xpc_13(g_p1_o,cs,w14);
u32 c15=xsn_13_10002000(w15),br=0u;
do{u32 q0=x1p_13(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_13(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_14(g_p1_o,ncs,c15);u32 _eq=x1c_14(g_p1_o,ncs,_ep,w14);
if((_eq>>8u)&1u){
u32 _cs14=xsl_14(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),w14,c15);
dfs_A_b15(_cs14,w14,c15);
}}
}
pd=bool_shr12_keep_x(pd);c15=xtg_10002000(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b12(u32 cs,u32 w14,u32 w15){
g_p1_p14_lo=bool_lfsr4(g_p1_p14_lo);if(bool_eq4_1(g_p1_p14_lo))g_p1_p14_hi=bool_inc32(g_p1_p14_hi);
u32 p=xr1_12(g_p1_o,cs,w15),qd=xpd_12(g_p1_o,cs,p);
u32 c14=xsn_12_00801000(w14),br=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_12(g_p1_o,bool_pack_mid(cs,p,qd),bool_pack_cx(p,qd),c14,w15);
dfs_A_b13(ncs,c14,w15);
}
qd=bool_adv_q(qd);c14=xtg_00801000(c14);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b11(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_11(g_p1_o,cs),pc=xpc_11(g_p1_o,cs,w14);
u32 c15=xsn_11_00000800(w15),br=0u;
do{u32 q0=x1p_11(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_11(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b12(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000800(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b10(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_10(g_p1_o,cs),qc=xqc_10(g_p1_o,cs,pd);
u32 c15=xsn_10_80084400(w15),a14=xsn_10_2a000400(w14),b1=0u;
do{u32 qd=xpq_10(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_10(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_A_b11(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_2a000400(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_80084400(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_A_b9(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_9(g_p1_o,cs),pc=xpc_9(g_p1_o,cs,w14);
u32 c15=xsn_9_00000200(w15),br=0u;
do{u32 q0=x1p_9(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_9(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b10(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000200(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b8(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_8(g_p1_o,cs),pc=xpc_8(g_p1_o,cs,w14);
u32 c15=xsn_8_20100100(w15),br=0u;
do{u32 q0=x1p_8(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_8(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b9(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_20100100(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b7(u32 cs,u32 w14,u32 w15){
g_p1_p15_lo=bool_lfsr4(g_p1_p15_lo);if(bool_eq4_1(g_p1_p15_lo))g_p1_p15_hi=bool_inc32(g_p1_p15_hi);
u32 pd=xr2_7(g_p1_o,cs),pc=xpc_7(g_p1_o,cs,w14);
u32 c15=xsn_7_00000080(w15),br=0u;
do{u32 q0=x1p_7(g_p1_o,cs,pd,pc);
if((q0>>8u)&1u){u32 ncs=xsl_7(g_p1_o,bool_pack_mid(cs,pd,q0),bool_pack_cx(pd,q0),w14,c15);
dfs_A_b8(ncs,w14,c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000080(c15);br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_A_b6(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_6(g_p1_o,cs),qc=xqc_6(g_p1_o,cs,pd);
u32 c15=xsn_6_00811040(w15),a14=xsn_6_00000040(w14),b1=0u;
do{u32 qd=xpq_6(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_6(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_A_b7(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_00000040(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_00811040(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_split_b5(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_5(g_p1_o,cs),qc=xqc_5(g_p1_o,cs,pd);
u32 c15=xsn_5_00000020(w15),b1=0u;
do{u32 qd=xpq_5(g_p1_o,cs,pd,qc);
if((qd>>16u)&1u){u32 ncs=xsl_5(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),w14,c15);
dfs_S_b6(ncs,w14,c15);
}
qd=bool_adv_q(qd);
if((qd>>16u)&1u){u32 ncs=xsl_5(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),xtg_04002920(w14),c15);
dfs_A_b6(ncs,xtg_04002920(w14),c15);
}
pd=bool_shr12_keep_x(pd);c15=xtg_00000020(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_T_b3(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_3(g_p1_o,cs),qc=xqc_3(g_p1_o,cs,pd);
u32 c15=xsn_3_00000008(w15),a14=xsn_3_00000008(w14),b1=0u;
do{u32 qd=xpq_3(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_3(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc34(g_p1_ex1_hi);
{u32 _ep=xr1_4(g_p1_o,ncs,c15);u32 _eq=x1c_4(g_p1_o,ncs,_ep,c14);
if((_eq>>8u)&1u){
u32 _cs4=xsl_4(g_p1_o,bool_pack_mid(ncs,_ep,_eq),bool_pack_cx(_ep,_eq),c14,c15);
dfs_split_b5(_cs4,c14,c15);
}}
}
qd=bool_adv_q(qd);c14=xtg_00000008(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_00000008(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_T_b2(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_2(g_p1_o,cs),qc=xqc_2(g_p1_o,cs,pd);
u32 c15=xsn_2_00000004(w15),a14=xsn_2_00000004(w14),b1=0u;
do{u32 qd=xpq_2(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_2(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_T_b3(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_00000004(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_00000004(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_T_b1(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_1(g_p1_o,cs),qc=xqc_1(g_p1_o,cs,pd);
u32 c15=xsn_1_00000002(w15),a14=xsn_1_00000002(w14),b1=0u;
do{u32 qd=xpq_1(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_1(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_T_b2(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_00000002(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_00000002(c15);b1=bool_bit_flip1(b1);}while(b1);}
LOCAL_NOINLINE void dfs_T_b0(u32 cs,u32 w14,u32 w15){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc18(g_p1_q_hi);
u32 pd=xr2_0(g_p1_o,cs),qc=xqc_0(g_p1_o,cs,pd);
u32 c15=xsn_0_00200015(w15),a14=xsn_0_00000001(w14),b1=0u;
do{u32 qd=xpq_0(g_p1_o,cs,pd,qc),c14=a14,b0=0u;
do{if((qd>>16u)&1u){u32 ncs=xsl_0(g_p1_o,bool_pack_mid(cs,pd,qd),bool_pack_cx(pd,qd),c14,c15);
dfs_T_b1(ncs,c14,c15);
}
qd=bool_adv_q(qd);c14=xtg_00000001(c14);b0=bool_bit_flip1(b0);}while(b0);
pd=bool_shr12_keep_x(pd);c15=xtg_00200015(c15);b1=bool_bit_flip1(b1);}while(b1);}
ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){
u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}
return(ca<cb)?ca:cb;
}
LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){
u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;
}
return v;
}
LOCAL_NOINLINE void preprocess_derive_attack_params(void){
u32 dk=1u<<31u;
u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),y2=s1(x1),x3=s0(x2),y3=s1(x2);
u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;
g_pp_dw_m1=0u-x1;
g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;
g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;
g_pp_core_de18=dk-g_pp_core_e1_20;
g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;
g_pp_core_ve4=g_pp_core_a2_19&~g_pp_core_e1_20;g_pp_core_me4=g_pp_core_ve4|g_pp_core_e2_20;u32 me4_1q=g_pp_core_me4;g_pp_core_ve4&=~r11_dk;g_pp_core_me4&=~r11_dk;
g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
{u32 best_n=33u,sel=0u,cnt=0u;
for(u32 m=0u;m<8u;m++){u32 d=pp_signed_from_mask(y1,m),nw=pp_naf_wt32(d);if(nw<best_n){best_n=nw;cnt=0u;}if(nw==best_n){if(cnt==1u)sel=d;cnt++;}}
g_pp_dw_m5=sel;}
u32 m2_sel=0u;
{u32 best_n=33u,sel=0u,cnt=0u;
for(u32 m=0u;m<8u;m++){u32 d=pp_signed_from_mask(x2,m),nw=pp_naf_wt32(d);if(nw<best_n){best_n=nw;cnt=0u;}if(nw==best_n){if(cnt==6u){sel=d;m2_sel=m;}cnt++;}}
g_pp_dw_m2=sel;}
{u32 best_n=33u,sel=0u,cnt=0u;
for(u32 m=0u;m<512u;m++){u32 d=pp_signed_from_mask(y2,m),nw=pp_naf_wt32(d);if(nw<best_n){best_n=nw;cnt=0u;}if(nw==best_n){if(cnt==331u)sel=d;cnt++;}}
g_pp_dw_m6=sel;}
{u32 best_n=33u,sel=0u,cnt=0u;
for(u32 m=0u;m<512u;m++){u32 d=pp_signed_from_mask(x3,m),nw=pp_naf_wt32(d);if(nw<best_n){best_n=nw;cnt=0u;}if(nw==best_n){if(cnt==1u)sel=d;cnt++;}}
g_pp_dw_m3=sel;}
{u32 best_n=33u,sel=0u,cnt=0u;
for(u32 m=0u;m<128u;m++){u32 d=pp_signed_from_mask(y3,m),nw=pp_naf_wt32(d);if(nw<best_n){best_n=nw;cnt=0u;}if(nw==best_n){if(cnt==43u)sel=d;cnt++;}}
g_pp_dw_m7=sel-dk;}
{u32 xr3=(0u-g_pp_dw_m3)^(g_pp_core_e1_20|(1u<<15u)),m3_mask=s0(xr3),sel=0u;
for(u32 m=0u;m<1024u;m++){u32 d=pp_signed_from_mask(m3_mask,m),nw=pp_naf_wt32(d);if(nw<=8u&&m==891u)sel=d;}
g_pp_dw_m4=sel;}
{u32 sr=0x6a09e667u,wr=0u,t5=0u-g_pp_dw_m5;
for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;
g_pp_A_top=(0x3c6ef372u&~g_pp_core_xa)|g_pp_ring_apm;
g_pp_E_top=(0xa54ff53au&~g_pp_core_me4)|g_pp_core_ve4;
g_pp_ring_ca=g_pp_A_top-wr;g_pp_ring_ce=g_pp_E_top-wr;}
{u32 sm=0xbb67ae85u,wm=0u,t0=0u-g_pp_dw_m2,t1=0u-g_pp_dw_m6;
for(u32 i=0u;i<65536u;i++){
sm=pp_xs32(sm);u32 w=sm|x1;
if(wm==0u&&ds0_add(w,g_pp_dw_m1)==t0&&ds1_add(w,g_pp_dw_m1)==t1){
u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2=((w>>2u)^(w>>30u))&1u;
if(p0==0u&&p1==1u&&p2==0u)wm=w;
}
}
u32 forbid=g_pp_core_xa|g_pp_core_m_e20|me4_1q,s1_me20=S1(g_pp_core_m_e20),ks=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((bit&forbid)==0u&&(S1(bit)&s1_me20)==0u&&ds0_add(wm^bit,g_pp_dw_m1)==t0&&ds1_add(wm^bit,g_pp_dw_m1)==t1)ks|=bit;
bit<<=1u;
}
{u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
if((v4&forbid)==0u&&(S1(v4)&s1_me20)==0u&&ds0_add(wm^v4,g_pp_dw_m1)==t0&&ds1_add(wm^v4,g_pp_dw_m1)==t1)ks|=v4;
if((v2&forbid)==0u&&(S1(v2)&s1_me20)==0u&&ds0_add(wm^v2,g_pp_dw_m1)==t0&&ds1_add(wm^v2,g_pp_dw_m1)==t1)ks|=v2;}
if(((wm>>7u)&1u)==0u)wm^=1u<<7u;
if(((wm>>10u)&1u)!=0u)wm^=1u<<10u;
if(((wm>>12u)&1u)==0u)wm^=1u<<12u;
if(((wm>>16u)&1u)!=0u)wm^=1u<<16u;
if(((wm>>4u)&1u)!=0u)wm^=(1u<<4u)|(1u<<23u);
if(((wm>>2u)&1u)==0u)wm^=(1u<<2u)|(1u<<21u)|(1u<<30u);
g_pp_w_m1=wm;g_pp_k6_sup=ks;
g_pp_cg25_mask_u2=ks|(r2_dk>>1u);
g_pp_cg25_val_u2=wm&ks;
g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));
g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
{u32 s2=0x510e527fu,w2=0u,req1=0u,req0=0u,sh=m2_sel,bit=1u;
for(u32 i=0u;i<32u;i++){if(x2&bit){if(sh&1u)req0|=bit;else req1|=bit;sh>>=1u;}bit<<=1u;}
u32 t0=0u-g_pp_dw_m3,t1=0u-(g_pp_dw_m7+dk);
for(u32 i=0u;i<65536u;i++){s2=pp_xs32(s2);u32 w=(s2|req1)&~req0;if(w2==0u&&ds0_add(w,g_pp_dw_m2)==t0&&ds1_add(w,g_pp_dw_m2)==t1)w2=w;}
g_pp_w_m2_wit=w2;}
g_pp_dw_front=0u-g_pp_dw_m3;
g_pp_KW_topL=K41_17+g_pp_w_ref;g_pp_KW_topR=K41_17+(g_pp_w_ref+dk);
g_pp_KW_m1L=K41_16+g_pp_w_m1;g_pp_KW_m1R=K41_16+(g_pp_w_m1+g_pp_dw_m1);
g_pp_K_m2R=K41_15+g_pp_dw_m2;g_pp_KW_m3R=K41_14+g_pp_dw_m3;
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;
g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);
g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);
}
ALWAYS_INLINE void bool_eval_outer_r41(void){
u32 A17=g_pp_A_top,E17=g_pp_E_top;
u32 KW17L=g_pp_KW_topL,KW17R=g_pp_KW_topR,KW16L=g_pp_KW_m1L,KW16R=g_pp_KW_m1R;
u32 K15R=g_pp_K_m2R,KW14R=g_pp_KW_m3R,DW5P13=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;
u32 A16=g_in_A16;
u32 AL15=g_in_db|CORE_A1_19,AR15=g_in_db|CORE_A2_19;
u32 EL16=g_in_gb|(CORE_E1_20|CG25_VAL_U2),ER16=g_in_gb|(CORE_E2_20|CG25_VAL_U2);
u32 EL15=g_in_hb|CORE_E1_19,ER15=g_in_hb|CORE_E2_19;
u32 ER14=g_in_ER14,EL14=bool_el14_from_er14(ER14);
u32 AL14=g_in_AL14,AR14=AL14^B31_DK;
u32 a17s=A17-bool_S0_64(A16);
u32 xL15_14=AL15^AL14,xR15_14=xL15_14^(CORE_M_A19^B31_DK);
u32 x16_15L=A16^AL15,x16_15R=x16_15L^CORE_M_A19;
u32 T1_17_L=a17s-((x16_15L&xL15_14)^AL15);
u32 T1_17_R=a17s-((x16_15R&xR15_14)^AR15);
u32 AL13=E17-T1_17_L,AR13=E17-T1_17_R;
u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME20;
u32 e15_14L=EL15^EL14,e15_14R=e15_14L^(CORE_M_E19^0x80000200u);
u32 EL13=T1_17_L-s1e16L-(EL14^(EL16&e15_14L))-KW17L;
u32 ER13=T1_17_R-s1e16R-(ER14^(ER16&e15_14R))-KW17R;
u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_MA19;
u32 T1_16_L=A16-(s0a15L+((xL15_14&xL14_13)^AL14));
u32 T1_16_R=A16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;
u32 s1e15L=bool_S1_64(EL15),s1e15R=s1e15L^S1_ME19;
u32 EL12=T1_16_L-s1e15L-CH(EL15,EL14,EL13)-KW16L;
u32 ER12=T1_16_R-s1e15R-CH(ER15,ER14,ER13)-KW16R;
u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 s0a14L=bool_S0_64(AL14),s0a14R=s0a14L^S0_DK;
u32 T1_15_L=AL15-(s0a14L+((xL14_13&xL13_12)^AL13));
u32 T1_15_R=AR15-(s0a14R+((xR14_13&xR13_12)^AR13));
u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;
u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));
u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));
u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;
u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));
u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));
u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;
u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;
u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));
u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));
u32 AL8=EL12-T1_12_L,AR8=ER12-T1_12_R;
u32 xL9_8=AL9^AL8,xR9_8=AR9^AR8;
u32 T1_11_L=AL11-(bool_S0_64(AL10)+((xL10_9&xL9_8)^AL9));
u32 T1_11_R=AR11-(bool_S0_64(AR10)+((xR10_9&xR9_8)^AR9));
u32 s1_er14=bool_S1_64(ER14);
u32 cEL11=T1_15_L-K41_15-bool_s1_el14_from_er14(s1_er14)-CH(EL14,EL13,EL12);
u32 cER11=T1_15_R-K15R-s1_er14-CH(ER14,ER13,ER12);
u32 T1_9_Lb=AL9-bool_S0_64(AL8),T1_9_Rb=AR9-bool_S0_64(AR8);
u32 CE9_Lb_nk=T1_13_L-bool_S1_64(EL12);
u32 CE9_Rb_nk=T1_13_R-bool_S1_64(ER12);
g_out_AL9=AL9;g_out_AR9=AR9;
g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;
g_out_T1_12_L=T1_12_L;g_out_T1_12_R=T1_12_R;
g_out_T1_9_Lb=T1_9_Lb;g_out_T1_9_Rb=T1_9_Rb;
g_out_CE9_Lb=CE9_Lb_nk-K41_13;g_out_CE9_Rb=CE9_Rb_nk-K41_13;
g_p1_o.cEL11=cEL11;g_p1_o.cER11=cER11;g_p1_o.cAL7=cEL11-T1_11_L;g_p1_o.cAR7=cER11-T1_11_R;
g_p1_o.EL10_cL=T1_14_L-K41_14-bool_S1_64(EL13)-(EL13&EL12);
g_p1_o.EL10_cR=T1_14_R-KW14R-bool_S1_64(ER13)-(ER13&ER12);
g_p1_o.ne13L=~EL13;g_p1_o.ne13R=~ER13;
g_p1_o.bA6L=bool_S0_64(AL9)+(AL9&AL8)-AL10;
g_p1_o.bA6R=bool_S0_64(AR9)+(AR9&AR8)-AR10;
g_p1_o.a98xL=xL9_8;g_p1_o.a98xR=xR9_8;
g_p1_o.AL8=AL8;g_p1_o.AR8=AR8;g_p1_o.EL12=EL12;g_p1_o.ER12=ER12;
g_p1_o.rhs14=DW5P13-(CE9_Rb_nk-CE9_Lb_nk)+(T1_9_Rb-T1_9_Lb);
}
LOCAL_NOINLINE void phase1_eval_outer(void){
bool_eval_outer_r41();
dfs_T_b0(P1_CS_INIT_V3,R41V5_W14_BASE,R41V5_W15_BASE);
}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p14_hi >= P1_SUB_CAP_P14_HI || \
g_win_p15_hi>=P1_SUB_CAP_P15_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq14>=P1_SUB_CAP_EQ14||g_win_f13_lo11>=P1_SUB_CAP_F13_LO11||\
g_p1_n_f13>=P1_CAP_F13||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){
g_p1_q_lo=1u;g_p1_p14_lo=1u;g_p1_p15_lo=1u;g_p1_ex1_lo=1u;
g_win_q_hi=0ULL;g_win_p14_hi=0ULL;g_win_p15_hi=0ULL;g_win_ex1_hi=0ULL;
g_win_eq14=0ULL;g_win_f13_lo11=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();
g_p1_q_hi=0u;g_p1_p14_hi=0u;g_p1_p15_hi=0u;g_p1_ex1_hi=0ULL;
g_p1_out_eq14=0u;g_p1_out_f13_lo11=0u;
bool_unpack_r41_outer_0();phase1_eval_outer();
bool_unpack_r41_outer_1();phase1_eval_outer();
bool_unpack_r41_outer_2();phase1_eval_outer();
bool_unpack_r41_outer_3();phase1_eval_outer();
bool_unpack_r41_outer_4();phase1_eval_outer();
bool_unpack_r41_outer_5();phase1_eval_outer();
bool_unpack_r41_outer_6();phase1_eval_outer();
bool_unpack_r41_outer_7();phase1_eval_outer();
bool_unpack_r41_outer_8();phase1_eval_outer();
g_win_q_hi+=(u64)g_p1_q_hi;
g_win_p14_hi+=(u64)g_p1_p14_hi;
g_win_p15_hi+=(u64)g_p1_p15_hi;
g_win_ex1_hi+=g_p1_ex1_hi;
g_win_eq14+=(u64)g_p1_out_eq14;
g_win_f13_lo11+=(u64)g_p1_out_f13_lo11;
}
}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){
g_p1_n_f13=0ULL;g_p1_win_done=0u;
g_win_n_eq11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r6=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f13>=P1_CAP_F13||g_p1_win_done)break;
phase1_run_subwindow();
}
return g_p1_win_done;
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
(void)phase1_run_window();
lo++;
if(lo==0ULL)hi++;
}
return(g_ncores>0u)?1u:0u;
}
ALWAYS_INLINE u32 bool_add_const32_k(u32 x,u32 K){return x+K;}
ALWAYS_INLINE u32 bool_add_u32_u16(u32 x,u32 y16){return x+y16;}
ALWAYS_INLINE u32 bool_s1_54(u32 x){return s1(x);}
ALWAYS_INLINE u32 bool_s0_61(u32 x){return s0(x);}
ALWAYS_INLINE u32 bool_r40_a40_lo9(u32 w38,u32 w33,u32 w25,u32 w24,
u32 e,u32 f,u32 g,u32 h,u32 a,u32 b,u32 xab){
u32 w40=s1(w38)+w33+s0(w25)+w24;
u32 t1=h+S1(e)+CH(e,f,g)+K41_40+w40;
u32 t2=S0(a)+(b^((a^b)&xab));
return(t1+t2)&0x1FFu;
}
LOCAL_NOINLINE u32 confirm_candidate_r41(blk16_t b0,state8_t cv1,u32 core_idx){
if(core_idx>=g_ncores||core_idx>=R41_MAX_CORES)return 0u;
u32 tc_cv0=g_c_CV1_0[core_idx].v;
if(cv1.w[0]!=tc_cv0)return 0u;
u32 s5_0=g_c_S5_0[core_idx].v,s5_1=g_c_S5_1[core_idx].v;
u32 s5_2=g_c_S5_2[core_idx].v,s5_3=g_c_S5_3[core_idx].v;
u32 s5_4=g_c_S5_4[core_idx].v,s5_5=g_c_S5_5[core_idx].v;
u32 s5_6=g_c_S5_6[core_idx].v,s5_7=g_c_S5_7[core_idx].v;
u32 wl5=g_c_WL_5[core_idx].v,wl6=g_c_WL_6[core_idx].v;
u32 a8=s5_0,a7=s5_1,a6=s5_2,a5=s5_3;
u32 a4=s5_4-a8+S0(a7)+MAJ(a7,a6,a5);
u32 a3=cv1.w[0],a2=cv1.w[1],a1=cv1.w[2];
u32 e5=a1+a5-S0(a4)-MAJ(a4,a3,a2);
u32 e6=a2+a6-S0(a5)-MAJ(a5,a4,a3);
u32 d_w5=s5_7+CH(s5_4,s5_5,s5_6)-e5-CH(s5_4,s5_5,e6);
u32 d_w6=s5_6-e6;
u32 w5p=wl5+d_w5;
u32 w6p=wl6+d_w6;
if(ds0_add(w5p,RING_DW5)!=(0u-RING_DW13))return 0u;
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];
u32 se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml,mr;
#define R41_BACK_STEP(idx_r, rk, tgt) do { \
u32 t2=S0(sa)+MAJ(sa,sb,sc);\
u32 t1=(tgt)-t2;\
u32 wr=t1-sh-S1(se)-CH(se,sf,sg)-(rk);\
ml.w[(idx_r)]=wr;mr.w[(idx_r)]=wr;\
SHA256_RND(sa,sb,sc,sd,se,sf,sg,sh,wr,(rk));\
}while(0)
R41_BACK_STEP(0,K41_0,a4);
R41_BACK_STEP(1,K41_1,a5);
R41_BACK_STEP(2,K41_2,a6);
R41_BACK_STEP(3,K41_3,a7);
R41_BACK_STEP(4,K41_4,a8);
#undef R41_BACK_STEP
ml.w[5]=w5p;mr.w[5]=w5p+RING_DW5;
ml.w[6]=w6p;mr.w[6]=w6p;
ml.w[7]=g_c_WL_7[core_idx].v;mr.w[7]=g_c_WR_7[core_idx].v;
ml.w[8]=g_c_WL_8[core_idx].v;mr.w[8]=g_c_WR_8[core_idx].v;
ml.w[9]=g_c_WL_9[core_idx].v;mr.w[9]=g_c_WR_9[core_idx].v;
u32 dw10_k=B31_DK-ds1_add(g_c_W15[core_idx].v,RING_DW15);
ml.w[10]=g_c_WL_10[core_idx].v;mr.w[10]=ml.w[10]+dw10_k;
ml.w[11]=g_c_WL_11[core_idx].v;mr.w[11]=ml.w[11]+RING_DW11;
ml.w[12]=g_c_WL_12[core_idx].v;mr.w[12]=ml.w[12]+RING_DW12;
ml.w[13]=g_c_WL_13[core_idx].v;mr.w[13]=ml.w[13]+RING_DW13;
ml.w[14]=g_c_WL_14[core_idx].v;mr.w[14]=ml.w[14]+RING_DW14;
ml.w[15]=g_c_W15[core_idx].v;mr.w[15]=ml.w[15]+RING_DW15;
u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];
if(ds0_add(w16,RING_DW16)!=(0u-RING_DW15)||ds1_add(w16,RING_DW16)!=(0u-RING_DW11))return 0u;
if(g_win_n_f5f16>=R41_CAP_F5_F16)return 0u;
g_win_n_f5f16++;
u32 aL=sa,bL=sb,cL=sc,dL=sd,eL=se,fL=sf,gL=sg,hL=sh;
u32 aR=sa,bR=sb,cR=sc,dR=sd,eR=se,fR=sf,gR=sg,hR=sh;
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[5],K41_5);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[5],K41_5);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[6],K41_6);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[6],K41_6);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[7],K41_7);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[7],K41_7);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[8],K41_8);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[8],K41_8);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[9],K41_9);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[9],K41_9);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[10],K41_10);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[10],K41_10);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[11],K41_11);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[11],K41_11);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[12],K41_12);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[12],K41_12);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[13],K41_13);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[13],K41_13);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[14],K41_14);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[14],K41_14);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,ml.w[15],K41_15);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,mr.w[15],K41_15);
SHA256_RND(aL,bL,cL,dL,eL,fL,gL,hL,w16,K41_16);SHA256_RND(aR,bR,cR,dR,eR,fR,gR,hR,w16+RING_DW16,K41_16);
if(aL!=aR||(eL&CORE_M_E20)!=CORE_E1_20||(eR&CORE_M_E20)!=CORE_E2_20||(eL^eR)!=CORE_M_E20)return 0u;
u32 t1_17L=hL+S1(eL)+CH(eL,fL,gL)+K41_17;
u32 t1_17R=hR+S1(eR)+CH(eR,fR,gR)+K41_17+B31_DK;
u32 caL=t1_17L+S0(aL)+MAJ(aL,bL,cL),caR=t1_17R+S0(aR)+MAJ(aR,bR,cR);
u32 ceL=dL+t1_17L,ceR=dR+t1_17R;
if(caL!=caR||ceL!=ceR)return 0u;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];
if(ds0_add(w17,B31_DK)!=(0u-RING_DW16)||ds1_add(w17,B31_DK)!=(0u-RING_DW12))return 0u;
if(((caL+w17)&CORE_XA)!=(aL&CORE_XA)||((ceL+w17)&CORE_ME4)!=CORE_VE4)return 0u;
if(g_win_n_g1>=R41_CAP_G1)return 0u;
g_win_n_g1++;
state8_t hl=compress41_reg(cv1,ml);
state8_t hr=compress41_reg(cv1,mr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|
(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u)return 0u;
#define OUT_W(i) do { \
STORE_BE32(g_r41_out_m0,4u*(i),b0.w[(i)]);\
STORE_BE32(g_r41_out_m1,4u*(i),b0.w[(i)]);\
STORE_BE32(g_r41_out_m0,64u+4u*(i),ml.w[(i)]);\
STORE_BE32(g_r41_out_m1,64u+4u*(i),mr.w[(i)]);\
}while(0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);
OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);
OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);
OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r41_found=1u;
return 1u;
}
#define SHA256_RND_XAB_K(a, b, c, d, e, f, g, h, xab, w, k) do { \
u32 _t1=(h)+bool_S1_64((e))+bool_add_const32_k(CH((e),(f),(g)),(k))+(w);\
u32 _xn=(a)^(b);\
u32 _t2=bool_S0_64((a))+((b)^(_xn&(xab)));\
(xab)=_xn;\
(h)=(g);(g)=(f);(f)=(e);(e)=(d)+_t1;\
(d)=(c);(c)=(b);(b)=(a);(a)=_t1+_t2;\
}while(0)
LOCAL_NOINLINE u32 run_window_r41(void){
turboshake128_block_1344();g_win_n_f5f16=0u;g_win_n_g1=0u;
blk16_t b0;
b0.w[0]=((u32)(g_ts_0));b0.w[1]=((u32)(g_ts_0>>32u));b0.w[2]=((u32)(g_ts_1));b0.w[3]=((u32)(g_ts_1>>32u));
b0.w[4]=((u32)(g_ts_2));b0.w[5]=((u32)(g_ts_2>>32u));b0.w[6]=((u32)(g_ts_3));b0.w[7]=((u32)(g_ts_3>>32u));
b0.w[8]=((u32)(g_ts_4));b0.w[9]=((u32)(g_ts_4>>32u));b0.w[10]=((u32)(g_ts_5));b0.w[11]=((u32)(g_ts_5>>32u));
b0.w[12]=((u32)(g_ts_6));b0.w[13]=((u32)(g_ts_6>>32u));b0.w[14]=((u32)(g_ts_7));
u32 w15_hi=((u32)(g_ts_7>>32u))&0xFFFF0000u;b0.w[15]=w15_hi;
u32 a15=IV0,b15=IV1,c15=IV2,d15=IV3;
u32 e15=IV4,f15=IV5,g15=IV6,h15=IV7;
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[0],K41_0);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[1],K41_1);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[2],K41_2);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[3],K41_3);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[4],K41_4);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[5],K41_5);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[6],K41_6);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[7],K41_7);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[8],K41_8);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[9],K41_9);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[10],K41_10);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[11],K41_11);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[12],K41_12);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[13],K41_13);
SHA256_RND(a15,b15,c15,d15,e15,f15,g15,h15,b0.w[14],K41_14);
u32 t1_15_base=h15+S1(e15)+CH(e15,f15,g15)+K41_15+w15_hi;
u32 t2_15=S0(a15)+MAJ(a15,b15,c15);
u32 a16_base=t1_15_base+t2_15;
u32 e16_base=d15+t1_15_base;
u32 hw16=s1(b0.w[14])+b0.w[9]+s0(b0.w[1])+b0.w[0];
u32 c17=b0.w[10]+s0(b0.w[2])+b0.w[1];
u32 hw18=s1(hw16)+b0.w[11]+s0(b0.w[3])+b0.w[2];
u32 c19=b0.w[12]+s0(b0.w[4])+b0.w[3];
u32 hw20=s1(hw18)+b0.w[13]+s0(b0.w[5])+b0.w[4];
u32 hw20_k20=hw20+K41_20;
u32 c21=b0.w[14]+s0(b0.w[6])+b0.w[5];
u32 c22_w15hi=s1(hw20)+s0(b0.w[7])+b0.w[6]+w15_hi;
u32 c23=hw16+s0(b0.w[8])+b0.w[7];
u32 c24=s0(b0.w[9])+b0.w[8];
u32 c25=hw18+s0(b0.w[10])+b0.w[9];
u32 c26=s0(b0.w[11])+b0.w[10];
u32 c27=hw20+s0(b0.w[12])+b0.w[11];
u32 c28=s0(b0.w[13])+b0.w[12];
u32 c29=s0(b0.w[14])+b0.w[13];
u32 s0_w16=s0(hw16),s0_w18=s0(hw18),s0_w20=s0(hw20);
u32 c31_hoist=s0_w16+w15_hi;
u32 c_r16=g15+K41_16+hw16;
u32 c_r17=f15+K41_17+c17;
u32 c_r18=e15+K41_18+hw18;
u32 xab15=a15^b15;
u32 e15_xor_f15=e15^f15;
for(u32 cvi=0u;cvi<R41_WIN_DRAWS;cvi++){
u32 w15=w15_hi|cvi;
u32 a=bool_add_u32_u16(a16_base,cvi),b=a15,c=b15,d=c15;
u32 e=bool_add_u32_u16(e16_base,cvi),f=e15,g=f15,h=g15;
u32 xab=xab15;
{u32 t1=c_r16+bool_S1_64(e)+(f15^(e&e15_xor_f15));
u32 _xn=a^b;
u32 t2=bool_S0_64(a)+(b^(_xn&xab));
xab=_xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 s1_w15=bool_s1_54(w15),w17=s1_w15+c17;
{u32 t1=c_r17+s1_w15+bool_S1_64(e)+CH(e,f,g);
u32 _xn=a^b;
u32 t2=bool_S0_64(a)+(b^(_xn&xab));
xab=_xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
{u32 t1=c_r18+bool_S1_64(e)+CH(e,f,g);
u32 _xn=a^b;
u32 t2=bool_S0_64(a)+(b^(_xn&xab));
xab=_xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w19=bool_s1_54(w17)+c19;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w19,K41_19);
{u32 t1=h+bool_S1_64(e)+CH(e,f,g)+hw20_k20;
u32 _xn=a^b;
u32 t2=bool_S0_64(a)+(b^(_xn&xab));
xab=_xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w21=bool_s1_54(w19)+c21;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w21,K41_21);
u32 w22=bool_add_u32_u16(c22_w15hi,cvi);SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w22,K41_22);
u32 w23=bool_s1_54(w21)+c23;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w23,K41_23);
u32 w24=bool_s1_54(w22)+w17+c24;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w24,K41_24);
u32 w25=bool_s1_54(w23)+c25;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w25,K41_25);
u32 w26=bool_s1_54(w24)+w19+c26;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w26,K41_26);
u32 w27=bool_s1_54(w25)+c27;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w27,K41_27);
u32 w28=bool_s1_54(w26)+w21+c28;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w28,K41_28);
u32 w29=bool_s1_54(w27)+w22+c29;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w29,K41_29);
u32 w30=bool_s1_54(w28)+w23+bool_s0_61(w15)+b0.w[14];SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w30,K41_30);
u32 w31=bool_s1_54(w29)+w24+bool_add_u32_u16(c31_hoist,cvi);SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w31,K41_31);
u32 w32=bool_s1_54(w30)+w25+bool_s0_61(w17)+hw16;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w32,K41_32);
u32 w33=bool_s1_54(w31)+w26+s0_w18+w17;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w33,K41_33);
u32 w34=bool_s1_54(w32)+w27+bool_s0_61(w19)+hw18;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w34,K41_34);
u32 w35=bool_s1_54(w33)+w28+s0_w20+w19;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w35,K41_35);
u32 w36=bool_s1_54(w34)+w29+bool_s0_61(w21)+hw20;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w36,K41_36);
u32 w37=bool_s1_54(w35)+w30+bool_s0_61(w22)+w21;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w37,K41_37);
u32 w38=bool_s1_54(w36)+w31+bool_s0_61(w23)+w22;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w38,K41_38);
u32 w39=bool_s1_54(w37)+w32+bool_s0_61(w24)+w23;SHA256_RND_XAB_K(a,b,c,d,e,f,g,h,xab,w39,K41_39);
u32 a40_lo9=bool_r40_a40_lo9(w38,w33,w25,w24,e,f,g,h,a,b,xab);
if(g_bl0[a40_lo9].v&&g_macro_n_bl0<R41_CAP_BL0){
g_macro_n_bl0++;
u32 w40=bool_s1_54(w38)+w33+bool_s0_61(w25)+w24;
u32 t1_40=h+bool_S1_64(e)+CH(e,f,g)+bool_add_const32_k(w40,K41_40);
u32 t2_40=bool_S0_64(a)+(b^((a^b)&xab));
u32 a40_val=t1_40+t2_40;
if(g_bl1[(a40_val>>9u)&0x1FFu].v&&g_macro_n_bl1<R41_CAP_BL1){
g_macro_n_bl1++;
if(g_bl2[(a40_val>>18u)&0x1FFu].v&&g_macro_n_bl2<R41_CAP_BL2){
g_macro_n_bl2++;
if(g_bl3[bool_S0_64(a40_val)&0x1FFu].v&&g_macro_n_bl3<R41_CAP_BL3){
g_macro_n_bl3++;
if(g_bl4[bool_S1_64(a40_val)&0x1FFu].v&&g_macro_n_bl4<R41_CAP_BL4){
g_macro_n_bl4++;
if(g_bl5[bool_s0_61(a40_val)&0x1FFu].v&&g_macro_n_bl5<R41_CAP_BL5){
g_macro_n_bl5++;
if(g_bl6[bool_s1_54(a40_val)&0x1FFu].v&&g_macro_n_bl6<R41_CAP_BL6){
g_macro_n_bl6++;
u32 sl=a40_lo9;
for(u32 pr=0u;pr<209u;pr++){
if(g_macro_n_htp>=R41_CAP_HTP)break;
g_macro_n_htp++;
u32 ent=g_ht_idx[sl].v;
if(ent==0u)break;
u32 ci=(u32)(ent-1u);
if(ci<g_ncores&&ci<R41_MAX_CORES&&g_c_A40[ci].v==a40_val){
if(g_macro_n_a40<R41_CAP_A40_MACRO){
g_macro_n_a40++;
state8_t cv1;
cv1.w[0]=a40_val+IV0;cv1.w[1]=a+IV1;
cv1.w[2]=b+IV2;cv1.w[3]=c+IV3;
cv1.w[4]=(d+t1_40)+IV4;cv1.w[5]=e+IV5;
cv1.w[6]=f+IV6;cv1.w[7]=g+IV7;
b0.w[15]=w15;
if(confirm_candidate_r41(b0,cv1,ci))return 1u;
}
break;
}
sl=(sl+1u)&0x1FFu;
}
}
}
}
}
}
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r41(void){
for(u32 s=0u;s<512u;s++){
g_bl0[s].v=0u;g_bl1[s].v=0u;g_bl2[s].v=0u;g_bl3[s].v=0u;
g_bl4[s].v=0u;g_bl5[s].v=0u;g_bl6[s].v=0u;g_ht_idx[s].v=0u;
}
for(u32 ci=0u;ci<g_ncores&&ci<R41_MAX_CORES;ci++){
u32 av=g_c_A40[ci].v;
g_bl0[av&0x1FFu].v=1u;
g_bl1[(av>>9u)&0x1FFu].v=1u;
g_bl2[(av>>18u)&0x1FFu].v=1u;
g_bl3[bool_S0_64(av)&0x1FFu].v=1u;
g_bl4[bool_S1_64(av)&0x1FFu].v=1u;
g_bl5[bool_s0_61(av)&0x1FFu].v=1u;
g_bl6[bool_s1_54(av)&0x1FFu].v=1u;
u32 sl=av&0x1FFu;
for(u32 pr=0u;pr<512u;pr++){
if(g_ht_idx[sl].v==0u){g_ht_idx[sl].v=(u32)(ci+1u);break;}
sl=(sl+1u)&0x1FFu;
}
}
const u64 lim_hi=R41_G_MACRO_HI,lim_lo=R41_G_MACRO_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
g_macro_n_bl0=0ULL;g_macro_n_bl1=0u;g_macro_n_bl2=0u;g_macro_n_bl3=0u;
g_macro_n_bl4=0u;g_macro_n_bl5=0u;g_macro_n_bl6=0u;g_macro_n_htp=0u;g_macro_n_a40=0u;
for(u32 mw=0u;mw<R41_K_MACRO;mw++){
if(run_window_r41())return 1u;
}
lo++;
if(lo==0ULL)hi++;
}
return 0u;
}
u32 r41_b31_routeB_twophase_v12e_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores=0u;
g_r41_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r41();
}
```


## 9. Verbatim Public-Seed Trial-0 Diagnostics (`hashsmash-public-seed-v1`, `target_config_sha256 = 55e4637a73bd3cd8eb7b408f189193e4ac5281f405a0570900dd5df0fe5550da`, All 9 Manifest Experiments)

Every numeric Trial-0 observation emitted by all nine manifest experiments under the exact `sha256-r41-prefix-v1` public-seed binding is quoted verbatim below (replication only; none enters any charged bound).

- `r41-b31-routeB-consistency` (`experiments/verify_r41_b31_routeB.py`): `hoist41_ok=1`, `core18_ok=1`, `bw14_ok=1`, `sched7_ok=7`, `br1_bij_8192_ok=1`, `f13_gray32_ok=1`, `cg25_64w16_ok=1`, `bp_uncap=109949`, `bp_cap=2048`, `r6_dfs_max_it=101655293`, `h8_exp_1x=21953.125`, `h8_exp_1p25x=7697.601`, `h8_exp_1p5x=1186.912`, `h11_pois_gt12_e10=7.3688`, `all_kat_ok=1`
- `r41-b31-fips-s27-witness` (`experiments/verify_r41_fips_s27_witness.py`): `fips_sched_dw_ok=1`, `s17_backsolve_ok=1`, `s19_r18_det_ok=1`, `s26_only_h_msb=1`, `s27_r26_cancel_eq=1`, `s41_quiet_tail_eq=1`, `r31_cal_wit_ok=1`, `reduced_mask_bits=8`, `p2_draws=53`, `p2_prefix_hits=10`, `backsolve_s5_ok=1`, `mask_hit_ok=1`
- `r41-v6h-h6-panel` (`experiments/verify_r41_v6h_h6_panel.py`): `prov_ok=288`, `panel_digest_ok=1`, `p_os99_1f=0.404802`, `p_eb99_1f=0.403366`, `coh_min_p_os99=0.395001`, `anova_F=1.202762`, `tost90_b=0.047645`, `f26_given_41r=0.12406`, `R_mean=27.872426`, `a_g8=0`, `r_g8=0`, `r_nocore=0`, `fail_cnt=0`, `complete=1`, `tail_g8_1q=0`, `tail_g8_2q=0`
- `r41-v6h-h1-h2-live` (`experiments/verify_r41_v6h_h1_h2_live.py`): `h1_draws=2048`, `h1_par_err=0`, `h1_max_bit_z=2.4307`, `h1_col16=0`, `h1_col24=0`, `h2_f5_lo2=962`, `h2_w15_lo2=504`, `h2_sg_lo2=522`, `h2_joint=67`, `h2_exp_jnt=60.3415`, `h2_jnt_ratio=1.1103`, `complete=1`
- `r41-v6h-h4-h8-reduced` (`experiments/verify_r41_v6h_h4_h8_reduced.py`): `h4_ctx=1024`, `p_sol8=1007`, `q_sol8=1010`, `rho8=0.997`, `p_sol12=980`, `q_sol12=1120`, `rho12=0.875`, `p_sol16=1098`, `q_sol16=1252`, `rho16=0.877`, `h8_lo8_hits=4`, `complete=1`
- `r41-v6k-h11-real` (`experiments/verify_r41_v6k_h11_real.py`): `h11_wins=32`, `h11_arr_sum=15`, `h11_disp=1.2366`, `h11_key_col=0`, `h11_bank_uniq8=15`, `h11_p2_draws=64`, `h11_p2_hits=4`, `h11_p2_ovl=0`, `h11_ovl_rate=0.0`, `h11_p_union_th=0.979024`, `complete=1`
- `r41-v12-h8-h10-live-regen` (`experiments/verify_r41_v12_h8_h10_regen.py`): `n_outers=18`, `mean_q=62.278`, `mean_p14=112.944`, `mean_p15=161.611`, `mean_ex1=100.333`, `eq14_full=0`, `f13_lo11_full=0`, `f13_full=0`, `eq11_r10_full=0`, `bdet_viol=0`, `trips_h10=0`, `cond_f13_lo4=8`, `cond_eq11_lo4=8`, `cond_r10_s3_lo2=9`
- `r41-v12-integrated-kat` (`experiments/verify_r41_v12_kat.py`): `kat_bad=0`, `g_ts128=74624`, `g_eval_outer=15594`, `g_pre15_chk=22`, `g_pre15_dual=28`, `g_qctx=6`, `g_dual_q=25`, `g_p15ctx=5`, `g_chk1_p15=20`, `g_carry=54`, `g_chkc15=2`, `g_f13_lo11=1943`, `g_r40_lo9=453`, `turboshake128_rfc_ok=1`
- `r41-v12-liveslot-bloom` (`experiments/verify_r41_v12_liveslot_bloom.py`): `k_live=104`, `max_bl_pop=98`, `pop_ok=1`, `live_recall_ok=1`, `dummy_slot_hits=0`, `ndr=1024`, `pass_bl0=190`, `pass_bl3=1`, `pass_bl6=0`, `rand_exact_hits=0`, `live_guard_ok=1`


### Table 4.0B (v15e): Verbatim Build Transcript of the Exhibited C99 Source (answers memory-bound audit finding F-COST-02)
Reproduce: extract the single ```c fence above to `r41_b31_routeB_twophase_v12e.c` (`263,050` B, SHA-256 `7c6fbecee614668c2288885cea9c9349308a1eef0593500277a528f2752c02bb`), then `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r41_b31_routeB_twophase_v12e.c -o r41_v12.o` with `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (exit 0, no warnings). The resulting object has SHA-256 `f9b18c0b8c31c5fa09b7ea9229e77c80e56cf9881d6beb1db0099a355493aaa6`.
`size -A r41_v12.o` (verbatim, bytes): .text 210364 0; .data 0 0; .bss 680208 0; .comment 39 0; .note.GNU-stack 0 0; .note.gnu.property 32 0; Total 890643. `nm -u r41_v12.o` prints 0 symbols. Same toolchain check: the previous scored source (v15c, SHA-256 `3713ca60...`) builds with `.text=210350` / `.bss=680208`, exactly the figures the v15c proof printed; the 2q-SG source of this package differs from it by the two C statements at L3797 and the `me4_1q` forbid mask, which adds 1 byte of `.text`, and by two per-window counter resets at the head of `run_window_r41` (`g_win_n_f5f16=0u;g_win_n_g1=0u;`, +14 B).
`-fstack-usage` (`r41_v12.su`, 71 functions) top entries (bytes): `phase1_close_f13_survivor=848`; `eq14_leaf_v10=824`; `confirm_candidate_r41=624`; `run_window_r41=512`; `eq14_leaf_full32=320`; `dfs_T_b3=256`; `dfs_D1_b24=256`; `dfs_D0_b24=256`.
These are the inputs of Table 4.0 (`.bss` 680,208; `.text` 210,364; `.note.gnu.property` 32; `.su` maximum entries as listed; total `899,548` B, spare `149,028` B): every compiler-dependent figure in Tables 4.0/4.1 can be regenerated from the exhibited source with the stated command and no participant-reported number.

### Scope Of Executed Evidence And Success Margin (v15e; answers CRYPTO-F5 / F-EXP-01..05 / F-COST-01 / CRYPTO-F4)
- No experiment produces a full 41-round collision: that is a computation of about 2^115.136698706578 gates. The returned message pairs of `r41-b31-fips-s27-witness`, `r41-v6h-h6-panel` and `r41-v6h-h1-h2-live` satisfy an 8-bit digest-XOR mask event only (`reduced_mask_bits=8`, `p2_prefix_hits=10` in Section 9) and have unequal full digests. They are consistency checks of the construction, not a witness; the full collision is claimed only through the exact final equality test of `confirm_candidate_r41` (C L3999 onward) and the counted costs.
- All success statements remain conditional on the declared heuristics H1-H11 (experiments enter no bound; the organizer experiments disclaim full-scale probability inference). v15e raises the lowest printed 99% LCB from `0.390001` to `0.395001` (visible margin `0.005001`); under a `-0.05 b` adverse online shift the fixed-count figures are p_os99 `0.394204`, p_eb99 `0.390008`, `coh_min` `0.384571`, and under `-0.10 b` p_os99 `0.383788`, p_eb99 `0.376819`, `coh_min` `0.374324` (the `-0.10 b` p_eb99 is below `0.39`: the margin covers about `0.05 b`, not `0.10 b`; the table above reports p_os99).

### 2q-SG (v15f): What Changed In The C Source And Why The Per-Core Success Doubles
- C (L3797, L3832): `g_pp_core_ve4` and `g_pp_core_me4` drop bit 20 (`r11_dk = 1<<20`): `CORE_ME4 = 0x200c2000`, `CORE_VE4 = 0x20040000` (the 1q values `0x201c2000` / `0x20140000`); `E_top` (L3822) becomes `0xa547d53a` and `RING_CE` follows; the k6-support mask `forbid` keeps the 1q mask (`me4_1q`). All other users read the runtime globals (Phase-1 core check L1474, Phase-2 guard L4072).
- Exact SG mass: the Phase-2 guard accepts a candidate when `w17` satisfies `ds0_add(w17,2^31) = -DW16`, `ds1_add(w17,2^31) = -DW12` and `((ce + w17) & CORE_ME4) == CORE_VE4`. The first two define a set of exactly `2^26 = 67,108,864` values of `w17` (exhaustive scan); for every one of 300 random `ce` the mask keeps exactly `2^21 = 2,097,152` of them with the 1q mask (5 bits) and `2^22 = 4,194,304` with the 2q mask (4 bits): per-core acceptance x2.0000. The panel's `R_core = sum_sg_64/SG_REF` is therefore multiplied by exactly 2 (`verify_r41_v6h_h6_panel.py`: `Rc=2.0*sg64/SG_REF`; printed `R_mean` doubles).
- Path validity of the added half (`E17` bit 20 = 0, `E17 = 0xa547d53a`): 14.4M draws per family, rounds 18-40, exhibited-C constants (`A17 = 0xbe7ef372`, `RW17 = 0x742c1f64`): 0 round-18 failures for both; low-8 digest-difference-zero rate 0.003905 (1q) vs 0.003928 (2q), ratio 1.0059 (sigma 0.6%), `t8` 222 vs 217. The tail survival `pfl` is therefore kept at the archival panel's value (heuristic H5/H6 extended to the 2q half; a fresh 2q panel is not provided).
- Per-window caps (v15f): `g_win_n_f5f16` (cap `R41_CAP_F5_F16` = 2) and `g_win_n_g1` (cap `R41_CAP_G1` = 3) were declared at L680-L681 but never reset, so they capped the whole run (about 2 F5-passing and 3 full-compress attempts) while the ledger rows A4b / A4c (524,288 / 786,432 per macro = 2 / 3 per window) and Table 4.2 price them per window. They are now reset at the head of every `run_window_r41` (`g_win_n_f5f16=0u;g_win_n_g1=0u;`, one line, no line shift); the ledger changes only through `p2_ctrl_wb_frame_direct` (A2_s15_hoist_preload `wb` 3200 -> 3264 per window: two u32 stores x 262,144 windows x 3 g = +50,331,648 g per macro).
- Effect: with `R_core` doubled the success formula needs about half the Phase-2 macros; `P1_G_WIN` is re-optimised (windows x1.036, `lam_LCB` 156.5395) and `R41_G_MACRO` re-solved so that the lowest printed LCB is `0.395001`.