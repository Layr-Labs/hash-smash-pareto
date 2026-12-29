# SHA-256 R = 42 `s7f_v4_pl11_m319` (`T8` `K=8 dW14` x `4x` Dynamic `d13/w18` [`32` Cells, `1,024 W[14]`] + `E0_p48` `F=148` + Winner-1 `dfs_L` + 9-Stage Carry-Deferred `F_6` [`86/69/52/49/75/93/46/95/178`] + Exact FIPS `Mode B` `16b cvi` + Non-Wrap `u43..u34` Caps + `M_max=319`, `lam=325.5`) — `119.463874921229` @ `mem=20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`).
- **Exact Ledger Totals:** `absolute_gate_work_bound = 59448352056153998421372285871139683614990` gates (`B_PRE + B_ONL + 4788 + 256`), **`time_log2 = 119.463874921229`**, `preprocessing_log2 = 117.652553719821`, `online_log2 = 118.980031557662`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.395` (`-0.221516 b` vs scored `24116c57` `119.685391`, `-0.672440 b` vs `b454f3de` `120.136315`, `-8.060336 b` vs generic `127.524211`).
- **Core Architecture (fresh matched `1Q+0Q` `E0_p48` 288-core `DEN=2^37` panel; zero inherited `PANEL_B64` constants):**
  1. **`T8` (`K=8 dW14`) x `4x` Dynamic `d13/w18` (`32` Cells, `1,024` Distinct `(fi, d13_id, W[14])` Roots, `23.72x` Combined `P1` Yield):** Zero-ordinal `preprocess_derive_attack_params()` derives all 8 `T8` `d14 = -ds0(W15^wx, DW15)` (`wx` from `(f6,f11,f9)`), all 32 `B0..B3 x T8` `F_6` witnesses `g_pp_wf_wit_t8[32]` (`|F_6| >= 18,112` on all 32/32 branches), all 4 `d13/w18` pairs, and 48 `w14` coset seeds `g_pp_w14_t[64]` (`32` roots per cell across all 32 cells = `1,024` roots). Winner-1 `dfs_L` splits `b6` (`f6`), `b9` (`s9`), `b11` (`f11`, `f9=s9^f11`), and `eq17_leaf_v13()` invokes `dfs_f13_b0` 6 times across `d13_id in {0..3}` (`eq17 = 9.234081/outer` = `8.0142x` single-`d14` `1.152214/outer`, cutting `P1_G_WIN` `8.00x` from `4588882391` to `746840610` achieving `lam >= 325.5` at conservative `Y_REL = 3.36x`).
  2. **`E0_p48` Free-Bit Headroom (`F = 148` bits `>> log2(N_out) = 112.27` bits, `+35.73 b` headroom):** Preserves `E0_p48` (`E_top=0xa547d53a, wm=0x888c82c3, VE4_1Q=0x20040000, ME4_1Q=0x201c2000, ME4_2Q=0x200c2000`, `148` free bits across `S_18 -> r=18` core vs `2^112.27` total outers).
  3. **Zero-Trie `B0..B3 x T8 x k26a` (`Y_REL=3.36x`, meas. `3.4517x` exact `Z_{2^32}`):** `db=(b1<<21)|(b0<<25)`, `d15'=0x80cc4280-db`, `t7=0x0087ff00`, `d6=0x7eabbe80+db` (`|F_6|>=18,112`, `|F_7|=286,343,168` exact on all 32/32 `(fi,b01)` branches), with `g_p1_rh_b*` hoisted at `dfs_L_b20` (`47 g`).
  4. **Exact 42-Round FIPS-180-4 `Mode B` `16b cvi` + 9-Stage Carry-Deferred `T8` `F_6` (`86/69/52/49/75/93/46/95/178 g`) + Monotone Non-Wrap `u43..u34` Caps + Tight `W7/W7P/F67` (`50.5M/8.20M/7.58M`):** Each Phase-2 macro-window seeds `(g_p2_b0_c0, g_p2_b0_c1, g_p2_b0_c2)` from a fresh 256-bit-counter `TurboSHAKE128` block and steps `R42_K_MACRO = 262,144 = 2^18 << 2^96` windows of `R42_WIN_DRAWS = 65,536` `16b cvi` draws (`2^34` draws/macro, `0/65536` `compress42_reg` errors across `w16..w41`), charges every 1-bit `lv`/`so2..so4c`/`wo` stage-gate AND inside `S0..S4c` (`86/69/52/49/75/93/46/95/178 g`), widens monotone non-wrapping stage-cap accumulators to `u43/u42/u39/u38/u37/u34` (`g_macro_s{1,2,3}_open &= ...` latches + pre-gated `so4a/b/c`), and tightens `CAP_W7=50,500,000`, `CAP_W7P=8,200,000`, `CAP_F67=7,580,000` (Phase-2 Chebyshev sum `7.76996e-05 < 8.000e-05`).
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 746840610` (`N_SUB = 17179869184` x `SUB_BLKS = 70368744177664` -> `WIN_OUT = 10880332376531662572355584` outers/win, `B_WIN_P1 = 22680356766704572922407535216120` g/win; Phase-0 `offline_preprocessing_path_const_gen = 11808988681538164538` g + 24 addressed-memory rows `150141829171237680` g + `p0_regfile_direct = 471225431574528` g -> `B_PRE = 16938611482663270931172285871139683609946` g); `R42_G_MACRO = 24676600000000000000000000` (`R42_K_MACRO = 262144` x `65536` draws = `17179869184` draws/macro, `B_MACRO_P2_TOT = 1722674135557197` g/macro, `B_ONLINE = 42509740573490727490200000000000000000000` g, `target_compressions = 6 * 24676600000000000000000000` @ `N_42 = 72913`); `top_level_dispatcher = 4788` g; `top_turboshake_init_int64_or = 256` g. Total `TurboSHAKE128` generator calls = `902884255500557365704546915470080` (`2^109.09 << 2^256`).
- **Exhibited C99 Binary & Memory Envelope (`size -A` & `-fstack-usage`):** `r42_s7f_v4_pl11_m319.c` (`199025` B, `2050` lines, SHA-256 `211f394f31325eb6543c2b233c9c47a9566fb69c2a2a693ac73bdbd39c2414ec`, `.o` SHA-256 `19346ee225cd01b45d78f80655a57c95edf75664a5637a8dfef0dd9e8cc587ae` under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` `-Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-tree-loop-vectorize -fno-tree-slp-vectorize -Wall -Wextra -Werror -fstack-usage`, `nm -u` EMPTY). `PEAK_RAM = .text (681031) + .data (0) + .bss (336704, align 32) + .rodata (0) + .note.gnu.property (32) + .eh_frame (0) + deepest_stack (11104; p0=2376, p1=11104, p2=2632) + regs (512) = 1029383 B <= 1,048,576 B` (`19193 B` spare below `1 MiB`; static `.bss` is fixed by C99 types while `.text` and `-fstack-usage` stack maxima are participant-reported compiler receipts not recompiled by the stdlib-only Python organizer suite).
- **Probability Space & Campbell Composition (`M_max=319`, `lam=325.5`, `P(N>=319)=6.4807e-01`, `claim.success_probability = 0.395`):** Strictly over 256-bit uniform seed `coins0..coins7` under declared PRF heuristic `H1` (`H11`), 99.0% LCBs after `-8e-5` cap deduction on fresh `E0_p48` `1Q+0Q` 288-core `DEN=2^37` panel (CSV SHA `e788d2f6c78db865c7b828836104af62557ed67f7c2ac7345cd6abc3b7922d74`, raw16 SHA `592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`): `p_os99_288 = 0.409756`, `p_os99_strat = 0.39597`, `p_eb99_bg1 = 0.425072`, `coh_min_p_os99 = 0.396857`, `p_strat_10x = 0.39525` (every metric `>= 0.39525 >= 0.395`).

## 2. Exact Direct Gate Components, `readelf -sW` Alignment Proof & Boolean Circuit Lowering
*(Outer evaluation and Winner-1 Phase-1 DFS helpers are lowered gate-by-gate in Table 2.6 and Table 2.7; packed-lane mappings are in Table 2.3C and stack-local register-file lowerings are in Table 2.3D.)*
- `offline_preprocessing_path_const_gen` = `11808988681538164538` ALU/ctrl/frame/packed-lane/calibration-census gates (Table 2.3, Table 2.3A, Table 2.3B, Table 2.3D, Table 2.3E, Table 2.3F & Table 2.3G) + `150141829171237680` addressed-memory gates + `471225431574528` register-file gates.
- `p0_regfile_direct` = `471225431574528` gates (Table 2.3D: stack-local register files for `piv/rhs[32]` and `t_vals/t_n0/t_n1/t_d5[16]`).
- `p1_rch_regfile_direct` = `746840610` * `6687420031672023849124608` = `6687420031672023849124608` g/win (Table 2.3D: stack-local register files for `find_rch_exact` `dp/val/stk_s/stk_w/stk_a[33]`).
- `p1_pack_lane_direct` = `746840610` * `8861522591605863547759214720` = `8861522591605863547759214720` g/win (Table 2.3C: packed `g_c_*` / `g_pp_*` / `g_p2_*` lane selects, mask-merges, and 6-bit 1-hot bit updates).
- `p2_pack_lane_direct` = `24676600000000000000000000` * `164894822380` = `164894822380` g/macro (Table 2.3C: packed `g_c_*` / `g_pp_*` / `g_p2_*` lane selects, mask-merges, variable bit reads, and 6-bit 1-hot bit updates).
- `p1_ctrl_wb_frame_direct` = `746840610` * `5495059214633045371010178053040` = `3 * 322204700168681645655413256976 (dc) + 3 * 1443866832907575692887916242944 (wb) + 196844615404273355380189553280 (frames)` g/win (Section 2.1, C95-p1a, C95-p1b).
- `p1_bool_turboshake128` = `746840610` * `90215813038081839789531676672` = `1208938317941705614675328 * 74624` g/win (1 * 4224 + 11 * 6400; `blk_loop` `1208925819614629174706176` + `f13_leaf_v13` `534875639244191104` + `11963451437195778048` reserve).
- `p1_bool_eval_outer` = `746840610` * `189524509666805030347861917696` = `10880332376531662572355584 * 17419` g/win (Table 2.6).
- `p1_bool_v6_b20_rh` = `746840610` * `871049501561136549879500242944` = `2913209035321526922673913856 * 299` g/win (Table 2.7: `dfs_L_b20` `bool_mux8_hi12_1b(252) + bool_add_b21(21) + 2*bool_add_b25(13) = 299 g`).
- `p1_bool_v6_quad` = `746840610` * `720958024162303247103138201600` = `9612773655497376628041842688 * 75` g/win (Table 2.7: `47+19+9=75 g/ev`).
- `p1_bool_v6_pair17` = `746840610` * `2372021802998309160688791060480` = `18246321561525455082221469696 * 130` g/win (Table 2.7: `47+5+47+13+18=130 g/ev`, incl. `bool_w1_gm12=13 g` + `2*bool_mux4_1b=18 g`).
- `p1_bool_v6_pair18` = `746840610` * `3588609181132252065032061321216` = `27393963214750015763603521536 * 131` g/win (Table 2.7: `47+19+47+18=131 g/ev`).
- `p1_bool_v6_ex1` = `746840610` * `1757694430738366666601190653952` = `27899911599021693120653819904 * 63` g/win (Table 2.7: `47+7+9=63 g/ev`).
- `p1_bool_w1_adv` = `746840610` * `4934341224105873900803859677184` = `46146233160547148202875289600 * 54 + 37006736870247392391645364224 * 66` g/win (Table 2.7: deterministic `p15+ex1` -> `bool_w1_adv_ex1=54 g`; `quad+p16` -> `max(38,42,66,66,54)=66 g`).
- `p1_bool_v6_inc_hi` = `746840610` * `385650798471603377825030078464` = `640851577033158445305430016 * 53 + (1216421437435030345686712320 + 1859994106601446218351509504 + 1826264214316667724445515776 + 194213935688101801716875264) * 69` g/win (Table 2.7: `bool_inc28=53`, `bool_inc36=69`).
- `p1_bool_v6_eq17_leaf` = `746840610` * `520828930480260373731103211520` = `105005832758117010832883712 * 4960` g/win (Table 2.7: `2*S0_64+2*S1_64(256) + 7*bool_mux8_u32(4704) = 4960 g/ev`).
- `p1_bool_f13_pair` = `746840610` * `103475611762344019056413114368` = `967061792171439430433767424 * 107` g/win (Table 2.7: `2*52=104<=107 g/ev`).
- `p1_bool_f13_ex1` = `746840610` * `67194450681636151940014407680` = `1292200974646849075769507840 * 52` g/win (Table 2.7: `52==52 g/ev`).
- `p2_ctrl_wb_frame_direct` = `24676600000000000000000000` * `122713306592244` = `3 * 16217005437582 (dc) + 3 * 21625043522538 (wb) + 9187159711884 (frames)` g/macro (Section 2.1, C95-p2a, C95-p2b, Table 2.4).
  - **Table 2.4 (Recovery-Output Store, `A4c2_full_confirm`):** `g_r42_out_m0[128]` and `g_r42_out_m1[128]` written ONLY under `(diff==0u && neq_m!=0u)` (`dc=1`) at fixed byte offsets `0..127` (`ab=0`): `2048*3+3 = 6147 g/call` (`3147264` g/mac, strictly inside `A4c2_full_confirm` `wb=9920, dc=40`).
- `p2_bool_turboshake128` = `24676600000000000000000000` * `74624` = `1 * 74624` g/macro (1 * 4224 + 11 * 6400; called once per macro-window in `phase2_online_r42()`).
- `p2_bool_a3_sweep` = `24676600000000000000000000` * `1008178265844178` = `124382252892160 [r=16..41 exact FIPS Mode B 16b cvi: 17179869184 * 7240 = 26*S0_64(1664)+26*S1_64(1664)+21*s1_54(1134)+8*s0_61(488)+s1_u16(14)+s0_u16(14)+3*add_u16(324)+add_s1u16(132)+add_s0u16(151)+23*K42[19..41](1367)+IV0(61)+3*inc32(183)+inc16(29)+eq16_0(15)] + 789442749402782 [Table 2.5: S0_v4..S4c_v4 86/69/52/49/75/93/46/95/178 g] + 69150395456308 [2x Dadda319 @ 1554g + 6x 9b n*_loc @ 17g] + 25202868092928 [monotone non-wrap u43..u34 caps & 8 latches]` g/macro.
- `top_level_dispatcher` = `4788` gates (Table 2.2). **256-Bit Counter Non-Wrap:** all `902884255500557365704546915470080` generator calls (`2^109.09 << 2^256`) use distinct 256-bit counter inputs and the 256-bit counter cannot wrap.

### Section 2.1: Exhibited 2-Input Boolean Circuit Basis (`dc`, `wb`, Call Frames, Packed Lanes, `bool_add_b21/b25`)
Under `collision-gates-v3`, `AND`/`XOR`/`OR` cost `1` gate; `NOT`, constants, fixed shifts/rotates, wiring, and fanout cost `0` gates:
- **`MUX2(s,t,f)` (`3` g/bit):** `f ^ (s & (t ^ f))`; **1-bit `dc` (`3` g/bit)**; **1-bit `wb` (`3` g/bit):** `32b=96 g`, `64b=192 g`, `256b=768 g`.
- **Primitives:** `add32=sub32=154 g`, `s0/s1/S0/S1=64 g`, `bool_s0_61=61 g`, `bool_s1_54=54 g`, `bool_s1_u16_exact=14 g`, `bool_s0_u16_exact=14 g`, `bool_add_u16_u32=108 g`, `bool_add_s1u16_u32=132 g`, `bool_add_s0u16_u32=151 g`, `bool_inc32=61 g`, `bool_inc16=29 g`, `bool_eq16_0=15 g`, `eq32=63 g`, `ucomp32=125 g`, `sel32=wb32=96 g`, `HA=2 g`, `FA=5 g`, `bool_add_b21=21 g`, `bool_add_b25=13 g`, `bool_lfsr4=1 g`, `bool_eq4_1=3 g`.
- **Call-Frame Multiplexing:** `3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`. Single CTZ call site: `check_w7_hit_r42` `K_f=1, W_r=32 -> 99 g/call`; `pp_s0inv_ch` `K_f=3, W_a=32, W_r=32 -> 489 g/call`; 160 sharded cold `S4b+S4c` helpers `f4bc_000..f4bc_159` `K_f<=2, W_a=192, W_r=32 -> 774 g/call`.

### Table 2.2: Exact Lowering of `top_level_dispatcher` (`4,788` Gates) & One-Time `turboshake128_init_coins`
|Lowered Operation|Circuit Basis|Gates|
|---|---|---:|
|`turboshake128_init_coins(coins0..7)`|`K_f=1,W_a=256,W_r=0` (`3`) + `dc=0` + `wb=512`|`1539`|
|`preprocess_derive_attack_params()` + `p0_design_cal_census_r42()` (`99+34=133`) + `g_ncores=0u; g_r42_found=0u;` + Phase-1/2 dispatch|`96+96+99+133+162+198`|`784`|
|`phase1_collect_routeB_cores` (128b) & `phase2_online_r42` (128b) loop init/exit/return|`384+639+320+384+639+99`|`2565`|
|**Total `top_level_dispatcher`**|`1539 + 784 + 2565 = 4788`|**`4788`**|
- `top_turboshake_init_int64_or`: `1 * 4` @ `64` g = `256` g.

### Table 2.3A: Exact C-Body 2-Input Lowering of Phase-0 Helpers
|Helper / Circuit|Exhibited 2-Input Lowering Formula|Gates|
|---|---|---:|
|`pp_xs32`|`3*xor32` (shifts free)|`96`|
|`pp_popcnt32`|`(sub32+and32)+(2*and32+add32)+(add32+and32)+2*add32+6`|`904`|
|`pp_hash`|`3*xor32 + 2*add32`|`404`|
|`ds0_add`/`ds1_add`|`2*s0/s1 + add32 + sub32`|`436`|
|`init_iter` / `wit_step` / `probe_step`|`add+ucmp+dc+wb` / `xs+and+ds0+eq+dc+wb+init` / `add+1+2*(eq+dc)+sel+init`|`378`/`1104`/`761`|
|`pp_x3_get`/`pp_y3_get`|`pp_hash+32*probe_step+ucmp32+dc`|`24884`|
|`pp_naf_wt32` / `pp_signed_from_mask` / `pp_s0inv_ch` / `pp_umul32`|exact 31/32-iter loops|`54557`/`28384`/`17923`/`20320`|
|`pp_enum_dg` nl/lf|`ucmp+dc+eq+dc+[10+4*dc|s0inv+add+wb+2*(dc+2)]+2*add`|`524`/`18685`|
|`pp_f14_exact_sat` / `pp_find_w14_wit` it|`row=14624`; `piv`/`rhs` in `p0_regfile_direct` (Table 2.3D)|`477301`|
|`p02ab_draw` / `ht_add_draw` / `qchk` / `c3i1` / `c3i2`|literal C statement sums|`52154`/`27202`/`848`/`1610`/`1226`|
|`pack_{rd,wr}_{u32,u16}`|8/16-lane binary `MUX2` tree (`672/720`+`32`[+`512`])|`704`/`1216`/`752`/`1264`|

### Table 2.3: Zero-Ordinal Target-Independent Preprocessing (`offline_preprocessing_path_const_gen` = `11808988681538164538` g + 24 Addressed-Memory Rows + `p0_regfile_direct` (Table 2.3D))
*(All `g_pp_*` and `g_p2_*` banks are 32B-aligned; `preprocess_derive_attack_params()` derives ALL `g_pp_*` constants incl. all 8 `T8` `d14`s, all 32 `B0..B3 x T8` `wf_wit_t8` witnesses, all 4 `d13/w18` pairs, and all 48 `w14` coset seeds at runtime with zero ordinals and zero hardcoded path hexes.)*
|Row|Exact Expression|Gates|
|---|---|---:|
|`P0_1a`|`392*signed(28384)+384*x3_get(24884)+5000`|`20686984`|
|`P0_1b`|`table zero-inits * init(378)`|`3307493952`|
|`P0_2a`|`8*(signed+4096*wit+naf+4194304*p02ab(52154))`|`1750034685928`|
|`P0_2b`|`16777216*p02ab+32768*init+256*(128*init+1048576*ht_add(27202)+popcnt)+128*init`|`8177012589824`|
|`P0_2c1`|`16777216*ht_add(27202)`|`456373829632`|
|`P0_2c2`|`s0_mat+enum_dg+32768*2048*f14_it(477301)`|`32031728424192`|
|`P0_2c3`|`248*(2*4096*wit+524288*(xs32+ds0+sub32+init+128*qchk)+128*(4M*c3i1+4M*c3i2+popcnt+umul))+2*4096*wit`|`391850877935616`|
|`P0_3a`|`4096*(xs32+ds0+ds1+2*eq32+2*dc+wb32+init)`|`6447104`|
|`P0_3b`|`65536*(xs32+and32+ds0+eq32+20+ds1+sub32+2*ucmp+262144*wit)+32*1500+4096`|`18966673083264`|
|`P0_3c1`|`128*(262144*wit+init)+128*init`|`37044189696`|
|`P0_3c2`|`524288*(xs32+ds0+ds1+2*eq32+3*dc+wb32+init)`|`826802176`|
|`P0_3d`|`4194304*wit+11*add32+4*s0`|`4630513566`|
|`P0_4`|`Sum of 15 per-statement/call-frame rows (Table 2.3E)`|`6041545132669896`|
|`P0_pack_u32r`|`49220566961*704 (global bank + g_pp_d14_t8 lane selects)`|`34651279140544`|
|`P0_pack_u32w`|`700750890*1216 (global bank + d14_t8/wf_wit_t8/w14_t lane merges)`|`852113082240`|
|`P0_pack_u16r`|`8254896128*752 (Table 2.3A)`|`6207681888256`|
|`P0_pack_u16w`|`67437824*1264 (Table 2.3A)`|`85241409536`|
|`P0_5_t8_4xd13_w18`|`Sum of 7 per-statement/loop rows (Table 2.3F)`|`56141951176`|
|`P0_6_design_cal_census`|`Sum of 13 per-statement/loop rows in p0_design_cal_census_r42 (Table 2.3G)`|`11802452005411340956`|
|**Total `offline_preprocessing_path_const_gen`**|**Sum of 19 homogeneous rows**|**`11808988681538164538`**|

#### Table 2.3E: Complete Statement-by-Statement, Body-Circuit & Call-Frame Derivation of `P0_4` (`6041545132669896` Gates)
*(Every non-inlined Phase-0 helper invocation and every statement/loop of the `T8 x B0..B3` `g_pp_d14_t8[8]` + `g_pp_wf_wit_t8[32]` block in `preprocess_derive_attack_params()` is derived below as `Gate Cost x Worst-Case Count = Product`. In `pp_enum_dg(T,b,c,g,ndx)`, every non-terminated branch reaches `b==32` and increments `ndx` until `ndx==2048`, giving `<= 2048` leaves, `<= 32*2048 = 65536` internal nodes `b<32`, and `<= 32` post-cap `ndx>=2048` unwinding returns = `67616` total recursive invocations per top-level call across `<= 8*9/2 + 48 = 84` syntactic top-level calls. In `pp_f14_exact_sat` and `pp_find_w14_wit`, `while(row)` performs `<= 32` pivot eliminations strictly decreasing `msb(row)` from `31..0`, so `while(!bit_u32_p0(row,pb)) pb--` executes `<= 1+2+...+32 = 528` checks per `b in 0..30`.)*
|Sub-row|Source Statement / Call Site|2-Input Circuit & Call-Frame Lowering|Gate Cost|Worst-Case Count|Product (Gates)|
|---|---|---|---:|---:|---:|
|`P0_4.1`|`bit_u32_p0(x,idx)` (`C-L360` -> `bit_u32_const` `C-L356`, `17` sites: `84*65536` `pp_enum_dg` + `2*1024` `s0_mat` + `(67108864+98304)*(93+93+31*528)` `f14_sat/find_w14`)|body `5*sel32(480)+6*and32(192)=672` + frame `K_f=17,W_a=64,W_r=32` (`3*16*64+3*17*32+51=4755`)|`5427`|`1112552966144`|`6037824947263488`|
|`P0_4.2`|`onehot_u32_p0(idx)` (`C-L364` -> `onehot_u32_5b` `C-L362`, `6` sites: `84*65536` `pp_enum_dg` + `2*32` `s0_mat` + `67108864*31` `f14_sat` + `98304*63` `find_w14`)|body `5*and32(160)+xor32(32)+or32(32)+4*sel32(384)=608` + frame `K_f=6,W_a=32,W_r=32` (`3*5*32+3*6*32+18=1074`)|`1682`|`2092073024`|`3518866826368`|
|`P0_4.3`|`pp_signed_from_mask` call frames (`C-L860`; `8+256+128+8` calls at `C-L910,913,914,917`)|call-frame MUX `K_f=4,W_a=64,W_r=32`: `3*3*64 + 3*4*32 + 3*4` (body `28384` in `P0_1a/P0_2a`)|`972`|`400`|`388800`|
|`P0_4.4`|`pp_naf_wt32` call frames (`C-L854`; `8` calls at `C-L920`)|call-frame MUX `K_f=1,W_a=32,W_r=32`: `3*0*32 + 3*1*32 + 3*1` (body `54557` in `P0_2a`)|`99`|`8`|`792`|
|`P0_4.5`|`pp_s0inv_ch` Phase-0 call frames (`C-L865`; `84*2048` leaf calls at `C-L885`)|TU-wide `K_f=3` (`1` P0 + `2` P2), `W_a=32,W_r=32`: `3*2*32 + 3*3*32 + 3*3` (body `17923` in `pp_enum_dg` lf)|`489`|`172032`|`84123648`|
|`P0_4.6`|`pp_umul32` call frames (`C-L871`; `31*8*128` calls at `C-L986`)|call-frame MUX `K_f=1,W_a=64,W_r=32`: `3*0*64 + 3*1*32 + 3*1` (body `20320` in `P0_2c3`)|`99`|`31744`|`3142656`|
|`P0_4.7`|`pp_x3_get` call frames (`C-L875`; `8*4194304 + 16777216` calls at `C-L923,928`)|call-frame MUX `K_f=2,W_a=32,W_r=32`: `3*1*32 + 3*2*32 + 3*2` (body `24884` in `P0_2a/P0_2b`)|`294`|`50331648`|`14797504512`|
|`P0_4.8`|`pp_y3_get` call frames (`C-L879`; `8*4194304 + 16777216` calls at `C-L923,928`)|call-frame MUX `K_f=2,W_a=32,W_r=32`: `3*1*32 + 3*2*32 + 3*2` (body `24884` in `P0_2a/P0_2b`)|`294`|`50331648`|`14797504512`|
|`P0_4.9`|`pp_enum_dg` call frames (`C-L883`; `84` top calls [`36` syntactic `(a,b)` `C-L956` + `48` `C-L905`] x `[65536 int + 2048 leaf + 32 cap = 67616]`)|call-frame MUX `K_f=6,W_a=160,W_r=32`: `3*5*160 + 3*6*32 + 3*6`|`2994`|`5679744`|`17005153536`|
|`P0_4.10`|`pp_enum_dg` syntactic `(a,b)` body top-up (`C-L956`; `29` top calls beyond `8` in `P0_2c2`, covering all `8*9/2=36` pairs + `32` post-cap stubs)|`65568*nl(524) + 2048*lf(18685) = 34357632 + 38266880` (Table 2.3A)|`72624512`|`29`|`2106110848`|
|`P0_4.11`|`pp_f14_exact_sat` call frames (`C-L890`; `32768` slots x `nt<=16` at `C-L961`)|call-frame MUX `K_f=1,W_a=128,W_r=32`: `3*0*128 + 3*1*32 + 3*1` (body in `P0_2c2`)|`99`|`524288`|`51904512`|
|`P0_4.12`|`pp_find_w14_wit` call frames (`C-L904`; `8*6=48` calls at `C-L1011`)|call-frame MUX `K_f=6,W_a=64,W_r=32`: `3*5*64 + 3*6*32 + 3*6` (body in `P0_5_t8_4xd13_w18`)|`1554`|`48`|`74592`|
|`P0_4.13`|`T8` `g_pp_d14_t8[fi]` outer loop (`C-L1010`, `for(fi=0;fi<8;fi++)`)|`3*sel32(288) + 3*xor32(96) + ds0_add(436) + 2*sub32(308) + init_iter(378)`|`1506`|`8`|`12048`|
|`P0_4.14`|`T8 x B0..B3` `bi` middle loop setup (`C-L1010`, `8*4=32` cells)|`or32(32) + add32(154) + 2*umul32(40640) + 2*xor32(64) + init_iter(378)`|`41268`|`32`|`1320576`|
|`P0_4.15`|`T8 x B0..B3` `g_pp_wf_wit_t8[32]` inner `4,194,304`-iter search loops (`C-L1010`, all `32*4194304` iters)|`pp_xs32(96) + eq32(63) + ds0_add(436) + eq32(63) + AND2(1) + dc(3) + wb32(96) + init_iter(378)`|`1136`|`134217728`|`152471339008`|
|**Total `P0_4`**|**Sum of `P0_4.1 .. P0_4.15` (equals `P0_4` in Table 2.3)**|—|—|—|**`6041545132669896`**|

