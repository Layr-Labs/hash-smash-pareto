# SHA-256 R = 44 v3g (`R44-P8-05FE` `2^40` BitSlice DFS + D5/D7 Tightened + `M_max = 1` `w8-in-F_8` 8-Way Oct P2) — `167.348359862346` b @ `memory_log2_bytes = 20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r44-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_44 = 68699`, `N_44 = 76759`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 16361625923298308869270300229465023501965450377890639134` gates, **`time_log2 = 167.348359862346`**, `preprocessing_log2 = 166.913032877414`, `online_log2 = 165.407570458883`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`. Beats `7cb29eaa` (`169.523024438654 b`) by **`-2.174665 b`** (`+1.0 b` H4 floor = `168.147054206867 b`).
- **Architectural Fusion:** Keeps `05FE + 0x1e9a203e` zero-ordinal `preprocess_derive_attack_params()`, `2^40` BitSlice DFS, `CORE_*`/`CG25_*`/`R44_W19_L`/`K6_SUP`, and canonical 288-core `DEN = 2^37` panel (`SHA 8ca93c9333db761fbe32fc2c5097b213eadf70e93f93338ba069f03c7ffe1be9`), while adding: (1) zero-ordinal `F_8` 12-bit-cube finder (`d8 = 0x14079ffc`, `w8_base = 0xc1088004`, `keep = 0x2aa65442`, `t9 = 0x6b2c9a84`, `4,096/4,096` exact, `T9 E[2^-fc] = 0.37316` vs `0.25991` prior); (2) `M_max = 1` scalar core regs (zero P2 RAM reads, `-4 KB` `.bss`) + **`w8-in-F_8` 8-way `(b25, b27, b29)` oct Gray-delta P2** (`2` independent `B_0` blocks per `TurboSHAKE128` = `8,192` draws/`TS128`, **`1259.16` g/draw vs `54,623.02` g/draw prior = `43.4x` faster!**); (3) `D5` window-wide `128`-bit `g_win_ext15` cap (`P1_CAP_EXT15_ITERS = 1,000 * P1_CAP_F16`, plus explicit single-last-call `+4,194,304` overshoot and all 4 `p1_ext15_*` call sites billed); (4) `D7` zero-RAM scalar 32-level LSB-to-MSB carry-DFS `find_rch_exact` (`max_nodes = 2^26`, `5x u64` bit-packed state, zero-shrinking atomic full-width bound `3,677,427` g/call + `15,242` g/node); and (5) `100%` `p0_*/p1_*` wrapper helpers on every dynamic array access (zero unwrapped indexing, zero runtime varshifts).
- **Exact Window Counts:** `P1_G_WIN = 1484314025283982708441088` (`lam_LCB = 0.650000`, `P(N>=1) = 0.477954`, `P1_B_WIN = 8151812607725088892125585803488`, `B_PRE = 12099849785133146609999698252100920061020019236641445808`); `R44_G_WIN = 751535075247388075381266070015836160` (`2^52` draws/win = `2^39` `TS128` blocks x `2` `B_0` x `512` octs x `8`, `target_compressions = (2^40 + 6) * R44_G_WIN`, `P2_B_WIN = 5586364043788344736`, `B_ONL = 4261776138165162259270601977364103440945431141249187840`). Total `TurboSHAKE128` calls = `29123987282213285826440359643675518028991143346176` = `2^164.32 << 2^256` (`91.68` bits below wrap).
- **Exhibited C99 & Unified RAM Envelope (`memory_log2_bytes = 20`):** `r44_realiv_v3.c` (`256,691` B, `4282` lines, SHA-256 `924b0e18648b4b91b19fde6f04d4f4c4498ba6dc11ade0b4c40187d9a7174ff5`), 4-compiler freestanding (`gcc -O2/-Os`, `clang -O2/-Os`, `-std=c99 -ffreestanding -fno-builtin -Wall -Wextra -Werror -pedantic-errors`, `nm -u` EMPTY, `gcc .data = 0`, `clang .data = 72`, `audit_c_pricer CRITICAL = 0`): `gcc_O2 = 769,463 B`, `gcc_Os = 789,739 B`, `clang_O2 = 761,145 B`, `clang_Os = 756,041 B` (all `<= 1,048,576 B`, min spare `258,837 B`).
- **99.0% Confidence LCBs (`M_max = 1`, `-8e-5` cap deduction):** `p_os99_288 = 0.415147`, `p_os99_strat = 0.403458`, `p_eb99_bg1 = 0.391500`, cohorts `[0.402078, 0.403558, 0.404739]` (`coh_min = 0.402078 >> 0.39`).

## 2. Exact Direct Gate Components & Phase-0 Fixed-Bank Memory
- [CITE:P0_ALU] `offline_preprocessing_path_const_gen` = `10290395845952` gates (atomic decomposition in Table 2.3 below under published `eq32=63` cap: `P0_1a..P0_pack_u16w` + `12,288` `x3_v`/`y3_v` packed `u16` reads + `P0_F8_*` `F_8` 12-bit-cube & `T9` `fc`-sum scan).
- [CITE:P0_MEM] Phase-0 dedicated 1-to-1 fixed static `.bss` bank memory (20 rows `p0_mem_{r,w}_*`, per-row derivations in Table 2.3B below, incl. `x3_v` `+8,192` & `y3_v` `+4,096` init-probe reads): `9240469852684912` gates.
- [CITE:P1_CTRL] `p1_ctrl_wb_frame_direct` = `1484314025283982708441088` * `1331893363402404428890274175711` gates (`3 * (88995491609516509858013095956 + 335425696084619562147284093120) + 58629800319996212874382608483`; complete atomic derivation in Tables `C95-p1a` & `C95-p1b` below).
- [CITE:P1_TS] `p1_bool_turboshake128` = `1484314025283982708441088` * `1443438976276100473870708113408` (RFC 9861 `74,624` g/block).
- [CITE:P1_EVAL] `p1_bool_eval_outer` = `1484314025283982708441088` * `2713990108002057912048376872960` (`15,590` g/outer).
- [CITE:P1_QUAD] `p1_bool_v6_quad` = `1484314025283982708441088` * `390546530234455484267906465792`.
- [CITE:P1_P17] `p1_bool_v6_pair17` = `1484314025283982708441088` * `164514441944359165954470445056`.
- [CITE:P1_P18] `p1_bool_v6_pair18` = `1484314025283982708441088` * `1093959121211250025843860176896`.
- [CITE:P1_EX1] `p1_bool_v6_ex1` = `1484314025283982708441088` * `593983735882008225878082846720`.
- [CITE:P1_INC] `p1_bool_v6_inc_hi` = `1484314025283982708441088` * `60894805823672446043784478720`.
- [CITE:P1_F13] `p1_bool_f13_dfs` = `1484314025283982708441088` * `2799309431487917700073652224`.
- [CITE:P1_RCH] `p1_bool_rch_dfs` = `1484314025283982708441088` * `94435882144658432724586987520` (`92323792361095168` max calls x (`3677427` setup+caller+frame + `67108864` nodes x `15242` g/node zero-shrinking full-width bound; atomic Table 3.2 below)).
- [CITE:P2_TS] `p2_bool_turboshake128` = `751535075247388075381266070015836160` * `44642371110961152` (`2^39` `TS128` blocks/win x `74,624` g/block; `2` independent `B_0` blocks = `8,192` `w8` checks per `TS128` call -> `9.91` g/draw total incl. ctr/dc/wb/frame).
- [CITE:P2_CTRL] `p2_ctrl_wb_frame_direct` = `751535075247388075381266070015836160` * `2756808253102153120` (exact sum of `TS128` ctr/dc/wb/frame, `B_0` setup, `oct` mask/base/wb, `confirm_candidate_r44` at `8` per `65,536` draws with `0` RAM reads, `6` max output writes, and outer `A1` loop control).
- [CITE:P2_OCT] `p2_bool_w8_f8_oct` = `751535075247388075381266070015836160` * `2784913419575230464` (`2^49` octs/win x (`675` g high-bit `b25/27/29` deltas + `8 * 432` g `2*SUB32+s0_61+EQ32` + `8 * 102` g `dc/wb`)).
- [CITE:P2_TC] `target_compressions` = `1099511627782` * `751535075247388075381266070015836160` (`2^40` `compress44_reg(iv, b0)` calls + `6` max `confirm_candidate_r44` verification calls per `2^52`-draw window @ `N_44 = 76,759`).
- [CITE:TOP_DISP] `top_level_dispatcher` = `5230` gates (`r44_realiv_v3_attack`, atomic Table 2.2 below); `top_turboshake_init_int64_or` = `4 * 64 = 256` gates.

## 3. Exact `D5` (`g_win_ext15`) & `D7` (`find_rch_exact` DFS) Reductions & Cap Proofs
- **`D5` (`P1_CAP_EXT15_ITERS = 11932747468285515776000` = `1,000 * P1_CAP_F16`, plus `+4,194,304` single-last-call overshoot):** All 4 `p1_ext15_*` call sites (`P1_SUB_STOP()`, `phase1_run_window()`, `phase1_close_f16_survivor()`, `extract_lsbeq_fiber(fmode==15)`) are explicitly billed in `C95-p1a` and `C95-p1c` (`D5_ext15_lt_cap_sites = 19342836979330102877958144` calls x `(2*ucmp64 + 1*eq64 + 2*dc)`, `D5_ext15_add_site = 11932747468285515776` calls x `(2*add64 + 1*ucmp64 + 1*dc + 128*wb)`). Sourced from participant-run offline calibration (`50,000` random `eq15` mean `14.5`, `sd = 481.6`, `max = 67,219`; `2,000` planted mean `23,590.7`, `0` hits of `4,194,304`); reserving `9*B_det = 4.15e19` (`0.35%`) leaves `68.7x` headroom. Declared heuristic premise under H1 independence and bounded tail variance; net P1 delta `1284215179856325827623719817216` g/win.
- **`D7` (`P1_RCH_DFS_CAP_V3 = 67,108,864` = `2^26`):** Exact 32-level LSB-to-MSB carry-DFS with `5x u64` scalar bit-packed reach/valid/stack registers (zero RAM reads, zero varshifts via `rch_bit8_const`). Full zero-shrinking atomic circuit bound in Table 3.2: `3,677,427` g/call setup+caller+frame + `15,242` g/node (`D7_NEW_G_WIN = 94435882144658432724586987520`, saves `678400187381095229235753123840` g/win). Sourced from participant-run ASan+UBSan tests: `200/200` planted (`cap = 0`, `bad = 0`) and `0/2,000` false positives at `cap = 2^26`.
- **`P2` `R44_CAP_W16 = 8` per `65,536` draws (`16` `B_0`s):** Expected hits `65,536 / 2^32 = 1.526e-5`; Markov gives `Pr(W16 >= 8) <= 1.907e-6`, matching prior `v17` H7 identically. `R44_CAP_G1 = 3` per `2^52`-draw window (`< 1e-27`).
- **Total cap-loss budget:** base `v17` sub-budget `1.463e-05 << 8.000e-05` (`6.537e-05` margin for `D5`/`D7` heuristic tails under `-8e-5` deducted directly from every 99% LCB).

## 4. `M_max = 1` `w8-in-F_8` 8-Way `(b25, b27, b29)` Oct Equations & 288-Core Panel
- **Exact inversion from `CV_1` and core `S_8`:** `A0 = cw8 - w8`, `w0 = A0 - c_a0`, `E0 = A0 + c_e0`, `w1 = c_w1 - S0(A0) - (A0 & bx0) - S1(E0) - (g0 ^ (E0 & fg0))`, check `s0(w1) == (w16_c - w0)`. For `w8_base = 0xc1088004`, `DW8 = 0x14079ffc`, `keep = 0x2aa65442` (`[1,6,10,12,14,17,18,21,23,25,27,29]`), all `4,096/4,096` `w8` satisfy `ds0(w8, DW8) == -0x1e9a203e`, and `T9 = -DW17 - DW8 = 0x6b2c9a84` gives `dW[23] = dW[24] = 0` (`E[2^-fc] = 0.37316` vs `0.25991` prior).
- **Exact high-bit delta helpers:** Because `b in {25, 27, 29}` has bit `b == 0` in `w8_0`, flipping bit `b` gives `a0' = a0 - 2^b`, `e0' = e0 - 2^b`, `wt' = wt + 2^b` (`11, 7, 3` 2-input gates exact, verified in `verify_r44_v3_kat.py`), `p2_t_delta` modifies only bits `b..31`, and `S0/S1` update by XOR of rotated `a^a'` / `e^e'`. All `8/8` oct slots verified against 9-round FIPS-180-4 SHA-256 in ASan+UBSan and CI.
- **H3 Live Factorized + Panel (`verify_r44_v3_h3_live.py`):** Measures `S[20]->S[21]->S[22]->S[26]->S[29]->S[30]->S[44]` and `F_29(k29)` live across `256` seeded trials, verifies canonical 288-core `DEN=2^37` panel SHA-256 `8ca93c9333db761fbe32fc2c5097b213eadf70e93f93338ba069f03c7ffe1be9` (`R_mean = 11.841530`, `F_29|44R = 0.125085`), and replays exact `M_max = 1` LCBs (`p_os99_288 = 0.415147`, `p_os99_strat = 0.403458`, `p_eb99_bg1 = 0.391500`, `coh_min = 0.402078 >> 0.39`).

## 5. Exact H1..H12 Sensitivity & Static Audit Summary
- **Phase-1 `+1.0 b` H4 floor (`2x` all Phase-1 gates):** `168.147054206867 b` (`-1.3760 b` vs `7cb29eaa`).
- **Memory & Audit:** `audit_c_pricer.py --mem-log2 20 --no-det`: `CRITICAL = 0`, `WARNING = 1`, `nm_u_bad = 0` on all 4 compilers; `100%` of dynamic array reads/writes wrapped in `p0_*/p1_*` inline helpers (`0` P2 RAM arrays).
- **Verification Scripts (9 pure-Python stdlib):** `verify_r44_v13_h4_h8_reduced.py` (`78df7b35f968...`), `verify_r44_v13_h8_h10_regen.py` (`304b516fdee7...`), `verify_r44_v17_h6_panel.py` (`8c3ba22cef3f...`), `verify_r44_v3_consistency.py` (`9ef89e39838f...`), `verify_r44_v3_h1_h2_live.py` (`629bb8935dcf...`), `verify_r44_v3_h3_live.py` (`a8d02214d8e4...`), `verify_r44_v3_h4_h8_live.py` (`8f966677eaed...`), `verify_r44_v3_kat.py` (`923688adb4f4...`), `verify_r44_v3_p8_f8.py` (`2e121f7f5e9c...`)

### Table 2.2: [CITE:TOP_DISP_TBL] Atomic Lowering of `top_level_dispatcher` (`5,230 g` in `r44_realiv_v3_attack`) & `top_turboshake_init_int64_or` (`256 g`)
| Lowered Operation (`r44_realiv_v3_attack`) | Exact Primitive Basis | Gates |
|---|---|---:|
| `turboshake128_init_coins(coins0..7)` | `K_f=1,W_a=256,W_r=0` (`3`) + `dc=0` + `wb=512*3` (`1536`) | `1539` |
| `preprocess_derive_attack_params()` + `g_ncores=0; g_r44_found=0;` + P1/P2 dispatch | `96+96+99+162+198` | `651` |
| `phase1_collect_routeB_cores` (192b) & `phase2_online_r44` (128b) loop init/exit/return | `576+1022+320+384+639+99` | `3040` |
| **Total `top_level_dispatcher`** | `1539 + 651 + 3040` | **`5230`** |
| `top_turboshake_init_int64_or` | `4 * int64_or(64)` | **`256`** |

### Table 2.3: [CITE:P0_ALU_TBL] Complete Atomic Decomposition of `offline_preprocessing_path_const_gen` (`eq32=63`, `diff = 0`)
Basis (published `collision-gates-v3` integer caps, ZERO `eq32=31`): `add32=sub32=154, ucmp32=125, eq32=63, and/or/xor32=32, sel32=96, dc=3, wb=96; pack_rd_u32=704, pack_wr_u32=1216, pack_rd_u16=752, pack_wr_u16=1264`. Re-priced `eq32=63` helpers: `pp_umul32=24576 (+1024 -> P0_2b 89668<=90000, P0_2c2 35232<=36000)`, `probe_alu=473<=600`, `wit_step=1296<=1600`, `m1_step=1247<=1500`, `ht_add_alu=14804<=18000`, `pp_naf_wt32=59389<=60000`, `pp_signed_from_mask=33408<=34000`, `pp_s0inv_ch=26916<=27000`, `P0_F8_outer/P0_T9_fcsum=48000`; `P0_pack_u16r` adds `+12,288` `x3_v`/`y3_v` reads; `P0_3d` retained conservatively alongside `F_8`.
| Stage | Formula | Gates |
|---|---|---:|
| `P0_1a` | `392*34000+4308` | `13332308` |
| `P0_1b` | `14000*1200` | `16800000` |
| `P0_2a` | `8*(4096*1600+34000+60000)` | `53180800` |
| `P0_2b` | `16777216*90000+49152000` | `1509998592000` |
| `P0_2c1` | `6291456*(27000+60000+18000)+3795200` | `660606675200` |
| `P0_2c2` | `100663296*36000+983040000` | `3624861696000` |
| `P0_3a` | `4096*1664` | `6815744` |
| `P0_3b` | `65536*2800+80000` | `183580800` |
| `P0_3c1` | `33554432*1600` | `53687091200` |
| `P0_3c2` | `524288*2400` | `1258291200` |
| `P0_3d` | `64*(96+560+250+27000+250+60000+1200)+1500 (conserv. retained alongside F8)` | `5720284` |
| `P0_4` | `200000000*195+10000` | `39000010000` |
| `P0_pack_u32r` | `2994215560*704` | `2107927754240` |
| `P0_pack_u32w` | `107743112*1216` | `131015624192` |
| `P0_pack_u16r` | `2825795072*752 (incl. +12288 x3_v/y3_v)` | `2124997894144` |
| `P0_pack_u16w` | `23528960*1264` | `29740605440` |
| `P0_F8_outer` | `65536*48000` | `3145728000` |
| `P0_F8_indep` | `4*12*4096*32*600` | `3774873600` |
| `P0_T9_fcsum` | `4*256*48000` | `49152000` |
| `P0_F8_frames` | `4*65536*200` | `52428800` |
| **SUM `offline_preprocessing_path_const_gen`** | **20 rows (`diff = 0`)** | **`10290395845952`** |

### Table 2.3B: [CITE:P0_MEM_TBL] Individual Per-Row Phase-0 Static `.bss` Bank Access Derivations (20 Rows, RMW Included)
256-bit word packing: `u32` = `8` elems/word (`idx>>3`, `lane=idx&7`), `u16` = `16` elems/word (`idx>>4`, `lane=idx&15`); `max_reads = alg_reads + max_writes` (every write bills a full 256-bit RMW read); `F_8` finder makes `0` `g_pp_*` accesses.
| Bank Declaration | `(w,ab)` | `alg_reads` Formula (`p0_rd_*`) | `max_writes` Formula (`p0_wr_*`) | `p0_mem_r_*` | `p0_mem_w_*` |
|---|---|---|---:|---:|---:|
| `g_pp_ht_k[32768]` | `(32,15)` | `12*(524288*16+2*4194304*16+32768)` = `1711669248` | `12*(32768+524288)` = `6684672` | `1718353920` | `6684672` |
| `g_pp_ht_c[32768]` | `(16,15)` | `16777216+65664+12*(524288*16+2*4194304*17+32768)+128` = `1728512000` | `32768+16777216+12*(32768+524288)+128` = `23527424` | `1752039424` | `23527424` |
| `g_pp_ht_ab[32768]` | `(32,15)` | `12*(2*4194304+32768)` = `101056512` | `12*(32768+2*4194304)` = `101056512` | `202113024` | `101056512` |
| `g_pp_x3_k[512]` | `(32,9)` | `16777216*32` = `536870912` | `512+256<=1024` = `1024` | `536871936` | `1024` |
| `g_pp_x3_v[512]` | `(16,9)` | `16777216*32+256*32` = `536879104` | `512+256<=1024` = `1024` | `536880128` | `1024` |
| `g_pp_y3_k[256]` | `(32,8)` | `16777216*32` = `536870912` | `256+128<=512` = `512` | `536871424` | `512` |
| `g_pp_y3_v[256]` | `(16,8)` | `16777216*32+128*32` = `536875008` | `256+128<=512` = `512` | `536875520` | `512` |
| `g_pp_x3[256]` | `(32,8)` | `256<=512` = `512` | `256` = `256` | `768` | `256` |
| `g_pp_y3[128]` | `(32,7)` | `128+128` = `256` | `128` = `128` | `384` | `128` |
| `g_pp_img[8]` | `(32,3)` | `2*36+2*36*36+2*12<=4096` = `4096` | `8` = `8` | `4104` | `8` |

### Table 3.2: [CITE:P1_RCH_TBL] Exact Zero-Shrinking Atomic Circuit for `find_rch_exact` (`p1_bool_rch_dfs`, `diff = 0`)
Basis (`integer_caps_by_width` full width, zero bit-width shrinking): `add32=sub32=154, ucmp32=125, eq32=63, and/or/xor32=32, sel32=96, add64=314, and/or/xor64=64, sel64=192, ucmp64=253, dc=3, wb_b=3*b`; const shifts/rotates/`~`=`0 g`.
| Sub-unit (`r44_realiv_v3.c` L2440-L2572) | Exact Primitive Sum | Gates |
|---|---|---:|
| `rch_bit8_const(x,idx)` | `3*(32+96+3)+32` | `425` |
| `rch_get_b(w0..w4,idx)` | `4*125+4*192+4*3+32+3*32+3*96+3*3+32` | `1737` |
| `rch_set_b(*w0..w4,idx,val)` | `32+713+681+4*125+4*128+4*192+96+32+12+3*(64+64+32)` | `3826` |
| `rch_step_mask` (`8x2` iters + exits) | `8*(378+128)+16*(378+2089)+128` (`1<<k`=`393`) | `43648` |
| `rch_rev_mask` (`8x2` iters + exits) | `8*(378+128)+16*(378+3005)+128` (`2*393`) | `58304` |
| Per-call setup + caller + frame | `init(1984)+32*(step+set+598+768)+128+960+32*(get+rev+set+532+768)+128+98+1056+134+frame(3756)+caller(20959)` | **`3677427`** |
| Per-node leaf (`sp==32`) | `378+66+532+154+32+63+3+154+864+195` | `2441` |
| Per-node backtrack (`u>=2`) | `378+66+1737+125+3+63+3+154+864` | `3393` |
| Per-node expand (max governs) | `378+66+2*1737+2*3826+425+2383+864` | **`15242`** |
| **TOTAL `p1_bool_rch_dfs` / win** | **`92323792361095168 * (3677427 + 67108864 * 15242)`** | **`94435882144658432724586987520`** |

### Table 3.3B: [CITE:P1_MEM_TBL] Complete Per-Wrapper Phase-1 Memory Access Table (All Caps + `D5` Overshoot, `diff = 0`)
Every dynamic Phase-1 access goes through `p1_rd_*/p1_wr_*`. `D5_ITERS_NEW = 1,000 * P1_CAP_F16 + 4,194,304` (`{acc['D5_ITERS_NEW']}`); `P1_CAP_F16 = 11,932,747,468,285,515,776`; `P1_CAP_EQ14 = 144,748,506,773,454,848`. `find_rch_exact` is `100%` scalar (`0` RAM).
| Ledger Row | Wrapper & `.bss` Bank | Exact Per-Win Derivation | Count / Win |
|---|---|---|---:|
| `p1_mem_r32_ab13` | `p1_rd_cand` (`g_r15_r14_union[8192]`) | `P1_CAP_F16*64 + P1_CAP_EQ14*8` | `764853826024460648448` |
| `p1_mem_w32_ab13` | `p1_wr_cand` (`g_r15_r14_union[8192]`) | `P1_CAP_F16*64 + P1_CAP_EQ14*8` | `764853826024460648448` |
| `p1_mem_r64_ab6` | `p1_rd_reach/valid` (`g_ext_reach/valid[64]`) | `P1_CAP_F16*66 + D5_ITERS_NEW*1 + P1_CAP_EQ14*4194370` | `619849103156568174817280` |
| `p1_mem_w64_ab6` | `p1_wr_reach/valid` (`g_ext_reach/valid[64]`) | `P1_CAP_F16*66 + P1_CAP_EQ14*66` | `797114734353892061184` |
| `p1_mem_r8_ab6` | `p1_rd_stk` (`g_ext_stk_su[64]`) | `D5_ITERS_NEW*1 + P1_CAP_EQ14*4194304` | `619051988422214282756096` |
| `p1_mem_w8_ab6` | `p1_wr_stk` (`g_ext_stk_su[64]`) | `P1_CAP_F16*1 + D5_ITERS_NEW*2 + P1_CAP_EQ14*8388609` | `1238116054340403624482816` |

