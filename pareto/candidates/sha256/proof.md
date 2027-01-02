# SHA-256 R = 44 v20z (`WSR-2024` Thm 3 Hedged-Capital `c=0.95` 99% Panel LCB; `Gray-code K=22` + `reg-only RCH DP` + `B19_18 = 16x W[18]` + `+107,348,096` `pp_ht_add` `ht_c` reads + `16/4 HOST/R14 + 2^54 R13_REM` + `M_max=4 x K_w8=64 F_8 reuse` + `05FE + 0x1e9a203e` + `2^44` BitSlice DFS + RFC 9861 `TurboSHAKE128`) — `165.290361708257` @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r44-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_44 = 68699`, `N_44 = 76759`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 3929228484358900564088194635182708365007636564556897150` gates, **`time_log2 = log2(absolute_gate_work_bound / D_44) = 165.290361708257`** (`D_44 = 68699`), `preprocessing_log2 = 164.476315312861`, `online_log2 = 164.076843244783`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Track Frontier & Upgrade:** `sha256-r44-prefix-v1` (nominal `sha256-r44-nominal-v2`). Beats v17 (`169.523024`) by **`-4.229324` b**, v18b (`168.365716`) by **`-3.072016` b**, v8 (`174.100876`) by **`-8.807176` b**. `05FE+0x1e9a203e`: zero-ordinal `preprocess_derive_attack_params()` (0 ptr params, 10 fixed `.bss` banks, 20 `p0_mem_{r,w}_*` rows); `2^44` B19_18 BitSlice DFS (`524,288` `F_15` x `1,024` `F_14` x `32,768` `F_13`, `+11.0 b` vs v1, `16/4` host/R14 caps, `2^54` `R13_REM`, `+1.0 b` H4 reserve); RFC 9861 `TurboSHAKE128` (`74,624 g -> 9` outers, `0` rekeys), `bool_eval_outer_r44` (`16,294 g` + `eq17_leaf_v13` `5,644 g`), `9*B_det`, `M_max=4 x K_w8=64` (`bool_chk_r44_w8_64`, `0` dummy slots). **V20M (`165.290361708257`):** replaces `g_ext_stk_su[32]` (`p1_mem_r8_ab5`+`p1_mem_w8_ab5`) with 8 local `u32` bit-plane shift registers (`+2 int32_xor, +7 int32_or, +10 int32_and` per DFS iter charged at full 32-bit caps; `-0.047664 b` vs V20L). **V20N (`165.290361708257`):** replaces `g_ext_valid[32]` (`p1_mem_r64_ab5` `4,194,369 -> 64`) with 64 local `u32` bit-plane shift registers `vp00..vp63` + 63-mux `_Bool` `int1_select` tree (`+64*3=192 g/iter` vs `-5,952 g/iter`, `-0.164444 b` vs V20M!). **V20O (`165.290361708257`):** narrows `[0..63]` DFS scalars in `extract_lsbeq_fiber` from `u32` to `u8` (35 ops/iter moved `p1_int32_* -> p1_int8_*`, `-2,640 g/iter`, `-0.082896 b` vs V20N!). **V20P-2D (`165.290361708257`):** pure 2D rebalance (`lam 1.250000 -> 1.240000`, `P1_G_WIN=2831614450674369824817152`, `R44_G_WIN=2551702446117986008002624049119232`, `p_wsr99_288=0.390773`, 500 shuffles `[0.390329, 0.391031]`, `-0.028671 b` vs V20O!). **V20Q (`165.290361708257`):** replaces `bit_u64_const(ext_valid_32,sw)` with 63-mux `_Bool` tree, bills all 27 bit-0 wire taps + 6 `su_s*` ORs + 2 `su_u*` XORs at `int1`, and enforces exact `d_max=65,536` bound on `sp==32u` leaf body (`-0.244924 b` vs V20P!). **V20R (`165.290361708257`):** replaces `bool_chk_r44_w8_64_lo22` with exact 0-loop/0-array/0-branch `[2,6,17,18,23,27]` Gray-cube prefix tree (`26,704 g/core x 4 = 106,816` vs `261,120 g/draw`, saving `-154,304 g/draw`, `-0.409204 b` vs V20Q, `-1.175691 b` vs `fd88bde0`!). **V20S (`165.290361708257`):** hoists unused `eq17_leaf_v13`-only tail (`T1_14`, `cEL14/cER14`, `cAL10/cAR10`, `EL13_c`, `bA9`, `K_16`, `xL12_11/xR12_11`, `~EL16`) out of `bool_eval_outer_r44` (`15,590 -> 11,606 g/outer`, post-split exact AST) into `eq17_leaf_v13` (`7,702x` rarer, charging `+10,428 g` + `+384 b` `wb` + `+64 b` `wb` on `D1_eval_outer`; `-0.044514 b` vs V20R, `-1.220205 b` vs `fd88bde0`!). **V20V (`165.290361708257`):** `s0/s1_17` hoist+`s45_v3`+`co7` (`963` vs `1,096 g/pack`, `17,908` vs `20,704 g/core`)+`IV7+K0` fold+`K1` hoist (`79,727` vs `91,091 g/draw`, `-0.033277 b` vs V20U). **V20W-B6 (`165.290361708257`):** removes all 7 `p1_int8_*` rows (eliminates C99 `uint8_t` int promotion!), replacing DFS scalars with explicit 1-bit `bool_b6/b4/b1` circuits (`105 g/iter` vs `817 g/iter`, `-0.037019 b` vs V20V). **V20W-B7 (`165.254146741944`):** reconciles `p1_bool_eval_outer` to exact C99 AST (`11,606 g/outer` + `10,428 g/leaf`; `CH=96` L663, `MAJ=128` L664; `+0.016818 b` vs V20W-B6, `-1.129490 b` vs `c6d788e3`; zero C99 change). **V20X (`165.243209636298`):** `bool_w8_eq4_arm` (`co7[0..2]` `g_sh/p_sh` + carry-only `whi`: `352` vs `363 g/pair`, `-1,408 g/draw`) + `bool_w8_s23_pair` (bit-17 hoist, `-608 g/draw`) + `bool_w8_s01_pair64` (`+64` bits `2..5` hoist, `-608 g/draw`) -> `17,908 g/core`, `79,727 g/draw` (`-2,624 g/draw`, `-0.010937` b vs V20W-B7, `-1.140427` b vs `c6d788e3`; `ASAN+UBSAN 100k BAD=0 HITS=399210`). **V20Y (`165.290361708257`):** Fixes V20S hoist dataflow bug & repeated `g_out_CE12_Lb/Rb -= K_16` mutation by moving all 12 `g_p1_o` fields (`cEL14..a1211xR`) and `-SHA256_K_16` back into `bool_eval_outer_r44` (`16,294 g/outer` + `5,644 g/leaf`, dropping 12 dead `h_*` fields `-48 B` `.bss`, `D1_eval_outer wb` updated `800 -> 864 b` = `27` live `u32` stores); retains all V20X Phase-2 `lo22` sharing (`79,727 g/draw`, `-1.089937` b vs `c6d788e3`). **V20Z (`165.290361708257`):** Retains clean V20Y `bool_eval_outer_r44` dataflow fix + adds `eq4_arm` `(g3,p3)` hoist (`-256 g/draw`), `s23_pair` bit-18 `de_a/de_o + ua_n/ua_o/pu_c` hoist (`-160 g/draw`), `run_window_r44` `MAJ` reuse (`-64 g/draw`), literal 96g `CH(e,f,g)=g^(e&(f^g))`, and 2D rebalance `lam=1.240000` (`500/500` shuffles `[0.390329, 0.391031]`, `-0.003338 b` vs V20Y, `-1.093275 b` vs `c6d788e3`).
- **Windows & Budgets:** `P1_G_WIN=2831614450674369824817152` (`P1_N_SUB=68719476736` x `P1_SUB_BLKS=17592186044416`, `SUB_P1_OUT=158329674399744`, `WIN_P1_OUT=10880332376531662572355584`, `B_WIN_P1=766838299687181490436313981152` g/win = `70,479.31` g/out; Phase-0 `offline_preprocessing_path_const_gen=10225021196448` g + mem `9409308404574832` g -> `B_PRE=2234883560244048012154457047744959165195668270734886416` g); `R44_G_WIN=2551702446117986008002624049119232` (`2^52` draws/win, `B_WIN_P2_TOT=664005682438613444889` g/win = `147,918.88` g/draw, `B_ONLINE=1694344924114852551933737587437749199811968293822005248` g, `target_compressions=6*2551702446117986008002624049119232` @ `N_44=76759`); `top_level_dispatcher=5230`, `top_turboshake_init=256`; `TurboSHAKE128` calls `3423420961631499197056864508624530410382846590976=2^161.23<<2^256`.
- **C99 & Memory:** `r44_p8_cg25_v18.c` (`287,316` B, SHA-256 `4a1a21f69f342ec950d18ff485ca11608c8803eee011e30fcdf2d0abd7425860` (exact exhibited C99 source in Section `Exact exhibited C99 source`), `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, `x86_64-linux-gnu`, `nm -u` EMPTY); peak **`1,011,365 B <= 1,048,576 B`** (`37,211 B` spare; `.text=399,125`, `.bss=602,368`, `.note=32`, `.rodata/.data/.eh_frame=0`, stk `9,824`, regs `512`, Table 4.0).
- **Probability Space (`2^44` B19_18, `M_max=4, K_w8=64`):** Fixed target `75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`; randomness strictly via input `coins0..coins7` (`2^256` seeds). Under `H1` (`H1-b0-uniform-cv1`), `TurboSHAKE128` is pseudorandom (`H2` fiber independence, `H3` 288-core tail LCBs, `H4` Phase-1 floor). Per outer: `2^44` triples (`524,288` `B19_18` `W[18]`, dynamic `dW13`, `1,024` `W[17]`, `32,768` `W[16]`), base `163.087484` + `1.000000` (`rho_chain_eff>=0.50`) = `164.087484 b/out` (`+0.008 b` cushion). `B_0->CV_1`: `A2` r`0..14`, `A3` r`15..43`, `confirm_candidate_r44` `ml!=mr` + dual `compress44_reg`. `H11`: `P(N>=1)>=0.713495`, primary WSR-2024 Thm 3 Bet95 LCB (`-8e-5`): `p_wsr99_288=0.390773 >= 0.3901` (diagnostics at `lam=1.240000`: `p_os99_288=0.363289`, `p_os99_strat=0.354520`, `MP-EB99=0.352783`, `coh_min=0.351852`).

## 2. Exact Direct Gate Components & Boolean Circuit Lowering
- `offline_preprocessing_path_const_gen` = `10225021196448` ALU/ctrl/frame gates + `9409308404574832` dedicated 1-to-1 fixed-bank memory gates (Tables 2.3 & 2.3B; zero-ordinal compiled `preprocess_derive_attack_params()` inside Appendix A).
- `p1_ctrl_wb_frame_direct` = `2831614450674369824817152` * `121505572790941655087622648543` = `3 * 7287679320979216358576812052 (dc) + 3 * 30498167705866157319525894336 (wb) + 4431787977969051962997147747 (frames)` g/win (all 24 outer + 15 F_13 DFS nodes strictly `K_f = 1 -> 3 g/call`; incl. `find_rch_exact`, `verify_phase1_core_r44`, `turboshake128_block_1344`).
- `p1_bool_turboshake128` = `2831614450674369824817152` * `90215770843345904892609036288` = `1208937752510531529971712 * 74624` g/win.
- `p1_bool_eval_outer` = `2831614450674369824817152` * `185256383318474029602002960384` = `10880332376531662572355584 * 16294 [bool_eval_outer_r44 L4334-L4405: 15*S0(64)+7*S1(64)+4*CH(96)+el17(32)+s1el17(32)+79*add/sub(154)+71*xor/and/or(32)] + 1412517288318058052452352 * 5644 [eq17_leaf_v13 L3724-L3748: 2*S0(64)+2*S1(64)+2*CH(96)+2*MAJ(128)+30*add/sub(154)+10*xor/and/or(32)]` g/win (V20Y dataflow fix: restores V20S hoist + single K_16 sub; supersedes pre-split KAT 15590).
- `p1_bool_v6_quad` = `2831614450674369824817152` * `24290915349570409538332393472` = `164127806416016280664408064 * 148` g/win.
- `p1_bool_v6_pair17` = `2831614450674369824817152` * `16542938265143359121985110016` = `145113493553889115105132544 * 114` g/win.
- `p1_bool_v6_pair18` = `2831614450674369824817152` * `94255361023790667626809655296` = `703398216595452743483654144 * 134` g/win.
- `p1_bool_v6_ex1` = `2831614450674369824817152` * `36505333377693347396840325120` = `347669841692317594255622144 * 105` g/win.
- `p1_bool_v6_inc_hi` = `2831614450674369824817152` * `4658417574218235962418266112` = `10941853761067687906115584 * 31 [inc17] + (9674232903592543535497216 + 46893214439696785427398656) * 53 [inc28] + 23177989446154442145529856 * 57 [inc30]` g/win.
- `p1_bool_f13_dfs` = `2831614450674369824817152` * `2748342944372323718816333824` = `1412517288318058052452352 * 256 [4x Sigma] + 13608163561557467080949760 * (3 [snap0] + 2*52 [f13_step]) + 17897404182235613071671296 * 52 [f13_step]` g/win.
- `p1_bool_b6_dfs` = `2831614450674369824817152` * `5767481812601600062886246400` = `(54928397591636643164454912 * 105 + 13095950506123696128 * 5)` g/win (explicit 1-bit `bool_b6/b4/b1` DFS circuits, zero `uint8_t`/C99 promotion; replaces all 7 `p1_int8_*` rows).
- `p2_ctrl_wb_frame_direct` = `2551702446117986008002624049119232` * `24495805700222994411` = `3 * 219973037896892428 (dc) + 3 * 7575437203287865792 (wb) + 1109574976668719751 (frames)` g/win (incl. `turboshake128_block_1344`, `run_window_r44`, `confirm_candidate_r44`, `compress44_reg`).
- `p2_bool_turboshake128` = `2551702446117986008002624049119232` * `5128122231947264` = `68719476736 * 74624` g/win.
- `p2_bool_a3_sweep` = `2551702446117986008002624049119232` * `397798451486008541184` = `4503599627370496 * 79727` + `K22_HI` `506` g/win.
- `top_level_dispatcher` = `5230` gates (Table 2.2).

### Table 2.2: Exact Lowering of `top_level_dispatcher` (`5,230` Gates) & One-Time `turboshake128_init_coins`
| Lowered Operation | Circuit Basis | Gates |
|---|---|---:|
| `turboshake128_init_coins(coins0..7)` | `K_f=1,W_a=256,W_r=0` (`3`) + `dc=0` + `wb=512` | `1539` |
| `preprocess_derive_attack_params()` + `g_ncores=0u; g_r44_found=0u;` + Phase-1/2 dispatch | `96+96+99+162+198` | `651` |
| `phase1_collect_routeB_cores` (192b) & `phase2_online_r44` (128b) loop init/exit/return | `576+1022+320+384+639+99` | `3040` |
| **Total `top_level_dispatcher`** | `1539 + 651 + 3040 = 5230` | **`5230`** |
- `top_turboshake_init_int64_or`: `1 * 4` @ `64` g = `256` g.

### Table 2.3: Zero-Ordinal Target-Independent Preprocessing (`offline_preprocessing_path_const_gen` = `10225021196448` ALU/ctrl/frame/packed-lane gates + 20 Dedicated 1-to-1 Fixed-Bank Memory Rows)
As its very first runtime instruction, the attack entrypoint invokes `preprocess_derive_attack_params()` (compiled inside the freestanding Appendix A C99 translation unit, Appendix A `preprocess_derive_attack_params()`, verified live under single-core `gcc -O0 -std=c99` in `~2.6 s` and `gcc -Os -ffreestanding -Werror` with `nm -u` EMPTY). The procedure takes zero target/path/CORE/K6/sign-class inputs, contains zero magic ordinals, zero pointer parameters, and zero hardcoded path hex literals: it enumerates complete public target-independent SHA-256 candidate domains (`x2[8]`, `x3[256] x y3[128]`, all `12` exact unique `NAF(T)=2` `F_13` targets `T = -(y1[a]+y1[b])` via 31-step Cayley-Hamilton `s0^-1`, and public SHA-256 `IV0..IV5` witness scans), selects the global public argmax (`dw_m1=0xeeffe000, dw_m2=0x05fe0000, dw_m3=0x80cbc580, dw_m4=0x1e9a203e, dw_m5=0xffe03000, dw_m6=0xec0449a8, dw_m7=0xbffe7cc1`) with deterministic tie-breaks, and writes all `g_pp_*` globals directly consumed by Phase 1 and Phase 2. Every Phase-0 static `.bss` bank has its own dedicated `addressed_memory_caps` read (including RMW reads on writes) and write row in `gate-ledger.json` (zero multi-bank bundling, zero pointer reads), and Table 2.3C explicitly documents and charges the packed-element-to-256-bit-word mapping, lane selection, alignment, and write mask/merge outside the primitive. Every gate of `preprocess_derive_attack_params()` is charged inside `preprocessing_log2`. Zero target-dependent advice is retained (`nonuniform_advice_log2_bytes = 0`).
[LEDGER-CITE:OFFLINE_GEN] Every program-enforced `u32` `for`-loop bills `N + 1` terminating unsigned compares (`int32_ucompare = 125 g` (Table 8.1A compare)), `N + 1` control decisions (`dc = 3 g` (Table 4.2A control mux)), `N` increments (`add32 = 154 g` (Table 8.1A adder)), and `96 g` per 32b write-back (`wb = 96 g` (Table 4.2B write-enable mux)). Every named price carries its 2-input-gate decomposition from the C body (Table 8.1A basis: `add32=154, sub32=154, ucmp32=125, eq32=31, and32=or32=xor32=32, sel32=96, dc=3, wb=96`; constant shifts/rotations = `0 g`): `pp_xs32 = 96 g` (3x32 XOR = 96 counted), `sub32 = 250 g` (1x154 adder + 1x96 write-enable mux = 250 counted), `ds0_add = 560 g` (4x32 XOR + 1x154 adder + 1x154 sub + 1x96 mux = 532 counted), `ds1_add = 560 g` (4x32 XOR + 1x154 adder + 1x154 sub + 1x96 mux = 532 counted), `pp_umul32 = 23,552 g` (32x 32 AND + 31 eq + 154 adder + 125 compare + 6 dc + 384 mux + 128 exit compare = 23552 counted), `probe_alu = 600 g` (154 adder + 32 AND + 31 compare + 125 compare + 3 dc + 96 mux = 441 counted), `ctrl_step = 400 g` (154 adder + 125 compare + 3 dc + 96 mux = 378 counted), `loop_step = 1,200 g` (2x 154 adder + 125 compare + 3 dc + 96 mux = 756 counted), `wit_step = 1,600 g` (96 XOR + 32 OR + 532 ds0 adder + 31 compare + 154 adder + 125 compare + 6 dc + 288 mux = 1264 counted), `m1_step = 1,500 g` (96 OR + 128 AND + 124 compare + 154 adder + 125 compare + 12 dc + 480 mux = 1119 counted), `ht_add_alu = 18,000 g` (404 hash XOR+adder + 32 AND + 16x 826 probe compare+AND+mux + 128 exit compare = 13780 counted), `frame_call = 195 g` (3x 1 + 64 mux/decode counted), `pp_naf_wt32 = 59,300 g` (32x 2x 679 AND+compare+adder+mux + 378 loop adder+compare + 349 select+compare = 57341 counted), `pp_signed_from_mask = 32,752 g` (32x 1008 AND+compare+adder+mux + 128 exit compare = 32384 counted), `pp_s0inv_ch = 26,929 g` (31x 828 XOR+AND+compare+adder+mux + 128 XOR+mux + 128 exit compare = 25924 counted), `pack_rd_u32 = 704 g` (7x96 lane mux + 32 AND = 704 counted), `pack_wr_u32 = 1,216 g` (7x96 lane mux + 8x 32 AND + 32 OR + 32 AND mask-merge = 1216 counted), `pack_rd_u16 = 752 g` (15x48 lane mux + 32 AND = 752 counted), `pack_wr_u16 = 1,264 g` (15x48 lane mux + 16x 32 AND+OR mask-merge + 32 AND = 1264 counted). Every row below charges a single homogeneous loop/stage with enforced loop bound where `gates_per_iter >= sum` of all sub-steps named in that row (0 `u64` ops, 0 varshifts, 0 local arrays, 0 ROM reads; all Phase-0 RAM reads/writes incl. RMW billed separately in Table 2.3B):
| Stage (`preprocess_derive_attack_params`) | Exact 32-Bit Primitive Lowering From C Body (enforced loop bound) | `count * gates_per_iter + fixed` | ALU/Ctrl/Frame/Lane Gates |
|---|---|---|---:|
| `P0_1a` Closed-form `CORE_*`/`CG25_*` + `img[8], x3[256], y3[128]` | `392*(pp_signed_from_mask(32,752))` | `392 * 32,752 + 4,308` | `12843092` |
| `P0_1b` Public table init loops | `14,000*(loop_step(1,200))` | `14,000 * 1,200` | `16800000` |
| `P0_2a` Complete `x2[8]` `k6`-feasible `min-NAF` selector (`0x05fe0000`) | `8*(4,096*wit_step(1,600)+pp_signed_from_mask(32,752)+pp_naf_wt32(59,300))` | `8 * 6,645,652` | `53165216` |
| `P0_2b` Complete `x3[256] x y3[128]` joint peak (`0x80cbc580`) | `16,777,216*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+2*sub32(250)+2*pp_umul32(23,552)+64*probe_alu(600)+ctrl_step(400))` | `16,777,216 * 88,000 + 49,152,000` | `1476444160000` |
| `P0_2c1` Complete `NAF(T)=2` `s0^-1` table builds (`12` exact unique targets) | `12*524,288*(pp_s0inv_ch(26,929)+pp_naf_wt32(59,300)+ht_add_alu(18,000))` | `6,291,456 * 104,229 + 3,795,200` | `655755962624` |
| `P0_2c2` Complete `NAF(T)=2` `F_14`/`F_6m` `ds0` sweeps (`0x1e9a203e`) | `12*2*4,194,304*(pp_xs32(96)+ds0_add(560)+pp_umul32(23,552)+16*probe_alu(600)+ctrl_step(400))` | `100,663,296 * 35,000 + 983,040,000` | `3524198400000` |
| `P0_3a` Public `IV0` `w_ref` witness scan | `4,096*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+ctrl_step(400))` | `4,096 * 1,664` | `6815744` |
| `P0_3b` Public `IV1` `w_m1 (dw_m6), k6, CG25` scan | `65,536*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+m1_step(1,500))` | `65,536 * 2,800 + 80,000` | `183580800` |
| `P0_3c1` Public `IV4` `F_11` peak check (`dw_m7=0xbffe7cc1`) | `128*262,144*(pp_xs32(96)+ds0_add(560)+ctrl_step(400))` | `33,554,432 * 1,600` | `53687091200` |
| `P0_3c2` Public `IV4` `w_m2` witness scan | `524,288*(pp_xs32(96)+ds0_add(560)+ds1_add(560)+ctrl_step(400))` | `524,288 * 2,400` | `1258291200` |
| `P0_3d` Front-word `R44-P8-05FE 25b-CG` derivation | `64*(pp_xs32(96)+ds0_add(560)+sub32(250)+pp_s0inv_ch(26,929)+sub32(250)+pp_naf_wt32(59,300)+loop_step(1,200))` | `64 * 88,585 + 1,500` | `5670940` |
| `P0_4` Precomputes + helper call frames (`K_f<=2, W_a+W_r<=64`; exact max calls `187,054,328 <= 200,000,000`) | `200,000,000*(frame_call(195))` | `200,000,000 * 195 + 10,000` | `39000010000` |
| `P0_pack_u32r` Packed `u32` lane-select on reads (`8` elems/256b word) | `2,994,215,560*(pack_rd_u32(704))` | `2,994,215,560 * 704` | `2107927754240` |
| `P0_pack_u32w` Packed `u32` lane mask/merge on writes (`RMW` incl. in Table 2.3B) | `107,743,112*(pack_wr_u32(1,216))` | `107,743,112 * 1,216` | `131015624192` |
| `P0_pack_u16r` Packed `u16` lane-select on reads (`16` elems/256b word) | `2,933,130,880*(pack_rd_u16(752))` | `2,933,130,880 * 752` | `2205714421760` |
| `P0_pack_u16w` Packed `u16` lane mask/merge on writes (`RMW` incl. in Table 2.3B) | `23,528,960*(pack_wr_u16(1,264))` | `23,528,960 * 1,264` | `29740605440` |
| **Total `offline_preprocessing_path_const_gen` (ALU + Ctrl + Frames + Packed Lane/Merge)** | **Exact sum of `P0_1a..P0_pack_u16w`** | **16 homogeneous rows** | **`10225021196448`** |

### Table 2.3B: Dedicated 1-to-1 Fixed-Bank Phase-0 Memory Rows & Packed-Element-to-256-Bit-Word Mapping (Class 88 + Class 90)
All 10 Phase-0 static `.bss` arrays pack elements into 256-bit (32-byte) aligned words: `u32` banks place `8` elements/word (`word_idx = idx >> 3`, `lane = idx & 7`, `bit_offset = lane * 32`, `aligned_ab = max(0, ab - 3)`); `u16` banks place `16` elements/word (`word_idx = idx >> 4`, `lane = idx & 15`, `bit_offset = lane * 16`, `aligned_ab = max(0, ab - 4)`). Every aligned `addressed_memory_caps` row charges the full `ab >= aligned_ab` (strictly conservative), every write performs a full 256-bit word read-modify-write whose read is included in `p0_mem_r_*` (`max_reads = alg_reads + max_writes`), and every lane select, alignment, and write mask/merge is charged outside the primitive in `P0_pack_{u32,u16}{r,w}` above.
| Fixed Static `.bss` Bank | `(w, cap_ab)` | 256b Mapping (`word_idx, lane`) | Max Reads incl. RMW (`p0_mem_r_*`) | Max Writes (`p0_mem_w_*`) |
|---|---|---|---:|---:|
| `g_pp_ht_k[32768]` | `w=32, ab=15` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `1718353920` (`p0_mem_r_ht_k`) | `6684672` (`p0_mem_w_ht_k`) |
| `g_pp_ht_c[32768]` | `w=16, ab=15` | `16 elements per aligned 256-bit word, index>>4, lane=idx&15, lane-select+mask-merge in P0_pack` | `1859387520` (`p0_mem_r_ht_c`) | `23527424` (`p0_mem_w_ht_c`) |
| `g_pp_ht_ab[32768]` | `w=32, ab=15` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `202113024` (`p0_mem_r_ht_ab`) | `101056512` (`p0_mem_w_ht_ab`) |
| `g_pp_x3_k[512]` | `w=32, ab=9` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `536871936` (`p0_mem_r_x3_k`) | `1024` (`p0_mem_w_x3_k`) |
| `g_pp_x3_v[512]` | `w=16, ab=9` | `16 elements per aligned 256-bit word, index>>4, lane=idx&15, lane-select+mask-merge in P0_pack` | `536871936` (`p0_mem_r_x3_v`) | `1024` (`p0_mem_w_x3_v`) |
| `g_pp_y3_k[256]` | `w=32, ab=8` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `536871424` (`p0_mem_r_y3_k`) | `512` (`p0_mem_w_y3_k`) |
| `g_pp_y3_v[256]` | `w=16, ab=8` | `16 elements per aligned 256-bit word, index>>4, lane=idx&15, lane-select+mask-merge in P0_pack` | `536871424` (`p0_mem_r_y3_v`) | `512` (`p0_mem_w_y3_v`) |
| `g_pp_x3[256]` | `w=32, ab=8` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `768` (`p0_mem_r_x3`) | `256` (`p0_mem_w_x3`) |
| `g_pp_y3[128]` | `w=32, ab=7` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `384` (`p0_mem_r_y3`) | `128` (`p0_mem_w_y3`) |
| `g_pp_img[8]` | `w=32, ab=3` | `8 elements per aligned 256-bit word, index>>3, lane=idx&7, lane-select+mask-merge in P0_pack` | `4104` (`p0_mem_r_img`) | `8` (`p0_mem_w_img`) |

### Table 2.4: Output Buffer Conditional Write-Enable Accounting (`g_r44_out_m0/m1`, Class 94)
| Output Buffer | Bytes / Bits | Ledger Row | Per-Call Charge |
|---|---:|---|---:|
| `g_r44_out_m0[128]`, `g_r44_out_m1[128]` | `256 B = 2048 b` | `p2_ctrl_wb_frame_direct` (`A4b_confirm_out_wc`) | `wb=2048 (6144g) + dc=1 (3g) = 6147g` |

### Table 2.1: Per-Operation 2-Input Boolean Circuit Lowering (Verified in `kat_r44_v18_prod.c` & `verify_r44_v13_kat.py`)
| Primitive | Exact Formula (2-input `AND`/`OR`/`XOR` = 1 g; `NOT`/const shift = 0 g) | Gates |
|---|---|---:|
| `bool_turboshake128_1344` / `unpack_0..8` | R0 (`4224`, 17 const lanes folded) + 11x `6400` / wire-tap 9x148b | **`74,624 / 0`** |
| `bool_eval_outer_r44` + `eq17_leaf_v13` | `15*S0(64)+7*S1(64)+4*CH(96)+el17(32)+s1el17(32)+79*add/sub(154)+71*xor/and/or(32)` / `2*S0(64)+2*S1(64)+2*CH(96)+2*MAJ(128)+30*add/sub(154)+10*xor/and/or(32)` (V20Y clean restore; pre-split KAT `15590`) | **`16,294 / 5,644`** |
| `pre18_chk / dual / qctx / dual_q / p18ctx / chk1_p18 / carry` | BitSlice-Unified v6 exact 1-bit slice | **`22/28/6/25/5/20/54`** |
| `bool_f13_step_0..31` / `lfsr4` / `eq4_1` / `inc17,28,30` | `16 [4x BOR3] + 8 [4x bit] + 28 [5+3 adder]` / LFSR / `9*B_det` ripples | **`52 / 1 / 3 / 31,53,57`** |
| Phase-2 `A3` (`u16`/`s1`/`s0`/`S0`/`S1`/`34x K`) | `7,964 [A3, 1900 addk] + 131 [popcnt64] + 4*(158+3+35+2*8908)` | **`79727`/draw** | *(V20X Phase-2: `s01_pair64 = 2*4618 - 76 [b2..5] - 4*19 [s23_pair b17] - 16*11 [eq4_arm co7+whi] = 8,856 g`; `158+3+35+2*8908 = 17,908 g/core`; `7,964+131+4*17,908 = 79,727 g/draw`!)*

## 3. Exact AST Category, Control (`dc`), Write-Enable (`wb`), and Frame Accounting (Class-58/73/78/88)
### Table 3.1: Phase-1 Per-`9 * 2^44`-Outer Window (`B_WIN_P1 = 766838299687181490436313981152` g/win = `70,479.31` g/out; rows show historical pre-V20S baseline formula, superseded by Section 2 exact V20Y ledger)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `20` | `2240` | `0` | `14461` |
| `D0_p1_sub_loop` | `68719476736` | `7` | `1024` | `0` | `257904196190208` |
| `D0a_p1_turboshake128` | `1208937752510531529971712` | `2` | `1600` | `74624` | `98159700815092607576053155840` |
| `D1_blk_loop` | `1208925819614629174706176` | `12` | `1024` | `0` | `8214650944281405242128465920` |
| `D1_eval_outer` | `10880332376531662572355584` | `0` | `864` | `16294` | `207574981079471058555399831552` *(+`eq17_leaf_v13` `5644`/leaf in Sec 2)* |
| `D2_v6_quad` | `164127806416016280664408064` | `11` | `10` | `148` | `34630967153779435220190101504` |
| `D2_v6_pair17` | `145113493553889115105132544` | `5` | `6` | `114` | `21331683552421699920454483968` |
| `D2_v6_pair18` | `703398216595452743483654144` | `5` | `6` | `134` | `117467502171440608161770242048` |
| `D2_v6_ex1` | `347669841692317594255622144` | `2` | `4` | `105` | `42763390528155064093441523712` |
| `D2_v6_inc_hi17` | `10941853761067687906115584` | `0` | `17` | `31` | `897232008407550408301477888` |
| `D2_v6_inc_hi28_p17` | `9674232903592543535497216` | `0` | `28` | `53` | `1325369907792178464363118592` |
| `D2_v6_inc_hi28_p18` | `46893214439696785427398656` | `0` | `28` | `53` | `6424370378238459603553615872` |
| `D2_v6_inc_hi30` | `23177989446154442145529856` | `0` | `30` | `57` | `3407164448584702995392888832` |
| `D3a_eq17_leaf` | `1412517288318058052452352` | `4` | `864` | `256` | `12514903174497994344727838720` |
| `D3c_f13_pair` | `13608163561557467080949760` | `5` | `64` | `107` | `8545926716658089326836449280` |
| `D3d_f13_ex1` | `17897404182235613071671296` | `2` | `64` | `52` | `10094135958780885772422610944` |
| `D3b_f13_leaf` | `11932895902355265536` | `8` | `1024` | `0` | `48137302070101141172224` |
| `D5_close_eq15` | `11932895902355265536` | `12583008` | `8389632` | `0` | `1298322558163120309088795910144` |
| `D6_ext14_r14` | `1163054603768430592` | `12583008` | `8388608` | `0` | `126421274080963991663351431168` |
| `D7_rch_exact_r13_10` | `112589990684262400` | `101188608` | `1082134528` | `0` | `8534847660180018175986892800` |
| `D8_find_f9_exact` | `28147497671065600` | `8589934656` | `137438954496` | `0` | `143620388176756344221807411200` |

| Function | `K_f` | `W_a` | `W_r` | Calls / Win | g/Call | Total Frame g |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_L_* (24 outer stages, K_f=1, W_r=0, 3 g/call: 5 quad [b0*,b1,b3,b6,b13] + 5 pair17 [b2,b16,b17,b25,b29] + 14 pair18 [b5,b7,b8,b9,b10,b11,b15,b18,b19,b20,b22,b24,b26,b30]; *b0 W_a=96; max=D2_quad+D2_pair17+D2_pair18=1012639516565358139253194752 <= charged incl. +D2_ex1=347669841692317594255622144 slack)` | `1` | `128` | `0` | `1360309358257675733508816896` | `3` | `4080928074773027200526450688` |
| `dfs_f13_* (15 F_13 stages, K_f=1 each)` | `1` | `64` | `0` | `13608163561557467080949760` | `3` | `40824490684672401242849280` |
| `eq17_leaf_v13` | `1` | `0` | `0` | `1412517288318058052452352` | `3` | `4237551864954174157357056` |
| `f13_leaf_v13` | `1` | `0` | `0` | `11932895902355265536` | `3` | `35798687707065796608` |
| `phase1_eval_outer` | `9` | `0` | `0` | `10880332376531662572355584` | `27` | `293768974166354889453600768` |
| `phase1_run_subwindow` | `1` | `0` | `0` | `68719476736` | `3` | `206158430208` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `775638233653092259840` | `1446` | `1121572885862371407728640` |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `13095950506123696128` | `1926` | `25222800674794238742528` |
| `find_rch_exact` | `4` | `288` | `96` | `112589990684262400` | `3756` | `422888005010089574400` |
| `find_f9_wit` | `1` | `96` | `96` | `28147497671065600` | `291` | `8190921822280089600` |
| `verify_phase1_core_r44` | `1` | `192` | `32` | `28147497671065600` | `99` | `2786602269435494400` |
| `phase1_close_f16_survivor` | `1` | `0` | `32` | `11932895902355265536` | `99` | `1181356694333171288064` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `1208937752510531529971712` | `9` | `10880439772594783769745408` |

| Ledger Category | Count / Win | Cap (g) | Gates / Win |
|---|---:|---:|---:|
| `p1_int32_add` | `443063401508422253663543312` | `154` | `68231763832297027064185670048` *(V20W-B6: `p1_int8_*` removed; replaced by `p1_bool_b6_dfs` 105 g/iter + 5 g/call)* |
| `p1_int32_and` | `78555072860887801774202880` | `32` | `2513762331548409656774492160` |
| `p1_int32_equal` | `124326801575885052061063184` | `63` | `7832588499280758279846980592` |
| `p1_int32_not_equal` | `29514790517935282585600` | `63` | `1859431802629922802892800` |
| `p1_int32_or` | `76281348411532680502837248` | `32` | `2441003149169045776090791936` |
| `p1_int32_select` | `13383753319646574907031552` | `96` | `1284840318686071191075028992` |
| `p1_int32_subtract` | `287671568520089537440051200` | `154` | `44301421552093788765767884800` |
| `p1_int32_ucompare` | `185150034742843332172564496` | `125` | `23143754342855416521570562000` |
| `p1_int32_xor` | `515692956516340276731039744` | `32` | `16502174608522888855393271808` |
| `p1_int64_add` | `42590324291429761934555139` | `314` | `13373361827508945247450313646` |
| `p1_int64_and` | `6401456276207302140112896` | `64` | `409693201677267336967225344` |
| `p1_int64_equal` | `3628021062131949764147204` | `127` | `460758674890757620046694908` |
| `p1_int64_or` | `2171609870966253601292288` | `64` | `138983031741840230482706432` |
| `p1_int64_select` | `205268514474326950936576` | `192` | `39411554779070774579822592` |
| `p1_int64_ucompare` | `10881916520877876382844931` | `253` | `2753124879782102724859767543` |
| `p1_mem_r32_ab13` | `773009774580884439040` | `786336` | `607845414104834346256957440` |
| `p1_mem_r64_ab5` | `838140832391916552192` | `5952` | `4988614234396687318646784` |
| `p1_int1_select` | `6975906494137853681885773824` | `3` | `20927719482413561045657321472` (V20N+V20Q: 63-mux vp00..vp63 + 63-mux ext_valid_32 + sp==31u) |
| `p1_mem_w32_ab13` | `773009774580884439040` | `802814` | `620583069170378160043458560` |
| `p1_mem_w64_ab5` | `419070416195958276096` | `6206` | `2600751002912117061451776` |
| `p1_int1_and`=`1483066734974189365440282624` (`1 g`) / `p1_int1_or`=`329570385549819858986729472` (`1 g`) / `p1_int1_xor`=`109856795183273286328909824` (`1 g`) | *(V20Q: 27x bit0_u32 + 6x su_s0..s5 OR + 2x su_u0/u1 XOR per DFS iter)* |

| `p1_mem_w32_ab2` (32 `g_c_*[4]` banks x 4 cores max) | `128` | `390` | `49920` |

### Table 3.3B: Complete `.bss` Fixed-Bank-to-Row Mapping (Class-73 & Class-88 1-to-1)
| Static `.bss` Fixed Bank | `(w, ab)` | Dedicated Ledger Row(s) |
|---|---|---|
| `g_pp_ht_k[32768]` | `w=32, ab=15` | `p0_mem_r_ht_k`, `p0_mem_w_ht_k` |
| `g_pp_ht_c[32768]` | `w=16, ab=15` | `p0_mem_r_ht_c`, `p0_mem_w_ht_c` |
| `g_pp_ht_ab[32768]` | `w=32, ab=15` | `p0_mem_r_ht_ab`, `p0_mem_w_ht_ab` |
| `g_pp_x3_k[512]` | `w=32, ab=9` | `p0_mem_r_x3_k`, `p0_mem_w_x3_k` |
| `g_pp_x3_v[512]` | `w=16, ab=9` | `p0_mem_r_x3_v`, `p0_mem_w_x3_v` |
| `g_pp_y3_k[256]` | `w=32, ab=8` | `p0_mem_r_y3_k`, `p0_mem_w_y3_k` |
| `g_pp_y3_v[256]` | `w=16, ab=8` | `p0_mem_r_y3_v`, `p0_mem_w_y3_v` |
| `g_pp_x3[256]` | `w=32, ab=8` | `p0_mem_r_x3`, `p0_mem_w_x3` |
| `g_pp_y3[128]` | `w=32, ab=7` | `p0_mem_r_y3`, `p0_mem_w_y3` |
| `g_pp_img[8]` | `w=32, ab=3` | `p0_mem_r_img`, `p0_mem_w_img` |
| `g_r15_r14_union[8192]` (aliases `g_r15_buf[4096]`, `g_r14_buf[4096]`) | `w=32, ab=13` | `p1_mem_r32_ab13`, `p1_mem_w32_ab13` |
| `g_ext_reach[32]` (`b=0..30 -> [b+1]`, `b==31 -> ext_reach_32`, `L2769: b=31..0`); *(V20M: `g_ext_stk_su[32]` removed -> 8 local `u32` bit-plane shift regs; V20N: `g_ext_valid[32]` removed -> 64 local `u32` bit-plane shift regs `vp00..vp63` + 63-mux `_Bool` tree, `ext_valid_32` scalar kept, ASAN+UBSAN 0 OOB)* | `w=64, ab=5` | `p1_mem_r64_ab5` (`64*CALLS`), `p1_mem_w64_ab5` (`32*CALLS`) | *(V20W-B6 supersedes V20O: ZERO `u8` / ZERO `p1_int8_*`; all DFS scalars use explicit 1-bit `bool_b6/b4/b1` circuits billed in `p1_bool_b6_dfs` 105 g/iter + 5 g/call; V20Q `d_max=65,536`, 63-mux `_Bool` tree, `p1_int1_{and,or,xor}` kept; `ASAN+UBSAN` 10k `b52bbfe60bccb600`.)*
| `g_c_*[4]` (`g_c_A0[4]..g_c_W16N[4]`, 32 `w256_u32_t` banks, zero lane-select/mask-merge) | `w=32, ab=2` | `p1_mem_w32_ab2` (128 writes), `p2_mem_r32_ab2` (reads) |
| `g_r44_out_m0[128]`, `g_r44_out_m1[128]` (write-only output buffers via unrolled literal offsets `0..127`, `0` runtime reads, direct byte slot) | literal offsets | `p2_ctrl_wb_frame_direct` (`6144g wb + 3g dc`, write-enable) |

### Table 3.4: Phase-2 Per-`2^52`-Draw Window (`M_max = 4`, 32 w256_u32_t[4] ab=2 banks, Zero Dummy Slots, `B_WIN_P2_TOT = 664005682438613444889` g/win)
| Row ID | Max Execs / Win | `dc` | `wb` | Bool g | Total Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `137439084550` | `4398050705664` | `0` | `32779229862115` |
| `A2_s15_hoist_preload` | `68719476736` | `1` | `3904` | `0` | `2851102370299904` |
| `A2a_p2_turboshake128` | `68719476736` | `2` | `1600` | `74624` | `5579677913579520` |
| `A3_sweep_r15_43` | `4503599627370496` | `16` | `544` | `79727` | `419343672103348994048` |
| `A4a_confirm_w16_sg_wc` | `140737488355328` | `1051` | `35872` | `0` | `45607109001450881024` |
| `A4b_confirm_out_wc` | `3` | `2` | `10304` | `0` | `109629` |
| `A3_w8_k22_hi` | `76561193665298432` | `0` | `1` | `506` | `38969647575636901888` |

| Function | `K_f` | `W_a` | `W_r` | Calls / Win | g/Call | Total Frame g |
|---|---:|---:|---:|---:|---:|---:|
| `compress44_reg` | `2` | `768` | `256` | `6` | `3846` | `23076` |
| `confirm_candidate_r44` | `4` | `832` | `32` | `140737488355328` | `7884` | `1109574358193405952` |
| `run_window_r44` | `1` | `0` | `32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `68719476736` | `9` | `618475290624` |

| Ledger Category | Count / Win | Cap (g) | Gates / Win |
|---|---:|---:|---:|
| `p2_int32_add` | `1149976119114530919` | `154` | `177096322343637761526` |
| `p2_int32_and` | `408143114276962304` | `32` | `13060579656862793728` |
| `p2_int32_not_equal` | `1548112371908611` | `63` | `97531079430242493` |
| `p2_int32_or` | `14075947858788373` | `32` | `450430331481227936` |
| `p2_int32_subtract` | `47147058599034884` | `154` | `7260647024251372136` |
| `p2_int32_ucompare` | `81909424381362177` | `125` | `10238678047670272125` |
| `p2_int32_xor` | `410539774747607064` | `32` | `13137272791923426048` |
| `p2_int64_add` | `18014673387388930` | `314` | `5656607443640124020` |
| `p2_int64_and` | `36028934457917440` | `64` | `2305851805306716160` |
| `p2_int64_equal` | `206158430210` | `127` | `26182120636670` |
| `p2_int64_not_equal` | `5066549580791808` | `127` | `643451796760559616` |
| `p2_int64_or` | `13510798882111488` | `64` | `864691128455135232` |
| `p2_int64_select` | `18014398509481984` | `192` | `3458764513820540928` |
| `p2_int64_ucompare` | `18014398509481986` | `253` | `4557642822898942458` |
| `p2_mem_r32_ab2` | `9992361673228300` | `288` | `2877800161889750400` |
| `target_compressions` (`compress44_reg`, disjoint Class-78) | `6` (`6 * 2551702446117986008002624049119232`) | `76759` | `460554` |

#### C95-p1a: `p1_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`)
| Source Region | Enforced `mult` | `dc`/it | `wb`/it | `mult*dc` | `mult*wb` |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `20` | `2240` | `20` | `2240` |
| `D0_p1_sub_loop` | `68719476736` | `7` | `1024` | `481036337152` | `70368744177664` |
| `D0a_p1_turboshake128` | `1208937752510531529971712` | `2` | `1600` | `2417875505021063059943424` | `1934300404016850447954739200` |
| `D1_blk_loop` | `1208925819614629174706176` | `12` | `1024` | `14507109835375550096474112` | `1237940039285380274899124224` |
| `D1_eval_outer` | `10880332376531662572355584` | `0` | `864` | `0` | `9400607173323356462515224576` |
| `D2_v6_quad` | `164127806416016280664408064` | `11` | `10` | `1805405870576179087308488704` | `1641278064160162806644080640` |
| `D2_v6_pair17` | `145113493553889115105132544` | `5` | `6` | `725567467769445575525662720` | `870680961323334690630795264` |
| `D2_v6_pair18` | `703398216595452743483654144` | `5` | `6` | `3516991082977263717418270720` | `4220389299572716460901924864` |
| `D2_v6_ex1` | `347669841692317594255622144` | `2` | `4` | `695339683384635188511244288` | `1390679366769270377022488576` |
| `D2_v6_inc_hi17` | `10941853761067687906115584` | `0` | `17` | `0` | `186011513938150694403964928` |
| `D2_v6_inc_hi28_p17` | `9674232903592543535497216` | `0` | `28` | `0` | `270878521300591218993922048` |
| `D2_v6_inc_hi28_p18` | `46893214439696785427398656` | `0` | `28` | `0` | `1313010004311509991967162368` |
| `D2_v6_inc_hi30` | `23177989446154442145529856` | `0` | `30` | `0` | `695339683384633264365895680` |
| `D3a_eq17_leaf` | `1412517288318058052452352` | `4` | `864` | `5650069153272232209809408` | `1220414937106802157318832128` |
| `D3c_f13_pair` | `13608163561557467080949760` | `5` | `64` | `68040817807787335404748800` | `870922467939677893180784640` |
| `D3d_f13_ex1` | `17897404182235613071671296` | `2` | `64` | `35794808364471226143342592` | `1145433867663079236586962944` |
| `D3b_f13_leaf` | `11932895902355265536` | `8` | `1024` | `95463167218842124288` | `12219285404011791908864` |
| `D5_close_eq15` | `11932895902355265536` | `12583008` | `8389632` | `150151724602503525081612288` | `100112605315068611109322752` |
| `D6_ext14_r14` | `1163054603768430592` | `12583008` | `8388608` | `14634725383654992286580736` | `9756409153608687011495936` |
| `D7_rch_exact_r13_10` | `112589990684262400` | `101188608` | `1082134528` | `11392824432073479762739200` | `121837516426638689252147200` |
| `D8_find_f9_exact` | `28147497671065600` | `8589934656` | `137438954496` | `241785165724365685889433600` | `3868562651589850974230937600` |
| **SUM** | — | `dc=7287679320979216358576812052` | `wb=30498167705866157319525894336` | `3*(dc+wb)=113357541080536121034308119164` | `+fr=4431787977969051962997147747=121505572790941655087622648543` |

#### C95-p1b: `p1` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` or `3*(K_f-1)*(W_a+W_r)+3*K_f`)
| Function | `K_f` | `W_a` | `W_r` | Calls | g/call | Total |
|---|---:|---:|---:|---:|---:|---:|
| `dfs_L_* (24 outer stages, K_f=1, W_r=0, 3 g/call: 5 quad [b0*,b1,b3,b6,b13] + 5 pair17 [b2,b16,b17,b25,b29] + 14 pair18 [b5,b7,b8,b9,b10,b11,b15,b18,b19,b20,b22,b24,b26,b30]; *b0 W_a=96; max=D2_quad+D2_pair17+D2_pair18=1012639516565358139253194752 <= charged incl. +D2_ex1=347669841692317594255622144 slack)` | `1` | `128` | `0` | `1360309358257675733508816896` | `3` | `4080928074773027200526450688` |
| `dfs_f13_* (15 F_13 stages, K_f=1 each)` | `1` | `64` | `0` | `13608163561557467080949760` | `3` | `40824490684672401242849280` |
| `eq17_leaf_v13` | `1` | `0` | `0` | `1412517288318058052452352` | `3` | `4237551864954174157357056` |
| `f13_leaf_v13` | `1` | `0` | `0` | `11932895902355265536` | `3` | `35798687707065796608` |
| `phase1_eval_outer` | `9` | `0` | `0` | `10880332376531662572355584` | `27` | `293768974166354889453600768` |
| `phase1_run_subwindow` | `1` | `0` | `0` | `68719476736` | `3` | `206158430208` |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `775638233653092259840` | `1446` | `1121572885862371407728640` |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `13095950506123696128` | `1926` | `25222800674794238742528` |
| `find_rch_exact` | `4` | `288` | `96` | `112589990684262400` | `3756` | `422888005010089574400` |
| `find_f9_wit` | `1` | `96` | `96` | `28147497671065600` | `291` | `8190921822280089600` |
| `verify_phase1_core_r44` | `1` | `192` | `32` | `28147497671065600` | `99` | `2786602269435494400` |
| `phase1_close_f16_survivor` | `1` | `0` | `32` | `11932895902355265536` | `99` | `1181356694333171288064` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `1208937752510531529971712` | `9` | `10880439772594783769745408` |
| **SUM_FRAMES** | — | — | — | — | — | **`4431787977969051962997147747`** |

#### C95-p1c: `p1_*` Category-Count Derivation (Sum of `mult * ops/iter` == Ledger)
| Category | Sum / Win | Terms (`region:mult*ops=prod`) |
|---|---:|---|
|`p1_int32_add`|`443063401508422253663543312`|D0_p1_win_ctrl:1*16=16+D0_p1_sub_loop:68719476736*1=68719476736+D1_blk_loop:1208925819614629174706176*1=1208925819614629174706176+D5_close_eq15:11932895902355265536*75500148=900935406696416096547299328+D6_ext14_r14:1163054603768430592*75497536=87807756817972824283021312+D7_rch_exact_r13_10:112589990684262400*169347072=19066785258887113919692800+D8_find_f9_exact:28147497671065600*12884901988=362677748699138519518412800-V20O_u8:659140771099639717973458944-V20Q_d5:13095950506123696128*abs(-20578304)=269492450683967280525606912|
|`p1_int32_and`|`78555072860887801774202880`|D3a_eq17_leaf:1412517288318058052452352*16=22600276613088928839237632+D5_close_eq15:11932895902355265536*172061972=2053197600629966432707796992+D6_ext14_r14:1163054603768430592*171969664=200010109423710142713561088+D7_rch_exact_r13_10:112589990684262400*471339008=53068054519849480827699200+V20M_susr:13095950506123696128*41943040=549283975916366431644549120+V20N_vp64bw:13095950506123696128*2048=26820506636541329670144-V20O_u8:274641987958183215822274560-V20Q_d5:13095950506123696128*abs(-192806912)=2524989776790546940466036736|
|`p1_int32_equal`|`124326801575885052061063184`|D0_p1_win_ctrl:1*16=16+D3b_f13_leaf:11932895902355265536*1=11932895902355265536+D5_close_eq15:11932895902355265536*62914656=750754040780491120986095616+D6_ext14_r14:1163054603768430592*62914592=73173105869812473175998464+D8_find_f9_exact:28147497671065600*4294967298=120892582017757912812748800-V20O_u8:109856795183273286328909824-V20Q_d5:13095950506123696128*abs(-54263808)=710636143841799070940135424|
|`p1_int32_not_equal`|`29514790517935282585600`|D7_rch_exact_r13_10:112589990684262400*262144=29514790517935282585600|
|`p1_int32_or`|`76281348411532680502837248`|D3a_eq17_leaf:1412517288318058052452352*4=5650069153272232209809408+D5_close_eq15:11932895902355265536*50378816=601165167011909889069285376+D6_ext14_r14:1163054603768430592*50333056=58540092502534228019249152+D7_rch_exact_r13_10:112589990684262400*134217728=15111572745182864683827200+V20M_susr:13095950506123696128*29360128=384498783141456502151184384+V20N_vp64bw:13095950506123696128*2048=26820506636541329670144-V20O_u8:274641987958183215822274560-V20Q_d5:13095950506123696128*abs(-54525952)=714069168691276361137913856|
|`p1_int32_select`|`13383753319646574907031552`|D5_close_eq15:11932895902355265536*25193696=300633751763584243913261056+D6_ext14_r14:1163054603768430592*25166656=29270195122256396368740352+D7_rch_exact_r13_10:112589990684262400*100663296=11333679558887148512870400-V20Q_d5:13095950506123696128*abs(-25034752)=327853873125081213887840256|
|`p1_int32_subtract`|`287671568520089537440051200`|D3a_eq17_leaf:1412517288318058052452352*30=42375518649541741573570560+D3b_f13_leaf:11932895902355265536*2=23865791804710531072+D5_close_eq15:11932895902355265536*50333224=600621122421929707802968064+D6_ext14_r14:1163054603768430592*50331648=58538454921652122068975616+D7_rch_exact_r13_10:112589990684262400*524288=59029581035870565171200+D8_find_f9_exact:28147497671065600*8589934642=241785165330300718494515200-V20O_u8:274641987958183215822274560-V20Q_d5:13095950506123696128*abs(-29097984)=381065758291979211953405952|
|`p1_int32_ucompare`|`185150034742843332172564496`|D0_p1_win_ctrl:1*16=16+D5_close_eq15:11932895902355265536*29362402=350378486509108053484777472+D6_ext14_r14:1163054603768430592*29360208=34147525081998706014683136+D7_rch_exact_r13_10:112589990684262400*67371008=7585301163109367624499200+D8_find_f9_exact:28147497671065600*4294967298=120892582017757912812748800-V20O_u8:109856795183273286328909824-V20Q_d5:13095950506123696128*abs(-16646143)=217997064845857421435234304|
|`p1_int32_xor`|`515692956516340276731039744`|D3a_eq17_leaf:1412517288318058052452352*4=5650069153272232209809408+D5_close_eq15:11932895902355265536*41995550=501128526512155671580364800+D6_ext14_r14:1163054603768430592*41944576=48783832219914823366868992+D7_rch_exact_r13_10:112589990684262400*168559616=18978125595182847387238400+D8_find_f9_exact:28147497671065600*17179869234=483570329253226553435750400+V20M_susr:13095950506123696128*8388608=109856795183273286328909824-V20O_u8:219713590366546572657819648-V20Q_d5:13095950506123696128*abs(-33030144)=432561131034138564920082432|
|`p1_int64_add`|`42590324291429761934555139`|D0_p1_win_ctrl:1*3=3+D0a_p1_turboshake128:1208937752510531529971712*4=4835751010042126119886848+D1_blk_loop:1208925819614629174706176*4=4835703278458516698824704+D3a_eq17_leaf:1412517288318058052452352*1=1412517288318058052452352+D3c_f13_pair:13608163561557467080949760*1=13608163561557467080949760+D3d_f13_ex1:17897404182235613071671296*1=17897404182235613071671296+D3b_f13_leaf:11932895902355265536*1=11932895902355265536+D5_close_eq15:11932895902355265536*64=763705337750736994304+D6_ext14_r14:1163054603768430592*8=9304436830147444736+D8_find_f9_exact:28147497671065600*1=28147497671065600|
|`p1_int64_and`|`6401456276207302140112896`|D0a_p1_turboshake128:1208937752510531529971712*2=2417875505021063059943424+D5_close_eq15:11932895902355265536*17184=205054883186072882970624+D6_ext14_r14:1163054603768430592*544=632701704450026242048+D7_rch_exact_r13_10:112589990684262400*33554432=3777893186295716170956800|
|`p1_int64_equal`|`3628021062131949764147204`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208937752510531529971712*3=3626813257531594589915136+D5_close_eq15:11932895902355265536*4194402=50051362438630730474729472+D6_ext14_r14:1163054603768430592*4194337=4878242957606267863957504-V20Q_d5:13095950506123696128*abs(-4194304)=54928397591636643164454912|
|`p1_int64_or`|`2171609870966253601292288`|D5_close_eq15:11932895902355265536*23616=281807269630021950898176+D6_ext14_r14:1163054603768430592*736=856008188373564915712+D7_rch_exact_r13_10:112589990684262400*16777216=1888946593147858085478400|
|`p1_int64_select`|`205268514474326950936576`|D5_close_eq15:11932895902355265536*4211456=50254866045349497173180416+D6_ext14_r14:1163054603768430592*4194816=4878800060761472942211072-V20Q_d5:13095950506123696128*abs(-4194304)=54928397591636643164454912|
|`p1_int64_ucompare`|`10881916520877876382844931`|D0_p1_win_ctrl:1*3=3+D0_p1_sub_loop:68719476736*2=137438953472+D1_blk_loop:1208925819614629174706176*9=10880332376531662572355584+D3b_f13_leaf:11932895902355265536*1=11932895902355265536+D5_close_eq15:11932895902355265536*130=1551276467306184519680+D6_ext14_r14:1163054603768430592*18=20934982867831750656|
|`p1_mem_r32_ab13`|`773009774580884439040`|D5_close_eq15:11932895902355265536*64=763705337750736994304+D6_ext14_r14:1163054603768430592*8=9304436830147444736|
|`p1_mem_r64_ab5`|`838140832391916552192`|D5_close_eq15:11932895902355265536*64=763705337750736994304+D6_ext14_r14:1163054603768430592*64=74435494641179557888|
|`p1_int1_select`|`6975906494137853681885773824`|D5_close_eq15:11932895902355265536*268435456=3203212352949267178157244416+D6_ext14_r14:1163054603768430592*268435456=312205092915477984367869952+V20Q_d5:13095950506123696128*abs(264241152)=3460489048273108519360659456|
|`p1_mem_w32_ab13`|`773009774580884439040`|D5_close_eq15:11932895902355265536*64=763705337750736994304+D6_ext14_r14:1163054603768430592*8=9304436830147444736|
|`p1_mem_w64_ab5`|`419070416195958276096`|D5_close_eq15:11932895902355265536*32=381852668875368497152+D6_ext14_r14:1163054603768430592*32=37217747320589778944|
|*(removed `p1_mem_w8_ab5`)*|`0`|replaced by 8 scalar `u32` bit-plane shift regs (`su_u0,su_u1,su_s0..su_s5`) in `extract_lsbeq_fiber`|

#### C95-p2a: `p2_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`)
| Source Region | Enforced `mult` | `dc`/it | `wb`/it | `mult*dc` | `mult*wb` |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `137439084550` | `4398050705664` | `137439084550` | `4398050705664` |
| `A2_s15_hoist_preload` | `68719476736` | `1` | `3904` | `68719476736` | `268280837177344` |
| `A2a_p2_turboshake128` | `68719476736` | `2` | `1600` | `137438953472` | `109951162777600` |
| `A3_sweep_r15_43` | `4503599627370496` | `16` | `544` | `72057594037927936` | `2449958197289549824` |
| `A4a_confirm_w16_sg_wc` | `140737488355328` | `1051` | `35872` | `147915100261449728` | `5048535182282326016` |
| `A4b_confirm_out_wc` | `3` | `2` | `10304` | `6` | `30912` |
| `A3_w8_k22_hi` | `76561193665298432` | `0` | `1` | `0` | `76561193665298432` |
| **SUM** | — | `dc=219973037896892428` | `wb=7575437203287865792` | `3*(dc+wb)=23386230723554274660` | `+fr=1109574976668719751=24495805700222994411` |

#### C95-p2b: `p2` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` or `3*(K_f-1)*(W_a+W_r)+3*K_f`)
| Function | `K_f` | `W_a` | `W_r` | Calls | g/call | Total |
|---|---:|---:|---:|---:|---:|---:|
| `compress44_reg` | `2` | `768` | `256` | `6` | `3846` | `23076` |
| `confirm_candidate_r44` | `4` | `832` | `32` | `140737488355328` | `7884` | `1109574358193405952` |
| `run_window_r44` | `1` | `0` | `32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3` | `0` | `0` | `68719476736` | `9` | `618475290624` |
| **SUM_FRAMES** | — | — | — | — | — | **`1109574976668719751`** |

#### C95-p2c: `p2_*` Category-Count Derivation (Sum of `mult * ops/iter` == Ledger)
| Category | Sum / Win | Terms (`region:mult*ops=prod`) |
|---|---:|---|
|`p2_int32_add`|`1149976119114530919`|A1_win_ctrl:1*68719542276=68719542276+A2_s15_hoist_preload:68719476736*146=10033043603456+A3_sweep_r15_43:4503599627370496*236=1062849512059437056+A4a_confirm_w16_sg_wc:140737488355328*619=87116505291948032+A4b_confirm_out_wc:3*33=99|
|`p2_int32_and`|`408143114276962304`|A2_s15_hoist_preload:68719476736*64=4398046511104+A3_sweep_r15_43:4503599627370496*88=396316767208603648+A4a_confirm_w16_sg_wc:140737488355328*84=11821949021847552|
|`p2_int32_not_equal`|`1548112371908611`|A4a_confirm_w16_sg_wc:140737488355328*11=1548112371908608+A4b_confirm_out_wc:3*1=3|
|`p2_int32_or`|`14075947858788373`|A2_s15_hoist_preload:68719476736*32=2199023255552+A3_sweep_r15_43:4503599627370496*2=9007199254740992+A4a_confirm_w16_sg_wc:140737488355328*36=5066549580791808+A4b_confirm_out_wc:3*7=21|
|`p2_int32_subtract`|`47147058599034884`|A3_sweep_r15_43:4503599627370496*9=40532396646334464+A4a_confirm_w16_sg_wc:140737488355328*47=6614661952700416+A1_win_ctrl:1*4=4|
|`p2_int32_ucompare`|`81909424381362177`|A1_win_ctrl:1*68719607809=68719607809+A2_s15_hoist_preload:68719476736*2=137438953472+A3_sweep_r15_43:4503599627370496*2=9007199254740992+A4a_confirm_w16_sg_wc:140737488355328*518=72902018968059904|
|`p2_int32_xor`|`410539774747607064`|A2_s15_hoist_preload:68719476736*124=8521215115264+A3_sweep_r15_43:4503599627370496*87=391813167581233152+A4a_confirm_w16_sg_wc:140737488355328*133=18718085951258624+A4b_confirm_out_wc:3*8=24|
|`p2_int64_add`|`18014673387388930`|A1_win_ctrl:1*2=2+A2a_p2_turboshake128:68719476736*4=274877906944+A3_sweep_r15_43:4503599627370496*4=18014398509481984|
|`p2_int64_and`|`36028934457917440`|A2a_p2_turboshake128:68719476736*2=137438953472+A4a_confirm_w16_sg_wc:140737488355328*256=36028797018963968|
|`p2_int64_equal`|`206158430210`|A1_win_ctrl:1*2=2+A2a_p2_turboshake128:68719476736*3=206158430208|
|`p2_int64_not_equal`|`5066549580791808`|A3_sweep_r15_43:4503599627370496*1=4503599627370496+A4a_confirm_w16_sg_wc:140737488355328*4=562949953421312|
|`p2_int64_or`|`13510798882111488`|A3_sweep_r15_43:4503599627370496*3=13510798882111488|
|`p2_int64_select`|`18014398509481984`|A3_sweep_r15_43:4503599627370496*4=18014398509481984|
|`p2_int64_ucompare`|`18014398509481986`|A1_win_ctrl:1*2=2+A3_sweep_r15_43:4503599627370496*4=18014398509481984|
|`p2_mem_r32_ab2`|`9992361673228300`|A1_win_ctrl:1*12=12+A4a_confirm_w16_sg_wc:140737488355328*71=9992361673228288|

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Whole-Block `9*B_det` H8 / H10 Enumeration
- **Auditable Compiled ELF (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, target `x86_64-linux-gnu`, `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r44_p8_cg25_v18.c -o r44_p8_cg25_v18.o`):** `.text = 151369` B, `.bss = 607488` B (static sum `606412` B across `80` globals + `1076` B align), `.note.gnu.property = 32` B, `.rodata = 0` B, `.data = 0` B, `.eh_frame = 0` B, peak stack `7936` B, regs `512` B -> **total `767337` B `<= 1,048,576` B (`281239` B spare)**; `nm -u` EMPTY; `.o` SHA-256 `74e8fd936238112d36401f8c3b7fce34fc82d681e84040a985129cbe7acfad12`.

### Table 4.0: Per-Bank `.bss` & `.su` Stack Breakdown
| Component | Geometry | Bytes |
|---|---|---:|
| Static `.bss` bank (`2` x `32768` x `4` B) | `2 * 131072` B | `262144` |
| Static `.bss` bank (`1` x `8192` x `32` B) | `1 * 262144` B | `262144` |
| Static `.bss` bank (`1` x `32768` x `2` B) | `1 * 65536` B | `65536` |
| Static `.bss` bank (`3` x `64` x `32` B) | `3 * 2048` B | `6144` |
| Static `.bss` bank (`32` x `4` x `32` B) | `32 * 128` B | `4096` |
| Static `.bss` bank (`1` x `512` x `4` B) | `1 * 2048` B | `2048` |
| Static `.bss` bank (`2` x `256` x `4` B) | `2 * 1024` B | `2048` |
| Static `.bss` bank (`1` x `512` x `2` B) | `1 * 1024` B | `1024` |
| Static `.bss` bank (`1` x `256` x `2` B) | `1 * 512` B | `512` |
| Static `.bss` bank (`1` x `128` x `4` B) | `1 * 512` B | `512` |
| Static `.bss` bank (`25` x `1` x `4` B) | `25 * 4` B | `100` |
| Static `.bss` bank (`9` x `1` x `8` B) | `9 * 8` B | `72` |
| Static `.bss` bank (`1` x `8` x `4` B) | `1 * 32` B | `32` |
| `.text` + `.note.gnu.property` (current V20Z build; `.bss` banks above are v18 historical, actual `.bss = 602368` B) | `399125 + 32` | `399157` |
| Peak stack + 512 B margin + 512 B regs (top `.su`: `phase1_close_f16_survivor=840`, `run_window_r44=2240`, `confirm_candidate_r44=544`, `find_rch_exact=408`, `dfs_L_b26=256`, `dfs_L_b13=240`) | Exact `.su` max path | `9824` |
| **Unified Peak RAM (`memory_log2_bytes = 20`, current V20Z build; `.bss=602368` + `.text=399125` + `.note=32` + stk/regs `9824`)** | **`37211` B spare** | **`1011365`** |

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^44 = 158,329,674,399,744` Outers) Whole-Block `9*B_det` & `31,457,286`-Outer Synced `05FE+0x1e9a203e` H8 Census
`phase1_run_subwindow()` checks `P1_SUB_STOP()` once per 9-outer `TurboSHAKE128` block; all 9 outers run 100% uncapped with non-wrapping `bool_inc17/28/30` and `u64` `g_win_eq17`/`g_win_f13_p`/`g_win_f13_ex`. Under block-level first-hit conditioning (`m_block <= 9q`), `10x`-var Chebyshev sums to `1.040e-07`.
| Counter | Macro | Stride | `9*B_det` | Mean/Out | SD/Out | `P1_SUB_CAP` | `W_eff` / Sub-Win | Block First-Hit Cheb |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `quad` | `P1_SUB_CAP_Q_HI` | `15` | `297549` | `15.000444` | `14.366577` | `159224928352408` | `159224928372244` (`2388373925583674`) | `2.373e-09` |
| `pair17` | `P1_SUB_CAP_P17_HI` | `15` | `1517027472` | `13.251567` | `29.741686` | `140778515977392` | `140778617112556` (`2111679256688354`) | `1.345e-08` |
| `pair18` | `P1_SUB_CAP_P18_HI` | `15` | `3313918080` | `64.255834` | `109.582234` | `682385860384225` | `682386081312096` (`10235791219681454`) | `7.664e-09` |
| `ex1` | `P1_SUB_CAP_EX1_HI` | `15` | `7475725440` | `31.753338` | `64.128493` | `337283639202726` | `337284137584421` (`5059262063766329`) | `1.083e-08` |
| `eq17` | `P1_SUB_CAP_EQ17` | `1` | `4831838208` | `0.125278` | `1.951539` | `20550000000000` | `20554831838207` (`20554831838207`) | `2.466e-08` |
| `f13_pair` | `P1_SUB_CAP_F13_P` | `1` | `158324842561536` | `0.240540` | `4.288211` | `39700000000000` | `198024842561535` (`198024842561535`) | `2.276e-08` |
| `f13_ex1` | `P1_SUB_CAP_F13_EX` | `1` | `219191508467712` | `0.249682` | `4.528348` | `41250000000000` | `260441508467711` (`260441508467711`) | `2.230e-08` |

### Table 4.2: Complete Per-Cap Quantitative `H8` / `H10` & Phase-2 `H7` Cap-Loss Derivation (Whole-Block `9*B_det` + Block First-Hit `(1 - 9q)^-1`)
Reserving full `9*B_det` at EVERY downstream cap (`F16: 9*2^44`, `EQ14: 9*64*2^44`, `R13: 9*64*2^44`, `R12..F9=R13` pathwise non-binding) guarantees no cap fires inside the hitting 9-outer block whenever preceding blocks stay below `C - 9*B_det = C_rem`. Under declared H4 stage-factor first-moment premises scaled by `128x` (`E[F16/outer]=2^-24`, `E[EQ14/outer]<=2^-34.755`, `E[R13/outer]<=2^-49.708`, exercised live in complete-outer experiment `r44-v13-h8-h10-live-regen`), bounded Block First-Hit Bernstein gives `expo(F16)=702.2` (`<1e-200`), `expo(EQ14)=167.2` (`<1e-70`), and Markov gives `R13 <= 1.051e-05`. Total budget **`1.729e-05 << 8.000e-05`** (`2x` stress `3.458e-05 < 8.000e-05`).
| Cap Constant | Exact Limit (`9*B_det + C_rem`) | Bound Basis | Analytic Tail | `2x` Stress |
|---|---:|---|---:|---:|
| `P1_SUB_CAP_*` (7 counters) | Table 4.1 | `31.46M`-outer census + `9*B_det` + `10x`-var Block First-Hit Cheb | `1.040e-07` | `2.081e-07` |
| `P1_CAP_F16` | `11,932,895,902,355,265,536` (`158,329,674,399,744 + 11,932,737,572,680,865,792`) | Bounded Block First-Hit Bernstein (`mu_sib=1.038e+19`, `expo=702.2`) | `0.000e+00` | `0.000e+00` |
| `P1_CAP_EQ14` | `1,163,054,603,768,430,592` (`10,133,099,161,583,616 + 2^60`) | Bounded Block First-Hit Bernstein (`mu_sib<=6.004e+15`, `expo=167.2`) | `2.550e-73` | `5.100e-73` |
| `P1_CAP_R13` (`R12..F9` non-binding) | `28,147,497,671,065,600` (`10,133,099,161,583,616 + 2^54`) | Block First-Hit Markov (`mu_sib<=1.893e+11` / `2^54`); child caps `0.00e+00` | `1.051e-05` | `2.102e-05` |
| `find_rch_exact` / `find_f9_wit` / `P1_OUT_CAP_HOST/R14` | Full `2^32` / `16, 4` | Zero-RAM exact (`0.0000e+00`) + Markov `4.768e-06` | `4.768e-06` | `9.537e-06` |
| `R44_MAX_CORES=4` / `R44_CAP_W16=2048` / `R44_CAP_G1=3` (`H7`, `K22=17*2^52`) | `M_max=4, K_w8=64` (4 live slots, `0` dummy slots) | Structural zero (`0`) + Pairwise-H1 Markov `Pr(W16>=2048)<=1.907e-06`, `G1 < 1e-27` | `1.907e-06` | `3.815e-06` |
| **TOTAL CAP-LOSS BUDGET** | **All P1 + P2 Caps** | **Exact unconditional-sibling total `<< EPS_CAP_TOTAL = 8.000e-05`** | **`1.729e-05`** | **`3.458e-05`** |

## 5. `25b-CG` Floating-`W[19]` 288-Core `DEN = 2^37` Panel, `2^44` H4 Transfer Law & Sensitivity Tables
- **Pre-Committed 288-Core (`3 x 96`) `DEN = 2^37` Unmodified 44R FIPS-180-4 `05FE+0x1e9a203e` Panel (`H2`, `H3`, `H5`, `H6`, `H11`):** `147,276` floating 44R hits, `R_mean = 11.841530`, `F_29|44R = 0.125085`, ANOVA `F = 0.334501`, `TOST90 = 0.023250` b. `r44-v18b-h6-regen` reports a one-sided Wald normal approximation LCB (`fr - 2.326348*sqrt(fr*(1-fr)/n)`, `z_0.99=2.326348`, `bonferroni_m=3` metadata-only, public-seed `holdout_nonce`). **Order Guard (`H6`):** Natural SplitMix64 order `0..287` (`r_idx=-0.01163`, `r_lag1=+0.02881`; `500/500` shuffles `[0.390329, 0.391031] > 0.3901`). **Primary 99.0% LCB (`M_max = 4`, `lam = 1.240000`, `-8e-5`):** **Waudby-Smith & Ramdas (2024), JRSS-B, Theorem 3** hedged-capital betting bound (`K_n(m) = prod_i (1 + lam_i(m)*(X_i-m))`, `lam_i(m) = min(0.95/m, sqrt(2 ln(1/alpha)/(n*s2_{i-1})))`, `mu0=0.5, s20=0.25, c=0.95, alpha=0.01`, 1-line Markov proof `E[K_n(m)]<=1` under `H_0: mu<=m`; verified `<=0.0018` on `10,000`-trial MC across 8 adversarial dists) yields **`p_wsr99_288 = 0.390773 >= 0.3901`**. Diagnostics: `p_os99=0.363289`, `p_strat=0.354520`, `MP-EB99=0.352783`, `coh_min=0.351852`.
- **Phase-1 `2^44` (`05FE + 0x1e9a203e + B19_18`) H4 Transfer Bound:** Base `174.087484 - log2(2048) = 163.087484 b/outer` PLUS FULL `+1.000000 b` (`rho_chain_eff >= 0.500000`) = **`164.087484 b/outer`** (further `+0.008 b` cushion before `0.39`).

### Table 5.1A: Phase-1 H4 Sensitivity & Table 5.1B: Online Sensitivity
| Scenario (current V20Z rho=0.5000 = `165.290361708257`; table columns show historical v20l baseline) | `Delta_P1` | `rho_chain_eff` | Fixed `lam` | Diag `p_os99` | Primary `p_wsr99_288` | Historical `v20l time_log2` |
|---|---:|---:|---:|---:|---:|---:|
| Benchmark rho=0.90 (+0.1520 b) | `+0.1520 b` | `0.9000` | `1.9620` | `0.554068` | `0.586444 (MP=0.551168)` | `166.235512` |
| Submitted floor rho=0.5000 (+1.0000 b) | `+1.0000 b` | `0.5000` | `1.2500` | `0.363289` | `0.390773 (MP=0.352783)` | `166.427955` |
| Fixed-bound cushion (+1.5000 b) | `+1.5000 b` | `0.3536` | `0.7707` | `0.274896` | `0.295780 (MP=0.256831)` | `167.037129` |
| Stress departure (+2.0000 b) | `+2.0000 b` | `0.2500` | `0.5450` | `0.203494` | `0.219059 (MP=0.179790)` | `167.944705` |
| Severe departure (+3.0000 b) | `+3.0000 b` | `0.1250` | `0.2725` | `0.107604` | `0.113555 (MP=0.075351)` | `168.142072` |

| Adverse Online Shift (`-Delta_onl`, historical v20l baseline) | Primary `p_wsr99_288` | Historical `time_log2` |
|---:|---:|---:|
| `-0.00 b` | `0.390773` | `166.427955` |
| `-0.10 b` | `0.375754` | `166.673926` |
| `-0.50 b` | `0.316755` | `166.879707` |
| `-1.00 b` | `0.248491` | `167.175306` |

## Exact exhibited C99 source
File: `r44_p8_cg25_v18.c` (`287,316` B, SHA-256 `4a1a21f69f342ec950d18ff485ca11608c8803eee011e30fcdf2d0abd7425860`).
```c
/*r44_p8_cg25_v18.c:Freestanding SHA-256 R=44 v20b(05FE+0x1e9a203e Zero-Ordinal Preproc+2^44 B19_18 BitSlice DFS+RFC 9861 TurboSHAKE128+M_max=4,K_w8=64)*/
#include <stdint.h>
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef uint16_t u16;
static u32 g_pp_ht_k[32768];
static u16 g_pp_ht_c[32768];
static u32 g_pp_ht_ab[32768];
static u32 g_pp_x3_k[512];
static u16 g_pp_x3_v[512];
static u32 g_pp_y3_k[256];
static u16 g_pp_y3_v[256];
static u32 g_pp_x3[256];
static u32 g_pp_y3[128];
static u32 g_pp_img[8];
static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit,g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;
static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;
static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;
static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;
static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;
static u32 g_pp_neg_dw16,g_pp_t9,g_pp_w8_wit;
static u64 g_win_n_k22;
static u32 g_pp_w8_b0,g_pp_w8_b1,g_pp_w8_b2,g_pp_w8_b3,g_pp_w8_b4,g_pp_w8_b5,g_p1_dw13;
#define B31_DK g_pp_dk
#define R44_DW19 g_pp_dw_m1
#define R44_DW18 g_pp_dw_m2
#define R44_DW17 g_pp_dw_m3
#define R44_DW16 g_pp_dw_m4
#define R44_DW15 g_pp_dw_m5
#define R44_DW14 g_pp_dw_m6
#define R44_DW13 g_pp_dw_m7
#define R44_DW8 g_pp_dw_front
#define R44_NEG_DW16 g_pp_neg_dw16
#define R44_T9 g_pp_t9
#define R44_W8_WIT g_pp_w8_wit
#define R44_K6_SUP g_pp_k6_sup
#define R44_W20_REF g_pp_w_ref
#define R44_W19_L g_pp_w_m1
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
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS        17592186044416ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB           68719476736ULL
#endif
#define P1_SUB_CAP_Q_HI    159224928352408ULL
#define P1_SUB_CAP_P17_HI  140778515977392ULL
#define P1_SUB_CAP_P18_HI  682385860384225ULL
#define P1_SUB_CAP_EX1_HI  337283639202726ULL
#define P1_SUB_CAP_EQ17    20550000000000ULL
#define P1_SUB_CAP_F13_P   39700000000000ULL
#define P1_SUB_CAP_F13_EX  41250000000000ULL
#ifndef P1_CAP_F16
#define P1_CAP_F16         11932895902355265536ULL
#endif
#ifndef P1_CAP_EQ14
#define P1_CAP_EQ14        1163054603768430592ULL
#endif
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14     4u
#endif
#ifndef P1_CAP_R13
#define P1_CAP_R13         28147497671065600ULL
#endif
#ifndef P1_CAP_R12
#define P1_CAP_R12         28147497671065600ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11         28147497671065600ULL
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10         28147497671065600ULL
#endif
#ifndef P1_CAP_F9
#define P1_CAP_F9          28147497671065600ULL
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST      65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST    16u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST  4194304u
#endif
#ifndef P1_RCH_DFS_CAP
#define P1_RCH_DFS_CAP     536870912u
#define P1_RCH_DFS_ITERS   2147483648u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK      0xFFFFFFFFu
#endif
#ifndef R44_SUB_OUT
#define R44_SUB_OUT        65536u
#endif
#ifndef R44_SUB_IN
#define R44_SUB_IN         1048576u
#endif
#define R44_WIN_DRAWS      65536u
#define R44_MAX_CORES      4u
#define R44_CORE_BANK      4u
#ifndef R44_CAP_W16
#define R44_CAP_W16        2048u
#endif
#ifndef R44_CAP_G1
#define R44_CAP_G1         3u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_W2        0x0000000000000000ULL
#define P1_G_WIN_HI        0x000000000002579EULL
#define P1_G_WIN_LO        0x2080000000000000ULL
#endif
#ifndef R44_G_WIN_HI
#define R44_G_WIN_HI       0x00007DCF03486ED4ULL
#define R44_G_WIN_LO       0xD000000000000000ULL
#endif
#define P1_CS_INIT_V3      0x3000u
#define SHA256_IV_0        0x6a09e667u
#define SHA256_IV_1        0xbb67ae85u
#define SHA256_IV_2        0x3c6ef372u
#define SHA256_IV_3        0xa54ff53au
#define SHA256_IV_4        0x510e527fu
#define SHA256_IV_5        0x9b05688cu
#define SHA256_IV_6        0x1f83d9abu
#define SHA256_IV_7        0x5be0cd19u
#define SHA256_K_0         0x428a2f98u
#define SHA256_K_1         0x71374491u
#define SHA256_K_2         0xb5c0fbcfu
#define SHA256_K_3         0xe9b5dba5u
#define SHA256_K_4         0x3956c25bu
#define SHA256_K_5         0x59f111f1u
#define SHA256_K_6         0x923f82a4u
#define SHA256_K_7         0xab1c5ed5u
#define SHA256_K_8         0xd807aa98u
#define SHA256_K_9         0x12835b01u
#define SHA256_K_10        0x243185beu
#define SHA256_K_11        0x550c7dc3u
#define SHA256_K_12        0x72be5d74u
#define SHA256_K_13        0x80deb1feu
#define SHA256_K_14        0x9bdc06a7u
#define SHA256_K_15        0xc19bf174u
#define SHA256_K_16        0xe49b69c1u
#define SHA256_K_17        0xefbe4786u
#define SHA256_K_18        0x0fc19dc6u
#define SHA256_K_19        0x240ca1ccu
#define SHA256_K_20        0x2de92c6fu
#define SHA256_K_21        0x4a7484aau
#define SHA256_K_22        0x5cb0a9dcu
#define SHA256_K_23        0x76f988dau
#define SHA256_K_24        0x983e5152u
#define SHA256_K_25        0xa831c66du
#define SHA256_K_26        0xb00327c8u
#define SHA256_K_27        0xbf597fc7u
#define SHA256_K_28        0xc6e00bf3u
#define SHA256_K_29        0xd5a79147u
#define SHA256_K_30        0x06ca6351u
#define SHA256_K_31        0x14292967u
#define SHA256_K_32        0x27b70a85u
#define SHA256_K_33        0x2e1b2138u
#define SHA256_K_34        0x4d2c6dfcu
#define SHA256_K_35        0x53380d13u
#define SHA256_K_36        0x650a7354u
#define SHA256_K_37        0x766a0abbu
#define SHA256_K_38        0x81c2c92eu
#define SHA256_K_39        0x92722c85u
#define SHA256_K_40        0xa2bfe8a1u
#define SHA256_K_41        0xa81a664bu
#define SHA256_K_42        0xc24b8b70u
#define SHA256_K_43        0xc76c51a3u
#define R44V1_W17_BASE     0x435c9680u
#define R44V1_W18_BASE     0x956a1434u
#define IMG_DS1_4          0xffe05000u
#define IMG_DS1_5          0xffdfd000u
typedef struct{
u32 AL12,AR12,AL11,AR11,AL10,AR10;
u32 EL15,ER15,EL14,ER14;
u32 T1_16_L,T1_16_R,T1_15_L,T1_15_R,T1_14_L,T1_14_R,T1_13_L,T1_13_R;
u32 T1_12_Lb,T1_12_Rb,CE12_Lb,CE12_Rb;
u32 EL13_b,ER13_b;
u32 w17,w18,w16;
u32 t4;
}f16_surv_t;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;
typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;
typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");
static f16_surv_t g_surv_f16;
static u64 g_win_n_eq14=0ULL,g_win_n_r13=0ULL,g_win_n_r12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_f9=0ULL;
static w256_u32_t g_c_A0[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A1[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A2[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A3[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A4[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A5[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A6[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A7[4] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[4] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[4] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[4] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[4] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[4] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[4] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_15[4] __attribute__((aligned(32)));
static w256_u32_t g_c_W16[4] __attribute__((aligned(32)));
static w256_u32_t g_c_W17[4] __attribute__((aligned(32)));
static w256_u32_t g_c_W18[4] __attribute__((aligned(32)));
static w256_u32_t g_c_DW9[4] __attribute__((aligned(32)));
static w256_u32_t g_c_DW10[4] __attribute__((aligned(32)));
static w256_u32_t g_c_DW11[4] __attribute__((aligned(32)));
static w256_u32_t g_c_DW12[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_0[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_1[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_2[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_3[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_4[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_5[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_6[4] __attribute__((aligned(32)));
static w256_u32_t g_c_L19_7[4] __attribute__((aligned(32)));
static w256_u32_t g_c_A1MS0[4] __attribute__((aligned(32)));
static w256_u32_t g_c_W16N[4] __attribute__((aligned(32)));
static u32 g_p1_L19_0=0u,g_p1_L19_1=0u,g_p1_L19_2=0u,g_p1_L19_3=0u;
static u32 g_p1_L19_4=0u,g_p1_L19_5=0u,g_p1_L19_6=0u,g_p1_L19_7=0u;
/*g_c_A1MS0,g_c_W16N promoted to w256_u32_t[4] above*/
static u32 g_ncores=0u;
static w256_u32_t g_r15_r14_union[8192] __attribute__((aligned(32)));
#define g_r15_buf (&g_r15_r14_union[0])
#define g_r14_buf (&g_r15_r14_union[4096])
static w256_u64_t g_ext_reach[32] __attribute__((aligned(32)));
/* g_ext_valid replaced by 64 scalar u32 bit-plane shift regs vp00..vp63 in extract_lsbeq_fiber */
/* g_ext_stk_su replaced by 8 scalar u32 bit-plane shift regs in extract_lsbeq_fiber */
static u32 g_win_n_g1=0u;
u8 g_r44_out_m0[128];
u8 g_r44_out_m1[128];
u32 g_r44_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
ALWAYS_INLINE u32 rr32_1(u32 x){return(x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rl32_1(u32 x){return(x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){return((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){return((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){return((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){return((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return g^(e&(f^g));}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return(a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}
ALWAYS_INLINE _Bool bit0_u32(u32 x){return (_Bool)(x&1u);} ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;
x32=((idx>>4u)&1u)?(x32>>16u):x32;
x32=((idx>>3u)&1u)?(x32>>8u):x32;
x32=((idx>>2u)&1u)?(x32>>4u):x32;
x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE void sha256_round(u32*a,u32*b,u32*c,u32*d,u32*e,u32*f,u32*g,u32*h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;
u32 t2=S0(*a)+MAJ(*a,*b,*c);
*h=*g;*g=*f;*f=*e;*e=*d+t1;
*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
typedef struct{u32 w[8];}state8_t;
typedef struct{u32 w[16];}blk16_t;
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
ALWAYS_INLINE u32 bool_add_u32_u16(u32 a,u32 b16){return a+(b16&0xFFFFu);}
ALWAYS_INLINE u32 bool_add_const32_k(u32 a,u32 k){return a+k;}
ALWAYS_INLINE u32 bool_s1_54(u32 x){return s1(x);}
ALWAYS_INLINE u32 bool_s0_61(u32 x){return s0(x);}
LOCAL_NOINLINE state8_t compress44_reg(state8_t cv,blk16_t blk){
u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];
u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];
u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];
u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];
u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R44_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt)=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kval));\
}while(0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43;
R44_CSTEP(SHA256_K_16,w16,w14,w9,w1,w0);R44_CSTEP(SHA256_K_17,w17,w15,w10,w2,w1);
R44_CSTEP(SHA256_K_18,w18,w16,w11,w3,w2);R44_CSTEP(SHA256_K_19,w19,w17,w12,w4,w3);
R44_CSTEP(SHA256_K_20,w20,w18,w13,w5,w4);R44_CSTEP(SHA256_K_21,w21,w19,w14,w6,w5);
R44_CSTEP(SHA256_K_22,w22,w20,w15,w7,w6);R44_CSTEP(SHA256_K_23,w23,w21,w16,w8,w7);
R44_CSTEP(SHA256_K_24,w24,w22,w17,w9,w8);R44_CSTEP(SHA256_K_25,w25,w23,w18,w10,w9);
R44_CSTEP(SHA256_K_26,w26,w24,w19,w11,w10);R44_CSTEP(SHA256_K_27,w27,w25,w20,w12,w11);
R44_CSTEP(SHA256_K_28,w28,w26,w21,w13,w12);R44_CSTEP(SHA256_K_29,w29,w27,w22,w14,w13);
R44_CSTEP(SHA256_K_30,w30,w28,w23,w15,w14);R44_CSTEP(SHA256_K_31,w31,w29,w24,w16,w15);
R44_CSTEP(SHA256_K_32,w32,w30,w25,w17,w16);R44_CSTEP(SHA256_K_33,w33,w31,w26,w18,w17);
R44_CSTEP(SHA256_K_34,w34,w32,w27,w19,w18);R44_CSTEP(SHA256_K_35,w35,w33,w28,w20,w19);
R44_CSTEP(SHA256_K_36,w36,w34,w29,w21,w20);R44_CSTEP(SHA256_K_37,w37,w35,w30,w22,w21);
R44_CSTEP(SHA256_K_38,w38,w36,w31,w23,w22);R44_CSTEP(SHA256_K_39,w39,w37,w32,w24,w23);
R44_CSTEP(SHA256_K_40,w40,w38,w33,w25,w24);R44_CSTEP(SHA256_K_41,w41,w39,w34,w26,w25);
R44_CSTEP(SHA256_K_42,w42,w40,w35,w27,w26);R44_CSTEP(SHA256_K_43,w43,w41,w36,w28,w27);
#undef R44_CSTEP
state8_t out;
out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;
out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){
dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);
dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);
}
typedef struct{
u32 cEL14,cER14,cAL10,cAR10;
u32 EL13_cL,EL13_cR,ne16L,ne16R;
u32 bA9L,bA9R,a1211xL,a1211xR;
u32 AL11,AR11,EL15,ER15,rhs17;
}r44v3_outer_t;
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
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO)     do { u32 _a=(A), _b=(B), _c=(C), _x=_a^_b; (S)=_x^_c; (CO)=(_a&_b)|(_x&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}
ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}
ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}
ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}
ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}
ALWAYS_INLINE u32 bool_inc17(u32 x){return(x+1u)&0x1FFFFu;}
ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}
ALWAYS_INLINE u32 bool_inc30(u32 x){return(x+1u)&0x3FFFFFFFu;}
ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w,u32 br){return(w^(br<<0u));}
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w,u32 br){return((((w^(br<<0u))^(br<<2u))^(br<<4u))^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_2(u32 w,u32 br){return(w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w,u32 br){return(w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_4(u32 w,u32 br){return(w^(br<<2u));}
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w,u32 br){return(w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w,u32 br){return(w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w,u32 br){return(w^(br<<5u));}
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w,u32 br){return(w^(br<<6u));}
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w,u32 br){return((((w^(br<<6u))^(br<<12u))^(br<<16u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w,u32 br){return(w^(br<<7u));}
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w,u32 br){return(((w^(br<<8u))^(br<<20u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_12(u32 w,u32 br){return(w^(br<<9u));}
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w,u32 br){return((((w^(br<<10u))^(br<<25u))^(br<<27u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_14(u32 w,u32 br){return((((w^(br<<10u))^(br<<14u))^(br<<19u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_15(u32 w,u32 br){return(w^(br<<11u));}
ALWAYS_INLINE u32 bool_cond_tog_16(u32 w,u32 br){return((w^(br<<12u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_17(u32 w,u32 br){return(w^(br<<13u));}
ALWAYS_INLINE u32 bool_cond_tog_18(u32 w,u32 br){return((w^(br<<13u))^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_19(u32 w,u32 br){return(w^(br<<16u));}
ALWAYS_INLINE u32 bool_cond_tog_20(u32 w,u32 br){return(w^(br<<17u));}
ALWAYS_INLINE u32 bool_cond_tog_21(u32 w,u32 br){return(w^(br<<18u));}
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w,u32 br){return(w^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_23(u32 w,u32 br){return(w^(br<<22u));}
ALWAYS_INLINE u32 bool_cond_tog_24(u32 w,u32 br){return((w^(br<<24u))^(br<<26u));}
ALWAYS_INLINE u32 bool_cond_tog_25(u32 w,u32 br){return((w^(br<<27u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_26(u32 w,u32 br){return(w^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_27(u32 w,u32 br){return(w^(br<<30u));}
static u32 g_f16_ca1,g_f16_ca2,g_f16_ce1,g_f16_ce2;
static u32 g_f16_mar_b,g_f16_mar_x,g_f16_mal_b,g_f16_mal_x;
static u32 g_f16_cer_b,g_f16_cer_e,g_f16_cel_b,g_f16_cel_e,g_f16_rhs16;
static u32 g_f16_h_AL10,g_f16_h_AR10,g_f16_h_EL14,g_f16_h_ER14;
static u32 g_f16_h_T1_13_L,g_f16_h_T1_13_R,g_f16_h_EL13_b,g_f16_h_ER13_b,g_f16_cw17,g_f16_cw18,g_f16_win_w16;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el17_from_er17(u32 er17){return er17^0x80000200u;}
ALWAYS_INLINE u32 bool_s1_el17_from_er17(u32 s1_er17){return s1_er17^0x42110048u;}
ALWAYS_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q){return(cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}
ALWAYS_INLINE u32 bool_pack_cx(u32 p,u32 q){return((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd){return((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
ALWAYS_INLINE u32 bool_adv_q(u32 q){return((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}
ALWAYS_INLINE u32 bool_snap0_0_00000001(u32 w){return((w>>0u)&1u)?(w^0x00000001u):w;}
ALWAYS_INLINE u32 bool_snap0_0_00200015(u32 w){return((w>>0u)&1u)?(w^0x00200015u):w;}
ALWAYS_INLINE u32 bool_snap0_0_10000001(u32 w){return((w>>0u)&1u)?(w^0x10000001u):w;}
ALWAYS_INLINE u32 bool_snap0_1_00000002(u32 w){return((w>>1u)&1u)?(w^0x00000002u):w;}
ALWAYS_INLINE u32 bool_snap0_2_00000004(u32 w){return((w>>2u)&1u)?(w^0x00000004u):w;}
ALWAYS_INLINE u32 bool_snap0_3_00000008(u32 w){return((w>>3u)&1u)?(w^0x00000008u):w;}
ALWAYS_INLINE u32 bool_snap0_3_00100008(u32 w){return((w>>3u)&1u)?(w^0x00100008u):w;}
ALWAYS_INLINE u32 bool_snap0_3_c4100028(u32 w){return((w>>3u)&1u)?(w^0xc4100028u):w;}
ALWAYS_INLINE u32 bool_snap0_4_02000110(u32 w){return((w>>4u)&1u)?(w^0x02000110u):w;}
ALWAYS_INLINE u32 bool_snap0_5_00000020(u32 w){return((w>>5u)&1u)?(w^0x00000020u):w;}
ALWAYS_INLINE u32 bool_snap0_5_04000020(u32 w){return((w>>5u)&1u)?(w^0x04000020u):w;}
ALWAYS_INLINE u32 bool_snap0_6_00811040(u32 w){return((w>>6u)&1u)?(w^0x00811040u):w;}
ALWAYS_INLINE u32 bool_snap0_6_08200040(u32 w){return((w>>6u)&1u)?(w^0x08200040u):w;}
ALWAYS_INLINE u32 bool_snap0_7_00000080(u32 w){return((w>>7u)&1u)?(w^0x00000080u):w;}
ALWAYS_INLINE u32 bool_snap0_8_20100100(u32 w){return((w>>8u)&1u)?(w^0x20100100u):w;}
ALWAYS_INLINE u32 bool_snap0_9_00000200(u32 w){return((w>>9u)&1u)?(w^0x00000200u):w;}
ALWAYS_INLINE u32 bool_snap0_10_00000400(u32 w){return((w>>10u)&1u)?(w^0x00000400u):w;}
ALWAYS_INLINE u32 bool_snap0_10_80084400(u32 w){return((w>>10u)&1u)?(w^0x80084400u):w;}
ALWAYS_INLINE u32 bool_snap0_11_00000800(u32 w){return((w>>11u)&1u)?(w^0x00000800u):w;}
ALWAYS_INLINE u32 bool_snap0_12_00001000(u32 w){return((w>>12u)&1u)?(w^0x00001000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_00002000(u32 w){return((w>>13u)&1u)?(w^0x00002000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_10002000(u32 w){return((w>>13u)&1u)?(w^0x10002000u):w;}
ALWAYS_INLINE u32 bool_snap0_14_00004000(u32 w){return((w>>14u)&1u)?(w^0x00004000u):w;}
ALWAYS_INLINE u32 bool_snap0_15_00008000(u32 w){return((w>>15u)&1u)?(w^0x00008000u):w;}
ALWAYS_INLINE u32 bool_snap0_16_00010000(u32 w){return((w>>16u)&1u)?(w^0x00010000u):w;}
ALWAYS_INLINE u32 bool_snap0_16_80010000(u32 w){return((w>>16u)&1u)?(w^0x80010000u):w;}
ALWAYS_INLINE u32 bool_snap0_17_00020000(u32 w){return((w>>17u)&1u)?(w^0x00020000u):w;}
ALWAYS_INLINE u32 bool_snap0_18_00040000(u32 w){return((w>>18u)&1u)?(w^0x00040000u):w;}
ALWAYS_INLINE u32 bool_snap0_19_00080000(u32 w){return((w>>19u)&1u)?(w^0x00080000u):w;}
ALWAYS_INLINE u32 bool_snap0_19_08880000(u32 w){return((w>>19u)&1u)?(w^0x08880000u):w;}
ALWAYS_INLINE u32 bool_snap0_20_00100000(u32 w){return((w>>20u)&1u)?(w^0x00100000u):w;}
ALWAYS_INLINE u32 bool_snap0_22_00400000(u32 w){return((w>>22u)&1u)?(w^0x00400000u):w;}
ALWAYS_INLINE u32 bool_snap0_24_01000000(u32 w){return((w>>24u)&1u)?(w^0x01000000u):w;}
ALWAYS_INLINE u32 bool_snap0_25_02000000(u32 w){return((w>>25u)&1u)?(w^0x02000000u):w;}
ALWAYS_INLINE u32 bool_snap0_26_04000000(u32 w){return((w>>26u)&1u)?(w^0x04000000u):w;}
ALWAYS_INLINE u32 bool_snap0_28_10000000(u32 w){return((w>>28u)&1u)?(w^0x10000000u):w;}
ALWAYS_INLINE u32 bool_snap0_29_20000000(u32 w){return((w>>29u)&1u)?(w^0x20000000u):w;}
ALWAYS_INLINE u32 bool_snap0_30_40000000(u32 w){return((w>>30u)&1u)?(w^0x40000000u):w;}
ALWAYS_INLINE u32 bool_snap0_31_80000000(u32 w){return((w>>31u)&1u)?(w^0x80000000u):w;}
ALWAYS_INLINE u32 bool_tog_00000001(u32 w){return w^0x00000001u;}
ALWAYS_INLINE u32 bool_tog_00000002(u32 w){return w^0x00000002u;}
ALWAYS_INLINE u32 bool_tog_00000004(u32 w){return w^0x00000004u;}
ALWAYS_INLINE u32 bool_tog_00000008(u32 w){return w^0x00000008u;}
ALWAYS_INLINE u32 bool_tog_00000020(u32 w){return w^0x00000020u;}
ALWAYS_INLINE u32 bool_tog_00000080(u32 w){return w^0x00000080u;}
ALWAYS_INLINE u32 bool_tog_00000200(u32 w){return w^0x00000200u;}
ALWAYS_INLINE u32 bool_tog_00000400(u32 w){return w^0x00000400u;}
ALWAYS_INLINE u32 bool_tog_00000800(u32 w){return w^0x00000800u;}
ALWAYS_INLINE u32 bool_tog_00001000(u32 w){return w^0x00001000u;}
ALWAYS_INLINE u32 bool_tog_00002000(u32 w){return w^0x00002000u;}
ALWAYS_INLINE u32 bool_tog_00004000(u32 w){return w^0x00004000u;}
ALWAYS_INLINE u32 bool_tog_00008000(u32 w){return w^0x00008000u;}
ALWAYS_INLINE u32 bool_tog_00010000(u32 w){return w^0x00010000u;}
ALWAYS_INLINE u32 bool_tog_00020000(u32 w){return w^0x00020000u;}
ALWAYS_INLINE u32 bool_tog_00040000(u32 w){return w^0x00040000u;}
ALWAYS_INLINE u32 bool_tog_00080000(u32 w){return w^0x00080000u;}
ALWAYS_INLINE u32 bool_tog_00100000(u32 w){return w^0x00100000u;}
ALWAYS_INLINE u32 bool_tog_00100008(u32 w){return w^0x00100008u;}
ALWAYS_INLINE u32 bool_tog_00200015(u32 w){return w^0x00200015u;}
ALWAYS_INLINE u32 bool_tog_00400000(u32 w){return w^0x00400000u;}
ALWAYS_INLINE u32 bool_tog_00811040(u32 w){return w^0x00811040u;}
ALWAYS_INLINE u32 bool_tog_01000000(u32 w){return w^0x01000000u;}
ALWAYS_INLINE u32 bool_tog_02000000(u32 w){return w^0x02000000u;}
ALWAYS_INLINE u32 bool_tog_02000110(u32 w){return w^0x02000110u;}
ALWAYS_INLINE u32 bool_tog_04000000(u32 w){return w^0x04000000u;}
ALWAYS_INLINE u32 bool_tog_04000020(u32 w){return w^0x04000020u;}
ALWAYS_INLINE u32 bool_tog_08200040(u32 w){return w^0x08200040u;}
ALWAYS_INLINE u32 bool_tog_08880000(u32 w){return w^0x08880000u;}
ALWAYS_INLINE u32 bool_tog_10000000(u32 w){return w^0x10000000u;}
ALWAYS_INLINE u32 bool_tog_10000001(u32 w){return w^0x10000001u;}
ALWAYS_INLINE u32 bool_tog_10002000(u32 w){return w^0x10002000u;}
ALWAYS_INLINE u32 bool_tog_20000000(u32 w){return w^0x20000000u;}
ALWAYS_INLINE u32 bool_tog_20100100(u32 w){return w^0x20100100u;}
ALWAYS_INLINE u32 bool_tog_40000000(u32 w){return w^0x40000000u;}
ALWAYS_INLINE u32 bool_tog_80000000(u32 w){return w^0x80000000u;}
ALWAYS_INLINE u32 bool_tog_80010000(u32 w){return w^0x80010000u;}
ALWAYS_INLINE u32 bool_tog_80084400(u32 w){return w^0x80084400u;}
ALWAYS_INLINE u32 bool_tog_c4100028(u32 w){return w^0xc4100028u;}
ALWAYS_INLINE u32 bool_pre18_chk_2(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>2u)&1u,x0=((o.cEL14>>2u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>2u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>2u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>2u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>2u)&1u)&eL,aeR=((o.ne16R>>2u)&1u)&eR;
u32 x4=((o.EL13_cL>>2u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>2u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>2u)&1u)&aL,xaR=((o.a1211xR>>2u)&1u)&aR;
u32 ar11=(o.AR11>>2u)&1u,al11=(o.AL11>>2u)&1u,er15=(o.ER15>>2u)&1u,el15=(o.EL15>>2u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_4(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>4u)&1u,x0=((o.cEL14>>4u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>4u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>4u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>4u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>4u)&1u)&eL,aeR=((o.ne16R>>4u)&1u)&eR;
u32 x4=((o.EL13_cL>>4u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>4u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>4u)&1u)&aL,xaR=((o.a1211xR>>4u)&1u)&aR;
u32 ar11=(o.AR11>>4u)&1u,al11=(o.AL11>>4u)&1u,er15=(o.ER15>>4u)&1u,el15=(o.EL15>>4u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_12(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>12u)&1u,x0=((o.cEL14>>12u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>12u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>12u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>12u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>12u)&1u)&eL,aeR=((o.ne16R>>12u)&1u)&eR;
u32 x4=((o.EL13_cL>>12u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>12u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>12u)&1u)&aL,xaR=((o.a1211xR>>12u)&1u)&aR;
u32 ar11=(o.AR11>>12u)&1u,al11=(o.AL11>>12u)&1u,er15=(o.ER15>>12u)&1u,el15=(o.EL15>>12u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_14(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>14u)&1u,x0=((o.cEL14>>14u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>14u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>14u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>14u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>14u)&1u)&eL,aeR=((o.ne16R>>14u)&1u)&eR;
u32 x4=((o.EL13_cL>>14u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>14u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>14u)&1u)&aL,xaR=((o.a1211xR>>14u)&1u)&aR;
u32 ar11=(o.AR11>>14u)&1u,al11=(o.AL11>>14u)&1u,er15=(o.ER15>>14u)&1u,el15=(o.EL15>>14u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_16(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>16u)&1u,x0=((o.cEL14>>16u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>16u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>16u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>16u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>16u)&1u)&eL,aeR=((o.ne16R>>16u)&1u)&eR;
u32 x4=((o.EL13_cL>>16u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>16u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>16u)&1u)&aL,xaR=((o.a1211xR>>16u)&1u)&aR;
u32 ar11=(o.AR11>>16u)&1u,al11=(o.AL11>>16u)&1u,er15=(o.ER15>>16u)&1u,el15=(o.EL15>>16u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_17(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>17u)&1u,x0=((o.cEL14>>17u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>17u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>17u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>17u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>17u)&1u)&eL,aeR=((o.ne16R>>17u)&1u)&eR;
u32 x4=((o.EL13_cL>>17u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>17u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>17u)&1u)&aL,xaR=((o.a1211xR>>17u)&1u)&aR;
u32 ar11=(o.AR11>>17u)&1u,al11=(o.AL11>>17u)&1u,er15=(o.ER15>>17u)&1u,el15=(o.EL15>>17u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_21(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>21u)&1u,x0=((o.cEL14>>21u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>21u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>21u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>21u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>21u)&1u)&eL,aeR=((o.ne16R>>21u)&1u)&eR;
u32 x4=((o.EL13_cL>>21u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>21u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>21u)&1u)&aL,xaR=((o.a1211xR>>21u)&1u)&aR;
u32 ar11=(o.AR11>>21u)&1u,al11=(o.AL11>>21u)&1u,er15=(o.ER15>>21u)&1u,el15=(o.EL15>>21u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_23(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>23u)&1u,x0=((o.cEL14>>23u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>23u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>23u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>23u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>23u)&1u)&eL,aeR=((o.ne16R>>23u)&1u)&eR;
u32 x4=((o.EL13_cL>>23u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>23u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>23u)&1u)&aL,xaR=((o.a1211xR>>23u)&1u)&aR;
u32 ar11=(o.AR11>>23u)&1u,al11=(o.AL11>>23u)&1u,er15=(o.ER15>>23u)&1u,el15=(o.EL15>>23u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_25(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>25u)&1u,x0=((o.cEL14>>25u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>25u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>25u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>25u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>25u)&1u)&eL,aeR=((o.ne16R>>25u)&1u)&eR;
u32 x4=((o.EL13_cL>>25u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>25u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>25u)&1u)&aL,xaR=((o.a1211xR>>25u)&1u)&aR;
u32 ar11=(o.AR11>>25u)&1u,al11=(o.AL11>>25u)&1u,er15=(o.ER15>>25u)&1u,el15=(o.EL15>>25u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_27(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>27u)&1u,x0=((o.cEL14>>27u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>27u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>27u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>27u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>27u)&1u)&eL,aeR=((o.ne16R>>27u)&1u)&eR;
u32 x4=((o.EL13_cL>>27u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>27u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>27u)&1u)&aL,xaR=((o.a1211xR>>27u)&1u)&aR;
u32 ar11=(o.AR11>>27u)&1u,al11=(o.AL11>>27u)&1u,er15=(o.ER15>>27u)&1u,el15=(o.EL15>>27u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_28(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>28u)&1u,x0=((o.cEL14>>28u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>28u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>28u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>28u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>28u)&1u)&eL,aeR=((o.ne16R>>28u)&1u)&eR;
u32 x4=((o.EL13_cL>>28u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>28u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>28u)&1u)&aL,xaR=((o.a1211xR>>28u)&1u)&aR;
u32 ar11=(o.AR11>>28u)&1u,al11=(o.AL11>>28u)&1u,er15=(o.ER15>>28u)&1u,el15=(o.EL15>>28u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_29(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>29u)&1u,x0=((o.cEL14>>29u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>29u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>29u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>29u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>29u)&1u)&eL,aeR=((o.ne16R>>29u)&1u)&eR;
u32 x4=((o.EL13_cL>>29u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>29u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>29u)&1u)&aL,xaR=((o.a1211xR>>29u)&1u)&aR;
u32 ar11=(o.AR11>>29u)&1u,al11=(o.AL11>>29u)&1u,er15=(o.ER15>>29u)&1u,el15=(o.EL15>>29u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_31(r44v3_outer_t o,u32 cs,u32 w18){
u32 u=(w18>>31u)&1u,x0=((o.cEL14>>31u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>31u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>31u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>31u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>31u)&1u)&eL,aeR=((o.ne16R>>31u)&1u)&eR;
u32 x4=((o.EL13_cL>>31u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>31u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>31u)&1u)&aL,xaR=((o.a1211xR>>31u)&1u)&aR;
u32 ar11=(o.AR11>>31u)&1u,al11=(o.AL11>>31u)&1u,er15=(o.ER15>>31u)&1u,el15=(o.EL15>>31u)&1u;
return(aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_0(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>0u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>0u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>0u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>0u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>0u)&1u,nR=(o.ne16R>>0u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>0u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>0u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>0u)&1u,axR=(o.a1211xR>>0u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>0u)&1u,al11=(o.AL11>>0u)&1u,er15=(o.ER15>>0u)&1u,el15=(o.EL15>>0u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_1(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>1u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>1u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>1u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>1u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>1u)&1u,nR=(o.ne16R>>1u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>1u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>1u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>1u)&1u,axR=(o.a1211xR>>1u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>1u)&1u,al11=(o.AL11>>1u)&1u,er15=(o.ER15>>1u)&1u,el15=(o.EL15>>1u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_3(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>3u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>3u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>3u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>3u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>3u)&1u,nR=(o.ne16R>>3u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>3u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>3u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>3u)&1u,axR=(o.a1211xR>>3u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>3u)&1u,al11=(o.AL11>>3u)&1u,er15=(o.ER15>>3u)&1u,el15=(o.EL15>>3u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_5(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>5u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>5u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>5u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>5u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>5u)&1u,nR=(o.ne16R>>5u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>5u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>5u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>5u)&1u,axR=(o.a1211xR>>5u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>5u)&1u,al11=(o.AL11>>5u)&1u,er15=(o.ER15>>5u)&1u,el15=(o.EL15>>5u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_6(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>6u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>6u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>6u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>6u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>6u)&1u,nR=(o.ne16R>>6u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>6u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>6u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>6u)&1u,axR=(o.a1211xR>>6u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>6u)&1u,al11=(o.AL11>>6u)&1u,er15=(o.ER15>>6u)&1u,el15=(o.EL15>>6u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_7(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>7u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>7u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>7u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>7u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>7u)&1u,nR=(o.ne16R>>7u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>7u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>7u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>7u)&1u,axR=(o.a1211xR>>7u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>7u)&1u,al11=(o.AL11>>7u)&1u,er15=(o.ER15>>7u)&1u,el15=(o.EL15>>7u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_8(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>8u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>8u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>8u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>8u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>8u)&1u,nR=(o.ne16R>>8u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>8u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>8u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>8u)&1u,axR=(o.a1211xR>>8u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>8u)&1u,al11=(o.AL11>>8u)&1u,er15=(o.ER15>>8u)&1u,el15=(o.EL15>>8u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_9(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>9u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>9u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>9u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>9u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>9u)&1u,nR=(o.ne16R>>9u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>9u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>9u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>9u)&1u,axR=(o.a1211xR>>9u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>9u)&1u,al11=(o.AL11>>9u)&1u,er15=(o.ER15>>9u)&1u,el15=(o.EL15>>9u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_10(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>10u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>10u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>10u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>10u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>10u)&1u,nR=(o.ne16R>>10u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>10u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>10u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>10u)&1u,axR=(o.a1211xR>>10u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>10u)&1u,al11=(o.AL11>>10u)&1u,er15=(o.ER15>>10u)&1u,el15=(o.EL15>>10u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_11(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>11u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>11u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>11u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>11u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>11u)&1u,nR=(o.ne16R>>11u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>11u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>11u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>11u)&1u,axR=(o.a1211xR>>11u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>11u)&1u,al11=(o.AL11>>11u)&1u,er15=(o.ER15>>11u)&1u,el15=(o.EL15>>11u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_13(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>13u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>13u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>13u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>13u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>13u)&1u,nR=(o.ne16R>>13u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>13u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>13u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>13u)&1u,axR=(o.a1211xR>>13u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>13u)&1u,al11=(o.AL11>>13u)&1u,er15=(o.ER15>>13u)&1u,el15=(o.EL15>>13u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_15(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>15u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>15u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>15u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>15u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>15u)&1u,nR=(o.ne16R>>15u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>15u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>15u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>15u)&1u,axR=(o.a1211xR>>15u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>15u)&1u,al11=(o.AL11>>15u)&1u,er15=(o.ER15>>15u)&1u,el15=(o.EL15>>15u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_18(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>18u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>18u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>18u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>18u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>18u)&1u,nR=(o.ne16R>>18u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>18u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>18u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>18u)&1u,axR=(o.a1211xR>>18u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>18u)&1u,al11=(o.AL11>>18u)&1u,er15=(o.ER15>>18u)&1u,el15=(o.EL15>>18u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_19(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>19u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>19u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>19u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>19u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>19u)&1u,nR=(o.ne16R>>19u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>19u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>19u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>19u)&1u,axR=(o.a1211xR>>19u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>19u)&1u,al11=(o.AL11>>19u)&1u,er15=(o.ER15>>19u)&1u,el15=(o.EL15>>19u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_20(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>20u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>20u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>20u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>20u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>20u)&1u,nR=(o.ne16R>>20u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>20u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>20u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>20u)&1u,axR=(o.a1211xR>>20u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>20u)&1u,al11=(o.AL11>>20u)&1u,er15=(o.ER15>>20u)&1u,el15=(o.EL15>>20u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_22(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>22u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>22u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>22u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>22u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>22u)&1u,nR=(o.ne16R>>22u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>22u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>22u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>22u)&1u,axR=(o.a1211xR>>22u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>22u)&1u,al11=(o.AL11>>22u)&1u,er15=(o.ER15>>22u)&1u,el15=(o.EL15>>22u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_24(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>24u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>24u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>24u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>24u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>24u)&1u,nR=(o.ne16R>>24u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>24u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>24u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>24u)&1u,axR=(o.a1211xR>>24u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>24u)&1u,al11=(o.AL11>>24u)&1u,er15=(o.ER15>>24u)&1u,el15=(o.EL15>>24u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_26(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>26u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>26u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>26u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>26u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>26u)&1u,nR=(o.ne16R>>26u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>26u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>26u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>26u)&1u,axR=(o.a1211xR>>26u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>26u)&1u,al11=(o.AL11>>26u)&1u,er15=(o.ER15>>26u)&1u,el15=(o.EL15>>26u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_30(r44v3_outer_t o,u32 cs){
u32 x0=((o.cEL14>>30u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>30u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>30u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>30u)&1u)^((cs>>3u)&1u);
u32 nL=(o.ne16L>>30u)&1u,nR=(o.ne16R>>30u)&1u,aeL0=nL&x0,aeL1=aeL0^nL,aeR0=nR&x1,aeR1=aeR0^nR;
u32 x4=((o.EL13_cL>>30u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>30u)&1u)^((cs>>5u)&1u);
u32 ebL0=x4^aeL0,ebL1=ebL0^nL,ebR0=x5^aeR0,ebR1=ebR0^nR;
u32 axL=(o.a1211xL>>30u)&1u,axR=(o.a1211xR>>30u)&1u,xaL0=axL&x2,xaL1=xaL0^axL,xaR0=axR&x3,xaR1=xaR0^axR;
u32 ar11=(o.AR11>>30u)&1u,al11=(o.AL11>>30u)&1u,er15=(o.ER15>>30u)&1u,el15=(o.EL15>>30u)&1u;
u32 mRx0=ar11^x3,mLx0=al11^x2;
u32 p0=(aeL0<<0u)|(aeR0<<1u)|(ebL0<<2u)|(ebR0<<3u)|(xaL0<<4u)|(xaR0<<5u)|((ar11&x3)<<6u)|(mRx0<<7u)|((al11&x2)<<8u)|(mLx0<<9u)|((er15&x1)<<10u)|((el15&x0)<<11u);
u32 p1=(aeL1<<0u)|(aeR1<<1u)|(ebL1<<2u)|(ebR1<<3u)|(xaL1<<4u)|(xaR1<<5u)|((ar11&(x3^1u))<<6u)|((mRx0^1u)<<7u)|((al11&(x2^1u))<<8u)|((mLx0^1u)<<9u)|((er15&(x1^1u))<<10u)|((el15&(x0^1u))<<11u);
return p0|(p1<<12u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_0(r44v3_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA9L>>0u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>0u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>0u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>0u)&1u)^((o.EL15>>0u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_0(r44v3_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>0u)&1u,el15=(o.EL15>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_1(r44v3_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA9L>>1u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>1u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>1u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>1u)&1u)^((o.EL15>>1u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_1(r44v3_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>1u)&1u,el15=(o.EL15>>1u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_3(r44v3_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA9L>>3u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>3u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>3u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>3u)&1u)^((o.EL15>>3u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_3(r44v3_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>3u)&1u,el15=(o.EL15>>3u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_6(r44v3_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA9L>>6u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>6u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>6u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>6u)&1u)^((o.EL15>>6u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_6(r44v3_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>6u)&1u,el15=(o.EL15>>6u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_13(r44v3_outer_t o,u32 cs,u32 pd){
u32 k8L=((o.bA9L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>13u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>13u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>13u)&1u)^((o.EL15>>13u)&1u));
return(k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_13(r44v3_outer_t o,u32 cs,u32 p,u32 qctx){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>13u)&1u,el15=(o.EL15>>13u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_5(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>5u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>5u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>5u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>5u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_5(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>5u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>5u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_7(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>7u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>7u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>7u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>7u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_7(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>7u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>7u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_8(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>8u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>8u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>8u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_8(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>8u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>8u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_9(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>9u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>9u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>9u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>9u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_9(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>9u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>9u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_10(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>10u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>10u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>10u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>10u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_10(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>10u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>10u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_11(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>11u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>11u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>11u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>11u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_11(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>11u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>11u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_15(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>15u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>15u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>15u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>15u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_15(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>15u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>15u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_18(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>18u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>18u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>18u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>18u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_18(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>18u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>18u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_19(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>19u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>19u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>19u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>19u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_19(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>19u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>19u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_20(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>20u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>20u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>20u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>20u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_20(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>20u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>20u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_22(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>22u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>22u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>22u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>22u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_22(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>22u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>22u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_24(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>24u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>24u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>24u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>24u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_24(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>24u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>24u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_26(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>26u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>26u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>26u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>26u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_26(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>26u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>26u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_30(r44v3_outer_t o,u32 cs,u32 w17){
u32 u=(w17>>30u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>30u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>30u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>30u)&1u);
return(k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_30(r44v3_outer_t o,u32 cs,u32 p,u32 ctx){
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>30u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>30u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_4(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>4u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>4u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>4u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>4u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>4u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>4u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_12(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>12u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>12u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>12u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>12u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>12u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>12u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_14(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>14u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>14u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>14u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>14u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>14u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>14u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_21(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>21u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>21u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>21u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>21u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>21u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>21u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_23(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>23u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>23u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>23u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>23u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>23u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>23u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_27(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>27u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>27u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>27u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>27u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>27u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_28(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>28u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>28u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>28u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>28u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>28u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>28u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_31(r44v3_outer_t o,u32 cs,u32 p,u32 w17){
u32 u=(w17>>31u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>31u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>31u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>31u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>31u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>31u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return(eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_2(r44v3_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>2u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>2u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>2u)&1u,el15=(o.EL15>>2u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>2u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_16(r44v3_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>16u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>16u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>16u)&1u,el15=(o.EL15>>16u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_17(r44v3_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>17u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>17u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>17u)&1u,el15=(o.EL15>>17u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>17u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_25(r44v3_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>25u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>25u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>25u)&1u,el15=(o.EL15>>25u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>25u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_29(r44v3_outer_t o,u32 cs,u32 p){
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>29u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>29u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>29u)&1u,el15=(o.EL15>>29u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>29u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_slice1_carry_0(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>0u)&1u,u17=(w17>>0u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>0u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>0u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_1(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>1u)&1u,u17=(w17>>1u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>1u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>1u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_2(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>2u)&1u,u17=(w17>>2u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>2u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>2u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_3(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>3u)&1u,u17=(w17>>3u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>3u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>3u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_4(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>4u)&1u,u17=(w17>>4u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>4u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>4u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_5(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>5u)&1u,u17=(w17>>5u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>5u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>5u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_6(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>6u)&1u,u17=(w17>>6u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>6u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>6u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_7(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>7u)&1u,u17=(w17>>7u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>7u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>7u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_8(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>8u)&1u,u17=(w17>>8u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>8u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>8u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_9(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>9u)&1u,u17=(w17>>9u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>9u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>9u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_10(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>10u)&1u,u17=(w17>>10u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>10u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>10u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_11(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>11u)&1u,u17=(w17>>11u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>11u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>11u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_12(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>12u)&1u,u17=(w17>>12u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>12u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>12u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_13(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>13u)&1u,u17=(w17>>13u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>13u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>13u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_14(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>14u)&1u,u17=(w17>>14u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>14u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>14u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_15(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>15u)&1u,u17=(w17>>15u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>15u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>15u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_16(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>16u)&1u,u17=(w17>>16u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>16u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>16u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_17(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>17u)&1u,u17=(w17>>17u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>17u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>17u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_18(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>18u)&1u,u17=(w17>>18u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>18u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>18u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_19(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>19u)&1u,u17=(w17>>19u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>19u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>19u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_20(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>20u)&1u,u17=(w17>>20u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>20u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>20u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_21(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>21u)&1u,u17=(w17>>21u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>21u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>21u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_22(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>22u)&1u,u17=(w17>>22u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>22u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>22u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_23(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>23u)&1u,u17=(w17>>23u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>23u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>23u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_24(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>24u)&1u,u17=(w17>>24u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>24u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>24u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_25(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>25u)&1u,u17=(w17>>25u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>25u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>25u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_26(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>26u)&1u,u17=(w17>>26u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>26u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>26u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_27(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>27u)&1u,u17=(w17>>27u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>27u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>27u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_28(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>28u)&1u,u17=(w17>>28u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>28u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>28u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_29(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>29u)&1u,u17=(w17>>29u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>29u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>29u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_30(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18){
u32 u18=(w18>>30u)&1u,u17=(w17>>30u)&1u;
u32 b0=BOR3((cm>>0u)&1u,(cx>>0u)&1u,u18),b1=BOR3((cm>>1u)&1u,(cx>>1u)&1u,u18);
u32 b2=BOR3((cm>>2u)&1u,(cx>>2u)&1u,u18),b3=BOR3((cm>>3u)&1u,(cx>>3u)&1u,u18);
u32 b4=BOR3((cm>>4u)&1u,(cx>>4u)&1u,(cm>>15u)&1u),b5=BOR3((cm>>5u)&1u,(cx>>5u)&1u,(cm>>16u)&1u);
u32 b6=BOR3_K(u17,(cm>>6u)&1u,(cm>>17u)&1u,(cx>>6u)&1u),b7=BOR3_K(u17,(cm>>7u)&1u,(cm>>18u)&1u,(cx>>7u)&1u);
u32 b8=ADD3_K((o.bA9L>>30u)&1u,(cm>>8u)&1u,(cm>>21u)&1u,(cx>>8u)&1u),b9=ADD3((cm>>23u)&1u,(cm>>19u)&1u,(cx>>9u)&1u,(cm>>9u)&1u);
u32 b10=ADD3_K((o.bA9R>>30u)&1u,(cm>>10u)&1u,(cm>>22u)&1u,(cx>>10u)&1u),b11=ADD3((cm>>24u)&1u,(cm>>20u)&1u,(cx>>11u)&1u,(cm>>11u)&1u);
u32 c0=(cm>>12u)&1u,c1=(cm>>13u)&1u,c2=(cm>>14u)&1u,majR=(cm>>25u)&1u,majL=(cm>>26u)&1u,chR=(cm>>27u)&1u,chL=(cm>>28u)&1u;
u32 x0=majR^chL,s0_=x0^(majL^1u),c0_=(majR&chL)|(x0&(majL^1u)),ncr=chR^1u;
u32 k_any=(s0_|ncr)|c0,k_all=(s0_&ncr)&c0,k_mid=k_any^k_all,u2=c2|k_all;
u32 x1=c0_^k_mid,nc0=x1^c1,cc1=(c0_&k_mid)|(x1&c1),nc1=u2^cc1,nc2=u2&cc1;
return(b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_f13_step_0(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>0u)&1u)^b0,x1=((g_f16_ca2>>0u)&1u)^b1,x2=((g_f16_ce1>>0u)&1u)^b2,x3=((g_f16_ce2>>0u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>0u)&1u)^(((g_f16_mar_x>>0u)&1u)&d0),mL=((g_f16_mal_b>>0u)&1u)^(((g_f16_mal_x>>0u)&1u)&d1);
u32 cR=((g_f16_cer_b>>0u)&1u)^(((g_f16_cer_e>>0u)&1u)&d2),cL=((g_f16_cel_b>>0u)&1u)^(((g_f16_cel_e>>0u)&1u)&d3);
u32 rh=((g_f16_rhs16>>0u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_0(u32 st,u32 cw){return bool_f13_step_0(st,(cw>>0u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_1(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>1u)&1u)^b0,x1=((g_f16_ca2>>1u)&1u)^b1,x2=((g_f16_ce1>>1u)&1u)^b2,x3=((g_f16_ce2>>1u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>1u)&1u)^(((g_f16_mar_x>>1u)&1u)&d0),mL=((g_f16_mal_b>>1u)&1u)^(((g_f16_mal_x>>1u)&1u)&d1);
u32 cR=((g_f16_cer_b>>1u)&1u)^(((g_f16_cer_e>>1u)&1u)&d2),cL=((g_f16_cel_b>>1u)&1u)^(((g_f16_cel_e>>1u)&1u)&d3);
u32 rh=((g_f16_rhs16>>1u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_1(u32 st,u32 cw){return bool_f13_step_1(st,(cw>>1u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_2(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>2u)&1u)^b0,x1=((g_f16_ca2>>2u)&1u)^b1,x2=((g_f16_ce1>>2u)&1u)^b2,x3=((g_f16_ce2>>2u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>2u)&1u)^(((g_f16_mar_x>>2u)&1u)&d0),mL=((g_f16_mal_b>>2u)&1u)^(((g_f16_mal_x>>2u)&1u)&d1);
u32 cR=((g_f16_cer_b>>2u)&1u)^(((g_f16_cer_e>>2u)&1u)&d2),cL=((g_f16_cel_b>>2u)&1u)^(((g_f16_cel_e>>2u)&1u)&d3);
u32 rh=((g_f16_rhs16>>2u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_2(u32 st,u32 cw){return bool_f13_step_2(st,(cw>>2u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_3(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>3u)&1u)^b0,x1=((g_f16_ca2>>3u)&1u)^b1,x2=((g_f16_ce1>>3u)&1u)^b2,x3=((g_f16_ce2>>3u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>3u)&1u)^(((g_f16_mar_x>>3u)&1u)&d0),mL=((g_f16_mal_b>>3u)&1u)^(((g_f16_mal_x>>3u)&1u)&d1);
u32 cR=((g_f16_cer_b>>3u)&1u)^(((g_f16_cer_e>>3u)&1u)&d2),cL=((g_f16_cel_b>>3u)&1u)^(((g_f16_cel_e>>3u)&1u)&d3);
u32 rh=((g_f16_rhs16>>3u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_3(u32 st,u32 cw){return bool_f13_step_3(st,(cw>>3u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_4(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>4u)&1u)^b0,x1=((g_f16_ca2>>4u)&1u)^b1,x2=((g_f16_ce1>>4u)&1u)^b2,x3=((g_f16_ce2>>4u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>4u)&1u)^(((g_f16_mar_x>>4u)&1u)&d0),mL=((g_f16_mal_b>>4u)&1u)^(((g_f16_mal_x>>4u)&1u)&d1);
u32 cR=((g_f16_cer_b>>4u)&1u)^(((g_f16_cer_e>>4u)&1u)&d2),cL=((g_f16_cel_b>>4u)&1u)^(((g_f16_cel_e>>4u)&1u)&d3);
u32 rh=((g_f16_rhs16>>4u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_4(u32 st,u32 cw){return bool_f13_step_4(st,(cw>>4u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_5(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>5u)&1u)^b0,x1=((g_f16_ca2>>5u)&1u)^b1,x2=((g_f16_ce1>>5u)&1u)^b2,x3=((g_f16_ce2>>5u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>5u)&1u)^(((g_f16_mar_x>>5u)&1u)&d0),mL=((g_f16_mal_b>>5u)&1u)^(((g_f16_mal_x>>5u)&1u)&d1);
u32 cR=((g_f16_cer_b>>5u)&1u)^(((g_f16_cer_e>>5u)&1u)&d2),cL=((g_f16_cel_b>>5u)&1u)^(((g_f16_cel_e>>5u)&1u)&d3);
u32 rh=((g_f16_rhs16>>5u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_5(u32 st,u32 cw){return bool_f13_step_5(st,(cw>>5u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_6(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>6u)&1u)^b0,x1=((g_f16_ca2>>6u)&1u)^b1,x2=((g_f16_ce1>>6u)&1u)^b2,x3=((g_f16_ce2>>6u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>6u)&1u)^(((g_f16_mar_x>>6u)&1u)&d0),mL=((g_f16_mal_b>>6u)&1u)^(((g_f16_mal_x>>6u)&1u)&d1);
u32 cR=((g_f16_cer_b>>6u)&1u)^(((g_f16_cer_e>>6u)&1u)&d2),cL=((g_f16_cel_b>>6u)&1u)^(((g_f16_cel_e>>6u)&1u)&d3);
u32 rh=((g_f16_rhs16>>6u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_6(u32 st,u32 cw){return bool_f13_step_6(st,(cw>>6u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_7(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>7u)&1u)^b0,x1=((g_f16_ca2>>7u)&1u)^b1,x2=((g_f16_ce1>>7u)&1u)^b2,x3=((g_f16_ce2>>7u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>7u)&1u)^(((g_f16_mar_x>>7u)&1u)&d0),mL=((g_f16_mal_b>>7u)&1u)^(((g_f16_mal_x>>7u)&1u)&d1);
u32 cR=((g_f16_cer_b>>7u)&1u)^(((g_f16_cer_e>>7u)&1u)&d2),cL=((g_f16_cel_b>>7u)&1u)^(((g_f16_cel_e>>7u)&1u)&d3);
u32 rh=((g_f16_rhs16>>7u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_7(u32 st,u32 cw){return bool_f13_step_7(st,(cw>>7u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_8(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>8u)&1u)^b0,x1=((g_f16_ca2>>8u)&1u)^b1,x2=((g_f16_ce1>>8u)&1u)^b2,x3=((g_f16_ce2>>8u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>8u)&1u)^(((g_f16_mar_x>>8u)&1u)&d0),mL=((g_f16_mal_b>>8u)&1u)^(((g_f16_mal_x>>8u)&1u)&d1);
u32 cR=((g_f16_cer_b>>8u)&1u)^(((g_f16_cer_e>>8u)&1u)&d2),cL=((g_f16_cel_b>>8u)&1u)^(((g_f16_cel_e>>8u)&1u)&d3);
u32 rh=((g_f16_rhs16>>8u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_8(u32 st,u32 cw){return bool_f13_step_8(st,(cw>>8u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_9(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>9u)&1u)^b0,x1=((g_f16_ca2>>9u)&1u)^b1,x2=((g_f16_ce1>>9u)&1u)^b2,x3=((g_f16_ce2>>9u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>9u)&1u)^(((g_f16_mar_x>>9u)&1u)&d0),mL=((g_f16_mal_b>>9u)&1u)^(((g_f16_mal_x>>9u)&1u)&d1);
u32 cR=((g_f16_cer_b>>9u)&1u)^(((g_f16_cer_e>>9u)&1u)&d2),cL=((g_f16_cel_b>>9u)&1u)^(((g_f16_cel_e>>9u)&1u)&d3);
u32 rh=((g_f16_rhs16>>9u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_9(u32 st,u32 cw){return bool_f13_step_9(st,(cw>>9u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_10(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>10u)&1u)^b0,x1=((g_f16_ca2>>10u)&1u)^b1,x2=((g_f16_ce1>>10u)&1u)^b2,x3=((g_f16_ce2>>10u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>10u)&1u)^(((g_f16_mar_x>>10u)&1u)&d0),mL=((g_f16_mal_b>>10u)&1u)^(((g_f16_mal_x>>10u)&1u)&d1);
u32 cR=((g_f16_cer_b>>10u)&1u)^(((g_f16_cer_e>>10u)&1u)&d2),cL=((g_f16_cel_b>>10u)&1u)^(((g_f16_cel_e>>10u)&1u)&d3);
u32 rh=((g_f16_rhs16>>10u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_10(u32 st,u32 cw){return bool_f13_step_10(st,(cw>>10u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_11(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>11u)&1u)^b0,x1=((g_f16_ca2>>11u)&1u)^b1,x2=((g_f16_ce1>>11u)&1u)^b2,x3=((g_f16_ce2>>11u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>11u)&1u)^(((g_f16_mar_x>>11u)&1u)&d0),mL=((g_f16_mal_b>>11u)&1u)^(((g_f16_mal_x>>11u)&1u)&d1);
u32 cR=((g_f16_cer_b>>11u)&1u)^(((g_f16_cer_e>>11u)&1u)&d2),cL=((g_f16_cel_b>>11u)&1u)^(((g_f16_cel_e>>11u)&1u)&d3);
u32 rh=((g_f16_rhs16>>11u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_11(u32 st,u32 cw){return bool_f13_step_11(st,(cw>>11u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_12(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>12u)&1u)^b0,x1=((g_f16_ca2>>12u)&1u)^b1,x2=((g_f16_ce1>>12u)&1u)^b2,x3=((g_f16_ce2>>12u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>12u)&1u)^(((g_f16_mar_x>>12u)&1u)&d0),mL=((g_f16_mal_b>>12u)&1u)^(((g_f16_mal_x>>12u)&1u)&d1);
u32 cR=((g_f16_cer_b>>12u)&1u)^(((g_f16_cer_e>>12u)&1u)&d2),cL=((g_f16_cel_b>>12u)&1u)^(((g_f16_cel_e>>12u)&1u)&d3);
u32 rh=((g_f16_rhs16>>12u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_12(u32 st,u32 cw){return bool_f13_step_12(st,(cw>>12u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_13(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>13u)&1u)^b0,x1=((g_f16_ca2>>13u)&1u)^b1,x2=((g_f16_ce1>>13u)&1u)^b2,x3=((g_f16_ce2>>13u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>13u)&1u)^(((g_f16_mar_x>>13u)&1u)&d0),mL=((g_f16_mal_b>>13u)&1u)^(((g_f16_mal_x>>13u)&1u)&d1);
u32 cR=((g_f16_cer_b>>13u)&1u)^(((g_f16_cer_e>>13u)&1u)&d2),cL=((g_f16_cel_b>>13u)&1u)^(((g_f16_cel_e>>13u)&1u)&d3);
u32 rh=((g_f16_rhs16>>13u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_13(u32 st,u32 cw){return bool_f13_step_13(st,(cw>>13u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_14(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>14u)&1u)^b0,x1=((g_f16_ca2>>14u)&1u)^b1,x2=((g_f16_ce1>>14u)&1u)^b2,x3=((g_f16_ce2>>14u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>14u)&1u)^(((g_f16_mar_x>>14u)&1u)&d0),mL=((g_f16_mal_b>>14u)&1u)^(((g_f16_mal_x>>14u)&1u)&d1);
u32 cR=((g_f16_cer_b>>14u)&1u)^(((g_f16_cer_e>>14u)&1u)&d2),cL=((g_f16_cel_b>>14u)&1u)^(((g_f16_cel_e>>14u)&1u)&d3);
u32 rh=((g_f16_rhs16>>14u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_14(u32 st,u32 cw){return bool_f13_step_14(st,(cw>>14u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_15(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>15u)&1u)^b0,x1=((g_f16_ca2>>15u)&1u)^b1,x2=((g_f16_ce1>>15u)&1u)^b2,x3=((g_f16_ce2>>15u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>15u)&1u)^(((g_f16_mar_x>>15u)&1u)&d0),mL=((g_f16_mal_b>>15u)&1u)^(((g_f16_mal_x>>15u)&1u)&d1);
u32 cR=((g_f16_cer_b>>15u)&1u)^(((g_f16_cer_e>>15u)&1u)&d2),cL=((g_f16_cel_b>>15u)&1u)^(((g_f16_cel_e>>15u)&1u)&d3);
u32 rh=((g_f16_rhs16>>15u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_15(u32 st,u32 cw){return bool_f13_step_15(st,(cw>>15u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_16(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>16u)&1u)^b0,x1=((g_f16_ca2>>16u)&1u)^b1,x2=((g_f16_ce1>>16u)&1u)^b2,x3=((g_f16_ce2>>16u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>16u)&1u)^(((g_f16_mar_x>>16u)&1u)&d0),mL=((g_f16_mal_b>>16u)&1u)^(((g_f16_mal_x>>16u)&1u)&d1);
u32 cR=((g_f16_cer_b>>16u)&1u)^(((g_f16_cer_e>>16u)&1u)&d2),cL=((g_f16_cel_b>>16u)&1u)^(((g_f16_cel_e>>16u)&1u)&d3);
u32 rh=((g_f16_rhs16>>16u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_16(u32 st,u32 cw){return bool_f13_step_16(st,(cw>>16u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_17(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>17u)&1u)^b0,x1=((g_f16_ca2>>17u)&1u)^b1,x2=((g_f16_ce1>>17u)&1u)^b2,x3=((g_f16_ce2>>17u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>17u)&1u)^(((g_f16_mar_x>>17u)&1u)&d0),mL=((g_f16_mal_b>>17u)&1u)^(((g_f16_mal_x>>17u)&1u)&d1);
u32 cR=((g_f16_cer_b>>17u)&1u)^(((g_f16_cer_e>>17u)&1u)&d2),cL=((g_f16_cel_b>>17u)&1u)^(((g_f16_cel_e>>17u)&1u)&d3);
u32 rh=((g_f16_rhs16>>17u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_17(u32 st,u32 cw){return bool_f13_step_17(st,(cw>>17u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_18(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>18u)&1u)^b0,x1=((g_f16_ca2>>18u)&1u)^b1,x2=((g_f16_ce1>>18u)&1u)^b2,x3=((g_f16_ce2>>18u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>18u)&1u)^(((g_f16_mar_x>>18u)&1u)&d0),mL=((g_f16_mal_b>>18u)&1u)^(((g_f16_mal_x>>18u)&1u)&d1);
u32 cR=((g_f16_cer_b>>18u)&1u)^(((g_f16_cer_e>>18u)&1u)&d2),cL=((g_f16_cel_b>>18u)&1u)^(((g_f16_cel_e>>18u)&1u)&d3);
u32 rh=((g_f16_rhs16>>18u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_18(u32 st,u32 cw){return bool_f13_step_18(st,(cw>>18u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_19(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>19u)&1u)^b0,x1=((g_f16_ca2>>19u)&1u)^b1,x2=((g_f16_ce1>>19u)&1u)^b2,x3=((g_f16_ce2>>19u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>19u)&1u)^(((g_f16_mar_x>>19u)&1u)&d0),mL=((g_f16_mal_b>>19u)&1u)^(((g_f16_mal_x>>19u)&1u)&d1);
u32 cR=((g_f16_cer_b>>19u)&1u)^(((g_f16_cer_e>>19u)&1u)&d2),cL=((g_f16_cel_b>>19u)&1u)^(((g_f16_cel_e>>19u)&1u)&d3);
u32 rh=((g_f16_rhs16>>19u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_19(u32 st,u32 cw){return bool_f13_step_19(st,(cw>>19u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_20(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>20u)&1u)^b0,x1=((g_f16_ca2>>20u)&1u)^b1,x2=((g_f16_ce1>>20u)&1u)^b2,x3=((g_f16_ce2>>20u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>20u)&1u)^(((g_f16_mar_x>>20u)&1u)&d0),mL=((g_f16_mal_b>>20u)&1u)^(((g_f16_mal_x>>20u)&1u)&d1);
u32 cR=((g_f16_cer_b>>20u)&1u)^(((g_f16_cer_e>>20u)&1u)&d2),cL=((g_f16_cel_b>>20u)&1u)^(((g_f16_cel_e>>20u)&1u)&d3);
u32 rh=((g_f16_rhs16>>20u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_20(u32 st,u32 cw){return bool_f13_step_20(st,(cw>>20u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_21(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>21u)&1u)^b0,x1=((g_f16_ca2>>21u)&1u)^b1,x2=((g_f16_ce1>>21u)&1u)^b2,x3=((g_f16_ce2>>21u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>21u)&1u)^(((g_f16_mar_x>>21u)&1u)&d0),mL=((g_f16_mal_b>>21u)&1u)^(((g_f16_mal_x>>21u)&1u)&d1);
u32 cR=((g_f16_cer_b>>21u)&1u)^(((g_f16_cer_e>>21u)&1u)&d2),cL=((g_f16_cel_b>>21u)&1u)^(((g_f16_cel_e>>21u)&1u)&d3);
u32 rh=((g_f16_rhs16>>21u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_21(u32 st,u32 cw){return bool_f13_step_21(st,(cw>>21u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_22(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>22u)&1u)^b0,x1=((g_f16_ca2>>22u)&1u)^b1,x2=((g_f16_ce1>>22u)&1u)^b2,x3=((g_f16_ce2>>22u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>22u)&1u)^(((g_f16_mar_x>>22u)&1u)&d0),mL=((g_f16_mal_b>>22u)&1u)^(((g_f16_mal_x>>22u)&1u)&d1);
u32 cR=((g_f16_cer_b>>22u)&1u)^(((g_f16_cer_e>>22u)&1u)&d2),cL=((g_f16_cel_b>>22u)&1u)^(((g_f16_cel_e>>22u)&1u)&d3);
u32 rh=((g_f16_rhs16>>22u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_22(u32 st,u32 cw){return bool_f13_step_22(st,(cw>>22u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_23(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>23u)&1u)^b0,x1=((g_f16_ca2>>23u)&1u)^b1,x2=((g_f16_ce1>>23u)&1u)^b2,x3=((g_f16_ce2>>23u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>23u)&1u)^(((g_f16_mar_x>>23u)&1u)&d0),mL=((g_f16_mal_b>>23u)&1u)^(((g_f16_mal_x>>23u)&1u)&d1);
u32 cR=((g_f16_cer_b>>23u)&1u)^(((g_f16_cer_e>>23u)&1u)&d2),cL=((g_f16_cel_b>>23u)&1u)^(((g_f16_cel_e>>23u)&1u)&d3);
u32 rh=((g_f16_rhs16>>23u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_23(u32 st,u32 cw){return bool_f13_step_23(st,(cw>>23u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_24(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>24u)&1u)^b0,x1=((g_f16_ca2>>24u)&1u)^b1,x2=((g_f16_ce1>>24u)&1u)^b2,x3=((g_f16_ce2>>24u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>24u)&1u)^(((g_f16_mar_x>>24u)&1u)&d0),mL=((g_f16_mal_b>>24u)&1u)^(((g_f16_mal_x>>24u)&1u)&d1);
u32 cR=((g_f16_cer_b>>24u)&1u)^(((g_f16_cer_e>>24u)&1u)&d2),cL=((g_f16_cel_b>>24u)&1u)^(((g_f16_cel_e>>24u)&1u)&d3);
u32 rh=((g_f16_rhs16>>24u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_24(u32 st,u32 cw){return bool_f13_step_24(st,(cw>>24u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_25(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>25u)&1u)^b0,x1=((g_f16_ca2>>25u)&1u)^b1,x2=((g_f16_ce1>>25u)&1u)^b2,x3=((g_f16_ce2>>25u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>25u)&1u)^(((g_f16_mar_x>>25u)&1u)&d0),mL=((g_f16_mal_b>>25u)&1u)^(((g_f16_mal_x>>25u)&1u)&d1);
u32 cR=((g_f16_cer_b>>25u)&1u)^(((g_f16_cer_e>>25u)&1u)&d2),cL=((g_f16_cel_b>>25u)&1u)^(((g_f16_cel_e>>25u)&1u)&d3);
u32 rh=((g_f16_rhs16>>25u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_25(u32 st,u32 cw){return bool_f13_step_25(st,(cw>>25u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_26(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>26u)&1u)^b0,x1=((g_f16_ca2>>26u)&1u)^b1,x2=((g_f16_ce1>>26u)&1u)^b2,x3=((g_f16_ce2>>26u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>26u)&1u)^(((g_f16_mar_x>>26u)&1u)&d0),mL=((g_f16_mal_b>>26u)&1u)^(((g_f16_mal_x>>26u)&1u)&d1);
u32 cR=((g_f16_cer_b>>26u)&1u)^(((g_f16_cer_e>>26u)&1u)&d2),cL=((g_f16_cel_b>>26u)&1u)^(((g_f16_cel_e>>26u)&1u)&d3);
u32 rh=((g_f16_rhs16>>26u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_26(u32 st,u32 cw){return bool_f13_step_26(st,(cw>>26u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_27(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>27u)&1u)^b0,x1=((g_f16_ca2>>27u)&1u)^b1,x2=((g_f16_ce1>>27u)&1u)^b2,x3=((g_f16_ce2>>27u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>27u)&1u)^(((g_f16_mar_x>>27u)&1u)&d0),mL=((g_f16_mal_b>>27u)&1u)^(((g_f16_mal_x>>27u)&1u)&d1);
u32 cR=((g_f16_cer_b>>27u)&1u)^(((g_f16_cer_e>>27u)&1u)&d2),cL=((g_f16_cel_b>>27u)&1u)^(((g_f16_cel_e>>27u)&1u)&d3);
u32 rh=((g_f16_rhs16>>27u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_27(u32 st,u32 cw){return bool_f13_step_27(st,(cw>>27u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_28(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>28u)&1u)^b0,x1=((g_f16_ca2>>28u)&1u)^b1,x2=((g_f16_ce1>>28u)&1u)^b2,x3=((g_f16_ce2>>28u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>28u)&1u)^(((g_f16_mar_x>>28u)&1u)&d0),mL=((g_f16_mal_b>>28u)&1u)^(((g_f16_mal_x>>28u)&1u)&d1);
u32 cR=((g_f16_cer_b>>28u)&1u)^(((g_f16_cer_e>>28u)&1u)&d2),cL=((g_f16_cel_b>>28u)&1u)^(((g_f16_cel_e>>28u)&1u)&d3);
u32 rh=((g_f16_rhs16>>28u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_28(u32 st,u32 cw){return bool_f13_step_28(st,(cw>>28u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_29(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>29u)&1u)^b0,x1=((g_f16_ca2>>29u)&1u)^b1,x2=((g_f16_ce1>>29u)&1u)^b2,x3=((g_f16_ce2>>29u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>29u)&1u)^(((g_f16_mar_x>>29u)&1u)&d0),mL=((g_f16_mal_b>>29u)&1u)^(((g_f16_mal_x>>29u)&1u)&d1);
u32 cR=((g_f16_cer_b>>29u)&1u)^(((g_f16_cer_e>>29u)&1u)&d2),cL=((g_f16_cel_b>>29u)&1u)^(((g_f16_cel_e>>29u)&1u)&d3);
u32 rh=((g_f16_rhs16>>29u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_29(u32 st,u32 cw){return bool_f13_step_29(st,(cw>>29u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_30(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>30u)&1u)^b0,x1=((g_f16_ca2>>30u)&1u)^b1,x2=((g_f16_ce1>>30u)&1u)^b2,x3=((g_f16_ce2>>30u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>30u)&1u)^(((g_f16_mar_x>>30u)&1u)&d0),mL=((g_f16_mal_b>>30u)&1u)^(((g_f16_mal_x>>30u)&1u)&d1);
u32 cR=((g_f16_cer_b>>30u)&1u)^(((g_f16_cer_e>>30u)&1u)&d2),cL=((g_f16_cel_b>>30u)&1u)^(((g_f16_cel_e>>30u)&1u)&d3);
u32 rh=((g_f16_rhs16>>30u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_30(u32 st,u32 cw){return bool_f13_step_30(st,(cw>>30u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_31(u32 st,u32 u){
u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;
u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f16_ca1>>31u)&1u)^b0,x1=((g_f16_ca2>>31u)&1u)^b1,x2=((g_f16_ce1>>31u)&1u)^b2,x3=((g_f16_ce2>>31u)&1u)^b3;
u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;
u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);
u32 mR=((g_f16_mar_b>>31u)&1u)^(((g_f16_mar_x>>31u)&1u)&d0),mL=((g_f16_mal_b>>31u)&1u)^(((g_f16_mal_x>>31u)&1u)&d1);
u32 cR=((g_f16_cer_b>>31u)&1u)^(((g_f16_cer_e>>31u)&1u)&d2),cL=((g_f16_cel_b>>31u)&1u)^(((g_f16_cel_e>>31u)&1u)&d3);
u32 rh=((g_f16_rhs16>>31u)&1u)^1u,nmL=mL^1u,ncR=cR^1u;
u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);
u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;
u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);
u32 nc0=s2_^c1,u2=s2_&c1;
u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);
return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_31(u32 st,u32 cw){return bool_f13_step_31(st,(cw>>31u)&1u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;
u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);
u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;
u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;
u32 p_odd32=p_odd|(p_odd<<16u),t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);
u32 is_O=O_lanes&p_odd32,act=(E_lanes&~p_odd32)|is_O;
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
ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,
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
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;
u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);
u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;
u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;
u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);
u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);
u32 m00=((~t2)&(~t1))&0xFFFFu,m01=((~t2)&t1)&0xFFFFu;
u32 m10=(t2&(~t1))&0xFFFFu,m11=(t2&t1)&0xFFFFu;
u32 c0=((~p_odd)&0xFFFFu)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));
u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);
u32 c2=((~p_odd)&0xFFFFu)&mid;
u32 c1=p_odd&mid;
u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));
return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);
u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;
u32 br_m=br?0xFFFFu:0u;
u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u;
u32 A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));
u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u;
u32 B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));
u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u;
u32 C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u;
u32 D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;
st.cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)
|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);
st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;
st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;
st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;
st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;
st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;
st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;
st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;
st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;
st.cur=1ULL<<32u;
return st;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for(u32 b=0u;b<32u;b++)st=bw_step1_free_u32(st);
return(st.cur!=0ULL)?1u:0u;
}
ALWAYS_INLINE u32 bool_b6_inc(u32 x){
u32 x0=x&1u,x1=(x>>1u)&1u,x2=(x>>2u)&1u,x3=(x>>3u)&1u,x4=(x>>4u)&1u,x5=(x>>5u)&1u;
u32 b0=x0^1u,c=x0,b1=x1^c;c&=x1;u32 b2=x2^c;c&=x2;u32 b3=x3^c;c&=x3;u32 b4=x4^c;c&=x4;
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|((x5^c)<<5u);}
ALWAYS_INLINE u32 bool_b6_dec(u32 x){
u32 x0=x&1u,x1=(x>>1u)&1u,x2=(x>>2u)&1u,x3=(x>>3u)&1u,x4=(x>>4u)&1u,x5=(x>>5u)&1u;
u32 b0=x0^1u,br=b0,b1=x1^br;br&=(x1^1u);u32 b2=x2^br;br&=(x2^1u);u32 b3=x3^br;br&=(x3^1u);u32 b4=x4^br;br&=(x4^1u);
return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|((x5^br)<<5u);}
ALWAYS_INLINE u32 bool_b6_eq32(u32 x){return((x>>5u)&1u)&((((x>>4u)|(x>>3u)|(x>>2u)|(x>>1u)|x)&1u)^1u);}
ALWAYS_INLINE u32 bool_b6_eq31(u32 x){return(((x>>5u)&1u)^1u)&((x>>4u)&1u)&((x>>3u)&1u)&((x>>2u)&1u)&((x>>1u)&1u)&(x&1u);}
ALWAYS_INLINE u32 bool_b6_le32(u32 x){return(((x>>5u)&1u)^1u)|((((x>>4u)|(x>>3u)|(x>>2u)|(x>>1u)|x)&1u)^1u);}
ALWAYS_INLINE u32 bool_b6_lt32(u32 x){return((x>>5u)&1u)^1u;}
ALWAYS_INLINE u32 bool_b1_fa2(u32 a,u32 b,u32 c){u32 x=a^b;return(x^c)|(((a&b)|(c&x))<<1u);}
ALWAYS_INLINE u32 bool_b4_add1(u32 s,u32 t){
u32 s0=s&1u,s1=(s>>1u)&1u,s2=(s>>2u)&1u,s3=(s>>3u)&1u;
u32 b0=s0^t,c=s0&t,b1=s1^c;c&=s1;u32 b2=s2^c;c&=s2;
return b0|(b1<<1u)|(b2<<2u)|((s3^c)<<3u);}
ALWAYS_INLINE u32 bool_b4_sub1(u32 s,u32 t){
u32 s0=s&1u,s1=(s>>1u)&1u,s2=(s>>2u)&1u,s3=(s>>3u)&1u;
u32 b0=s0^t,br=(s0^1u)&t,b1=s1^br;br&=(s1^1u);u32 b2=s2^br;br&=(s2^1u);
return b0|(b1<<1u)|(b2<<2u)|((s3^br)<<3u);}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;
u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;
u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;
u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;
u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;
u64 cur=1ULL<<32u,ext_reach_32=0ULL,ext_valid_32=0ULL;
g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;
u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);
u32 br_m=br_?0xFFFFu:0u;
u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));
u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;
u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));
u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;
u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;
cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);
if(b==31u)ext_reach_32=cur;else g_ext_reach[b+1u].v=cur;
if(!cur)return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);
a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);
e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);
e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);
ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);
ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);
}
u64 vnext=ext_reach_32;
ext_valid_32=vnext;u32 vp00=0u,vp01=0u,vp02=0u,vp03=0u,vp04=0u,vp05=0u,vp06=0u,vp07=0u,vp08=0u,vp09=0u,vp10=0u,vp11=0u,vp12=0u,vp13=0u,vp14=0u,vp15=0u,vp16=0u,vp17=0u,vp18=0u,vp19=0u,vp20=0u,vp21=0u,vp22=0u,vp23=0u,vp24=0u,vp25=0u,vp26=0u,vp27=0u,vp28=0u,vp29=0u,vp30=0u,vp31=0u,vp32=0u,vp33=0u,vp34=0u,vp35=0u,vp36=0u,vp37=0u,vp38=0u,vp39=0u,vp40=0u,vp41=0u,vp42=0u,vp43=0u,vp44=0u,vp45=0u,vp46=0u,vp47=0u,vp48=0u,vp49=0u,vp50=0u,vp51=0u,vp52=0u,vp53=0u,vp54=0u,vp55=0u,vp56=0u,vp57=0u,vp58=0u,vp59=0u,vp60=0u,vp61=0u,vp62=0u,vp63=0u;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;
a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);
a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);
e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);
e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);
ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);
ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;
u32 br_m=br_?0xFFFFu:0u;
u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));
u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;
u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));
u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;
u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;
u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;
u64 rev=bw_lsb_rev_step_u32(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u32(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);
vnext=g_ext_reach[b].v&rev;
vp00=(vp00<<1u)|(u32)((vnext>>0u)&1ULL);vp01=(vp01<<1u)|(u32)((vnext>>1u)&1ULL);vp02=(vp02<<1u)|(u32)((vnext>>2u)&1ULL);vp03=(vp03<<1u)|(u32)((vnext>>3u)&1ULL);vp04=(vp04<<1u)|(u32)((vnext>>4u)&1ULL);vp05=(vp05<<1u)|(u32)((vnext>>5u)&1ULL);vp06=(vp06<<1u)|(u32)((vnext>>6u)&1ULL);vp07=(vp07<<1u)|(u32)((vnext>>7u)&1ULL);vp08=(vp08<<1u)|(u32)((vnext>>8u)&1ULL);vp09=(vp09<<1u)|(u32)((vnext>>9u)&1ULL);vp10=(vp10<<1u)|(u32)((vnext>>10u)&1ULL);vp11=(vp11<<1u)|(u32)((vnext>>11u)&1ULL);vp12=(vp12<<1u)|(u32)((vnext>>12u)&1ULL);vp13=(vp13<<1u)|(u32)((vnext>>13u)&1ULL);vp14=(vp14<<1u)|(u32)((vnext>>14u)&1ULL);vp15=(vp15<<1u)|(u32)((vnext>>15u)&1ULL);vp16=(vp16<<1u)|(u32)((vnext>>16u)&1ULL);vp17=(vp17<<1u)|(u32)((vnext>>17u)&1ULL);vp18=(vp18<<1u)|(u32)((vnext>>18u)&1ULL);vp19=(vp19<<1u)|(u32)((vnext>>19u)&1ULL);vp20=(vp20<<1u)|(u32)((vnext>>20u)&1ULL);vp21=(vp21<<1u)|(u32)((vnext>>21u)&1ULL);vp22=(vp22<<1u)|(u32)((vnext>>22u)&1ULL);vp23=(vp23<<1u)|(u32)((vnext>>23u)&1ULL);vp24=(vp24<<1u)|(u32)((vnext>>24u)&1ULL);vp25=(vp25<<1u)|(u32)((vnext>>25u)&1ULL);vp26=(vp26<<1u)|(u32)((vnext>>26u)&1ULL);vp27=(vp27<<1u)|(u32)((vnext>>27u)&1ULL);vp28=(vp28<<1u)|(u32)((vnext>>28u)&1ULL);vp29=(vp29<<1u)|(u32)((vnext>>29u)&1ULL);vp30=(vp30<<1u)|(u32)((vnext>>30u)&1ULL);vp31=(vp31<<1u)|(u32)((vnext>>31u)&1ULL);vp32=(vp32<<1u)|(u32)((vnext>>32u)&1ULL);vp33=(vp33<<1u)|(u32)((vnext>>33u)&1ULL);vp34=(vp34<<1u)|(u32)((vnext>>34u)&1ULL);vp35=(vp35<<1u)|(u32)((vnext>>35u)&1ULL);vp36=(vp36<<1u)|(u32)((vnext>>36u)&1ULL);vp37=(vp37<<1u)|(u32)((vnext>>37u)&1ULL);vp38=(vp38<<1u)|(u32)((vnext>>38u)&1ULL);vp39=(vp39<<1u)|(u32)((vnext>>39u)&1ULL);vp40=(vp40<<1u)|(u32)((vnext>>40u)&1ULL);vp41=(vp41<<1u)|(u32)((vnext>>41u)&1ULL);vp42=(vp42<<1u)|(u32)((vnext>>42u)&1ULL);vp43=(vp43<<1u)|(u32)((vnext>>43u)&1ULL);vp44=(vp44<<1u)|(u32)((vnext>>44u)&1ULL);vp45=(vp45<<1u)|(u32)((vnext>>45u)&1ULL);vp46=(vp46<<1u)|(u32)((vnext>>46u)&1ULL);vp47=(vp47<<1u)|(u32)((vnext>>47u)&1ULL);vp48=(vp48<<1u)|(u32)((vnext>>48u)&1ULL);vp49=(vp49<<1u)|(u32)((vnext>>49u)&1ULL);vp50=(vp50<<1u)|(u32)((vnext>>50u)&1ULL);vp51=(vp51<<1u)|(u32)((vnext>>51u)&1ULL);vp52=(vp52<<1u)|(u32)((vnext>>52u)&1ULL);vp53=(vp53<<1u)|(u32)((vnext>>53u)&1ULL);vp54=(vp54<<1u)|(u32)((vnext>>54u)&1ULL);vp55=(vp55<<1u)|(u32)((vnext>>55u)&1ULL);vp56=(vp56<<1u)|(u32)((vnext>>56u)&1ULL);vp57=(vp57<<1u)|(u32)((vnext>>57u)&1ULL);vp58=(vp58<<1u)|(u32)((vnext>>58u)&1ULL);vp59=(vp59<<1u)|(u32)((vnext>>59u)&1ULL);vp60=(vp60<<1u)|(u32)((vnext>>60u)&1ULL);vp61=(vp61<<1u)|(u32)((vnext>>61u)&1ULL);vp62=(vp62<<1u)|(u32)((vnext>>62u)&1ULL);vp63=(vp63<<1u)|(u32)((vnext>>63u)&1ULL);
}
if((vnext&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;
u32 su_u0=0u,su_u1=0u,su_s0=0u,su_s1=1u,su_s2=0u,su_s3=0u,su_s4=0u,su_s5=0u;
for(u32 iter=0u;iter<max_iters&&bool_b6_le32(sp);iter++){
if(bool_b6_eq32(sp)){
if(vis>=d_max){high_deg=1u;break;}
vis++;
u32 w=0u-acc;
u32 ok=0u;
if(fmode==15u){
ok=(((ds0_add(w,R44_DW15)+R44_DW14)&P1_FIBER_MASK)==0u)?1u:0u;
}else if(fmode==14u){
ok=(((ds0_add(w,R44_DW14)+g_p1_dw13-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if(ok&&cnt<out_cap)out_w[cnt++].v=w;
sp=bool_b6_dec(sp);acc<<=1u;
a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);
a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);
e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);
e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);
ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);
ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);
continue;
}
u32 u0=bit0_u32(su_u0);
u32 u1=bit0_u32(su_u1);
if(u1){
sp=bool_b6_dec(sp);
if(bool_b6_lt32(sp)){su_u0>>=1u;su_u1>>=1u;su_s0>>=1u;su_s1>>=1u;su_s2>>=1u;su_s3>>=1u;su_s4>>=1u;su_s5>>=1u;vp00=rl32_1(vp00);vp01=rl32_1(vp01);vp02=rl32_1(vp02);vp03=rl32_1(vp03);vp04=rl32_1(vp04);vp05=rl32_1(vp05);vp06=rl32_1(vp06);vp07=rl32_1(vp07);vp08=rl32_1(vp08);vp09=rl32_1(vp09);vp10=rl32_1(vp10);vp11=rl32_1(vp11);vp12=rl32_1(vp12);vp13=rl32_1(vp13);vp14=rl32_1(vp14);vp15=rl32_1(vp15);vp16=rl32_1(vp16);vp17=rl32_1(vp17);vp18=rl32_1(vp18);vp19=rl32_1(vp19);vp20=rl32_1(vp20);vp21=rl32_1(vp21);vp22=rl32_1(vp22);vp23=rl32_1(vp23);vp24=rl32_1(vp24);vp25=rl32_1(vp25);vp26=rl32_1(vp26);vp27=rl32_1(vp27);vp28=rl32_1(vp28);vp29=rl32_1(vp29);vp30=rl32_1(vp30);vp31=rl32_1(vp31);vp32=rl32_1(vp32);vp33=rl32_1(vp33);vp34=rl32_1(vp34);vp35=rl32_1(vp35);vp36=rl32_1(vp36);vp37=rl32_1(vp37);vp38=rl32_1(vp38);vp39=rl32_1(vp39);vp40=rl32_1(vp40);vp41=rl32_1(vp41);vp42=rl32_1(vp42);vp43=rl32_1(vp43);vp44=rl32_1(vp44);vp45=rl32_1(vp45);vp46=rl32_1(vp46);vp47=rl32_1(vp47);vp48=rl32_1(vp48);vp49=rl32_1(vp49);vp50=rl32_1(vp50);vp51=rl32_1(vp51);vp52=rl32_1(vp52);vp53=rl32_1(vp53);vp54=rl32_1(vp54);vp55=rl32_1(vp55);vp56=rl32_1(vp56);vp57=rl32_1(vp57);vp58=rl32_1(vp58);vp59=rl32_1(vp59);vp60=rl32_1(vp60);vp61=rl32_1(vp61);vp62=rl32_1(vp62);vp63=rl32_1(vp63);
acc<<=1u;
a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);
a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);
e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);
e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);
ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);
ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);
}
continue;
}
u32 _sb0=bit0_u32(su_s0),_sb1=bit0_u32(su_s1);
su_u1^=(u32)(_Bool)u0;su_u0^=(u32)(_Bool)1u;
u32 c_a1=bit0_u32(su_s5),c_a2=bit0_u32(su_s4),c_e1=bit0_u32(su_s3),c_e2=bit0_u32(su_s2);
u32 sa1=bool_b1_fa2(bit0_u32(ca1_w),u0,c_a1),sa2=bool_b1_fa2(bit0_u32(ca2_w),u0,c_a2);
u32 se1=bool_b1_fa2(bit0_u32(ce1_w),u0,c_e1),se2=bool_b1_fa2(bit0_u32(ce2_w),u0,c_e2);
u32 sum_u=_sb0|((_sb1^1u)<<1u)|((_sb1^1u)<<2u)|(_sb1<<3u);
sum_u=bool_b4_add1(sum_u,bit0_u32(a1_mb_w)^(bit0_u32(a1_mx_w)&bit0_u32(sa1)));
sum_u=bool_b4_add1(sum_u,bit0_u32(e2_cb_w)^(bit0_u32(e2_ce_w)&bit0_u32(se2)));
sum_u=bool_b4_sub1(sum_u,bit0_u32(a2_mb_w)^(bit0_u32(a2_mx_w)&bit0_u32(sa2)));
sum_u=bool_b4_sub1(sum_u,bit0_u32(e1_cb_w)^(bit0_u32(e1_ce_w)&bit0_u32(se1)));
sum_u=bool_b4_sub1(sum_u,bit0_u32(rhs_w));
if(((sum_u&1u)^1u)){
u32 nceq=((sum_u>>1u)^2u)&3u;
u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);
u32 sw=(nceq<<4u)|lane;
_Bool _s0=(_Bool)(sw&1u),_s1=(_Bool)((sw>>1u)&1u),_s2=(_Bool)((sw>>2u)&1u),_s3=(_Bool)((sw>>3u)&1u),_s4=(_Bool)((sw>>4u)&1u),_s5=(_Bool)((sw>>5u)&1u); _Bool _l0_0=_s0?(_Bool)((vp01>>1u)&1u):(_Bool)((vp00>>1u)&1u);_Bool _l0_1=_s0?(_Bool)((vp03>>1u)&1u):(_Bool)((vp02>>1u)&1u);_Bool _l0_2=_s0?(_Bool)((vp05>>1u)&1u):(_Bool)((vp04>>1u)&1u);_Bool _l0_3=_s0?(_Bool)((vp07>>1u)&1u):(_Bool)((vp06>>1u)&1u);_Bool _l0_4=_s0?(_Bool)((vp09>>1u)&1u):(_Bool)((vp08>>1u)&1u);_Bool _l0_5=_s0?(_Bool)((vp11>>1u)&1u):(_Bool)((vp10>>1u)&1u);_Bool _l0_6=_s0?(_Bool)((vp13>>1u)&1u):(_Bool)((vp12>>1u)&1u);_Bool _l0_7=_s0?(_Bool)((vp15>>1u)&1u):(_Bool)((vp14>>1u)&1u);_Bool _l0_8=_s0?(_Bool)((vp17>>1u)&1u):(_Bool)((vp16>>1u)&1u);_Bool _l0_9=_s0?(_Bool)((vp19>>1u)&1u):(_Bool)((vp18>>1u)&1u);_Bool _l0_10=_s0?(_Bool)((vp21>>1u)&1u):(_Bool)((vp20>>1u)&1u);_Bool _l0_11=_s0?(_Bool)((vp23>>1u)&1u):(_Bool)((vp22>>1u)&1u);_Bool _l0_12=_s0?(_Bool)((vp25>>1u)&1u):(_Bool)((vp24>>1u)&1u);_Bool _l0_13=_s0?(_Bool)((vp27>>1u)&1u):(_Bool)((vp26>>1u)&1u);_Bool _l0_14=_s0?(_Bool)((vp29>>1u)&1u):(_Bool)((vp28>>1u)&1u);_Bool _l0_15=_s0?(_Bool)((vp31>>1u)&1u):(_Bool)((vp30>>1u)&1u);_Bool _l0_16=_s0?(_Bool)((vp33>>1u)&1u):(_Bool)((vp32>>1u)&1u);_Bool _l0_17=_s0?(_Bool)((vp35>>1u)&1u):(_Bool)((vp34>>1u)&1u);_Bool _l0_18=_s0?(_Bool)((vp37>>1u)&1u):(_Bool)((vp36>>1u)&1u);_Bool _l0_19=_s0?(_Bool)((vp39>>1u)&1u):(_Bool)((vp38>>1u)&1u);_Bool _l0_20=_s0?(_Bool)((vp41>>1u)&1u):(_Bool)((vp40>>1u)&1u);_Bool _l0_21=_s0?(_Bool)((vp43>>1u)&1u):(_Bool)((vp42>>1u)&1u);_Bool _l0_22=_s0?(_Bool)((vp45>>1u)&1u):(_Bool)((vp44>>1u)&1u);_Bool _l0_23=_s0?(_Bool)((vp47>>1u)&1u):(_Bool)((vp46>>1u)&1u);_Bool _l0_24=_s0?(_Bool)((vp49>>1u)&1u):(_Bool)((vp48>>1u)&1u);_Bool _l0_25=_s0?(_Bool)((vp51>>1u)&1u):(_Bool)((vp50>>1u)&1u);_Bool _l0_26=_s0?(_Bool)((vp53>>1u)&1u):(_Bool)((vp52>>1u)&1u);_Bool _l0_27=_s0?(_Bool)((vp55>>1u)&1u):(_Bool)((vp54>>1u)&1u);_Bool _l0_28=_s0?(_Bool)((vp57>>1u)&1u):(_Bool)((vp56>>1u)&1u);_Bool _l0_29=_s0?(_Bool)((vp59>>1u)&1u):(_Bool)((vp58>>1u)&1u);_Bool _l0_30=_s0?(_Bool)((vp61>>1u)&1u):(_Bool)((vp60>>1u)&1u);_Bool _l0_31=_s0?(_Bool)((vp63>>1u)&1u):(_Bool)((vp62>>1u)&1u); _Bool _l1_0=_s1?_l0_1:_l0_0;_Bool _l1_1=_s1?_l0_3:_l0_2;_Bool _l1_2=_s1?_l0_5:_l0_4;_Bool _l1_3=_s1?_l0_7:_l0_6;_Bool _l1_4=_s1?_l0_9:_l0_8;_Bool _l1_5=_s1?_l0_11:_l0_10;_Bool _l1_6=_s1?_l0_13:_l0_12;_Bool _l1_7=_s1?_l0_15:_l0_14;_Bool _l1_8=_s1?_l0_17:_l0_16;_Bool _l1_9=_s1?_l0_19:_l0_18;_Bool _l1_10=_s1?_l0_21:_l0_20;_Bool _l1_11=_s1?_l0_23:_l0_22;_Bool _l1_12=_s1?_l0_25:_l0_24;_Bool _l1_13=_s1?_l0_27:_l0_26;_Bool _l1_14=_s1?_l0_29:_l0_28;_Bool _l1_15=_s1?_l0_31:_l0_30; _Bool _l2_0=_s2?_l1_1:_l1_0;_Bool _l2_1=_s2?_l1_3:_l1_2;_Bool _l2_2=_s2?_l1_5:_l1_4;_Bool _l2_3=_s2?_l1_7:_l1_6;_Bool _l2_4=_s2?_l1_9:_l1_8;_Bool _l2_5=_s2?_l1_11:_l1_10;_Bool _l2_6=_s2?_l1_13:_l1_12;_Bool _l2_7=_s2?_l1_15:_l1_14; _Bool _l3_0=_s3?_l2_1:_l2_0;_Bool _l3_1=_s3?_l2_3:_l2_2;_Bool _l3_2=_s3?_l2_5:_l2_4;_Bool _l3_3=_s3?_l2_7:_l2_6; _Bool _l4_0=_s4?_l3_1:_l3_0;_Bool _l4_1=_s4?_l3_3:_l3_2; _Bool _e0_0=_s0?(_Bool)((ext_valid_32>>1u)&1ULL):(_Bool)((ext_valid_32>>0u)&1ULL);_Bool _e0_1=_s0?(_Bool)((ext_valid_32>>3u)&1ULL):(_Bool)((ext_valid_32>>2u)&1ULL);_Bool _e0_2=_s0?(_Bool)((ext_valid_32>>5u)&1ULL):(_Bool)((ext_valid_32>>4u)&1ULL);_Bool _e0_3=_s0?(_Bool)((ext_valid_32>>7u)&1ULL):(_Bool)((ext_valid_32>>6u)&1ULL);_Bool _e0_4=_s0?(_Bool)((ext_valid_32>>9u)&1ULL):(_Bool)((ext_valid_32>>8u)&1ULL);_Bool _e0_5=_s0?(_Bool)((ext_valid_32>>11u)&1ULL):(_Bool)((ext_valid_32>>10u)&1ULL);_Bool _e0_6=_s0?(_Bool)((ext_valid_32>>13u)&1ULL):(_Bool)((ext_valid_32>>12u)&1ULL);_Bool _e0_7=_s0?(_Bool)((ext_valid_32>>15u)&1ULL):(_Bool)((ext_valid_32>>14u)&1ULL);_Bool _e0_8=_s0?(_Bool)((ext_valid_32>>17u)&1ULL):(_Bool)((ext_valid_32>>16u)&1ULL);_Bool _e0_9=_s0?(_Bool)((ext_valid_32>>19u)&1ULL):(_Bool)((ext_valid_32>>18u)&1ULL);_Bool _e0_10=_s0?(_Bool)((ext_valid_32>>21u)&1ULL):(_Bool)((ext_valid_32>>20u)&1ULL);_Bool _e0_11=_s0?(_Bool)((ext_valid_32>>23u)&1ULL):(_Bool)((ext_valid_32>>22u)&1ULL);_Bool _e0_12=_s0?(_Bool)((ext_valid_32>>25u)&1ULL):(_Bool)((ext_valid_32>>24u)&1ULL);_Bool _e0_13=_s0?(_Bool)((ext_valid_32>>27u)&1ULL):(_Bool)((ext_valid_32>>26u)&1ULL);_Bool _e0_14=_s0?(_Bool)((ext_valid_32>>29u)&1ULL):(_Bool)((ext_valid_32>>28u)&1ULL);_Bool _e0_15=_s0?(_Bool)((ext_valid_32>>31u)&1ULL):(_Bool)((ext_valid_32>>30u)&1ULL);_Bool _e0_16=_s0?(_Bool)((ext_valid_32>>33u)&1ULL):(_Bool)((ext_valid_32>>32u)&1ULL);_Bool _e0_17=_s0?(_Bool)((ext_valid_32>>35u)&1ULL):(_Bool)((ext_valid_32>>34u)&1ULL);_Bool _e0_18=_s0?(_Bool)((ext_valid_32>>37u)&1ULL):(_Bool)((ext_valid_32>>36u)&1ULL);_Bool _e0_19=_s0?(_Bool)((ext_valid_32>>39u)&1ULL):(_Bool)((ext_valid_32>>38u)&1ULL);_Bool _e0_20=_s0?(_Bool)((ext_valid_32>>41u)&1ULL):(_Bool)((ext_valid_32>>40u)&1ULL);_Bool _e0_21=_s0?(_Bool)((ext_valid_32>>43u)&1ULL):(_Bool)((ext_valid_32>>42u)&1ULL);_Bool _e0_22=_s0?(_Bool)((ext_valid_32>>45u)&1ULL):(_Bool)((ext_valid_32>>44u)&1ULL);_Bool _e0_23=_s0?(_Bool)((ext_valid_32>>47u)&1ULL):(_Bool)((ext_valid_32>>46u)&1ULL);_Bool _e0_24=_s0?(_Bool)((ext_valid_32>>49u)&1ULL):(_Bool)((ext_valid_32>>48u)&1ULL);_Bool _e0_25=_s0?(_Bool)((ext_valid_32>>51u)&1ULL):(_Bool)((ext_valid_32>>50u)&1ULL);_Bool _e0_26=_s0?(_Bool)((ext_valid_32>>53u)&1ULL):(_Bool)((ext_valid_32>>52u)&1ULL);_Bool _e0_27=_s0?(_Bool)((ext_valid_32>>55u)&1ULL):(_Bool)((ext_valid_32>>54u)&1ULL);_Bool _e0_28=_s0?(_Bool)((ext_valid_32>>57u)&1ULL):(_Bool)((ext_valid_32>>56u)&1ULL);_Bool _e0_29=_s0?(_Bool)((ext_valid_32>>59u)&1ULL):(_Bool)((ext_valid_32>>58u)&1ULL);_Bool _e0_30=_s0?(_Bool)((ext_valid_32>>61u)&1ULL):(_Bool)((ext_valid_32>>60u)&1ULL);_Bool _e0_31=_s0?(_Bool)((ext_valid_32>>63u)&1ULL):(_Bool)((ext_valid_32>>62u)&1ULL);_Bool _e1_0=_s1?_e0_1:_e0_0;_Bool _e1_1=_s1?_e0_3:_e0_2;_Bool _e1_2=_s1?_e0_5:_e0_4;_Bool _e1_3=_s1?_e0_7:_e0_6;_Bool _e1_4=_s1?_e0_9:_e0_8;_Bool _e1_5=_s1?_e0_11:_e0_10;_Bool _e1_6=_s1?_e0_13:_e0_12;_Bool _e1_7=_s1?_e0_15:_e0_14;_Bool _e1_8=_s1?_e0_17:_e0_16;_Bool _e1_9=_s1?_e0_19:_e0_18;_Bool _e1_10=_s1?_e0_21:_e0_20;_Bool _e1_11=_s1?_e0_23:_e0_22;_Bool _e1_12=_s1?_e0_25:_e0_24;_Bool _e1_13=_s1?_e0_27:_e0_26;_Bool _e1_14=_s1?_e0_29:_e0_28;_Bool _e1_15=_s1?_e0_31:_e0_30;_Bool _e2_0=_s2?_e1_1:_e1_0;_Bool _e2_1=_s2?_e1_3:_e1_2;_Bool _e2_2=_s2?_e1_5:_e1_4;_Bool _e2_3=_s2?_e1_7:_e1_6;_Bool _e2_4=_s2?_e1_9:_e1_8;_Bool _e2_5=_s2?_e1_11:_e1_10;_Bool _e2_6=_s2?_e1_13:_e1_12;_Bool _e2_7=_s2?_e1_15:_e1_14;_Bool _e3_0=_s3?_e2_1:_e2_0;_Bool _e3_1=_s3?_e2_3:_e2_2;_Bool _e3_2=_s3?_e2_5:_e2_4;_Bool _e3_3=_s3?_e2_7:_e2_6;_Bool _e4_0=_s4?_e3_1:_e3_0;_Bool _e4_1=_s4?_e3_3:_e3_2;_Bool _evok=_s5?_e4_1:_e4_0; _Bool _vok=(bool_b6_eq31(sp))?_evok:(_s5?_l4_1:_l4_0); if(_vok){
sp=bool_b6_inc(sp);
if(bool_b6_lt32(sp)){su_u0<<=1u;su_u1<<=1u;su_s0=(su_s0<<1u)|(u32)(_Bool)(nceq&1u);su_s1=(su_s1<<1u)|(u32)(_Bool)((nceq>>1u)&1u);su_s2=(su_s2<<1u)|(u32)(_Bool)(se2>>1u);su_s3=(su_s3<<1u)|(u32)(_Bool)(se1>>1u);su_s4=(su_s4<<1u)|(u32)(_Bool)(sa2>>1u);su_s5=(su_s5<<1u)|(u32)(_Bool)(sa1>>1u);vp00=rr32_1(vp00);vp01=rr32_1(vp01);vp02=rr32_1(vp02);vp03=rr32_1(vp03);vp04=rr32_1(vp04);vp05=rr32_1(vp05);vp06=rr32_1(vp06);vp07=rr32_1(vp07);vp08=rr32_1(vp08);vp09=rr32_1(vp09);vp10=rr32_1(vp10);vp11=rr32_1(vp11);vp12=rr32_1(vp12);vp13=rr32_1(vp13);vp14=rr32_1(vp14);vp15=rr32_1(vp15);vp16=rr32_1(vp16);vp17=rr32_1(vp17);vp18=rr32_1(vp18);vp19=rr32_1(vp19);vp20=rr32_1(vp20);vp21=rr32_1(vp21);vp22=rr32_1(vp22);vp23=rr32_1(vp23);vp24=rr32_1(vp24);vp25=rr32_1(vp25);vp26=rr32_1(vp26);vp27=rr32_1(vp27);vp28=rr32_1(vp28);vp29=rr32_1(vp29);vp30=rr32_1(vp30);vp31=rr32_1(vp31);vp32=rr32_1(vp32);vp33=rr32_1(vp33);vp34=rr32_1(vp34);vp35=rr32_1(vp35);vp36=rr32_1(vp36);vp37=rr32_1(vp37);vp38=rr32_1(vp38);vp39=rr32_1(vp39);vp40=rr32_1(vp40);vp41=rr32_1(vp41);vp42=rr32_1(vp42);vp43=rr32_1(vp43);vp44=rr32_1(vp44);vp45=rr32_1(vp45);vp46=rr32_1(vp46);vp47=rr32_1(vp47);vp48=rr32_1(vp48);vp49=rr32_1(vp49);vp50=rr32_1(vp50);vp51=rr32_1(vp51);vp52=rr32_1(vp52);vp53=rr32_1(vp53);vp54=rr32_1(vp54);vp55=rr32_1(vp55);vp56=rr32_1(vp56);vp57=rr32_1(vp57);vp58=rr32_1(vp58);vp59=rr32_1(vp59);vp60=rr32_1(vp60);vp61=rr32_1(vp61);vp62=rr32_1(vp62);vp63=rr32_1(vp63);}
acc=(acc>>1u)|((u32)u0<<31u);
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);
a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);
e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);
e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);
ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);
ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);
}
}
}
if(high_deg||bool_b6_le32(sp))return 0u;
return cnt;
}
#ifndef P1_RCH_STEPS_CAP
#define P1_RCH_STEPS_CAP 16777216u
#endif
ALWAYS_INLINE u32 rch_m32(u32 b){
u32 lo=(b<16u)?((b<8u)?((b<4u)?((b<2u)?(b?2u:1u):((b==2u)?4u:8u)):((b<6u)?((b==4u)?16u:32u):((b==6u)?64u:128u))):((b<12u)?((b<10u)?((b==8u)?256u:512u):((b==10u)?1024u:2048u)):((b<14u)?((b==12u)?4096u:8192u):((b==14u)?16384u:32768u)))):0u;
u32 hi=(b>=16u)?((b<24u)?((b<20u)?((b<18u)?((b==16u)?65536u:131072u):((b==18u)?262144u:524288u)):((b<22u)?((b==20u)?1048576u:2097152u):((b==22u)?4194304u:8388608u))):((b<28u)?((b<26u)?((b==24u)?16777216u:33554432u):((b==26u)?67108864u:134217728u)):((b<30u)?((b==28u)?268435456u:536870912u):((b==30u)?1073741824u:2147483648u)))):0u;
return lo|hi;}
LOCAL_NOINLINE u32 rch_s5(u32 is_w,u32 i,u32 v,u64*p){
u64 x=*p;
u32 r=(i==0u)?(u32)(x&31ULL):(i==1u)?(u32)((x>>5u)&31ULL):(i==2u)?(u32)((x>>10u)&31ULL):(i==3u)?(u32)((x>>15u)&31ULL):(i==4u)?(u32)((x>>20u)&31ULL):(i==5u)?(u32)((x>>25u)&31ULL):(i==6u)?(u32)((x>>30u)&31ULL):(i==7u)?(u32)((x>>35u)&31ULL):(i==8u)?(u32)((x>>40u)&31ULL):(i==9u)?(u32)((x>>45u)&31ULL):(i==10u)?(u32)((x>>50u)&31ULL):(u32)((x>>55u)&31ULL);
if(is_w){u64 vv=(u64)(v&31u);
x=(i==0u)?((x&~31ULL)|vv):(i==1u)?((x&~(31ULL<<5u))|(vv<<5u)):(i==2u)?((x&~(31ULL<<10u))|(vv<<10u)):(i==3u)?((x&~(31ULL<<15u))|(vv<<15u)):(i==4u)?((x&~(31ULL<<20u))|(vv<<20u)):(i==5u)?((x&~(31ULL<<25u))|(vv<<25u)):(i==6u)?((x&~(31ULL<<30u))|(vv<<30u)):(i==7u)?((x&~(31ULL<<35u))|(vv<<35u)):(i==8u)?((x&~(31ULL<<40u))|(vv<<40u)):(i==9u)?((x&~(31ULL<<45u))|(vv<<45u)):(i==10u)?((x&~(31ULL<<50u))|(vv<<50u)):((x&~(31ULL<<55u))|(vv<<55u));*p=x;}
return r;}
LOCAL_NOINLINE u32 rch_s2(u32 is_w,u32 i,u32 v,u32*p){
u32 x=*p;
u32 r=(i==0u)?(x&3u):(i==1u)?((x>>2u)&3u):(i==2u)?((x>>4u)&3u):(i==3u)?((x>>6u)&3u):(i==4u)?((x>>8u)&3u):(i==5u)?((x>>10u)&3u):(i==6u)?((x>>12u)&3u):(i==7u)?((x>>14u)&3u):(i==8u)?((x>>16u)&3u):(i==9u)?((x>>18u)&3u):(i==10u)?((x>>20u)&3u):((x>>22u)&3u);
if(is_w){u32 vv=v&3u;
x=(i==0u)?((x&~3u)|vv):(i==1u)?((x&~(3u<<2u))|(vv<<2u)):(i==2u)?((x&~(3u<<4u))|(vv<<4u)):(i==3u)?((x&~(3u<<6u))|(vv<<6u)):(i==4u)?((x&~(3u<<8u))|(vv<<8u)):(i==5u)?((x&~(3u<<10u))|(vv<<10u)):(i==6u)?((x&~(3u<<12u))|(vv<<12u)):(i==7u)?((x&~(3u<<14u))|(vv<<14u)):(i==8u)?((x&~(3u<<16u))|(vv<<16u)):(i==9u)?((x&~(3u<<18u))|(vv<<18u)):(i==10u)?((x&~(3u<<20u))|(vv<<20u)):((x&~(3u<<22u))|(vv<<22u));*p=x;}
return r;}
LOCAL_NOINLINE u32 rch_step(u32 dp,u32 rv,u32 cR,u32 cL,u32 rh,u32 ec2,u32 ee2,u32 ec1,u32 ee1,u32 dwh,u32 sl,u32 sr,u32 yb){
u32 om=0u,sb=1u;
for(u32 s=0u;s<32u;s++){u32 cur_sb=sb;sb<<=1u;if(!(dp&cur_sb))continue;
u32 bR=s&1u,bL=(s>>1u)&1u,bS=(s>>2u)&1u,cw=(s>>3u)&1u,bD=(s>>4u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sR=cR+(wb^1u)+(bR^1u),sL=cL+(wb^1u)+(bL^1u);
u32 sS=(ec2^(ee2&(sR&1u)))+((ec1^(ee1&(sL&1u)))^1u)+(bS^1u);
if((sS&1u)!=rh)continue;
u32 sm=wb+dwh+cw,sD=(sr^(sm&1u))+((sl^wb)^1u)+(bD^1u);
if((sD&1u)!=yb)continue;
u32 ns=((sR<2u)?1u:0u)|((sL<2u)?2u:0u)|((sS<2u)?4u:0u)|((sm>>1u)<<3u)|((sD<2u)?16u:0u);
u32 nb=rch_m32(ns);
if(!rv)om|=nb;else if(rv&nb){om|=cur_sb;break;}}}
return om;}
LOCAL_NOINLINE u32 rch_rw(u32 is_w,u32 idx,u32 val,u32*r0,u32*r1,u32*r2,u32*r3,u32*r4,u32*r5,u32*r6,u32*r7,u32*r8,u32*r9,u32*r10,u32*r11){
u32*p=(idx==0u)?r0:(idx==1u)?r1:(idx==2u)?r2:(idx==3u)?r3:(idx==4u)?r4:(idx==5u)?r5:(idx==6u)?r6:(idx==7u)?r7:(idx==8u)?r8:(idx==9u)?r9:(idx==10u)?r10:r11;
if(is_w){*p=val;}return*p;}
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt){
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a,rm=1u;
u32 qR=cer_md,qL=cel,qrh=rhs,qe2c=ec2,qe2e=ee2,qe1c=ec1,qe1e=ee1;
for(u32 i=0u;i<32u;i++){u32 nm=0u,sb=1u;
u32 cR=qR&1u,cL=qL&1u,rh=qrh&1u,e2c=qe2c&1u,e2e=qe2e&1u,e1c=qe1c&1u,e1e=qe1e&1u;
qR>>=1u;qL>>=1u;qrh>>=1u;qe2c>>=1u;qe2e>>=1u;qe1c>>=1u;qe1e>>=1u;
for(u32 s=0u;s<8u;s++){u32 cur_sb=sb;sb<<=1u;if(!(rm&cur_sb))continue;
u32 bR=s&1u,bL=(s>>1u)&1u,bS=(s>>2u)&1u;
for(u32 wi=0u;wi<2u;wi++){u32 sR=cR+(wi^1u)+(bR^1u),sL=cL+(wi^1u)+(bL^1u);
u32 sS=(e2c^(e2e&(sR&1u)))+((e1c^(e1e&(sL&1u)))^1u)+(bS^1u);
if((sS&1u)!=rh)continue;
nm|=rch_m32(((sR<2u)?1u:0u)|((sL<2u)?2u:0u)|((sS<2u)?4u:0u));}}
rm=nm;if(!rm)return res;}
u32 dW_lo=dW&0x3FFFFu,steps=0u;
for(u32 lo=0u;lo<262144u;lo++){
u32 chR=ec2^(ee2&(cer_md-lo)),chL=ec1^(ee1&(cel-lo));
if(((chR-chL)^rhs)&0x3FFFFu)continue;
u32 r_sum=lo+dW_lo,r_lo=r_sum&0x3FFFFu,cw18=r_sum>>18u;
u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo>>7u,wr3=r_lo>>3u;
u32 init_s=(((cer_md&0x3FFFFu)<lo)?1u:0u)|((((cel&0x3FFFFu)<lo)?1u:0u)<<1u)|((((chR&0x3FFFFu)<(chL&0x3FFFFu))?1u:0u)<<2u)|(cw18<<3u);
u32 d0=rch_m32(init_s),d1=0u,d2=0u,d3=0u,d4=0u,d5=0u,d6=0u,d7=0u,d8=0u,d9=0u,d10=0u,d11=0u;
u32 ok_d=1u,tR=cer_md>>18u,tL=cel>>18u,trh=rhs>>18u,te2c=ec2>>18u,te2e=ee2>>18u,te1c=ec1>>18u,te1e=ee1>>18u,tdw=dW>>18u;
u32 slx=wl7^wl3,srx=wr7^wr3,ty=ytgt;
for(u32 b=0u;b<11u;b++){u32 pv=rch_rw(0u,b,0u,&d0,&d1,&d2,&d3,&d4,&d5,&d6,&d7,&d8,&d9,&d10,&d11);
u32 nx=pv?rch_step(pv,0u,tR&1u,tL&1u,trh&1u,te2c&1u,te2e&1u,te1c&1u,te1e&1u,tdw&1u,slx&1u,srx&1u,ty&1u):0u;
tR>>=1u;tL>>=1u;trh>>=1u;te2c>>=1u;te2e>>=1u;te1c>>=1u;te1e>>=1u;tdw>>=1u;slx>>=1u;srx>>=1u;ty>>=1u;
rch_rw(1u,b+1u,nx,&d0,&d1,&d2,&d3,&d4,&d5,&d6,&d7,&d8,&d9,&d10,&d11);if(!nx){ok_d=0u;break;}}
if(!ok_d)continue;
u32 r0=0u,r1=0u,r2=0u,r3=0u,r4=0u,r5=0u,r6=0u,r7=0u,r8=0u,r9=0u,r10=0u,r11=d11;
for(u32 bb=0u;bb<11u;bb++){u32 b=10u-bb,im=rch_m32(18u+b),bm=rch_m32(b);
u32 pv=rch_rw(0u,b,0u,&d0,&d1,&d2,&d3,&d4,&d5,&d6,&d7,&d8,&d9,&d10,&d11);
u32 rn=rch_rw(0u,b+1u,0u,&r0,&r1,&r2,&r3,&r4,&r5,&r6,&r7,&r8,&r9,&r10,&r11);
u32 okm=rch_step(pv,rn,(cer_md&im)?1u:0u,(cel&im)?1u:0u,(rhs&im)?1u:0u,(ec2&im)?1u:0u,(ee2&im)?1u:0u,(ec1&im)?1u:0u,(ee1&im)?1u:0u,(dW&im)?1u:0u,(((wl7^wl3)&bm)?1u:0u),(((wr7^wr3)&bm)?1u:0u),(ytgt&bm)?1u:0u);
rch_rw(1u,b,okm,&r0,&r1,&r2,&r3,&r4,&r5,&r6,&r7,&r8,&r9,&r10,&r11);}
if(!r0)continue;
u64 stk_s=(u64)init_s;u32 stk_u=0u,w_acc=0u,sp=0u;
while(steps<P1_RCH_STEPS_CAP&&sp<=11u){steps++;
if(sp==11u){for(u32 top=0u;top<8u;top++){u32 w=lo|(w_acc<<18u)|(top<<29u);
if(((ec2^(ee2&(cer_md-w)))-(ec1^(ee1&(cel-w))))==rhs&&((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w;return res;}}
sp--;w_acc&=(rch_m32(sp)-1u);continue;}
u32 wb=rch_s2(0u,sp,0u,&stk_u);
if(wb>=2u){if(!sp)break;sp--;w_acc&=(rch_m32(sp)-1u);continue;}
rch_s2(1u,sp,wb+1u,&stk_u);
u32 s=rch_s5(0u,sp,0u,&stk_s),im=rch_m32(18u+sp),bm=rch_m32(sp);
u32 bR=s&1u,bL=(s>>1u)&1u,bS=(s>>2u)&1u,cw=(s>>3u)&1u,bD=(s>>4u)&1u;
u32 sR=((cer_md&im)?1u:0u)+(wb^1u)+(bR^1u),sL=((cel&im)?1u:0u)+(wb^1u)+(bL^1u);
u32 sS=(((ec2&im)?1u:0u)^(((ee2&im)?1u:0u)&(sR&1u)))+((((ec1&im)?1u:0u)^(((ee1&im)?1u:0u)&(sL&1u)))^1u)+(bS^1u);
if((sS&1u)!=((rhs&im)?1u:0u))continue;
u32 sm=wb+((dW&im)?1u:0u)+cw,sD=((((wr7^wr3)&bm)?1u:0u)^(sm&1u))+(((((wl7^wl3)&bm)?1u:0u)^wb)^1u)+(bD^1u);
if((sD&1u)!=((ytgt&bm)?1u:0u))continue;
u32 ns=((sR<2u)?1u:0u)|((sL<2u)?2u:0u)|((sS<2u)?4u:0u)|((sm>>1u)<<3u)|((sD<2u)?16u:0u);
if(rch_rw(0u,sp+1u,0u,&r0,&r1,&r2,&r3,&r4,&r5,&r6,&r7,&r8,&r9,&r10,&r11)&rch_m32(ns)){
u32 spm=rch_m32(sp);w_acc=wb?(w_acc|spm):(w_acc&~spm);sp++;
rch_s5(1u,sp,ns,&stk_s);rch_s2(1u,sp,0u,&stk_u);}}
if(steps>=P1_RCH_STEPS_CAP){res.cap_hit=1u;return res;}}
return res;}
LOCAL_NOINLINE root1_t find_f9_wit(u32 d9,u32 tgt,u32 start_w){
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
u32 w=start_w;
for(u32 hi=0u;hi<65536u;hi++){
for(u32 lo=0u;lo<65536u;lo++){
if(((ds0_add(w,d9)-tgt)&P1_FIBER_MASK)==0u){
res.ok=1u;res.w=w;return res;
}
w++;
}
}
return res;
}
LOCAL_NOINLINE u32 verify_phase1_core_r44(const u32 S8[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 w17_core,u32 w18_core){
u32 L[8],R[8];
L[0]=S8[0];L[1]=S8[1];L[2]=S8[2];L[3]=S8[3];L[4]=S8[4];L[5]=S8[5];L[6]=S8[6];L[7]=S8[7];
R[0]=S8[0];R[1]=S8[1];R[2]=S8[2];R[3]=S8[3];R[4]=S8[4];R[5]=S8[5];R[6]=S8[6];R[7]=S8[7];
#define V44_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V44_STEP(SHA256_K_8,WL[8],WR[8]);V44_STEP(SHA256_K_9,WL[9],WR[9]);V44_STEP(SHA256_K_10,WL[10],WR[10]);
V44_STEP(SHA256_K_11,WL[11],WR[11]);V44_STEP(SHA256_K_12,WL[12],WR[12]);V44_STEP(SHA256_K_13,WL[13],WR[13]);
V44_STEP(SHA256_K_14,WL[14],WR[14]);V44_STEP(SHA256_K_15,WL[15],WR[15]);
V44_STEP(SHA256_K_16,w16_core,w16_core+R44_DW16);
V44_STEP(SHA256_K_17,w17_core,w17_core+R44_DW17);
V44_STEP(SHA256_K_18,w18_core,w18_core+R44_DW18);
g_p1_L19_0=L[0];g_p1_L19_1=L[1];g_p1_L19_2=L[2];g_p1_L19_3=L[3];
g_p1_L19_4=L[4];g_p1_L19_5=L[5];g_p1_L19_6=L[6];g_p1_L19_7=L[7];
V44_STEP(SHA256_K_19,R44_W19_L,R44_W19_L+R44_DW19);
V44_STEP(SHA256_K_20,R44_W20_REF,R44_W20_REF+B31_DK);
#undef V44_STEP
u32 bad=0u;
bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);
bad|=((L[0]&CORE_XA)^RING_APM)|((L[1]&CORE_XA)^RING_APM);
bad|=((L[4]&CORE_ME4)^CORE_VE4);
bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);
bad|=((L[3]^R[3])^B31_DK);
bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);
bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);
bad|=((L[7]-R[7])^CORE_DE18);
bad|=((L[0]-R44_W20_REF)^RING_CA)|((L[4]-R44_W20_REF)^RING_CE);
bad|=((L[1]&CG25_MASK_U0)^CG25_VAL_U0)|((L[5]&CG25_MASK_U2)^CG25_VAL_U2);
bad|=((R[7]&CG25_MASK_U4)^CG25_MASK_U4);
if(bad!=0u)return 0u;
u32 w21=0x11111111u,w22=0x22222222u,w23=0x33333333u;
u32 w7=w23-s1(w21)-w16_core-s0(WL[8]);
u32 w6=w22-s1(R44_W20_REF)-WL[15]-s0(w7);
u32 w5=w21-s1(R44_W19_L)-WL[14]-s0(w6);
u32 w4=R44_W20_REF-s1(w18_core)-WL[13]-s0(w5);
u32 w3=R44_W19_L-s1(w17_core)-WL[12]-s0(w4);
u32 w2=w18_core-s1(w16_core)-WL[11]-s0(w3);
u32 w1=w17_core-s1(WL[15])-WL[10]-s0(w2);
u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);
u32 ML[31],MR[31];
ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;
ML[4]=w4;MR[4]=w4;ML[5]=w5;MR[5]=w5;ML[6]=w6;MR[6]=w6;ML[7]=w7;MR[7]=w7;
ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];
ML[11]=WL[11];MR[11]=WR[11];ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];
ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];
ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];
MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];
ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];
MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];
ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];
MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];
ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];
MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];
ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];
ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];
MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];
ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];
MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];
ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];
MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];
ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];
MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];
ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];
MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];
MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];
ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];
MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];
ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];
MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];
ML[29]=s1(ML[27])+ML[22]+s0(ML[14])+ML[13];
MR[29]=s1(MR[27])+MR[22]+s0(MR[14])+MR[13];
ML[30]=s1(ML[28])+ML[23]+s0(ML[15])+ML[14];
MR[30]=s1(MR[28])+MR[23]+s0(MR[15])+MR[14];
u32 sbad=0u;
sbad|=((MR[16]-ML[16])^R44_DW16)&P1_FIBER_MASK;
sbad|=((MR[17]-ML[17])^R44_DW17)&P1_FIBER_MASK;
sbad|=((MR[18]-ML[18])^R44_DW18)&P1_FIBER_MASK;
sbad|=((MR[19]-ML[19])^R44_DW19)&P1_FIBER_MASK;
sbad|=((MR[20]-ML[20])^B31_DK)&P1_FIBER_MASK;
sbad|=((MR[21]-ML[21])|(MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24]))&P1_FIBER_MASK;
sbad|=((MR[25]-ML[25])|(MR[26]-ML[26])|(MR[27]-ML[27])|(MR[28]-ML[28]))&P1_FIBER_MASK;
sbad|=((MR[29]-ML[29])^B31_DK)&P1_FIBER_MASK;
sbad|=(MR[30]-ML[30])&P1_FIBER_MASK;
u32 y16=ds0_add(w16_core,R44_DW16)+R44_DW15;
u32 f16_ok=((((y16+IMG_DS1_4)&P1_FIBER_MASK)==0u)||
(((y16+IMG_DS1_5)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f16_ok)sbad|=1u;
sbad|=(ds0_add(WL[8],R44_DW8)-R44_NEG_DW16)&P1_FIBER_MASK;
sbad|=(ds0_add(WL[9],WR[9]-WL[9])-R44_T9)&P1_FIBER_MASK;
if(sbad!=0u)return 0u;
return 1u;
}
LOCAL_NOINLINE u32 phase1_close_f16_survivor(void){
f16_surv_t sv=g_surv_f16;
g_p1_dw13=B31_DK-ds1_add(sv.w18,R44_DW18);
u32 EL13=sv.EL13_b-sv.w17,ER13=sv.ER13_b-sv.w17;
u32 AL9=EL13-sv.T1_13_L,AR9=ER13-sv.T1_13_R;
u32 T1_12_L=sv.T1_12_Lb-MAJ(sv.AL11,sv.AL10,AL9);
u32 T1_12_R=sv.T1_12_Rb-MAJ(sv.AR11,sv.AR10,AR9);
u32 CE12_L=sv.CE12_Lb-CH(sv.EL15,sv.EL14,EL13);
u32 CE12_R=sv.CE12_Rb-CH(sv.ER15,sv.ER14,ER13);
u32 EL12=CE12_L-sv.w16,ER12=CE12_R-(sv.w16+R44_DW16);
u32 AL8=EL12-T1_12_L,AR8=ER12-T1_12_R;
u32 T1_11_L=sv.AL11-S0(sv.AL10)-MAJ(sv.AL10,AL9,AL8);
u32 T1_11_R=sv.AR11-S0(sv.AR10)-MAJ(sv.AR10,AR9,AR8);
u32 CE11_L=sv.T1_15_L-S1(sv.EL14)-CH(sv.EL14,EL13,EL12)-SHA256_K_15;
u32 CE11_R=sv.T1_15_R-S1(sv.ER14)-CH(sv.ER14,ER13,ER12)-SHA256_K_15;
u32 rhs15=((sv.AR10-sv.AL10)-(S0(AR9)-S0(AL9)))-((sv.T1_14_R-sv.T1_14_L)-(S1(ER13)-S1(EL13))-R44_DW14);
lsbeq_t eq15={AR9,AR8,AL9,AL8,ER13,ER12,EL13,EL12,CE11_R-T1_11_R-R44_DW15,CE11_L-T1_11_L,CE11_R-R44_DW15,CE11_L,rhs15};
if(!bitwave_lsb_exists_full(eq15))return 0u;
u32 n15=extract_lsbeq_fiber(eq15,15u,g_r15_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW12=R44_DW19-ds1_add(sv.w17,R44_DW17);
u32 dW11=R44_DW18-ds1_add(sv.w16,R44_DW16);
u32 y13=0u-dW12;
u32 y12=B31_DK-dW11;
for(u32 i15=0u;i15<n15&&g_win_n_eq14<P1_CAP_EQ14&&g_win_n_f9<P1_CAP_F9;i15++){
u32 w15=g_r15_buf[i15].v;
u32 EL11=CE11_L-w15,ER11=CE11_R-(w15+R44_DW15);
u32 AL7=EL11-T1_11_L,AR7=ER11-T1_11_R;
if(AL7!=AR7)continue;
u32 T1_10_L=sv.AL10-S0(AL9)-MAJ(AL9,AL8,AL7);
u32 T1_10_R=sv.AR10-S0(AR9)-MAJ(AR9,AR8,AL7);
u32 CE10_L=sv.T1_14_L-S1(EL13)-CH(EL13,EL12,EL11)-SHA256_K_14;
u32 CE10_R=sv.T1_14_R-S1(ER13)-CH(ER13,ER12,ER11)-SHA256_K_14;
u32 rhs14=((AR9-AL9)-(S0(AR8)-S0(AL8)))-((sv.T1_13_R-sv.T1_13_L)-(S1(ER12)-S1(EL12))-g_p1_dw13);
lsbeq_t eq14={AR8,AL7,AL8,AL7,ER12,ER11,EL12,EL11,CE10_R-T1_10_R-R44_DW14,CE10_L-T1_10_L,CE10_R-R44_DW14,CE10_L,rhs14};
if(!bitwave_lsb_exists_full(eq14))continue;
g_win_n_eq14++;
u32 n14=extract_lsbeq_fiber(eq14,14u,g_r14_buf,P1_OUT_CAP_R14,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW10=R44_DW17-ds1_add(w15,R44_DW15);
u32 y11=0u-R44_DW19-dW10;
for(u32 i14=0u;i14<n14&&g_win_n_r13<P1_CAP_R13&&g_win_n_f9<P1_CAP_F9;i14++){
u32 w14=g_r14_buf[i14].v;
u32 EL10=CE10_L-w14,ER10=CE10_R-(w14+R44_DW14);
u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
if(AL6!=AR6)continue;
u32 T1_9_L=AL9-S0(AL8)-MAJ(AL8,AL7,AL6);
u32 T1_9_R=AR9-S0(AR8)-MAJ(AR8,AL7,AL6);
u32 CE9_L=sv.T1_13_L-S1(EL12)-CH(EL12,EL11,EL10)-SHA256_K_13;
u32 CE9_R=sv.T1_13_R-S1(ER12)-CH(ER12,ER11,ER10)-SHA256_K_13;
if((CE9_R-CE9_L-g_p1_dw13)!=(T1_9_R-T1_9_L))continue;
g_win_n_r13++;
u32 dW9=R44_DW16-ds1_add(w14,R44_DW14);
u32 y10=0u-R44_DW18-dW9;
u32 rhs13=(T1_12_R-T1_12_L)-(S1(ER11)-S1(EL11))-dW12-R44_DW8;
root1_t r13=find_rch_exact(ER11,ER10,EL11,EL10,CE9_R-g_p1_dw13,CE9_L,rhs13,g_p1_dw13,y13);
if(!r13.ok)continue;
u32 w13=r13.w;
u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+g_p1_dw13);
u32 A5=EL9-T1_9_L;
u32 T1_8_L=AL8-S0(AL7)-MAJ(AL7,AL6,A5);
u32 CE8_L=T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;
u32 CE8_R=T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;
if((CE8_R-CE8_L-dW12)!=R44_DW8)continue;
if(g_win_n_r12>=P1_CAP_R12)continue;
g_win_n_r12++;
u32 rhs12=(T1_11_R-T1_11_L)-(S1(ER10)-S1(EL10))-dW11;
root1_t r12=find_rch_exact(ER10,ER9,EL10,EL9,CE8_R-dW12,CE8_L,rhs12,dW12,y12);
if(!r12.ok)continue;
u32 w12=r12.w;
u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+dW12);
if((ER8-EL8)!=R44_DW8)continue;
u32 A4=EL8-T1_8_L;
u32 CE7_L=T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;
u32 CE7_R=T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L)!=dW11)continue;
if(g_win_n_r11>=P1_CAP_R11)continue;
g_win_n_r11++;
u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-dW10;
root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11);
if(!r11.ok)continue;
u32 w11=r11.w;
u32 E7=CE7_L-w11;
u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,E7)-SHA256_K_10;
u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,E7)-SHA256_K_10;
if((CE6_R-CE6_L)!=dW10)continue;
if(g_win_n_r10>=P1_CAP_R10)continue;
g_win_n_r10++;
u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;
root1_t r10=find_rch_exact(ER8,E7,EL8,E7,CE6_R-dW10,CE6_L,rhs10,dW10,y10);
if(!r10.ok)continue;
u32 w10=r10.w;
u32 E6=CE6_L-w10;
g_win_n_f9++;
root1_t r9=find_f9_wit(dW9,R44_T9,sv.t4);
if(!r9.ok)continue;
u32 w9=r9.w;
u32 E5=T1_9_L-S1(EL8)-CH(EL8,E7,E6)-SHA256_K_9-w9;
u32 E4=T1_8_L-S1(E7)-CH(E7,E6,E5)-SHA256_K_8-R44_W8_WIT;
u32 S8[8]={AL7,AL6,A5,A4,E7,E6,E5,E4};
u32 WL[16]={0u,0u,0u,0u,0u,0u,0u,0u,R44_W8_WIT,w9,w10,w11,w12,w13,w14,w15};
u32 WR[16]={0u,0u,0u,0u,0u,0u,0u,0u,R44_W8_WIT+R44_DW8,w9+dW9,w10+dW10,
w11+dW11,w12+dW12,w13+g_p1_dw13,w14+R44_DW14,w15+R44_DW15};
if(!verify_phase1_core_r44(S8,WL,WR,sv.w16,sv.w17,sv.w18))continue;
if(g_ncores<4u){
u32 ci=g_ncores;
u32 A3=E7-(AL7-S0(AL6)-MAJ(AL6,A5,A4));
u32 A2=E6-(AL6-S0(A5)-MAJ(A5,A4,A3));
u32 A1=E5-(A5-S0(A4)-MAJ(A4,A3,A2));
u32 A0=E4-(A4-S0(A3)-MAJ(A3,A2,A1));
g_c_A0[ci].v=A0;g_c_A1[ci].v=A1;g_c_A2[ci].v=A2;g_c_A3[ci].v=A3;
g_c_A4[ci].v=A4;g_c_A5[ci].v=A5;g_c_A6[ci].v=AL6;g_c_A7[ci].v=AL7;
g_c_WL_9[ci].v=w9;g_c_WL_10[ci].v=w10;g_c_WL_11[ci].v=w11;g_c_WL_12[ci].v=w12;
g_c_WL_13[ci].v=w13;g_c_WL_14[ci].v=w14;g_c_WL_15[ci].v=w15;
g_c_W16[ci].v=sv.w16;g_c_W17[ci].v=sv.w17;g_c_W18[ci].v=sv.w18;
g_c_DW9[ci].v=dW9;g_c_DW10[ci].v=dW10;g_c_DW11[ci].v=dW11;g_c_DW12[ci].v=dW12;
g_c_A1MS0[ci].v=A1-S0(A0);
g_c_W16N[ci].v=sv.w16-s1(w14)-w9-A0;
g_c_L19_0[ci].v=g_p1_L19_0;g_c_L19_1[ci].v=g_p1_L19_1;g_c_L19_2[ci].v=g_p1_L19_2;g_c_L19_3[ci].v=g_p1_L19_3;
g_c_L19_4[ci].v=g_p1_L19_4;g_c_L19_5[ci].v=g_p1_L19_5;g_c_L19_6[ci].v=g_p1_L19_6;g_c_L19_7[ci].v=g_p1_L19_7;
g_ncores=ci+1u;
if(g_ncores==4u)return 1u;
}
}
}
return 0u;
}
static r44v3_outer_t g_p1_o;
static u32 g_out_AL12,g_out_AR12,g_out_T1_16_L,g_out_T1_16_R,g_out_T1_15_L,g_out_T1_15_R;
static u32 g_out_T1_12_Lb,g_out_T1_12_Rb,g_out_CE12_Lb,g_out_CE12_Rb;
static u64 g_p1_n_f16;
static u32 g_p1_win_done;
static u32 g_p1_q_lo,g_p1_p17_lo,g_p1_p18_lo,g_p1_ex1_lo;
static u32 g_p1_q_hi,g_p1_p17_hi,g_p1_p18_hi,g_p1_ex1_hi;
static u64 g_win_q_hi,g_win_p17_hi,g_win_p18_hi,g_win_ex1_hi,g_win_eq17,g_win_f13_p,g_win_f13_ex;
static u32 g_leaf_w17,g_leaf_w18;
static u32 g_in_A19,g_in_db,g_in_gb,g_in_hb,g_in_ER17,g_in_AL17;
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
LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){
u32 cur=y,acc=0u,pm=0x00105415u>>1u;
for(u32 k=0u;k<31u;k++){if(pm&1u)acc^=cur;pm>>=1u;cur=s0(cur);}
return acc^cur;
}
ALWAYS_INLINE u32 pp_hash(u32 x){x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}
LOCAL_NOINLINE u32 pp_umul32(u32 a,u32 b){
u32 r=0u,x=a,y=b;
for(u32 i=0u;i<32u;i++){if(y&1u)r+=x;x<<=1u;y>>=1u;}
return r;
}
LOCAL_NOINLINE void pp_ht_clear(void){for(u32 i=0u;i<32768u;i++){g_pp_ht_k[i]=0u;g_pp_ht_c[i]=0u;g_pp_ht_ab[i]=0u;}}
LOCAL_NOINLINE void pp_ht_add(u32 key){
if(!key)return;
u32 idx=pp_hash(key)&32767u;
for(u32 p=0u;p<16u;p++){
u32 sl=(idx+p)&32767u;
if(!g_pp_ht_c[sl]){g_pp_ht_k[sl]=key;g_pp_ht_c[sl]=1u;return;}
if(g_pp_ht_k[sl]==key){if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;return;}
}
}
LOCAL_NOINLINE u32 pp_ht_find(u32 key){
u32 idx=pp_hash(key)&32767u;
for(u32 p=0u;p<16u;p++){
u32 sl=(idx+p)&32767u;
if(!g_pp_ht_c[sl])return 32768u;
if(g_pp_ht_k[sl]==key)return sl;
}
return 32768u;
}
LOCAL_NOINLINE u32 pp_x3_get(u32 key){
u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl])return 0u;if(g_pp_x3_k[sl]==key)return(u32)g_pp_x3_v[sl];}
return 0u;
}
LOCAL_NOINLINE u32 pp_y3_get(u32 key){
u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl])return 0u;if(g_pp_y3_k[sl]==key)return(u32)g_pp_y3_v[sl];}
return 0u;
}
LOCAL_NOINLINE void preprocess_derive_attack_params(void){
u32 dk=1u<<31u;
u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);
u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;
g_pp_dw_m1=0u-x1;
g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;
g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;
g_pp_core_de18=dk-g_pp_core_e1_20;
g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;
g_pp_core_ve4=g_pp_core_a2_19&~g_pp_core_e1_20;g_pp_core_me4=g_pp_core_ve4|g_pp_core_e2_20;
g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
for(u32 m=0u;m<8u;m++)g_pp_img[m]=pp_signed_from_mask(y1,m);
for(u32 i=0u;i<512u;i++){g_pp_x3_k[i]=0u;g_pp_x3_v[i]=0u;}
for(u32 i=0u;i<256u;i++){g_pp_y3_k[i]=0u;g_pp_y3_v[i]=0u;}
for(u32 j=0u;j<256u;j++){
u32 d=pp_signed_from_mask(x3,j);g_pp_x3[j]=d;
u32 idx=pp_hash(d)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl]){g_pp_x3_k[sl]=d;g_pp_x3_v[sl]=(u16)(j+1u);break;}}
}
for(u32 k=0u;k<128u;k++){
u32 d=pp_signed_from_mask(y3,k)-dk;g_pp_y3[k]=d;
u32 idx=pp_hash(d)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl]){g_pp_y3_k[sl]=d;g_pp_y3_v[sl]=(u16)(k+1u);break;}}
}
u32 best_d2=~0u,best_n2=33u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u-d2,sm=0xbb67ae85u,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm|x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(ok){u32 nw=pp_naf_wt32(d2);if(nw<best_n2||(nw==best_n2&&d2<best_d2)){best_n2=nw;best_d2=d2;}}
}
g_pp_dw_m2=best_d2;
for(u32 i=0u;i<32768u;i++)g_pp_ht_c[i]=0u;
u32 s15=0x510e527fu;
for(u32 it=0u;it<16777216u;it++){
s15=pp_xs32(s15);
u32 t3=0u-ds0_add(s15,best_d2);
if((t3&0x7Fu)==0u){
u32 j1=pp_x3_get(t3);
if(j1){
u32 t7=(0u-ds1_add(s15,best_d2))-dk;
u32 k1=pp_y3_get(t7);
if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;}
}
}
}
u32 gmax=0u;
for(u32 i=0u;i<32768u;i++)if((u32)g_pp_ht_c[i]>gmax)gmax=(u32)g_pp_ht_c[i];
u32 thr=gmax-(gmax>>2u),best_d3=0u,b_j=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;
for(u32 k=0u;k<128u;k++){u32 c=(u32)g_pp_ht_c[(j<<7u)|k];if(c>bj)bj=c;}
if(bj>=thr&&g_pp_x3[j]>best_d3){best_d3=g_pp_x3[j];b_j=j;}
}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)g_pp_ht_c[(b_j<<7u)|k]>=thr)y3_pk0|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+32u)]>=thr)y3_pk1|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+64u)]>=thr)y3_pk2|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+96u)]>=thr)y3_pk3|=kb;
kb<<=1u;
}
g_pp_dw_m3=best_d3;
u32 dw6m=(0u-best_d3)-(1u<<8u),best_d4=0u,best_d5=0u,best_sc=0u;
for(u32 a=0u;a<8u;a++){
for(u32 b=a;b<8u;b++){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]);
if(T==0u||pp_naf_wt32(T)!=2u)continue;
u32 dup=0u;
for(u32 aa=0u;aa<=a&&!dup;aa++)for(u32 bb=aa;bb<8u;bb++){
if(aa==a&&bb>=b)break;
if((0u-(g_pp_img[aa]+g_pp_img[bb]))==T){dup=1u;break;}
}
if(dup)continue;
pp_ht_clear();
u32 sw=0x5be0cd19u^T^(T>>11u)^(T<<7u);
for(u32 it=0u;it<524288u;it++){
sw=pp_xs32(sw);
u32 d4=pp_s0inv_ch(s0(sw)+T)-sw;
if(pp_naf_wt32(d4)<=9u)pp_ht_add(d4);
}
u32 s14=0x1f83d9abu;
for(u32 it=0u;it<4194304u;it++){
s14=pp_xs32(s14);
u32 sl=pp_ht_find(0u-ds0_add(s14,best_d3));
if(sl<32768u&&g_pp_ht_c[sl]>=3u&&(g_pp_ht_ab[sl]&65535u)<65535u)g_pp_ht_ab[sl]+=1u;
}
u32 s6=0xa54ff53au;
for(u32 it=0u;it<4194304u;it++){
s6=pp_xs32(s6);
u32 sl=pp_ht_find(0u-ds0_add(s6,dw6m));
if(sl<32768u&&g_pp_ht_c[sl]>=3u&&(g_pp_ht_ab[sl]>>16u)<65535u)g_pp_ht_ab[sl]+=65536u;
}
u32 d5_lo=(g_pp_img[a]<g_pp_img[b])?g_pp_img[a]:g_pp_img[b];
for(u32 sl=0u;sl<32768u;sl++){
u32 c14=g_pp_ht_ab[sl]&65535u,c6m=g_pp_ht_ab[sl]>>16u;
if(g_pp_ht_c[sl]>=3u&&c14>0u&&c6m>0u){
u32 sc=pp_umul32(pp_umul32((u32)g_pp_ht_c[sl],c14),c6m);
if(T<dk)sc+=1000000u;
if(sc>best_sc||(sc==best_sc&&g_pp_ht_k[sl]<best_d4)){best_sc=sc;best_d4=g_pp_ht_k[sl];best_d5=d5_lo;}
}
}
}
}
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;
{u32 sr=0x6a09e667u,wr=0u,t1_0=0u-g_pp_dw_m1,t5=0u-g_pp_dw_m5;
for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;
g_pp_A_top=(0x3c6ef372u&~g_pp_core_xa)|g_pp_ring_apm;
g_pp_E_top=(0xa54ff53au&~g_pp_core_me4)|g_pp_core_ve4;
g_pp_ring_ca=g_pp_A_top-wr;g_pp_ring_ce=g_pp_E_top-wr;}
{u32 sm=0xbb67ae85u,wm=0u,t0_m1=0u-g_pp_dw_m2;
for(u32 i=0u;i<65536u;i++){
sm=pp_xs32(sm);u32 w=sm|x1;
if(wm==0u&&ds0_add(w,g_pp_dw_m1)==t0_m1){
u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2=((w>>2u)^(w>>30u))&1u;
if(p0==1u&&p1==0u&&p2==0u)wm=w;
}
}
g_pp_dw_m6=0u-ds1_add(wm,g_pp_dw_m1);
u32 t1_m1=0u-g_pp_dw_m6;
u32 forbid=g_pp_core_xa|g_pp_core_m_e20|g_pp_core_me4,s1_me20=S1(g_pp_core_m_e20),ks=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((bit&forbid)==0u&&(S1(bit)&s1_me20)==0u&&ds0_add(wm^bit,g_pp_dw_m1)==t0_m1&&ds1_add(wm^bit,g_pp_dw_m1)==t1_m1)ks|=bit;
bit<<=1u;
}
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
if((v4&forbid)==0u&&(S1(v4)&s1_me20)==0u&&ds0_add(wm^v4,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v4,g_pp_dw_m1)==t1_m1)ks|=v4;
if((v2&forbid)==0u&&(S1(v2)&s1_me20)==0u&&ds0_add(wm^v2,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v2,g_pp_dw_m1)==t1_m1)ks|=v2;
if(((wm>>7u)&1u)==0u)wm^=1u<<7u;
if(((wm>>10u)&1u)!=0u)wm^=1u<<10u;
if(((wm>>12u)&1u)==0u)wm^=1u<<12u;
if(((wm>>16u)&1u)!=0u)wm^=1u<<16u;
if(((wm>>4u)&1u)!=0u)wm^=v4;
if(((wm>>2u)&1u)==0u)wm^=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;
g_pp_cg25_mask_u2=ks|(r2_dk>>1u);
g_pp_cg25_val_u2=wm&ks;
g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));
g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){
u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);
kbit=(kbit<<1u)|(kbit>>31u);
u32 c11=0u;
if(is_pk){
u32 d7=g_pp_y3[k],t11=0u-d7,s11=0x510e527fu^k^(k<<13u);
for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}
}
g_pp_ht_c[k]=(u16)c11;
if(c11>max_c11)max_c11=c11;
}
u32 thr11=max_c11>>1u;
for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k];
g_pp_dw_m7=best_d7;
u32 s2=0x510e527fu,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);
for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}
g_pp_w_m2_wit=w2;}
g_pp_neg_dw16=0u-g_pp_dw_m4;
{u32 sf=0x9b05688cu,bw=0u,bd=0u,bn=33u;
for(u32 i=0u;i<64u;i++){
sf=pp_xs32(sf);
u32 d8=pp_s0inv_ch(s0(sf)+g_pp_neg_dw16)-sf,nw=pp_naf_wt32(d8);
if(nw<bn){bn=nw;bw=sf;bd=d8;}
}
g_pp_w8_wit=bw;g_pp_dw_front=bd;g_pp_t9=(0u-g_pp_dw_m3)-bd;u32 _nb=0u,_pm=1u;for(u32 _bi=0u;_bi<32u;_bi++,_pm<<=1u){if(ds0_add(bw^_pm,bd)==g_pp_neg_dw16){if(_nb==0u)g_pp_w8_b0=_pm;else if(_nb==1u)g_pp_w8_b1=_pm;else if(_nb==2u)g_pp_w8_b2=_pm;else if(_nb==3u)g_pp_w8_b3=_pm;else if(_nb==4u)g_pp_w8_b4=_pm;else if(_nb==5u)g_pp_w8_b5=_pm;_nb++;}}}
g_pp_KW_topL=SHA256_K_20+g_pp_w_ref;g_pp_KW_topR=SHA256_K_20+(g_pp_w_ref+dk);
g_pp_KW_m1L=SHA256_K_19+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_19+(g_pp_w_m1+g_pp_dw_m1);
g_pp_K_m2R=SHA256_K_18+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_17+g_pp_dw_m3;
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;if(g_pp_w8_wit!=0xF48A8346u||g_pp_w8_b0!=4u||g_pp_w8_b1!=64u||g_pp_w8_b2!=0x20000u||g_pp_w8_b3!=0x40000u||g_pp_w8_b4!=0x800000u||g_pp_w8_b5!=0x8000000u)return;
g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);
g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);
}
ALWAYS_INLINE void bool_unpack_r44_outer_0(void){g_in_A19=(((u32)(g_ts_0&0x1ULL))<<1u)|(((u32)((g_ts_0>>1u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>2u)&0x1ULL))<<5u)|(((u32)((g_ts_0>>3u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>4u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>5u)&0x7ULL))<<13u)|(((u32)((g_ts_0>>8u)&0x1ULL))<<17u)|(((u32)((g_ts_0>>9u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>10u)&0x1ULL))<<24u)|(((u32)((g_ts_0>>11u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_0>>12u)&0x3fULL))|(((u32)((g_ts_0>>18u)&0x3ULL))<<7u)|(((u32)((g_ts_0>>20u)&0xffULL))<<10u)|(((u32)((g_ts_0>>28u)&0x1ULL))<<19u)|(((u32)((g_ts_0>>29u)&0xfULL))<<21u)|(((u32)((g_ts_0>>33u)&0x7ULL))<<26u)|(((u32)((g_ts_0>>36u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_0>>38u)&0x3ULL))|(((u32)((g_ts_0>>40u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>41u)&0x3ULL))<<5u)|(((u32)((g_ts_0>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>45u)&0x3ULL))<<14u)|(((u32)((g_ts_0>>47u)&0x3ULL))<<17u)|(((u32)((g_ts_0>>49u)&0x1ULL))<<20u)|(((u32)((g_ts_0>>50u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>51u)&0xfULL))<<24u)|(((u32)((g_ts_0>>55u)&0x1ULL))<<29u)|(((u32)((g_ts_0>>56u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_0>>57u)&0x7fULL))|(((u32)(g_ts_1&0x3ULL))<<7u)|(((u32)((g_ts_1>>2u)&0xffULL))<<10u)|(((u32)((g_ts_1>>10u)&0x3ffULL))<<19u)|(((u32)((g_ts_1>>20u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_1>>22u)&0x1ffULL))|(((u32)((g_ts_1>>31u)&0xfffffULL))<<10u)|(((u32)((g_ts_1>>51u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_1>>52u)&0xfffULL))|(((u32)(g_ts_2&0xfffffULL))<<12u);}
ALWAYS_INLINE void bool_unpack_r44_outer_1(void){g_in_A19=(((u32)((g_ts_2>>20u)&0x1ULL))<<1u)|(((u32)((g_ts_2>>21u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>22u)&0x1ULL))<<5u)|(((u32)((g_ts_2>>23u)&0x1ULL))<<8u)|(((u32)((g_ts_2>>24u)&0x1ULL))<<11u)|(((u32)((g_ts_2>>25u)&0x7ULL))<<13u)|(((u32)((g_ts_2>>28u)&0x1ULL))<<17u)|(((u32)((g_ts_2>>29u)&0x1ULL))<<22u)|(((u32)((g_ts_2>>30u)&0x1ULL))<<24u)|(((u32)((g_ts_2>>31u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_2>>32u)&0x3fULL))|(((u32)((g_ts_2>>38u)&0x3ULL))<<7u)|(((u32)((g_ts_2>>40u)&0xffULL))<<10u)|(((u32)((g_ts_2>>48u)&0x1ULL))<<19u)|(((u32)((g_ts_2>>49u)&0xfULL))<<21u)|(((u32)((g_ts_2>>53u)&0x7ULL))<<26u)|(((u32)((g_ts_2>>56u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_2>>58u)&0x3ULL))|(((u32)((g_ts_2>>60u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>61u)&0x3ULL))<<5u)|(((u32)((g_ts_2>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_3&0x1ULL))<<11u)|(((u32)((g_ts_3>>1u)&0x3ULL))<<14u)|(((u32)((g_ts_3>>3u)&0x3ULL))<<17u)|(((u32)((g_ts_3>>5u)&0x1ULL))<<20u)|(((u32)((g_ts_3>>6u)&0x1ULL))<<22u)|(((u32)((g_ts_3>>7u)&0xfULL))<<24u)|(((u32)((g_ts_3>>11u)&0x1ULL))<<29u)|(((u32)((g_ts_3>>12u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_3>>13u)&0x1ffULL))|(((u32)((g_ts_3>>22u)&0xffULL))<<10u)|(((u32)((g_ts_3>>30u)&0x3ffULL))<<19u)|(((u32)((g_ts_3>>40u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_3>>42u)&0x1ffULL))|(((u32)((g_ts_3>>51u)&0x1fffULL))<<10u)|(((u32)(g_ts_4&0x7fULL))<<23u)|(((u32)((g_ts_4>>7u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_4>>8u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_2(void){g_in_A19=(((u32)((g_ts_4>>40u)&0x1ULL))<<1u)|(((u32)((g_ts_4>>41u)&0x1ULL))<<3u)|(((u32)((g_ts_4>>42u)&0x1ULL))<<5u)|(((u32)((g_ts_4>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_4>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_4>>45u)&0x7ULL))<<13u)|(((u32)((g_ts_4>>48u)&0x1ULL))<<17u)|(((u32)((g_ts_4>>49u)&0x1ULL))<<22u)|(((u32)((g_ts_4>>50u)&0x1ULL))<<24u)|(((u32)((g_ts_4>>51u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_4>>52u)&0x3fULL))|(((u32)((g_ts_4>>58u)&0x3ULL))<<7u)|(((u32)((g_ts_4>>60u)&0xfULL))<<10u)|(((u32)(g_ts_5&0xfULL))<<14u)|(((u32)((g_ts_5>>4u)&0x1ULL))<<19u)|(((u32)((g_ts_5>>5u)&0xfULL))<<21u)|(((u32)((g_ts_5>>9u)&0x7ULL))<<26u)|(((u32)((g_ts_5>>12u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_5>>14u)&0x3ULL))|(((u32)((g_ts_5>>16u)&0x1ULL))<<3u)|(((u32)((g_ts_5>>17u)&0x3ULL))<<5u)|(((u32)((g_ts_5>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_5>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_5>>21u)&0x3ULL))<<14u)|(((u32)((g_ts_5>>23u)&0x3ULL))<<17u)|(((u32)((g_ts_5>>25u)&0x1ULL))<<20u)|(((u32)((g_ts_5>>26u)&0x1ULL))<<22u)|(((u32)((g_ts_5>>27u)&0xfULL))<<24u)|(((u32)((g_ts_5>>31u)&0x1ULL))<<29u)|(((u32)((g_ts_5>>32u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_5>>33u)&0x1ffULL))|(((u32)((g_ts_5>>42u)&0xffULL))<<10u)|(((u32)((g_ts_5>>50u)&0x3ffULL))<<19u)|(((u32)((g_ts_5>>60u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_5>>62u)&0x3ULL))|(((u32)(g_ts_6&0x7fULL))<<2u)|(((u32)((g_ts_6>>7u)&0xfffffULL))<<10u)|(((u32)((g_ts_6>>27u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_6>>28u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_3(void){g_in_A19=(((u32)((g_ts_6>>60u)&0x1ULL))<<1u)|(((u32)((g_ts_6>>61u)&0x1ULL))<<3u)|(((u32)((g_ts_6>>62u)&0x1ULL))<<5u)|(((u32)((g_ts_6>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_7&0x1ULL))<<11u)|(((u32)((g_ts_7>>1u)&0x7ULL))<<13u)|(((u32)((g_ts_7>>4u)&0x1ULL))<<17u)|(((u32)((g_ts_7>>5u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>6u)&0x1ULL))<<24u)|(((u32)((g_ts_7>>7u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_7>>8u)&0x3fULL))|(((u32)((g_ts_7>>14u)&0x3ULL))<<7u)|(((u32)((g_ts_7>>16u)&0xffULL))<<10u)|(((u32)((g_ts_7>>24u)&0x1ULL))<<19u)|(((u32)((g_ts_7>>25u)&0xfULL))<<21u)|(((u32)((g_ts_7>>29u)&0x7ULL))<<26u)|(((u32)((g_ts_7>>32u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_7>>34u)&0x3ULL))|(((u32)((g_ts_7>>36u)&0x1ULL))<<3u)|(((u32)((g_ts_7>>37u)&0x3ULL))<<5u)|(((u32)((g_ts_7>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_7>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_7>>41u)&0x3ULL))<<14u)|(((u32)((g_ts_7>>43u)&0x3ULL))<<17u)|(((u32)((g_ts_7>>45u)&0x1ULL))<<20u)|(((u32)((g_ts_7>>46u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>47u)&0xfULL))<<24u)|(((u32)((g_ts_7>>51u)&0x1ULL))<<29u)|(((u32)((g_ts_7>>52u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_7>>53u)&0x1ffULL))|(((u32)((g_ts_7>>62u)&0x3ULL))<<10u)|(((u32)(g_ts_8&0x3fULL))<<12u)|(((u32)((g_ts_8>>6u)&0x3ffULL))<<19u)|(((u32)((g_ts_8>>16u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_8>>18u)&0x1ffULL))|(((u32)((g_ts_8>>27u)&0xfffffULL))<<10u)|(((u32)((g_ts_8>>47u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_8>>48u)&0xffffULL))|(((u32)(g_ts_9&0xffffULL))<<16u);}
ALWAYS_INLINE void bool_unpack_r44_outer_4(void){g_in_A19=(((u32)((g_ts_9>>16u)&0x1ULL))<<1u)|(((u32)((g_ts_9>>17u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>18u)&0x1ULL))<<5u)|(((u32)((g_ts_9>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>21u)&0x7ULL))<<13u)|(((u32)((g_ts_9>>24u)&0x1ULL))<<17u)|(((u32)((g_ts_9>>25u)&0x1ULL))<<22u)|(((u32)((g_ts_9>>26u)&0x1ULL))<<24u)|(((u32)((g_ts_9>>27u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_9>>28u)&0x3fULL))|(((u32)((g_ts_9>>34u)&0x3ULL))<<7u)|(((u32)((g_ts_9>>36u)&0xffULL))<<10u)|(((u32)((g_ts_9>>44u)&0x1ULL))<<19u)|(((u32)((g_ts_9>>45u)&0xfULL))<<21u)|(((u32)((g_ts_9>>49u)&0x7ULL))<<26u)|(((u32)((g_ts_9>>52u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_9>>54u)&0x3ULL))|(((u32)((g_ts_9>>56u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>57u)&0x3ULL))<<5u)|(((u32)((g_ts_9>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>61u)&0x3ULL))<<14u)|(((u32)((g_ts_9>>63u)&0x1ULL))<<17u)|(((u32)(g_ts_10&0x1ULL))<<18u)|(((u32)((g_ts_10>>1u)&0x1ULL))<<20u)|(((u32)((g_ts_10>>2u)&0x1ULL))<<22u)|(((u32)((g_ts_10>>3u)&0xfULL))<<24u)|(((u32)((g_ts_10>>7u)&0x1ULL))<<29u)|(((u32)((g_ts_10>>8u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_10>>9u)&0x1ffULL))|(((u32)((g_ts_10>>18u)&0xffULL))<<10u)|(((u32)((g_ts_10>>26u)&0x3ffULL))<<19u)|(((u32)((g_ts_10>>36u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_10>>38u)&0x1ffULL))|(((u32)((g_ts_10>>47u)&0x1ffffULL))<<10u)|(((u32)(g_ts_11&0x7ULL))<<27u)|(((u32)((g_ts_11>>3u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_11>>4u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_5(void){g_in_A19=(((u32)((g_ts_11>>36u)&0x1ULL))<<1u)|(((u32)((g_ts_11>>37u)&0x1ULL))<<3u)|(((u32)((g_ts_11>>38u)&0x1ULL))<<5u)|(((u32)((g_ts_11>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_11>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_11>>41u)&0x7ULL))<<13u)|(((u32)((g_ts_11>>44u)&0x1ULL))<<17u)|(((u32)((g_ts_11>>45u)&0x1ULL))<<22u)|(((u32)((g_ts_11>>46u)&0x1ULL))<<24u)|(((u32)((g_ts_11>>47u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_11>>48u)&0x3fULL))|(((u32)((g_ts_11>>54u)&0x3ULL))<<7u)|(((u32)((g_ts_11>>56u)&0xffULL))<<10u)|(((u32)(g_ts_12&0x1ULL))<<19u)|(((u32)((g_ts_12>>1u)&0xfULL))<<21u)|(((u32)((g_ts_12>>5u)&0x7ULL))<<26u)|(((u32)((g_ts_12>>8u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_12>>10u)&0x3ULL))|(((u32)((g_ts_12>>12u)&0x1ULL))<<3u)|(((u32)((g_ts_12>>13u)&0x3ULL))<<5u)|(((u32)((g_ts_12>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_12>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_12>>17u)&0x3ULL))<<14u)|(((u32)((g_ts_12>>19u)&0x3ULL))<<17u)|(((u32)((g_ts_12>>21u)&0x1ULL))<<20u)|(((u32)((g_ts_12>>22u)&0x1ULL))<<22u)|(((u32)((g_ts_12>>23u)&0xfULL))<<24u)|(((u32)((g_ts_12>>27u)&0x1ULL))<<29u)|(((u32)((g_ts_12>>28u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_12>>29u)&0x1ffULL))|(((u32)((g_ts_12>>38u)&0xffULL))<<10u)|(((u32)((g_ts_12>>46u)&0x3ffULL))<<19u)|(((u32)((g_ts_12>>56u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_12>>58u)&0x3fULL))|(((u32)(g_ts_13&0x7ULL))<<6u)|(((u32)((g_ts_13>>3u)&0xfffffULL))<<10u)|(((u32)((g_ts_13>>23u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_13>>24u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_6(void){g_in_A19=(((u32)((g_ts_13>>56u)&0x1ULL))<<1u)|(((u32)((g_ts_13>>57u)&0x1ULL))<<3u)|(((u32)((g_ts_13>>58u)&0x1ULL))<<5u)|(((u32)((g_ts_13>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_13>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_13>>61u)&0x7ULL))<<13u)|(((u32)(g_ts_14&0x1ULL))<<17u)|(((u32)((g_ts_14>>1u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>2u)&0x1ULL))<<24u)|(((u32)((g_ts_14>>3u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_14>>4u)&0x3fULL))|(((u32)((g_ts_14>>10u)&0x3ULL))<<7u)|(((u32)((g_ts_14>>12u)&0xffULL))<<10u)|(((u32)((g_ts_14>>20u)&0x1ULL))<<19u)|(((u32)((g_ts_14>>21u)&0xfULL))<<21u)|(((u32)((g_ts_14>>25u)&0x7ULL))<<26u)|(((u32)((g_ts_14>>28u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_14>>30u)&0x3ULL))|(((u32)((g_ts_14>>32u)&0x1ULL))<<3u)|(((u32)((g_ts_14>>33u)&0x3ULL))<<5u)|(((u32)((g_ts_14>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_14>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_14>>37u)&0x3ULL))<<14u)|(((u32)((g_ts_14>>39u)&0x3ULL))<<17u)|(((u32)((g_ts_14>>41u)&0x1ULL))<<20u)|(((u32)((g_ts_14>>42u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>43u)&0xfULL))<<24u)|(((u32)((g_ts_14>>47u)&0x1ULL))<<29u)|(((u32)((g_ts_14>>48u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_14>>49u)&0x1ffULL))|(((u32)((g_ts_14>>58u)&0x3fULL))<<10u)|(((u32)(g_ts_15&0x3ULL))<<16u)|(((u32)((g_ts_15>>2u)&0x3ffULL))<<19u)|(((u32)((g_ts_15>>12u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_15>>14u)&0x1ffULL))|(((u32)((g_ts_15>>23u)&0xfffffULL))<<10u)|(((u32)((g_ts_15>>43u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_15>>44u)&0xfffffULL))|(((u32)(g_ts_16&0xfffULL))<<20u);}
ALWAYS_INLINE void bool_unpack_r44_outer_7(void){g_in_A19=(((u32)((g_ts_16>>12u)&0x1ULL))<<1u)|(((u32)((g_ts_16>>13u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>14u)&0x1ULL))<<5u)|(((u32)((g_ts_16>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>17u)&0x7ULL))<<13u)|(((u32)((g_ts_16>>20u)&0x1ULL))<<17u)|(((u32)((g_ts_16>>21u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>22u)&0x1ULL))<<24u)|(((u32)((g_ts_16>>23u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_16>>24u)&0x3fULL))|(((u32)((g_ts_16>>30u)&0x3ULL))<<7u)|(((u32)((g_ts_16>>32u)&0xffULL))<<10u)|(((u32)((g_ts_16>>40u)&0x1ULL))<<19u)|(((u32)((g_ts_16>>41u)&0xfULL))<<21u)|(((u32)((g_ts_16>>45u)&0x7ULL))<<26u)|(((u32)((g_ts_16>>48u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_16>>50u)&0x3ULL))|(((u32)((g_ts_16>>52u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>53u)&0x3ULL))<<5u)|(((u32)((g_ts_16>>55u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>56u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>57u)&0x3ULL))<<14u)|(((u32)((g_ts_16>>59u)&0x3ULL))<<17u)|(((u32)((g_ts_16>>61u)&0x1ULL))<<20u)|(((u32)((g_ts_16>>62u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>63u)&0x1ULL))<<24u)|(((u32)(g_ts_17&0x7ULL))<<25u)|(((u32)((g_ts_17>>3u)&0x1ULL))<<29u)|(((u32)((g_ts_17>>4u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_17>>5u)&0x1ffULL))|(((u32)((g_ts_17>>14u)&0xffULL))<<10u)|(((u32)((g_ts_17>>22u)&0x3ffULL))<<19u)|(((u32)((g_ts_17>>32u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_17>>34u)&0x1ffULL))|(((u32)((g_ts_17>>43u)&0xfffffULL))<<10u)|(((u32)((g_ts_17>>63u)&0x1ULL))<<31u);g_in_AL17=((u32)(g_ts_18&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_8(void){g_in_A19=(((u32)((g_ts_18>>32u)&0x1ULL))<<1u)|(((u32)((g_ts_18>>33u)&0x1ULL))<<3u)|(((u32)((g_ts_18>>34u)&0x1ULL))<<5u)|(((u32)((g_ts_18>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_18>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_18>>37u)&0x7ULL))<<13u)|(((u32)((g_ts_18>>40u)&0x1ULL))<<17u)|(((u32)((g_ts_18>>41u)&0x1ULL))<<22u)|(((u32)((g_ts_18>>42u)&0x1ULL))<<24u)|(((u32)((g_ts_18>>43u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_18>>44u)&0x3fULL))|(((u32)((g_ts_18>>50u)&0x3ULL))<<7u)|(((u32)((g_ts_18>>52u)&0xffULL))<<10u)|(((u32)((g_ts_18>>60u)&0x1ULL))<<19u)|(((u32)((g_ts_18>>61u)&0x7ULL))<<21u)|(((u32)(g_ts_19&0x1ULL))<<24u)|(((u32)((g_ts_19>>1u)&0x7ULL))<<26u)|(((u32)((g_ts_19>>4u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_19>>6u)&0x3ULL))|(((u32)((g_ts_19>>8u)&0x1ULL))<<3u)|(((u32)((g_ts_19>>9u)&0x3ULL))<<5u)|(((u32)((g_ts_19>>11u)&0x1ULL))<<8u)|(((u32)((g_ts_19>>12u)&0x1ULL))<<11u)|(((u32)((g_ts_19>>13u)&0x3ULL))<<14u)|(((u32)((g_ts_19>>15u)&0x3ULL))<<17u)|(((u32)((g_ts_19>>17u)&0x1ULL))<<20u)|(((u32)((g_ts_19>>18u)&0x1ULL))<<22u)|(((u32)((g_ts_19>>19u)&0xfULL))<<24u)|(((u32)((g_ts_19>>23u)&0x1ULL))<<29u)|(((u32)((g_ts_19>>24u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_19>>25u)&0x1ffULL))|(((u32)((g_ts_19>>34u)&0xffULL))<<10u)|(((u32)((g_ts_19>>42u)&0x3ffULL))<<19u)|(((u32)((g_ts_19>>52u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_19>>54u)&0x1ffULL))|(((u32)((g_ts_19>>63u)&0x1ULL))<<10u)|(((u32)(g_ts_20&0x7ffffULL))<<11u)|(((u32)((g_ts_20>>19u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_20>>20u)&0xffffffffULL));}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(g_p1_n_f16<P1_CAP_F16&&!g_p1_win_done){
g_p1_n_f16++;
turboshake128_block_1344();
g_surv_f16.AL12=g_out_AL12;g_surv_f16.AR12=g_out_AR12;
g_surv_f16.AL11=g_p1_o.AL11;g_surv_f16.AR11=g_p1_o.AR11;
g_surv_f16.AL10=g_f16_h_AL10;g_surv_f16.AR10=g_f16_h_AR10;
g_surv_f16.EL15=g_p1_o.EL15;g_surv_f16.ER15=g_p1_o.ER15;
g_surv_f16.EL14=g_f16_h_EL14;g_surv_f16.ER14=g_f16_h_ER14;
g_surv_f16.T1_16_L=g_out_T1_16_L;g_surv_f16.T1_16_R=g_out_T1_16_R;
g_surv_f16.T1_15_L=g_out_T1_15_L;g_surv_f16.T1_15_R=g_out_T1_15_R;
g_surv_f16.T1_14_L=g_p1_o.cEL14-g_p1_o.cAL10;g_surv_f16.T1_14_R=g_p1_o.cER14-g_p1_o.cAR10;
g_surv_f16.T1_13_L=g_f16_h_T1_13_L;g_surv_f16.T1_13_R=g_f16_h_T1_13_R;
g_surv_f16.T1_12_Lb=g_out_T1_12_Lb;g_surv_f16.T1_12_Rb=g_out_T1_12_Rb;
g_surv_f16.CE12_Lb=g_out_CE12_Lb;g_surv_f16.CE12_Rb=g_out_CE12_Rb;
g_surv_f16.EL13_b=g_f16_h_EL13_b;g_surv_f16.ER13_b=g_f16_h_ER13_b;
g_surv_f16.w17=g_f16_cw17;g_surv_f16.w18=g_f16_cw18;g_surv_f16.w16=g_f16_win_w16;g_surv_f16.t4=(u32)(g_ts_0);
if(phase1_close_f16_survivor())g_p1_win_done=1u;
}
}
LOCAL_NOINLINE void dfs_f13_b31(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_31_80000000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_31(st,br);
if(r>>7u){
g_f16_win_w16=cw;f13_leaf_v13();
}
cw=bool_tog_80000000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b30(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_30_40000000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_30(st,br);
if(r>>7u){
dfs_f13_b31(r,cw);
}
cw=bool_tog_40000000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b28(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_28_10000000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_28(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_29(r,cw);
if(rx0>>7u){
dfs_f13_b30(rx0,cw);
}
}
cw=bool_tog_10000000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b19(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_19_08880000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_19(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_20(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_21(rx0,cw);
if(rx1>>7u){
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_22(rx1,cw);
if(rx2>>7u){
g_win_f13_ex++;
u32 rx3=bool_f13_step_w_23(rx2,cw);
if(rx3>>7u){
g_win_f13_ex++;
u32 rx4=bool_f13_step_w_24(rx3,cw);
if(rx4>>7u){
g_win_f13_ex++;
u32 rx5=bool_f13_step_w_25(rx4,cw);
if(rx5>>7u){
g_win_f13_ex++;
u32 rx6=bool_f13_step_w_26(rx5,cw);
if(rx6>>7u){
g_win_f13_ex++;
u32 rx7=bool_f13_step_w_27(rx6,cw);
if(rx7>>7u){
dfs_f13_b28(rx7,cw);
}
}
}
}
}
}
}
}
}
cw=bool_tog_08880000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b16(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_16_00010000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_16(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_17(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_18(rx0,cw);
if(rx1>>7u){
dfs_f13_b19(rx1,cw);
}
}
}
cw=bool_tog_00010000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b15(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_15_00008000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_15(st,br);
if(r>>7u){
dfs_f13_b16(r,cw);
}
cw=bool_tog_00008000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b14(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_14_00004000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_14(st,br);
if(r>>7u){
dfs_f13_b15(r,cw);
}
cw=bool_tog_00004000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b12(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_12_00001000(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_12(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_13(r,cw);
if(rx0>>7u){
dfs_f13_b14(rx0,cw);
}
}
cw=bool_tog_00001000(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b11(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_11_00000800(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_11(st,br);
if(r>>7u){
dfs_f13_b12(r,cw);
}
cw=bool_tog_00000800(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b10(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_10_00000400(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_10(st,br);
if(r>>7u){
dfs_f13_b11(r,cw);
}
cw=bool_tog_00000400(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b9(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_9_00000200(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_9(st,br);
if(r>>7u){
dfs_f13_b10(r,cw);
}
cw=bool_tog_00000200(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b5(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_5_04000020(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_5(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_6(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_7(rx0,cw);
if(rx1>>7u){
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_8(rx1,cw);
if(rx2>>7u){
dfs_f13_b9(rx2,cw);
}
}
}
}
cw=bool_tog_04000020(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b4(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_4_02000110(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_4(st,br);
if(r>>7u){
dfs_f13_b5(r,cw);
}
cw=bool_tog_02000110(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b3(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_3_00100008(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_3(st,br);
if(r>>7u){
dfs_f13_b4(r,cw);
}
cw=bool_tog_00100008(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_f13_b0(u32 st,u32 w16){
g_win_f13_p++;
u32 cw=bool_snap0_0_00000001(w16);
u32 br=0u;
do{
u32 r=bool_f13_step_0(st,br);
if(r>>7u){
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_1(r,cw);
if(rx0>>7u){
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_2(rx0,cw);
if(rx1>>7u){
dfs_f13_b3(rx1,cw);
}
}
}
cw=bool_tog_00000001(cw);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void eq17_leaf_v13(void){
u32 cw17=g_leaf_w17,cw18=g_leaf_w18;
g_win_eq17++;
u32 h_EL14=g_p1_o.cEL14-cw18,h_ER14=g_p1_o.cER14-cw18;
u32 h_AL10=g_p1_o.cAL10-cw18,h_AR10=g_p1_o.cAR10-cw18;
u32 h_EL13_b=g_p1_o.EL13_cL-(g_p1_o.ne16L&h_EL14),h_ER13_b=g_p1_o.EL13_cR-(g_p1_o.ne16R&h_ER14);
u32 T1_13_cL=0u-g_p1_o.bA9L,T1_13_cR=0u-g_p1_o.bA9R;
u32 h_T1_13_L=T1_13_cL-(g_p1_o.a1211xL&h_AL10),h_T1_13_R=T1_13_cR-(g_p1_o.a1211xR&h_AR10);
u32 EL13=h_EL13_b-cw17,ER13=h_ER13_b-cw17;
u32 AL9=EL13-h_T1_13_L,AR9=ER13-h_T1_13_R;
u32 T1_12_L=g_out_T1_12_Lb-MAJ(g_p1_o.AL11,h_AL10,AL9),T1_12_R=g_out_T1_12_Rb-MAJ(g_p1_o.AR11,h_AR10,AR9);
u32 CE12_L=g_out_CE12_Lb-CH(g_p1_o.EL15,h_EL14,EL13),CE12_R=g_out_CE12_Rb-CH(g_p1_o.ER15,h_ER14,ER13);
g_f16_rhs16=((g_p1_o.AR11-g_p1_o.AL11)-(bool_S0_64(h_AR10)-bool_S0_64(h_AL10)))
-((g_out_T1_15_R-g_out_T1_15_L)-(bool_S1_64(h_ER14)-bool_S1_64(h_EL14))-R44_DW15);
g_f16_ca1=CE12_R-T1_12_R-R44_DW16;g_f16_ca2=CE12_L-T1_12_L;
g_f16_ce1=CE12_R-R44_DW16;g_f16_ce2=CE12_L;
g_f16_mar_b=h_AR10&AR9;g_f16_mar_x=h_AR10^AR9;
g_f16_mal_b=h_AL10&AL9;g_f16_mal_x=h_AL10^AL9;
g_f16_cer_b=h_ER14&ER13;g_f16_cer_e=~h_ER14;
g_f16_cel_b=h_EL14&EL13;g_f16_cel_e=~h_EL14;
g_f16_h_AL10=h_AL10;g_f16_h_AR10=h_AR10;g_f16_h_EL14=h_EL14;g_f16_h_ER14=h_ER14;
g_f16_h_T1_13_L=h_T1_13_L;g_f16_h_T1_13_R=h_T1_13_R;
g_f16_h_EL13_b=h_EL13_b;g_f16_h_ER13_b=h_ER13_b;g_f16_cw17=cw17;g_f16_cw18=cw18;
dfs_f13_b0(0x30u,0x016e007cu);
}
LOCAL_NOINLINE void dfs_L_b30(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_30(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_30(g_p1_o,cs,w17);
u32 cw18=bool_snap0_30_40000000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_30(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_31(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_31(g_p1_o,csx0,px0,w17);
if((qx0>>8u)&1u){
g_leaf_w17=w17;g_leaf_w18=cw18;eq17_leaf_v13();
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_40000000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b29(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if(bool_eq4_1(g_p1_p17_lo))g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_28(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_29(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_29(g_p1_o,cs,p0);
u32 cw17=bool_snap0_29_20000000(w17);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b30(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_20000000(cw17);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b26(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_25(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_26(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_26(g_p1_o,cs,w17);
u32 cw18=bool_snap0_26_04000000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_26(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_26(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_27(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_27(g_p1_o,csx0,px0,w17);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_27(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_28(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_28(g_p1_o,csx1,px1,w17);
if((qx1>>8u)&1u){
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_L_b29(mx1,xx1,w17,cw18);
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_04000000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b25(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if(bool_eq4_1(g_p1_p17_lo))g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_24(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_25(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_25(g_p1_o,cs,p0);
u32 cw17=bool_snap0_25_02000000(w17);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b26(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_02000000(cw17);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b24(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_24(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_24(g_p1_o,cs,w17);
u32 cw18=bool_snap0_24_01000000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_24(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b25(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_01000000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b22(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_22(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_22(g_p1_o,cs,w17);
u32 cw18=bool_snap0_22_00400000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_22(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_23(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_23(g_p1_o,csx0,px0,w17);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b24(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00400000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b20(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_19(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_20(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_20(g_p1_o,cs,w17);
u32 cw18=bool_snap0_20_00100000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_20(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_20(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_21(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_21(g_p1_o,csx0,px0,w17);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b22(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00100000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b19(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_18(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_19(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_19(g_p1_o,cs,w17);
u32 cw18=bool_snap0_19_00080000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_19(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b20(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00080000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b18(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_18(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_18(g_p1_o,cs,w17);
u32 cw18=bool_snap0_18_00040000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_18(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b19(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00040000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b17(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if(bool_eq4_1(g_p1_p17_lo))g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_17(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_17(g_p1_o,cs,p0);
u32 cw17=bool_snap0_17_00020000(w17);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b18(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00020000(cw17);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b16(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if(bool_eq4_1(g_p1_p17_lo))g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_16(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_16(g_p1_o,cs,p0);
u32 cw17=bool_snap0_16_80010000(w17);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b17(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_80010000(cw17);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b15(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_14(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_15(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_15(g_p1_o,cs,w17);
u32 cw18=bool_snap0_15_00008000(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_15(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b16(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00008000(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b13(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_13(g_p1_o,cs);
u32 qctx=bool_post17_qctx_13(g_p1_o,cs,pd);
u32 cw18=bool_snap0_13_10002000(w18);
u32 cw17_0=bool_snap0_13_00002000(w17);
u32 b1=0u;
do{
u32 qd=bool_post17_chk_dual_q_13(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,cw17,cw18);
u32 px0=bool_pre18_chk_14(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_14(g_p1_o,csx0,px0,cw17);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b15(mx0,xx0,cw17,cw18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_00002000(cw17);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_10002000(cw18);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b11(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_11(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_11(g_p1_o,cs,w17);
u32 cw18=bool_snap0_11_00000800(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_11(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_11(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_12(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_12(g_p1_o,csx0,px0,w17);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b13(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000800(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b10(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_10(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_10(g_p1_o,cs,w17);
u32 cw18=bool_snap0_10_80084400(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_10(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b11(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_80084400(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b9(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_9(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_9(g_p1_o,cs,w17);
u32 cw18=bool_snap0_9_00000200(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_9(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b10(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000200(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b8(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_7(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_8(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_8(g_p1_o,cs,w17);
u32 cw18=bool_snap0_8_20100100(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_8(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b9(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_20100100(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b7(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_6(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_7(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_7(g_p1_o,cs,w17);
u32 cw18=bool_snap0_7_00000080(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_7(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b8(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000080(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b6(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_5(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_6(g_p1_o,cs);
u32 qctx=bool_post17_qctx_6(g_p1_o,cs,pd);
u32 cw18=bool_snap0_6_00811040(w18);
u32 cw17_0=bool_snap0_6_08200040(w17);
u32 b1=0u;
do{
u32 qd=bool_post17_chk_dual_q_6(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b7(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_08200040(cw17);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00811040(cw18);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b5(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if(bool_eq4_1(g_p1_p18_lo))g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_4(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_5(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_5(g_p1_o,cs,w17);
u32 cw18=bool_snap0_5_00000020(w18);
u32 br=0u;
do{
u32 q0=bool_post17_chk1_p18_5(g_p1_o,cs,pd,p18ctx);
if((q0>>8u)&1u){
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b6(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000020(cw18);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b3(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_2(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_3(g_p1_o,cs);
u32 qctx=bool_post17_qctx_3(g_p1_o,cs,pd);
u32 cw18=bool_snap0_3_00000008(w18);
u32 cw17_0=bool_snap0_3_c4100028(w17);
u32 b1=0u;
do{
u32 qd=bool_post17_chk_dual_q_3(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if(bool_eq4_1(g_p1_ex1_lo))g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_3(g_p1_o,cm,cx,cw17,cw18);
u32 px0=bool_pre18_chk_4(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_4(g_p1_o,csx0,px0,cw17);
if((qx0>>8u)&1u){
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b5(mx0,xx0,cw17,cw18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_c4100028(cw17);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000008(cw18);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b2(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if(bool_eq4_1(g_p1_p17_lo))g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_1(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_2(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_2(g_p1_o,cs,p0);
u32 cw17=bool_snap0_2_00000004(w17);
u32 br=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b3(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000004(cw17);
br=bool_bit_flip1(br);
}while(br);
}
LOCAL_NOINLINE void dfs_L_b1(u32 cm_in,u32 cx_in,u32 w17,u32 w18){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_0(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_1(g_p1_o,cs);
u32 qctx=bool_post17_qctx_1(g_p1_o,cs,pd);
u32 cw18=bool_snap0_1_00000002(w18);
u32 cw17_0=bool_snap0_1_00000002(w17);
u32 b1=0u;
do{
u32 qd=bool_post17_chk_dual_q_1(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b2(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000002(cw17);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000002(cw18);
b1=bool_bit_flip1(b1);
}while(b1);
}
LOCAL_NOINLINE void dfs_L_b0(u32 cs_in,u32 w17,u32 w18){
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=cs_in;
u32 pd=bool_pre18_chk_dual_0(g_p1_o,cs);
u32 qctx=bool_post17_qctx_0(g_p1_o,cs,pd);
u32 cw18=bool_snap0_0_00200015(w18);
u32 cw17_0=bool_snap0_0_10000001(w17);
u32 b1=0u;
do{
u32 qd=bool_post17_chk_dual_q_0(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do{
if((qd>>16u)&1u){
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b1(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_10000001(cw17);
b0=bool_bit_flip1(b0);
}while(b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00200015(cw18);
b1=bool_bit_flip1(b1);
}while(b1);
}
ALWAYS_INLINE void bool_eval_outer_r44(void){
u32 A20=g_pp_A_top,E20=g_pp_E_top;
u32 KW20L=g_pp_KW_topL,KW20R=g_pp_KW_topR,KW19L=g_pp_KW_m1L,KW19R=g_pp_KW_m1R;
u32 K18R=g_pp_K_m2R,K17R=g_pp_KW_m3R,DW8P16=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;
u32 A19=g_in_A19|RING_APM|CG25_VAL_U0;
u32 AL18=g_in_db|CORE_A1_19,AR18=g_in_db|CORE_A2_19;
u32 EL19=g_in_gb|(CORE_E1_20|CG25_VAL_U2),ER19=g_in_gb|(CORE_E2_20|CG25_VAL_U2);
u32 EL18=g_in_hb|CORE_E1_19,ER18=g_in_hb;
u32 ER17=g_in_ER17|CG25_MASK_U4,EL17=bool_el17_from_er17(ER17);
u32 AL17=g_in_AL17,AR17=AL17^B31_DK;
u32 a20s=A20-bool_S0_64(A19);
u32 xL18_17=AL18^AL17,xR18_17=xL18_17^(CORE_M_A19^B31_DK);
u32 x19_18L=A19^AL18,x19_18R=x19_18L^CORE_M_A19;
u32 T1_20_L=a20s-((x19_18L&xL18_17)^AL18);
u32 T1_20_R=a20s-((x19_18R&xR18_17)^AR18);
u32 AL16=E20-T1_20_L,AR16=E20-T1_20_R;
u32 s1e19L=bool_S1_64(EL19),s1e19R=s1e19L^S1_ME20;
u32 e18_17L=EL18^EL17,e18_17R=e18_17L^(CORE_M_E19^0x80000200u);
u32 EL16=T1_20_L-s1e19L-(EL17^(EL19&e18_17L))-KW20L;
u32 ER16=T1_20_R-s1e19R-(ER17^(ER19&e18_17R))-KW20R;
u32 xL17_16=AL17^AL16,xR17_16=AR17^AR16;
u32 s0a18L=bool_S0_64(AL18),s0a18R=s0a18L^S0_MA19;
u32 T1_19_L=A19-(s0a18L+((xL18_17&xL17_16)^AL17));
u32 T1_19_R=A19-(s0a18R+((xR18_17&xR17_16)^AR17));
u32 AL15=EL19-T1_19_L,AR15=ER19-T1_19_R;
u32 s1e18L=bool_S1_64(EL18),s1e18R=s1e18L^S1_ME19;
u32 EL15=T1_19_L-s1e18L-CH(EL18,EL17,EL16)-KW19L;
u32 ER15=T1_19_R-s1e18R-CH(ER18,ER17,ER16)-KW19R;
u32 xL16_15=AL16^AL15,xR16_15=AR16^AR15;
u32 s0a17L=bool_S0_64(AL17),s0a17R=s0a17L^S0_DK;
u32 T1_18_L=AL18-(s0a17L+((xL17_16&xL16_15)^AL16));
u32 T1_18_R=AR18-(s0a17R+((xR17_16&xR16_15)^AR16));
u32 AL14=EL18-T1_18_L,AR14=ER18-T1_18_R;
u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;
u32 T1_17_L=AL17-(bool_S0_64(AL16)+((xL16_15&xL15_14)^AL15));
u32 T1_17_R=AR17-(bool_S0_64(AR16)+((xR16_15&xR15_14)^AR15));
u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;
u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 T1_16_L=AL16-(bool_S0_64(AL15)+((xL15_14&xL14_13)^AL14));
u32 T1_16_R=AR16-(bool_S0_64(AR15)+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;
u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));
u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));
u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;
(void)K18R;(void)K17R;
u32 T1_12_Lb=AL12-bool_S0_64(AL11),T1_12_Rb=AR12-bool_S0_64(AR11);
u32 CE12_Lb_nk=T1_16_L-bool_S1_64(EL15);
u32 CE12_Rb_nk=T1_16_R-bool_S1_64(ER15);
g_out_AL12=AL12;g_out_AR12=AR12;
g_out_T1_16_L=T1_16_L;g_out_T1_16_R=T1_16_R;
g_out_T1_15_L=T1_15_L;g_out_T1_15_R=T1_15_R;
g_out_T1_12_Lb=T1_12_Lb;g_out_T1_12_Rb=T1_12_Rb;
g_out_CE12_Lb=CE12_Lb_nk-SHA256_K_16;g_out_CE12_Rb=CE12_Rb_nk-SHA256_K_16;
u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));
u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));
u32 s1_er17=bool_S1_64(ER17);
u32 cEL14=T1_18_L-SHA256_K_18-bool_s1_el17_from_er17(s1_er17)-CH(EL17,EL16,EL15);
u32 cER14=T1_18_R-g_pp_K_m2R-s1_er17-CH(ER17,ER16,ER15);
g_p1_o.cEL14=cEL14;g_p1_o.cER14=cER14;
g_p1_o.cAL10=cEL14-T1_14_L;g_p1_o.cAR10=cER14-T1_14_R;
g_p1_o.EL13_cL=T1_17_L-SHA256_K_17-bool_S1_64(EL16)-(EL16&EL15);
g_p1_o.EL13_cR=T1_17_R-g_pp_KW_m3R-bool_S1_64(ER16)-(ER16&ER15);
g_p1_o.ne16L=~EL16;g_p1_o.ne16R=~ER16;
g_p1_o.bA9L=bool_S0_64(AL12)+(AL12&AL11)-AL13;
g_p1_o.bA9R=bool_S0_64(AR12)+(AR12&AR11)-AR13;
g_p1_o.a1211xL=xL12_11;g_p1_o.a1211xR=xR12_11;
g_p1_o.AL11=AL11;g_p1_o.AR11=AR11;g_p1_o.EL15=EL15;g_p1_o.ER15=ER15;
g_p1_o.rhs17=DW8P16-(CE12_Rb_nk-CE12_Lb_nk)+(T1_12_Rb-T1_12_Lb);
}
LOCAL_NOINLINE void phase1_eval_outer(void){
bool_eval_outer_r44();
dfs_L_b0(P1_CS_INIT_V3,0x04909580u,g_pp_w_m2_wit);
}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p17_hi >= P1_SUB_CAP_P17_HI || \
g_win_p18_hi>=P1_SUB_CAP_P18_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq17>=P1_SUB_CAP_EQ17||g_win_f13_p>=P1_SUB_CAP_F13_P||\
g_win_f13_ex>=P1_SUB_CAP_F13_EX||g_p1_n_f16>=P1_CAP_F16||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){
g_p1_q_lo=1u;g_p1_p17_lo=1u;g_p1_p18_lo=1u;g_p1_ex1_lo=1u;
g_win_q_hi=0ULL;g_win_p17_hi=0ULL;g_win_p18_hi=0ULL;g_win_ex1_hi=0ULL;
g_win_eq17=0ULL;g_win_f13_p=0ULL;g_win_f13_ex=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();
g_p1_q_hi=0u;g_p1_p17_hi=0u;g_p1_p18_hi=0u;g_p1_ex1_hi=0u;
bool_unpack_r44_outer_0();phase1_eval_outer();
bool_unpack_r44_outer_1();phase1_eval_outer();
bool_unpack_r44_outer_2();phase1_eval_outer();
bool_unpack_r44_outer_3();phase1_eval_outer();
bool_unpack_r44_outer_4();phase1_eval_outer();
bool_unpack_r44_outer_5();phase1_eval_outer();
bool_unpack_r44_outer_6();phase1_eval_outer();
bool_unpack_r44_outer_7();phase1_eval_outer();
bool_unpack_r44_outer_8();phase1_eval_outer();
g_win_q_hi+=(u64)g_p1_q_hi;
g_win_p17_hi+=(u64)g_p1_p17_hi;
g_win_p18_hi+=(u64)g_p1_p18_hi;
g_win_ex1_hi+=(u64)g_p1_ex1_hi;
}
}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){
g_p1_n_f16=0ULL;g_p1_win_done=0u;
g_win_n_eq14=0ULL;g_win_n_r13=0ULL;g_win_n_r12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_f9=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f16>=P1_CAP_F16||g_p1_win_done)break;
phase1_run_subwindow();
}
return g_p1_win_done;
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_w2=P1_G_WIN_W2,lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;
u64 w2=0ULL,w1=0ULL,w0=0ULL;
while(w2<lim_w2||(w2==lim_w2&&(w1<lim_hi||(w1==lim_hi&&w0<lim_lo)))){
if(phase1_run_window())return 1u;
w0++;
if(w0==0ULL){w1++;if(w1==0ULL)w2++;}
}
return(g_ncores>0u)?1u:0u;
}
ALWAYS_INLINE u32 bool_w8_lo22(u32 a0,u32 a1_c,u32 e0_draw,u32 m01_b,u32 m01_x,u32 e4_xor_e5,u32 cv5,u32 tgt4){
u32 e0=a0+e0_draw,m22=0x3FFFFFu;
u32 w1=((a1_c&m22)-(S0(a0)&m22)-((m01_b^(m01_x&a0))&m22)-(S1(e0)&m22)-((cv5^(e0&e4_xor_e5))&m22))&m22;
return((((w1>>7u)^(w1>>18u)^(w1>>3u))&0xFu)==(tgt4&0xFu))?1u:0u;}
ALWAYS_INLINE u32 bool_w8_hi32(u32 a0,u32 a1_c,u32 e0_draw,u32 m01_b,u32 m01_x,u32 e4_xor_e5,u32 cv5,u32 tgt32){
u32 e0=a0+e0_draw;
u32 w1=(a1_c-S0(a0))-(m01_b^(m01_x&a0))-S1(e0)-(cv5^(e0&e4_xor_e5));
return(s0(w1)==tgt32)?1u:0u;}
ALWAYS_INLINE u32 bool_popcnt64(u64 x){
u64 c=(x&0x5555555555555555ULL)+((x>>1u)&0x5555555555555555ULL);
c=(c&0x3333333333333333ULL)+((c>>2u)&0x3333333333333333ULL);
c=(c&0x0F0F0F0F0F0F0F0FULL)+((c>>4u)&0x0F0F0F0F0F0F0F0FULL);
c=(c&0x00FF00FF00FF00FFULL)+((c>>8u)&0x00FF00FF00FF00FFULL);
c=(c&0x0000FFFF0000FFFFULL)+((c>>16u)&0x0000FFFF0000FFFFULL);
return(u32)((c+(c>>32u))&0x7Fu);}
ALWAYS_INLINE u32 bool_w8_inc10_1f(u32 x){
u32 c=(x>>1u)&1u,fl=2u|(c<<2u);
c&=(x>>2u)&1u;fl|=c<<3u;c&=(x>>3u)&1u;fl|=c<<4u;c&=(x>>4u)&1u;fl|=c<<5u;
c&=(x>>5u)&1u;fl|=c<<6u;c&=(x>>6u)&1u;fl|=c<<7u;c&=(x>>7u)&1u;fl|=c<<8u;
c&=(x>>8u)&1u;fl|=c<<9u;return fl;}
ALWAYS_INLINE u32 bool_w8_dec10_5f(u32 x){
u32 b=((x>>5u)&1u)^1u,fl=32u|(b<<6u);
b&=((x>>6u)&1u)^1u;fl|=b<<7u;b&=((x>>7u)&1u)^1u;fl|=b<<8u;
b&=((x>>8u)&1u)^1u;fl|=b<<9u;return fl;}
ALWAYS_INLINE u32 bool_w8_eq4_arm(u32 sv,u32 cv,u32 c2,u32 g3,u32 p3,u32 t4){
u32 s2=(sv>>2u)&1u,k2=(cv>>1u)&1u,c3=(s2&k2)|((s2^k2)&c2);
u32 rlo=((sv>>3u)&0xFFu)+((cv>>2u)&0xFFu)+c3,wlo=rlo&0xFFu,c=(rlo>>8u)&1u;
c=g3|(p3&c);
u32 ga=((sv>>14u)&0xFu)&((cv>>13u)&0xFu),pa=((sv>>14u)&0xFu)^((cv>>13u)&0xFu);
c=(ga&1u)|((pa&1u)&c);c=((ga>>1u)&1u)|(((pa>>1u)&1u)&c);c=((ga>>2u)&1u)|(((pa>>2u)&1u)&c);
u32 c18=((ga>>3u)&1u)|(((pa>>3u)&1u)&c);
u32 ws=(sv>>18u)&0xFu,wk=(cv>>17u)&0xFu,wp=ws^wk,wg=ws&wk;
u32 c19=(wg&1u)|((wp&1u)&c18),c20=((wg>>1u)&1u)|(((wp>>1u)&1u)&c19),c21=((wg>>2u)&1u)|(((wp>>2u)&1u)&c20);
u32 whi=wp^((c18)|(c19<<1u)|(c20<<2u)|(c21<<3u));
return(((wlo>>4u)^whi^wlo)&0xFu)==t4?1u:0u;}
ALWAYS_INLINE u32 bool_w8_s45_pair(u32 b22,u32 s0a,u32 s1a,u32 s0b,u32 s1b,u32 t4,u32 x0i,u32 g0i,u32 x1i,u32 g1i,u32 *o_b){
u32 n0a=(~s0a)&0x3FFFFFu,n1a=(~s1a)&0x3FFFFFu,n0b=(~s0b)&0x3FFFFFu,n1b=(~s1b)&0x3FFFFFu;
u32 x0p=(b22^n0a)&0x20001Cu,g0p=(b22&n0a)&0x00001Cu;
u32 x1p=(b22^n1a)&0x07F062u,g1p=(b22&n1a)&0x07F062u;
u32 x0=x0i|x0p,g0=g0i|g0p,x1=x1i|x1p,g1=g1i|g1p;
u32 t0a=n1a&0x38001Du,t1a=n0a&0x07FFE2u;
u32 sva=((x0^t0a)&0x3FFFFEu)|(x1^t1a);
u32 cva=((g0|(t0a&x0))|(g1|(t1a&x1)))&0x1FFFFFu;
u32 x0b=(x0i&0x180000u)|x0p,g0b=(g0i&0x180000u)|g0p;
u32 x1b=(x1i&0x000380u)|(x1p&0x00C000u),g1b=(g1i&0x000380u)|(g1p&0x00C000u);
u32 x2=(b22^n0b)&0x070060u,g2=(b22&n0b)&0x070060u,t2b=n1b&0x070060u;
u32 t0b=n1b&0x38001Cu,t1b=n0b&0x00C380u;
u32 svb=(sva&0x003C03u)|(x0b^t0b)|(x1b^t1b)|(x2^t2b);
u32 cvb=((cva&0x003C03u)|(g0b|(t0b&x0b))|(g1b|(t1b&x1b))|(g2|(t2b&x2)))&0x1FFFFFu;
u32 c2=((sva>>1u)|cva)&1u;
u32 g_sh=((sva>>11u)&7u)&((cva>>10u)&7u),p_sh=((sva>>11u)&7u)^((cva>>10u)&7u);
u32 g12=((g_sh>>1u)&1u)|(((p_sh>>1u)&1u)&(g_sh&1u)),p12=(p_sh&1u)&((p_sh>>1u)&1u);
u32 g3=((g_sh>>2u)&1u)|(((p_sh>>2u)&1u)&g12),p3=p12&((p_sh>>2u)&1u);
*o_b=bool_w8_eq4_arm(svb,cvb,c2,g3,p3,t4);
return bool_w8_eq4_arm(sva,cva,c2,g3,p3,t4);}
ALWAYS_INLINE u64 bool_w8_gray4_pack(u32 a22,u32 ah0,u32 e22,u32 edh,u32 c22,u32 b22,u32 t4,u32 s0_17,u32 s1_17,u32 k0,u32 k1,u32 k2,u32 k3){
u32 fa1=bool_w8_inc10_1f(ah0),ah1=ah0^fa1,fa2=bool_w8_dec10_5f(ah0),fa3=bool_w8_dec10_5f(ah1);
u32 eh0=(ah0+edh+c22)&0x3FFu;
u32 fe1=bool_w8_inc10_1f(eh0),eh1=eh0^fe1,fe2=bool_w8_dec10_5f(eh0),fe3=bool_w8_dec10_5f(eh1);
u32 am5=(a22>>17u)&0x1Fu,em5=(e22>>17u)&0x1Fu;
u32 s0_0=(s0_17^((am5<<15u)|(am5<<4u))^(ah0^(ah0<<9u)^((ah0&3u)<<20u)))&0x3FFFFFu;
u32 s1_0=(s1_17^((em5<<11u)|(em5<<6u))^((eh0<<16u)^(eh0<<11u)^(eh0>>3u)))&0x3FFFFFu;
u32 s0_1=s0_0^((fa1^(fa1<<9u)^((fa1&3u)<<20u))&0x3FFFFFu);
u32 s0_2=s0_0^((fa2^(fa2<<9u))&0x3FFFFFu),s0_3=s0_1^((fa3^(fa3<<9u))&0x3FFFFFu);
u32 s1_1=s1_0^(((fe1<<16u)^(fe1<<11u)^(fe1>>3u))&0x3FFFFFu);
u32 s1_2=s1_0^(((fe2<<16u)^(fe2<<11u)^(fe2>>3u))&0x3FFFFFu),s1_3=s1_1^(((fe3<<16u)^(fe3<<11u)^(fe3>>3u))&0x3FFFFFu);
u32 n0i=(~s0_0)&0x180001u,n1i=(~s1_0)&0x000F80u;
u32 x0i=(b22^n0i)&0x180001u,g0i=(b22&n0i)&0x180001u,x1i=(b22^n1i)&0x000F80u,g1i=(b22&n1i)&0x000F80u;
u32 o2=0u,o3=0u;
u32 o0=bool_w8_s45_pair(b22,s0_0,s1_0,s0_2,s1_2,t4,x0i,g0i,x1i,g1i,&o2);
u32 o1=bool_w8_s45_pair(b22,s0_1,s1_1,s0_3,s1_3,t4,x0i,g0i,x1i,g1i,&o3);
return(((u64)o0)<<k0)|(((u64)o1)<<k1)|(((u64)o3)<<k2)|(((u64)o2)<<k3);}
ALWAYS_INLINE u64 bool_w8_s23_pair(u32 am0,u32 e17,u32 e0d,u32 edh,u32 ec17,u32 a1c,u32 mb,u32 mx,u32 ex,u32 c5,u32 b17,u32 uc17,u32 bc17,u32 t4,u32 s0_17,u32 s1_17,u32 k00,u32 k01,u32 k02,u32 k03,u32 k10,u32 k11,u32 k12,u32 k13){
u32 a0_17=(am0>>17u)&1u,ed_17=(e0d>>17u)&1u,es=a0_17+ed_17+ec17,e17b=(es&1u)<<17u,ec18=(es>>1u)&1u;
u32 m17=((mb^(mx&am0))>>17u)&1u,h17=((c5^(ex&(e17|e17b)))>>17u)&1u;
u32 us=((a1c>>17u)&1u)-m17-uc17,u17b=us&1u,uc18=(us>>1u)&1u;
u32 bs=u17b-h17-bc17,b17v=((bs&1u)<<17u),bc18=(bs>>1u)&1u;
u32 e18=e17|e17b,b18=b17|b17v;
u32 am1=am0-0x40000u;
u32 a18=(am0>>18u)&1u,d18=(e0d>>18u)&1u,pe18=d18^ec18,e18_0=pe18^a18,e18_1=e18_0^1u;
u32 de_a=d18&ec18,de_o=d18|ec18,ec19_0=de_a|(a18&de_o),ec19_1=de_a|((a18^1u)&de_o);
u32 mx18=(mx>>18u)&1u,m18_0=((mb>>18u)&1u)^(mx18&a18),m18_1=m18_0^mx18;
u32 ex18=(ex>>18u)&1u,h18_0=((c5>>18u)&1u)^(ex18&e18_0),h18_1=h18_0^ex18;
u32 ac18=(a1c>>18u)&1u,ac18n=ac18^1u,ua_n=ac18n&uc18,ua_o=ac18n|uc18,pu_c=ac18^uc18;
u32 u18_0=pu_c^m18_0,u18_1=u18_0^mx18,uc19_0=ua_n|(m18_0&ua_o),uc19_1=ua_n|(m18_1&ua_o);
u32 pb0=u18_0^h18_0,b18_0=pb0^bc18,bc19_0=((u18_0^1u)&h18_0)|((pb0^1u)&bc18);
u32 pb1=u18_1^h18_1,b18_1=pb1^bc18,bc19_1=((u18_1^1u)&h18_1)|((pb1^1u)&bc18);
u32 e_m0=(am0&0x380000u)+(e0d&0x380000u)+(ec19_0<<19u),c22_0=(e_m0>>22u)&1u,e22_0=e18|(e18_0<<18u)|(e_m0&0x380000u);
u32 m_m0=(mb^(mx&am0))&0x380000u,h_m0=(c5^(ex&e22_0))&0x380000u,u_m0=(a1c&0x380000u)-m_m0-(uc19_0<<19u);
u32 b22_0=b18|(b18_0<<18u)|((u_m0-h_m0-(bc19_0<<19u))&0x380000u);
u32 e_m1=(am1&0x380000u)+(e0d&0x380000u)+(ec19_1<<19u),c22_1=(e_m1>>22u)&1u,e22_1=e18|(e18_1<<18u)|(e_m1&0x380000u);
u32 m_m1=(mb^(mx&am1))&0x380000u,h_m1=(c5^(ex&e22_1))&0x380000u,u_m1=(a1c&0x380000u)-m_m1-(uc19_1<<19u);
u32 b22_1=b18|(b18_1<<18u)|((u_m1-h_m1-(bc19_1<<19u))&0x380000u);
u64 r=bool_w8_gray4_pack(am0&0x3FFFFFu,(am0>>22u)&0x3FFu,e22_0,edh,c22_0,b22_0,t4,s0_17,s1_17,k00,k01,k02,k03);
return r|bool_w8_gray4_pack(am1&0x3FFFFFu,(am1>>22u)&0x3FFu,e22_1,edh,c22_1,b22_1,t4,s0_17,s1_17,k10,k11,k12,k13);}
ALWAYS_INLINE u64 bool_w8_s01_pair64(u32 aq0,u32 e0d,u32 edh,u32 e0_lo2,u32 e0_c2,u32 a1c,u32 mb,u32 mx,u32 ex,u32 c5,u32 b_lo2,u32 uc2,u32 bc2,u32 t4,
u32 a0k00,u32 a0k01,u32 a0k02,u32 a0k03,u32 a0k10,u32 a0k11,u32 a0k12,u32 a0k13,u32 a0k20,u32 a0k21,u32 a0k22,u32 a0k23,u32 a0k30,u32 a0k31,u32 a0k32,u32 a0k33,
u32 a1k00,u32 a1k01,u32 a1k02,u32 a1k03,u32 a1k10,u32 a1k11,u32 a1k12,u32 a1k13,u32 a1k20,u32 a1k21,u32 a1k22,u32 a1k23,u32 a1k30,u32 a1k31,u32 a1k32,u32 a1k33){
u32 e_2_5=(aq0&0x3Cu)+(e0d&0x3Cu)+(e0_c2<<2u),ec6=(e_2_5>>6u)&1u,e6=e0_lo2|(e_2_5&0x3Cu);
u32 m6=(mb^(mx&aq0))&0x3Cu,h6=(c5^(ex&e6))&0x3Cu;
u32 u6r=(a1c&0x3Cu)-m6-(uc2<<2u),uc6=(u6r>>6u)&1u;
u32 b6r=(u6r&0x3Cu)-h6-(bc2<<2u),bc6=(b6r>>6u)&1u,b6=b_lo2|(b6r&0x3Cu);
u32 aq1=aq0+64u;
u32 eh0=(aq0&0x1FFC0u)+(e0d&0x1FFC0u)+(ec6<<6u),ec17_0=(eh0>>17u)&1u,e17_0=e6|(eh0&0x1FFC0u);
u32 s0_0=(((aq0&0x1FFFFu)>>2u)^((aq0&0x1FFFFu)>>13u)^((aq0&0x1FFFFu)<<19u)^((aq0&0x1FFFFu)<<10u))&0x3FFFFFu;
u32 s1_0=((e17_0>>6u)^(e17_0>>11u)^(e17_0<<7u)^(e17_0<<21u))&0x3FFFFFu;
u32 mh0=(mb^(mx&aq0))&0x1FFC0u,hh0=(c5^(ex&e17_0))&0x1FFC0u;
u32 uh0=(a1c&0x1FFC0u)-mh0-(uc6<<6u),uc17_0=(uh0>>17u)&1u;
u32 bh0=(uh0&0x1FFC0u)-hh0-(bc6<<6u),bc17_0=(bh0>>17u)&1u,b17_0=b6|(bh0&0x1FFC0u);
u32 ap0=aq0+0x20000u;
u64 r=bool_w8_s23_pair(aq0,e17_0,e0d,edh,ec17_0,a1c,mb,mx,ex,c5,b17_0,uc17_0,bc17_0,t4,s0_0,s1_0,a0k00,a0k01,a0k02,a0k03,a0k20,a0k21,a0k22,a0k23);
r|=bool_w8_s23_pair(ap0,e17_0,e0d,edh,ec17_0,a1c,mb,mx,ex,c5,b17_0,uc17_0,bc17_0,t4,s0_0,s1_0,a0k10,a0k11,a0k12,a0k13,a0k30,a0k31,a0k32,a0k33);
u32 eh1=(aq1&0x1FFC0u)+(e0d&0x1FFC0u)+(ec6<<6u),ec17_1=(eh1>>17u)&1u,e17_1=e6|(eh1&0x1FFC0u);
u32 s0_1=(((aq1&0x1FFFFu)>>2u)^((aq1&0x1FFFFu)>>13u)^((aq1&0x1FFFFu)<<19u)^((aq1&0x1FFFFu)<<10u))&0x3FFFFFu;
u32 s1_1=((e17_1>>6u)^(e17_1>>11u)^(e17_1<<7u)^(e17_1<<21u))&0x3FFFFFu;
u32 mh1=(mb^(mx&aq1))&0x1FFC0u,hh1=(c5^(ex&e17_1))&0x1FFC0u;
u32 uh1=(a1c&0x1FFC0u)-mh1-(uc6<<6u),uc17_1=(uh1>>17u)&1u;
u32 bh1=(uh1&0x1FFC0u)-hh1-(bc6<<6u),bc17_1=(bh1>>17u)&1u,b17_1=b6|(bh1&0x1FFC0u);
u32 ap1=aq1+0x20000u;
r|=bool_w8_s23_pair(aq1,e17_1,e0d,edh,ec17_1,a1c,mb,mx,ex,c5,b17_1,uc17_1,bc17_1,t4,s0_1,s1_1,a1k00,a1k01,a1k02,a1k03,a1k20,a1k21,a1k22,a1k23);
r|=bool_w8_s23_pair(ap1,e17_1,e0d,edh,ec17_1,a1c,mb,mx,ex,c5,b17_1,uc17_1,bc17_1,t4,s0_1,s1_1,a1k10,a1k11,a1k12,a1k13,a1k30,a1k31,a1k32,a1k33);
return r;}
ALWAYS_INLINE u64 bool_chk_r44_w8_64_lo22(u32 a0w,u32 a1c,u32 e0d,u32 mb,u32 mx,u32 ex,u32 c5,u32 c0w,u32 bw,u32 b0,u32 b1,u32 b2,u32 b3,u32 b4,u32 b5){
(void)bw;(void)b0;(void)b1;(void)b2;(void)b3;(void)b4;(void)b5;
u32 edh=(e0d>>22u)&0x3FFu,t4_0=c0w&0xFu,t4_1=(c0w-4u)&0xFu;
u32 a0_10=a0w+4u;
u32 e0_raw=(a0w&3u)+(e0d&3u),e0_lo2=e0_raw&3u,e0_c2=(e0_raw>>2u)&1u;
u32 m_lo2=(mb^(mx&a0w))&3u,h_lo2=(c5^(ex&e0_lo2))&3u;
u32 u_raw=(a1c&3u)-m_lo2,uc2=(u_raw>>2u)&1u;
u32 b_raw=(u_raw&3u)-h_lo2,bc2=(b_raw>>2u)&1u,b_lo2=b_raw&3u;
u64 r=bool_w8_s01_pair64(a0w,e0d,edh,e0_lo2,e0_c2,a1c,mb,mx,ex,c5,b_lo2,uc2,bc2,t4_0,
0u,31u,32u,63u,7u,24u,39u,56u,15u,16u,47u,48u,8u,23u,40u,55u,
3u,28u,35u,60u,4u,27u,36u,59u,12u,19u,44u,51u,11u,20u,43u,52u);
r|=bool_w8_s01_pair64(a0_10,e0d,edh,e0_lo2,e0_c2,a1c,mb,mx,ex,c5,b_lo2,uc2,bc2,t4_1,
1u,30u,33u,62u,6u,25u,38u,57u,14u,17u,46u,49u,9u,22u,41u,54u,
2u,29u,34u,61u,5u,26u,37u,58u,13u,18u,45u,50u,10u,21u,42u,53u);
return r;}
ALWAYS_INLINE u64 bool_chk_r44_w8_64_hi(u64 k22,u32 a0w,u32 a1c,u32 e0d,u32 mb,u32 mx,u32 ex,u32 c5,u32 c0w,u32 bw,u32 b0,u32 b1,u32 b2,u32 b3,u32 b4,u32 b5){
u32 a0b=a0w+bw,c0b=c0w-bw,cur=bw;u64 hm=0ULL;
for(u32 k=0u;k<64u;k++){
if(k){u32 x=k&(0u-k);cur^=(x&1u)?b0:(x&2u)?b1:(x&4u)?b2:(x&8u)?b3:(x&16u)?b4:b5;}
u32 ok=((k22&1ULL)&&bool_w8_hi32(a0b-cur,a1c,e0d,mb,mx,ex,c5,c0b+cur))?1u:0u;
k22>>=1u;hm=(hm>>1u)|((u64)ok<<63u);}
return hm;}
LOCAL_NOINLINE u32 confirm_candidate_r44(blk16_t b0,state8_t cv1,u32 ci,u32 w8i){w8i^=(w8i>>1u);
if(ci>=g_ncores)return 0u;
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];
u32 se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml,mr;
#define R44_BACK_STEP(rk, kval, tgt) do { \
u32 t2=S0(sa)+MAJ(sa,sb,sc);\
u32 t1=(tgt)-t2;\
u32 wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);\
ml.w[(rk)]=wr;mr.w[(rk)]=wr;\
sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));\
}while(0)
u32 w8_k=R44_W8_WIT;if(w8i&1u)w8_k^=g_pp_w8_b0;if(w8i&2u)w8_k^=g_pp_w8_b1;if(w8i&4u)w8_k^=g_pp_w8_b2;if(w8i&8u)w8_k^=g_pp_w8_b3;if(w8i&16u)w8_k^=g_pp_w8_b4;if(w8i&32u)w8_k^=g_pp_w8_b5;
u32 a0_eff=g_c_A0[ci].v+(R44_W8_WIT-w8_k);
R44_BACK_STEP(0,SHA256_K_0,a0_eff);
R44_BACK_STEP(1,SHA256_K_1,g_c_A1[ci].v);
R44_BACK_STEP(2,SHA256_K_2,g_c_A2[ci].v);
R44_BACK_STEP(3,SHA256_K_3,g_c_A3[ci].v);
R44_BACK_STEP(4,SHA256_K_4,g_c_A4[ci].v);
R44_BACK_STEP(5,SHA256_K_5,g_c_A5[ci].v);
R44_BACK_STEP(6,SHA256_K_6,g_c_A6[ci].v);
R44_BACK_STEP(7,SHA256_K_7,g_c_A7[ci].v);
#undef R44_BACK_STEP
ml.w[8]=w8_k;mr.w[8]=w8_k+R44_DW8;
ml.w[9]=g_c_WL_9[ci].v;mr.w[9]=ml.w[9]+g_c_DW9[ci].v;
ml.w[10]=g_c_WL_10[ci].v;mr.w[10]=ml.w[10]+g_c_DW10[ci].v;
ml.w[11]=g_c_WL_11[ci].v;mr.w[11]=ml.w[11]+g_c_DW11[ci].v;
ml.w[12]=g_c_WL_12[ci].v;mr.w[12]=ml.w[12]+g_c_DW12[ci].v;
u32 dw13_k=B31_DK-ds1_add(g_c_W18[ci].v,R44_DW18);
ml.w[13]=g_c_WL_13[ci].v;mr.w[13]=ml.w[13]+dw13_k;
ml.w[14]=g_c_WL_14[ci].v;mr.w[14]=ml.w[14]+R44_DW14;
ml.w[15]=g_c_WL_15[ci].v;mr.w[15]=ml.w[15]+R44_DW15;
u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];
if(w16!=g_c_W16[ci].v)return 0u;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];
if(w17!=g_c_W17[ci].v)return 0u;
u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2];
if(w18!=g_c_W18[ci].v)return 0u;
u32 w19=s1(w17)+ml.w[12]+s0(ml.w[4])+ml.w[3];
u32 dw19_k=w19^R44_W19_L;
if((dw19_k&~R44_K6_SUP)!=0u)return 0u;
if((((dw19_k>>4u)^(dw19_k>>23u))&1u)!=0u)return 0u;
if((((dw19_k>>2u)^(dw19_k>>21u))&1u)!=0u)return 0u;
if((((dw19_k>>2u)^(dw19_k>>30u))&1u)!=0u)return 0u;
u32 t1_19v=g_c_L19_7[ci].v+S1(g_c_L19_4[ci].v)+CH(g_c_L19_4[ci].v,g_c_L19_5[ci].v,g_c_L19_6[ci].v)+SHA256_K_19+w19;
u32 a19_v=t1_19v+S0(g_c_L19_0[ci].v)+MAJ(g_c_L19_0[ci].v,g_c_L19_1[ci].v,g_c_L19_2[ci].v);
u32 e19_v=g_c_L19_3[ci].v+t1_19v;
u32 t1_20v=g_c_L19_6[ci].v+S1(e19_v)+CH(e19_v,g_c_L19_4[ci].v,g_c_L19_5[ci].v)+SHA256_K_20;
u32 ca_v=t1_20v+S0(a19_v)+MAJ(a19_v,g_c_L19_0[ci].v,g_c_L19_1[ci].v);
u32 ce_v=g_c_L19_2[ci].v+t1_20v;
u32 w20=s1(w18)+ml.w[13]+s0(ml.w[5])+ml.w[4];
if(ds0_add(w20,B31_DK)!=(0u-R44_DW19)||ds1_add(w20,B31_DK)!=(0u-R44_DW15))return 0u;
if(((ca_v+w20)&CORE_XA)!=RING_APM||((ce_v+w20)&CORE_ME4)!=CORE_VE4)return 0u;
if(g_win_n_g1>=R44_CAP_G1)return 0u;
g_win_n_g1++;
state8_t hl=compress44_reg(cv1,ml);
state8_t hr=compress44_reg(cv1,mr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|
(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u)return 0u;
#define OUT_W(i) do { \
store_u32_be(&g_r44_out_m0[4u*(i)],b0.w[(i)]);\
store_u32_be(&g_r44_out_m1[4u*(i)],b0.w[(i)]);\
store_u32_be(&g_r44_out_m0[64u+4u*(i)],ml.w[(i)]);\
store_u32_be(&g_r44_out_m1[64u+4u*(i)],mr.w[(i)]);\
}while(0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);
OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);
OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);
OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r44_found=1u;
return 1u;
}
LOCAL_NOINLINE u32 run_window_r44(void){
u32 lv0=(u32)(g_ncores>0u),lv1=(u32)(g_ncores>1u),lv2=(u32)(g_ncores>2u),lv3=(u32)(g_ncores>3u);
u32 a0_0=g_c_A0[0u].v,a1_0=g_c_A1[0u].v-SHA256_K_1,w16n_0=g_c_W16N[0u].v;
u32 a0_1=g_c_A0[1u].v,a1_1=g_c_A1[1u].v-SHA256_K_1,w16n_1=g_c_W16N[1u].v;
u32 a0_2=g_c_A0[2u].v,a1_2=g_c_A1[2u].v-SHA256_K_1,w16n_2=g_c_W16N[2u].v;
u32 a0_3=g_c_A0[3u].v,a1_3=g_c_A1[3u].v-SHA256_K_1,w16n_3=g_c_W16N[3u].v;
u32 w8w=R44_W8_WIT,wb0=g_pp_w8_b0,wb1=g_pp_w8_b1,wb2=g_pp_w8_b2,wb3=g_pp_w8_b3,wb4=g_pp_w8_b4,wb5=g_pp_w8_b5;
g_win_n_g1=0u;
#define R44_RND_MAJ(w, k) do { \
u32 _t1=h+bool_S1_64(e)+CH(e,f,g)+bool_add_const32_k((w),(k));\
u32 _xn=a^b;\
u32 _t2=bool_S0_64(a)+((_xn&xab)^b);\
xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
}while(0)
for(u32 so=0u;so<R44_SUB_OUT;so++){
for(u32 si=0u;si<R44_SUB_IN;si++){
turboshake128_block_1344();
blk16_t b0;
b0.w[0]=((u32)(g_ts_0));b0.w[1]=((u32)(g_ts_0>>32u));b0.w[2]=((u32)(g_ts_1));b0.w[3]=((u32)(g_ts_1>>32u));
b0.w[4]=((u32)(g_ts_2));b0.w[5]=((u32)(g_ts_2>>32u));b0.w[6]=((u32)(g_ts_3));b0.w[7]=((u32)(g_ts_3>>32u));
b0.w[8]=((u32)(g_ts_4));b0.w[9]=((u32)(g_ts_4>>32u));b0.w[10]=((u32)(g_ts_5));b0.w[11]=((u32)(g_ts_5>>32u));
b0.w[12]=((u32)(g_ts_6));b0.w[13]=((u32)(g_ts_6>>32u));b0.w[14]=((u32)(g_ts_7));
u32 w15_base=((u32)(g_ts_7>>32u));b0.w[15]=w15_base;
u32 a15=SHA256_IV_0,b15=SHA256_IV_1,c15=SHA256_IV_2,d15=SHA256_IV_3;
u32 e15=SHA256_IV_4,f15=SHA256_IV_5,g15=SHA256_IV_6,h15=SHA256_IV_7;
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[0],SHA256_K_0);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[1],SHA256_K_1);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[2],SHA256_K_2);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[3],SHA256_K_3);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[4],SHA256_K_4);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[5],SHA256_K_5);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[6],SHA256_K_6);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[7],SHA256_K_7);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[8],SHA256_K_8);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[9],SHA256_K_9);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[10],SHA256_K_10);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[11],SHA256_K_11);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[12],SHA256_K_12);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[13],SHA256_K_13);
sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15,b0.w[14],SHA256_K_14);
u32 t1_15_base=h15+S1(e15)+CH(e15,f15,g15)+SHA256_K_15+w15_base;
u32 a16_base=t1_15_base+S0(a15)+MAJ(a15,b15,c15);
u32 e16_base=d15+t1_15_base;
u32 hw16=s1(b0.w[14])+b0.w[9]+s0(b0.w[1])+b0.w[0];
u32 c17=b0.w[10]+s0(b0.w[2])+b0.w[1];
u32 hw18=s1(hw16)+b0.w[11]+s0(b0.w[3])+b0.w[2];
u32 c19=b0.w[12]+s0(b0.w[4])+b0.w[3];
u32 hw20=s1(hw18)+b0.w[13]+s0(b0.w[5])+b0.w[4];
u32 hw20_k20=hw20+SHA256_K_20;
u32 c21=b0.w[14]+s0(b0.w[6])+b0.w[5];
u32 c22=s1(hw20)+s0(b0.w[7])+b0.w[6];
u32 c23=hw16+s0(b0.w[8])+b0.w[7];
u32 c24=s0(b0.w[9])+b0.w[8];
u32 c25=hw18+s0(b0.w[10])+b0.w[9];
u32 c26=s0(b0.w[11])+b0.w[10];
u32 c27=hw20+s0(b0.w[12])+b0.w[11];
u32 c28=s0(b0.w[13])+b0.w[12];
u32 c29=s0(b0.w[14])+b0.w[13];
u32 s0_w16=s0(hw16),s0_w18=s0(hw18),s0_w20=s0(hw20);
u32 c_r16=g15+SHA256_K_16+hw16;
u32 c_r17=f15+SHA256_K_17+c17;
u32 c_r18=e15+SHA256_K_18+hw18;
u32 a15_xor_b15=a15^b15,e15_xor_f15=e15^f15;
u32 n_w16=0u;g_win_n_k22=0ULL;
for(u32 cvi=0u;cvi<R44_WIN_DRAWS;cvi++){
u32 w15=bool_add_u32_u16(w15_base,cvi);
u32 a=bool_add_u32_u16(a16_base,cvi),b=a15,c=b15,d=c15;
u32 e=bool_add_u32_u16(e16_base,cvi),f=e15,g=f15,h=g15;
u32 xab=a^a15;
{u32 t1=c_r16+bool_S1_64(e)+(f15^(e&e15_xor_f15));
u32 t2=bool_S0_64(a)+((xab&a15_xor_b15)^a15);
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 s1_w15=bool_s1_54(w15),w17=s1_w15+c17;
{u32 t1=c_r17+s1_w15+bool_S1_64(e)+CH(e,f,g);
u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
{u32 t1=c_r18+bool_S1_64(e)+CH(e,f,g);
u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w19=bool_s1_54(w17)+c19;R44_RND_MAJ(w19,SHA256_K_19);
{u32 t1=h+bool_S1_64(e)+CH(e,f,g)+hw20_k20;
u32 xn=a^b,t2=bool_S0_64(a)+((xn&xab)^b);xab=xn;
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;}
u32 w21=bool_s1_54(w19)+c21;R44_RND_MAJ(w21,SHA256_K_21);
u32 w22=w15+c22;R44_RND_MAJ(w22,SHA256_K_22);
u32 w23=bool_s1_54(w21)+c23;R44_RND_MAJ(w23,SHA256_K_23);
u32 w24=bool_s1_54(w22)+w17+c24;R44_RND_MAJ(w24,SHA256_K_24);
u32 w25=bool_s1_54(w23)+c25;R44_RND_MAJ(w25,SHA256_K_25);
u32 w26=bool_s1_54(w24)+w19+c26;R44_RND_MAJ(w26,SHA256_K_26);
u32 w27=bool_s1_54(w25)+c27;R44_RND_MAJ(w27,SHA256_K_27);
u32 w28=bool_s1_54(w26)+w21+c28;R44_RND_MAJ(w28,SHA256_K_28);
u32 w29=bool_s1_54(w27)+w22+c29;R44_RND_MAJ(w29,SHA256_K_29);
u32 w30=bool_s1_54(w28)+w23+bool_s0_61(w15)+b0.w[14];R44_RND_MAJ(w30,SHA256_K_30);
u32 w31=bool_s1_54(w29)+w24+s0_w16+w15;R44_RND_MAJ(w31,SHA256_K_31);
u32 w32=bool_s1_54(w30)+w25+bool_s0_61(w17)+hw16;R44_RND_MAJ(w32,SHA256_K_32);
u32 w33=bool_s1_54(w31)+w26+s0_w18+w17;R44_RND_MAJ(w33,SHA256_K_33);
u32 w34=bool_s1_54(w32)+w27+bool_s0_61(w19)+hw18;R44_RND_MAJ(w34,SHA256_K_34);
u32 w35=bool_s1_54(w33)+w28+s0_w20+w19;R44_RND_MAJ(w35,SHA256_K_35);
u32 w36=bool_s1_54(w34)+w29+bool_s0_61(w21)+hw20;R44_RND_MAJ(w36,SHA256_K_36);
u32 w37=bool_s1_54(w35)+w30+bool_s0_61(w22)+w21;R44_RND_MAJ(w37,SHA256_K_37);
u32 w38=bool_s1_54(w36)+w31+bool_s0_61(w23)+w22;R44_RND_MAJ(w38,SHA256_K_38);
u32 w39=bool_s1_54(w37)+w32+bool_s0_61(w24)+w23;R44_RND_MAJ(w39,SHA256_K_39);
u32 w40=bool_s1_54(w38)+w33+bool_s0_61(w25)+w24;R44_RND_MAJ(w40,SHA256_K_40);
u32 w41=bool_s1_54(w39)+w34+bool_s0_61(w26)+w25;R44_RND_MAJ(w41,SHA256_K_41);
u32 w42=bool_s1_54(w40)+w35+bool_s0_61(w27)+w26;R44_RND_MAJ(w42,SHA256_K_42);
u32 w43=bool_s1_54(w41)+w36+bool_s0_61(w28)+w27;R44_RND_MAJ(w43,SHA256_K_43);
u32 cv0=bool_add_const32_k(a,SHA256_IV_0),cv1_=bool_add_const32_k(b,SHA256_IV_1);
u32 cv2=bool_add_const32_k(c,SHA256_IV_2),cv3=bool_add_const32_k(d,SHA256_IV_3);
u32 cv4=bool_add_const32_k(e,SHA256_IV_4),cv5=bool_add_const32_k(f,SHA256_IV_5);
u32 cv6=bool_add_const32_k(g,SHA256_IV_6);
u32 m01_b=cv0&cv1_,m01_x=cv0^cv1_;
u32 s0a_mj=bool_S0_64(cv0)+(m01_b^(cv2&m01_x));
u32 c0_draw=s0a_mj+bool_add_const32_k(h,SHA256_IV_7+SHA256_K_0)+bool_S1_64(cv4)+CH(cv4,cv5,cv6);
u32 e0_draw=cv3-s0a_mj;
u32 e4_xor_e5=cv4^cv5;
u64 hm0=0ULL;
if(lv0){u64 _k0=bool_chk_r44_w8_64_lo22(a0_0,a1_0-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_0,w8w,wb0,wb1,wb2,wb3,wb4,wb5);u64 _go0=(g_win_n_k22<76561193665298432ULL)?_k0:0ULL;g_win_n_k22+=(u64)bool_popcnt64(_go0);if(_go0)hm0=bool_chk_r44_w8_64_hi(_go0,a0_0,a1_0-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_0,w8w,wb0,wb1,wb2,wb3,wb4,wb5);}
u64 hm1=0ULL;
if(lv1){u64 _k1=bool_chk_r44_w8_64_lo22(a0_1,a1_1-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_1,w8w,wb0,wb1,wb2,wb3,wb4,wb5);u64 _go1=(g_win_n_k22<76561193665298432ULL)?_k1:0ULL;g_win_n_k22+=(u64)bool_popcnt64(_go1);if(_go1)hm1=bool_chk_r44_w8_64_hi(_go1,a0_1,a1_1-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_1,w8w,wb0,wb1,wb2,wb3,wb4,wb5);}
u64 hm2=0ULL;
if(lv2){u64 _k2=bool_chk_r44_w8_64_lo22(a0_2,a1_2-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_2,w8w,wb0,wb1,wb2,wb3,wb4,wb5);u64 _go2=(g_win_n_k22<76561193665298432ULL)?_k2:0ULL;g_win_n_k22+=(u64)bool_popcnt64(_go2);if(_go2)hm2=bool_chk_r44_w8_64_hi(_go2,a0_2,a1_2-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_2,w8w,wb0,wb1,wb2,wb3,wb4,wb5);}
u64 hm3=0ULL;
if(lv3){u64 _k3=bool_chk_r44_w8_64_lo22(a0_3,a1_3-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_3,w8w,wb0,wb1,wb2,wb3,wb4,wb5);u64 _go3=(g_win_n_k22<76561193665298432ULL)?_k3:0ULL;g_win_n_k22+=(u64)bool_popcnt64(_go3);if(_go3)hm3=bool_chk_r44_w8_64_hi(_go3,a0_3,a1_3-cv6,e0_draw,m01_b,m01_x,e4_xor_e5,cv5,c0_draw+w16n_3,w8w,wb0,wb1,wb2,wb3,wb4,wb5);}
u64 h_any=hm0|hm1|hm2|hm3;
if(h_any!=0ULL&&n_w16<R44_CAP_W16){
state8_t cv1;
cv1.w[0]=cv0;cv1.w[1]=cv1_;cv1.w[2]=cv2;cv1.w[3]=cv3;
cv1.w[4]=cv4;cv1.w[5]=cv5;cv1.w[6]=cv6;cv1.w[7]=h+SHA256_IV_7;
b0.w[15]=w15;
if(hm0!=0ULL){u64 _bm=1ULL;for(u32 _wi=0u;_wi<64u;_wi++,_bm<<=1u){if((hm0&_bm)&&n_w16<R44_CAP_W16){n_w16++;if(confirm_candidate_r44(b0,cv1,0u,_wi))return 1u;}}}
if(hm1!=0ULL){u64 _bm=1ULL;for(u32 _wi=0u;_wi<64u;_wi++,_bm<<=1u){if((hm1&_bm)&&n_w16<R44_CAP_W16){n_w16++;if(confirm_candidate_r44(b0,cv1,1u,_wi))return 1u;}}}
if(hm2!=0ULL){u64 _bm=1ULL;for(u32 _wi=0u;_wi<64u;_wi++,_bm<<=1u){if((hm2&_bm)&&n_w16<R44_CAP_W16){n_w16++;if(confirm_candidate_r44(b0,cv1,2u,_wi))return 1u;}}}
if(hm3!=0ULL){u64 _bm=1ULL;for(u32 _wi=0u;_wi<64u;_wi++,_bm<<=1u){if((hm3&_bm)&&n_w16<R44_CAP_W16){n_w16++;if(confirm_candidate_r44(b0,cv1,3u,_wi))return 1u;}}}
}
}
}
}
#undef R44_RND_MAJ
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r44(void){
const u64 lim_hi=R44_G_WIN_HI,lim_lo=R44_G_WIN_LO;
u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
if(run_window_r44())return 1u;
lo++;
if(lo==0ULL)hi++;
}
return 0u;
}
u32 r44_p8_cg25_v18_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores=0u;
g_r44_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r44();
}
```


## 9. Verbatim Public-Seed Trial-0 Diagnostics (`hashsmash-public-seed-v1`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`, All 11 Manifest Experiments)

Every numeric Trial-0 observation emitted by all eleven manifest experiments (`H12` public-seed replication, `2x` byte-identical stdlib scripts, `wall <= 8.5 s`) under the exact `sha256-r44-prefix-v1` public-seed binding is quoted verbatim below (replication only; none enters any charged bound).

- `r44-v13-p8-consistency` (`experiments/verify_r44_v13_p8.py`): `hoist44_ok=1`, `core21_ok=1`, `h11_m1_hit=1`, `complete=1`, `sched7_ok=7`, `f14_1024_ok=1`, `f15_b19_524288_ok=1`, `f15_dw13_classes=16`, `f13_32768_ok=1`, `dim_joint=44`, `fixed_w8_w9_ok=1`, `all_kat_ok=1`
- `r44-v13-fips-s30-witness` (`experiments/verify_r44_v13_fips_s30_witness.py`): `fips_sched_dw_ok=1`, `s21_core_ok=1`, `s22_r21_det_ok=1`, `s29_only_h_msb=1`, `s30_r29_cancel_eq=1`, `s44_quiet_tail_eq=1`, `r31_cal_wit_ok=1`, `reduced_mask_bits=8`, `p2_draws=882`, `p2_prefix_hits=226`, `backsolve_s8_ok=1`, `mask_hit_ok=1`, `complete=1`
- `r44-v13-iv-to-s8-binding` (`experiments/verify_r44_v13_binding_path.py`): `messages=32`, `back_solve_s8_ok=32`, `w8_w9_zero_eq_ok=32`, `filter3_ok=32`, `pin_w16_hit_ok=32`, `tail44_ok=1`, `direct_pin_hits=0`, `self_test_binding_ok=1`, `complete=1`
- `r44-v13-h6-panel` (`experiments/verify_r44_v18_h6_panel.py`): `prov_ok=288`, `panel_digest_ok=1`, `p_os99_288=0.363289`, `p_os99_strat=0.354520`, `p_wsr99_288=0.390773`, `coh_min_p_os99=0.351852`, `anova_F=0.334501`, `tost90_b=0.02325`, `f29_given_44r=0.125085`, `R_mean=11.84153`, `a_g8=0`, `r_g8=0`, `r_nocore=0`, `fail_cnt=0`
- `r44-v2-h1-h2-live` (`experiments/verify_r44_v2_h1_h2_live.py`): `h1_draws=2048`, `h1_par_err=0`, `h1_max_bit_z=2.8284`, `h1_col16=0`, `h1_col24=0`, `h2_w16_lo2=515`, `h2_w19_lo2=516`, `h2_sg_lo2=523`, `h2_joint=41`, `h2_exp_jnt=33.1359`, `h2_jnt_ratio=1.2373`
- `r44-v13-h4-h8-reduced` (`experiments/verify_r44_v13_h4_h8_reduced.py`): `n_ctx=1024`, `prod_sum8=1135`, `q_sum8=1115`, `ratio_8b=1.0179`, `prod_sum12=1250`, `q_sum12=1212`, `ratio_12b=1.0314`, `prod_sum16=1460`, `q_sum16=1324`, `ratio_16b=1.1027`, `eq17_lo8_hits=4`
- `r44-v13-h8-h10-live-regen` (`experiments/verify_r44_v13_h8_h10_regen.py`): `outers=18`, `quad_tot=139`, `pair17_tot=66`, `pair18_tot=303`, `ex1_tot=147`, `eq17_tot=0`, `f13_p_tot=0`, `f13_ex_tot=0`, `f16_tot=0`, `bdet_viol=0`, `trips_h10=0`, `cond_f16_lo4=0`, `cond_eq14_lo4=0`, `cond_r13_r10_lo2=0`, `rch_exact_ok=64`, `rch_miss=0`
- `r44-v13-integrated-kat` (`experiments/verify_r44_v13_kat.py`): `kat_bad=0`, `g_ts128=74624`, `g_eval_outer=15590` *(legacy pre-split monolithic KAT; post-split exact AST `11606+10428` billed in Sec 2)*, `g_pre18_chk=22`, `g_pre18_dual=28`, `g_dual_q=25`, `g_carry=54`, `g_f13_step=52`, `g_u16=108`, `g_s1=54`, `g_s0=61`, `g_k34=2016`, `k6_ok=64`, `turboshake128_rfc_ok=1`
- `r44-v18b-h4-bound` (`experiments/verify_r44_v18b_h4_bound.py`): `cube_2p44_tested=256`, `cube_2p44_valid=256`, `dw13_dyn_classes=16`, `floor_rho_premise=0.5`, `h4_bound_ok=1`, `complete=1`
- `r44-v18b-h6-regen` (`experiments/verify_r44_v18b_h6_regen.py`): `holdout_nonce_u32=2963994150`, `holdout_nonce_derived_from_seed=1`, `cores_per_cohort=4096`, `regen_cores=12288`, `bonferroni_m=3`, `archival_replay=0`, `total_r21_fails=0`, `live_f29_draws=393216`, `live_f29_hits=49302`, `live_f29_lcb99=0.124153`, `live_anova_F=3.243558`, `h6_live_regen_ok=1`, `complete=1`
- `r44-v20-h7-overflow` (`experiments/verify_r44_v20_h7_overflow.py`): `w8_anchor_ok=1`, `k22_p_hat=0.062885`, `k22_cp99_ub=0.063997`, `k22_shots=262144`, `k22_hits=16485`, `k22_fn_planted=0`, `red_subwindows=256`, `red_trips=0`, `red_trip_rate=0.0`, `red_trip_cp99_ub=0.017828`, `full_k22_cantelli_ub=0.0`, `full_k22_bern_m_log2=18627361703371`, `full_w16_markov_ub=1.9073e-06`, `dummy_slot_hits=0`, `h7_overflow_ok=1`, `complete=1`