#### Table 2.3F: Complete Statement-by-Statement & Loop Derivation of `P0_5_t8_4xd13_w18` (`56141951176` Gates)
|Sub-row|Source Statement / Loop|2-Input Circuit Lowering|Gate Cost|Worst-Case Count|Product (Gates)|
|---|---|---|---:|---:|---:|
|`P0_5.1`|`g_pp_w18[di]` outer loop header (`C-L1011`, `for(di=0;di<4;di++)`)|`2*sub32(308) + umul32(20320) + xor32(32) + init_iter(378)`|`21038`|`4`|`84152`|
|`P0_5.2`|`g_pp_w18[di]` inner `65,536`-iter witness search (`C-L1011`, `4*65536` iters)|`pp_xs32(96) + 3*eq32(189) + ds0_add(436) + ds1_add(436) + 2*AND2(2) + dc(3) + wb32(96) + init_iter(378)`|`1636`|`262144`|`428867584`|
|`P0_5.3`|2nd `s0_mat` row zero-init loop (`C-L1011`, `for(r=0;r<32;r++)`)|`init_iter(378)` (memory writes in `p0_mem_w_ht_ab`)|`378`|`32`|`12096`|
|`P0_5.4`|2nd `s0_mat` column outer loop (`C-L1011`, `for(j=0;j<32;j++)`)|`s0(64) + init_iter(378)` (`onehot_u32_p0` in `P0_4.2`)|`442`|`32`|`14144`|
|`P0_5.5`|2nd `s0_mat` `(j,r)` inner cell loop (`C-L1011`, `32*32=1024` cells)|`dc(3) + or32(32) + wb32(96) + init_iter(378)` (`bit_u32_p0` in `P0_4.1`)|`509`|`1024`|`521216`|
|`P0_5.6`|`g_pp_w14_t` outer loop header & `12` target subtractions (`C-L1011`, `for(fi=0;fi<8;fi++)`)|`init_iter(378) + 12*sub32(1848)` (constant shifts/adds `bs+0..7` are fixed wires)|`2226`|`8`|`17808`|
|`P0_5.7`|`pp_find_w14_wit(d14,T)` body executions (`C-L904-905`, `8*6=48` calls, `ndx<=2048`)|`enum_dg(72624512) + 2048*f14_it(977512448) + 2048*[32*1671+ds0(436)+eq32(63)+dc(3)=53974](110538752)`|`1160675712`|`48`|`55712434176`|
|**Total `P0_5_t8_4xd13_w18`**|**Sum of `P0_5.1 .. P0_5.7` (equals `P0_5_t8_4xd13_w18` in Table 2.3)**|—|—|—|**`56141951176`**|

#### Table 2.3G: Complete Offline Calibration, Census & Parameter-Selection Inventory, Dual-Arm Weighted-SMC Dominance Bound, and Derivation of `P0_6_design_cal_census` (`11802452005411340956` Gates)
*(Every constant generation, offline census, dual-arm panel calibration, stage-rate enumeration, and parameter-sizing check narrated anywhere in this proof is inventoried and accounted inside `B_PRE` (no target-specific material is retained at runtime): (i) **Counted in `P0_1a..P0_5_t8_4xd13_w18` (`preprocess_derive_attack_params`)**: `E0_p48` path/ring/mask derivation, `x3/y3` `s0^-1` tables, `32,768`-slot `F_14` search, `8` `T8` `dW14` branches, `32` `B0..B3 x T8` `wf_wit_t8` `F_6` witnesses, `4` dynamic `d13/w18` pairs, and `48` `w14` coset seeds (`1,024` roots); (ii) **Counted in `P0_6_design_cal_census` (`p0_design_cal_census_r42()`, exhibited in C99 as a deterministic strict operation-count upper-bound surrogate / deliberate worst-case overcharge with post-test `do-while` bounds)**: the `32`-branch `2^15 + 2^8` exhaustive 9-stage `F_6` pass-rate enumeration (`P0_6.2..6.3`, `H7`), the **dual-arm `2 x 288 x 2^37` `E0_p48` `1Q+0Q` panel upper-bound surrogate (`P0_6.40..6.6`, `Section 5`, `H3/H6` — Operation-Count Dominance Proof**: the offline `1Q+0Q` panel procedure evaluates `288` deterministic `COH_SEEDS` cores across **two** 3-stage weighted-SMC modes per core [`floating` Arm R over `n_vld <= 64` `K6` witnesses and `pinned` Arm A on index `0`], each with `N0 = 2^22 = 4,194,304` base draws and splitting factors `BF = (1024, 32, 1)` giving syntactic worst-case visit ceiling `DEN = N0 * 1024 * 32 * 1 = 2^37 = 137,438,953,472` deepest branch visits/core/mode = `2 * 288 * 2^37 = 79,164,837,199,872` visits total [far exceeding observed filtered visits `~2 * 2^24`/core]; per-core setup [1 core synthesis + `64` `K6` `r=17..18` round pairs + `<= 64` `32x64` `SG` DP zero-init/fill tables + final 288-core IEEE-754 `log2/sqrt/exp` ANOVA/TOST/LCB summary reductions `< 10^9` g/core] plus per-visit work [SplitMix64 PRNG + `<= 32` `SG` bit steps + `4` `W[3..0]` subtractions + `26` `W[16..41]` schedule steps + `<= 26` paired `(L, R)` SHA-256 rounds + `S_42`/`F_27` equality `< 110,000` g/visit] is strictly dominated by `1,537 + 25 * 5,902 = 149,087` g/visit charged across all `2 * 288 * 2^37 = 79,164,837,199,872` visits = `11,802,448,083,617,316,864` gates = `4.098 * 10^16` g/core in `P0_6.40..P0_6.6`), the `2,097,153`-outer `T8 x 4d13` Phase-1 sub-window census (`P0_6.7..6.8`, `Table 4.1`, `H8`), the `512`-cell `Z_{2^32}` `|F_11|` carry-chain evaluation (`P0_6.9a..6.9b`, `H4`), and the `4,096`-point integer `(M_max, CAP_W7, CAP_F67)` parameter-grid check (`P0_6.10`, `H7/H11`); (iii) **Exhibited-code-only post-hoc replication scripts (`sha256/experiments/verify_r42_f9fe_*.py`, `256` deterministic public-seed trials each)**: select zero C99 constants and enter no bound.)*
|Sub-row|Source Statement / Loop (`p0_design_cal_census_r42`)|2-Input Circuit Lowering|Gate Cost|Enforced Count|Product (Gates)|
|---|---|---|---:|---:|---:|
|`P0_6.1`|`p0_design_cal_census_r42` entry XORs & exit `acc|1u` (`r42_s7f_v4_pl11_m319.c`, `1` call)|`2*xor32(64) + or32(32)` (call-frame `K_f=1,W_r=32 -> 99` + `eq32_0(31)+dc(3)` in Table 2.2)|`96`|`1`|`96`|
|`P0_6.2`|`32`-branch (`T8 x k26a`) `F_6` stage-rate outer loop (`do{...br++;}while(br<32u)`, `H7`)|`5*AND2(5) + init_iter(378)`|`383`|`32`|`12256`|
|`P0_6.3`|`32 x (2^15 + 2^8) = 1,056,768` exhaustive 9-stage `bool_f6_s0_v4..s4c_v4` evaluations (`u<33024u`, `H7`)|`pp_xs32(96)+add32(154)+2*xor32(64)+f6_9stg(743)+8*AND2(8)+add32(154)+2*wb32(192)+init_iter(378)`|`1789`|`1056768`|`1890557952`|
|`P0_6.40`|`2`-arm (`arm<2u`: floating Arm R + pinned Arm A) weighted-SMC outer loop (`Section 5`, `H3/H6`)|`init_iter(378)`|`378`|`2`|`756`|
|`P0_6.4a`|`2 x 288 = 576` `E0_p48` core-arm loop (`do{...ci++;}while(ci<288u)`, `Section 5`, `H3/H6`)|`init_iter(378)`|`378`|`576`|`217728`|
|`P0_6.4b`|`2 x 288 x 131,072 = 75,497,472` dual-arm middle loop (`do{...h1++;}while(h1<131072u)`, `H3/H6`)|`init_iter(378)`|`378`|`75497472`|`28538044416`|
|`P0_6.5`|`2 x 288 x 2^37 = 79,164,837,199,872` dual-arm `(L, R)` visit setup & `S_42` equality tally (`h0<1048576u`, `H3/H6`)|`pp_xs32(96)+4*add32(616)+4*xor32(128)+2*eq32(126)+AND2(1)+2*wb32(192)+init_iter(378)`|`1537`|`79164837199872`|`121676354776203264`|
|`P0_6.6`|`2 x 288 x 2^37 x 25 = 1,979,120,929,996,800` dual-arm paired `(L, R)` 25-round forward & schedule steps (`rn<25u`, `H3/H6`)|`2*[s1(64)+s0(64)+3*add32(462)](1180)+2*[S1(64)+CH(96)+S0(64)+MAJ(160)+6*add32(924)](2616)+18*wb32(1728)+init_iter(378)`|`5902`|`1979120929996800`|`11680771728841113600`|
|`P0_6.7`|`2,097,153`-outer `T8 x 4d13 + Winner-1` Phase-1 census outer loop (`oi<2097153u`, `Table 4.1`, `H8`)|`pp_xs32(96)+S0(64)+S1(64)+CH(96)+3*add32(462)+wb32(96)+init_iter(378)`|`1256`|`2097153`|`2634024168`|
|`P0_6.8`|`2,097,153 x 1,024 = 2,147,484,672` `(fi, d13_id, w14)` inner branch evaluations (`di<1024u`, `Table 4.1`, `H8`)|`add32(154)+ds0_add(436)+ds1_add(436)+2*xor32(64)+eq32(63)+add32(154)+wb32(96)+init_iter(378)`|`1781`|`2147484672`|`3824670200832`|
|`P0_6.9a`|`512`-cell (`B0..B3 x B13_15`) `Z_{2^32}` `|F_11|` outer loop (`c11<512u`, `Section 5`, `H4`)|`init_iter(378)`|`378`|`512`|`193536`|
|`P0_6.9b`|`512 x 65,536 = 33,554,432` `Z_{2^32}` `|F_11|` `s0/s1` carry-chain evaluations (`k11<65536u`, `H4`)|`pp_xs32(96)+ds0_add(436)+ds1_add(436)+add32(154)+eq32(63)+add32(154)+2*wb32(192)+init_iter(378)`|`1909`|`33554432`|`64055410688`|
|`P0_6.10`|`4,096`-point `(M_max, CAP_W7, CAP_F67)` integer parameter-grid & cap-ordering check (`gi<4096u`, `H7/H11`)|`and32(32)+3*add32(462)+2*ucmp32(186)+AND2(1)+add32(154)+wb32(96)+init_iter(378)`|`1309`|`4096`|`5361664`|
|**Total `P0_6_design_cal_census`**|**Sum of `P0_6.1 .. P0_6.10` (equals `P0_6_design_cal_census` in Table 2.3)**|—|—|—|**`11802452005411340956`**|

### Table 2.3B: Phase-0 Dedicated Fixed-Bank Memory Rows (`B_P0_MEM = 150141829171237680` g) & `readelf -sW` 32B Alignment Proof (`union g_arena`)
*(ELF `.bss` alignment = `32`; `g_arena` addr `0x00000620` [`% 32 == 0`], `_Static_assert(sizeof(g_arena.p12) <= sizeof(g_arena.p0)=327680)`, strictly disjoint Phase-0 vs Phase-1/2 lifetimes. Sub-word `u16` banks `g_pp_ht_c`, `g_pp_x3_v`, `g_pp_y3_v` pack 16 elements per aligned 256-bit word (`index >> 4`) with `pack_rd_u16 = 752 g` lane select and `pack_wr_u16 = 1264 g` mask-merge charged in `P0_pack_u16r` / `P0_pack_u16w` of Table 2.3; packed `u32`/`u64`/`u8` banks `g_c_*`, `g_pp_wf_wit_t8`, `g_pp_w14_t`, `g_pp_d14_t8`, and `g_p2_*` masks are mapped in Table 2.3C.)*
|Symbol|ELF `.bss` Offset|Size (B)|`addr % 32`|Read Count (`id`)|Write Count (`id`)|
|---|---:|---:|---:|---:|---:|
|`g_pp_ht_k`|`0x00000620`|`131072`|`0`|`9420472320` (`p0_mem_r_ht_k`; region `131072` B = `32768` 32-bit words = `2^15` addresses, in-range `& 32767`)|`293634048` (`p0_mem_w_ht_k`; region `32768` 32-bit words = `2^15` addresses)|
|`g_pp_ht_c`|`0x00020620`|`65536`|`0`|`1812431744` (`p0_mem_r_ht_c`; region `65536` B = `32768` 16-bit words = `2^15` addresses, 16 elements per aligned 256-bit word, lane select in `P0_pack_u16r`)|`67436672` (`p0_mem_w_ht_c`; region `32768` 16-bit words = `2^15` addresses, mask-merge in `P0_pack_u16w`)|
|`g_pp_ht_ab`|`0x00030620`|`131072`|`0`|`36577772960` (`p0_mem_r_ht_ab`; region `131072` B = `32768` 32-bit words = `2^15` addresses)|`407115200` (`p0_mem_w_ht_ab`; region `32768` 32-bit words = `2^15` addresses)|
|`g_pp_x3_k`|`0x00051b40`|`2048`|`0`|`1610621696` (`p0_mem_r_x3_k`; region `512` 32-bit words = `2^9` addresses)|`768` (`p0_mem_w_x3_k`; region `512` 32-bit words = `2^9` addresses)|
|`g_pp_x3_v`|`0x00051740`|`1024`|`0`|`3221234432` (`p0_mem_r_x3_v`; region `512` 16-bit words = `2^9` addresses, 16 elements per aligned 256-bit word, lane select in `P0_pack_u16r`)|`768` (`p0_mem_w_x3_v`; region `512` 16-bit words = `2^9` addresses, mask-merge in `P0_pack_u16w`)|
|`g_pp_y3_k`|`0x00051340`|`1024`|`0`|`1610617216` (`p0_mem_r_y3_k`; region `256` 32-bit words = `2^8` addresses)|`384` (`p0_mem_w_y3_k`; region `256` 32-bit words = `2^8` addresses)|
|`g_pp_y3_v`|`0x00051140`|`512`|`0`|`3221229952` (`p0_mem_r_y3_v`; region `256` 16-bit words = `2^8` addresses, 16 elements per aligned 256-bit word, lane select in `P0_pack_u16r`)|`384` (`p0_mem_w_y3_v`; region `256` 16-bit words = `2^8` addresses, mask-merge in `P0_pack_u16w`)|
|`g_pp_x3`|`0x00050d40`|`1024`|`0`|`512` (`p0_mem_r_x3`; region `256` 32-bit words = `2^8` addresses)|`256` (`p0_mem_w_x3`; region `256` 32-bit words = `2^8` addresses)|
|`g_pp_y3`|`0x00050b40`|`512`|`0`|`640` (`p0_mem_r_y3`; region `128` 32-bit words = `2^7` addresses)|`128` (`p0_mem_w_y3`; region `128` 32-bit words = `2^7` addresses)|
|`g_pp_img`|`0x00050b20`|`32`|`0`|`1081609` (`p0_mem_r_img`; region `8` 32-bit words = `2^3` addresses)|`8` (`p0_mem_w_img`; region `8` 32-bit words = `2^3` addresses)|

#### Table 2.3B-Extra: `T8 x 4d13` & `P2` Bitmask 32B Alignment Proof (`readelf -sW`)
|Symbol|ELF `.bss` Offset|Size (B)|`addr % 32`|Ledger Memory & Lane-Mapping Row|
|---|---:|---:|---:|---|
|`g_pp_d13`|`0x00050a40`|`16`|`0`|`32` (`p0_mem_r32_ab2`) / `16` (`p0_mem_w32_ab2`); `p1_mem_r32_ab2`, `p2_mem_r32_ab2` (region `4` 32-bit words = `2^2` addresses)|
|`g_pp_w18`|`0x00050a20`|`16`|`0`|covered by `p0_mem_r32_ab2`, `p0_mem_w32_ab2`, `p1_mem_r32_ab2` (region `4` 32-bit words = `2^2` addresses)|
|`g_pp_d13_imj0`|`0x00050a00`|`16`|`0`|covered by `p0_mem_r32_ab2`, `p0_mem_w32_ab2`, `p1_mem_r32_ab2` (region `4` 32-bit words = `2^2` addresses)|
|`g_pp_d13_imj1`|`0x000509e0`|`16`|`0`|covered by `p0_mem_r32_ab2`, `p0_mem_w32_ab2`, `p1_mem_r32_ab2` (region `4` 32-bit words = `2^2` addresses)|
|`g_pp_d14_t8`|`0x000508c0`|`32`|`0`|one fixed aligned 256-bit word (`32` B, 8 elements per aligned 256-bit word); lane select/merge in `P0_pack_u32*` and Table 2.3C|
|`g_pp_wf_wit_t8`|`0x00050840`|`128`|`0`|`32` (`p0_mem_w256_ab2`; region `128` B = `4` aligned 256-bit words = `2^2` addresses, 8 elements per aligned 256-bit word); `534875639244191104` (`p1_mem_r256_ab2`) + Table 2.3C lane gates|
|`g_pp_w14_t`|`0x000508e0`|`256`|`0`|`64` (`p0_mem_w256_ab3`; region `256` B = `8` aligned 256-bit words = `2^3` addresses, 8 elements per aligned 256-bit word); copied at literal indices `0..61` to `g_pp_w14_s00..s75` (`7*bool_mux8_u32` in `eq17_leaf_v13`)|
|`g_p2_live`|`0x000005c0`|`64`|`0`|2 aligned 256-bit words (`u64[8]`, `64` B = `2^1` addresses); `p2_mem_r256_ab1`, `p2_mem_w256_ab1` + Table 2.3C lane/bit gates|
|`g_p2_b0`|`0x00000580`|`64`|`0`|2 aligned 256-bit words (`u64[8]`, `64` B = `2^1` addresses); `p2_mem_r256_ab1`, `p2_mem_w256_ab1` + Table 2.3C lane/bit gates|
|`g_p2_b1`|`0x00000540`|`64`|`0`|2 aligned 256-bit words (`u64[8]`, `64` B = `2^1` addresses); `p2_mem_r256_ab1`, `p2_mem_w256_ab1` + Table 2.3C lane/bit gates|
|`g_p2_dw7s`|`0x00000500`|`64`|`0`|2 aligned 256-bit words (`u64[8]`, `64` B = `2^1` addresses); `p1_mem_r256_ab1`, `p1_mem_w256_ab1`, `p2_mem_r256_ab1` + Table 2.3C lane/bit gates|
|`g_p2_f6`|`0x000004c0`|`64`|`0`|2 aligned 256-bit words (`u64[8]`, `64` B = `2^1` addresses); `p2_mem_r256_ab1`, `p2_mem_w256_ab1` + Table 2.3C lane/bit gates|
|`g_p2_f11`|`0x00000480`|`64`|`0`|2 aligned 256-bit words (`u64[8]`, `64` B = `2^1` addresses); `p2_mem_r256_ab1`, `p2_mem_w256_ab1` + Table 2.3C lane/bit gates|
|`g_p2_f9`|`0x00000440`|`64`|`0`|2 aligned 256-bit words (`u64[8]`, `64` B = `2^1` addresses); `p2_mem_r256_ab1`, `p2_mem_w256_ab1` + Table 2.3C lane/bit gates|

#### Table 2.3B-Local: Stack-Local Arrays Lowered to Complete Register Files (Table 2.3D)
*(All stack-local runtime-indexed arrays — `piv[32]` and `rhs[32]` in `pp_f14_exact_sat` and `pp_find_w14_wit`, `t_vals/t_n0/t_n1/t_d5[16]` in `preprocess_derive_attack_params`, and `dp/val/stk_s/stk_w/stk_a[33]` in `find_rch_exact` — carry zero alignment assumption and are lowered as complete register files (`(N-1)`-MUX2-per-bit read tree, index decoder + per-register load/hold MUX2 write) in `p0_regfile_direct` and `p1_rch_regfile_direct` of Table 2.3D, acknowledged in `localarray_ack.txt`.)*
|Local Array|Type / Shape|Read / Write Cost (g)|Worst-Case Reads|Worst-Case Writes|
|---|---|---|---|---|
|`piv[32]`|`u32`, 32 registers x 32 b|`2976` / `3137`|`133247795200` (`p0_regfile_direct`)|`6314524672` (`p0_regfile_direct`)|
|`rhs[32]`|`u8`, 32 registers x 8 b|`744` / `833`|`66675802112` (`p0_regfile_direct`)|`6314524672` (`p0_regfile_direct`)|
|`t_vals,t_n0,t_n1,t_d5[16]`|`u32`, 4 x 16 registers x 32 b|`1440` / `1568`|`3147456` (`p0_regfile_direct`)|`640` (`p0_regfile_direct`)|

### Table 2.5: Exact CSE 2-Input DAG Lowering of Pure-SSA 9-Stage `w_prev == 0` Carry-Eliminated `T8` `bool_f6_s0_v4..s4c_v4` (`86/69/52/49/75/93/46/95/178`), `Dadda319` (`1,554`), and Monotone Non-Wrap `u43..u34` Stage-Cap Accumulators
*(Identity `g_c_C6B[ci] = (c6_base + 2u) - fv + (a5 & a4) (mod 2^32)` absorbs `mb` (`mb == 0`). Every stage `S0_v4..S4b_v5` returns a pure-SSA `const` value struct (`s0r_t..s42r_t`, `_r0.._r4b`) with zero output pointers, zero mutable stage locals, and zero bit-shift packing overhead. Whenever stage `k-1` enforces `w_{top} == 0` (`S0: w_4==0`, `S1: w_7==0`, `S3: w_{14}==0`, `S4a1: w_{18}==0`, `S4a2: w_{20}==0`, `S4b: w_{24}==0`), the top sum-carry `MAJ(x, y, x^y) == x | y` collapses from `3` gates to `1` OR gate (`17 g -> 15 g` deferred carry entry on `S2a/S4a1/S4a2/S4b/S4c`, plus `6 g` vs `10 g` `w_4==0` carry pair `u4=g1|(p1|p2), v4=g2|(g1&(p1|p2))` + `2 g` `co1` + forwarded `ab4` on `S1_v4: 74 -> 69 g`). Every stage `S0..S4c` includes its `+1` 1-bit `lv`/`so2a..so4c`/`wo` stage-gate AND (`86/69/52/49/75/93/46/95/178 g`), verified verbatim by `verify_r42_f9fe_kat.py` (`kat_bad=0`). Non-wrap enforcement: all 8 stage caps use `u43/u42/u41/u39/u38/u37/u35/u34` masks (`2^W > CAP_S* + 638`) with `2x Dadda319` + `6x` 9b local tallies `n2b_loc..n4c_loc` and monotone `g_macro_s*_open &= ...` latches (`+8` 1-bit ANDs/draw).)*
|Function|Width / Filter|Exact CSE 2-Input DAG|g/eval|Enforced `mult` / Macro|Gates / Macro|
|---|---|---|---:|---:|---:|
|`bool_f6_s0_v4`|`[0..4]`, `lv&_p0`|`sg_lo+s4+mj+nc+ab+fc+co0+w4+lv&_p0` (`co1` deferred)|`86`|`5480378269696`|`471312531193856`|
|`bool_f6_s1_v4`|`[5..7]`, `_p1&so2a`|`2g co1+w4=0 carry(6g)+sg_hi+mj+nc+2xCSA+w5,wc7(4g),w7+so2a`|`69`|`2750500000318`|`189784500021942`|
|`bool_f6_s2a_v6`|`[8..9]`, `s2a&so2b`|`15g (w7=0 OR) + k=2(nc=0) + (~w5|v)&MUX2(v,~t,q) + so2b`|`52`|`1378000000318`|`71656000016536`|
|`bool_f6_s2b_v6`|`[10..11]`, `f11`, `s2b&so3`|`17g bit-9 couts + k=2(nc=0) + ~(w5^w11^f11) + so3`|`49`|`524000000318`|`25676000015582`|
|`bool_f6_s3_v5`|`[12..14]`, `f6`, `s3&so4a1`|`17g bit-11 couts + k=3(nc=0) + T8 f6 + so4a1`|`75`|`261800000318`|`19635000023850`|
|`bool_f6_s4a1_v5`|`[15..18]`, `s4a1&so4a2`|`15g (w14=0 OR) + k=4(nc=0) + ~w18&~(w5&~w15) + so4a2`|`93`|`88100000318`|`8193300029574`|
|`bool_f6_s4a2_v5`|`[19..20]`, `s4a2&so4b`|`15g (w18=0 OR) + k=2(nc=0) + ~w19&~w20 + so4b`|`46`|`40500000318`|`1863000014628`|
|`bool_f6_s4b_v5`|`[21..24]`, `f6`, `s4b&so4c`|`15g (w20=0 OR) + k=4(nc=0) + T8 f6 + so4c`|`95`|`10630000318`|`1009850030210`|
|`bool_f6_s4c_v4`|`[25..31]`, `f6,f11,f9`, `s4c&wo`|`15g (w24=0 OR) + k=7(nc=0) + xf96,xf116 + wo`|`178`|`1756000318`|`312568056604`|
|`bool_popcnt319_dadda`|`319b -> 9b` (`2x`)|`310 FA x 5 + 2 HA x 2 = 1554`|`1554`|`34359738368`|`53395033423872`|
|`n2b..n4c_loc` 9b tallies|`9b` (`6` stages `S2b..S4c`)|`8 HA + 1 XOR = 17 g`|`17`|`926786001908`|`15755362032436`|
|`bool_add_u9_cmp_s1..s4c` + 8 latches|`u43..u34` `+u9 < CAP` + `8` `&=`|`209+200+197+173+186+167+163+164+8 = 1467 g/draw`|`1467`|`17179869184`|`25202868092928`|
|**Total `staged_f6 + dadda319 + n3_loc + caps`**|—|**Sum verified == ledger**|—|—|**`883796012952018`**|