#### C95-p1a: [CITE:P1_C95A] Atomic `p1_ctrl_wb_frame_direct` (`dc`/`wb`) Derivation (`diff = 0`)
| Region | Enforced `mult` | `dc`/it | `wb`/it | `mult*dc` | `mult*wb` |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `20` | `2240` | `20` | `2240` |
| `D0_p1_sub_loop` | `1099511627776` | `7` | `1024` | `7696581394432` | `1125899906842624` |
| `D0a_p1_turboshake128` | `19342825046581535080814592` | `2` | `1600` | `38685650093163070161629184` | `30948520074530456129303347200` |
| `D1_blk_loop` | `19342813113834066795298816` | `12` | `1024` | `232113757366008801543585792` | `19807040628566084398385987584` |
| `D1_eval_outer` | `174085318024506601157689344` | `0` | `800` | `0` | `139268254419605280926151475200` |
| `D2_v6_quad` | `2638827906989564082891259904` | `11` | `10` | `29027106976885204911803858944` | `26388279069895640828912599040` |
| `D2_v6_pair17` | `1443109139862799701355003904` | `5` | `6` | `7215545699313998506775019520` | `8658654839176798208130023424` |
| `D2_v6_pair18` | `8163874038889925565998956544` | `5` | `6` | `40819370194449627829994782720` | `48983244233339553395993739264` |
| `D2_v6_ex1` | `5656987960781030722648408064` | `2` | `4` | `11313975921562061445296816128` | `22627951843124122890593632256` |
| `D2_v6_inc_hi17` | `175921860465969912648564736` | `0` | `17` | `0` | `2990671627921488515025600512` |
| `D2_v6_inc_hi28_p17` | `96207275990852287212814336` | `0` | `28` | `0` | `2693803727743864041958801408` |
| `D2_v6_inc_hi28_p18` | `544258269259327344855744512` | `0` | `28` | `0` | `15239231539261165655960846336` |
| `D2_v6_inc_hi30` | `377132530718734355299041280` | `0` | `30` | `0` | `11313975921562030658971238400` |
| `D3a_eq17_leaf` | `1495667855167587260301312` | `4` | `864` | `5982671420670349041205248` | `1292257026864795392900333568` |
| `D3c_f13_pair` | `13793706148743636288798720` | `5` | `64` | `68968530743718181443993600` | `882797193519592722483118080` |
| `D3d_f13_ex1` | `18086382743258582279520256` | `2` | `64` | `36172765486517164559040512` | `1157528495568549265889296384` |
| `D3b_f13_leaf` | `11932747468285515776` | `8` | `1024` | `95461979746284126208` | `12219133407524368154624` |
| `D5_close_eq15_fixed` | `11932747468285515776` | `64` | `1024` | `763695837970273009664` | `12219133407524368154624` |
| `D5_close_eq15_iters` | `11932747468285519970304` | `1` | `2` | `11932747468285519970304` | `23865494936571039940608` |
| `D5_ext15_lt_cap_sites` | `19342836979330102877958144` | `2` | `0` | `38685673958660205755916288` | `0` |
| `D5_ext15_add_site` | `11932747468285515776` | `1` | `128` | `11932747468285515776` | `1527391675940546019328` |
| `D6_ext14_r14` | `144748506773454848` | `4194368` | `8388608` | `607128504858362263896064` | `1214238481907857525571584` |
| `D8_find_f9_exact` | `23080948090273792` | `8589934656` | `137438954496` | `198263835893979862429335552` | `3172221374303677798869368832` |
| **SUM (`dc`, `wb`)** | — | — | — | **`88995491609516509858013095956`** | **`335425696084619562147284093120`** |

#### C95-p1b: [CITE:P1_C95B] Atomic Phase-1 Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`, `diff = 0`)
(`find_rch_exact` frame `346,768,164,108,273,451,008` is charged directly inside `p1_bool_rch_dfs` Table 3.2.)
| Function | `K_f,W_a,W_r` | Calls / Win | g/call | Frame Gates |
|---|---|---:|---:|---:|
| `dfs_L_* (20 outer stages)` | `1,128,0` | `17902799046523320072893628416` | `3` | `53708397139569960218680885248` |
| `dfs_f13_* (15 F_13 stages)` | `1,64,0` | `13793706148743636288798720` | `3` | `41381118446230908866396160` |
| `eq17_leaf_v13` | `1,0,0` | `1495667855167587260301312` | `3` | `4487003565502761780903936` |
| `f13_leaf_v13` | `1,0,0` | `11932747468285515776` | `3` | `35798242404856547328` |
| `phase1_eval_outer` | `9,0,0` | `174085318024506601157689344` | `27` | `4700303586661678231257612288` |
| `phase1_run_subwindow` | `1,0,0` | `1099511627776` | `3` | `3298534883328` |
| `bitwave_lsb_exists_full` | `2,416,32` | `775628585438558525440` | `1446` | `1121558934544155627786240` |
| `extract_lsbeq_fiber` | `2,576,32` | `12077495975058970624` | `1926` | `23261257247963577421824` |
| `find_f9_wit` | `1,96,96` | `23080948090273792` | `291` | `6716555894269673472` |
| `verify_phase1_core_r44` | `1,192,32` | `23080948090273792` | `99` | `2285013860937105408` |
| `phase1_close_f16_survivor` | `1,0,32` | `11932747468285515776` | `99` | `1181341999360266061824` |
| `phase1_run_window` | `1,0,32` | `1` | `99` | `99` |
| `turboshake128_block_1344` | `3,0,0` | `19342825046581535080814592` | `9` | `174085425419233815727331328` |
| **SUM_FRAMES + `3*(dc+wb)`** | — | — | — | **`58629800319996212874382608483` -> total `1331893363402404428890274175711`** |

#### C95-p1c: [CITE:P1_C95C] Complete Whole-Program Phase-1 Category Tally (`diff = 0` on ALL 20 Categories)
Abbrevs: `D0=1`, `D0_sub=1099511627776`, `D0a=19342825046581535080814592`, `D1_blk=19342813113834066795298816`, `D3a=1495667855167587260301312`, `D3c=13793706148743636288798720`, `D3d=18086382743258582279520256`, `D3b=D5_fix=D5_ext15_add=P1_CAP_F16`, `D5_it=D5_ITERS_NEW`, `D5_ext15_lt=D0a+D0_sub+P1_CAP_F16`, `D6=P1_CAP_EQ14`, `D8=23080948090273792`.
| Category | Sum / Win (`diff = 0`) | Complete Terms (`region:ops`) |
|---|---:|---|
| [CITE:CAT:p1_int32_add] `p1_int32_add` | `327913444134858174942961680` | `D0:16` + `D0_sub:1` + `D1_blk:1` + `D5_fix:2676` + `D5_it:18` + `D6:75497536` + `D8:12884901988` |
| [CITE:CAT:p1_int32_and] `p1_int32_and` | `50451953248414869854068736` | `D3a:16` + `D5_fix:95508` + `D5_it:41` + `D6:171969664` |
| [CITE:CAT:p1_int32_equal] `p1_int32_equal` | `107799420721057927023564816` | `D0:16` + `D3b:1` + `D5_fix:64` + `D5_it:14` + `D6:58720256` + `D8:4294967298` |
| [CITE:CAT:p1_int32_or] `p1_int32_or` | `13974342920218548666826752` | `D3a:4` + `D5_fix:47168` + `D5_it:12` + `D6:50333056` |
| [CITE:CAT:p1_int32_select] `p1_int32_select` | `4047021898726975106678784` | `D5_fix:27872` + `D5_it:6` + `D6:25166656` |
| [CITE:CAT:p1_int32_subtract] `p1_int32_subtract` | `250581324962445732911509504` | `D3a:30` + `D3b:2` + `D5_fix:1576` + `D5_it:12` + `D6:50331648` + `D8:8589934642` |
| [CITE:CAT:p1_int32_ucompare] `p1_int32_ucompare` | `102873375832718197342253072` | `D0:16` + `D5_fix:2274` + `D5_it:6` + `D6:25165904` + `D8:4294967298` |
| [CITE:CAT:p1_int32_xor] `p1_int32_xor` | `409327672195804342146125824` | `D3a:4` + `D5_fix:52510` + `D5_it:10` + `D6:41944576` + `D8:17179869234` |
| [CITE:CAT:p1_int64_add] `p1_int64_add` | `188119110063981590740543491` | `D0:3` + `D0a:4` + `D1_blk:4` + `D3a:1` + `D3c:1` + `D3d:1` + `D3b:1` + `D5_fix:64` + `D5_ext15_add:2` + `D6:8` + `D8:1` |
| [CITE:CAT:p1_int64_and] `p1_int64_and` | `38890781168845773224161280` | `D0a:2` + `D5_fix:17184` + `D6:544` |
| [CITE:CAT:p1_int64_equal] `p1_int64_equal` | `77991538293449537907714052` | `D0:4` + `D0a:3` + `D5_fix:98` + `D5_it:1` + `D5_ext15_lt:1` + `D6:4194337` |
| [CITE:CAT:p1_int64_or] `p1_int64_or` | `281910299112016003334144` | `D5_fix:23616` + `D6:736` |
| [CITE:CAT:p1_int64_select] `p1_int64_select` | `204744595811501175472128` | `D5_fix:17152` + `D6:512` |
| [CITE:CAT:p1_int64_ucompare] `p1_int64_ucompare` | `212772569711307941547130883` | `D0:3` + `D0_sub:2` + `D1_blk:9` + `D3b:1` + `D5_fix:130` + `D5_ext15_lt:2` + `D5_ext15_add:1` + `D6:18` |
| [CITE:CAT:p1_mem_r32_ab13] `p1_mem_r32_ab13` | `764853826024460648448` | `D5_fix:64` + `D6:8` |
| [CITE:CAT:p1_mem_r64_ab6] `p1_mem_r64_ab6` | `619849103156568174817280` | `D5_fix:66` + `D5_it:1` + `D6:4194370` |
| [CITE:CAT:p1_mem_r8_ab6] `p1_mem_r8_ab6` | `619051988422214282756096` | `D5_it:1` + `D6:4194304` |
| [CITE:CAT:p1_mem_w32_ab13] `p1_mem_w32_ab13` | `764853826024460648448` | `D5_fix:64` + `D6:8` |
| [CITE:CAT:p1_mem_w64_ab6] `p1_mem_w64_ab6` | `797114734353892061184` | `D5_fix:66` + `D6:66` |
| [CITE:CAT:p1_mem_w8_ab6] `p1_mem_w8_ab6` | `1238116054340403624482816` | `D5_fix:1` + `D5_it:2` + `D6:8388609` |

#### Table 5.2C: `P2` Per-`2^52`-Draw-Window Exact Breakdown (`M_max = 1`, `0` P2 RAM, `diff = 0`)
| Component | Exact Formula (per `2^52`-draw window) | Gates / Win |
|---|---|---:|
| `p2_bool_turboshake128` | `2^39 * 74624` | `44642371110961152` |
| `p2_ctrl:TS128_misc` | `2^39 * (3*(2+1600)+9+4*314+2*64+3*127)` | `3617393255383040` |
| `p2_ctrl:B0_setup` | `2^40 * (7*154+3*64+96+128+32+64+99+3*514+3846)` | `7781243789770752` |
| `p2_ctrl:oct_mask_base_wb` | `2^49 * (9*128+8*32+154+125+3*106 + 5*154+32+64+32+2*154+128+3*257 + 7*96)` | `2692026677260713984` |
| `p2_ctrl:confirm_w16_out` | `2^39 * (42174+7596+3*3257) + 6*(3*10306+33*154+15*32)` | `32733010914924288` |
| `p2_ctrl:A1_win_ctrl` | `2^39 * 3*(154+125+3+96) + 100000` | `623423093048992` |
| **SUM `p2_ctrl_wb_frame_direct`** | **Exact sum of 5 `p2_ctrl` rows above** | **`2756808253102153120`** |
| `p2_bool_w8_f8_oct` | `2^49 * ((165+2*117+4*69) + 8*(2*154+61+63+3*34))` | `2784913419575230464` |
| `target_compressions` | `(2^40 + 6) * 76759` (`N_44 = 76759`) | `84397413036918538` |
| **TOTAL `P2 / win`** | **`B_ONL / R44_G_WIN = 5670761456825263274`** | **`5670761456825263274`** |