### Table 2.6: Exact Primitive-Count Lowering of `bool_eval_outer_r42` (`17,419` g/exec)
*(Hoisted `g_p1_el_b*` adders `1*bool_add_b21(21) + 2*bool_add_b25(13) = 47 g` and the 8 precomputed `T8` `rhs15` scalars `g_p1_rh_t0..t7` (`6*add32 + 1*sub32 = 1,078 g`) run inline here; `bool_mux8_hi12_1b(12*21=252) + g_p1_rh_b*` `47 g` = `299 g` runs at `dfs_L_b20`, billed in `p1_bool_v6_b20_rh`.)*
|Primitive / Helper|Basis (g)|Count|Gates|
|---|---:|---:|---:|
|`bool_S0_64` / `bool_S1_64`|`64`|`15` / `7`|`1408`|
|`add32` (`+`, incl. `6` `g_p1_rh_t*`) / `sub32` (`-`, incl. `g_p1_rh_t4`)|`154`|`21` / `65`|`13244`|
|`xor32` (`^`, excl. `CH`) / `and32` (`&`, excl. `CH`) / `or32` (`|`)|`32`|`41` / `20` / `10`|`2272`|
|`CH(e,f,g)` (`2*xor32+and32`)|`96`|`4`|`384`|
|`bool_el15_from_er15` / `bool_s1_el15_from_er15`|`32`|`1` / `1`|`64`|
|`bool_add_b21` (`1`) / `bool_add_b25` (`2`) (`g_p1_el_b*`)|`21` / `13`|`1` / `2`|`47`|
|**Total `bool_eval_outer_r42` (`p1_bool_eval_outer` / exec)**|—|—|**`17419`**|

### Table 2.7: Exact Primitive-Count Lowering of Winner-1 Phase-1 DFS Helpers
|Helper / Component|Composite 2-Input Lowering per Event|Actual (g)|Billed (g)|
|---|---|---:|---:|
|`_W1_EX_BASE` / `bool_w1_gm12` / `bool_f13_step_k` / `bool_mux8_u32`|`12 AND + 35 XOR = 47` / `13` / `52` / `7*32*3 = 672`|`47`/`13`/`52`/`672`|`47`/`13`/`52`/`672`|
|`p1_bool_v6_b20_rh` (`dfs_L_b20`)|`bool_mux8_hi12_1b(12*7*3=252) + bool_add_b21(21) + 2*bool_add_b25(13) = 299`|`299`|`299`|
|`p1_bool_v6_quad` (`dfs_L_b0..b13`)|`_W1_EX_BASE(47) + dbok(19) + bool_mux4_1b(<=9) = 75`|`<=75`|`75`|
|`p1_bool_v6_pair17` (`dfs_L_b16..b28`)|`2*_W1_EX_BASE(94) + db(5) + gm12(13) + 2*bool_mux4_1b(<=18) = 130`|`<=130`|`130`|
|`p1_bool_v6_pair18` (`dfs_L_b9..b30`)|`2*_W1_EX_BASE(94) + db(19) + 2*bool_mux4_1b(<=18) = 131`|`<=131`|`131`|
|`p1_bool_v6_ex1` (inlined `b4..b31`)|`_W1_EX_BASE(47) + b19/b26/cnt(<=7) + bool_mux4_1b(<=9) = 63`|`<=63`|`63`|
|`p1_bool_w1_adv` (`ADV_EX_EV` / `ADV_MAX_EV`)|`bool_w1_adv_ex1 = 54`; `max(38,42,66,66,54) = 66`|`<=54`/`<=66`|`54` / `66`|
|`p1_bool_v6_inc_hi` (`q/p15/p16/ex1/b20_hi`)|`bool_inc28 = 53` / `bool_inc36 = 69`|`53` / `69`|`53` / `69`|
|`p1_bool_v6_eq17_leaf` (`eq17_leaf_v13`)|`2*S0_64(64) + 2*S1_64(64) + 7*bool_mux8_u32(672) = 4960`|`4960`|`4960`|
|`p1_bool_f13_pair` / `p1_bool_f13_ex1`|`2*bool_f13_step_k(52) = 104 <= 107` / `1*52 = 52`|`104` / `52`|`107` / `52`|

## 3. Exact Phase-1 (`B_WIN_P1 = 22680356766704572922407535216120`) & Phase-2 (`B_MACRO_P2_TOT = 1722674135557197`) Category Derivations
### Table 3.3: Phase-1 Per-Window Category Totals (`P1_G_WIN = 746840610`, `T8 x 4d13 = 23.72x`, `Y_REL=3.36x`)
|Category|Count / Win|Cap (g)|Gates / Win|Region / Scope|
|---|---:|---:|---:|---|
|`p1_int32_add`|`48602875932766062763671568`|`154`|`7484842893645973665605421472`|ALU primitive|
|`p1_int32_and`|`1789912352683702286062367232`|`32`|`57277195285878473153995751424`|ALU primitive|
|`p1_int32_equal`|`36176429823877336845487120`|`63`|`2279115078904272221265688560`|ALU primitive|
|`p1_int32_or`|`557824166215730803629475328`|`32`|`17850373318903385716143210496`|ALU primitive|
|`p1_int32_select`|`16322239917496175824241664`|`96`|`1566935032079632879127199744`|ALU primitive|
|`p1_int32_subtract`|`3496713099319340959278654720`|`154`|`538493817295178507728912826880`|ALU primitive|
|`p1_int32_ucompare`|`15806101972433970849681936`|`125`|`1975762746554246356210242000`|ALU primitive|
|`p1_int32_xor`|`658191719968893897661072128`|`32`|`21062135039004604725154308096`|ALU primitive|
|`p1_int64_add`|`2377569458786851267798173796`|`314`|`746556810059071298088626571944`|phase1_collect_routeB_cores, phase1_run_window, phase1_run_subwindow, bool_inc36, bw_lsb_step_u32, bw_lsb_rev_step_u32, turboshake128_block_1344, turboshake128_init_coins, bool_keccak_f1600_r1, eq17_leaf_v13, dfs_f13_b18, dfs_f13_b17, dfs_f13_b7, dfs_f13_b2, dfs_f13_b0, f13_leaf_v13, phase1_close_f14_survivor, extract_lsbeq_fiber, bitwave_lsb_exists_full, find_rch_exact, count_f7_v16, scan_ch_s0_all, verify_phase1_core_r42, phase1_eval_outer, bool_eval_outer_r42, preprocess_derive_attack_params, pp_f14_exact_sat, pp_find_w14_wit, pp_hash, pp_naf_wt32, pp_popcnt32, pp_s0inv_ch, pp_signed_from_mask, pp_umul32, pp_x3_get, pp_y3_get|
|`p1_int64_and`|`2979204436890148553731328`|`64`|`190669083960969507438804992`|64-bit ALU (see p1_int64_add)|
|`p1_int64_equal`|`6199777532179734498954068`|`127`|`787371746586826281367166636`|64-bit ALU (see p1_int64_add)|
|`p1_int64_or`|`771904199574335382097408`|`64`|`49401868772757464454234112`|64-bit ALU (see p1_int64_add)|
|`p1_int64_select`|`561308206033385919651840`|`192`|`107771175558410096573153280`|64-bit ALU (see p1_int64_add)|
|`p1_int64_ucompare`|`12094163773085002785188740`|`253`|`3059823434590505704652751220`|64-bit ALU (see p1_int64_add)|
|`p1_mem_r1_ab5`|`85821305078337847296000`|`93`|`7981381372285419798528000`|region g_s3_dw_hi[16] + g_s3_k_lo[16] = 32 x 1-bit entries (2^5 addresses, index < 32)|
|`p1_mem_r1_ab7`|`85821305078337847296000`|`381`|`32697917234846719819776000`|region g_s3_dp[128] + g_s3_valid[128] = 128 x 1-bit entries (2^7 addresses, index < 128)|
|`p1_mem_r32_ab13`|`2193329571239797375488`|`786336`|`1724694001730417309051731968`|region g_r13_buf[4096] + fiber bank = 8192 x 32-bit words (2^13 addresses, index < 8192)|
|`p1_mem_r32_ab2`|`420025543873288296366949760`|`288`|`120967356635507029353681530880`|region g_pp_d13/w18/d13_imj0/d13_imj1[4] = 4 x 32-bit words (2^2 addresses, d13_id in 0..3)|
|`p1_mem_r32_ab4`|`21455326269584461824000`|`1440`|`30895669828201625026560000`|region g_s3_union[16] (g_s3_w9, g_s3_w8) = 16 x 32-bit words (2^4 addresses, index < 16)|
|`p1_mem_r32_ab6`|`21455326269584461824000`|`6048`|`129761813278446825111552000`|region g_r12_buf[32] + g_s3_stk_acc[64] = 64 x 32-bit words (2^6 addresses, index < 64)|
|`p1_mem_r256_ab1`|`5363831567396115456`|`768`|`4119422643760216670208`|region g_p2_dw7s[8] = 2 aligned 256-bit words (2^1 addresses, word (ci>>6)>>2 in 0..1, 4 elements per aligned 256-bit word)|
|`p1_mem_r256_ab2`|`534875639244191104`|`2304`|`1232353472818616303616`|region g_pp_wf_wit_t8[32] = 4 aligned 256-bit words (2^2 addresses, word ((fi<<2)|b01)>>3 in 0..3)|
|`p1_mem_r256_ab6`|`107276631347922309120000`|`48384`|`5190472531137873004462080000`|region g_c_*[320] = 40 aligned 256-bit words (2^6 addresses, word ci>>3 in 0..39, 8 elements per aligned 256-bit word)|
|`p1_mem_r64_ab6`|`2568392761747857889721120`|`12096`|`31067278846102089034066667520`|region g_ext_reach[64] + g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64)|
|`p1_mem_r256_ab7`|`3427488371566117776384`|`97536`|`334303505809072863437389824`|region g_c_KEY[320] = 80 aligned 256-bit words (2^7 addresses, word ci>>2 in 0..79, 4 elements per aligned 256-bit word)|
|`p1_mem_r8_ab4`|`85821305078337847296000`|`360`|`30895669828201625026560000`|w256_u8_t g_s3_chd[16]+g_s3_s0L_b[16]+g_s3_s0R_b[16]: 16 aligned 256-bit words (2^4 addresses, idx<16, one element per aligned 256-bit word, lane 0; 776 g read lane select in p1_pack_lane_direct Table 2.3C)|
|`p1_mem_r8_ab6`|`2568352347115320617467904`|`1512`|`3883348748838364773611470848`|w256_u8_t g_ext_stk_su[64]+g_s3_stk_st[64]+g_s3_stk_u[64]: 64 aligned 256-bit words (2^6 addresses, idx<64, one element per aligned 256-bit word, lane 0; 776 g read lane select in p1_pack_lane_direct Table 2.3C)|
|`p1_mem_w1_ab5`|`21455326269584461824000`|`158`|`3389941550594344968192000`|region g_s3_dw_hi[16] + g_s3_k_lo[16] = 32 x 1-bit entries (2^5 addresses, index < 32)|
|`p1_mem_w1_ab7`|`85821305078337847296000`|`638`|`54753992639979546574848000`|region g_s3_dp[128] + g_s3_valid[128] = 128 x 1-bit entries (2^7 addresses, index < 128)|
|`p1_mem_w32_ab13`|`2193329571239797375488`|`802814`|`1760835686405306690205023232`|region g_r13_buf[4096] + fiber bank = 8192 x 32-bit words (2^13 addresses, index < 8192)|
|`p1_mem_w32_ab4`|`21455326269584461824000`|`1566`|`33599040938169267216384000`|region g_s3_union[16] (g_s3_w9, g_s3_w8) = 16 x 32-bit words (2^4 addresses, index < 16)|
|`p1_mem_w32_ab6`|`21455326269584461824000`|`6270`|`134524895710294575636480000`|region g_r12_buf[32] + g_s3_stk_acc[64] = 64 x 32-bit words (2^6 addresses, index < 64)|
|`p1_mem_w256_ab1`|`5363831567396115456`|`1538`|`8249572950655225571328`|region g_p2_dw7s[8] = 2 aligned 256-bit words (2^1 addresses, word (ci>>6)>>2 in 0..1, 4 elements per aligned 256-bit word)|
|`p1_mem_w256_ab6`|`42867741886629754724352`|`49278`|`2112436584689341053306617856`|region g_c_*[320] = 40 aligned 256-bit words (2^6 addresses, word ci>>3 in 0..39, 8 elements per aligned 256-bit word)|
|`p1_mem_w64_ab6`|`40414632537272253216`|`12414`|`501707248317697751423424`|region g_ext_reach[64] + g_ext_valid[64] = 64 x 64-bit words (2^6 addresses, index < 64)|
|`p1_mem_w256_ab7`|`691934272194098893824`|`98558`|`68195657998905998777505792`|region g_c_KEY[320] = 80 aligned 256-bit words (2^7 addresses, word ci>>2 in 0..79, 4 elements per aligned 256-bit word)|
|`p1_mem_w8_ab4`|`42910652539168923648000`|`414`|`17765010151215934390272000`|w256_u8_t g_s3_chd[16]+g_s3_s0L_b[16]+g_s3_s0R_b[16]: 16 aligned 256-bit words (2^4 addresses, idx<16, one element per aligned 256-bit word, lane 0; 776+512 g write select+mask-merge in p1_pack_lane_direct Table 2.3C)|
|`p1_mem_w8_ab6`|`5136705306573558466333584`|`1662`|`8537204219525254171046416608`|w256_u8_t g_ext_stk_su[64]+g_s3_stk_st[64]+g_s3_stk_u[64]: 64 aligned 256-bit words (2^6 addresses, idx<64, one element per aligned 256-bit word, lane 0; 776+512 g write select+mask-merge in p1_pack_lane_direct Table 2.3C)|
|`p1_mem_w256_ab4`|`10727663134792230912`|`12318`|`132143354494370700374016`|region g_c_B01/D13_ID[320] = 10 aligned 256-bit words (2^4 addresses, word ci>>5 in 0..9, 32 elements per aligned 256-bit word)|

#### C95-p1a: `p1_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`, `MUX2` = `3 g/bit`)
|Source Region|Breakdown|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---|---:|---:|---:|---:|---:|
|`D0_p1_win_ctrl`|win loop/sub break/done; resets|`1`|`16`|`2048`|`16`|`2048`|
|`D0_p1_sub_loop`|sub<N_SUB, breaks, blk loop; resets|`17179869184`|`8`|`1248`|`137438953472`|`21440476741632`|
|`D0a_p1_turboshake128`|blk_loop+f13_leaf(CAP_F14)+rsv; 25x64b|`1208938317941705614675328`|`2`|`1600`|`2417876635883411229350656`|`1934301308706728983480524800`|
|`D1_blk_loop`|P1_SUB_STOP() 10-way OR; 5x64b+hi updates|`1208925819614629174706176`|`13`|`1184`|`15716035654990179271180288`|`1431368170423720942852112384`|
|`D1_eval_outer`|SSA + hoisted g_p1_el_b* & g_p1_rh_t0..7|`10880332376531662572355584`|`0`|`1440`|`0`|`15667678622205594104192040960`|
|`D2_v6_quad`|8 Winner-1 quad nodes incl. unrolled b6|`9612773655497376628041842688`|`5`|`18`|`48063868277486883140209213440`|`173029925798952779304753168384`|
|`D2_v6_pair17`|5 Winner-1 p15 nodes incl. gm12/b0|`18246321561525455082221469696`|`4`|`10`|`72985286246101820328885878784`|`182463215615254550822214696960`|
|`D2_v6_pair18`|11 Winner-1 p16 nodes incl. unrolled b9/11|`27393963214750015763603521536`|`5`|`16`|`136969816073750078818017607680`|`438303411436000252217656344576`|
|`D2_v6_ex1`|inlined ex1 nodes incl. b19e/b26e|`27899911599021693120653819904`|`2`|`6`|`55799823198043386241307639808`|`167399469594130158723922919424`|
|`D2_v6_inc_hi19`|g_p1_q_hi bool_inc28|`640851577033158445305430016`|`0`|`28`|`0`|`17943844156928436468552040448`|
|`D2_v6_inc_hi29`|p15_hi+ex1_hi bool_inc36|`3076415544036476564038221824`|`0`|`36`|`0`|`110750959585313156305375985664`|
|`D2_v6_inc_hi28`|p16_hi+b20_hi bool_inc36|`2020478150004769526162391040`|`0`|`36`|`0`|`72737213400171702941846077440`|
|`D3a_eq17_leaf`|g_f14_* + 6x d13_id/rhs14 (7x mux8_u32)|`105005832758117010832883712`|`9`|`1120`|`945052494823053097495953408`|`117606532689091052132829757440`|
|`D3c_f13_pair`|5 dfs_f13_b* nodes (6x/eq17)|`967061792171439430433767424`|`5`|`64`|`4835308960857197152168837120`|`61891954698972123547761115136`|
|`D3d_f13_ex1`|inlined bool_f13_step_w|`1292200974646849075769507840`|`2`|`64`|`2584401949293698151539015680`|`82700862377398340849248501760`|
|`D3b_f13_leaf`|n_f14<CAP && !done; g_surv_f14(+fi)|`534875639244191104`|`8`|`1088`|`4279005113953528832`|`581944695497679921152`|
|`D5_close_eq13`|eq13 bitwave+extract+i13 loop (+fi,d13)|`534875639244191104`|`4194368`|`8389760`|`2243465265225379352502272`|`4487478243105344756695040`|
|`D6_ext12_r12`|eq12 bitwave+extract+i12 loop|`77467277987206672`|`4194368`|`8388608`|`324926271836644074423296`|`649842627861705786392576`|
|`D7a_rch_dp`|8-state backward DP|`167619736481128608`|`3200`|`65536`|`536383156739611545600`|`10985127050027244453888`|
|`D7b_rch_dfs`|DFS step incl. post-cap return (HI=28)|`172145469366119080416`|`64`|`512`|`11017310039431621146624`|`88138480315452969172992`|
|`D8_s3_r8_f7_ver`|scan_ch+count_f7+verify+B01(fi)+D13_ID|`5363831567396115456`|`80000`|`160040`|`429106525391689236480000`|`858427604046074317578240`|
|**SUM**|—|—|`dc=322204700168681645655413256976`|`wb=1443866832907575692887916242944`|`3*(dc+wb)=5298214599228772015629988499760`|`+fr=196844615404273355380189553280=5495059214633045371010178053040`|

#### C95-p1b: `p1` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`dfs_L_b*` (24 Winner-1 `K_f=1` nodes)|`1`|`128`|`0`|`55253058431772847473866833920`|`3`|`165759175295318542421600501760`|
|`dfs_f13_b*` (5 `K_f=1` nodes, 6x/eq17)|`1`|`64`|`0`|`967061792171439430433767424`|`3`|`2901185376514318291301302272`|
|`eq17_leaf_v13` (6 calls to `dfs_f13_b0`)|`6`|`0`|`0`|`105005832758117010832883712`|`18`|`1890104989646106194991906816`|
|`f13_leaf_v13`|`1`|`0`|`0`|`534875639244191104`|`3`|`1604626917732573312`|
|`phase1_eval_outer` (9/blk)|`9`|`0`|`0`|`10880332376531662572355584`|`27`|`293768974166354889453600768`|
|`phase1_run_subwindow` / `window`|`1`|`0`|`32`|`17179869184`|`99`|`1700807049216`|
|`bitwave_lsb_exists_full` / `extract_lsbeq_fiber`|`2`|`576`|`32`|`612342917231397776`|`3372`|`2064820316904273300672`|
|`bw_lsb_step_u32`|`4`|`384`|`64`|`39189946702809457664`|`4236`|`166008614233100862664704`|
|`bw_lsb_rev_step_u32`|`2`|`384`|`64`|`39189946702809457664`|`1542`|`60430897815732183717888`|
|`find_rch_exact`|`2`|`288`|`96`|`167619736481128608`|`3030`|`507887801537819682240`|
|`bit_u32_p1_rch`|`25`|`64`|`32`|`1623900007029173954304`|`7083`|`11502083749787639118335232`|
|`verify_phase1_core_r42`|`1`|`160`|`288`|`5363831567396115456`|`867`|`4650441968932432100352`|
|`v42_rnd_p1`|`26`|`320`|`256`|`139459620752299001856`|`44046`|`6142638455655761835749376`|
|`phase1_close_f14_survivor`|`1`|`0`|`32`|`534875639244191104`|`99`|`52952688285174919296`|
|`turboshake128_block_1344`|`3`|`0`|`0`|`1208938317941705614675328`|`9`|`10880444861475350532077952`|
|`bool_keccak_f1600_r1`|`11`|`64`|`0`|`13298321497358761761428608`|`1953`|`25971621884341661720070071424`|
|**SUM_FRAMES**|—|—|—|—|—|**`196844615404273355380189553280`**|