## Appendix A: Exact Exhibited C99 Source (`r44_realiv_v3.c`)
File: `r44_realiv_v3.c` (`256,691` B, `4282` lines, SHA-256 `924b0e18648b4b91b19fde6f04d4f4c4498ba6dc11ade0b4c40187d9a7174ff5`).
```c
/* r44_realiv_v3.c: Freestanding SHA-256 R=44 v3 (05FE+0x1e9a203e Zero-Ordinal Preproc + 2^40 BitSlice DFS + D5/D7 Tightened + M_max=1 w8-in-F_8 8-Way Oct P2) */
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
static u32 g_pp_neg_dw16,g_pp_t9,g_pp_w8_wit,g_pp_f8_keep;
static u32 g_pp_f8_b0,g_pp_f8_b1,g_pp_f8_b2,g_pp_f8_b3,g_pp_f8_b4,g_pp_f8_b5,g_pp_f8_b6,g_pp_f8_b7,g_pp_f8_b8;
static u32 g_pp_f8_b9,g_pp_f8_b10,g_pp_f8_b11;
#define R44_F8_KEEP g_pp_f8_keep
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
typedef struct { u64 w0,w1,w2,w3;} u256_t;
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS        17592186044416ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB           1099511627776ULL
#endif
#define P1_SUB_CAP_Q_HI    160000000000000ULL
#define P1_SUB_CAP_P17_HI  87500000000000ULL
#define P1_SUB_CAP_P18_HI  495000000000000ULL
#define P1_SUB_CAP_EX1_HI  343000000000000ULL
#define P1_SUB_CAP_EQ17    1360000000000ULL
#define P1_SUB_CAP_F13_P   2650000000000ULL
#define P1_SUB_CAP_F13_EX  2750000000000ULL
#ifndef P1_CAP_F16
#define P1_CAP_F16         11932747468285515776ULL
#endif
#ifndef P1_CAP_EQ14
#define P1_CAP_EQ14        144748506773454848ULL
#endif
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14     8u
#endif
#ifndef P1_CAP_R13
#define P1_CAP_R13         23080948090273792ULL
#endif
#ifndef P1_CAP_R12
#define P1_CAP_R12         23080948090273792ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11         23080948090273792ULL
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10         23080948090273792ULL
#endif
#ifndef P1_CAP_F9
#define P1_CAP_F9          23080948090273792ULL
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST      65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST    64u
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
#define R44_MAX_CORES      1u
#define R44_CORE_BANK      1u
#ifndef R44_CAP_W16
#define R44_CAP_W16        8u
#endif
#ifndef R44_CAP_G1
#define R44_CAP_G1         3u
#endif
#ifndef P1_CAP_EXT15_HI
#define P1_CAP_EXT15_HI    0x0000000000000286ULL
#define P1_CAP_EXT15_LO    0xDA80B54CE0000000ULL
#endif
#ifndef P1_RCH_DFS_CAP
#undef P1_RCH_DFS_CAP
#endif
#define P1_RCH_DFS_CAP_V3  67108864u
#ifndef R44_TS_SUB_OUT
#define R44_TS_SUB_OUT     65536u
#endif
#ifndef R44_TS_SUB_IN
#define R44_TS_SUB_IN      8388608u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_W2        0x0000000000000000ULL
#define P1_G_WIN_HI        0x0000000000013A50ULL
#define P1_G_WIN_LO        0xD3154307D0000000ULL
#endif
#ifndef R44_G_WIN_HI
#define R44_G_WIN_HI       0x0090BD8A3C7A3860ULL
#define R44_G_WIN_LO       0x0000000000000000ULL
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
typedef struct {
u32 AL12,AR12,AL11,AR11,AL10,AR10;
u32 EL15,ER15,EL14,ER14;
u32 T1_16_L,T1_16_R,T1_15_L,T1_15_R,T1_14_L,T1_14_R,T1_13_L,T1_13_R;
u32 T1_12_Lb,T1_12_Rb,CE12_Lb,CE12_Rb;
u32 EL13_b,ER13_b;
u32 w17,w18,w16;
u32 t4;
} f16_surv_t;
typedef struct { u8 v;u8 _pad[31];} __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8 v;u8 _pad[31];} __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v;u32 _pad[7];} __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v;u64 _pad[3];} __attribute__((aligned(32))) w256_u64_t;
typedef char _chk_w256_u1_t[(sizeof(w256_u1_t) == 32u) ? 1 : -1];
typedef char _chk_w256_u8_t[(sizeof(w256_u8_t) == 32u) ? 1 : -1];
typedef char _chk_w256_u32_t[(sizeof(w256_u32_t) == 32u) ? 1 : -1];
typedef char _chk_w256_u64_t[(sizeof(w256_u64_t) == 32u) ? 1 : -1];
static f16_surv_t g_surv_f16;
static u64 g_win_n_eq14=0ULL,g_win_n_r13=0ULL,g_win_n_r12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_f9=0ULL;
static u32 g_c_A0=0u,g_c_A1=0u,g_c_A2=0u,g_c_A3=0u,g_c_A4=0u,g_c_A5=0u,g_c_A6=0u,g_c_A7=0u;
static u32 g_c_WL_9=0u,g_c_WL_10=0u,g_c_WL_11=0u,g_c_WL_12=0u,g_c_WL_13=0u,g_c_WL_14=0u,g_c_WL_15=0u;
static u32 g_c_W16=0u,g_c_W17=0u,g_c_W18=0u;
static u32 g_c_DW9=0u,g_c_DW10=0u,g_c_DW11=0u,g_c_DW12=0u;
static u32 g_c_L19_0=0u,g_c_L19_1=0u,g_c_L19_2=0u,g_c_L19_3=0u;
static u32 g_c_L19_4=0u,g_c_L19_5=0u,g_c_L19_6=0u,g_c_L19_7=0u;
static u32 g_c_CW8=0u,g_c_W16C=0u;
static u64 g_win_ext15_hi=0ULL,g_win_ext15_lo=0ULL;
static u32 g_p1_L19_0=0u,g_p1_L19_1=0u,g_p1_L19_2=0u,g_p1_L19_3=0u;
static u32 g_p1_L19_4=0u,g_p1_L19_5=0u,g_p1_L19_6=0u,g_p1_L19_7=0u;
/* g_c_A1MS0, g_c_W16N promoted to w256_u32_t[4] above */
static u32 g_ncores=0u;
static w256_u32_t g_r15_r14_union[8192] __attribute__((aligned(32)));

static w256_u64_t g_ext_reach[64] __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64] __attribute__((aligned(32)));
static w256_u8_t g_ext_stk_su[64] __attribute__((aligned(32)));
static u32 g_win_n_g1=0u;
u8 g_r44_out_m0[128];
u8 g_r44_out_m1[128];
u32 g_r44_found=0u;

#define ALWAYS_INLINE_M static inline __attribute__((always_inline))
ALWAYS_INLINE_M u32 p0_rd_ht_k(u32 i){ return g_pp_ht_k[i]; }
ALWAYS_INLINE_M void p0_wr_ht_k(u32 i,u32 v){ g_pp_ht_k[i]=v; }
ALWAYS_INLINE_M u16 p0_rd_ht_c(u32 i){ return g_pp_ht_c[i]; }
ALWAYS_INLINE_M void p0_wr_ht_c(u32 i,u16 v){ g_pp_ht_c[i]=v; }
ALWAYS_INLINE_M u32 p0_rd_ht_ab(u32 i){ return g_pp_ht_ab[i]; }
ALWAYS_INLINE_M void p0_wr_ht_ab(u32 i,u32 v){ g_pp_ht_ab[i]=v; }
ALWAYS_INLINE_M u32 p0_rd_x3_k(u32 i){ return g_pp_x3_k[i]; }
ALWAYS_INLINE_M void p0_wr_x3_k(u32 i,u32 v){ g_pp_x3_k[i]=v; }
ALWAYS_INLINE_M u16 p0_rd_x3_v(u32 i){ return g_pp_x3_v[i]; }
ALWAYS_INLINE_M void p0_wr_x3_v(u32 i,u16 v){ g_pp_x3_v[i]=v; }
ALWAYS_INLINE_M u32 p0_rd_y3_k(u32 i){ return g_pp_y3_k[i]; }
ALWAYS_INLINE_M void p0_wr_y3_k(u32 i,u32 v){ g_pp_y3_k[i]=v; }
ALWAYS_INLINE_M u16 p0_rd_y3_v(u32 i){ return g_pp_y3_v[i]; }
ALWAYS_INLINE_M void p0_wr_y3_v(u32 i,u16 v){ g_pp_y3_v[i]=v; }
ALWAYS_INLINE_M u32 p0_rd_x3(u32 i){ return g_pp_x3[i]; }
ALWAYS_INLINE_M void p0_wr_x3(u32 i,u32 v){ g_pp_x3[i]=v; }
ALWAYS_INLINE_M u32 p0_rd_y3(u32 i){ return g_pp_y3[i]; }
ALWAYS_INLINE_M void p0_wr_y3(u32 i,u32 v){ g_pp_y3[i]=v; }
ALWAYS_INLINE_M u32 p0_rd_img(u32 i){ return g_pp_img[i]; }
ALWAYS_INLINE_M void p0_wr_img(u32 i,u32 v){ g_pp_img[i]=v; }
ALWAYS_INLINE_M u32 p1_rd_cand(u32 is_r14,u32 i){ return g_r15_r14_union[(is_r14?4096u:0u)+i].v; }
ALWAYS_INLINE_M void p1_wr_cand(u32 is_r14,u32 i,u32 v){ g_r15_r14_union[(is_r14?4096u:0u)+i].v=v; }
ALWAYS_INLINE_M u64 p1_rd_reach(u32 i){ return g_ext_reach[i].v; }
ALWAYS_INLINE_M void p1_wr_reach(u32 i,u64 v){ g_ext_reach[i].v=v; }
ALWAYS_INLINE_M u64 p1_rd_valid(u32 i){ return g_ext_valid[i].v; }
ALWAYS_INLINE_M void p1_wr_valid(u32 i,u64 v){ g_ext_valid[i].v=v; }
ALWAYS_INLINE_M u8 p1_rd_stk(u32 i){ return g_ext_stk_su[i].v; }
ALWAYS_INLINE_M void p1_wr_stk(u32 i,u8 v){ g_ext_stk_su[i].v=v; }
ALWAYS_INLINE_M u32 p1_ext15_lt_cap(void){
  return (g_win_ext15_hi < P1_CAP_EXT15_HI) || (g_win_ext15_hi == P1_CAP_EXT15_HI && g_win_ext15_lo < P1_CAP_EXT15_LO);
}
ALWAYS_INLINE_M void p1_ext15_add(u32 d){
  u64 nl = g_win_ext15_lo + (u64)d;
  if (nl < g_win_ext15_lo) g_win_ext15_hi++;
  g_win_ext15_lo = nl;
}
#define ALWAYS_INLINE static inline __attribute__((always_inline,unused))
#define LOCAL_NOINLINE static __attribute__((noinline))
ALWAYS_INLINE u32 rr32_1(u32 x) { return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rl32_1(u32 x) { return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x) { return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x) { return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x) { return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x) { return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g) { return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c) { return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d) { return s0(w + d) - s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d) { return s1(w + d) - s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx) {
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;
x32=((idx>>4u)&1u)?(x32>>16u):x32;
x32=((idx>>3u)&1u)?(x32>>8u):x32;
x32=((idx>>2u)&1u)?(x32>>4u):x32;
x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k) {
u32 t1=*h + S1(*e) + CH(*e,*f,*g) + k + w;
u32 t2=S0(*a) + MAJ(*a,*b,*c);
*h=*g;*g=*f;*f=*e;*e=*d + t1;
*d=*c;*c=*b;*b=*a;*a=t1 + t2;
}
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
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
} while (0)
#define TS_RND(rc) do { \
_tc0=_k0^_k5^_k10^_k15^_k20;_tc1=_k1^_k6^_k11^_k16^_k21;_tc2=_k2^_k7^_k12^_k17^_k22;_tc3=_k3^_k8^_k13^_k18^_k23;_tc4=_k4^_k9^_k14^_k19^_k24;\
_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);\
_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8^=_td3;_k9^=_td4;\
_k10^=_td0;_k11^=_td1;_k12^=_td2;_k13^=_td3;_k14^=_td4;_k15^=_td0;_k16^=_td1;_k17^=_td2;_k18^=_td3;_k19^=_td4;\
_k20^=_td0;_k21^=_td1;_k22^=_td2;_k23^=_td3;_k24^=_td4;\
TS_RHO_PI_CHI(rc);\
} while (0)
ALWAYS_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3) {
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
LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7) {
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;
g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);
g_rng_root_2=(u64)c4|((u64)c5<<32u);
g_rng_root_3=(u64)c6|((u64)c7<<32u);
}
LOCAL_NOINLINE void turboshake128_block_1344(void) {
u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;
u64 n0=c0 + 1ULL;
u64 z0=(u64)(n0==0ULL);
u64 n1=c1 + z0;
u64 z1=z0&(u64)(n1==0ULL);
u64 n2=c2 + z1;
u64 z2=z1&(u64)(n2==0ULL);
u64 n3=c3 + z2;
g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);
}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
ALWAYS_INLINE u32 bool_add_u32_u16(u32 a,u32 b16) { return a + (b16&0xFFFFu);}
ALWAYS_INLINE u32 bool_add_const32_k(u32 a,u32 k) { return a + k;}
ALWAYS_INLINE u32 bool_s1_54(u32 x) { return s1(x);}
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return s0(x);}
LOCAL_NOINLINE state8_t compress44_reg(state8_t cv,blk16_t blk) {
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
(wt)=s1(wm2) + (wm7) + s0(wm15) + (wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kval));\
} while (0)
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
ALWAYS_INLINE void store_u32_be(u8 *dst,u32 v) {
dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);
dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);
}
typedef struct {
u32 cEL14,cER14,cAL10,cAR10;
u32 EL13_cL,EL13_cR,ne16L,ne16R;
u32 bA9L,bA9R,a1211xL,a1211xR;
u32 AL11,AR11,EL15,ER15,rhs17;
} r44v3_outer_t;
typedef struct {
u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;
u32 CA1,CA2,CE1,CE2;
u32 rhs;
} lsbeq_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx;
u32 e1_cb,e1_ce,e2_cb,e2_ce;
u32 ca1,ca2,ce1,ce2,rhs;
u64 cur;
} bw_stream_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO)     do { u32 _a=(A), _b=(B), _c=(C), _x=_a^_b; (S)=_x^_c; (CO)=(_a&_b)|(_x&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b^1u;}
ALWAYS_INLINE u32 bool_inc15(u32 x) { return (x + 1u)&0x7FFFu;}
ALWAYS_INLINE u32 bool_inc16(u32 x) { return (x + 1u)&0xFFFFu;}
ALWAYS_INLINE u32 bool_lfsr4(u32 x) { return ((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}
ALWAYS_INLINE u32 bool_eq4_1(u32 x) { return (x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}
ALWAYS_INLINE u32 bool_inc17(u32 x) { return (x + 1u)&0x1FFFFu;}
ALWAYS_INLINE u32 bool_inc28(u32 x) { return (x + 1u)&0xFFFFFFFu;}
ALWAYS_INLINE u32 bool_inc30(u32 x) { return (x + 1u)&0x3FFFFFFFu;}
ALWAYS_INLINE u32 bool_S0_64(u32 x) { return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x) { return S1(x);}
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w,u32 br) { return (w^(br<<0u));}
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w,u32 br) { return ((((w^(br<<0u))^(br<<2u))^(br<<4u))^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_2(u32 w,u32 br) { return (w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w,u32 br) { return (w^(br<<1u));}
ALWAYS_INLINE u32 bool_cond_tog_4(u32 w,u32 br) { return (w^(br<<2u));}
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w,u32 br) { return (w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w,u32 br) { return (w^(br<<3u));}
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w,u32 br) { return (w^(br<<5u));}
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w,u32 br) { return (w^(br<<6u));}
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w,u32 br) { return ((((w^(br<<6u))^(br<<12u))^(br<<16u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w,u32 br) { return (w^(br<<7u));}
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w,u32 br) { return (((w^(br<<8u))^(br<<20u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_12(u32 w,u32 br) { return (w^(br<<9u));}
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w,u32 br) { return ((((w^(br<<10u))^(br<<25u))^(br<<27u))^(br<<29u));}
ALWAYS_INLINE u32 bool_cond_tog_14(u32 w,u32 br) { return ((((w^(br<<10u))^(br<<14u))^(br<<19u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_15(u32 w,u32 br) { return (w^(br<<11u));}
ALWAYS_INLINE u32 bool_cond_tog_16(u32 w,u32 br) { return ((w^(br<<12u))^(br<<23u));}
ALWAYS_INLINE u32 bool_cond_tog_17(u32 w,u32 br) { return (w^(br<<13u));}
ALWAYS_INLINE u32 bool_cond_tog_18(u32 w,u32 br) { return ((w^(br<<13u))^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_19(u32 w,u32 br) { return (w^(br<<16u));}
ALWAYS_INLINE u32 bool_cond_tog_20(u32 w,u32 br) { return (w^(br<<17u));}
ALWAYS_INLINE u32 bool_cond_tog_21(u32 w,u32 br) { return (w^(br<<18u));}
ALWAYS_INLINE u32 bool_cond_tog_22(u32 w,u32 br) { return (w^(br<<21u));}
ALWAYS_INLINE u32 bool_cond_tog_23(u32 w,u32 br) { return (w^(br<<22u));}
ALWAYS_INLINE u32 bool_cond_tog_24(u32 w,u32 br) { return ((w^(br<<24u))^(br<<26u));}
ALWAYS_INLINE u32 bool_cond_tog_25(u32 w,u32 br) { return ((w^(br<<27u))^(br<<31u));}
ALWAYS_INLINE u32 bool_cond_tog_26(u32 w,u32 br) { return (w^(br<<28u));}
ALWAYS_INLINE u32 bool_cond_tog_27(u32 w,u32 br) { return (w^(br<<30u));}
static u32 g_f16_ca1,g_f16_ca2,g_f16_ce1,g_f16_ce2;
static u32 g_f16_mar_b,g_f16_mar_x,g_f16_mal_b,g_f16_mal_x;
static u32 g_f16_cer_b,g_f16_cer_e,g_f16_cel_b,g_f16_cel_e,g_f16_rhs16;
static u32 g_f16_h_AL10,g_f16_h_AR10,g_f16_h_EL14,g_f16_h_ER14;
static u32 g_f16_h_T1_13_L,g_f16_h_T1_13_R,g_f16_h_EL13_b,g_f16_h_ER13_b,g_f16_cw17,g_f16_cw18,g_f16_win_w16;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el17_from_er17(u32 er17) { return er17^0x80000200u;}
ALWAYS_INLINE u32 bool_s1_el17_from_er17(u32 s1_er17) { return s1_er17^0x42110048u;}
ALWAYS_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q) { return (cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}
ALWAYS_INLINE u32 bool_pack_cx(u32 p,u32 q) { return ((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}
ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd) { return ((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
ALWAYS_INLINE u32 bool_adv_q(u32 q) { return ((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}
ALWAYS_INLINE u32 bool_snap0_0_00000001(u32 w) { return ((w>>0u)&1u)?(w^0x00000001u):w;}
ALWAYS_INLINE u32 bool_snap0_0_00200015(u32 w) { return ((w>>0u)&1u)?(w^0x00200015u):w;}
ALWAYS_INLINE u32 bool_snap0_0_10000001(u32 w) { return ((w>>0u)&1u)?(w^0x10000001u):w;}
ALWAYS_INLINE u32 bool_snap0_1_00000002(u32 w) { return ((w>>1u)&1u)?(w^0x00000002u):w;}
ALWAYS_INLINE u32 bool_snap0_2_00000004(u32 w) { return ((w>>2u)&1u)?(w^0x00000004u):w;}
ALWAYS_INLINE u32 bool_snap0_3_00000008(u32 w) { return ((w>>3u)&1u)?(w^0x00000008u):w;}
ALWAYS_INLINE u32 bool_snap0_3_00100008(u32 w) { return ((w>>3u)&1u)?(w^0x00100008u):w;}
ALWAYS_INLINE u32 bool_snap0_3_c4100028(u32 w) { return ((w>>3u)&1u)?(w^0xc4100028u):w;}
ALWAYS_INLINE u32 bool_snap0_4_02000110(u32 w) { return ((w>>4u)&1u)?(w^0x02000110u):w;}
ALWAYS_INLINE u32 bool_snap0_5_00000020(u32 w) { return ((w>>5u)&1u)?(w^0x00000020u):w;}
ALWAYS_INLINE u32 bool_snap0_5_04000020(u32 w) { return ((w>>5u)&1u)?(w^0x04000020u):w;}
ALWAYS_INLINE u32 bool_snap0_6_00811040(u32 w) { return ((w>>6u)&1u)?(w^0x00811040u):w;}
ALWAYS_INLINE u32 bool_snap0_6_08200040(u32 w) { return ((w>>6u)&1u)?(w^0x08200040u):w;}
ALWAYS_INLINE u32 bool_snap0_7_00000080(u32 w) { return ((w>>7u)&1u)?(w^0x00000080u):w;}
ALWAYS_INLINE u32 bool_snap0_8_20100100(u32 w) { return ((w>>8u)&1u)?(w^0x20100100u):w;}
ALWAYS_INLINE u32 bool_snap0_9_00000200(u32 w) { return ((w>>9u)&1u)?(w^0x00000200u):w;}
ALWAYS_INLINE u32 bool_snap0_10_00000400(u32 w) { return ((w>>10u)&1u)?(w^0x00000400u):w;}
ALWAYS_INLINE u32 bool_snap0_10_80084400(u32 w) { return ((w>>10u)&1u)?(w^0x80084400u):w;}
ALWAYS_INLINE u32 bool_snap0_11_00000800(u32 w) { return ((w>>11u)&1u)?(w^0x00000800u):w;}
ALWAYS_INLINE u32 bool_snap0_12_00001000(u32 w) { return ((w>>12u)&1u)?(w^0x00001000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_00002000(u32 w) { return ((w>>13u)&1u)?(w^0x00002000u):w;}
ALWAYS_INLINE u32 bool_snap0_13_10002000(u32 w) { return ((w>>13u)&1u)?(w^0x10002000u):w;}
ALWAYS_INLINE u32 bool_snap0_14_00004000(u32 w) { return ((w>>14u)&1u)?(w^0x00004000u):w;}
ALWAYS_INLINE u32 bool_snap0_15_00008000(u32 w) { return ((w>>15u)&1u)?(w^0x00008000u):w;}
ALWAYS_INLINE u32 bool_snap0_16_00010000(u32 w) { return ((w>>16u)&1u)?(w^0x00010000u):w;}
ALWAYS_INLINE u32 bool_snap0_16_80010000(u32 w) { return ((w>>16u)&1u)?(w^0x80010000u):w;}
ALWAYS_INLINE u32 bool_snap0_17_00020000(u32 w) { return ((w>>17u)&1u)?(w^0x00020000u):w;}
ALWAYS_INLINE u32 bool_snap0_18_00040000(u32 w) { return ((w>>18u)&1u)?(w^0x00040000u):w;}
ALWAYS_INLINE u32 bool_snap0_19_08880000(u32 w) { return ((w>>19u)&1u)?(w^0x08880000u):w;}
ALWAYS_INLINE u32 bool_snap0_22_00400000(u32 w) { return ((w>>22u)&1u)?(w^0x00400000u):w;}
ALWAYS_INLINE u32 bool_snap0_24_05000000(u32 w) { return ((w>>24u)&1u)?(w^0x05000000u):w;}
ALWAYS_INLINE u32 bool_snap0_25_02000000(u32 w) { return ((w>>25u)&1u)?(w^0x02000000u):w;}
ALWAYS_INLINE u32 bool_snap0_28_10000000(u32 w) { return ((w>>28u)&1u)?(w^0x10000000u):w;}
ALWAYS_INLINE u32 bool_snap0_29_20000000(u32 w) { return ((w>>29u)&1u)?(w^0x20000000u):w;}
ALWAYS_INLINE u32 bool_snap0_30_40000000(u32 w) { return ((w>>30u)&1u)?(w^0x40000000u):w;}
ALWAYS_INLINE u32 bool_snap0_31_80000000(u32 w) { return ((w>>31u)&1u)?(w^0x80000000u):w;}
ALWAYS_INLINE u32 bool_tog_00000001(u32 w) { return w^0x00000001u;}
ALWAYS_INLINE u32 bool_tog_00000002(u32 w) { return w^0x00000002u;}
ALWAYS_INLINE u32 bool_tog_00000004(u32 w) { return w^0x00000004u;}
ALWAYS_INLINE u32 bool_tog_00000008(u32 w) { return w^0x00000008u;}
ALWAYS_INLINE u32 bool_tog_00000020(u32 w) { return w^0x00000020u;}
ALWAYS_INLINE u32 bool_tog_00000080(u32 w) { return w^0x00000080u;}
ALWAYS_INLINE u32 bool_tog_00000200(u32 w) { return w^0x00000200u;}
ALWAYS_INLINE u32 bool_tog_00000400(u32 w) { return w^0x00000400u;}
ALWAYS_INLINE u32 bool_tog_00000800(u32 w) { return w^0x00000800u;}
ALWAYS_INLINE u32 bool_tog_00001000(u32 w) { return w^0x00001000u;}
ALWAYS_INLINE u32 bool_tog_00002000(u32 w) { return w^0x00002000u;}
ALWAYS_INLINE u32 bool_tog_00004000(u32 w) { return w^0x00004000u;}
ALWAYS_INLINE u32 bool_tog_00008000(u32 w) { return w^0x00008000u;}
ALWAYS_INLINE u32 bool_tog_00010000(u32 w) { return w^0x00010000u;}
ALWAYS_INLINE u32 bool_tog_00020000(u32 w) { return w^0x00020000u;}
ALWAYS_INLINE u32 bool_tog_00040000(u32 w) { return w^0x00040000u;}
ALWAYS_INLINE u32 bool_tog_00100008(u32 w) { return w^0x00100008u;}
ALWAYS_INLINE u32 bool_tog_00200015(u32 w) { return w^0x00200015u;}
ALWAYS_INLINE u32 bool_tog_00400000(u32 w) { return w^0x00400000u;}
ALWAYS_INLINE u32 bool_tog_00811040(u32 w) { return w^0x00811040u;}
ALWAYS_INLINE u32 bool_tog_02000000(u32 w) { return w^0x02000000u;}
ALWAYS_INLINE u32 bool_tog_02000110(u32 w) { return w^0x02000110u;}
ALWAYS_INLINE u32 bool_tog_04000020(u32 w) { return w^0x04000020u;}
ALWAYS_INLINE u32 bool_tog_05000000(u32 w) { return w^0x05000000u;}
ALWAYS_INLINE u32 bool_tog_08200040(u32 w) { return w^0x08200040u;}
ALWAYS_INLINE u32 bool_tog_08880000(u32 w) { return w^0x08880000u;}
ALWAYS_INLINE u32 bool_tog_10000000(u32 w) { return w^0x10000000u;}
ALWAYS_INLINE u32 bool_tog_10000001(u32 w) { return w^0x10000001u;}
ALWAYS_INLINE u32 bool_tog_10002000(u32 w) { return w^0x10002000u;}
ALWAYS_INLINE u32 bool_tog_20000000(u32 w) { return w^0x20000000u;}
ALWAYS_INLINE u32 bool_tog_20100100(u32 w) { return w^0x20100100u;}
ALWAYS_INLINE u32 bool_tog_40000000(u32 w) { return w^0x40000000u;}
ALWAYS_INLINE u32 bool_tog_80000000(u32 w) { return w^0x80000000u;}
ALWAYS_INLINE u32 bool_tog_80010000(u32 w) { return w^0x80010000u;}
ALWAYS_INLINE u32 bool_tog_80084400(u32 w) { return w^0x80084400u;}
ALWAYS_INLINE u32 bool_tog_c4100028(u32 w) { return w^0xc4100028u;}
ALWAYS_INLINE u32 bool_pre18_chk_2(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>2u)&1u,x0=((o.cEL14>>2u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>2u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>2u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>2u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>2u)&1u)&eL,aeR=((o.ne16R>>2u)&1u)&eR;
u32 x4=((o.EL13_cL>>2u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>2u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>2u)&1u)&aL,xaR=((o.a1211xR>>2u)&1u)&aR;
u32 ar11=(o.AR11>>2u)&1u,al11=(o.AL11>>2u)&1u,er15=(o.ER15>>2u)&1u,el15=(o.EL15>>2u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_4(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>4u)&1u,x0=((o.cEL14>>4u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>4u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>4u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>4u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>4u)&1u)&eL,aeR=((o.ne16R>>4u)&1u)&eR;
u32 x4=((o.EL13_cL>>4u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>4u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>4u)&1u)&aL,xaR=((o.a1211xR>>4u)&1u)&aR;
u32 ar11=(o.AR11>>4u)&1u,al11=(o.AL11>>4u)&1u,er15=(o.ER15>>4u)&1u,el15=(o.EL15>>4u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_12(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>12u)&1u,x0=((o.cEL14>>12u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>12u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>12u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>12u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>12u)&1u)&eL,aeR=((o.ne16R>>12u)&1u)&eR;
u32 x4=((o.EL13_cL>>12u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>12u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>12u)&1u)&aL,xaR=((o.a1211xR>>12u)&1u)&aR;
u32 ar11=(o.AR11>>12u)&1u,al11=(o.AL11>>12u)&1u,er15=(o.ER15>>12u)&1u,el15=(o.EL15>>12u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_14(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>14u)&1u,x0=((o.cEL14>>14u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>14u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>14u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>14u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>14u)&1u)&eL,aeR=((o.ne16R>>14u)&1u)&eR;
u32 x4=((o.EL13_cL>>14u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>14u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>14u)&1u)&aL,xaR=((o.a1211xR>>14u)&1u)&aR;
u32 ar11=(o.AR11>>14u)&1u,al11=(o.AL11>>14u)&1u,er15=(o.ER15>>14u)&1u,el15=(o.EL15>>14u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_15(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>15u)&1u,x0=((o.cEL14>>15u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>15u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>15u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>15u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>15u)&1u)&eL,aeR=((o.ne16R>>15u)&1u)&eR;
u32 x4=((o.EL13_cL>>15u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>15u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>15u)&1u)&aL,xaR=((o.a1211xR>>15u)&1u)&aR;
u32 ar11=(o.AR11>>15u)&1u,al11=(o.AL11>>15u)&1u,er15=(o.ER15>>15u)&1u,el15=(o.EL15>>15u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_16(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>16u)&1u,x0=((o.cEL14>>16u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>16u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>16u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>16u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>16u)&1u)&eL,aeR=((o.ne16R>>16u)&1u)&eR;
u32 x4=((o.EL13_cL>>16u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>16u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>16u)&1u)&aL,xaR=((o.a1211xR>>16u)&1u)&aR;
u32 ar11=(o.AR11>>16u)&1u,al11=(o.AL11>>16u)&1u,er15=(o.ER15>>16u)&1u,el15=(o.EL15>>16u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_17(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>17u)&1u,x0=((o.cEL14>>17u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>17u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>17u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>17u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>17u)&1u)&eL,aeR=((o.ne16R>>17u)&1u)&eR;
u32 x4=((o.EL13_cL>>17u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>17u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>17u)&1u)&aL,xaR=((o.a1211xR>>17u)&1u)&aR;
u32 ar11=(o.AR11>>17u)&1u,al11=(o.AL11>>17u)&1u,er15=(o.ER15>>17u)&1u,el15=(o.EL15>>17u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_19(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>19u)&1u,x0=((o.cEL14>>19u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>19u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>19u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>19u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>19u)&1u)&eL,aeR=((o.ne16R>>19u)&1u)&eR;
u32 x4=((o.EL13_cL>>19u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>19u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>19u)&1u)&aL,xaR=((o.a1211xR>>19u)&1u)&aR;
u32 ar11=(o.AR11>>19u)&1u,al11=(o.AL11>>19u)&1u,er15=(o.ER15>>19u)&1u,el15=(o.EL15>>19u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_20(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>20u)&1u,x0=((o.cEL14>>20u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>20u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>20u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>20u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>20u)&1u)&eL,aeR=((o.ne16R>>20u)&1u)&eR;
u32 x4=((o.EL13_cL>>20u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>20u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>20u)&1u)&aL,xaR=((o.a1211xR>>20u)&1u)&aR;
u32 ar11=(o.AR11>>20u)&1u,al11=(o.AL11>>20u)&1u,er15=(o.ER15>>20u)&1u,el15=(o.EL15>>20u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_21(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>21u)&1u,x0=((o.cEL14>>21u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>21u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>21u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>21u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>21u)&1u)&eL,aeR=((o.ne16R>>21u)&1u)&eR;
u32 x4=((o.EL13_cL>>21u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>21u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>21u)&1u)&aL,xaR=((o.a1211xR>>21u)&1u)&aR;
u32 ar11=(o.AR11>>21u)&1u,al11=(o.AL11>>21u)&1u,er15=(o.ER15>>21u)&1u,el15=(o.EL15>>21u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_23(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>23u)&1u,x0=((o.cEL14>>23u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>23u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>23u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>23u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>23u)&1u)&eL,aeR=((o.ne16R>>23u)&1u)&eR;
u32 x4=((o.EL13_cL>>23u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>23u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>23u)&1u)&aL,xaR=((o.a1211xR>>23u)&1u)&aR;
u32 ar11=(o.AR11>>23u)&1u,al11=(o.AL11>>23u)&1u,er15=(o.ER15>>23u)&1u,el15=(o.EL15>>23u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_25(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>25u)&1u,x0=((o.cEL14>>25u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>25u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>25u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>25u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>25u)&1u)&eL,aeR=((o.ne16R>>25u)&1u)&eR;
u32 x4=((o.EL13_cL>>25u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>25u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>25u)&1u)&aL,xaR=((o.a1211xR>>25u)&1u)&aR;
u32 ar11=(o.AR11>>25u)&1u,al11=(o.AL11>>25u)&1u,er15=(o.ER15>>25u)&1u,el15=(o.EL15>>25u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_26(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>26u)&1u,x0=((o.cEL14>>26u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>26u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>26u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>26u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>26u)&1u)&eL,aeR=((o.ne16R>>26u)&1u)&eR;
u32 x4=((o.EL13_cL>>26u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>26u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>26u)&1u)&aL,xaR=((o.a1211xR>>26u)&1u)&aR;
u32 ar11=(o.AR11>>26u)&1u,al11=(o.AL11>>26u)&1u,er15=(o.ER15>>26u)&1u,el15=(o.EL15>>26u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_27(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>27u)&1u,x0=((o.cEL14>>27u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>27u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>27u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>27u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>27u)&1u)&eL,aeR=((o.ne16R>>27u)&1u)&eR;
u32 x4=((o.EL13_cL>>27u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>27u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>27u)&1u)&aL,xaR=((o.a1211xR>>27u)&1u)&aR;
u32 ar11=(o.AR11>>27u)&1u,al11=(o.AL11>>27u)&1u,er15=(o.ER15>>27u)&1u,el15=(o.EL15>>27u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_28(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>28u)&1u,x0=((o.cEL14>>28u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>28u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>28u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>28u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>28u)&1u)&eL,aeR=((o.ne16R>>28u)&1u)&eR;
u32 x4=((o.EL13_cL>>28u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>28u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>28u)&1u)&aL,xaR=((o.a1211xR>>28u)&1u)&aR;
u32 ar11=(o.AR11>>28u)&1u,al11=(o.AL11>>28u)&1u,er15=(o.ER15>>28u)&1u,el15=(o.EL15>>28u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_29(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>29u)&1u,x0=((o.cEL14>>29u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>29u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>29u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>29u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>29u)&1u)&eL,aeR=((o.ne16R>>29u)&1u)&eR;
u32 x4=((o.EL13_cL>>29u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>29u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>29u)&1u)&aL,xaR=((o.a1211xR>>29u)&1u)&aR;
u32 ar11=(o.AR11>>29u)&1u,al11=(o.AL11>>29u)&1u,er15=(o.ER15>>29u)&1u,el15=(o.EL15>>29u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_31(r44v3_outer_t o,u32 cs,u32 w18) {
u32 u=(w18>>31u)&1u,x0=((o.cEL14>>31u)&1u)^((cs>>0u)&1u),x1=((o.cER14>>31u)&1u)^((cs>>1u)&1u);
u32 x2=((o.cAL10>>31u)&1u)^((cs>>2u)&1u),x3=((o.cAR10>>31u)&1u)^((cs>>3u)&1u);
u32 eL=x0^u,eR=x1^u,aL=x2^u,aR=x3^u,aeL=((o.ne16L>>31u)&1u)&eL,aeR=((o.ne16R>>31u)&1u)&eR;
u32 x4=((o.EL13_cL>>31u)&1u)^((cs>>4u)&1u),x5=((o.EL13_cR>>31u)&1u)^((cs>>5u)&1u);
u32 ebL=x4^aeL,ebR=x5^aeR,xaL=((o.a1211xL>>31u)&1u)&aL,xaR=((o.a1211xR>>31u)&1u)&aR;
u32 ar11=(o.AR11>>31u)&1u,al11=(o.AL11>>31u)&1u,er15=(o.ER15>>31u)&1u,el15=(o.EL15>>31u)&1u;
return (aeL<<0u)|(aeR<<1u)|(ebL<<2u)|(ebR<<3u)|(xaL<<4u)|(xaR<<5u)|((ar11&aR)<<6u)|((ar11^aR)<<7u)|((al11&aL)<<8u)|((al11^aL)<<9u)|((er15&eR)<<10u)|((el15&eL)<<11u)|(x0<<24u)|(x1<<25u)|(x2<<26u)|(x3<<27u)|(x4<<28u)|(x5<<29u);}
ALWAYS_INLINE u32 bool_pre18_chk_dual_0(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_1(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_3(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_5(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_6(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_7(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_8(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_9(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_10(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_11(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_13(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_18(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_22(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_24(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_pre18_chk_dual_30(r44v3_outer_t o,u32 cs) {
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
ALWAYS_INLINE u32 bool_post17_qctx_0(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>0u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>0u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>0u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>0u)&1u)^((o.EL15>>0u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_0(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>0u)&1u,el15=(o.EL15>>0u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_1(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>1u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>1u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>1u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>1u)&1u)^((o.EL15>>1u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_1(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>1u)&1u,el15=(o.EL15>>1u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_3(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>3u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>3u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>3u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>3u)&1u)^((o.EL15>>3u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_3(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>3u)&1u,el15=(o.EL15>>3u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_6(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>6u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>6u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>6u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>6u)&1u)^((o.EL15>>6u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_6(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>6u)&1u,el15=(o.EL15>>6u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_qctx_13(r44v3_outer_t o,u32 cs,u32 pd) {
u32 k8L=((o.bA9L>>13u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>13u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>13u)&1u);
u32 d_bok=(((pd>>7u)&1u)^((pd>>9u)&1u))^(((o.ER15>>13u)&1u)^((o.EL15>>13u)&1u));
return (k8L<<0u)|(k8R<<1u)|(k_rhs<<2u)|(d_bok<<3u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_q_13(r44v3_outer_t o,u32 cs,u32 p,u32 qctx) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,k8L=qctx&1u,k8R=(qctx>>1u)&1u,k_rhs=(qctx>>2u)&1u,d_bok=(qctx>>3u)&1u;
u32 x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7,tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>13u)&1u,el15=(o.EL15>>13u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^d_bok;
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_5(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>5u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>5u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>5u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>5u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_5(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>5u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>5u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_7(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>7u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>7u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>7u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>7u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_7(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>7u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>7u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_8(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>8u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>8u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>8u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>8u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_8(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>8u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>8u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_9(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>9u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>9u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>9u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>9u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_9(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>9u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>9u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_10(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>10u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>10u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>10u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>10u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_10(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>10u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>10u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_11(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>11u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>11u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>11u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>11u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_11(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>11u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>11u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_18(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>18u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>18u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>18u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>18u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_18(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>18u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>18u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_22(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>22u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>22u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>22u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>22u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_22(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>22u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>22u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_24(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>24u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>24u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>24u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>24u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_24(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>24u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>24u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_p18ctx_30(r44v3_outer_t o,u32 cs,u32 w17) {
u32 u=(w17>>30u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u;
u32 k8L=((o.bA9L>>30u)&1u)^((cs>>8u)&1u),k8R=((o.bA9R>>30u)&1u)^((cs>>10u)&1u);
u32 k_rhs=((cs>>12u)&1u)^((o.rhs17>>30u)&1u);
return (k6<<0u)|(k7<<1u)|(k8L<<2u)|(k8R<<3u)|(k_rhs<<4u);}
ALWAYS_INLINE u32 bool_post17_chk1_p18_30(r44v3_outer_t o,u32 cs,u32 p,u32 ctx) {
u32 k6=ctx&1u,k7=(ctx>>1u)&1u,k8L=(ctx>>2u)&1u,k8R=(ctx>>3u)&1u,k_rhs=(ctx>>4u)&1u;
u32 eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7,tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>30u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>30u)&1u)^1u)&eL);
u32 bok=k_rhs^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_4(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>4u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>4u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>4u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>4u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>4u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>4u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_12(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>12u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>12u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>12u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>12u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>12u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>12u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_14(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>14u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>14u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>14u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>14u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>14u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>14u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_15(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>15u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>15u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>15u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>15u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>15u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>15u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_19(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>19u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>19u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>19u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>19u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>19u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>19u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_20(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>20u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>20u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>20u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>20u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>20u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>20u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_21(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>21u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>21u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>21u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>21u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>21u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>21u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_23(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>23u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>23u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>23u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>23u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>23u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>23u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_26(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>26u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>26u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>26u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>26u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>26u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>26u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_27(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>27u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>27u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>27u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>27u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>27u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>27u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_28(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>28u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>28u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>28u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>28u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>28u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>28u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk1_31(r44v3_outer_t o,u32 cs,u32 p,u32 w17) {
u32 u=(w17>>31u)&1u,k6=((cs>>6u)&1u)^u,k7=((cs>>7u)&1u)^u,eL=((p>>2u)&1u)^k6,eR=((p>>3u)&1u)^k7;
u32 k8L=((o.bA9L>>31u)&1u)^((cs>>8u)&1u),tL=eL^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>31u)&1u)^((cs>>10u)&1u),tR=eR^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 majR=((p>>6u)&1u)^(((p>>7u)&1u)&aR),majL=((p>>8u)&1u)^(((p>>9u)&1u)&aL);
u32 chR=((p>>10u)&1u)^((((o.ER15>>31u)&1u)^1u)&eR),chL=((p>>11u)&1u)^((((o.EL15>>31u)&1u)^1u)&eL);
u32 bok=(((cs>>12u)&1u)^((o.rhs17>>31u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u));
return (eL<<0u)|(eR<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u)|(bok<<8u)|(k6<<24u)|(k7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_2(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>2u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>2u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>2u)&1u,el15=(o.EL15>>2u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>2u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_16(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>16u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>16u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>16u)&1u,el15=(o.EL15>>16u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>16u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_17(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>17u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>17u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>17u)&1u,el15=(o.EL15>>17u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>17u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_25(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>25u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>25u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>25u)&1u,el15=(o.EL15>>25u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>25u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_post17_chk_dual_pack_29(r44v3_outer_t o,u32 cs,u32 p) {
u32 cs6=(cs>>6u)&1u,cs7=(cs>>7u)&1u,x6=((p>>2u)&1u)^cs6,x7=((p>>3u)&1u)^cs7;
u32 k8L=((o.bA9L>>29u)&1u)^((cs>>8u)&1u),tL=x6^k8L,x9=tL^((p>>4u)&1u),aL=x9^((cs>>9u)&1u);
u32 k8R=((o.bA9R>>29u)&1u)^((cs>>10u)&1u),tR=x7^k8R,x11=tR^((p>>5u)&1u),aR=x11^((cs>>11u)&1u);
u32 mRx=(p>>7u)&1u,mLx=(p>>9u)&1u,er15=(o.ER15>>29u)&1u,el15=(o.EL15>>29u)&1u;
u32 majR=((p>>6u)&1u)^(mRx&aR),majL=((p>>8u)&1u)^(mLx&aL),chR=((p>>10u)&1u)^((er15^1u)&x7),chL=((p>>11u)&1u)^((el15^1u)&x6);
u32 bok0=(((cs>>12u)&1u)^((o.rhs17>>29u)&1u))^(((majR^chL)^(majL^1u))^(chR^1u)),bok1=bok0^((mRx^mLx)^(er15^el15));
u32 q0=(x6<<0u)|(x7<<1u)|(tL<<2u)|(tR<<3u)|(majR<<4u)|(majL<<5u)|(chR<<6u)|(chL<<7u);
u32 q1=((x6^1u)<<0u)|((x7^1u)<<1u)|((tL^1u)<<2u)|((tR^1u)<<3u)|((majR^mRx)<<4u)|((majL^mLx)<<5u)|((chR^(er15^1u))<<6u)|((chL^(el15^1u))<<7u);
return q0|(q1<<8u)|(bok0<<16u)|(bok1<<17u)|(cs6<<24u)|(cs7<<25u)|(k8L<<26u)|(x9<<27u)|(k8R<<28u)|(x11<<29u);}
ALWAYS_INLINE u32 bool_slice1_carry_0(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_1(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_2(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_3(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_4(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_5(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_6(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_7(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_8(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_9(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_10(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_11(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_12(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_13(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_14(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_15(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_16(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_17(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_18(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_19(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_20(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_21(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_22(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_23(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_24(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_25(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_26(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_27(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_28(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_29(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_slice1_carry_30(r44v3_outer_t o,u32 cm,u32 cx,u32 w17,u32 w18) {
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
return (b0<<0u)|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u)|(b6<<6u)|(b7<<7u)|(b8<<8u)|(b9<<9u)|(b10<<10u)|(b11<<11u)|(nc0<<12u)|(nc1<<13u)|(nc2<<14u);}
ALWAYS_INLINE u32 bool_f13_step_0(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_0(u32 st,u32 cw) { return bool_f13_step_0(st,(cw>>0u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_1(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_1(u32 st,u32 cw) { return bool_f13_step_1(st,(cw>>1u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_2(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_2(u32 st,u32 cw) { return bool_f13_step_2(st,(cw>>2u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_3(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_3(u32 st,u32 cw) { return bool_f13_step_3(st,(cw>>3u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_4(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_4(u32 st,u32 cw) { return bool_f13_step_4(st,(cw>>4u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_5(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_5(u32 st,u32 cw) { return bool_f13_step_5(st,(cw>>5u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_6(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_6(u32 st,u32 cw) { return bool_f13_step_6(st,(cw>>6u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_7(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_7(u32 st,u32 cw) { return bool_f13_step_7(st,(cw>>7u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_8(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_8(u32 st,u32 cw) { return bool_f13_step_8(st,(cw>>8u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_9(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_9(u32 st,u32 cw) { return bool_f13_step_9(st,(cw>>9u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_10(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_10(u32 st,u32 cw) { return bool_f13_step_10(st,(cw>>10u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_11(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_11(u32 st,u32 cw) { return bool_f13_step_11(st,(cw>>11u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_12(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_12(u32 st,u32 cw) { return bool_f13_step_12(st,(cw>>12u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_13(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_13(u32 st,u32 cw) { return bool_f13_step_13(st,(cw>>13u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_14(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_14(u32 st,u32 cw) { return bool_f13_step_14(st,(cw>>14u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_15(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_15(u32 st,u32 cw) { return bool_f13_step_15(st,(cw>>15u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_16(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_16(u32 st,u32 cw) { return bool_f13_step_16(st,(cw>>16u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_17(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_17(u32 st,u32 cw) { return bool_f13_step_17(st,(cw>>17u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_18(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_18(u32 st,u32 cw) { return bool_f13_step_18(st,(cw>>18u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_19(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_19(u32 st,u32 cw) { return bool_f13_step_19(st,(cw>>19u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_20(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_20(u32 st,u32 cw) { return bool_f13_step_20(st,(cw>>20u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_21(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_21(u32 st,u32 cw) { return bool_f13_step_21(st,(cw>>21u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_22(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_22(u32 st,u32 cw) { return bool_f13_step_22(st,(cw>>22u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_23(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_23(u32 st,u32 cw) { return bool_f13_step_23(st,(cw>>23u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_24(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_24(u32 st,u32 cw) { return bool_f13_step_24(st,(cw>>24u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_25(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_25(u32 st,u32 cw) { return bool_f13_step_25(st,(cw>>25u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_26(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_26(u32 st,u32 cw) { return bool_f13_step_26(st,(cw>>26u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_27(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_27(u32 st,u32 cw) { return bool_f13_step_27(st,(cw>>27u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_28(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_28(u32 st,u32 cw) { return bool_f13_step_28(st,(cw>>28u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_29(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_29(u32 st,u32 cw) { return bool_f13_step_29(st,(cw>>29u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_30(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_30(u32 st,u32 cw) { return bool_f13_step_30(st,(cw>>30u)&1u);}
ALWAYS_INLINE u32 bool_f13_step_31(u32 st,u32 u) {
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
return (ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}
ALWAYS_INLINE u32 bool_f13_step_w_31(u32 st,u32 cw) { return bool_f13_step_31(st,(cw>>31u)&1u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u) {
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
if (u==0u) {
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);
nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);
nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);
nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
} else {
nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;
nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;
nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;
nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u) {
u64 v=v_nxt;
if (u==0u) {
{ u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}
{ u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}
{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}
{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}
{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}
{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}
{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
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
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st) {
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
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
bw_stream_t st;
st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;
st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;
st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;
st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;
st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;
st.cur=1ULL<<32u;
return st;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b < 32u;b++) st=bw_step1_free_u32(st);
return (st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 is_r14,u32 out_cap,u32 d_max,u32 max_iters) {
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;
u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;
u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;
u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;
u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;
u64 cur=1ULL<<32u;
p1_wr_reach(0u,cur);
for (u32 b=0u;b < 32u;b++) {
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
p1_wr_reach(b + 1u,cur);
if (!cur) return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);
a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);
e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);
e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);
ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);
ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);
}
u64 vnext=p1_rd_reach(32u);
p1_wr_valid(32u,vnext);
for (u32 step=0u;step < 32u;step++) {
u32 b=31u - step;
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
vnext=p1_rd_reach(b)&rev;
p1_wr_valid(b,vnext);
}
if ((p1_rd_valid(0u)&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u,iters=0u;
p1_wr_stk(0u,2u);
for (u32 iter=0u;iter < max_iters&&sp<=32u;iter++) {
iters=iter + 1u;
if (sp==32u) {
if (vis>=d_max) { high_deg=1u;break;}
vis++;
u32 w=0u - acc;
u32 ok=0u;
if (fmode==15u) {
ok=(((ds0_add(w,R44_DW15) + R44_DW14)&P1_FIBER_MASK)==0u)?1u:0u;
} else if (fmode==14u) {
ok=(((ds0_add(w,R44_DW14) + R44_DW13 - B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if (ok&&cnt < out_cap) p1_wr_cand(is_r14,cnt++,w);
sp--;acc<<=1u;
a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);
a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);
e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);
e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);
ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);
ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);
continue;
}
u32 packed=(u32)p1_rd_stk(sp);
u32 u=packed>>6u;
if (u>=2u) {
sp--;
if (sp<=32u) {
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
u32 s=packed&63u;
p1_wr_stk(sp,(u8)(((u + 1u)<<6u)|s));
u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u) + u + c_a1,sa2=(ca2_w&1u) + u + c_a2;
u32 se1=(ce1_w&1u) + u + c_e1,se2=(ce2_w&1u) + u + c_e2;
u32 sum_u=6u + (s&3u)
+ ((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+ ((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
- ((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
- ((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
- (rhs_w&1u);
if ((sum_u&1u)==0u) {
u32 nceq=((sum_u>>1u) - 2u)&3u;
u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);
u32 sw=(nceq<<4u)|lane;
if (bit_u64_const(p1_rd_valid(sp + 1u),sw)) {
sp++;
p1_wr_stk(sp,(u8)((lane<<2u)|nceq));
acc=(acc>>1u)|(u<<31u);
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);
a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);
e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);
e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);
ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);
ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);
}
}
}
if (fmode==15u) p1_ext15_add(iters);
if (high_deg||sp<=32u) return 0u;
return cnt;
}
/* Scalar zero-RAM 5x u64 byte getter/setter (idx in 0..32, zero dynamic array access!) */
ALWAYS_INLINE u32 rch_bit8_const(u32 x,u32 idx) {
x=((idx>>2u)&1u)?(x>>4u):x;
x=((idx>>1u)&1u)?(x>>2u):x;
x=(idx&1u)?(x>>1u):x;
return x&1u;
}
ALWAYS_INLINE u32 rch_get_b(u64 w0,u64 w1,u64 w2,u64 w3,u32 w4,u32 idx) {
u64 q=(idx<8u)?w0:(idx<16u)?w1:(idx<24u)?w2:(idx<32u)?w3:(u64)w4;
u32 k=(idx&7u)<<3u;
u32 x=(k&32u)?(u32)(q>>32u):(u32)q;
x=(k&16u)?(x>>16u):x;
x=(k&8u)?(x>>8u):x;
return x&0xFFu;
}
ALWAYS_INLINE void rch_set_b(u64 *w0,u64 *w1,u64 *w2,u64 *w3,u32 *w4,u32 idx,u32 val) {
u32 lo=idx&7u;
u64 sh=1ULL;
sh=(lo&4u)?(sh<<32u):sh;
sh=(lo&2u)?(sh<<16u):sh;
sh=(lo&1u)?(sh<<8u):sh;
u64 v=(u64)(val&0xFFu);
v=(lo&4u)?(v<<32u):v;
v=(lo&2u)?(v<<16u):v;
v=(lo&1u)?(v<<8u):v;
u64 m=0xFFULL;
m=(lo&4u)?(m<<32u):m;
m=(lo&2u)?(m<<16u):m;
m=(lo&1u)?(m<<8u):m;
(void)sh;
if (idx<8u) *w0=(*w0&~m)|v;
else if (idx<16u) *w1=(*w1&~m)|v;
else if (idx<24u) *w2=(*w2&~m)|v;
else if (idx<32u) *w3=(*w3&~m)|v;
else *w4=(u32)(val&0xFFu);
}
ALWAYS_INLINE u32 rch_step_mask(u32 cur,u32 rb,u32 lb,u32 rhb,u32 c1,u32 e1,u32 c2,u32 e2) {
u32 nxt=0u;
for (u32 st=0u;st < 8u;st++) {
if (((cur>>st)&1u)==0u) continue;
u32 bR=(st>>2u)&1u,bL=(st>>1u)&1u,bS=st&1u;
for (u32 u=0u;u < 2u;u++) {
u32 dR=rb - u - bR,dL=lb - u - bL;
u32 nbR=(dR>>31u)&1u,nbL=(dL>>31u)&1u;
u32 df=(c2^(e2&(dR&1u))) - (c1^(e1&(dL&1u))) - bS;
if ((df&1u)==rhb) {
u32 nbS=(df>>31u)&1u;
nxt|=1u<<((nbR<<2u)|(nbL<<1u)|nbS);
}
}
}
return nxt;
}
ALWAYS_INLINE u32 rch_rev_mask(u32 reach_b,u32 nxt_valid,u32 rb,u32 lb,u32 rhb,u32 c1,u32 e1,u32 c2,u32 e2) {
u32 rev=0u;
for (u32 st=0u;st < 8u;st++) {
if (((reach_b>>st)&1u)==0u) continue;
u32 bR=(st>>2u)&1u,bL=(st>>1u)&1u,bS=st&1u;
for (u32 u=0u;u < 2u;u++) {
u32 dR=rb - u - bR,dL=lb - u - bL;
u32 nbR=(dR>>31u)&1u,nbL=(dL>>31u)&1u;
u32 df=(c2^(e2&(dR&1u))) - (c1^(e1&(dL&1u))) - bS;
if ((df&1u)==rhb) {
u32 nbS=(df>>31u)&1u;
if ((nxt_valid>>((nbR<<2u)|(nbL<<1u)|nbS))&1u) { rev|=1u<<st;break; }
}
}
}
return rev;
}
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt) {
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;
u64 rw0=1ULL,rw1=0ULL,rw2=0ULL,rw3=0ULL;u32 rw4=0u;
u32 cur=1u;
u32 rb_w=cer_md,lb_w=cel,rh_w=rhs,c1_w=ec1,e1_w=ee1,c2_w=ec2,e2_w=ee2;
for (u32 b=0u;b < 32u;b++) {
u32 nxt=rch_step_mask(cur,rb_w&1u,lb_w&1u,rh_w&1u,c1_w&1u,e1_w&1u,c2_w&1u,e2_w&1u);
rch_set_b(&rw0,&rw1,&rw2,&rw3,&rw4,b + 1u,nxt);
if (!nxt) return res;
cur=nxt;
rb_w=rr32_1(rb_w);lb_w=rr32_1(lb_w);rh_w=rr32_1(rh_w);
c1_w=rr32_1(c1_w);e1_w=rr32_1(e1_w);c2_w=rr32_1(c2_w);e2_w=rr32_1(e2_w);
}
u64 vw0=0ULL,vw1=0ULL,vw2=0ULL,vw3=0ULL;u32 vw4=cur;
u32 vn=cur;
for (u32 step=0u;step < 32u;step++) {
u32 b=31u - step;
rb_w=rl32_1(rb_w);lb_w=rl32_1(lb_w);rh_w=rl32_1(rh_w);
c1_w=rl32_1(c1_w);e1_w=rl32_1(e1_w);c2_w=rl32_1(c2_w);e2_w=rl32_1(e2_w);
u32 rb_in=rch_get_b(rw0,rw1,rw2,rw3,rw4,b);
vn=rch_rev_mask(rb_in,vn,rb_w&1u,lb_w&1u,rh_w&1u,c1_w&1u,e1_w&1u,c2_w&1u,e2_w&1u);
rch_set_b(&vw0,&vw1,&vw2,&vw3,&vw4,b,vn);
}
if ((vn&1u)==0u) return res;
/* Reuse rw0..rw4 to pack (u<<3)|st per level (max 5 bits -> fits cleanly in 8 bits!) */
u64 sw0=0ULL,sw1=0ULL,sw2=0ULL,sw3=0ULL;u32 sw4=0u;
u32 sp=0u,acc=0u;
for (u32 nodes=0u;nodes < P1_RCH_DFS_CAP_V3;nodes++) {
if (sp==32u) {
u32 w=acc;
if (((ds0_add(w,dW) - ytgt)&P1_FIBER_MASK)==0u) { res.ok=1u;res.w=w;return res; }
sp--;acc<<=1u;
rb_w=rl32_1(rb_w);lb_w=rl32_1(lb_w);rh_w=rl32_1(rh_w);
c1_w=rl32_1(c1_w);e1_w=rl32_1(e1_w);c2_w=rl32_1(c2_w);e2_w=rl32_1(e2_w);
continue;
}
u32 pk=rch_get_b(sw0,sw1,sw2,sw3,sw4,sp);
u32 u=pk>>3u;
if (u>=2u) {
if (sp==0u) return res;
sp--;acc<<=1u;
rb_w=rl32_1(rb_w);lb_w=rl32_1(lb_w);rh_w=rl32_1(rh_w);
c1_w=rl32_1(c1_w);e1_w=rl32_1(e1_w);c2_w=rl32_1(c2_w);e2_w=rl32_1(e2_w);
continue;
}
u32 st=pk&7u;
rch_set_b(&sw0,&sw1,&sw2,&sw3,&sw4,sp,((u + 1u)<<3u)|st);
u32 bR=(st>>2u)&1u,bL=(st>>1u)&1u,bS=st&1u;
u32 dR=(rb_w&1u) - u - bR,dL=(lb_w&1u) - u - bL;
u32 df=((c2_w&1u)^((e2_w&1u)&(dR&1u))) - ((c1_w&1u)^((e1_w&1u)&(dL&1u))) - bS;
if ((df&1u)==(rh_w&1u)) {
u32 nst=(((dR>>31u)&1u)<<2u)|(((dL>>31u)&1u)<<1u)|((df>>31u)&1u);
if (rch_bit8_const(rch_get_b(vw0,vw1,vw2,vw3,vw4,sp + 1u),nst)) {
sp++;rch_set_b(&sw0,&sw1,&sw2,&sw3,&sw4,sp,nst);
acc=(acc>>1u)|(u<<31u);
rb_w=rr32_1(rb_w);lb_w=rr32_1(lb_w);rh_w=rr32_1(rh_w);
c1_w=rr32_1(c1_w);e1_w=rr32_1(e1_w);c2_w=rr32_1(c2_w);e2_w=rr32_1(e2_w);
}
}
}
res.cap_hit=1u;
return res;
}
LOCAL_NOINLINE root1_t find_f9_wit(u32 d9,u32 tgt,u32 start_w) {
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
u32 w=start_w;
for (u32 hi=0u;hi < 65536u;hi++) {
for (u32 lo=0u;lo < 65536u;lo++) {
if (((ds0_add(w,d9) - tgt)&P1_FIBER_MASK)==0u) {
res.ok=1u;res.w=w;return res;
}
w++;
}
}
return res;
}
LOCAL_NOINLINE u32 verify_phase1_core_r44(const u32 S8[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 w17_core,u32 w18_core) {
u32 L[8],R[8];
L[0]=S8[0];L[1]=S8[1];L[2]=S8[2];L[3]=S8[3];L[4]=S8[4];L[5]=S8[5];L[6]=S8[6];L[7]=S8[7];
R[0]=S8[0];R[1]=S8[1];R[2]=S8[2];R[3]=S8[3];R[4]=S8[4];R[5]=S8[5];R[6]=S8[6];R[7]=S8[7];
#define V44_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
} while (0)
V44_STEP(SHA256_K_8,WL[8],WR[8]);V44_STEP(SHA256_K_9,WL[9],WR[9]);V44_STEP(SHA256_K_10,WL[10],WR[10]);
V44_STEP(SHA256_K_11,WL[11],WR[11]);V44_STEP(SHA256_K_12,WL[12],WR[12]);V44_STEP(SHA256_K_13,WL[13],WR[13]);
V44_STEP(SHA256_K_14,WL[14],WR[14]);V44_STEP(SHA256_K_15,WL[15],WR[15]);
V44_STEP(SHA256_K_16,w16_core,w16_core + R44_DW16);
V44_STEP(SHA256_K_17,w17_core,w17_core + R44_DW17);
V44_STEP(SHA256_K_18,w18_core,w18_core + R44_DW18);
g_p1_L19_0=L[0];g_p1_L19_1=L[1];g_p1_L19_2=L[2];g_p1_L19_3=L[3];
g_p1_L19_4=L[4];g_p1_L19_5=L[5];g_p1_L19_6=L[6];g_p1_L19_7=L[7];
V44_STEP(SHA256_K_19,R44_W19_L,R44_W19_L + R44_DW19);
V44_STEP(SHA256_K_20,R44_W20_REF,R44_W20_REF + B31_DK);
#undef V44_STEP
u32 bad=0u;
bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);
bad|=((L[0]&CORE_XA)^RING_APM)|((L[1]&CORE_XA)^RING_APM);
bad|=((L[4]&CORE_ME4)^CORE_VE4);
bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);
bad|=((L[3]^R[3])^B31_DK);
bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);
bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);
bad|=((L[7] - R[7])^CORE_DE18);
bad|=((L[0] - R44_W20_REF)^RING_CA)|((L[4] - R44_W20_REF)^RING_CE);
bad|=((L[1]&CG25_MASK_U0)^CG25_VAL_U0)|((L[5]&CG25_MASK_U2)^CG25_VAL_U2);
bad|=((R[7]&CG25_MASK_U4)^CG25_MASK_U4);
if (bad!=0u) return 0u;
u32 w21=0x11111111u,w22=0x22222222u,w23=0x33333333u;
u32 w7=w23 - s1(w21) - w16_core - s0(WL[8]);
u32 w6=w22 - s1(R44_W20_REF)- WL[15] - s0(w7);
u32 w5=w21 - s1(R44_W19_L) - WL[14] - s0(w6);
u32 w4=R44_W20_REF - s1(w18_core) - WL[13] - s0(w5);
u32 w3=R44_W19_L - s1(w17_core) - WL[12] - s0(w4);
u32 w2=w18_core - s1(w16_core) - WL[11] - s0(w3);
u32 w1=w17_core - s1(WL[15]) - WL[10] - s0(w2);
u32 w0=w16_core - s1(WL[14]) - WL[9] - s0(w1);
u32 ML[31],MR[31];
ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;
ML[4]=w4;MR[4]=w4;ML[5]=w5;MR[5]=w5;ML[6]=w6;MR[6]=w6;ML[7]=w7;MR[7]=w7;
ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];
ML[11]=WL[11];MR[11]=WR[11];ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];
ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];
ML[16]=s1(ML[14]) + ML[9] + s0(ML[1]) + ML[0];
MR[16]=s1(MR[14]) + MR[9] + s0(MR[1]) + MR[0];
ML[17]=s1(ML[15]) + ML[10] + s0(ML[2]) + ML[1];
MR[17]=s1(MR[15]) + MR[10] + s0(MR[2]) + MR[1];
ML[18]=s1(ML[16]) + ML[11] + s0(ML[3]) + ML[2];
MR[18]=s1(MR[16]) + MR[11] + s0(MR[3]) + MR[2];
ML[19]=s1(ML[17]) + ML[12] + s0(ML[4]) + ML[3];
MR[19]=s1(MR[17]) + MR[12] + s0(MR[4]) + MR[3];
ML[20]=s1(ML[18]) + ML[13] + s0(ML[5]) + ML[4];
MR[20]=s1(MR[18]) + MR[13] + s0(MR[5]) + MR[4];
ML[21]=s1(ML[19]) + ML[14] + s0(ML[6]) + ML[5];
MR[21]=s1(MR[19]) + MR[14] + s0(MR[6]) + MR[5];
ML[22]=s1(ML[20]) + ML[15] + s0(ML[7]) + ML[6];
MR[22]=s1(MR[20]) + MR[15] + s0(MR[7]) + MR[6];
ML[23]=s1(ML[21]) + ML[16] + s0(ML[8]) + ML[7];
MR[23]=s1(MR[21]) + MR[16] + s0(MR[8]) + MR[7];
ML[24]=s1(ML[22]) + ML[17] + s0(ML[9]) + ML[8];
MR[24]=s1(MR[22]) + MR[17] + s0(MR[9]) + MR[8];
ML[25]=s1(ML[23]) + ML[18] + s0(ML[10]) + ML[9];
MR[25]=s1(MR[23]) + MR[18] + s0(MR[10]) + MR[9];
ML[26]=s1(ML[24]) + ML[19] + s0(ML[11]) + ML[10];
MR[26]=s1(MR[24]) + MR[19] + s0(MR[11]) + MR[10];
ML[27]=s1(ML[25]) + ML[20] + s0(ML[12]) + ML[11];
MR[27]=s1(MR[25]) + MR[20] + s0(MR[12]) + MR[11];
ML[28]=s1(ML[26]) + ML[21] + s0(ML[13]) + ML[12];
MR[28]=s1(MR[26]) + MR[21] + s0(MR[13]) + MR[12];
ML[29]=s1(ML[27]) + ML[22] + s0(ML[14]) + ML[13];
MR[29]=s1(MR[27]) + MR[22] + s0(MR[14]) + MR[13];
ML[30]=s1(ML[28]) + ML[23] + s0(ML[15]) + ML[14];
MR[30]=s1(MR[28]) + MR[23] + s0(MR[15]) + MR[14];
u32 sbad=0u;
sbad|=((MR[16] - ML[16])^R44_DW16)&P1_FIBER_MASK;
sbad|=((MR[17] - ML[17])^R44_DW17)&P1_FIBER_MASK;
sbad|=((MR[18] - ML[18])^R44_DW18)&P1_FIBER_MASK;
sbad|=((MR[19] - ML[19])^R44_DW19)&P1_FIBER_MASK;
sbad|=((MR[20] - ML[20])^B31_DK)&P1_FIBER_MASK;
sbad|=((MR[21] - ML[21])|(MR[22] - ML[22])|(MR[23] - ML[23])|(MR[24] - ML[24]))&P1_FIBER_MASK;
sbad|=((MR[25] - ML[25])|(MR[26] - ML[26])|(MR[27] - ML[27])|(MR[28] - ML[28]))&P1_FIBER_MASK;
sbad|=((MR[29] - ML[29])^B31_DK)&P1_FIBER_MASK;
sbad|=(MR[30] - ML[30])&P1_FIBER_MASK;
u32 y16=ds0_add(w16_core,R44_DW16) + R44_DW15;
u32 f16_ok=((((y16 + IMG_DS1_4)&P1_FIBER_MASK)==0u)||
(((y16 + IMG_DS1_5)&P1_FIBER_MASK)==0u))?1u:0u;
if (!f16_ok) sbad|=1u;
sbad|=(ds0_add(WL[8],R44_DW8) - R44_NEG_DW16)&P1_FIBER_MASK;
sbad|=(ds0_add(WL[9],WR[9] - WL[9]) - R44_T9)&P1_FIBER_MASK;
if (sbad!=0u) return 0u;
return 1u;
}
LOCAL_NOINLINE u32 phase1_close_f16_survivor(void) {
f16_surv_t sv=g_surv_f16;
u32 EL13=sv.EL13_b - sv.w17,ER13=sv.ER13_b - sv.w17;
u32 AL9=EL13 - sv.T1_13_L,AR9=ER13 - sv.T1_13_R;
u32 T1_12_L=sv.T1_12_Lb - MAJ(sv.AL11,sv.AL10,AL9);
u32 T1_12_R=sv.T1_12_Rb - MAJ(sv.AR11,sv.AR10,AR9);
u32 CE12_L=sv.CE12_Lb - CH(sv.EL15,sv.EL14,EL13);
u32 CE12_R=sv.CE12_Rb - CH(sv.ER15,sv.ER14,ER13);
u32 EL12=CE12_L - sv.w16,ER12=CE12_R - (sv.w16 + R44_DW16);
u32 AL8=EL12 - T1_12_L,AR8=ER12 - T1_12_R;
u32 T1_11_L=sv.AL11 - S0(sv.AL10) - MAJ(sv.AL10,AL9,AL8);
u32 T1_11_R=sv.AR11 - S0(sv.AR10) - MAJ(sv.AR10,AR9,AR8);
u32 CE11_L=sv.T1_15_L - S1(sv.EL14) - CH(sv.EL14,EL13,EL12) - SHA256_K_15;
u32 CE11_R=sv.T1_15_R - S1(sv.ER14) - CH(sv.ER14,ER13,ER12) - SHA256_K_15;
u32 rhs15=((sv.AR10 - sv.AL10) - (S0(AR9) - S0(AL9))) - ((sv.T1_14_R - sv.T1_14_L) - (S1(ER13) - S1(EL13)) - R44_DW14);
lsbeq_t eq15={AR9,AR8,AL9,AL8,ER13,ER12,EL13,EL12,CE11_R - T1_11_R - R44_DW15,CE11_L - T1_11_L,CE11_R - R44_DW15,CE11_L,rhs15};
if (!p1_ext15_lt_cap()||!bitwave_lsb_exists_full(eq15)) return 0u;
u32 n15=extract_lsbeq_fiber(eq15,15u,0u,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW12=R44_DW19 - ds1_add(sv.w17,R44_DW17);
u32 dW11=R44_DW18 - ds1_add(sv.w16,R44_DW16);
u32 y13=0u - dW12;
u32 y12=B31_DK - dW11;
for (u32 i15=0u;i15 < n15&&g_win_n_eq14 < P1_CAP_EQ14&&g_win_n_f9 < P1_CAP_F9;i15++) {
u32 w15=p1_rd_cand(0u,i15);
u32 EL11=CE11_L - w15,ER11=CE11_R - (w15 + R44_DW15);
u32 AL7=EL11 - T1_11_L,AR7=ER11 - T1_11_R;
if (AL7!=AR7) continue;
u32 T1_10_L=sv.AL10 - S0(AL9) - MAJ(AL9,AL8,AL7);
u32 T1_10_R=sv.AR10 - S0(AR9) - MAJ(AR9,AR8,AL7);
u32 CE10_L=sv.T1_14_L - S1(EL13) - CH(EL13,EL12,EL11) - SHA256_K_14;
u32 CE10_R=sv.T1_14_R - S1(ER13) - CH(ER13,ER12,ER11) - SHA256_K_14;
u32 rhs14=((AR9 - AL9) - (S0(AR8) - S0(AL8))) - ((sv.T1_13_R - sv.T1_13_L) - (S1(ER12) - S1(EL12)) - R44_DW13);
lsbeq_t eq14={AR8,AL7,AL8,AL7,ER12,ER11,EL12,EL11,CE10_R - T1_10_R - R44_DW14,CE10_L - T1_10_L,CE10_R - R44_DW14,CE10_L,rhs14};
if (!bitwave_lsb_exists_full(eq14)) continue;
g_win_n_eq14++;
u32 n14=extract_lsbeq_fiber(eq14,14u,1u,P1_OUT_CAP_R14,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
u32 dW10=R44_DW17 - ds1_add(w15,R44_DW15);
u32 y11=0u - R44_DW19 - dW10;
for (u32 i14=0u;i14 < n14&&g_win_n_r13 < P1_CAP_R13&&g_win_n_f9 < P1_CAP_F9;i14++) {
u32 w14=p1_rd_cand(1u,i14);
u32 EL10=CE10_L - w14,ER10=CE10_R - (w14 + R44_DW14);
u32 AL6=EL10 - T1_10_L,AR6=ER10 - T1_10_R;
if (AL6!=AR6) continue;
u32 T1_9_L=AL9 - S0(AL8) - MAJ(AL8,AL7,AL6);
u32 T1_9_R=AR9 - S0(AR8) - MAJ(AR8,AL7,AL6);
u32 CE9_L=sv.T1_13_L - S1(EL12) - CH(EL12,EL11,EL10) - SHA256_K_13;
u32 CE9_R=sv.T1_13_R - S1(ER12) - CH(ER12,ER11,ER10) - SHA256_K_13;
if ((CE9_R - CE9_L - R44_DW13)!=(T1_9_R - T1_9_L)) continue;
g_win_n_r13++;
u32 dW9=R44_DW16 - ds1_add(w14,R44_DW14);
u32 y10=0u - R44_DW18 - dW9;
u32 rhs13=(T1_12_R - T1_12_L) - (S1(ER11) - S1(EL11)) - dW12 - R44_DW8;
root1_t r13=find_rch_exact(ER11,ER10,EL11,EL10,CE9_R - R44_DW13,CE9_L,rhs13,R44_DW13,y13);
if (!r13.ok) continue;
u32 w13=r13.w;
u32 EL9=CE9_L - w13,ER9=CE9_R - (w13 + R44_DW13);
u32 A5=EL9 - T1_9_L;
u32 T1_8_L=AL8 - S0(AL7) - MAJ(AL7,AL6,A5);
u32 CE8_L=T1_12_L - S1(EL11) - CH(EL11,EL10,EL9) - SHA256_K_12;
u32 CE8_R=T1_12_R - S1(ER11) - CH(ER11,ER10,ER9) - SHA256_K_12;
if ((CE8_R - CE8_L - dW12)!=R44_DW8) continue;
if (g_win_n_r12>=P1_CAP_R12) continue;
g_win_n_r12++;
u32 rhs12=(T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - dW11;
root1_t r12=find_rch_exact(ER10,ER9,EL10,EL9,CE8_R - dW12,CE8_L,rhs12,dW12,y12);
if (!r12.ok) continue;
u32 w12=r12.w;
u32 EL8=CE8_L - w12,ER8=CE8_R - (w12 + dW12);
if ((ER8 - EL8)!=R44_DW8) continue;
u32 A4=EL8 - T1_8_L;
u32 CE7_L=T1_11_L - S1(EL10) - CH(EL10,EL9,EL8) - SHA256_K_11;
u32 CE7_R=T1_11_R - S1(ER10) - CH(ER10,ER9,ER8) - SHA256_K_11;
if ((CE7_R - CE7_L)!=dW11) continue;
if (g_win_n_r11>=P1_CAP_R11) continue;
g_win_n_r11++;
u32 rhs11=(T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - dW10;
root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R - dW11,CE7_L,rhs11,dW11,y11);
if (!r11.ok) continue;
u32 w11=r11.w;
u32 E7=CE7_L - w11;
u32 CE6_L=T1_10_L - S1(EL9) - CH(EL9,EL8,E7) - SHA256_K_10;
u32 CE6_R=T1_10_R - S1(ER9) - CH(ER9,ER8,E7) - SHA256_K_10;
if ((CE6_R - CE6_L)!=dW10) continue;
if (g_win_n_r10>=P1_CAP_R10) continue;
g_win_n_r10++;
u32 rhs10=(T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - dW9;
root1_t r10=find_rch_exact(ER8,E7,EL8,E7,CE6_R - dW10,CE6_L,rhs10,dW10,y10);
if (!r10.ok) continue;
u32 w10=r10.w;
u32 E6=CE6_L - w10;
g_win_n_f9++;
root1_t r9=find_f9_wit(dW9,R44_T9,sv.t4);
if (!r9.ok) continue;
u32 w9=r9.w;
u32 E5=T1_9_L - S1(EL8) - CH(EL8,E7,E6) - SHA256_K_9 - w9;
u32 E4=T1_8_L - S1(E7) - CH(E7,E6,E5) - SHA256_K_8 - R44_W8_WIT;
u32 S8[8]={AL7,AL6,A5,A4,E7,E6,E5,E4};
u32 WL[16]={0u,0u,0u,0u,0u,0u,0u,0u,R44_W8_WIT,w9,w10,w11,w12,w13,w14,w15};
u32 WR[16]={0u,0u,0u,0u,0u,0u,0u,0u,R44_W8_WIT + R44_DW8,w9 + dW9,w10 + dW10,
w11 + dW11,w12 + dW12,w13 + R44_DW13,w14 + R44_DW14,w15 + R44_DW15};
if (!verify_phase1_core_r44(S8,WL,WR,sv.w16,sv.w17,sv.w18)) continue;
if (g_ncores < 1u) {
u32 A3=E7 - (AL7 - S0(AL6) - MAJ(AL6,A5,A4));
u32 A2=E6 - (AL6 - S0(A5) - MAJ(A5,A4,A3));
u32 A1=E5 - (A5 - S0(A4) - MAJ(A4,A3,A2));
u32 A0=E4 - (A4 - S0(A3) - MAJ(A3,A2,A1));
g_c_A0=A0;g_c_A1=A1;g_c_A2=A2;g_c_A3=A3;
g_c_A4=A4;g_c_A5=A5;g_c_A6=AL6;g_c_A7=AL7;
g_c_WL_9=w9;g_c_WL_10=w10;g_c_WL_11=w11;g_c_WL_12=w12;
g_c_WL_13=w13;g_c_WL_14=w14;g_c_WL_15=w15;
g_c_W16=sv.w16;g_c_W17=sv.w17;g_c_W18=sv.w18;
g_c_DW9=dW9;g_c_DW10=dW10;g_c_DW11=dW11;g_c_DW12=dW12;
g_c_CW8=T1_8_L - S1(E7) - CH(E7,E6,E5) - SHA256_K_8 - (A4 - S0(A3) - MAJ(A3,A2,A1));
g_c_W16C=sv.w16 - s1(w14) - w9;
g_c_L19_0=g_p1_L19_0;g_c_L19_1=g_p1_L19_1;g_c_L19_2=g_p1_L19_2;g_c_L19_3=g_p1_L19_3;
g_c_L19_4=g_p1_L19_4;g_c_L19_5=g_p1_L19_5;g_c_L19_6=g_p1_L19_6;g_c_L19_7=g_p1_L19_7;
g_ncores=1u;
return 1u;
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
u32 a=x,b=0u - x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}
return (ca<cb)?ca:cb;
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
LOCAL_NOINLINE void pp_ht_clear(void){for(u32 i=0u;i<32768u;i++){p0_wr_ht_k(i,0u);p0_wr_ht_c(i,0u);p0_wr_ht_ab(i,0u);}}
LOCAL_NOINLINE void pp_ht_add(u32 key){
if(!key)return;
u32 idx=pp_hash(key)&32767u;
for(u32 p=0u;p<16u;p++){
u32 sl=(idx+p)&32767u;
u16 cv=p0_rd_ht_c(sl);
if(!cv){p0_wr_ht_k(sl,key);p0_wr_ht_c(sl,1u);return;}
if(p0_rd_ht_k(sl)==key){if(cv<65535u)p0_wr_ht_c(sl,(u16)(cv+1u));return;}
}
}
LOCAL_NOINLINE u32 pp_ht_find(u32 key){
u32 idx=pp_hash(key)&32767u;
for(u32 p=0u;p<16u;p++){
u32 sl=(idx+p)&32767u;
if(!p0_rd_ht_c(sl))return 32768u;
if(p0_rd_ht_k(sl)==key)return sl;
}
return 32768u;
}
LOCAL_NOINLINE u32 pp_x3_get(u32 key){
u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;u16 vv=p0_rd_x3_v(sl);if(!vv)return 0u;if(p0_rd_x3_k(sl)==key)return (u32)vv;}
return 0u;
}
LOCAL_NOINLINE u32 pp_y3_get(u32 key){
u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;u16 vv=p0_rd_y3_v(sl);if(!vv)return 0u;if(p0_rd_y3_k(sl)==key)return (u32)vv;}
return 0u;
}
LOCAL_NOINLINE u32 pp_t9_fc_sum(u32 t9){
u32 st=0x42690001u^t9,tot=0u;
for(u32 i=0u;i<256u;i++){
st=pp_xs32(st);
u32 d=pp_s0inv_ch(s0(st)+t9) - st,bit=1u;
for(u32 b=0u;b<32u;b++){if(ds0_add(st^bit,d)==t9)tot++;bit<<=1u;}
}
return tot;
}
LOCAL_NOINLINE u32 pp_check_f8_indep(u32 w8,u32 d8,u32 t8,u32 mask,u32 *out_keep){
u32 keep=0u,np=0u,b=0u,bit=1u;
u32 prev=0u;
(void)prev;
for(b=0u;b<32u;b++){
if((mask&bit)!=0u&&np<12u){
u32 ok=1u;
u32 lim=1u<<np;
for(u32 m=0u;m<lim;m++){
u32 x=bit,kb=1u,mm=m;
for(u32 j=0u;j<32u;j++){if(keep&kb){if(mm&1u)x^=kb;mm>>=1u;}kb<<=1u;}
if(ds0_add(w8^x,d8)!=t8){ok=0u;break;}
}
if(ok){keep|=bit;np++;}
}
bit<<=1u;
}
*out_keep=keep;return np;
}
LOCAL_NOINLINE void preprocess_derive_attack_params(void){
u32 dk=1u<<31u;
u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);
u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;
g_pp_dw_m1=0u - x1;
g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;
g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;
g_pp_core_de18=dk - g_pp_core_e1_20;
g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;
g_pp_core_ve4=g_pp_core_a2_19&~g_pp_core_e1_20;g_pp_core_me4=g_pp_core_ve4|g_pp_core_e2_20;
g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
for(u32 m=0u;m<8u;m++)p0_wr_img(m,pp_signed_from_mask(y1,m));
for(u32 i=0u;i<512u;i++){p0_wr_x3_k(i,0u);p0_wr_x3_v(i,0u);}
for(u32 i=0u;i<256u;i++){p0_wr_y3_k(i,0u);p0_wr_y3_v(i,0u);}
for(u32 j=0u;j<256u;j++){
u32 d=pp_signed_from_mask(x3,j);p0_wr_x3(j,d);
u32 idx=pp_hash(d)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!p0_rd_x3_v(sl)){p0_wr_x3_k(sl,d);p0_wr_x3_v(sl,(u16)(j+1u));break;}}
}
for(u32 k=0u;k<128u;k++){
u32 d=pp_signed_from_mask(y3,k) - dk;p0_wr_y3(k,d);
u32 idx=pp_hash(d)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!p0_rd_y3_v(sl)){p0_wr_y3_k(sl,d);p0_wr_y3_v(sl,(u16)(k+1u));break;}}
}
u32 best_d2=~0u,best_n2=33u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u - d2,sm=0xbb67ae85u,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm|x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(ok){u32 nw=pp_naf_wt32(d2);if(nw<best_n2||(nw==best_n2&&d2<best_d2)){best_n2=nw;best_d2=d2;}}
}
g_pp_dw_m2=best_d2;
for(u32 i=0u;i<32768u;i++)p0_wr_ht_c(i,0u);
u32 s15=0x510e527fu;
for(u32 it=0u;it<16777216u;it++){
s15=pp_xs32(s15);
u32 t3=0u - ds0_add(s15,best_d2);
if((t3&0x7Fu)==0u){
u32 j1=pp_x3_get(t3);
if(j1){
u32 t7=(0u - ds1_add(s15,best_d2)) - dk;
u32 k1=pp_y3_get(t7);
if(k1){u32 sl=((j1 - 1u)<<7u)|(k1 - 1u);{u16 _c=p0_rd_ht_c(sl);if(_c<65535u)p0_wr_ht_c(sl,(u16)(_c+1u));}}
}
}
}
u32 gmax=0u;
for(u32 i=0u;i<32768u;i++){u32 _c=(u32)p0_rd_ht_c(i);if(_c>gmax)gmax=_c;}
u32 thr=gmax - (gmax>>2u),best_d3=0u,b_j=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;
for(u32 k=0u;k<128u;k++){u32 c=(u32)p0_rd_ht_c((j<<7u)|k);if(c>bj)bj=c;}
{u32 _x=p0_rd_x3(j);if(bj>=thr&&_x>best_d3){best_d3=_x;b_j=j;}}
}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)p0_rd_ht_c((b_j<<7u)|k)>=thr)y3_pk0|=kb;
if((u32)p0_rd_ht_c((b_j<<7u)|(k+32u))>=thr)y3_pk1|=kb;
if((u32)p0_rd_ht_c((b_j<<7u)|(k+64u))>=thr)y3_pk2|=kb;
if((u32)p0_rd_ht_c((b_j<<7u)|(k+96u))>=thr)y3_pk3|=kb;
kb<<=1u;
}
g_pp_dw_m3=best_d3;
u32 dw6m=(0u - best_d3) - (1u<<8u),best_d4=0u,best_d5=0u,best_sc=0u;
for(u32 a=0u;a<8u;a++){
for(u32 b=a;b<8u;b++){
u32 T=0u - (p0_rd_img(a)+p0_rd_img(b));
if(T==0u||pp_naf_wt32(T)!=2u)continue;
u32 dup=0u;
for(u32 aa=0u;aa<=a&&!dup;aa++)for(u32 bb=aa;bb<8u;bb++){
if(aa==a&&bb>=b)break;
if((0u - (p0_rd_img(aa)+p0_rd_img(bb)))==T){dup=1u;break;}
}
if(dup)continue;
pp_ht_clear();
u32 sw=0x5be0cd19u^T^(T>>11u)^(T<<7u);
for(u32 it=0u;it<524288u;it++){
sw=pp_xs32(sw);
u32 d4=pp_s0inv_ch(s0(sw)+T) - sw;
if(pp_naf_wt32(d4)<=9u)pp_ht_add(d4);
}
u32 s14=0x1f83d9abu;
for(u32 it=0u;it<4194304u;it++){
s14=pp_xs32(s14);
u32 sl=pp_ht_find(0u - ds0_add(s14,best_d3));
if(sl<32768u&&p0_rd_ht_c(sl)>=3u){u32 _ab=p0_rd_ht_ab(sl);if((_ab&65535u)<65535u)p0_wr_ht_ab(sl,_ab+1u);}
}
u32 s6=0xa54ff53au;
for(u32 it=0u;it<4194304u;it++){
s6=pp_xs32(s6);
u32 sl=pp_ht_find(0u - ds0_add(s6,dw6m));
if(sl<32768u&&p0_rd_ht_c(sl)>=3u){u32 _ab=p0_rd_ht_ab(sl);if((_ab>>16u)<65535u)p0_wr_ht_ab(sl,_ab+65536u);}
}
{u32 _ia=p0_rd_img(a),_ib=p0_rd_img(b);u32 d5_lo=(_ia<_ib)?_ia:_ib;
for(u32 sl=0u;sl<32768u;sl++){
u32 _ab=p0_rd_ht_ab(sl),_hc=(u32)p0_rd_ht_c(sl);u32 c14=_ab&65535u,c6m=_ab>>16u;
if(_hc>=3u&&c14>0u&&c6m>0u){
u32 sc=pp_umul32(pp_umul32(_hc,c14),c6m);
if(T<dk)sc+=1000000u;
u32 _hk=p0_rd_ht_k(sl);
if(sc>best_sc||(sc==best_sc&&_hk<best_d4)){best_sc=sc;best_d4=_hk;best_d5=d5_lo;}
}
}}
}
}
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;
{u32 sr=0x6a09e667u,wr=0u,t1_0=0u - g_pp_dw_m1,t5=0u - g_pp_dw_m5;
for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;
g_pp_A_top=(0x3c6ef372u&~g_pp_core_xa)|g_pp_ring_apm;
g_pp_E_top=(0xa54ff53au&~g_pp_core_me4)|g_pp_core_ve4;
g_pp_ring_ca=g_pp_A_top - wr;g_pp_ring_ce=g_pp_E_top - wr;}
{u32 sm=0xbb67ae85u,wm=0u,t0_m1=0u - g_pp_dw_m2;
for(u32 i=0u;i<65536u;i++){
sm=pp_xs32(sm);u32 w=sm|x1;
if(wm==0u&&ds0_add(w,g_pp_dw_m1)==t0_m1){
u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2=((w>>2u)^(w>>30u))&1u;
if(p0==1u&&p1==0u&&p2==0u)wm=w;
}
}
g_pp_dw_m6=0u - ds1_add(wm,g_pp_dw_m1);
u32 t1_m1=0u - g_pp_dw_m6;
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
u32 d7=p0_rd_y3(k),t11=0u - d7,s11=0x510e527fu^k^(k<<13u);
for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}
}
p0_wr_ht_c(k,(u16)c11);
if(c11>max_c11)max_c11=c11;
}
u32 thr11=max_c11>>1u;
for(u32 k=0u;k<128u;k++){u32 _yk=p0_rd_y3(k);if((u32)p0_rd_ht_c(k)>=thr11&&(_yk&dk)!=0u&&_yk<best_d7)best_d7=_yk;}
g_pp_dw_m7=best_d7;
u32 s2=0x510e527fu,w2=0u,t0_2=0u - g_pp_dw_m3,t1_2=0u - (g_pp_dw_m7+dk);
for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}
g_pp_w_m2_wit=w2;}
g_pp_neg_dw16=0u - g_pp_dw_m4;
{u32 sf=0x42694269u,bw=0u,bd=0u,bkp=0u,bfc_t9=~0u,nf=0u,req=(1u<<25u)|(1u<<27u)|(1u<<29u);
for(u32 i=0u;i<65536u&&nf<4u;i++){
sf=pp_xs32(sf);
u32 d8=pp_s0inv_ch(s0(sf)+g_pp_neg_dw16) - sf;
u32 m=0u,fc=0u,bit=1u;
for(u32 b=0u;b<32u;b++){if(ds0_add(sf^bit,d8)==g_pp_neg_dw16){m|=bit;fc++;}bit<<=1u;}
if(fc>=13u){
u32 keep=0u;
u32 np=pp_check_f8_indep(sf,d8,g_pp_neg_dw16,m,&keep);
if(np==12u&&(keep&req)==req){
u32 t9c=(0u - g_pp_dw_m3) - d8;
u32 fcs=pp_t9_fc_sum(t9c);
if(fcs<bfc_t9){bfc_t9=fcs;bw=sf&~keep;bd=d8;bkp=keep;}
nf++;
}
}
}
g_pp_w8_wit=bw;g_pp_dw_front=bd;g_pp_f8_keep=bkp;g_pp_t9=(0u - g_pp_dw_m3) - bd;
u32 lo_k=bkp&~req,kb=1u,bi=0u;
for(u32 b=0u;b<32u;b++){
if(lo_k&kb){
if(bi==0u)g_pp_f8_b0=kb;else if(bi==1u)g_pp_f8_b1=kb;else if(bi==2u)g_pp_f8_b2=kb;
else if(bi==3u)g_pp_f8_b3=kb;else if(bi==4u)g_pp_f8_b4=kb;else if(bi==5u)g_pp_f8_b5=kb;
else if(bi==6u)g_pp_f8_b6=kb;else if(bi==7u)g_pp_f8_b7=kb;else if(bi==8u)g_pp_f8_b8=kb;
bi++;
}
kb<<=1u;
}
g_pp_f8_b9=1u<<25u;g_pp_f8_b10=1u<<27u;g_pp_f8_b11=1u<<29u;}
g_pp_KW_topL=SHA256_K_20+g_pp_w_ref;g_pp_KW_topR=SHA256_K_20+(g_pp_w_ref+dk);
g_pp_KW_m1L=SHA256_K_19+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_19+(g_pp_w_m1+g_pp_dw_m1);
g_pp_K_m2R=SHA256_K_18+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_17+g_pp_dw_m3;
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;
g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);
g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);
}
ALWAYS_INLINE void bool_unpack_r44_outer_0(void) { g_in_A19=(((u32)(g_ts_0&0x1ULL))<<1u)|(((u32)((g_ts_0>>1u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>2u)&0x1ULL))<<5u)|(((u32)((g_ts_0>>3u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>4u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>5u)&0x7ULL))<<13u)|(((u32)((g_ts_0>>8u)&0x1ULL))<<17u)|(((u32)((g_ts_0>>9u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>10u)&0x1ULL))<<24u)|(((u32)((g_ts_0>>11u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_0>>12u)&0x3fULL))|(((u32)((g_ts_0>>18u)&0x3ULL))<<7u)|(((u32)((g_ts_0>>20u)&0xffULL))<<10u)|(((u32)((g_ts_0>>28u)&0x1ULL))<<19u)|(((u32)((g_ts_0>>29u)&0xfULL))<<21u)|(((u32)((g_ts_0>>33u)&0x7ULL))<<26u)|(((u32)((g_ts_0>>36u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_0>>38u)&0x3ULL))|(((u32)((g_ts_0>>40u)&0x1ULL))<<3u)|(((u32)((g_ts_0>>41u)&0x3ULL))<<5u)|(((u32)((g_ts_0>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_0>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_0>>45u)&0x3ULL))<<14u)|(((u32)((g_ts_0>>47u)&0x3ULL))<<17u)|(((u32)((g_ts_0>>49u)&0x1ULL))<<20u)|(((u32)((g_ts_0>>50u)&0x1ULL))<<22u)|(((u32)((g_ts_0>>51u)&0xfULL))<<24u)|(((u32)((g_ts_0>>55u)&0x1ULL))<<29u)|(((u32)((g_ts_0>>56u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_0>>57u)&0x7fULL))|(((u32)(g_ts_1&0x3ULL))<<7u)|(((u32)((g_ts_1>>2u)&0xffULL))<<10u)|(((u32)((g_ts_1>>10u)&0x3ffULL))<<19u)|(((u32)((g_ts_1>>20u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_1>>22u)&0x1ffULL))|(((u32)((g_ts_1>>31u)&0xfffffULL))<<10u)|(((u32)((g_ts_1>>51u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_1>>52u)&0xfffULL))|(((u32)(g_ts_2&0xfffffULL))<<12u);}
ALWAYS_INLINE void bool_unpack_r44_outer_1(void) { g_in_A19=(((u32)((g_ts_2>>20u)&0x1ULL))<<1u)|(((u32)((g_ts_2>>21u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>22u)&0x1ULL))<<5u)|(((u32)((g_ts_2>>23u)&0x1ULL))<<8u)|(((u32)((g_ts_2>>24u)&0x1ULL))<<11u)|(((u32)((g_ts_2>>25u)&0x7ULL))<<13u)|(((u32)((g_ts_2>>28u)&0x1ULL))<<17u)|(((u32)((g_ts_2>>29u)&0x1ULL))<<22u)|(((u32)((g_ts_2>>30u)&0x1ULL))<<24u)|(((u32)((g_ts_2>>31u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_2>>32u)&0x3fULL))|(((u32)((g_ts_2>>38u)&0x3ULL))<<7u)|(((u32)((g_ts_2>>40u)&0xffULL))<<10u)|(((u32)((g_ts_2>>48u)&0x1ULL))<<19u)|(((u32)((g_ts_2>>49u)&0xfULL))<<21u)|(((u32)((g_ts_2>>53u)&0x7ULL))<<26u)|(((u32)((g_ts_2>>56u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_2>>58u)&0x3ULL))|(((u32)((g_ts_2>>60u)&0x1ULL))<<3u)|(((u32)((g_ts_2>>61u)&0x3ULL))<<5u)|(((u32)((g_ts_2>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_3&0x1ULL))<<11u)|(((u32)((g_ts_3>>1u)&0x3ULL))<<14u)|(((u32)((g_ts_3>>3u)&0x3ULL))<<17u)|(((u32)((g_ts_3>>5u)&0x1ULL))<<20u)|(((u32)((g_ts_3>>6u)&0x1ULL))<<22u)|(((u32)((g_ts_3>>7u)&0xfULL))<<24u)|(((u32)((g_ts_3>>11u)&0x1ULL))<<29u)|(((u32)((g_ts_3>>12u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_3>>13u)&0x1ffULL))|(((u32)((g_ts_3>>22u)&0xffULL))<<10u)|(((u32)((g_ts_3>>30u)&0x3ffULL))<<19u)|(((u32)((g_ts_3>>40u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_3>>42u)&0x1ffULL))|(((u32)((g_ts_3>>51u)&0x1fffULL))<<10u)|(((u32)(g_ts_4&0x7fULL))<<23u)|(((u32)((g_ts_4>>7u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_4>>8u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_2(void) { g_in_A19=(((u32)((g_ts_4>>40u)&0x1ULL))<<1u)|(((u32)((g_ts_4>>41u)&0x1ULL))<<3u)|(((u32)((g_ts_4>>42u)&0x1ULL))<<5u)|(((u32)((g_ts_4>>43u)&0x1ULL))<<8u)|(((u32)((g_ts_4>>44u)&0x1ULL))<<11u)|(((u32)((g_ts_4>>45u)&0x7ULL))<<13u)|(((u32)((g_ts_4>>48u)&0x1ULL))<<17u)|(((u32)((g_ts_4>>49u)&0x1ULL))<<22u)|(((u32)((g_ts_4>>50u)&0x1ULL))<<24u)|(((u32)((g_ts_4>>51u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_4>>52u)&0x3fULL))|(((u32)((g_ts_4>>58u)&0x3ULL))<<7u)|(((u32)((g_ts_4>>60u)&0xfULL))<<10u)|(((u32)(g_ts_5&0xfULL))<<14u)|(((u32)((g_ts_5>>4u)&0x1ULL))<<19u)|(((u32)((g_ts_5>>5u)&0xfULL))<<21u)|(((u32)((g_ts_5>>9u)&0x7ULL))<<26u)|(((u32)((g_ts_5>>12u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_5>>14u)&0x3ULL))|(((u32)((g_ts_5>>16u)&0x1ULL))<<3u)|(((u32)((g_ts_5>>17u)&0x3ULL))<<5u)|(((u32)((g_ts_5>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_5>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_5>>21u)&0x3ULL))<<14u)|(((u32)((g_ts_5>>23u)&0x3ULL))<<17u)|(((u32)((g_ts_5>>25u)&0x1ULL))<<20u)|(((u32)((g_ts_5>>26u)&0x1ULL))<<22u)|(((u32)((g_ts_5>>27u)&0xfULL))<<24u)|(((u32)((g_ts_5>>31u)&0x1ULL))<<29u)|(((u32)((g_ts_5>>32u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_5>>33u)&0x1ffULL))|(((u32)((g_ts_5>>42u)&0xffULL))<<10u)|(((u32)((g_ts_5>>50u)&0x3ffULL))<<19u)|(((u32)((g_ts_5>>60u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_5>>62u)&0x3ULL))|(((u32)(g_ts_6&0x7fULL))<<2u)|(((u32)((g_ts_6>>7u)&0xfffffULL))<<10u)|(((u32)((g_ts_6>>27u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_6>>28u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_3(void) { g_in_A19=(((u32)((g_ts_6>>60u)&0x1ULL))<<1u)|(((u32)((g_ts_6>>61u)&0x1ULL))<<3u)|(((u32)((g_ts_6>>62u)&0x1ULL))<<5u)|(((u32)((g_ts_6>>63u)&0x1ULL))<<8u)|(((u32)(g_ts_7&0x1ULL))<<11u)|(((u32)((g_ts_7>>1u)&0x7ULL))<<13u)|(((u32)((g_ts_7>>4u)&0x1ULL))<<17u)|(((u32)((g_ts_7>>5u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>6u)&0x1ULL))<<24u)|(((u32)((g_ts_7>>7u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_7>>8u)&0x3fULL))|(((u32)((g_ts_7>>14u)&0x3ULL))<<7u)|(((u32)((g_ts_7>>16u)&0xffULL))<<10u)|(((u32)((g_ts_7>>24u)&0x1ULL))<<19u)|(((u32)((g_ts_7>>25u)&0xfULL))<<21u)|(((u32)((g_ts_7>>29u)&0x7ULL))<<26u)|(((u32)((g_ts_7>>32u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_7>>34u)&0x3ULL))|(((u32)((g_ts_7>>36u)&0x1ULL))<<3u)|(((u32)((g_ts_7>>37u)&0x3ULL))<<5u)|(((u32)((g_ts_7>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_7>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_7>>41u)&0x3ULL))<<14u)|(((u32)((g_ts_7>>43u)&0x3ULL))<<17u)|(((u32)((g_ts_7>>45u)&0x1ULL))<<20u)|(((u32)((g_ts_7>>46u)&0x1ULL))<<22u)|(((u32)((g_ts_7>>47u)&0xfULL))<<24u)|(((u32)((g_ts_7>>51u)&0x1ULL))<<29u)|(((u32)((g_ts_7>>52u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_7>>53u)&0x1ffULL))|(((u32)((g_ts_7>>62u)&0x3ULL))<<10u)|(((u32)(g_ts_8&0x3fULL))<<12u)|(((u32)((g_ts_8>>6u)&0x3ffULL))<<19u)|(((u32)((g_ts_8>>16u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_8>>18u)&0x1ffULL))|(((u32)((g_ts_8>>27u)&0xfffffULL))<<10u)|(((u32)((g_ts_8>>47u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_8>>48u)&0xffffULL))|(((u32)(g_ts_9&0xffffULL))<<16u);}
ALWAYS_INLINE void bool_unpack_r44_outer_4(void) { g_in_A19=(((u32)((g_ts_9>>16u)&0x1ULL))<<1u)|(((u32)((g_ts_9>>17u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>18u)&0x1ULL))<<5u)|(((u32)((g_ts_9>>19u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>20u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>21u)&0x7ULL))<<13u)|(((u32)((g_ts_9>>24u)&0x1ULL))<<17u)|(((u32)((g_ts_9>>25u)&0x1ULL))<<22u)|(((u32)((g_ts_9>>26u)&0x1ULL))<<24u)|(((u32)((g_ts_9>>27u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_9>>28u)&0x3fULL))|(((u32)((g_ts_9>>34u)&0x3ULL))<<7u)|(((u32)((g_ts_9>>36u)&0xffULL))<<10u)|(((u32)((g_ts_9>>44u)&0x1ULL))<<19u)|(((u32)((g_ts_9>>45u)&0xfULL))<<21u)|(((u32)((g_ts_9>>49u)&0x7ULL))<<26u)|(((u32)((g_ts_9>>52u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_9>>54u)&0x3ULL))|(((u32)((g_ts_9>>56u)&0x1ULL))<<3u)|(((u32)((g_ts_9>>57u)&0x3ULL))<<5u)|(((u32)((g_ts_9>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_9>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_9>>61u)&0x3ULL))<<14u)|(((u32)((g_ts_9>>63u)&0x1ULL))<<17u)|(((u32)(g_ts_10&0x1ULL))<<18u)|(((u32)((g_ts_10>>1u)&0x1ULL))<<20u)|(((u32)((g_ts_10>>2u)&0x1ULL))<<22u)|(((u32)((g_ts_10>>3u)&0xfULL))<<24u)|(((u32)((g_ts_10>>7u)&0x1ULL))<<29u)|(((u32)((g_ts_10>>8u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_10>>9u)&0x1ffULL))|(((u32)((g_ts_10>>18u)&0xffULL))<<10u)|(((u32)((g_ts_10>>26u)&0x3ffULL))<<19u)|(((u32)((g_ts_10>>36u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_10>>38u)&0x1ffULL))|(((u32)((g_ts_10>>47u)&0x1ffffULL))<<10u)|(((u32)(g_ts_11&0x7ULL))<<27u)|(((u32)((g_ts_11>>3u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_11>>4u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_5(void) { g_in_A19=(((u32)((g_ts_11>>36u)&0x1ULL))<<1u)|(((u32)((g_ts_11>>37u)&0x1ULL))<<3u)|(((u32)((g_ts_11>>38u)&0x1ULL))<<5u)|(((u32)((g_ts_11>>39u)&0x1ULL))<<8u)|(((u32)((g_ts_11>>40u)&0x1ULL))<<11u)|(((u32)((g_ts_11>>41u)&0x7ULL))<<13u)|(((u32)((g_ts_11>>44u)&0x1ULL))<<17u)|(((u32)((g_ts_11>>45u)&0x1ULL))<<22u)|(((u32)((g_ts_11>>46u)&0x1ULL))<<24u)|(((u32)((g_ts_11>>47u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_11>>48u)&0x3fULL))|(((u32)((g_ts_11>>54u)&0x3ULL))<<7u)|(((u32)((g_ts_11>>56u)&0xffULL))<<10u)|(((u32)(g_ts_12&0x1ULL))<<19u)|(((u32)((g_ts_12>>1u)&0xfULL))<<21u)|(((u32)((g_ts_12>>5u)&0x7ULL))<<26u)|(((u32)((g_ts_12>>8u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_12>>10u)&0x3ULL))|(((u32)((g_ts_12>>12u)&0x1ULL))<<3u)|(((u32)((g_ts_12>>13u)&0x3ULL))<<5u)|(((u32)((g_ts_12>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_12>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_12>>17u)&0x3ULL))<<14u)|(((u32)((g_ts_12>>19u)&0x3ULL))<<17u)|(((u32)((g_ts_12>>21u)&0x1ULL))<<20u)|(((u32)((g_ts_12>>22u)&0x1ULL))<<22u)|(((u32)((g_ts_12>>23u)&0xfULL))<<24u)|(((u32)((g_ts_12>>27u)&0x1ULL))<<29u)|(((u32)((g_ts_12>>28u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_12>>29u)&0x1ffULL))|(((u32)((g_ts_12>>38u)&0xffULL))<<10u)|(((u32)((g_ts_12>>46u)&0x3ffULL))<<19u)|(((u32)((g_ts_12>>56u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_12>>58u)&0x3fULL))|(((u32)(g_ts_13&0x7ULL))<<6u)|(((u32)((g_ts_13>>3u)&0xfffffULL))<<10u)|(((u32)((g_ts_13>>23u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_13>>24u)&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_6(void) { g_in_A19=(((u32)((g_ts_13>>56u)&0x1ULL))<<1u)|(((u32)((g_ts_13>>57u)&0x1ULL))<<3u)|(((u32)((g_ts_13>>58u)&0x1ULL))<<5u)|(((u32)((g_ts_13>>59u)&0x1ULL))<<8u)|(((u32)((g_ts_13>>60u)&0x1ULL))<<11u)|(((u32)((g_ts_13>>61u)&0x7ULL))<<13u)|(((u32)(g_ts_14&0x1ULL))<<17u)|(((u32)((g_ts_14>>1u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>2u)&0x1ULL))<<24u)|(((u32)((g_ts_14>>3u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_14>>4u)&0x3fULL))|(((u32)((g_ts_14>>10u)&0x3ULL))<<7u)|(((u32)((g_ts_14>>12u)&0xffULL))<<10u)|(((u32)((g_ts_14>>20u)&0x1ULL))<<19u)|(((u32)((g_ts_14>>21u)&0xfULL))<<21u)|(((u32)((g_ts_14>>25u)&0x7ULL))<<26u)|(((u32)((g_ts_14>>28u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_14>>30u)&0x3ULL))|(((u32)((g_ts_14>>32u)&0x1ULL))<<3u)|(((u32)((g_ts_14>>33u)&0x3ULL))<<5u)|(((u32)((g_ts_14>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_14>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_14>>37u)&0x3ULL))<<14u)|(((u32)((g_ts_14>>39u)&0x3ULL))<<17u)|(((u32)((g_ts_14>>41u)&0x1ULL))<<20u)|(((u32)((g_ts_14>>42u)&0x1ULL))<<22u)|(((u32)((g_ts_14>>43u)&0xfULL))<<24u)|(((u32)((g_ts_14>>47u)&0x1ULL))<<29u)|(((u32)((g_ts_14>>48u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_14>>49u)&0x1ffULL))|(((u32)((g_ts_14>>58u)&0x3fULL))<<10u)|(((u32)(g_ts_15&0x3ULL))<<16u)|(((u32)((g_ts_15>>2u)&0x3ffULL))<<19u)|(((u32)((g_ts_15>>12u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_15>>14u)&0x1ffULL))|(((u32)((g_ts_15>>23u)&0xfffffULL))<<10u)|(((u32)((g_ts_15>>43u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_15>>44u)&0xfffffULL))|(((u32)(g_ts_16&0xfffULL))<<20u);}
ALWAYS_INLINE void bool_unpack_r44_outer_7(void) { g_in_A19=(((u32)((g_ts_16>>12u)&0x1ULL))<<1u)|(((u32)((g_ts_16>>13u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>14u)&0x1ULL))<<5u)|(((u32)((g_ts_16>>15u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>16u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>17u)&0x7ULL))<<13u)|(((u32)((g_ts_16>>20u)&0x1ULL))<<17u)|(((u32)((g_ts_16>>21u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>22u)&0x1ULL))<<24u)|(((u32)((g_ts_16>>23u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_16>>24u)&0x3fULL))|(((u32)((g_ts_16>>30u)&0x3ULL))<<7u)|(((u32)((g_ts_16>>32u)&0xffULL))<<10u)|(((u32)((g_ts_16>>40u)&0x1ULL))<<19u)|(((u32)((g_ts_16>>41u)&0xfULL))<<21u)|(((u32)((g_ts_16>>45u)&0x7ULL))<<26u)|(((u32)((g_ts_16>>48u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_16>>50u)&0x3ULL))|(((u32)((g_ts_16>>52u)&0x1ULL))<<3u)|(((u32)((g_ts_16>>53u)&0x3ULL))<<5u)|(((u32)((g_ts_16>>55u)&0x1ULL))<<8u)|(((u32)((g_ts_16>>56u)&0x1ULL))<<11u)|(((u32)((g_ts_16>>57u)&0x3ULL))<<14u)|(((u32)((g_ts_16>>59u)&0x3ULL))<<17u)|(((u32)((g_ts_16>>61u)&0x1ULL))<<20u)|(((u32)((g_ts_16>>62u)&0x1ULL))<<22u)|(((u32)((g_ts_16>>63u)&0x1ULL))<<24u)|(((u32)(g_ts_17&0x7ULL))<<25u)|(((u32)((g_ts_17>>3u)&0x1ULL))<<29u)|(((u32)((g_ts_17>>4u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_17>>5u)&0x1ffULL))|(((u32)((g_ts_17>>14u)&0xffULL))<<10u)|(((u32)((g_ts_17>>22u)&0x3ffULL))<<19u)|(((u32)((g_ts_17>>32u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_17>>34u)&0x1ffULL))|(((u32)((g_ts_17>>43u)&0xfffffULL))<<10u)|(((u32)((g_ts_17>>63u)&0x1ULL))<<31u);g_in_AL17=((u32)(g_ts_18&0xffffffffULL));}
ALWAYS_INLINE void bool_unpack_r44_outer_8(void) { g_in_A19=(((u32)((g_ts_18>>32u)&0x1ULL))<<1u)|(((u32)((g_ts_18>>33u)&0x1ULL))<<3u)|(((u32)((g_ts_18>>34u)&0x1ULL))<<5u)|(((u32)((g_ts_18>>35u)&0x1ULL))<<8u)|(((u32)((g_ts_18>>36u)&0x1ULL))<<11u)|(((u32)((g_ts_18>>37u)&0x7ULL))<<13u)|(((u32)((g_ts_18>>40u)&0x1ULL))<<17u)|(((u32)((g_ts_18>>41u)&0x1ULL))<<22u)|(((u32)((g_ts_18>>42u)&0x1ULL))<<24u)|(((u32)((g_ts_18>>43u)&0x1ULL))<<26u);g_in_db=((u32)((g_ts_18>>44u)&0x3fULL))|(((u32)((g_ts_18>>50u)&0x3ULL))<<7u)|(((u32)((g_ts_18>>52u)&0xffULL))<<10u)|(((u32)((g_ts_18>>60u)&0x1ULL))<<19u)|(((u32)((g_ts_18>>61u)&0x7ULL))<<21u)|(((u32)(g_ts_19&0x1ULL))<<24u)|(((u32)((g_ts_19>>1u)&0x7ULL))<<26u)|(((u32)((g_ts_19>>4u)&0x3ULL))<<30u);g_in_gb=((u32)((g_ts_19>>6u)&0x3ULL))|(((u32)((g_ts_19>>8u)&0x1ULL))<<3u)|(((u32)((g_ts_19>>9u)&0x3ULL))<<5u)|(((u32)((g_ts_19>>11u)&0x1ULL))<<8u)|(((u32)((g_ts_19>>12u)&0x1ULL))<<11u)|(((u32)((g_ts_19>>13u)&0x3ULL))<<14u)|(((u32)((g_ts_19>>15u)&0x3ULL))<<17u)|(((u32)((g_ts_19>>17u)&0x1ULL))<<20u)|(((u32)((g_ts_19>>18u)&0x1ULL))<<22u)|(((u32)((g_ts_19>>19u)&0xfULL))<<24u)|(((u32)((g_ts_19>>23u)&0x1ULL))<<29u)|(((u32)((g_ts_19>>24u)&0x1ULL))<<31u);g_in_hb=((u32)((g_ts_19>>25u)&0x1ffULL))|(((u32)((g_ts_19>>34u)&0xffULL))<<10u)|(((u32)((g_ts_19>>42u)&0x3ffULL))<<19u)|(((u32)((g_ts_19>>52u)&0x3ULL))<<30u);g_in_ER17=((u32)((g_ts_19>>54u)&0x1ffULL))|(((u32)((g_ts_19>>63u)&0x1ULL))<<10u)|(((u32)(g_ts_20&0x7ffffULL))<<11u)|(((u32)((g_ts_20>>19u)&0x1ULL))<<31u);g_in_AL17=((u32)((g_ts_20>>20u)&0xffffffffULL));}
LOCAL_NOINLINE void f13_leaf_v13(void) {
if (g_p1_n_f16 < P1_CAP_F16&&!g_p1_win_done) {
g_p1_n_f16++;
turboshake128_block_1344();
g_surv_f16.AL12=g_out_AL12;g_surv_f16.AR12=g_out_AR12;
g_surv_f16.AL11=g_p1_o.AL11;g_surv_f16.AR11=g_p1_o.AR11;
g_surv_f16.AL10=g_f16_h_AL10;g_surv_f16.AR10=g_f16_h_AR10;
g_surv_f16.EL15=g_p1_o.EL15;g_surv_f16.ER15=g_p1_o.ER15;
g_surv_f16.EL14=g_f16_h_EL14;g_surv_f16.ER14=g_f16_h_ER14;
g_surv_f16.T1_16_L=g_out_T1_16_L;g_surv_f16.T1_16_R=g_out_T1_16_R;
g_surv_f16.T1_15_L=g_out_T1_15_L;g_surv_f16.T1_15_R=g_out_T1_15_R;
g_surv_f16.T1_14_L=g_p1_o.cEL14 - g_p1_o.cAL10;g_surv_f16.T1_14_R=g_p1_o.cER14 - g_p1_o.cAR10;
g_surv_f16.T1_13_L=g_f16_h_T1_13_L;g_surv_f16.T1_13_R=g_f16_h_T1_13_R;
g_surv_f16.T1_12_Lb=g_out_T1_12_Lb;g_surv_f16.T1_12_Rb=g_out_T1_12_Rb;
g_surv_f16.CE12_Lb=g_out_CE12_Lb;g_surv_f16.CE12_Rb=g_out_CE12_Rb;
g_surv_f16.EL13_b=g_f16_h_EL13_b;g_surv_f16.ER13_b=g_f16_h_ER13_b;
g_surv_f16.w17=g_f16_cw17;g_surv_f16.w18=g_f16_cw18;g_surv_f16.w16=g_f16_win_w16;g_surv_f16.t4=(u32)(g_ts_0);
if (phase1_close_f16_survivor()) g_p1_win_done=1u;
}
}
LOCAL_NOINLINE void dfs_f13_b31(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_31_80000000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_31(st,br);
if (r>>7u) {
g_f16_win_w16=cw;f13_leaf_v13();
}
cw=bool_tog_80000000(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b30(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_30_40000000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_30(st,br);
if (r>>7u) {
dfs_f13_b31(r,cw);
}
cw=bool_tog_40000000(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b28(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_28_10000000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_28(st,br);
if (r>>7u) {
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_29(r,cw);
if (rx0>>7u) {
dfs_f13_b30(rx0,cw);
}
}
cw=bool_tog_10000000(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b19(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_19_08880000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_19(st,br);
if (r>>7u) {
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_20(r,cw);
if (rx0>>7u) {
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_21(rx0,cw);
if (rx1>>7u) {
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_22(rx1,cw);
if (rx2>>7u) {
g_win_f13_ex++;
u32 rx3=bool_f13_step_w_23(rx2,cw);
if (rx3>>7u) {
g_win_f13_ex++;
u32 rx4=bool_f13_step_w_24(rx3,cw);
if (rx4>>7u) {
g_win_f13_ex++;
u32 rx5=bool_f13_step_w_25(rx4,cw);
if (rx5>>7u) {
g_win_f13_ex++;
u32 rx6=bool_f13_step_w_26(rx5,cw);
if (rx6>>7u) {
g_win_f13_ex++;
u32 rx7=bool_f13_step_w_27(rx6,cw);
if (rx7>>7u) {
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
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b16(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_16_00010000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_16(st,br);
if (r>>7u) {
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_17(r,cw);
if (rx0>>7u) {
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_18(rx0,cw);
if (rx1>>7u) {
dfs_f13_b19(rx1,cw);
}
}
}
cw=bool_tog_00010000(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b15(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_15_00008000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_15(st,br);
if (r>>7u) {
dfs_f13_b16(r,cw);
}
cw=bool_tog_00008000(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b14(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_14_00004000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_14(st,br);
if (r>>7u) {
dfs_f13_b15(r,cw);
}
cw=bool_tog_00004000(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b12(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_12_00001000(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_12(st,br);
if (r>>7u) {
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_13(r,cw);
if (rx0>>7u) {
dfs_f13_b14(rx0,cw);
}
}
cw=bool_tog_00001000(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b11(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_11_00000800(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_11(st,br);
if (r>>7u) {
dfs_f13_b12(r,cw);
}
cw=bool_tog_00000800(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b10(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_10_00000400(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_10(st,br);
if (r>>7u) {
dfs_f13_b11(r,cw);
}
cw=bool_tog_00000400(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b9(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_9_00000200(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_9(st,br);
if (r>>7u) {
dfs_f13_b10(r,cw);
}
cw=bool_tog_00000200(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b5(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_5_04000020(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_5(st,br);
if (r>>7u) {
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_6(r,cw);
if (rx0>>7u) {
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_7(rx0,cw);
if (rx1>>7u) {
g_win_f13_ex++;
u32 rx2=bool_f13_step_w_8(rx1,cw);
if (rx2>>7u) {
dfs_f13_b9(rx2,cw);
}
}
}
}
cw=bool_tog_04000020(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b4(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_4_02000110(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_4(st,br);
if (r>>7u) {
dfs_f13_b5(r,cw);
}
cw=bool_tog_02000110(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b3(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_3_00100008(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_3(st,br);
if (r>>7u) {
dfs_f13_b4(r,cw);
}
cw=bool_tog_00100008(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_f13_b0(u32 st,u32 w16) {
g_win_f13_p++;
u32 cw=bool_snap0_0_00000001(w16);
u32 br=0u;
do {
u32 r=bool_f13_step_0(st,br);
if (r>>7u) {
g_win_f13_ex++;
u32 rx0=bool_f13_step_w_1(r,cw);
if (rx0>>7u) {
g_win_f13_ex++;
u32 rx1=bool_f13_step_w_2(rx0,cw);
if (rx1>>7u) {
dfs_f13_b3(rx1,cw);
}
}
}
cw=bool_tog_00000001(cw);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void eq17_leaf_v13(void) {
u32 cw17=g_leaf_w17,cw18=g_leaf_w18;
g_win_eq17++;
u32 h_EL14=g_p1_o.cEL14 - cw18,h_ER14=g_p1_o.cER14 - cw18;
u32 h_AL10=g_p1_o.cAL10 - cw18,h_AR10=g_p1_o.cAR10 - cw18;
u32 h_EL13_b=g_p1_o.EL13_cL - (g_p1_o.ne16L&h_EL14),h_ER13_b=g_p1_o.EL13_cR - (g_p1_o.ne16R&h_ER14);
u32 T1_13_cL=0u - g_p1_o.bA9L,T1_13_cR=0u - g_p1_o.bA9R;
u32 h_T1_13_L=T1_13_cL - (g_p1_o.a1211xL&h_AL10),h_T1_13_R=T1_13_cR - (g_p1_o.a1211xR&h_AR10);
u32 EL13=h_EL13_b - cw17,ER13=h_ER13_b - cw17;
u32 AL9=EL13 - h_T1_13_L,AR9=ER13 - h_T1_13_R;
u32 T1_12_L=g_out_T1_12_Lb - MAJ(g_p1_o.AL11,h_AL10,AL9),T1_12_R=g_out_T1_12_Rb - MAJ(g_p1_o.AR11,h_AR10,AR9);
u32 CE12_L=g_out_CE12_Lb - CH(g_p1_o.EL15,h_EL14,EL13),CE12_R=g_out_CE12_Rb - CH(g_p1_o.ER15,h_ER14,ER13);
g_f16_rhs16=((g_p1_o.AR11 - g_p1_o.AL11) - (bool_S0_64(h_AR10) - bool_S0_64(h_AL10)))
- ((g_out_T1_15_R - g_out_T1_15_L) - (bool_S1_64(h_ER14) - bool_S1_64(h_EL14)) - R44_DW15);
g_f16_ca1=CE12_R - T1_12_R - R44_DW16;g_f16_ca2=CE12_L - T1_12_L;
g_f16_ce1=CE12_R - R44_DW16;g_f16_ce2=CE12_L;
g_f16_mar_b=h_AR10&AR9;g_f16_mar_x=h_AR10^AR9;
g_f16_mal_b=h_AL10&AL9;g_f16_mal_x=h_AL10^AL9;
g_f16_cer_b=h_ER14&ER13;g_f16_cer_e=~h_ER14;
g_f16_cel_b=h_EL14&EL13;g_f16_cel_e=~h_EL14;
g_f16_h_AL10=h_AL10;g_f16_h_AR10=h_AR10;g_f16_h_EL14=h_EL14;g_f16_h_ER14=h_ER14;
g_f16_h_T1_13_L=h_T1_13_L;g_f16_h_T1_13_R=h_T1_13_R;
g_f16_h_EL13_b=h_EL13_b;g_f16_h_ER13_b=h_ER13_b;g_f16_cw17=cw17;g_f16_cw18=cw18;
dfs_f13_b0(0x30u,0x016e007cu);
}
LOCAL_NOINLINE void dfs_L_b30(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_29(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_30(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_30(g_p1_o,cs,w17);
u32 cw18=bool_snap0_30_40000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_30(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_30(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_31(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_31(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
g_leaf_w17=w17;g_leaf_w18=cw18;eq17_leaf_v13();
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_40000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b29(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_28(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_29(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_29(g_p1_o,cs,p0);
u32 cw17=bool_snap0_29_20000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b30(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_20000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b25(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_24(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_25(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_25(g_p1_o,cs,p0);
u32 cw17=bool_snap0_25_02000000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_25(g_p1_o,cm,cx,cw17,w18);
u32 px0=bool_pre18_chk_26(g_p1_o,csx0,w18);
u32 qx0=bool_post17_chk1_26(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_26(g_p1_o,mx0,xx0,cw17,w18);
u32 px1=bool_pre18_chk_27(g_p1_o,csx1,w18);
u32 qx1=bool_post17_chk1_27(g_p1_o,csx1,px1,cw17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx2=bool_slice1_carry_27(g_p1_o,mx1,xx1,cw17,w18);
u32 px2=bool_pre18_chk_28(g_p1_o,csx2,w18);
u32 qx2=bool_post17_chk1_28(g_p1_o,csx2,px2,cw17);
if ((qx2>>8u)&1u) {
u32 mx2=bool_pack_mid(csx2,px2,qx2);
u32 xx2=bool_pack_cx(px2,qx2);
dfs_L_b29(mx2,xx2,cw17,w18);
}
}
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_02000000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b24(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_23(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_24(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_24(g_p1_o,cs,w17);
u32 cw18=bool_snap0_24_05000000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_24(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b25(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_05000000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b22(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_21(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_22(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_22(g_p1_o,cs,w17);
u32 cw18=bool_snap0_22_00400000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_22(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_22(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_23(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_23(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b24(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00400000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b18(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_17(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_18(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_18(g_p1_o,cs,w17);
u32 cw18=bool_snap0_18_00040000(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_18(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_18(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_19(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_19(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_19(g_p1_o,mx0,xx0,w17,cw18);
u32 px1=bool_pre18_chk_20(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_20(g_p1_o,csx1,px1,w17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx2=bool_slice1_carry_20(g_p1_o,mx1,xx1,w17,cw18);
u32 px2=bool_pre18_chk_21(g_p1_o,csx2,cw18);
u32 qx2=bool_post17_chk1_21(g_p1_o,csx2,px2,w17);
if ((qx2>>8u)&1u) {
u32 mx2=bool_pack_mid(csx2,px2,qx2);
u32 xx2=bool_pack_cx(px2,qx2);
dfs_L_b22(mx2,xx2,w17,cw18);
}
}
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00040000(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b17(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_16(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_17(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_17(g_p1_o,cs,p0);
u32 cw17=bool_snap0_17_00020000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b18(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00020000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b16(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_15(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_16(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_16(g_p1_o,cs,p0);
u32 cw17=bool_snap0_16_80010000(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b17(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_80010000(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b13(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_12(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_13(g_p1_o,cs);
u32 qctx=bool_post17_qctx_13(g_p1_o,cs,pd);
u32 cw18=bool_snap0_13_10002000(w18);
u32 cw17_0=bool_snap0_13_00002000(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_13(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_13(g_p1_o,cm,cx,cw17,cw18);
u32 px0=bool_pre18_chk_14(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_14(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx1=bool_slice1_carry_14(g_p1_o,mx0,xx0,cw17,cw18);
u32 px1=bool_pre18_chk_15(g_p1_o,csx1,cw18);
u32 qx1=bool_post17_chk1_15(g_p1_o,csx1,px1,cw17);
if ((qx1>>8u)&1u) {
u32 mx1=bool_pack_mid(csx1,px1,qx1);
u32 xx1=bool_pack_cx(px1,qx1);
dfs_L_b16(mx1,xx1,cw17,cw18);
}
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_00002000(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_10002000(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_L_b11(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_10(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_11(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_11(g_p1_o,cs,w17);
u32 cw18=bool_snap0_11_00000800(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_11(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_11(g_p1_o,cm,cx,w17,cw18);
u32 px0=bool_pre18_chk_12(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_12(g_p1_o,csx0,px0,w17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b13(mx0,xx0,w17,cw18);
}
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000800(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b10(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_9(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_10(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_10(g_p1_o,cs,w17);
u32 cw18=bool_snap0_10_80084400(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_10(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b11(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_80084400(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b9(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_8(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_9(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_9(g_p1_o,cs,w17);
u32 cw18=bool_snap0_9_00000200(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_9(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b10(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000200(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b8(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_7(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_8(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_8(g_p1_o,cs,w17);
u32 cw18=bool_snap0_8_20100100(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_8(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b9(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_20100100(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b7(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_6(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_7(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_7(g_p1_o,cs,w17);
u32 cw18=bool_snap0_7_00000080(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_7(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b8(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000080(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b6(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_5(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_6(g_p1_o,cs);
u32 qctx=bool_post17_qctx_6(g_p1_o,cs,pd);
u32 cw18=bool_snap0_6_00811040(w18);
u32 cw17_0=bool_snap0_6_08200040(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_6(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b7(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_08200040(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00811040(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_L_b5(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p18_lo=bool_lfsr4(g_p1_p18_lo);
if (bool_eq4_1(g_p1_p18_lo)) g_p1_p18_hi=bool_inc28(g_p1_p18_hi);
u32 cs=bool_slice1_carry_4(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_5(g_p1_o,cs);
u32 p18ctx=bool_post17_p18ctx_5(g_p1_o,cs,w17);
u32 cw18=bool_snap0_5_00000020(w18);
u32 br=0u;
do {
u32 q0=bool_post17_chk1_p18_5(g_p1_o,cs,pd,p18ctx);
if ((q0>>8u)&1u) {
u32 cm=bool_pack_mid(cs,pd,q0);
u32 cx=bool_pack_cx(pd,q0);
dfs_L_b6(cm,cx,w17,cw18);
}
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000020(cw18);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b3(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_2(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_3(g_p1_o,cs);
u32 qctx=bool_post17_qctx_3(g_p1_o,cs,pd);
u32 cw18=bool_snap0_3_00000008(w18);
u32 cw17_0=bool_snap0_3_c4100028(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_3(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
g_p1_ex1_lo=bool_lfsr4(g_p1_ex1_lo);
if (bool_eq4_1(g_p1_ex1_lo)) g_p1_ex1_hi=bool_inc30(g_p1_ex1_hi);
u32 csx0=bool_slice1_carry_3(g_p1_o,cm,cx,cw17,cw18);
u32 px0=bool_pre18_chk_4(g_p1_o,csx0,cw18);
u32 qx0=bool_post17_chk1_4(g_p1_o,csx0,px0,cw17);
if ((qx0>>8u)&1u) {
u32 mx0=bool_pack_mid(csx0,px0,qx0);
u32 xx0=bool_pack_cx(px0,qx0);
dfs_L_b5(mx0,xx0,cw17,cw18);
}
}
qd=bool_adv_q(qd);
cw17=bool_tog_c4100028(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000008(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_L_b2(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_p17_lo=bool_lfsr4(g_p1_p17_lo);
if (bool_eq4_1(g_p1_p17_lo)) g_p1_p17_hi=bool_inc28(g_p1_p17_hi);
u32 cs=bool_slice1_carry_1(g_p1_o,cm_in,cx_in,w17,w18);
u32 p0=bool_pre18_chk_2(g_p1_o,cs,w18);
u32 qd=bool_post17_chk_dual_pack_2(g_p1_o,cs,p0);
u32 cw17=bool_snap0_2_00000004(w17);
u32 br=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,p0,qd);
u32 cx=bool_pack_cx(p0,qd);
dfs_L_b3(cm,cx,cw17,w18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000004(cw17);
br=bool_bit_flip1(br);
} while (br);
}
LOCAL_NOINLINE void dfs_L_b1(u32 cm_in,u32 cx_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=bool_slice1_carry_0(g_p1_o,cm_in,cx_in,w17,w18);
u32 pd=bool_pre18_chk_dual_1(g_p1_o,cs);
u32 qctx=bool_post17_qctx_1(g_p1_o,cs,pd);
u32 cw18=bool_snap0_1_00000002(w18);
u32 cw17_0=bool_snap0_1_00000002(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_1(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b2(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_00000002(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00000002(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
LOCAL_NOINLINE void dfs_L_b0(u32 cs_in,u32 w17,u32 w18) {
g_p1_q_lo=bool_lfsr4(g_p1_q_lo);
if (bool_eq4_1(g_p1_q_lo)) g_p1_q_hi=bool_inc17(g_p1_q_hi);
u32 cs=cs_in;
u32 pd=bool_pre18_chk_dual_0(g_p1_o,cs);
u32 qctx=bool_post17_qctx_0(g_p1_o,cs,pd);
u32 cw18=bool_snap0_0_00200015(w18);
u32 cw17_0=bool_snap0_0_10000001(w17);
u32 b1=0u;
do {
u32 qd=bool_post17_chk_dual_q_0(g_p1_o,cs,pd,qctx);
u32 cw17=cw17_0;
u32 b0=0u;
do {
if ((qd>>16u)&1u) {
u32 cm=bool_pack_mid(cs,pd,qd);
u32 cx=bool_pack_cx(pd,qd);
dfs_L_b1(cm,cx,cw17,cw18);
}
qd=bool_adv_q(qd);
cw17=bool_tog_10000001(cw17);
b0=bool_bit_flip1(b0);
} while (b0);
pd=bool_shr12_keep_x(pd);
cw18=bool_tog_00200015(cw18);
b1=bool_bit_flip1(b1);
} while (b1);
}
ALWAYS_INLINE void bool_eval_outer_r44(void) {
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
u32 a20s=A20 - bool_S0_64(A19);
u32 xL18_17=AL18^AL17,xR18_17=xL18_17^(CORE_M_A19^B31_DK);
u32 x19_18L=A19^AL18,x19_18R=x19_18L^CORE_M_A19;
u32 T1_20_L=a20s - ((x19_18L&xL18_17)^AL18);
u32 T1_20_R=a20s - ((x19_18R&xR18_17)^AR18);
u32 AL16=E20 - T1_20_L,AR16=E20 - T1_20_R;
u32 s1e19L=bool_S1_64(EL19),s1e19R=s1e19L^S1_ME20;
u32 e18_17L=EL18^EL17,e18_17R=e18_17L^(CORE_M_E19^0x80000200u);
u32 EL16=T1_20_L - s1e19L - (EL17^(EL19&e18_17L)) - KW20L;
u32 ER16=T1_20_R - s1e19R - (ER17^(ER19&e18_17R)) - KW20R;
u32 xL17_16=AL17^AL16,xR17_16=AR17^AR16;
u32 s0a18L=bool_S0_64(AL18),s0a18R=s0a18L^S0_MA19;
u32 T1_19_L=A19 - (s0a18L + ((xL18_17&xL17_16)^AL17));
u32 T1_19_R=A19 - (s0a18R + ((xR18_17&xR17_16)^AR17));
u32 AL15=EL19 - T1_19_L,AR15=ER19 - T1_19_R;
u32 s1e18L=bool_S1_64(EL18),s1e18R=s1e18L^S1_ME19;
u32 EL15=T1_19_L - s1e18L - CH(EL18,EL17,EL16) - KW19L;
u32 ER15=T1_19_R - s1e18R - CH(ER18,ER17,ER16) - KW19R;
u32 xL16_15=AL16^AL15,xR16_15=AR16^AR15;
u32 s0a17L=bool_S0_64(AL17),s0a17R=s0a17L^S0_DK;
u32 T1_18_L=AL18 - (s0a17L + ((xL17_16&xL16_15)^AL16));
u32 T1_18_R=AR18 - (s0a17R + ((xR17_16&xR16_15)^AR16));
u32 AL14=EL18 - T1_18_L,AR14=ER18 - T1_18_R;
u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;
u32 T1_17_L=AL17 - (bool_S0_64(AL16) + ((xL16_15&xL15_14)^AL15));
u32 T1_17_R=AR17 - (bool_S0_64(AR16) + ((xR16_15&xR15_14)^AR15));
u32 AL13=EL17 - T1_17_L,AR13=ER17 - T1_17_R;
u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 T1_16_L=AL16 - (bool_S0_64(AL15) + ((xL15_14&xL14_13)^AL14));
u32 T1_16_R=AR16 - (bool_S0_64(AR15) + ((xR15_14&xR14_13)^AR14));
u32 AL12=EL16 - T1_16_L,AR12=ER16 - T1_16_R;
u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 T1_15_L=AL15 - (bool_S0_64(AL14) + ((xL14_13&xL13_12)^AL13));
u32 T1_15_R=AR15 - (bool_S0_64(AR14) + ((xR14_13&xR13_12)^AR13));
u32 AL11=EL15 - T1_15_L,AR11=ER15 - T1_15_R;
u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 T1_14_L=AL14 - (bool_S0_64(AL13) + ((xL13_12&xL12_11)^AL12));
u32 T1_14_R=AR14 - (bool_S0_64(AR13) + ((xR13_12&xR12_11)^AR12));
u32 s1_er17=bool_S1_64(ER17);
u32 cEL14=T1_18_L - SHA256_K_18 - bool_s1_el17_from_er17(s1_er17) - CH(EL17,EL16,EL15);
u32 cER14=T1_18_R - K18R - s1_er17 - CH(ER17,ER16,ER15);
u32 T1_12_Lb=AL12 - bool_S0_64(AL11),T1_12_Rb=AR12 - bool_S0_64(AR11);
u32 CE12_Lb_nk=T1_16_L - bool_S1_64(EL15);
u32 CE12_Rb_nk=T1_16_R - bool_S1_64(ER15);
g_out_AL12=AL12;g_out_AR12=AR12;
g_out_T1_16_L=T1_16_L;g_out_T1_16_R=T1_16_R;
g_out_T1_15_L=T1_15_L;g_out_T1_15_R=T1_15_R;
g_out_T1_12_Lb=T1_12_Lb;g_out_T1_12_Rb=T1_12_Rb;
g_out_CE12_Lb=CE12_Lb_nk - SHA256_K_16;g_out_CE12_Rb=CE12_Rb_nk - SHA256_K_16;
g_p1_o.cEL14=cEL14;g_p1_o.cER14=cER14;
g_p1_o.cAL10=cEL14 - T1_14_L;g_p1_o.cAR10=cER14 - T1_14_R;
g_p1_o.EL13_cL=T1_17_L - SHA256_K_17 - bool_S1_64(EL16) - (EL16&EL15);
g_p1_o.EL13_cR=T1_17_R - K17R - bool_S1_64(ER16) - (ER16&ER15);
g_p1_o.ne16L=~EL16;g_p1_o.ne16R=~ER16;
g_p1_o.bA9L=bool_S0_64(AL12) + (AL12&AL11) - AL13;
g_p1_o.bA9R=bool_S0_64(AR12) + (AR12&AR11) - AR13;
g_p1_o.a1211xL=xL12_11;g_p1_o.a1211xR=xR12_11;
g_p1_o.AL11=AL11;g_p1_o.AR11=AR11;g_p1_o.EL15=EL15;g_p1_o.ER15=ER15;
g_p1_o.rhs17=DW8P16 - (CE12_Rb_nk - CE12_Lb_nk) + (T1_12_Rb - T1_12_Lb);
}
LOCAL_NOINLINE void phase1_eval_outer(void) {
bool_eval_outer_r44();
dfs_L_b0(P1_CS_INIT_V3,0x04909580u,g_pp_w_m2_wit);
}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p17_hi >= P1_SUB_CAP_P17_HI || \
g_win_p18_hi>=P1_SUB_CAP_P18_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq17>=P1_SUB_CAP_EQ17||g_win_f13_p>=P1_SUB_CAP_F13_P||\
g_win_f13_ex>=P1_SUB_CAP_F13_EX||g_p1_n_f16>=P1_CAP_F16||!p1_ext15_lt_cap()||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void) {
g_p1_q_lo=1u;g_p1_p17_lo=1u;g_p1_p18_lo=1u;g_p1_ex1_lo=1u;
g_win_q_hi=0ULL;g_win_p17_hi=0ULL;g_win_p18_hi=0ULL;g_win_ex1_hi=0ULL;
g_win_eq17=0ULL;g_win_f13_p=0ULL;g_win_f13_ex=0ULL;
for (u64 blk=0ULL;blk < P1_SUB_BLKS;blk++) {
if (P1_SUB_STOP()) break;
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
LOCAL_NOINLINE u32 phase1_run_window(void) {
g_p1_n_f16=0ULL;g_p1_win_done=0u;
g_win_n_eq14=0ULL;g_win_n_r13=0ULL;g_win_n_r12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_f9=0ULL;g_win_ext15_hi=0ULL;g_win_ext15_lo=0ULL;
for (u64 sub=0ULL;sub < P1_N_SUB;sub++) {
if (g_p1_n_f16>=P1_CAP_F16||!p1_ext15_lt_cap()||g_p1_win_done) break;
phase1_run_subwindow();
}
return g_p1_win_done;
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
const u64 lim_w2=P1_G_WIN_W2,lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;
u64 w2=0ULL,w1=0ULL,w0=0ULL;
while (w2 < lim_w2||(w2==lim_w2&&(w1 < lim_hi||(w1==lim_hi&&w0 < lim_lo)))) {
if (phase1_run_window()) return 1u;
w0++;
if (w0==0ULL) { w1++;if (w1==0ULL) w2++;}
}
return (g_ncores > 0u)?1u:0u;
}
LOCAL_NOINLINE u32 confirm_candidate_r44(blk16_t b0,state8_t cv1,u32 w8) {
if (g_ncores==0u) return 0u;
u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3];
u32 se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
blk16_t ml,mr;
#define R44_BACK_STEP(rk, kval, tgt) do { \
u32 t2=S0(sa) + MAJ(sa,sb,sc);\
u32 t1=(tgt) - t2;\
u32 wr=t1 - sh - S1(se) - CH(se,sf,sg) - (kval);\
ml.w[(rk)]=wr;mr.w[(rk)]=wr;\
sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));\
} while (0)
u32 e4_c=g_c_CW8 - w8;
u32 a0_c=e4_c;
R44_BACK_STEP(0,SHA256_K_0,a0_c);
R44_BACK_STEP(1,SHA256_K_1,g_c_A1);
R44_BACK_STEP(2,SHA256_K_2,g_c_A2);
R44_BACK_STEP(3,SHA256_K_3,g_c_A3);
R44_BACK_STEP(4,SHA256_K_4,g_c_A4);
R44_BACK_STEP(5,SHA256_K_5,g_c_A5);
R44_BACK_STEP(6,SHA256_K_6,g_c_A6);
R44_BACK_STEP(7,SHA256_K_7,g_c_A7);
#undef R44_BACK_STEP
ml.w[8]=w8;mr.w[8]=w8 + R44_DW8;
ml.w[9]=g_c_WL_9;mr.w[9]=ml.w[9] + g_c_DW9;
ml.w[10]=g_c_WL_10;mr.w[10]=ml.w[10] + g_c_DW10;
ml.w[11]=g_c_WL_11;mr.w[11]=ml.w[11] + g_c_DW11;
ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12] + g_c_DW12;
ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13] + R44_DW13;
ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14] + R44_DW14;
ml.w[15]=g_c_WL_15;mr.w[15]=ml.w[15] + R44_DW15;
u32 w16=s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
if (w16!=g_c_W16) return 0u;
u32 w17=s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
if (w17!=g_c_W17) return 0u;
u32 w18=s1(w16) + ml.w[11] + s0(ml.w[3]) + ml.w[2];
if (w18!=g_c_W18) return 0u;
u32 w19=s1(w17) + ml.w[12] + s0(ml.w[4]) + ml.w[3];
u32 dw19_k=w19^R44_W19_L;
if ((dw19_k&~R44_K6_SUP)!=0u) return 0u;
if ((((dw19_k>>4u)^(dw19_k>>23u))&1u)!=0u) return 0u;
if ((((dw19_k>>2u)^(dw19_k>>21u))&1u)!=0u) return 0u;
if ((((dw19_k>>2u)^(dw19_k>>30u))&1u)!=0u) return 0u;
u32 t1_19v=g_c_L19_7 + S1(g_c_L19_4) + CH(g_c_L19_4,g_c_L19_5,g_c_L19_6) + SHA256_K_19 + w19;
u32 a19_v=t1_19v + S0(g_c_L19_0) + MAJ(g_c_L19_0,g_c_L19_1,g_c_L19_2);
u32 e19_v=g_c_L19_3 + t1_19v;
u32 t1_20v=g_c_L19_6 + S1(e19_v) + CH(e19_v,g_c_L19_4,g_c_L19_5) + SHA256_K_20;
u32 ca_v=t1_20v + S0(a19_v) + MAJ(a19_v,g_c_L19_0,g_c_L19_1);
u32 ce_v=g_c_L19_2 + t1_20v;
u32 w20=s1(w18) + ml.w[13] + s0(ml.w[5]) + ml.w[4];
if (ds0_add(w20,B31_DK)!=(0u - R44_DW19)||ds1_add(w20,B31_DK)!=(0u - R44_DW15)) return 0u;
if (((ca_v + w20)&CORE_XA)!=RING_APM||((ce_v + w20)&CORE_ME4)!=CORE_VE4) return 0u;
if (g_win_n_g1>=R44_CAP_G1) return 0u;
g_win_n_g1++;
state8_t hl=compress44_reg(cv1,ml);
state8_t hr=compress44_reg(cv1,mr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|
(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if (diff!=0u) return 0u;
#define OUT_W(i) do { \
store_u32_be(&g_r44_out_m0[4u * (i)],b0.w[(i)]);\
store_u32_be(&g_r44_out_m1[4u * (i)],b0.w[(i)]);\
store_u32_be(&g_r44_out_m0[64u + 4u * (i)],ml.w[(i)]);\
store_u32_be(&g_r44_out_m1[64u + 4u * (i)],mr.w[(i)]);\
} while (0)
OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);
OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);
OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);
OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
g_r44_found=1u;
return 1u;
}
/* Exact high-bit (b=25,27,29) half-subtractor / half-adder & bx0+ch delta helpers (bit b assumed 0 in w8 -> a0,e0 -= 1<<b, wt += 1<<b) */
ALWAYS_INLINE u32 p2_sub_b25(u32 x){ return x - (1u<<25u); }
ALWAYS_INLINE u32 p2_sub_b27(u32 x){ return x - (1u<<27u); }
ALWAYS_INLINE u32 p2_sub_b29(u32 x){ return x - (1u<<29u); }
ALWAYS_INLINE u32 p2_add_b25(u32 x){ return x + (1u<<25u); }
ALWAYS_INLINE u32 p2_add_b27(u32 x){ return x + (1u<<27u); }
ALWAYS_INLINE u32 p2_add_b29(u32 x){ return x + (1u<<29u); }
ALWAYS_INLINE u32 p2_t_delta(u32 t_prev,u32 a_old,u32 a_new,u32 e_old,u32 e_new,u32 bx0,u32 g0,u32 fg0){
return t_prev + ((a_old&bx0) - (a_new&bx0)) + ((g0^(e_old&fg0)) - (g0^(e_new&fg0)));
}
LOCAL_NOINLINE u32 eval_b0_f8(blk16_t b0,u32 cw8,u32 c_w1_base,u32 w16_c,u32 *n_w16_io) {
state8_t iv={ {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
state8_t cv1=compress44_reg(iv,b0);
u32 cv0=cv1.w[0],cv1_=cv1.w[1],cv2=cv1.w[2],cv3=cv1.w[3];
u32 cv4=cv1.w[4],cv5=cv1.w[5],cv6=cv1.w[6],cv7=cv1.w[7];
u32 s0a_mj=bool_S0_64(cv0) + MAJ(cv0,cv1_,cv2);
u32 c_a0=s0a_mj + cv7 + bool_S1_64(cv4) + CH(cv4,cv5,cv6) + SHA256_K_0;
u32 c_e0=cv3 - s0a_mj;
u32 mb01=cv0&cv1_,bx0=cv0^cv1_,g0=cv5,fg0=cv4^cv5;
u32 c_w1=c_w1_base - cv6 - SHA256_K_1 - mb01;
u32 wb=R44_W8_WIT;
u32 kb0=g_pp_f8_b0,kb1=g_pp_f8_b1,kb2=g_pp_f8_b2,kb3=g_pp_f8_b3;
u32 kb4=g_pp_f8_b4,kb5=g_pp_f8_b5,kb6=g_pp_f8_b6,kb7=g_pp_f8_b7,kb8=g_pp_f8_b8;
u32 n_w16=*n_w16_io;
#define P2_CHK_W1(TVAL, AVAL, EVAL, WTVAL, W8VAL) do { \
u32 _w1=(TVAL) - bool_S0_64(AVAL) - bool_S1_64(EVAL);\
if (bool_s0_61(_w1)==(WTVAL)&&n_w16 < R44_CAP_W16) {\
n_w16++;\
if (confirm_candidate_r44(b0,cv1,(W8VAL))) { *n_w16_io=n_w16;return 1u; }\
}\
} while (0)
#define P2_CHK_W1_D(TVAL, AVAL, EVAL, S0V, S1V, WTVAL, W8VAL) do { \
u32 _w1=(TVAL) - (S0V) - (S1V);\
if (bool_s0_61(_w1)==(WTVAL)&&n_w16 < R44_CAP_W16) {\
n_w16++;\
if (confirm_candidate_r44(b0,cv1,(W8VAL))) { *n_w16_io=n_w16;return 1u; }\
}\
} while (0)
for (u32 m=0u;m < 512u;m++) {
u32 x=((m&1u)?kb0:0u)|((m&2u)?kb1:0u)|((m&4u)?kb2:0u)|((m&8u)?kb3:0u)|
      ((m&16u)?kb4:0u)|((m&32u)?kb5:0u)|((m&64u)?kb6:0u)|((m&128u)?kb7:0u)|((m&256u)?kb8:0u);
u32 w8_0=wb|x;
u32 a0_0=cw8 - w8_0;
u32 w0_0=a0_0 - c_a0;
u32 e0_0=a0_0 + c_e0;
u32 wt_0=w16_c - w0_0;
u32 t_0=c_w1 - (a0_0&bx0) - (g0^(e0_0&fg0));
u32 s0_0=bool_S0_64(a0_0),s1_0=bool_S1_64(e0_0);
/* 8-way (b25, b27, b29) oct with delta S0/S1 and high-bit-only a0/e0/wt/t updates */
P2_CHK_W1_D(t_0,a0_0,e0_0,s0_0,s1_0,wt_0,w8_0);
{
u32 a29=p2_sub_b29(a0_0),e29=p2_sub_b29(e0_0),wt29=p2_add_b29(wt_0);
u32 t29=p2_t_delta(t_0,a0_0,a29,e0_0,e29,bx0,g0,fg0);
P2_CHK_W1_D(t29,a29,e29,s0_0^S0(a0_0^a29),s1_0^S1(e0_0^e29),wt29,w8_0|(1u<<29u));
}
{
u32 a27=p2_sub_b27(a0_0),e27=p2_sub_b27(e0_0),wt27=p2_add_b27(wt_0);
u32 t27=p2_t_delta(t_0,a0_0,a27,e0_0,e27,bx0,g0,fg0);
u32 s0_27=s0_0^S0(a0_0^a27),s1_27=s1_0^S1(e0_0^e27);
P2_CHK_W1_D(t27,a27,e27,s0_27,s1_27,wt27,w8_0|(1u<<27u));
u32 a29=p2_sub_b29(a27),e29=p2_sub_b29(e27),wt29=p2_add_b29(wt27);
u32 t29=p2_t_delta(t27,a27,a29,e27,e29,bx0,g0,fg0);
P2_CHK_W1_D(t29,a29,e29,s0_27^S0(a27^a29),s1_27^S1(e27^e29),wt29,w8_0|(1u<<27u)|(1u<<29u));
}
{
u32 a25=p2_sub_b25(a0_0),e25=p2_sub_b25(e0_0),wt25=p2_add_b25(wt_0);
u32 t25=p2_t_delta(t_0,a0_0,a25,e0_0,e25,bx0,g0,fg0);
u32 s0_25=s0_0^S0(a0_0^a25),s1_25=s1_0^S1(e0_0^e25);
P2_CHK_W1_D(t25,a25,e25,s0_25,s1_25,wt25,w8_0|(1u<<25u));
{
u32 a29=p2_sub_b29(a25),e29=p2_sub_b29(e25),wt29=p2_add_b29(wt25);
u32 t29=p2_t_delta(t25,a25,a29,e25,e29,bx0,g0,fg0);
P2_CHK_W1_D(t29,a29,e29,s0_25^S0(a25^a29),s1_25^S1(e25^e29),wt29,w8_0|(1u<<25u)|(1u<<29u));
}
{
u32 a27=p2_sub_b27(a25),e27=p2_sub_b27(e25),wt27=p2_add_b27(wt25);
u32 t27=p2_t_delta(t25,a25,a27,e25,e27,bx0,g0,fg0);
u32 s0_27=s0_25^S0(a25^a27),s1_27=s1_25^S1(e25^e27);
P2_CHK_W1_D(t27,a27,e27,s0_27,s1_27,wt27,w8_0|(1u<<25u)|(1u<<27u));
u32 a29=p2_sub_b29(a27),e29=p2_sub_b29(e27),wt29=p2_add_b29(wt27);
u32 t29=p2_t_delta(t27,a27,a29,e27,e29,bx0,g0,fg0);
P2_CHK_W1_D(t29,a29,e29,s0_27^S0(a27^a29),s1_27^S1(e27^e29),wt29,w8_0|(1u<<25u)|(1u<<27u)|(1u<<29u));
}
}
}
#undef P2_CHK_W1
#undef P2_CHK_W1_D
*n_w16_io=n_w16;
return 0u;
}
LOCAL_NOINLINE u32 run_window_r44(void) {
u32 cw8=g_c_CW8,c_w1_base=g_c_A1,w16_c=g_c_W16C;
g_win_n_g1=0u;
u32 n_w16=0u,blk_in_sub=0u;
for (u32 so=0u;so < R44_TS_SUB_OUT;so++) {
for (u32 si=0u;si < R44_TS_SUB_IN;si++) {
turboshake128_block_1344();
blk16_t b0,b1;
b0.w[0]=(u32)(g_ts_0);b0.w[1]=(u32)(g_ts_0>>32u);b0.w[2]=(u32)(g_ts_1);b0.w[3]=(u32)(g_ts_1>>32u);
b0.w[4]=(u32)(g_ts_2);b0.w[5]=(u32)(g_ts_2>>32u);b0.w[6]=(u32)(g_ts_3);b0.w[7]=(u32)(g_ts_3>>32u);
b0.w[8]=(u32)(g_ts_4);b0.w[9]=(u32)(g_ts_4>>32u);b0.w[10]=(u32)(g_ts_5);b0.w[11]=(u32)(g_ts_5>>32u);
b0.w[12]=(u32)(g_ts_6);b0.w[13]=(u32)(g_ts_6>>32u);b0.w[14]=(u32)(g_ts_7);b0.w[15]=(u32)(g_ts_7>>32u);
b1.w[0]=(u32)(g_ts_8);b1.w[1]=(u32)(g_ts_8>>32u);b1.w[2]=(u32)(g_ts_9);b1.w[3]=(u32)(g_ts_9>>32u);
b1.w[4]=(u32)(g_ts_10);b1.w[5]=(u32)(g_ts_10>>32u);b1.w[6]=(u32)(g_ts_11);b1.w[7]=(u32)(g_ts_11>>32u);
b1.w[8]=(u32)(g_ts_12);b1.w[9]=(u32)(g_ts_12>>32u);b1.w[10]=(u32)(g_ts_13);b1.w[11]=(u32)(g_ts_13>>32u);
b1.w[12]=(u32)(g_ts_14);b1.w[13]=(u32)(g_ts_14>>32u);b1.w[14]=(u32)(g_ts_15);b1.w[15]=(u32)(g_ts_15>>32u);
if (eval_b0_f8(b0,cw8,c_w1_base,w16_c,&n_w16)) return 1u;
if (eval_b0_f8(b1,cw8,c_w1_base,w16_c,&n_w16)) return 1u;
blk_in_sub++;
if (blk_in_sub==8u) { blk_in_sub=0u;n_w16=0u; }
}
}
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r44(void) {
const u64 lim_hi=R44_G_WIN_HI,lim_lo=R44_G_WIN_LO;
u64 hi=0ULL,lo=0ULL;
while (hi < lim_hi||(hi==lim_hi&&lo < lim_lo)) {
if (run_window_r44()) return 1u;
lo++;
if (lo==0ULL) hi++;
}
return 0u;
}
u32 r44_realiv_v3_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7) {
preprocess_derive_attack_params();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores=0u;
g_r44_found=0u;
if (!phase1_collect_routeB_cores()) return 0u;
return phase2_online_r44();
}
```

## 6. [CITE:SEC6] Reference Phase-1 Sub-Window Census & Per-Cap Budget Summary (`Table 4.1` / `Table 4.2`)

### Table 4.1: [CITE:TBL41] Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^44 = 158,329,674,399,744` Outers) Whole-Block `9*B_det` & `31,457,286`-Outer `05FE+0x1e9a203e` H8 Census
Identical `P1_SUB_CAP_*` constants appear in `r44_realiv_v3.c` (`lines 71-77`). Each 9-outer `TurboSHAKE128` block executes uncapped with non-wrapping `bool_inc17/28/30` and `u64` counters; block-level first-hit `10x`-var Chebyshev sums to `7.257e-08`.
| Counter | Macro | Stride | `9*B_det` | Mean/Out | SD/Out | `P1_SUB_CAP` | Block First-Hit Cheb |
|---|---|---:|---:|---:|---:|---:|---:|
| `quad` | `P1_SUB_CAP_Q_HI` | `15` | `297549` | `15.000270` | `14.365667` | `160000000000000` | `5.973e-10` |
| `pair17` | `P1_SUB_CAP_P17_HI` | `15` | `116785296` | `8.142907` | `14.478024` | `87500000000000` | `7.112e-10` |
| `pair18` | `P1_SUB_CAP_P18_HI` | `15` | `184311936` | `46.383507` | `62.157019` | `495000000000000` | `1.114e-09` |
| `ex1` | `P1_SUB_CAP_EX1_HI` | `15` | `578323584` | `31.989544` | `58.271916` | `343000000000000` | `9.945e-10` |
| `eq17` | `P1_SUB_CAP_EQ17` | `1` | `301989888` | `0.007843` | `0.293056` | `1360000000000` | `1.876e-08` |
| `f13_pair` | `P1_SUB_CAP_F13_P` | `1` | `9895302660096` | `0.015070` | `0.724922` | `2650000000000` | `2.507e-08` |
| `f13_ex1` | `P1_SUB_CAP_F13_EX` | `1` | `13699469279232` | `0.015667` | `0.742224` | `2750000000000` | `2.532e-08` |