#### C95-p1c: `p1_*` Category-Count Derivation (`mult * ops/iter` == Ledger)
|Category|Sum / Win|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p1_int32_add`|`48602875932766062763671568`|D0_p1_win_ctrl:1*16=16+D0_p1_sub_loop:17179869184*1=17179869184+D1_blk_loop:1208925819614629174706176*1=1208925819614629174706176+D5_close_eq13:534875639244191104*75661428=40469454667628339633536512+D6_ext12_r12:77467277987206672*75497536=5848588608661143258760192+D8_s3_r8_f7_ver:5363831567396115456*200008=1072809224131762260123648+D7a_rch_dp:167619736481128608*2048=343285220313351389184+D7b_rch_dfs:172145469366119080416*16=2754327509857905286656|
|`p1_int32_and`|`1789912352683702286062367232`|D3a_eq17_leaf:105005832758117010832883712*16=1680093324129872173326139392+D5_close_eq13:534875639244191104*177787412=95094155643070372413582848+D6_ext12_r12:77467277987206672*171969664=13322021766454527682398208+D8_s3_r8_f7_ver:5363831567396115456*260000=1394596207522990018560000+D7a_rch_dp:167619736481128608*16384=2746281762506811113472+D7b_rch_dfs:172145469366119080416*32=5508655019715810573312|
|`p1_int32_equal`|`36176429823877336845487120`|D0_p1_win_ctrl:1*16=16+D3b_f13_leaf:534875639244191104*1=534875639244191104+D5_close_eq13:534875639244191104*58724352=31410225315200892346564608+D6_ext12_r12:77467277987206672*58720256=4548898395031940504748032+D8_s3_r8_f7_ver:5363831567396115456*40000=214553262695844618240000+D7a_rch_dp:167619736481128608*4096=686570440626702778368+D7b_rch_dfs:172145469366119080416*12=2065745632393428964992|
|`p1_int32_or`|`557824166215730803629475328`|D3a_eq17_leaf:105005832758117010832883712*5=525029163790585054164418560+D5_close_eq13:534875639244191104*53217346=28464661960629296471689984+D6_ext12_r12:77467277987206672*50333056=3899164841097640705349632+D8_s3_r8_f7_ver:5363831567396115456*80001=429111889223256632595456+D7a_rch_dp:167619736481128608*4096=686570440626702778368+D7b_rch_dfs:172145469366119080416*8=1377163754928952643328|
|`p1_int32_select`|`16322239917496175824241664`|D5_close_eq13:534875639244191104*26871008=14372647581135773109112832+D6_ext12_r12:77467277987206672*25166656=1949592336360402715128832|
|`p1_int32_subtract`|`3496713099319340959278654720`|D3a_eq17_leaf:105005832758117010832883712*33=3465192481017861357485162496+D3b_f13_leaf:534875639244191104*2=1069751278488382208+D5_close_eq13:534875639244191104*50429992=26973774208079443421191168+D6_ext12_r12:77467277987206672*50331648=3899055767170234718355456+D8_s3_r8_f7_ver:5363831567396115456*120000=643659788087533854720000+D7a_rch_dp:167619736481128608*8192=1373140881253405556736+D7b_rch_dfs:172145469366119080416*16=2754327509857905286656|
|`p1_int32_ucompare`|`15806101972433970849681936`|D0_p1_win_ctrl:1*16=16+D5_close_eq13:534875639244191104*25301154=13532970919365722727734016+D6_ext12_r12:77467277987206672*25165952=1949537799396699721631744+D8_s3_r8_f7_ver:5363831567396115456*60000=321829894043766927360000+D7a_rch_dp:167619736481128608*2304=386195872852520312832+D7b_rch_dfs:172145469366119080416*8=1377163754928952643328|
|`p1_int32_xor`|`658191719968893897661072128`|D3a_eq17_leaf:105005832758117010832883712*6=630034996548702064997302272+D5_close_eq13:534875639244191104*45156638=24153185616368531286148352+D6_ext12_r12:77467277987206672*41944576=3249332129047517281411072+D8_s3_r8_f7_ver:5363831567396115456*140000=750936419435456163840000+D7a_rch_dp:167619736481128608*3072=514927830470027083776+D7b_rch_dfs:172145469366119080416*16=2754327509857905286656|
|`p1_int64_add`|`2377569458786851267798173796`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208938317941705614675328*4=4835753271766822458701312+D1_blk_loop:1208925819614629174706176*5=6044629098073145873530880+D3a_eq17_leaf:105005832758117010832883712*1=105005832758117010832883712+D3c_f13_pair:967061792171439430433767424*1=967061792171439430433767424+D3d_f13_ex1:1292200974646849075769507840*1=1292200974646849075769507840+D3b_f13_leaf:534875639244191104*1=534875639244191104+D5_close_eq13:534875639244191104*4098=2191920369622695144192+D6_ext12_r12:77467277987206672*34=2633887451565026848+D8_s3_r8_f7_ver:5363831567396115456*16=85821305078337847296+D1_blk_loop_b2021:1208925819614629174706176*2=2417851639229258349412352+D7b_rch_dfs:172145469366119080416*2=344290938732238160832|
|`p1_int64_and`|`2979204436890148553731328`|D0a_p1_turboshake128:1208938317941705614675328*2=2417876635883411229350656+D5_close_eq13:534875639244191104*1049376=561285658807512283951104+D6_ext12_r12:77467277987206672*544=42142199225040429568|
|`p1_int64_equal`|`6199777532179734498954068`|D0_p1_win_ctrl:1*4=4+D0a_p1_turboshake128:1208938317941705614675328*3=3626814953825116844025984+D5_close_eq13:534875639244191104*4198434=2245640069574546233531136+D6_ext12_r12:77467277987206672*4194337=324923870351026471016464+D8_s3_r8_f7_ver:5363831567396115456*383=2054347490312712219648+D7b_rch_dfs:172145469366119080416*2=344290938732238160832|
|`p1_int64_or`|`771904199574335382097408`|D5_close_eq13:534875639244191104*1442880=771761362352658460139520+D6_ext12_r12:77467277987206672*736=57015916598584110592+D8_s3_r8_f7_ver:5363831567396115456*16=85821305078337847296|
|`p1_int64_select`|`561308206033385919651840`|D5_close_eq13:534875639244191104*1049344=561268542787056469835776+D6_ext12_r12:77467277987206672*512=39663246329449816064|
|`p1_int64_ucompare`|`12094163773085002785188740`|D0_p1_win_ctrl:1*4=4+D0_p1_sub_loop:17179869184*2=34359738368+D1_blk_loop:1208925819614629174706176*10=12089258196146291747061760+D3b_f13_leaf:534875639244191104*1=534875639244191104+D5_close_eq13:534875639244191104*8196=4383840739245390288384+D6_ext12_r12:77467277987206672*68=5267774903130053696+D8_s3_r8_f7_ver:5363831567396115456*32=171642610156675694592+D7b_rch_dfs:172145469366119080416*2=344290938732238160832|
|`p1_mem_r1_ab5`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_r1_ab7`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_r32_ab13`|`2193329571239797375488`|D5_close_eq13:534875639244191104*4096=2190850618344206761984+D6_ext12_r12:77467277987206672*32=2478952895590613504|
|`p1_mem_r32_ab2`|`420025543873288296366949760`|D3a_eq17_d13:105005832758117010832883712*4=420023331032468043331534848+D3b_f13_leaf_close:534875639244191104*1=534875639244191104+D5_ext13_d13:534875639244191104*4096=2190850618344206761984+D8_s3_r8_f7_ver:5363831567396115456*4=21455326269584461824|
|`p1_mem_r32_ab4`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_r32_ab6`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_r256_ab1`|`5363831567396115456`|D8_s3_r8_f7_ver:5363831567396115456*1=5363831567396115456|
|`p1_mem_r256_ab2`|`534875639244191104`|D5_close_wf_t8:534875639244191104*1=534875639244191104|
|`p1_mem_r256_ab6`|`107276631347922309120000`|D8_s3_r8_f7_ver_a:5363831567396115456*4000=21455326269584461824000+D8_s3_r8_f7_ver_b:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_r64_ab6`|`2568392761747857889721120`|D5_close_eq13:534875639244191104*4194370=2243466334976657840884480+D6_ext12_r12:77467277987206672*4194370=324926426771200048836640|
|`p1_mem_r256_ab7`|`3427488371566117776384`|D8_s3_r8_f7_ver_a:5363831567396115456*320=1716426101566756945920+D8_s3_r8_f7_ver_b:5363831567396115456*319=1711062269999360830464|
|`p1_mem_r8_ab4`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_r8_ab6`|`2568352347115320617467904`|D5_close_eq13:534875639244191104*4194304=2243431033184467724271616+D6_ext12_r12:77467277987206672*4194304=324921313930852893196288|
|`p1_mem_w1_ab5`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_w1_ab7`|`85821305078337847296000`|D8_s3_r8_f7_ver:5363831567396115456*16000=85821305078337847296000|
|`p1_mem_w32_ab13`|`2193329571239797375488`|D5_close_eq13:534875639244191104*4096=2190850618344206761984+D6_ext12_r12:77467277987206672*32=2478952895590613504|
|`p1_mem_w32_ab4`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_w32_ab6`|`21455326269584461824000`|D8_s3_r8_f7_ver:5363831567396115456*4000=21455326269584461824000|
|`p1_mem_w256_ab1`|`5363831567396115456`|D8_s3_r8_f7_ver:5363831567396115456*1=5363831567396115456|
|`p1_mem_w256_ab6`|`42867741886629754724352`|D8_s3_r8_f7_ver_a:5363831567396115456*3996=21433870943314877362176+D8_s3_r8_f7_ver_b:5363831567396115456*3996=21433870943314877362176|
|`p1_mem_w64_ab6`|`40414632537272253216`|D5_close_eq13:534875639244191104*66=35301792190116612864+D6_ext12_r12:77467277987206672*66=5112840347155640352|
|`p1_mem_w256_ab7`|`691934272194098893824`|D8_s3_r8_f7_ver_a:5363831567396115456*128=686570440626702778368+D8_s3_r8_f7_ver_b:5363831567396115456*1=5363831567396115456|
|`p1_mem_w8_ab4`|`42910652539168923648000`|D8_s3_r8_f7_ver:5363831567396115456*8000=42910652539168923648000|
|`p1_mem_w8_ab6`|`5136705306573558466333584`|D5_close_eq13:534875639244191104*8388609=4486862601244574692734336+D6_ext12_r12:77467277987206672*8388609=649842705328983773599248|
|`p1_mem_w256_ab4`|`10727663134792230912`|D8_s3_r8_f7_ver:5363831567396115456*2=10727663134792230912|

### Table 3.4: Phase-2 Per-Macro-Window (`M_max=319`, `lam=325.5`, `R42_K_MACRO=262144` x `65536` = `17179869184`, `B_MACRO_P2_TOT=1722674135557197` g/macro)
|Category|Count / Macro|Cap (g)|Gates / Macro|Region / Scope|
|---|---:|---:|---:|---|
|`p2_int32_add`|`3127702630624`|`154`|`481666205116096`|ALU primitive|
|`p2_int32_and`|`1049119611008`|`32`|`33571827552256`|ALU primitive|
|`p2_int32_equal`|`117566944`|`63`|`7406717472`|ALU primitive|
|`p2_int32_not_equal`|`5120`|`63`|`322560`|ALU primitive|
|`p2_int32_or`|`158341147738`|`32`|`5066916727616`|ALU primitive|
|`p2_int32_select`|`50500000`|`96`|`4848000000`|ALU primitive|
|`p2_int32_subtract`|`354264064`|`154`|`54556665856`|ALU primitive|
|`p2_int32_ucompare`|`338537672`|`125`|`42317209000`|ALU primitive|
|`p2_int32_xor`|`1770402872192`|`32`|`56652891910144`|ALU primitive|
|`p2_int64_add`|`6`|`314`|`1884`|phase2_online_r42, run_window_r42, bool_popcnt319_dadda, bool_keccak_f1600_r1, check_w7_hit_r42, confirm_candidate_r42, confirm_full_r42, store_u32_be, r42_s7f_v4_pl11_m319_attack, bool_ctz64, bool_inc_cmp_s1, bool_inc_cmp_s2, bool_inc_cmp_s3, bool_add_u9_cmp_s1, bool_add_u9_cmp_s2a, bool_add_u9_cmp_s2b, bool_add_u9_cmp_s3, bool_add_u9_cmp_s4a1, bool_add_u9_cmp_s4a2, bool_add_u9_cmp_s4b, bool_add_u9_cmp_s4c, bool_inc_cmp_w1, bool_unpack_r42_outer_0, bool_unpack_r42_outer_1, bool_unpack_r42_outer_2, bool_unpack_r42_outer_3, bool_unpack_r42_outer_4, bool_unpack_r42_outer_5, bool_unpack_r42_outer_6, bool_unpack_r42_outer_7, bool_unpack_r42_outer_8, bit_u64_const, bit_u32_const, onehot_u64_6b, onehot_u32_5b, bool_mux2_1b, bool_mux4_1b, bool_mux8_1b, bool_mux8_hi12_1b, bool_mux8_u32, bool_add_b21, bool_add_b25, bool_eq4_1, bool_lfsr4, bool_w1_adv_ex1, S0, S1, s0, s1, rl32_1, rr32_1|
|`p2_int64_and`|`404002546`|`64`|`25856162944`|64-bit ALU (see p2_int64_add)|
|`p2_int64_equal`|`17583871733`|`127`|`2233151710091`|64-bit ALU (see p2_int64_add)|
|`p2_int64_or`|`68719478650`|`64`|`4398046633600`|64-bit ALU (see p2_int64_add)|
|`p2_int64_subtract`|`101000636`|`314`|`31714199704`|64-bit ALU (see p2_int64_add)|
|`p2_int64_ucompare`|`2`|`253`|`506`|64-bit ALU (see p2_int64_add)|
|`p2_mem_r32_ab2`|`512`|`288`|`147456`|region g_pp_d13[4] = 4 x 32-bit words (2^2 addresses, d13_id in 0..3)|
|`p2_mem_r256_ab1`|`50502426`|`768`|`38785863168`|region g_p2_live/b0/b1/dw7s/f6/f11/f9[8] = 2 aligned 256-bit words (2^1 addresses, word (ci>>6)>>2 in 0..1, 4 elements per aligned 256-bit word)|
|`p2_mem_w256_ab1`|`1914`|`1538`|`2943732`|region g_p2_live/b0/b1/f6/f11/f9[8] = 2 aligned 256-bit words (2^1 addresses, word (ci>>6)>>2 in 0..1, 4 elements per aligned 256-bit word)|
|`p2_mem_r256_ab6`|`159735872`|`48384`|`7728660430848`|region g_c_*[320] = 40 aligned 256-bit words (2^6 addresses, word ci>>3 in 0..39, 8 elements per aligned 256-bit word)|
|`p2_mem_r256_ab4`|`8201343`|`11520`|`94479471360`|region g_c_B01/D13_ID[320] = 10 aligned 256-bit words (2^4 addresses, word ci>>5 in 0..9, 32 elements per aligned 256-bit word)|
|`target_compressions` (`compress42_reg`, disjoint)|`6` (`6 * 24676600000000000000000000`)|`72913`|`437478`|full 42-round target evaluations|

#### C95-p2a: `p2_ctrl_wb_frame_direct` Source Derivation (`mult * (dc, wb)`, `MUX2` = `3 g/bit`)
|Source Region|Breakdown|Enforced `mult`|`dc`/it|`wb`/it|`mult*dc`|`mult*wb`|
|---|---|---:|---:|---:|---:|---:|
|`A1_macro_win_ctrl`|6x u64[8] masks+fill<=318+kw loop+resets|`1`|`525200`|`8438000`|`525200`|`8438000`|
|`A2_s15_hoist_preload`|96b Mode-B index+14w+2x s0inv+r0..14|`262144`|`40`|`6144`|`10485760`|`1610612736`|
|`A2a_p2_turboshake128`|1 TS128 seed per macro-window|`1`|`2`|`1600`|`2`|`1600`|
|`A3_sweep_r15_41`|112b loop+96b g_d_*+8b s_lat+309b n_s*<=528b|`17179869184`|`649`|`528`|`11149735100416`|`9070970929152`|
|`A3_s1_stage`|if(_r0.p); 1b _p0|=_M##s (pure-SSA _r1)|`2750500000318`|`1`|`1`|`2750500000318`|`2750500000318`|
|`A3_s2a_stage`|if(_r1.p&&so2a); 1b _p1|=_M##s (SSA _r2a)|`1378000000318`|`1`|`1`|`1378000000318`|`1378000000318`|
|`A3_s2b_stage`|if(_r2a.p&&so2b); 9b n2b_loc (SSA _r2b)|`524000000318`|`1`|`9`|`524000000318`|`4716000002862`|
|`A3_s3_stage`|if(_r2b.p&&so3); 9b n3_loc (SSA _r3)|`261800000318`|`1`|`9`|`261800000318`|`2356200002862`|
|`A3_s4a1_stage`|if(_r3.p&&so4a1); 9b n4a1_loc (SSA _r41)|`88100000318`|`1`|`9`|`88100000318`|`792900002862`|
|`A3_s4a2_stage`|if(_r41.p&&so4a2); 9b n4a2_loc (SSA _r42)|`40500000318`|`1`|`9`|`40500000318`|`364500002862`|
|`A3_s4b_stage`|if(_r42.p&&so4b); 9b n4b_loc+2b f4bc<=11b|`10630000318`|`2`|`11`|`21260000636`|`116930003498`|
|`A3_s4c_stage`|if(_rbc); 9b n4c_loc+1b _ht|=_M##s (10b)|`1756000318`|`1`|`10`|`1756000318`|`17560003180`|
|`A4a_ctz_dispatch`|e42+5x u64 6-step CTZ+off+while|`50500318`|`9`|`136`|`454502862`|`6868043248`|
|`A4a_w7_check`|ci<ncores && n_w7<CAP + dw7|`50500000`|`12`|`192`|`606000000`|`9696000000`|
|`A4b_w7p_verify`|w6p roundtrip+bf_w+d14_w|`8200000`|`16`|`1952`|`131200000`|`16006400000`|
|`A4c1_w16_match`|backward r=0..5 + w16==w16_core|`7580000`|`20`|`3600`|`151600000`|`27288000000`|
|`A4c2_full_confirm`|11 guards+bf_c/d13_id+out_m0/m1|`512`|`40`|`9920`|`20480`|`5079040`|
|**SUM**|—|—|`dc=16217005437582`|`wb=21625043522538`|`3*(dc+wb)=113526146880360`|`+fr=9187159711884=122713306592244`|

#### C95-p2b: `p2` Call-Frame Derivation (`3*(K_f-1)*W_a+3*K_f*W_r+3*K_f`)
|Function|`K_f`|`W_a`|`W_r`|Calls|g/call|Total|
|---|---:|---:|---:|---:|---:|---:|
|`compress42_reg`|`2`|`768`|`256`|`6`|`3846`|`23076`|
|`confirm_full_r42`|`1`|`800`|`32`|`512`|`99`|`50688`|
|`confirm_candidate_r42`|`1`|`800`|`32`|`7580000`|`99`|`750420000`|
|`v42_rb_p2`|`12`|`320`|`288`|`45483072`|`20964`|`953507121408`|
|`check_w7_hit_r42`|`1`|`327`|`32`|`50500000`|`99`|`4999500000`|
|`run_window_r42`|`1`|`0`|`32`|`262144`|`99`|`25952256`|
|`turboshake128_block_1344`|`3`|`0`|`0`|`1`|`9`|`9`|
|`bool_keccak_f1600_r1`|`11`|`64`|`0`|`11`|`1953`|`21483`|
|`pp_s0inv_ch`|`3`|`32`|`32`|`524288`|`489`|`256376832`|
|`f4bc_000..f4bc_159` (160 `K_f<=2` cold `S4b+S4c` shards)|`2`|`192`|`32`|`10630000318`|`774`|`8227620246132`|
|**SUM_FRAMES**|—|—|—|—|—|**`9187159711884`**|

#### C95-p2c: `p2_*` Category-Count Derivation (`mult * ops/iter` == Ledger)
|Category|Sum / Macro|Terms (`region:mult*ops=prod`)|
|---|---:|---|
|`p2_int32_add`|`3127702630624`|A2_s15_hoist_preload:262144*268=70254592+A3_sweep_r15_41:17179869184*182=3126736191488+A1_macro_win_ctrl:1*262468=262468+A4a_ctz_dispatch:50500318*2=101000636+A4a_w7_loop_scan:50500000*2=101000000+A4b_w7_check:50500000*5=252500000+A4b_w7p_verify:8200000*15=123000000+A4c1_w16_match:7580000*42=318360000+A4c2_full_confirm:512*120=61440|
|`p2_int32_and`|`1049119611008`|A2_s15_hoist_preload:262144*53=13893632+A3_sweep_r15_41:17179869184*53=910533066752+A3_s4bc_fl_unpack:10630000318*13=138190004134+A1_macro_win_ctrl:1*1914=1914+A4b_w7_check:50500000*3=151500000+A4b_w7p_verify:8200000*6=49200000+A4c1_w16_match:7580000*24=181920000+A4c2_full_confirm:512*48=24576|
|`p2_int32_equal`|`117566944`|A2_s15_hoist_preload:262144*2=524288+A1_macro_win_ctrl:1*262144=262144+A4b_w7_check:50500000*2=101000000+A4b_w7p_verify:8200000*1=8200000+A4c1_w16_match:7580000*1=7580000+A4c2_full_confirm:512*1=512|
|`p2_int32_not_equal`|`5120`|A4c2_full_confirm:512*10=5120|
|`p2_int32_or`|`158341147738`|A2_s15_hoist_preload:262144*32=8388608+A3_sweep_r15_41:17179869184*3=51539607552+A3_s4bc_fl_pack:10630000318*10=106300003180+A1_macro_win_ctrl:1*1914=1914+A4a_ctz_dispatch:50500318*6=303001908+A4b_w7p_verify:8200000*1=8200000+A4c1_w16_match:7580000*24=181920000+A4c2_full_confirm:512*48=24576|
|`p2_int32_select`|`50500000`|A4b_w7_check:50500000*1=50500000|
|`p2_int32_subtract`|`354264064`|A4b_w7_check:50500000*2=101000000+A4b_w7p_verify:8200000*5=41000000+A4c1_w16_match:7580000*28=212240000+A4c2_full_confirm:512*47=24064|
|`p2_int32_ucompare`|`338537672`|A2_s15_hoist_preload:262144*72=18874368+A1_macro_win_ctrl:1*262792=262792+A4a_w7_loop_scan:50500000*3=151500000+A4b_w7_check:50500000*3=151500000+A4b_w7p_verify:8200000*2=16400000+A4c2_full_confirm:512*1=512|
|`p2_int32_xor`|`1770402872192`|A2_s15_hoist_preload:262144*240=62914560+A3_sweep_r15_41:17179869184*103=1769526525952+A4b_w7_check:50500000*4=202000000+A4b_w7p_verify:8200000*8=65600000+A4c1_w16_match:7580000*72=545760000+A4c2_full_confirm:512*140=71680|
|`p2_int64_add`|`6`|A2a_p2_turboshake128:1*4=4+A1_macro_win_ctrl:1*2=2|
|`p2_int64_and`|`404002546`|A2a_p2_turboshake128:1*2=2+A4a_ctz_dispatch:50500318*8=404002544|
|`p2_int64_equal`|`17583871733`|A2a_p2_turboshake128:1*3=3+A3_sweep_r15_41:17179869184*1=17179869184+A1_macro_win_ctrl:1*2=2+A4a_ctz_dispatch:50500318*8=404002544|
|`p2_int64_or`|`68719478650`|A3_sweep_r15_41:17179869184*4=68719476736+A1_macro_win_ctrl:1*1914=1914|
|`p2_int64_subtract`|`101000636`|A4a_ctz_dispatch:50500318*2=101000636|
|`p2_int64_ucompare`|`2`|A1_macro_win_ctrl:1*2=2|
|`p2_mem_r32_ab2`|`512`|A4c2_full_confirm:512*1=512|
|`p2_mem_r256_ab1`|`50502426`|A1_macro_win_ctrl:1*1914=1914+A4b_w7_check:50500000*1=50500000+A4c2_full_confirm:512*1=512|
|`p2_mem_w256_ab1`|`1914`|A1_macro_win_ctrl:1*1914=1914|
|`p2_mem_r256_ab6`|`159735872`|A4b_w7_check:50500000*1=50500000+A4b_w7p_verify:8200000*5=41000000+A4c1_w16_match:7580000*9=68220000+A4c2_full_confirm:512*31=15872|
|`p2_mem_r256_ab4`|`8201343`|A1_macro_win_ctrl:1*319=319+A4b_w7p_verify:8200000*1=8200000+A4c2_full_confirm:512*2=1024|

## 4. Unified Memory Envelope (`memory_log2_bytes = 20`) & Live `2,097,153`-Outer Continuous-LFSR Census
- **Machine-Generated `size -A` & `-fstack-usage` Receipt (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`):** `.text = 681031`, `.data = 0`, `.bss = 336704` (align `32`, `sizeof(union g_arena) = sizeof(g_arena.p0) = 327,680 B >= sizeof(g_arena.p12) = 204,928 B`, plus the declared 32B-aligned static globals in Table 2.3B/2.3B-Extra summing deterministically in C99 type widths to `.bss = 336704 B`), `.rodata = 0`, `.note.gnu.property = 32`, `.eh_frame = 0` (`elf_alloc = 1017767 B`), `.su` call-DAG maxima `p0_stack = 2376 B`, `p1_stack = 11104 B`, `p2_stack = 2632 B` (`<= deepest_stack = 11104 B`), `regs = 512 B` -> **`PEAK_RAM = 1029383 B <= 1,048,576 B` (`19193 B` spare)**; `nm -u` EMPTY. *(Memory-reproduction scope: while static array/arena byte widths are fixed by C99 types, `.text` and `-fstack-usage` stack maxima are build-dependent compiler receipts under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` `-Os -ffreestanding -fstack-usage` and are not recompiled inside the stdlib-only Python organizer suite.)*

### Table 4.1: Level-1 Sub-Window (`SUB_P1_OUT = 9 * 2^46`) Live `2,097,153`-Outer Continuous-LFSR `T8 x 4d13 + Winner-1` Census
|Statistic|Macro|Stride|Mean / Outer (2.10M)|Reserve `MEAN_*`|`sd_blk_out`|`P1_SUB_CAP`|Block First-Hit Cheb|
|---|---|---:|---:|---:|---:|---:|---:|
|`q_hi`|`P1_SUB_CAP_Q_HI`|`15`|`57.457331`|`58.9000`|`68.023660`|`37302471288579687`|`3.159e-11`|
|`p15_hi`|`P1_SUB_CAP_P17_HI`|`15`|`109.063302`|`111.8000`|`174.328531`|`70805030391565517`|`5.766e-11`|
|`p16_hi`|`P1_SUB_CAP_P18_HI`|`15`|`163.743618`|`167.8500`|`250.954494`|`106302543391988122`|`5.308e-11`|
|`ex1_hi`|`P1_SUB_CAP_EX1_HI`|`15`|`166.755103`|`170.9500`|`260.429480`|`108265831354544948`|`5.477e-11`|
|`b20_hi`|`P1_SUB_CAP_B20_HI`|`15`|`17.053097`|`17.8500`|`35.088645`|`11304738752141722`|`2.755e-11`|
|`eq17`|`P1_SUB_CAP_EQ17`|`1`|`9.234081`|`9.6500`|`33.619808`|`6111525431830119`|`9.285e-11`|
|`f13_p`|`P1_SUB_CAP_F13_P`|`1`|`84.867224`|`88.7000`|`311.294967`|`56175368477029172`|`9.374e-11`|
|`f13_ex`|`P1_SUB_CAP_F13_EX`|`1`|`110.795643`|`115.8000`|`422.182858`|`73338305181961421`|`1.011e-10`|
*(All 8 compiled `2,097,153`-outer continuous-LFSR means sit strictly below reserve `MEAN_*`; sum Block First-Hit Chebyshev = `5.124e-10 << 8.000e-05`. Deterministic 9-outer overshoot `OVS_9` incl. `6x dfs_f13_b0` per `eq17_leaf_v13`: `q:+48408552`, `p15:+242497880064`, `p16:+371000346624`, `ex1:+1123553396736`, `b20:+2415919104`, `eq17:+618475290624`, `f13_p:+115036404056064`, `f13_ex:+1877690982334464`.)*

### Table 4.2: Complete Cap-Loss Budget (`< 8.000e-05`) & Analytic `Var(N_Si) <= M * mu_Si` Bound
- `P1_SUB_CAP_*` (8 statistics, Table 4.1): `5.124e-10`; `P1_CAP_F14 = 534875639244191104`, `P1_CAP_EQ12 = 77467277987206672`, `P1_CAP_F7 = 5363831567396115456`, `D7b_rch_dfs` (`HI=28`): `<= 6.4e-13`.
- **Stage-Pass Probabilities & Variance Proof (`H7`):** Exhaustively verified across `2^15=32,768` `w[0..14]` tuples and `2^8=256` conditional tuples across all 32 `T8 x k26a` `(fi, b01)` branches (`verify_r42_f9fe_h7_overflow.py`): `p_S1=1/2`, `p_S2a=1/4`, `p_S2b=3/32`, `p_S3=3/64`, `p_S4a1=1/64`, `p_S4a2<=7/1024` (`0.0068359375`), `p_S4b<=7/4096`, `p_S4c<=7/32768`. Under draw-level `H1`, `Var(N_Si) <= M*mu_Si` (`M=319`), giving `Cheb <= M*mu_Si/(CAP_Si - mu_Si)^2`: `S1..S4c` (`CAP=2750500000000 / 1378000000000 / 524000000000 / 261800000000 / 88100000000 / 40500000000 / 10630000000 / 1756000000`) = `2.893e-05`; `W7` (`CAP=50,500,000`) = `1.951e-05`; `W7P` (`CAP=8,200,000`) = `1.547e-05`; `F67` (`CAP=7,580,000`) = `1.335e-05`; `W16` (`CAP=512`) = `4.366e-07` (`0` dummy slots across `K=1..318`). **Total Cap-Loss Sum = `7.76996e-05 < 8.000e-05`.**

## 5. Fresh `E0_p48` 288-Core `DEN=2^37` Panel (`1Q+0Q` Matched, `F=148`), `T8 x 4d13` Invariance & `W11` Super-Hub `H4`
- **Exact `r=17..41` Invariance (`E0_p48`, `F=148 >> 112.27`):** `r42_s7f_v4_pl11_m319.c` preserves identical `S_19` (`A_top, E_top=0xa547d53a`) and `r=17..41` 25b-CG masks across all 32 `T8 x 4d13` `(fi, d13_id)` cells (`|F_6| >= 18,112` on all 32 `(fi, b01)` branches, `|F_7| = 286,343,168`). Fresh `E0_p48` 288-core `DEN=2^37` panel (CSV SHA `e788d2f6c78db865c7b828836104af62557ed67f7c2ac7345cd6abc3b7922d74`, raw16 SHA `592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69`, `anova_F=0.618764`, `tost90_b=0.033858`).
- **Conditional 99.0% Panel LCBs (`M_max=319`, `lam=325.5`, `P(N>=319)=6.4807e-01`, `F_6>=18,112`, `F_7=286,343,168`, `-8e-5` cap deduction, `claim.success_probability = 0.395`):** `p_os99_288=0.409756`, `p_os99_strat=0.39597`, `p_eb99_bg1=0.425072`, `coh_min_p_os99=0.396857`, `p_strat_10x=0.39525` (all `>= 0.39525 >= 0.395`; `p_strat_10x` tests `10x` `-8.0e-4` cap-loss sensitivity). *(Non-holdout scope: these 99% LCBs bound finite-panel sampling uncertainty conditional on declared `H1..H11` over a non-holdout 288-core frame (`holdout_nonce = null`, without holdout protection or search/multiple-testing correction) and are not unconditional ordinary-rigor bounds on random-coin runtime success.)*
- **Exact `T8 x 4d13 x B0..B3` `W11` Super-Hub `H4` (`H4_B = 109.361925` b/outer):** `236,904,448 / 80,048,128 = 2.959525x` exact `4x d13` yield x `8.00x` `T8` yield (`9.234081 / 1.152214 = 8.0142x` measured `eq17` lift; `1,024` distinct `(fi, d13_id, w14)` roots across 32 cells, `32/32` per cell), `Y_REL = 3.36x` (strictly below `verify_r42_f9fe_h4_bound.py`'s exact `Z_{2^32}` 512-cell measurement `3.451890x` and `optA` recall `0.997812 >= 0.997`).

## 6. Organizer Public-Seed Trial-0 Verbatim Outputs (All 12 Deterministic Pure-Python Stdlib Scripts)
- `verify_r42_f9fe_binding_path.py` trial 0: `{"messages":16,"back_solve_s6_ok":16,"bijection_err":0}`
- `verify_r42_f9fe_fips_s27_witness.py` trial 0: `{"n_pairs":16,"pair_k27_ok":16,"f27_hits":2,"f27_tail42_ok":2,"non_f27_div_ok":14,"t8_4d13_ok":32,"r31_cal_wit_ok":1}`
- `verify_r42_f9fe_h11_real.py` trial 0: `{"h11_sym_fwd_ok":1,"h11_wins":8,"h11_arr_sum":3,"h11_disp":0.7143,"h11_key_col":0,"h11_bank_uniq8":3,"h11_p2_draws":32,"h11_p2_hits":0,"h11_exp_hits":0.375,"h11_p2_ovl":0,"h11_p_union_th":0.314231}`
- `verify_r42_f9fe_h1_h2_live.py` trial 0: `{"n_draws":32,"mb_hoist_err":0,"cv1_dup":0,"f6_s01_hits":8,"f7_lo2_hits":32,"joint_f67_hits":8,"jnt_rate":0.25}`
- `verify_r42_f9fe_h4_bound.py` trial 0: `{"cube_tested":16,"cube_valid":16,"dw11_pr_classes":16,"dw11_dyn_ok":1,"w7_2p_valid":1,"f6_f7_exact_ok":1,"f11_unpr_n":2,"f11_unpr_sum":128,"f11_opta_n":0,"f11_opta_sum":0,"b21_dfs_outers":1,"b21_eq17_hits":0,"b21_nodes":26,"h4_chain_ok":1}`
- `verify_r42_f9fe_h6_panel.py` trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.409756,"p_os99_strat":0.39597,"p_eb99_bg1":0.425072,"coh_min_p_os99":0.396857,"p_strat_10x":0.39525,"anova_F":0.618764,"tost90_b":0.033858,"f27_given_42r":0.123432,"R_mean":15.255974,"a_g8":0,"r_g8":0,"a_tail8":0,"r_tail8":0,"fail_cnt":0}`
- `verify_r42_f9fe_h6_regen.py` trial 0: `{"regen_cores":256,"total_r19_fails":0,"live_f27_draws":8192,"live_f27_hits":1033,"live_f27_rate":0.126099,"live_f27_lcb99":0.117566,"live_anova_F":1.421796,"t0_f27_hits":4,"t0_r19_fails":0,"h6_live_regen_ok":1}`
- `verify_r42_f9fe_h7_overflow.py` trial 0: `{"p_s1":0.5,"p_s2a":0.25,"p_s2b":0.09375,"p_s3":0.046875,"p_s4a1":0.015625,"p_s4a2":0.0068359375,"p_s4b":0.00170898,"p_s4c":0.00021362,"s04_mis":0,"cs_ovf":0,"pop_bad":0,"pooled_draws":5104,"model_le_ucb999":1,"dummy_slot_hits":0,"cheb_sum":7.76996e-05,"h7_overflow_ok":1}`
- `verify_r42_f9fe_h8_h10_regen.py` trial 0: `{"outers":1,"q_hi":4.0,"p15_hi":6.0,"p16_hi":11.0,"ex1_hi":9.0,"b20_hi":0.0,"eq17":0.0,"f13_p":0.0,"f13_ex":0.0,"f14_tot":0,"bdet_viol":0,"trips_h10":0,"rch_exact_ok":1,"rch_miss":0,"t8_4d13_ok":1}`
- `verify_r42_f9fe_kat.py` trial 0: `{"kat_bad":0,"g_ts128":74624,"g_s0":86,"g_s1":69,"g_s2a":52,"g_s2b":49,"g_s3":75,"g_s4a1":93,"g_s4a2":46,"g_s4b":95,"g_s4c":178,"g_dadda319":1554,"g_r15_41_mb":7240,"g_k42_23":1367,"modeb_ok":1,"cv_u16_ok":1}`
- `verify_r42_f9fe_liveslot_macro.py` trial 0: `{"k_retained":310,"unused_slots":9,"n_draws":128,"dummy_slot_hits":0,"planted_unused_blocked":1,"planted_live_hit":1,"old_bug_would_fire":548,"live_guard_ok":1}`
- `verify_r42_f9fe_p8.py` trial 0: `{"hoist42_ok":1,"complete":1,"f15_b21_ok":1,"f15_dw11_classes":64,"f14_8192_z_ok":1,"b0b3_cube_ok":1,"t8_4d13_ok":1,"t8_4d13_w14":1024,"dim_joint":44,"b19_b26_ok":1,"w6_w7_2p_ok":1,"w18_w17_s1_ok":1,"all_kat_ok":1}`

## 7. Honest Heuristic Scope & Limitations (`H1..H12`)
- All 12 pure-Python stdlib scripts are deterministic (`PYTHONHASHSEED=0 == 1`), perform zero external file reads and zero compiler calls, stay `<= 16` scalar keys/trial, and total `65406 B <= 65,536 B`. Every script records `no_pair_returned = 256`, `returned_pairs = 0`, `full_collisions = 0`, and `probability_inference = none`, while `experiments/manifest.json` declares the benchmark-profile target event schema `event.kind = full-collision`, every script tests participant-defined code-mediated deterministic component predicates (`untrusted_observation_summary`, deterministic public-seed trials that are not i.i.d. random draws) rather than runner-checked returned-pair collisions: neither `claim.success_probability = 0.395` nor the submitted gate bound for achieving `0.395` is empirically measured by the organizer suite, and both rest strictly on declared exploratory premises `H1..H11`. Finite-to-full-scale extrapolations (`512` executed Phase-1 outers -> `2,097,153`-outer compiled C census -> `9*2^46`-outer sub-windows; `512`-cell exact `Z_{2^32}` `|F_11|` -> dynamic `r=10..11`; `288`-core non-holdout `E0_p48` panel -> runtime cores) carry explicit conservative buffers (`Y_REL = 3.36x < 3.4517x`, Table 4.1 `MEAN_*` reserves, `p_strat_10x = 0.39525 >= 0.395` at `10x` cap loss) but remain unverified at full `2^119.57` runtime scale.
- `H1` / `H2`: Under the declared idealized computational H-PRG heuristic over 256-bit uniform seed `coins0..coins7`, keyed `TurboSHAKE128` outputs (including within-block per-outer slices in Phase 1 and per-macro seeds in Phase 2) and resulting 42-round `Mode B` `CV_1` draws behave as pseudorandom and induce mutually independent online fibers `F_6, F_7, core, k6, SG, F_27`.
- `H3` / `H5` / `H6`: `verify_r42_f9fe_h6_panel.py` verifies the fresh `E0_p48` `1Q+0Q` 288-core `DEN=2^37` panel digest and paired Arm A vs Arm R forward 42R compression across 256 trials, while `verify_r42_f9fe_fips_s27_witness.py` expands 4,096 genuine two-message `(M_L, M_R)` pairs across all 32 `T8 x 4d13` cells under unmodified 42R FIPS-180-4; non-holdout population transfer remains a declared premise.
- `H4` / `H7` / `H8` / `H10` / `H11`: `verify_r42_f9fe_h4_bound.py` verifies exact `Z_{2^32}` `|F_11|` `Y_REL >= 3.36x` across all 512 `B0..B3 x B13_15` cells; `verify_r42_f9fe_h7_overflow.py` verifies exhaustive `2^15 + 2^8` stage rates across all 32 `T8 x k26a` branches (`cheb_sum = 7.76996e-05 < 8e-5`); `verify_r42_f9fe_h8_h10_regen.py` executes 512 complete `T8 x 4d13` outers across 256 trials (`trips_h10=0, rch_miss=0`); `verify_r42_f9fe_h11_real.py` verifies symmetric Left/Right backward-to-forward `r=11..18` inversion (`h11_sym_fwd_ok=1` on 256/256 trials) and shared-draw 42R union matching under Campbell Compound-Poisson composition (`N~Poisson(325.5)`, `M_max=319`).

## Exact exhibited C99 source
File: `r42_s7f_v4_pl11_m319.c` (`199025` B, SHA-256 `211f394f31325eb6543c2b233c9c47a9566fb69c2a2a693ac73bdbd39c2414ec`).
```c
/*r42_s7f_v4_pl11_m319.c:Freestanding SHA-256 R=42 pl8 (T8 K=8 dW14 x 4x d13/w18 [32 cells, 1024 W14] + 9-stage carry-deferred F6 [86/69/52/49/75/93/46/95/178g] + M_max=319 Dadda319 [1554g] + exact FIPS ModeB 16b cvi + monotone non-wrap u43..u34 caps) — from s7f_v3 (E0_p48 F=148 9-outer/TS128+4x d13/w18+Winner1 dfs_L [2b c',dbok,adv_r,hoist b20/21,13g gm12,inlined ex1]+B0..B3 x d14_0 x k26a+optA+b19e/b26e+ModeB 2^32 b0+7-Stage nomB+alt F6 [88/85/101/73/142/95/156 g]+2x opt Dadda255 [1235 g]+8b n3_loc+r15 micro+lazy W7/W7P/W16+1b DW7_SGN+M_max=255 ab=8 lam=250+union g_arena+8-State DP+Zero-Ordinal Preproc+RFC 9861 TS128)*/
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
#define R42_DW6 g_pp_dw_front
#define R42_T7_WT1 g_pp_t_wt1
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
#define P1_SUB_CAP_Q_HI 37302471288579687ULL
#define P1_SUB_CAP_P17_HI 70805030391565517ULL
#define P1_SUB_CAP_P18_HI 106302543391988122ULL
#define P1_SUB_CAP_EX1_HI 108265831354544948ULL
#define P1_SUB_CAP_B20_HI 11304738752141722ULL
#define P1_SUB_CAP_EQ17 6111525431830119ULL
#define P1_SUB_CAP_F13_P 56175368477029172ULL
#define P1_SUB_CAP_F13_EX 73338305181961421ULL
#define P1_CAP_F14 534875639244191104ULL
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 77467277987206672ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11 83809868240564304ULL
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12 32u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 83809868240564304ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 83809868240564304ULL
#endif
#ifndef P1_CAP_R8
#define P1_CAP_R8 670478945924514432ULL
#endif
#ifndef P1_CAP_F7
#define P1_CAP_F7 5363831567396115456ULL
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
#define R42_MAX_CORES 319u
#define R42_CORE_BANK 320u
#define R42_CAP_W7_MACRO 50500000u
#define R42_CAP_W7P_MACRO 8200000u
#define R42_CAP_W16_MACRO 512u
#define R42_CAP_S1_MACRO 2750500000000ULL
#define R42_CAP_S2A_MACRO 1378000000000ULL
#define R42_CAP_S2B_MACRO 524000000000ULL
#define R42_CAP_S3_MACRO 261800000000ULL
#define R42_CAP_S4A1_MACRO 88100000000ULL
#define R42_CAP_S4A2_MACRO 40500000000ULL
#define R42_CAP_S4B_MACRO 10630000000ULL
#define R42_CAP_S4C_MACRO 1756000000ULL
#define R42_CAP_F67_MACRO 7580000u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 286343168u
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 746840610ULL
#define R42_G_MACRO_HI 1337721ULL
#define R42_G_MACRO_LO 3070973184902692864ULL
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
      u64 KEY[320] __attribute__((aligned(32)));
      u32 C7B[320] __attribute__((aligned(32)));
      u32 C6B[320] __attribute__((aligned(32)));
      u32 CGIV[320] __attribute__((aligned(32)));
      u32 M54X[320] __attribute__((aligned(32)));
      u32 CH54B[320] __attribute__((aligned(32)));
      u32 CH54X[320] __attribute__((aligned(32)));
      u32 S6_0[320] __attribute__((aligned(32)));
      u32 S6_1[320] __attribute__((aligned(32)));
      u32 S6_2[320] __attribute__((aligned(32)));
      u32 S6_3[320] __attribute__((aligned(32)));
      u32 S6_4[320] __attribute__((aligned(32)));
      u32 S6_5[320] __attribute__((aligned(32)));
      u32 S6_6[320] __attribute__((aligned(32)));
      u32 S6_7[320] __attribute__((aligned(32)));
      u32 WL_6[320] __attribute__((aligned(32)));
      u32 WL_7[320] __attribute__((aligned(32)));
      u32 WL_8[320] __attribute__((aligned(32)));
      u32 WL_9[320] __attribute__((aligned(32)));
      u32 WL_10[320] __attribute__((aligned(32)));
      u32 WL_11[320] __attribute__((aligned(32)));
      u32 WL_12[320] __attribute__((aligned(32)));
      u32 WL_13[320] __attribute__((aligned(32)));
      u32 WL_14[320] __attribute__((aligned(32)));
      u32 WL_15[320] __attribute__((aligned(32)));
      u32 W16[320] __attribute__((aligned(32)));
      u32 WR_8[320] __attribute__((aligned(32)));
      u32 WR_9[320] __attribute__((aligned(32)));
      u32 WR_10[320] __attribute__((aligned(32)));
      u32 L17_0[320] __attribute__((aligned(32)));
      u32 L17_1[320] __attribute__((aligned(32)));
      u32 L17_2[320] __attribute__((aligned(32)));
      u32 L17_3[320] __attribute__((aligned(32)));
      u32 L17_4[320] __attribute__((aligned(32)));
      u32 L17_5[320] __attribute__((aligned(32)));
      u32 L17_6[320] __attribute__((aligned(32)));
      u32 L17_7[320] __attribute__((aligned(32)));
      u8 B01[320] __attribute__((aligned(32)));
      u8 D13_ID[320] __attribute__((aligned(32)));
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
static u32 g_ncores=0u;static u64 g_p2_live[8] __attribute__((aligned(32)));static u64 g_p2_b0[8] __attribute__((aligned(32)));static u64 g_p2_b1[8] __attribute__((aligned(32)));static u64 g_p2_dw7s[8] __attribute__((aligned(32)));static u64 g_p2_f6[8] __attribute__((aligned(32)));static u64 g_p2_f11[8] __attribute__((aligned(32)));static u64 g_p2_f9[8] __attribute__((aligned(32)));static u32 g_macro_n_w7=0u,g_macro_n_w7p=0u,g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;static u32 g_macro_s1_open=0u,g_macro_s2a_open=0u,g_macro_s2b_open=0u,g_macro_s3_open=0u,g_macro_s4a1_open=0u,g_macro_s4a2_open=0u,g_macro_s4b_open=0u,g_macro_s4c_open=0u,g_macro_w7_open=0u;
static u64 g_macro_n_s1=0ULL,g_macro_n_s2a=0ULL,g_macro_n_s2b=0ULL,g_macro_n_s3=0ULL,g_macro_n_s4a1=0ULL,g_macro_n_s4a2=0ULL,g_macro_n_s4b=0ULL,g_macro_n_s4c=0ULL;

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
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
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
LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7){
f7_res_t res={0u,0u,0u,0u,0u};
if(d7==g_pp_dw7_p0)res.wit=g_pp_w7_p0;else if(d7==g_pp_dw7_p1)res.wit=g_pp_w7_p1;else return res;
if(ds0_add(res.wit,d7)!=R42_T7_WT1)return res;
res.ok=1u;res.card=R42_F7_MIN_CARD;res.m_fix=0u;res.v_fix=0u;return res;}
LOCAL_NOINLINE state8_t v42_rnd_p1(state8_t s,u32 w,u32 k){
u32 a=s.w[0],b=s.w[1],c=s.w[2],d=s.w[3],e=s.w[4],f=s.w[5],g=s.w[6],h=s.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w,k);state8_t r={{a,b,c,d,e,f,g,h}};return r;}
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id,u32 fi){
u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id],d14_v=g_pp_d14_t8[fi];u32 db_b=((b01>>1u)<<21u)|((b01&1u)<<25u),d15_b=R42_DW15-db_b,d6_b=R42_DW6+db_b;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};state8_t Ls={{S6[0],S6[1],S6[2],S6[3],S6[4],S6[5],S6[6],S6[7]}},Rs=Ls;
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
sbad|=(ds0_add(WL[6],d6_b)+d14_v)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],WR[7]-WL[7])-R42_T7_WT1)&P1_FIBER_MASK;sbad|=(ds0_add(WL[15],d15_b)+d14_v)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
#undef L
#undef R
out_chk.ok=1u;return out_chk;}
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){
f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id],fi=sv.f14_idx,d14_v=g_pp_d14_t8[fi];g_p1_d13_id=d13_id;u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+d14_v);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 db_b=((sv.b01>>1u)<<21u)|((sv.b01&1u)<<25u),d15_b=R42_DW15-db_b,d6_b=R42_DW6+db_b;u32 w6_b=g_pp_wf_wit_t8[(fi<<2u)|sv.b01];u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,d14_v);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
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
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7);
if(!f7.ok)continue;
u32 w6=w6_b,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8]={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16]={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16]={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+d13_v,sv.w14+d14_v,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id,fi);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=SHA256_IV_0+a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;u32 dup=0u;
for(u32 di=0u;di<g_ncores;di++){
if(g_c_KEY[di]==key)dup=1u;
}
if(!dup){
u32 ci=g_ncores++;g_c_KEY[ci]=key;g_c_C7B[ci]=c7_base;{u64 _mb=onehot_u64_6b(ci&63u);if(dW7==g_pp_dw7_p1)g_p2_dw7s[ci>>6u]|=_mb;else g_p2_dw7s[ci>>6u]&=~_mb;}u32 _fv_k=0x415c0080u^((sv.b01&1u)<<24u)^(((sv.b01>>1u)&1u)<<20u);g_c_C6B[ci]=(c6_base+2u)-_fv_k+(a5&a4);g_c_CGIV[ci]=cg_iv;g_c_M54X[ci]=a5^a4;g_c_CH54B[ci]=~(S6[4]&S6[5]);g_c_CH54X[ci]=~S6[4];g_c_S6_0[ci]=S6[0];g_c_S6_1[ci]=S6[1];g_c_S6_2[ci]=S6[2];g_c_S6_3[ci]=S6[3];g_c_S6_4[ci]=S6[4];g_c_S6_5[ci]=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];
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
u32 best_d4=0u,best_t=0u,best_dwf=0u,best_sc=0u,best_d5=g_pp_img[1],bp0=0u,bp1=0u,p2=1u;
for(u32 k=0u;k<31u&&!best_t;k++,p2<<=1u){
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
{u32 ww0=0u,ww1=0u;{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp0)==best_t){ww0=cand;break;}s7=pp_xs32(s7);}}{u32 s7=0x510e527fu;for(u32 it=0u;it<4096u;it++){u32 cand=(it==0u)?0u:s7;if(ds0_add(cand,bp1)==best_t){ww1=cand;break;}s7=pp_xs32(s7);}}g_pp_w7_p0=ww0;g_pp_w7_p1=ww1;g_pp_w7_p2=0u;g_pp_w7_p3=0u;}}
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
{u32 w15_0=0x404440b0u;for(u32 fi=0u;fi<8u;fi++){u32 f6=(fi>>2u)&1u,f11=(fi>>1u)&1u,f9=fi&1u;u32 wx=(f6?0x22800000u:0u)^(f11?0x80000800u:0u)^(f9?0xa4000000u:0u);u32 wt=w15_0^wx,d14=0u-ds0_add(wt,g_pp_dw_m3),neg4=0u-d14;g_pp_d14_t8[fi]=d14;for(u32 bi=0u;bi<4u;bi++){u32 db=((bi>>1u)<<21u)|((bi&1u)<<25u),d6=g_pp_dw_front+db,sf=0xa54ff53au^(bi*0x9e3779b9u)^(fi*0x85ebca6bu),wff=0u;for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,d6)==neg4)wff=sf;}g_pp_wf_wit_t8[(fi<<2u)|bi]=wff;}}}g_pp_wf_wit=g_pp_wf_wit_t8[0u];g_pp_wf_wit_b1=g_pp_wf_wit_t8[1u];g_pp_wf_wit_b2=g_pp_wf_wit_t8[2u];g_pp_wf_wit_b3=g_pp_wf_wit_t8[3u];
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_17+(g_pp_w_m1+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;g_pp_d13[0]=g_pp_img[3];g_pp_d13[1]=g_pp_img[2];g_pp_d13[2]=g_pp_img[1];g_pp_d13[3]=g_pp_img[0];g_pp_d13_imj0[0]=g_pp_img[3];g_pp_d13_imj1[0]=g_pp_img[1];g_pp_d13_imj0[1]=g_pp_img[2];g_pp_d13_imj1[1]=g_pp_img[0];g_pp_d13_imj0[2]=g_pp_img[3];g_pp_d13_imj1[2]=g_pp_img[1];g_pp_d13_imj0[3]=g_pp_img[2];g_pp_d13_imj1[3]=g_pp_img[0];for(u32 di=0u;di<4u;di++){u32 t0=0u-g_pp_dw_m1,t5=0u-g_pp_d13[di],sr=0x6a09e667u^(di*0x9e3779b9u),wr=0u;for(u32 i=0u;i<65536u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t0&&ds1_add(sr,dk)==t5)wr=sr;}g_pp_w18[di]=wr;}for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;for(u32 j=0u;j<32u;j++){u32 mj=onehot_u32_p0(j),col=s0(mj);for(u32 r=0u;r<32u;r++)if(bit_u32_p0(col,r))g_pp_ht_ab[4096u+r]|=mj;}for(u32 fi=0u;fi<8u;fi++){u32 d14=g_pp_d14_t8[fi],bs=fi<<3u;g_pp_w14_t[bs+0u]=pp_find_w14_wit(d14,0u-g_pp_d13[0]-g_pp_d13_imj0[0]);g_pp_w14_t[bs+1u]=pp_find_w14_wit(d14,0u-g_pp_d13[0]-g_pp_d13_imj1[0]);g_pp_w14_t[bs+2u]=pp_find_w14_wit(d14,0u-g_pp_d13[1]-g_pp_d13_imj0[1]);g_pp_w14_t[bs+3u]=pp_find_w14_wit(d14,0u-g_pp_d13[2]-g_pp_d13_imj0[2]);g_pp_w14_t[bs+4u]=pp_find_w14_wit(d14,0u-g_pp_d13[3]-g_pp_d13_imj0[3]);g_pp_w14_t[bs+5u]=pp_find_w14_wit(d14,0u-g_pp_d13[3]-g_pp_d13_imj1[3]);g_pp_w14_t[bs+6u]=0u;g_pp_w14_t[bs+7u]=0u;}g_pp_d14_s0=g_pp_d14_t8[0u];g_pp_d14_s1=g_pp_d14_t8[1u];g_pp_d14_s2=g_pp_d14_t8[2u];g_pp_d14_s3=g_pp_d14_t8[3u];g_pp_d14_s4=g_pp_d14_t8[4u];g_pp_d14_s5=g_pp_d14_t8[5u];g_pp_d14_s6=g_pp_d14_t8[6u];g_pp_d14_s7=g_pp_d14_t8[7u];g_pp_w14_s00=g_pp_w14_t[0u];g_pp_w14_s01=g_pp_w14_t[1u];g_pp_w14_s02=g_pp_w14_t[2u];g_pp_w14_s03=g_pp_w14_t[3u];g_pp_w14_s04=g_pp_w14_t[4u];g_pp_w14_s05=g_pp_w14_t[5u];g_pp_w14_s10=g_pp_w14_t[8u];g_pp_w14_s11=g_pp_w14_t[9u];g_pp_w14_s12=g_pp_w14_t[10u];g_pp_w14_s13=g_pp_w14_t[11u];g_pp_w14_s14=g_pp_w14_t[12u];g_pp_w14_s15=g_pp_w14_t[13u];g_pp_w14_s20=g_pp_w14_t[16u];g_pp_w14_s21=g_pp_w14_t[17u];g_pp_w14_s22=g_pp_w14_t[18u];g_pp_w14_s23=g_pp_w14_t[19u];g_pp_w14_s24=g_pp_w14_t[20u];g_pp_w14_s25=g_pp_w14_t[21u];g_pp_w14_s30=g_pp_w14_t[24u];g_pp_w14_s31=g_pp_w14_t[25u];g_pp_w14_s32=g_pp_w14_t[26u];g_pp_w14_s33=g_pp_w14_t[27u];g_pp_w14_s34=g_pp_w14_t[28u];g_pp_w14_s35=g_pp_w14_t[29u];g_pp_w14_s40=g_pp_w14_t[32u];g_pp_w14_s41=g_pp_w14_t[33u];g_pp_w14_s42=g_pp_w14_t[34u];g_pp_w14_s43=g_pp_w14_t[35u];g_pp_w14_s44=g_pp_w14_t[36u];g_pp_w14_s45=g_pp_w14_t[37u];g_pp_w14_s50=g_pp_w14_t[40u];g_pp_w14_s51=g_pp_w14_t[41u];g_pp_w14_s52=g_pp_w14_t[42u];g_pp_w14_s53=g_pp_w14_t[43u];g_pp_w14_s54=g_pp_w14_t[44u];g_pp_w14_s55=g_pp_w14_t[45u];g_pp_w14_s60=g_pp_w14_t[48u];g_pp_w14_s61=g_pp_w14_t[49u];g_pp_w14_s62=g_pp_w14_t[50u];g_pp_w14_s63=g_pp_w14_t[51u];g_pp_w14_s64=g_pp_w14_t[52u];g_pp_w14_s65=g_pp_w14_t[53u];g_pp_w14_s70=g_pp_w14_t[56u];g_pp_w14_s71=g_pp_w14_t[57u];g_pp_w14_s72=g_pp_w14_t[58u];g_pp_w14_s73=g_pp_w14_t[59u];g_pp_w14_s74=g_pp_w14_t[60u];g_pp_w14_s75=g_pp_w14_t[61u];g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);}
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
g_f14_EL11_b=EL11_b;g_f14_ER11_b=ER11_b;g_f14_cw15=cw15;g_f14_cw16=cw16;u32 _w14_0=bool_mux8_u32(_fi,g_pp_w14_s00,g_pp_w14_s10,g_pp_w14_s20,g_pp_w14_s30,g_pp_w14_s40,g_pp_w14_s50,g_pp_w14_s60,g_pp_w14_s70),_w14_1=bool_mux8_u32(_fi,g_pp_w14_s01,g_pp_w14_s11,g_pp_w14_s21,g_pp_w14_s31,g_pp_w14_s41,g_pp_w14_s51,g_pp_w14_s61,g_pp_w14_s71),_w14_2=bool_mux8_u32(_fi,g_pp_w14_s02,g_pp_w14_s12,g_pp_w14_s22,g_pp_w14_s32,g_pp_w14_s42,g_pp_w14_s52,g_pp_w14_s62,g_pp_w14_s72),_w14_3=bool_mux8_u32(_fi,g_pp_w14_s03,g_pp_w14_s13,g_pp_w14_s23,g_pp_w14_s33,g_pp_w14_s43,g_pp_w14_s53,g_pp_w14_s63,g_pp_w14_s73),_w14_4=bool_mux8_u32(_fi,g_pp_w14_s04,g_pp_w14_s14,g_pp_w14_s24,g_pp_w14_s34,g_pp_w14_s44,g_pp_w14_s54,g_pp_w14_s64,g_pp_w14_s74),_w14_5=bool_mux8_u32(_fi,g_pp_w14_s05,g_pp_w14_s15,g_pp_w14_s25,g_pp_w14_s35,g_pp_w14_s45,g_pp_w14_s55,g_pp_w14_s65,g_pp_w14_s75);g_p1_d13_id=0u;g_f14_rhs14=_rhs14_base-g_pp_d13[0];dfs_f13_b0(0x30u,_w14_0);dfs_f13_b0(0x30u,_w14_1);g_p1_d13_id=1u;g_f14_rhs14=_rhs14_base-g_pp_d13[1];dfs_f13_b0(0x30u,_w14_2);g_p1_d13_id=2u;g_f14_rhs14=_rhs14_base-g_pp_d13[2];dfs_f13_b0(0x30u,_w14_3);g_p1_d13_id=3u;g_f14_rhs14=_rhs14_base-g_pp_d13[3];dfs_f13_b0(0x30u,_w14_4);dfs_f13_b0(0x30u,_w14_5);}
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
u32 b0=b01&1u,b1=(b01>>1u)&1u,g0=(cw15>>13u)&1u,g1=(cw15>>16u)&1u,g2=(cw15>>17u)&1u,g3=((cw15>>27u)^(cw15>>10u))&1u;
u32 sel=b0^g3,v5c=g1^(g2&(g1^(g0^1u))),f=b0&(b1^1u),valt=((g0^g2)^1u)|(g2&((g1&(f^1u))^1u));
return v5c^(sel&(v5c^valt));}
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
if(_bok00){u32 _cw15=_w150,_b0=(((_cw15>>12u)^(_cw15>>21u))&1u)^1u;g_p1_b01=sav|_b0;_cw15|=(_b0<<24u);u32 _cw16=w16^(_b0<<31u);
u32 _n=_W1_ADVEX(0u,(w16>>21u)&1u);dfs_L_b22(_n,_cw15,_cw16);}
if(_b01){u32 _cw15=(_w150^0x00200000u),_b0=(((_cw15>>12u)^(_cw15>>21u))&1u)^1u;g_p1_b01=sav|_b0;_cw15|=(_b0<<24u);u32 _cw16=w16^(_b0<<31u);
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
{g_p1_f14_idx=(g_p1_f6<<2u)|2u|(g_p1_s9^1u);u32 cw15=w15^0x24000800u,u15=(cw15>>11u)&1u;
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
{g_p1_f6=1u;u32 _w150=_w15b^0x22800000u;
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
g_p1_b01=0u;g_p1_f14_idx=0u;g_p1_f6=0u;g_p1_s9=0u;bool_eval_outer_r42();dfs_L_b0(P1_CS_INIT_V3,0x404440b0u,0xcc770e99u);}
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
/* Exact width-matched Dadda popcnt319: FA=310, HA=2, XOR=0, EXACT_GATES=1554 (310*5 + 2*2). */
LOCAL_INLINE u32 bool_popcnt319_dadda(u64 v0,u64 v1,u64 v2,u64 v3,u64 v4){
u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5,s6,c6,s7,c7;
u32 s8,c8,s9,c9,s10,c10,s11,c11,s12,c12,s13,c13,s14,c14,s15,c15;
u32 s16,c16,s17,c17,s18,c18,s19,c19,s20,c20,s21,c21,s22,c22,s23,c23;
u32 s24,c24,s25,c25,s26,c26,s27,c27,s28,c28,s29,c29,s30,c30,s31,c31;
u32 s32,c32,s33,c33,s34,c34,s35,c35,s36,c36,s37,c37,s38,c38,s39,c39;
u32 s40,c40,s41,c41,s42,c42,s43,c43,s44,c44,s45,c45,s46,c46,s47,c47;
u32 s48,c48,s49,c49,s50,c50,s51,c51,s52,c52,s53,c53,s54,c54,s55,c55;
u32 s56,c56,s57,c57,s58,c58,s59,c59,s60,c60,s61,c61,s62,c62,s63,c63;
u32 s64,c64,s65,c65,s66,c66,s67,c67,s68,c68,s69,c69,s70,c70,s71,c71;
u32 s72,c72,s73,c73,s74,c74,s75,c75,s76,c76,s77,c77,s78,c78,s79,c79;
u32 s80,c80,s81,c81,s82,c82,s83,c83,s84,c84,s85,c85,s86,c86,s87,c87;
u32 s88,c88,s89,c89,s90,c90,s91,c91,s92,c92,s93,c93,s94,c94,s95,c95;
u32 s96,c96,s97,c97,s98,c98,s99,c99,s100,c100,s101,c101,s102,c102,s103,c103;
u32 s104,c104,s105,c105,s106,c106,s107,c107,s108,c108,s109,c109,s110,c110,s111,c111;
u32 s112,c112,s113,c113,s114,c114,s115,c115,s116,c116,s117,c117,s118,c118,s119,c119;
u32 s120,c120,s121,c121,s122,c122,s123,c123,s124,c124,s125,c125,s126,c126,s127,c127;
u32 s128,c128,s129,c129,s130,c130,s131,c131,s132,c132,s133,c133,s134,c134,s135,c135;
u32 s136,c136,s137,c137,s138,c138,s139,c139,s140,c140,s141,c141,s142,c142,s143,c143;
u32 s144,c144,s145,c145,s146,c146,s147,c147,s148,c148,s149,c149,s150,c150,s151,c151;
u32 s152,c152,s153,c153,s154,c154,s155,c155,s156,c156,s157,c157,s158,c158,s159,c159;
u32 s160,c160,s161,c161,s162,c162,s163,c163,s164,c164,s165,c165,s166,c166,s167,c167;
u32 s168,c168,s169,c169,s170,c170,s171,c171,s172,c172,s173,c173,s174,c174,s175,c175;
u32 s176,c176,s177,c177,s178,c178,s179,c179,s180,c180,s181,c181,s182,c182,s183,c183;
u32 s184,c184,s185,c185,s186,c186,s187,c187,s188,c188,s189,c189,s190,c190,s191,c191;
u32 s192,c192,s193,c193,s194,c194,s195,c195,s196,c196,s197,c197,s198,c198,s199,c199;
u32 s200,c200,s201,c201,s202,c202,s203,c203,s204,c204,s205,c205,s206,c206,s207,c207;
u32 s208,c208,s209,c209,s210,c210,s211,c211,s212,c212,s213,c213,s214,c214,s215,c215;
u32 s216,c216,s217,c217,s218,c218,s219,c219,s220,c220,s221,c221,s222,c222,s223,c223;
u32 s224,c224,s225,c225,s226,c226,s227,c227,s228,c228,s229,c229,s230,c230,s231,c231;
u32 s232,c232,s233,c233,s234,c234,s235,c235,s236,c236,s237,c237,s238,c238,s239,c239;
u32 s240,c240,s241,c241,s242,c242,s243,c243,s244,c244,s245,c245,s246,c246,s247,c247;
u32 s248,c248,s249,c249,s250,c250,s251,c251,s252,c252,s253,c253,s254,c254,s255,c255;
u32 s256,c256,s257,c257,s258,c258,s259,c259,s260,c260,s261,c261,s262,c262,s263,c263;
u32 s264,c264,s265,c265,s266,c266,s267,c267,s268,c268,s269,c269,s270,c270,s271,c271;
u32 s272,c272,s273,c273,s274,c274,s275,c275,s276,c276,s277,c277,s278,c278,s279,c279;
u32 s280,c280,s281,c281,s282,c282,s283,c283,s284,c284,s285,c285,s286,c286,s287,c287;
u32 s288,c288,s289,c289,s290,c290,s291,c291,s292,c292,s293,c293,s294,c294,s295,c295;
u32 s296,c296,s297,c297,s298,c298,s299,c299,s300,c300,s301,c301,s302,c302,s303,c303;
u32 s304,c304,s305,c305,s306,c306,s307,c307,s308,c308,s309,c309,hs0,hc0,hs1,hc1;
_D_FA(((v0>>0u)&1u),((v0>>1u)&1u),((v0>>2u)&1u),s0,c0);_D_FA(((v0>>3u)&1u),((v0>>4u)&1u),((v0>>5u)&1u),s1,c1);_D_FA(((v0>>6u)&1u),((v0>>7u)&1u),((v0>>8u)&1u),s2,c2);_D_FA(((v0>>9u)&1u),((v0>>10u)&1u),((v0>>11u)&1u),s3,c3);
_D_FA(((v0>>12u)&1u),((v0>>13u)&1u),((v0>>14u)&1u),s4,c4);_D_FA(((v0>>15u)&1u),((v0>>16u)&1u),((v0>>17u)&1u),s5,c5);_D_FA(((v0>>18u)&1u),((v0>>19u)&1u),((v0>>20u)&1u),s6,c6);_D_FA(((v0>>21u)&1u),((v0>>22u)&1u),((v0>>23u)&1u),s7,c7);
_D_FA(((v0>>24u)&1u),((v0>>25u)&1u),((v0>>26u)&1u),s8,c8);_D_FA(((v0>>27u)&1u),((v0>>28u)&1u),((v0>>29u)&1u),s9,c9);_D_FA(((v0>>30u)&1u),((v0>>31u)&1u),((v0>>32u)&1u),s10,c10);_D_FA(((v0>>33u)&1u),((v0>>34u)&1u),((v0>>35u)&1u),s11,c11);
_D_FA(((v0>>36u)&1u),((v0>>37u)&1u),((v0>>38u)&1u),s12,c12);_D_FA(((v0>>39u)&1u),((v0>>40u)&1u),((v0>>41u)&1u),s13,c13);_D_FA(((v0>>42u)&1u),((v0>>43u)&1u),((v0>>44u)&1u),s14,c14);_D_FA(((v0>>45u)&1u),((v0>>46u)&1u),((v0>>47u)&1u),s15,c15);
_D_FA(((v0>>48u)&1u),((v0>>49u)&1u),((v0>>50u)&1u),s16,c16);_D_FA(((v0>>51u)&1u),((v0>>52u)&1u),((v0>>53u)&1u),s17,c17);_D_FA(((v0>>54u)&1u),((v0>>55u)&1u),((v0>>56u)&1u),s18,c18);_D_FA(((v0>>57u)&1u),((v0>>58u)&1u),((v0>>59u)&1u),s19,c19);
_D_FA(((v0>>60u)&1u),((v0>>61u)&1u),((v0>>62u)&1u),s20,c20);_D_FA(((v0>>63u)&1u),((v1>>0u)&1u),((v1>>1u)&1u),s21,c21);_D_FA(((v1>>2u)&1u),((v1>>3u)&1u),((v1>>4u)&1u),s22,c22);_D_FA(((v1>>5u)&1u),((v1>>6u)&1u),((v1>>7u)&1u),s23,c23);
_D_FA(((v1>>8u)&1u),((v1>>9u)&1u),((v1>>10u)&1u),s24,c24);_D_FA(((v1>>11u)&1u),((v1>>12u)&1u),((v1>>13u)&1u),s25,c25);_D_FA(((v1>>14u)&1u),((v1>>15u)&1u),((v1>>16u)&1u),s26,c26);_D_FA(((v1>>17u)&1u),((v1>>18u)&1u),((v1>>19u)&1u),s27,c27);
_D_FA(((v1>>20u)&1u),((v1>>21u)&1u),((v1>>22u)&1u),s28,c28);_D_FA(((v1>>23u)&1u),((v1>>24u)&1u),((v1>>25u)&1u),s29,c29);_D_FA(((v1>>26u)&1u),((v1>>27u)&1u),((v1>>28u)&1u),s30,c30);_D_FA(((v1>>29u)&1u),((v1>>30u)&1u),((v1>>31u)&1u),s31,c31);
_D_FA(((v1>>32u)&1u),((v1>>33u)&1u),((v1>>34u)&1u),s32,c32);_D_FA(((v1>>35u)&1u),((v1>>36u)&1u),((v1>>37u)&1u),s33,c33);_D_FA(((v1>>38u)&1u),((v1>>39u)&1u),((v1>>40u)&1u),s34,c34);_D_FA(((v1>>41u)&1u),((v1>>42u)&1u),((v1>>43u)&1u),s35,c35);
_D_FA(((v1>>44u)&1u),((v1>>45u)&1u),((v1>>46u)&1u),s36,c36);_D_FA(((v1>>47u)&1u),((v1>>48u)&1u),((v1>>49u)&1u),s37,c37);_D_FA(((v1>>50u)&1u),((v1>>51u)&1u),((v1>>52u)&1u),s38,c38);_D_FA(((v1>>53u)&1u),((v1>>54u)&1u),((v1>>55u)&1u),s39,c39);
_D_FA(((v1>>56u)&1u),((v1>>57u)&1u),((v1>>58u)&1u),s40,c40);_D_FA(((v1>>59u)&1u),((v1>>60u)&1u),((v1>>61u)&1u),s41,c41);_D_FA(((v1>>62u)&1u),((v1>>63u)&1u),((v2>>0u)&1u),s42,c42);_D_FA(((v2>>1u)&1u),((v2>>2u)&1u),((v2>>3u)&1u),s43,c43);
_D_FA(((v2>>4u)&1u),((v2>>5u)&1u),((v2>>6u)&1u),s44,c44);_D_FA(((v2>>7u)&1u),((v2>>8u)&1u),((v2>>9u)&1u),s45,c45);_D_FA(((v2>>10u)&1u),((v2>>11u)&1u),((v2>>12u)&1u),s46,c46);_D_FA(((v2>>13u)&1u),((v2>>14u)&1u),((v2>>15u)&1u),s47,c47);
_D_FA(((v2>>16u)&1u),((v2>>17u)&1u),((v2>>18u)&1u),s48,c48);_D_FA(((v2>>19u)&1u),((v2>>20u)&1u),((v2>>21u)&1u),s49,c49);_D_FA(((v2>>22u)&1u),((v2>>23u)&1u),((v2>>24u)&1u),s50,c50);_D_FA(((v2>>25u)&1u),((v2>>26u)&1u),((v2>>27u)&1u),s51,c51);
_D_FA(((v2>>28u)&1u),((v2>>29u)&1u),((v2>>30u)&1u),s52,c52);_D_FA(((v2>>31u)&1u),((v2>>32u)&1u),((v2>>33u)&1u),s53,c53);_D_FA(((v2>>34u)&1u),((v2>>35u)&1u),((v2>>36u)&1u),s54,c54);_D_FA(((v2>>37u)&1u),((v2>>38u)&1u),((v2>>39u)&1u),s55,c55);
_D_FA(((v2>>40u)&1u),((v2>>41u)&1u),((v2>>42u)&1u),s56,c56);_D_FA(((v2>>43u)&1u),((v2>>44u)&1u),((v2>>45u)&1u),s57,c57);_D_FA(((v2>>46u)&1u),((v2>>47u)&1u),((v2>>48u)&1u),s58,c58);_D_FA(((v2>>49u)&1u),((v2>>50u)&1u),((v2>>51u)&1u),s59,c59);
_D_FA(((v2>>52u)&1u),((v2>>53u)&1u),((v2>>54u)&1u),s60,c60);_D_FA(((v2>>55u)&1u),((v2>>56u)&1u),((v2>>57u)&1u),s61,c61);_D_FA(((v2>>58u)&1u),((v2>>59u)&1u),((v2>>60u)&1u),s62,c62);_D_FA(((v2>>61u)&1u),((v2>>62u)&1u),((v2>>63u)&1u),s63,c63);
_D_FA(((v3>>0u)&1u),((v3>>1u)&1u),((v3>>2u)&1u),s64,c64);_D_FA(((v3>>3u)&1u),((v3>>4u)&1u),((v3>>5u)&1u),s65,c65);_D_FA(((v3>>6u)&1u),((v3>>7u)&1u),((v3>>8u)&1u),s66,c66);_D_FA(((v3>>9u)&1u),((v3>>10u)&1u),((v3>>11u)&1u),s67,c67);
_D_FA(((v3>>12u)&1u),((v3>>13u)&1u),((v3>>14u)&1u),s68,c68);_D_FA(((v3>>15u)&1u),((v3>>16u)&1u),((v3>>17u)&1u),s69,c69);_D_FA(((v3>>18u)&1u),((v3>>19u)&1u),((v3>>20u)&1u),s70,c70);_D_FA(((v3>>21u)&1u),((v3>>22u)&1u),((v3>>23u)&1u),s71,c71);
_D_FA(((v3>>24u)&1u),((v3>>25u)&1u),((v3>>26u)&1u),s72,c72);_D_FA(((v3>>27u)&1u),((v3>>28u)&1u),((v3>>29u)&1u),s73,c73);_D_FA(((v3>>30u)&1u),((v3>>31u)&1u),((v3>>32u)&1u),s74,c74);_D_FA(((v3>>33u)&1u),((v3>>34u)&1u),((v3>>35u)&1u),s75,c75);
_D_FA(((v3>>36u)&1u),((v3>>37u)&1u),((v3>>38u)&1u),s76,c76);_D_FA(((v3>>39u)&1u),((v3>>40u)&1u),((v3>>41u)&1u),s77,c77);_D_FA(((v3>>42u)&1u),((v3>>43u)&1u),((v3>>44u)&1u),s78,c78);_D_FA(((v3>>45u)&1u),((v3>>46u)&1u),((v3>>47u)&1u),s79,c79);
_D_FA(((v3>>48u)&1u),((v3>>49u)&1u),((v3>>50u)&1u),s80,c80);_D_FA(((v3>>51u)&1u),((v3>>52u)&1u),((v3>>53u)&1u),s81,c81);_D_FA(((v3>>54u)&1u),((v3>>55u)&1u),((v3>>56u)&1u),s82,c82);_D_FA(((v3>>57u)&1u),((v3>>58u)&1u),((v3>>59u)&1u),s83,c83);
_D_FA(((v3>>60u)&1u),((v3>>61u)&1u),((v3>>62u)&1u),s84,c84);_D_FA(((v3>>63u)&1u),((v4>>0u)&1u),((v4>>1u)&1u),s85,c85);_D_FA(((v4>>2u)&1u),((v4>>3u)&1u),((v4>>4u)&1u),s86,c86);_D_FA(((v4>>5u)&1u),((v4>>6u)&1u),((v4>>7u)&1u),s87,c87);
_D_FA(((v4>>8u)&1u),((v4>>9u)&1u),((v4>>10u)&1u),s88,c88);_D_FA(((v4>>11u)&1u),((v4>>12u)&1u),((v4>>13u)&1u),s89,c89);_D_FA(((v4>>14u)&1u),((v4>>15u)&1u),((v4>>16u)&1u),s90,c90);_D_FA(((v4>>17u)&1u),((v4>>18u)&1u),((v4>>19u)&1u),s91,c91);
_D_FA(((v4>>20u)&1u),((v4>>21u)&1u),((v4>>22u)&1u),s92,c92);_D_FA(((v4>>23u)&1u),((v4>>24u)&1u),((v4>>25u)&1u),s93,c93);_D_FA(((v4>>26u)&1u),((v4>>27u)&1u),((v4>>28u)&1u),s94,c94);_D_FA(((v4>>29u)&1u),((v4>>30u)&1u),((v4>>31u)&1u),s95,c95);
_D_FA(((v4>>32u)&1u),((v4>>33u)&1u),((v4>>34u)&1u),s96,c96);_D_FA(((v4>>35u)&1u),((v4>>36u)&1u),((v4>>37u)&1u),s97,c97);_D_FA(((v4>>38u)&1u),((v4>>39u)&1u),((v4>>40u)&1u),s98,c98);_D_FA(((v4>>41u)&1u),((v4>>42u)&1u),((v4>>43u)&1u),s99,c99);
_D_FA(((v4>>44u)&1u),((v4>>45u)&1u),((v4>>46u)&1u),s100,c100);_D_FA(((v4>>47u)&1u),((v4>>48u)&1u),((v4>>49u)&1u),s101,c101);_D_FA(((v4>>50u)&1u),((v4>>51u)&1u),((v4>>52u)&1u),s102,c102);_D_FA(((v4>>53u)&1u),((v4>>54u)&1u),((v4>>55u)&1u),s103,c103);
_D_FA(((v4>>56u)&1u),((v4>>57u)&1u),((v4>>58u)&1u),s104,c104);_D_FA(((v4>>59u)&1u),((v4>>60u)&1u),((v4>>61u)&1u),s105,c105);_D_FA(((v4>>62u)&1u),s0,s1,s106,c106);_D_FA(s2,s3,s4,s107,c107);
_D_FA(s5,s6,s7,s108,c108);_D_FA(s8,s9,s10,s109,c109);_D_FA(s11,s12,s13,s110,c110);_D_FA(s14,s15,s16,s111,c111);
_D_FA(s17,s18,s19,s112,c112);_D_FA(s20,s21,s22,s113,c113);_D_FA(s23,s24,s25,s114,c114);_D_FA(s26,s27,s28,s115,c115);
_D_FA(s29,s30,s31,s116,c116);_D_FA(s32,s33,s34,s117,c117);_D_FA(s35,s36,s37,s118,c118);_D_FA(s38,s39,s40,s119,c119);
_D_FA(s41,s42,s43,s120,c120);_D_FA(s44,s45,s46,s121,c121);_D_FA(s47,s48,s49,s122,c122);_D_FA(s50,s51,s52,s123,c123);
_D_FA(s53,s54,s55,s124,c124);_D_FA(s56,s57,s58,s125,c125);_D_FA(s59,s60,s61,s126,c126);_D_FA(s62,s63,s64,s127,c127);
_D_FA(s65,s66,s67,s128,c128);_D_FA(s68,s69,s70,s129,c129);_D_FA(s71,s72,s73,s130,c130);_D_FA(s74,s75,s76,s131,c131);
_D_FA(s77,s78,s79,s132,c132);_D_FA(s80,s81,s82,s133,c133);_D_FA(s83,s84,s85,s134,c134);_D_FA(s86,s87,s88,s135,c135);
_D_FA(s89,s90,s91,s136,c136);_D_FA(s92,s93,s94,s137,c137);_D_FA(s95,s96,s97,s138,c138);_D_FA(s98,s99,s100,s139,c139);
_D_FA(s101,s102,s103,s140,c140);_D_FA(s104,s105,s106,s141,c141);_D_FA(s107,s108,s109,s142,c142);_D_FA(s110,s111,s112,s143,c143);
_D_FA(s113,s114,s115,s144,c144);_D_FA(s116,s117,s118,s145,c145);_D_FA(s119,s120,s121,s146,c146);_D_FA(s122,s123,s124,s147,c147);
_D_FA(s125,s126,s127,s148,c148);_D_FA(s128,s129,s130,s149,c149);_D_FA(s131,s132,s133,s150,c150);_D_FA(s134,s135,s136,s151,c151);
_D_FA(s137,s138,s139,s152,c152);_D_FA(s140,s141,s142,s153,c153);_D_FA(s143,s144,s145,s154,c154);_D_FA(s146,s147,s148,s155,c155);
_D_FA(s149,s150,s151,s156,c156);_D_FA(s152,s153,s154,s157,c157);_D_FA(s155,s156,s157,s158,c158);_D_FA(c0,c1,c2,s159,c159);
_D_FA(c3,c4,c5,s160,c160);_D_FA(c6,c7,c8,s161,c161);_D_FA(c9,c10,c11,s162,c162);_D_FA(c12,c13,c14,s163,c163);
_D_FA(c15,c16,c17,s164,c164);_D_FA(c18,c19,c20,s165,c165);_D_FA(c21,c22,c23,s166,c166);_D_FA(c24,c25,c26,s167,c167);
_D_FA(c27,c28,c29,s168,c168);_D_FA(c30,c31,c32,s169,c169);_D_FA(c33,c34,c35,s170,c170);_D_FA(c36,c37,c38,s171,c171);
_D_FA(c39,c40,c41,s172,c172);_D_FA(c42,c43,c44,s173,c173);_D_FA(c45,c46,c47,s174,c174);_D_FA(c48,c49,c50,s175,c175);
_D_FA(c51,c52,c53,s176,c176);_D_FA(c54,c55,c56,s177,c177);_D_FA(c57,c58,c59,s178,c178);_D_FA(c60,c61,c62,s179,c179);
_D_FA(c63,c64,c65,s180,c180);_D_FA(c66,c67,c68,s181,c181);_D_FA(c69,c70,c71,s182,c182);_D_FA(c72,c73,c74,s183,c183);
_D_FA(c75,c76,c77,s184,c184);_D_FA(c78,c79,c80,s185,c185);_D_FA(c81,c82,c83,s186,c186);_D_FA(c84,c85,c86,s187,c187);
_D_FA(c87,c88,c89,s188,c188);_D_FA(c90,c91,c92,s189,c189);_D_FA(c93,c94,c95,s190,c190);_D_FA(c96,c97,c98,s191,c191);
_D_FA(c99,c100,c101,s192,c192);_D_FA(c102,c103,c104,s193,c193);_D_FA(c105,c106,c107,s194,c194);_D_FA(c108,c109,c110,s195,c195);
_D_FA(c111,c112,c113,s196,c196);_D_FA(c114,c115,c116,s197,c197);_D_FA(c117,c118,c119,s198,c198);_D_FA(c120,c121,c122,s199,c199);
_D_FA(c123,c124,c125,s200,c200);_D_FA(c126,c127,c128,s201,c201);_D_FA(c129,c130,c131,s202,c202);_D_FA(c132,c133,c134,s203,c203);
_D_FA(c135,c136,c137,s204,c204);_D_FA(c138,c139,c140,s205,c205);_D_FA(c141,c142,c143,s206,c206);_D_FA(c144,c145,c146,s207,c207);
_D_FA(c147,c148,c149,s208,c208);_D_FA(c150,c151,c152,s209,c209);_D_FA(c153,c154,c155,s210,c210);_D_FA(c156,c157,c158,s211,c211);
_D_FA(s159,s160,s161,s212,c212);_D_FA(s162,s163,s164,s213,c213);_D_FA(s165,s166,s167,s214,c214);_D_FA(s168,s169,s170,s215,c215);
_D_FA(s171,s172,s173,s216,c216);_D_FA(s174,s175,s176,s217,c217);_D_FA(s177,s178,s179,s218,c218);_D_FA(s180,s181,s182,s219,c219);
_D_FA(s183,s184,s185,s220,c220);_D_FA(s186,s187,s188,s221,c221);_D_FA(s189,s190,s191,s222,c222);_D_FA(s192,s193,s194,s223,c223);
_D_FA(s195,s196,s197,s224,c224);_D_FA(s198,s199,s200,s225,c225);_D_FA(s201,s202,s203,s226,c226);_D_FA(s204,s205,s206,s227,c227);
_D_FA(s207,s208,s209,s228,c228);_D_FA(s210,s211,s212,s229,c229);_D_FA(s213,s214,s215,s230,c230);_D_FA(s216,s217,s218,s231,c231);
_D_FA(s219,s220,s221,s232,c232);_D_FA(s222,s223,s224,s233,c233);_D_FA(s225,s226,s227,s234,c234);_D_FA(s228,s229,s230,s235,c235);
_D_FA(s231,s232,s233,s236,c236);_D_FA(s234,s235,s236,s237,c237);_D_FA(c159,c160,c161,s238,c238);_D_FA(c162,c163,c164,s239,c239);
_D_FA(c165,c166,c167,s240,c240);_D_FA(c168,c169,c170,s241,c241);_D_FA(c171,c172,c173,s242,c242);_D_FA(c174,c175,c176,s243,c243);
_D_FA(c177,c178,c179,s244,c244);_D_FA(c180,c181,c182,s245,c245);_D_FA(c183,c184,c185,s246,c246);_D_FA(c186,c187,c188,s247,c247);
_D_FA(c189,c190,c191,s248,c248);_D_FA(c192,c193,c194,s249,c249);_D_FA(c195,c196,c197,s250,c250);_D_FA(c198,c199,c200,s251,c251);
_D_FA(c201,c202,c203,s252,c252);_D_FA(c204,c205,c206,s253,c253);_D_FA(c207,c208,c209,s254,c254);_D_FA(c210,c211,c212,s255,c255);
_D_FA(c213,c214,c215,s256,c256);_D_FA(c216,c217,c218,s257,c257);_D_FA(c219,c220,c221,s258,c258);_D_FA(c222,c223,c224,s259,c259);
_D_FA(c225,c226,c227,s260,c260);_D_FA(c228,c229,c230,s261,c261);_D_FA(c231,c232,c233,s262,c262);_D_FA(c234,c235,c236,s263,c263);
_D_FA(c237,s238,s239,s264,c264);_D_FA(s240,s241,s242,s265,c265);_D_FA(s243,s244,s245,s266,c266);_D_FA(s246,s247,s248,s267,c267);
_D_FA(s249,s250,s251,s268,c268);_D_FA(s252,s253,s254,s269,c269);_D_FA(s255,s256,s257,s270,c270);_D_FA(s258,s259,s260,s271,c271);
_D_FA(s261,s262,s263,s272,c272);_D_FA(s264,s265,s266,s273,c273);_D_FA(s267,s268,s269,s274,c274);_D_FA(s270,s271,s272,s275,c275);
_D_FA(s273,s274,s275,s276,c276);_D_FA(c238,c239,c240,s277,c277);_D_FA(c241,c242,c243,s278,c278);_D_FA(c244,c245,c246,s279,c279);
_D_FA(c247,c248,c249,s280,c280);_D_FA(c250,c251,c252,s281,c281);_D_FA(c253,c254,c255,s282,c282);_D_FA(c256,c257,c258,s283,c283);
_D_FA(c259,c260,c261,s284,c284);_D_FA(c262,c263,c264,s285,c285);_D_FA(c265,c266,c267,s286,c286);_D_FA(c268,c269,c270,s287,c287);
_D_FA(c271,c272,c273,s288,c288);_D_FA(c274,c275,c276,s289,c289);_D_FA(s277,s278,s279,s290,c290);_D_FA(s280,s281,s282,s291,c291);
_D_FA(s283,s284,s285,s292,c292);_D_FA(s286,s287,s288,s293,c293);_D_FA(s289,s290,s291,s294,c294);_D_FA(s292,s293,s294,s295,c295);
_D_FA(c277,c278,c279,s296,c296);_D_FA(c280,c281,c282,s297,c297);_D_FA(c283,c284,c285,s298,c298);_D_FA(c286,c287,c288,s299,c299);
_D_FA(c289,c290,c291,s300,c300);_D_FA(c292,c293,c294,s301,c301);_D_FA(c295,s296,s297,s302,c302);_D_FA(s298,s299,s300,s303,c303);
_D_FA(s301,s302,s303,s304,c304);_D_FA(c296,c297,c298,s305,c305);_D_FA(c299,c300,c301,s306,c306);_D_FA(c302,c303,c304,s307,c307);
_D_FA(s305,s306,s307,s308,c308);_D_FA(c305,c306,c307,s309,c309);_D_HA(c308,s309,hs0,hc0);_D_HA(c309,hc0,hs1,hc1);
return ((s158)<<0u)|((s237)<<1u)|((s276)<<2u)|((s295)<<3u)|((s304)<<4u)|((s308)<<5u)|((hs0)<<6u)|((hs1)<<7u)|((hc1)<<8u);}
#undef _D_HA

LOCAL_INLINE u32 bool_add_u9_cmp_s1(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x7ffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S1_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s2a(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x3ffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S2A_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s2b(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x1ffffffffffULL;*acc=v;return(u32)(v<R42_CAP_S2B_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s3(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x7fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S3_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4a1(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x3fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4A1_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4a2(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x1fffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4A2_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4b(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x7ffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4B_MACRO);}
LOCAL_INLINE u32 bool_add_u9_cmp_s4c(u64*acc,u32 cnt){
u64 v=(*acc+(u64)cnt)&0x3ffffffffULL;*acc=v;return(u32)(v<R42_CAP_S4C_MACRO);}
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

/* Pure-SSA struct-return 9-stage w_prev=0 carry-eliminated F_6: S0_v4=86g, S1_v4=69g, S2a_v6=52g, S2b_v6=49g, S3_v5=75g, S4a1_v5=93g, S4a2_v5=46g, S4b_v5=95g, S4c_v4=178g. */
typedef struct{u32 p,sc,wl,m4,n4;}s0r_t;
typedef struct{u32 p,cs,w5;}s1r_t;
typedef struct{u32 p,cs,v,q;}s2ar_t;
typedef struct{u32 p,cs,w10;}s2br_t;
typedef struct{u32 p,cs,w12;}s3r_t;
typedef struct{u32 p,cs,w15;}s41r_t;
typedef struct{u32 p,cs;}s42r_t;
LOCAL_INLINE s0r_t bool_f6_s0_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e){
u32 sg_lo=(a42&0xfu)+(cg&0xfu),sc4=(sg_lo>>4u)&1u,s4b=((a42>>4u)^(cg>>4u)^sc4)&1u;
u32 mj=mx&a3,m4b=(mj>>4u)&1u,nc_lo=(ncb^(cx&sg_lo))&0xfu,n4b=((ncb>>4u)^((cx>>4u)&s4b))&1u;
u32 w_lo=(c6e&0xfu)+(nb42&0xfu)+(mj&0xfu)+nc_lo;
s0r_t r={(((c6e>>4u)^(nb42>>4u)^m4b^n4b^(w_lo>>4u))^1u)&1u,sc4,w_lo,m4b,n4b};return r;}
LOCAL_INLINE s1r_t bool_f6_s1_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 sg_c4,u32 w_lo,u32 mj4,u32 nc4){
u32 sg=((a42>>4u)&0xfu)+((cg>>4u)&0xfu)+sg_c4;
u32 mj=mj4|((((mx>>5u)&(a3>>5u))&0x7u)<<1u),nc=nc4|((((ncb>>5u)^((cx>>5u)&(sg>>1u)))&0x7u)<<1u);
u32 w=((c6e>>4u)&0xfu)+((nb42>>4u)&0xfu)+mj+nc+((w_lo>>4u)&0x3u);
s1r_t r={((w>>3u)^1u)&1u,((sg>>4u)&1u)|(((w>>4u)&3u)<<1u),(w>>1u)&1u};return r;}
LOCAL_INLINE s2ar_t bool_f6_s2a_v6(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs1,u32 w5,u32 b1){
u32 sg=((a42>>8u)&3u)+((cg>>8u)&3u)+(cs1&1u);
u32 mj=((mx>>8u)&(a3>>8u))&3u,nc=((ncb>>8u)^((cx>>8u)&sg))&3u;
u32 w=((c6e>>8u)&3u)+((nb42>>8u)&3u)+mj+nc+((cs1>>1u)&3u),v=w&1u,q=(w>>1u)&1u,nt=(w5^q^b1)^1u;
s2ar_t r={(((w5^1u)|v)&(q^(v&(q^nt))))&1u,(sg>>2u)|((w>>2u)<<1u),v,q};return r;}
LOCAL_INLINE s2br_t bool_f6_s2b_v6(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32 f11){
u32 sg=((a42>>10u)&3u)+((cg>>10u)&3u)+(cs&1u);
u32 mj=((mx>>10u)&(a3>>10u))&3u,nc=((ncb>>10u)^((cx>>10u)&sg))&3u;
u32 w=((c6e>>10u)&3u)+((nb42>>10u)&3u)+mj+nc+(cs>>1u);
s2br_t r={((w5^(w>>1u)^f11)^1u)&1u,(sg>>2u)|((w>>2u)<<1u),w&1u};return r;}
LOCAL_INLINE s3r_t bool_f6_s3_v5(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 v,u32 q,u32 b0,u32 f6){
u32 sg=((a42>>12u)&7u)+((cg>>12u)&7u)+(cs&1u);
u32 mj=((mx>>12u)&(a3>>12u))&7u,nc=((ncb>>12u)^((cx>>12u)&sg))&7u;
u32 w=((c6e>>12u)&7u)+((nb42>>12u)&7u)+mj+nc+(cs>>1u);
s3r_t r={(((w>>2u)^1u)&((v^1u)|((w>>1u)^q^b0^f6)))&1u,(sg>>3u)|((w>>3u)<<1u),w&1u};return r;}
LOCAL_INLINE s41r_t bool_f6_s4a1_v5(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5){
u32 sg=((a42>>15u)&0xfu)+((cg>>15u)&0xfu)+(cs&1u);
u32 mj=((mx>>15u)&(a3>>15u))&0xfu,nc=((ncb>>15u)^((cx>>15u)&sg))&0xfu;
u32 w=((c6e>>15u)&0xfu)+((nb42>>15u)&0xfu)+mj+nc+(cs>>1u),w15b=w&1u;
s41r_t r={(u32)(((w&8u)|(w5&(w15b^1u)))==0u),(sg>>4u)|((w>>4u)<<1u),w15b};return r;}
LOCAL_INLINE s42r_t bool_f6_s4a2_v5(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs){
u32 sg=((a42>>19u)&3u)+((cg>>19u)&3u)+(cs&1u);
u32 mj=((mx>>19u)&(a3>>19u))&3u,nc=((ncb>>19u)^((cx>>19u)&sg))&3u;
u32 w=((c6e>>19u)&3u)+((nb42>>19u)&3u)+mj+nc+(cs>>1u);
s42r_t r={(u32)((w&3u)==0u),(sg>>2u)|((w>>2u)<<1u)};return r;}
LOCAL_INLINE s42r_t bool_f6_s4b_v5(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w12,u32 f6){
u32 sg=((a42>>21u)&0xfu)+((cg>>21u)&0xfu)+(cs&1u);
u32 mj=((mx>>21u)&(a3>>21u))&0xfu,nc=((ncb>>21u)^((cx>>21u)&sg))&0xfu;
u32 w=((c6e>>21u)&0xfu)+((nb42>>21u)&0xfu)+mj+nc+(cs>>1u);
s42r_t r={(u32)(((w&0xau)|((w12^(w>>2u)^f6)&1u))==0u),(sg>>4u)|((w>>4u)<<1u)};return r;}
LOCAL_INLINE u32 bool_f6_s4c_v4(u32 a3,u32 nb42,u32 a42,u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 cs,u32 w5,u32 w10,u32 w15b,u32 b1,u32 f6,u32 f11,u32 f9){
u32 sg=(a42>>25u)+(cg>>25u)+(cs&1u);
u32 mj=(mx>>25u)&(a3>>25u),nc=(ncb>>25u)^((cx>>25u)&sg);
u32 w=(c6e>>25u)+(nb42>>25u)+mj+nc+(cs>>1u);
u32 xf96=f9^f6,xf116=f11^f6;
u32 bad=(w>>5u)|(w5^(w>>1u)^1u^f9)|(w10^w^1u^f6)|(w10^(w>>4u)^1u^xf96)|((w>>2u)^(w>>4u)^(w>>6u)^1u^xf116)|((w15b^1u)&((w>>6u)^b1^1u));
return(bad^1u)&1u;}
static u32 g_d_a3=0u,g_d_nb42=0u,g_d_a42=0u;
LOCAL_INLINE u32 bool_f6_s4bc_body(u32 cg,u32 mx,u32 ncb,u32 cx,u32 c6e,u32 fl){
const s42r_t r4b=bool_f6_s4b_v5(g_d_a3,g_d_nb42,g_d_a42,cg,mx,ncb,cx,c6e,fl&7u,(fl>>10u)&1u,(fl>>7u)&1u);
if(!r4b.p||!((fl>>11u)&1u))return 0u;
return 1u|(bool_f6_s4c_v4(g_d_a3,g_d_nb42,g_d_a42,cg,mx,ncb,cx,c6e,r4b.cs,(fl>>3u)&1u,(fl>>4u)&1u,(fl>>5u)&1u,(fl>>6u)&1u,(fl>>7u)&1u,(fl>>8u)&1u,(fl>>9u)&1u)<<1u);}
#define _D4BC(n) LOCAL_NOINLINE u32 f4bc_##n(u32 g,u32 m,u32 b,u32 x,u32 e,u32 f){return bool_f6_s4bc_body(g,m,b,x,e,f);}
#define _D4BC10(p) _D4BC(p##0)_D4BC(p##1)_D4BC(p##2)_D4BC(p##3)_D4BC(p##4)_D4BC(p##5)_D4BC(p##6)_D4BC(p##7)_D4BC(p##8)_D4BC(p##9)
_D4BC10(00)_D4BC10(01)_D4BC10(02)_D4BC10(03)_D4BC10(04)_D4BC10(05)_D4BC10(06)_D4BC10(07)_D4BC10(08)_D4BC10(09)_D4BC10(10)_D4BC10(11)_D4BC10(12)_D4BC10(13)_D4BC10(14)_D4BC10(15)
#undef _D4BC10
#undef _D4BC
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
  u32 sgn_c=bit_u64_const(g_p2_dw7s[ci>>6u],ci&63u);
  u32 dw7_core=sgn_c?g_pp_dw7_p1:g_pp_dw7_p0;
  u32 db_c=(b1_c<<21u)|(b0_c<<25u),d15_c=R42_DW15-db_c,d6_c=R42_DW6+db_c;
  if(ds0_add(w6p,d6_c)!=(0u-d14_c))return 0u;
  if(ds0_add(w7p,dw7_core)!=R42_T7_WT1)return 0u;
  ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+dw7_core;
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
    u32 w7p=g_c_C7B[ci]-a42,sgn=bit_u64_const(g_p2_dw7s[ci>>6u],ci&63u),dw7=sgn?g_pp_dw7_p1:g_pp_dw7_p0;
    if(ds0_add(w7p,dw7)==R42_T7_WT1&&g_macro_n_w7p<R42_CAP_W7P_MACRO){
      g_macro_n_w7p++;
      u32 a3=bool_add_const32_k(a42,SHA256_IV_0),sg_f=a42+g_c_CGIV[ci],maj_f=g_c_M54X[ci]&a3;
      u32 ch_f=(~g_c_CH54B[ci])^(g_c_CH54X[ci]&sg_f);
      u32 bf_w=(u32)g_c_B01[ci],b0_w=bf_w&1u,b1_w=(bf_w>>1u)&1u,fi_w=bf_w>>2u,d14_w=g_pp_d14_t8[fi_w];
      u32 fv_w=0x415c0080u^(b0_w<<24u)^(b1_w<<20u);
      u32 w6p=(g_c_C6B[ci]-2u+fv_w)-b42+maj_f-ch_f,d6_w=R42_DW6+((b1_w<<21u)|(b0_w<<25u));
      if(ds0_add(w6p,d6_w)==(0u-d14_w)&&g_macro_n_f67<R42_CAP_F67_MACRO){
        g_macro_n_f67++;
        state8_t cv1;cv1.w[0]=a3;cv1.w[1]=b42+SHA256_IV_1;cv1.w[2]=c42+SHA256_IV_2;cv1.w[3]=d42+SHA256_IV_3;
        cv1.w[4]=e42+SHA256_IV_4;cv1.w[5]=f42+SHA256_IV_5;cv1.w[6]=g42+SHA256_IV_6;cv1.w[7]=h42+SHA256_IV_7;
        b0.w[15]=w15;if(confirm_candidate_r42(b0,cv1,ci))return 1u;}}}return 0u;}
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
#define _B0(x) ((u32)((x)&1ULL))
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
#define _STG(i,s,n) {if(_B##s(_lv)){const u32 _c6e=g_c_C6B[i],_cg=g_c_CGIV[i],_mx=g_c_M54X[i],_chb=g_c_CH54B[i],_chx=g_c_CH54X[i];const s0r_t _r0=bool_f6_s0_v4(a3,nb42,a42,_cg,_mx,_chb,_chx,_c6e);if(_r0.p){_p0|=_M##s;const s1r_t _r1=bool_f6_s1_v4(a3,nb42,a42,_cg,_mx,_chb,_chx,_c6e,_r0.sc,_r0.wl,_r0.m4,_r0.n4);if(_r1.p&&so2a){_p1|=_M##s;const u32 _b1=_B##s(_b1m);const s2ar_t _r2a=bool_f6_s2a_v6(a3,nb42,a42,_cg,_mx,_chb,_chx,_c6e,_r1.cs,_r1.w5,_b1);if(_r2a.p&&so2b){n2b_loc=(n2b_loc+1u)&0x1ffu;const u32 _f11=_B##s(_f11m);const s2br_t _r2b=bool_f6_s2b_v6(a3,nb42,a42,_cg,_mx,_chb,_chx,_c6e,_r2a.cs,_r1.w5,_f11);if(_r2b.p&&so3){n3_loc=(n3_loc+1u)&0x1ffu;const u32 _b0=_B##s(_b0m),_f6=_B##s(_f6m);const s3r_t _r3=bool_f6_s3_v5(a3,nb42,a42,_cg,_mx,_chb,_chx,_c6e,_r2b.cs,_r2a.v,_r2a.q,_b0,_f6);if(_r3.p&&so4a1){n4a1_loc=(n4a1_loc+1u)&0x1ffu;const s41r_t _r41=bool_f6_s4a1_v5(a3,nb42,a42,_cg,_mx,_chb,_chx,_c6e,_r3.cs,_r1.w5);if(_r41.p&&so4a2){n4a2_loc=(n4a2_loc+1u)&0x1ffu;const s42r_t _r42=bool_f6_s4a2_v5(a3,nb42,a42,_cg,_mx,_chb,_chx,_c6e,_r41.cs);if(_r42.p&&so4b){n4b_loc=(n4b_loc+1u)&0x1ffu;const u32 _f9=_B##s(_f9m),_rbc=f4bc_##n(_cg,_mx,_chb,_chx,_c6e,_r42.cs|(_r1.w5<<3u)|(_r2b.w10<<4u)|(_r41.w15<<5u)|(_b1<<6u)|(_f6<<7u)|(_f11<<8u)|(_f9<<9u)|(_r3.w12<<10u)|(so4c<<11u));if(_rbc){n4c_loc=(n4c_loc+1u)&0x1ffu;if((_rbc>>1u)&&wo){_ht|=_M##s;}}}}}}}}}}}
    if(g_macro_s1_open){
      g_d_a3=a3;g_d_nb42=nb42;g_d_a42=a42;
      u64 p0_0=0ULL,p0_1=0ULL,p0_2=0ULL,p0_3=0ULL,p0_4=0ULL,p1_0=0ULL,p1_1=0ULL,p1_2=0ULL,p1_3=0ULL,p1_4=0ULL;
      u64 hit_0=0ULL,hit_1=0ULL,hit_2=0ULL,hit_3=0ULL,hit_4=0ULL;
      u32 n2b_loc=0u,n3_loc=0u,n4a1_loc=0u,n4a2_loc=0u,n4b_loc=0u,n4c_loc=0u;
      u32 so2a=g_macro_s2a_open,so2b=g_macro_s2b_open,so3=g_macro_s3_open,so4a1=g_macro_s4a1_open,so4a2=g_macro_s4a2_open,so4b=g_macro_s4b_open,so4c=g_macro_s4c_open,wo=g_macro_w7_open;
      {const u64 _lv=g_p2_live[0],_b0m=g_p2_b0[0],_b1m=g_p2_b1[0],_f6m=g_p2_f6[0],_f11m=g_p2_f11[0],_f9m=g_p2_f9[0];u64 _p0=0ULL,_p1=0ULL,_ht=0ULL;
        _STG(0u,0,000)_STG(1u,1,000)_STG(2u,2,001)_STG(3u,3,001)_STG(4u,4,002)_STG(5u,5,002)_STG(6u,6,003)_STG(7u,7,003)_STG(8u,8,004)_STG(9u,9,004)_STG(10u,10,005)_STG(11u,11,005)_STG(12u,12,006)_STG(13u,13,006)_STG(14u,14,007)_STG(15u,15,007)
        _STG(16u,16,008)_STG(17u,17,008)_STG(18u,18,009)_STG(19u,19,009)_STG(20u,20,010)_STG(21u,21,010)_STG(22u,22,011)_STG(23u,23,011)_STG(24u,24,012)_STG(25u,25,012)_STG(26u,26,013)_STG(27u,27,013)_STG(28u,28,014)_STG(29u,29,014)_STG(30u,30,015)_STG(31u,31,015)
        _STG(32u,32,016)_STG(33u,33,016)_STG(34u,34,017)_STG(35u,35,017)_STG(36u,36,018)_STG(37u,37,018)_STG(38u,38,019)_STG(39u,39,019)_STG(40u,40,020)_STG(41u,41,020)_STG(42u,42,021)_STG(43u,43,021)_STG(44u,44,022)_STG(45u,45,022)_STG(46u,46,023)_STG(47u,47,023)
        _STG(48u,48,024)_STG(49u,49,024)_STG(50u,50,025)_STG(51u,51,025)_STG(52u,52,026)_STG(53u,53,026)_STG(54u,54,027)_STG(55u,55,027)_STG(56u,56,028)_STG(57u,57,028)_STG(58u,58,029)_STG(59u,59,029)_STG(60u,60,030)_STG(61u,61,030)_STG(62u,62,031)_STG(63u,63,031)
        p0_0=_p0;p1_0=_p1;hit_0=_ht;}
      {const u64 _lv=g_p2_live[1],_b0m=g_p2_b0[1],_b1m=g_p2_b1[1],_f6m=g_p2_f6[1],_f11m=g_p2_f11[1],_f9m=g_p2_f9[1];u64 _p0=0ULL,_p1=0ULL,_ht=0ULL;
        _STG(64u,0,032)_STG(65u,1,032)_STG(66u,2,033)_STG(67u,3,033)_STG(68u,4,034)_STG(69u,5,034)_STG(70u,6,035)_STG(71u,7,035)_STG(72u,8,036)_STG(73u,9,036)_STG(74u,10,037)_STG(75u,11,037)_STG(76u,12,038)_STG(77u,13,038)_STG(78u,14,039)_STG(79u,15,039)
        _STG(80u,16,040)_STG(81u,17,040)_STG(82u,18,041)_STG(83u,19,041)_STG(84u,20,042)_STG(85u,21,042)_STG(86u,22,043)_STG(87u,23,043)_STG(88u,24,044)_STG(89u,25,044)_STG(90u,26,045)_STG(91u,27,045)_STG(92u,28,046)_STG(93u,29,046)_STG(94u,30,047)_STG(95u,31,047)
        _STG(96u,32,048)_STG(97u,33,048)_STG(98u,34,049)_STG(99u,35,049)_STG(100u,36,050)_STG(101u,37,050)_STG(102u,38,051)_STG(103u,39,051)_STG(104u,40,052)_STG(105u,41,052)_STG(106u,42,053)_STG(107u,43,053)_STG(108u,44,054)_STG(109u,45,054)_STG(110u,46,055)_STG(111u,47,055)
        _STG(112u,48,056)_STG(113u,49,056)_STG(114u,50,057)_STG(115u,51,057)_STG(116u,52,058)_STG(117u,53,058)_STG(118u,54,059)_STG(119u,55,059)_STG(120u,56,060)_STG(121u,57,060)_STG(122u,58,061)_STG(123u,59,061)_STG(124u,60,062)_STG(125u,61,062)_STG(126u,62,063)_STG(127u,63,063)
        p0_1=_p0;p1_1=_p1;hit_1=_ht;}
      {const u64 _lv=g_p2_live[2],_b0m=g_p2_b0[2],_b1m=g_p2_b1[2],_f6m=g_p2_f6[2],_f11m=g_p2_f11[2],_f9m=g_p2_f9[2];u64 _p0=0ULL,_p1=0ULL,_ht=0ULL;
        _STG(128u,0,064)_STG(129u,1,064)_STG(130u,2,065)_STG(131u,3,065)_STG(132u,4,066)_STG(133u,5,066)_STG(134u,6,067)_STG(135u,7,067)_STG(136u,8,068)_STG(137u,9,068)_STG(138u,10,069)_STG(139u,11,069)_STG(140u,12,070)_STG(141u,13,070)_STG(142u,14,071)_STG(143u,15,071)
        _STG(144u,16,072)_STG(145u,17,072)_STG(146u,18,073)_STG(147u,19,073)_STG(148u,20,074)_STG(149u,21,074)_STG(150u,22,075)_STG(151u,23,075)_STG(152u,24,076)_STG(153u,25,076)_STG(154u,26,077)_STG(155u,27,077)_STG(156u,28,078)_STG(157u,29,078)_STG(158u,30,079)_STG(159u,31,079)
        _STG(160u,32,080)_STG(161u,33,080)_STG(162u,34,081)_STG(163u,35,081)_STG(164u,36,082)_STG(165u,37,082)_STG(166u,38,083)_STG(167u,39,083)_STG(168u,40,084)_STG(169u,41,084)_STG(170u,42,085)_STG(171u,43,085)_STG(172u,44,086)_STG(173u,45,086)_STG(174u,46,087)_STG(175u,47,087)
        _STG(176u,48,088)_STG(177u,49,088)_STG(178u,50,089)_STG(179u,51,089)_STG(180u,52,090)_STG(181u,53,090)_STG(182u,54,091)_STG(183u,55,091)_STG(184u,56,092)_STG(185u,57,092)_STG(186u,58,093)_STG(187u,59,093)_STG(188u,60,094)_STG(189u,61,094)_STG(190u,62,095)_STG(191u,63,095)
        p0_2=_p0;p1_2=_p1;hit_2=_ht;}
      {const u64 _lv=g_p2_live[3],_b0m=g_p2_b0[3],_b1m=g_p2_b1[3],_f6m=g_p2_f6[3],_f11m=g_p2_f11[3],_f9m=g_p2_f9[3];u64 _p0=0ULL,_p1=0ULL,_ht=0ULL;
        _STG(192u,0,096)_STG(193u,1,096)_STG(194u,2,097)_STG(195u,3,097)_STG(196u,4,098)_STG(197u,5,098)_STG(198u,6,099)_STG(199u,7,099)_STG(200u,8,100)_STG(201u,9,100)_STG(202u,10,101)_STG(203u,11,101)_STG(204u,12,102)_STG(205u,13,102)_STG(206u,14,103)_STG(207u,15,103)
        _STG(208u,16,104)_STG(209u,17,104)_STG(210u,18,105)_STG(211u,19,105)_STG(212u,20,106)_STG(213u,21,106)_STG(214u,22,107)_STG(215u,23,107)_STG(216u,24,108)_STG(217u,25,108)_STG(218u,26,109)_STG(219u,27,109)_STG(220u,28,110)_STG(221u,29,110)_STG(222u,30,111)_STG(223u,31,111)
        _STG(224u,32,112)_STG(225u,33,112)_STG(226u,34,113)_STG(227u,35,113)_STG(228u,36,114)_STG(229u,37,114)_STG(230u,38,115)_STG(231u,39,115)_STG(232u,40,116)_STG(233u,41,116)_STG(234u,42,117)_STG(235u,43,117)_STG(236u,44,118)_STG(237u,45,118)_STG(238u,46,119)_STG(239u,47,119)
        _STG(240u,48,120)_STG(241u,49,120)_STG(242u,50,121)_STG(243u,51,121)_STG(244u,52,122)_STG(245u,53,122)_STG(246u,54,123)_STG(247u,55,123)_STG(248u,56,124)_STG(249u,57,124)_STG(250u,58,125)_STG(251u,59,125)_STG(252u,60,126)_STG(253u,61,126)_STG(254u,62,127)_STG(255u,63,127)
        p0_3=_p0;p1_3=_p1;hit_3=_ht;}
      {const u64 _lv=g_p2_live[4],_b0m=g_p2_b0[4],_b1m=g_p2_b1[4],_f6m=g_p2_f6[4],_f11m=g_p2_f11[4],_f9m=g_p2_f9[4];u64 _p0=0ULL,_p1=0ULL,_ht=0ULL;
        _STG(256u,0,128)_STG(257u,1,128)_STG(258u,2,129)_STG(259u,3,129)_STG(260u,4,130)_STG(261u,5,130)_STG(262u,6,131)_STG(263u,7,131)_STG(264u,8,132)_STG(265u,9,132)_STG(266u,10,133)_STG(267u,11,133)_STG(268u,12,134)_STG(269u,13,134)_STG(270u,14,135)_STG(271u,15,135)
        _STG(272u,16,136)_STG(273u,17,136)_STG(274u,18,137)_STG(275u,19,137)_STG(276u,20,138)_STG(277u,21,138)_STG(278u,22,139)_STG(279u,23,139)_STG(280u,24,140)_STG(281u,25,140)_STG(282u,26,141)_STG(283u,27,141)_STG(284u,28,142)_STG(285u,29,142)_STG(286u,30,143)_STG(287u,31,143)
        _STG(288u,32,144)_STG(289u,33,144)_STG(290u,34,145)_STG(291u,35,145)_STG(292u,36,146)_STG(293u,37,146)_STG(294u,38,147)_STG(295u,39,147)_STG(296u,40,148)_STG(297u,41,148)_STG(298u,42,149)_STG(299u,43,149)_STG(300u,44,150)_STG(301u,45,150)_STG(302u,46,151)_STG(303u,47,151)
        _STG(304u,48,152)_STG(305u,49,152)_STG(306u,50,153)_STG(307u,51,153)_STG(308u,52,154)_STG(309u,53,154)_STG(310u,54,155)_STG(311u,55,155)_STG(312u,56,156)_STG(313u,57,156)_STG(314u,58,157)_STG(315u,59,157)_STG(316u,60,158)_STG(317u,61,158)_STG(318u,62,159)
        p0_4=_p0;p1_4=_p1;hit_4=_ht;}
      g_macro_s1_open&=bool_add_u9_cmp_s1(&g_macro_n_s1,bool_popcnt319_dadda(p0_0,p0_1,p0_2,p0_3,p0_4));
      g_macro_s2a_open&=bool_add_u9_cmp_s2a(&g_macro_n_s2a,bool_popcnt319_dadda(p1_0,p1_1,p1_2,p1_3,p1_4));
      g_macro_s2b_open&=bool_add_u9_cmp_s2b(&g_macro_n_s2b,n2b_loc);
      g_macro_s3_open&=bool_add_u9_cmp_s3(&g_macro_n_s3,n3_loc);
      g_macro_s4a1_open&=bool_add_u9_cmp_s4a1(&g_macro_n_s4a1,n4a1_loc);
      g_macro_s4a2_open&=bool_add_u9_cmp_s4a2(&g_macro_n_s4a2,n4a2_loc);
      g_macro_s4b_open&=bool_add_u9_cmp_s4b(&g_macro_n_s4b,n4b_loc);
      g_macro_s4c_open&=bool_add_u9_cmp_s4c(&g_macro_n_s4c,n4c_loc);
      if((hit_0|hit_1|hit_2|hit_3|hit_4)!=0ULL&&g_macro_w7_open){
        u32 e42=d+t1_41;
        if(hit_0){u64 m=hit_0;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,sh))return 1u;}while(m&&g_macro_w7_open);}
        if(hit_1&&g_macro_w7_open){u64 m=hit_1;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,64u+sh))return 1u;}while(m&&g_macro_w7_open);}
        if(hit_2&&g_macro_w7_open){u64 m=hit_2;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,128u+sh))return 1u;}while(m&&g_macro_w7_open);}
        if(hit_3&&g_macro_w7_open){u64 m=hit_3;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,192u+sh))return 1u;}while(m&&g_macro_w7_open);}
        if(hit_4&&g_macro_w7_open){u64 m=hit_4;do{u32 sh=bool_ctz64(m);m&=m-1ULL;if(check_w7_hit_r42(b0,w15,a42,a,b,c,e42,e,f,g,256u+sh))return 1u;}while(m&&g_macro_w7_open);}}
    }
#undef _STG
    w15_cur=bool_inc32(w15_cur);a16_cur=bool_inc32(a16_cur);e16_cur=bool_inc32(e16_cur);cvi=bool_inc16(cvi);
  }while(!bool_eq16_0(cvi));
  return 0u;}
LOCAL_NOINLINE u32 phase2_online_r42(void){
const u64 lim_hi=R42_G_MACRO_HI,lim_lo=R42_G_MACRO_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
turboshake128_block_1344();g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;
g_p2_live[0]=0ULL;g_p2_live[1]=0ULL;g_p2_live[2]=0ULL;g_p2_live[3]=0ULL;g_p2_live[4]=0ULL;g_p2_b0[0]=0ULL;g_p2_b0[1]=0ULL;g_p2_b0[2]=0ULL;g_p2_b0[3]=0ULL;g_p2_b0[4]=0ULL;g_p2_b1[0]=0ULL;g_p2_b1[1]=0ULL;g_p2_b1[2]=0ULL;g_p2_b1[3]=0ULL;g_p2_b1[4]=0ULL;g_p2_f6[0]=0ULL;g_p2_f6[1]=0ULL;g_p2_f6[2]=0ULL;g_p2_f6[3]=0ULL;g_p2_f6[4]=0ULL;g_p2_f11[0]=0ULL;g_p2_f11[1]=0ULL;g_p2_f11[2]=0ULL;g_p2_f11[3]=0ULL;g_p2_f11[4]=0ULL;g_p2_f9[0]=0ULL;g_p2_f9[1]=0ULL;g_p2_f9[2]=0ULL;g_p2_f9[3]=0ULL;g_p2_f9[4]=0ULL;
for(u32 ci=0u;ci<g_ncores;ci++){u32 bf=(u32)g_c_B01[ci],kw=ci>>6u,sh=ci&63u;u64 m=onehot_u64_6b(sh);g_p2_live[kw]|=m;if(bf&1u)g_p2_b0[kw]|=m;if(bf&2u)g_p2_b1[kw]|=m;if(bf&16u)g_p2_f6[kw]|=m;if(bf&8u)g_p2_f11[kw]|=m;if(bf&4u)g_p2_f9[kw]|=m;}
g_macro_n_w7=0u;g_macro_n_w7p=0u;g_macro_n_f67=0u;g_macro_n_w16=0u;g_macro_n_g1=0u;
g_macro_s1_open=1u;g_macro_s2a_open=1u;g_macro_s2b_open=1u;g_macro_s3_open=1u;g_macro_s4a1_open=1u;g_macro_s4a2_open=1u;g_macro_s4b_open=1u;g_macro_s4c_open=1u;g_macro_w7_open=1u;
g_macro_n_s1=0ULL;g_macro_n_s2a=0ULL;g_macro_n_s2b=0ULL;g_macro_n_s3=0ULL;g_macro_n_s4a1=0ULL;g_macro_n_s4a2=0ULL;g_macro_n_s4b=0ULL;g_macro_n_s4c=0ULL;
for(u32 kw=0u;kw<R42_K_MACRO;kw++){if(!g_macro_s1_open)break;if(run_window_r42())return 1u;}
lo++;if(lo==0ULL)hi++;}return 0u;}
LOCAL_NOINLINE u32 p0_design_cal_census_r42(void){
  u32 acc=g_pp_A_top^g_pp_E_top,st=g_pp_dk^0x9e3779b9u,br=0u;
  do{u32 u=0u,b0=br&1u,b1=(br>>1u)&1u,f9=(br>>2u)&1u,f11=(br>>3u)&1u,f6=(br>>4u)&1u;
    do{st^=st<<13u;st^=st>>17u;st^=st<<5u;u32 su=st+u,au=acc^u,sa=st^acc;
      const s0r_t r0=bool_f6_s0_v4(st,acc,su,au,st,acc,u,sa);
      const s1r_t r1=bool_f6_s1_v4(st,acc,su,au,st,acc,u,sa,r0.sc,r0.wl,r0.m4,r0.n4);
      const s2ar_t r2a=bool_f6_s2a_v6(st,acc,su,au,st,acc,u,sa,r1.cs,r1.w5,b1);
      const s2br_t r2b=bool_f6_s2b_v6(st,acc,su,au,st,acc,u,sa,r2a.cs,r1.w5,f11);
      const s3r_t r3=bool_f6_s3_v5(st,acc,su,au,st,acc,u,sa,r2b.cs,r2a.v,r2a.q,b0,f6);
      const s41r_t r41=bool_f6_s4a1_v5(st,acc,su,au,st,acc,u,sa,r3.cs,r1.w5);
      const s42r_t r42=bool_f6_s4a2_v5(st,acc,su,au,st,acc,u,sa,r41.cs);
      const s42r_t r4b=bool_f6_s4b_v5(st,acc,su,au,st,acc,u,sa,r42.cs,r3.w12,f6);
      const u32 p4c=bool_f6_s4c_v4(st,acc,su,au,st,acc,u,sa,r4b.cs,r1.w5,r2b.w10,r41.w15,b1,f6,f11,f9);
      acc+=(r0.p&r1.p&r2a.p&r2b.p&r3.p&r41.p&r42.p&r4b.p&p4c);u++;}while(u<33024u);
    br++;}while(br<32u);
  u32 arm=0u;do{u32 ci=0u;do{u32 h1=0u;do{u32 h0=0u;do{
    st^=st<<13u;st^=st>>17u;st^=st<<5u;
    u32 aL=g_pp_A_top+ci+arm,bL=st,cL=h1,dL=h0,eL=g_pp_E_top,fL=st^ci,gL=h1^h0,hL=acc;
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
  u32 gi=0u;do{u32 m=255u+(gi&63u),c1=R42_CAP_W7_MACRO+gi,c2=R42_CAP_F67_MACRO+gi;
    acc+=(u32)((m<=R42_MAX_CORES)&(c2<c1));gi++;}while(gi<4096u);
  return (acc|1u);}
u32 r42_s7f_v4_pl11_m319_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_attack_params();if(!p0_design_cal_census_r42())return 0u;turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);g_ncores=0u;g_r42_found=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();}
```

#### Table 2.3C: Packed `g_c_*` / `g_pp_*` / `g_p2_*` Element -> Aligned 256-Bit-Word Mapping, Lane Select and Bit-Update Rows
*(All arrays below carry `__attribute__((aligned(32)))`, so each begins on a 32 B aligned 256-bit word; `ci < g_ncores <= 319` (`ci <= 318`), `fi in 0..7`, `b01 in 0..3`, so every word index is strictly in range. Each packed element access charges one aligned-word access at the `w256` cap of the array's word count PLUS one lane select (`pack_rd_u32 = 704`, `pack_rd_u64 = 608`, `pack_rd_u8 = 776`) or lane select + mask-merge (`pack_wr_u32 = 1216`, `pack_wr_u64 = 1120`, `pack_wr_u8 = 1288`). Bit-lane lowering: a variable bit read `(g_p2_x[ci>>6]>>(ci&63))&1` adds a 64:1 bit MUX2 tree (`63 * 3 = 189 g`), and a variable bit update `g_p2_x[ci>>6] |= (1ULL<<(ci&63))` adds a 6-bit one-hot decoder (`6 NOT + 4+8+16+32+64 AND2 = 130 g`) plus per-bit lane MUX2 (`64 * 3 = 192 g`), plus `63 g` in Phase 1 for `dW7==g_pp_dw7_p1`. Unrolled constant shifts in the 319 core stage blocks and constant-index loads/stores `g_p2_*[0..4]` are fixed wiring (`0 g`).)*
|Array(s)|Type / size|Aligned 256-bit words|Element -> (word, lane)|Index bound|Word-access rows|Lane gates (read / write)|
|---|---|---:|---|---|---|---|
|36 x `g_c_{C7B,C6B,CGIV,M54X,CH54B,CH54X,S6_0..7,WL_6..15,W16,WR_8..10,L17_0..7}`|`u32[320]`, 1,280 B|`40` (`ab=6`)|word `ci>>3`, lane `ci&7` (8 elements per aligned 256-bit word)|`ci<=318`|`p1_mem_r256_ab6`, `p1_mem_w256_ab6`, `p2_mem_r256_ab6`|`704` / `1216`|
|`g_c_KEY`|`u64[320]`, 2,560 B|`80` (`ab=7`)|word `ci>>2`, lane `ci&3` (4 elements per aligned 256-bit word)|`di,ci<=318`|`p1_mem_r256_ab7`, `p1_mem_w256_ab7`|`608` / `1120`|
|`g_c_B01`, `g_c_D13_ID`|`u8[320]`, 320 B|`10` (`ab=4`)|word `ci>>5`, lane `ci&31` (32 elements per aligned 256-bit word)|`ci<=318`|`p1_mem_w256_ab4`, `p2_mem_r256_ab4`|`776` / `1288`|
|`g_ext_stk_su`, `g_s3_stk_st`, `g_s3_stk_u`|`w256_u8_t[64]` (`u8 v+_pad[31]`, 2,048 B)|`64` (`ab=6`)|word `idx`, byte lane `0` (one element per aligned 256-bit word)|`idx<=63`|`p1_mem_r8_ab6`, `p1_mem_w8_ab6` (+ lane rows below)|`776` / `1288`|
|`g_s3_chd`, `g_s3_s0L_b`, `g_s3_s0R_b`|`w256_u8_t[16]` (`u8 v+_pad[31]`, 512 B)|`16` (`ab=4`)|word `idx`, byte lane `0` (one element per aligned 256-bit word)|`idx<=15`|`p1_mem_r8_ab4`, `p1_mem_w8_ab4` (+ lane rows below)|`776` / `1288`|
|`g_pp_wf_wit_t8`|`u32[32]`, 128 B|`4` (`ab=2`)|word `idx>>3`, lane `idx&7` (8 elements per aligned 256-bit word)|`idx<=31`|`p0_mem_w256_ab2`, `p1_mem_r256_ab2`|`704` / `1216`|
|`g_pp_w14_t`|`u32[64]`, 256 B|`8` (`ab=3`)|word `fi`, lane `0..7` (8 elements per aligned 256-bit word)|`fi<=7`|`p0_mem_w256_ab3` (literal copy to `g_pp_w14_s00..s75`)|`704` / `1216`|
|`g_pp_d14_t8`|`u32[8]`, 32 B|`1` (one fixed aligned word)|lane `fi` (8 elements per aligned 256-bit word)|`fi<=7`|none|`704` / `1216`|
|`g_p2_{live,b0,b1,dw7s,f6,f11,f9}`|`u64[8]`, 64 B|`2` (`ab=1`)|word `(ci>>6)>>2`, lane `(ci>>6)&3`, bit `ci&63`|`ci>>6<=4`|`p1_mem_r256_ab1`, `p1_mem_w256_ab1`, `p2_mem_r256_ab1`, `p2_mem_w256_ab1`|`608` / `1120` + bit `189` / `130+192`|

[LEDGER-CITE:p1_pack_lane_direct] p1_pack_lane_direct: gate-by-gate lowering below; per window total = 8861522591605863547759214720 and P1_G_WIN * 8861522591605863547759214720 = 746840610 * 8861522591605863547759214720 = 6618144937843704011585256054605779200 gates.
|Access (Phase 1)|Count per window|Gate expression|Gates per access|Gates per window|
|---|---:|---|---:|---:|
|`g_c_* u32 read @D8_s3_r8_f7_ver (4000x)`|`21455326269584461824000`|`7 MUX2 x 32 b x 3 g + 32 lane select`|`704`|`15104549693787461124096000`|
|`g_c_* u32 read @D8_s3_r8_f7_ver (16000x)`|`85821305078337847296000`|`7 MUX2 x 32 b x 3 g + 32 lane select`|`704`|`60418198775149844496384000`|
|`g_c_* u32 write @D8_s3_r8_f7_ver (3996x): old-lane select`|`21433870943314877362176`|`7 MUX2 x 32 b x 3 g + 32`|`704`|`15089445144093673662971904`|
|`g_c_* u32 write @D8_s3_r8_f7_ver (3996x): mask merge`|`21433870943314877362176`|`256 b x 2 g (AND/OR)`|`512`|`10974141922977217209434112`|
|`g_c_* u32 write @D8_s3_r8_f7_ver (3996x b): old-lane select`|`21433870943314877362176`|`7 MUX2 x 32 b x 3 g + 32`|`704`|`15089445144093673662971904`|
|`g_c_* u32 write @D8_s3_r8_f7_ver (3996x b): mask merge`|`21433870943314877362176`|`256 b x 2 g (AND/OR)`|`512`|`10974141922977217209434112`|
|`g_c_KEY u64 read @D8_s3_r8_f7_ver (320x)`|`1716426101566756945920`|`3 MUX2 x 64 b x 3 g + 32 lane select`|`608`|`1043587069752588223119360`|
|`g_c_KEY u64 read @D8_s3_r8_f7_ver (319x)`|`1711062269999360830464`|`3 MUX2 x 64 b x 3 g + 32 lane select`|`608`|`1040325860159611384922112`|
|`g_c_KEY u64 write @D8_s3_r8_f7_ver (128x): old-lane select`|`686570440626702778368`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`417434827901035289247744`|
|`g_c_KEY u64 write @D8_s3_r8_f7_ver (128x): mask merge`|`686570440626702778368`|`256 b x 2 g (AND/OR)`|`512`|`351524065600871822524416`|
|`g_c_KEY u64 write @D8_s3_r8_f7_ver (1x): old-lane select`|`5363831567396115456`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`3261209592976838197248`|
|`g_c_KEY u64 write @D8_s3_r8_f7_ver (1x): mask merge`|`5363831567396115456`|`256 b x 2 g (AND/OR)`|`512`|`2746281762506811113472`|
|`g_c_{B01,D13_ID} u8 write @D8_s3_r8_f7_ver (2x): old-lane select`|`10727663134792230912`|`31 MUX2 x 8 b x 3 g + 32`|`776`|`8324666592598771187712`|
|`g_c_{B01,D13_ID} u8 write @D8_s3_r8_f7_ver (2x): mask merge`|`10727663134792230912`|`256 b x 2 g (AND/OR)`|`512`|`5492563525013622226944`|
|`g_p2_dw7s u64[8] read @D8_s3_r8_f7_ver`|`5363831567396115456`|`3 MUX2 x 64 b x 3 g + 32 lane select`|`608`|`3261209592976838197248`|
|`g_p2_dw7s u64[8] write @D8_s3_r8_f7_ver: old-lane select`|`5363831567396115456`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`3261209592976838197248`|
|`g_p2_dw7s u64[8] write @D8_s3_r8_f7_ver: mask merge`|`5363831567396115456`|`256 b x 2 g (AND/OR)`|`512`|`2746281762506811113472`|
|`g_p2_dw7s bit update @D8_s3_r8_f7_ver: 6-bit 1-hot decoder`|`5363831567396115456`|`6 NOT + (4+8+16+32+64) AND2`|`130`|`697298103761495009280`|
|`g_p2_dw7s bit update @D8_s3_r8_f7_ver: lane bit MUX2`|`5363831567396115456`|`64 b x 3 g (MUX2)`|`192`|`1029855660940054167552`|
|`g_p2_dw7s bit update @D8_s3_r8_f7_ver: dW7==g_pp_dw7_p1 32b const cmp`|`5363831567396115456`|`31 AND2 + 32 NOT`|`63`|`337921388745955273728`|
|`g_pp_d14_t8[8] u32 lane select @close+ver`|`5898707206640306560`|`7 MUX2 x 32 b x 3 g + 32 (1 aligned word)`|`704`|`4152689873474775818240`|
|`g_pp_wf_wit_t8[32] u32 lane select @close`|`534875639244191104`|`7 MUX2 x 32 b x 3 g + 32`|`704`|`376552450027910537216`|
|`p1_mem_r8_ab6 g_ext_stk_su/g_s3_stk_st/g_s3_stk_u read lane select @D5+D6`|`2568352347115320617467904`|`31 MUX2 x 8 b x 3 g + 32 lane select`|`776`|`1993041421361488799155093504`|
|`p1_mem_w8_ab6 g_ext_stk_su/g_s3_stk_st/g_s3_stk_u write @D5+D6: old-lane select`|`5136705306573558466333584`|`31 MUX2 x 8 b x 3 g + 32`|`776`|`3986083317901081369874861184`|
|`p1_mem_w8_ab6 g_ext_stk_su/g_s3_stk_st/g_s3_stk_u write @D5+D6: mask merge`|`5136705306573558466333584`|`256 b x 2 g (AND/OR)`|`512`|`2629993116965661934762795008`|
|`p1_mem_r8_ab4 g_s3_chd/g_s3_s0L_b/g_s3_s0R_b read lane select @D8`|`85821305078337847296000`|`31 MUX2 x 8 b x 3 g + 32 lane select`|`776`|`66597332740790169501696000`|
|`p1_mem_w8_ab4 g_s3_chd/g_s3_s0L_b/g_s3_s0R_b write @D8: old-lane select`|`42910652539168923648000`|`31 MUX2 x 8 b x 3 g + 32`|`776`|`33298666370395084750848000`|
|`p1_mem_w8_ab4 g_s3_chd/g_s3_s0L_b/g_s3_s0R_b write @D8: mask merge`|`42910652539168923648000`|`256 b x 2 g (AND/OR)`|`512`|`21970254100054488907776000`|

[LEDGER-CITE:p2_pack_lane_direct] p2_pack_lane_direct: gate-by-gate lowering below; per macro total = 164894822380 and R42_G_MACRO * 164894822380 = 24676600000000000000000000 * 164894822380 = 4069043573942308000000000000000000000 gates.
|Access (Phase 2)|Count per macro|Gate expression|Gates per access|Gates per macro|
|---|---:|---|---:|---:|
|`g_c_* u32 read @A4b_w7_check`|`50500000`|`7 MUX2 x 32 b x 3 g + 32 lane select`|`704`|`35552000000`|
|`g_c_* u32 read @A4b_w7p_verify (5x)`|`41000000`|`7 MUX2 x 32 b x 3 g + 32 lane select`|`704`|`28864000000`|
|`g_c_* u32 read @A4c1_w16_match (9x)`|`68220000`|`7 MUX2 x 32 b x 3 g + 32 lane select`|`704`|`48026880000`|
|`g_c_* u32 read @A4c2_full_confirm (31x)`|`15872`|`7 MUX2 x 32 b x 3 g + 32 lane select`|`704`|`11173888`|
|`g_pp_d14_t8[8] u32 lane select @A4b_w7p_verify`|`8200000`|`7 MUX2 x 32 b x 3 g + 32 lane select (1 aligned word)`|`704`|`5772800000`|
|`g_pp_d14_t8[8] u32 lane select @A4c2_full_confirm`|`512`|`7 MUX2 x 32 b x 3 g + 32 lane select (1 aligned word)`|`704`|`360448`|
|`g_c_B01 u8 read @A1_macro_win_ctrl (319x)`|`319`|`31 MUX2 x 8 b x 3 g + 32 lane select`|`776`|`247544`|
|`g_c_B01 u8 read @A4b_w7p_verify`|`8200000`|`31 MUX2 x 8 b x 3 g + 32 lane select`|`776`|`6363200000`|
|`g_c_{B01,D13_ID} u8 read @A4c2_full_confirm (2x)`|`1024`|`31 MUX2 x 8 b x 3 g + 32 lane select`|`776`|`794624`|
|`g_p2_{live,b0,b1,f6,f11,f9} u64[8] read @A1_macro_win_ctrl (6*319)`|`1914`|`3 MUX2 x 64 b x 3 g + 32 lane select`|`608`|`1163712`|
|`g_p2_dw7s u64[8] read @A4b_w7_check`|`50500000`|`3 MUX2 x 64 b x 3 g + 32 lane select`|`608`|`30704000000`|
|`g_p2_dw7s u64[8] read @A4c2_full_confirm`|`512`|`3 MUX2 x 64 b x 3 g + 32 lane select`|`608`|`311296`|
|`g_p2_{live,b0,b1,f6,f11,f9} u64[8] write @A1 (6*319+30): old-lane select`|`1944`|`3 MUX2 x 64 b x 3 g + 32`|`608`|`1181952`|
|`g_p2_{live,b0,b1,f6,f11,f9} u64[8] write @A1 (6*319+30): mask merge`|`1944`|`256 b x 2 g (AND/OR)`|`512`|`995328`|
|`g_p2_dw7s variable bit read @A4b_w7_check (>>(ci&63u)&1)`|`50500000`|`63 MUX2 x 1 b x 3 g (64:1 bit tree on ci&63)`|`189`|`9544500000`|
|`g_p2_dw7s variable bit read @A4c2_full_confirm`|`512`|`63 MUX2 x 1 b x 3 g (64:1 bit tree on ci&63)`|`189`|`96768`|
|`dw7=sgn?g_pp_dw7_p1:g_pp_dw7_p0 const-pair select @A4b_w7_check`|`50500000`|`1 NOT (each bit is const, sgn or NOT sgn)`|`1`|`50500000`|
|`dw7_core=sgn_c?g_pp_dw7_p1:g_pp_dw7_p0 const-pair select @A4c2_full_confirm`|`512`|`1 NOT (each bit is const, sgn or NOT sgn)`|`1`|`512`|
|`g_p2_{live,b0,b1,f6,f11,f9} bit update @A1 (onehot_u64_6b, 6*319): 6-bit 1-hot decoder`|`1914`|`6 NOT + (4+8+16+32+64) AND2`|`130`|`248820`|
|`g_p2_{live,b0,b1,f6,f11,f9} bit update @A1 (6*319): lane bit MUX2`|`1914`|`64 b x 3 g (MUX2)`|`192`|`367488`|

#### Table 2.3D: Register-File Lowering of Phase-0 and `find_rch_exact` Stack-Local Arrays (Zero Alignment, Zero Lane Select)
*(Register file of `N` registers x `w` bits: READ is `(N-1)` MUX2 per bit (`3 g/bit`); WRITE is the index decoder plus `N x w x 3` load/hold MUX2 gates. Constant-0 initializers are constant-0 wires (`0 g`).)*

[LEDGER-CITE:p0_regfile_direct] p0_regfile_direct: gate-by-gate lowering below; Phase-0 total = 471225431574528 gates.
|Access (Phase 0)|Count|Gate expression|Gates per access|Gates|
|---|---:|---|---:|---:|
|`piv[32] read @pp_f14_exact_sat + pp_find_w14_wit`|`133247795200`|`31 MUX2 x 32 b x 3 g`|`2976`|`396545438515200`|
|`piv[32] write: per-register load/hold @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`32 reg x 32 b x 3 g`|`3072`|`19398219792384`|
|`piv[32] write: 5-bit index decoder @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`5 NOT + (4+8+16+32) AND2`|`65`|`410444103680`|
|`rhs[32] read @pp_f14_exact_sat + pp_find_w14_wit`|`66675802112`|`31 MUX2 x 8 b x 3 g`|`744`|`49606796771328`|
|`rhs[32] write: per-register load/hold @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`32 reg x 8 b x 3 g`|`768`|`4849554948096`|
|`rhs[32] write: 5-bit index decoder @pp_f14_exact_sat + pp_find_w14_wit`|`6314524672`|`5 NOT + (4+8+16+32) AND2`|`65`|`410444103680`|
|`t_vals/t_n0/t_n1/t_d5[16] read @preprocess_derive_attack_params`|`3147456`|`15 MUX2 x 32 b x 3 g`|`1440`|`4532336640`|
|`t_vals/t_n0/t_n1/t_d5[16] write: per-register load/hold @preprocess_derive_attack_params`|`640`|`16 reg x 32 b x 3 g`|`1536`|`983040`|
|`t_vals/t_n0/t_n1/t_d5[16] write: 4-bit index decoder @preprocess_derive_attack_params`|`640`|`4 NOT + (4+8+16) AND2`|`32`|`20480`|

[LEDGER-CITE:p1_rch_regfile_direct] p1_rch_regfile_direct: gate-by-gate lowering below; per window total = 6687420031672023849124608 and P1_G_WIN * 6687420031672023849124608 = 746840610 * 6687420031672023849124608 = 4994436855780153611414770204730880 gates.
|Access (`find_rch_exact`)|Count per window|Gate expression|Gates per access|Gates per window|
|---|---:|---|---:|---:|
|`dp/val/stk_s/stk_w[33] read @find_rch_exact D7a_rch_dp`|`21455326269584461824`|`32 MUX2 x 8 b x 3 g`|`768`|`16477690575040866680832`|
|`dp/val/stk_s/stk_w[33] read @find_rch_exact D7b_rch_dfs`|`1377163754928952643328`|`32 MUX2 x 8 b x 3 g`|`768`|`1057661763785435630075904`|
|`dp/val/stk_s/stk_w[33] write: load/hold @find_rch_exact D7a_rch_dp`|`21455326269584461824`|`33 reg x 8 b x 3 g`|`792`|`16992618405510893764608`|
|`dp/val/stk_s/stk_w[33] write: load/hold @find_rch_exact D7b_rch_dfs`|`1377163754928952643328`|`33 reg x 8 b x 3 g`|`792`|`1090713693903730493515776`|
|`dp/val/stk_s/stk_w[33] write: 6-bit decoder @find_rch_exact D7a_rch_dp`|`21455326269584461824`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`2124077300688861720576`|
|`dp/val/stk_s/stk_w[33] write: 6-bit decoder @find_rch_exact D7b_rch_dfs`|`1377163754928952643328`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`136339211737966311689472`|
|`stk_a[33] read @find_rch_exact D7b_rch_dfs`|`688581877464476321664`|`32 MUX2 x 32 b x 3 g`|`3072`|`2115323527570871260151808`|
|`stk_a[33] write: load/hold @find_rch_exact D7a_rch_dp`|`670478945924514432`|`33 reg x 32 b x 3 g`|`3168`|`2124077300688861720576`|
|`stk_a[33] write: load/hold @find_rch_exact D7b_rch_dfs`|`688581877464476321664`|`33 reg x 32 b x 3 g`|`3168`|`2181427387807460987031552`|
|`stk_a[33] write: 6-bit decoder @find_rch_exact D7a_rch_dp`|`670478945924514432`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`66377415646526928768`|
|`stk_a[33] write: 6-bit decoder @find_rch_exact D7b_rch_dfs`|`688581877464476321664`|`6 NOT + (4+8+16+32) AND2 + 33 AND2`|`99`|`68169605868983155844736`|