### Table 4.2: [CITE:TBL42] Complete Per-Cap Enumeration (`v3f`: Base `v17` Sub-Budget + `D5`/`D7` Heuristic Caps)
| Cap Constant | Exact Limit | Bound / Calibration Basis | Budget |
|---|---:|---|---:|
| `P1_SUB_CAP_*` (7 counters) | Table 4.1 | `31.46M`-outer census + `9*B_det` + `10x`-var Block First-Hit Cheb | `7.257e-08` |
| `P1_CAP_F16` | `11,932,747,468,285,515,776` | Bounded Block First-Hit Bernstein (`expo=11234.7`) | `0.000e+00` |
| `P1_CAP_EQ14` | `144,748,506,773,454,848` | Bounded Block First-Hit Bernstein (`expo=289.4`) | `2.127e-126` |
| `P1_CAP_R13` (`R12..F9` non-binding) | `23,080,948,090,273,792` | Block First-Hit Markov (`mu_sib<=1.893e+11 / 2^54`) | `1.051e-05` |
| `find_f9_wit` / `P1_OUT_CAP_HOST/R14` | `64, 8` | Prior `v17` zero-RAM exact / Markov | `2.146e-06` |
| `R44_MAX_CORES=1` / `R44_CAP_W16=8` / `R44_CAP_G1=3` | `M_max=1`, `8 / 65,536`, `3 / 2^52` | Structural zero (`0`) + Pairwise-H1 Markov (`W16 <= 1.907e-06`, `G1 < 1e-27`) | `1.907e-06` |
| **Base `v17` cap-loss sub-budget** | **Above 6 rows** | **Matches `7cb29eaa` Table 4.2** | **`1.463e-05`** |
| `D5` `P1_CAP_EXT15_ITERS` | `11,932,747,468,285,515,776,000` (+`4,194,304` overshoot) | `9*B_det=4.15e19` (`0.35%`) reserved; `68.7x` headroom vs participant-run `50k` random `eq15` mean `14.5` (`sd=481.6`, `max=67,219`, `2k` planted mean `23,590.7`) | Declared heuristic within `6.537e-05` margin |
| `D7` `P1_RCH_DFS_CAP_V3` | `67,108,864` (`2^26` nodes) | Participant-run ASan+UBSan `200/200` planted (`cap=0`, `bad=0`), `0/2,000` FP | Declared heuristic within `6.537e-05` margin |
| **Total LCB deduction** | **`EPS_CAP_TOTAL`** | **Deducted directly from every 99% LCB** | **`8.000e-05`** |
